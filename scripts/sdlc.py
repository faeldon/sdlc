#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["python-frontmatter>=1.1", "PyYAML>=6.0"]
# ///
"""sdlc — the mechanical half of the change process in the host repo's process doc.

Every non-trivial change to a repo using this plugin gets a numbered folder under `.sdlc/work/`
holding its artifacts: `intent.md` always, plus `spec.md` and `plan.md` when the change is Tier 2.
That convention is only worth having if something checks it, because the failure mode is silent —
an intent stuck at `stage: build` for three weeks, or a Tier 2 change that quietly never got a
spec, looks exactly like a repo with nothing open.

`.sdlc/work/` is committed. A change's folder lives on its own branch, in its own worktree
(`.claude/worktrees/NNN-slug`), so a session there writes its artifacts where it works and the
review reads them in the diff. Close lands the branch, mirrors the folder to the tracker, and
removes it from `main` in a commit of its own: history is the copy. The folders this tool reads are
the checkout's own `.sdlc/work/` and each change worktree's folder (`change_dirs`).

So this tool answers the questions that are queries rather than decisions, and does the
mechanical steps the skills ask of it: ids, worktrees, scaffolding, audits, landing and
archiving. Its subcommands, each with a line on what it does, are the parser's own list, which
cannot drift from the code: `sdlc.py -h` lists them, and `sdlc.py <subcommand> -h` gives one's
arguments.

It deliberately does **not** write artifact prose. An `intent.md` is an argument about why a change
is worth making; generating one produces a restatement of the slug. The tool scaffolds and audits;
`/sdlc:intent`, plan mode and `/sdlc:ship` do the judgment.

This script is plugin-owned mechanism and knows nothing about what the host repo builds. It
locates the repo with `git rev-parse`; everything host-specific (the commands its gate and scans
are, the docs that hold its policy, its own templates) comes from `.sdlc/config.toml`, read by
`config` and by nothing else, so the skills have one place to ask.

It declares its own dependencies (the block above), so it runs the same in any repo:

    uv run --script sdlc.py                     # status report (no args)
    uv run --script sdlc.py new reopen-drafts --tier 2
    uv run --script sdlc.py vet --strict        # exit 1 on any problem (for /sdlc:ship)
    uv run --script sdlc.py ship 001
    uv run --script sdlc.py config
"""

from __future__ import annotations

import argparse
import difflib
import fnmatch
import hashlib
import importlib.util
import itertools
import json
import math
import ntpath
import os
import posixpath
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import tomllib
import unicodedata
from collections import Counter
from collections.abc import Callable, Iterable, Iterator
from contextlib import contextmanager, nullcontext, suppress
from datetime import UTC, date, datetime, timedelta
from functools import partial
from pathlib import Path, PurePosixPath, PureWindowsPath

import frontmatter
import yaml


# The registry: each command declares its own parser and its adapter, beside its handler, with
# `@command`, and `main` builds the parsers from it (`_parser()`) and runs the adapter it names, so
# adding or changing a command never edits `main`. `HELP_ORDER` pins the order `--help` lists them
# in; a command it doesn't name follows, in the order it registered. A copy of these is in each of
# `sdlc.py` and `factory.py`, which never imports the other, pinned by a test.
class UsageError(Exception):
    """A command line the parser took but an adapter refuses: `main` prints it as the parser's own
    usage error, and exits 2."""


class Command:
    """One registered command: the adapter `main` runs, its help line, and its arguments."""

    def __init__(self, run, about: str, specs: tuple) -> None:
        self.run, self.about, self.specs = run, about, specs


COMMANDS: dict[str, Command] = {}


def arg(*names: str, **kwargs) -> tuple:
    """One `add_argument` call, recorded for `_parser()` to make."""
    return ("arg", names, kwargs)


def exclusive(*args: tuple, required: bool = False) -> tuple:
    """A mutually exclusive group of `arg()`s, recorded for `_parser()` to make."""
    return ("group", required, args)


def command(name: str, about: str, *specs: tuple):
    """Register the decorated adapter as command `name`, with its help line and its arguments in
    the order its parser takes them. A name registered twice is refused as the script loads."""

    def register(run):
        if name in COMMANDS:
            raise ValueError(f"command {name!r} is registered twice")
        COMMANDS[name] = Command(run, about, specs)
        return run

    return register


def _parser(description: str, required: bool) -> argparse.ArgumentParser:
    """The script's parser, one subparser a registered command, in `HELP_ORDER` then the rest: the
    one place a parser is built."""
    ap = argparse.ArgumentParser(description=description)
    sub = ap.add_subparsers(dest="cmd", required=required)
    for name in [*HELP_ORDER, *(n for n in COMMANDS if n not in HELP_ORDER)]:
        entry = COMMANDS[name]
        p = sub.add_parser(name, help=entry.about)
        for spec in entry.specs:
            if spec[0] == "group":
                group = p.add_mutually_exclusive_group(required=spec[1])
                for _, names, kwargs in spec[2]:
                    group.add_argument(*names, **kwargs)
            else:
                p.add_argument(*spec[1], **spec[2])
    return ap


HELP_ORDER = (
    "status", "new", "checkout", "vet", "ship", "next", "undone", "bugs", "entries", "inbox-commit",
    "intake", "closes", "preflight", "mark-triaged", "needs-info", "next-entry", "nits", "groups",
    "checks", "findings", "accept", "gate", "cases", "run-cases", "drop", "upgrade", "base",
    "pull-base", "resolve", "close", "deployed", "pr-check", "sync", "lookup", "config",
    "readiness", "drift", "record", "setup-commit", "reset", "update",
    "uninstall", "context", "unreleased", "release", "publish", "retro", "retro-commit", "tune",
    "survey", "survey-report", "records", "board",
)  # fmt: skip


# The plugin's own files, resolved from this one so they are found whether the plugin is loaded in
# place or from the plugin cache. Its templates are a default: the section structure a stage owes,
# with prompts that assume nothing about what the host builds. A host that wants its own prompts
# puts a file of the same name in `.sdlc/templates/`, and that one wins (`template_path`).
PLUGIN_DIR = Path(__file__).resolve().parent.parent


def _load_run_records():
    """`scripts/run_records.py`, the one reader of a factory run's files, by path like
    `metrics.py`, and pure like it: nothing is bound into it. The board and close read it through
    their binding, as `sdlc.run_records`, so a test's stand-in here reaches them too.
    `factory.py` loads the same file for itself, through `sdlc_path()` (495)."""
    spec = importlib.util.spec_from_file_location(
        "sdlc_run_records", PLUGIN_DIR / "scripts" / "run_records.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


run_records = _load_run_records()

# Stage 6 is "maintain", which loops back to a new intent rather than being a stage a folder sits
# in — so it has no entry here. `dropped` is terminal and exempt from artifact checks. `spike` is
# exploration meant to be thrown away: entered from any stage, left by setting the stage it left,
# owing nothing, and measured apart from rework at close.
# The stages, their order, what moves one to the next and each step's guard are declared once, in
# `run_records.STAGE_LIFECYCLE` (523).
STAGES = list(run_records.STAGE_LIFECYCLE["states"])

# What each tier owes. Tier 0 never gets a folder at all, so it isn't listed.
TIER_ARTIFACTS = {
    1: ["intent.md"],
    2: ["intent.md", "spec.md", "plan.md"],
}

# A plan is only owed once building has started; requiring it at stage: plan would make every
# freshly-created Tier 2 folder fail its own check on day one.
PLAN_REQUIRED_FROM = run_records.STAGE_LIFECYCLE["owes_plan"]
SPEC_REQUIRED_FROM = run_records.STAGE_LIFECYCLE["owes_spec"]

# What a change does to the people who receive the next release, judged against the previous one,
# not by tier: a Tier 1 change can add a feature, a Tier 2 one can be invisible. The
# host repo's process doc says what each means; `ship` refuses without one, so every change reaching
# a release has said it while the diff was in front of someone.
# `run_records.impact_now()` reads the `major` an older change recorded as `breaking`.
IMPACTS = ("breaking", "minor", "patch", "none")
# Where a change's finding came from, on its intent's `origin:` line: `host`, found using what this
# repo makes in another repo, or `self`, found working on this one (a retrospective, a review
# finding or a nit included). The line names a class, never a host; a change without it is
# unknown, never `self`.
ORIGINS = ("host", "self")
# Who opened a change without a person's `/sdlc:intent`: the factory's autopilot (216).
OPENED_BY = ("autopilot",)

# Three digits at least: a local id is padded to three, a GitHub issue number may run longer.
DIR_RE = re.compile(r"^(\d{3,})-([a-z0-9][a-z0-9-]*)$")
# The templates prompt with angle-bracketed guidance lines. Checking only that an artifact *exists*
# would pass a Tier 2 change whose spec.md is still the untouched scaffold — the exact "looks done,
# is empty" failure this process keeps hitting elsewhere. Two or more surviving prompt lines means
# nobody has written it yet; prose almost never opens consecutive lines with '<'.
PROMPT_RE = re.compile(r"^<[^>]", re.M)
# A conflict marker as git writes it, a whole line: never a run of the signs quoted mid-line,
# as a check like this one, or a register naming it, holds.
CONFLICT_MARKER_RE = re.compile(r"^(?:<{7} |={7}$|>{7} )", re.M)
UNFILLED_THRESHOLD = 2
# .sdlc/work/inbox.md, the register of change requests: "## [2026-10-25-3] [idea] Some title",
# its id (the date it came in and a count) then its tag. Every entry is a seed, and its tag is its
# kind: `[idea]`, `[bug]` or `[nit]`, with `[building]` the tag older versions wrote on an idea a
# change was building (an open change's `idea:` line marks it now). Any other tag reads as an idea,
# `[seed]` (what ideas were tagged before) for good.
ENTRY_RE = re.compile(r"^##\s*\[(\d{4}-\d{2}-\d{2})-(\d+)\]\s*\[([^\]]+)\]\s*(.+)$")
# A heading from before ids, `[2026-10-17]` with no count, read for good where history is: an
# older intent's `idea:` may hold a whole heading (`_seed_title`). Never an entry.
OLD_HEADING_RE = re.compile(r"^##\s*\[\d{4}-\d{2}-\d{2}(?:-\d+)?\]\s*\[[^\]]+\]\s*(.+)$")
# The facts an entry holds as body lines, `Key: value`, read as text, the first of each kept. A
# seed that waits on others has `After: "Some title", "Another"`, the titles quoted as a
# milestone's `Groups:` line has them, and status holds it back while one is still open; `Issue:`
# names the tracker issues it was filed from, `#12, #15`, the first the others' parent; `Theme:`
# groups any entry with others and `Priority:` ranks an idea or a bug; the rest are a bug's or a
# nit's own. `Origin: host` marks a seed or bug found using the plugin in another repo, which an
# intent taking it proposes as its `origin:`. `Evaluates: <kind>:<name> against <feature>` marks
# the seed a retrospective filed to evaluate a Claude Code built-in against an sdlc feature (431).
BODY_KEYS = (
    "After", "Severity", "Paths", "Introduced by", "Theme", "Cost", "Value", "Raised by", "Issue",
    "Priority", "Origin", "Evaluates",
)  # fmt: skip
BODY_RE = re.compile(rf"^({'|'.join(BODY_KEYS)}):\s*(.+)$")
# A reference to an entry, on an `idea:`, `fixes:`, `After:` or `Groups:` line, is its id, written
# bare, or its title, quoted. Titles are read for good: the intents in history name seeds by them.
ENTRY_ID_RE = re.compile(r"^\d{4}-\d{2}-\d{2}-\d+$")
ENTRY_ID_TOKEN_RE = re.compile(r"(?<![\w-])\d{4}-\d{2}-\d{2}-\d+(?![\w-])")
REF_RE = re.compile(rf'"([^"]+)"|({ENTRY_ID_TOKEN_RE.pattern})')
# A nit is a `[nit]` entry: a finding ship approved unfixed, with `Theme:`, `Paths:`, `Cost:`,
# `Value:` and `Raised by: NNN-slug (pass)` lines. Ship writes and retires them, intent and spec
# offer them, retro counts them; the process doc's rubric says what each cost and value means. High
# value is never a nit, and L cost is an idea, so neither appears here.
NIT_RAISED_RE = re.compile(r"^(\d{3,}-[a-z0-9][a-z0-9-]*)\s*(?:\(([^)]*)\))?\s*$")
NIT_COSTS = ("S", "M")
NIT_VALUES = ("med", "low")
# notes.md is free-form, with one rule: anything left undone is an unticked `- [ ]` line.
# /sdlc:ship carries each one to a .sdlc/work/inbox.md seed or drops it with a reason, ticking it
# as it goes, and `ship` refuses while one is still unticked, so nothing lands on main with a
# question nobody answered.
OPEN_ITEM_RE = re.compile(r"^\s*[-*] \[ \] (.+?)\s*$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")

TEMPLATE_DIR = PLUGIN_DIR / "templates"
DEFAULTS_DIR = PLUGIN_DIR / "defaults"
# The plugin's process and review guides, read in place and never copied: a host's doc holds only
# its answers, each block standing in for the guide's of the same key or read after its parent's.
GUIDE_DIR = PLUGIN_DIR / "guide"
GUIDES = {"process": "process.md", "review": "review.md", "insights": "insights.md"}
# The register's name, and the one it had before 1.2.0, which only readers of history still name.
INBOX = "inbox.md"
OLD_INBOX = "ideas.md"

# Everything host-specific lives in `.sdlc/config.toml`. The skills are prose and can't import
# anything, so `config` is the one door: they run it and read the JSON, rather than each one
# naming the host's tools. Every key is optional. A command left unset is null, and the skill
# says it has nothing to run rather than guessing one.
HOST_DIR = ".sdlc"
CONFIG_KEYS: dict[str, dict[str, object]] = {
    "commands": {
        "check": None,  # the gate /sdlc:ship runs on this diff, pass or fail
        # The factory's build-round gate in place of `check`: told the round's changed paths and
        # its fork (`SDLC_CHANGED`, `SDLC_FORK`); the landing, ship and the hand gate keep `check`.
        "round_check": None,
        # `round_check` run somewhere else, tried first where `round_check` would run: told the
        # same, holding one agent slot; its exit 75 (it couldn't run) runs `round_check` here, on
        # a gate's share (567).
        "round_remote": None,
        # `check` run somewhere else, tried first where a landing's gate would run `check`: told
        # the same, holding one agent slot; its exit 75 runs `check` here, on a gate's share (572).
        "land_remote": None,
        # `bisect_check` run somewhere else, tried first where a bisected prefix would run
        # `bisect_check`: told the same red record, holding one agent slot; its exit 75 runs
        # `bisect_check` here, on a gate's share (572).
        "bisect_remote": None,
        # What `round_check` leaves out of `check` on the same tree and `SDLC_CHANGED`: a landing
        # whose base moved by the register alone runs it in `check`'s place (484).
        "land_rest": None,
        # A bisected prefix's gate in `check`'s place, under a landing train whose tip's `check`
        # was red: told that record (`SDLC_RED_GATE`, `SDLC_RED_ATTEMPT`); its pass only settles
        # the bisect, never a landing (564).
        "bisect_check": None,
        # What a pull request's named checks (`[git] pr_checks`) leave out, run once at a factory
        # landing's tip in `check`'s place where they are the gate (708); unset, the leak scan
        # alone.
        "pr_rest": None,
        "build": None,  # the slow gate /sdlc:ship runs when a changed path matches build_when
        "build_when": None,  # a regex over the changed paths
        "scan": None,  # drift across the whole repo, run by /sdlc:health: findings, not a pass
        "worktree_setup": None,  # after `new --worktree`, in the main checkout; {worktree}, {main}
        "close_list": None,  # read-only: what a closed change left behind; {suffix}
        # The command that removes it; {id}. Handed to the human, or, with close_cleanup_runs,
        # run by close itself as its last step, behind its question. Never run by a skill.
        "close_cleanup": None,
        "close_cleanup_runs": False,
        # A landed change's deploy; {id}. Run by close from the main checkout after the push and
        # before the cleanup, behind its question; any exit but 0 leaves it stopped, its own
        # output saying what it means (448, 488).
        "land_deploy": None,
        # The exits of `land_deploy` that hand the rest to the person (516): recorded `waiting`,
        # never stopped or done, its one JSON line's `command` shown, never run. 2 to 125 alone.
        "land_deploy_handover": [],
    },
    # The process's own docs live in .sdlc/ beside its config, leaving docs/ to the host.
    "docs": {
        "process": ".sdlc/SDLC.md",  # the tier table, the stages, the gates
        "review": ".sdlc/REVIEW.md",  # the review passes /sdlc:ship works through
        # The host's invariants, which /sdlc:spec designs inside. AGENTS.md when there is no
        # CLAUDE.md and the host hasn't named one (`load_config`).
        "policy": "CLAUDE.md",
        "read_before_design": [],  # further docs /sdlc:spec reads first
        # What gives a session its context, which /sdlc:ship checks every diff against. A
        # CLAUDE.md or AGENTS.md above a changed path joins these on its own (`context`).
        "context": ["CLAUDE.md", ".claude/CLAUDE.md", "AGENTS.md"],
        # Further docs the docs review reads for what a diff made false (a folder when it ends in
        # `/`, else a glob), read from the base branch, beside `context`: a docs site's source.
        "reviewed": [],
        "explore": None,  # a skill or command for looking at the system itself
        # What each scan finding means and its default response tier, which /sdlc:health
        # routes by. Off while the file doesn't exist.
        "health": ".sdlc/HEALTH.md",
        # Goals, milestones and the next major release, which /sdlc:retro rewrites each run.
        "direction": ".sdlc/DIRECTION.md",
        # Which issue fields the host fills, and where each one's values come from. Off while the
        # file doesn't exist.
        "project": ".sdlc/PROJECT.md",
        # Who the product is for and the outcomes it is after, by id, which every intent then
        # names in `serves:` and /sdlc:retro scores. Off while the file doesn't exist.
        "product": ".sdlc/PRODUCT.md",
        # The repo's own synthesis questions, read after the plugin's `guide/insights.md`, which
        # /sdlc:retro's insights answer. Off while the file doesn't exist.
        "insights": ".sdlc/INSIGHTS.md",
        # Whether setup offers the guide's passage on the process (`GUIDE_PASSAGE`): `false` is
        # the host's no, so it is never offered again (795).
        "guide_passage": True,
    },
    # Where /sdlc:close mirrors a shipped change's folder before removing it from main. History is
    # the copy that counts; the tracker is where people read it.
    "archive": {
        # A tracker module in scripts/trackers/ (github, command), or none. It decides where a
        # change's number comes from: GitHub's issue, opened by /sdlc:intent, or the counter.
        # None until setup says otherwise: numbered locally, offline, mirrored nowhere.
        "target": "none",
        "command": None,  # target = command: archives {dir} ({id}, {slug}, {sha}); prints where
    },
    # The release loop, after a batch of closed changes: /sdlc:release bumps, commits and tags
    # locally, /sdlc:publish pushes and delivers. Off until `version_files` names somewhere the
    # version lives: nothing is bumped on a guess.
    "release": {
        "version_files": [],  # each holds one `version` line, edited in place; they must agree
        "tag": "v{version}",  # the release tag, and the next release's boundary
        "changelog": None,  # a file the notes are added to the top of, in the release commit
        # Run by /sdlc:release after the bump, before the commit, which takes the tracked files it
        # changes too: a lock file regenerated from the new version. {version}, {tag}
        "after_bump": None,
        # Run by /sdlc:release after `after_bump`, before the commit, to build what
        # /sdlc:publish will upload, into untracked or ignored paths only: its output is shown
        # at publish's approval. {version}, {tag}
        "prepare": None,
        "remote": "origin",  # where publish, close and release (`git.push`) push main and the tag
        "publish": None,  # run by /sdlc:publish after the push; {version}, {tag}
        # The shims the host keeps and the version that removes each, which release refuses to
        # cut while one is due. Off while the file doesn't exist.
        "deprecations": ".sdlc/deprecations.toml",
        # When `status` says a release is due, rather than only listing what's unreleased: this
        # many changes of impact minor or higher, or the oldest unreleased close this many days
        # old. A breaking change is always due. 0 turns that rule off.
        "due_after_changes": 5,
        "due_after_days": 14,
        # Release units, `[[release.unit]]`: each releases on its own version from the landed
        # changes whose diff touches its `paths`, with its own tag and changelog section. A unit
        # left without `tag`, `changelog`, `after_bump`, `prepare` or `publish` takes this
        # section's. None: the repo is one unit, read from the keys above (`_resolve_units`).
        "unit": [],
    },
    # When `status` says a retrospective is due. A major release always makes one due.
    "retro": {
        "after_releases": 2,  # release tags since the last retrospective; 0 turns the count off
        # Host commands printing what users did with the product, run by `retro` only while a
        # product doc exists, from the repo root. Counts and summaries, never personal data.
        "evidence": [],
        # What the architecture pass reads besides git: host commands printing measures only a
        # language can tell (complexity, dependency cycles), run by `retro` from the repo root.
        "indicators": [],
        # Host commands each printing a JUnit XML report of the test suite on stdout (run it, `cat`
        # a report the gate left, fetch CI's), run by `retro` from the repo root: the run times
        # its Tests table keeps, which `survey` ranks test files by. The format, never the runner,
        # is the plugin's.
        "test_times": [],
        # Guard tests: the tests the repo keeps to catch a known mistake, each a test case's id as
        # `retro.test_times` gives it (`classname::name`), or the start of ids, followed there by
        # `::` or `[`. `retro`'s Tests show when each last failed in a recorded gate.
        "guards": [],
        # The paths that are tests, and docs, when the conventions (`scripts/indicators.py`)
        # misread the host's layout: `dir/` prefixes or globs. Unset, the conventions.
        "test_paths": [],
        "doc_paths": [],
    },
    # What /sdlc:close records about a change, as trailers on its Close commit (scripts/metrics.py).
    "metrics": {
        "transcripts": True,  # read this repo's Claude Code transcripts, for numbers only
        "idle_minutes": 30,  # a wait longer than this is the person away, not answering
        # The stops beyond a change's gates its person should expect: each change's target is the
        # gates its tier and way of running pass, plus this.
        "stop_allowance": 1,
    },
    "review": {
        # Paths whose changes always get /sdlc:ship's deep review: the slow gate whatever
        # `build_when` says, a fresh-context reviewer, and the paths named in its question.
        "sensitive": [],
        # Paths a revert doesn't undo (data, a published artifact, what setup copies into hosts),
        # for which ship's commit says how to recover. Both: `dir/` prefixes or fnmatch globs.
        "irreversible": [],
    },
    # The branch every change starts from and lands on, which release tags and publish pushes.
    # Unset, it is `main` when there is one, else the branch `origin/HEAD` names (`_resolve_trunk`).
    "git": {
        "base": None,
        # Whether a session's commits and pull requests name the agent. Unset, setup asks and
        # writes nothing; `false` has setup write `ATTRIBUTION_OFF` into the shared settings;
        # `true` keeps the harness's own lines, and nothing is written.
        "attribution": None,
        # The steps that push the base branch to `release.remote`, each behind the question it
        # already asks: "close" (after its Close commit) and "release" (with the tag). Unset, both
        # where `archive.target` is github, so a closed change's issue closes as close ends, and
        # none elsewhere (`_resolve_docs`); `[]` leaves every push to /sdlc:publish.
        "push": None,
        # How close lands a change (527), one of `LAND_MODES`: `local` fast-forwards the base
        # branch here; `pr` opens a pull request GitHub merges by rebase. Read by close from the
        # base branch's commit, so a change can't choose its own way in.
        "land": "local",
        # Where `land` is `pr`, the lowest GitHub role (`DIRECT_FLOORS`) close also offers `yes,
        # land it directly` (682): its `Close` pushed to the base branch, no pull request. Unset,
        # or `DIRECT_NOBODY`, nobody: the latter the answer setup writes for a no (782). Read from
        # the base branch, and only decides the offer: GitHub's reply to the push is the
        # authority, so the key is no boundary.
        "direct": None,
        # Where `land` is `pr`, the GitHub checks a pull request's own CI runs, by name, that are
        # a factory landing's gate in place of a full local `check` (708): read from the base
        # branch, and refused by `pr-check` until a ruleset or protection requires each one.
        "pr_checks": [],
        # `status` and close's report suggest a push once this many closed changes sit on the base
        # branch and not on the remote; 0 turns the nudge off.
        "nudge_after_changes": 1,
    },
    # A change's acceptance checks (`checks.md`), read from the base branch's config.
    "checks": {
        # Seconds one check may run, 1 to 1800 (`INT_MAX`), when its own `Timeout:` line sets none.
        # Never off: a hung check is stopped rather than holding ship or a train (529).
        "timeout": 300,
    },
    # Where the register is (558), read from the base branch's config, so a change can't switch its
    # own: `file`, `.sdlc/work/inbox.md`; or `issues`, GitHub issues, with `archive.target =
    # "github"` alone (`register_of()`).
    "register": {
        "backend": "file",
        # `Close` commits since the last groom before status says `■ Groom due` (591); 0 turns the
        # nudge off. Read from the base branch's config, as `backend` is (`groom_due()`).
        "groom_after_changes": 10,
    },
    # A host's own skills' cases (313), read only from the base branch's config, both or neither.
    "cases": {
        # Offline and free by the host's contract, run for a change by `preflight`, `ship`,
        # `cases` and `run-cases`:
        # prints `{skills, cases: [{name, suite, allowance}], cap_usd}`. {base}
        "scope": None,
        # Paid, run only by `run-cases`, behind the person's prompt: runs the scope into {out} and
        # ends with its `Skill evals:` line; exits 1 on a failed case, 2 on a reused {out}. {base}
        "run": None,
    },
}
# Each tracker is a module in scripts/trackers/, so adding one adds a target. GitHub first, as the
# default; `none` is no tracker at all.
TRACKER_DIR = PLUGIN_DIR / "scripts" / "trackers"
ARCHIVE_TARGETS = (
    *sorted(
        (p.stem for p in TRACKER_DIR.glob("*.py") if not p.stem.startswith("_")),
        key=lambda s: (s != "github", s),
    ),
    "none",
)
# The [docs] keys that name a file, as opposed to `explore`, which names a tool.
DOC_FILES = (
    "process", "review", "policy", "health", "direction", "project", "product", "insights",
)  # fmt: skip
# The issue fields a project doc can turn on, and the one that holds a single value.
PROJECT_FIELDS = ("milestone", "project", "assignees")
SINGLE_FIELDS = ("milestone",)
# Templates `config` names besides the change artifacts: the direction doc /sdlc:retro drafts, the
# layout of a change's tracker issue, and the files a skill starts when a change first needs one:
# `.sdlc/work/inbox.md`, a change's `notes.md`, its `checks.md` and its `findings.md`; and the
# section release adds to `release.changelog`.
DOC_TEMPLATES = (
    "direction.md",
    "issue.md",
    INBOX,
    "notes.md",
    "checks.md",
    "findings.md",
    "retro.md",
    "changelog.md",
)
# The [docs] keys that hold a list of paths.
DOC_LISTS = ("read_before_design", "context", "reviewed")
# Every key, in any section, that holds a list of paths, or of commands, rather than a string.
COMMAND_LISTS = ("evidence", "indicators", "test_times")
REVIEW_LISTS = ("sensitive", "irreversible")
KIND_LISTS = ("test_paths", "doc_paths")
LIST_KEYS = (*DOC_LISTS, "version_files", *COMMAND_LISTS, *REVIEW_LISTS, *KIND_LISTS, "guards")
# Every key that holds a whole number, with its least value where that isn't 0.
INT_KEYS = (
    "after_releases", "due_after_changes", "due_after_days", "idle_minutes", "stop_allowance",
    "nudge_after_changes", "timeout", "groom_after_changes",
)  # fmt: skip
INT_MIN = {"idle_minutes": 1, "timeout": 1}
# The most one may hold, where there is a most: a check's limit stops at the gate's and the
# deploy's, so a typo never holds a landing for hours.
INT_MAX = {"timeout": 1800}
# Every key that holds true or false.
BOOL_KEYS = ("transcripts", "attribution", "close_cleanup_runs", "guide_passage")
# The steps `git.push` may name.
PUSH_POINTS = ("close", "release")
# How close lands a change, `[git] land`: here, or through a pull request (527).
LAND_MODES = ("local", "pr")
# GitHub's roles on a repo, lowest first (682), and those `[git] direct` may name as its floor.
ROLES = ("read", "triage", "write", "maintain", "admin")
DIRECT_FLOORS = ROLES[2:]
# The `[git] direct` that names nobody (782 R1): setup's record of a no, read as an unset key is.
DIRECT_NOBODY = "none"
# Where the register is, `[register] backend` (558): the file, or GitHub issues.
REGISTER_BACKENDS = ("file", "issues")


def backend_problem(cfg: dict) -> str | None:
    """Why `cfg`'s `[register] backend` can't stand: a value that is none of REGISTER_BACKENDS, or
    `issues` without the GitHub tracker, which holds the issues. None when it can."""
    backend = cfg["register"]["backend"]
    if backend not in REGISTER_BACKENDS:
        return f"register.backend must be {' or '.join(REGISTER_BACKENDS)}, got {backend}"
    if backend == "issues" and cfg["archive"]["target"] != "github":
        return (
            'register.backend is "issues", which needs archive.target = "github": no entries '
            "are read, and every register write refuses, until one of the two is changed"
        )
    return None


# A `[cases]` table naming one command of its two, which reads as none (313 R2).
CASES_HALF = "cases.scope and cases.run go together: neither is read"
# What one `[[release.unit]]` may hold, each key's kind: a list of paths, or a string. The strings
# but `name` are the ones it takes from `[release]` when it leaves them out (`UNIT_INHERITS`).
UNIT_KEYS = {
    "name": str, "paths": list, "version_files": list, "tag": str, "changelog": str,
    "after_bump": str, "prepare": str, "publish": str,
}  # fmt: skip
UNIT_INHERITS = ("tag", "changelog", "after_bump", "prepare", "publish")
UNIT_NAME_RE = re.compile(r"^[A-Za-z0-9._-]+$")
# The placeholders a unit's tag may hold, and the versions R3's overlap check renders each at.
TAG_FIELDS = ("version", "name")
TAG_SAMPLES = ("0.0.0", "10.20.30")


def _unit_config(value: object) -> tuple[list[dict], list[str]]:
    """`[[release.unit]]` as `_apply_config()` keeps it: each table's keys of the right kind, and a
    warning naming the unit and the key for each other one."""
    if not isinstance(value, list) or not all(isinstance(t, dict) for t in value):
        return [], ["release.unit must be [[release.unit]] tables"]
    kept, warnings = [], []
    for n, table in enumerate(value, 1):
        label = table["name"] if isinstance(table.get("name"), str) else f"unit {n}"
        unit: dict = {}
        for key, val in table.items():
            kind = UNIT_KEYS.get(key)
            if kind is None:
                warnings.append(f"release.unit {label}: unknown key {key}")
            elif kind is list and not (
                isinstance(val, list) and all(isinstance(v, str) for v in val)
            ):
                warnings.append(f"release.unit {label}: {key} must be a list of paths")
            elif kind is str and not isinstance(val, str):
                warnings.append(f"release.unit {label}: {key} must be a string")
            else:
                unit[key] = val
        kept.append(unit)
    return kept, warnings


def _resolve_units(cfg: dict) -> list[dict]:
    """Each release unit with every key filled: a named unit's left-out `tag`, `changelog`,
    `after_bump`, `prepare` and `publish` from `[release]`; with no `[[release.unit]]`, the one
    implicit unit, `name` and `paths` None, read from today's keys, which takes every landed change
    without reading a diff. A named unit's `changelog` has `{name}` replaced by its name, as plain
    text, so any other brace stays as written (799)."""
    rel = cfg["release"]
    if not rel["unit"]:
        return [
            {"name": None, "paths": None, "version_files": rel["version_files"],
             **{k: rel[k] for k in UNIT_INHERITS}}
        ]  # fmt: skip
    units = [
        {"name": u.get("name") or "", "paths": u.get("paths") or [],
         "version_files": u.get("version_files") or [],
         **{k: u[k] if k in u else rel[k] for k in UNIT_INHERITS}}
        for u in rel["unit"]
    ]  # fmt: skip
    for unit in units:
        if unit["changelog"]:
            unit["changelog"] = unit["changelog"].replace("{name}", unit["name"])
    return units


def release_units(cfg: dict) -> list[dict]:
    """The repo's release units as `load_config()` resolved them, or resolved now for a config
    read without it (`_config_at()`)."""
    return cfg["release"].get("units") or _resolve_units(cfg)


def named_units(cfg: dict) -> list[dict]:
    """The repo's named release units, none when it is one implicit unit."""
    return [u for u in release_units(cfg) if u["name"] is not None]


def _tag_regex(template: str, name: str | None) -> re.Pattern | None:
    """A unit's tag template as an anchored pattern, `{name}` filled and `{version}` as X.Y.Z; None
    when the template holds no `{version}` or a placeholder of its own."""
    parts = re.split(r"(\{[^{}]*\})", template)
    out = []
    for part in parts:
        if part == "{version}":
            out.append(r"(\d+\.\d+\.\d+)")
        elif part == "{name}" and name is not None:
            out.append(re.escape(name))
        elif part.startswith("{") and part.endswith("}"):
            return None
        else:
            out.append(re.escape(part))
    return re.compile("^" + "".join(out) + "$") if "{version}" in parts else None


def release_tag_patterns(cfg: dict) -> list[dict]:
    """Each release unit's tags: its `name`, its `glob` for `git tag --list` and its anchored
    `regex`, `{version}` read as X.Y.Z. The one source every reader of release tags lists with,
    so `v*` never takes another unit's `v-reader-…`. A template that names no version has a glob
    and no regex: the glob alone, as before units."""
    found = []
    for u in release_units(cfg):
        glob = u["tag"].replace("{version}", "*")
        if u["name"] is not None:
            glob = glob.replace("{name}", u["name"])
        found.append({"name": u["name"], "glob": glob, "regex": _tag_regex(u["tag"], u["name"])})
    return found


def unit_problems(cfg: dict) -> list[str]:
    """What's wrong with the repo's release units (R3), each naming the unit or units: none in a
    repo without `[[release.unit]]`. A warning in `config`, and a refusal of `release` and
    `publish`."""
    units = named_units(cfg)
    if not units:
        return []
    problems = []
    if cfg["release"]["version_files"]:
        problems.append("release.version_files is set beside [[release.unit]]: move it to a unit")
    seen: set[str] = set()
    owner: dict[str, str] = {}
    for n, u in enumerate(units, 1):
        name = u["name"]
        if not name or not UNIT_NAME_RE.match(name):
            problems.append(f"release.unit {name or n}: name must match [A-Za-z0-9._-]+")
            continue
        if name in seen:
            problems.append(f"release.unit {name}: the name is used twice")
        seen.add(name)
        if not u["paths"]:
            problems.append(f"release.unit {name}: no paths")
        if not u["version_files"]:
            problems.append(f"release.unit {name}: no version_files")
        for f in u["version_files"]:
            if f in owner and owner[f] != name:
                problems.append(
                    f"release.unit {owner[f]} and {name} both name the version file {f}"
                )
            owner.setdefault(f, name)
        fields = re.findall(r"\{([^{}]*)\}", u["tag"])
        if "version" not in fields or any(f not in TAG_FIELDS for f in fields):
            problems.append(f"release.unit {name}: tag {u['tag']!r} must hold {{version}}, and "
                            "no placeholder but {version} and {name}")  # fmt: skip
    named = [u for u in units if u["name"] and UNIT_NAME_RE.match(u["name"])]

    def claims(a: dict, b: dict) -> bool:
        # Whether `a`'s anchored pattern matches a tag `b` renders.
        ra = _tag_regex(a["tag"], a["name"])
        return ra is not None and any(
            (t := _release_tag(b, v)[0]) and ra.match(t) for v in TAG_SAMPLES
        )

    for i, a in enumerate(named):
        for b in named[i + 1 :]:
            if a["name"] != b["name"] and (claims(a, b) or claims(b, a)):
                problems.append(
                    f"release.unit {a['name']} and {b['name']}: their tag patterns match one "
                    "another's tags"
                )
    return list(dict.fromkeys(problems))


def load_config(root: Path) -> tuple[dict, list[str], bool]:
    """The host's settings over the defaults, the warnings, and whether the file parsed.

    An unknown key is a warning rather than ignored: `buld = ...` would otherwise leave a host
    believing it had configured a slow gate that never runs."""
    cfg = {section: dict(keys) for section, keys in CONFIG_KEYS.items()}
    data, error = _config_data(root)
    if error:
        return _resolve_docs(root, cfg, set()), [error], False
    if data is None:
        return _resolve_docs(root, cfg, set()), [], True
    warnings = _apply_config(cfg, data)
    if cfg["archive"]["target"] not in ARCHIVE_TARGETS:
        warnings.append(f"archive.target must be one of {'|'.join(ARCHIVE_TARGETS)}")
    if cfg["git"]["pr_checks"] and cfg["git"]["land"] != "pr":
        warnings.append('git.pr_checks is set with no [git] land = "pr": nothing reads it')
    if cfg["commands"]["close_cleanup_runs"] and not cfg["commands"]["close_cleanup"]:
        warnings.append("commands.close_cleanup_runs is on with no close_cleanup: nothing runs")
    if bool(cfg["cases"]["scope"]) != bool(cfg["cases"]["run"]):
        warnings.append(CASES_HALF)
    if why := backend_problem(cfg):
        warnings.append(why)
    docs = data.get("docs")
    cfg = _resolve_docs(root, cfg, set(docs) if isinstance(docs, dict) else set())
    return cfg, warnings + unit_problems(cfg), True


def _config_data(root: Path) -> tuple[dict | None, str | None]:
    """The host's `.sdlc/config.toml` as parsed, None with no file, or why it won't parse: the
    one read of the file, which `load_config()` resolves and the upstream diagnostics name."""
    path = root / HOST_DIR / "config.toml"
    if not path.is_file():
        return None, None
    try:
        return tomllib.loads(path.read_text(encoding="utf-8")), None
    except tomllib.TOMLDecodeError as e:
        return None, f"{HOST_DIR}/config.toml won't parse: {e}"


def _apply_config(cfg: dict, data: dict) -> list[str]:
    """Set each of `data`'s keys in `cfg` that `CONFIG_KEYS` knows and whose value fits, and the
    warnings for the rest: `load_config()`'s reading, and `_config_at()`'s."""
    warnings = []
    for section, values in data.items():
        if section not in CONFIG_KEYS or not isinstance(values, dict):
            warnings.append(f"unknown section [{section}]")
            continue
        for key, value in values.items():
            if key not in CONFIG_KEYS[section]:
                warnings.append(f"unknown key {section}.{key}")
            elif (section, key) == ("release", "unit"):
                cfg[section][key], said = _unit_config(value)
                warnings += said
            elif (section, key) == ("commands", "land_deploy_handover"):
                # 126 and up are the shell's can't-run and signals, 1 any failure: never a
                # handover (516 R1).
                codes = value if isinstance(value, list) else None
                if codes is not None and all(
                    isinstance(v, int) and not isinstance(v, bool) and 2 <= v <= 125 for v in codes
                ):
                    cfg[section][key] = codes
                else:
                    warnings.append(f"{section}.{key} must be a list of exit codes from 2 to 125")
            elif key in LIST_KEYS:
                if isinstance(value, list) and all(isinstance(v, str) for v in value):
                    cfg[section][key] = value
                else:
                    what = "commands" if key in COMMAND_LISTS else "paths"
                    what = "test ids" if key == "guards" else what
                    warnings.append(f"{section}.{key} must be a list of {what}")
            elif key in INT_KEYS:
                least, most = INT_MIN.get(key, 0), INT_MAX.get(key)
                whole = isinstance(value, int) and not isinstance(value, bool)
                if whole and value >= least and (most is None or value <= most):
                    cfg[section][key] = value
                else:
                    span = f"{least} or more" if most is None else f"from {least} to {most}"
                    warnings.append(f"{section}.{key} must be a whole number, {span}")
            elif key == "push":
                if isinstance(value, list) and all(v in PUSH_POINTS for v in value):
                    cfg[section][key] = value
                else:
                    warnings.append(f"git.push must be a list of {' and '.join(PUSH_POINTS)}")
            elif (section, key) == ("git", "land"):
                # Kept even when wrong, so close refuses the value by name and never guesses.
                cfg[section][key] = str(value)
                if value not in LAND_MODES:
                    warnings.append(f"git.land must be {' or '.join(LAND_MODES)}, got {value!s}")
            elif (section, key) == ("git", "pr_checks"):
                names = value if isinstance(value, list) else None
                if names is not None and all(isinstance(v, str) and v.strip() for v in names):
                    cfg[section][key] = names
                else:
                    warnings.append(f"{section}.{key} must be a list of check names")
            elif (section, key) == ("git", "direct"):
                if value in (*DIRECT_FLOORS, DIRECT_NOBODY):
                    cfg[section][key] = value
                else:
                    warnings.append(f"git.direct must be {', '.join(DIRECT_FLOORS)} or "
                                    f"{DIRECT_NOBODY}, got {value!s}")  # fmt: skip
            elif key in BOOL_KEYS:
                if isinstance(value, bool):
                    cfg[section][key] = value
                else:
                    warnings.append(f"{section}.{key} must be true or false")
            elif isinstance(value, str):
                cfg[section][key] = value
            else:
                warnings.append(f"{section}.{key} must be a string")
    return warnings


def _config_at(home: Path, ref: str) -> dict | None:
    """The settings `.sdlc/config.toml` held at `ref`, over the defaults, its paths left as
    written: what close reads its cleanup from, so a change can't turn on its own. A ref with no
    config is the defaults; None when the ref is missing or its config won't parse. A show that
    succeeds proves the ref, so the ref is probed only when the show fails (671 R1)."""
    cfg = {section: dict(keys) for section, keys in CONFIG_KEYS.items()}
    text = _git(home, "show", f"{ref}:{HOST_DIR}/config.toml")
    if text is None:
        return cfg if _git(home, "rev-parse", "--verify", "-q", ref) is not None else None
    try:
        _apply_config(cfg, tomllib.loads(text))
    except tomllib.TOMLDecodeError:
        return None
    return cfg


def _land_unread(home: Path, ref: str, trunk: str) -> str | None:
    """Why `[git] land` can't be read at `ref`, the commit `trunk` names: its `.sdlc/config.toml`
    is there and won't parse (679). None when it parses, or there is no config or no `ref`, which
    read as the defaults. Each command that chooses its route by the key refuses with it, since
    `_config_at()`'s None would read as `local`, the route the key is there to stop."""
    text = _git(home, "show", f"{ref}:{HOST_DIR}/config.toml")
    try:
        tomllib.loads(text or "")
    except tomllib.TOMLDecodeError as e:
        return (
            f"{HOST_DIR}/config.toml on {trunk} won't parse ({e}), so where a change lands can't "
            f"be read: fix it, commit it on {trunk}, and run again"
        )
    return None


def _base_land_refusal(home: Path, cfg: dict) -> str | None:
    """`_land_unread()` for the base branch: a caller of `_base_land()` that chooses its route by
    it refuses with this first."""
    trunk = cfg["git"]["base"]
    return _land_unread(home, f"refs/heads/{trunk}", trunk) if trunk else None


def _base_land(home: Path, cfg: dict) -> str:
    """`[git] land` as the base branch's commit holds it, for release and publish, so no edit that
    isn't committed there decides where they push. A config there that won't parse reads as
    `local`, so every caller refuses by `_base_land_refusal()` too."""
    trunk = cfg["git"]["base"]
    at = _config_at(home, f"refs/heads/{trunk}") if trunk else None
    return at["git"]["land"] if at else LAND_MODES[0]


def _resolve_docs(root: Path, cfg: dict, chosen: set[str]) -> dict:
    """The policy doc by `_policy_doc()`'s rule, `chosen` the `[docs]` keys the host set. Every
    reader takes `cfg["docs"]`, so this is the one place it is decided. The base branch is
    resolved here too, for the same reason (`_resolve_trunk`), and `git.push`'s default, which
    follows the tracker."""
    cfg["docs"]["policy"] = _policy_doc(root, cfg["docs"]["policy"], "policy" in chosen)
    cfg["git"]["base"], cfg["git"]["base_source"] = _resolve_trunk(root, cfg["git"]["base"])
    if cfg["git"]["push"] is None:
        cfg["git"]["push"] = list(PUSH_POINTS) if cfg["archive"]["target"] == "github" else []
    cfg["release"]["units"] = _resolve_units(cfg)
    return cfg


def _policy_doc(root: Path, given: str, chosen: bool) -> str:
    """The policy doc: `given`, or with no CLAUDE.md an AGENTS.md if there is one, unless the host
    set `docs.policy` (`chosen`). `_resolve_docs()` and `guide_passage()` both read it from here."""
    agents_only = not (root / "CLAUDE.md").is_file() and (root / "AGENTS.md").is_file()
    return "AGENTS.md" if agents_only and not chosen else given


def _resolve_trunk(root: Path, given: str | None) -> tuple[str | None, str]:
    """The base branch and where it came from: `git.base` as set (`config`); else `main` when the
    repo has one, else the local branch `origin/HEAD` names (`detected`); else (None, `unset`).
    Never the checkout's current branch or `init.defaultBranch`, which describe one machine, and
    never GitHub's default branch, which would be a network call from core. A detected branch is
    cached per repo (`_trunk_key()`), since `load_config` runs many times in one command; `unset`
    never is, as the branch can still be made. A `git.base` git would read as an option, or that
    isn't a branch name, is (None, `refused: <why>`), never the one detected, so a typo never
    quietly becomes `main` (618)."""
    if given:
        if why := _base_name_refusal(root, given):
            return None, f"{BASE_REFUSED}{why}"
        return given, "config"
    key = _trunk_key(root)
    if key in _TRUNKS:
        return _TRUNKS[key], "detected"
    if _git(root, "rev-parse", "--verify", "-q", f"refs/heads/{DEFAULT_TRUNK}") is not None:
        _TRUNKS[key] = DEFAULT_TRUNK
        return DEFAULT_TRUNK, "detected"
    remote = _git(root, "symbolic-ref", "-q", "--short", "refs/remotes/origin/HEAD") or ""
    name = remote.removeprefix("origin/")
    named = remote.startswith("origin/") and name
    if named and _git(root, "rev-parse", "--verify", "-q", f"refs/heads/{name}") is not None:
        _TRUNKS[key] = name
        return name, "detected"
    return None, "unset"


_TRUNKS: dict[Path, str] = {}


def _trunk_key(root: Path) -> Path:
    """`_TRUNKS`' key for `root`: its main checkout when `_COMMON_DIRS` already holds its common
    dir and that dir is a `.git`, so every worktree of one repo shares one answer; else `root`
    itself. Two bare repos, or two submodules, can share a parent folder, so each keeps its own,
    and git is never started just to find the key (833)."""
    key = root.resolve()
    common = _COMMON_DIRS.get(key)
    return common.parent if common is not None and common.name == ".git" else key


BASE_REFUSED = "refused: "


def _base_name_refusal(root: Path, name: str) -> str | None:
    """Why git can't be handed `name` as the base branch, or None: a leading `-` makes it an
    option to every git call that takes the base positionally, and `check-ref-format --branch`
    must give the name back unchanged (it expands `@{-1}`). Asked once per name: the answer
    doesn't depend on the repo."""
    if name not in _BASE_NAMES:
        if name.startswith("-"):
            _BASE_NAMES[name] = f"{name!r} begins with '-', which git would read as an option"
        elif _git(root, "check-ref-format", "--branch", name) != name:
            _BASE_NAMES[name] = f"{name!r} isn't a branch name git accepts (check-ref-format)"
        else:
            _BASE_NAMES[name] = None
    return _BASE_NAMES[name]


_BASE_NAMES: dict[str, str | None] = {}


# The one name the plugin assumes, and only when it exists: every other use of the base branch
# reads `git.base` as resolved.
DEFAULT_TRUNK = "main"
TRUNK_KEY = f"[git] base in {HOST_DIR}/config.toml"


def trunk_refusal(home: Path, trunk: str | None, source: str = "config") -> str | None:
    """Why a command that moves or reads the base branch can't run here, or None. Every command
    that writes asks this before anything else, so nothing is half made on a branch that isn't
    there."""
    if not trunk and source.startswith(BASE_REFUSED):
        return f"git.base {source.removeprefix(BASE_REFUSED)}; set {TRUNK_KEY} to a branch's name"
    if not trunk:
        return f"no base branch: there is no main and origin/HEAD names none; set {TRUNK_KEY}"
    if _git(home, "rev-parse", "--verify", "-q", f"refs/heads/{trunk}") is None:
        return f"base branch {trunk!r} doesn't exist here (git.base, {source}); set {TRUNK_KEY}"
    return None


def template_path(root: Path, name: str) -> tuple[Path, str]:
    """The template `new` scaffolds `name` from: the host's, else the plugin's."""
    host = root / HOST_DIR / "templates" / name
    return (host, "host") if host.is_file() else (TEMPLATE_DIR / name, "plugin")


def register_path(work: Path) -> Path:
    """The register in this change folder, the one file every reader and writer names."""
    return work / INBOX


def doc_path(root: Path, key: str, rel: str) -> dict:
    """Where a host doc is, and whether it exists. The process, review and insights docs also name
    the plugin's guide to read before them (`guide`) and their `layout`, always `answers`. Only
    the review stands in for a missing doc, with the guide alone: a ship with no review passes to
    work through isn't a ship, while a missing policy doc is a fact the skill should say out loud
    rather than paper over with a generic one."""
    guide = str(GUIDE_DIR / GUIDES[key]) if key in GUIDES else None
    if (root / rel).is_file():
        found = {"path": rel, "exists": True, "source": "host"}
        if guide:
            found.update(layout="answers", guide=guide)
        return found
    if key == "review":
        return {
            "path": guide,
            "exists": True,
            "source": "plugin",
            "layout": "answers",
            "guide": None,
        }
    found = {"path": rel, "exists": False, "source": "host"}
    return found | ({"layout": "answers", "guide": guide} if guide else {})


def project_doc(root: Path, cfg: dict) -> tuple[dict[str, dict], list[str]]:
    """The issue fields the project doc turns on, each with its lookup, and what's wrong with it.

    Its frontmatter names each field with `tracker` (the tracker's own list), a list of the values
    allowed, or any other text, a host command printing one value per line. No file, or a field
    left out or empty, is off: the issue gets the plugin's labels and its opener, nothing more."""
    rel = cfg["docs"]["project"]
    path = root / rel if rel else None
    if path is None or not path.is_file():
        return {}, []
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n") or text.find("\n---", 4) == -1:
        return {}, [f"docs.project: {rel} has no frontmatter, so no issue field is on"]
    keys = re.findall(r"^([A-Za-z_][\w-]*):", text[4 : text.find("\n---", 4)], re.M)
    warnings = [
        f"docs.project: unknown field {k!r}; the fields are {', '.join(PROJECT_FIELDS)}"
        for k in keys
        if k not in PROJECT_FIELDS
    ]
    fields: dict[str, dict] = {}
    for name in PROJECT_FIELDS:
        entry = _frontmatter_entry(text, name)
        if entry is None or not entry[1]:
            continue
        listed, values = entry
        if listed:
            fields[name] = {"lookup": "list", "values": values}
        elif values == ["tracker"]:
            fields[name] = {"lookup": "tracker"}
        else:
            fields[name] = {"lookup": "command", "command": values[0]}
    return fields, warnings


def product_doc(root: Path, cfg: dict) -> dict | None:
    """The product doc's outcomes (`product_items()`), or None while it doesn't exist, which is
    off: no intent names an outcome, and the retrospective has no product pass."""
    rel = cfg["docs"]["product"]
    path = root / rel if rel else None
    if path is None or not path.is_file():
        return None
    return product_items(path.read_text(encoding="utf-8"))


FACTORY_PLUGIN = "sdlc-factory@"


def factory_enabled(home: Path) -> tuple[bool, str | None]:
    """Whether `sdlc-factory` is enabled for the repo whose main checkout is `home`, and the
    scope that says so: Claude Code's own `enabledPlugins`, read from the most specific file
    first (`local`, `project`, `user`), the first naming the factory, from any marketplace,
    deciding. Files only: nothing run, nothing of the factory's read, and a missing or unreadable
    file is skipped, since a wrong answer only hides intent's factory option. It is all `sdlc`
    knows of the factory's install, as `config`'s `factory`: for intent's `yes, for the factory`,
    the hand gate and `status`'s `■ Factory: enabled` (its skill's `factory.md`)."""
    files = (
        ("local", home / ".claude" / "settings.local.json"),
        ("project", home / ".claude" / "settings.json"),
        ("user", Path.home() / ".claude" / "settings.json"),
    )
    for scope, path in files:
        try:
            plugins = json.loads(path.read_text(encoding="utf-8")).get("enabledPlugins")
        except (OSError, ValueError, AttributeError):
            continue
        if not isinstance(plugins, dict):
            continue
        named = [v for k, v in plugins.items() if str(k).startswith(FACTORY_PLUGIN)]
        if named:
            return named[0] is True, scope
    return False, None


def cmd_config(root: Path) -> int:
    """The resolved settings as JSON, for every skill's Step 0. Writes nothing; exit 1 only when
    `.sdlc/config.toml` exists and won't parse, because then nothing it says can be trusted."""
    cfg, warnings, parsed = load_config(root)
    docs: dict[str, object] = {
        "explore": cfg["docs"]["explore"],
        "guide_passage": cfg["docs"]["guide_passage"],
    }
    for key in DOC_FILES:
        rel = cfg["docs"][key]
        docs[key] = doc_path(root, key, rel) if rel else None
    docs["read_before_design"] = [
        doc_path(root, "read_before_design", rel) for rel in cfg["docs"]["read_before_design"]
    ]
    # Not warned about: the defaults name two places a CLAUDE.md can be, and a repo has one.
    docs["context"] = [doc_path(root, "context", rel) for rel in cfg["docs"]["context"]]
    # Folders and globs, given as written: none is a file to say is missing.
    docs["reviewed"] = list(cfg["docs"]["reviewed"])
    # Not the direction doc, which the first retrospective writes, nor the project, product,
    # health and insights docs, which are off while they don't exist.
    optional = ("direction", "project", "product", "health", "insights")
    for key in (*(k for k in DOC_FILES if k not in optional), "read_before_design"):
        entries = docs[key] if isinstance(docs[key], list) else [docs[key]]
        warnings += [
            f"docs.{key}: {d['path']} doesn't exist" for d in entries if d and not d["exists"]
        ]
    fields, problems = project_doc(root, cfg)
    if docs["project"]:
        docs["project"]["fields"] = fields
    warnings += problems
    # The outcomes an intent may name in `serves:`: the open ones, and nothing else.
    product = product_doc(root, cfg)
    if docs["product"]:
        docs["product"]["outcomes"] = [
            {"id": i["id"], "name": i["name"], "title": i["title"]}
            for i in (product or {"items": []})["items"]
            if i["status"] == "open"
        ]
    warnings += [f"docs.product: {p}" for p in (product or {"problems": []})["problems"]]
    if cfg["retro"]["evidence"] and product is None:
        warnings.append(
            "retro.evidence is set, but it runs only with a product doc "
            f"({cfg['docs']['product'] or 'docs.product is unset'})"
        )
    templates = {}
    for name in (*TIER_ARTIFACTS[2], *DOC_TEMPLATES):
        path, source = template_path(root, name)
        templates[name] = {"path": str(path), "source": source}
    home = main_root(root)
    ignored, ignores = ignore_reading(root)
    if ignored:
        warnings.append(ignored_message(root))
    if ignores:
        warnings.append(ignores_message(ignores))
    if not cfg["git"]["base"]:
        why = trunk_refusal(home, None, cfg["git"]["base_source"])
        warnings.append(why if why.startswith("git.base") else f"git.base: {why}")
    cfg_file = root / HOST_DIR / "config.toml"
    out = {
        "config_file": f"{HOST_DIR}/config.toml" if cfg_file.is_file() else None,
        # This checkout's: a change's folder is committed on its branch, in its worktree.
        # `register` is where the entries are, `.sdlc/work/inbox.md`, to name in a question or a
        # refusal: a skill reads them with `entries` and files them with `inbox-commit --from`.
        "work": {
            "dir": str(work_dir(root)),
            "rel": work_rel(root),
            "ignored": ignored,
            # Each rule that ignores part of a change's folder, `folder_ignores()`'s hits (335).
            "ignores": ignores,
            "register": str(register_path(work_dir(root))),
            # Where a seed's design notes are, by its id: the main checkout's, from any checkout,
            # named whether or not the folder is there (545).
            "notes": str(home / run_records.FILED_NOTES),
            # Where a filing skill writes its edit file, for `--from`: the main checkout's too.
            "edits": str(home / REGISTER_EDITS),
        },
        # Where the register is, as the base branch says (558): `file` or `issues`, and why that
        # can't stand there (`backend_problem()`), or null.
        "register": dict(zip(("backend", "conflict"), register_backend(root), strict=True))
        | {"groom_after_changes": base_config(root)["register"]["groom_after_changes"]},
        "commands": cfg["commands"],
        "docs": docs,
        # Whether close can archive here, and why not when it can't; no network is touched.
        "archive": {
            **cfg["archive"],
            "unavailable": archive_unavailable(home, cfg),
            "ids_from": ids_mode(home, cfg),
        },
        "release": cfg["release"],
        "retro": cfg["retro"],
        "metrics": cfg["metrics"],
        # This checkout's lists; ship's `risk` reads the base branch's, which a change can't edit.
        "review": cfg["review"],
        # `land`, `direct` and `pr_checks` only once set, so a host that never set them sees
        # nothing new.
        "git": {
            k: v
            for k, v in cfg["git"].items()
            if (k, v) not in (("land", LAND_MODES[0]), ("direct", None), ("pr_checks", []))
        },  # fmt: skip
        # This checkout's; `_limited()` and `_cases_report()` read the base branch's, which a change
        # can't edit.
        "checks": cfg["checks"],
        "cases": cfg["cases"],
        # Whether intent may offer to hand the change to the factory: settings files alone.
        "factory": dict(zip(("enabled", "scope"), factory_enabled(home), strict=True)),
        "templates": templates,
        "warnings": warnings,
    }
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0 if parsed else 1


@command("config", "the host's .sdlc/config.toml, resolved, as JSON; writes nothing")
def cli_config(root: Path, home: Path, args) -> int:
    return cmd_config(root)


def repo_root() -> Path:
    """The git repo containing the current directory.

    `git rev-parse` rather than walking up looking for a marker file: the host repo decides its own
    layout, and this plugin shouldn't assert that some file must exist at the root to be found.
    """
    try:
        out = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            capture_output=True,
            encoding="utf-8",
            check=True,
            env=git_env(),
        )
        return Path(out.stdout.strip())
    except (subprocess.CalledProcessError, FileNotFoundError):
        # Not a git repo, or no git. Fall back to cwd so `status` can still say something useful
        # instead of a traceback; `ship` will fail later on its own terms.
        return Path.cwd()


# What git has been asked while `git_memo()` holds it open, keyed by root and argv (429 R11), and
# `_blobs()`'s answers by root and spec (672 R6), else None. Opened only by `retro.py`'s
# `retro()`, `retro_report()`, `retro_insights()` and `tune()`.
_GIT_MEMO: dict | None = None
# The git verbs whose answer depends on refs and objects alone, which the memo keeps; and those
# that read the working tree or the index, which it never keeps. Copies of `factory.py`'s.
_GIT_KEPT = frozenset(
    {"rev-parse", "show", "log", "merge-base", "rev-list", "cat-file", "ls-tree", "for-each-ref"}
)
_GIT_PASSED = frozenset({"status", "ls-files", "check-ignore"})
# What a `tag` that only lists may carry, and the flags a kept `grep` may: copies of
# `factory.py`'s (438).
_TAG_LISTING = frozenset({"--list", "-l", "--contains", "--merged", "--no-merged", "--points-at"})
_TAG_VALUED = frozenset({"--contains", "--merged", "--no-merged", "--points-at"})
_TAG_SHAPING = ("--sort=", "--format=")
_GREP_FLAGS = frozenset({"-I", "-c", "--count", "-l", "--name-only", "-n", "-h", "-H", "-i", "-w",
                         "-z", "-E", "-F", "-q", "--full-name"})  # fmt: skip


def _main_thread() -> bool:
    """Whether this is the process's main thread, the only one the memo serves: the board's
    server runs on threads that would otherwise share one dict."""
    return threading.current_thread() is threading.main_thread()


@contextmanager
def git_memo():
    """A memo of git's answers for one call's span (429 R11), as `factory.py`'s `git_memo()` is:
    opened on the main thread when none is open, the same memo when opened again inside itself,
    and emptied on the way out, an exception included, so nothing outlives the call. Nothing is
    written to disk."""
    global _GIT_MEMO
    if _GIT_MEMO is not None or not _main_thread():
        yield
        return
    _GIT_MEMO = {}
    try:
        yield
    finally:
        _GIT_MEMO = None


@contextmanager
def git_memo_off():
    """No memo for the `with` block, whatever is open outside it (429 R12): a host's command runs
    under it, since it may move a ref the memo can't see. The outer memo is put back emptied on
    the way out, an exception included. `factory.py`'s `git_memo_off()`."""
    global _GIT_MEMO
    outer, _GIT_MEMO = _GIT_MEMO, None
    try:
        yield
    finally:
        if outer is not None:
            outer.clear()
        _GIT_MEMO = outer


def _git_class(args: tuple[str, ...] | list[str]) -> str:
    """How the memo treats a git command's `args`: `keep`, a read of refs and objects
    (`_GIT_KEPT`, `diff` naming two revisions, `branch --show-current`, `worktree list
    --porcelain`, a `tag` that only lists, a `grep` naming a revision); `pass`, a read of the
    working tree or the index (an index path, `:<path>`, included), run every time; `write`,
    anything else, an argv not recognised included, which empties the memo before it runs. A
    leading `-c <key>=<value>` is read past (438), so the verb after it decides. A copy of
    `factory.py`'s `_git_class()`, pinned by `tests/test_factory_eval.py`."""
    args = list(args)
    while args[:1] == ["-c"]:
        if len(args) < 2 or "=" not in args[1]:
            return "write"
        args = args[2:]
    if not args:
        return "write"
    verb, rest = args[0], args[1:]
    if verb in ("show", "rev-parse", "cat-file") and any(a.startswith(":") for a in rest):
        return "pass"  # `:<path>` and `:<n>:<path>` name the index's entry
    if verb in _GIT_KEPT:
        return "keep"
    if verb in _GIT_PASSED:
        return "pass"
    if verb == "diff":
        named = rest[: rest.index("--")] if "--" in rest else rest
        revisions = [a for a in named if not a.startswith("-")]
        two = len(revisions) == 2 and not any(".." in r for r in revisions)
        return "keep" if two and "--cached" not in named else "pass"
    if (verb, *rest) in (("branch", "--show-current"), ("worktree", "list", "--porcelain")):
        return "keep"
    if verb == "tag":
        return "keep" if _tag_lists(rest) else "write"
    if verb == "grep":
        return "keep" if _grep_names_a_revision(rest) else "pass"
    return "write"


def _tag_lists(rest: list[str]) -> bool:
    """Whether `git tag <rest>` only lists: a copy of `factory.py`'s `_tag_lists()` (438)."""
    listing, i = False, 0
    while i < len(rest):
        arg = rest[i]
        flag = arg.split("=", 1)[0]
        if flag in _TAG_VALUED and "=" not in arg:
            if i + 1 >= len(rest) or rest[i + 1].startswith("-"):
                return False
            i += 1
        elif flag not in _TAG_LISTING and arg.startswith("-"):
            if not arg.startswith(_TAG_SHAPING):
                return False
        listing = listing or flag in _TAG_LISTING
        i += 1
    return listing


def _grep_names_a_revision(rest: list[str]) -> bool:
    """Whether `git grep <rest>` reads a revision's tree: a copy of `factory.py`'s
    `_grep_names_a_revision()` (438)."""
    named = rest[: rest.index("--")] if "--" in rest else rest
    plain, given, i = [], False, 0
    while i < len(named):
        arg = named[i]
        if arg == "-e":
            if i + 1 >= len(named):
                return False
            given, i = True, i + 2
            continue
        if arg.startswith("-") and arg not in _GREP_FLAGS:
            return False
        if not arg.startswith("-"):
            plain.append(arg)
        i += 1
    return len(plain) > (0 if given else 1)


# A value a caller didn't hand down (671): the function reads it itself. Told apart from None,
# which is an answer ("no merge base", "git can't say"). A marker, never a cache.
_UNREAD = object()


def _git(root: Path, *args: str) -> str | None:
    """stdout of a git command run in `root`, or None if git is absent or the command fails, its
    error never read, so one naming a path that isn't UTF-8 can't raise (617). While
    `git_memo()` is open, a `keep` command's answer is kept under `(root, args)`, a failure kept
    as one, and any `write` empties the memo before it runs; with none open, git runs every
    time, and on any thread but the main one nothing is served from it or kept in it."""
    memo = _GIT_MEMO if _main_thread() else None
    cls = _git_class(args) if _GIT_MEMO is not None else "pass"
    key = (str(root), args)
    if cls == "keep" and memo is not None and key in memo:
        return memo[key]
    if cls == "write" and _GIT_MEMO is not None:
        _GIT_MEMO.clear()
    try:
        out = subprocess.run(
            ["git", "-C", str(root), *args], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            encoding="utf-8", check=True, env=git_env(),
        )  # fmt: skip
        answer = out.stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        answer = None
    if cls == "keep" and memo is not None:
        memo[key] = answer
    return answer


def _blobs(root: Path, specs: list[str]) -> dict[str, str | None]:
    """Each `<rev>:<path>` spec's text, as `_git(root, "show", spec)` gives it, read in one `git
    cat-file --batch` (672 R5): bytes framed by the size each header gives, decoded strictly, so a
    blob that isn't UTF-8 raises as `_git()` does, then `\\r\\n` and a lone `\\r` read as `\\n`,
    as text mode reads them, and stripped. None for a path or revision that isn't there, or a name
    git finds ambiguous. A spec naming anything but a blob (a tree, which `show` lists), holding a
    newline, or naming the index (`:<path>`) is read through `_git()` itself. While `git_memo()`
    is open each answer is kept under a key of its own per spec, one no `_git()` call makes, so a
    write empties it with the rest, and only the specs not kept yet are asked."""
    memo = _GIT_MEMO if _main_thread() else None
    answers: dict[str, str | None] = {}
    asked: list[str] = []
    for spec in dict.fromkeys(specs):
        if memo is not None and (str(root), ("cat-file", "--batch", spec)) in memo:
            answers[spec] = memo[(str(root), ("cat-file", "--batch", spec))]
        elif "\n" in spec or spec.startswith(":"):
            answers[spec] = _git(root, "show", spec)
        else:
            asked.append(spec)
    if asked:
        for spec, answer in _batch(root, asked).items():
            answers[spec] = _git(root, "show", spec) if answer is _NOT_A_BLOB else answer
            if memo is not None:
                memo[(str(root), ("cat-file", "--batch", spec))] = answers[spec]
    return {spec: answers[spec] for spec in specs}


# `_batch()`'s answer for an object `_blobs()` reads through `show` instead.
_NOT_A_BLOB = object()


def _batch(root: Path, specs: list[str]) -> dict[str, object]:
    """`_blobs()`'s one `cat-file --batch` over `specs`: each one's decoded text, None for none
    there, `_NOT_A_BLOB` for another object; None for every spec when git fails."""
    try:
        out = subprocess.run(
            ["git", "-C", str(root), "cat-file", "--batch"],
            input="".join(f"{s}\n" for s in specs).encode("utf-8"), capture_output=True,
            env=git_env(),
        )  # fmt: skip
    except FileNotFoundError:
        return dict.fromkeys(specs)
    if out.returncode:
        return dict.fromkeys(specs)
    data, at, found = out.stdout, 0, {}
    for spec in specs:
        end = data.find(b"\n", at)
        header = data[at : end if end >= 0 else len(data)].decode("utf-8", "replace")
        at = len(data) if end < 0 else end + 1
        oid, kind, size = (header.rsplit(" ", 2) + ["", "", ""])[:3]
        if not size.isdigit() or not re.fullmatch(r"[0-9a-f]{40,64}", oid):
            found[spec] = None  # `<spec> missing` or `<spec> ambiguous`: no body follows
            continue
        body, at = data[at : at + int(size)], at + int(size) + 1
        if kind != "blob":
            found[spec] = _NOT_A_BLOB
            continue
        found[spec] = body.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n").strip()
    return found


def _git_paths(root: Path, *args: str) -> list[str] | None:
    """The paths a git command run in `root` lists NUL-separated (`args` asks with `-z`), or None
    if git is absent or the command fails. Each is read with `errors="surrogateescape"`, so a name
    that isn't UTF-8 goes back to git, or to the disk, as the bytes it was (593): `_git()`'s
    strict reading would raise on one, and a replaced byte would name a file that doesn't exist.
    Never memoized: a release reads these as its own commands change them."""
    try:
        out = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8",
            errors="surrogateescape", check=True, env=git_env(),
        )  # fmt: skip
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None
    return [p for p in out.stdout.split("\0") if p]


def _json_text(data: object) -> str:
    """`data` as the JSON a command prints: indented, UTF-8 as it is, but a path `_git_paths()`
    read that isn't UTF-8, whose odd bytes are lone surrogates, written as JSON's own `\\udcXX`
    escape, which prints as valid UTF-8 and reads back as the same name (593)."""
    text = json.dumps(data, indent=2, ensure_ascii=False)
    return text.encode("utf-8", "backslashreplace").decode("utf-8")


def _utf8_streams() -> None:
    """Write UTF-8 to stdout and stderr whatever the console's code page, which on Windows has no
    `■` or `→`. A stream that can't be reconfigured (a test's capture) is left as it is."""
    for stream in (sys.stdout, sys.stderr):
        with suppress(AttributeError, ValueError, OSError):
            stream.reconfigure(encoding="utf-8")


def _sh(command: str) -> list[str]:
    """The argv that runs a host's command, or a check's, through `sh -c` on every platform:
    `/bin/sh`, as `shell=True` uses, and on Windows the `sh` on PATH, Git for Windows', never
    `cmd.exe`, so one config means one thing everywhere. Raises OSError when Windows has none.
    `trackers/command.py` keeps a copy, pinned to this one by a test."""
    if os.name != "nt":
        return ["/bin/sh", "-c", command]
    found = shutil.which("sh")
    if found is None:
        raise OSError("no sh on PATH: install Git for Windows, whose sh runs a host's commands")
    return [found, "-c", command]


def host_env(
    env: dict[str, str] | None = None,
    prefix: str | None = None,
    base_prefix: str | None = None,
    platform: str | None = None,
) -> dict[str, str]:
    """A copy of `env` (`os.environ`) for a host's command, without the plugin's own environment
    (332): when this interpreter runs in a virtual environment, as `uv run --script` starts it,
    every `PATH` entry inside that environment's folder (`prefix`, `sys.prefix`) and a
    `VIRTUAL_ENV` naming it are left out, so a bare `python` is the person's. Everything else is
    kept as it was: the other entries in their order, empty ones too, a `VIRTUAL_ENV` naming
    anything else, and every other variable. Paths are compared whole, after `normpath` and
    `normcase` for `platform` (`os.name`), so on Windows in any case or slash direction, and a
    variable's name in any case. Every git call takes it too, through `git_env()` (333), so a
    hook git fires finds the same `python`. `factory.py` and `trackers/command.py` keep copies,
    pinned."""
    out = dict(os.environ if env is None else env)
    prefix = sys.prefix if prefix is None else prefix
    base_prefix = sys.base_prefix if base_prefix is None else base_prefix
    if prefix == base_prefix:
        return out
    flavour = ntpath if (os.name if platform is None else platform) == "nt" else posixpath

    def norm(path: str) -> str:
        return flavour.normcase(flavour.normpath(path))

    own = norm(prefix)
    under = own.rstrip(flavour.sep) + flavour.sep

    def named(name: str) -> list[str]:
        if flavour is ntpath:
            return [k for k in out if k.upper() == name]
        return [name] if name in out else []

    for key in named("VIRTUAL_ENV"):
        if out[key] and norm(out[key]) == own:
            del out[key]
    for key in named("PATH"):
        kept = [
            p
            for p in out[key].split(flavour.pathsep)
            if not p or (norm(p) != own and not norm(p).startswith(under))
        ]
        out[key] = flavour.pathsep.join(kept)
    return out


def git_env(over: dict[str, str] | None = None) -> dict[str, str]:
    """The environment for every git call the scripts make (333): `host_env()`, so a hook git
    fires finds the person's `python`, never the plugin's, with `over` (a call's own
    `GIT_EDITOR`, `GIT_TERMINAL_PROMPT`, `GIT_INDEX_FILE`) laid on top. A new dict each call,
    read then, never cached. `factory.py` keeps a copy, pinned."""
    return {**host_env(), **(over or {})}


def python_found(env: dict[str, str]) -> str:
    """The gate record's `Python:` (332 R9): the first `python`, else `python3`, that `env`'s
    `PATH` finds, or `none on PATH`. What this `PATH` finds first, never proof of what a check ran:
    on Windows, Git's `sh` searches its own translation of it. `factory.py` keeps a copy, pinned."""
    path = next((v for k, v in env.items() if k.upper() == "PATH"), None)
    found = path and (shutil.which("python", path=path) or shutil.which("python3", path=path))
    return found or "none on PATH"


# A checkout's git common dir, by the checkout resolved (385 R9): it never changes while a command
# runs. A failed read is never kept, since `git init` can still make the folder a repo.
_COMMON_DIRS: dict[Path, Path] = {}


def git_common_dir(root: Path) -> Path | None:
    """`root`'s git common dir, absolute, the one place this script asks git for it; None outside
    git. Kept in `_COMMON_DIRS` once read."""
    key = root.resolve()
    if key in _COMMON_DIRS:
        return _COMMON_DIRS[key]
    out = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    if not out:
        return None
    _COMMON_DIRS[key] = Path(out)
    return _COMMON_DIRS[key]


def main_root(root: Path) -> Path:
    """The main checkout, whichever worktree `root` is. Its git dir is the common one, so the
    parent of the common dir (`git_common_dir()`) is the same answer from the main checkout and
    from every worktree. Falls back to `root` outside git, uncached, since `git init` can still
    make it one."""
    common = git_common_dir(root)
    return common.parent if common else root


def ignored_message(home: Path) -> str:
    rel = work_rel(home)
    return (
        f"{rel}/ is gitignored: remove the line that ignores it from .gitignore. A change's "
        "artifacts are committed on its branch, and `git add` skips an ignored folder"
    )


def ignore_reading(
    home: Path, errors: list[str] | None = None
) -> tuple[bool | None, list[dict] | None]:
    """Whether git ignores the change folder in `home`'s checkout, and each of a new change
    folder's paths it would ignore (`folder_ignores()`'s answer with no folder), from one
    `check-ignore` (671 R6); each None when git can't say. The folder is asked with its slash,
    because `check-ignore` only matches a directory pattern against a path it is told is a
    directory, and the folder needn't exist yet."""
    folder = f"{work_rel(home)}/"
    rows = _check_ignore(home, [folder, *_probe_paths(f"{work_rel(home)}/000-probe", [])], errors)
    if rows is None:
        return None, None
    whole = any(r["path"] == folder and not r["pattern"].startswith("!") for r in rows)
    hits = [r for r in rows if r["path"] != folder and not r["pattern"].startswith("!")]
    return whole, hits


def _probe_paths(base: str, found: list[str]) -> list[str]:
    """The paths `folder_ignores()` asks about under folder `base`: `found`, then `PROBE_PATHS`."""
    return list(dict.fromkeys(f"{base}/{rel}" for rel in (*found, *PROBE_PATHS)))


def _check_ignore(home: Path, paths: list[str], errors: list[str] | None) -> list[dict] | None:
    """`git check-ignore -v -z --stdin` in `home` for `paths`, each row it reports as
    `{path, source, line, pattern}`, a negation's included; None when git can't say, its words
    appended to `errors` when given."""
    try:
        done = subprocess.run(
            ["git", "-C", str(home), "check-ignore", "-v", "-z", "--stdin"],
            input="\0".join(paths) + "\0",
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            env=git_env(),
        )
    except FileNotFoundError as e:
        if errors is not None:
            errors.append(str(e))
        return None
    if done.returncode not in (0, 1):
        if errors is not None:
            errors.append(done.stderr.strip() or f"git check-ignore exited {done.returncode}")
        return None
    fields = done.stdout.split("\0")
    rows = [fields[i : i + 4] for i in range(0, len(fields) - 3, 4)]
    return [
        {"path": path, "source": source, "line": line, "pattern": pattern}
        for source, line, pattern, path in rows
    ]


def _ours(rel: str) -> bool:
    """Whether `rel`, a path in a change's folder relative to it, is a file the plugin writes
    there: a top-level name `PROBE_PATHS` holds, or anything under one of its folders, never a
    path with a dotted part (a host's `.DS_Store`, an editor's swap file). Ship asks git about
    these alone, so a host's own ignored file never refuses it (335 R10)."""
    parts = rel.split("/")
    if any(p.startswith(".") for p in parts):
        return False
    probes = [p.split("/") for p in PROBE_PATHS]
    if len(parts) == 1:
        return any(p == parts for p in probes)
    return any(len(p) > 1 and p[0] == parts[0] for p in probes)


def folder_ignores(
    home: Path, folder: Path | None = None, errors: list[str] | None = None
) -> list[dict] | None:
    """Each path of a change's folder git would ignore in `home`'s checkout, as
    `{path, source, line, pattern}` from `git check-ignore -v` (335 R1). With no `folder`,
    `PROBE_PATHS` under a folder no change holds, which is the repo's setup; with one, the
    plugin's files in it (`_ours()`) and `PROBE_PATHS` under it, which is what ship stages and the
    landing amends in later. A negation (`!…`) ignores nothing, and git never reports a tracked
    path, which `git add` stages whatever the rules say (R2). `[]` when nothing is ignored; None
    when git can't say, its words appended to `errors` when given. One git call, no write."""
    if folder is None:
        return ignore_reading(home, errors)[1]
    base = folder.resolve().relative_to(home.resolve()).as_posix()
    files = (p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file())
    rows = _check_ignore(home, _probe_paths(base, [rel for rel in files if _ours(rel)]), errors)
    return None if rows is None else [r for r in rows if not r["pattern"].startswith("!")]


def ignores_message(hits: list[dict], every: bool = False) -> str:
    """`folder_ignores()`'s hits as one sentence (335): each rule once, by its file, line and
    pattern, with the first path it catches (`every`: each one, as ship's refusal names real
    files), then the fix. What `new`, `config`, `vet` and `readiness` say alike."""
    rules: dict[tuple[str, str, str], list[str]] = {}
    for h in hits:
        rules.setdefault((h["source"], h["line"], h["pattern"]), []).append(h["path"])
    said = []
    for (source, line, pattern), paths in rules.items():
        caught = ", ".join(paths) if every else paths[0]
        more = f" and {len(paths) - 1} more" if len(paths) > 1 and not every else ""
        said.append(f"{source}:{line} `{pattern}` ignores {caught}{more}")
    return (
        f"{'; '.join(said)}: remove or narrow that line. A change's records are committed on its "
        "branch, and `git add` skips an ignored file"
    )


def _used(root: Path, listed=_UNREAD) -> list[tuple[str, str]]:
    """(id, slug) of every change any checkout holds (`change_dirs`): what `new` checks a slug
    against, and one of what `next_id` counts."""
    return [m.groups() for p in change_dirs(root, listed) if (m := DIR_RE.match(p.name))]


def slugify(text: str) -> str:
    """kebab-case ASCII slug. Mirrors the host-repo convention `NNN-slug`."""
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return re.sub(r"-{2,}", "-", text)


# The change folder, relative to a checkout's root. `.sdlc/work`, beside the rest of what the
# plugin keeps, so adopting it adds no top-level folder.
WORK = ".sdlc/work"
# Where it was before 1.4.0, as history still holds it. Only readers of history name it, for
# good: a repo's changes from before the move keep their numbers and their `Close` commits.
HISTORY_WORK = "work"
# A path in a change's diff that is a change's own folder, under either name: history keeps both.
CHANGE_FOLDERS = (f"{WORK}/", f"{HISTORY_WORK}/")


def work_rel(root: Path) -> str:
    """The change folder of `root`'s repo, relative to a checkout's root: `WORK`. Every path to it,
    on disk and in git, is built from this, so nothing names the folder twice."""
    return WORK


def work_dir(root: Path) -> Path:
    return root / work_rel(root)


def checkout_of(folder: Path) -> Path:
    """The checkout a change folder `<checkout>/<WORK or HISTORY_WORK>/NNN-slug` sits in, read from
    its path alone, so it holds outside git too, and for a path history or a transcript holds."""
    parent = folder.parent
    if parent.name == Path(WORK).name and parent.parent.name == Path(WORK).parent.name:
        return parent.parent.parent
    return parent.parent


def _number(name: str) -> int:
    m = DIR_RE.match(name)
    return int(m.group(1)) if m else -1


def names_change(name: str, ident: str) -> bool:
    """Whether `ident`, as a human types it, names the change folder or branch `name`: `42`,
    `042`, `042-slug` and `042-slug` all name `042-slug`."""
    if ident.isdigit():
        return _number(name) == int(ident)
    return name == ident or name.startswith(f"{ident}-")


# The last id handed out, as the bare number, in `.sdlc/last-id`. "Last", not "next": the meaning
# is in the name, so nobody has to guess which side of the off-by-one the file is on. It is
# committed, so a fresh clone carries on from it, and removing a change's folder from
# `.sdlc/work/` (which close does once it is archived) can't reset the numbering. `new --worktree`
# writes it in the change's own worktree, so the bump reaches main with the change's commit: the
# main checkout is never left dirty, which close would refuse.
LAST_ID = "last-id"


def last_id_path(home: Path) -> Path:
    return state_path(home, LAST_ID)


def change_dirs(root: Path, listed=_UNREAD) -> list[Path]:
    """Every change folder this checkout can see: its own `.sdlc/work/`, the main checkout's, and
    each change worktree's own folder, `.sdlc/work/<branch>/`, one stopped mid-rebase included
    (`_change_trees()`). Only that one from a worktree: it also holds whatever `main` had when it
    was made, and those copies would read as the same change twice. A name found twice counts
    once, the copy on its own branch winning. Skips non-conforming names. `listed` is
    `_checkouts()`'s, when the caller holds it."""
    found: dict[str, Path] = {}
    for base in (work_dir(main_root(root)), work_dir(root)):
        if base.is_dir():
            found |= {p.name: p for p in base.iterdir() if p.is_dir() and DIR_RE.match(p.name)}
    for tree, branch in _change_trees(root, listed):
        own = work_dir(tree) / branch
        if own.is_dir():
            found[branch] = own
    # By number, not by name: "1203-x" sorts before "142-y" as text.
    return sorted(found.values(), key=lambda p: (_number(p.name), p.name))


def _shown(path: Path, root: Path) -> str:
    """`path` relative to `root` when it is inside it, else absolute: a sibling worktree's."""
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return str(path)


# `load_change()`'s product doc when the caller hasn't read it: None is a real answer (no doc).
_READ = object()


def load_change(
    path: Path, root: Path, project: dict[str, dict] | None = None, product: object = _READ
) -> dict:
    """One change folder as a record. `errors` collects anything malformed rather than raising —
    a broken intent should show up in the report, not crash it."""
    m = DIR_RE.match(path.name)
    rec: dict = {
        "id": m.group(1),
        "slug": m.group(2),
        "dir": _shown(path, root),
        "tier": None,
        "stage": None,
        "created": "",
        "updated": "",
        "title": "",
        "idea": "",
        "ideas": [],
        "impact": "",
        "artifacts": sorted(p.name for p in path.glob("*.md")),
        "open_questions": 0,
        "depends_on": [],
        "reworks": [],
        "fields": {},
        "serves": None,
        "origin": None,
        "fixes": [],
        "closes": [],
        "proposed": [],
        "errors": [],
    }
    intent = path / "intent.md"
    if not intent.is_file():
        rec["errors"].append("no intent.md")
        return rec
    try:
        post = frontmatter.load(intent)
    except Exception as e:  # malformed YAML
        rec["errors"].append(f"intent.md frontmatter won't parse: {e}")
        return rec

    tier = post.get("tier")
    if tier not in TIER_ARTIFACTS:
        rec["errors"].append(f"tier must be 1 or 2, got {tier!r}")
    else:
        rec["tier"] = int(tier)

    stage = str(post.get("stage") or "")
    if stage not in STAGES:
        rec["errors"].append(f"stage must be one of {'|'.join(STAGES)}, got {stage!r}")
    else:
        rec["stage"] = stage

    for field in ("created", "updated"):
        rec[field] = str(post.get(field) or "")
        if not rec[field]:
            rec["errors"].append(f"missing {field}:")

    rec["ideas"] = intent_ideas(intent.read_text(encoding="utf-8"))
    rec["idea"] = (rec["ideas"] or [""])[0]
    # Empty until /sdlc:ship settles it.
    rec["impact"] = run_records.impact_now(str(post.get("impact") or ""))
    if rec["impact"] and rec["impact"] not in IMPACTS:
        rec["errors"].append(f"impact must be one of {'|'.join(IMPACTS)}, got {rec['impact']!r}")
    for line in (post.content or "").splitlines():
        if line.startswith("# "):
            rec["title"] = line[2:].strip()
            break
    rec["open_questions"] = open_questions(post.content or "")
    # The changes this one waits on, by id; a tracker mirrors them (GitHub: blocked-by).
    for dep in depends_on(intent.read_text(encoding="utf-8")):
        n = int(dep) if dep.isdigit() else None
        if n is None:
            rec["errors"].append(f"depends_on: {dep!r} isn't a change id")
        elif n == int(m.group(1)):
            rec["errors"].append("depends_on names this change itself")
        else:
            rec["depends_on"].append(n)
    # The earlier changes this one fixes, by id: the rework retro counts. Kept as written, since
    # one may be closed, dropped or open, which `vet` settles against history.
    for ident in reworks(intent.read_text(encoding="utf-8")):
        if not ident.isdigit():
            rec["errors"].append(f"reworks: {ident!r} isn't a change id")
        elif int(ident) == int(m.group(1)):
            rec["errors"].append("reworks names this change itself")
        else:
            rec["reworks"].append(ident)
    # The issue fields the project doc turns on, set here and mirrored by the tracker. Checked
    # offline only: a fixed list can be, a tracker's or a command's can't without the network.
    text = intent.read_text(encoding="utf-8")
    if project is None:
        project = project_doc(root, load_config(root)[0])[0]
    for name in PROJECT_FIELDS:
        values = frontmatter_list(text, name)
        if values is None:
            continue
        rec["fields"][name] = values
        field = project.get(name)
        if field is None:
            rec["errors"].append(f"{name}: set, but the project doc doesn't turn it on")
            continue
        if name in SINGLE_FIELDS and len(values) > 1:
            rec["errors"].append(f"{name}: one value, got {len(values)}")
        for value in values if field["lookup"] == "list" else []:
            if value not in field["values"]:
                rec["errors"].append(f"{name}: {value!r} isn't one the project doc lists")
    # The direction doc's proposed intents this change opens (`I3`), as text (341 R4).
    rec["proposed"] = frontmatter_list(text, "proposed") or []
    if product is _READ:
        checkout = checkout_of(path)
        product = product_doc(checkout, load_config(checkout)[0])
    rec["serves"] = serves_of(text)
    rec["errors"] += serves_errors(rec["serves"], product)
    # Where its finding came from: one of `ORIGINS`, or unknown with no line.
    origin = frontmatter_list(text, "origin") or []
    if len(origin) > 1:
        rec["errors"].append(f"origin: one value, got {len(origin)}")
    elif origin and origin[0] not in ORIGINS:
        rec["errors"].append(f"origin: must be one of {'|'.join(ORIGINS)}, got {origin[0]!r}")
    elif origin:
        rec["origin"] = origin[0]
    # Who opened it with no person's yes: `autopilot` alone (216 R12), which the factory's autopilot
    # stamps by line; any other value is an error, never read as the person's.
    opened_by = frontmatter_list(text, "opened_by") or []
    if opened_by and opened_by != list(OPENED_BY):
        rec["errors"].append(f"opened_by: must be {'|'.join(OPENED_BY)}, got {opened_by!r}")
    rec["opened_by"] = opened_by[0] if opened_by == list(OPENED_BY) else None
    # The bugs a change fixes, by id, each an open `[bug]` in its own checkout's register until
    # close removes it in the `Close` commit.
    rec["fixes"] = frontmatter_list(text, "fixes") or []
    if rec["fixes"] and rec["stage"] not in ("shipped", "dropped"):
        open_bugs = {e["id"] for e in inbox_entries(checkout_of(path)) if is_bug(e)}
        for f in rec["fixes"]:
            if not ENTRY_ID_RE.match(f):
                rec["errors"].append(f"fixes: {f!r} isn't an id: name each bug by its YYYY-MM-DD-n")
            elif f not in open_bugs:
                rec["errors"].append(
                    f"fixes: {f!r} isn't a [bug] in "
                    f"{work_rel(root)}/{register_path(path.parent).name}"
                )
    # The tracker issues the change closes when it lands, whatever their kind, by number: those
    # triage attached to it, and those its seed or bug carried on an `Issue:` line.
    for value in frontmatter_list(text, "closes") or []:
        if not value.isdigit():
            rec["errors"].append(f"closes: {value!r} isn't an issue number: write it bare, `12`")
        elif int(value) == int(m.group(1)):
            rec["errors"].append("closes: names this change's own issue")
        else:
            rec["closes"].append(int(value))
    return rec


def serves_of(text: str) -> list[str] | None:
    """The outcomes an intent's `serves:` line names, or None when it names nothing: no line, an
    empty list (`serves: []`) or a bare `serves:` (447). The one reader of the line, so every
    caller sees one shape; `none` alone records the person's "no outcome"."""
    return frontmatter_list(text, "serves") or None


def serves_errors(serves: list[str] | None, product: dict | None) -> list[str]:
    """What's wrong with an intent's `serves:` line, as `serves_of()` reads it. With a product
    doc, a line names the outcomes the change serves, or `none`; a change with no line reads as
    serving no outcome, as the factory's build question words it (410), and `retro` keeps it
    apart, in `unlinked`. An outcome the doc has struck isn't one: a retrospective on main can
    strike what an open change still serves, and `retro` lists those instead."""
    if product is None:
        return ["serves: set, but there is no product doc"] if serves is not None else []
    if serves is None:
        return []
    if "none" in serves:
        return ["serves: none can't be mixed with outcomes"] if len(serves) > 1 else []
    known = {i["id"] for i in product["items"]}
    return [f"serves: {s!r} isn't an outcome in the product doc" for s in serves if s not in known]


# The output checks (428): what a step that publishes or commits a change (`sync`, `ship`,
# `close`) or the register (`inbox-commit`) refuses, whoever wrote it. Each gap names the skill
# step that supplies it, as (skill, its step's heading, words of that step), which
# `tests/test_output_checks.py` finds in the skill's SKILL.md, so a renamed step fails the gate.
GAP_STEPS = {
    "origin": ("intent", "Step 1 — Interview", "Where it came from"),
    "serves": ("intent", "Step 1 — Interview", "What it serves"),
    "problem": ("intent", "Step 1 — Interview", "**Problem**"),
    "outcome": ("intent", "Step 1 — Interview", "**Outcome**"),
    "approach": ("intent", "Step 3 — Draft and show it", "**Approach**"),
    "intent scaffold": ("intent", "Step 5 — Create it", "replace the template body"),
    "spec": ("spec", "Step 5 — Write it", "with the approved content"),
    "requirements": ("spec", "Step 3 — Draft and show it", "**Requirements**"),
    "plan": ("spec", "Step 6 — Report and hand over to plan mode", "plan mode"),
    "idea": ("idea", "Step 3 — Draft and show it", "[idea]"),
    "bug": ("bug", "Step 3 — Draft and show it", "Severity:"),
    "nit": ("ship", "Step 4 — Present findings and the draft commit", "Raised by:"),
}
GAP_AT = ("sync", "ship", "vet")


def gap_step(field: str) -> str:
    """The skill step that supplies `field`, as a refusal names it."""
    skill, step, words = GAP_STEPS[field]
    return f"/sdlc:{skill} {step} ({words.strip('*')})"


def _has_heading(text: str, heading: str) -> bool:
    return any(line.rstrip() == heading for line in text.splitlines())


def _body(text: str) -> str:
    """`text` past its frontmatter, when it has one."""
    if text.startswith("---\n") and (end := text.find("\n---", 4)) != -1:
        return text[end + 4 :]
    return text


def prompt_lines(template: str) -> set[str]:
    """Each line of a template's body, stripped, that holds part of a `<…>` prompt: what a draft
    that kept scaffold text still has, line for line."""
    body = _body(template)
    lines = body.split("\n")
    starts = [0]
    for line in lines:
        starts.append(starts[-1] + len(line) + 1)
    found: set[str] = set()
    for m in re.finditer(r"<[^<>]+>", body):
        for i, line in enumerate(lines):
            if starts[i] < m.end() and starts[i + 1] > m.start() and line.strip():
                found.add(line.strip())
    return found


def _scaffold_left(text: str, root: Path, name: str) -> list[str]:
    """The lines of `text` that are a line of `name`'s resolved template prompt, word for word. One
    inside a fenced code block is an example, not a prompt, so fences are skipped, as
    `is_unfilled()` skips them (545)."""
    try:
        template = template_path(root, name)[0].read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return []
    prompts = prompt_lines(template)
    found, fenced = [], False
    for line in _body(text).splitlines():
        if FENCE_RE.match(line):
            fenced = not fenced
        elif not fenced and line.strip() in prompts:
            found.append(line.strip())
    return found


def _gap_line(line: str, n: int = 60) -> str:
    return line if len(line) <= n else line[:n] + "…"


def _gap(file: str, field: str, detail: str) -> dict:
    return {"file": file, "field": field, "detail": detail, "step": gap_step(field)}


def artifact_gaps(path: Path, home: Path, at: str) -> list[dict]:
    """What change folder `path` lacks that its skills write, each a gap naming the skill step
    that supplies it (`GAP_STEPS`): the intent's `origin:` and `serves:` (with a product doc in
    the change's checkout), its Problem, Outcome and a Tier 1's Approach, and no template prompt
    line left; a Tier 2's spec, owed from `SPEC_REQUIRED_FROM` or at `ship` (filled, no prompt
    line, a numbered requirement), and its plan, filled, where `run_records.plan_owed()` says
    it is owed (from `PLAN_REQUIRED_FROM` or at `ship`, by a build done by hand). `at` is `sync`,
    `ship` or `vet`: it decides only whether the spec and plan are owed whatever the stage.
    Writes nothing."""
    gaps: list[dict] = []
    intent = path / "intent.md"
    try:
        text = intent.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return [_gap("intent.md", "intent scaffold", "intent.md can't be read")]
    checkout = checkout_of(path)
    origin = frontmatter_list(text, "origin")
    if not origin:
        gaps.append(_gap("intent.md", "origin", "origin: missing"))
    elif len(origin) > 1 or origin[0] not in ORIGINS:
        detail = f"origin: must be one of {'|'.join(ORIGINS)}, got {', '.join(origin)!r}"
        gaps.append(_gap("intent.md", "origin", detail))
    product = product_doc(checkout, load_config(checkout)[0])
    serves = serves_of(text)
    if product is not None and serves is None:
        gaps.append(_gap("intent.md", "serves", "serves: missing, and the repo has a product doc"))
    for err in serves_errors(serves, product):
        gaps.append(_gap("intent.md", "serves", err))
    tier = (frontmatter_list(text, "tier") or [""])[0]
    stage = (frontmatter_list(text, "stage") or [""])[0]
    sections = [("problem", "## Problem"), ("outcome", "## Outcome")]
    sections += [("approach", "## Approach")] if tier == "1" else []
    for field, heading in sections:
        if not _has_heading(text, heading):
            gaps.append(_gap("intent.md", field, f"no `{heading}` section"))
        elif not _section(_body(text), heading[3:]):
            gaps.append(_gap("intent.md", field, f"`{heading}` is empty"))
    for line in _scaffold_left(text, checkout, "intent.md"):
        gaps.append(
            _gap("intent.md", "intent scaffold", f"template text left: `{_gap_line(line)}`")
        )
    if tier != "2":
        return gaps
    if at == "ship" or stage in SPEC_REQUIRED_FROM:
        spec = path / "spec.md"
        spec_text = spec.read_text(encoding="utf-8") if spec.is_file() else None
        if spec_text is None:
            gaps.append(_gap("spec.md", "spec", "no spec.md"))
        elif is_unfilled(spec):
            gaps.append(_gap("spec.md", "spec", "spec.md is still the template"))
        else:
            for line in _scaffold_left(spec_text, checkout, "spec.md"):
                gaps.append(_gap("spec.md", "spec", f"template text left: `{_gap_line(line)}`"))
            if not metrics.requirements(spec_text):
                detail = "`## Requirements` holds no numbered requirement"
                gaps.append(_gap("spec.md", "requirements", detail))
    if run_records.plan_owed(path, stage, at == "ship"):
        plan = path / "plan.md"
        if not plan.is_file():
            gaps.append(_gap("plan.md", "plan", "no plan.md"))
        elif is_unfilled(plan):
            gaps.append(_gap("plan.md", "plan", "plan.md is still the template"))
    return gaps


def gap_lines(path: Path, gaps: list[dict]) -> str:
    """The refusal for `gaps`: one `⚠` line each, then what a model that wrote it should do."""
    lines = [f"⚠  {path.name}/{g['file']}: {g['detail']}. {g['step']} supplies it." for g in gaps]
    lines.append(
        "   Fix each and re-run; if you wrote it yourself rather than through the skill, ask the "
        "person to start the skill named."
    )
    return "\n".join(lines)


def _outside_quotes(text: str, stop: str) -> list[int]:
    """Where `stop` occurs in `text` outside single or double quotes."""
    found, quote = [], ""
    for i, ch in enumerate(text):
        if quote:
            quote = "" if ch == quote else quote
        elif ch in "\"'":
            quote = ch
        elif text.startswith(stop, i):
            found.append(i)
    return found


def _value(text: str) -> str:
    """One frontmatter value: a trailing ` #` comment dropped, then its quotes."""
    cut = _outside_quotes(text, " #")
    text = (text[: cut[0]] if cut else text).strip()
    return text[1:-1] if len(text) > 1 and text[0] == text[-1] and text[0] in "\"'" else text


def _frontmatter_entry(text: str, key: str) -> tuple[bool, list[str]] | None:
    """(written as a list, its items) for `key:` in `text`'s frontmatter, or None when absent.
    A flow list `[a, "b c"]`, a scalar, or a block list of `- ` lines."""
    if not text.startswith("---\n") or (end := text.find("\n---", 4)) == -1:
        return None
    lines = text[4:end].splitlines()
    for i, line in enumerate(lines):
        if not line.startswith(f"{key}:"):
            continue
        rest = line[len(key) + 1 :]
        cut = _outside_quotes(rest, " #")
        rest = (rest[: cut[0]] if cut else rest).strip()
        if rest.startswith("["):
            inner = rest[1 : rest.rfind("]")] if "]" in rest else rest[1:]
            bounds = [-1, *_outside_quotes(inner, ","), len(inner)]
            parts = [_value(inner[a + 1 : b]) for a, b in zip(bounds, bounds[1:], strict=False)]
            return True, [p for p in parts if p]
        if rest:
            return False, [_value(rest)]
        items = []
        for following in lines[i + 1 :]:
            m = re.match(r"\s*-\s*(.*)$", following)
            if not m:
                break
            if value := _value(m.group(1)):
                items.append(value)
        return bool(items), items
    return None


def frontmatter_list(text: str, key: str) -> list[str] | None:
    """The values on a frontmatter line, as written; None when the key is absent. Read as text,
    not through YAML, which takes a padded id for octal (`012` is 10) and a version for a float
    (`1.10` is 1.1): the plugin's own keys are ids and names, never numbers."""
    entry = _frontmatter_entry(text, key)
    return None if entry is None else entry[1]


def depends_on(text: str) -> list[str]:
    """The ids on an intent's `depends_on:` line: `[003, 012]`, `003`, or a block list."""
    return frontmatter_list(text, "depends_on") or []


def reworks(text: str) -> list[str]:
    """The ids on an intent's `reworks:` line, the earlier changes it fixes, read as
    `depends_on:` is."""
    return frontmatter_list(text, "reworks") or []


def open_questions(body: str) -> int:
    """Bullets under `## Open questions` that aren't struck through. Closing a question means
    striking it and saying how it went (`- ~~Question?~~ Resolved: ...`), as the intent template
    prompts, so one closed in prose alone still counts: read the number as a ceiling."""
    count, inside = 0, False
    for line in body.splitlines():
        if line.startswith("## "):
            inside = line.startswith("## Open questions")
        elif inside and line.startswith("- ") and not line.startswith("- ~~"):
            count += 1
    return count


def is_unfilled(path: Path) -> bool:
    """True if this artifact is still mostly the scaffold it was created from, by
    `unfilled_text()`'s rule; False for a file that won't read."""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return False
    return unfilled_text(text, path.name)


def unfilled_text(text: str, name: str) -> bool:
    """True if `text`, an artifact named `name`, is still mostly its scaffold: the one rule, which
    `is_unfilled()` reads a file by and close a branch's blob by (597). A prompt line inside a
    fenced code block is an example, not a prompt, so fences are skipped, as `open_items()` skips
    them; but not in `checks.md`, whose fence is the check itself and holds a prompt until it's
    written."""
    prompts, fenced = 0, False
    for line in text.splitlines():
        if FENCE_RE.match(line):
            fenced = not fenced
        elif PROMPT_RE.match(line) and (not fenced or name == CHECKS):
            prompts += 1
    return prompts >= UNFILLED_THRESHOLD


def shown_artifacts(folder: Path, names: list[str]) -> tuple[list[str], list[str]]:
    """The artifacts change folder `folder` holds, of `names`, and those still the template, as
    `status` and the board show them: a `plan.md` still the template that the change's build
    doesn't owe (`run_records.plan_owed()`, at any stage) is left out of both (597)."""
    unfilled = [n for n in names if is_unfilled(folder / n)]
    if "plan.md" in unfilled and not run_records.plan_owed(folder, None, True):
        return [n for n in names if n != "plan.md"], [n for n in unfilled if n != "plan.md"]
    return names, unfilled


def open_items(folder: Path) -> list[dict]:
    """The unticked `- [ ]` lines in a change's notes.md, with their line numbers. A marker inside
    a fenced code block is an example of the convention, not an item, so fences are skipped."""
    path = folder / "notes.md"
    if not path.is_file():
        return []
    out, fenced = [], False
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if FENCE_RE.match(line):
            fenced = not fenced
            continue
        m = None if fenced else OPEN_ITEM_RE.match(line)
        if m:
            out.append({"file": "notes.md", "line": n, "text": m.group(1)})
    return out


# A change's acceptance checks: each `## ` section of its checks.md, holding one `sh` block that
# exits 0 while the outcome holds. `accept` runs them; it has no allow rule, so a person always
# sees the commands and answers a prompt before they run.
CHECKS = "checks.md"
SH_FENCE_RE = re.compile(r"^\s*(```|~~~)\s*sh\s*$")
CHECK_OUTPUT_LINES = 40
# A check's own time limit, a line of its section outside any fence, over the repo's `[checks]
# timeout` and within the same range (529).
CHECK_LIMIT_RE = re.compile(r"^Timeout:\s*(.*?)\s*$")
CHECK_LIMIT_RULE = (
    f"`Timeout:` must be a whole number of seconds from {INT_MIN['timeout']} to "
    f"{INT_MAX['timeout']}"
)
# A check naming `merge-base` as a word compares against the merge base, which takes in the
# change below once a landing train stacks this one (511): warned, never refused.
MERGE_BASE_RE = re.compile(r"(?<![\w-])merge-base(?![\w-])")
MERGE_BASE_WARNING = (
    "names git merge-base, which takes in the changes below it once a landing train stacks the "
    'change, so it can fail as stacked: compare against "$SDLC_BASE", the commit the change\'s '
    "own work sits on"
)
# A check grepping a phrase in a doc line by line fails on a rewrap, or, negated, can't fail
# (605): warned, never refused.
PHRASE_GREP_WARNING = (
    "greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't "
    "fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"
)
# A `grep` option taking the next word as its value, so it is never read as a pattern or a file.
GREP_VALUE_OPTIONS = {"-e", "-f", "-m", "-A", "-B", "-C", "-d", "-D", "--regexp", "--file",
                      "--max-count", "--context", "--before-context",
                      "--after-context"}  # fmt: skip
SHELL_SEPARATORS = {"&&", "||", ";", "&", "(", ")", "{", "}"}


def _greps_a_phrase(command: str) -> bool:
    """Whether an `sh` block greps a phrase (a pattern holding whitespace between two words) in a
    `.md` file line by line: the grep names the file or reads it by `<`, or reads a pipe some
    earlier stage fed the file, with no `tr` of whitespace or newlines between. A heuristic for a
    warning (605): a line shell can't split is passed over, never guessed at."""
    text = re.sub(r"\\\n", " ", command)
    for line in text.splitlines():
        lexer = shlex.shlex(line, posix=True, punctuation_chars=True)
        lexer.whitespace_split = True
        try:
            tokens = list(lexer)
        except ValueError:
            continue
        pipelines: list[list[list[str]]] = [[[]]]
        for token in tokens:
            if token in SHELL_SEPARATORS:
                pipelines.append([[]])
            elif token == "|":
                pipelines[-1].append([])
            else:
                pipelines[-1][-1].append(token)
        if any(_pipeline_greps_a_phrase(p) for p in pipelines):
            return True
    return False


def _pipeline_greps_a_phrase(stages: list[list[str]]) -> bool:
    """`_greps_a_phrase()` for one pipeline, its stages in order: `fed` while the pipe carries a
    doc's lines as they are, until a `tr` joins them."""
    fed = False
    for stage in stages:
        words = [w for w in stage if w != "!" and not re.match(r"^\w+=", w)]
        if words and words[0] == "git":  # `git grep`
            words = words[1:]
        if not words:
            continue
        if words[0] in {"tr", "echo", "printf"}:  # joins the lines, or names a file unread
            fed = False
            continue
        if words[0] in {"grep", "egrep", "fgrep"}:
            files = _grep_phrase_files(words[1:])
            if files is not None and (any(_is_doc(f) for f in files) or (fed and not files)):
                return True
        fed = fed or any(_is_doc(w) for i, w in enumerate(words) if words[i - 1 : i] != [">"])
    return False


def _is_doc(word: str) -> bool:
    return word.lower().endswith(".md")


def _grep_phrase_files(args: list[str]) -> list[str] | None:
    """The files a `grep` reads (a `<` redirect's included), when its pattern holds a phrase,
    else None."""
    patterns: list[str] = []
    rest: list[str] = []
    ended = False
    i = 0
    while i < len(args):
        word = args[i]
        if word == "<" and i + 1 < len(args):
            rest.append(args[i + 1])
            i += 2
            continue
        if word in {">", ">>", "2>"}:
            i += 2
            continue
        if not ended and word == "--":
            ended = True
        elif not ended and word.startswith("--regexp="):
            patterns.append(word.split("=", 1)[1])
        elif not ended and word in GREP_VALUE_OPTIONS:
            if word in {"-e", "--regexp"} and i + 1 < len(args):
                patterns.append(args[i + 1])
            i += 1
        elif not ended and re.match(r"^-[A-Za-z]*e$", word) and len(word) > 2:
            patterns.append(args[i + 1] if i + 1 < len(args) else "")
            i += 1
        elif not ended and word.startswith("-") and word != "-":
            pass
        else:
            rest.append(word)
        i += 1
    if not patterns and rest:
        patterns, rest = [rest[0]], rest[1:]
    if not any(re.search(r"\S\s+\S", p) for p in patterns):
        return None
    return rest


def acceptance(folder: Path) -> dict:
    """A change's acceptance checks, in file order, what's wrong with its checks.md, and the
    `warnings`, one for each check naming `merge-base` (`MERGE_BASE_RE`) or grepping a phrase in a
    doc line by line (`_greps_a_phrase()`), both said in one line, which never refuse.
    A check whose section sets its own limit holds it as `timeout`; `_limited()` fills in the
    rest. Never raises: an unreadable or malformed file is a problem, and a section with one is
    left out."""
    path = folder / CHECKS
    out: dict = {"path": CHECKS, "exists": path.is_file(), "checks": [], "problems": [],
                 "warnings": []}  # fmt: skip
    if not out["exists"]:
        return out
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        out["problems"].append(f"{CHECKS} can't be read: {e}")
        return out
    if is_unfilled(path):
        out["problems"].append(f"{CHECKS} is still the template: fill it or delete it")
        return out
    sections: list[tuple[str | None, list[str], list[str]]] = [(None, [], [])]
    fence: list[str] | None = None
    sh = False
    for line in text.splitlines():
        if FENCE_RE.match(line):
            if fence is None:
                fence, sh = [], bool(SH_FENCE_RE.match(line))
            else:
                if sh:
                    sections[-1][1].append("\n".join(fence))
                fence = None
            continue
        if fence is not None:
            fence.append(line)
        elif line.startswith("## "):
            sections.append((line[3:].strip(), [], []))
        elif m := CHECK_LIMIT_RE.match(line):
            sections[-1][2].append(m.group(1))
    if fence is not None:
        out["problems"].append(f"{CHECKS}: a fenced block is never closed")
        return out
    seen: set[str] = set()
    for name, blocks, limits in sections:
        if name is None:
            if blocks:
                out["problems"].append(f"{CHECKS}: an `sh` block above the first `## ` check")
            continue
        wrong = []
        if name in seen:
            wrong.append("its name is used twice")
        if len(blocks) != 1:
            wrong.append(f"holds {len(blocks)} `sh` blocks, not one")
        limit = _check_limit(limits[0]) if limits else None
        if len(limits) > 1:
            wrong.append(f"holds {len(limits)} `Timeout:` lines, not one: {CHECK_LIMIT_RULE}")
        elif limits and limit is None:
            wrong.append(CHECK_LIMIT_RULE)
        seen.add(name)
        if wrong:
            out["problems"] += [f"{CHECKS}: ## {name}: {w}" for w in wrong]
            continue
        own = {} if limit is None else {"timeout": limit}
        out["checks"].append({"name": name, "command": blocks[0], **own})
        shapes = ((MERGE_BASE_WARNING, MERGE_BASE_RE.search(blocks[0])),
                  (PHRASE_GREP_WARNING, _greps_a_phrase(blocks[0])))  # fmt: skip
        said = [w for w, hit in shapes if hit]
        if said:
            out["warnings"].append(f"{CHECKS}: ## {name}: {'; it also '.join(said)}")
    return out


def _check_limit(text: str) -> int | None:
    """The seconds a `Timeout:` line asks for, or None when it isn't a whole number in the range
    `[checks] timeout` may hold: the limit can be raised, never turned off."""
    if not re.fullmatch(r"[0-9]{1,9}", text):
        return None
    seconds = int(text)
    return seconds if INT_MIN["timeout"] <= seconds <= INT_MAX["timeout"] else None


def _limited(root: Path, path: Path) -> dict:
    """`acceptance()` with each check's `timeout`, the seconds that apply to it, and
    `timeout_set`, whether its own line set it. The rest take `[checks] timeout` from the base
    branch's committed config (`_config_at()`), as the gate takes its command, so a change can't
    raise the default it is judged under; the shipped default with no base or one that won't
    parse."""
    found = acceptance(path)
    home = main_root(root)
    trunk = load_config(home)[0]["git"]["base"]
    cfg = (_config_at(home, f"refs/heads/{trunk}") if trunk else None) or CONFIG_KEYS
    default = cfg["checks"]["timeout"]
    found["checks"] = [
        {**c, "timeout": c.get("timeout", default), "timeout_set": "timeout" in c}
        for c in found["checks"]
    ]
    return found


# A change's review findings: each `## F<n>. [rank] [pass] title` section of its findings.md, which
# /sdlc:ship writes after every review, a run that stops included, and commits with the change.
# Each holds `Evidence:`, `Class:`, `Disposition:` and, for a dismissal, `Reason:` lines. `ship`
# refuses while one is still `open`; the `Sdlc-Findings` trailer is counted from the file.
FINDINGS = "findings.md"
FINDING_RE = re.compile(r"^##\s+F(\d+)\.\s*\[([^\]]+)\]\s*\[([^\]]+)\]\s*(.+)$")
FINDING_RANKS = {"important": "important", "nit": "nit", "pre-existing": "preexisting"}
FINDING_PASSES = ("correctness", "contract", "cost", "context")
DISMISSALS = ("wrong", "intentional", "minor")
# `fix` is proposed for fixing before the commit, with a `Fix:` line saying the change; like `open`
# it can't be committed, so the trailer counts only the dispositions a landed change can hold.
COUNTED = ("fixed", "recorded", *DISMISSALS)
DISPOSITIONS = ("open", "fix", *COUNTED)
FINDING_KEYS = ("Evidence", "Class", "Disposition", "Reason", "By", "Fix")
# A deep diff's findings.md says, in its note, whether the fresh-context review ran.
FRESH_RE = re.compile(r"^>?\s*Fresh review:\s*(ran|skipped)\b,?\s*(.*)$")
# And, in this plugin's repo, whether a diff that reaches a skill with cases ran them.
CASES_RE = re.compile(r"^>?\s*Skill evals:\s*(ran|skipped)\b,?\s*(.*)$")
# And, for each of ship's passes that applies (`_passes_report()`), whether it ran: `ui` is said
# as two lines, the UI and the UX review.
SECURITY_RE = re.compile(r"^>?\s*Security review:\s*(ran|skipped)\b,?\s*(.*)$")
BEHAVIOUR_RE = re.compile(r"^>?\s*Behaviour check:\s*(ran|skipped)\b,?\s*(.*)$")
UI_RE = re.compile(r"^>?\s*UI review:\s*(ran|skipped)\b,?\s*(.*)$")
UX_RE = re.compile(r"^>?\s*UX review:\s*(ran|skipped)\b,?\s*(.*)$")
DOCS_RE = re.compile(r"^>?\s*Docs review:\s*(ran|skipped)\b,?\s*(.*)$")
PASS_LINES = {"security": SECURITY_RE, "behaviour": BEHAVIOUR_RE, "ui": UI_RE, "ux": UX_RE,
              "docs": DOCS_RE}  # fmt: skip
# The behaviour check's evidence, the file's last section: each `$ <command>` line, then the tail
# of its output. Read as evidence, never as a finding; no `exit:` line is owed or read (305).
EVIDENCE_HEADING = "## Evidence"
# Who raised a finding, when it wasn't ship's own passes: `By: fresh`, the fresh-context reviewer
# a deep diff gets (`agents/reviewer.md`); one of ship's own further passes (`SHIP_PASSES`: its
# security, docs, ui and ux agents, and the behaviour check it runs itself), prefixed so it never
# reads as the factory role of the same word; or a factory reviewer, whose findings `factory.py
# carry` writes. `AGENT_ROLES` is a copy of `factory.py`'s `REVIEWERS`, pinned by a test.
SHIP_PASSES = ("ship-security", "ship-behaviour", "ship-ui", "ship-ux", "ship-docs")
AGENT_ROLES = ("code", "security", "test", "behaviour", "ui", "ux", "docs")
FINDING_BY = ("fresh", *SHIP_PASSES, *AGENT_ROLES)


def ship_findings(entries: list[dict]) -> list[dict]:
    """The findings ship's own review raised (no `By:`, `By: fresh`, or one of `SHIP_PASSES`),
    never a factory agent's: the ones the `Sdlc-Findings` trailer and `findings`' counts are of,
    so a factory review is never counted as the person's."""
    return [e for e in entries if e.get("by") in (None, "fresh", *SHIP_PASSES)]


def findings_entries(folder: Path) -> dict:
    """A change's review findings, in file order, the ones still `open`, and what's wrong with its
    findings.md. Never raises: an unreadable or malformed file is a problem, and a section with
    one is left out of the entries. Ship writes the file, a write before its WAIT, by a named
    exception: it records the reviews and decides nothing."""
    path = folder / FINDINGS
    out: dict = {"path": FINDINGS, "exists": path.is_file(), "entries": [], "open": [],
                 "fix": [], "fresh": None, "cases": None, "passes": dict.fromkeys(PASS_LINES),
                 "evidence": [], "problems": []}  # fmt: skip
    if not out["exists"]:
        return out
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        out["problems"].append(f"{FINDINGS} can't be read: {e}")
        return out
    if is_unfilled(path):
        out["problems"].append(f"{FINDINGS} is still the template: fill it or delete it")
        return out
    out["entries"], out["problems"] = _findings_from_text(text)
    out["open"] = [e["id"] for e in out["entries"] if e["disposition"] == "open"]
    out["fix"] = [e["id"] for e in out["entries"] if e["disposition"] == "fix"]
    out["fresh"] = findings_fresh(text)
    out["cases"] = _note_says(text, CASES_RE)
    out["passes"] = {name: _note_says(text, line_re) for name, line_re in PASS_LINES.items()}
    out["evidence"] = findings_evidence(text)
    if (out["passes"]["behaviour"] or {}).get("ran") and not out["evidence"]:
        out["problems"].append(
            f"{FINDINGS}: its note says `Behaviour check: ran`, and its `{EVIDENCE_HEADING}` "
            "section holds no `$ <command>`"
        )
    return out


def findings_evidence(text: str) -> list[dict]:
    """The behaviour check's evidence in findings.md's `## Evidence` section, as `{"command"}` in
    order, each `$ ` line's: what each printed is output, an `exit:` line an older file holds
    included (305). Fenced output is skipped, as everywhere in the file."""
    evidence: list[dict] = []
    inside = fenced = False
    for line in text.splitlines():
        if FENCE_RE.match(line):
            fenced = not fenced
            continue
        if fenced:
            continue
        if line.startswith("## "):
            inside = line.strip() == EVIDENCE_HEADING
        elif inside and line.startswith("$ "):
            evidence.append({"command": line[2:].strip()})
    return evidence


def _finding_number(ident: str) -> int | None:
    """`F5` → 5; None for anything else."""
    m = re.fullmatch(r"F(\d+)", ident.strip())
    return int(m.group(1)) if m else None


def findings_fresh(text: str) -> dict | None:
    """What findings.md's note says of the fresh-context review: `{"ran": True}`, `{"ran": False,
    "why": ...}`, or None when it says neither, as every file from before the line did."""
    return _note_says(text, FRESH_RE)


def conflicts_resolved(path: Path) -> list[str]:
    """Every file the change's `conflicts.md` says a resolution merged, each once, in order: what
    `sdlc.py resolve` wrote as each one finished, and ship's question names."""
    record = path / CONFLICTS
    return run_records.resolved_files(
        record.read_text(encoding="utf-8") if record.is_file() else ""
    )


def _note_says(text: str, line_re: re.Pattern) -> dict | None:
    """What findings.md's note, before its first finding, says ran: `{"ran": True}`, with what it
    said after `ran,` as `said` when anything; `{"ran": False, "why": ...}`; or None."""
    for line in text.splitlines():
        if line.startswith("## "):
            break
        m = line_re.match(line.strip())
        if m:
            if m.group(1) == "skipped":
                return {"ran": False, "why": m.group(2)}
            return {"ran": True, "said": m.group(2)} if m.group(2) else {"ran": True}
    return None


def _findings_from_text(text: str) -> tuple[list[dict], list[str]]:
    """findings.md's entries and problems from its text: the one parser, for a file on disk
    (`findings_entries()`) and one read from history (`_review_at()`)."""
    entries: list[dict] = []
    problems: list[str] = []
    sections: list[tuple[str, dict]] = []
    fenced = evidence = False
    for line in text.splitlines():
        if FENCE_RE.match(line):
            fenced = not fenced
            continue
        if fenced:
            continue
        # The behaviour check's evidence is read by `findings_evidence()`, never as a finding.
        if line.strip() == EVIDENCE_HEADING:
            evidence = True
            continue
        if line.startswith("## "):
            evidence = False
            sections.append((line.strip(), {}))
            continue
        if evidence:
            continue
        m = re.match(rf"^({'|'.join(FINDING_KEYS)}):\s*(.*)$", line)
        if m and sections and m.group(1) not in sections[-1][1]:
            sections[-1][1][m.group(1)] = m.group(2).strip()
    seen: set[str] = set()
    for heading, fields in sections:
        m = FINDING_RE.match(heading)
        if not m:
            problems.append(f"{FINDINGS}: {heading!r} isn't `## F<n>. [rank] [pass] title`")
            continue
        ident, rank, pass_, title = f"F{m.group(1)}", m.group(2).strip(), m.group(3).strip(), m[4]
        disposition = fields.get("Disposition", "")
        wrong = []
        if ident in seen:
            wrong.append("its id is used twice")
        seen.add(ident)
        if rank not in FINDING_RANKS:
            wrong.append(f"rank must be one of {'|'.join(FINDING_RANKS)}, got {rank!r}")
        if pass_ not in FINDING_PASSES:
            wrong.append(f"pass must be one of {'|'.join(FINDING_PASSES)}, got {pass_!r}")
        for key in ("Evidence", "Class"):
            if not fields.get(key):
                wrong.append(f"no `{key}:` line")
        if disposition not in DISPOSITIONS:
            wrong.append(
                f"Disposition must be one of {'|'.join(DISPOSITIONS)}, got {disposition!r}"
            )
        elif disposition in DISMISSALS and not fields.get("Reason"):
            wrong.append(f"`{disposition}` with no `Reason:` line")
        elif disposition == "fix" and not fields.get("Fix"):
            wrong.append("`fix` with no `Fix:` line saying the change")
        elif disposition == "fix" and rank == "pre-existing":
            wrong.append("a pre-existing finding is filed as a bug, never `fix`")
        if "By" in fields and fields["By"] not in FINDING_BY:
            wrong.append(f"By must be one of {'|'.join(FINDING_BY)}, got {fields['By']!r}")
        if wrong:
            problems += [f"{FINDINGS}: {ident}: {w}" for w in wrong]
            continue
        entries.append(
            {"id": ident, "rank": FINDING_RANKS[rank], "pass": pass_, "title": title.strip(),
             "evidence": fields["Evidence"], "class": fields["Class"],
             "disposition": disposition, "reason": fields.get("Reason"),
             "by": fields.get("By"), "fix": fields.get("Fix")}
        )  # fmt: skip
    return entries, problems


def findings_trailer(entries: list[dict]) -> str:
    """The `Sdlc-Findings` line for a change's findings: the count by rank and by pass, as ship
    has always written it, then each disposition but `open` as its count by pass
    (`fixed=correctness:2,context:1`), or `0`, then how many the fresh reviewer raised and how
    many of those were answered `wrong`, then `agents=`, how many findings the factory's agents
    left in the file, counted in no other key (`ship_findings()`), then `passes=`, each of ship's
    own passes' counts (`security:1,ui:2`, or `0`), and `passes_wrong=`, how many of those were
    answered `wrong`. Old keys keep their meaning;
    retro reads a trailer without dispositions, or without `fresh`, as one whose answers are
    unknown there."""
    agents = len(entries) - len(ship_findings(entries))
    entries = ship_findings(entries)
    counts = {r: sum(e["rank"] == r for e in entries) for r in FINDING_RANKS.values()}
    passes = {p: sum(e["pass"] == p for e in entries) for p in FINDING_PASSES}
    words = [f"{k}={v}" for k, v in {**counts, **passes}.items()]
    for d in COUNTED:
        by = {p: sum(e["pass"] == p and e["disposition"] == d for e in entries)
              for p in FINDING_PASSES}  # fmt: skip
        words.append(f"{d}=" + (",".join(f"{p}:{n}" for p, n in by.items() if n) or "0"))
    fresh = [e for e in entries if e.get("by") == "fresh"]
    words.append(f"fresh={len(fresh)}")
    words.append(f"fresh_wrong={sum(e['disposition'] == 'wrong' for e in fresh)}")
    words.append(f"agents={agents}")
    by_pass = {p: [e for e in entries if e.get("by") == p] for p in SHIP_PASSES}
    shown = [f"{p.removeprefix('ship-')}:{len(found)}" for p, found in by_pass.items() if found]
    words.append("passes=" + (",".join(shown) or "0"))
    wrong = sum(e["disposition"] == "wrong" for found in by_pass.values() for e in found)
    words.append(f"passes_wrong={wrong}")
    return "Sdlc-Findings: " + " ".join(words)


def _age_days(rec: dict, today: date) -> int | None:
    try:
        return (today - date.fromisoformat(rec["created"])).days
    except ValueError:
        return None


def inbox_entries(root: Path) -> list[dict]:
    """Every entry in the register (`register_of()`): its id, its tag as written (`status`), its
    title, the titles its `After:` line names, its body lines by key, and its other lines as `text`.
    A closed entry is deleted once its change ships; history keeps it. Fenced lines are skipped, so
    a template's example is never an entry. A register that can't be read holds none:
    `nit_entries()` says why."""
    try:
        return parse_entries(register_of(root).read(root) or "")
    except (OSError, UnicodeDecodeError):
        return []


def parse_entries(text: str) -> list[dict]:
    """The entries a register's text holds, as `inbox_entries()` returns them."""
    out: list[dict] = []
    current: dict | None = None
    fenced = False
    for line in text.splitlines():
        if FENCE_RE.match(line):
            fenced = not fenced
            continue
        if fenced:
            continue
        heading = _heading_entry(line)
        if heading:
            current = {**heading, "after": [], "fields": {}, "text": []}
            out.append(current)
        elif line.startswith("#"):
            current = None
        elif current is not None and (body := BODY_RE.match(line.strip())):
            current["fields"].setdefault(body.group(1), body.group(2).strip())
            if body.group(1) == "After" and not current["after"]:
                current["after"] = refs_in(body.group(2))
        elif current is not None and line.strip():
            current["text"].append(line.strip())
    # An `After:` naming an entry by id reads as that entry's title, so what waits on what is
    # worked out on titles either way; an id naming nothing stays as written.
    by_id = {e["id"]: e["title"] for e in out}
    for e in out:
        e["after"] = [by_id.get(r, r) for r in e["after"]]
    return out


def _heading_entry(line: str) -> dict | None:
    """An entry's id, date, tag as written (`status`) and title, from its heading line; None for
    any other line."""
    m = ENTRY_RE.match(line)
    if not m:
        return None
    return {"id": f"{m.group(1)}-{m.group(2)}", "date": m.group(1), "status": m.group(3),
            "title": m.group(4).strip()}  # fmt: skip


def refs_in(text: str) -> list[str]:
    """The entries an `After:` or `Groups:` line names, in order: each quoted title, and each id
    written bare."""
    return [m.group(1) or m.group(2) for m in REF_RE.finditer(text)]


def entry_ref(text: str) -> tuple[str, str]:
    """A reference as `("id", …)` or `("title", …)`. An `idea:` may hold an id, a title, or a whole
    older heading, which comes back as its title."""
    text = text.strip().strip('"')
    return ("id", text) if ENTRY_ID_RE.match(text) else ("title", _seed_title(text))


def ref_matches(ref: str, entry: dict) -> bool:
    """Whether a reference names this entry: an id its id, a title its title."""
    kind, value = entry_ref(ref)
    if kind == "id":
        return entry.get("id") == value
    return _seed_title(entry["title"]) == value


def same_ref(a: str, b: str) -> bool:
    """Whether two references name the same thing as written: id to id, title to title."""
    return entry_ref(a) == entry_ref(b)


ISSUE_REF_RE = re.compile(r"^#(\d+)$")


def entry_issues(entry: dict) -> list[int] | None:
    """The issue numbers an entry's `Issue:` line names, in order, the first the others' parent;
    [] with no line, None when a value on it isn't `#N`."""
    raw = entry["fields"].get("Issue")
    if not raw:
        return []
    out = []
    for part in raw.split(","):
        m = ISSUE_REF_RE.match(part.strip())
        if not m:
            return None
        out.append(int(m.group(1)))
    return out


def intent_ideas(text: str) -> list[str]:
    """Every seed an intent's `idea:` names, read as text, so an id is never a date: one id or
    title, or a list of them (`idea: [2026-10-24-4, 2026-11-12-2]`) when a change takes several,
    a theme's. [] when it names none."""
    return [v for v in frontmatter_list(text, "idea") or [] if v.strip()]


def intent_idea(text: str) -> str:
    """The first seed an intent's `idea:` names; "" when it has none."""
    return (intent_ideas(text) or [""])[0]


def ideas_of(rec: dict) -> list[str]:
    """Every seed a change record names: its `ideas`, or, from a record built before there were
    several, its one `idea`."""
    return list(rec.get("ideas") or ([rec["idea"]] if rec.get("idea") else []))


def nit_entries(root: Path) -> tuple[list[dict], list[str]]:
    """Every open nit, the register's `[nit]` entries, and what about them can't be read. A retired
    nit is deleted by the ship that retires it; history keeps it. Its raised date is its id's, and
    who raised it is its `Raised by: NNN-slug (pass)` line."""
    try:
        register_of(root).read(root)
    except (OSError, UnicodeDecodeError) as e:
        return [], [f"can't be read: {e}"]
    nits: list[dict] = []
    problems: list[str] = []
    for e in inbox_entries(root):
        if not is_nit(e):
            continue
        fields = e["fields"]
        raised = NIT_RAISED_RE.match(fields.get("Raised by", ""))
        paths = fields.get("Paths", "")
        nit = {
            "id": e["id"],
            "theme": (fields.get("Theme") or "").strip(),
            "title": e["title"],
            "raised": e["date"],
            "by": raised.group(1) if raised else None,
            "pass": raised.group(2) if raised else None,
            "paths": [p.strip().strip("`") for p in paths.split(",") if p.strip()],
            "cost": fields.get("Cost"),
            "value": fields.get("Value"),
            "text": " ".join(e["text"]),
        }
        problems += _nit_problems(e)
        nits.append(nit)
    return nits, problems


def _nit_problems(e: dict) -> list[str]:
    """What's wrong with one `[nit]` entry, as `nit_entries()` reports it."""
    fields, name, problems = e["fields"], e["id"], []
    try:
        date.fromisoformat(e["date"])
    except ValueError:
        problems.append(f"{name}: {e['date']!r} isn't a date")
    if not (fields.get("Theme") or "").strip():
        problems.append(f"{name} has no `Theme:` line")
    if not NIT_RAISED_RE.match(fields.get("Raised by", "")):
        problems.append(f"{name} has no `Raised by: NNN-slug (pass)` line")
    if not [p for p in fields.get("Paths", "").split(",") if p.strip()]:
        problems.append(f"{name} has no `Paths:` line")
    if fields.get("Cost") not in NIT_COSTS:
        got = fields.get("Cost")
        problems.append(f"{name}: Cost must be one of {'|'.join(NIT_COSTS)}, got {got!r}")
    if fields.get("Value") not in NIT_VALUES:
        got = fields.get("Value")
        problems.append(f"{name}: Value must be one of {'|'.join(NIT_VALUES)}, got {got!r}")
    return problems


def nit_touches(nit: dict, paths: list[str]) -> bool:
    """A nit's path is one of `paths`, or a folder holding one."""
    return any(p == q or q.startswith(p.rstrip("/") + "/") for p in nit["paths"] for q in paths)


def nits_summary(nits: list[dict], today: date) -> dict:
    """What retro weighs: how many are open, and per theme how many and how old the oldest is."""
    themes: dict[str, dict] = {}
    for n in nits:
        t = themes.setdefault(n["theme"], {"count": 0, "oldest": None})
        t["count"] += 1
        # As dates: a malformed one, which `vet` reports, is never the oldest.
        try:
            raised = date.fromisoformat(n["raised"])
        except (TypeError, ValueError):
            continue
        if t["oldest"] is None or raised < date.fromisoformat(t["oldest"]):
            t["oldest"] = n["raised"]
    for t in themes.values():
        t["age_days"] = _age_days({"created": t["oldest"] or ""}, today)
    return {"open": len(nits), "themes": themes}


def is_building(idea: dict) -> bool:
    """The idea is tagged `[building]`, which older versions of intent wrote and nothing writes
    now: read for good, alongside the open changes' claims (`_open_claims()`)."""
    return "building" in idea["status"].lower()


def is_nit(entry: dict) -> bool:
    """A finding ship approved unfixed, `[nit]`: put forward by theme, never as a seed."""
    return entry["status"].strip().lower() == "nit"


def is_bug(entry: dict) -> bool:
    """Something already broken, `[bug]`: put forward first, by severity."""
    return entry["status"].strip().lower() == "bug"


def entry_kind(entry: dict) -> str:
    """`bug`, `nit` or `idea`: every other tag, `[seed]` and `[building]` included, is an idea."""
    return "bug" if is_bug(entry) else "nit" if is_nit(entry) else "idea"


# An idea or a bug may carry `Priority: high|med|low`: high is put forward before everything else,
# low after everything else, and med, or no line, where the rules put it. A nit has none: its
# `Cost:` and `Value:` are its rank.
PRIORITIES = ("high", "med", "low")


def entry_priority(entry: dict) -> str | None:
    """The entry's `Priority:` word, lowercased; None without the line."""
    word = (entry["fields"].get("Priority") or "").strip().lower()
    return word or None


def entry_theme(entry: dict) -> str | None:
    """The entry's `Theme:`, which a nit always has and an idea or a bug may; None without one."""
    return (entry["fields"].get("Theme") or "").strip() or None


def priority_problems(entries: list[dict]) -> list[str]:
    """A `Priority:` word that isn't one of PRIORITIES, or a `Priority:` on a nit."""
    problems = []
    for e in entries:
        word = entry_priority(e)
        if word is None:
            continue
        if is_nit(e):
            problems.append(f"{e['id']}: a nit has no Priority: its Cost: and Value: rank it")
        elif word not in PRIORITIES:
            words, got = "|".join(PRIORITIES), e["fields"]["Priority"]
            problems.append(f"{e['id']}: Priority must be one of {words}, got {got!r}")
    return problems


# The process doc names the severity words in a `- **severity:**` bullet in its section whose
# heading starts with `Bugs`, backticked and most severe first.
SEVERITY_RE = re.compile(r"^- \*\*severity:\*\*\s*(.*)$")


def severities(root: Path, cfg: dict) -> list[str]:
    """The severity words, most severe first: the host's process doc's, its answers or its full
    copy alike, else the guide's."""
    rel = cfg["docs"]["process"]
    for path in ([root / rel] if rel else []) + [GUIDE_DIR / GUIDES["process"]]:
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        inside, bullet = False, None
        for line in text.splitlines():
            if line.startswith("#"):
                if bullet is not None:
                    break
                inside = line.lstrip("#").strip().startswith("Bugs")
            elif bullet is not None and line.startswith("  "):
                bullet += " " + line.strip()
            elif bullet is not None:
                break
            elif inside and (m := SEVERITY_RE.match(line)):
                bullet = m.group(1)
        words = re.findall(r"`([^`]+)`", bullet or "")
        if words:
            return words
    return []


def bug_entries(root: Path, words: list[str] | None = None) -> tuple[list[dict], list[str]]:
    """Every open bug, the register's `[bug]` entries, and what's wrong with them: no id, or a
    severity missing or not among the process doc's words. Its reported date is its id's."""
    if words is None:
        words = severities(root, load_config(root)[0])
    bugs: list[dict] = []
    problems: list[str] = []
    for e in inbox_entries(root):
        if not is_bug(e):
            continue
        fields = e["fields"]
        severity = (fields.get("Severity") or "").strip()
        paths = fields.get("Paths", "")
        bugs.append(
            {
                "id": e["id"],
                "title": e["title"],
                "reported": e["date"],
                "severity": severity,
                "paths": [p.strip().strip("`") for p in paths.split(",") if p.strip()],
                "introduced_by": (fields.get("Introduced by") or "").strip() or None,
                "text": " ".join(e["text"]),
            }
        )
        problems += _bug_problems(e, words)
    return bugs, problems


def _bug_problems(e: dict, words: list[str]) -> list[str]:
    """What's wrong with one `[bug]` entry, as `bug_entries()` reports it."""
    name, severity = e["id"], (e["fields"].get("Severity") or "").strip()
    if not severity:
        return [f"{name} has no `Severity:` line"]
    if words and severity not in words:
        return [f"{name}: Severity must be one of {'|'.join(words)}, got {severity!r}"]
    return []


def entry_problems(entries: list[dict], words: list[str], everyone: list[dict]) -> dict:
    """What's wrong with each of `entries`, by id, read by the readers `vet`, `nits` and `bugs`
    use (`_nit_problems()`, `_bug_problems()`, `priority_problems()`, `entry_issues()`), an id
    `everyone` (the register as it will be) holds twice, and an entry with no line of
    description; each problem ends naming the skill step that writes that kind (`GAP_STEPS`).
    Only the entries given are read: one long in the register is never `inbox-commit`'s to
    refuse (428)."""
    counts = Counter(e["id"] for e in everyone)
    out: dict[str, list[str]] = {}
    for e in entries:
        kind = entry_kind(e)
        found = _nit_problems(e) if kind == "nit" else []
        found += _bug_problems(e, words) if kind == "bug" else []
        found += priority_problems([e])
        if entry_issues(e) is None:
            found.append(f"{e['id']}: Issue: names each issue as #N, got {e['fields']['Issue']!r}")
        if counts[e["id"]] > 1:
            found.append(f"{e['id']} is used {counts[e['id']]} times")
        if not e["text"]:
            found.append(f"{e['id']} has no line of description")
        if found:
            out[e["id"]] = [f"{f}: {gap_step(kind)} writes it" for f in found]
    return out


def severity_rank(severity: str | None, words: list[str]) -> int:
    """Where a severity sorts: its place among the words, an unknown one last."""
    return words.index(severity) if severity in words else len(words)


def bugs_summary(bugs: list[dict], words: list[str], today: date) -> dict:
    """How many bugs are open, by severity in the process doc's order, and the oldest's age."""
    by = Counter(b["severity"] or "unset" for b in bugs)
    order = [w for w in words if by[w]] + sorted(k for k in by if k not in words)
    ages = [_age_days({"created": b["reported"]}, today) for b in bugs]
    return {
        "open": len(bugs),
        "by_severity": {k: by[k] for k in order},
        "oldest_days": max((a for a in ages if a is not None), default=None),
    }


def introducer(home: Path, trunk: str | None, path: str) -> str | None:
    """The closed change that last touched `path` on the base branch, or None: no commit touches
    it, or the newest one was committed outside a change. A candidate for a bug's `Introduced by:`
    line, never written without a person's word."""
    if not trunk:
        return None
    sha = _git(home, "log", "-1", "--format=%H", trunk, "--", path)
    if not sha:
        return None
    log = _git(home, "log", "--first-parent", "--reverse", "--format=%H %s", f"{sha}..{trunk}")
    for line in (log or "").splitlines():
        close, _, subject = line.partition(" ")
        name = subject.removeprefix(CLOSE_PREFIX)
        if subject.startswith(CLOSE_PREFIX) and DIR_RE.match(name):
            base = _change_base(home, name, f"{close}^", close)
            inside = base and _git(home, "merge-base", "--is-ancestor", base, sha) is not None
            return name if inside and base != sha else None
    return None


def analyze(root: Path, today: date | None = None, listed=_UNREAD) -> dict:
    """The change folders `root` can see (`change_dirs()`, `listed` `_checkouts()`'s when the
    caller holds it), each read against its tier and stage, and the problems `vet` reports."""
    today = today or date.today()
    cfg = load_config(root)[0]
    project = project_doc(root, cfg)[0]
    # Each change against the product doc on its own branch: one opened before the doc landed
    # has its `serves:` line checked only once it rebases onto a main that has it.
    products: dict[Path, dict | None] = {}
    changes = []
    for p in change_dirs(root, listed):
        checkout = checkout_of(p)
        if checkout not in products:
            products[checkout] = product_doc(checkout, load_config(checkout)[0])
        changes.append(load_change(p, root, project, products[checkout]))
    for rec in changes:
        rec["age_days"] = _age_days(rec, today)
        folder = root / rec["dir"]
        rec["artifacts"], rec["unfilled"] = shown_artifacts(folder, rec["artifacts"])
        rec["undone"] = open_items(folder)

    problems: list[dict] = []
    for rec in changes:
        where = rec["dir"]
        for err in rec["errors"]:
            problems.append({"dir": where, "kind": "frontmatter", "detail": err})
        tier, stage = rec["tier"], rec["stage"]
        folder = root / rec["dir"]
        if stage == "dropped":
            # Exempt from the artifacts its tier owes, but not from saying why and how far it got.
            text = (folder / "intent.md").read_text(encoding="utf-8")
            reached = (frontmatter_list(text, "dropped_at") or [""])[0]
            if reached and reached not in REACHED:
                problems.append(
                    {
                        "dir": where,
                        "kind": "frontmatter",
                        "detail": f"dropped_at must be one of {'|'.join(REACHED)}, got {reached!r}",
                    }
                )
            if not dropped_reason(text):
                problems.append(
                    {
                        "dir": where,
                        "kind": "unfilled artifact",
                        "detail": f"stage: dropped with no `## {DROPPED}` section saying why: "
                        "/sdlc:drop writes it",
                    }
                )
            continue
        for detail in acceptance(folder)["problems"]:
            problems.append({"dir": where, "kind": "checks", "detail": detail})
        # A finding still `open` is a review not yet answered, which only `ship` refuses.
        for detail in findings_entries(folder)["problems"]:
            problems.append({"dir": where, "kind": "findings", "detail": detail})
        if tier is None or stage is None:
            continue
        owed = {
            "spec.md": stage in SPEC_REQUIRED_FROM,
            "plan.md": run_records.plan_owed(folder, stage, False),
        }
        for name, due in owed.items():
            if tier != 2 or not due:
                continue
            if name not in rec["artifacts"]:
                problems.append(
                    {
                        "dir": where,
                        "kind": "missing artifact",
                        "detail": f"tier 2 at stage: {stage} has no {name}",
                    }
                )
            elif is_unfilled(folder / name):
                problems.append(
                    {
                        "dir": where,
                        "kind": "unfilled artifact",
                        "detail": f"{name} is still the template at stage: {stage}",
                    }
                )
        # Not at stage: plan — an intent being drafted is *supposed* to look like the
        # template, and a tool whose own `new` produces something that instantly fails `vet`
        # teaches you to ignore it. Age in `status` is what surfaces a stub left here.
        if stage != "plan" and is_unfilled(folder / "intent.md"):
            problems.append(
                {
                    "dir": where,
                    "kind": "unfilled artifact",
                    "detail": f"intent.md is still the template at stage: {stage}",
                }
            )
        # What `sync`, `ship` and `close` would refuse (428), once the intent is being written.
        if not is_unfilled(folder / "intent.md"):
            for g in artifact_gaps(folder, root, "vet"):
                # A spec or plan missing or left as the template is reported above already.
                if g["detail"] in (f"no {g['file']}", f"{g['file']} is still the template"):
                    continue
                detail = f"{g['file']}: {g['detail']}. {g['step']} supplies it."
                problems.append({"dir": where, "kind": "gap", "detail": detail})

    entries = inbox_entries(root)
    ideas = [i for i in entries if is_building(i)]
    slugs = {rec["slug"] for rec in changes}
    rel = work_rel(root)
    register = f"{rel}/{register_path(work_dir(root)).name}"
    for entry_id, n in Counter(e["id"] for e in entries).items():
        if n > 1:
            problems.append(
                {"dir": register, "kind": "entry id", "detail": f"{entry_id} is used {n} times"}
            )
    # The explicit link: /sdlc:intent writes the seed's id into `idea:`, older intents its title or
    # the whole heading, with the status tag it had at promotion (`[seed]`) while the register moved
    # on to `[building]`, so a title is matched alone. A dropped change is building nothing and
    # can't vouch for a seed.
    linked = [i for rec in changes if rec["stage"] != "dropped" for i in ideas_of(rec)]
    for idea in ideas:
        # Substring either way, deliberately loose: a folder slug is usually a shortening of the
        # idea's title, never a copy of it. It errs toward staying quiet rather than nagging about
        # an idea that *is* being worked on under a shorter name.
        title_slug = slugify(idea["title"])
        by_slug = any(s in title_slug or title_slug in s for s in slugs)
        by_frontmatter = any(idea["title"] in ref or ref_matches(ref, idea) for ref in linked)
        if not (by_slug or by_frontmatter):
            problems.append(
                {
                    "dir": register,
                    "kind": "orphan idea",
                    "detail": f"[{idea['status']}] {idea['title']} — no change folder",
                }
            )
    # One issue, one record: an entry's `Issue:` line, or an open change's `closes:`.
    filed: dict[int, list[str]] = {}
    for e in entries:
        name = e["id"]
        issues = entry_issues(e)
        if issues is None:
            got = e["fields"]["Issue"]
            detail = f"{name}: Issue: names each issue as #N, got {got!r}"
            problems.append({"dir": register, "kind": "issue", "detail": detail})
        for n in issues or []:
            filed.setdefault(n, []).append(name)
    for n, names in sorted(filed.items()):
        if len(names) > 1:
            detail = f"#{n} is on {len(names)} entries: {', '.join(names)}"
            problems.append({"dir": register, "kind": "issue", "detail": detail})
    closing: dict[int, list[str]] = {}
    for rec in changes:
        if rec["stage"] not in run_records.STAGE_LIFECYCLE["closes"]:
            for n in rec.get("closes") or []:
                closing.setdefault(n, []).append(f"{rec['id']}-{rec['slug']}")
    for n, names in sorted(closing.items()):
        if len(names) > 1:
            detail = f"#{n} is on the closes: line of {', '.join(names)}"
            problems.append({"dir": f"{rel}/", "kind": "closes", "detail": detail})
    for detail in nit_entries(root)[1]:
        problems.append({"dir": register, "kind": "nits", "detail": detail})
    if register_of(root) is register_github:
        # Each comment that carries an entry marker and isn't an entry (558 R4), and a file the
        # base branch still holds, never read as the register (R19).
        for detail in register_github.problems(root):
            problems.append({"dir": "GitHub issues", "kind": "register", "detail": detail})
        if said := leftover_register(root):
            problems.append({"dir": register, "kind": "register", "detail": said})
    for detail in priority_problems(entries):
        problems.append({"dir": register, "kind": "priority", "detail": detail})
    bugs, bug_problems = bug_entries(root)
    for detail in bug_problems:
        problems.append({"dir": register, "kind": "bugs", "detail": detail})
    claimed = [b for b in bugs if b["introduced_by"]]
    reworked = [(rec, ident) for rec in changes for ident in rec.get("reworks") or []]
    if claimed or reworked:
        trunk = load_config(root)[0]["git"]["base"]
        home = main_root(root)
        names = [c["name"] for c in closed_changes(home, None, trunk, read=False)]
        names += [f"{rec['id']}-{rec['slug']}" for rec in changes]
        # A change reworks what landed, what is still open, or what was dropped and picked up.
        dropped = [d["name"] for d in dropped_changes(home, None, trunk)] if reworked else []
        dropped += kept_drops(home) if reworked else []
        for rec, ident in reworked:
            if not any(names_change(n, ident) for n in [*names, *dropped]):
                problems.append({"dir": f"{rel}/{rec['id']}-{rec['slug']}", "kind": "reworks",
                                 "detail": f"reworks: {ident!r} names no change"})  # fmt: skip
        for b in claimed:
            if not any(names_change(n, b["introduced_by"]) for n in names):
                problems.append({"dir": register, "kind": "bugs",
                                 "detail": f"{b['id'] or b['title']}: Introduced by "
                                 f"{b['introduced_by']!r} names no change"})  # fmt: skip
    ignored, hits = reading = ignore_reading(root)
    if ignored:
        problems.append({"dir": f"{rel}/", "kind": "ignored", "detail": ignored_message(root)})
    elif hits:
        problems.append({"dir": f"{rel}/", "kind": "ignored", "detail": ignores_message(hits)})
    # A counter behind the folders is normal: main's committed one only moves when a change
    # merges, and allocation counts the open folders and worktrees itself. Only an unreadable one
    # is a problem. A missing file is fine; numbered by GitHub, there is none.
    if (
        ids_mode(root, load_config(root)[0]) != "github"
        and last_id_path(root).exists()
        and read_last_id(root) is None
    ):
        problems.append(
            {
                "dir": str(last_id_path(root)),
                "kind": "last id",
                "detail": "doesn't hold a number: restore it from git history, or delete it and "
                "the next `new` seeds it from the folders, worktrees and archive",
            }
        )

    return {
        "today": today.isoformat(),
        "work": str(work_dir(root)),
        "changes": changes,
        "open": [r for r in changes if r["stage"] not in run_records.STAGE_LIFECYCLE["closes"]],
        # What holds a register seed, for `next_up()` alone (541): the open changes and those
        # shipped and not yet closed, whose `Close` commit takes the seed out of the register.
        "holding": [r for r in changes if r["stage"] != "dropped"],
        "building_ideas": ideas,
        "problems": problems,
        # `ignore_reading()`'s for `root`, for `next_up()` (`analyzed_ignores()`).
        "ignore_reading": reading,
    }


def analyzed_ignores(a: dict, root: Path, home: Path):
    """`analyze(root)`'s ignore reading (`a`), for a reader of checkout `home`: the same answer
    only when the two are one checkout, since a worktree's `.gitignore` may differ from the main
    checkout's; else `_UNREAD`, and the reader asks git itself (671 R7)."""
    return a["ignore_reading"] if root.resolve() == home.resolve() else _UNREAD


def _highest(home: Path, listed=_UNREAD) -> int:
    return max((int(nid) for nid, _ in _used(home, listed)), default=0)


def _read_number(path: Path) -> int | None:
    try:
        return int(path.read_text(encoding="utf-8").strip())
    except (OSError, ValueError):
        return None


def read_last_id(home: Path) -> int | None:
    """The number in the last-id file: the last id handed out. None when the file is missing or
    doesn't hold a number, which `vet` reports for the second."""
    return _read_number(last_id_path(home))


def _worktree_highest(home: Path, listed=_UNREAD) -> int:
    """The highest id among the branches checked out in a worktree and the directories under
    `.claude/worktrees/`: what an open change holds before its counter reaches main. A branch with
    no worktree counts for nothing, so one that merely looks like a change (`2024-cleanup`) can't
    move the numbering. A path that failed to become a worktree still holds its number, or the
    next `new` would land on it again. 0 outside git. `listed` is `_checkouts()`'s, when the
    caller holds it."""
    names = [b for _, b in worktrees(home, listed)]
    trees = main_root(home) / ".claude" / "worktrees"
    if trees.is_dir():
        names += [p.name for p in trees.iterdir()]
    return max((_number(n) for n in names), default=0)


def next_id(home: Path) -> str:
    """One past the highest of main's counter, the change folders, and the open worktrees.

    The counter on main only moves when a change merges, so the open changes are counted too. A
    change abandoned before it merged (worktree, branch and folder all removed) leaves nothing
    behind, and its number is handed out again: it never reached main, so nothing refers to it.
    Only when the counter is missing does history count, to seed it: with `.sdlc/work/` empty,
    numbering from 001 would collide with every change already closed. One `worktree list` serves
    both counts, read here, under `claim()`'s lock (671 R8)."""
    last = read_last_id(home)
    listed = _checkouts(home)
    seeds = [last or 0, _highest(home, listed), _worktree_highest(home, listed)]
    if last is None:
        seeds.append(_history_highest(home))
    return f"{max(seeds) + 1:03d}"


@command("next", "the id `new` would allocate now; writes nothing")
def cli_next(root: Path, home: Path, args) -> int:
    cfg = load_config(home)[0]
    if ids_mode(home, cfg) == "github":
        numbering = None if archive_unavailable(home, cfg) else tracker(home, cfg)
        guess = numbering.next_guess() if numbering else None
        if guess is None:
            print("⚠  couldn't ask GitHub for its next issue number", file=sys.stderr)
            return 1
        print(f"{guess:03d}")
    else:
        print(next_id(home))
    return 0


def _register_texts(checkout: Path) -> list[str]:
    """What `checkout` holds of the register, uncommitted edits included: its own, and each
    change's `entries.md` there, which close files. One that can't be read is left out."""
    held = sorted(work_dir(checkout).glob(f"*/{ENTRIES}"))
    readers = [lambda: register_of(checkout).read(checkout) or ""]
    readers += [partial(path.read_text, encoding="utf-8") for path in held]
    texts = []
    for read in readers:
        with suppress(OSError, UnicodeDecodeError):
            texts.append(read())
    return texts


def next_entry_ids(home: Path, day: str, count: int = 1) -> list[str]:
    """The next `count` register ids for entries dated `day` (`YYYY-MM-DD-n`): one past the highest
    `n` that day in the register of every checkout of the repo, uncommitted edits included, and in
    every commit on any branch that ever added or removed one, so an id deleted since is never
    handed out again; and in every change's `entries.md`, on disk and in any commit, so an id
    held until close is never handed out twice. A space of its own: never a change number, never
    the tracker's. With the register on issues (558), every entry marker on GitHub too, read
    fresh, on open and closed issues alike; it raises `OSError` when GitHub can't answer, and
    never guesses."""
    on_github = register_github.ids_used(home, day) if register_of(home) is register_github else []
    heading = re.compile(rf"^[+-]?##\s*\[{re.escape(day)}-(\d+)\]")
    texts = []
    for checkout in dict.fromkeys([main_root(home), *(p for p, _ in worktrees(home))]):
        texts += _register_texts(checkout)
    paths = [f"{w}/{name}" for w in (WORK, HISTORY_WORK) for name in (INBOX, OLD_INBOX)]
    paths.append(f"{WORK}/*/{ENTRIES}")
    log = _git(home, "log", "--all", "-p", "--format=", "-G", rf"\[{day}-", "--", *paths)
    texts.append(log or "")
    used = [int(m.group(1)) for t in texts for line in t.splitlines() if (m := heading.match(line))]
    top = max([*used, *on_github], default=0)
    return [f"{day}-{top + k}" for k in range(1, count + 1)]


@command(
    "next-entry",
    "the id the next inbox entry would take today; writes nothing",
    arg("--count", type=int, default=1, help="this many ids, one per line"),
)
def cli_next_entry(root: Path, home: Path, args) -> int:
    try:
        ids = next_entry_ids(home, date.today().isoformat(), max(args.count, 1))
    except OSError as e:
        print(f"⚠  no id is given while the register on GitHub can't be read: {e}", file=sys.stderr)
        return 1
    for entry_id in ids:
        print(entry_id)
    return 0


def _add_worktree(
    home: Path, name: str, base: str, made: bool = False
) -> tuple[Path | None, str | None]:
    """Make the change's worktree and branch, both `name`, from `base`: (path, None) or
    (None, why). With `made`, the branch is there already and is taken as it is. Branched from
    `base` rather than from whatever this checkout has out, which is how one change ends up inside
    another's branch. Under .claude/worktrees/ because that is where Claude Code keeps its own, so
    one gitignore line covers both. A path already there is refused, and keeps its number spent
    (`_worktree_highest`), so the next `new` doesn't land on it again."""
    tree = home / ".claude" / "worktrees" / name
    if tree.exists():
        return None, f"{tree} already exists"
    what = [str(tree), name] if made else ["-b", name, str(tree), base]
    done = subprocess.run(
        ["git", "-C", str(home), "worktree", "add", *what],
        capture_output=True,
        encoding="utf-8",
        env=git_env(),
    )
    if done.returncode != 0:
        return None, done.stderr.strip()
    lock_worktree(home, tree, name)
    return tree, None


# The opening of the reason a change's worktree is locked with, against a cleanup of old worktrees
# under `.claude/worktrees/` (753). Close unlocks only a lock whose reason opens with it.
WORKTREE_LOCK = "sdlc change"


def lock_reason(name: str) -> str:
    return f"{WORKTREE_LOCK} {name}: /sdlc:close or /sdlc:drop removes it"


def lock_worktree(home: Path, tree: Path, name: str) -> None:
    """Lock change `name`'s worktree `tree` with `lock_reason()`. A lock that can't be set is said
    on stderr and stops nothing."""
    why = _git_err(home, "worktree", "lock", "--reason", lock_reason(name), str(tree))
    if why:
        print(f"⚠  {tree.as_posix()} isn't locked: {why}", file=sys.stderr)


def claim(
    home: Path, slug: str, where: Path | None = None, base: str | None = None
) -> tuple[Path | None, Path | None, str | None]:
    """Take the next number and make the change: (folder, worktree, None), or (None, None, why).

    With `base`, the change gets its worktree and branch from it, and its folder inside; without,
    its folder goes in `where`'s `.sdlc/work/` (the main checkout's by default). Under
    `_main_lock()`, which every worktree shares: a `mkdir` alone isn't one, since two sessions
    that read the same id for different slugs would both get it. What is made under the lock (the
    worktree's branch, or the folder) is what the next claim counts, so the counter can be written
    after the lock is released."""
    with closing._main_lock(home):
        name = f"{next_id(home)}-{slug}"
        tree = None
        if base is not None:
            tree, why = _add_worktree(home, name, base)
            if tree is None:
                return None, None, f"git worktree add failed: {why}"
        dest = work_dir(tree or where or home) / name
        try:
            dest.mkdir(parents=True)
        except FileExistsError:
            return None, None, f"{dest} already exists"
        return dest, tree, None


# When `new` opened a change, UTC to the minute, on the intent's `opened:` line: no seconds, so a
# YAML reader takes it for text, never a timestamp. Close times its lead from it.
OPENED_FORMAT = "%Y-%m-%dT%H:%MZ"


def opened_at(text: str) -> datetime | None:
    """When the change was opened, from its intent's `opened:` line (`new`'s `OPENED_FORMAT`,
    read as text), as an aware datetime; None when the line is missing or doesn't fit. Close's
    lead time and the board's card read it (455 R9)."""
    value = (frontmatter_list(text, "opened") or [""])[0]
    try:
        return datetime.strptime(value, OPENED_FORMAT).replace(tzinfo=UTC)
    except ValueError:
        return None


def _with_opened(text: str, stamp: str) -> str:
    """`text` with `opened: <stamp>` on the frontmatter line after `created:`, or before the
    closing `---` when there is none; every other line as it was, by `_stamp`'s rule. A text
    without a frontmatter block is returned as it is."""
    lines = text.splitlines(keepends=True)
    close = next((i for i, ln in enumerate(lines) if i and ln.strip() == "---"), None)
    if not lines or lines[0].strip() != "---" or close is None:
        return text
    created = next((i for i in range(1, close) if lines[i].startswith("created:")), None)
    lines.insert(close if created is None else created + 1, f"opened: {stamp}\n")
    return "".join(lines)


# The line `new` prints for a pull of the base that moved it or couldn't (681 R14), never for one
# already current. `factory.py` keeps a copy, pinned by a test, to read it from `open-seed`.
PULL_LINE_RE = re.compile(r"^  (pulled|ahead|left) +(\S.*)$")


def pull_line(pull: dict | None) -> str | None:
    """`new`'s one line for `closing.pull_base()`'s report, or None for none to print."""
    if not pull or pull["state"] == "current":
        return None
    base, remote, n = pull["branch"], pull["remote"], pull.get("commits")
    if pull["state"] == "pulled":
        span = f"{pull['from'][:7]}..{pull['to'][:7]}"
        return f"  pulled   {base} to {remote}'s: {n} commit(s), {span}"
    if pull["state"] == "ahead":
        return f"  ahead    {base} has {n} commit(s) {remote} lacks: left as it is"
    command = f": {pull['command']}" if pull.get("command") else ""
    return f"  left     {base} as it is: {' '.join(str(pull['why']).split())}{command}"


def cmd_new(
    root: Path,
    given_slug: str,
    tier: int,
    title: str | None,
    worktree: bool = False,
    base: str | None = None,
    seed: str | None = None,
) -> int:
    """Scaffold the next change. With `seed`, the register id of the idea or bug it takes, and the
    register on GitHub issues, the seed's own issue becomes the change's and gives it its number
    (558 R12); a nit, or the file register, takes its number as any change does."""
    home = main_root(root)
    slug = slugify(given_slug)
    if not slug:
        print(f"⚠  {given_slug!r} doesn't reduce to a usable slug", file=sys.stderr)
        return 1
    # Compare the folder's own slug, not its full name: `endswith(f"-{slug}")` also matches a
    # hyphen-suffix, so a new `drafts` would be refused as a duplicate of `003-reopen-drafts`.
    if slug in {s for _, s in _used(home)}:
        print(f"⚠  a change with slug {slug!r} already exists", file=sys.stderr)
        return 1
    # Refused rather than warned: `git add` skips an ignored folder, so the change's artifacts
    # would never reach its commit.
    ignored, hits = ignore_reading(home)
    if ignored:
        print(f"⚠  {ignored_message(home)}", file=sys.stderr)
        return 1
    # Nor while a rule ignores part of one: the change would land with that part missing (335).
    if hits:
        print(f"⚠  {ignores_message(hits)}", file=sys.stderr)
        return 1
    # Before any number is claimed: a GitHub issue opened for a worktree git then can't branch
    # is a change half made.
    cfg, _, _ = load_config(home)
    base, source = (base, "--base") if base else (cfg["git"]["base"], cfg["git"]["base_source"])
    if worktree and (why := trunk_refusal(home, base, source)):
        print(f"⚠  {why}", file=sys.stderr)
        return 1

    wanted = TIER_ARTIFACTS[tier]
    missing = [n for n in wanted if not template_path(home, n)[0].is_file()]
    if missing:
        print(f"⚠  missing template(s) in {TEMPLATE_DIR}: {', '.join(missing)}", file=sys.stderr)
        return 1
    # The base the worktree branches from, brought up to the remote's first (681): before the
    # number, so a remote that won't answer opens no issue while it waits.
    trunk, remote = cfg["git"]["base"], cfg["release"]["remote"]
    pull = None
    if worktree and base == trunk:
        pull = closing.pull_base(home, cfg)
    elif worktree and _git(home, "remote", "get-url", remote) is not None:
        why = f"--base names {base}, not {trunk}: nothing was pulled"
        pull = {"remote": remote, "branch": trunk, "state": "left", "why": why, "command": None}
    if line := pull_line(pull):
        print(line)

    # The number first, then the worktree and branch named after it, then the folder inside: the
    # id is settled before anything in git can claim one, by the change's GitHub issue or by the
    # counter under a lock. Without a worktree, the folder goes in the checkout `new` ran in.
    here = Path(_git(root, "rev-parse", "--show-toplevel") or root)
    mode = ids_mode(home, cfg)
    issue = None
    if mode == "github":
        why = archive_unavailable(home, cfg)
        numbering = None if why else tracker(home, cfg)
        if numbering is None:
            print(
                f"⚠  changes are numbered by GitHub issues, but {why}. Set archive.target = "
                '"none" to number them locally',
                file=sys.stderr,
            )
            return 1
        used = {int(nid) for nid, _ in _used(home)}
        number, issue, err, adopted = None, None, None, False
        if seed and register_of(home) is register_github:
            # The seed's own issue becomes the change's (558 R12); a nit's is its theme's, so a
            # nit takes a number as any change does.
            number, issue, err = register_github.adopt(home, seed, slug, tier, used)
            adopted = number is not None
        if not adopted and not err:
            number, issue, err = numbering.claim(slug, title or slug.replace("-", " "), tier, used)
        if err:
            print(f"⚠  {err}", file=sys.stderr)
            return 1
        print(f"  {'took    ' if adopted else 'opened  '} {issue}")
        name = f"{number:03d}-{slug}"
        tree, why = _add_worktree(home, name, base) if worktree else (None, None)
        if why and adopted:
            print(f"⚠  git worktree add failed: {why}", file=sys.stderr)
            left = register_github.give_back(home, number)
            if left:
                print(f"⚠  {issue} is still the change's: give it back ({left})", file=sys.stderr)
            else:
                print(f"  gave back {issue}  (the seed's again)")
            return 1
        if why:
            print(f"⚠  git worktree add failed: {why}", file=sys.stderr)
            _report_drop(issue, numbering.drop(issue, f"its worktree couldn't be made ({why})"))
            return 1
        dest = work_dir(tree or here) / name
        dest.mkdir(parents=True)
    else:
        dest, tree, err = claim(home, slug, here, base if worktree else None)
        if dest is None:
            print(f"⚠  couldn't claim {slug!r}: {err}", file=sys.stderr)
            return 1
    name = dest.name
    nid = name.split("-", 1)[0]
    if tree:
        # The main checkout too: `worktree_setup`'s `{main}`, filled by /sdlc:intent from here.
        print(f"  created  worktree {tree}  (branch {name}, from {base}, main checkout {home})")

    # The counter goes where the change will commit it, next to its folder: its worktree, or the
    # checkout `new` ran in.
    if mode == "local":
        _write_state(tree or here, LAST_ID, f"{nid}\n")

    heading = title or slug.replace("-", " ")
    stamp = date.today().isoformat()
    for artifact in wanted:
        text, origin = render_template(home, artifact, nid, slug, stamp, heading)
        if artifact == "intent.md":
            text = text.replace("tier: 1", f"tier: {tier}", 1)
            text = _with_opened(text, datetime.now(UTC).strftime(OPENED_FORMAT))
        (dest / artifact).write_text(text, encoding="utf-8", newline="\n")
        print(f"  created  {dest / artifact}  ({origin} template)")

    print(f"\n■ {name} — tier {tier}, stage: plan")
    print(
        f"    next: fill in {dest}/intent.md "
        f"({'Problem → Outcome → Approach' if tier == 1 else 'Problem → Outcome, then /sdlc:spec'})"
    )
    return 0


@command(
    "new",
    "scaffold the next change folder",
    arg("slug", help="kebab-case name, e.g. reopen-drafts"),
    arg(
        "--tier",
        type=int,
        choices=[1, 2],
        default=1,
        help="1 = intent only (default), 2 = intent + spec + plan",
    ),
    arg("--title", help="H1 for the artifacts (default: the slug, de-hyphenated)"),
    arg(
        "--worktree",
        action="store_true",
        help="create the change in its own worktree and branch, .claude/worktrees/NNN-slug",
    ),
    arg("--base", help="what --worktree branches from (git.base)"),
    arg("--seed", metavar="ID", help="the register id of the seed it takes: on GitHub issues, its "
        "issue becomes the change's"),
)  # fmt: skip
def cli_new(root: Path, home: Path, args) -> int:
    return cmd_new(root, args.slug, args.tier, args.title, args.worktree, args.base, args.seed)


# The last commit of each change dropped where the base branch takes no `Drop` commit (554), by its
# branch's name: what keeps its history here once the branch is gone. Close writes it, no push sends
# it, and nothing counts from it, since no other clone has it.
KEPT_REF = "refs/sdlc/dropped/"


def kept_drops(home: Path) -> list[str]:
    """Each change this clone dropped with no commit on the base branch, by name (`KEPT_REF`)."""
    refs = (_git(home, "for-each-ref", "--format=%(refname)", KEPT_REF) or "").splitlines()
    return [r.removeprefix(KEPT_REF) for r in refs]


def _remote_branches(home: Path, remote: str, ident: str) -> tuple[list[str], str | None]:
    """(each branch on `remote` that names change `ident`, why it can't be read), asked of the
    remote itself, never of what was last fetched."""
    made = closing._ask_remote(home, "ls-remote", remote, "refs/heads/*")
    if made.returncode != 0:
        return [], f"couldn't read {remote}: {made.stderr.strip()}"
    heads = [line.split("\t")[-1].removeprefix("refs/heads/") for line in made.stdout.splitlines()]
    return [h for h in heads if DIR_RE.match(h) and names_change(h, ident)], None


def _checked_out(home: Path, ident: str) -> str | None:
    """Why change `ident` can't be checked out again: the checkout that has its branch out, one
    stopped mid-rebase included, or None with none."""
    for tree, branch in _change_trees(home):
        if names_change(branch, ident):
            return (
                f"{branch} is already checked out at {tree.as_posix()}: work there, or, if that "
                f"folder is gone, run `git worktree unlock {tree.as_posix()}` then `git worktree "
                "prune`"
            )
    return None


def _checkout_target(home: Path, cfg: dict, ident: str) -> tuple[str, str | None]:
    """(the branch on the remote that change `ident` is checked out from, why it can't be), from
    what needs no fetch: the base branch, the remote, a checkout of the change here already, the
    remote's branches, then the number and the path the worktree would take."""
    remote, git = cfg["release"]["remote"], cfg["git"]
    if why := trunk_refusal(home, git["base"], git["base_source"]):
        return "", why
    if _git(home, "remote", "get-url", remote) is None:
        return "", f"no remote {remote!r} to check a change out from: set release.remote"
    if why := _checked_out(home, ident):
        return "", why
    if gone := next((n for n in kept_drops(home) if names_change(n, ident)), None):
        return "", (
            f"{gone} was dropped here, and {KEPT_REF}{gone} keeps its commits. To take it up: "
            f"`git branch {gone} {KEPT_REF}{gone}`, then `git update-ref -d {KEPT_REF}{gone}`"
        )
    found, why = _remote_branches(home, remote, ident)
    if why:
        return "", why
    if len(found) != 1:
        return "", (
            f"{ident} names {len(found)} branches on {remote}: {', '.join(found)}. Give the whole "
            "name of the one you want" if found
            else f"{remote} has no branch for change {ident}. One whose branch was deleted once it "
            "merged is finished on the machine that proposed it"
        )  # fmt: skip
    name = found[0]
    here = [f"{n}-{slug}" for n, slug in _used(home)] + [b for _, b in _change_trees(home)]
    if taken := next((h for h in here if _number(h) == _number(name) and h != name), None):
        return "", f"{taken}, open here, holds the number {name} has on {remote}"
    tree = home / ".claude" / "worktrees" / name
    if tree.exists():
        return "", f"{tree.as_posix()} exists and isn't a checkout of {name}: move or remove it"
    return name, None


def _checkout_commit(home: Path, remote: str, name: str) -> tuple[str, dict | None, str | None]:
    """(the change's own commit on its remote branch `name`, its proposal's entry when the branch's
    tip is the `Close` commit a pull request waits on, why it can't be checked out). Fetches that
    one branch into its remote-tracking ref. A proposed change's tip has no folder, since its
    `Close` removes it, so the change's commit is the one before. What it holds is checked: the
    folder of the branch's name, whose intent has that number and slug."""
    ref = f"refs/remotes/{remote}/{name}"
    spec = f"+refs/heads/{name}:{ref}"
    made = closing._ask_remote(home, "fetch", "-q", "--no-tags", remote, spec)
    if made.returncode != 0:
        return "", None, f"couldn't fetch {name} from {remote}: {made.stderr.strip()}"
    commit = _git(home, "rev-parse", "--verify", "-q", ref) or ""
    entry = None
    if _git(home, "show", "-s", "--format=%s", commit) == f"{CLOSE_PREFIX}{name}":
        entry, why = closing.proposed_entry(home, commit)
        if entry is None:
            return "", None, f"{name} on {remote} ends in a {CLOSE_PREFIX}{name} commit that {why}"
        commit = entry["commit"]
    held = f"{work_rel(home)}/{name}/intent.md"
    text = _git(home, "show", f"{commit}:{held}")
    if text is None:
        return "", None, f"{name} on {remote} holds no {held}, so it isn't that change's branch"
    number, slug = DIR_RE.match(name).groups()
    for key, wanted in (("id", number), ("slug", slug)):
        said = " ".join(frontmatter_list(text, key) or [])
        if said != wanted:
            return "", None, f"{name} on {remote} holds another change: {held} says {key}: {said}"
    return commit, entry, None


def _branch_elsewhere(
    home: Path, remote: str, name: str, commit: str, entry: dict | None
) -> str | None:
    """Why the local branch `name` can't be the change's: it is at another commit than `commit`,
    and nothing here moves it. None with no such branch, or one at `commit` already."""
    at = _git(home, "rev-parse", "--verify", "-q", f"refs/heads/{name}")
    if at in (None, commit):
        return None
    if entry and at == entry["close"]:
        return (
            f"the local branch {name} is at its {CLOSE_PREFIX}{name} commit ({at[:10]}), not the "
            f"change's own ({commit[:10]}). {remote} holds everything on it, so `git branch -d "
            f"{name}` is safe; then check it out again"
        )
    return (
        f"the local branch {name} is at {at[:10]}, and {remote}'s change is at {commit[:10]}: "
        "nothing here moves a branch, so settle which one you want first"
    )


def _ended_on_base(home: Path, cfg: dict) -> set[str]:
    """Each change a `Close` or `Drop` commit names on the base branch's first-parent line, here
    and as last fetched from the remote, and each this clone dropped with no commit
    (`kept_drops()`): none of them is open."""
    trunk = cfg["git"]["base"]
    refs = (f"refs/heads/{trunk}", f"refs/remotes/{cfg['release']['remote']}/{trunk}")
    ended = set(kept_drops(home))
    for ref in refs:
        for subject in (_git(home, "log", "--first-parent", "--format=%s", ref) or "").splitlines():
            for prefix in (CLOSE_PREFIX, DROP_PREFIX):
                if subject.startswith(prefix):
                    ended.add(subject[len(prefix) :].strip())
    return ended


def remote_changes(home: Path, cfg: dict, listed=_UNREAD) -> list[str]:
    """Each change on the remote alone, by branch, for `status`: a remote-tracking ref names it, no
    checkout here has it, and the base branch holds no `Close` or `Drop` of it; nor does a change
    here or on the base branch hold its number under another name (`_numbered_otherwise()`). Read
    from local refs, so as fresh as the last fetch; [] with no base branch, which can't say what is
    closed. `listed` is `_checkouts()`'s, when the caller holds it."""
    if not cfg["git"]["base"]:
        return []
    prefix = f"refs/remotes/{cfg['release']['remote']}/"
    refs = (_git(home, "for-each-ref", "--format=%(refname)", prefix) or "").splitlines()
    here = {branch for _, branch in _change_trees(home, listed)}
    names = [n for r in refs if DIR_RE.match(n := r.removeprefix(prefix)) and n not in here]
    ended = _ended_on_base(home, cfg) if names else set()
    taken = ended | {d.name for d in change_dirs(home, listed)} if names else set()
    kept = (n for n in names if n not in ended and not _numbered_otherwise(n, taken))
    return sorted(kept, key=lambda n: (_number(n), n))


def _numbered_otherwise(name: str, taken: set[str]) -> bool:
    """Whether a change in `taken` holds `name`'s number under another name (784 D3): a branch of
    that name is then only named like a change, and no change's."""
    number = _number(name)
    return any(n != name and _number(n) == number for n in taken)


def remote_proposals(root: Path, cfg: dict, listing: dict | None) -> tuple[list[dict], str | None]:
    """(each teammate's change whose pull request is open, for `status` and the board, by number:
    `{change, title, said, url, command}`; why some may be missing, or None), from the `listing`
    `pr_reading.py` holds, None where nothing is read. One is a change's when it is no fork's, its
    branch has a change's name, no folder here is its own, the base branch holds no `Close` or
    `Drop` of it, and neither holds its number under another name (`_numbered_otherwise()`):
    never by its tip, a `Close` commit, which holds no folder. It is no change here,
    so it is never given to `column()` or `needs_of()`. Reads local refs, never the network."""
    if listing is None:
        return [], None
    note = None
    if listing.get("state") == "unknown":
        note = f"GitHub's open pull requests couldn't be read: {listing.get('why')}"
    elif listing.get("state") == "unread":
        note = "GitHub's open pull requests aren't read yet"
    elif listing.get("more"):
        most = pr_reading.PR_LIMIT
        note = f"only the newest {most} of GitHub's open pull requests were read"
    listed = {p.get("branch") or "": p for p in listing.get("open") or [] if not p.get("fork")}
    theirs = {name: p for name, p in listed.items() if DIR_RE.match(name)}
    if theirs:
        here = {d.name for d in change_dirs(root)}
        theirs = {
            name: p
            for name, p in theirs.items()
            if name not in here and not _numbered_otherwise(name, here)
        }
    if theirs:  # after the folders: it walks the base branch's whole history, at each board poll
        ended = _ended_on_base(main_root(root), cfg)
        theirs = {
            name: p
            for name, p in theirs.items()
            if name not in ended and not _numbered_otherwise(name, ended)
        }
    return [
        {"change": name, "title": p.get("title"), "said": proposal_facts(p), "url": p.get("url"),
         "command": f"sdlc.py checkout {name.split('-', 1)[0]}"}
        for name, p in sorted(theirs.items(), key=lambda one: (_number(one[0]), one[0]))
    ], note  # fmt: skip


# How much of a title and an author someone else wrote a pull request's line shows (784 R7).
UNOWNED_TITLE = 60
UNOWNED_AUTHOR = 40
# What `unowned_proposals()` counts, by why it needs nobody yet, in the order `status` names them.
UNOWNED_QUIET = ("merging", "running", "draft")


def owned_changes(root: Path, theirs: list[dict], listed=_UNREAD) -> set[str]:
    """The names of the changes that own a branch (784 D3): each change folder here, and each
    teammate's change in `theirs`, `remote_proposals()`'s list. `listed` is `_checkouts()`'s, when
    the caller holds it."""
    return {d.name for d in change_dirs(root, listed)} | {p["change"] for p in theirs}


def unowned_proposals(listing: dict | None, owned: set[str]) -> dict:
    """The open pull requests into the base branch that no change owns, for `status`, the board and
    `intake` (784): `{listed, quiet}`, from the `listing` `pr_reading.py` holds, None where nothing
    is read. One is owned when it is no fork's and its branch is the release's, a record's or one
    in `owned`, `owned_changes()`'s (`_owned_branch()`), so a branch only named like a change is
    listed. Of the rest, `quiet` counts those that need nobody yet, by
    `UNOWNED_QUIET` (`_quiet_reason()`), and `listed` gives each other one as `{number, title,
    author, by, said, step, command, yours, url}`, the person's (`yours`) first, then by number.
    None is a change here, so none is given to `column()` or `needs_of()`. Pure: no git, no
    tracker."""
    if not isinstance(listing, dict) or not isinstance(listing.get("open"), list):
        return {"listed": [], "quiet": {}}
    quiet, listed = dict.fromkeys(UNOWNED_QUIET, 0), []
    for p in listing["open"]:
        if not isinstance(p, dict) or _owned_branch(p, owned):
            continue
        number = p.get("number")
        if not isinstance(number, int) or isinstance(number, bool):
            continue
        if why := _quiet_reason(p):
            quiet[why] += 1
            continue
        by = "bot" if p.get("bot") else "fork" if p.get("fork") else "member"
        step, command, yours = _unowned_step(number, by, p)
        listed.append({
            "number": number, "title": _plain_words(p.get("title"), UNOWNED_TITLE),
            "author": _plain_words(p.get("author") or "?", UNOWNED_AUTHOR), "by": by,
            "said": proposal_facts({**p, "auto_merge": None}), "step": step, "command": command,
            "yours": yours, "url": p.get("url"),
        })  # fmt: skip
    listed.sort(key=lambda one: (not one["yours"], one["number"]))
    return {"listed": listed, "quiet": quiet}


def _owned_branch(entry: dict, owned: set[str]) -> bool:
    """Whether a listed pull request is a change's or the plugin's own: the repo's, on a branch in
    `owned`, `RELEASE_BRANCH` or a record's. A fork's never is, whatever its branch is called."""
    if entry.get("fork"):
        return False
    branch = str(entry.get("branch") or "")
    return bool(branch in owned or branch == RELEASE_BRANCH or RECORD_BRANCH_RE.fullmatch(branch))


def _stopped(entry: dict) -> bool:
    """Whether a pull request can't merge until someone acts: a conflict, changes requested, or
    checks failing."""
    return (
        entry.get("mergeable") == "conflicting"
        or bool(entry.get("changes_requested"))
        or entry.get("checks") == "failing"
    )


def _auto_on(entry: dict) -> bool:
    """Whether its auto-merge is on by any method: `auto_method`, or for a listing with none, the
    `auto_merge` it has (784 R11)."""
    if "auto_method" in entry:
        return bool(entry["auto_method"])
    return bool(entry.get("auto_merge"))


def _quiet_reason(entry: dict) -> str | None:
    """Why a pull request no change owns needs nobody yet, one of `UNOWNED_QUIET`, the first that
    applies: a draft; checks running, not stopped; merging itself, not stopped and not behind,
    approved or needing no review. None when it is listed."""
    if entry.get("draft"):
        return "draft"
    if _stopped(entry):
        return None
    if entry.get("checks") == "pending":
        return "running"
    reviewed = entry.get("approved") or not entry.get("review_required")
    if not entry.get("behind") and _auto_on(entry) and reviewed:
        return "merging"
    return None


def _plain_words(value: object, width: int) -> str:
    """Someone else's words, a title or a login, as a line shows them: on one line, every character
    that isn't printable dropped (control characters, escapes, bidi overrides), cut to `width`."""
    text = "".join(c for c in " ".join(str(value or "").split()) if c.isprintable())
    return _cut(text, width)


def _elsewhere_proposal(home: Path, cfg: dict, name: str, entry: dict) -> tuple[dict | None, str]:
    """(the proposal `entry` with its pull request's `url`, and `told`, the commit whose text that
    shows, when GitHub's head for it is the `Close` commit; the line that says so, or why it
    couldn't be read, when both are left out). (None, a line) when this machine's own record already
    has what the remote does, which stays as it is. Never the pull request's number: with one, close
    would take the change as approved here and ask nothing."""
    if proposals(home).get(name, {}).get("pushed") == entry["close"]:
        return None, "  kept     its proposal, as recorded here already"
    mirror, why = tracker(home, cfg), archive_unavailable(home, cfg)
    if why is None and not hasattr(mirror, "proposal"):
        why = f"archive.target {cfg['archive']['target']!r} opens none"
    answer = mirror.proposal(name) if why is None else {}
    if answer.get("state") == "unknown":
        why = answer["why"]
    elif answer and answer["head"] != entry["close"]:
        why = f"#{answer['number']}, {answer['state']}, isn't at {entry['close'][:10]}"
    if why:
        return entry, f"  ⚠  its pull request couldn't be read, so close looks for it: {why}"
    return {**entry, "url": answer["url"], "told": entry["commit"]}, f"  proposed {answer['url']}"


def _make_checkout(
    home: Path, cfg: dict, name: str, commit: str, entry: dict | None, adopt: dict | None
) -> tuple[Path | None, str | None]:
    """Make change `name`'s worktree at `commit`: (path, what git said though it was made, or
    None) or (None, why). Under `_main_lock()`, where what another session may have done since is
    checked again. A proposed change's record, `adopt`, is written first and taken back when the
    worktree can't be made, so no worktree stands that close would refuse for want of it. The branch
    starts from the sha, so it has no upstream: close's `branch -d` would measure it against one,
    and a `git pull` would bring in the `Close` commit, which deletes the change's folder."""
    remote = cfg["release"]["remote"]
    if why := _checked_out(home, name) or _branch_elsewhere(home, remote, name, commit, entry):
        return None, why
    there = _git(home, "rev-parse", "--verify", "-q", f"refs/heads/{name}") is not None
    undo = None
    if adopt:
        undo, why = closing.adopt_proposal(home, name, adopt)
        if why:
            return None, why
    tree, why = _add_worktree(home, name, commit, there)
    if tree is None:
        # A host's `post-checkout` hook that fails has git fail with the worktree standing.
        tree = next((t for t, b in _change_trees(home) if b == name), None)
        if tree is None:
            left = undo() if undo else None
            return None, f"git worktree add failed: {why}" + (f". {left}" if left else "")
        lock_worktree(home, tree, name)
    # The counter as `new` leaves it, only where the branch's own doesn't cover its number: one
    # pushed before its counter was committed would free the number once it closed.
    if ids_mode(home, cfg) == "local":
        counted = _read_number(tree / HOST_DIR / LAST_ID)
        if counted is None or counted < _number(name):
            _write_state(tree, LAST_ID, f"{name.split('-', 1)[0]}\n")
    return tree, why


SETUP_TIMEOUT = 15 * 60  # seconds for `worktree_setup`, as the factory's; a hung one is stopped


def _run_worktree_setup(home: Path, command: str, tree: Path) -> str:
    """Run the base branch's `commands.worktree_setup` once, from the main checkout, `{worktree}`
    and `{main}` filled as written, as `/sdlc:intent` runs it after `new`: the line that says it
    ran, or, on one `⚠` line, the command, how it ended and the end of what it said. In a process
    group of its own, so a timeout ends all it started. Never raises: the worktree stands."""
    filled = command.replace("{worktree}", tree.as_posix()).replace("{main}", home.as_posix())
    try:
        proc = subprocess.Popen(
            _sh(filled), cwd=home, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, encoding="utf-8", errors="replace", env=host_env(),
            **_own_group(),
        )  # fmt: skip
        said, _ = _communicate_whole(proc, SETUP_TIMEOUT)
        ended = f"exit {proc.returncode}: {' '.join((said or 'no output').split())[-300:]}"
    except subprocess.TimeoutExpired as e:
        # No text when the last read gave up too (`_kill_group()`).
        said = " ".join(e.stdout.split())[-300:] if isinstance(e.stdout, str) else ""
        ended = f"timed out after {SETUP_TIMEOUT}s: {said or 'no output'}"
    except OSError as e:
        ended = f"couldn't run: {e}"
    else:
        if proc.returncode == 0:
            return f"  ran      worktree_setup: {filled}"
    return f"  ⚠  worktree_setup went wrong, so run it again: {filled} ({ended})"


def cmd_checkout(root: Path, ident: str) -> int:
    """Check change `ident` out from its remote branch, so it can go on from this machine: its
    worktree at `.claude/worktrees/NNN-slug`, where every other step finds it as one `new` made.

    What needs no fetch is checked first (`_checkout_target()`), then the one branch is fetched
    and what it holds checked (`_checkout_commit()`): a refusal leaves behind at most fetched
    objects and that remote-tracking ref. For a change waiting on its pull request, the record close
    goes on from is made too, from its `Close` commit (`_elsewhere_proposal()`), then the worktree,
    both under `_main_lock()` (`_make_checkout()`). The base branch's `commands.worktree_setup`,
    never the change's own, runs last, with the lock let go. It never pushes, forces, moves a branch
    that exists, claims a number or writes in the main checkout's tree."""
    home = main_root(root)
    cfg = load_config(home)[0]
    remote = cfg["release"]["remote"]

    def refuse(why: str) -> int:
        print(f"⚠  {why}", file=sys.stderr)
        return 1

    name, why = _checkout_target(home, cfg, ident)
    if why:
        return refuse(why)
    commit, entry, why = _checkout_commit(home, remote, name)
    if why or (why := _branch_elsewhere(home, remote, name, commit, entry)):
        return refuse(why)
    adopt, proposed = _elsewhere_proposal(home, cfg, name, entry) if entry else (None, None)
    with closing._main_lock(home):
        tree, why = _make_checkout(home, cfg, name, commit, entry, adopt)
    if tree is None:
        return refuse(why)
    print(f"  created  worktree {tree.as_posix()}  (branch {name}, at {commit[:10]} from {remote})")
    if why:
        print(f"  ⚠  git worktree add made it, then failed: {why}")
    if proposed:
        print(proposed)
    # As the base branch has it, committed, so a change can't choose what runs here.
    base = _config_at(home, f"refs/heads/{cfg['git']['base']}")
    setup = base["commands"]["worktree_setup"] if base else None
    if base is None:
        print(f"  ⚠  {cfg['git']['base']}'s {HOST_DIR}/config.toml won't parse: nothing set it up")
    elif setup:
        print(_run_worktree_setup(home, setup, tree))
    else:
        print("  no commands.worktree_setup is configured, so nothing was run in it")
    unproposed = base and base["git"]["land"] == "pr" and entry is None
    if unproposed:
        print(f"  ⚠  {name} was pushed by hand and never proposed: with [git] land = \"pr\", "
              f"/sdlc:close refuses it while {remote} holds that branch")  # fmt: skip
    if name in _ended_on_base(home, cfg):
        print(f"  ⚠  {cfg['git']['base']} holds its Close or Drop already. If another machine "
              "finished it, closing it here archives it and runs its deploy again")  # fmt: skip
    ends = any(rec["branch"] == name for rec in ready_to_close(home))
    step = f"/sdlc:close {name.split('-', 1)[0]}" if ends else "/sdlc:status says what it needs"
    if ends and unproposed:
        # Everything on it is on the local branch, and the lease refuses if it has moved since.
        off = f"git push --force-with-lease={name}:{commit} {remote} :refs/heads/{name}"
        step = f"take {name} off {remote} with `{off}`, then {step}"
    print(f"\n■ {name}\n    in: {tree.as_posix()}\n    next: {step}")
    return 0


@command(
    "checkout",
    "check a change out from its remote branch, to go on with it on this machine",
    arg("id", help="the change, e.g. 023, whose NNN-slug branch is on the remote"),
)
def cli_checkout(root: Path, home: Path, args) -> int:
    return cmd_checkout(root, args.id)


def render_template(
    home: Path, name: str, nid: str, slug: str, stamp: str, heading: str
) -> tuple[str, str]:
    """Template `name` as `new` scaffolds it, its placeholders filled, and whose it was (`host` or
    `plugin`): the one rendering `new` and `upgrade` share."""
    source, origin = template_path(home, name)
    text = source.read_text(encoding="utf-8")
    text = (
        text.replace("NNN", nid)
        .replace("SLUG", slug)
        .replace("YYYY-MM-DD", stamp)
        .replace("TITLE", heading)
    )
    return text, origin


# A change's title, as `new` wrote it into the intent's heading: `# NNN — TITLE`.
TITLE_RE = re.compile(r"^# \d{3,} — (.+?)\s*$", re.M)
# What `upgrade` takes a Tier 1 change from, and the files it scaffolds as a Tier 2: the spec
# alone, since the factory runs it and a factory build's plan is its builder's choice (597).
UPGRADE_FROM = run_records.starts_from(run_records.STAGE_LIFECYCLE, "upgrade")
UPGRADE_SCAFFOLDS = ("spec.md",)


def cmd_upgrade(root: Path, ident: str) -> int:
    """Upgrade a Tier 1 change to Tier 2 in its own checkout: `tier: 2`, `stage: plan` and
    `updated:` edited in place by `stamp_shipped`'s rule, every other byte of `intent.md` kept,
    and `spec.md` scaffolded from the template `new` uses, only where missing: a `spec.md` or a
    `plan.md` there already is `kept`, never written over, and no `plan.md` is scaffolded (597).
    Refused, writing nothing, on the base branch, for an id this checkout's branch doesn't name,
    a change already at Tier 2, or one at any stage but `plan` or `build`. The factory runs it,
    through `factory.py upgrade`, once the person's answer to a blocking decision says so; it is
    one-way, and there is no downgrade."""
    home = main_root(root)
    report: dict = {"change": None, "tier": None, "stage": None, "created": [], "kept": [],
                    "refusals": []}  # fmt: skip

    def emit(code: int) -> int:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return code

    git_cfg = load_config(home)[0]["git"]
    trunk = git_cfg["base"]
    if why := trunk_refusal(home, trunk, git_cfg["base_source"]):
        report["refusals"].append(why)
        return emit(1)
    branch = _git(root, "branch", "--show-current") or ""
    if branch == trunk:
        report["refusals"].append(
            f"this checkout is on the base branch {trunk}: upgrade a change from its own worktree"
        )
        return emit(1)
    if not DIR_RE.match(branch) or not names_change(branch, ident):
        report["refusals"].append(
            f"{ident} isn't this checkout's change: it is on {branch or '?'!r}; run upgrade from "
            "the change's own worktree"
        )
        return emit(1)
    folder = work_dir(root) / branch
    intent = folder / "intent.md"
    if not intent.is_file():
        report["refusals"].append(f"{work_rel(root)}/{branch}/intent.md doesn't exist")
        return emit(1)
    report["change"] = branch
    text = intent.read_text(encoding="utf-8")
    tier = (frontmatter_list(text, "tier") or [""])[0]
    stage = (frontmatter_list(text, "stage") or [""])[0]
    if tier == "2":
        report["refusals"].append(f"{branch} is already Tier 2: a change is upgraded once")
    elif tier != "1":
        report["refusals"].append(f"{branch} has no tier: 1 line to upgrade from")
    elif stage not in UPGRADE_FROM:
        report["refusals"].append(
            f"{branch} is at stage: {stage}; upgrade takes a Tier 1 change at stage: "
            f"{' or '.join(UPGRADE_FROM)}"
        )
    missing = [n for n in UPGRADE_SCAFFOLDS if not template_path(home, n)[0].is_file()]
    if missing:
        report["refusals"].append(f"missing template(s) in {TEMPLATE_DIR}: {', '.join(missing)}")
    stamp = date.today().isoformat()
    stamped, unplaced = _stamp(text, {"tier": "2", "stage": "plan", "updated": stamp})
    if unplaced:
        report["refusals"].append(f"intent.md has no {', '.join(unplaced)} line")
    if report["refusals"]:
        return emit(1)
    nid, slug = branch.split("-", 1)
    found = TITLE_RE.search(text)
    heading = found.group(1) if found else slug.replace("-", " ")
    for name in (*UPGRADE_SCAFFOLDS, "plan.md"):
        if (folder / name).exists():
            report["kept"].append(name)
            continue
        if name not in UPGRADE_SCAFFOLDS:
            continue
        rendered, _ = render_template(home, name, nid, slug, stamp, heading)
        (folder / name).write_text(rendered, encoding="utf-8", newline="\n")
        report["created"].append(name)
    intent.write_text(stamped, encoding="utf-8", newline="\n")
    report.update(tier=2, stage="plan")
    return emit(0)


@command(
    "upgrade",
    "make this checkout's Tier 1 change a Tier 2, its spec scaffolded",
    arg("id", help="the change, e.g. 023"),
)
def cli_upgrade(root: Path, home: Path, args) -> int:
    return cmd_upgrade(root, args.id)


# The frontmatter key `mark-spec` writes: the blob id of `spec.md` as the person approved it, which
# `hand_spec_counts()` reads back at close and in the retrospective.
SPEC_HASH = "spec_hash"
# A git object id, sha1 or sha256: what `spec_hash:` must hold before it is handed to git.
OBJECT_ID_RE = re.compile(r"^(?:[0-9a-f]{40}|[0-9a-f]{64})$")


def hand_spec_counts(home: Path, ref: str, folder: str) -> dict | None:
    """What a spec written by hand left for its `Sdlc-Spec` line (307 R8, R9), at `ref` (close's
    branch, the retrospective's change commit) in `folder`, `spec_counts()`' shape:
    `{"draft": <the approved text>, "writer": False}`, which `metrics.spec_line()` turns into
    `model=hand` with drift. The approved text is the landed `spec.md` when its blob id is the
    intent's `spec_hash:`, else that blob read back (`cat-file`). None, so the line keeps
    `requirements` and `model` alone, with no `spec_hash:`, one that isn't an object id, no
    `spec.md`, or a blob the object store no longer holds. Close and `retro.spec_view()` reach it
    through `with_hand_spec()`."""
    intent = _git(home, "show", f"{ref}:{folder}/intent.md")
    hashed = ((frontmatter_list(intent or "", SPEC_HASH) or [""])[0]).strip()
    if not OBJECT_ID_RE.match(hashed):
        return None
    landed = _git(home, "rev-parse", "--verify", "-q", f"{ref}:{folder}/spec.md")
    if not landed:
        return None
    if landed == hashed:
        draft = _git(home, "show", f"{ref}:{folder}/spec.md")
    else:
        draft = _git(home, "cat-file", "blob", hashed)
    return None if draft is None else {"draft": draft, "writer": False}


def with_hand_spec(counts: dict | None, home: Path, ref: str, folder: str) -> dict | None:
    """`run_records.spec_counts()`' result with a hand spec's drift added (307 R8, D1):
    whenever it has no spec-writer (None, or a run's counts with `writer` false), the
    `hand_spec_counts()` draft is merged in, so a spec written with `/sdlc:spec` that the factory
    then built keeps the run's escalation and restart fields and gains drift. A spec-writer's
    counts, and a hand spec with nothing marked, come back as they were."""
    if counts and counts.get("writer"):
        return counts
    hand = hand_spec_counts(home, ref, folder)
    return counts if hand is None else {**(counts or {}), **hand}


def cmd_mark_spec(root: Path, ident: str) -> int:
    """Record the spec a person just approved (307 R5, R6): `spec.md`'s content written into the
    object store by `git hash-object -w`, and the blob id git gives written as `spec_hash:` in
    `intent.md`'s frontmatter, in place by `stamp_shipped`'s rule (an earlier line replaced, else
    one added before the closing `---`), every other byte kept. Refused, writing nothing, on the
    base branch, for an id this checkout's branch doesn't name, a change that isn't Tier 2, one
    at `stage: shipped` or `dropped`, and a `spec.md` missing or still the scaffold. The blob is
    unreferenced, as ship's deep-diff rounds' are: `git gc` may prune it, which close reads as
    no drift known, never as none."""
    home = main_root(root)
    report: dict = {"change": None, "spec_hash": None, "refusals": []}

    def emit(code: int) -> int:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return code

    git_cfg = load_config(home)[0]["git"]
    trunk = git_cfg["base"]
    if why := trunk_refusal(home, trunk, git_cfg["base_source"]):
        report["refusals"].append(why)
        return emit(1)
    branch = _git(root, "branch", "--show-current") or ""
    if branch == trunk:
        report["refusals"].append(
            f"this checkout is on the base branch {trunk}: mark a spec from its change's worktree"
        )
        return emit(1)
    if not DIR_RE.match(branch) or not names_change(branch, ident):
        report["refusals"].append(
            f"{ident} isn't this checkout's change: it is on {branch or '?'!r}; run mark-spec "
            "from the change's own worktree"
        )
        return emit(1)
    folder = work_dir(root) / branch
    intent, spec = folder / "intent.md", folder / "spec.md"
    if not intent.is_file():
        report["refusals"].append(f"{work_rel(root)}/{branch}/intent.md doesn't exist")
        return emit(1)
    report["change"] = branch
    text = intent.read_text(encoding="utf-8")
    tier = (frontmatter_list(text, "tier") or [""])[0]
    stage = (frontmatter_list(text, "stage") or [""])[0]
    if tier != "2":
        report["refusals"].append(f"{branch} is Tier {tier or '?'}: only a Tier 2 has a spec")
    if stage in ("shipped", "dropped"):
        report["refusals"].append(f"{branch} is at stage: {stage}; its spec is no longer marked")
    if not spec.is_file():
        report["refusals"].append(f"{work_rel(root)}/{branch}/spec.md doesn't exist")
    elif is_unfilled(spec):
        report["refusals"].append(f"{work_rel(root)}/{branch}/spec.md is still the scaffold")
    lines = text.splitlines()
    close = next((i for i, ln in enumerate(lines) if i and ln.strip() == "---"), None)
    if not lines or lines[0].strip() != "---" or close is None:
        report["refusals"].append("intent.md has no --- frontmatter block")
    if report["refusals"]:
        return emit(1)
    rel = f"{work_rel(root)}/{branch}/spec.md"
    blob = _git(root, "hash-object", "-w", "--", rel)
    if not blob or not OBJECT_ID_RE.match(blob):
        report["refusals"].append(f"git hash-object -w couldn't write {rel}")
        return emit(1)
    line = f"{SPEC_HASH}: {blob}"
    at = next((i for i in range(1, close) if lines[i].split(":", 1)[0].strip() == SPEC_HASH), None)
    if at is None:
        lines.insert(close, line)
    else:
        lines[at] = line
    intent.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    report["spec_hash"] = blob
    return emit(0)


@command(
    "mark-spec",
    "record the approved spec.md's blob as spec_hash: in this checkout's change's intent",
    arg("id", help="the change, e.g. 023"),
)
def cli_mark_spec(root: Path, home: Path, args) -> int:
    return cmd_mark_spec(root, args.id)


def _report_drop(issue: str, err: str | None) -> None:
    """Say what became of an issue `new` opened and then gave up on: printed either way, since
    `opened` is the last word otherwise, and it reads as if the issue were still open."""
    if err:
        print(f"⚠  {issue} is still open: close it by hand ({err})", file=sys.stderr)
    else:
        print(f"  closed   {issue}  (not planned)")


def stamp_shipped(text: str, stamp: str) -> tuple[str, list[str]]:
    """Set `stage: shipped` and the `updated:`/`shipped:` dates by editing those frontmatter lines.

    Deliberately **not** `frontmatter.dumps()`. Round-tripping the block through YAML rewrites
    all of it: keys come back alphabetized, an empty `idea:` becomes `idea: null`, and `id: 001` is
    re-read as the integer 1 — so a shipped intent silently stops matching every open one, and the
    tool that exists to do the bookkeeping is the thing corrupting it. An `intent.md` is
    hand-authored, hand-ordered prose; this is the Edit-not-Write rule applied to `.sdlc/work/`.

    Returns the new text plus the keys it could not place, so a pattern that matches nothing is
    reported instead of written past.
    """
    return _stamp(text, {"stage": "shipped", "updated": stamp, "shipped": stamp}, "shipped")


def stamp_dropped(text: str, stamp: str, reached: str) -> tuple[str, list[str]]:
    """Set `stage: dropped`, `updated:` and `dropped_at:` (the stage it got to) in place, by
    `stamp_shipped`'s rule."""
    return _stamp(text, {"stage": "dropped", "updated": stamp, "dropped_at": reached}, "dropped_at")


def _stamp(text: str, wanted: dict[str, str], new_key: str | None = None) -> tuple[str, list[str]]:
    """Each `wanted` frontmatter line rewritten in place; `new_key`, the one a first stamp adds,
    anchored under `updated:` (none for a stamp that adds no key). The new text and the keys it
    couldn't place."""
    lines = text.splitlines()
    close = next((i for i, ln in enumerate(lines) if i and ln.strip() == "---"), None)
    if not lines or lines[0].strip() != "---" or close is None:
        return text, ["a --- frontmatter block"]

    seen: set[str] = set()
    for i in range(1, close):
        key = lines[i].split(":", 1)[0].strip()
        if key in wanted:
            lines[i] = f"{key}: {wanted[key]}"
            seen.add(key)

    unplaced = [k for k in wanted if k not in seen]
    if new_key in unplaced:
        # First stamp, so the key doesn't exist yet. Anchor it under `updated:` so the two sit
        # together. If there's no `updated:` line it stays unplaced below and the caller refuses.
        anchor = next(
            (i for i in range(1, close) if lines[i].split(":", 1)[0].strip() == "updated"), None
        )
        if anchor is not None:
            lines.insert(anchor + 1, f"{new_key}: {wanted[new_key]}")
            unplaced.remove(new_key)

    return "\n".join(lines) + "\n", unplaced


def _one_change(root: Path, ident: str, listed=_UNREAD) -> Path | None:
    """The change folder `ident` names, in whichever checkout holds it; None, with the reason
    printed, when it names none or several. `listed` is `_checkouts()`'s, when the caller holds
    it."""
    matches = [p for p in change_dirs(root, listed) if names_change(p.name, ident)]
    if not matches:
        print(f"⚠  no change matching {ident!r}", file=sys.stderr)
        return None
    if len(matches) > 1:
        print(f"⚠  {ident!r} is ambiguous: {', '.join(p.name for p in matches)}", file=sys.stderr)
        return None
    return matches[0]


def cmd_sync(root: Path, ident: str | None) -> int:
    """Mirror a change to its tracker as it is now, and say what changed, as JSON. Never creates
    an issue and never touches the change's folder. Exit 0 when it synced or there was nothing to
    sync (no tracker, one with no live view, no issue yet); 1 when the tracker refused."""
    if ident is None:
        here = _git(root, "branch", "--show-current") or ""
        ident = here if DIR_RE.match(here) else None
    if not ident:
        print("⚠  no change named, and this checkout isn't on an NNN-slug branch", file=sys.stderr)
        return 1
    path = _one_change(root, ident)
    if path is None:
        return 1
    home = main_root(root)
    # What the change lacks that its skills write, refused before any tracker is reached, with a
    # tracker or without one (428).
    if gaps := artifact_gaps(path, home, "sync"):
        print(gap_lines(path, gaps) + " Not syncing.", file=sys.stderr)
        return 1
    cfg, _, _ = load_config(home)
    why = archive_unavailable(home, cfg)
    report = {"nothing": why} if why else tracker(home, cfg).sync(_tracker_change(home, path))
    if "nothing" in report:
        report = {"nothing to sync": report["nothing"]}
    elif not report.get("error"):
        # Each issue the change takes on hears so now, not at the next marking, and one that left
        # its line, with nothing else recording it, goes back to triage; never fatal.
        closes = set(load_change(path, home).get("closes") or [])
        found, _ = _intake_tracker(home, cfg)
        if found is not None:
            marked = mark_issues(home, found, closes) if closes else {"done": [], "failed": []}
            sent = withdraw_issues(home, found, path.name, closes)
            report.setdefault("done", []).extend(marked["done"] + sent["done"])
            report.setdefault("skipped", []).extend(marked["failed"] + sent["failed"])
    print(json.dumps({"change": path.name, **report}, indent=2, ensure_ascii=False))
    return 1 if report.get("error") else 0


@command(
    "sync",
    "rewrite the change's tracker issue from its artifacts as they are now",
    arg("id", nargs="?", help="the change, e.g. 023 (default: this checkout's)"),
)
def cli_sync(root: Path, home: Path, args) -> int:
    return cmd_sync(root, args.id)


def cmd_lookup(root: Path, names: list[str]) -> int:
    """The values each issue field the project doc turns on can take, as JSON, for /sdlc:intent to
    offer and nothing else. Writes nothing: a tracker's list is read, a fixed list is echoed, and
    a host command is the host's own read-only listing, run like `close_list`."""
    home = main_root(root)
    cfg, _, _ = load_config(root)
    fields, problems = project_doc(root, cfg)
    unknown = [n for n in names if n not in PROJECT_FIELDS]
    problems += [
        f"{n!r} isn't an issue field; they are {', '.join(PROJECT_FIELDS)}" for n in unknown
    ]
    asked = [n for n in names if n in PROJECT_FIELDS] if names else list(fields)
    why = archive_unavailable(home, cfg)
    found = None if why else tracker(home, cfg)
    out: dict[str, dict] = {}
    for name in asked:
        field = fields.get(name)
        row: dict = {"lookup": field["lookup"] if field else None, "values": [], "error": None}
        if field is None:
            row["error"] = "the project doc doesn't turn it on"
        elif field["lookup"] == "list":
            row["values"] = field["values"]
        elif field["lookup"] == "command":
            try:
                ran = subprocess.run(
                    _sh(field["command"].replace("{field}", name)),
                    cwd=home, capture_output=True, encoding="utf-8", errors="replace",
                    env=host_env(),
                )  # fmt: skip
            except OSError as e:
                row["error"] = f"the lookup command didn't run: {e}"
            else:
                if ran.returncode == 0:
                    row["values"] = [ln.strip() for ln in ran.stdout.splitlines() if ln.strip()]
                else:
                    why_not = ran.stderr.strip() or "no output"
                    row["error"] = f"the lookup command exited {ran.returncode}: {why_not}"
        elif found is None or not hasattr(found, "lookup"):
            row["error"] = f"no tracker to ask: {why or 'it has no lookups'}"
        else:
            row["values"], row["error"] = found.lookup(name)
            row["values"] = row["values"] or []
        out[name] = row
    print(json.dumps({"fields": out, "problems": problems}, indent=2, ensure_ascii=False))
    return 1 if unknown or (problems and not fields) else 0


@command(
    "lookup",
    "the values the project doc's issue fields can take, as JSON; writes nothing",
    arg("field", nargs="*", help="milestone, project, assignees (default: all on)"),
)
def cli_lookup(root: Path, home: Path, args) -> int:
    return cmd_lookup(root, args.field)


def _undone_report(root: Path, path: Path) -> dict:
    """A change's undone notes.md items, for `undone` and `preflight`."""
    return {
        "change": path.name,
        "notes": _shown(path / "notes.md", root),
        "items": [{"line": i["line"], "text": i["text"]} for i in open_items(path)],
    }


def cmd_undone(root: Path, ident: str) -> int:
    """A change's undone notes.md items as JSON, for /sdlc:ship's Step 0. Writes nothing."""
    path = _one_change(root, ident)
    if path is None:
        return 1
    print(json.dumps(_undone_report(root, path), indent=2, ensure_ascii=False))
    return 0


@command(
    "undone",
    "a change's unticked `- [ ]` items in notes.md, as JSON; writes nothing",
    arg("id", help="the 3-digit id, e.g. 025"),
)
def cli_undone(root: Path, home: Path, args) -> int:
    return cmd_undone(root, args.id)


# How many sensitive paths ship's question names before it says how many more.
RISK_SHOWN = 5


def risk_paths(paths: list[str], patterns: list[str]) -> list[str]:
    """The `paths` any of `patterns` names, in order: an entry ending in `/` names every path under
    it, any other is an fnmatch glob over the repo-relative path, its `*` crossing `/`."""

    def named(p: str) -> bool:
        return any(
            p.startswith(pat) if pat.endswith("/") else fnmatch.fnmatchcase(p, pat)
            for pat in patterns
        )

    return [p for p in paths if named(p)]


def _diff_rows(root: Path, path: Path, found=_UNREAD) -> list[tuple[str, str, str | None]] | None:
    """What change `path`'s checkout changes against its merge base with the base branch, as
    `changed_paths()` gives it, for ship's question and its preview alike: `found`, when the
    caller has read it (`_change_diff()`). None with no base branch or no merge base."""
    found = _change_diff(root, path) if found is _UNREAD else found
    return None if found is None else found[1]


def _change_diff(root: Path, path: Path) -> tuple[str, list[tuple[str, str, str | None]]] | None:
    """`changed_paths()` for change `path`'s checkout against the base branch, read from the main
    checkout's config; None with no base branch or no merge base. Read once by a command that
    hands it to each part (`preflight`, `ship`, 671 R3, R5)."""
    trunk = load_config(main_root(root))[0]["git"]["base"]
    return changed_paths(checkout_of(path), trunk) if trunk else None


def _risk_report(root: Path, path: Path, found=_UNREAD) -> dict | None:
    """What a change's diff against the base branch (`found`, `_change_diff()`'s, read here when
    not given) touches of `review.sensitive` and `review.irreversible`, for `preflight` and ship's
    question: a rename counts by both its paths. `deep` when a sensitive path is touched. None
    when the checkout has no merge base."""
    cfg = load_config(main_root(root))[0]
    rows = _diff_rows(root, path, found)
    if rows is None:
        return None
    paths = list(dict.fromkeys(p for _, p_, to in rows for p in (p_, to) if p))
    sensitive = risk_paths(paths, cfg["review"]["sensitive"])
    irreversible = risk_paths(paths, cfg["review"]["irreversible"])
    return {"sensitive": sensitive, "irreversible": irreversible, "deep": bool(sensitive)}


def _nits_report(
    root: Path, path: Path | None, touching: list[str] | None, found=_UNREAD, listed=_UNREAD
) -> dict | None:
    """The open nits with their age, for `nits` and `preflight`: those change `path`'s diff
    against the base branch touches (`found`, `_change_diff()`'s, read here when not given), or
    the `touching` paths do, or all. Each names the open change that builds it (`building`, its
    `idea:` or `fixes:` line) and the one that takes it on a `Nits taken in:` or held `Retire`
    line (`taken_by`, `_nit_claims()`), else null; `listed` is `_checkouts()`'s, when the caller
    holds it. None when the change's checkout has no merge base with the base branch."""
    nits, problems = nit_entries(root)
    paths = list(touching or [])
    if path is not None:
        found = _change_diff(root, path) if found is _UNREAD else found
        if found is None:
            return None
        paths += [p for _, path_, to in found[1] for p in (path_, to) if p]
    if path is not None or touching is not None:
        nits = [n for n in nits if nit_touches(n, paths)]
    today = date.today()
    if nits and listed is _UNREAD:
        listed = _checkouts(root)
    claims = _open_claims(main_root(root), listed)
    taken = _nit_claims(main_root(root), [n["id"] for n in nits], listed) if nits else {}
    for n in nits:
        n["age_days"] = _age_days({"created": n["raised"] or ""}, today)
        n["building"] = _claimed_by(n, claims)
        n["taken_by"] = taken.get(n["id"])
    return {"path": _shown(register_path(work_dir(root)), root), "nits": nits, "problems": problems}


def cmd_nits(root: Path, touching: list[str] | None, change: str | None) -> int:
    """The open nits, the register's `[nit]` entries, as JSON, with their age, for intent and
    spec to offer and ship to retire. `--change` keeps those a change's diff against the base
    branch touches, `--touching` those the given paths do. Writes nothing."""
    path = None
    if change:
        path = _one_change(root, change)
        if path is None:
            return 1
    out = _nits_report(root, path, touching)
    if out is None:
        trunk = load_config(main_root(root))[0]["git"]["base"]
        print(f"⚠  no merge base with {trunk!r}: is this a git checkout?", file=sys.stderr)
        return 1
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 1 if out["problems"] else 0


@command(
    "nits",
    "the open [nit] entries in the inbox, as JSON; writes nothing",
    arg("--touching", nargs="*", help="only those these paths touch"),
    arg("--change", help="only those this change's diff against main touches"),
)
def cli_nits(root: Path, home: Path, args) -> int:
    return cmd_nits(root, args.touching, args.change)


GROUP_KEYS = ("as", "tier", "after")


def _parse_group(text: str) -> tuple[dict, list[str]]:
    """One batch group, `<id> <id> as <slug> tier <n> after <slug>`, as its ids, slug, tier and
    `after`, and the words it couldn't read. The `— words` are the skill's, removed before this."""
    group: dict = {"ids": [], "slug": None, "tier": None, "after": None}
    bad: list[str] = []
    words = text.split()
    i = 0
    while i < len(words):
        word = words[i]
        if ENTRY_ID_RE.match(word):
            group["ids"].append(word)
        elif word in GROUP_KEYS and i + 1 < len(words):
            value = words[i + 1]
            i += 1
            if word == "tier":
                group["tier"] = int(value) if value.isdigit() else value
            else:
                group["slug" if word == "as" else "after"] = slugify(value) or value
        else:
            bad.append(word)
        i += 1
    return group, bad


def _group_order(groups: list[dict]) -> tuple[list[str], list[str]]:
    """The groups' slugs in creation order, each after the one its `after` names and in the given
    order otherwise, and the slugs a cycle leaves unplaced."""
    placed: list[str] = []
    waiting = [g for g in groups if g["slug"]]
    while waiting:
        ready = next((g for g in waiting if not g["after"] or g["after"] in placed), None)
        if ready is None:
            break
        placed.append(ready["slug"])
        waiting.remove(ready)
    return placed, [g["slug"] for g in waiting]


def cmd_groups(root: Path, texts: list[str]) -> int:
    """A batch of changes for `/sdlc:intent`, one group an argument, read against the register
    and the open changes, as JSON: each group's ids (kind, title, `Issue:` numbers), slug, tier,
    `after`, the open change already holding its slug (`created`, which makes a rerun skip it) and
    the number its `after` was created as (`depends_on`); `drafted`, false while that change's
    intent is still the scaffold `new` wrote (a run stopped between the two); the creation
    `order`; and `refusals`, each naming its group, which a batch must have none of before its
    question. A slug only a shipped or dropped folder holds is refused, as `new` would refuse it.
    Writes nothing: every number still comes from `new`, one change at a time."""
    home = main_root(root)
    entries = {e["id"]: e for e in inbox_entries(home)}
    claims = _open_claims(home)
    # Every folder on disk, as `new` checks a slug: an open one is this batch's own, made by an
    # earlier run, and a shipped or dropped one a slug `new` would refuse.
    folders = {DIR_RE.match(p.name).group(2): p for p in change_dirs(home)}
    refusals: list[str] = []
    groups: list[dict] = []
    seen_ids: dict[str, str] = {}
    for n, text in enumerate(texts, 1):
        group, bad = _parse_group(text)
        name = group["slug"] or f"group {n}"
        say = refusals.append
        if bad:
            say(f"{name}: can't read {' '.join(bad)!r}")
        if not group["ids"]:
            say(f"{name}: names no register id")
        if not group["slug"]:
            say(f"{name}: has no `as <slug>`")
        if group["tier"] not in (1, 2):
            say(f"{name}: tier must be 1 or 2, not {group['tier']!r}")
        created, drafted = None, None
        if (folder := folders.get(group["slug"])) is not None:
            stage = load_change(folder, home)["stage"]
            if stage in ("shipped", "dropped"):
                say(f"{name}: taken by {folder.name} ({stage})")
            else:
                created, drafted = folder.name, not is_unfilled(folder / "intent.md")
        ids = []
        for ident in group["ids"]:
            entry = entries.get(ident)
            if ident in seen_ids:
                say(f"{name}: {ident} is in {seen_ids[ident]} too")
            seen_ids.setdefault(ident, name)
            if entry is None:
                say(f"{name}: {ident} isn't in the register")
                ids.append({"id": ident, "kind": None, "title": None, "issues": []})
                continue
            holders = {c for r, c in claims if ref_matches(r, entry)} - {created}
            if holders:
                say(f"{name}: {ident} is taken by {', '.join(sorted(holders))}")
            elif entry["status"] == "building" and not created:
                say(f"{name}: {ident} is tagged [building]")
            issues = entry_issues(entry)
            if issues is None:
                say(f"{name}: {ident}'s Issue: line isn't #N, …")
            kind = "idea" if entry["status"] == "seed" else entry["status"]
            ids.append({"id": ident, "kind": kind, "title": entry["title"],
                        "issues": issues or []})  # fmt: skip
        groups.append(
            {**group, "ids": ids, "created": created, "drafted": drafted, "depends_on": None}
        )

    slugs = [g["slug"] for g in groups if g["slug"]]
    for slug in sorted({s for s in slugs if slugs.count(s) > 1}):
        refusals.append(f"{slug}: two groups take this slug")
    by_slug = {g["slug"]: g for g in groups if g["slug"]}
    for g in groups:
        if g["after"] and g["after"] not in by_slug:
            refusals.append(f"{g['slug']}: `after {g['after']}` names no group of this batch")
        elif g["after"] and (made := by_slug[g["after"]]["created"]):
            g["depends_on"] = made.split("-", 1)[0]
    order, cycle = _group_order([g for g in groups if g["after"] in (None, *by_slug)])
    if cycle:
        refusals.append(f"{', '.join(cycle)}: their `after`s make a cycle")
    print(json.dumps({"groups": groups, "order": order, "refusals": refusals}, indent=2,
                     ensure_ascii=False))  # fmt: skip
    return 1 if refusals else 0


@command(
    "groups",
    "a batch of changes for /sdlc:intent, read and ordered, as JSON; writes nothing",
    arg("group", nargs="+", help='one group each: "<id> … as <slug> tier <n>"'),
)
def cli_groups(root: Path, home: Path, args) -> int:
    return cmd_groups(root, args.group)


def cmd_bugs(root: Path, touching: list[str] | None, introduced: list[str] | None) -> int:
    """The open bugs, the register's `[bug]` entries, as JSON with their age and the process
    doc's severity words. `--touching` keeps those the given paths touch; `--introduced` names, for
    each path, the closed change that last touched it, a candidate for `Introduced by:`. Writes
    nothing."""
    cfg = load_config(root)[0]
    words = severities(root, cfg)
    bugs, problems = bug_entries(root, words)
    if touching is not None:
        bugs = [b for b in bugs if nit_touches(b, touching)]
    today = date.today()
    claims = _open_claims(main_root(root))
    for b in bugs:
        b["age_days"] = _age_days({"created": b["reported"]}, today)
        b["building"] = _claimed_by(b, claims)
    out: dict = {"path": _shown(register_path(work_dir(root)), root), "severities": words,
                 "bugs": bugs, "problems": problems}  # fmt: skip
    if introduced is not None:
        home, trunk = main_root(root), cfg["git"]["base"]
        out["introduced"] = [{"path": q, "change": introducer(home, trunk, q)} for q in introduced]
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 1 if problems else 0


@command(
    "bugs",
    "the open [bug] entries in the inbox, as JSON",
    arg("--touching", nargs="*", help="only those these paths touch"),
    arg("--introduced", nargs="*", help="for each path, the closed change that last touched it"),
)
def cli_bugs(root: Path, home: Path, args) -> int:
    return cmd_bugs(root, args.touching, args.introduced)


def cmd_checks(root: Path, ident: str) -> int:
    """A change's acceptance checks as JSON, for /sdlc:ship to show before it runs them. Runs
    nothing and writes nothing, so it is allowed without a prompt; `accept` is not."""
    path = _one_change(root, ident)
    if path is None:
        return 1
    found = _checks_report(root, path)
    print(json.dumps(found, indent=2, ensure_ascii=False))
    return 1 if found["problems"] else 0


@command(
    "checks",
    "a change's acceptance checks in checks.md, as JSON; runs nothing",
    arg("id", help="the 3-digit id, e.g. 025"),
)
def cli_checks(root: Path, home: Path, args) -> int:
    return cmd_checks(root, args.id)


def _checks_report(root: Path, path: Path) -> dict:
    """A change's acceptance checks, each with its limit, for `checks` and `preflight`."""
    return {"change": path.name, **_limited(root, path)}


def _findings_report(path: Path) -> dict:
    """A change's review findings, for `findings` and `preflight`: the entries, the ones still
    `open`, the count by rank of ship's own (`ship_findings()`), how many the factory's agents
    left (`agents`), and the `Sdlc-Findings` line ship's commit carries."""
    found = findings_entries(path)
    entries = found["entries"]
    own = ship_findings(entries)
    counts = {r: sum(e["rank"] == r for e in own) for r in FINDING_RANKS.values()}
    return {"change": path.name, **found, "counts": counts, "agents": len(entries) - len(own),
            "trailer": findings_trailer(entries)}  # fmt: skip


# A ship run by hand, step by step (245): `/sdlc:ship` passes `--shipping` to each script step it
# runs, which writes the change's marker in the git common dir (`SHIP_MARKER`), never in a tree:
# a write with no WAIT, state like the main lock, one file per change, so two ships never race.
# Its `step` is one of `SHIP_STEPS`, in ship's order; `ship` removes it once it stamps the folder,
# and one an interrupted ship left stops counting after `SHIP_STALE` seconds (`shipping_of()`).
# The factory runs the same commands without the flag, so its runs write none.
SHIP_MARKER = "sdlc-ship.{change}.json"
SHIP_STEPS = ("rebase", "gate", "review", "asking")
SHIP_STALE = 3 * 3600
SHIPPING_HELP = "a step of /sdlc:ship: mark the change as being shipped, for the board"


def cmd_findings(root: Path, ident: str) -> int:
    """A change's findings.md as JSON, for /sdlc:ship's Step 4: its findings, the ones still
    `open`, their counts and the `Sdlc-Findings` line, so ship never counts by hand. Exits 1 on a
    problem or an open finding. Writes nothing."""
    path = _one_change(root, ident)
    if path is None:
        return 1
    found = _findings_report(path)
    print(json.dumps(found, indent=2, ensure_ascii=False))
    return 1 if found["problems"] or found["open"] else 0


@command(
    "findings",
    "a change's review findings in findings.md, as JSON; writes nothing",
    arg("id", help="the 3-digit id, e.g. 025"),
    arg("--shipping", action="store_true", help=SHIPPING_HELP),
)
def cli_findings(root: Path, home: Path, args) -> int:
    if args.shipping:
        _mark_shipping(root, args.id, "review")
        _record_round(root, args.id)
    return cmd_findings(root, args.id)


def _status_lines(checkout: Path) -> set[str]:
    return set((_git(checkout, "status", "--porcelain") or "").splitlines())


# The variable every acceptance check is told: the commit the change's own work sits on (511).
BASE_ENV = "SDLC_BASE"


def _accept_base(root: Path, checkout: Path, given: str | None) -> tuple[str | None, str | None]:
    """The commit `accept`'s checks compare against, as `SDLC_BASE`, and why `given` is refused:
    `given` (`--base`, which a landing train passes as the commit below the change's own) as its
    full sha, only when it names a commit that is an ancestor of `HEAD`; else the merge base of
    the base branch (`git.base`, as `load_config()` resolves it) and `HEAD`, or None when there
    is none to find."""
    if given is not None:
        sha = _git(checkout, "rev-parse", "--verify", "-q", f"{given}^{{commit}}")
        if not sha:
            return None, f"--base {given}: names no commit"
        if _git(checkout, "merge-base", "--is-ancestor", sha, "HEAD") is None:
            return None, f"--base {given}: isn't an ancestor of HEAD"
        return sha, None
    trunk = load_config(main_root(root))[0]["git"]["base"]
    return (_git(checkout, "merge-base", trunk, "HEAD") or None) if trunk else None, None


# An acceptance check runs under errexit (648), on its own line's front so the shell's line
# numbers stay the check's; `_sh()` stays as it is, for a host's other commands.
ERREXIT = "set -e; "


def cmd_accept(root: Path, ident: str, base: str | None = None) -> int:
    """Run a change's acceptance checks from its checkout root, each through `sh -c` under
    errexit (`ERREXIT`), so any command failing outside a test, a `||` or `&&` list or a `!`
    fails the check, and say which pass. A check passes when it exits 0 within its limit
    (`_limited()`) and leaves the working tree as it found it: ship commits that tree. One stopped
    at its limit is `timed_out`, and so is a run that only timeouts kept from passing (529). Each
    is told `SDLC_BASE` (`_accept_base()`, over any value inherited), or has it taken out when no
    base is found; a `base` that names no ancestor of `HEAD` is refused before any check runs.
    Never in ALLOW_RULES or a skill's allowed-tools, since an agent may have written the
    commands: a person sees them listed and answers a prompt first."""
    path = _one_change(root, ident)
    if path is None:
        return 1
    found = _limited(root, path)
    checkout = checkout_of(path)
    sha, refused = _accept_base(root, checkout, base)
    if refused:
        report = {"change": path.name, "checks": [], "passed": False, "timed_out": False,
                  "base": None}  # fmt: skip
        print(json.dumps({**report, "problems": [refused], "warnings": found["warnings"]},
                         indent=2, ensure_ascii=False))  # fmt: skip
        return 1
    # The script's value over any inherited one, or none at all (R2).
    env = {k: v for k, v in os.environ.items() if k != BASE_ENV}
    if sha:
        env[BASE_ENV] = sha
    results = []
    # 839: each credential and match of the base branch's `[evidence] redact` hidden in the whole
    # output, before it is cut, so a secret the cut falls inside is hidden whole.
    home = main_root(root)
    shapes = _redact_at(home, load_config(home)[0]["git"]["base"])

    def text(out: str | bytes | None) -> str:
        # A timeout's partial output is bytes even in text mode.
        return out.decode("utf-8", "replace") if isinstance(out, bytes) else out or ""

    for check in found["checks"]:
        # Per check, so one that leaves the tree changed fails alone.
        before = _status_lines(checkout)
        limit, timed_out = check["timeout"], False
        start = datetime.now(UTC)
        try:
            # In a process group of its own, so a timeout ends all it started (458).
            proc = subprocess.Popen(
                _sh(ERREXIT + check["command"]),
                cwd=checkout,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                encoding="utf-8",
                errors="replace",
                stdin=subprocess.DEVNULL,
                env=host_env(env),
                **_own_group(),
            )
            stdout, stderr = _communicate_whole(proc, limit)
            code, output = proc.returncode, (stdout or "") + (stderr or "")
        except subprocess.TimeoutExpired as e:
            code, timed_out = None, True
            output = f"{text(e.stdout)}{text(e.stderr)}\ntimed out after {limit}s"
        except OSError as e:
            code, output = None, f"didn't run: {e}"
        seconds = round((datetime.now(UTC) - start).total_seconds(), 1)
        left = sorted(_status_lines(checkout) - before)
        results.append(
            {
                "name": check["name"],
                "command": check["command"],
                "exit": code,
                "passed": code == 0 and not left,
                "timed_out": timed_out,
                "timeout": limit,
                "timeout_set": check["timeout_set"],
                "seconds": seconds,
                "left": left,
                "output": "\n".join(
                    run_records.redacted(output, shapes).splitlines()[-CHECK_OUTPUT_LINES:]
                ),
            }
        )
    passed = not found["problems"] and all(r["passed"] for r in results)
    slow = not passed and not found["problems"] and all(
        r["passed"] or r["timed_out"] for r in results
    )  # fmt: skip
    report = {"change": path.name, "checks": results, "passed": passed, "timed_out": slow,
              "base": sha}  # fmt: skip
    print(json.dumps({**report, "problems": found["problems"], "warnings": found["warnings"]},
                     indent=2, ensure_ascii=False))  # fmt: skip
    return 0 if passed else 1


@command(
    "accept",
    "run a change's acceptance checks from its checkout; never pre-approved",
    arg("id", help="the 3-digit id, e.g. 025"),
    arg("--shipping", action="store_true", help=SHIPPING_HELP),
    arg(
        "--base",
        help="the commit the change's own work sits on, given to the checks as "
        "SDLC_BASE; an ancestor of HEAD, else refused (default: the merge base)",
    ),
)
def cli_accept(root: Path, home: Path, args) -> int:
    if args.shipping:
        _mark_shipping(root, args.id, "gate")
    return cmd_accept(root, args.id, args.base)


# ---------------------------------------------------------------- the gate, run by hand
#
# `gate` runs the base branch's `[commands] check` on a change built by hand and records the
# attempt in its folder's `build/gate.md`, in the shape `factory.py gate` writes
# `build/round-<N>.gate.md`, so the board and status read both alike. The constants below are
# `factory.py`'s, copied (each plugin is cached on its own) and pinned to it by a test; the record's
# own copies (its path, regexes, reader and placeholders) are `run_records`'.
GATE_TIMEOUT = 30 * 60
GATE_TAIL = 80
# How long the hand gate waits for the records ledger's lock: `factory.py`'s `RECORDS_LOCK_WAIT`.
LEDGER_LOCK_WAIT = 30.0


def _hand_paths(checkout: Path, trunk: str) -> tuple[str | None, list[str]]:
    """Where the change left `trunk` (the merge-base) and every path it has changed since:
    committed, uncommitted and untracked but not ignored, less the change folders and the
    plugin's state files, sorted. `-z`, so git quotes no path."""
    fork = _git(checkout, "merge-base", trunk, "HEAD")
    if not fork:
        return None, []
    tracked = _git(checkout, "diff", "-z", "--name-only", "--no-renames", fork) or ""
    untracked = _git(checkout, "ls-files", "-z", "--others", "--exclude-standard") or ""
    own = (f"{work_rel(checkout)}/", *(f"{HOST_DIR}/{name}" for name in STATE_FILES))
    paths = {p for p in (tracked.split("\0") + untracked.split("\0")) if p}
    return fork, sorted(p for p in paths if not p.startswith(own))


def _hand_digests(checkout: Path, paths: list[str]) -> dict[str, str]:
    """Each path as git would store it, its blob id after the checkout's filters (`hash-object`),
    so a checkout that rewrites line endings (`core.autocrlf`) moves nothing; else `deleted`. A
    path that can't go on a line of `--stdin-paths`, or a `hash-object` that fails, is the sha256
    of its bytes."""
    found = {p: "deleted" for p in paths if not (checkout / p).is_file()}
    present = [p for p in paths if p not in found]
    listed = [p for p in present if "\n" not in p and "\r" not in p]
    out = subprocess.run(
        ["git", "-C", str(checkout), "hash-object", "--stdin-paths"],
        input="".join(f"{p}\n" for p in listed), capture_output=True, encoding="utf-8",
        env=git_env(),
    )  # fmt: skip
    # A failed `hash-object` (its stderr unread) falls back to raw bytes below. That is safe: a
    # digest of another kind never matches a record's, so the worst it does is read a record as
    # stale, and only on the run after it failed.
    ids = out.stdout.split() if out.returncode == 0 else []
    if len(ids) == len(listed):
        found |= dict(zip(listed, ids, strict=True))
    for p in present:
        if p not in found:
            found[p] = hashlib.sha256((checkout / p).read_bytes()).hexdigest()
    return found


def _hand_hash(fork: str | None, digests: dict[str, str]) -> str:
    text = (fork or "") + "\n" + "".join(f"{p}\0{d}\n" for p, d in sorted(digests.items()))
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def hand_build(checkout: Path, trunk: str) -> str:
    """The build a hand gate judged, as 16 hex digits: the merge-base with `trunk` and the content
    of every path the change touched (`_hand_paths()`). Over content, so ship's commit of the same
    work keeps it; over the merge-base, so a rebase onto a moved base doesn't; and never over the
    change's own folder, so writing the record, or notes, leaves it alone."""
    fork, paths = _hand_paths(checkout, trunk)
    return _hand_hash(fork, _hand_digests(checkout, paths))


def _hand_main(root: Path) -> Path:
    """The main checkout, the first worktree `git worktree list` names, else `root`: what
    `run_records.placeholders()` writes as the clone's root and reads the terms file from."""
    listed = _git(root, "worktree", "list", "--porcelain") or ""
    checkouts = [Path(line[len("worktree ") :]) for line in listed.splitlines()
                 if line.startswith("worktree ")]  # fmt: skip
    return checkouts[0] if checkouts else root


# The factory's pool of machine slots (355), which a hand gate shares while `sdlc-factory` is
# enabled, taking a gate's weight as the factory's gate does: a lock on each of
# `sdlc-factory-gate-<k>.lock` in the git common dir, never `sdlc.lock`. Copies of `factory.py`'s
# (`SLOT_NAME`, `SLOT_POLL`, `SLOT_GRACE`, `CONFIG_FILE`, `_try_lock()`, `_machine()`,
# `machine_slots()`, and for the machine's share `SDLC_CPUS`, `usable_cores()` and
# `machine_share()`), pinned to it by `tests/test_hand_gate.py`, the lock
# functions by behaviour; the weights and which slots a step takes are `run_records`', the one
# reader the factory's pool reads too (`step_weight()`, `slot_range()`, `take_plan()`, 495). The
# wait's limit is the hand gate's own: the factory waits for as long as it takes. The hand gate
# waits its turn in the factory's gate queue (309) as a `normal` ticket, through `run_records`'
# names, parser and order, and `gate_queue()` shows that queue to `status` and the board.
SLOT_NAME = "sdlc-factory-gate-{}.lock"
SLOT_POLL = 0.25
SLOT_GRACE = 0.25
SLOT_GRACE_POLL = 0.01
FACTORY_CONFIG = Path(HOST_DIR) / "factory.toml"
SLOT_WAIT = GATE_TIMEOUT
# The share of the machine the hand gate's check is given (237 R4, 355 R14): a gate's share of the
# base branch's pool while the factory is enabled, every usable core without it.
SDLC_CPUS = "SDLC_CPUS"


def usable_cores() -> int:
    """`machine_pool.py`'s `usable_cores()`: `process_cpu_count()` where Python has it, else the
    affinity's size where the platform has one, else `cpu_count()`, else 1."""
    count = getattr(os, "process_cpu_count", None)
    cores = count() if count else None
    if not cores and hasattr(os, "sched_getaffinity"):
        cores = len(os.sched_getaffinity(0))
    return cores or os.cpu_count() or 1


def machine_share(weight: int, slots: int) -> int:
    """`machine_pool.py`'s `machine_share()`: the usable cores times `weight` over `slots`, never
    below 1."""
    return max(1, usable_cores() * weight // max(1, slots))


# Memory pressure, which the hand gate waits out before it takes a free slot, as the factory's gate
# does (237 R10): copies of `factory.py`'s (`MEMORY_POLL`, `MEMORY_PSI`, `MEMORY_FREE`,
# `MEMORY_LOAD`, `MACOS_PRESSURE`, `pressure_of()`, `memory_pressure()`, `_short_of_memory()`),
# pinned to it by `tests/test_hand_gate.py`, the reading by behaviour. Read only while the factory
# is enabled, when the hand gate takes a slot.
MEMORY_POLL = 5.0
MEMORY_PSI = 10.0
MEMORY_FREE = 0.10
MEMORY_LOAD = 90
MACOS_PRESSURE = ("sysctl", "-n", "kern.memorystatus_vm_pressure_level")
# This repo's test suite's own switch (239), never a host's: `tests/conftest.py` sets it to `1` for
# every test not marked `real_memory`, so a gate a test starts, in its process or a child, never
# reads the machine's memory. A real gate never has it set.
NO_MEMORY_READING = "SDLC_NO_MEMORY_READING"


def pressure_of(system: str, text: str) -> bool | None:
    """Whether `text`, a platform's raw reading, says the machine is short of memory: `system` is
    `darwin` (the `sysctl` level), `linux-psi` (`/proc/pressure/memory`), `linux-meminfo`
    (`/proc/meminfo`) or `win32` (the memory load, as text). None for anything that won't parse,
    and for any other `system`."""
    try:
        if system == "darwin":
            return int(text.strip()) >= 2
        if system == "win32":
            return int(text.strip()) >= MEMORY_LOAD
        if system == "linux-psi":
            for line in text.splitlines():
                if line.startswith("some "):
                    fields = dict(f.split("=", 1) for f in line.split()[1:] if "=" in f)
                    return float(fields["avg10"]) >= MEMORY_PSI
            return None
        if system == "linux-meminfo":
            kb = {}
            for line in text.splitlines():
                name, _, rest = line.partition(":")
                if rest.split():
                    kb[name.strip()] = int(rest.split()[0])
            total, free = kb.get("MemTotal"), kb.get("MemAvailable")
            if not total or free is None:
                return None
            return free < MEMORY_FREE * total
    except (ValueError, KeyError):
        return None
    return None


def memory_pressure() -> bool | None:
    """This machine's memory pressure (`pressure_of()`), None where it has no reading or reading
    fails: never an error. Each platform's means is imported or opened here only. None, unread,
    while `NO_MEMORY_READING` is `1`, the test suite's switch."""
    try:
        if os.environ.get(NO_MEMORY_READING) == "1":
            return None
        if sys.platform == "darwin":
            done = subprocess.run(
                list(MACOS_PRESSURE), capture_output=True, encoding="utf-8", errors="replace",
                stdin=subprocess.DEVNULL, timeout=10,
            )  # fmt: skip
            return pressure_of("darwin", done.stdout) if done.returncode == 0 else None
        if sys.platform.startswith("linux"):
            try:
                text = Path("/proc/pressure/memory").read_text(encoding="utf-8")
            except OSError:
                text = Path("/proc/meminfo").read_text(encoding="utf-8")
                return pressure_of("linux-meminfo", text)
            return pressure_of("linux-psi", text)
        if sys.platform == "win32":
            import ctypes

            class Status(ctypes.Structure):
                _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong)] + [
                    (name, ctypes.c_ulonglong) for name in (
                        "ullTotalPhys", "ullAvailPhys", "ullTotalPageFile", "ullAvailPageFile",
                        "ullTotalVirtual", "ullAvailVirtual", "ullAvailExtendedVirtual",
                    )
                ]  # fmt: skip

            status = Status()
            status.dwLength = ctypes.sizeof(Status)
            if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
                return None
            return pressure_of("win32", str(status.dwMemoryLoad))
    except Exception:  # any failure to read is no reading, never a failed gate
        return None
    return None


def _short_of_memory() -> bool:
    """Whether the machine reports memory pressure now: a reading that is missing, or that fails
    in any way, is no pressure (237 R7)."""
    try:
        return memory_pressure() is True
    except Exception:  # any failure to read is no reading, never a failed gate
        return False


class SlotTimeout(Exception):
    """A gate's weight never came free within the hand gate's wait."""


class MemoryTimeout(SlotTimeout):
    """A slot was free but the machine still short of memory at the end of the hand gate's wait."""


def _base_factory_text(home: Path, trunk: str | None) -> str:
    """The base branch's `.sdlc/factory.toml` as text, "" when it has none: what `_machine_at()`
    and `_park_deadline_at()` read, shown once by a reading that needs both (671 R9)."""
    return _git(home, "show", f"refs/heads/{trunk}:{FACTORY_CONFIG.as_posix()}") or ""


def _redact_at(home: Path, trunk: str) -> tuple[re.Pattern, ...]:
    """The base branch's `[evidence] redact` in its `factory.toml`, never the checkout's, compiled
    by `run_records.redact_shapes()` as the factory compiles it, whether or not the factory is
    enabled (839): what the hand gate's record hides. A missing file, one that won't parse, or a
    bad pattern leaves the patterns out, never the gate."""
    try:
        data = tomllib.loads(_base_factory_text(home, trunk))
    except tomllib.TOMLDecodeError:
        data = {}
    return run_records.redact_shapes(data.get("evidence", {}))


def _machine_at(home: Path, trunk: str, text=_UNREAD) -> dict:
    """The machine's budget as the base branch's `factory.toml` holds it, never the checkout's, as
    `machine_pool.py`'s `_machine()` reads it (355 R14): `slots`, `[machine] slots` else the usable
    cores, and `gate_weight`; the gates' turns are one, which no config sets (475, 481). And
    `wide`, whether an agent's `small` command may take the wide room (598 R7): the base branch's
    `.sdlc/config.toml` naming both `[commands] round_check` and `round_remote`, as the factory's
    `_round_remote()` reads them. A change can't give its own gate, nor its agents, more room.
    Anything the factory would refuse, a missing file or one that won't parse is the default;
    `factory.py config` is what warns of a bad value. `text` is `_base_factory_text()`'s, when
    the caller has it."""
    text = _base_factory_text(home, trunk) if text is _UNREAD else text
    try:
        data = tomllib.loads(text)
    except tomllib.TOMLDecodeError:
        data = {}
    table = data.get("machine")
    slots = table.get("slots") if isinstance(table, dict) else None
    if not isinstance(slots, int) or isinstance(slots, bool) or slots < 1:
        slots = usable_cores()
    slots = max(1, slots)
    weight = run_records.step_weight("gate", slots)
    commands = (_config_at(home, f"refs/heads/{trunk}") or {}).get("commands", {})
    wide = all(
        isinstance(commands.get(key), str) and commands[key].strip()
        for key in ("round_check", "round_remote")
    )
    return {"slots": slots, "gate_weight": weight, "wide": wide}


# The minutes a park may last, as `parking.py`'s `_park()` takes `[park] deadline`: its default and
# its bounds, pinned to it by `tests/test_hand_gate.py`.
PARK_DEADLINE_DEFAULT = 60
PARK_MINUTES = (1, 1440)


def _park_deadline_at(home: Path, trunk: str, text=_UNREAD) -> int:
    """`[park] deadline` as the base branch's `factory.toml` holds it, never the checkout's, so
    `status` and the board cut a park's deadline where `verdicts` does (229). Anything the
    factory would refuse, a missing file or one that won't parse is `PARK_DEADLINE_DEFAULT`.
    `text` is `_base_factory_text()`'s, when the caller has it."""
    text = _base_factory_text(home, trunk) if text is _UNREAD else text
    try:
        table = tomllib.loads(text).get("park", {})
    except tomllib.TOMLDecodeError:
        return PARK_DEADLINE_DEFAULT
    value = table.get("deadline") if isinstance(table, dict) else None
    low, high = PARK_MINUTES
    if not isinstance(value, int) or isinstance(value, bool) or not low <= value <= high:
        return PARK_DEADLINE_DEFAULT
    return value


# The base branch's `[ui]`, as far as ship's UI review reads it: whether it is complete and the
# pages, widths and paths its screenshots cover. Copies of `factory.py`'s (`DEFAULTS["ui"]`'s
# keys here, `_ui_table()`'s checks of them, `ui_complete()`, `_page_name()`), pinned to it by
# `tests/test_hand_gate.py`. Ship never takes a screenshot: it reads the sets `factory.py shots`
# left under `.sdlc/reports/shots/<change>/<label>/<role>/`.
UI_DEFAULTS = {"serve": None, "shoot": None, "pages": ["/"], "paths": [],
               "widths": [[1280, 800], [390, 844]]}  # fmt: skip
UI_ROLES = ("ui", "ux")
NO_SHOTS = "no screenshots of this change"


def _ui_complete(ui: dict) -> bool:
    """Whether `[ui]` says enough for a UI review: a server, a screenshot command and its paths."""
    return bool(ui.get("serve") and ui.get("shoot") and ui.get("paths"))


def _ui_page_name(page: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "-", page.strip("/")).strip("-") or "index"


def _ui_at(home: Path, trunk: str | None) -> dict:
    """`[ui]` as the base branch's `factory.toml` holds it, never the checkout's, so a change can't
    turn its own UI review off: `UI_DEFAULTS` with each value the factory would take, and
    `complete`. A missing file, one that won't parse, or a bad value leaves the default, as the
    factory does; `factory.py config` is what warns of one."""
    text = _git(home, "show", f"refs/heads/{trunk}:{FACTORY_CONFIG.as_posix()}") if trunk else ""
    try:
        table = tomllib.loads(text or "").get("ui", {})
    except tomllib.TOMLDecodeError:
        table = {}
    out = json.loads(json.dumps(UI_DEFAULTS))
    for key, value in table.items() if isinstance(table, dict) else ():
        texts = isinstance(value, list) and all(isinstance(v, str) for v in value)
        sizes = isinstance(value, list) and value and all(
            isinstance(v, list) and len(v) == 2
            and all(isinstance(n, int) and not isinstance(n, bool) and n > 0 for n in v)
            for v in value
        )  # fmt: skip
        if key in ("serve", "shoot") and isinstance(value, str) and value.strip():
            out[key] = value
        elif key in ("pages", "paths") and texts:
            out[key] = list(value)
        elif key == "widths" and sizes:
            out[key] = [list(v) for v in value]
    out["complete"] = _ui_complete(out)
    return out


def _current_shots(checkout: Path, change: str, ui: dict, changed: list[str]) -> tuple[list, str]:
    """The newest screenshot set of `change` that a UI review can read, as repo-relative paths,
    and None; or no paths and why none can. A set is one `<label>/<role>/` folder: it counts when
    its `shots.json` parses with `problem: null`, every PNG `[ui]`'s pages and widths name is
    there, and the record is newer than every `changed` path under `[ui] paths`, so a page edited
    after its screenshots is never judged from them. Reads files only."""
    where = checkout / REPORTS / "shots" / change
    records = [r for role in UI_ROLES for r in where.glob(f"*/{role}/shots.json")]
    if not records:
        return [], NO_SHOTS
    names = [f"{_ui_page_name(page)}-{w}x{h}.png" for page in ui["pages"] for w, h in ui["widths"]]
    touched = [p for p in risk_paths(changed, ui["paths"]) if (checkout / p).is_file()]

    def stamp(path: Path) -> float:
        try:
            return path.stat().st_mtime
        except OSError:
            return 0.0

    why = None
    for record in sorted(records, key=stamp, reverse=True):
        try:
            data = json.loads(record.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, ValueError):
            data = {"problem": "its shots.json can't be read"}
        problem = data.get("problem", "no record") if isinstance(data, dict) else "no record"
        missing = [n for n in names if not (record.parent / n).is_file()]
        newer = [p for p in touched if stamp(checkout / p) >= stamp(record)]
        if problem is not None:
            wrong = f"screenshots that didn't finish: {problem}"
        elif missing:
            wrong = f"screenshots missing {missing[0]}"
        elif newer:
            wrong = f"screenshots older than {newer[0]}"
        else:
            shown = [(record.parent / n).relative_to(checkout).as_posix() for n in names]
            return shown, None
        why = why or wrong
    return [], why


def _try_lock(fd: int) -> bool:
    """`_lock()` without waiting: True when taken, False when another holds it."""
    if os.name == "nt":
        import errno
        import msvcrt

        os.lseek(fd, 0, os.SEEK_SET)
        try:
            msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
        except OSError as e:
            if e.errno in (errno.EACCES, getattr(errno, "EDEADLOCK", 36)):
                return False
            raise
        return True
    import fcntl

    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        return False
    return True


def _wait_text(seconds: float) -> str:
    return f"{seconds / 60:g} minutes" if seconds >= 60 else f"{seconds:g} seconds"


def _slot_unlock(fd: int) -> None:
    """`factory.py`'s `_unlock()`: let go of a slot or ticket lock on `fd`, which stays open, so a
    gate waiting its turn can let a slot go and try it again on the same descriptor (309)."""
    if os.name == "nt":
        closing._unlock(fd)
        return
    import fcntl

    fcntl.flock(fd, fcntl.LOCK_UN)


def _ticket_alive(lock: Path) -> bool:
    """Whether another process holds a gate ticket's lock now (309 R9): opened read-only, never
    created; a lock file that is gone, or one this process can take, is a gate gone."""
    try:
        fd = os.open(lock, os.O_RDONLY)
    except OSError:
        return False
    try:
        if _try_lock(fd):
            _slot_unlock(fd)
            return False
        return True
    except OSError:
        return False
    finally:
        os.close(fd)


def train_run_held(home: Path) -> bool:
    """Whether another process holds the train's run lock now (`run_records.TRAIN_RUN_LOCK`
    in the git common dir, a `train --run`'s for its whole life), tried as `_ticket_alive()`
    tries a lock: opened read-only, never created, a free one let go at once. The board and
    `status` both ask it, once a reading and only with a train landing in flight (401)."""
    common = git_common_dir(home)
    return common is not None and _ticket_alive(common / run_records.TRAIN_RUN_LOCK)


def _loop_reading(home: Path):
    """`(folder, stage) -> bool` for one reading of `status`: whether the change in `folder` is
    a train landing in flight (`run_records.in_train()`) that no loop runs, the train's run
    lock tried once, when the first such change is met, and never with none (401)."""
    held: list[bool] = []

    def idle(folder: Path, stage: str | None) -> bool:
        if not run_records.in_train(folder, stage):
            return False
        if not held:
            held.append(train_run_held(home))
        return not held[0]

    return idle


def busy_held(home: Path, change: str) -> bool | None:
    """Whether another process holds a busy lock for `change` now (435 R9): each
    `run_records.BUSY_GLOB` match in the git common dir, an `agent`, `gate`, `check` or
    `precheck` running on it, tried as `_ticket_alive()` tries a lock: opened read-only, never
    created or removed. None outside git, where none can be tried."""
    common = git_common_dir(home)
    if common is None:
        return None
    return any(_ticket_alive(p) for p in common.glob(run_records.BUSY_GLOB.format(change)))


def answer_running(home: Path, change: str) -> dict | None:
    """The builder session acting on the person's answer on `change` now (638): a session record
    in the git common dir (`run_records.SESSION_GLOB`) whose same-token busy lock another process
    holds, read by `run_records.read_answer()`; None with none, or outside git. Each lock opened
    read-only, never created; no record is removed."""
    common = git_common_dir(home)
    if common is None:
        return None
    for path in sorted(common.glob(run_records.SESSION_GLOB.format(change))):
        token = path.name.split(f"-{change}.", 1)[1].rsplit(".", 1)[0]
        if not _ticket_alive(common / run_records.BUSY_NAME.format(change, token)):
            continue
        try:
            found = run_records.read_answer(path.read_text(encoding="utf-8", errors="replace"))
        except OSError:
            continue
        if found:
            return found
    return None


def answer_words(answer: dict) -> str:
    """What a builder acting on the person's answer (`answer_running()`) is doing, as `status`
    and the board's `next` both say it."""
    said = f"your answer to {answer['decided']}" if answer.get("decided") else "your direction"
    return f"the factory's builder is acting on {said}: wait for it"


def autopilot_run_held(home: Path) -> bool:
    """Whether another process holds autopilot's run lock now (`run_records.AUTOPILOT_RUN_LOCK`,
    an `autopilot --run`'s for its whole life), tried as `train_run_held()` tries the train's."""
    common = git_common_dir(home)
    return common is not None and _ticket_alive(common / run_records.AUTOPILOT_RUN_LOCK)


def _stall_reading(home: Path):
    """`(folder, reading) -> dict` for one reading of `status` or the board (435 R9, R10): the
    fields `stalled_of()` reads, `owed` (`run_records.owed()`, only for a factory run at
    `build`), `live` (`busy_held()`, tried only when the record says the step is the
    supervisor's, or there is none) and `autopilot_held` (autopilot's run lock, tried once a
    reading, when the first change autopilot opened is met). With no owed record that reads (524),
    a run killed before its first, also `last_step`, the step its `runs/step.md` names, and
    `halted`, whether it recorded a stop or a park."""
    held: list[bool] = []

    def fields(folder: Path, reading: dict) -> dict:
        out = {"owed": None, "live": None, "autopilot_held": False,
               "last_step": None, "halted": False}  # fmt: skip
        if reading.get("stage") != "build" or reading.get("mode") != "factory":
            return out
        out["owed"] = run_records.owed(folder)
        if out["owed"] is None:
            out["halted"] = any(
                (folder / name).exists() for name in (run_records.STOPPED, run_records.PARKED)
            )
            with suppress(OSError):
                text = (folder / run_records.STEP).read_text(encoding="utf-8", errors="replace")
                out["last_step"] = run_records.read_step(text)
        elif out["owed"]["owed"] != "supervisor":
            return out
        out["live"] = busy_held(home, reading["change"])
        if reading.get("opened_by") == "autopilot":
            if not held:
                held.append(autopilot_run_held(home))
            out["autopilot_held"] = held[0]
        return out

    return fields


def _drop_pair(content: Path, lock: Path, fd: int | None) -> None:
    """`machine_pool.py`'s `_drop_pair()`: a ticket's or a hold's `content` first, then its
    `lock` let go (`fd`, when this process holds it) and removed, each step on its own."""
    for step in ("json", "fd", "lock"):
        try:
            if step == "json":
                content.unlink(missing_ok=True)
            elif step == "fd" and fd is not None:
                _slot_unlock(fd)
                os.close(fd)
            elif step == "lock":
                lock.unlink(missing_ok=True)
        except OSError:
            pass  # another reader cleared it first, or Windows holds it open a moment longer


def _drop_ticket(common: Path, token: str, fd: int | None) -> None:
    """`machine_pool.py`'s `_drop_ticket()`: the ticket's content first, then its lock let go
    and its file removed; `fd` None for a dead ticket's."""
    records = run_records
    _drop_pair(common / records.TICKET_NAME.format(token),
               common / records.TICKET_LOCK.format(token), fd)  # fmt: skip


def _queue_tickets(common: Path, mine: str | None = None, clear: bool = False) -> list[dict]:
    """Every live gate ticket in the git common dir, each with its `token`, read through
    `run_records`' parser. A dead one is left out, and removed only with `clear`, which a
    waiting hand gate passes and `status` and the board never do (309 R9)."""
    records = run_records
    head, tail = records.TICKET_NAME.split("{}")
    out = []
    for path in sorted(common.glob(records.TICKET_GLOB)):
        token = path.name[len(head) : -len(tail)]
        if token != mine and not _ticket_alive(common / records.TICKET_LOCK.format(token)):
            if clear:
                _drop_ticket(common, token, None)
            continue
        try:
            ticket = records.read_ticket(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError):
            ticket = None
        if ticket is not None:
            out.append({**ticket, "token": token})
    return out


def _queue_at(common: Path, mine: str | None = None, clear: bool = False) -> list[dict]:
    """The gate queue now, in `run_records.queue_order()`'s order, with the urgent marks."""
    try:
        text = (common / run_records.URGENT_FILE).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        text = ""
    urgent = run_records.read_urgent(text)
    return run_records.queue_order(_queue_tickets(common, mine, clear), urgent, time.time())


def gate_queue(home: Path) -> list[dict]:
    """The gate queue as `status` and the board show it (309 R15, R16, 355 R15): each live ticket
    in order, its `change`, effective `level`, `dependents`, `waited` seconds, and the `kind` of
    step and the `weight` it waits to take, and its `cause` (359 R6): `slots`, `memory`, or
    `unknown` for a ticket that names none. And (665 R13) `said`, which wait it is in words
    (`queue_said()`), `step`, the step's words or None, and `urgent_by`, why it is urgent.
    Read-only: each ticket lock is opened read-only and none is created or removed. Empty outside
    git."""
    common = git_common_dir(home)
    if not common:
        return []
    now = time.time()
    return [
        {"change": t["change"], "level": t["effective"], "dependents": t["dependents"],
         "waited": max(0, int(now - t["since"])), "kind": t["kind"], "weight": t["weight"],
         "cause": t["cause"] or "unknown", "said": queue_said(t),
         "step": run_records.step_words(t.get("step"), t.get("task")),
         "urgent_by": t.get("urgent_by")}
        for t in _queue_at(common)
    ]  # fmt: skip


def queue_said(ticket: dict) -> str:
    """Which wait a ticket is, in words (665 R2, R13): its wait's (`run_records.wait_words()`)
    while it belongs to the ticket's cause (`run_records.shown_wait()`), else its cause's
    (`CAUSE_WORDS`), so an older writer's ticket, or one this reader can't show, reads as it did."""
    wait = run_records.shown_wait(ticket)
    if wait is not None:
        return run_records.wait_words(wait)
    return CAUSE_WORDS.get(ticket.get("cause") or "unknown", CAUSE_WORDS["unknown"])


def instructions(
    home: Path, trunk: str | None, open_names: list[str]
) -> tuple[list[dict], list[str]]:
    """The person's open instructions about the factory's queue (434 R8), as `status` and the
    board show them: each open line of the supervisor ledger in the git common dir, its `id`,
    `at`, `words`, `names`, `until`, `points`, `stale` (a `lands:` change neither among
    `open_names` nor closed on `trunk`), `rank` and `check` (485), `name` (494) and
    `clarified_from`, the person's own words a clarified line restates or null (497), ranked lines
    first, read through `run_records.py`; and the problems of reading it. Read-only: no lock is
    opened and nothing is written. Empty outside git or with no ledger."""
    common = git_common_dir(home)
    if not common:
        return [], []
    try:
        text = (common / run_records.SUPERVISOR_LEDGER).read_text(encoding="utf-8")
    except FileNotFoundError:
        return [], []
    except (OSError, UnicodeDecodeError) as e:
        return [], [f"couldn't read the supervisor ledger: {e}"]
    rows, problems = run_records.read_instructions(text)
    closed = [r["name"] for r in closed_changes(home, None, trunk, read=False)]
    keys = ("id", "at", "words", "names", "until", "points", "stale", "rank", "check", "name",
            "clarified_from")  # fmt: skip
    lines = [
        {k: s[k] for k in keys}
        for s in run_records.instruction_state(rows, closed, open_names)
        if s["open"]
    ]
    return lines, [f"the supervisor ledger: {p}" for p in problems]


def instruction_line(line: dict) -> str:
    """One open instruction as `status` prints it (485 R10): its id, `#<rank>` when ranked and
    its name (494), or with none the first line of its words, then what it names, its condition
    and any pointer, each only when it has one; each further line of the words (every line, under
    a name) indented beneath; then, for a clarified line, the person's own words (497 R8), and its
    how-to-check words, each on lines of their own when it has them."""
    words = line["words"].splitlines() or [""]
    first, *more = [line["name"], *words] if line.get("name") else words
    rank = f"  #{line['rank']}" if line.get("rank") is not None else ""
    names = f"  · names {', '.join(line['names'])}" if line["names"] else ""
    until = f"  · until {line['until']}" if line["until"] else ""
    points = "".join(f"  → {p}" for p in line["points"])
    stale = "  (stale: its change is gone: instruct --close it)" if line["stale"] else ""
    out = [f"    {line['id']}{rank}  {first}{names}{until}{points}{stale}"]
    out += [f"        {m}" for m in more]
    for key, label in (("clarified_from", "clarified from"), ("check", "how to check")):
        if line.get(key):
            head, *rest = line[key].splitlines() or [""]
            out += [f"        {label}: {head}", *(f"        {r}" for r in rest)]
    return "\n".join(out)


def machine_use(home: Path, trunk: str | None = None, text=_UNREAD) -> dict:
    """The machine's pool as the board's band shows it (359 R7): `slots`, the pool's size from the
    base branch's `[machine]` (`_machine_at()`); `used`, the slots the live holds take, and
    `by_kind`, those slots by kind of step, and `by_admission`, by how each was admitted (`fit`
    or `weight`, 366 R13; a hold with no `admitted` is an older writer's, by weight); and
    `reading`, the last memory reading, with the CPU figures read beside it (449) and memory
    wanted and has, its parts and whether the kernel said critical (464)
    (`run_records.read_reading()`), or None; and `rules`, the note for a `claude` newer than
    the one whose Bash rule matching was rechecked, as the newest per-command session recorded it
    (`run_records.seen_note()`, 425), or None; and `remote_warning`, the last warning a host's
    remote printed (`run_records.read_remote_warning()`, 602), or None. And the rooms agents hold
    (598 R9): `agents`,
    `{used, size}`, the slots live agent holds take inside the agents' room
    (`run_records.slot_range()`) and its size; and `small`, the same over the wide room, which an
    agent's `small` command may take where the base branch's round gates run remotely first
    (`_machine_at()`'s `wide`), else None. Read-only: each hold's lock is opened read-only
    and never created, as `gate_queue()` tries a ticket's; no slot lock is opened, and no file is
    removed or written. A dead hold is left for the factory to clear, and not counted. `text` is
    `_base_factory_text()`'s, when the caller has it."""
    records = run_records
    if trunk is None:
        trunk = load_config(home)[0]["git"]["base"]
    machine = _machine_at(home, trunk, text)
    room = records.slot_range("agent", machine["slots"])
    wide = records.slot_range("agent", machine["slots"], wide=True)
    out = {"slots": machine["slots"], "used": 0, "by_kind": {},
           "by_admission": {"fit": 0, "weight": 0}, "reading": None, "rules": None,
           "remote_warning": None,
           "agents": {"used": 0, "size": len(room)},
           "small": {"used": 0, "size": len(wide)} if machine["wide"] else None}  # fmt: skip
    where = git_common_dir(home)
    if not where:
        return out
    for hold in _live_holds(where):
        out["used"] += hold["weight"]
        out["by_kind"][hold["kind"]] = out["by_kind"].get(hold["kind"], 0) + hold["weight"]
        out["by_admission"][hold["admitted"]] += hold["weight"]
        if hold["kind"] == "agent":
            out["agents"]["used"] += sum(k in room for k in hold["slots"])
            if out["small"] is not None:
                out["small"]["used"] += sum(k in wide for k in hold["slots"])
    with suppress(OSError, UnicodeDecodeError):
        out["reading"] = records.read_reading(
            (where / records.MACHINE_READING).read_text(encoding="utf-8")
        )
    with suppress(OSError, UnicodeDecodeError):
        out["rules"] = records.seen_note((where / records.CLAUDE_SEEN).read_text(encoding="utf-8"))
    with suppress(OSError, UnicodeDecodeError):
        out["remote_warning"] = records.read_remote_warning(
            (where / records.REMOTE_WARNING).read_text(encoding="utf-8")
        )
    return out


def _live_holds(common: Path) -> list[dict]:
    """`machine_pool.py`'s `_live_holds()`: every live hold in the git common dir, read through
    `run_records.read_hold()`, each lock opened read-only and never created; a dead one, or one
    that won't read, is left out and left in place."""
    records = run_records
    head, tail = records.HOLD_NAME.split("{}")
    found = []
    for path in sorted(common.glob(records.HOLD_GLOB)):
        token = path.name[len(head) : -len(tail)]
        if not _ticket_alive(common / records.HOLD_LOCK.format(token)):
            continue
        try:
            hold = records.read_hold(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError):
            hold = None
        if hold is not None:
            found.append(hold)
    return found


def _hand_dependents(home: Path, change: str) -> int:
    """How many open changes wait on `change` (309 R14): each change folder `change_dirs()` finds,
    not `stage: dropped` and not `change` itself, whose `depends_on:` or `runs/held.md` names it,
    matched by `names_change()`, each counted once."""
    count = 0
    for folder in change_dirs(home):
        if folder.name == change or _stage(folder) == "dropped":
            continue
        try:
            text = (folder / "intent.md").read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        ids = [*depends_on(text), *(run_records.held(folder) or [])]
        count += any(names_change(change, i) for i in ids)
    return count


def _replace_json(common: Path, path: Path, data: dict) -> None:
    """Write `data` to `path` in the git common dir by temp file and `os.replace()`, so a reader
    never sees half of it, as `factory.py`'s `_record_write()` does; raises OSError."""
    tmp_fd, tmp = tempfile.mkstemp(dir=common, prefix=".sdlc-factory-tmp-")
    os.close(tmp_fd)
    try:
        Path(tmp).write_text(json.dumps(data), encoding="utf-8", newline="\n")
        os.replace(tmp, path)
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise


def _take_ticket(common: Path, change: str, dependents: int, weight: int) -> tuple[str, int]:
    """`machine_pool.py`'s `_take_ticket()` at `normal`, a gate's of `weight`: the lock taken first,
    then the content written by temp file and `os.replace()`, `deciding` until its first check
    and naming its step, the hand gate (665 R3, R11). Returns the token and the lock's
    descriptor."""
    records = run_records
    token = f"{os.getpid()}-{os.urandom(4).hex()}"
    lock = common / records.TICKET_LOCK.format(token)
    fd = os.open(lock, os.O_RDWR | os.O_CREAT, 0o644)
    try:
        _try_lock(fd)
        ticket = {"change": change, "level": "normal", "dependents": dependents,
                  "pid": os.getpid(), "since": time.time(), "kind": "gate",
                  "weight": weight, "wait": {"kind": "deciding"},
                  "step": records.step_label("gate", "hand-gate", "normal")}  # fmt: skip
        _replace_json(common, common / records.TICKET_NAME.format(token), ticket)
    except BaseException:
        os.close(fd)
        lock.unlink(missing_ok=True)
        raise
    return token, fd


def _note_cause(common: Path, token: str, cause: str, wait: dict | None = None) -> None:
    """`machine_pool.py`'s `_note_cause()`: rewrite ticket `token` with why it waits (`slots` or
    `memory`, 374 R15), and which wait it is with `wait`, in the one rewrite (665 R10), every
    other field as written; an `OSError` or a ticket that won't read is dropped, so noting never
    stops the gate. Pinned by `tests/test_hand_gate.py`."""
    _rewrite_ticket(common, token, {"cause": cause, **({"wait": wait} if wait is not None else {})})


def _rewrite_ticket(common: Path, token: str, fields: dict) -> None:
    """Rewrite ticket `token` with `fields` over it, everything else as written: `machine_pool.py`'s
    `_note_ticket()`, which an `OSError` or a ticket that won't read leaves as it was."""
    path = common / run_records.TICKET_NAME.format(token)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            _replace_json(common, path, {**data, **fields})
    except (OSError, ValueError):
        pass


def _take_hold(common: Path, hold: dict) -> tuple[str | None, int | None]:
    """`machine_pool.py`'s `_take_hold()`: keep `hold` beside the hand gate's slots (374 R14), in
    the factory's shape, so the board counts them in `used`: its lock (`HOLD_LOCK`) taken first,
    then its content (`HOLD_NAME`) written. Its token and the lock's descriptor, or `(None, None)`,
    having removed what it made, when it couldn't be kept: no hold is never a failed gate. Only
    the hand gate removes its own; a dead one, of a killed gate, the factory clears. Pinned by
    `tests/test_hand_gate.py`."""
    records = run_records
    token = f"{os.getpid()}-{os.urandom(4).hex()}"
    lock = common / records.HOLD_LOCK.format(token)
    try:
        fd = os.open(lock, os.O_RDWR | os.O_CREAT, 0o644)
    except OSError:
        return None, None
    try:
        _try_lock(fd)
        _replace_json(common, common / records.HOLD_NAME.format(token), hold)
    except OSError:
        _drop_pair(common / records.HOLD_NAME.format(token), lock, fd)
        return None, None
    return token, fd


def _take_place(
    fds: list[int], queue: list[dict], mine: str, machine: dict
) -> tuple[list[int] | None, list[int]]:
    """`machine_pool.py`'s `_take_place()`: the slots `run_records.take_plan()` gives ticket
    `mine` now, held, and every slot found free; the rest let go."""
    free = [k for k, fd in enumerate(fds) if _try_lock(fd)]
    plan = run_records.take_plan(queue, mine, set(free), machine["slots"])
    for k in free:
        if k not in (plan or []):
            _slot_unlock(fds[k])
    return plan, free


@contextmanager
def _hand_slot(
    home: Path, machine: dict, change: str, wait: float
) -> Iterator[tuple[int | None, float]]:
    """Hold a gate's weight in the machine's pool (`machine`, `_machine_at()`'s) for the `with`
    block, as `machine_pool.py`'s `machine_slots()` does for a gate, and yield the first slot held
    (`k`) and the seconds waited (0.0 for none). It waits its turn in the gate queue (309 R14): a
    `normal` gate ticket of its weight with its dependents (`_hand_dependents()`), its slots taken
    only when `run_records.take_plan()` gives them, its ticket gone once it holds them and on
    every other way out, and a dead ticket ahead removed. Its ticket says which wait it is (665
    R15): each slots wait `run_records.slot_wait()` names, and `mem-unread` for memory, since it
    reads no process list; it has no CPU wait, admitting by its fixed weight alone. Slots found
    free while the machine
    reports memory pressure are let go and memory read again every `MEMORY_POLL`, behind the head
    as at it (317); with none of its slots free, memory is not read. Each wait says so once on
    stderr, naming its limit, and its place again when it changes; the two share one clock: past
    `wait` without its weight, `SlotTimeout`, or `MemoryTimeout` when its slots were free but
    memory short, every descriptor closed. Its ticket says why it waits each time that changes
    (`_note_cause()`: `slots`, or `memory`), and while it holds its slots it keeps a hold in the
    factory's shape (`_take_hold()`), removed before its slots are let go on every way out, so
    the board counts them in `used` (374 R14, R15). Outside a git repo there are no slots:
    `(None, 0.0)`."""
    where = git_common_dir(home)
    if not where:
        yield None, 0.0
        return
    slots, need = machine["slots"], machine["gate_weight"]
    what = "a gate slot" if need == 1 else f"{need} gate slots"
    start, fds, taken, token, ticket_fd = time.monotonic(), [], None, None, None
    cause, written, holds, holds_at = None, None, [], None

    def note(now: str, wait: dict | None) -> None:
        nonlocal cause, written
        if now != cause:
            cause, written = now, wait
            _note_cause(where, token, now, wait)
        elif run_records.wait_moved(written, wait):
            written = wait
            _rewrite_ticket(where, token, {"wait": wait})

    def slots_wait(queue: list[dict], free: list[int]) -> dict | None:
        nonlocal holds, holds_at
        found = run_records.slot_wait(queue, token, set(free), slots)
        if found is None or found["kind"] not in ("pool-full", "turn-held"):
            return found
        if holds_at is None or time.monotonic() - holds_at >= MEMORY_POLL:
            holds, holds_at = _live_holds(where), time.monotonic()
        return run_records.slot_wait(queue, token, set(free), slots, False, holds)

    try:
        for k in range(slots):
            fds.append(os.open(where / SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT, 0o644))
        token, ticket_fd = _take_ticket(where, change, _hand_dependents(home, change), need)
        said = short_said = False
        told = None
        while taken is None:
            queue = _queue_at(where, token, clear=True)
            place = next(i for i, t in enumerate(queue) if t["token"] == token)
            taken, free = _take_place(fds, queue, token, machine)
            if taken is None and not said and time.monotonic() - start < SLOT_GRACE:
                time.sleep(SLOT_GRACE_POLL)
                continue
            # Which slots wait it is, before memory is read: one owed its slots by a step ahead
            # waits its turn whatever memory says (665 R6).
            in_slots = slots_wait(queue, free) if taken is None else None
            in_line = in_slots if in_slots and in_slots["kind"] in ("behind", "turn-kept") else None
            # Behind the head, a free slot it could take means memory is read too (317, 355 R10),
            # as `machine_slots()`.
            mine = run_records.slot_pick("gate", need, set(free), slots)
            if (taken is not None or mine) and _short_of_memory():
                for k in taken or []:
                    _slot_unlock(fds[k])
                taken = None
                note("memory", in_line or {"kind": "mem-unread"})
                if not short_said:
                    print(f"{change}: waiting for memory (the machine reports memory pressure), "
                          f"up to {_wait_text(wait)}", file=sys.stderr, flush=True)  # fmt: skip
                    short_said = True
                if time.monotonic() - start >= wait:
                    raise MemoryTimeout
                time.sleep(MEMORY_POLL)
                continue
            if taken is None:
                note("slots", in_slots)
                if not said:
                    print(f"{change}: waiting for {what} ({slots - len(free)} of {slots} in use), "
                          f"up to {_wait_text(wait)}", file=sys.stderr, flush=True)  # fmt: skip
                    said = True
                ticket = queue[place]
                if (place, ticket["effective"]) != told:
                    told = (place, ticket["effective"])
                    print(f"{change}: place {place + 1} in line for {what} "
                          f"({ticket['effective']}; {ticket['dependents']} open changes wait on "
                          f"it; waited {int(time.monotonic() - start)}s)", file=sys.stderr,
                          flush=True)  # fmt: skip
                if time.monotonic() - start >= wait:
                    raise SlotTimeout
                time.sleep(SLOT_POLL)
        _drop_ticket(where, token, ticket_fd)
        token = None
        waited = round(time.monotonic() - start, 1) if said or short_said else 0.0
        hold_token, hold_fd = _take_hold(where, {
            "change": change, "kind": "gate", "step": "gate", "weight": need, "slots": taken,
            "since": time.time(), "admitted": "weight", "cores": machine_share(need, slots),
            "label": run_records.step_label("gate", "hand-gate", "normal"),
        })  # fmt: skip
        try:
            yield taken[0], waited
        finally:
            if hold_token is not None:
                records = run_records
                _drop_pair(where / records.HOLD_NAME.format(hold_token),
                           where / records.HOLD_LOCK.format(hold_token), hold_fd)  # fmt: skip
            for k in taken:
                _slot_unlock(fds[k])
    finally:
        if token is not None:
            _drop_ticket(where, token, ticket_fd)
        for fd in fds:
            os.close(fd)


def _refused(why: str) -> int:
    print(json.dumps({"refusals": [why]}, indent=2, ensure_ascii=False))
    return 1


def _ledger_dir(root: Path) -> Path | None:
    """The git common dir, where the factory's records ledger lives; None outside a repo."""
    return git_common_dir(root)


# A landed change's deploy until it is done (448, 488): `{<change>: {state, command, at,
# started?, exit?, line?, tail?, why?, person_command?}}` in the git common dir, state like the
# caches, never in a tree. `state` is `deploying`, `stopped` or `waiting`, facts alone: close
# writes `deploying` under `_main_lock()` with its `Close` commit, `started` just before it starts
# the command, and `stopped`, `waiting` for an exit `[commands] land_deploy_handover` lists (516),
# or nothing, for a done deploy, once it ends; the person's `deployed` removes it. An
# entry in any other state, which only an earlier plugin wrote, is read as written (503).
DEPLOY_RECORD = "sdlc-deploy.json"
# Close's lock for one change's deploy, held from its `Close` commit until the deploy's outcome
# is written (488 R5), in the git common dir; whether a `deploying` entry still runs is read from
# it (`deploy_running()`), never from a clock.
DEPLOY_LOCK = "sdlc-deploy.{}.lock"


def deploy_running(home: Path, change: str) -> bool:
    """Whether a close holds `change`'s deploy lock now (488 R7): tried as `train_run_held()`
    tries the train's, opened read-only, never created, a free one let go at once."""
    common = git_common_dir(home)
    return common is not None and _ticket_alive(common / DEPLOY_LOCK.format(change))


def deploy_record(home: Path) -> dict[str, dict]:
    """Every open deploy, by change folder name, each entry as it is written; {} when there is
    none or it won't read. Writes nothing, so `status` and the board read it freely."""
    where = git_common_dir(home)
    try:
        data = json.loads((where / DEPLOY_RECORD).read_text(encoding="utf-8")) if where else {}
    except (OSError, ValueError):
        return {}
    if not isinstance(data, dict):
        return {}
    return {k: v for k, v in data.items() if isinstance(v, dict) and isinstance(k, str)}


def _write_deploy_record(home: Path, change: str, entry: dict | None) -> str | None:
    """Set `change`'s entry, or remove it with `entry` None; why not, or None. The caller holds
    `_main_lock()`, so no two writes interleave. The file goes once it holds nothing."""
    where = git_common_dir(home)
    if where is None:
        return "no git common dir to keep it in"
    data = deploy_record(home)
    if entry is None:
        data.pop(change, None)
    else:
        data[change] = entry
    path = where / DEPLOY_RECORD
    try:
        if not data:
            path.unlink(missing_ok=True)
            return None
        tmp = path.with_name(f"{DEPLOY_RECORD}.{os.getpid()}.tmp")
        tmp.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")
        os.replace(tmp, path)
    except OSError as e:
        return str(e)
    return None


# Each change landing through a pull request (527), by change folder name, in the git common dir:
# `number` and `url`, the pull request; `commit`, `commits` and `base`, the change's tip, how many
# commits it has and the base commit it sits on; `close`, its `Close` commit, and `pushed`, the sha
# last pushed to its branch; `folded`, between a fold of others' commits there (533) and the push of
# it, the last of them; `told`, the change's commit whose text the pull request shows;
# `seen`, the tracker's last answer and when; `approved`, the deploy and cleanup commands the yes
# covered; `landed`, the merged `Close`, once close began to finish it. Written by close, and by
# `checkout` for a change proposed on another machine, from the `Close` commit close made there
# (`closing.adopt_proposal()`), with a `url` and never a `number`; under `_main_lock()`, and gone
# with the change's branch. `status` and the board only read it.
PROPOSALS = "sdlc-proposals.json"
# The commit close last pushed for a change, kept from git's own pruning while the branch here
# stays at the change's commit.
PROPOSED_REF = "refs/sdlc/proposed/"


def proposals(home: Path) -> dict[str, dict]:
    """Every proposed change's entry, by change folder name; {} when there is none or the file
    won't read. Writes nothing."""
    where = git_common_dir(home)
    try:
        data = json.loads((where / PROPOSALS).read_text(encoding="utf-8")) if where else {}
    except (OSError, ValueError):
        return {}
    if not isinstance(data, dict):
        return {}
    return {k: v for k, v in data.items() if isinstance(v, dict)}


# What a person does to a pull request GitHub won't merge by itself: never a squash.
BY_HAND_MERGE = "Rebase and merge on GitHub"


def proposal_facts(reading: dict, behind: int | None = None) -> str:
    """What GitHub says of an open pull request, from its tracker's `reading`, as `status` and the
    board list it: the review first, then its checks, a conflict, whether it is behind its base (by
    `behind`, where this checkout can count it) and auto-merge off. It names no step and no change.
    Pure."""
    approvals = reading.get("approvals") or 0
    if reading.get("changes_requested"):
        facts = ["changes requested"] + ([f"approved by {approvals}"] if approvals else [])
    elif reading.get("approved"):
        facts = [f"approved by {approvals}" if approvals else "approved"]
    else:
        facts = ["in review"] + ([f"approved by {approvals} so far"] if approvals else [])
    checks = {"passing": "passing", "failing": "failing", "pending": "running"}
    if word := checks.get(reading.get("checks")):
        facts.append(f"checks {word}")
    if reading.get("mergeable") == "conflicting":
        facts.append("conflicts with its base")
    if behind or reading.get("behind"):
        facts.append("behind its base" + (f" by {behind}" if behind else ""))
    if reading.get("auto_merge") is False:
        facts.append("auto-merge is off")
    return ", ".join(facts)


def _proposal_step(number: str, reading: dict, behind: int | None) -> str:
    """The one step an open pull request's `reading` leaves the person, the first that applies: a
    conflict, changes requested, checks failing, behind, auto-merge off, else the wait. Pure."""
    again, mended = f"/sdlc:close {number}", f"/sdlc:ship {number} and /sdlc:close {number}"
    if reading.get("mergeable") == "conflicting":
        return f"/sdlc:ship {number}, then {again}"
    if reading.get("changes_requested"):
        return f"make them, then {mended}"
    if reading.get("checks") == "failing":
        return f"fix them, then {mended}"
    if behind or reading.get("behind"):
        return f"{again} brings it up to date"
    if reading.get("auto_merge") is False:
        first = "" if reading.get("approved") else "once approved, "
        if not first and reading.get("checks") == "pending":
            first = "once its checks pass, "
        return f"{first}{BY_HAND_MERGE}, then {again}"
    return f"{again} once it has merged"


def _unowned_step(number: int, by: str, reading: dict) -> tuple[str, str | None, bool]:
    """(step, command, yours) for a pull request no change owns (784 R6), the first that applies:
    stopped, not approved, auto-merge off, else behind. A bot's and a fork's are the person's to
    move on; a member's waits on its author or its review. The person's own fork's (`mine`, 797)
    waits on review before it is approved, since review-pr refuses it; one whose `mine` is unknown
    is anyone's. The command is only ever review-pr's, built from the number alone. Pure."""
    review = f"/sdlc:review-pr {number}"
    theirs = by != "member"
    if _stopped(reading):
        return (
            ("fix or close it on GitHub", None, True)
            if by == "bot"
            else ("waits on its author", None, False)
        )
    if not reading.get("approved"):
        if theirs and not (by == "fork" and reading.get("mine") is True):
            return review, review, True
        return "waits on review", None, False
    if not _auto_on(reading):
        return (
            ("merge it on GitHub", None, True)
            if theirs
            else ("waits on its author to merge it", None, False)
        )
    return (
        ("update its branch on GitHub", None, True)
        if theirs
        else ("waits on its author", None, False)
    )


def proposal_said(
    change: str, entry: dict | None, behind: int | None = None, reading: dict | None = None
) -> dict | None:
    """What a shipped change waiting on its pull request waits on, for `status` and the board:
    `{said, url}`, the words with the next step in them, and the pull request's link; None with no
    record. `reading` is what GitHub says of it now, as `pr_reading.py` gives it. With none it is
    the record's alone, what close last saw; so it is when only close knows what stopped it (no
    pull request recorded, a wrong merge, a rebase that conflicted), and when the reading couldn't
    be made, which the words then say."""
    if entry is None:
        return None
    number, seen, url = change.split("-")[0], entry.get("seen") or {}, entry.get("url")
    if entry.get("number") is None or seen.get("problem") in ("shape", "conflict"):
        reading = None
    now = (reading or {}).get("state")
    state = run_records.proposal_state(entry, now, False)
    again = f"/sdlc:close {number}"
    if state == "direct":
        # Its `Close` is pushed, or on its way (682): only close knows which, and finishes it.
        said = f"landing directly: {again} finishes it"
    elif state is None and url:
        # A checkout's own entry (535): close reads the number, and asks, the first time it runs.
        said = f"its pull request was opened from another checkout: {again} goes on with it"
    elif state is None:
        said = f"its pull request isn't open yet: {again}"
    elif seen.get("problem") == "shape":
        said = (
            "merged in a shape that won't count it: "
            f"`sdlc.py close {number} --unrecorded` finishes it"
        )
    elif state == "merged":
        said = f"merged: {again} finishes it"
    elif state == "closed":
        said = f"pull request closed: /sdlc:drop {number} ends it, or reopen it, then {again}"
    elif now == "open":
        said = f"{proposal_facts(reading, behind)}: {_proposal_step(number, reading, behind)}"
    elif seen.get("problem") == "conflict" or seen.get("mergeable") == "conflicting":
        said = f"conflicts with the base branch: /sdlc:ship {number}, then {again}"
    elif behind:
        said = f"waiting on review, behind by {behind}: {again} brings it up to date"
    elif seen.get("auto_merge") is False:
        said = f"waiting on review, auto-merge is off: once approved, {BY_HAND_MERGE}, then {again}"
    else:
        said = f"waiting on review: {again} once it has merged"
    if now == "unknown":
        said += f" (GitHub couldn't be read: {reading.get('why')})"
    elif now == "unread":
        said += " (not read yet)"
    return {"said": said, "url": url}


# The release landing through a pull request (534), one at a time, in the git common dir: `number`
# and `url`, the pull request; `base` and `commit`, the release commit and the base branch's it
# sits on; `pushed`, the sha last pushed to `RELEASE_BRANCH`; `told`, the plan whose text the pull
# request shows; `subject` and `plan`, each unit's part with what `prepare` printed; `approved`, the
# key of the plan a yes covered, and `late`, the changes it named that landed after the proposal;
# `asked`, the `version` and `unit` it was proposed with; `was`, what the commit still pushed holds
# while its replacement isn't; `seen`, the tracker's last answer and when. Written by release alone,
# under `_main_lock()`, and gone with the release; `status` only reads it. When a release made here
# after a closed pull request leaves `RELEASE_BRANCH` on the remote, `PROPOSED_REF` alone stays, on
# release's own commit there, so the next proposal replaces it (543).
RELEASE_RECORD = "sdlc-release.json"
# The one branch a release is pushed as, whatever its version: a version that changes while it waits
# keeps its pull request. Never a local branch: `PROPOSED_REF` keeps its commit.
RELEASE_BRANCH = "sdlc-release"


def release_proposal(home: Path) -> dict | None:
    """The release in flight's record, or None when there is none or the file won't read."""
    where = git_common_dir(home)
    try:
        data = json.loads((where / RELEASE_RECORD).read_text(encoding="utf-8")) if where else None
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) and data else None


def release_unfinished(entry: dict) -> bool:
    """Whether a proposal's last run stopped before its commit was pushed or its text sent."""
    return (entry.get("pushed"), entry.get("told")) != (entry.get("commit"), entry.get("approved"))


def release_said(home: Path, trunk: str | None) -> dict | None:
    """What a release in flight waits on, for `status`, from its record and the base branch here:
    `{subject, units, said, url}`, or None with none. What release last saw, never what GitHub says
    now, so every wait names release, which asks."""
    entry = release_proposal(home)
    if entry is None:
        return None
    seen, again = entry.get("seen") or {}, "/sdlc:release"
    tip = _git(home, "rev-parse", "--verify", "-q", f"refs/heads/{trunk}")
    moved = tip != entry.get("base") or release_unfinished(entry)
    said = {
        None: f"its pull request isn't open yet: {again} opens it",
        "proposed": f"waiting on review: {again} once it has merged",
        "stale": f"waiting on review, and {trunk} has moved or its last push didn't finish: "
        f"{again} brings it up to date, or tags it once merged",
        "merged": f"merged: {again} finishes it",
        "closed": f"its pull request was closed: {again} starts it afresh",
    }[state := run_records.release_state(entry, None, moved)]
    if state == "proposed" and seen.get("auto_merge") is False:
        said = f"waiting on review, auto-merge is off: once approved, {BY_HAND_MERGE}, then {again}"
    elif state == "merged" and seen.get("problem") == "shape":
        said = f"merged in a way release can't tag by itself: {again} gives the way on"
    units = [p["name"] for p in entry.get("plan") or []]
    return {"subject": entry.get("subject") or "A release", "units": units, "said": said,
            "url": entry.get("url")}  # fmt: skip


# The retrospective, the setup refresh and the register move landing through a pull request (554,
# 589), at most one of each, under `retro`, `setup` and `register`, in the git common dir:
# `branch`, its own on the remote, and `subject`; `made`, the commit first made of the checkout's
# files, and `cleared`, whether those were put back;
# `commit` and `base`, the commit now, and the base branch's it sits on; `pushed`, the sha last
# pushed to `branch`; `told`, the commit the pull request was last told of, and `text`, a hash of
# what it says; `number` and `url`, the pull request; `approved`, the key of what the yes covered;
# `seen`, the tracker's last answer and when; and a move's `terms`, what its yes was given on.
# Written by `retro-commit`, `setup-commit` and `register` alone, under `_main_lock()`, and gone
# once merged; `status`, `readiness` and the nudge only read it.
RECORDS = "sdlc-records.json"
RECORD_KEY_HELP = (
    "the key `--check` gave with what its question named, where the commit goes through a pull "
    "request"
)
# The skill that moves each kind on.
RECORD_STEPS = {"retro": "/sdlc:retro", "setup": "/sdlc:setup", "register": "/sdlc:setup register"}
# The branch each is pushed as, its hex from the first commit made of it, so no two clones share
# one. Never a local branch: `PROPOSED_REF` keeps its commit.
RECORD_BRANCH_RE = re.compile(r"sdlc-(?:retro-\d{4}-\d{2}-\d{2}|setup|register)-[0-9a-f]{7}")


def record_proposals(home: Path) -> dict[str, dict]:
    """Each record in flight, by kind; {} when there is none or the file won't read."""
    where = git_common_dir(home)
    try:
        data = json.loads((where / RECORDS).read_text(encoding="utf-8")) if where else {}
    except (OSError, ValueError):
        return {}
    data = data if isinstance(data, dict) else {}
    return {k: data[k] for k in RECORD_STEPS if isinstance(data.get(k), dict) and data[k]}


def record_unfinished(entry: dict) -> bool:
    """Whether a record's last run stopped before its commit was pushed or its pull request told."""
    return not entry.get("pushed") == entry.get("told") == entry.get("commit")


def record_said(home: Path, trunk: str | None, kind: str) -> dict | None:
    """What a record in flight waits on, for `status`, the setup nudge and `readiness`, from its
    record and the base branch here: `{subject, state, said, url}` and the `line` that says all of
    it, or None with none. What its command last saw, never what GitHub says now, so every wait
    names the skill that asks."""
    entry = record_proposals(home).get(kind)
    if entry is None:
        return None
    seen, again = entry.get("seen") or {}, RECORD_STEPS[kind]
    tip = _git(home, "rev-parse", "--verify", "-q", f"refs/heads/{trunk}")
    moved = tip != entry.get("base") or record_unfinished(entry)
    said = {
        None: f"its pull request isn't open yet: {again} opens it",
        "proposed": f"waiting on review: {again} once it has merged",
        "stale": f"waiting on review, and {trunk} has moved or its last push didn't finish: "
        f"{again} brings it up to date, or finishes it once merged",
        "merged": f"merged: {again} finishes it",
        "closed": f"its pull request was closed: {again} starts afresh",
    }[state := run_records.record_state(entry, None, moved)]
    if state == "proposed" and seen.get("auto_merge") is False:
        said = f"waiting on review, auto-merge is off: once approved, {BY_HAND_MERGE}, then {again}"
    subject, url = entry.get("subject") or kind, entry.get("url")
    line = f"{subject}  → {said}  {url or ''}".rstrip()
    return {"subject": subject, "state": state, "said": said, "url": url, "line": line}


def deploy_ended(entry: dict) -> str:
    """How a stopped deploy ended, as the parentheses of its line say it (488 R8), from its own
    fields: `exit <n>`; with no exit, its `why`, after `never ran: ` unless a close had started it
    (`started`), when it may have run; else `timed out` for its timeout's line; else `no exit`."""
    if entry.get("exit") is not None:
        return f"exit {entry['exit']}"
    if why := entry.get("why"):
        return str(why) if entry.get("started") else f"never ran: {why}"
    if str(entry.get("line") or "").startswith("timed out"):
        return "timed out"
    return "no exit"


def deploy_line(change: str, entry: dict, train: bool = False, running: bool = False) -> str:
    """One open deploy as close's refusal and `status` say it (488 R8), what happened and the way
    on, no advice of its own: a `deploying` one running since when (`running`, its lock held),
    else its close stopped before it finished and is rerun; a stopped one how it ended
    (`deploy_ended()`) and its own last line, a waiting one (516 R7) the same but waiting on you
    and the person's command in place of the line when it printed one, then `sdlc.py deployed
    <NNN>`, and `/sdlc-factory:land` after when a landing train names it."""
    number = change.split("-")[0]
    if entry.get("state") == "deploying":
        if running:
            at = re.search(r"T(\d\d:\d\d)", str(entry.get("at") or ""))
            since = f"{at.group(1)} UTC" if at else "an unknown time"
            return f"{change}'s deploy is running since {since}: {entry.get('command')}"
        return f"{change}'s close stopped before its deploy finished: rerun /sdlc:close {number}"
    land = ", then /sdlc-factory:land" if train else ""
    if entry.get("state") == "waiting":
        # A handover (516 R7): the person's step, as the deploy printed it, else its own line.
        step = entry.get("person_command") or entry.get("line")
        said = f": {step}" if step else ""
        return (
            f"{change}'s deploy is waiting on you ({deploy_ended(entry)}){said}; once you've done "
            f"it, sdlc.py deployed {number}{land}"
        )
    said = f": {entry['line']}" if entry.get("line") else ""
    return (
        f"{change}'s deploy stopped ({deploy_ended(entry)}){said}; once you've done what it says, "
        f"sdlc.py deployed {number}{land}"
    )


def _train_text(home: Path) -> str:
    """The factory's train state as written, `run_records.TRAIN_STATE` in the git common dir; ""
    with none, or one that is no text. Read only: core never writes it nor acts on it (463 R8)."""
    common = git_common_dir(home)
    try:
        return (common / run_records.TRAIN_STATE).read_text(encoding="utf-8") if common else ""
    except (OSError, UnicodeDecodeError):
        return ""


def _train_order(home: Path) -> list | None:
    """The factory's train under way, its `order`, as `read_train()` reads it, or None with none
    or one that won't read."""
    return run_records.train_order(_train_text(home))


def train_of(home: Path) -> dict | None:
    """The factory's train under way as `status` shows it (524), None with none or one that won't
    read: `changes`, in the train's order, each `change` and `state` (`train_members()`, one the
    state names no entry for left out) and a live one's `step`, the step it stopped `after` and
    what it `waits` on, from its own `runs/land-step.md` in its checkout, each None when nothing
    says; a landed one whose checkout still stands `unfinished` when the base holds its `Close`
    (`close_on_trunk()`, 792); whether a loop is `running` it (`train_run_held()`, tried only with
    a train); and with
    none, the `command` that takes it on, for its first live change or the one it proposed (555),
    whose pull request's `number` it carries; and `next`, each change it proposed for the next
    landing with why (`train_next()`, 604 R13). It writes nothing."""
    text = _train_text(home)
    members = run_records.train_members(text)
    if members is None:
        return None
    trees = {branch: tree for tree, branch in _change_trees(home)}
    trunk = load_config(home)[0]["git"]["base"]
    changes = []
    for member in members:
        name, step = member["change"], None
        if member["state"] is None:
            continue
        if member["state"] == "landed" and name in trees and trunk:
            # Its close stopped part way, its worktree still standing (792 R8).
            member = {**member, "unfinished": bool(close_on_trunk(home, name, trunk))}
        if member["state"] == "live" and name in trees:
            path = work_dir(trees[name]) / name / run_records.LAND_STEP
            with suppress(OSError):
                step = run_records.read_land_step(
                    path.read_text(encoding="utf-8", errors="replace")
                )
        said = {key: (step or {}).get(key) for key in ("step", "after", "waits")}
        changes.append({**member, **said})
    running = train_run_held(home)
    # A landed one whose close is unfinished first: the landing finishes it before anything else.
    first = next((c["change"] for c in changes
                  if c.get("unfinished") or c["state"] in ("proposed", "live")), None)  # fmt: skip
    command = f"/sdlc-factory:land {first.split('-')[0]}" if first and not running else None
    return {"changes": changes, "running": running, "command": command,
            "next": run_records.train_next(text) or []}  # fmt: skip


def _train_lines(train: dict) -> list[str]:
    """`status`'s Train section under its heading, from `train_of()`'s reading: a line for each
    change, `(joined mid-train)` after one the marshal added, a line for each change proposed for
    the next landing (604 R13), then whether a loop runs it and, with none, the command that
    does."""
    lines = []
    for i, c in enumerate(train["changes"], 1):
        if c["state"] == "proposed":
            # Its pull request, from the train's state alone (555 R19).
            said = f"waiting on #{c.get('number') or '?'}"
        elif c.get("unfinished"):
            said = "landed, its close unfinished"
        elif c["state"] != "live":
            said = {"landed": "landed", "ejected": "put back"}[c["state"]]
        elif not c["step"]:
            said = "no step recorded"
        elif c["step"] in run_records.LAND_STOPS:
            said = f"stopped at {c['after'] or 'a step'}"
        else:
            said = f"at {c['step']}" + (f": {c['waits']}" if c["waits"] else "")
        joined = " (joined mid-train)" if c.get("joined") else ""
        lines.append(f"    {i}. {c['change']}  {said}{joined}")
    lines += [
        f"    proposed for the next landing: {n['change']} ({n['why']})"
        for n in train.get("next") or []
    ]
    if train["running"]:
        return [*lines, "    its loop is running"]
    if not train["command"]:
        return [*lines, "    no loop runs it, and nothing in it is left to land"]
    return [*lines, f"    no loop runs it: {train['command']}"]


def deploys_of(home: Path) -> list[dict]:
    """Every open deploy as `status` and the board show it (448 R11, 488 R7): `change`, `state`,
    `command`, `since` (its `at`), `running` (`deploy_running()`, tried only for a `deploying`
    entry), whether a landing train names it (`train`), its line as `said`, and a stopped or
    waiting one's `exit`, `line`, `tail`, `why` and `person_command` (516) when it has them;
    sorted by change. A `deploying` entry whose
    lock is free is read again, since its close writes the outcome before it lets the lock go.
    Writes nothing, and never makes a lock."""
    found = deploy_record(home)
    order = _train_order(home) if found else None
    out = []
    for name, entry in sorted(found.items()):
        running = entry.get("state") == "deploying" and deploy_running(home, name)
        if entry.get("state") == "deploying" and not running:
            entry = deploy_record(home).get(name)
            if entry is None:
                continue
        train = bool(order) and name in order
        shown = {"change": name, "state": entry.get("state"), "command": entry.get("command"),
                 "since": entry.get("at"), "running": running, "train": train}  # fmt: skip
        kept = ("exit", "line", "tail", "why", "person_command")
        shown |= {k: entry[k] for k in kept if k in entry}
        # A stop a crashed close left may have run: its start says so (`deploy_ended()`).
        if entry.get("state") == "stopped" and entry.get("started"):
            shown["started"] = entry["started"]
        shown["said"] = deploy_line(name, entry, train, running)
        out.append(shown)
    return out


def cmd_deployed(root: Path, ident: str) -> int:
    """The person's word that a change's deploy is done (448 R10, 488 R12): remove its entry from
    `DEPLOY_RECORD`, in any state, under `_main_lock()` so it never races a close's write. It
    never runs the deploy. No entry, or one whose deploy is running (its lock held), is a refusal,
    and nothing is written."""
    main = main_root(root)
    with closing._main_lock(main):
        found = [k for k in deploy_record(main) if names_change(k, ident)]
        if len(found) != 1:
            return _refused(
                f"{ident!r} names {len(found) or 'no'} recorded deploy(s)"
                + (f": {', '.join(found)}" if found else "")
            )
        if deploy_running(main, found[0]):
            return _refused(
                f"{found[0]}'s deploy is running: its close holds its lock; run this once it ends"
            )
        entry = deploy_record(main)[found[0]]
        if err := _write_deploy_record(main, found[0], None):
            return _refused(f"the deploy record couldn't be written: {err}")
    print(json.dumps({"removed": found[0], "was": entry}, indent=2, ensure_ascii=False))
    return 0


@command(
    "deployed",
    "the person's word that a landed change's stopped deploy, or one waiting on them, is done: "
    "remove its entry from the deploy record, so the next close goes ahead; refused while it "
    "runs; runs nothing",
    arg("id", help="the change, e.g. 023"),
)
def cli_deployed(root: Path, home: Path, args) -> int:
    return cmd_deployed(root, args.id)


@command(
    "pr-check",
    'what this repo needs before [git] land = "pr", each met, unmet or unknown with what to do; '
    "reads the remote and GitHub and changes nothing; exit 1 when one is unmet",
    arg(
        "--setup",
        action="store_true",
        help="also the facts setup's landing question shows, and its recommendation; with no "
        "config, judged against what a first setup would write",
    ),
)
def cli_pr_check(root: Path, home: Path, args) -> int:
    return land_change.cmd_pr_check(root, setup=args.setup)


def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    """Append the factory's records ledger line for `text`, about to be written to the hand
    gate's `path` in change `folder`, under the ledger's lock, as `factory.py`'s `_vouch()` does
    (pinned by `tests/test_records_ledger.py`): the factory reads a green hand gate only while the
    ledger vouches for it. Raises OSError when it can't, so no record is written unvouched."""
    where = _ledger_dir(root)
    if where is None:
        raise OSError("no git common dir to keep the records ledger in")
    line = run_records.ledger_line(folder.name, path.relative_to(folder).as_posix(), text)
    fd = os.open(where / run_records.RECORDS_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
    try:
        start = time.monotonic()
        # A split pair: `closing.py` keeps only the blocking `_lock()` close's lock needs, so the
        # try without waiting is this module's `_try_lock()`; releasing is the same either way,
        # and `closing._unlock()` is the one copy of it.
        while not _try_lock(fd):
            if time.monotonic() - start >= LEDGER_LOCK_WAIT:
                raise OSError(f"the records ledger stayed locked for {LEDGER_LOCK_WAIT:g}s")
            time.sleep(0.05)
        try:
            ledger = where / run_records.RECORDS_LEDGER
            with open(ledger, "a", encoding="utf-8", newline="\n") as f:
                f.write(line)
        finally:
            closing._unlock(fd)
    finally:
        os.close(fd)


def _hand_vouched(root: Path, folder: Path, path: Path) -> bool:
    """Whether the hand gate's record at `path` is one a script wrote, by the factory's ledger
    (`run_records.vouched_in()`)."""
    where = _ledger_dir(root)
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return False
    rel = path.relative_to(folder).as_posix()
    return where is not None and run_records.vouched_in(
        where / run_records.RECORDS_LEDGER, folder.name, rel, text
    )


def cmd_gate(root: Path, ident: str) -> int:
    """Run the base branch's `[commands] check` on a change built by hand, from its checkout, and
    add the attempt to its folder's `build/gate.md`, as `factory.py gate` records a round's: PASS
    only on exit 0, within `GATE_TIMEOUT`, with every path the build covers as it found it. The
    check is read from the base branch, never the checkout, so a change can't edit the gate that
    judges it. Writes only that file, holding no path of this machine's. Never pre-approved: it
    runs a command, as `accept` does. A factory run is refused while it builds (`factory.py gate`
    gates it); at `stage: test`, where the factory's own gate has stopped, it gates it too, and its
    record clears the approver's `gate` reasons while it is current (`needs_of()`)."""
    home = main_root(root)
    based = load_config(home)[0]["git"]
    trunk = based["base"]
    if refusal := trunk_refusal(home, trunk, based["base_source"]):
        return _refused(refusal)
    cfg = _config_at(home, f"refs/heads/{trunk}")
    if cfg is None:
        return _refused(f"the base branch's {HOST_DIR}/config.toml doesn't parse")
    command = cfg["commands"]["check"]
    if not isinstance(command, str) or not command.strip():
        return _refused(f"the base branch's {HOST_DIR}/config.toml has no [commands] check")
    folder = _one_change(root, ident)
    if folder is None:
        return 1
    if (folder / "runs").is_dir() and _stage(folder) != "test":
        return _refused(f"{folder.name} is a factory run: its gate is `factory.py gate`")
    checkout = checkout_of(folder)
    branch = _git(checkout, "rev-parse", "--abbrev-ref", "HEAD")
    if branch != folder.name:
        return _refused(
            f"{_shown(checkout, home)} is on {branch or '?'!r}, not {folder.name}: the record "
            "must judge the change's own branch"
        )
    # Never appended to a record no script wrote (199): its forged attempts would be vouched too.
    path = folder / run_records.HAND_GATE
    if path.is_file() and not _hand_vouched(checkout, folder, path):
        return _refused(
            f"{run_records.HAND_GATE.as_posix()} isn't a record the script wrote: remove it, "
            "then run this again; nothing was run"
        )
    # With the factory, the hand gate takes a gate's weight in its pool (355 R14); without it,
    # none, and every core, as before 113.
    machine = _machine_at(home, trunk) if factory_enabled(home)[0] else None
    if machine:
        slot = _hand_slot(home, machine, folder.name, SLOT_WAIT)
        cpus = machine_share(machine["gate_weight"], machine["slots"])
    else:
        slot, cpus = nullcontext((None, 0.0)), usable_cores()
    try:
        with slot as (held, waited):
            fork, paths = _hand_paths(checkout, trunk)
            before = _hand_digests(checkout, paths)
            build = _hand_hash(fork, before)
            start = time.monotonic()
            try:
                # In a process group of its own, so a timeout ends all it started (458).
                proc = subprocess.Popen(
                    _sh(command), cwd=checkout, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                    encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
                    env={**host_env(), SDLC_CPUS: str(cpus)}, **_own_group(),
                )  # fmt: skip
                stdout, stderr = _communicate_whole(proc, GATE_TIMEOUT)
                code, output = proc.returncode, (stdout or "") + (stderr or "")
                exit_text = str(code)
            except subprocess.TimeoutExpired as e:
                # A timeout's partial output is bytes even in text mode.
                partial = [o.decode("utf-8", "replace") if isinstance(o, bytes) else o or ""
                           for o in (e.stdout, e.stderr)]  # fmt: skip
                code, output = None, "".join(partial) + f"\ntimed out after {GATE_TIMEOUT}s"
                exit_text = "timeout"
            except OSError as e:
                code, output, exit_text = None, f"didn't run: {e}", "didn't run"
            seconds = round(time.monotonic() - start, 1)
            after = _hand_digests(checkout, _hand_paths(checkout, trunk)[1])
    except MemoryTimeout:
        return _refused(
            f"the machine stayed short of memory for {_wait_text(SLOT_WAIT)}: nothing was "
            "judged, run it again"
        )
    except SlotTimeout:
        slots, need = machine["slots"], machine["gate_weight"]
        what = "gate slot" if need == 1 else f"{need} gate slots"
        return _refused(
            f"no {what} came free in {_wait_text(SLOT_WAIT)} (a pool of {slots}): "
            "nothing was judged, run it again"
        )
    changed = sorted(p for p in set(before) | set(after) if before.get(p) != after.get(p))
    verdict = "PASS" if code == 0 and not changed else "FAIL"
    # Checked again after the slot wait and the run, before the earlier record is read: one
    # rewritten by hand meanwhile would be vouched along with this attempt.
    if path.is_file() and not _hand_vouched(checkout, folder, path):
        return _refused(
            f"{run_records.HAND_GATE.as_posix()} isn't a record the script wrote: remove it, "
            "then run this again; this attempt was not recorded"
        )
    attempt = len(run_records.gate_attempts(path)) + 1
    # 839: each credential and match of the base branch's `[evidence] redact` hidden, the output
    # cleaned whole before the cut, and the tail again as the block a reader checks.
    shapes = _redact_at(home, trunk)
    output = run_records.redacted(output, shapes)
    output = run_records.placeholders(output, checkout, _hand_main(checkout))
    # The `python` the check's `PATH` finds first, as `factory.py gate` records it (332).
    python = run_records.placeholders(python_found(host_env()), checkout, _hand_main(checkout))
    kept = output.rstrip().splitlines()[-GATE_TAIL:] or ["(no output)"]
    tail = "".join(f"    {line}\n" for line in run_records.cleaned_block(kept, shapes))
    tree = f"changed: {', '.join(changed)}" if changed else "unchanged"
    section = (
        f"## Attempt {attempt}\n\nVerdict: {verdict}\nCommand: {command}\n"
        f"Build: {build}\nExit: {exit_text}\nPython: {python}\nSeconds: {seconds}\n"
        f"Waited: {waited}\n"
        f"Tree: {tree}\n\n"
        f"Last {GATE_TAIL} lines of its output:\n\n{tail}"
    )
    # The first line is the latest verdict; the attempts before it stay as they were.
    earlier = path.read_text(encoding="utf-8").partition("\n")[2] if path.is_file() else ""
    earlier = earlier.rstrip("\n") + "\n" if earlier.strip() else ""
    path.parent.mkdir(parents=True, exist_ok=True)
    text = f"GATE: {verdict}\n{earlier}\n{section}"
    # Vouched before it is written, as `factory.py gate` does.
    try:
        _vouch(checkout, folder, path, text)
    except OSError as e:
        return _refused(f"couldn't vouch for {run_records.HAND_GATE.as_posix()}, so wrote "
                        f"nothing: {e}")  # fmt: skip
    path.write_text(text, encoding="utf-8", newline="\n")
    out = {"change": folder.name, "attempt": attempt, "verdict": verdict, "exit": exit_text}
    out.update(seconds=seconds, waited=waited, slot=held, tree=tree)
    out["to"] = path.relative_to(checkout).as_posix()
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0 if verdict == "PASS" else 1


@command(
    "gate",
    "run the base branch's check on a change built by hand, into build/gate.md; never pre-approved",
    arg("id", help="the 3-digit id, e.g. 025"),
)
def cli_gate(root: Path, home: Path, args) -> int:
    return cmd_gate(root, args.id)


# A test runner's count in a gate's output, `3309 passed` or `2 failed, 10 passed`.
RUNNER_COUNT_RE = re.compile(r"\b\d+ (?:passed|failed)\b")


def gate_summary(attempt: dict) -> str | None:
    """What a gate attempt's output says of how it ended, for the board's badge: the last line of
    its tail holding a runner's count (`RUNNER_COUNT_RE`); on a red attempt with none, the tail's
    last non-empty line; on a green one with none, None. The tail is already masked."""
    tail = [line.strip() for line in attempt.get("tail") or []]
    counted = [line for line in tail if RUNNER_COUNT_RE.search(line)]
    if counted:
        return counted[-1]
    filled = [line for line in tail if line and line != "(no output)"]
    return filled[-1] if filled and attempt.get("verdict") == "FAIL" else None


def hand_gate(folder: Path, home: Path, trunk: str | None) -> dict | None:
    """A change's hand gate record as the board and status read it: None without `build/gate.md`,
    else its last attempt's `verdict`, `exit`, `seconds`, `command` and `summary`
    (`gate_summary()`), its `attempts` and `fails`, its
    `path`, and whether it is `current`: that attempt judged the build as it stands now
    (`hand_build()`), on the change's own branch. A record that won't read is `current: false`
    with a `problems` line, never an exception: it stands for nothing judged."""
    path = folder / run_records.HAND_GATE
    if not path.is_file():
        return None
    checkout = checkout_of(folder)
    rel = path.relative_to(checkout).as_posix()
    try:
        attempts = run_records.gate_attempts(path)
    except OSError as e:
        attempts, why = [], f"{rel} couldn't be read: {e}"
    else:
        why = f"{rel} has no ## Attempt section with its Verdict: line"
    last = attempts[-1] if attempts else None
    out = {
        "verdict": last["verdict"] if last else None,
        "current": False,
        "exit": last["exit"] if last else None,
        "command": last["command"] if last else None,
        "summary": gate_summary(last) if last else None,
        "seconds": last["seconds"] if last else None,
        "attempts": len(attempts),
        "fails": sum(a["verdict"] == "FAIL" for a in attempts),
        "path": rel,
    }
    if not last or not last["verdict"]:
        return out | {"problems": [why]}
    on_branch = _git(checkout, "rev-parse", "--abbrev-ref", "HEAD") == folder.name
    out["current"] = bool(
        trunk and on_branch and last["build"] and last["build"] == hand_build(checkout, trunk)
    )
    return out


# ---------------------------------------------------------------- the skills' own cases
#
# `evals/` holds a `claude plugin eval` suite for the core skills, in this plugin's own repo; a
# host declares its own suite in its base branch's `[cases]` (313), run by its own runner. No
# command here has `eval` in its name: the harness refuses a command line holding the word from
# a worktree session. `cases` and `cases compare` only read; `run-cases` writes under
# `.sdlc/reports/` and is never pre-approved, like `accept`: each run is a paid model call.
CASES_DIR = "evals"
REPORTS = ".sdlc/reports"
CASES_RUN = "cases"  # a run's folder: `cases-<date>-<n>`
# What a run grants: a case's own `allowed_tools` grants none of these.
CASE_TOOLS = ("Bash", "Write", "Edit")
CASE_CAP = {"change": ("1", "5"), "full": ("3", "20")}  # runs per case, and the USD ceiling
# How long a host's `[cases] scope` may run, offline and free by its contract (313 R6).
CASE_SCOPE_TIMEOUT = 60
# How long a timed-out scope's output is waited for once its process group is killed (325 R8).
CASE_KILL_GRACE = 2
# Why a host's `[cases]` command that can't reach the change runs nothing (325 R4).
NO_CHECKOUT = "the base branch's [cases] {key} names no {{checkout}}"
# What a tool's result says when the eval's macOS sandbox couldn't start git: `/usr/bin/git` is
# xcrun's stub, which the sandbox refuses its Command Line Tools and its cache. Every run there
# meets it, so a failed run is the environment's only when it never got past it (267).
CASE_ENV_MARKERS = ("xcode-select: Failed to locate 'git'",)
# What a Bash call runs when it is the skill's own flow: a call of it that comes back without an
# error after the marker is a run that got past the sandbox.
CASE_SCRIPT = "sdlc.py"
CASE_RESULTS = ("passed", "passed on rerun", "failed", "environment")
CAP_WHY = "not rerun: the cost cap"
UNAVAILABLE = ("currently unavailable", "early access")


def case_tags(evals: Path) -> dict[str, list[str]]:
    """Each case (a folder holding `prompt.md`) and the tags its `case.yaml` gives it."""
    found = {}
    for prompt in sorted(evals.glob("*/prompt.md")):
        try:
            meta = yaml.safe_load((prompt.parent / "case.yaml").read_text(encoding="utf-8"))
        except (OSError, yaml.YAMLError):
            meta = None
        tags = meta.get("tags") if isinstance(meta, dict) else None
        found[prompt.parent.name] = [str(t) for t in tags] if isinstance(tags, list) else []
    return found


def cases_scope(paths: list[str], tags: dict[str, list[str]]) -> list[str]:
    """The cases a diff's paths call for: those tagged with a core skill `landing_reach()` says it
    touches (`sdlc:ship` is tag `ship`). The factory's skills have no cases here."""
    skills = {s.removeprefix("sdlc:") for s in landing_reach(paths).get("skills", [])}
    return sorted(c for c, t in tags.items() if skills & set(t))


def compare_runs(prev: dict | None, cur: dict) -> dict:
    """Two `plugin eval` results' case scores side by side: each case's score now, before and the
    change, the cases that fell or failed, and `rerun`: a `--case` glob each, one run apiece, since
    the CLI takes one glob a run. A result that isn't the shape expected gives no cases, never an
    exception."""

    def scores(result: dict | None) -> dict[str, float]:
        out = {}
        for case in (result or {}).get("cases") or []:
            if isinstance(case, dict) and isinstance(case.get("name"), str):
                score = (case.get("aggregates") or {}).get("score")
                if isinstance(score, int | float):
                    out[case["name"]] = float(score)
        return out

    now, before = scores(cur), scores(prev)
    rows = [
        {"case": c, "score": s, "before": before.get(c),
         "delta": None if c not in before else round(s - before[c], 3)}
        for c, s in sorted(now.items())
    ]  # fmt: skip
    failed = [r["case"] for r in rows if r["score"] < 1]
    fell = [r["case"] for r in rows if r["delta"] is not None and r["delta"] < 0]
    rerun = [["--case", c] for c in failed]
    return {"cases": rows, "failed": failed, "fell": fell, "rerun": rerun,
            "passed": bool(rows) and not failed}  # fmt: skip


def case_runs(result: dict | None) -> dict[str, list[dict]]:
    """Each case's runs in a `plugin eval` result, in order: its `score`, whether it `failed`
    (below 1, or an error), its failing graders (`name`, `explanation`) and its `trace_path`.
    A result that isn't the shape expected gives no cases, never an exception."""
    out: dict[str, list[dict]] = {}
    for case in (result or {}).get("cases") or []:
        if not isinstance(case, dict) or not isinstance(case.get("name"), str):
            continue
        runs = ((case.get("arms") or {}).get("with")) or []
        out[case["name"]] = [
            {"score": float(r["score"]) if isinstance(r.get("score"), int | float) else 0.0,
             "failed": not (isinstance(r.get("score"), int | float) and r["score"] >= 1)
                       or bool(r.get("error")),
             "graders": [{"name": g.get("name"), "explanation": g.get("explanation")}
                         for g in r.get("graders") or []
                         if isinstance(g, dict) and g.get("passed") is False],
             "trace_path": r.get("tracePath") if isinstance(r.get("tracePath"), str) else None,
             "trace": None, "environment": False}
            for r in runs if isinstance(r, dict)
        ]  # fmt: skip
    return out


def _environment_run(trace: Path | None) -> bool:
    """Whether a run's trace shows the sandbox couldn't start git and the run never got past it:
    one of `CASE_ENV_MARKERS` in a tool's result (a `user` entry's `tool_result`, as text or text
    blocks), never in the agent's own words or the prompt, and no later Bash call naming
    `CASE_SCRIPT` that came back without an error and without the marker (267). False for a
    trace that can't be read."""
    try:
        lines = trace.read_text(encoding="utf-8", errors="replace").splitlines() if trace else []
    except OSError:
        return False
    script_calls: set[str] = set()
    seen = False
    for line in lines:
        try:
            entry = json.loads(line)
        except ValueError:
            continue
        if not isinstance(entry, dict) or entry.get("type") not in ("assistant", "user"):
            continue
        content = (entry.get("message") or {}).get("content")
        for block in content if isinstance(content, list) else []:
            if not isinstance(block, dict):
                continue
            if entry["type"] == "assistant":
                given = block.get("input") if block.get("type") == "tool_use" else None
                command = given.get("command") if isinstance(given, dict) else None
                if isinstance(command, str) and CASE_SCRIPT in command:
                    script_calls.add(block.get("id"))
                continue
            if block.get("type") != "tool_result":
                continue
            said = block.get("content")
            if isinstance(said, list):
                said = "\n".join(b.get("text", "") for b in said if isinstance(b, dict))
            if isinstance(said, str) and any(m in said for m in CASE_ENV_MARKERS):
                seen = True
            elif seen and block.get("tool_use_id") in script_calls and not block.get("is_error"):
                return False
    return seen


def classify_runs(runs: dict[str, list[dict]]) -> None:
    """Mark each failed run whose trace (the kept copy, else the eval's own) shows the sandbox
    couldn't start git, and that it never got past it (`_environment_run()`), as `environment`.
    A passing run never is."""
    for case_runs_ in runs.values():
        for r in case_runs_:
            where = r.get("kept") or r.get("trace_path")
            r["environment"] = r["failed"] and _environment_run(Path(where) if where else None)


def _workspace_of(trace: Path) -> Path | None:
    """The eval's own temporary workspace a trace sits in: the nearest folder named `e-*` above
    it, and only when that folder is directly in the resolved system temp dir or `/tmp`. None
    for anything else, which is never removed."""
    ws = next((p for p in trace.parents if p.name.startswith("e-")), None)
    if ws is None:
        return None
    temps = {Path(tempfile.gettempdir()).resolve()}
    if Path("/tmp").is_dir():
        temps.add(Path("/tmp").resolve())
    return ws if ws.resolve().parent in temps else None


def _remove_workspace(ws: Path) -> bool:
    """Remove an eval's workspace, whose folders it leaves unwritable (`e-*` and its `sealed/`):
    each folder is made the owner's to write first, never through a link. False when it stays."""
    try:
        os.chmod(ws, 0o700)
        for top, dirs, _ in os.walk(ws):
            for d in dirs:
                if not os.path.islink(os.path.join(top, d)):
                    os.chmod(os.path.join(top, d), 0o700)
        shutil.rmtree(ws)
    except OSError:
        return False
    return not ws.exists()


def _keep_traces(run: Path, home: Path, runs: dict[str, list[dict]], suffix: str,
                 keep: bool) -> list[str]:  # fmt: skip
    """After a `plugin eval` call: copy each failed run's trace into `<run>/traces/<case>-<n>
    <suffix>.jsonl` (its `trace`, relative to `home`), mark the sandbox's failures, and, without
    `keep`, remove each run's workspace that `_workspace_of()` allows. Returns the folders left
    where they were, for a guard they failed or a delete refused."""
    left: list[str] = []
    for case, case_runs_ in runs.items():
        for n, r in enumerate(case_runs_, 1):
            src = Path(r["trace_path"]) if r["trace_path"] else None
            if r["failed"] and src is not None and src.is_file():
                to = run / "traces" / f"{case}-{'rerun' if suffix else n}.jsonl"
                to.parent.mkdir(parents=True, exist_ok=True)
                try:
                    shutil.copyfile(src, to)
                except OSError:
                    continue
                r["kept"] = str(to)
                r["trace"] = to.relative_to(home).as_posix()
    classify_runs(runs)
    if keep:
        return left
    for case_runs_ in runs.values():
        for r in case_runs_:
            if not r["trace_path"]:
                continue
            src = Path(r["trace_path"])
            ws = _workspace_of(src)
            if ws is None:
                near = next((p for p in src.parents if p.name.startswith("e-")), src.parent)
                if near.exists():
                    left.append(near.as_posix())
            elif ws.exists() and not _remove_workspace(ws):
                left.append(ws.as_posix())
    return sorted(set(left))


def case_verdicts(scope: str, runs: dict[str, list[dict]], reruns: dict) -> dict[str, dict]:
    """Each case's verdict from its runs, classed by `classify_runs()`: its `result` (one of
    `CASE_RESULTS`), its runs (score, failing graders, kept trace; a rerun's marked `rerun`) and
    `why`, when a failure wasn't rerun. A change's scope: a case fails only when its rerun
    (`reruns[case]`: its runs, or why there were none) fails too, and is `environment` only when
    every run it had was the sandbox's. A full run never reruns: a case fails on two failures of
    the skill's. A case whose every run was the sandbox's is `environment` in either."""
    out = {}
    for case, first in sorted(runs.items()):
        if not first:
            continue
        again = reruns.get(case)
        shown = [*first, *(again if isinstance(again, list) else [])]
        rows = [{"score": r["score"], "graders": r["graders"], "trace": r["trace"],
                 "environment": r["environment"], "rerun": i >= len(first)}
                for i, r in enumerate(shown)]  # fmt: skip
        verdict: dict = {"result": "passed", "runs": rows}
        skill = [r for r in shown if r["failed"] and not r["environment"]]
        if all(r["failed"] and r["environment"] for r in shown):
            verdict["result"] = "environment"
        elif scope == "full":
            verdict["result"] = "failed" if len(skill) >= 2 else "passed"
        elif any(r["failed"] and not r["environment"] for r in first):
            if isinstance(again, str) or not again:
                verdict |= {
                    "result": "failed",
                    "why": again if isinstance(again, str) else "rerun wrote no result",
                }
            elif any(r["failed"] for r in again):
                verdict["result"] = "failed"
            else:
                verdict["result"] = "passed on rerun"
        out[case] = verdict
    return out


def verdict_lists(verdicts: dict[str, dict]) -> dict[str, list[str]]:
    """The cases that `failed`, hit the `environment`, and `passed_on_rerun`."""
    of = {w: sorted(c for c, v in verdicts.items() if v.get("result") == w)
          for w in ("failed", "environment", "passed on rerun")}  # fmt: skip
    return {"failed": of["failed"], "environment": of["environment"],
            "passed_on_rerun": of["passed on rerun"]}  # fmt: skip


def cases_note(verdicts: dict[str, dict], run: str) -> str:
    """findings.md's line for a run, composed here only (`factory.py cases` writes it as given):
    `Skill evals: ran, <passed> of <cases>`, then each list that has a case, then the run."""
    lists = verdict_lists(verdicts)
    passed = sum(v.get("result") in ("passed", "passed on rerun") for v in verdicts.values())
    parts = [f"Skill evals: ran, {passed} of {len(verdicts)}"]
    for key, word in (("failed", "failed"), ("environment", "environment"),
                      ("passed_on_rerun", "passed on rerun")):  # fmt: skip
        if lists[key]:
            parts.append(f"{word}: {', '.join(lists[key])}")
    return "; ".join([*parts, f"run: {run}"])


# The lists `cases_note()` puts after `ran, <passed> of <cases>`, each `<word>: …`, and their keys.
CASES_NOTE_LISTS = {"failed": "failed", "environment": "environment",
                    "passed on rerun": "passed_on_rerun"}  # fmt: skip


def cases_note_lists(line: str) -> dict | None:
    """A `Skill evals:` line, read: whether it `ran`, its `skipped` why, the cases it lists as
    `failed`, `environment` and `passed_on_rerun`, and its `run` folder; None for any other line.
    `factory.py`'s `read_cases_note()` reads findings.md's line the same way, pinned by a test
    (313 R12)."""
    m = CASES_RE.match(line.strip())
    if not m:
        return None
    out: dict = {"ran": m.group(1) == "ran", "skipped": None, "run": None,
                 **{k: [] for k in CASES_NOTE_LISTS.values()}}  # fmt: skip
    if not out["ran"]:
        return {**out, "skipped": m.group(2).strip() or "no reason given"}
    for part in m.group(2).split("; ")[1:]:
        word, _, rest = part.partition(": ")
        if word == "run":
            out["run"] = rest.strip() or None
        elif word in CASES_NOTE_LISTS:
            out[CASES_NOTE_LISTS[word]] = [c.strip() for c in rest.split(",") if c.strip()]
    return out


def cases_failures(record: dict | None) -> dict[str, list[str]]:
    """Each failed case in a run's `scope.json` and the graders that failed in its runs, in
    order, once each: what the landing shows of a failure. `factory.py` reads it with a copy,
    pinned by a test. {} for a record from before verdicts, or none."""
    out: dict[str, list[str]] = {}
    verdicts = (record or {}).get("verdicts")
    for case, v in sorted(verdicts.items()) if isinstance(verdicts, dict) else []:
        if not isinstance(v, dict) or v.get("result") != "failed":
            continue
        names = [g.get("name") for r in v.get("runs") or [] if isinstance(r, dict)
                 for g in r.get("graders") or [] if isinstance(g, dict)]  # fmt: skip
        out[case] = list(dict.fromkeys(n for n in names if isinstance(n, str)))
    return out


def _claude_version() -> str | None:
    try:
        out = subprocess.run(
            ["claude", "--version"], capture_output=True, encoding="utf-8", errors="replace",
            timeout=30, stdin=subprocess.DEVNULL,
        )  # fmt: skip
    except (OSError, subprocess.TimeoutExpired):
        return None
    words = out.stdout.split()
    return words[0] if out.returncode == 0 and words else None


def _case_runs(home: Path) -> list[Path]:
    """The runs `run-cases` made, oldest first."""
    reports = home / REPORTS
    runs = [p for p in reports.glob(f"{CASES_RUN}-*") if p.is_dir()] if reports.is_dir() else []

    def order(p: Path) -> tuple[str, int]:
        day, _, n = p.name.removeprefix(f"{CASES_RUN}-").rpartition("-")
        return day, int(n) if n.isdigit() else 0

    return sorted(runs, key=order)


def _read_json(path: Path) -> dict | None:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def _run_summary(run: Path) -> dict:
    """A run's scope and outcome: its confirmed failures from its record's verdicts, and, for a
    run made before there were any, from its `result.json`'s scores."""
    scope = _read_json(run / "scope.json") or {}
    result = _read_json(run / "result.json")
    found = compare_runs(None, result or {})
    if isinstance(scope.get("verdicts"), dict):
        failed = verdict_lists(scope["verdicts"])["failed"]
        passed = not failed if result else None
    else:
        failed, passed = found["failed"], found["passed"] if result else None
    return {
        "run": run.name, "scope": scope.get("scope"), "change": scope.get("change"),
        "skipped": scope.get("skipped"), "passed": passed, "failed": failed,
        "claude": (result or {}).get("claudeVersion"), "cost_usd": (result or {}).get("costUsd"),
    }  # fmt: skip


def _full_history(runs: list[Path]) -> list[dict]:
    """Every full run, oldest first: its date, Claude Code version, cost, and each case's score
    and verdict (from its record's verdicts, else `passed` at a score of 1)."""
    out = []
    for run in runs:
        record = _read_json(run / "scope.json") or {}
        result = _read_json(run / "result.json")
        if record.get("scope") != "full" or result is None:
            continue
        verdicts = record.get("verdicts") if isinstance(record.get("verdicts"), dict) else {}
        rows = compare_runs(None, result)["cases"]
        day = run.name.removeprefix(f"{CASES_RUN}-").rpartition("-")[0]
        out.append({
            "run": run.name, "date": day, "claude": result.get("claudeVersion"),
            "cost_usd": result.get("costUsd"),
            "cases": [{"case": r["case"], "score": r["score"],
                       "result": (verdicts.get(r["case"]) or {}).get("result")
                       or ("passed" if r["score"] >= 1 else "failed")} for r in rows],
        })  # fmt: skip
    return out


def _host_cases(home: Path, trunk: str | None) -> dict | None:
    """A host's `[cases]` `scope` and `run`, read from the base branch's config alone
    (`_config_at()`), so a change can't add, drop or reword its own (313 R4), and the `commit`
    they were read at, the base branch's tip, whose tree they run from (`_base_tree()`, 325): one
    commit for the config and the code, however the branch moves. None when the table names only
    one of them (R2), when there is no base branch, or when its config won't parse."""
    commit = _git(home, "rev-parse", "--verify", "-q", f"{trunk}^{{commit}}") if trunk else None
    cfg = _config_at(home, commit) if commit else None
    table = (cfg or {}).get("cases") or {}
    if not (table.get("scope") and table.get("run")):
        return None
    return {"scope": table["scope"], "run": table["run"], "commit": commit}


def has_cases(home: Path) -> bool:
    """Whether the repo has skills' cases to run: this plugin's own `evals/`, or a host's
    `[cases]` on its base branch. The one predicate retro's surface asks (313 R18)."""
    if _own_repo(home) and (home / CASES_DIR).is_dir():
        return True
    return _host_cases(home, load_config(home)[0]["git"]["base"]) is not None


def _fill(command: str, **values: str) -> str:
    """A host's `[cases]` command with each `{name}` filled in, quoted for `sh`."""
    for name, value in values.items():
        command = command.replace("{" + name + "}", shlex.quote(value))
    return command


def _git_env(root: Path, env: dict[str, str], *args: str) -> str | None:
    """`_git()` with `env` over `git_env()`'s: for a git call on an index of its own
    (`_base_tree()`)."""
    try:
        out = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True,
            env=git_env(env),
        )  # fmt: skip
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None
    return out.stdout.strip()


@contextmanager
def _base_tree(home: Path, commit: str) -> Iterator[Path | None]:
    """A fresh checkout of `commit`'s tracked files, the base branch's tip, for a host's `[cases]`
    command to run from (325): its code, and all it imports or reads, is then the base branch's,
    which a change can't edit. Made under the system temp dir from a throwaway index
    (`read-tree`, then `checkout-index`, LFS left unfetched so it stays offline), so nothing is
    written into a checkout, an index, the git common dir or the worktree list, and each run has
    its own. Removed when the block ends, whatever happened in it; one that won't remove is left
    as `sdlc-cases-*` and changes no result. Yields None when git couldn't check it out."""
    tmp = Path(tempfile.mkdtemp(prefix="sdlc-cases-"))
    try:
        tree = tmp / "tree"
        tree.mkdir()
        env = {"GIT_INDEX_FILE": str(tmp / "index"), "GIT_LFS_SKIP_SMUDGE": "1"}
        made = _git_env(home, env, "read-tree", commit) is not None and _git_env(
            home, env, "checkout-index", "-a", f"--prefix={tree.as_posix()}/"
        ) is not None  # fmt: skip
        yield tree if made else None
    finally:
        _remove_workspace(tmp)


def _no_tree(commit: str) -> str:
    return f"couldn't check out the base branch at {commit[:12]}"


def _their_words(line: str) -> str:
    """A host command's own last line, cut to 200 characters and quoted, so none poses as the
    plugin's words in a question (313 F12, 325 R9)."""
    return json.dumps(line.strip()[:200], ensure_ascii=False)


def _kill_group(proc: subprocess.Popen) -> tuple | None:
    """End a timed-out scope and everything it started (325 R8): its process group, by `killpg`
    on POSIX, by `taskkill /T` on Windows; then wait at most `CASE_KILL_GRACE` for its output, and
    stop waiting if a process outside the group still holds the pipes. POSIX closes them; Windows
    leaves them to `communicate()`'s daemon reader threads, since closing a pipe another thread is
    reading blocks until that read ends. Returns that last read, `(stdout, stderr)`, or None when
    the wait ran out (458)."""
    if os.name == "nt":
        with suppress(OSError, subprocess.SubprocessError):
            subprocess.run(
                ["taskkill", "/T", "/F", "/PID", str(proc.pid)], capture_output=True,
                encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
                timeout=CASE_KILL_GRACE,
            )  # fmt: skip
    else:
        import signal

        with suppress(OSError):
            os.killpg(proc.pid, signal.SIGKILL)
    with suppress(OSError):
        proc.kill()
    try:
        return proc.communicate(timeout=CASE_KILL_GRACE)
    except subprocess.TimeoutExpired:
        if os.name == "nt":
            return None
        for pipe in (proc.stdout, proc.stderr):
            if pipe is not None:
                with suppress(OSError):
                    pipe.close()
    return None


def _own_group() -> dict:
    """`Popen`'s arguments that start a host's command in a process group of its own, so
    `_kill_group()` can end everything it starts: a new session on POSIX, a new process group on
    Windows (458). A copy in `factory.py`, pinned by a test."""
    if os.name == "nt":
        return {"creationflags": getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0x200)}
    return {"start_new_session": True}


def _communicate_whole(proc: subprocess.Popen, timeout: float) -> tuple:
    """`proc.communicate(timeout=timeout)` for a host's command started with `_own_group()`: on a
    timeout, or a Ctrl-C, which a session of its own never receives, its whole group is ended
    (`_kill_group()`), not only the `sh` (458), and the exception raised on, a timeout carrying the
    output read before the group ended, as `subprocess.run`'s does. A copy in `factory.py`,
    pinned by a test."""
    try:
        return proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired as e:
        read = _kill_group(proc)
        if read is not None:
            e.stdout, e.stderr = read
        raise
    except BaseException:
        _kill_group(proc)
        raise


def _host_scope(tree: Path, checkout: Path, merge_base: str, command: str) -> dict:
    """Run a host's `scope` once, from the base branch's `tree` (`_base_tree()`, 325 R1),
    `{base}` the merge base and `{checkout}` the change's checkout, in a process group of its own
    that a timeout after `CASE_SCOPE_TIMEOUT`, or a Ctrl-C, ends whole (`_communicate_whole()`),
    and read what it printed (313 R6): its `skills`, the cases in order as `scope`, each one's
    `suite` and `allowance`, and `cap_usd`. A run that fails, or prints anything but that shape,
    is `unread` with why and an empty `scope`, never an empty scope alone (R8)."""

    def unread(why: str) -> dict:
        return {"scope": [], "unread": why}

    argv = _fill(command, base=merge_base, checkout=checkout.as_posix())
    try:
        proc = subprocess.Popen(
            _sh(argv), cwd=tree, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, encoding="utf-8", errors="replace", env=host_env(),
            **_own_group(),
        )  # fmt: skip
    except OSError as e:
        return unread(f"didn't run: {e}")
    try:
        stdout, stderr = _communicate_whole(proc, CASE_SCOPE_TIMEOUT)
    except subprocess.TimeoutExpired:
        return unread(f"timed out after {CASE_SCOPE_TIMEOUT}s")
    if proc.returncode != 0:
        said = ((stderr or "").strip() or (stdout or "").strip()).splitlines()
        return unread(
            f"exit {proc.returncode}"
            + (f", the scope said: {_their_words(said[-1])}" if said else "")
        )
    try:
        data = json.loads(stdout)
    except ValueError:
        return unread("printed no JSON")
    if not isinstance(data, dict):
        return unread("printed JSON that isn't an object")
    cases = data.get("cases")
    if not isinstance(cases, list) or not all(
        isinstance(c, dict) and isinstance(c.get("name"), str) for c in cases
    ):
        return unread("`cases` isn't a list of objects each with a string `name`")
    cap = data.get("cap_usd")
    if (isinstance(cap, bool) or not isinstance(cap, int | float) or not math.isfinite(cap)
            or cap < 0):  # fmt: skip
        return unread("`cap_usd` isn't a non-negative number")
    skills = data.get("skills", [])
    if not isinstance(skills, list) or not all(isinstance(s, str) for s in skills):
        return unread("`skills` isn't a list of names")
    return {
        "skills": skills,
        "scope": list(dict.fromkeys(c["name"] for c in cases)),
        "cases": {c["name"]: {"suite": c.get("suite"), "allowance": c.get("allowance")}
                  for c in cases},
        "cap_usd": cap,
    }  # fmt: skip


def _cases_report(root: Path, path: Path | None, found=_UNREAD) -> dict:
    """What `cases` prints and `preflight` carries: whether this repo has the suite, its cases,
    for change `path` the ones its diff calls for and the cap, and the last runs. Two sources, in
    order (313): this plugin's own `evals/`, then a host's `[cases]` from the base branch, whose
    `scope` runs only for a change (`_host_scope()`); with neither, `available` false and nothing
    else is read. The plugin's own scope reads the change's diff, `found` when the caller has read
    it (`_change_diff()`)."""
    home = main_root(root)
    evals = root / CASES_DIR
    if not (_own_repo(home) and evals.is_dir()):
        trunk = load_config(home)[0]["git"]["base"]
        host = _host_cases(home, trunk)
        if host is None:
            return {"available": False}
        out = {"available": True, "source": "host"}
        if path is None:
            return out
        checkout = checkout_of(path)
        base = _git(checkout, "merge-base", trunk, "HEAD")
        if base is None:
            return out | {"scope": [], "unread": f"no merge base with {trunk!r}"}
        if "{checkout}" not in host["scope"]:
            # Run from the base tree, a scope naming no `{checkout}` could never see the change
            # (325 R4): unread, never an empty scope.
            return out | {"scope": [], "unread": NO_CHECKOUT.format(key="scope")}
        with _base_tree(home, host["commit"]) as tree:
            if tree is None:
                return out | {"scope": [], "unread": _no_tree(host["commit"])}
            return out | _host_scope(tree, checkout.resolve(), base, host["scope"])
    tags = case_tags(evals)
    out: dict = {"available": True, "cases": tags}
    if path is not None:
        found = _change_diff(root, path) if found is _UNREAD else found
        paths = [p for _, p_, to in (found[1] if found else []) for p in (p_, to) if p]
        out["scope"] = cases_scope(paths, tags)
        out["cap_usd"] = int(CASE_CAP["change"][1])
    runs = _case_runs(home)
    out["last"] = _run_summary(runs[-1]) if runs else None
    full = [r for r in runs if (_read_json(r / "scope.json") or {}).get("scope") == "full"]
    out["last_full"] = _run_summary(full[-1]) if full else None
    out["full_history"] = _full_history(full)
    return out


def cases_nudge(report: dict, current: str | None = None) -> str | None:
    """Status's line when the last full run of the skills' cases was on another Claude Code
    version, whose default model may differ: a nudge, never a problem. None in a host, before any
    full run, or when `claude` can't be asked. `current` is for tests; status asks `claude`."""
    last = (report.get("last_full") or {}) if report.get("available") else {}
    if not last.get("claude"):
        return None
    now = current or _claude_version()
    if now is None or now == last["claude"]:
        return None
    return (f"the skills' cases last ran in full on Claude Code {last['claude']}; now {now}: "
            "sdlc.py run-cases --full")  # fmt: skip


def cmd_cases(root: Path, ident: str | None) -> int:
    """The skills' cases, as JSON: for a change, the ones its diff calls for. Writes nothing."""
    path = _one_change(root, ident) if ident else None
    if ident and path is None:
        return 1
    report = _cases_report(root, path)
    if report["available"] and report.get("source") != "host":
        report["claude"] = _claude_version()
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


def cmd_cases_compare(root: Path, run: str) -> int:
    """A run's scores beside the run before it, as JSON. Writes nothing."""
    home = main_root(root)
    folder = Path(run) if Path(run).is_absolute() else root / run
    result = _read_json(folder / "result.json")
    if result is None:
        print(json.dumps({"run": run, "problems": ["no readable result.json in it"]}, indent=2))
        return 1
    runs = [r for r in _case_runs(home) if r.resolve() != folder.resolve()]
    earlier = [r for r in runs if _read_json(r / "result.json")]
    prev = _read_json(earlier[-1] / "result.json") if earlier else None
    found = compare_runs(prev, result)
    out = {"run": folder.name, "against": earlier[-1].name if earlier else None, **found,
           "claude": result.get("claudeVersion"), "cost_usd": result.get("costUsd")}  # fmt: skip
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0 if found["passed"] else 1


@command(
    "cases",
    "the skills' cases in evals/, and a change's scope of them; writes nothing",
    arg("id", nargs="?", help="a change's id for its scope, or `compare` to compare a run"),
    arg("run", nargs="?", help="with `compare`: the run's folder"),
)
def cli_cases(root: Path, home: Path, args) -> int:
    if args.id == "compare":
        if not args.run:
            raise UsageError("cases compare needs the run's folder")
        return cmd_cases_compare(root, args.run)
    return cmd_cases(root, args.id)


def _reports_dir(home: Path) -> Path:
    """`.sdlc/reports/` in `home`, made when missing with its `*` `.gitignore`, so nothing written
    under it is ever committed: a cases run's folder and `harness`'s snapshot (431)."""
    reports = home / REPORTS
    reports.mkdir(parents=True, exist_ok=True)
    ignore = reports / ".gitignore"
    if not ignore.is_file():
        ignore.write_text("*\n", encoding="utf-8", newline="\n")
    return reports


def _case_run_dir(home: Path) -> Path:
    """A fresh `cases-<date>-<n>` under `.sdlc/reports/`, which ignores itself, as `factory.py`'s
    `cmd_report_dir` makes its own (`test_the_report_folder_matches_the_factorys`)."""
    reports = _reports_dir(home)
    stamp = f"{CASES_RUN}-{date.today().isoformat()}"
    n = 1 + sum(1 for p in reports.glob(f"{stamp}-*") if p.is_dir())
    run = reports / f"{stamp}-{n}"
    run.mkdir()
    return run


def cases_argv(
    target: Path, run: Path, scope: str, tags: list[str], case: str | None = None,
    cap: str | None = None,
) -> list[str]:  # fmt: skip
    """The `claude plugin eval` call for a run: the target first, as the CLI wants it, then, for a
    change's scope, its skills' tags (`--tag` takes a list), or, for a rerun, the one `case`
    (`--case` takes one glob, and a second replaces the first), the grants, the cost ceiling
    (the scope's, or `cap`), and `--keep-temp` always, so a failed run's trace can be kept."""
    runs, ceiling = CASE_CAP[scope]
    argv = ["claude", "plugin", "eval", str(target)]
    if case is not None:
        argv += ["--case", case]
        runs = "1"
    elif scope == "change":
        argv += ["--tag", *tags]
    argv += ["--scaffold", "--no-publish", "--trust-plugin", "--ablation", "none",
             "--runs", runs, "--max-cost-usd", cap or ceiling, "--output-dir", str(run),
             "--allow-tools", *CASE_TOOLS, "--keep-temp"]  # fmt: skip
    return [*argv, "--json", str(run / "result.json")]


def _eval(argv: list[str], root: Path) -> tuple[int | None, str]:
    """Run one `plugin eval` call: its exit and what it printed, or None and why it didn't run."""
    try:
        done = subprocess.run(
            argv, cwd=root, capture_output=True, encoding="utf-8", errors="replace",
            stdin=subprocess.DEVNULL,
        )  # fmt: skip
    except OSError as e:
        return None, f"claude didn't run: {e}"
    return done.returncode, (done.stdout or "") + (done.stderr or "")


def _cost(result: dict | None) -> float:
    cost = (result or {}).get("costUsd")
    return float(cost) if isinstance(cost, int | float) else 0.0


def _run_host_cases(root: Path, path: Path | None, report: dict) -> int:
    """`run-cases` in a host with `[cases]` (313 R11 to R14): its `scope` has just run, fresh, in
    `report`; with cases in it, write `scope.json` into a fresh folder, then run the base branch's
    `run` from a fresh checkout of the base branch (`_base_tree()`, 325), `{base}` the merge base,
    `{checkout}` the change's checkout and `{out}` the folder, and trust only its last non-empty
    line, and only a `Skill evals:` note. A `run` naming no `{checkout}` could never reach the
    change's skills, so it is a skip before any folder is made (325 R4). The exit makes a verdict
    stricter, never a pass: 1 is failed, or `inconclusive` with no case failed; 2 is a reused
    `{out}`, a skip, since this folder is always fresh; anything else, or no note, a skip. The
    host's runner owns its reruns, traces and verdicts; a skip exits 0, a failure 1."""

    def say(out: dict, code: int = 0) -> int:
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return code

    if path is None:
        return say({"skipped": "a host's [cases] runs a change's scope only"})
    if report.get("unread"):
        return say({"skipped": f"the host's scope failed: {report['unread']}"})
    if not report.get("scope"):
        return say({"skipped": "no case covers the skills this diff touches"})
    home = main_root(root)
    trunk = load_config(home)[0]["git"]["base"]
    host = _host_cases(home, trunk)
    checkout = checkout_of(path)
    base = _git(checkout, "merge-base", trunk, "HEAD") if host and trunk else None
    if host is None or base is None:
        return say({"skipped": f"no merge base with {trunk!r}"})
    if "{checkout}" not in host["run"]:
        return say({"skipped": NO_CHECKOUT.format(key="run")})
    run = _case_run_dir(home)
    rel = run.relative_to(home).as_posix()
    record: dict = {"scope": "change", "change": path.name, "cases": report["scope"],
                    "source": "host", "skills": report["skills"],
                    "cap_usd": report["cap_usd"]}  # fmt: skip

    def write() -> None:
        (run / "scope.json").write_text(json.dumps(record, indent=2, ensure_ascii=False),
                                        encoding="utf-8", newline="\n")  # fmt: skip

    write()
    command = _fill(host["run"], base=base, checkout=checkout.resolve().as_posix(),
                    out=run.as_posix())  # fmt: skip
    with _base_tree(home, host["commit"]) as tree:
        if tree is None:
            record["skipped"] = _no_tree(host["commit"])
            write()
            return say({"run": rel, **record})
        try:
            done = subprocess.run(
                _sh(command), cwd=tree, capture_output=True, encoding="utf-8", errors="replace",
                stdin=subprocess.DEVNULL, env=host_env(),
            )  # fmt: skip
            code, lines = done.returncode, [x.strip() for x in (done.stdout or "").splitlines()]
        except OSError as e:
            code, lines = None, [f"didn't run: {e}"]
    last = next((x for x in reversed(lines) if x), "")
    note = cases_note_lists(last)
    if code == 2:
        record["skipped"] = "the host's run refused {out}: it was reused"
    elif note is None:
        record["skipped"] = (f"the host's run printed no Skill evals note (exit {code}): "
                             f"{_their_words(last) if last else 'nothing'}")  # fmt: skip
    elif code not in (0, 1):
        record["skipped"] = f"the host's run exited {code}: {_their_words(last)}"
    elif not note["ran"]:
        record["skipped"] = note["skipped"]
    if record.get("skipped"):
        write()
        return say({"run": rel, **record})
    said = CASES_RE.match(last)
    line = said.group(0).lstrip("> ").strip() if said else last
    lists = {k: note[k] for k in CASES_NOTE_LISTS.values()}
    inconclusive = code == 1 and not lists["failed"]
    # A note naming its own run is taken as it is, but for an inconclusive one: only this run's
    # `scope.json` says so, and a reader takes the last `run:`, so this folder's goes last.
    record |= {
        **lists, "passed": code == 0 and not lists["failed"],
        **({"inconclusive": True} if inconclusive else {}),
        "note": line if note["run"] and not inconclusive else f"{line}; run: {rel}",
    }  # fmt: skip
    write()
    return say({"run": rel, **record}, 1 if code == 1 or lists["failed"] else 0)


def cmd_run_cases(root: Path, ident: str | None, keep: bool = False) -> int:
    """Run the skills' cases through `claude plugin eval`, a change's scope or the full suite, into
    a fresh folder under `.sdlc/reports/`, and print each case's verdict, the scores beside the
    last run's, and findings.md's `note`. In a change's scope a failed case reruns alone, once,
    under what's left of the cap (`case_verdicts()`); a run the sandbox spoiled is `environment`,
    never rerun or counted. A failed run's trace is kept in the run; each run's workspace is
    removed unless `keep`. Never pre-approved: every run is a paid model call. A missing
    `claude`, an unavailable eval or a first run the cost ceiling stopped is `skipped` with why,
    and exits 0; a case fails the run (exit 1) only when its verdict is `failed`."""
    path = _one_change(root, ident) if ident else None
    if ident and path is None:
        return 1
    report = _cases_report(root, path)
    if not report["available"]:
        print(json.dumps({"skipped": "this repo has no skill cases"}, indent=2))
        return 0
    if report.get("source") == "host":
        return _run_host_cases(root, path, report)
    scope = "change" if path is not None else "full"
    cases = report.get("scope", []) if path is not None else sorted(report["cases"])
    if not cases:
        print(json.dumps({"skipped": "no case covers the skills this diff touches"}, indent=2))
        return 0
    home = main_root(root)
    run = _case_run_dir(home)
    rel = run.relative_to(home).as_posix()
    record: dict = {"scope": scope, "change": path.name if path else None, "cases": cases}

    def write(out: dict) -> None:
        (run / "scope.json").write_text(json.dumps(out, indent=2, ensure_ascii=False),
                                        encoding="utf-8", newline="\n")  # fmt: skip

    tags = sorted({t for c in cases for t in report["cases"][c]})
    code, said = _eval(cases_argv(root / CASES_DIR, run, scope, tags), root)
    if code is None:
        record["skipped"] = said
    elif any(w in said for w in UNAVAILABLE):
        record["skipped"] = "plugin eval is unavailable: " + said.strip().splitlines()[-1]
    elif code == 2:
        record["skipped"] = "the run stopped early, at its cost ceiling or a refused credential"
    result = None if record.get("skipped") else _read_json(run / "result.json")
    if result is None and not record.get("skipped"):
        # A case that failed to load, or a run that never started: no run happened, as for an
        # unavailable eval.
        last = (said.strip().splitlines() or ["nothing printed"])[-1]
        record["skipped"] = f"plugin eval wrote no result: {last}"
    if record.get("skipped"):
        write(record)
        print(json.dumps({"run": rel, **record}, indent=2, ensure_ascii=False))
        return 0
    runs = case_runs(result)
    left = _keep_traces(run, home, runs, "", keep)
    spent, reruns = _cost(result), {}
    for case, first in sorted(runs.items()) if scope == "change" else []:
        if not any(r["failed"] and not r["environment"] for r in first):
            continue
        # Whole cents, rounded down, once float noise below a millionth of one is gone: 5 less
        # 0.65 leaves 4.35, never 4.34.
        ceiling = math.floor(round((float(CASE_CAP["change"][1]) - spent) * 100, 6)) / 100
        if ceiling <= 0:
            reruns[case] = CAP_WHY
            continue
        sub = run / f"rerun-{case}"
        sub.mkdir()
        code, said = _eval(cases_argv(root / CASES_DIR, sub, scope, [], case, f"{ceiling:g}"),
                           root)  # fmt: skip
        again = _read_json(sub / "result.json")
        spent += _cost(again)
        if code == 2:
            reruns[case] = CAP_WHY
            continue
        found = case_runs(again).get(case) if again else None
        if not found:
            reruns[case] = "rerun wrote no result"
            continue
        left += _keep_traces(run, home, {case: found}, "rerun", keep)
        reruns[case] = found
    verdicts = case_verdicts(scope, runs, reruns)
    lists = verdict_lists(verdicts)
    record |= {"verdicts": verdicts, **lists, "passed": not lists["failed"],
               "note": cases_note(verdicts, rel), "left": sorted(set(left))}  # fmt: skip
    write(record)
    earlier = [r for r in _case_runs(home)[:-1] if _read_json(r / "result.json")]
    found = compare_runs(_read_json(earlier[-1] / "result.json") if earlier else None, result)
    out = {"run": rel, **found, **record, "claude": result.get("claudeVersion"),
           "cost_usd": round(spent, 6)}  # fmt: skip
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 1 if lists["failed"] else 0


@command(
    "run-cases",
    "run the skills' cases through plugin eval; paid, never pre-approved",
    exclusive(
        arg("id", nargs="?", help="a change's id: the cases its diff calls for"),
        arg("--full", action="store_true", help="every case"),
        required=True,
    ),
    arg(
        "--keep",
        action="store_true",
        help="keep each run's workspace, to debug a case (a failed run's trace is always kept)",
    ),
)
def cli_run_cases(root: Path, home: Path, args) -> int:
    return cmd_run_cases(root, None if args.full else args.id, args.keep)


def _ledger_refusal(path: Path, ledger: dict, confirmed: list[str]) -> bool:
    """Whether ship refuses change `path` over its run's ledger (`open_ledger()`'s `ledger`),
    saying why: a `confirmed` id that is neither an open default nor one the landing's tick
    confirmed already, then any open default or blocking line `confirmed` doesn't name, or an
    open box that won't read. A look line never refuses."""
    name = run_records.LEDGER_FILE
    open_ids = [d["id"] for d in ledger["assumed"]]
    bad = [
        d for d in dict.fromkeys(confirmed)
        if d not in open_ids and d not in run_records.confirmed_defaults(path)
    ]  # fmt: skip
    if bad:
        print(
            f"⚠  {path.name}: --confirmed {', '.join(bad)}: not an open default in its {name}, "
            "nor one already confirmed: name only the defaults the yes confirmed as shown. "
            "Not stamping.",
            file=sys.stderr,
        )
        return True
    left = [d for d in ledger["assumed"] if d["id"] not in confirmed] + ledger["blocking"]
    garbled = run_records.GARBLED_LEDGER in ledger["problems"]
    if not left and not garbled:
        return False
    print(
        f"⚠  {path.name}/{name} has {len(left) + garbled} line(s) still open:\n"
        + "".join(f"     {name}:{d['line']}  {d['id']} ({d['by']}): {d['text']}\n"
                  for d in sorted(left, key=lambda d: d["line"]))
        + (f"     {run_records.GARBLED_LEDGER}\n" if garbled else "")
        + "   Answer each: a default the yes confirmed as shown goes in --confirmed; one the "
        "person changed, and a blocking line they answered, is ticked with their answer, "
        "`- [x] … → decided: <their words>`. Then re-run. Not stamping.",
        file=sys.stderr,
    )  # fmt: skip
    return True


def _tick_confirmed(path: Path, ledger: dict, confirmed: list[str]) -> None:
    """Tick each open default `confirmed` names in change `path`'s ledger, in place, as the
    factory's landing ticks one (`- [x]` + the line + `DECIDED` + `CONFIRMED`), leaving every
    other byte as it was. Runs after ship's last refusal."""
    at = {d["line"] - 1 for d in ledger["assumed"] if d["id"] in confirmed}
    if not at:
        return
    ledger_path = path / run_records.LEDGER_FILE
    lines = ledger_path.read_bytes().decode("utf-8").splitlines(keepends=True)
    for i in at:
        line = lines[i]
        end = line[len(line.rstrip("\r\n")) :]
        tick = run_records.DECIDED + run_records.CONFIRMED
        lines[i] = "- [x]" + line.rstrip()[5:] + tick + end
    ledger_path.write_text("".join(lines), encoding="utf-8", newline="\n")


def cmd_ship(
    root: Path,
    ident: str,
    leave: list[str] | tuple[str, ...] = (),
    fixed: list[str] | tuple[str, ...] = (),
    through: str | None = None,
    add: list[str] | tuple[str, ...] = (),
    confirmed: list[str] | tuple[str, ...] = (),
) -> int:
    """Stamp a change shipped and stage what it owns, for /sdlc:ship to commit: every tracked path
    its checkout has uncommitted, every path under its folder and each `STATE_FILES` path, untracked
    ones included, and each untracked path `add` names, but never one `leave` names. Any other
    untracked path (`_own_untracked()`'s unclaimed) refuses until `add` or `leave` names it (246).
    The register is never edited here: close retires the seeds and bugs the change names and files
    what its `entries.md` holds (`register_plan()`), so ship refuses an uncommitted edit to it and
    says what close will do. Runs after ship's WAIT; every refusal comes before the first write,
    and a rerun is harmless. Never commits. After a yes to `Fix …, then commit`, `fixed` names the
    findings the yes approved fixing and `through` the highest id the question was asked over: it
    refuses unless each of them reads `fixed` and the rerun review raised nothing new, so a
    surprise asks again. A factory run's ledger lands with no line open: `confirmed` names the
    defaults the yes confirmed as shown, which it ticks as the landing does (`_tick_confirmed()`),
    and it refuses while any other default or blocking line is open (254)."""
    path = _one_change(root, ident)
    if path is None:
        return 1

    intent = path / "intent.md"
    if not intent.is_file():
        print(f"⚠  {path.name} has no intent.md — nothing to stamp", file=sys.stderr)
        return 1
    # A dropped change lands nothing (523): stamped shipped, its close would merge its code.
    if _stage(path) == "dropped":
        print(
            f"⚠  {path.name} is dropped: /sdlc:close {path.name.split('-')[0]} records it. "
            "Not stamping.",
            file=sys.stderr,
        )
        return 1
    # What the change lacks that its skills write, whoever wrote it (428): before every other
    # refusal, so it is the first thing a model that wrote the change by hand hears.
    if gaps := artifact_gaps(path, main_root(root), "ship"):
        print(gap_lines(path, gaps) + " Not stamping.", file=sys.stderr)
        return 1

    # Every finding the review raised gets an answer before the change lands: fixed, recorded as
    # a seed, or dismissed with a reason. A change with no findings.md predates the file.
    found = findings_entries(path)
    unanswered = found["open"] + found["fix"]
    if unanswered:
        print(
            f"⚠  {path.name}/{FINDINGS} has {len(unanswered)} finding(s) still open or proposed "
            f"for fixing: {', '.join(unanswered)}. Fix each, or give it the disposition the person "
            "approved, and re-run. Not stamping.",
            file=sys.stderr,
        )
        return 1
    by_id = {e["id"]: e for e in found["entries"]}
    unfixed = [f for f in fixed if (by_id.get(f) or {}).get("disposition") != "fixed"]
    if unfixed:
        print(
            f"⚠  {path.name}/{FINDINGS}: {', '.join(unfixed)} approved for fixing but not `fixed` "
            "after the rerun. Ask the person again. Not stamping.",
            file=sys.stderr,
        )
        return 1
    last = _finding_number(through) if through else None
    if through and last is None:
        print(f"⚠  --through {through}: not a finding id like F5. Not stamping.", file=sys.stderr)
        return 1
    new = [e["id"] for e in found["entries"] if last is not None and int(e["id"][1:]) > last]
    if new:
        print(
            f"⚠  {path.name}/{FINDINGS}: the rerun raised {', '.join(new)}, after the question "
            f"asked over {through}. Show it and ask again. Not stamping.",
            file=sys.stderr,
        )
        return 1
    # A deep diff never lands with its fresh review silently missing: the note says it ran, or
    # why it didn't. The diff is read once, for this and the passes and cases below (671 R5).
    diff = _change_diff(root, path)
    risk = _risk_report(root, path, diff)
    if risk and risk["deep"] and found["fresh"] is None:
        print(
            f"⚠  {path.name} touches a sensitive path, and its {FINDINGS} doesn't say whether the "
            "fresh review ran: add `Fresh review: ran`, or `Fresh review: skipped, <why>`, to its "
            "note and re-run. Not stamping.",
            file=sys.stderr,
        )
        return 1
    # Nor does any of ship's passes that applies: run again, since the diff may have moved since
    # preflight. The docs pass applies to nearly every diff, so its line is asked only of a
    # findings.md ship wrote, never of a change with none, which predates the file.
    passes = _passes_report(root, path, risk, diff)
    unsaid = [PASS_SAID[line] for name, line in PASS_OF if passes[name]["applies"]
              and found["passes"][line] is None
              and (line != "docs" or found["exists"])]  # fmt: skip
    if unsaid:
        lines = _and([f"`{s}: ran`, or `{s}: skipped, <why>`" for s in unsaid])
        print(
            f"⚠  {path.name}'s {FINDINGS} doesn't say whether {_and(unsaid)} ran, and "
            f"{'they apply' if len(unsaid) > 1 else 'it applies'}: add {lines}, to its note and "
            "re-run. Not stamping.",
            file=sys.stderr,
        )
        return 1
    # Nor does a diff reaching a skill with cases land with them silently unrun, in this plugin's
    # repo or in a host with `[cases]`, whose scope that failed to read counts as one (313 R10).
    # The note is read first: a host's `scope` runs only when it could refuse (313 F7).
    cases = _cases_report(root, path, diff) if found["cases"] is None else {}
    if cases.get("scope") or cases.get("unread"):
        what = (f"its [cases] scope didn't read ({cases['unread']})" if cases.get("unread")
                else "touches a skill with cases")  # fmt: skip
        print(
            f"⚠  {path.name} {what}, and its {FINDINGS} doesn't say whether "
            "they ran: add `Skill evals: ran, <score>`, or `Skill evals: skipped, <why>`, to its "
            "note and re-run. Not stamping.",
            file=sys.stderr,
        )
        return 1

    # An undone item that lands as-is is never read again. Shipping with a known gap is fine; with
    # an unanswered one it isn't. Refuse before stamping.
    undone = open_items(path)
    if undone:
        print(
            f"⚠  {path.name}/notes.md has {len(undone)} undone item(s):\n"
            + "".join(f"     notes.md:{i['line']}  {i['text']}\n" for i in undone)
            + "   Give each a disposition: tick it with `→ seed: <id>` after adding that seed "
            "to the inbox, `→ bug: <id>` after filing a `pre-existing:` one as a bug there, or "
            "`→ dropped: <reason>`. Then re-run. Not stamping.",
            file=sys.stderr,
        )
        return 1

    # Nor does a call an agent assumed, unseen: each open default is confirmed by the yes that
    # showed it, or ticked with the person's answer (254).
    ledger = run_records.open_ledger(path)
    if _ledger_refusal(path, ledger, list(confirmed)):
        return 1

    # The release that carries this change proposes its bump from this line. Asked for
    # here, with the diff in front of someone, not reconstructed from commit subjects at release.
    try:
        post = frontmatter.load(intent)
        impact, named = str(post.get("impact") or ""), intent_ideas(intent.read_text("utf-8"))
    except Exception:  # malformed YAML: `vet` reports it; ship refuses below like any other gap
        impact, named = "", []
    if _stage(path) == "shipped":
        impact = run_records.impact_now(impact)  # stamped before `breaking`: a rerun, not a call
    elif impact in run_records.IMPACT_WAS:
        print(
            f"⚠  {path.name}/intent.md: `impact: {impact}` is now "
            f"`impact: {run_records.impact_now(impact)}`: write that, and re-run. A major version "
            "is the person's to name at release (/sdlc:release X.0.0), never a change's. Not "
            "stamping.",
            file=sys.stderr,
        )
        return 1
    if impact not in IMPACTS:
        print(
            f"⚠  {path.name}/intent.md: impact must be one of {'|'.join(IMPACTS)}, got "
            f"{impact!r}. Say what this change does to someone holding the previous release "
            "(the process doc, Releases) and re-run. Not stamping.",
            file=sys.stderr,
        )
        return 1

    # Each seed the change took, a theme's several or the one: every one found before anything
    # is written, so an ambiguous name refuses with nothing deleted.
    ideas = register_path(path.parent)
    entries = register_of(root).read(checkout_of(path)) or ""
    seeds: dict[str, list[int]] = {idea: _seed_lines(entries, idea) for idea in named}
    for idea, lines in seeds.items():
        if len(lines) > 1:
            print(
                f"⚠  {work_rel(root)}/{ideas.name} has {len(lines)} entries named "
                f"{entry_ref(idea)[1]!r} (lines "
                f"{', '.join(str(n + 1) for n in lines)}): delete the one this change built by "
                "hand, or retitle one, and re-run. Not stamping.",
                file=sys.stderr,
            )
            return 1
    top = _git(path, "rev-parse", "--show-toplevel")
    tree = Path(top or checkout_of(path))
    staged = (_git(tree, "diff", "--cached", "--name-only", "-z") or "").split("\0")
    # One status read for every check before the stamp; `_stage_change()` reads its own after it.
    status = _status_entries(tree)
    dirty = _dirty_paths(tree, status)
    unmatched = [p for p in leave if p not in dirty]
    if unmatched:
        print(
            f"⚠  --leave {', '.join(unmatched)}: not a path the checkout has uncommitted, so "
            "whatever it meant would be staged. Name it as `git status --porcelain` does, from "
            "the checkout's root, and re-run. Not stamping.",
            file=sys.stderr,
        )
        return 1
    # The register rides no change's branch: an edit to it here is an entry filed the old way.
    edited = ideas.resolve().relative_to(tree.resolve()).as_posix() if ideas.parent.is_dir() else ""
    if edited in dirty:
        print(
            f"⚠  {edited} has uncommitted edits: a change's branch never edits the register. Move "
            f"each new entry, and a `Retire <id>: <reason>` line for each nit it retires, to "
            f"{_shown(path, root)}/{ENTRIES}, which close files, or file it now with /sdlc:idea; "
            f"then `git restore {edited}` and re-run. Not stamping.",
            file=sys.stderr,
        )
        return 1
    held = [p for p in leave if p in staged]
    if held:
        print(
            f"⚠  {', '.join(held)}: left out with --leave but already staged, so it would be "
            "committed anyway: unstage it first (`git restore --staged <path>`). Not stamping.",
            file=sys.stderr,
        )
        return 1
    # An untracked file outside the change's own is committed only when named: a stray a tool
    # wrote never rides along unseen (246).
    unclaimed = _own_untracked(tree, path, status)[1]
    wrong = [p for p in add if p not in unclaimed or p in leave]
    if wrong:
        print(
            "".join(
                f"⚠  --add {p}: not an untracked file outside the change's folder, or named by "
                "--leave too\n"
                for p in wrong
            )  # fmt: skip
            + "   --add names only an untracked file `git status --porcelain` lists, from the "
            "checkout's root, that the change's folder doesn't hold. Not stamping.",
            file=sys.stderr,
        )
        return 1
    unnamed = [p for p in unclaimed if p not in add and p not in leave]
    if unnamed:
        print(
            f"⚠  untracked outside the change's folder: {', '.join(unnamed)}. Name each with "
            "--add PATH to commit it with the change, or --leave PATH to keep it out, and "
            "re-run. Not stamping.",
            file=sys.stderr,
        )
        return 1
    # Nor is the folder staged with a part git would skip: a record lost to a host's ignore rule
    # can't be had back once the worktree is gone (335). Outside git there is no commit to lose
    # a file from, so nothing to ask.
    unread: list[str] = []
    hits = folder_ignores(tree, path, unread) if top else []
    if hits is None:
        print(
            f"⚠  git couldn't say which of {path.name}'s files it ignores, so some may never "
            f"reach the commit: {'; '.join(unread) or 'no reason given'}. Not stamping.",
            file=sys.stderr,
        )
        return 1
    if hits:
        print(f"⚠  {ignores_message(hits, every=True)}. Not stamping.", file=sys.stderr)
        return 1

    stamp = date.today().isoformat()
    stamped, unplaced = stamp_shipped(intent.read_text(encoding="utf-8"), stamp)
    if unplaced:
        print(
            f"⚠  {path.name}/intent.md: couldn't find {', '.join(unplaced)} — not stamping. "
            "Fix the frontmatter and re-run.",
            file=sys.stderr,
        )
        return 1
    _tick_confirmed(path, ledger, list(confirmed))
    intent.write_text(stamped, encoding="utf-8", newline="\n")
    # The ship is done: its marker goes, so the card reads the stamp alone (245 R5).
    if marker := _ship_marker_path(root, path.name):
        with suppress(OSError):
            marker.unlink(missing_ok=True)
    print(
        f"■ shipped {path.name}  (stage: shipped, {stamp}): commit {_shown(path, root)}/ with "
        "the change"
    )
    # What close will do to the register, in the `Close` commit: nothing here edits it.
    reg = f"{work_rel(root)}/{ideas.name}"
    for idea, lines in seeds.items():
        if lines:
            print(f"  close retires seed {entry_ref(idea)[1]!r} from {reg}")
        else:
            print(f"  no seed to retire: {reg} has no entry named {entry_ref(idea)[1]!r}")
    for fixed in frontmatter_list(stamped, "fixes") or []:
        if ENTRY_ID_RE.match(fixed) and _seed_lines(entries, fixed):
            print(f"  close retires bug {fixed} from {reg}")
        else:
            print(f"  no bug to retire: {reg} has no entry {fixed}")
    if (path / ENTRIES).is_file():
        held = held_entries((path / ENTRIES).read_text(encoding="utf-8"))
        print(
            f"  close files {len(held['ids'])} entr{'y' if len(held['ids']) == 1 else 'ies'} and "
            f"retires {len(held['retire'])} nit(s) from {_shown(path, root)}/{ENTRIES}"
        )
    paths, err = _stage_change(tree, path, leave, add)
    if err:
        print(f"⚠  git add failed: {err}. Fix it and re-run ship.", file=sys.stderr)
        return 1
    for p in paths:
        print(f"  staged {p}")
    if not paths:
        print("  staged nothing: the checkout has nothing uncommitted")
    return 0


@command(
    "ship",
    "stamp the change shipped, in place",
    arg("id", help="the 3-digit id, e.g. 001"),
    arg(
        "--leave", action="append", default=[], metavar="PATH",
        help="a path not to stage, to commit apart; repeatable",
    ),
    arg(
        "--add", action="append", default=[], metavar="PATH",
        help="an untracked file outside the change's folder to stage with it; repeatable",
    ),
    arg(
        "--fixed",
        metavar="IDS",
        help="the findings a yes approved fixing, `F2,F4`: each must read fixed",
    ),
    arg("--through", metavar="ID", help="the highest finding id the question was asked over"),
    arg(
        "--confirmed",
        metavar="IDS",
        help="a factory run's open defaults the yes confirmed as shown, `D2,D3`: ticked",
    ),
)  # fmt: skip
def cli_ship(root: Path, home: Path, args) -> int:
    fixed = [f.strip() for f in (args.fixed or "").split(",") if f.strip()]
    confirmed = [d.strip() for d in (args.confirmed or "").split(",") if d.strip()]
    return cmd_ship(root, args.id, args.leave, fixed, args.through, args.add, confirmed)


def _seed_title(text: str) -> str:
    """A seed's title from its heading, or from an `idea:` line holding the title or the heading,
    with or without its `## `: without the `[date] [tag]` prefix, or the ` → work/<folder>` pointer
    an older intent put in the heading. An arrow in the title itself stays."""
    text = text.strip()
    m = OLD_HEADING_RE.match(text) or OLD_HEADING_RE.match(f"## {text}")
    title = m.group(1) if m else text
    return title.split(" → work/")[0].strip()


def _seed_lines(entries: str, idea: str) -> list[int]:
    """The line numbers (from 0) of the headings the `idea:` names in the register's text, by id or
    title; [] with no `idea:`."""
    if not idea.strip():
        return []
    return [
        n
        for n, line in enumerate(entries.splitlines())
        if (heading := _heading_entry(line)) and ref_matches(idea, heading)
    ]


def _entry_spans(lines: list[str]) -> list[tuple[str, int, int]]:
    """Each entry in a register's or an edit file's lines, in order: its id, and its lines from its
    heading through the line before the next `## ` outside a fence, or the end."""
    spans: list[tuple[str, int, int]] = []
    current: tuple[str, int] | None = None
    fenced = False
    for n, line in enumerate(lines):
        if FENCE_RE.match(line):
            fenced = not fenced
        if fenced or not line.startswith("## "):
            continue
        if current:
            spans.append((*current, n))
        heading = _heading_entry(line.rstrip("\n"))
        current = (heading["id"], n) if heading else None
    if current:
        spans.append((*current, len(lines)))
    return spans


# What a change files and retires in the register, held in its own folder until close lands it
# in the `Close` commit (`register_plan()`): `Retire <id>: <reason>` lines, then entries as the
# register holds them. `factory.py` writes it with copies of these, pinned by tests.
ENTRIES = "entries.md"
RETIRE_LINE_RE = re.compile(r"^Retire (\d{4}-\d{2}-\d{2}-\d+):\s*(.*)$")


def held_entries(text: str, verb: Callable[[int, str], None] | None = None) -> dict:
    """A change's `entries.md` as close reads it: each `Retire` line before the first entry, as
    (id, reason); each entry's id in order, and its lines (`chunks`) as close appends them; and
    `problems`, what makes the file unreadable (a stray line before the first entry, a `## ` line
    that isn't an entry's heading, an id held twice), each naming its line. `verb` takes each
    line before the first entry that is no `Retire`, to read or refuse (`edit_file()`); without
    one, as for a change's file, such a line is a problem."""
    lines = text.splitlines(keepends=True)
    out: dict = {"retire": [], "ids": [], "chunks": {}, "problems": []}
    fenced, seen = False, False
    for n, raw in enumerate(lines, 1):
        line = raw.rstrip("\n")
        if FENCE_RE.match(line):
            fenced = not fenced
        if fenced and seen:
            continue
        if line.startswith("## "):
            heading = _heading_entry(line)
            if heading is None:
                out["problems"].append(
                    f"line {n}: a `## ` line that isn't an entry's heading: write "
                    "`## [<id>] [<kind>] <title>`, or fence it"
                )
            elif heading["id"] in out["ids"]:
                out["problems"].append(
                    f"line {n}: {heading['id']} is held twice: keep one, or take a new id from "
                    "`next-entry`"
                )
            else:
                out["ids"].append(heading["id"])
            seen = True
        elif not seen and line.strip() and not line.startswith(("# ", ">")):
            if m := RETIRE_LINE_RE.match(line.strip()):
                out["retire"].append((m.group(1), m.group(2).strip()))
            elif verb:
                verb(n, line.strip())
            else:
                out["problems"].append(
                    f"line {n}: neither a `Retire <id>: <reason>` line nor an entry"
                )
    for i, start, end in _entry_spans(lines):
        out["chunks"][i] = "".join(lines[start:end]).rstrip("\n") + "\n"
    return out


# An edit file's own lines, beside `Retire`: the entry below that replaces the one of its id, and
# one line of an entry set, or removed when nothing follows the colon.
UPDATE_LINE_RE = re.compile(r"^Update (\d{4}-\d{2}-\d{2}-\d+)$")
SET_LINE_RE = re.compile(r"^Set (\d{4}-\d{2}-\d{2}-\d+) ([A-Z][A-Za-z ]*):\s*(.*)$")
SETTABLE = ("Priority", "Theme", "Issue")


def register_edits(
    retire: Iterable[str] = (),
    update: Iterable[str] = (),
    sets: Iterable[tuple[str, str, str]] = (),
    file: Iterable[str] = (),
    chunks: dict[str, str] | None = None,
) -> dict:
    """What a backend's `plan()` takes: the ids to retire, update and file, each `(id, key, value)`
    to set, and by id the text of each entry updated or filed. None at all is no edit."""
    return {"retire": list(retire), "update": list(update), "set": list(sets),
            "file": list(file), "chunks": chunks or {}}  # fmt: skip


def edit_file(text: str) -> dict:
    """An edit file, as `inbox-commit --from` and `retro-commit --from` read it: `edits`
    (`register_edits()`), each retirement's `reasons`, and `problems`, each naming its line or its
    entry. It is a change's `entries.md` (`held_entries()`) with two more lines before the first
    entry: `Update <id>`, whose entry below replaces the one there, and `Set <id> <key>: <value>`,
    a SETTABLE line. Refused here is what no register could take: a line that is none of these, one
    id under two operations, and text that wouldn't read back whole (`_lost_lines()`)."""
    update: dict[str, int] = {}
    sets: list[tuple[str, str, str]] = []
    problems: list[str] = []

    def verb(n: int, line: str) -> None:
        if m := UPDATE_LINE_RE.match(line):
            if m.group(1) in update:
                problems.append(f"line {n}: `{line}` is there twice: keep one")
            update[m.group(1)] = n
        elif m := SET_LINE_RE.match(line):
            ident, key, value = m.group(1), m.group(2), m.group(3).strip()
            if key not in SETTABLE:
                problems.append(
                    f"line {n}: Set takes {', '.join(SETTABLE)}, got {key}: — change any other "
                    "with `Update <id>`"
                )
            elif key == "Issue" and not value:
                problems.append(
                    f"line {n}: Issue: needs a value, since an entry keeps its issues: give each, "
                    "as `#12, #15`"
                )
            elif any((i, k) == (ident, key) for i, k, _ in sets):
                problems.append(f"line {n}: {ident}'s {key}: is set twice: keep one")
            else:
                sets.append((ident, key, value))
        else:
            problems.append(
                f"line {n}: not an edit: before the first entry, a line is `Retire <id>: "
                f"<reason>`, `Set <id> <{'|'.join(SETTABLE)}>: <value>` or `Update <id>`, and an "
                "entry starts `## [<id>] [<kind>] <title>`, outside a fence"
            )

    held = held_entries(text, verb)
    problems = held["problems"] + problems + _lost_lines(text)
    problems += [f"line {n}: `Update {i}` has no entry below: add the whole entry as it becomes"
                 for i, n in update.items() if i not in held["chunks"]]  # fmt: skip
    edits = register_edits(
        [i for i, _ in held["retire"]],
        [i for i in update if i in held["chunks"]],
        sets,
        [i for i in held["ids"] if i not in update and i in held["chunks"]],
        held["chunks"],
    )
    named = Counter([*edits["retire"], *update, *edits["file"], *{i for i, _, _ in sets}])
    problems += [f"{i} is named by two operations: keep one, and to change more than one line use "
                 "`Update <id>` alone" for i, n in named.items() if n > 1]  # fmt: skip
    if not named and not problems:
        problems.append("it names nothing to file, change or retire: add an entry, or a `Retire`, "
                        "`Set` or `Update` line")  # fmt: skip
    return {"edits": edits, "reasons": {i: r for i, r in held["retire"] if r}, "problems": problems}


def _lost_lines(text: str) -> list[str]:
    """What in an edit file's entries `parse_entries()` would drop or misread once they are in the
    register: a line starting with `#`, which ends an entry, a key line given twice, whose second
    is never read, an edit's own line, which below an entry's heading would be filed as its prose
    and edit nothing, and a fence left open, which takes in every entry after it."""
    found: list[str] = []
    ident, keys, fenced, opened = "", set(), False, 0
    for n, line in enumerate(text.splitlines(), 1):
        if FENCE_RE.match(line):
            fenced, opened = not fenced, n
        elif fenced:
            continue
        elif line.startswith("## "):  # one that isn't an entry's is `held_entries()`' to refuse
            ident, keys = (_heading_entry(line) or {}).get("id", ""), set()
        elif ident and line.startswith("#"):
            found.append(f"line {n}: {ident}: a line starting with `#` ends the entry: fence it")
        elif ident and any(
            verb.match(line.strip()) for verb in (RETIRE_LINE_RE, SET_LINE_RE, UPDATE_LINE_RE)
        ):
            found.append(f"line {n}: {ident}: `{line.strip()}` is this entry's text here, not an "
                         "edit: move it above the first entry, or fence it")  # fmt: skip
        elif ident and (m := BODY_RE.match(line.strip())):
            if m.group(1) in keys:
                found.append(f"line {n}: {ident}: a second `{m.group(1)}:` line is never read: "
                             "keep one")  # fmt: skip
            keys.add(m.group(1))
    if ident and fenced:
        found.append(f"line {opened}: {ident}: the fence opened here is never closed: close it")
    return found


def _stage_change(
    tree: Path,
    path: Path,
    leave: list[str] | tuple[str, ...],
    add: list[str] | tuple[str, ...] = (),
) -> tuple[list[str], str | None]:
    """Stage what change `path` owns in its checkout `tree`, but `leave`: every tracked path with
    uncommitted edits, its own untracked files (`_own_untracked()`) and the untracked paths `add`
    names; never by `-A`: the paths are named after `--`. Nothing outside git. A path already
    staged as it is in the tree is listed but not added: git refuses a staged deletion's path.
    Status is read here, once, after whatever the caller wrote."""
    status = _status_entries(tree)
    own = set(_own_untracked(tree, path, status)[0]) | set(add)
    entries = [
        (xy, p) for xy, p in status
        if p not in leave and (xy != "??" or p in own)
    ]  # fmt: skip
    staging = [p for xy, p in entries if xy[1] != " "]
    paths = [p for _, p in entries]
    return paths, (_git_err(tree, "add", "--", *staging) if staging else None)


def _own_untracked(tree: Path, path: Path, entries=_UNREAD) -> tuple[list[str], list[str]]:
    """The untracked paths in checkout `tree`, as `git status --porcelain -z` names them and in its
    order (`entries`, `_status_entries()`'s, read here when not given), split in two: the change's
    own, under its folder `path` or a `STATE_FILES` path its `new` wrote, and the rest,
    unclaimed, which nothing in the change says it wrote (246)."""
    folder = path.resolve().relative_to(tree.resolve()).as_posix() + "/"
    state = {f"{HOST_DIR}/{name}" for name in STATE_FILES}
    own, unclaimed = [], []
    for xy, p in _status_entries(tree) if entries is _UNREAD else entries:
        if xy == "??":
            (own if p.startswith(folder) or p in state else unclaimed).append(p)
    return own, unclaimed


# A dropped change says why under this heading of its intent, and its frontmatter's `dropped_at:`
# says how far it got: one of these. `shipped` only of one whose pull request never merged (527).
DROPPED = "Dropped"
REACHED = (*(s for s in STAGES if s != "dropped"), "unknown")
# What `new` writes beside a change's folder, committed with it whether it ships or is dropped.
STATE_FILES = (LAST_ID,)


def dropped_reason(text: str) -> str:
    """The `## Dropped` section of an intent's text; "" when it has none, or only prompts."""
    reason = _section(_body_of(text), DROPPED)
    return "" if PROMPT_RE.search(reason) else reason


def _dirty_paths(tree: Path, entries=_UNREAD) -> list[str]:
    """Every path `git status` lists in `tree`, untracked files one by one: `entries`,
    `_status_entries()`'s, when the caller has read them."""
    return [p for _, p in (_status_entries(tree) if entries is _UNREAD else entries)]


def _status_entries(tree: Path) -> list[tuple[str, str]]:
    """Each path `git status` lists in `tree` with its two status letters (`XY`: the index's, then
    the tree's), untracked files one by one. Read raw: `_git` strips the leading space a status
    line starts with. Read-only: with no optional lock, git never rewrites the index it read."""
    made = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "-C",
            str(tree),
            "status",
            "--porcelain",
            "-z",
            "--untracked-files=all",
        ],
        capture_output=True,
        encoding="utf-8",
        env=git_env(),
    )
    entries = made.stdout.split("\0") if made.returncode == 0 else []
    paths, i = [], 0
    while i < len(entries):
        entry = entries[i]
        if len(entry) > 3:
            paths.append((entry[:2], entry[3:]))
            if entry[0] in "RC":
                i += 1  # a rename's source follows it
        i += 1
    return paths


def _reached_before(tree: Path, rel: str) -> str:
    """The stage an intent set to `dropped` by hand had got to: the newest commit of it on this
    branch that says something else, or `unknown`."""
    for sha in (_git(tree, "log", "--format=%h", "--", rel) or "").split():
        stage = (frontmatter_list(_git(tree, "show", f"{sha}:{rel}") or "", "stage") or [""])[0]
        if stage in REACHED:
            return stage
    return "unknown"


def _undroppable(home: Path, name: str) -> str | None:
    """Why the shipped change `name` can't be dropped, or None: one that lands here has landed or
    is about to, while one waiting on a pull request (527) can still be given up. GitHub is asked
    now, since a pull request merges without a word here: merged or unreadable is a refusal, never
    a guess."""
    entry = proposals(home).get(name)
    if entry is None:
        return f"{name} is shipped: close it with /sdlc:close"
    if entry.get("direct"):
        # Its `Close` may be on the remote's base branch already (682): close reads which.
        return f"{name} is landing directly on its base branch: finish it with /sdlc:close"
    ref = entry.get("number") or (name if entry.get("pushed") else None)
    found = tracker(home, load_config(home)[0]) if ref else None
    if ref is None:
        return None
    answer = found.proposal(ref) if hasattr(found, "proposal") else {"why": "no GitHub tracker"}
    state = answer.get("state", "unknown")
    # A checkout's entry (535) has the link alone, and says as well that one was opened.
    opened = entry.get("number") or entry.get("url")
    if not opened and (state == "unknown" or answer["head"] != entry["pushed"]):
        return None  # pushed, and no pull request opened yet
    if state == "merged":
        return f"{name} landed: its pull request #{answer['number']} merged. Close it: /sdlc:close"
    if state == "unknown":
        return (
            f"{name}'s pull request #{ref} couldn't be read, and one that merged can't be "
            f"dropped: {answer['why']}. Drop it again once it can be"
        )
    return None


def cmd_drop(root: Path, ident: str | None, check_only: bool = False) -> int:
    """Record a change as dropped on its own branch: stamp `stage: dropped` and `dropped_at:` in
    place, and commit its folder with the state `new` wrote beside it. Close then lands the record
    on main, or, with `[git] land = "pr"` there, leaves it on the change's issue alone, which the
    report's `question` then says (`closing.drop_clause()`). The reason is the human's prose,
    written by /sdlc:drop before this runs: refused without it, and refused while anything else in
    the worktree is uncommitted, which is the human's to commit or discard. A shipped change is
    refused too, unless it waits on a pull request that never merged (`_undroppable()`), and so
    is one whose `entries.md` holds an entry, which a drop would never file. Before the
    stamp, the change's design notes go back to each seed it names that the register still holds
    (`notes_to_return()`, 545), whose ids are the report's `notes`, under `check_only` too."""
    if ident is None:
        here = _git(root, "branch", "--show-current") or ""
        ident = here if DIR_RE.match(here) else None
    report: dict = {"change": ident, "reached": None, "paths": [], "refusals": [], "done": []}

    def emit(code: int) -> int:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return code

    if not ident:
        report["refusals"].append(
            "no change named, and this checkout isn't on an NNN-slug branch: give its number"
        )
        return emit(1)
    path = _one_change(root, ident)
    if path is None:
        report["refusals"].append(f"{ident!r} names no single change folder")
        return emit(1)
    tree = Path(_git(path, "rev-parse", "--show-toplevel") or path)
    name, rel = path.name, f"{work_rel(root)}/{path.name}"
    report.update(change=name, worktree=str(tree))
    text = (path / "intent.md").read_text(encoding="utf-8")
    stage = (frontmatter_list(text, "stage") or [""])[0]
    reached = (frontmatter_list(text, "dropped_at") or [""])[0]
    if stage != "dropped":
        reached = stage if stage in REACHED else "unknown"
    elif reached not in REACHED:
        reached = _reached_before(tree, f"{rel}/intent.md")
    report["reached"] = reached

    if stage == "shipped" and (why := _undroppable(main_root(root), name)):
        report["refusals"].append(why)
    elif stage == "shipped" and (url := proposals(main_root(root))[name].get("url")):
        report["pull_request"] = url
    if _git(tree, "branch", "--show-current") != name:
        report["refusals"].append(f"{tree} isn't on {name}'s branch: drop it from its worktree")
    if not dropped_reason(text):
        report["refusals"].append(
            f"{rel}/intent.md has no `## {DROPPED}` section saying why, or it's still a prompt"
        )
    # A `Drop` commit keeps the base's tree, so an entry held here would never be filed.
    if (path / ENTRIES).is_file():
        held = held_entries((path / ENTRIES).read_text(encoding="utf-8", errors="replace"))
        if held["ids"]:
            report["refusals"].append(
                f"{rel}/{ENTRIES} holds {', '.join(held['ids'])}, which a drop would never file: "
                "file each with /sdlc:idea, delete it from the file, and re-run"
            )
    owned = {f".sdlc/{f}" for f in STATE_FILES}
    dirty = _dirty_paths(tree)
    stray = [p for p in dirty if not p.startswith(f"{rel}/") and p not in owned]
    if stray:
        report["refusals"].append(
            "uncommitted paths outside the change's folder, to commit or discard first: "
            + ", ".join(stray)
        )
    report["paths"] = [p for p in dirty if p not in stray]
    home = main_root(root)
    cfg = load_config(home)[0]
    if why := _base_land_refusal(home, cfg):
        report["refusals"].append(why)
    elif closing._drops_apart(home, cfg, name):
        url = report.get("pull_request")
        report["land"] = "pr"
        report["question"] = (
            f"Drop {name} at {reached}: record this reason in its intent, commit its folder on its "
            f"branch, withdraw {f'{url} if it is' if url else 'any pull request it has'} open, "
            f"{closing.drop_clause(home, cfg, name)}? (yes / edit the reason / no)"
        )
    report["notes"] = notes_to_return(home, tree, text)
    if report["refusals"] or check_only:
        return emit(1 if report["refusals"] else 0)
    # Before the stamp, which opens the seeds again: a failure can still stop the drop here.
    if report["notes"] and (why := return_notes(home, tree, report["notes"])):
        report["refusals"].append(why)
        return emit(1)

    stamped, unplaced = stamp_dropped(text, date.today().isoformat(), reached)
    if unplaced:
        report["refusals"].append(f"{rel}/intent.md: couldn't find {', '.join(unplaced)}")
        return emit(1)
    if stamped != text:
        (path / "intent.md").write_text(stamped, encoding="utf-8", newline="\n")
        report["done"].append("stamp")
    adds = [rel, *(p for p in owned if (tree / p).exists())]
    for args in (["add", "--", *adds], ["commit", "-q", "-m", f"Record why {name} was dropped"]):
        if args[0] == "commit" and _git(tree, "diff", "--cached", "--quiet") is not None:
            break  # committed by an earlier run
        err = _git_err(tree, *args)
        if err:
            report["refusals"].append(f"git {args[0]} failed: {err}")
            return emit(1)
        report["done"].append(args[0])
    return emit(0)


@command(
    "drop",
    "stamp the change dropped and commit its folder on its branch, for close",
    arg("id", nargs="?", help="the change, e.g. 023 (default: this checkout's)"),
    arg("--check", action="store_true", help="preconditions only, write nothing"),
)
def cli_drop(root: Path, home: Path, args) -> int:
    return cmd_drop(root, args.id, args.check)


def worktrees(root: Path, listed=_UNREAD) -> list[tuple[Path, str]]:
    """(path, branch) for every checkout of this repo with a branch out, the main one included:
    `_checkouts()`'s, or `listed`, the list it gave a caller that holds it (671 R8)."""
    return [(t, b) for t, b in (_checkouts(root) if listed is _UNREAD else listed) if b]


def _stage(folder: Path) -> str | None:
    """The stage the folder's intent.md says; None when it has none that parses."""
    intent = folder / "intent.md"
    if not intent.is_file():
        return None
    try:
        return frontmatter.load(intent).get("stage")
    except Exception:
        return None


def _shipped(folder: Path) -> bool:
    return _stage(folder) == "shipped"


def ready_to_close(root: Path, listed=_UNREAD) -> list[dict]:
    """Worktrees whose change is shipped or dropped but still standing: what /sdlc:close is for.
    Read-only. `listed` is `_checkouts()`'s, when the caller holds it.

    The worktree is the signal, not whether `main` has the branch yet: close removes the one, and
    a change whose commit landed some other way still has a worktree to tidy."""
    main = main_root(root)
    out = []
    for tree, branch in worktrees(root, listed):
        m = DIR_RE.match(branch)
        if not m or tree.resolve() == main.resolve():
            continue
        kind = _stage(work_dir(tree) / branch)
        if kind in ("shipped", "dropped"):
            out.append(
                {"id": m.group(1), "slug": m.group(2), "branch": branch, "worktree": str(tree),
                 "kind": kind}
            )  # fmt: skip
    return out


def held_by_rebase(root: Path, listed=_UNREAD) -> list[dict]:
    """Shipped or dropped changes a stopped rebase holds (a landing's, on a conflict its builder
    resolves), shaped as `ready_to_close()`'s: their worktree's HEAD is detached, so it can't see
    them, and the board keeps their cards (`rebasing_branches()`). Read-only. `listed` is
    `_checkouts()`'s, when the caller holds it."""
    listed = _checkouts(root) if listed is _UNREAD else listed
    trees = _change_trees(root, listed)
    held = rebasing_branches(root, trees, listed)
    out = []
    for tree, branch in trees:
        m = DIR_RE.match(branch)
        if branch not in held or not m:
            continue
        kind = _stage(work_dir(tree) / branch)
        if kind in ("shipped", "dropped"):
            out.append(
                {"id": m.group(1), "slug": m.group(2), "branch": branch, "worktree": str(tree),
                 "kind": kind}
            )  # fmt: skip
    return out


def close_unfinished(home: Path, rec: dict, trunk: str | None) -> bool:
    """Whether a change `ready_to_close()` lists is shipped and landed, its `Close` on the base
    branch's line while its worktree still stands: its close stopped part way (792 R8)."""
    return bool(rec["kind"] == "shipped" and trunk and close_on_trunk(home, rec["branch"], trunk))


def close_on_trunk(home: Path, branch: str, trunk: str) -> str | None:
    """The newest `Close <branch>` commit on the base branch's first-parent line: its sha, "" when
    the line holds none, None when git can't read it. How `put_back()`, `status` (792 R8) and
    close's `unknown_fixes()` tell that a change has landed. Read-only: one git read."""
    found = _git(home, "log", f"refs/heads/{trunk}", "--first-parent", "--format=%H",
                 f"--grep=^{CLOSE_PREFIX}{branch}$")  # fmt: skip
    return None if found is None else found.split("\n", 1)[0]


def put_back(home: Path, branch: str, trunk: str | None) -> bool:
    """Whether a shipped change is one a stopped train put back (487), as the factory's
    `_unlanded_shipped()` reads it: no `Close <branch>` commit on the base branch's first-parent
    line, and its branch's tip the landing's commit (`run_records.landed_tip()` of the tip's
    message and its `intent.md`). Its next step is the factory's landing, never close by hand.
    False with no base branch. Read-only: two git reads."""
    if not trunk:
        return False
    if close_on_trunk(home, branch, trunk) != "":
        return False
    tip = f"refs/heads/{branch}"
    out = _git(
        home, "show", "-s", "--format=%B%x00", tip, f"{tip}:{work_rel(home)}/{branch}/intent.md"
    )
    if out is None:
        return False
    body, _, intent = out.partition("\0")
    return run_records.landed_tip(body, intent)


def behind_trunk(main: Path, branch: str, trunk: str | None) -> int | None:
    """How many of the base branch's commits `branch` lacks; None when either isn't a local
    branch. 0 is close's precondition, the base an ancestor of the branch, so a fast-forward is
    possible. Status shows anything else, and ship stops on it, before the gate and the review run
    on a base that close would refuse."""
    if not trunk:
        return None
    out = _git(main, "rev-list", "--count", f"refs/heads/{branch}..refs/heads/{trunk}")
    return int(out) if out and out.isdigit() else None


# An open change nothing has touched for this long is quiet: no session is likely on it, so the
# status skill may recommend finishing it. A busier one is in flight, someone's already.
QUIET_HOURS = 24


def last_touched(
    root: Path, rec: dict, trunk: str | None, statuses: dict | None = None
) -> float | None:
    """When an open change was last worked on, as a POSIX timestamp: the newest of its branch's
    own last commit and the times the files `git status` lists in its checkout were modified (in
    the main checkout, only those under its folder). None when neither says anything.
    Read-only: one log a change, and one status a checkout when the reading hands `statuses`,
    each checkout's `_status_entries()` by its resolved path, filled here (671 R10)."""
    checkout = checkout_of(Path(root, rec["dir"]))
    branch = f"refs/heads/{rec['id']}-{rec['slug']}"
    span = f"refs/heads/{trunk}..{branch}" if trunk else branch
    times = []
    out = _git(checkout, "log", "-1", "--format=%ct", span)
    if out and out.isdigit():
        times.append(float(out))
    if statuses is None:
        dirty = _dirty_paths(checkout)
    else:
        if checkout.resolve() not in statuses:
            statuses[checkout.resolve()] = _status_entries(checkout)
        dirty = _dirty_paths(checkout, statuses[checkout.resolve()])
    if checkout.resolve() == main_root(root).resolve():
        # The main checkout's other edits are nobody's change: only the folder's own count.
        folder = f"{Path(root, rec['dir']).resolve().relative_to(checkout.resolve()).as_posix()}/"
        dirty = [p for p in dirty if p.startswith(folder)]
    for rel in dirty:
        with suppress(OSError):
            times.append((checkout / rel).stat().st_mtime)
    return max(times) if times else None


def _ago(seconds: float) -> str:
    """`12m`, `5h` or `3d`: how long ago, roughly."""
    minutes = max(int(seconds // 60), 0)
    if minutes < 60:
        return f"{minutes}m"
    return f"{minutes // 60}h" if minutes < 24 * 60 else f"{minutes // (24 * 60)}d"


def idle_for(since: str | None, now: str | None) -> str:
    """How long a stall has sat (501), from its `since` to the reading's `now`, both stamps as
    `stalled_of()` reads them: `25 minutes`, `2 hours` past the hour, `3 days` past the day,
    singular at one; `an unknown time` when either won't read. `status`'s Stalled line and the
    board's `yours()` both say it, so the two read one answer. It reads no clock."""
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    try:
        seconds = (datetime.strptime(now, fmt) - datetime.strptime(since, fmt)).total_seconds()
    except (TypeError, ValueError):
        return "an unknown time"
    minutes = max(int(seconds // 60), 0)
    count, unit = (
        (minutes, "minute")
        if minutes < 60
        else (minutes // 60, "hour")
        if minutes < 24 * 60
        else (minutes // (24 * 60), "day")
    )
    return f"{count} {unit}" + ("" if count == 1 else "s")


def _gb(size: int, whole: bool = False) -> str:
    """`size` bytes in GB of 2³⁰ to one decimal (464 R10), as the board's `gb()` says it; with
    `whole`, a trailing `.0` dropped, as a memory's has reads (`of 32`)."""
    said = f"{size / 2**30:.1f}"
    return said.removesuffix(".0") if whole else said


def cmd_base(root: Path, ident: str | None) -> int:
    """Bring a change's branch up to date with the base branch (`git.base`) in its own worktree,
    or refuse, as JSON. /sdlc:ship runs it at Step 0, so the gate and the review see what close
    will fast-forward.

    Ship's, a write before its WAIT, by a named exception (004's spec): it moves
    the change's own local branch onto the base, only when nothing conflicts, and prints the
    command that undoes it. First it pulls the local base branch from the remote's
    (`closing.pull_base()`, 681, reported as `pull`): the local base moves only forward, only to
    what the remote already holds, from a clean main checkout that has it out; a teammate's
    landing it brings in is the remote's, never deployed from here. A branch with no commits of
    its own, the usual case at ship and always after a factory run, fast-forwards, and git carries
    the uncommitted work or refuses to overwrite it. One with commits rebases, from a clean tree
    only, and a conflict is aborted. Never a stash: the stack is shared with every worktree. Never
    a merge of the base into the branch: close would put it on the base's first-parent line,
    which `closed_changes()` walks.

    A conflict it refuses is `resolvable` when `resolve` can take it on: ship then resolves it
    (`cmd_resolve()`) rather than stopping. The factory's landing reads the same refusal and
    resolves with its own `factory.py resolve`, so `base` never resolves anything itself."""
    trees = [(t, b) for t, b in worktrees(root) if DIR_RE.match(b)]
    if ident is None:
        here = _git(root, "branch", "--show-current") or ""
        ident = here if DIR_RE.match(here) else None
    found = [(t, b) for t, b in trees if names_change(b, ident)] if ident else []
    main = main_root(root)
    report: dict = {"change": ident, "branch": None, "behind": None, "action": "current",
                    "from": None, "to": None, "undo": None, "reason": None,
                    "resolvable": False}  # fmt: skip

    def emit(code: int) -> int:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return code

    if len(found) != 1 or found[0][0].resolve() == main.resolve():
        report["reason"] = "not in a change's worktree: nothing to bring up to date"
        return emit(0)
    tree, branch = found[0]
    before = _git(tree, "rev-parse", "HEAD")
    cfg = load_config(main)[0]
    git_cfg = cfg["git"]
    trunk = git_cfg["base"]
    report.update(change=branch, branch=branch, **{"from": before, "to": before})

    def refuse(reason: str, resolvable: bool = False) -> int:
        """`resolvable`: a conflict `resolve` can take on, so ship resolves instead of stopping."""
        report.update(action="refused", reason=reason, to=_git(tree, "rev-parse", "HEAD"),
                      resolvable=resolvable)  # fmt: skip
        return emit(1)

    if why := trunk_refusal(main, trunk, git_cfg["base_source"]):
        return refuse(why)
    if (pull := closing.pull_base(main, cfg)) is not None:
        report["pull"] = pull
    behind = behind_trunk(main, branch, trunk)
    report["behind"] = behind
    if behind is None:
        return refuse(f"no local {trunk} branch to bring it up to date with")
    if behind == 0:
        return emit(0)
    own = _git(main, "rev-list", "--count", f"refs/heads/{trunk}..refs/heads/{branch}")
    if own and own != "0":
        if _dirty_paths(tree):
            return refuse(
                f"{branch} has commits of its own and uncommitted work, so it can't rebase: "
                "commit the work, then run /sdlc:ship again",
                resolvable=True,
            )
        err = _git_err(tree, "rebase", "-q", trunk)
        if err:
            _git_err(tree, "rebase", "--abort")
            return refuse(f"rebasing onto {trunk} conflicts, so it was aborted: {err}", True)
        report["action"] = "rebased"
    else:
        # The counter `new` wrote beside the folder is untracked until ship commits it, and a
        # change closed meanwhile under local numbering committed the base's: git would refuse to
        # overwrite ours. Set it aside, and keep the higher number.
        counter = tree / ".sdlc" / LAST_ID
        kept = None
        if (
            counter.is_file()
            and _git(tree, "ls-files", "--error-unmatch", f".sdlc/{LAST_ID}") is None
            and _git(main, "cat-file", "-e", f"{trunk}:.sdlc/{LAST_ID}") is not None
        ):
            kept = counter.read_text(encoding="utf-8")
            counter.unlink()
        err = _git_err(tree, "merge", "--ff-only", "-q", trunk)
        if err:
            if kept is not None:
                counter.write_text(kept, encoding="utf-8", newline="\n")
            return refuse(
                f"{trunk} changed what this change's uncommitted work changes: {err}", True
            )
        ours = int(kept.strip()) if kept is not None and kept.strip().isdigit() else 0
        if kept is not None and (_read_number(counter) or 0) < ours:
            _write_state(tree, LAST_ID, kept)
        report["action"] = "fast-forwarded"
    report.update(to=_git(tree, "rev-parse", "HEAD"), undo=f"git -C {tree} reset --keep {before}")
    return emit(0)


@command(
    "base",
    "bring a change's branch up to date with main in its worktree, or refuse",
    arg("id", nargs="?", help="the change, e.g. 023 (default: this checkout's)"),
    arg("--shipping", action="store_true", help=SHIPPING_HELP),
)
def cli_base(root: Path, home: Path, args) -> int:
    if args.shipping:
        _mark_shipping(root, args.id, "rebase")
    return cmd_base(root, args.id)


def cmd_pull_base(root: Path) -> int:
    """Pull the main checkout's base branch from the remote's (683), from whatever checkout it
    runs in, and print `{pull, line}`: `closing.pull_base()`'s report (null where `[release]
    remote` isn't a remote here) and its `pull_line()`. The pull's rule is `pull_base()`'s alone,
    and its outcomes are never a refusal: exit 0 for every state, and 1, with `why`, only when
    `trunk_refusal()` refuses. `factory.py train --begin` runs it under `land = "pr"`."""
    main = main_root(root)
    cfg = load_config(main)[0]
    if why := trunk_refusal(main, cfg["git"]["base"], cfg["git"]["base_source"]):
        print(json.dumps({"pull": None, "line": None, "why": why}, indent=2, ensure_ascii=False))
        return 1
    pull = closing.pull_base(main, cfg)
    print(json.dumps({"pull": pull, "line": pull_line(pull)}, indent=2, ensure_ascii=False))
    return 0


@command(
    "pull-base",
    "pull the local base branch forward to the remote's, only when it is only behind, as JSON",
)
def cli_pull_base(root: Path, home: Path, args) -> int:
    return cmd_pull_base(root)


# What a resolution keeps, each under the change's branch name, in refs every worktree shares:
# `start`, the branch before; `aside`, the uncommitted work as a commit, when there was any; `end`,
# the branch once resolved (or, after an abort, the resolved work); `pending`, a blob listing the
# files resolved so far, only while one is under way. Refs, never a file in the tree, which the
# rebase would trip on. Close deletes them with the branch.
RESOLVE_REFS = ("start", "aside", "end", "pending")
ASIDE_MESSAGE = "sdlc: set aside for resolve"
CONFLICTS = "conflicts.md"


def _resolve_ref(kind: str, branch: str) -> str:
    return f"refs/sdlc/{kind}/{branch}"


def _rebasing(tree: Path) -> bool:
    """Whether a rebase is stopped in `tree`."""
    for name in ("rebase-merge", "rebase-apply"):
        found = _git(tree, "rev-parse", "--git-path", name)
        if found and (Path(found) if Path(found).is_absolute() else tree / found).exists():
            return True
    return False


def _rebase_branch(tree: Path) -> str | None:
    """The branch a rebase stopped in `tree` is rebasing: its HEAD is detached meanwhile, so
    `worktrees()` doesn't list it under its branch."""
    for name in ("rebase-merge", "rebase-apply"):
        found = _git(tree, "rev-parse", "--git-path", f"{name}/head-name")
        path = (Path(found) if Path(found).is_absolute() else tree / found) if found else None
        if path and path.is_file():
            head = path.read_text(encoding="utf-8").strip()
            return head.removeprefix("refs/heads/") or None
    return None


def _checkouts(root: Path) -> list[tuple[Path, str | None]]:
    """(path, branch) for every checkout of this repo, from one `worktree list`: the branch it has
    out, or None for one with no `branch` line (a detached HEAD, a rebase under way). The one
    parser of the listing; a command reads it once and hands it down as `listed` (671 R8). Its
    paths are absolute, the same from any checkout of the repo. When the first, the main checkout,
    holds a `.git` directory, that is the common dir of every listed path that has none recorded
    in `_COMMON_DIRS`, so `git_common_dir()` needn't ask git for it (833)."""
    found: list[tuple[Path, str | None]] = []
    for line in (_git(root, "worktree", "list", "--porcelain") or "").splitlines():
        if line.startswith("worktree "):
            found.append((Path(line[len("worktree ") :]), None))
        elif line.startswith("branch refs/heads/") and found:
            found[-1] = (found[-1][0], line[len("branch refs/heads/") :])
    common = found[0][0] / ".git" if found else None
    if common is not None and common.is_dir():
        for path, _ in found:
            if path.is_dir():
                _COMMON_DIRS.setdefault(path.resolve(), common)
    return found


def _change_trees(root: Path, listed=_UNREAD) -> list[tuple[Path, str]]:
    """(worktree, branch) for each change's checkout, one stopped mid-rebase included: read from
    one `worktree list` (385 R8), `listed` when the caller holds it, a rebase probed for only
    where no branch is out, since a checkout with one is never mid-rebase. Those on a branch
    first, as git lists them."""
    listed = _checkouts(root) if listed is _UNREAD else listed
    found = [(t, b) for t, b in listed if b and DIR_RE.match(b)]
    for tree, branch in listed:
        rebasing = _rebase_branch(tree) if branch is None else None
        if rebasing and DIR_RE.match(rebasing):
            found.append((tree, rebasing))
    return found


def _unmerged(tree: Path) -> list[str]:
    """The files a rebase left unmerged in `tree`, each as it is named (`-z`): never git's quoted
    form of a path holding non-ASCII characters, which no file is called (bug 2026-11-18-73), and
    never through `_git()`, whose strip would take a leading space. Empty when git fails."""
    try:
        done = subprocess.run(
            ["git", "-C", str(tree), "diff", "--name-only", "--diff-filter=U", "-z"],
            capture_output=True, encoding="utf-8", check=True, env=git_env(),
        )  # fmt: skip
    except (subprocess.CalledProcessError, FileNotFoundError):
        return []
    return [p for p in done.stdout.split("\0") if p]


def _unmerged_stages(tree: Path, path: str) -> set[str]:
    """The index stages an unmerged `path` holds in `tree` (`1` the common base, `2` and `3` each
    side's), so a side that deleted it has no stage. Empty when git fails."""
    try:
        done = subprocess.run(
            ["git", "-C", str(tree), "ls-files", "-u", "-z", "--", path],
            capture_output=True, encoding="utf-8", check=True, env=git_env(),
        )  # fmt: skip
    except (subprocess.CalledProcessError, FileNotFoundError):
        return set()
    return {e.split("\t", 1)[0].split()[-1] for e in done.stdout.split("\0") if "\t" in e}


def _unstaged(tree: Path) -> list[str]:
    """The tracked files `tree`'s worktree changed against its index (modified or deleted), as
    `_unmerged()` names them (`-z`, no strip), less the unmerged ones and `.sdlc/last-id`. At a
    rebase's stop the index already holds what git merged cleanly, so these are the resolver's own
    edits (243 R3). Empty when git fails."""
    try:
        done = subprocess.run(
            ["git", "-C", str(tree), "diff", "--name-only", "-z"],
            capture_output=True, encoding="utf-8", check=True, env=git_env(),
        )  # fmt: skip
    except (subprocess.CalledProcessError, FileNotFoundError):
        return []
    skip = {*_unmerged(tree), f".sdlc/{LAST_ID}"}
    return list(dict.fromkeys(p for p in done.stdout.split("\0") if p and p not in skip))


def _blocking(tree: Path) -> list[str]:
    """Every path `git status --porcelain -z` shows in `tree`, untracked ones included: what a
    rebase that won't go on may be stopping on, named beside git's own message (243 R4)."""
    try:
        done = subprocess.run(
            ["git", "-C", str(tree), "status", "--porcelain", "-z"],
            capture_output=True, encoding="utf-8", check=True, env=git_env(),
        )  # fmt: skip
    except (subprocess.CalledProcessError, FileNotFoundError):
        return []
    found, parts = [], iter(done.stdout.split("\0"))
    for entry in parts:
        if len(entry) > 3:
            found.append(entry[3:])
            if entry[0] in "RC":
                next(parts, None)  # a rename's or copy's source follows it
    return found


def _stuck(tree: Path, said: str, done: subprocess.CompletedProcess) -> str:
    """A refusal for a rebase that won't go on: what the worktree holds, then git's message."""
    paths = _blocking(tree)
    held = f" (the worktree shows: {', '.join(paths)})" if paths else ""
    return f"{said}{held}: {(done.stderr or done.stdout).strip()[-300:]}"


def _settle_last_id(tree: Path) -> None:
    """`.sdlc/last-id` conflicted: the higher number kept and staged, as `base` keeps it, so no
    number is handed out twice. Never the agent's to resolve. A copy of `factory.py`'s
    `_settle_counter()`."""
    rel = f".sdlc/{LAST_ID}"
    if rel not in _unmerged(tree):
        return
    sides = [_git(tree, "show", f":{n}:{rel}") or "" for n in (2, 3)]
    numbers = [int(s) for s in sides if s.strip().isdigit()]
    if numbers:
        (tree / rel).write_text(f"{max(numbers):03d}\n", encoding="utf-8", newline="\n")
        _git(tree, "add", "--", rel)


def _pending(tree: Path, branch: str) -> list[str] | None:
    """The files resolved so far in the resolution under way, or None when none is."""
    ref = _resolve_ref("pending", branch)
    if _git(tree, "rev-parse", "--verify", "-q", ref) is None:
        return None
    return (_git(tree, "cat-file", "-p", ref) or "").splitlines()


def _set_pending(tree: Path, branch: str, files: list[str]) -> None:
    made = subprocess.run(
        ["git", "-C", str(tree), "hash-object", "-w", "--stdin"],
        input="".join(f"{f}\n" for f in files), capture_output=True, encoding="utf-8",
        env=git_env(),
    )  # fmt: skip
    _git(tree, "update-ref", _resolve_ref("pending", branch), made.stdout.strip())


def _go_on(tree: Path, over: dict) -> subprocess.CompletedProcess:
    """`git rebase --continue`, and when git won't go on because the step has nothing of its own
    left (nothing unmerged, the index and the tracked files as `HEAD` holds them: a conflict
    resolved to what the base already has), `git rebase --skip`, which drops only that empty step.
    Git's merge backend drops it itself; its apply backend answers "No changes". An empty aside
    commit is skipped the same way, which leaves what undoing it would: no work to put back."""

    def git(*args: str) -> subprocess.CompletedProcess:
        return subprocess.run(["git", "-C", str(tree), *args],
                              capture_output=True, encoding="utf-8", env=git_env(over))  # fmt: skip

    done = git("rebase", "--continue")
    if done.returncode and _rebasing(tree) and not _unmerged(tree):
        empty = not git("diff", "--quiet", "HEAD").returncode
        if empty and not git("diff", "--cached", "--quiet", "HEAD").returncode:
            return git("rebase", "--skip")
    return done


def cmd_resolve(root: Path, ident: str | None, mode: str = "start") -> int:
    """Bring a change's branch up to date with the base branch when `base` refused on a conflict,
    leaving each conflicted file for the agent and doing every git step itself. `start` commits
    the uncommitted work as one temporary commit (`refs/sdlc/aside/<branch>`), rebases the branch
    onto the base and stops at the first conflict; `continue`, once the files hold no markers,
    stages them, and every tracked file the resolver edited beside them (`_unstaged()`, named in
    `outside` and recorded with the conflicted ones), and goes on, stopping again at the next, or
    refusing with what the worktree shows (`_blocking()`) when git won't; when the rebase is done,
    the temporary commit is undone (a mixed reset), so the work is uncommitted on the new base, and
    the change's `conflicts.md` gets a section naming the files resolved. `abort` puts the worktree
    back where `start` found it, at any point before ship commits, keeping the resolved work under
    `refs/sdlc/end/<branch>` (`RESOLVE_REFS`). Ship's side file for it is
    `skills/ship/conflict.md`. `.sdlc/last-id` is settled by the script, never the agent. Never a
    stash, a merge of the base, `--force` or `--hard`; only the change's own branch moves.

    Ship's, a write before its WAIT, by a named exception, as `base` is (`cmd_base()`): it moves
    only the change's own branch, and `abort` is its undo."""
    trees = _change_trees(root)
    if ident is None:
        here = _git(root, "branch", "--show-current") or _rebase_branch(root) or ""
        ident = here if DIR_RE.match(here) else None
    found = [(t, b) for t, b in trees if names_change(b, ident)] if ident else []
    main = main_root(root)
    report: dict = {"change": ident, "state": None, "conflicted": [], "outside": [],
                    "resolved": [], "base": None, "undo": None, "reason": None}  # fmt: skip

    def emit(code: int) -> int:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return code

    def refuse(reason: str) -> int:
        report.update(state="refused", reason=reason)
        return emit(1)

    if len(found) != 1 or found[0][0].resolve() == main.resolve():
        return refuse("not in a change's worktree: nothing to resolve")
    tree, branch = found[0]
    cfg = load_config(main)[0]
    git_cfg = cfg["git"]
    trunk = git_cfg["base"]
    report.update(change=branch, base=trunk)
    if why := trunk_refusal(main, trunk, git_cfg["base_source"]):
        return refuse(why)
    ref = {kind: _resolve_ref(kind, branch) for kind in RESOLVE_REFS}
    aside = _git(tree, "rev-parse", "--verify", "-q", ref["aside"])
    report["undo"] = f"sdlc.py resolve {branch} --abort" + (
        f" (the work as it was is commit {aside[:12]}, {ref['aside']})" if aside else ""
    )
    env = {"GIT_EDITOR": "true"}

    def finish() -> int:
        if aside and _git(tree, "log", "-1", "--format=%s") == ASIDE_MESSAGE:
            _git(tree, "reset", "-q", "HEAD^")
        _git(tree, "update-ref", ref["end"], _git(tree, "rev-parse", "HEAD") or "")
        files = list(dict.fromkeys(f for f in _pending(tree, branch) or [] if f))
        files = [f for f in files if f != f".sdlc/{LAST_ID}"]
        if files:
            path = tree / work_rel(tree) / branch / CONFLICTS
            path.parent.mkdir(parents=True, exist_ok=True)
            old = path.read_text(encoding="utf-8") if path.is_file() else "# Conflicts\n"
            sha = _git(tree, "rev-parse", "--short", trunk) or "?"
            section = f"\n## {date.today().isoformat()} onto {trunk} {sha}\n\n" + "".join(
                f"- {f}\n" for f in files
            )
            path.write_text(old.rstrip("\n") + "\n" + section, encoding="utf-8", newline="\n")
        _git(tree, "update-ref", "-d", ref["pending"])
        report.update(state="clean", resolved=files)
        return emit(0)

    def step() -> int:
        """Where the rebase stands now: a stop with files for the agent, or done."""
        while _rebasing(tree):
            _settle_last_id(tree)
            files = _unmerged(tree)
            if files:
                _set_pending(tree, branch, [*(_pending(tree, branch) or []), *files])
                report.update(state="conflict", conflicted=files)
                return emit(0)
            # Only `.sdlc/last-id` conflicted, and it is settled: go on.
            done = _go_on(tree, env)
            if done.returncode and not _unmerged(tree):
                return refuse(_stuck(tree, "the rebase stopped", done))
        return finish()

    if mode == "continue":
        if not _rebasing(tree):
            if _pending(tree, branch) is not None:
                return finish()  # the rebase finished, and finish() didn't
            return refuse("no resolution is under way: run resolve first")
        files = _unmerged(tree)
        gone = [f for f in files if not (tree / f).is_file()]
        marked = [
            f for f in files
            if f not in gone and CONFLICT_MARKER_RE.search(
                (tree / f).read_text(encoding="utf-8", errors="replace"))
        ]  # fmt: skip
        if marked:
            report["conflicted"] = files
            return refuse(f"conflict markers left in: {', '.join(marked)}")
        kept = [f for f in gone if {"2", "3"} <= _unmerged_stages(tree, f)]
        if kept:
            report["conflicted"] = files
            listed = ", ".join(kept)
            return refuse(
                f"deleted {listed}, which both sides kept: write it again with the answer, then "
                f"resolve --continue, or resolve --abort"
            )
        # Read before any `git add` changes the index it is read against.
        outside = _unstaged(tree)
        for f in files:
            if f in gone:
                _git(tree, "rm", "-q", "--cached", "--", f)
            else:
                _git(tree, "add", "--", f)
        for f in outside:
            _git(tree, "add", "-A", "--", f)
        if outside:
            report["outside"] = outside
            _set_pending(tree, branch, [*(_pending(tree, branch) or []), *outside])
        done = _go_on(tree, env)
        if done.returncode and _rebasing(tree) and not _unmerged(tree):
            return refuse(_stuck(tree, "the rebase won't go on", done))
        return step()

    if mode == "abort":
        start = _git(tree, "rev-parse", "--verify", "-q", ref["start"])
        if start is None:
            return refuse("no resolution to abort")
        if _rebasing(tree):
            _git_err(tree, "rebase", "--abort")
        else:
            end = _git(tree, "rev-parse", "--verify", "-q", ref["end"])
            if end is None or _git(tree, "rev-parse", "HEAD") != end:
                return refuse("the branch has moved since the resolution: nothing aborted")
            if _dirty_paths(tree):
                _git(tree, "add", "-A")
                _git(tree, "commit", "-q", "--no-verify", "-m", "sdlc: the resolved work, aborted")
                _git(tree, "update-ref", ref["end"], _git(tree, "rev-parse", "HEAD") or "")
            if err := _git_err(tree, "reset", "-q", "--keep", aside or start):
                return refuse(f"couldn't go back: {err}")
        if aside:
            _git(tree, "reset", "-q", start)
        for kind in ("start", "pending"):
            _git(tree, "update-ref", "-d", ref[kind])
        report.update(state="aborted", undo=None)
        return emit(0)

    # start
    if _rebasing(tree):
        return refuse("a resolution is under way: resolve --continue, or resolve --abort")
    if _pending(tree, branch) is not None:
        return refuse("an earlier resolution didn't finish: resolve --abort, then resolve again")
    if (pull := closing.pull_base(main, cfg)) is not None:
        report["pull"] = pull
    before = _git(tree, "rev-parse", "HEAD") or ""
    behind = behind_trunk(main, branch, trunk)
    if behind is None:
        return refuse(f"no local {trunk} branch to bring it up to date with")
    if behind == 0:
        report.update(state="current")
        return emit(0)
    for kind in ("aside", "end"):
        _git(tree, "update-ref", "-d", ref[kind])
    _git(tree, "update-ref", ref["start"], before)
    aside = None
    if _dirty_paths(tree):
        _git(tree, "add", "-A")
        if err := _git_err(tree, "commit", "-q", "--no-verify", "-m", ASIDE_MESSAGE):
            _git(tree, "reset", "-q")
            return refuse(f"couldn't set the work aside: {err}")
        aside = _git(tree, "rev-parse", "HEAD")
        _git(tree, "update-ref", ref["aside"], aside or "")
        report["undo"] = (
            f"sdlc.py resolve {branch} --abort (the work as it was is commit {(aside or '')[:12]}, "
            f"{ref['aside']})"
        )
    else:
        report["undo"] = f"sdlc.py resolve {branch} --abort"
    _set_pending(tree, branch, [])
    err = _git_err(tree, "rebase", "-q", trunk)
    if err and not _rebasing(tree):
        if aside:
            _git(tree, "reset", "-q", before)
        for kind in ("start", "pending"):
            _git(tree, "update-ref", "-d", ref[kind])
        return refuse(f"rebasing onto {trunk} failed before any conflict: {err}")
    return step()


@command(
    "resolve",
    "bring a change's branch up to date when base refused on a conflict, file by file",
    arg("id", nargs="?", help="the change, e.g. 023 (default: this checkout's)"),
    exclusive(
        arg(
            "--continue", dest="cont", action="store_true",
            help="go on once the conflicted files hold no markers",
        ),
        arg("--abort", action="store_true", help="put the worktree back where resolve found it"),
    ),
    arg("--shipping", action="store_true", help=SHIPPING_HELP),
)  # fmt: skip
def cli_resolve(root: Path, home: Path, args) -> int:
    mode = "continue" if args.cont else "abort" if args.abort else "start"
    if args.shipping:
        _mark_shipping(root, args.id, "rebase")
    return cmd_resolve(root, args.id, mode)


# What a stop needs from the person, by its way, in their words, not the factory's: an imperative
# like every other need, with no comma, since `status` joins a change's needs with one.
FACTORY_STOP_NEEDS = {
    "ship": "review an agent's commit",
    "mend": "rerun to ask an agent again",
    "rerun": "fix its cause and rerun",
    "parked": "free what it waits on and rerun",
    "reask": "rerun to ask an agent afresh",
    "hand": "ship it by hand",
}


# The ways whose stop the supervisor answers itself, a mend or a reask, recorded as a `mend` step.
MENDING_WAYS = ("mend", "reask")


# Why a step waits for the machine (359 R6, R8), in the words `status` and the board's card say.
CAUSE_WORDS = {"slots": "slots full", "memory": "memory pressure", "cpu": "cores reserved",
               "unknown": "cause unknown"}  # fmt: skip


def park_line(park: dict) -> str:
    """A parked run's one line (222 R16), the same on the board's card and in `status`: what is
    held, by whom, the next retry and the deadline. A gate parked past its wait on the machine
    (`run_records.SLOT_BUSY` or `MEMORY_BUSY`) says so in its own words (359 R9), so it never
    reads as a host's resource. An agent step parked under memory pressure from outside the
    factory (`OUTSIDE_BUSY`, 468 R10) says that, never a gate's wait."""
    when = f"retry {park['retry']}, deadline {park['deadline']}"
    outside = run_records.OUTSIDE_BUSY
    if (park.get("resource"), park.get("holder")) == (outside["resource"], outside["holder"]):
        return f"memory held outside the factory; {when}"
    for what, busy in (("slots", run_records.SLOT_BUSY),
                       ("memory", run_records.MEMORY_BUSY)):  # fmt: skip
        if (park.get("resource"), park.get("holder")) == (busy["resource"], busy["holder"]):
            return f"waited past the limit for the machine: {what}; {when}"
    return f"parked on {park['resource']}, held by {park['holder']}; {when}"


def _ship_marker_path(root: Path, change: str) -> Path | None:
    where = _ledger_dir(root)
    return where / SHIP_MARKER.format(change=change) if where else None


def _read_ship_marker(root: Path, change: str) -> dict:
    """Change `change`'s ship marker as it stands, or `{}` when there is none or it won't read."""
    path = _ship_marker_path(root, change)
    try:
        data = json.loads(path.read_text(encoding="utf-8")) if path else {}
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def _write_ship_marker(
    root: Path, change: str, step: str, reviews: list[dict] | None = None
) -> None:
    """Write change `change`'s ship marker at `step`, whole, through a temporary file, with its
    review rounds (`reviews`, 251), the ones it already holds when none are given, so every step
    but `findings --shipping` keeps them. Never a failure: a marker that can't be written leaves
    the card to its own rules."""
    path = _ship_marker_path(root, change)
    if path is None:
        return
    since = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    if reviews is None:
        kept = _read_ship_marker(root, change).get("reviews")
        reviews = kept if isinstance(kept, list) else None
    with suppress(OSError):
        tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
        data: dict = {"change": change, "step": step, "since": since}
        if reviews:
            data["reviews"] = reviews
        tmp.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")
        os.replace(tmp, path)


def _mark_shipping(root: Path, ident: str | None, step: str) -> None:
    """Mark the change `ident` names (this checkout's, or the branch a stopped rebase holds, when
    None) as at ship's `step`, once it names exactly one; prints nothing, so the command's own
    output is the same with `--shipping` or without."""
    try:
        if ident is None:
            here = _git(root, "branch", "--show-current") or _rebase_branch(root) or ""
            ident = here if DIR_RE.match(here) else None
        if not ident:
            return
        names = {p.name for p in change_dirs(root)} | {b for _, b in _change_trees(root)}
        found = [n for n in names if names_change(n, ident)]
    except OSError:
        return
    if len(found) == 1:
        _write_ship_marker(root, found[0], step)


def shipping_of(home: Path, change: str, stage: str | None, now: float) -> dict | None:
    """The ship by hand under way on `change` (245 R6): `{"step", "since"}` from its marker, or
    None when there is none, it won't read, it names another change or a step ship never writes,
    the change is already shipped or dropped, or it is `SHIP_STALE` old or more, or dated ahead
    of `now`."""
    if stage in ("shipped", "dropped"):
        return None
    path = _ship_marker_path(home, change)
    try:
        data = json.loads(path.read_text(encoding="utf-8")) if path else None
        named, step, since = data["change"], data["step"], data["since"]
        at = datetime.strptime(since, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC).timestamp()
    except (OSError, ValueError, TypeError, KeyError):
        return None
    if not isinstance(named, str) or not names_change(change, named) or step not in SHIP_STEPS:
        return None
    if not 0 <= now - at < SHIP_STALE:
        return None
    return {"step": step, "since": since}


# Ship's review rounds (251): each `findings --shipping`, the step that follows a review, records
# the round in the change's ship marker (`reviews`), so a fix round's fresh review reads only what
# changed since the last one (`fix_scope()`), and ship's question stops recommending another fix
# round once one raises only Nits, or at `SHIP_ROUNDS` (`_question_head()`). On a deep diff a round
# keeps each path's content as an unreferenced blob in the object store (`hash-object -w`), never a
# stash or a commit: `git gc` prunes them in its own time, and a scope then falls back to full.
# Both the rounds and the blobs are a write with no WAIT, state like the main lock.
SHIP_ROUNDS = 3
SHIP_STAMP = "%Y-%m-%dT%H:%M:%SZ"


def _git_input(root: Path, text: str, *args: str) -> str | None:
    """stdout of a git command run in `root` with `text` on its stdin, or None when it fails."""
    try:
        out = subprocess.run(
            ["git", "-C", str(root), *args], input=text, capture_output=True,
            encoding="utf-8", check=True, env=git_env(),
        )  # fmt: skip
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None
    return out.stdout


def _round_paths(root: Path, path: Path) -> list[str] | None:
    """Every path change `path`'s diff against the base branch touches, both sides of a rename,
    its own findings.md left out: what a review round reads. None with no merge base."""
    rows = _diff_rows(root, path)
    if rows is None:
        return None
    own = (path / FINDINGS).relative_to(checkout_of(path)).as_posix()
    paths = dict.fromkeys(p for _, p_, to in rows for p in (p_, to) if p and p != own)
    return sorted(paths)


def _content_keys(checkout: Path, paths: list[str], write: bool = False) -> dict | None:
    """Each path's blob id as its content stands in `checkout`, None for one that is no file;
    written to the object store only with `write`. None when git fails."""
    keys: dict = dict.fromkeys(paths)
    files = [p for p in paths if (checkout / p).is_file()]
    if not files:
        return keys
    args = ["hash-object", *(["-w"] if write else []), "--stdin-paths"]
    out = _git_input(checkout, "".join(f"{p}\n" for p in files), *args)
    ids = (out or "").split()
    if len(ids) != len(files):
        return None
    keys.update(zip(files, ids, strict=True))
    return keys


def review_rounds_of(root: Path, change: str, now: float | None = None) -> list[dict]:
    """Change `change`'s review rounds from its ship marker, in order; none when there are none,
    they won't read, or the last is `SHIP_STALE` old or more, or dated ahead of `now` (R4)."""
    rounds = _read_ship_marker(root, change).get("reviews")
    if not isinstance(rounds, list) or not rounds:
        return []
    rounds = [r for r in rounds if isinstance(r, dict)]
    try:
        at = datetime.strptime(rounds[-1]["at"], SHIP_STAMP).replace(tzinfo=UTC).timestamp()
    except (IndexError, KeyError, TypeError, ValueError):
        return []
    if not 0 <= (time.time() if now is None else now) - at < SHIP_STALE:
        return []
    return rounds


def _blobs_gone(checkout: Path, blobs: dict) -> bool:
    """Whether any blob id in `blobs` is missing from the object store, read-only."""
    ids = [b for b in blobs.values() if b]
    if not ids:
        return False
    out = _git_input(checkout, "".join(f"{b}\n" for b in ids), "cat-file", "--batch-check")
    return out is None or any(line.endswith(" missing") for line in out.splitlines())


def _texts(old: bytes, new: bytes) -> tuple[str, str] | None:
    """Both sides as text, or None when either holds a NUL or isn't UTF-8."""
    try:
        if b"\0" in old or b"\0" in new:
            return None
        return old.decode("utf-8"), new.decode("utf-8")
    except UnicodeDecodeError:
        return None


def _fix_diff(checkout: Path, paths: list[str], blobs: dict) -> str:
    """A unified diff from each path's blob in `blobs` to its file now, read-only: `Binary <path>
    changed` for a side that isn't text."""
    parts = []
    for p in paths:
        old = b""
        if blobs.get(p):
            with suppress(subprocess.CalledProcessError, FileNotFoundError):
                old = subprocess.run(
                    ["git", "-C", str(checkout), "cat-file", "blob", blobs[p]],
                    capture_output=True, check=True, env=git_env(),
                ).stdout  # fmt: skip
        file = checkout / p
        new = file.read_bytes() if file.is_file() else b""
        texts = _texts(old, new)
        if texts is None:
            parts.append(f"Binary {p} changed\n")
            continue
        lines = difflib.unified_diff(
            texts[0].splitlines(keepends=True), texts[1].splitlines(keepends=True),
            f"a/{p}" if blobs.get(p) else "/dev/null", f"b/{p}" if file.is_file() else "/dev/null",
        )  # fmt: skip
        parts.append("".join(line if line.endswith("\n") else f"{line}\n" for line in lines))
    return "".join(parts)


def fix_scope(root: Path, path: Path) -> dict:
    """What change `path`'s next fresh review reads (251 R5–R7), for `preflight --fixes`: `fixes`,
    with the diff since the last round and the findings it answers, when that round kept its
    content and the fixes touch only paths an earlier round read; else `full`, `why` saying which
    case. Writes nothing: `hash-object` without `-w`, `cat-file` to read."""
    checkout = checkout_of(path)
    rounds = review_rounds_of(root, path.name)
    last = rounds[-1] if rounds else {}
    n = len(rounds)
    answers = list(last.get("answered") or [])
    out: dict = {"round": n + 1, "scope": "full", "why": None, "since": n or None, "paths": [],
                 "new_paths": [], "answers": answers, "diff": ""}  # fmt: skip
    blobs = last.get("blobs")
    candidates = _round_paths(root, path)
    if not rounds:
        out["why"] = "no review round is recorded (round 1, a stale one, or no --shipping)"
    elif not isinstance(blobs, dict):
        out["why"] = f"round {n}'s diff wasn't deep, so its content wasn't kept"
    elif (_git(checkout, "rev-parse", "HEAD") or "") != last.get("head"):
        out["why"] = f"HEAD moved since round {n}: a rebase or a commit"
    elif _blobs_gone(checkout, blobs):
        out["why"] = f"a blob round {n} kept is gone from the object store"
    elif candidates is None:
        out["why"] = "no merge base with the base branch"
    else:
        union = sorted(set(blobs) | set(candidates))
        keys = _content_keys(checkout, union)
        if keys is None:
            out["why"] = "git couldn't hash the diff's paths"
            return out
        changed = [p for p in union if keys[p] != blobs.get(p)]
        read = {p for r in rounds for p in (r.get("read") or [])}
        new = [p for p in changed if p not in read]
        out["paths"] = changed
        if new:
            out["new_paths"] = new
            out["why"] = f"the fixes touch {_and(new)}, which no earlier round read"
        else:
            out["scope"] = "fixes"
            out["why"] = f"the fixes since round {n} touch only paths an earlier round read"
            out["diff"] = _fix_diff(checkout, changed, blobs)
    return out


def record_review_round(root: Path, path: Path) -> None:
    """Record change `path`'s review round in its ship marker (251 R1, R2, R6), for `findings
    --shipping`: a tree that differs only in findings.md is the same round read again, its
    `through` and `answered` brought up to date; any other is the next round, which reads every
    path of the diff, or only its fixes' paths when `fix_scope()` scopes it to them. On a deep diff
    it keeps each path's content as a blob. Never a failure."""
    checkout = checkout_of(path)
    candidates = _round_paths(root, path)
    keys = _content_keys(checkout, candidates) if candidates is not None else None
    if keys is None:
        return
    key = hashlib.sha1(json.dumps(keys, sort_keys=True).encode("utf-8")).hexdigest()
    entries = findings_entries(path)["entries"]
    through = max((_finding_number(e["id"]) or 0 for e in entries), default=0)
    answered = [e["id"] for e in entries if e["disposition"] in ("open", "fix")]
    rounds = review_rounds_of(root, path.name)
    if rounds and rounds[-1].get("key") == key:
        rounds[-1].update(through=through, answered=answered)
    else:
        scope = fix_scope(root, path)
        read = scope["paths"] if scope["scope"] == "fixes" else candidates
        entry = {"round": len(rounds) + 1, "at": datetime.now(UTC).strftime(SHIP_STAMP),
                 "head": _git(checkout, "rev-parse", "HEAD"), "key": key, "through": through,
                 "answered": answered, "read": sorted(read)}  # fmt: skip
        if (_risk_report(root, path) or {}).get("deep"):
            blobs = _content_keys(checkout, candidates, write=True)
            if blobs is not None:
                entry["blobs"] = blobs
        rounds.append(entry)
    _write_ship_marker(root, path.name, "review", rounds)


def _record_round(root: Path, ident: str) -> None:
    """`record_review_round()` for the change `ident` names, once it names exactly one; prints
    nothing, so `findings`' output is the same with `--shipping` or without."""
    with suppress(OSError):
        found = [p for p in change_dirs(root) if names_change(p.name, ident)]
        if len(found) == 1:
            record_review_round(root, found[0])


def question_rounds(rounds: list[dict], entries: list[dict]) -> dict | None:
    """What ship's question needs of the review rounds (R10): the last round's number, and
    whether no finding numbered above the round before's `through` is Important. None with no
    rounds."""
    if not rounds:
        return None
    before = (rounds[-2].get("through") or 0) if len(rounds) > 1 else 0
    raised = [e for e in entries if (_finding_number(e["id"]) or 0) > before]
    return {"round": len(rounds), "no_important": all(e["rank"] != "important" for e in raised)}


def mend_running(rec: dict) -> dict | None:
    """The mend a stopped run is under (233): the record's `mending`
    (`run_records.mending()`) while its stop's way is `mend`, or `reask` (264), whose fresh
    session records its step as a mend, and `now` is before the mend's deadline, else None. Only
    files and their times decide: a `mend` the step record names was written after the stop beside
    it, since every reading writes that record over."""
    stop, mend, now = rec.get("stopped") or {}, rec.get("mending"), rec.get("now")
    if stop.get("way") not in MENDING_WAYS or not mend or not now:
        return None
    # Stamps in one fixed UTC form compare as text.
    return mend if now < mend["deadline"] else None


def land_fix(rec: dict) -> dict | None:
    """The patch round that answers a stopped landing (846 R3), `{state, round, why}`, from fields
    already read: `stage`, `in_flight` (`run_records.landing()`), `land_stop` (with `patched`,
    `run_records.read_land_stop()`), `patch` (`run_records.patch_reading()`), `put_back` and
    `patch_amended`. None while a landing is in flight, whatever its rounds say: it is the
    landing's. With a stop at `test` or `shipped`, the newest vouched round while it is numbered
    above the rounds the stop counted and is running, done or stopped; never when the stop counted
    none (`patched` None, the order unknown). With no stop, on a change a train put back at
    `shipped`, its newest round while running or stopped, or done and not yet amended in
    (`patch_amended` false). Else None. It reads nothing itself."""
    patch, stage, stop = rec.get("patch"), rec.get("stage"), rec.get("land_stop")
    if rec.get("in_flight") or (patch or {}).get("state") not in ("running", "done", "stopped"):
        return None
    fix = {"state": patch["state"], "round": patch["round"], "why": patch.get("why")}
    if stop and stage in ("test", "shipped"):
        patched = stop.get("patched")
        return fix if patched is not None and patch["round"] > patched else None
    if stage == "shipped" and rec.get("put_back"):
        return None if patch["state"] == "done" and rec.get("patch_amended") else fix
    return None


def needs_of(rec: dict) -> list[str]:
    """What a change needs from the person, as short texts, from fields already read: `stage`,
    `id`, `tier`, `problems`, `stopped`, `mending` (`run_records.mending()`), `parked` and
    `now` (a park and the caller's clock, as stamps), `land_stop`, `decision`, `reconsider`,
    `pending`, `assumed`, `ledger_lines`, `reasons`, `refs`, `looks`, `gate` (the hand gate's
    record), `spec_filled`, `shipping` (`shipping_of()`) and `loop_idle` (a train landing in
    flight while no process holds the train's run lock, `train_run_held()`, 401). The one place
    the rules
    live, so the board and `status` can't disagree; it reads nothing itself, the clock included.
    Every problem first, at any stage; then, while a ship by hand is under way (245), nothing
    more but at its question, `answer ship's question`; at `test` or `shipped`, the landing's
    stages, a stopped
    landing (`land_stop`, `run_records.read_land_stop()`), naming the step it stopped after (for
    the stop `train --begin` records for a change it leaves out, `begin` and its first problem,
    commas made `;`, 583), unless a patch round opened since answers it (`land_fix()`, 846 R4),
    or else a train landing whose loop isn't running (`loop_idle`), naming the landing to rerun;
    a closed change nothing more but, with a patch round stopped since a stopped or put-back
    landing, `patch round <k> stopped: <why>`; at `build` a stop (nothing for a `mend`
    stop being mended within the agent's timeout, `mend_running()`, and past it the mend left
    unanswered), or with none a park past its deadline (its supervisor gone before it recorded the
    stop), then each blocking decision; at `test` with an ESCALATE what its ledger and decision
    still hold (a `Reconsider` section until its line is answered, `restart it:
    /sdlc-factory:build NNN` once it is answered with a restart, each current `look` to decide,
    `decide D<n>` as a blocking line is (465 R9, R11), and `gate it green` while a `gate` reason
    has no current green hand gate), or, with no reason and no ledger line at all, or a look
    reason not yet filed, the escalation itself, never when every `D<n>` its reasons name
    (`refs`, `run_records.reading()`) is ticked (471); a Tier 2 at `plan` whose `spec.md` is
    written but whose stage never moved, its approval; and last, at `test` for either decision
    (456 R5): a stopped patch round (`patch`,
    `run_records.patch_reading()`), `patch round <k> stopped: <why>`, and, while no patch round
    runs, the answers the build doesn't follow (`unbuilt`), `build answers D<n>, …`. An open
    finding is never a need (479 R1): it asks nothing, and the landing lists it for the yes."""
    needs = [f"fix: {p}" for p in rec.get("problems") or []]
    stage = rec.get("stage")
    if ship := rec.get("shipping"):
        # Ship has it: whose turn it is is ship's, but for the question it asks the person.
        return needs + (["answer ship's question"] if ship.get("step") == "asking" else [])
    fix = land_fix(rec)
    if stage in ("test", "shipped") and (stop := rec.get("land_stop")):
        said = f"landing stopped at {stop.get('after') or 'a step'}"
        # Begin's stop names no landing step to fix and rerun: its problem says why, and the way on,
        # without a comma, which `status` joins needs with (583).
        if stop.get("after") == run_records.BEGIN_AFTER and stop.get("problems"):
            said += ": " + stop["problems"][0].replace(", ", "; ").replace(",", ";")
        # A patch round opened since answers it (846 R4); a stopped one's need is the round's own.
        if fix is None:
            needs.append(said)
    elif stage in ("test", "shipped") and rec.get("loop_idle"):
        needs.append(f"landing loop not running: rerun /sdlc-factory:land {rec.get('id')}")
    if stage in ("shipped", "dropped"):
        if stage == "shipped" and fix and fix["state"] == "stopped":
            needs.append(f"patch round {fix['round']} stopped: {fix['why']}")
        return needs
    pending = [f"decide {d['id']}" for d in rec.get("pending") or []]
    if stage == "build":
        stop, mend = rec.get("stopped"), rec.get("mending")
        if stop and mend_running(rec):
            pass  # The supervisor is mending it: nothing of the person's yet.
        elif stop and stop.get("way") in MENDING_WAYS and mend and rec.get("now"):
            # A mend started and left past the agent's own timeout: no session is running it.
            needs.append(
                f"stopped: mending the {mend['role']} since {mend['since'][11:16]} with no reply: "
                f"rerun /sdlc-factory:build {rec.get('id')} if no session runs it"
            )
        elif stop:
            way = FACTORY_STOP_NEEDS.get(stop.get("way") or "")
            needs.append(f"stopped: {way or f'read {run_records.STOPPED.as_posix()}'}")
        elif (park := rec.get("parked")) and rec.get("now") and rec["now"] >= park["deadline"]:
            # Stamps in one fixed UTC form compare as text.
            needs.append(f"parked past its deadline: free {park['resource']}")
        needs += pending
    elif stage == "test" and rec.get("decision") == "ESCALATE":
        needs += pending
        if n := len(rec.get("assumed") or []):
            needs.append(f"confirm {n} default" + ("s" if n > 1 else ""))
        if rec.get("reconsider"):
            needs.append("reconsider the approach")
        if rec.get("restart"):
            # The person chose to reconsider the approach (465 R9): a restart, never a patch.
            needs.append(f"restart it: /sdlc-factory:build {rec.get('id')}")
        # A look is the person's choice to make (465 R11), asked in decide as a blocking line is.
        needs += [f"decide {d['id']}" for d in rec.get("looks") or []]
        reasons = rec.get("reasons") or []
        gate = rec.get("gate") or {}
        green = bool(gate.get("current")) and gate.get("verdict") == "PASS"
        if any(r["kind"] == "gate" for r in reasons) and not green:
            needs.append("gate it green")
        unfiled = any(r["kind"] in ("look", "reconsider") and not r.get("filed") for r in reasons)
        # Reasons naming ledger lines the person has all answered leave nothing to read (471).
        refs = rec.get("refs") or []
        answered_refs = bool(refs) and all(r.get("ticked") for r in refs)
        if (not reasons and not rec.get("ledger_lines") and not answered_refs) or unfiled:
            needs.append("read the escalation")
    elif stage == "plan" and rec.get("tier") == 2 and rec.get("spec_filled"):
        needs.append("approve its spec")
    if stage == "test":
        # An answer the build doesn't follow, READY or ESCALATE alike (456 R5): a patch round
        # builds it, so none is the person's while one runs; a stopped one is.
        patch = rec.get("patch") or {}
        if patch.get("state") == "stopped":
            needs.append(f"patch round {patch['round']} stopped: {patch.get('why')}")
        if (unbuilt := rec.get("unbuilt")) and patch.get("state") != "running":
            needs.append("build answers " + ", ".join(u["id"] for u in unbuilt))
    return needs


def run_mode(folder: Path) -> str:
    """How a change is built, as `status`, `status --json` and the board read it (443): `factory`
    while its folder holds a run's `runs/`, else `manual`. The one rule, so the three never
    disagree on what `stalled_of()` and `column()` read."""
    return "factory" if (folder / "runs").is_dir() else "manual"


def stalled_of(rec: dict) -> dict | None:
    """A factory change left idle at a step only its supervisor takes (435 R9), from fields
    already read: `stage`, `mode`, `id`, `owed` (`run_records.owed()`), `live`
    (`busy_held()`), `opened_by`, `autopilot_held` and `now` (the caller's clock, as a stamp).
    `{step, round, since, by, command}` only at `build`, for a factory run whose owed record says
    the step is the supervisor's, with nothing running on it (`live` false, never unknown), past
    `STALL_MINUTES` since the record's `AT:`, and not a change autopilot opened while its loop runs
    (R10); else None. With no owed record (524), a run killed before its first: the step its
    `last_step` names, else `build`, since it was last touched (`touched_ago`, never unknown), and
    never one that recorded a stop or a park (`halted`). It reads nothing itself, the clock
    included."""
    owed = rec.get("owed")
    if rec.get("stage") != "build" or rec.get("mode") != "factory":
        return None
    if owed and owed.get("owed") != "supervisor" or rec.get("live") is not False:
        return None
    if rec.get("opened_by") == "autopilot" and rec.get("autopilot_held"):
        return None
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    try:
        now = datetime.strptime(rec["now"], fmt)
        if not owed:
            if rec.get("halted"):
                return None
            step = rec.get("last_step") or {}
            at = (now - timedelta(seconds=rec["touched_ago"])).strftime(fmt)
            owed = {"next": step.get("step") or "build", "round": step.get("round"), "at": at}
        idle = now - datetime.strptime(owed["at"], fmt)
    except (KeyError, TypeError, ValueError):
        return None
    if idle.total_seconds() <= run_records.STALL_MINUTES * 60:
        return None
    return {"step": owed["next"], "round": owed.get("round"), "since": owed["at"],
            "by": owed.get("by"), "command": f"/sdlc-factory:build {rec.get('id')}"}  # fmt: skip


def waiting_on(rec: dict, open_changes: list[str]) -> list[str]:
    """The numbers on a change's `depends_on` (`rec["depends_on"]`, as ints or text) that name a
    change in `open_changes` (the names of `status`'s open and ready-to-close changes, the dropped
    left out), in order, matched by `names_change()`: what it waits on to land (291). The factory's
    `dep_states()` reads the same, pinned by a shared fixture. It reads nothing itself."""
    me = f"{rec.get('id')}-{rec.get('slug')}"
    found: list[str] = []
    for dep in rec.get("depends_on") or []:
        name = next((n for n in open_changes if names_change(n, str(dep)) and n != me), None)
        number = DIR_RE.match(name).group(1) if name else None
        if number and number not in found:
            found.append(number)
    return found


def held_step(rec: dict) -> str | None:
    """A held change's next step (291), at `plan` or `design`, from `held` and `waits_on`:
    `waits on <ids> to land, then /sdlc-factory:build NNN` while anything does, else the build;
    None for a change not held. With `held_approves` (303 R9), a hold whose yes approved the run:
    `waits on <ids> to land, then builds on its approved run`, then `/sdlc-factory:build NNN
    starts its approved run, with no question`. `status` and the board both name it."""
    if not rec.get("held") or rec.get("stage") not in ("plan", "design"):
        return None
    build = f"/sdlc-factory:build {rec['id']}"
    waits = rec.get("waits_on")
    if rec.get("held_approves"):
        if waits:
            return f"waits on {', '.join(waits)} to land, then builds on its approved run"
        return f"{build} starts its approved run, with no question"
    return f"waits on {', '.join(waits)} to land, then {build}" if waits else build


def decide_step(rec: dict) -> str | None:
    """Where the person answers what an escalation at `test` still needs, from its `needs`: the
    factory's `/sdlc-factory:decide NNN`, while they hold a decision to make (a look's among them,
    465 R11) or defaults to confirm; None otherwise, a finding alone included (479 R4). Status and
    the board both name it."""
    needs = rec.get("needs") or []
    asks = ("decide ", "confirm ")
    if rec.get("stage") != "test" or not any(n.startswith(asks) for n in needs):
        return None
    return f"/sdlc-factory:decide {rec['id']}"


def patching_step(rec: dict) -> str | None:
    """The wait for a patch round under way (456 R5, 516 R16, 519), from `patch`
    (`run_records.patch_reading()`), at `test` or on a change a train put back at `shipped`
    (`put_back`): the factory's step, ahead of the landing it stopped; None with none running.
    `status`'s Landing line and the board's next step both say it."""
    patch, stage = rec.get("patch") or {}, rec.get("stage")
    if patch.get("state") != "running":
        return None
    if not (stage == "test" or stage == "shipped" and rec.get("put_back")):
        return None
    return (
        f"the factory is patching it, in patch round {patch['round']}: wait for it, "
        f"or /sdlc-factory:build {rec['id']} if its session ended"
    )


def answered(rec: dict) -> bool:
    """An escalation the person has answered: an ESCALATE at `test` that needs nothing more, which
    `needs_of()` allows only with a ledger line, a reason or a `D<n>` reason's ticked line (471),
    every line ticked, every gate reason
    cleared by a current green hand gate, and any `Reconsider` section's line answered."""
    # A ship under way holds back the escalation's needs, which answers none of them.
    unshipped = {**rec, "shipping": None}
    return (
        rec.get("stage") == "test" and rec.get("decision") == "ESCALATE" and not needs_of(unshipped)
    )


# The board's columns, by the state of the work, the same for a change built by hand or by the
# factory (`board.html`'s `COLUMNS`, keyed as these): a stage's own column by its `stage:` line, or
# by `seen_stage()` for a change built by hand. `status` prints its sections by them too.
BY_STAGE = {"plan": "planned", "design": "designing", "build": "building", "ready": "ready"}


def column(entry: dict) -> str:
    """The board's column, by the state of the work, checked in this order: Needs you for a file
    that won't read, at any stage, or anything `needs_of()` names (a stop or a blocking decision
    at `build`, an escalation not yet cleared at `test`, a stopped landing, a written spec whose
    stage never moved), since a factory signal counts only at the stage it belongs to; Stalled
    for a factory change idle at a step its supervisor owes (`stalled`, `stalled_of()`, 435);
    Landing for a change being shipped by hand (`shipping`, `shipping_of()`); Building while a
    patch round opened since a stopped or put-back landing runs, and Ready once it is done
    (`land_fix()`, 846 R5, never while a landing is in flight); Landing for a change committed
    and on its way (shipped or dropped and waiting on close, whatever the factory's files still
    say, or a factory landing in flight at `test`, `in_flight` from `run_records.landing()`); Ready
    for a factory change at `test` the approver called READY, or whose escalation is answered,
    and a change built by hand whose review is written or whose gate is green (`seen_stage()`);
    else by how far it has got: Planned, Designing or Building (a
    factory change at `test` with no decision, a restart cut short, or a patch round running, 456,
    too; a factory change at
    `plan` whose spec is under way, `specifying` from `run_records.specifying()`, is
    Designing, its `stage:` line untouched). The one rule: the board and `status` both call it."""
    stage = entry["stage"]
    if entry["problems"] or entry.get("needs"):
        return "needs-you"
    if entry.get("stalled"):
        return "stalled"
    if entry.get("shipping"):
        return "landing"
    # A patch round answering a stopped or put-back landing (846 R5), ahead of the Landing rule,
    # which every `shipped` change meets: `land_fix()` is None while a landing is in flight.
    fix = (land_fix(entry) or {}).get("state")
    if fix in ("running", "done"):
        return "building" if fix == "running" else "ready"
    if stage in ("shipped", "dropped") or entry.get("in_flight"):
        return "landing"
    if stage == "test" and entry["mode"] == "factory":
        # A patch round under way builds the person's answers (456 R5): the factory's, not theirs.
        if (entry.get("patch") or {}).get("state") == "running":
            return "building"
        ready = entry.get("decision") == "READY" or answered(entry)
        return "ready" if ready else "building"
    if stage == "plan" and entry["mode"] == "factory" and entry.get("specifying"):
        return "designing"
    return BY_STAGE.get(entry.get("seen") or stage or "", "needs-you")


def seen_stage(entry: dict, folder: Path, home: Path, trunk: str | None) -> str | None:
    """How far a change built by hand has got, past what its `stage:` says: nothing moves that line
    between `plan` (or a Tier 2's `design`) and `shipped`, so the board and `status` read it.
    `ready` once ship's review has written `findings.md`, or once a gate run by hand passed on the
    build as it stands (`sdlc.py gate`'s record, current), and never while that record is current
    and red; `build` once the change touches a path outside the change folders and the plugin's
    own state, in its branch's commits or, in a worktree of its own, its uncommitted edits. None
    when neither says more, and always for a factory run, whose stage line the factory moves
    itself."""
    stage = entry["stage"]
    # A Tier 2 at `plan` has no spec yet: what it touches isn't its build.
    moving = ("plan", "design", "build") if entry["tier"] == 1 else ("design", "build")
    if entry["mode"] != "manual" or stage not in moving:
        return None
    gate = entry.get("gate") or {}
    red = gate.get("current") and gate.get("verdict") == "FAIL"
    green = gate.get("current") and gate.get("verdict") == "PASS"
    if not red and ((folder / "findings.md").is_file() or green):
        return "ready"
    if stage == "build":
        return None
    own = (f"{work_rel(home)}/", *(f".sdlc/{name}" for name in STATE_FILES))
    paths = touched_paths(entry, folder, home, trunk)
    return "build" if any(not p.startswith(own) for p in paths) else None


def touched_paths(entry: dict, folder: Path, home: Path, trunk: str | None) -> list[str]:
    """Every path the change has touched: what its branch changed against the base branch, and in
    a worktree of its own, its uncommitted edits. Nothing from the branch without a base branch."""
    paths = []
    if trunk:
        span = f"refs/heads/{trunk}...refs/heads/{entry['change']}"
        # `-z`, as `_dirty_paths()` reads them: unquoted, so both compare as the same text.
        out = _git(home, "diff", "-z", "--name-only", "--no-renames", span) or ""
        paths += out.split("\0")
    checkout = checkout_of(folder)
    if checkout.resolve() != home.resolve():
        paths += _dirty_paths(checkout)
    return [p for p in paths if p]


def rebasing_branches(
    root: Path, trees: list[tuple[Path, str]] | None = None, listed=_UNREAD
) -> set[str]:
    """The branches a rebase is stopped on: it detaches the worktree's HEAD, so `worktrees()` no
    longer names them, and `_change_trees()` reads each from the rebase's own record. `trees` is
    that list when the caller already has it, and `listed` `_checkouts()`'s."""
    listed = _checkouts(root) if listed is _UNREAD else listed
    trees = _change_trees(root, listed) if trees is None else trees
    return {b for _, b in trees} - {b for _, b in worktrees(root, listed)}


def _change_base(
    main: Path,
    branch: str,
    rev: str | None = None,
    close: str | None = None,
    said: dict | None = None,
) -> str | None:
    """Where a change starts: where the base branch was when close merged it, as the `Close`
    commit `close` names says on its `Sdlc-Base:` line, or as close keeps it in `BASE_REF` between
    its runs. Before close wrote that, the parent of the commit that first holds its intent, which
    misses any commit the change made before its folder; `rev` is the change's own commit once
    its branch is gone, as retro reads it. One landed through a pull request (527) is counted back
    from its `Close` by its own `commits=`: GitHub may have put it on a newer base than the one its
    `Sdlc-Base:` line names, whose changes aren't its own. None when nothing says. `said` is the
    `Close` commit's trailers as `closed_changes()` parsed them, which spares reading its body
    (672 R15); with None the body is read."""
    if not close:
        said = None
    elif said is None:
        said = metrics.parse_trailers(_git(main, "show", "-s", "--format=%B", close))
    said = said or {}
    via = said.get("landedvia") or {}
    count = via.get("commits") if via.get("way") == "pr" else None
    past = f"{close}~{count + 1}" if isinstance(count, int) else None
    if past and (sha := _git(main, "rev-parse", "--verify", "-q", past)):
        return sha
    for ref in (said.get("base"), BASE_REF + branch):
        if ref and (sha := _git(main, "rev-parse", "--verify", "-q", f"{ref}^{{commit}}")):
            return sha
    added = _git(
        main, "log", "--diff-filter=A", "--format=%H", "--reverse", rev or branch, "--",
        f"{work_rel(main)}/{branch}/intent.md",
    )  # fmt: skip
    if not added:
        return None
    return _git(main, "rev-parse", "--verify", "-q", f"{added.split()[0]}^")


def _own_repo(main: Path) -> bool:
    """Whether the repo being closed is this plugin's own: its main checkout holds the `sdlc`
    manifest and `scripts/sdlc.py`. Read from its files, never guessed from where a script was
    loaded, so a host is never one."""
    try:
        manifest = json.loads((main / ".claude-plugin" / "plugin.json").read_text("utf-8"))
    except (OSError, ValueError):
        return False
    return (
        isinstance(manifest, dict)
        and manifest.get("name") == "sdlc"
        and (main / "scripts" / "sdlc.py").is_file()
    )


def _script_cmd() -> list[str]:
    """How a copy of this script is run, as the skills run it: `uv run --script`, or this
    interpreter where there is no `uv`."""
    uv = shutil.which("uv")
    return [uv, "run", "--quiet", "--script"] if uv else [sys.executable]


def landing_reach(paths: list[str]) -> dict:
    """What a landed change to this plugin asks of the sessions and hosts running it from a clone:
    `scripts` are live in every session at once, and so are the guides, read in place at each
    stage; `skills` and the `agents`, sdlc's and the factory's (by namespaced name), are read
    when a session starts, so need `/reload-plugins`, as does `settings` (the shared
    `.claude/settings.json`, its `enabledPlugins`; a new session for the rest), and `hosts`
    (setup's defaults and templates) need `/sdlc:setup` in each host. Only the kinds the paths
    touch."""
    scripts, skills, agents, hosts, settings = False, set(), set(), [], []
    for path in paths:
        parts = path.split("/")
        if parts[0] in ("scripts", "guide") or parts[:3] == ["plugins", "factory", "scripts"]:
            scripts = True
        elif parts[0] == "skills" and len(parts) > 2:
            skills.add(f"sdlc:{parts[1]}")
        elif parts[:3] == ["plugins", "factory", "skills"] and len(parts) > 4:
            skills.add(f"sdlc-factory:{parts[3]}")
        elif parts[:3] == ["plugins", "factory", "agents"] and path.endswith(".md"):
            agents.add(f"sdlc-factory:{parts[-1].removesuffix('.md')}")
        elif parts[0] == "agents" and len(parts) == 2 and path.endswith(".md"):
            agents.add(f"sdlc:{parts[1].removesuffix('.md')}")
        elif parts[0] in ("defaults", "templates"):
            hosts.append(path)
        elif path == ".claude/settings.json":
            settings.append(path)
    found = {
        "scripts": scripts, "skills": sorted(skills), "agents": sorted(agents),
        "settings": settings, "hosts": sorted(hosts),
    }  # fmt: skip
    return {k: v for k, v in found.items() if v}


# In the plugin's own repo, the commands ship runs from a change's worktree, the ones that write and
# the two whose reading the change may have changed, run the change's own `scripts/` once it edits
# them, so a change to ship or sync runs on its own code before it lands. The handoff comes before
# the arguments are parsed, so a flag only the change knows reaches it. The variable stops a second
# handoff, and set to anything by hand (`off`) skips the first.
OWN_SCRIPT_ENV = "SDLC_OWN_SCRIPT"
OWN_SCRIPT_CMDS = (
    "ship", "drop", "base", "resolve", "sync", "preflight", "findings", "run-cases", "gate",
)  # fmt: skip
OWN_RAN = "the change's own code"


def _own_script(root: Path) -> Path | None:
    """The change's own `scripts/sdlc.py` when this command should run it: in the plugin's own
    repo (`_own_repo()`, read from its files, so never a host), from a change's checkout whose
    branch edits `scripts/` against its merge base with the base branch, when that copy isn't the
    one running. None otherwise, and on any failure: a handoff is never a refusal."""
    try:
        if os.environ.get(OWN_SCRIPT_ENV):
            return None
        if not DIR_RE.match(_git(root, "branch", "--show-current") or ""):
            return None
        if not _own_repo(main_root(root)):
            return None
        trunk = load_config(main_root(root))[0]["git"]["base"]
        base = _git(root, "merge-base", trunk, "HEAD") if trunk else None
        if base is None:
            return None
        edited = _git(root, "diff", "--quiet", base, "--", "scripts") is None or bool(
            _git(root, "ls-files", "--others", "--exclude-standard", "--", "scripts")
        )
        script = root / "scripts" / "sdlc.py"
        running = (PLUGIN_DIR / "scripts" / "sdlc.py").resolve()
        return script if edited and script.is_file() and script.resolve() != running else None
    except Exception:
        return None


def _run_own(script: Path, argv: list[str]) -> int | None:
    """Run this command again as the change's own script, and give its output, saying so, and its
    exit code as this one's. None when that script crashed before it could answer (a traceback,
    or a failure with nothing said in the script's own voice: no stdout and no `⚠` line, as when
    `uv` can't start it), so the caller runs the command itself and the stage is never blocked by
    a half-built script. A refusal it prints, a `⚠` on stderr as ship's are, is its answer, never
    retried here with code that may not know to refuse."""
    made = subprocess.run(
        [*_script_cmd(), str(script), *argv],
        capture_output=True,
        encoding="utf-8",
        env={**host_env(), OWN_SCRIPT_ENV: "ran"},
    )
    voiced = made.stdout.strip() or any(
        ln.lstrip().startswith("⚠") for ln in made.stderr.splitlines()
    )
    if "Traceback (most recent call last)" in made.stderr or (made.returncode != 0 and not voiced):
        said = [ln for ln in made.stderr.splitlines() if ln.strip()]
        why = said[-1].strip() if said else f"exited {made.returncode}"
        print(
            f"⚠  the change's own {script} didn't run ({why}); running this copy instead",
            file=sys.stderr,
        )
        return None
    try:
        out = json.loads(made.stdout)
    except ValueError:
        out = None
    if isinstance(out, dict):
        out.setdefault("ran", OWN_RAN)
        print(json.dumps(out, indent=2, ensure_ascii=False))
    else:
        print(made.stdout, end="")
        # `preflight --question` prints ship's question, asked as printed: nothing after it.
        said = sys.stderr if argv[:1] == ["preflight"] else sys.stdout
        print(f"  ran {OWN_RAN}: {script}", file=said)
    print(made.stderr, end="", file=sys.stderr)
    return made.returncode


# ---------------------------------------------------------------- trackers
#
# Close mirrors a landed change's folder to a tracker before it removes the folder from main. A
# tracker is a module in scripts/trackers/ (`Tracker`, made by `make(home, cfg)`), loaded by path
# only when `archive.target` names it: with `none`, no tracker code runs at all. Core renders
# what the tracker shows; the tracker never reads .sdlc/, the change folder included.

# GitHub refuses an issue body or comment over 65,536 characters; this leaves room for the header.
ISSUE_LIMIT = 65_000
_TRACKERS: dict[str, object] = {}


def tracker(home: Path, cfg: dict):
    """The tracker `archive.target` names, or None for `none` (or a name with no module). By path,
    not import: `uv run --script` and the tests put different directories on sys.path."""
    target = cfg["archive"]["target"]
    if target == "none" or target not in ARCHIVE_TARGETS:
        return None
    return _tracker_module(target).make(home, cfg)


def _tracker_module(name: str):
    """`scripts/trackers/<name>.py`, loaded by path once."""
    mod = _TRACKERS.get(name)
    if mod is None:
        spec = importlib.util.spec_from_file_location(
            f"sdlc_tracker_{name}", TRACKER_DIR / f"{name}.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _TRACKERS[name] = mod
    return mod


def archive_unavailable(home: Path, cfg: dict) -> str | None:
    """Why close can't archive here, or None when it can. Reads no network."""
    target = cfg["archive"]["target"]
    if target == "none":
        return "archive.target is none"
    if target not in ARCHIVE_TARGETS:
        return f"archive.target {target!r} isn't one of {'|'.join(ARCHIVE_TARGETS)}"
    return tracker(home, cfg).unavailable()


def _history_highest(home: Path) -> int:
    """The highest id a `Close` or `Drop` commit names on any branch, to seed a missing counter
    offline; 0 with none, or outside git. Numbering calls it only when the counter is missing;
    `pr-check` counts it among the numbers history used (595)."""
    subjects = _git(home, "log", "--all", "--format=%s") or ""
    ids = [
        _number(m.group(1))
        for line in subjects.splitlines()
        if (m := re.match(rf"(?:{CLOSE_PREFIX}|{DROP_PREFIX})(\d{{3,}}-\S+)$", line))
    ]
    return max(ids, default=0)


# The issue's placeholders. A host template (`.sdlc/templates/issue.md`) may use any of them; the
# marker line is the script's, above the template, so no template can lose it.
ISSUE_FIELDS = (
    "title", "name", "tier", "stage", "impact", "branch", "commit", "depends_on", "updated",
    "problem", "outcome", "artifacts",
)  # fmt: skip
ARTIFACT_ORDER = {
    "intent.md": 0, "spec.md": 1, "plan.md": 2, "notes.md": 3, "checks.md": 4, "findings.md": 5,
}  # fmt: skip
HEADING_RE = re.compile(r"^(#{1,6}) ")


def _body_of(text: str) -> str:
    """An artifact without its frontmatter: the issue's table holds what that says."""
    if text.startswith("---\n") and (end := text.find("\n---", 4)) != -1:
        return text[end + 4 :].lstrip("\n")
    return text


def _section(text: str, heading: str) -> str:
    """The prose under `## heading` in an artifact, up to the next `## `; empty when absent."""
    out: list[str] = []
    inside = fenced = False
    for line in text.splitlines():
        if FENCE_RE.match(line):
            fenced = not fenced
        if not fenced and line.startswith("## "):
            if inside:
                break
            inside = line[3:].strip().lower() == heading.lower()
            continue
        if inside:
            out.append(line)
    return "\n".join(out).strip()


BULLET_RE = re.compile(r"^- \*\*(.+?)\*\*")


def doc_units(text: str) -> list[tuple[str, str]]:
    """A doc's body cut into (key, text) blocks that run, in order, to the next block: what
    setup's drift compares one at a time. A block starts at a heading of level 2 to 4 or at a
    `- **lead**` bullet, outside code fences; what comes before the first is the preamble (`#`,
    the title and its note). A key is the path of headings above it, a bullet's ending with its
    lead, so two sections' `### Examples` stay apart. The blocks joined with newlines are the
    body again, which is what lets a refresh rewrite one and keep the rest as written."""
    units: list[tuple[str, list[str]]] = [("#", [])]
    path: list[tuple[int, str]] = []
    fenced = False
    for line in _body_of(text).splitlines():
        if FENCE_RE.match(line):
            fenced = not fenced
        elif not fenced and (m := HEADING_RE.match(line)) and 2 <= len(m.group(1)) <= 4:
            depth = len(m.group(1))
            path = [p for p in path if p[0] < depth] + [(depth, line.strip())]
            units.append((" > ".join(h for _, h in path), [line]))
            continue
        elif not fenced and (b := BULLET_RE.match(line)):
            where = " > ".join(h for _, h in path)
            units.append(((f"{where} > " if where else "") + f"- **{b.group(1)}**", [line]))
            continue
        units[-1][1].append(line)
    # A key met again (two `### Examples` under one section, a lead used twice) is numbered, so
    # every block is compared, and rewritten, on its own.
    seen: Counter[str] = Counter()
    out = []
    for key, lines in units:
        seen[key] += 1
        out.append((key if seen[key] == 1 else f"{key} ({seen[key]})", "\n".join(lines)))
    return out if out[0][1].strip() else out[1:]


def unit_hash(text: str) -> str:
    """A block's hash, blind to trailing spaces and to how many blank lines separate things, so
    reflowing a doc's whitespace isn't drift."""
    lines = [line.rstrip() for line in text.strip("\n").splitlines()]
    squeezed = re.sub(r"\n{3,}", "\n\n", "\n".join(lines))
    return "sha256:" + hashlib.sha256(squeezed.encode("utf-8")).hexdigest()[:16]


def _artifact_block(name: str, text: str) -> str:
    """One artifact as a collapsed section: its `# ` title dropped (the issue's title holds it),
    its headings demoted two levels so they sit under the issue's own, code fences untouched."""
    lines: list[str] = []
    sections: list[str] = []
    fenced = titled = False
    for line in _body_of(text).splitlines():
        if FENCE_RE.match(line):
            fenced = not fenced
        elif not fenced and (m := HEADING_RE.match(line)):
            if len(m.group(1)) == 1 and not titled:
                titled = True
                continue
            if len(m.group(1)) == 2:
                sections.append(line[3:].strip())
            line = "#" * min(len(m.group(1)) + 2, 6) + line[len(m.group(1)) :]
        lines.append(line)
    summary = f"<b>{name}</b>" + (f" — {' · '.join(sections)}" if sections else "")
    return (
        f"<details>\n<summary>{summary}</summary>\n\n{chr(10).join(lines).strip()}\n\n</details>\n"
    )


# The line after a dropped change's marker on its issue (590 R13): how far it got and the proposed
# intents it opened, what a drop made with no commit keeps nowhere else. Core's, never the
# template's, so a host's `issue.md` can't lose it.
DROP_LINE_RE = re.compile(r"^<!-- sdlc:dropped reached=(\S+) proposed=(\S+) -->\s*$")
PROPOSED_ID_RE = re.compile(r"^I\d+$")


def drop_line(rec: dict, intent: str) -> str | None:
    """A dropped change's line for its issue, from its intent's `dropped_at:` (one of `REACHED`,
    else `unknown`) and the `I<n>` ids on its `proposed:`; None for any other change."""
    if rec.get("stage") != "dropped":
        return None
    reached = (frontmatter_list(intent, "dropped_at") or [""])[0]
    reached = reached if reached in REACHED else "unknown"
    proposed = [p for p in rec.get("proposed") or [] if PROPOSED_ID_RE.match(str(p))]
    return f"<!-- sdlc:dropped reached={reached} proposed={','.join(proposed) or '-'} -->"


def issue_drop(issue: dict) -> dict | None:
    """A change dropped with no commit, as retro counts one (590 R14), from its closed issue
    (the tracker's `dropped_issues()`): None unless it was closed as not planned and its body's
    first line is a change's marker. Its `tier` from its `tier: N` label, `created`,
    `drop_date`, `drop_at` and `days_open` from its times, `dropped_at` and `proposed` from
    `drop_line()`'s line (`unknown` and [] without it, every value checked again), the `reason`
    under its intent's `Dropped`, in the body or the comment it overflowed to, that comment read
    only from an `OWNER`, `MEMBER` or `COLLABORATOR` (its `association`), and no `metrics` or
    `sha`: what those hold lives on a `Drop` commit. Issue text is untrusted: nothing else is
    read from it."""
    if str(issue.get("stateReason") or "").upper() != "NOT_PLANNED":
        return None
    lines = (issue.get("body") or "").replace("\r\n", "\n").split("\n")
    m = re.match(r"^<!-- sdlc:(\S+) -->\s*$", lines[0])
    if not m or not DIR_RE.match(m.group(1)):
        return None
    name = m.group(1)
    said = DROP_LINE_RE.match(lines[1]) if len(lines) > 1 else None
    reached = said.group(1) if said and said.group(1) in REACHED else "unknown"
    proposed = [p for p in (said.group(2) if said else "").split(",") if PROPOSED_ID_RE.match(p)]
    tiers = [lb.get("name", "")[len("tier: "):] for lb in issue.get("labels") or []
             if str(lb.get("name", "")).startswith("tier: ")]  # fmt: skip
    created = str(issue.get("createdAt") or "")[:10]
    drop_at = str(issue.get("closedAt") or "")
    # Only a trusted author's comment (`register_github.TRUSTED`): anyone can comment on an
    # issue, and copy a marker with it (590 patch R1).
    texts = [issue.get("body") or "", *(
        c.get("body") or "" for c in issue.get("comments") or []
        if c.get("association") in register_github.TRUSTED
        and (c.get("body") or "").startswith(f"<!-- sdlc:{name}:intent.md -->")
    )]  # fmt: skip
    m = DIR_RE.match(name)
    return {
        "id": m.group(1), "slug": m.group(2), "name": name,
        "title": TITLE_ID_RE.sub("", str(issue.get("title") or "")),
        "tier": int(tiers[0]) if tiers and tiers[0].isdigit() else None,
        "created": created, "drop_date": drop_at[:10], "drop_at": drop_at,
        "days_open": _days_between(created, drop_at[:10]),
        "dropped_at": reached, "proposed": proposed,
        "reason": next((r for t in texts if (r := _dropped_reason(t))), ""),
        "metrics": None, "sha": None, "drop_sha": None, "source": "issue", "problems": [],
        "impact": "", "idea": "", "ideas": [], "fixes": [], "reworks": [],
    }  # fmt: skip


def _dropped_reason(text: str) -> str:
    """The first paragraph under the `Dropped` heading of the `intent.md` block an issue's text
    holds (`_artifact_block()` demotes it to `####`), or ""."""
    inside, block, out = False, False, []
    for line in text.splitlines():
        if "<b>intent.md</b>" in line:
            block = True
        elif block and line.strip() == "</details>":
            break
        elif block and HEADING_RE.match(line):
            if inside:
                break
            inside = line.lstrip("#").strip() == DROPPED
        elif inside and line.strip():
            out.append(line.strip())
        elif inside and out:
            break
    return " ".join(out)


def render_issue(
    home: Path, folder: Path, rec: dict, branch: str | None, sha: str | None
) -> tuple[str, str, list[str]] | str:
    """(marker, body, comments): the change as its issue shows it, from the issue template, a
    dropped change's `drop_line()` right after its marker. The
    artifacts stay in the body, in order, while it fits; the rest become one comment each, headed
    with a marker of their own so a rerun can tell what it posted. Why not, when one alone is too
    long for any of them."""
    name = folder.name
    marker = f"<!-- sdlc:{name} -->"
    files = sorted(folder.glob("*.md"), key=lambda p: (ARTIFACT_ORDER.get(p.name, 9), p.name))
    texts = {p.name: p.read_text(encoding="utf-8") for p in files}
    dropped = drop_line(rec, texts.get("intent.md", ""))
    lead = f"{marker}\n{dropped}" if dropped else marker
    blocks = [(n, _artifact_block(n, t)) for n, t in texts.items()]
    intent = _body_of(texts.get("intent.md", ""))
    template = template_path(home, "issue.md")[0].read_text(encoding="utf-8")
    values = {
        "title": rec["title"] or name,
        "name": name,
        "tier": str(rec["tier"] or "?"),
        "stage": rec["stage"] or "?",
        "impact": rec["impact"] or "—",
        "branch": branch or name,
        "commit": f"`{sha}`" if sha else "—",
        "depends_on": ", ".join(f"{n:03d}" for n in rec.get("depends_on", [])) or "—",
        "updated": rec["updated"] or "?",
        "problem": _section(intent, "Problem") or "—",
        "outcome": _section(intent, "Outcome") or "—",
    }

    def fill(shown: list[tuple[str, str]], rest: list[str]) -> str:
        artifacts = "\n".join(b for _, b in shown)
        if rest:
            listed = ", ".join(f"`{n}`" for n in rest)
            artifacts += f"\n*Too long for this body, posted as comments at close: {listed}.*\n"
        body = template
        for key, value in {**values, "artifacts": artifacts}.items():
            body = body.replace("{{" + key + "}}", value)
        return f"{lead}\n{body}"

    keep = len(blocks)
    while keep and len(fill(blocks[:keep], [n for n, _ in blocks[keep:]])) > ISSUE_LIMIT:
        keep -= 1
    body = fill(blocks[:keep], [n for n, _ in blocks[keep:]])
    comments = [f"<!-- sdlc:{name}:{n} -->\n{b}" for n, b in blocks[keep:]]
    if any(len(p) > ISSUE_LIMIT for p in (body, *comments)):
        return f"an artifact is over GitHub's {ISSUE_LIMIT} characters; archive it by hand"
    return marker, body, comments


def closes_texts(name: str) -> dict[str, str]:
    """What the tracker posts on an issue a change's `closes:` line names: as it closes it where
    no push will (`fixed`), as it sends it back to triage when the change is dropped, and when the
    issue left the line with nothing else recording it (`withdrawn`, `withdraw_issues()`)."""
    return {
        "fixed": f"Fixed by {name}.",
        "dropped": f"{name} was dropped; this issue is open for triage again.",
        "withdrawn": f"{name} no longer takes this issue on; it is open for triage again.",
    }


def _tracker_change(home: Path, folder: Path, sha: str | None = None) -> dict:
    """What a tracker is handed about a change: its record, the checkout its folder is in, and
    the issue rendered from it. `sha` defaults to that checkout's HEAD."""
    rec = load_change(folder, home)
    branch = _git(folder, "branch", "--show-current") or folder.name
    sha = sha or _git(folder, "rev-parse", "--short", "HEAD")
    m = DIR_RE.match(folder.name)
    cfg = load_config(home)[0]
    change = {
        **rec,
        "name": folder.name,
        "id": m.group(1),
        "slug": m.group(2),
        "folder": folder,
        "sha": sha,
        "branch": branch,
        # The branch the change lands on, which a tracker compares with the repo's default.
        "base": cfg["git"]["base"],
        "marker": f"<!-- sdlc:{folder.name} -->",
        # The title the issue carries: the intent's heading without its id, as `new` opened it.
        "issue_title": TITLE_ID_RE.sub("", rec["title"]) or None,
        "body": "",
        "comments": [],
        "error": None,
        # The labels a tracker may set or remove: an impact's old name too, which nothing sets any
        # more, so the next sync takes that label off.
        "vocabulary": {
            "tier": list(TIER_ARTIFACTS),
            "stage": STAGES,
            "impact": [*IMPACTS, *run_records.IMPACT_WAS],
        },
        # The issue fields the project doc turns on, as the intent sets them; a tracker mirrors
        # these exactly and never reads or writes one that isn't here.
        "fields": {name: rec["fields"].get(name, []) for name in project_doc(home, cfg)[0]},
        # What the tracker posts on each issue the change's `closes:` line names, as it closes
        # them or, for a dropped change, sends them back to triage. Fixed text, the core's.
        "texts": closes_texts(folder.name),
    }
    parts = render_issue(home, folder, rec, branch, sha)
    if isinstance(parts, str):
        change["error"] = parts
    else:
        change["marker"], change["body"], change["comments"] = parts
    on_issues = register_of(home) is register_github
    if on_issues:
        # 585 R8: on an issue someone filed, the tracker rewrites only the text above this line.
        change["keep_from"] = register_github.FILED_MARK
    # A dropped change whose issue is a seed's (558 R13): the body the issue goes back to, which
    # the tracker sets in place of closing it.
    if rec["stage"] == "dropped" and on_issues:
        number = int(m.group(1))
        if found := register_github.seed_of(home, number):
            change["seed_body"] = register_github.return_body(home, number, *found)
    return change


# ---------------------------------------------------------------- where a number comes from


def state_path(home: Path, name: str) -> Path:
    """A file of the plugin's own state, as main has it: `.sdlc/<name>` in the main checkout,
    committed with the repo, in git or out of it."""
    return main_root(home) / ".sdlc" / name


def _write_state(where: Path, name: str, value: str) -> None:
    """Write `.sdlc/<name>` in the checkout `where`. Replaced, not rewritten in place, so a crash
    mid-write can't leave half a number. The temp file is always made new: what a tree already
    holds at its path may be a symlink a pushed branch committed (`checkout`), and writing through
    one would overwrite whatever it names."""
    path = where / ".sdlc" / name
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.unlink(missing_ok=True)
    with open(tmp, "x", encoding="utf-8", newline="\n") as f:
        f.write(value)
    os.replace(tmp, path)


def ids_mode(home: Path, cfg: dict) -> str:
    """`github` or `local`: where the next change's number comes from. GitHub's issue when the
    tracker numbers changes (`archive.target = "github"`), else the counter. Never a fallback
    from one to the other when GitHub is down: two schemes in one repo hand out a number twice."""
    target = cfg["archive"]["target"]
    numbers = target in ARCHIVE_TARGETS and target != "none" and tracker(home, cfg).numbers
    return "github" if numbers else "local"


def _read_text(path: Path) -> str | None:
    try:
        return path.read_text(encoding="utf-8").strip()
    except OSError:
        return None


# ---------------------------------------------------------------- release
#
# The release loop runs after a batch of closed changes, from the main checkout. History is the
# source: every `Close NNN-slug` commit since the current version's tag names a change, and the
# commit before it, the change's own, holds the intent.md whose `impact:` ship settled. `release`
# bumps the version files, commits and tags, undoable until pushed; `publish` pushes and runs the
# host's command. Close and release push too when `git.push` names them, behind their questions.

# One `version` line per version file: JSON's `"version": "1.2.0",`, TOML's `version = "1.2.0"`
# or Python's `__version__ = "1.2.0"`. Not `target-version = ...` or `my__version__ = ...`: the
# key must open the line.
VERSION_RE = re.compile(
    r'^([ \t]*(?:"?version"?|__version__)[ \t]*[:=][ \t]*")([^"\n]+)(".*)$', re.M
)
SEMVER_RE = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")
# Seconds before `release.after_bump` or `release.prepare` is stopped: a lock refresh or a build
# may resolve over the network.
AFTER_BUMP_TIMEOUT = 600
# Where release keeps what `release.prepare` printed, on the tag, for publish's approval to show:
# a ref of its own, since publish reads its `sdlc` note for the word `published`. Its last lines.
PREPARED_REF = "sdlc-prepared"
PREPARED_LINES = 40
PREPARED_CHARS = 4000


def _host_command(
    rel: dict, key: str, version: str, tag: str, name: str | None = None
) -> tuple[str | None, str | None]:
    """`release.<key>` (or a unit's) with `{version}` and `{tag}` filled in, and `{name}` for a
    named unit, shell-quoted, and None; or None and why, when the text holds a brace that isn't
    one of them (`${VAR}`, `{ …; }`), which `format()` would raise on."""
    fields = {"version": shlex.quote(version), "tag": shlex.quote(tag)}
    if name:
        fields["name"] = shlex.quote(name)
    try:
        return rel[key].format(**fields), None
    except (KeyError, IndexError, ValueError):
        if name:
            return None, (
                f"release.unit {name}: {key} may hold only {{version}}, {{tag}} and {{name}}: "
                "write a brace the shell needs as {{ or }}"
            )
        return None, (
            f"release.{key} may hold only {{version}} and {{tag}}: write a brace the shell needs "
            "as {{ or }}"
        )


def _read_bytes(path: Path) -> bytes | None:
    try:
        return path.read_bytes()
    except OSError:
        return None


def _tail(text: str) -> str:
    """The end of a host command's output, as much as an approval can show."""
    kept = "\n".join(text.rstrip().splitlines()[-PREPARED_LINES:])
    return kept[-PREPARED_CHARS:]


# The parts the changes can add up to, lowest first, so the index is the rank: a `breaking` change
# counts as a `minor`, `none` is listed in a release but never bumps it, and a major version is
# only ever the one a person names (`--version`).
BUMPS = ("patch", "minor")
CLOSE_PREFIX = "Close "
# A dropped change's record on main: a merge that keeps main's tree (`_drop_record`).
DROP_PREFIX = "Drop "
# The commits setup and uninstall make on the base branch: setup's by `setup-commit` behind its
# yes (436), uninstall's by hand, as its skill words it. A
# subject ending in a space is a prefix (refresh names the plugin's version after it). The
# retrospective reads them as the plugin's own commits, never a workaround (`_workarounds()`).
SETUP_SUBJECTS = (
    "Set the repo up for the sdlc plugin",
    "Refresh the sdlc setup for ",
    "Remove the sdlc plugin's setup",
)
# Where a change starts, as close keeps it: the base branch's tip before the merge, in a ref of
# its own between close's runs (so a rerun after the fast-forward still knows it), then as a
# trailer on the `Close` commit, the ref going with the branch.
BASE_REF = "refs/sdlc/base/"
BASE_KEY = "Sdlc-Base"
# An intent's H1 is `# NNN — Title`; the notes carry the id once, in their own column.
TITLE_ID_RE = re.compile(r"^\d{3,}\s*[—–-]\s*")
# An intent's Outcome line saying what should change for users if it works: `**Moves O1:** …`.
MOVES_RE = re.compile(r"\*\*Moves (O\d+(?:,\s*O\d+)*):\*\*\s*(.+)")


def _semver(version: str) -> tuple[int, int, int]:
    m = SEMVER_RE.match(version)
    if not m:
        raise ValueError(version)
    return (int(m.group(1)), int(m.group(2)), int(m.group(3)))


def read_versions(
    home: Path, cfg: dict, files: list[str] | None = None, label: str = "release.version_files"
) -> tuple[str | None, list[str]]:
    """The version the configured files agree on, or None and why not: `release.version_files`,
    or a unit's `files`, named as `label`. Read as bytes, so a file's line endings are what
    `write_version` writes back."""
    found: dict[str, str] = {}
    problems: list[str] = []
    for rel in cfg["release"]["version_files"] if files is None else files:
        path = home / rel
        if not path.is_file():
            problems.append(f"{label}: {rel} doesn't exist")
            continue
        hits = VERSION_RE.findall(path.read_bytes().decode("utf-8"))
        if len(hits) != 1:
            problems.append(f"{rel}: {len(hits)} version lines, expected exactly one")
            continue
        found[rel] = hits[0][1]
    if len(set(found.values())) > 1:
        problems.append(
            "the version files disagree: " + ", ".join(f"{k} has {v}" for k, v in found.items())
        )
    elif found and not problems:
        version = next(iter(found.values()))
        if SEMVER_RE.match(version):
            return version, []
        problems.append(f"version {version!r} isn't X.Y.Z")
    return None, problems


def write_version(text: str, version: str) -> str:
    """`text` with its one version line's value replaced and every other byte as it was. Not a
    parse-and-dump round trip, which would reorder and reformat the file: `stamp_shipped`'s rule."""
    return VERSION_RE.sub(lambda m: m.group(1) + version + m.group(3), text, count=1)


# What one `[[shim]]` in `release.deprecations` holds: the first three always, `test` when a
# compatibility test covers it, so the test goes with the shim.
SHIM_KEYS = ("name", "remove_in", "where", "test", "unit")
SHIM_REQUIRED = SHIM_KEYS[:3]
# How `status` names each kind of shim `unreleased()` lists, in the order it prints them.
SHIM_STATES = {"overdue": " is overdue", "due": "", "unversioned": " (no version to compare)"}


def deprecations(home: Path, cfg: dict) -> dict:
    """The shims the host keeps, and what's wrong with its registry. Never raises: a bad entry is
    a problem naming it, and is left out of `shims`. `remove_in` must be a quoted X.Y.Z, so TOML
    can't read `1.10` as the number 1.1."""
    rel = cfg["release"]["deprecations"]
    out: dict = {"path": rel, "exists": False, "shims": [], "problems": []}
    path = home / rel
    if not path.is_file():
        return out
    out["exists"] = True
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (tomllib.TOMLDecodeError, UnicodeDecodeError) as e:
        out["problems"].append(f"{rel} won't parse: {e}")
        return out
    entries = data.get("shim", [])
    units = [u["name"] for u in named_units(cfg)]
    if set(data) - {"shim"} or not isinstance(entries, list):
        out["problems"].append(f"{rel} may hold only [[shim]] tables")
        return out
    seen: set[str] = set()
    for n, entry in enumerate(entries, 1):
        if not isinstance(entry, dict):
            out["problems"].append(f"{rel}: shim {n} isn't a table")
            continue
        label = f"shim {n}" + (f" ({entry['name']})" if isinstance(entry.get("name"), str) else "")
        wrong = [f"{k} is missing" for k in SHIM_REQUIRED if k not in entry]
        wrong += [f"{k} isn't a key a shim has" for k in entry if k not in SHIM_KEYS]
        for k in SHIM_KEYS:
            if k in entry and not isinstance(entry[k], str):
                wrong.append(f"{k} must be a " + ("quoted X.Y.Z" if k == "remove_in" else "string"))
        if isinstance(entry.get("remove_in"), str) and not SEMVER_RE.match(entry["remove_in"]):
            wrong.append(f"remove_in {entry['remove_in']!r} isn't X.Y.Z")
        if isinstance(entry.get("name"), str) and entry["name"] in seen:
            wrong.append("its name is used twice")
        # In a repo with units, each shim names the unit whose version removes it (R12).
        if units and "unit" not in entry:
            wrong.append(f"unit is missing: name one of {', '.join(units)}")
        elif units and isinstance(entry["unit"], str) and entry["unit"] not in units:
            wrong.append(f"unit {entry['unit']!r} isn't a release unit")
        elif not units and "unit" in entry:
            wrong.append("unit is set, but the repo has no [[release.unit]]")
        if wrong:
            out["problems"] += [f"{rel}: {label}: {w}" for w in dict.fromkeys(wrong)]
            continue
        seen.add(entry["name"])
        out["shims"].append({k: entry.get(k) for k in SHIM_KEYS})
    return out


def shims_due(shims: list[dict], current: str | None, nxt: str | None) -> tuple[list, list]:
    """(overdue, due): the shims a version already released still carries, `remove_in` at or
    below `current`, and those the next release, `nxt`, would carry."""
    overdue = [s for s in shims if current and not _older(current, s["remove_in"])]
    due = [s for s in shims if s not in overdue and nxt and not _older(nxt, s["remove_in"])]
    return overdue, due


def next_version(version: str, impacts: list[str]) -> tuple[str | None, str | None]:
    """(the part bumped, the new version) for these impacts; (None, None) when none counts. Never
    a major version, whatever the impacts: that one is a person's decision (546)."""
    counted = [part for i in impacts if (part := "minor" if i == "breaking" else i) in BUMPS]
    if not counted:
        return None, None
    part = max(counted, key=BUMPS.index)
    major, minor, patch = _semver(version)
    if part == "minor":
        return part, f"{major}.{minor + 1}.0"
    return part, f"{major}.{minor}.{patch + 1}"


def _change_record(name: str, text: str | None, sha: str, closed: bool, read: bool = True) -> dict:
    """One landed change from its intent.md's text: id, slug, title, tier, impact and created, the
    sha of the change's own commit, and under `problems` what's wrong with it. With `read` off,
    only what its name says."""
    m = DIR_RE.match(name)
    rec: dict = {"id": m.group(1), "slug": m.group(2), "name": name, "title": "", "tier": None}
    rec.update(impact="", created="", idea="", problem="", sha=sha, closed=closed, problems=[])
    rec["ideas"] = []
    rec.update(serves=None, moves=[], reworks=[], fixes=[], origin=None, proposed=[])
    if not read:
        return rec
    try:
        post = frontmatter.loads(text) if text is not None else None
    except Exception:
        post = None
    if post is None:
        rec["problems"].append(f"{name}: its commit {sha} has no readable intent.md")
        return rec
    rec["tier"] = post.get("tier")
    rec["impact"] = run_records.impact_now(str(post.get("impact") or ""))
    rec["created"] = str(post.get("created") or "")
    rec["ideas"] = intent_ideas(text or "")
    rec["idea"] = (rec["ideas"] or [""])[0]
    rec["reworks"] = reworks(text or "")
    rec["fixes"] = frontmatter_list(text or "", "fixes") or []
    rec["proposed"] = frontmatter_list(text or "", "proposed") or []
    # Never inferred: only a valid line says where the finding came from.
    origin = frontmatter_list(text or "", "origin") or []
    rec["origin"] = origin[0] if len(origin) == 1 and origin[0] in ORIGINS else None
    for line in (post.content or "").splitlines():
        if line.startswith("# "):
            rec["title"] = TITLE_ID_RE.sub("", line[2:].strip())
            break
    rec["problem"] = first_paragraph(post.content or "", "Problem")
    rec["serves"] = serves_of(text or "")
    rec["moves"] = [
        {"ids": re.split(r",\s*", m[1]), "text": m[2].strip()}
        for m in MOVES_RE.finditer(_section(post.content or "", "Outcome"))
    ]
    if str(post.get("stage") or "") == "dropped":
        # As text: how far it got, and why it stopped. It never settles an impact.
        rec["dropped_at"] = (frontmatter_list(text, "dropped_at") or [""])[0] or "unknown"
        rec["reason"] = first_paragraph(post.content or "", DROPPED)
        return rec
    if rec["impact"] not in IMPACTS:
        rec["problems"].append(
            f"{name}: impact must be one of {'|'.join(IMPACTS)}, got {rec['impact']!r} in {sha}"
        )
    return rec


def closed_changes(
    home: Path, since: str | None, trunk: str | None, read: bool = True
) -> list[dict]:
    """Every change closed on the base branch `trunk` after `since` (all of it when None), oldest
    first, from history alone: each `Close NNN-slug` commit on the base's first-parent line names
    one, and its parent, the change's own commit, holds the intent. First parent only: close
    fast-forwards, and a pull request merges by rebase (527), so the base's own line is every
    change in order. `read=False` skips the intents, for a count. Each record adds the `Close`
    commit's sha and date (`close_sha`, `close_date`), and `measured_at`, its author date, when
    close counted the numbers on it: the same moment as a local landing, and the proposal's, not
    GitHub's merge, for one through a pull request; `sha` is the change's own commit. The release
    loop reads it from the last tag, the retrospective from its own boundary. No base branch, no
    changes. With `read`, the walk's own log carries each commit's body (`_walk()`), and every
    intent is read in one batch (672 R13)."""
    if not trunk:
        return []
    span = f"{since}..{trunk}" if since else trunk
    commits, bodies = _walk(home, span, read)
    closes = []
    for close_sha, parent, close_date, close_at, measured_at, subject, full, parents in commits:
        name = subject[len(CLOSE_PREFIX) :].strip() if subject.startswith(CLOSE_PREFIX) else ""
        if DIR_RE.match(name) and parent:
            closes.append((name, close_sha, parent, close_date, close_at, measured_at, full,
                           parents))  # fmt: skip
    texts: dict[str, str | None] = {}
    if read:
        texts = _blobs(home, [f"{c[1]}^:{work_rel(home)}/{c[0]}/intent.md" for c in closes])
        # A first parent `since` cut is the only one the walk didn't hold.
        cut = [p[0] for *_, p in closes if len(p) == 1 and p[0] not in bodies]
        bodies.update(_bodies(home, cut))
    found = []
    for name, close_sha, parent, close_date, close_at, measured_at, full, parents in closes:
        text = texts.get(f"{close_sha}^:{work_rel(home)}/{name}/intent.md")
        rec = _change_record(name, text, parent, closed=True, read=read)
        # What close measured, on its own commit, and what ship's review found and who
        # landed it (a factory landing's `Sdlc-Landed`), on the change's: all trailers.
        rec["metrics"] = rec["findings"] = rec["landed"] = None
        if read:
            rec["metrics"] = metrics.parse_trailers(bodies.get(full))
            # A `%p` naming two parents is no revision `show` reads: no body, as before.
            own = metrics.parse_trailers(bodies.get(parents[0]) if len(parents) == 1 else None)
            rec["findings"] = (own or {}).get("findings")
            if landed := (own or {}).get("landed"):
                was = {k: landed[k] for k in ("impact", "proposed") if k in landed}
                now = {k: run_records.impact_now(v) for k, v in was.items()}
                rec["landed"] = {**landed, **now}
        found.append(
            {
                **rec,
                "close_sha": close_sha,
                "close_date": close_date,
                "close_at": close_at,
                "measured_at": measured_at,
            }
        )
    return found


# The fields `closed_changes()` reads of each commit on the walk; with `read`, `_walk()` adds the
# full id, the full parents and the body after them.
WALK_FORMAT = "%h%x00%p%x00%cs%x00%cI%x00%aI%x00%s"


def _walk(home: Path, span: str, read: bool) -> tuple[list[tuple], dict[str, str]]:
    """The base branch's first-parent line over `span`, oldest first: each commit's `%h`, `%p`,
    `%cs`, `%cI`, `%aI` and `%s`, its full id and its full parents as a list; and with `read`,
    every commit's body by its full id, stripped as `_git()` strips one. Without `read`, the one
    `log` the walk always ran, by line; with it, one `log -z`, each field and each commit ended
    by NUL, which no body can hold."""
    if not read:
        log = _git(home, "log", "--first-parent", "--reverse", f"--format={WALK_FORMAT}", span)
        rows = [(line.split("\x00") + [""] * 5)[:6] for line in (log or "").splitlines()]
        return [(*r, "", []) for r in rows], {}
    fmt = f"--format={WALK_FORMAT}%x00%H%x00%P%x00%B"
    log = _git(home, "log", "--first-parent", "--reverse", "-z", fmt, span) or ""
    fields = log.split("\x00")
    commits, bodies = [], {}
    for at in range(0, len(fields) - 8, 9):
        *shown, full, parents, body = fields[at : at + 9]
        commits.append((*shown, full, parents.split()))
        bodies[full] = body.strip()
    return commits, bodies


def _bodies(home: Path, shas: list[str]) -> dict[str, str]:
    """Each commit's body by its full id, read in one `show -s` for all of `shas`."""
    if not shas:
        return {}
    shown = _git(home, "show", "-s", "-z", "--format=%H%x00%B", *dict.fromkeys(shas)) or ""
    fields = shown.split("\x00")
    return {fields[i]: fields[i + 1].strip() for i in range(0, len(fields) - 1, 2)}


def dropped_changes(home: Path, since: str | None, trunk: str | None) -> list[dict]:
    """Every change dropped on the base branch `trunk` after `since` (all of it when None), oldest
    first: each `Drop NNN-slug` commit on the base's first-parent line names one, and its second
    parent, the branch's tip, holds the intent with `dropped_at:` and the reason. Never counted by
    a release, which reads only `Close` commits. Each record adds `drop_sha`, `drop_date`,
    `drop_at` (its commit time) and `days_open`."""
    if not trunk:
        return []
    span = f"{since}..{trunk}" if since else trunk
    fmt = "--format=%h%x00%P%x00%cs%x00%cI%x00%s"
    log = _git(home, "log", "--first-parent", "--reverse", fmt, span) or ""
    found = []
    for line in log.splitlines():
        drop_sha, parents, drop_date, drop_at, subject = (line.split("\x00") + [""] * 4)[:5]
        name = subject[len(DROP_PREFIX) :].strip() if subject.startswith(DROP_PREFIX) else ""
        tip = parents.split()[1:2]
        if DIR_RE.match(name) and tip:
            text = _git(home, "show", f"{drop_sha}^2:{work_rel(home)}/{name}/intent.md")
            rec = _change_record(name, text, tip[0][:7], closed=False)
            rec.update(drop_sha=drop_sha, drop_date=drop_date, drop_at=drop_at)
            rec["days_open"] = _days_between(rec["created"], drop_date)
            # What close measured before it recorded the drop, as on a `Close` commit.
            rec["metrics"] = metrics.parse_trailers(
                _git(home, "show", "-s", "--format=%B", drop_sha)
            )
            found.append(rec)
    return found


def _release_tag(rel: dict, version: str) -> tuple[str | None, str | None]:
    """The tag `release.tag` (or a unit's `tag`) names for `version`, or why it can't: a host's
    template is input, and bad input is reported rather than raised. `{name}` is filled for a
    named unit alone: the implicit one, and `[release]` itself, hold only `{version}`."""
    name = rel.get("name")
    try:
        if name:
            return rel["tag"].format(version=version, name=name), None
        return rel["tag"].format(version=version), None
    except (KeyError, IndexError, ValueError):
        if name:
            why = f"release.unit {name}: tag {rel['tag']!r} may hold only {{version}} and {{name}}"
            return None, why
        return None, f"release.tag {rel['tag']!r} may hold only {{version}}"


def _adoption_commit(home: Path) -> str | None:
    """The commit that first added `.sdlc/config.toml`: where the repo took the plugin up. The
    oldest add, `log`'s last line, since `-1 --reverse` limits before it reverses."""
    out = _git(home, "log", "--diff-filter=A", "--format=%h", "--", f"{HOST_DIR}/config.toml")
    return out.splitlines()[-1] if out else None


def change_paths(home: Path, rec: dict) -> list[str]:
    """The paths a landed change's diff touches, which say the release units it belongs to (R4):
    from where it started (`_change_base()`) to its own commit, or, with no start, its own commit
    alone, as retro reads its rows. From git alone, never its frontmatter."""
    base = _change_base(home, rec["name"], rec["sha"], rec.get("close_sha"), rec.get("metrics"))
    if base:
        out = _git(home, "diff", "--name-only", "--no-renames", "-z", base, rec["sha"])
    else:
        out = _git(
            home, "diff-tree", "--root", "--no-commit-id", "--name-only", "--no-renames", "-r",
            "-z", rec["sha"],
        )  # fmt: skip
    return [p for p in (out or "").split("\0") if p]


def _landed(home: Path, since: str | None, trunk: str | None, read: bool) -> list[dict]:
    """Every change closed on the base branch after `since`, then every change landed on it but
    not closed: a close that stopped after its merge leaves the change's folder on main, shipped,
    so it is in this release, though not yet closed. Its sha is the commit that shipped it."""
    changes = closed_changes(home, since, trunk, read)
    base = work_dir(home)
    landed = sorted(base.iterdir(), key=lambda p: _number(p.name)) if base.is_dir() else []
    for folder in landed:
        intent = f"{work_rel(home)}/{folder.name}/intent.md"
        if DIR_RE.match(folder.name) and _shipped(folder) and _git(home, "ls-files", intent):
            sha = _git(home, "log", "-1", "--format=%h", "--", intent) or "?"
            text = (folder / "intent.md").read_text(encoding="utf-8")
            changes.append(_change_record(folder.name, text, sha, False, read))
    return changes


def _unit_head(home: Path, cfg: dict, unit: dict) -> dict:
    """One release unit's version, its tag, its boundary (`since`) when the tag exists, else the
    `missing` tag and the command that would make it, and what's wrong reading them."""
    out: dict = {"version": None, "tag": None, "since": None, "missing": None, "configure": None}
    out["problems"] = []
    files = unit["version_files"]
    if not files:
        # A named unit with no version files is one of `unit_problems()` already.
        out["configure"] = "release.version_files" if unit["name"] is None else None
        return out
    label = f"release.unit {unit['name']}: version_files" if unit["name"] else None
    version, problems = read_versions(home, cfg, files, label or "release.version_files")
    out["problems"] += problems
    if not version:
        return out
    out["version"] = version
    tag, problem = _release_tag(unit, version)
    out["tag"] = tag
    if problem:
        out["problems"].append(problem)
    elif _git(home, "rev-parse", "-q", "--verify", f"refs/tags/{tag}") is not None:
        out["since"] = tag
    else:
        last = _git(home, "log", "-1", "--format=%h", "--", *files)
        adopt = _adoption_commit(home)
        at = last or adopt or "<the commit that released it>"
        # A version older than the plugin's adoption would take every change closed since into
        # the first release: tag where the repo took the plugin up instead.
        later = last and adopt and last != adopt
        if later and _git_err(home, "merge-base", "--is-ancestor", last, adopt) is None:
            at = adopt
        out["missing"] = {"tag": tag, "hint": f'git tag -a {tag} -m "{tag}" {at}'}
    return out


def _unit_plan(out: dict, changes: list[dict], rel: dict, shims: list[dict]) -> None:
    """Fill a unit's `bump`, `next`, `nothing`, `due` and `deprecations` from its changes and its
    shims: `next` only when nothing stands in the way of a release."""
    if out["version"] and not out["missing"] and not out["problems"]:
        out["bump"], out["next"] = next_version(out["version"], [c["impact"] for c in changes])
        out["nothing"] = out["next"] is None
        if out["next"]:
            out["due"] = release_due(changes, rel, date.today())
    overdue, due = shims_due(shims, out["version"], out["next"])
    unversioned = [] if out["version"] else shims
    out["deprecations"] = {"overdue": overdue, "due": due, "unversioned": unversioned}


def _open_change_names(home: Path) -> list[str]:
    """The folder names of the open changes, `analyze()`'s `open` by its rule (502 R16): every
    change folder (`change_dirs()`) but one whose `intent.md` says `stage: shipped` or `dropped`,
    so a stage that can't be read (no intent, frontmatter that won't parse, no or an unknown
    stage) counts as open. Read from the folders alone, never the register, which release never
    reads. The frontmatter is parsed as `load_change()` parses it, so the two can't part."""
    names = []
    for path in change_dirs(home):
        try:
            stage = str(frontmatter.load(path / "intent.md").get("stage") or "")
        except Exception:  # no intent, or frontmatter that won't parse: no stage read
            stage = ""
        if stage not in ("shipped", "dropped"):
            names.append(path.name)
    return names


def unreleased(home: Path, cfg: dict, open_ids: list[str] | None = None, read: bool = True) -> dict:
    """Every change landed on main since the current version's tag, from history, with the bump
    they add up to. Read-only. `next` is set only when nothing stands in the way of a release.
    `open_ids`, when the caller has them (`status`), saves reading the changes twice; without
    them, the open changes come from the change folders alone (`_open_change_names()`), never
    through `analyze()`, which reads the register; `read=False` lists without reading intents,
    which is all `status` needs while nothing is configured.

    In a repo with `[[release.unit]]`, the same for each unit under `units`, from the changes
    whose diff touches its paths since its own tag, and the changes that touch none under
    `untouched`; the top level keeps `changes`, `open` and the problems every unit shares."""
    rel = cfg["release"]
    out: dict = {
        "version": None,
        "tag": None,
        "since": None,
        "changes": [],
        "open": [],
        "problems": [],
        "missing": None,
        "configure": None,
        "bump": None,
        "next": None,
        "nothing": False,
        "due": None,
    }
    trunk = cfg["git"]["base"]
    if open_ids is None:
        open_ids = _open_change_names(home)
    # A bad registry blocks the bump the way a bad intent does: release can't tell what is due.
    reg = deprecations(home, cfg)
    units = named_units(cfg)
    if not units:
        head = _unit_head(home, cfg, release_units(cfg)[0])
        out.update(head)
        if not trunk:
            out["problems"].append(trunk_refusal(home, trunk, cfg["git"]["base_source"]))
        out["changes"] = _landed(home, out["since"], trunk, read)
        for rec in out["changes"]:
            out["problems"] += rec.pop("problems")
        out["open"] = open_ids
        out["problems"] += reg["problems"]
        _unit_plan(out, out["changes"], rel, reg["shims"])
        return out

    based = [trunk_refusal(home, trunk, cfg["git"]["base_source"])] if not trunk else []
    shared = based + unit_problems(cfg)
    shared += reg["problems"]
    heads = [_unit_head(home, cfg, u) | {"name": u["name"], "paths": u["paths"]} for u in units]
    sinces = [h["since"] for h in heads]
    # One walk, from the oldest boundary: the tag every other unit's tag follows. A unit with no
    # tag has no boundary, so the walk takes the whole history, and `missing` refuses that unit.
    oldest = _git(home, "merge-base", "--octopus", *sinces) if all(sinces) else None
    walk = _landed(home, oldest, trunk, read)
    entries = []
    for head, unit in zip(heads, units, strict=True):
        entry = {"name": unit["name"], **{k: v for k, v in head.items() if k != "name"}}
        entry.update(changes=[], bump=None, next=None, nothing=False, due=None)
        entry["problems"] = head["problems"] + shared
        entries.append(entry)
    listed, untouched = [], []
    for rec in walk:
        problems = rec.pop("problems")
        paths = change_paths(home, rec)
        rec["units"] = []
        touched = False
        for entry in entries:
            if not risk_paths(paths, entry["paths"]):
                continue
            touched = True
            # Its tag already holds the change: released, on this unit's line.
            at = rec.get("close_sha") or rec["sha"]
            held = (
                entry["since"]
                and _git_err(home, "merge-base", "--is-ancestor", at, entry["since"]) is None
            )
            if not held:
                rec["units"].append(entry["name"])
                entry["changes"].append(rec)
                entry["problems"] += problems
        if not touched:
            untouched.append(rec)
        elif rec["units"]:
            listed.append(rec)
    for entry in entries:
        entry["problems"] = list(dict.fromkeys(entry["problems"]))
        shims = [s for s in reg["shims"] if s.get("unit") == entry["name"]]
        _unit_plan(entry, entry["changes"], rel, shims)
    out.update(changes=listed + untouched, open=open_ids, problems=shared)
    out["deprecations"] = {
        kind: [s for e in entries for s in e["deprecations"][kind]] for kind in SHIM_STATES
    }
    out["units"], out["untouched"] = entries, untouched
    return out


def release_due(changes: list[dict], rel: dict, today: date) -> dict:
    """Whether the unreleased batch is big or old enough that `status` recommends releasing it:
    any `breaking`, `due_after_changes` changes of impact minor or higher, or the oldest close
    `due_after_days` old. A change landed but not closed has no close date and no age. Never
    refuses anything: `/sdlc:release` runs whenever a person chooses."""
    counted = [c for c in changes if c.get("impact") in ("breaking", "minor")]
    dates = sorted(c["close_date"] for c in changes if c.get("close_date"))
    oldest = _days_between(dates[0], today.isoformat()) if dates else None
    n, days = rel["due_after_changes"], rel["due_after_days"]
    why = []
    breaking = [c["id"] for c in changes if c.get("impact") == "breaking"]
    if breaking:
        why.append(f"breaking change {', '.join(breaking)}")
    if n and len(counted) >= n:
        why.append(f"{len(counted)} changes of minor impact or higher")
    if days and oldest is not None and oldest >= days:
        why.append(f"the oldest closed {oldest}d ago")
    return {"due": bool(why), "why": why, "minor": len(counted), "oldest": oldest}


# The notes' headings, there only when a change is `breaking`. Bold, not `###`: `git tag -a -m`
# strips each line opening with `#`, and `gh release create --notes-from-tag` reads that message.
BREAKING_HEAD = "**Breaking changes**"
OTHER_HEAD = "**Other changes**"


def release_note(c: dict, github: bool) -> str:
    """A change's one line: its number, title and impact, and its issue when GitHub numbers it."""
    line = f"- {c['id']} {c['title'] or c['slug']} ({c['impact']})"
    return line + (f" #{int(c['id'])}" if github else "")


def _notes(breaking: list[str], others: list[str]) -> str:
    """The notes of these lines: the breaking ones first, each group under its heading, or the
    plain list with none breaking."""
    if not breaking:
        return "\n".join(others)
    groups = ((BREAKING_HEAD, breaking), (OTHER_HEAD, others))
    return "\n\n".join(f"{head}\n\n" + "\n".join(lines) for head, lines in groups if lines)


def release_notes(changes: list[dict], github: bool) -> str:
    """One line per change (`release_note()`), the breaking ones first (`_notes()`)."""
    return late_notes("", [{"impact": c["impact"], "note": release_note(c, github)}
                           for c in changes])  # fmt: skip


def late_notes(notes: str, late: list[dict]) -> str:
    """`notes` with each `late` change's `note` added to its group: a `breaking` one's under the
    one breaking heading, any other's after everything else. Notes with no heading are all other
    changes, as are those a release before 546 made."""
    breaking: list[str] = []
    others: list[str] = []
    into = others
    for line in notes.splitlines():
        if line in (BREAKING_HEAD, OTHER_HEAD):
            into = breaking if line == BREAKING_HEAD else others
        elif line:
            into.append(line)
    for c in late:
        (breaking if c["impact"] == "breaking" else others).append(c["note"])
    return _notes(breaking, others)


# The line a host's changelog marks where releases go with: each new section goes right after it.
CHANGELOG_MARKER = "<!-- sdlc:releases -->"


def changelog_section(home: Path, version: str, notes: str, today: str) -> str:
    """This release's changelog section, from the changelog template (the host's, else the
    plugin's), ending in one newline. Filled by `str.replace`, so a brace in a note is text, and
    `{{notes}}` last, so a placeholder a note holds stays as written."""
    text = template_path(home, "changelog.md")[0].read_text(encoding="utf-8")
    text = text.replace("{{version}}", version).replace("{{date}}", today)
    return text.replace("{{notes}}", notes).rstrip("\r\n") + "\n"


def with_changelog(text: str, section: str) -> str:
    """`text` with this release's section added: right after the first `CHANGELOG_MARKER` line
    when there is one, every byte above it kept; else on top, under its `# ` title when it has
    one."""
    lines = text.splitlines(keepends=True)
    at = next((i for i, line in enumerate(lines) if line.strip() == CHANGELOG_MARKER), None)
    if at is not None:
        head = "".join(lines[: at + 1])
        head += "" if head.endswith("\n") else "\n"
        rest = lines[at + 1 :]
        while rest and not rest[0].strip():
            rest.pop(0)
        return f"{head}\n{section}" + (f"\n{''.join(rest)}" if rest else "")
    first, _, rest = text.partition("\n")
    if first.startswith("# "):
        rest = rest.lstrip("\n")
        return f"{first}\n\n{section}" + (f"\n{rest}" if rest else "")
    return section + (f"\n{text}" if text else "")


def _git_err(root: Path, *args: str) -> str | None:
    """None when the git command succeeds, else what it said: never empty, since a hook can fail
    a command without a word."""
    made = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", errors="replace",
        env=git_env(),
    )  # fmt: skip
    if made.returncode == 0:
        return None
    return made.stderr.strip() or made.stdout.strip() or f"exited {made.returncode}"


def _release_refusals(root: Path, home: Path, cfg: dict) -> list[str]:
    """Where a release step may run: the main checkout, on the base branch, with nothing
    uncommitted."""
    refusals = []
    if root.resolve() != home.resolve():
        refusals.append(f"run it from the main checkout ({home}), not a change's worktree")
    trunk = cfg["git"]["base"]
    if why := trunk_refusal(home, trunk, cfg["git"]["base_source"]):
        refusals.append(why)
    elif _git(home, "branch", "--show-current") != trunk:
        refusals.append(f"the main checkout ({home}) isn't on {trunk}")
    if _git(home, "status", "--porcelain", "--untracked-files=no") not in ("", None):
        refusals.append(f"the main checkout ({home}) has uncommitted changes")
    return refusals


def _release_pull_refusals(pull: dict, cfg: dict) -> list[str]:
    """What the remote's base refuses of a local release (685), from `closing.landing_pull()`'s
    reading: a base diverged from the remote's, one the pull left behind, a remote that can't be
    read where release would push to it, and a base the run's pull just moved, which stops the
    run, since the plan its yes approved no longer describes the base. `--check`'s `behind` is
    shown, never refused: it is the run that pulls."""
    state, trunk, remote = pull["state"], pull["branch"], pull["remote"]
    kept = "Nothing was released"
    if state == "diverged":
        return [
            f"{pull['why']}. {kept}: publish {trunk}'s own commits (/sdlc:publish) if {remote} "
            f"takes them, or set them aside, then release again"
        ]
    if state == "left":
        command = f": {pull['command']}" if pull["command"] else ""
        left = f"{trunk} is behind {remote}'s, and the pull left it"
        return [f"{left}: {pull['why']}{command}. {kept}"]
    if state == "unreadable" and "release" in cfg["git"]["push"]:
        return [f"{pull['why']}. release pushes {trunk} there, so it releases once it can be read. "
                f"{kept}"]  # fmt: skip
    if state == "pulled":
        return [
            f"{trunk} was brought up to {remote}'s ({pull['commits']} commit(s)), and nothing was "
            "released: run /sdlc:release again, so its plan includes the commits brought in"
        ]
    return []


def _others(home: Path, *flags: str) -> set[str] | None:
    """The files git doesn't track, by path from the repo root, the ignored ones too without
    `--exclude-standard`; None when git can't say. Read while a release's files stand edited, so a
    name that isn't UTF-8 is read as `_git_paths()` reads it, where `_git()` would raise (543), and
    matches the release's own names, read the same way (593)."""
    made = _git_paths(home, "ls-files", "--others", *flags, "-z")
    return None if made is None else set(made)


def _untracked(home: Path) -> set[str]:
    """The untracked files git doesn't ignore, by path from the repo root."""
    return _others(home, "--exclude-standard") or set()


def _put_back(home: Path, paths: list[str]) -> None:
    """Put these paths back as HEAD has them: unstaged, and their HEAD text checked out. A path
    HEAD lacks is left untracked, never deleted, and kept out of the checkout, whose whole
    pathspec git refuses over one path it can't match. Each name goes back to git as the bytes it
    was read as, and git's own words about one, which may hold them raw, never raise (593)."""
    if not paths:
        return
    _git_err(home, "--literal-pathspecs", "reset", "-q", "HEAD", "--", *paths)
    listed = ("--literal-pathspecs", "ls-tree", "-r", "--name-only", "-z", "HEAD", "--", *paths)
    if known := _git_paths(home, *listed):
        _git_err(home, "--literal-pathspecs", "checkout", "-q", "--", *known)


def _lean(records: list[dict], metrics: bool) -> list[dict]:
    """Each change as printed: without the `metrics` its `Close` commit's trailers hold, which no
    skill reads one change at a time, unless `metrics` asks for them. Only what is printed loses
    them: every aggregate is built from the full records first."""
    return records if metrics else [{k: v for k, v in r.items() if k != "metrics"} for r in records]


def cmd_unreleased(root: Path, metrics: bool = False) -> int:
    """The changes since the last release, as JSON, each one's measured numbers only with
    `metrics`, and with a release waiting on its pull request, `in_flight`, what `status` says of
    it: once merged and not finished, its version has no tag, which `missing` alone would have a
    person make by hand (534). Writes nothing."""
    home = main_root(root)
    cfg, _, parsed = load_config(home)
    out = unreleased(home, cfg)
    out["changes"] = _lean(out["changes"], metrics)
    if said := release_said(home, cfg["git"]["base"]):
        out["in_flight"] = said
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0 if parsed else 1


METRICS_HELP = "each change's measured numbers too, from its Close commit's trailers"


@command(
    "unreleased",
    "the changes landed since the last release tag, as JSON; writes nothing",
    arg("--metrics", action="store_true", help=METRICS_HELP),
)
def cli_unreleased(root: Path, home: Path, args) -> int:
    return cmd_unreleased(root, args.metrics)


def _release_cases(home: Path) -> dict | None:
    """What release's question says of this plugin's own skills' cases: the last full run, the
    Claude Code version now, and every full run. Advice, never a refusal; None in a host, whose
    `[cases]` keeps no full runs (313 R7)."""
    cases = _cases_report(home, None)
    if not cases["available"] or cases.get("source") == "host":
        return None
    return {"last_full": cases["last_full"], "claude": _claude_version(),
            "full_history": cases["full_history"]}  # fmt: skip


def _plan_unit(
    home: Path, unit: dict, entry: dict, version: str | None, shims: list[dict], github: bool
) -> tuple[dict | None, list[str]]:
    """One unit's part of a release: its pick (version, next, tag, notes and its commands as they
    will run) and what refuses it. `entry` is its part of `unreleased()`: the whole of it for the
    implicit unit."""
    refusals: list[str] = []
    if entry["configure"]:
        refusals.append(
            "set release.version_files in .sdlc/config.toml: the files that hold the version"
        )
    if entry["missing"]:
        refusals.append(
            f"no tag {entry['missing']['tag']} for the current version, so the release has no "
            f"boundary. Tag the commit that released it: {entry['missing']['hint']}"
        )
    refusals += entry["problems"]
    new = entry["next"]
    if version is not None:
        if not SEMVER_RE.match(version):
            refusals.append(f"--version {version!r} isn't X.Y.Z")
        elif entry["version"] and _semver(version) <= _semver(entry["version"]):
            refusals.append(f"--version {version} isn't greater than {entry['version']}")
        elif not entry["changes"]:
            refusals.append(
                f"nothing has landed since {entry['since']}: there is nothing to release"
            )
        else:
            new = version
    elif entry["nothing"]:
        refusals.append(
            f"nothing to release: no change since {entry['since']} has an impact other than none"
        )
    # Against the version this release cuts, so a --version past a shim's remove_in is caught too.
    if new:
        overdue, due = shims_due(shims, entry["version"], new)
        for s in overdue + due:
            test = f"; its test: {s['test']}" if s["test"] else ""
            refusals.append(
                f"shim {s['name']} is due by {new}: remove it first ({s['where']}{test})"
            )
    if not new or refusals:
        return None, refusals
    tag, _ = _release_tag(unit, new)  # a bad template is already one of `problems`
    if tag and _git(home, "rev-parse", "-q", "--verify", f"refs/tags/{tag}") is not None:
        refusals.append(f"tag {tag} already exists")
    pick: dict = {"unit": unit, "name": unit["name"], "version": entry["version"], "next": new}
    pick.update(bump=entry["bump"] if version is None else None, tag=tag)
    pick.update(changes=entry["changes"], notes=release_notes(entry["changes"], github))
    for key in ("after_bump", "prepare"):
        if unit[key]:
            pick[key], problem = _host_command(unit, key, new, tag, unit["name"])
            if problem:
                refusals.append(problem)
    return pick, refusals


def _pick_units(
    home: Path, cfg: dict, u: dict, unit: str | None, version: str | None, github: bool
) -> tuple[list[dict], list[str], list[str]]:
    """The units a release with units makes, its refusals, each prefixed with its unit's name,
    and the units it leaves out and why (`held`): the one `--unit` names, else every unit with
    something to release. A unit held by its own problem is said, never a refusal of the others
    (R5); only when no unit is left is the release refused."""
    entries = {e["name"]: e for e in u["units"]}
    units = {x["name"]: x for x in named_units(cfg)}
    shims = deprecations(home, cfg)["shims"]
    refusals = list(u["problems"])
    if unit is not None and unit not in entries:
        return [], [f"no release unit {unit}: the units are {', '.join(entries)}"], []
    if unit is None and version is not None:
        refusals.append("--version needs --unit: name the one unit it versions")
    picks, held = [], []
    for name in [unit] if unit is not None else list(entries):
        entry = entries[name]
        own = {**entry, "problems": [p for p in entry["problems"] if p not in u["problems"]]}
        if unit is None and not own["next"] and not refusals:
            # Left out: said in `held`, so the person sees each unit the release passes over.
            _, why = _plan_unit(home, units[name], own, None, [], github)
            held.append(f"{name}: {'; '.join(why) or 'nothing to release'}")
            continue
        mine = [s for s in shims if s.get("unit") == name]
        pick, why = _plan_unit(home, units[name], own, version, mine, github)
        refusals += [f"{name}: {w}" for w in why]
        if pick:
            picks.append(pick)
    if not picks and not refusals:
        refusals.append("nothing to release: " + " / ".join(held))
    return picks, refusals, held


class _Release:
    """What a release's two endings share: the units it makes (`picks`, each with its version, tag,
    notes and commands) and the report every step writes into. `holders` is where each pick's
    `prepared` and `note_error` go: the report itself for the implicit unit, as before units, else
    the unit's own entry under `units`."""

    def __init__(
        self, home: Path, cfg: dict, picks: list[dict], report: dict, holders: list[dict]
    ) -> None:
        self.home, self.cfg, self.picks, self.report = home, cfg, picks, report
        self.holders = holders
        self.created: list[str] = []  # files its edits wrote that weren't there
        self.strays: set[str] = set()  # what was untracked as the first `after_bump` ran
        self.bumped = False  # whether an `after_bump` has run
        self.proposed = False  # whether it goes through a pull request, off this checkout
        self.here: set[str] | None = None  # for such a one, `strays` with what git ignored too

    @property
    def subject(self) -> str:
        """The release commit's: `Release X.Y.Z`, or `Release <name> <v>, …` with units."""
        named = [f"{p['name']} {p['next']}" if p["name"] else p["next"] for p in self.picks]
        return "Release " + ", ".join(named)


def next_major(home: Path, cfg: dict) -> dict | None:
    """The direction doc's *Next major release*, `{path, text}` as written, which release's person
    sees beside the version proposed (546): a fact, never compared with the batch. None with no doc
    that reads, or a section that is absent, empty or still the template's prompt."""
    try:
        text = _section(_direction_text(home, cfg), "Next major release")
    except (OSError, ValueError):
        return None
    if not text or re.fullmatch(r"<[^<>]+>", text):
        return None
    return {"path": cfg["docs"]["direction"], "text": text}


def _release_plan(
    home: Path, cfg: dict, refused: list[str], version: str | None, unit: str | None, metrics: bool
) -> _Release:
    """What a release would make, its report's `refusals` holding why it can't, `refused` first:
    read-only. The plan is shown with a refusal found only once it was made (its tag exists, a
    command's brace), and not with one found before."""
    named = named_units(cfg)
    u = unreleased(home, cfg)
    github = ids_mode(home, cfg) == "github"
    refusals = list(refused)
    held: list[str] = []
    early = list(refusals)
    if named:
        picks, said, held = _pick_units(home, cfg, u, unit, version, github)
        refusals += said
    else:
        if unit is not None:
            refusals.append("--unit needs [[release.unit]] in .sdlc/config.toml")
        implicit = release_units(cfg)[0]
        pick, said = _plan_unit(
            home, implicit, u, version, deprecations(home, cfg)["shims"], github
        )
        refusals += said
        picks = [pick] if pick else []
        early += [r for r in said if pick is None]
    # Every picked unit's version files, then the changelogs, each once; the implicit unit's
    # even when refused, as before units.
    shown = picks if named else [{"unit": release_units(cfg)[0]}]
    files = list(dict.fromkeys(f for p in shown for f in p["unit"]["version_files"]))
    files += list(dict.fromkeys(p["unit"]["changelog"] for p in shown if p["unit"]["changelog"]))
    changes: list[dict] = []
    for p in picks:
        changes += [c for c in p["changes"] if c not in changes]
    report: dict = {
        "version": u["version"],
        "next": None,
        "tag": None,
        "files": files,
        "changes": _lean(changes if named else u["changes"], metrics),
        "notes": "",
        "next_major": next_major(home, cfg),
        "refusals": refusals,
        "done": [],
        "skipped": [],
        "undo": None,
    }
    holders = [report] * len(picks)
    if named:
        report["units"] = holders = [_unit_entry(p) for p in picks]
        report["held"] = held
        report["untouched"] = [c["name"] for c in u["untouched"]]
    if picks and not (refusals if named else early):
        tags = [p["tag"] for p in picks]
        report["undo"] = f"git tag -d {' '.join(tags)} && git reset --keep HEAD~1"
        if named:
            report["notes"] = "\n\n".join(f"{p['name']} {p['next']}:\n{p['notes']}" for p in picks)
        else:
            (p,) = picks
            report.update(next=p["next"], tag=p["tag"], notes=p["notes"])
            report.update({k: p[k] for k in ("after_bump", "prepare") if k in p})
        if any("after_bump" in p for p in picks):
            report["untracked"] = []
        report["push"] = closing._push_plan(home, cfg, "release")
    return _Release(home, cfg, picks, report, holders)


def _unit_entry(p: dict) -> dict:
    """One picked unit as the report's `units` shows it."""
    entry = {k: p[k] for k in ("name", "version", "next", "bump", "tag")}
    log = p["unit"]["changelog"]
    entry["files"] = [*p["unit"]["version_files"], *([log] if log else [])]
    entry["changes"] = [c["name"] for c in p["changes"]]
    entry["notes"] = p["notes"]
    entry.update({k: p[k] for k in ("after_bump", "prepare") if k in p})
    return entry


# ------------------------------------------------ the steps that edit files, for either ending


def _step_label(p: dict, step: str) -> str:
    return f"{p['name']}: {step}" if p["name"] else step


def _release_edits(rel: _Release) -> list[tuple[str, object]]:
    """The steps that leave the release's files as its commit holds them, each its name and a call
    that returns why it failed, or None: the version files, the changelogs, `after_bump`, then
    `prepare`. The two that run a host's command put everything back when they fail."""
    logs: dict[str, list[dict]] = {}
    for p in rel.picks:
        if p["unit"]["changelog"]:
            logs.setdefault(p["unit"]["changelog"], []).append(p)
    pairs = list(zip(rel.picks, rel.holders, strict=True))
    return [
        *((_step_label(p, "version files"), partial(_bump_files, rel, p)) for p in rel.picks),
        *(("changelog", partial(_add_section, rel, f, mine)) for f, mine in logs.items()),
        *((_step_label(p, "after bump"), partial(_after_bump, rel, p))
          for p in rel.picks if "after_bump" in p),
        *((_step_label(p, "prepare"), partial(_prepare, rel, p, h))
          for p, h in pairs if "prepare" in p),
    ]  # fmt: skip


def _bump_files(rel: _Release, p: dict) -> None:
    for rel_path in p["unit"]["version_files"]:
        path = rel.home / rel_path
        text = path.read_bytes().decode("utf-8")
        path.write_bytes(write_version(text, p["next"]).encode("utf-8"))


def _add_section(rel: _Release, rel_path: str, mine: list[dict]) -> str | None:
    """Add this release's section to one changelog: why it couldn't, or None. Several units naming
    one file each get their own, named `<name> <version>`, in config order from the top: each goes
    right after the marker, so the last is first. A file that can't be read or written puts the
    release's files back, as `_after_bump()` does, and a missing folder is said, never made. Only
    a path that wasn't there is listed as created, so a folder is never removed."""
    shared = sum(1 for x in release_units(rel.cfg) if x["changelog"] == rel_path) > 1
    path = rel.home / rel_path
    if path.is_dir():
        _restore_release(rel)
        return f"{rel_path} is a folder, not a file: name the changelog's file"
    try:
        if not path.exists():
            rel.created.append(rel_path)
        text = path.read_bytes().decode("utf-8") if path.is_file() else "# Changelog\n"
        today = date.today().isoformat()
        for p in reversed(mine):
            heading = f"{p['name']} {p['next']}" if shared and p["name"] else p["next"]
            text = with_changelog(text, changelog_section(rel.home, heading, p["notes"], today))
        path.write_bytes(text.encode())
    except OSError as e:
        why = f"{rel_path} couldn't be read or written: {e.strerror or e}"
    except UnicodeDecodeError:
        why = f"{rel_path} isn't UTF-8 text"
    else:
        return None
    _restore_release(rel)
    return why


def _restore_release(rel: _Release, built: bool = False) -> None:
    """Put the release's files back as HEAD has them, so a rerun finds the base branch clean and
    the same release to make. A new file `after_bump` staged is left untracked and listed,
    whichever step failed: only the release's own files are, never what `prepare` built. Once a
    commit off the checkout holds them (`built`), each file HEAD lacks goes from the disk instead,
    where it would stop the fast-forward that brings that commit in. A release through a pull
    request that failed (`proposed`) removes such a new file too, or its rerun would refuse it as
    the person's: only one git shows now and that wasn't here before the command, ignored or not
    (543)."""
    home, report = rel.home, rel.report
    _put_back(home, report["files"])
    gone = list(rel.created)
    if built and report["files"]:
        out = _git_paths(home, "ls-tree", "-r", "--name-only", "-z", "HEAD", "--", *report["files"])
        known = set(out or [])
        gone += [f for f in report["files"] if f not in known]
    for rel_path in gone:
        (home / rel_path).unlink(missing_ok=True)
    if "untracked" in report:
        now = _untracked(home)
        left = {p for p in report["files"] if p in now}
        if rel.here is not None:
            for rel_path in left - rel.here:
                (home / rel_path).unlink(missing_ok=True)
            left &= rel.here
        report["untracked"] = sorted(set(report["untracked"]) | left)


def _run_release_command(home: Path, command: str, what: str) -> tuple[str, str | None]:
    """(what a host's `after_bump` or `prepare` printed, why it failed, or None)."""
    try:
        ran = subprocess.run(
            _sh(command), cwd=home, capture_output=True, encoding="utf-8", errors="replace",
            timeout=AFTER_BUMP_TIMEOUT, stdin=subprocess.DEVNULL, env=host_env(),
        )  # fmt: skip
    except subprocess.TimeoutExpired:
        return "", f"{what} timed out after {AFTER_BUMP_TIMEOUT}s"
    except OSError as e:
        return "", f"{what} didn't run: {e}"
    if ran.returncode != 0:
        why = ran.stderr.strip()[:500] or "no output"
        return "", f"{what} exited {ran.returncode}: {why}"
    return ran.stdout, None


def _release_key(p: dict, key: str) -> str:
    return f"release.unit {p['name']}: {key}" if p["name"] else f"release.{key}"


def _tracked_changes(home: Path) -> list[str]:
    """Each tracked file changed now, against HEAD, so one a command staged is seen as well as one
    it only changed. Read by `_git_paths()`, since each goes back to git (593)."""
    return _git_paths(home, "diff", "--name-only", "-z", "HEAD") or []


def _after_bump(rel: _Release, p: dict) -> str | None:
    """Run the unit's `after_bump`. The checkout had no uncommitted tracked changes
    (`_release_refusals`), so every tracked file changed now beyond the release's own is the
    command's. New untracked files are listed, never committed: they may be anything the command
    leaves behind."""
    home, report = rel.home, rel.report
    before = _untracked(home)
    if not rel.bumped:
        rel.strays, rel.bumped = before, True
        if rel.proposed:
            # A new `.gitignore` the command writes can show a file git ignored until then. A list
            # git couldn't give stays None, and nothing is removed by it.
            rel.here = _others(home)
    _, err = _run_release_command(home, p["after_bump"], _release_key(p, "after_bump"))
    report["files"] += [f for f in _tracked_changes(home) if f not in report["files"]]
    if err:
        _restore_release(rel)
    # After restoring, which leaves a new file the command staged untracked.
    report["untracked"] = sorted(set(report["untracked"]) | (_untracked(home) - before))
    return err


def _prepare(rel: _Release, p: dict, holder: dict) -> str | None:
    """Run the unit's `prepare`: a build, never part of the release commit, so every tracked file
    it changes is put back and refused, and the commit still holds only what the release meant."""
    home, report = rel.home, rel.report
    before = set(_tracked_changes(home))
    # The release's own files are changed already, so a further edit shows only in their text.
    held = {f: _read_bytes(home / f) for f in report["files"]}
    what = _release_key(p, "prepare")
    said, err = _run_release_command(home, p["prepare"], what)
    others = set(_tracked_changes(home)) - before - set(report["files"])
    touched = sorted(others | {f for f, b in held.items() if _read_bytes(home / f) != b})
    if others:
        _put_back(home, sorted(others))
    if touched:
        err = err or (
            f"{what} changed tracked files: {', '.join(touched)}; build into an "
            "untracked or ignored path"
        )
    if err:
        _restore_release(rel)
        return err
    holder["prepared"] = _tail(said)
    return None


def _note_prepared(home: Path, tag: str, holder: dict) -> None:
    """Keep what `prepare` printed on the tag, for publish to show. The tag exists by now, so a
    failure can't stop a release that a rerun would refuse: it is said, and publish shows nothing
    prepared."""
    text = holder.get("prepared") or "(no output)"
    if err := _git_err(home, "notes", "--ref", PREPARED_REF, "add", "-f", "-m", text, tag):
        holder["note_error"] = err


def _make_tag(home: Path, made: list[str], name: str, notes: str, at: str = "HEAD") -> str | None:
    """Tag the commit `at` with a unit's notes: why not, or None. No release is left half tagged:
    one that fails takes the ones this run `made` before it with it."""
    if err := _git_err(home, "tag", "-a", name, "-m", name, "-m", notes, at):
        for tag in made:
            _git_err(home, "tag", "-d", tag)
        made.clear()
        return err
    made.append(name)
    return None


# ------------------------------------------------ the release


def cmd_release(
    root: Path,
    check_only: bool = False,
    version: str | None = None,
    metrics: bool = False,
    unit: str | None = None,
    approved: str | None = None,
) -> int:
    """Bump the version files, add the changelog section, commit `Release X.Y.Z` and tag it. All
    local: undone with `git tag -d` and `git reset --keep HEAD~1` until publish pushes it. Every
    refusal is found before anything is written. In a repo with units, every unit with something
    to release (or the one `unit` names) is made in that one commit, `Release <name> <v>, …`,
    each with its own tag. With a remote, the remote's base is read first
    (`closing.landing_pull()`, 685): a run whose pull moved the base stops there, releasing nothing
    its question didn't show (`_release_pull_refusals()`).

    With `[git] land = "pr"` on the base branch, or a release already proposed, the commit goes
    through a pull request instead (`land_release._release_pr()`), and a later run tags what GitHub
    merged. `approved` is the key of what the question named: that way's plan, or, here, the
    branch a closed pull request left, which this release deletes
    (`land_release._leave_proposal()`)."""
    home = main_root(root)
    cfg, _, parsed = load_config(home)
    refused = _release_refusals(root, home, cfg)
    if not parsed:
        refused.append(f"{HOST_DIR}/config.toml won't parse")
    land, in_flight = _base_land(home, cfg), release_proposal(home) is not None
    if not in_flight and (why := _base_land_refusal(home, cfg)):
        refused.append(why)
    if land != LAND_MODES[0] or in_flight:

        def plan(version: str | None, unit: str | None) -> _Release:
            return _release_plan(home, cfg, [], version, unit, metrics)

        r = land_release._ReleasePr(home, cfg, land, check_only, approved)
        code = land_release._release_pr(r, refused, plan, (version, unit))
        if code is not None:
            return code
    pull = None
    if not refused and land == LAND_MODES[0] and not in_flight:
        pull = closing.landing_pull(home, cfg, check_only)
        refused += _release_pull_refusals(pull, cfg) if pull else []
    rel = _release_plan(home, cfg, refused, version, unit, metrics)
    report, refusals = rel.report, rel.report["refusals"]
    if pull is not None:
        report["pull"] = pull
    if in_flight and r.leftover:
        report["leftover"] = r.leftover

    def emit(code: int) -> int:
        print(_json_text(report))
        return code

    if refusals or not rel.picks:
        return emit(1)

    def commit() -> str | None:
        err = _git_err(home, "--literal-pathspecs", "add", "--", *report["files"]) or _git_err(
            home, "commit", "-q", "-m", rel.subject, "-m", report["notes"]
        )
        if err:
            _restore_release(rel)
        return err

    made: list[str] = []
    prepared = [(p, h) for p, h in zip(rel.picks, rel.holders, strict=True) if "prepare" in p]
    steps = [
        *_release_edits(rel),
        ("commit", commit),
        *((_step_label(p, "tag"), partial(_make_tag, home, made, p["tag"], p["notes"]))
          for p in rel.picks),
        *((_step_label(p, "note"), partial(_note_prepared, home, p["tag"], h))
          for p, h in prepared),
    ]  # fmt: skip
    # In this plugin's repo, what release's question says of the skills' cases: advice, never a
    # refusal.
    if (cases := _release_cases(home)) is not None:
        report["cases"] = cases
    if check_only:
        names = [name for name, _ in steps]
        if in_flight and r.leftover and r.leftover["deletes"]:
            names.append("delete branch")
        report["skipped"] = [f"{name} (--check)" for name in names]
        return emit(0)
    for i, (name, step) in enumerate(steps):
        if err := step():
            report["skipped"] = [n for n, _ in steps[i:]]
            refusals.append(f"{name} failed: {err}")
            return emit(1)
        report["done"].append(name)
    if in_flight:
        # One whose pull request was closed, with the key back at `local`: this release is it.
        land_release._leave_proposal(r, report)
    if report["push"]["on"]:
        # The release is made either way: a push that fails is said, and publish finishes it.
        trunk = cfg["git"]["base"]
        for ref in (f"refs/heads/{trunk}", *(f"refs/tags/{p['tag']}" for p in rel.picks)):
            if err := closing._push(home, report["push"]["remote"], ref):
                report["push_failed"] = f"{err}; /sdlc:publish pushes it"
                break
        else:
            report["done"].append("push")
    # With the new tag counted: a release is the usual moment a retrospective falls due.
    report["retro_due"] = retro_due(home, cfg)
    return emit(0)


@command(
    "release",
    "bump the version files, commit `Release X.Y.Z` and tag it, locally",
    arg("--check", action="store_true", help="the plan only, write nothing"),
    arg("--version", help="release as X.Y.Z instead of the computed version"),
    arg("--unit", help="release this one release unit alone, in a repo with [[release.unit]]"),
    arg("--metrics", action="store_true", help=METRICS_HELP),
    arg(
        "--approved",
        help="the key `--check` gave with what its question named: a "
        "release through a pull request, or the branch a closed one left (`leftover`)",
    ),
)
def cli_release(root: Path, home: Path, args) -> int:
    return cmd_release(
        root, args.check, args.version, args.metrics, args.unit, approved=args.approved
    )


def _remote_sha(home: Path, remote: str, ref: str) -> str | None:
    out = _git(home, "ls-remote", remote, ref)
    return out.split()[0] if out else None


# Where publish keeps a run's `published` note on each tag, and the mirror of the remote's copy
# it fetches into, so a second clone skips an upload another one made.
NOTES_REF = "refs/notes/sdlc"
NOTES_MIRROR = "refs/notes/sdlc-remote"


def _fetch_notes(home: Path, remote: str) -> str | None:
    """Fold the remote's publish notes into this repo's; why not, or None. Called only by
    `cmd_publish`, after its approval. A remote with none is nothing to do. Fetched into a mirror,
    never forced, then merged: notes held here and not there (a push the remote refused) are kept,
    and both sides only ever say `published`, so the merge can't conflict. Like every push, it
    never asks: no terminal prompt and stdin closed."""
    if _remote_sha(home, remote, NOTES_REF) is None:
        return None
    made = subprocess.run(
        ["git", "-C", str(home), "fetch", "-q", remote, f"{NOTES_REF}:{NOTES_MIRROR}"],
        capture_output=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
        env=git_env({"GIT_TERMINAL_PROMPT": "0"}),
    )  # fmt: skip
    if made.returncode != 0:
        return made.stderr.strip() or made.stdout.strip() or f"exited {made.returncode}"
    return _git_err(
        home, "notes", "--ref", NOTES_REF, "merge", "-q", "-s", "cat_sort_uniq", NOTES_MIRROR
    )


def _pushed(home: Path, remote: str, ref: str) -> bool:
    """Whether the remote holds `ref` as this repo does: a rerun's push is skipped, not repeated."""
    return _remote_sha(home, remote, ref) == _git(home, "rev-parse", ref)


def _holds(home: Path, branch: str, sha: str) -> bool:
    """Whether `branch` here holds the commit `sha`."""
    return _git_err(home, "merge-base", "--is-ancestor", sha, branch) is None


def _unpushed(home: Path, cfg: dict) -> dict | None:
    """What the base branch holds that its remote-tracking ref doesn't: each commit, the
    closed and dropped changes among them, the oldest one's age, and the issues their closing
    lines would close, read by the tracker's `closed_by()` when it has one. Read locally, never
    over the network, so a tracking ref older than the remote under-counts and never errs; None
    with no tracking ref to compare against."""
    remote, trunk = cfg["release"]["remote"], cfg["git"]["base"]
    if not trunk:
        return None
    ref = f"refs/remotes/{remote}/{trunk}"
    if _git(home, "rev-parse", "-q", "--verify", ref) is None:
        return None
    out = _git(home, "log", "--format=%h%x02%s%x02%ct%x02%b%x03", f"{ref}..{trunk}") or ""
    found: dict = {"remote": remote, "branch": trunk, "ahead": [], "changes": 0, "closes": []}
    closed_by = getattr(tracker(home, cfg), "closed_by", None)
    oldest = None
    for rec in out.split("\x03"):
        if not rec.strip():
            continue
        sha, subject, when, body = rec.strip("\n").split("\x02", 3)
        found["ahead"].append(f"{sha} {subject}")
        for prefix in (CLOSE_PREFIX, DROP_PREFIX):
            if subject.startswith(prefix) and DIR_RE.match(subject[len(prefix) :]):
                found["changes"] += 1
                oldest = int(when)  # newest first, so the last one seen is the oldest
                found["closes"] += closed_by(body) if closed_by else []
    found["closes"].sort()
    now = datetime.now(UTC).timestamp()
    found["oldest_days"] = None if oldest is None else int((now - oldest) // 86400)
    return found


def unpushed_line(up: dict) -> str:
    """`_unpushed()` in one line: how many closed changes, how old, and the issues a push closes."""
    n, days = up["changes"], up["oldest_days"]
    line = f"{n} closed change{'s' if n != 1 else ''} not on {up['remote']}/{up['branch']}"
    line += f", oldest {days}d" if days is not None else ""
    line += f" ({len(up['ahead'])} commits)"
    if up["closes"]:
        line += "; a push closes " + ", ".join(f"#{i}" for i in up["closes"])
    return line


def _nudge(home: Path, cfg: dict) -> dict | None:
    """`_unpushed()` once it holds `git.nudge_after_changes` closed changes; None below that, at 0,
    or with no tracking ref."""
    n = cfg["git"]["nudge_after_changes"]
    found = _unpushed(home, cfg) if n else None
    return found if found and found["changes"] >= n else None


def _tag_may_trail(home: Path, cfg: dict) -> bool:
    """Whether a tag the remote lacks may go although the base branch has moved past it: where
    changes land through a pull request the base moves without this checkout, so it may once the
    remote's base branch is where the one here is, as nothing but the tag is left to push (534)."""
    trunk = cfg["git"]["base"]
    through_pr = bool(trunk) and _base_land(home, cfg) == "pr"
    return through_pr and _pushed(home, cfg["release"]["remote"], f"refs/heads/{trunk}")


def _publish_unit(
    home: Path, cfg: dict, unit: dict, trunk: str | None, remote: str, refusals: list[str],
    may_trail: bool = False,
) -> dict | None:  # fmt: skip
    """One release unit's part of a publish: its version, tag, `prepared` note and command as it
    will run, adding to `refusals` what stands in the way. A unit tag the remote lacks may have
    `Release …` commits after it, another unit's release (R11), and nothing else, unless
    `may_trail` (`_tag_may_trail()`)."""
    name = unit["name"]
    version, problems = read_versions(
        home, cfg, unit["version_files"], f"release.unit {name}: version_files"
    )
    refusals += problems
    if version is None:
        return None
    tag, problem = _release_tag(unit, version)
    if problem:
        refusals.append(problem)
        return None
    tag_ref = f"refs/tags/{tag}"
    pub = {"name": name, "version": version, "tag": tag, "tag_ref": tag_ref, "command": None}
    pub["prepared"] = _git(home, "notes", "--ref", PREPARED_REF, "show", tag)
    tagged = _git(home, "rev-parse", "-q", "--verify", f"{tag_ref}^{{commit}}")
    if tagged is None:
        refusals.append(f"{name}: no tag {tag}: run /sdlc:release first")
    elif trunk and not _pushed(home, remote, tag_ref):
        after = _git(home, "log", "--format=%s", f"{tagged}..{trunk}") or ""
        others = any(not line.startswith("Release ") for line in after.splitlines())
        if others and not (may_trail and _holds(home, trunk, tagged)):
            refusals.append(
                f"{name}: {trunk} has moved past {tag}: publish a release before closing more "
                "changes onto it, or release again"
            )
    if unit["publish"]:
        pub["command"], problem = _host_command(unit, "publish", version, tag, name)
        if problem:
            refusals.append(problem)
    return pub


def cmd_publish(root: Path, check_only: bool = False) -> int:
    """Push the base branch (`git.base`) and the release tag, then run the host's publish command.
    Never forced, so a remote that has moved is refused. A rerun skips what the remote already has
    and a publish command that already succeeded. Once the tag is on the remote, the base branch
    may have moved past it: what landed since is pushed alone, the retry for a push close or
    release couldn't make. While the tag isn't, a base branch past it is refused, unless changes
    land through a pull request and the remote's is there too (`_tag_may_trail()`). With no
    `release.version_files` there is no tag: the base branch is pushed alone. With a command,
    the remote's `published` notes are read first and this repo's pushed after, so a second clone
    skips an upload; a refused notes push is reported, never a failed publish."""
    home = main_root(root)
    cfg, _, _ = load_config(home)
    rel = cfg["release"]
    remote = rel["remote"]
    trunk = cfg["git"]["base"]
    report: dict = {
        "version": None,
        "tag": None,
        "remote": remote,
        "command": None,
        "refusals": _release_refusals(root, home, cfg),
        "done": [],
        "skipped": [],
    }
    refusals = report["refusals"]

    def emit(code: int) -> int:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return code

    # A repo that never versions has no tag or command to publish: the push of the base branch
    # is all there is, the push a release's tag being out leaves alone.
    named = named_units(cfg)
    versioned = bool(rel["version_files"]) or bool(named)
    may_trail = versioned and _tag_may_trail(home, cfg)
    if versioned and (why := _base_land_refusal(home, cfg)):
        refusals.append(why)
    tag = tag_ref = None
    pubs: list[dict] = []  # each unit's tag and command, the implicit unit's alone before units
    if named:
        refusals += unit_problems(cfg)
        report["units"] = []
        for unit in named:
            pub = _publish_unit(home, cfg, unit, trunk, remote, refusals, may_trail)
            if pub:
                report["units"].append({k: v for k, v in pub.items() if k != "tag_ref"})
                pubs.append(pub)
    elif versioned:
        version, problems = read_versions(home, cfg)
        refusals += problems
        if version is None:
            return emit(1)
        tag, problem = _release_tag(rel, version)
        report.update(version=version, tag=tag)
        if problem:
            refusals.append(problem)
            return emit(1)
        # What release's `release.prepare` built for this tag, for the approval to show.
        report["prepared"] = _git(home, "notes", "--ref", PREPARED_REF, "show", tag)
        tagged = _git(home, "rev-parse", "-q", "--verify", f"refs/tags/{tag}^{{commit}}")
        tag_ref = f"refs/tags/{tag}"
        if tagged is None:
            refusals.append(f"no tag {tag}: run /sdlc:release first")
        elif (trunk and tagged != _git(home, "rev-parse", trunk)
              and not (may_trail and _holds(home, trunk, tagged))
              and not _pushed(home, remote, tag_ref)):  # fmt: skip
            # Once the tag is on the remote, what follows it is landed work, pushed alone.
            refusals.append(
                f"{trunk} has moved past {tag}: publish a release before closing more changes "
                "onto it, or release again"
            )
    if _git(home, "remote", "get-url", remote) is None:
        refusals.append(f"no remote {remote!r}: set release.remote")
    if versioned and not named and rel["publish"]:
        report["command"], problem = _host_command(rel, "publish", version, tag)
        if problem:
            refusals.append(problem)
    if versioned and not named:
        pubs = [{"name": None, "tag": tag, "tag_ref": tag_ref, "command": report["command"]}]
    commanded = any(p["command"] for p in pubs)
    if refusals:
        return emit(1)
    # Another clone may have published already: read its note before deciding the command runs.
    if commanded and not check_only:
        err = _fetch_notes(home, remote)
        if err:
            report["notes_fetch_failed"] = err

    def published(tag: str) -> bool:
        return "published" in (_git(home, "notes", "--ref", NOTES_REF, "show", tag) or "")

    def run_command(pub: dict):
        def run() -> str | None:
            # No terminal and no stdin: the approval came before, so a command that asks fails
            # now.
            what = f"release.unit {pub['name']}: publish" if pub["name"] else "release.publish"
            try:
                ran = subprocess.run(
                    _sh(pub["command"]), cwd=home, capture_output=True, encoding="utf-8",
                    errors="replace", stdin=subprocess.DEVNULL, env=host_env(),
                )  # fmt: skip
            except OSError as e:
                return f"{what} didn't run: {e}"
            if ran.returncode != 0:
                return f"{what} exited {ran.returncode}: {ran.stderr.strip()}"
            return _git_err(
                home, "notes", "--ref", NOTES_REF, "add", "-f", "-m", "published", pub["tag"]
            )

        return run

    def push(ref: str):
        return lambda: closing._push(home, remote, ref)

    trunk_ref = f"refs/heads/{trunk}"
    report["unpushed"] = _unpushed(home, cfg)
    steps = [(f"push {trunk}", lambda: _pushed(home, remote, trunk_ref), push(trunk_ref))]
    # The implicit unit's steps keep their names from before units; a unit's name its tag, and
    # its command its unit.
    for pub in pubs:
        name = f"push tag {pub['tag']}" if pub["name"] else "push tag"
        steps.append(
            (name, lambda ref=pub["tag_ref"]: _pushed(home, remote, ref), push(pub["tag_ref"]))
        )
    for pub in pubs:
        if pub["name"] and not pub["command"]:
            continue
        name = f"publish command {pub['name']}" if pub["name"] else "publish command"
        steps.append(
            (name, lambda p=pub: not p["command"] or published(p["tag"]), run_command(pub))
        )
    if check_only:
        # What the remote already has, so the skill asks about what would run: everything, main
        # alone once the tag is out, or nothing at all.
        report["already"] = [name for name, done_already, _ in steps if done_already()]
        report["will_run"] = [name for name, _, _ in steps if name not in report["already"]]
        # The note's push is bookkeeping under the same yes: it goes when the command does.
        if any(n.startswith("publish command") for n in report["will_run"]):
            report["will_run"].append("push notes")
        report["skipped"] = [f"{name} (--check)" for name in report["will_run"]]
        return emit(0)
    for i, (name, done_already, step) in enumerate(steps):
        if done_already():
            report["skipped"].append(f"{name} (already done)")
            continue
        err = step()
        if err:
            report["skipped"] += [n for n, _, _ in steps[i:]]
            refusals.append(f"{name} failed: {err}")
            return emit(1)
        report["done"].append(name)
    # So a second clone skips the upload. Not one of the steps: a refusal here leaves the release
    # published, so it is reported, never a failed publish.
    if commanded and _git(home, "rev-parse", "-q", "--verify", NOTES_REF) is not None:
        if _pushed(home, remote, NOTES_REF):
            report["skipped"].append("push notes (already done)")
        elif err := closing._push(home, remote, NOTES_REF):
            report["notes_push_failed"] = err
        else:
            report["done"].append("push notes")
    return emit(0)


@command(
    "publish",
    "push main and the release tag, then run release.publish",
    arg("--check", action="store_true", help="preconditions only, push nothing"),
)
def cli_publish(root: Path, home: Path, args) -> int:
    return cmd_publish(root, args.check)


# ---------------------------------------------------------------- retro
#
# The outermost loop: /sdlc:retro looks across the changes and releases since the last
# retrospective and sets direction. What can be counted is counted here, so the skill reads one
# JSON blob rather than history: the retrospective keeps the rule it audits.

RETRO_PREFIX = "Retrospective "
RETRO_RE = re.compile(r"^Retrospective (\d{4}-\d{2}-\d{2})$")
SEPARATORS = re.compile(r"\s*(?:&&|\|\||;|\|)\s*")


def _load_metrics():
    """`scripts/metrics.py`, the transcript readers, by path like the trackers: `uv run --script`
    and the tests put different directories on sys.path."""
    spec = importlib.util.spec_from_file_location(
        "sdlc_metrics", PLUGIN_DIR / "scripts" / "metrics.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


metrics = _load_metrics()
# What `folder_ignores()` asks git about, relative to a change's folder, `/`-separated (335): the
# files core writes there and a factory run's records, so a host's rule on any part of a folder is
# named before a change opens. Its top-level names and its folders are a plugin file's (`_ours()`).
PROBE_PATHS = (
    *TIER_ARTIFACTS[2],
    "notes.md",
    FINDINGS,
    ENTRIES,
    CHECKS,
    *run_records.RECORD_PROBES,
)
# Bound here so `retro` reads them, and its tests can stand in for them, by these names.
_project_dirs = metrics._project_dirs


class _Names:
    """This module's own names, read when retro.py uses them, so a test's stand-in reaches it."""

    def __init__(self, names: dict) -> None:
        self.__dict__ = names


def _load_retro():
    """`scripts/retro.py`, the retrospective's readers, by path like `metrics.py`. Unlike it,
    retro reads this module's names as `sdlc.<name>`, through a live view of its globals."""
    spec = importlib.util.spec_from_file_location("sdlc_retro", PLUGIN_DIR / "scripts" / "retro.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.sdlc = _Names(globals())
    return mod


retro = _load_retro()


def _load_closing():
    """`scripts/closing.py`, close, the push and the main lock, bound like retro: kept apart so
    `[review] sensitive` can name them without naming this whole file."""
    spec = importlib.util.spec_from_file_location(
        "sdlc_closing", PLUGIN_DIR / "scripts" / "closing.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.sdlc = _Names(globals())
    return mod


closing = _load_closing()


def _load_land_change():
    """`scripts/land_change.py`, a change's landing through a pull request (527) and its direct
    landing (682), bound like closing: apart so `[review] sensitive` can name it without naming
    close."""
    spec = importlib.util.spec_from_file_location(
        "sdlc_land_change", PLUGIN_DIR / "scripts" / "land_change.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.sdlc = _Names(globals())
    return mod


land_change = _load_land_change()


def _load_land_release():
    """`scripts/land_release.py`, a release through a pull request (534), bound like closing:
    apart so `[review] sensitive` can name it without naming close."""
    spec = importlib.util.spec_from_file_location(
        "sdlc_land_release", PLUGIN_DIR / "scripts" / "land_release.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.sdlc = _Names(globals())
    return mod


land_release = _load_land_release()


def _load_land_record():
    """`scripts/land_record.py`, a retrospective's, a setup refresh's or a register move's commit
    through a pull request (554), bound like closing: apart so `[review] sensitive` can name it."""
    spec = importlib.util.spec_from_file_location(
        "sdlc_land_record", PLUGIN_DIR / "scripts" / "land_record.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.sdlc = _Names(globals())
    return mod


land_record = _load_land_record()


def _load_register_file():
    """`scripts/register_file.py`, the register kept as a file, bound like closing: the one code
    in `scripts/` that reads or writes it, apart so `[review] sensitive` can name it."""
    spec = importlib.util.spec_from_file_location(
        "sdlc_register_file", PLUGIN_DIR / "scripts" / "register_file.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.sdlc = _Names(globals())
    return mod


register_file = _load_register_file()


def _load_register_github():
    """`scripts/register_github.py`, the register kept as GitHub issues (558), bound like closing:
    apart so `[review] sensitive` can name it."""
    spec = importlib.util.spec_from_file_location(
        "sdlc_register_github", PLUGIN_DIR / "scripts" / "register_github.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.sdlc = _Names(globals())
    return mod


register_github = _load_register_github()


class _Unreadable:
    """The register where `[register] backend` can't stand (`backend_problem()`): every read
    raises and every write refuses, naming why, so no reader reads the file in its place."""

    def __init__(self, why: str) -> None:
        self.why = why

    def read(self, root: Path, at: str | None = None) -> str | None:
        raise OSError(self.why)

    def plan(self, home: Path, edits: dict, at: str | None = None, landing: bool = False) -> dict:
        raise OSError(self.why)

    def write(self, home: Path, plan: dict):
        return None, self.why

    def files(self, plan: dict) -> dict[str, str]:
        return {}


def base_config(root: Path) -> dict:
    """The settings the base branch's commit holds (`_config_at()`), over the defaults; the
    defaults with no base branch, or a config there that won't parse. What decides where the
    register is, so a change can't switch its own.

    Read once a process (`_BASE_CONFIGS`): the many readers of one command ask git once, and a
    command whose own step moves the base branch (close's merge) keeps the register it began
    with. The board, which outlives commands, empties it at each reading."""
    home = main_root(root)
    trunk = load_config(home)[0]["git"]["base"]
    key = (home.resolve(), trunk)
    if key not in _BASE_CONFIGS:
        cfg = {section: dict(keys) for section, keys in CONFIG_KEYS.items()}
        # One `show`: no branch and no config there are both the defaults, as `_config_at()` has.
        text = _git(home, "show", f"refs/heads/{trunk}:{HOST_DIR}/config.toml") if trunk else None
        try:
            _apply_config(cfg, tomllib.loads(text or ""))
        except tomllib.TOMLDecodeError:
            cfg = {section: dict(keys) for section, keys in CONFIG_KEYS.items()}
        _BASE_CONFIGS[key] = cfg
    return _BASE_CONFIGS[key]


_BASE_CONFIGS: dict[tuple[Path, str | None], dict] = {}


def register_backend(root: Path) -> tuple[str, str | None]:
    """The base branch's `[register] backend`, and why it can't stand there, or None."""
    cfg = base_config(root)
    return cfg["register"]["backend"], backend_problem(cfg)


def register_of(root: Path):
    """The backend that holds the register of the repo `root` is in, with the four calls
    `scripts/register_file.py`'s docstring gives: the one place one is chosen. The file, unless
    the base branch says `issues` with the GitHub tracker; one that says `issues` without it reads
    nothing and writes nothing (`_Unreadable`)."""
    backend, why = register_backend(root)
    if why:
        return _Unreadable(why)
    return register_github if backend == "issues" else register_file


def leftover_register(root: Path) -> str | None:
    """With the register on issues, what the base branch's `.sdlc/work/inbox.md` still holds, as
    one line naming the way on, a move (589 R13); None when it holds no entry (558 R19), as after a
    move, which removes the file. Never read as the register."""
    home = main_root(root)
    trunk = load_config(home)[0]["git"]["base"]
    try:
        text = register_file.read(home, f"refs/heads/{trunk}") if trunk else None
    except (OSError, UnicodeDecodeError):
        text = None
    count = len(parse_entries(text or ""))
    if not count:
        return None
    return (
        f"{trunk}'s {work_rel(home)}/{register_path(work_dir(home)).name} still holds {count} "
        f"entr{'y' if count == 1 else 'ies'} the register on GitHub issues doesn't read: to move "
        f'them there, set [register] backend back to "file" on {trunk}, then run /sdlc:setup '
        "register"
    )


# ---------------------------------------------------------------- moving the register (589)

REGISTER_TABLE_RE = re.compile(r"^\s*\[\s*register\s*\]\s*(?:#.*)?$")
TABLE_START_RE = re.compile(r"^\s*\[")
BACKEND_LINE_RE = re.compile(r"^(\s*backend\s*=\s*)(\"[^\"]*\"|'[^']*'|[^\s#]+)(.*)$", re.S)


def _backend_edit(text: str) -> tuple[str | None, str | None]:
    """(`text`, a `.sdlc/config.toml`, with `[register] backend = "issues"`, why not): the
    `backend =` line under its `[register]` table replaced, its comment kept, or added right under
    the table's heading, or the table appended when there is none, every other byte kept, line
    endings included (589 R10). Refused unless what it gives parses to the same config with only
    `register.backend` changed, as a dotted or an inline `register` would not."""
    where = f"{HOST_DIR}/config.toml"
    try:
        was = tomllib.loads(text)
    except tomllib.TOMLDecodeError as e:
        return None, f"{where} doesn't parse, so it isn't edited: {e}"
    eol = "\r\n" if "\r\n" in text else "\n"
    lines = text.splitlines(keepends=True)
    head = next(
        (n for n, line in enumerate(lines) if REGISTER_TABLE_RE.match(line.rstrip("\r\n"))), None
    )
    if head is None:
        tail = text if not text or text.endswith("\n") else text + eol
        made = f'{tail}{eol if tail else ""}[register]{eol}backend = "issues"{eol}'
    else:
        end = next((n for n in range(head + 1, len(lines)) if TABLE_START_RE.match(lines[n])),
                   len(lines))  # fmt: skip
        at = next((n for n in range(head + 1, end) if BACKEND_LINE_RE.match(lines[n])), None)
        if at is None:
            if not lines[head].endswith("\n"):
                lines[head] += eol
            lines.insert(head + 1, f'backend = "issues"{eol}')
        else:
            m = BACKEND_LINE_RE.match(lines[at])
            lines[at] = f'{m.group(1)}"issues"{m.group(3)}'
        made = "".join(lines)
    try:
        now = tomllib.loads(made)
    except tomllib.TOMLDecodeError:
        now = None
    if now != {**was, "register": {**(was.get("register") or {}), "backend": "issues"}}:
        return None, (
            f'{where} can\'t be given backend = "issues" by one line, as its register table is '
            "written: make it a `[register]` table, commit that, and run it again"
        )
    return made, None


MOVE_SUBJECT = "Move the register to GitHub issues"
# Where a move's preview, cut past `PREVIEW_LINES`, says the rest is.
MOVE_CHECK = "the `register --to github --check` output"


def _shown_text(home: Path, ref: str, path: str) -> str | None:
    """The text of `path` at `ref`, every byte kept; None with none there."""
    made = subprocess.run(["git", "-C", str(home), "show", f"{ref}:{path}"],
                          capture_output=True, env=git_env())  # fmt: skip
    return made.stdout.decode("utf-8") if made.returncode == 0 else None


def _move_plan(home: Path, text: str | None, retiring: bool = False) -> dict:
    """`register_github.move_plan()` of the register `text`, with the seeds whose design notes are
    kept locally under `notes` (R14): they stay local, and the preview says so."""
    out = register_github.move_plan(home, text, retiring)
    kept = [e["id"] for e in out["entries"] if e["action"] != "retire"]
    out["notes"] = [i for i in kept if read_notes(filed_notes(home, i))]
    return out


def _move_terms(plan: dict, config: str) -> dict:
    """What a yes to a move is given on, for its key: each entry it moves and its text, and the
    config it commits; never which of them are filed yet, so a rerun keeps its key."""
    texts = sorted([i, plan["chunks"][i]] for i in (*plan["file"], *plan["update"]))
    named = json.dumps([texts, config], ensure_ascii=False).encode("utf-8")
    return {"register": hashlib.sha256(named).hexdigest()[:16]}


def _move_repo(home: Path, cfg: dict) -> str:
    """The `owner/name` the move's issues go on, by the remote's URL, as the tracker reads one."""
    url = _git(home, "remote", "get-url", cfg["release"]["remote"]) or ""
    found = tracker(home, {**cfg, "archive": {**cfg["archive"], "target": "github"}})
    page = found.issues_url(url) if hasattr(found, "issues_url") else None
    return "/".join(page.removesuffix("/issues/").split("/")[-2:]) if page else "GitHub"


def _move_preview(report: dict, repo: str, commit: str) -> str:
    """What a yes to a move is shown (R2): where the entries go and who reads them, that the local
    notes stay, the commit and its config edit, then every entry; cut past `PREVIEW_LINES`."""
    notes = f" ({', '.join(report['notes'])})" if report["notes"] else ""
    lines = [
        f"Issues on: {repo}",
        f"Each entry's text becomes a comment on an issue there, readable by anyone who can see "
        f"{repo}: everyone, if it is public.",
        f"Design notes kept locally stay local{notes}: nothing posts them.",
        commit,
        "",
        *report["config"].splitlines(),
        "",
        "Entries:" if report["entries"] else "Entries: none",
        *(f"- {e['id']} [{e['kind'] or 'retired'}] {e['title']}"
          + (f" → {e['goes']}: {e['action']}" if e["goes"] else ": retire")
          for e in report["entries"]),
        *(f"- {e['id']} {e['title']}: on #{e['issue']} already, left as it is"
          for e in report["already"]),
    ]  # fmt: skip
    return _preview_cut("\n".join(lines), MOVE_CHECK)


def _move_count(plan: dict) -> str:
    """What a move's question says it files."""
    n = len(plan["file"]) + len(plan["update"])
    return f"file {n} entr{'y' if n == 1 else 'ies'}" if n else "file nothing"


def _move_file(home: Path, plan: dict, reasons: dict | None = None) -> str | None:
    """Make GitHub hold `plan`'s entries, each under its own id (589 R5): through
    `register_github.plan()`, as a landing reads a rerun, and `write()`, which never renames one
    here (`keep_ids`, R8). Each id is recorded as this move's (`move:<id>`) before it is sent.
    Why it stopped, or None."""
    if not (plan["file"] or plan["update"] or plan["retire"]):
        return None
    edits = register_edits(retire=plan["retire"], update=plan["update"], file=plan["file"],
                           chunks=plan["chunks"])  # fmt: skip
    try:
        planned = register_github.plan(home, edits, landing=True)
    except OSError as e:
        return str(e)
    if planned["refusals"]:
        return "; ".join(planned["refusals"])
    planned.update(keep_ids=True, reasons=reasons or {})
    register_github.moving(home, plan["file"])
    return register_github.write(home, planned)[1]


def _move_commit(home: Path, report: dict, made: str, paths: list[str]) -> int:
    """The move's one commit, on the base branch here (R5): the config as `made` and the register
    removed, only those paths, put back as `HEAD` has them when git refuses it."""
    conf = Path(home, HOST_DIR, "config.toml")
    conf.write_bytes(made.encode("utf-8"))
    for path in paths[1:]:
        (home / path).unlink(missing_ok=True)
    report["commit"] = paths
    code = _setup_commit(home, report)
    if code:
        _git(home, "--literal-pathspecs", "checkout", "-q", "HEAD", "--", *paths)
    return code


def _move_record(
    home: Path, cfg: dict, report: dict, repo: str, check_only: bool, approved: str | None
):
    """A register move through a pull request (R12), as `closing`'s record steps take it: a record
    of kind `register` whose `prepare()` reads the remote's base branch's register, whose
    `before()` brings GitHub in line with it (filing, updating, and retiring what the base branch
    has dropped since this move filed it, naming the commit that did) and, for a new one, writes
    the config's edit and the register's removal in the checkout, whose `remade()` builds a commit
    made again from that base's tree, and whose `shown()` words its question."""
    trunk = cfg["git"]["base"]
    reg, conf = f"{work_rel(home)}/{INBOX}", f"{HOST_DIR}/config.toml"
    r = land_record._RecordPr(home, cfg, "register", report["land"], check_only, approved, report)
    r.subject = MOVE_SUBJECT
    tracked = _git(home, "cat-file", "-e", f"HEAD:{reg}") is not None
    r.paths = [conf, *([reg] if tracked else [])]
    report.update(done=[])
    held: dict = {}

    def prepare() -> list[str]:
        if not r.fresh:
            r.paths = []  # one in flight holds its files in its commit, never in the checkout
        if _git(home, "cat-file", "-e", f"{r.tip}^{{commit}}") is None:
            return [
                f"{r.remote}'s {trunk} is at {r.tip[:7]}, which this clone hasn't fetched, so its "
                f"register can't be read: `git fetch {r.remote}`, then run it again"
            ]
        text = register_file.read(home, r.tip)
        was = _shown_text(home, r.tip, conf) or ""
        made, why = _backend_edit(was)
        plan = _move_plan(home, text, retiring=True)
        report.update({k: plan[k] for k in ("entries", "already", "notes")})
        report["config"] = "".join(difflib.unified_diff(
            was.splitlines(keepends=True), (made or was).splitlines(keepends=True),
            f"a/{conf}", f"b/{conf}",
        ))  # fmt: skip
        held.update(plan=plan, made=made)
        found = plan["refusals"] + ([why] if why else [])
        if not found:
            r.terms = _move_terms(plan, made)
        return found

    def before() -> str | None:
        plan = held["plan"]
        reasons = {
            i: f"removed from {trunk}'s register in "
            + (_git(home, "log", "-1", "--format=%h", "-S", f"## [{i}]", r.tip, "--", reg) or "?")
            for i in plan["retire"]
        }
        if why := _move_file(home, plan, reasons):
            return (f"filing stopped: {why}. Nothing is proposed, and {trunk}'s {reg} is still the "
                    "register: run it again, which files nothing twice")  # fmt: skip
        if r.fresh:
            Path(home, conf).write_bytes(held["made"].encode("utf-8"))
            (home / reg).unlink(missing_ok=True)
        return None

    def shown(question: str, preview: str) -> tuple[str, str]:
        plan = held.get("plan")
        if plan is None:
            return question, preview
        count = _move_count(plan) + (f", retire {len(plan['retire'])}" if plan["retire"] else "")
        if r.fresh:
            clause = land_record._record_clause(r).replace(
                "commit them as", f"commit the config's edit and {reg}'s removal as", 1
            )
            question = f"{MOVE_SUBJECT}: {count} on {repo} as issues, then {clause}? (yes / no)"
            line = (f'Proposed: "{MOVE_SUBJECT}" on a branch of its own, into {trunk}, setting '
                    f'[register] backend = "issues" and removing {reg}')  # fmt: skip
        else:
            question = (
                f"{MOVE_SUBJECT}: {count} on {repo} as {trunk}'s register now has them, "
                f"then {question[0].lower()}{question[1:]}"
            )
            line = f"Goes on with {r.entry.get('url') or r.entry['branch']}"
        return question, _move_preview(report, repo, line)

    r.prepare, r.before, r.shown = prepare, before, shown
    r.remade = lambda: {conf: held["made"], reg: None}
    return r


def cmd_register_move(
    root: Path, to: str = "github", check_only: bool = False, approved: str | None = None
) -> int:
    """Move the base branch's register file to GitHub issues behind one yes (589): every entry
    filed under its own id through `register_github`, then one commit, `MOVE_SUBJECT`, of the
    config with `[register] backend = "issues"` (`_backend_edit()`) and the register file removed,
    on the base branch here, or proposed through a pull request of its own where the base branch's
    `[git] land` is `"pr"` (`land_record._record_pr()`, a record of kind `register`).

    Every refusal comes before the first write: a tracker that isn't GitHub, a register already
    on issues with no move in flight, a main checkout that isn't clean or on the base branch, a
    run from a change's worktree, GitHub unreadable, an id GitHub holds with other text this move
    didn't file, and an entry that wouldn't read back. `--check` writes nothing but
    `REGISTER_CACHE`: what it moves, where, the config's diff, the question and the key its yes
    covers (`approves`), which the run takes back in `approved`. A run holds `_main_lock()` from
    GitHub's fresh read to the commit, and a rerun after a stop files nothing twice
    (`REGISTER_SENDS`)."""
    home = main_root(root)
    cfg = load_config(home)[0]
    trunk = cfg["git"]["base"]
    reg, conf = f"{work_rel(home)}/{INBOX}", f"{HOST_DIR}/config.toml"
    report: dict = {"subject": MOVE_SUBJECT, "land": None, "entries": [], "already": [],
                    "notes": [], "config": "", "refusals": [], "question": None, "preview": None,
                    "approves": None, "sha": None}  # fmt: skip
    refusals = report["refusals"]

    def emit(code: int) -> int:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return code

    if to != "github":
        refusals.append(f"the register moves only to github, not {to!r}")
    if root.resolve() != home.resolve():
        refusals.append(f"run it from the main checkout ({home}), not a change's worktree")
    if why := trunk_refusal(home, trunk, cfg["git"]["base_source"]):
        refusals.append(why)
    elif _git(home, "branch", "--show-current") != trunk:
        refusals.append(f"the main checkout ({home}) isn't on {trunk}")
    base = base_config(home)
    in_flight = "register" in record_proposals(home)
    if (target := base["archive"]["target"]) != "github":
        refusals.append(f"{trunk}'s archive.target is {target!r}: the register moves only to "
                        'GitHub issues, which need archive.target = "github"')  # fmt: skip
    elif base["register"]["backend"] == "issues" and not in_flight:
        refusals.append(f'{trunk}\'s [register] backend is "issues" already: the register is on '
                        "GitHub issues")  # fmt: skip
    # What a proposal that stopped before putting the checkout back left is its own (R12).
    left = (record_proposals(home).get("register") or {}).get("cleared") is False
    status = [(xy, p) for xy, p in _status_entries(home) if not (left and p in (reg, conf))]
    if any(xy != "??" or p in (reg, conf) for xy, p in status):
        refusals.append(f"the main checkout ({home}) has uncommitted changes: commit them or set "
                        "them aside, and run it again")  # fmt: skip
    land = report["land"] = _base_land(home, cfg)
    if not in_flight and (why := _base_land_refusal(home, cfg)):
        refusals.append(why)
    if refusals:
        return emit(1)
    repo = _move_repo(home, cfg)
    r = None
    if land != LAND_MODES[0] or in_flight:
        r = _move_record(home, cfg, report, repo, check_only, approved)
        with nullcontext() if check_only else closing._main_lock(home):
            code = land_record._record_pr(r, [], [])
        if code is not None:
            if code and not check_only and (r.entry or {}).get("cleared") is not False:
                # What `before()` wrote and no commit kept goes back as `HEAD` has it.
                _git(home, "--literal-pathspecs", "checkout", "-q", "HEAD", "--", *r.paths)
            _BASE_CONFIGS.clear()
            return code
        for key in ("done", "state", "pr", "skipped", "asks"):
            report.pop(key, None)
        report["land"] = land
    with nullcontext() if check_only else closing._main_lock(home):
        text = register_file.read(home, f"refs/heads/{trunk}")
        was = _shown_text(home, f"refs/heads/{trunk}", conf) or ""
        made, why = _backend_edit(was)
        plan = _move_plan(home, text)
        refusals += plan["refusals"] + ([why] if why else [])
        report.update({k: plan[k] for k in ("entries", "already", "notes")})
        report["config"] = "".join(difflib.unified_diff(
            was.splitlines(keepends=True), (made or was).splitlines(keepends=True),
            f"a/{conf}", f"b/{conf}",
        ))  # fmt: skip
        if refusals:
            return emit(1)
        terms = {**_move_terms(plan, made), "land": land, "base": trunk, "subject": MOVE_SUBJECT}
        key = hashlib.sha256(json.dumps(terms, sort_keys=True).encode("utf-8")).hexdigest()[:16]
        tracked = _git(home, "cat-file", "-e", f"HEAD:{reg}") is not None
        if check_only:
            gone = f" and removing {reg}" if tracked else ""
            commit = (f'Commit: "{MOVE_SUBJECT}" on {trunk}, setting [register] backend = '
                      f'"issues"{gone}')  # fmt: skip
            report.update(
                question=f"{MOVE_SUBJECT}: {_move_count(plan)} on {repo} as issues, then commit "
                f'"{MOVE_SUBJECT}" on {trunk}, setting [register] backend = "issues"{gone}? '
                "(yes / no)",
                preview=_move_preview(report, repo, commit),
                approves=key,
            )
            return emit(0)
        if approved != key:
            refusals.append("no yes covers this register as it is now: the register, the config "
                            "or where it lands changed since the question, or none was asked. "
                            "Run `register --to github --check` and ask again")  # fmt: skip
            return emit(1)
        if why := _move_file(home, plan):
            refusals.append(
                f"filing stopped: {why}. Nothing is committed, and {trunk}'s {reg} is still the "
                "register: run it again, which files nothing twice"
            )
            return emit(1)
        code = _move_commit(home, report, made, [conf, *([reg] if tracked else [])])
        if code == 0 and r is not None:
            land_record._leave_record(r, report)
    _BASE_CONFIGS.clear()
    return emit(code)


@command(
    "register",
    "move the base branch's register file to GitHub issues, behind one yes",
    arg("--to", required=True, choices=["github"], help="where the register goes: github"),
    arg("--check", action="store_true", help="write nothing: what it moves, and its question"),
    arg("--approved", help="the key `--check` printed with the question the person said yes to"),
)
def cli_register(root: Path, home: Path, args) -> int:
    return cmd_register_move(root, args.to, args.check, args.approved)


def _load_updates():
    """`scripts/updates.py`, the update check, bound like closing: apart so a change to it reads
    that file alone."""
    spec = importlib.util.spec_from_file_location(
        "sdlc_updates", PLUGIN_DIR / "scripts" / "updates.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.sdlc = _Names(globals())
    return mod


updates = _load_updates()


def _load_ci_reading():
    """`scripts/ci_reading.py`, the base branch's CI reading, bound like closing. Not `ci.py`:
    `ci` is a local name where `status` and ship's question read it."""
    spec = importlib.util.spec_from_file_location(
        "sdlc_ci_reading", PLUGIN_DIR / "scripts" / "ci_reading.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.sdlc = _Names(globals())
    return mod


ci_reading = _load_ci_reading()


def _load_pr_reading():
    """`scripts/pr_reading.py`, what GitHub says of a proposed change now, bound like closing."""
    spec = importlib.util.spec_from_file_location(
        "sdlc_pr_reading", PLUGIN_DIR / "scripts" / "pr_reading.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.sdlc = _Names(globals())
    return mod


pr_reading = _load_pr_reading()


def _load_upstream():
    """`scripts/upstream.py`, a bug in the plugin filed on its own repo, bound like closing."""
    spec = importlib.util.spec_from_file_location(
        "sdlc_upstream", PLUGIN_DIR / "scripts" / "upstream.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.sdlc = _Names(globals())
    return mod


upstream = _load_upstream()


def _load_pull_review():
    """`scripts/pull_review.py`, a teammate's pull request reviewed on a yes, bound like closing."""
    spec = importlib.util.spec_from_file_location(
        "sdlc_pull_review", PLUGIN_DIR / "scripts" / "pull_review.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.sdlc = _Names(globals())
    return mod


pull_review = _load_pull_review()


def _load_board():
    """`scripts/board.py`, the dashboard's server, bound like retro but loaded only when `board`
    runs: no other command pays for it."""
    spec = importlib.util.spec_from_file_location("sdlc_board", PLUGIN_DIR / "scripts" / "board.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.sdlc = _Names(globals())
    return mod


@command(
    "close",
    "land a shipped change on main, or record a dropped one there; mirror it, remove its "
    "folder, worktree and branch",
    arg("id", nargs="?", help="the change, e.g. 023 (default: this checkout's)"),
    arg("--check", action="store_true", help="preconditions only, write nothing"),
    arg(
        "--unrecorded",
        action="store_true",
        help="finish a change its pull request merged in another shape, which nothing counts",
    ),
    arg(
        "--approved",
        metavar="KEY",
        help="--check's `approves`, once its question was answered yes: the deploy and cleanup "
        "commands it named, and the commits it named to fold",
    ),
    arg(
        "--way",
        choices=("pr", "direct"),
        default="pr",
        help="`direct` for the answer `yes, land it directly`, with its `direct.approves` (682)",
    ),
)
def cli_close(root: Path, home: Path, args) -> int:
    return closing.cmd_close(root, args.id, args.check, args.unrecorded, args.approved, args.way)


@command(
    "retro",
    "what the retrospective counts since the last one, as JSON; writes nothing",
    arg("--metrics", action="store_true", help=METRICS_HELP),
    arg("--report", action="store_true", help="the report retro-commit would write, as Markdown"),
    arg(
        "--insights",
        action="store_true",
        help="each synthesis question with its pillar's figures, as JSON; runs no host command",
    ),
)
def cli_retro(root: Path, home: Path, args) -> int:
    return retro.cmd_retro(root, args.metrics, args.report, args.insights)


@command(
    "tune",
    "each config key with its value, its default and the figures this repo's history holds for "
    "it, as JSON; writes nothing and runs no host command",
)
def cli_tune(root: Path, home: Path, args) -> int:
    return retro.cmd_tune(root)


@command(
    "survey",
    "the costliest test files and code units the last retrospective report ranks, joined by path "
    "from git, with /sdlc:survey's question, as JSON; writes nothing and runs no host command",
    arg("--tests", type=int, default=retro.SURVEY_TESTS, metavar="N", help="at most N test files"),
    arg("--code", type=int, default=retro.SURVEY_CODE, metavar="N", help="at most N code units"),
    arg("--unit", help="rank code units by the indicator rows in this unit"),
    arg("--paths", nargs="+", metavar="PATH", help="only what is under these, as [review] lists"),
    arg("path", nargs="*", help="as --paths, joined to any it names"),
)
def cli_survey(root: Path, home: Path, args) -> int:
    paths = [*(args.paths or []), *args.path] or None
    return retro.cmd_survey(root, args.tests, args.code, args.unit, paths)


@command(
    "records",
    "rebuild the change records' SQLite file in the git common dir from history and run one "
    "read-only query on it, as JSON; writes nothing in a checkout",
    arg("query", nargs="?", help="one SQL statement that only reads"),
    arg("--schema", action="store_true", help="each table's CREATE statement, building nothing"),
)
def cli_records(root: Path, home: Path, args) -> int:
    return retro.cmd_records(root, args.query, args.schema)


@command(
    "survey-report",
    "a fresh path for /sdlc:survey's report under .sdlc/reports/, which ignores itself; writes "
    "no report",
)
def cli_survey_report(root: Path, home: Path, args) -> int:
    return retro.cmd_survey_report(root)


def cmd_branch_figures(root: Path, branch: str, since: str) -> int:
    """What the transcripts in this repo's folders (`_project_dirs()`) say was spent on `branch`
    from `since` on (`metrics.branch_figures()`, 584 R13), as JSON: `figures`, or null with `why`
    when `metrics.transcripts` is off or no entry is on the branch since then. `factory.py spike`
    runs it as a spike ends, so transcripts are read by `metrics.py` alone. Read-only, but out of
    `READ_ONLY`: the factory runs it, never a skill."""
    out = {"branch": branch, "since": since, "figures": None, "why": None}
    try:
        datetime.fromisoformat(since.replace("Z", "+00:00"))
    except ValueError:
        out["why"] = f"--since {since!r} isn't an ISO time, as 2026-12-26T01:48:00Z"
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 1
    if not load_config(root)[0]["metrics"]["transcripts"]:
        out["why"] = "metrics.transcripts is off"
    else:
        out["figures"] = metrics.branch_figures(_project_dirs(main_root(root)), branch, since)
        if out["figures"] is None:
            out["why"] = f"no transcript entry is on {branch} since {since}"
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


@command(
    "branch-figures",
    "the tokens and minutes this repo's transcripts spent on a branch since a time, as JSON; "
    "writes nothing",
    arg("branch", help="the branch, e.g. sdlc-spike/2026-12-26-10"),
    arg("--since", required=True, help="an ISO time in UTC, e.g. 2026-12-26T01:48:00Z"),
)
def cli_branch_figures(root: Path, home: Path, args) -> int:
    return cmd_branch_figures(root, args.branch, args.since)


@command(
    "hosts",
    "the host repos the retrospective reads, from the plugin's own repo's host list, with their "
    "paths and where each was read, and the installed repos the list doesn't name; writes nothing "
    "but, with --fetch, each host's remote-tracking base",
    arg(
        "--fetch",
        action="store_true",
        help="first fetch each read host's base branch into its remote-tracking ref alone, never "
        "its working tree or a local branch, running no host hook",
    ),
)
def cli_hosts(root: Path, home: Path, args) -> int:
    return retro.cmd_hosts(root, args.fetch)


@command(
    "harness",
    "record what this Claude Code install offers (its version, commands, flags and plugins) in "
    ".sdlc/reports/harness-<date>.json, never committed",
    arg(
        "--probe",
        action="store_true",
        help="add the built-in tools, commands and agents a session gets: one paid claude -p call",
    ),
)
def cli_harness(root: Path, home: Path, args) -> int:
    return retro.cmd_harness(root, args.probe)


@command(
    "retro-commit",
    "commit the direction doc, the inbox and the report as `Retrospective <date>`, the insights "
    "draft rendered into the report",
    arg("--from", dest="source", type=Path, metavar="FILE",
        help="its seeds to file, and Set lines for the re-rank"),
    arg("--check", action="store_true", help="write nothing: how it lands, and its question"),
    arg("--approved", help=RECORD_KEY_HELP),
)  # fmt: skip
def cli_retro_commit(root: Path, home: Path, args) -> int:
    return retro.cmd_retro_commit(root, None, args.source, args.check, args.approved)


@command(
    "board",
    "serve the dashboard of every open change on 127.0.0.1; writes nothing",
    arg("--port", type=int, default=5170),
)
def cli_board(root: Path, home: Path, args) -> int:
    return _load_board().cmd_board(root, args.port)


def first_paragraph(body: str, heading: str) -> str:
    """The first paragraph under `## <heading>`, on one line; "" when there is none."""
    lines: list[str] = []
    inside = False
    for line in body.splitlines():
        if line.startswith("## "):
            if inside:
                break
            inside = line[3:].strip() == heading
        elif inside and line.strip():
            lines.append(line.strip())
        elif inside and lines:
            break
    return " ".join(lines)


def bash_commands(text: str) -> list[str]:
    """Every command in a skill's bash blocks, split the way permission rules match them: on
    `&&`, `||`, `;` and `|`, with a `$(...)` checked as a command of its own. The tests check each
    skill's rules against this, and the retrospective counts with it."""
    found = []
    for block in re.findall(r"```bash\n(.*?)```", text, re.S):
        joined = re.sub(r"\\\n\s*", " ", block)
        for line in joined.splitlines():
            line = re.sub(r"\s+#\s.*$", "", line).strip()
            for part in [*SEPARATORS.split(line), *re.findall(r"\$\(([^()]*)\)", line)]:
                part = part.strip()
                if part and not part.startswith("<"):  # `<build>`: the repo's own command
                    found.append(part)
    return found


def _days_between(start: str, end: str) -> int | None:
    try:
        return (date.fromisoformat(end) - date.fromisoformat(start)).days
    except ValueError:
        return None


def retrospectives(home: Path, trunk: str | None) -> list[dict]:
    """Every `Retrospective YYYY-MM-DD` commit on the base branch's first-parent line, newest
    first: each one the boundary of the next. retro-commit writes the subject, so it is never a
    guess. One that landed through a pull request names the commit its figures were counted to
    (`Sdlc-Counted`, 554), which GitHub put it well after: its row holds that as `counted`, the
    whole sha, and `counted_at`, when it was counted. `window_start()` reads it. Two that counted
    the same window are one row, the newer's, `counted` the furthest either counted to."""
    if not trunk:
        return []
    # Each record opens with RS, never split on a newline: a trailer value git leaves folded onto
    # a second line is any commit's to write. A row that still won't read as five fields is none.
    fmt = "%x1e%H%x00%h%x00%aI%x00%s%x00%(trailers:key=Sdlc-Counted,valueonly,separator=%x20)"
    log = _git(home, "log", "--first-parent", f"--format={fmt}", trunk) or ""
    line = [
        row for row in (r.strip("\n").split("\x00") for r in log.split("\x1e")) if len(row) == 5
    ]
    place = {row[0]: at for at, row in enumerate(line)}  # 0 is the tip, so a larger one is older
    found: list[dict] = []
    group: dict = {}  # the last row's window: the least and the furthest its retrospectives counted
    for at, (_, sha, counted_at, subject, counted) in enumerate(line):
        m = RETRO_RE.match(subject)
        if not m:
            continue
        # A line that names no earlier commit of the base branch counts for nothing, and one that
        # runs on, or two, name no one commit.
        edge = place.get(counted.strip() if len(counted.split()) == 1 else "", at)
        edge = edge if edge > at else at
        if found and at < group["least"]:
            # Landed after the newer one was counted, so the newer one never saw it.
            group["least"] = max(group["least"], edge)
            if edge < group["edge"]:
                group.update(edge=edge, counted_at=counted_at)
        else:
            group = {"at": at, "edge": edge, "least": edge, "counted_at": counted_at}
            found.append({"sha": sha, "date": m.group(1)})
        if group["edge"] != group["at"]:
            found[-1].update(counted=line[group["edge"]][0], counted_at=group["counted_at"])
    return found


def window_start(since: dict | None) -> str | None:
    """The commit the window after the retrospective `since` starts at: the one it counted to, or
    its own (554). What it wrote (its report, the docs as it left them) is read at `sha`."""
    return (since.get("counted") or since["sha"]) if since else None


def last_retrospective(home: Path, trunk: str | None) -> dict | None:
    """The newest retrospective, the boundary of the next one."""
    return next(iter(retrospectives(home, trunk)), None)


def _release_tags(home: Path, cfg: dict, since: dict | None) -> list[dict]:
    """The release tags on the base branch after the last retrospective, oldest first, each with
    its `unit` (None for the implicit one). A tag is a unit's only when its anchored pattern
    matches it (`release_tag_patterns()`), so `v*` never takes another unit's `v-reader-…`."""
    trunk = cfg["git"]["base"]
    if not trunk:
        return []
    patterns = release_tag_patterns(cfg)
    fmt = "--format=%(refname:short)%00%(creatordate:short)"
    globs = list(dict.fromkeys(p["glob"] for p in patterns))
    listed = _git(home, "tag", "--merged", trunk, "--list", *globs, "--sort=creatordate", fmt)
    tags, start = [], window_start(since)
    for line in (listed or "").splitlines():
        tag, _, when = line.partition("\x00")
        unit = _tag_unit(patterns, tag)
        if not tag or unit is False:
            continue
        older = start and _git(home, "merge-base", "--is-ancestor", tag, start) is not None
        if not older:
            tags.append({"tag": tag, "date": when, "unit": unit})
    return tags


def _tag_unit(patterns: list[dict], tag: str) -> str | None | bool:
    """The unit whose tag `tag` is (None for the implicit unit), or False when it is none's: a
    named unit's anchored pattern decides; the implicit unit's glob, as before units."""
    for p in patterns:
        named = p["name"] is not None and p["regex"]
        if p["regex"].match(tag) if named else fnmatch.fnmatchcase(tag, p["glob"]):
            return p["name"]
    return False


# A goal is `- G1. …`, a milestone `### M1. …` and a proposed intent `- I1. …` (a title a
# retrospective proposed for `/sdlc:intent`), in the direction doc; an outcome is `- O1. …`,
# in the product doc. A closed one is struck with its status after it: `~~M2. …~~ Done:
# <evidence>`, `Dropped: <reason>`, `Revised → M5: <reason>`. The ids are in the lines people
# read, so there is no second copy to drift.
ITEM_RE = re.compile(
    r"^(?P<mark>- |### )(?P<struck>~~)?(?P<id>[GMOI]\d+)\. (?P<title>.+?)(?:~~)?"
    r"(?:\s+(?P<status>Done|Dropped|Revised)(?: → (?P<successor>[GMOI]\d+))?:\s*(?P<reason>.*))?$"
)
# Each kind of id: its name, the mark it's written with, and the doc that holds it.
ITEM_KINDS = {
    "G": ("goal", "- ", "the direction doc"),
    "M": ("milestone", "### ", "the direction doc"),
    "O": ("outcome", "- ", "the product doc"),
    "I": ("intent", "- ", "the direction doc"),
}
ITEM_FORMS = {"- ": "`- {id}.` list items", "### ": "`### {id}.` headings"}
# An item's short name, a bold lead after its id: `- O1. **First closed change.** …`. The skills
# show it beside the id, so a person never has to remember what O3 was. Open outcomes need one.
NAME_RE = re.compile(r"^\*\*(?P<name>[^*]+?)\.?\*\*\.?\s*")
GROUPS_RE = re.compile(r"^Groups:\s*(.+)$")
# What a goal or milestone answers to, which `retro` checks against the open outcomes: a goal ends
# with the outcomes it serves, `- G1. … (O1, O3)`; a milestone has a `Serves:` line beside its
# `Groups:`, naming its goal, outcomes or both. Optional, and never a problem: an uncited item is
# reported by `retro`, not refused.
CITES_RE = re.compile(r"\((O\d+(?:\s*,\s*O\d+)*)\)\s*$")
SERVES_RE = re.compile(r"^Serves:\s*(.+)$")
SERVES_ID_RE = re.compile(r"\b[GO]\d+\b")
GROUP_CHANGE_RE = re.compile(r"\b(\d{3,})(?:-[a-z0-9][a-z0-9-]*)?\b")


def _goal_cites(text: str) -> list[str]:
    """The outcome ids a goal's text ends with, `(O1, O3)`, in order; [] for any other ending."""
    cites = CITES_RE.search(text)
    return [o.strip() for o in cites[1].split(",")] if cites else []


def direction_items(text: str) -> dict:
    """The goals, milestones and proposed intents a direction doc holds, by id, with each one's
    status and what a milestone groups. What's wrong with them is under `problems`, never raised:
    a doc with no ids at all (one written before ids existed, or by hand) is simply empty."""
    return doc_items(text, "GMI")


def product_items(text: str) -> dict:
    """The outcomes a product doc holds, by id, with each one's status: the only lines of it the
    plugin reads. The rest is the host's prose."""
    return doc_items(text, "O")


def doc_items(text: str, kinds: str) -> dict:
    """The ids of `kinds` (of `G`, `M`, `O`, `I`) a doc holds, with their statuses. An id written
    with the wrong mark, or of a kind this doc doesn't hold, is a problem and is skipped."""
    items: list[dict] = []
    problems: list[str] = []
    current: dict | None = None
    cited: set[str] = set()
    # A goal wrapped onto indented lines, with the text so far: its citation ends the last one.
    goal: tuple[dict, str] | None = None
    fenced = False
    for line in text.splitlines():
        # An example in a fence is the format shown, not an item.
        if FENCE_RE.match(line):
            fenced = not fenced
            continue
        if fenced:
            continue
        m = ITEM_RE.match(line.rstrip())
        if m:
            goal = None
            letter = m["id"][0]
            kind, mark, belongs = ITEM_KINDS[letter]
            # Skipped either way, it would never be tracked, so say so rather than pass over it.
            if letter not in kinds:
                problems.append(f"{m['id']} is in the wrong doc: {kind}s belong in {belongs}")
                current = None
                continue
            if m["mark"] != mark:
                form = ITEM_FORMS[mark].format(id=f"{letter}1")
                problems.append(f"{m['id']} is written as the other kind; {kind}s are {form}")
                current = None
                continue
            struck = bool(m["struck"])
            # An open item's status words are its own text: only a struck one has a status.
            title = m["title"] if struck else line.rstrip().split(f"{m['id']}. ", 1)[1]
            named = NAME_RE.match(title)
            if named:
                title = title[named.end() :]
            item = {
                "id": m["id"],
                "kind": kind,
                "name": named["name"].strip() if named else "",
                "title": title.strip(),
                "status": (m["status"] or "").lower() if struck else "open",
                "reason": (m["reason"] or "").strip() if struck else "",
                "successor": m["successor"] if struck else None,
                "groups": {"changes": [], "seeds": []},
                "serves": [],
            }
            if kind == "goal":
                item["serves"] = _goal_cites(item["title"])
            # A struck goal's wrapped lines are its reason's, never its title's.
            goal = (item, item["title"]) if kind == "goal" and not struck else None
            status = item["status"]
            if m["struck"] and not m["status"]:
                problems.append(f"{m['id']} is struck through with no Done, Dropped or Revised")
            elif status in ("dropped", "revised") and not item["reason"]:
                problems.append(f"{m['id']} is {status} without a reason")
            if kind == "outcome" and status == "open" and not item["name"]:
                problems.append(f"{m['id']} has no short name: write `- {m['id']}. **<name>.** …`")
            if any(i["id"] == m["id"] for i in items):
                problems.append(f"{m['id']} is used twice")
            items.append(item)
            current = item if kind == "milestone" else None
            continue
        if goal and line[:1].isspace() and line.strip():
            goal = (goal[0], f"{goal[1]} {line.strip()}")
            goal[0]["serves"] = _goal_cites(goal[1])
            continue
        goal = None
        if line.startswith("#"):
            current = None
        g = GROUPS_RE.match(line.strip())
        if g and current and not any(current["groups"].values()):
            # Seeds by quoted title or bare id, then change numbers from what's left, so an id's
            # year is never read as a change.
            current["groups"]["seeds"] = refs_in(g[1])
            rest = ENTRY_ID_TOKEN_RE.sub("", re.sub(r'"[^"]*"', "", g[1]))
            current["groups"]["changes"] = GROUP_CHANGE_RE.findall(rest)
        s = SERVES_RE.match(line.strip())
        if s and current and current["id"] not in cited:
            # The first `Serves:` line under a milestone, as with `Groups:`.
            cited.add(current["id"])
            current["serves"] = SERVES_ID_RE.findall(s[1])
    ids = {i["id"] for i in items}
    for item in items:
        if item["status"] == "revised" and item["successor"] not in ids:
            problems.append(
                f"{item['id']} is revised to {item['successor']}, which isn't in the doc"
            )
    highest = {
        k: max((int(i["id"][1:]) for i in items if i["id"][0] == k), default=0) for k in kinds
    }
    return {
        "items": items,
        "problems": problems,
        "next_ids": {k: f"{k}{n + 1}" for k, n in highest.items()},
    }


def retired_entries(home: Path, trunk: str | None, since: str | None = None) -> list[dict]:
    """Every entry a `Retire` part of a first-parent subject on `trunk` names, since `since` when
    given (`inbox-commit`'s `File a; Retire b, c`), oldest first: its `id`, and its `title` when
    the register held it just before that commit. [] with no `trunk`."""
    if not trunk:
        return []
    span = f"{since}..{trunk}" if since else trunk
    log = _git(home, "log", "--first-parent", "--reverse", "--format=%H%x00%s", span) or ""
    rel = f"{work_rel(home)}/{INBOX}"
    out: list[dict] = []
    for line in log.splitlines():
        sha, _, subject = line.partition("\x00")
        ids = [
            ident.strip()
            for part in subject.split("; ")
            if part.startswith("Retire ")
            for ident in part[len("Retire ") :].split(",")
            if ident.strip()
        ]
        if not ids:
            continue
        before = {e["id"]: e for e in parse_entries(_git(home, "show", f"{sha}^:{rel}") or "")}
        for ident in ids:
            entry = before.get(ident)
            out.append({"id": ident, **({"title": entry["title"]} if entry else {})})
    return out


def _shipped_refs(rec: dict) -> list[str]:
    """Every seed a closed change shipped: its `idea:` (`ideas_of()`), the bugs its intent's
    `fixes:` names, and the ids its `Close` commit's `Sdlc-Fixes:` trailers name, both read, so a
    change whose intent line was lost still counts."""
    trailed = list(((rec.get("metrics") or {}).get("fixes")) or {})
    return [*ideas_of(rec), *(rec.get("fixes") or []), *trailed]


def _milestone_verdicts(
    home: Path,
    items: list[dict],
    open_names: list[str],
    trunk: str | None,
    history: list[dict] | None = None,
    retired: Callable[[], list[dict]] | None = None,
) -> dict:
    """What each open milestone's grouped seeds and changes have become, from history: a change
    closed (with when), still open, or unknown; a seed still in the register, shipped by the change
    whose `idea:` names it or that fixed it (`_shipped_refs()`, a fix matched id to id alone),
    dropped when gone from the register and an `inbox-commit` `Retire`
    named it (`retired_entries()`, walked only when a seed has gone), or vanished with none of
    these. `history`, every closed change, when the caller has walked it already. `retired`, when
    given, adds the entries (`id`, `title`) retired elsewhere, called only when a seed has gone:
    retro's, the marks on GitHub issues (590 R12); `next_up()` gives none, so it stays offline."""
    wanted = [i for i in items if i["kind"] == "milestone" and i["status"] == "open"]
    if not wanted:
        return {}
    if history is None:
        history = closed_changes(home, None, trunk)
    entries = inbox_entries(home)
    gone_ones: list[dict] | None = None
    out: dict[str, list[dict]] = {}
    for item in wanted:
        rows = []
        for ident in item["groups"]["changes"]:
            closed = next((c for c in history if names_change(c["name"], ident)), None)
            if closed:
                rows.append({"entry": ident, "kind": "change", "verdict": "closed",
                             "change": closed["name"], "date": closed["close_date"]})  # fmt: skip
            elif any(names_change(n, ident) for n in open_names):
                rows.append({"entry": ident, "kind": "change", "verdict": "open"})
            else:
                rows.append({"entry": ident, "kind": "change", "verdict": "unknown"})
        for seed in item["groups"]["seeds"]:
            # A shipped change's `idea:` and the `Groups:` line each name the seed by id or by
            # title, compared as written: id to id, title to title. A bug the change fixed is
            # named by id alone, on its intent's `fixes:` or its `Close` commit's `Sdlc-Fixes:`.
            shipped = next(
                (c for c in history if any(same_ref(i, seed) for i in _shipped_refs(c))),
                None,
            )
            if shipped:
                rows.append({"entry": seed, "kind": "seed", "verdict": "shipped",
                             "change": shipped["name"], "date": shipped["close_date"]})  # fmt: skip
            elif any(ref_matches(seed, e) for e in entries):
                rows.append({"entry": seed, "kind": "seed", "verdict": "open"})
            else:
                if gone_ones is None:
                    gone_ones = [
                        {"id": e["id"], "title": e.get("title") or ""}
                        for e in retired_entries(home, trunk)
                    ] + (retired() if retired else [])
                gone = any(ref_matches(seed, e) for e in gone_ones)
                rows.append({"entry": seed, "kind": "seed",
                             "verdict": "dropped" if gone else "vanished"})  # fmt: skip
        out[item["id"]] = rows
    return out


def _direction_text(home: Path, cfg: dict) -> str:
    path = home / cfg["docs"]["direction"]
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def direction_open(home: Path, cfg: dict) -> dict:
    """The direction doc's open goals and milestones, for the factory's autopilot (231 R1): each
    one's `id`, `name`, `title` and `serves`, and a milestone's `seeds`, the register ids its
    `Groups:` line names that are still open in the register (`ref_matches()`), in its order; and
    the doc's `problems`. Its open proposed intents apart, under `intents`, each `{id, title}`,
    for `/sdlc:intent I<n>` (341 R2). A struck item is never listed; with no doc, every list is
    empty."""
    doc = direction_items(_direction_text(home, cfg))
    entries = [e for e in inbox_entries(home) if not is_nit(e) and e.get("id")]
    out: dict[str, list] = {"goals": [], "milestones": [], "intents": [],
                            "problems": list(doc["problems"])}  # fmt: skip
    for item in doc["items"]:
        if item["status"] != "open":
            continue
        if item["kind"] == "intent":
            out["intents"].append({"id": item["id"], "title": item["title"]})
            continue
        row = {k: item[k] for k in ("id", "name", "title", "serves")}
        if item["kind"] == "milestone":
            seeds = [e["id"] for ref in item["groups"]["seeds"] for e in entries
                     if ref_matches(ref, e)]  # fmt: skip
            out["milestones"].append({**row, "seeds": list(dict.fromkeys(seeds))})
        else:
            out["goals"].append(row)
    return out


# What `status` puts forward once the open changes are done, in this order, each candidate once
# under the first rule it meets. A fixed order a person can argue with line by line, never a
# score; the status skill weighs it against the open changes, release and retro.
NEXT_RULES = (
    ("priority", "ideas and bugs marked Priority: high, bugs most severe first, then oldest"),
    ("bug", "entries tagged [bug], most severe first, then oldest"),
    ("milestone", "each open milestone's first grouped seed that is ready, in the doc's order"),
    ("series", "ready seeds whose After: seeds have all left the register, oldest first"),
    ("nits", "open nits of cost S, one line per theme, oldest theme first"),
    ("idea", "every other ready idea, oldest first"),
    ("low", "ideas and bugs marked Priority: low, oldest first"),
)
# What's ready to build: what a person or a review already weighed (marked high, a bug, placed in
# a milestone or a series, a nit's cost). The other rules' seeds need the person to decide whether
# they're worth building at all.
READY_RULES = ("priority", "bug", "milestone", "series", "nits")
NEXT_SHOWN = 10
# The theme an entry without a `Theme:` line is counted under, printed last.
NO_THEME = "(no theme)"


def _seed_state(entry: dict, open_titles: set[str], building: set[str]) -> str:
    """`building` (tagged so, or named by an open change's `idea:`), `waiting` (a seed its
    `After:` names is still open), or `ready`."""
    if is_building(entry) or entry["title"] in building:
        return "building"
    if any(t in open_titles for t in entry["after"]):
        return "waiting"
    return "ready"


def _after_loops(waiting: dict[str, list[str]]) -> list[list[str]]:
    """Each set of waiting seeds that wait on each other, through any of their `After:` titles,
    once, in the order first met, each set in register order."""

    def reach(start: str) -> set[str]:
        found: set[str] = set()
        stack = [start]
        while stack:
            for t in waiting[stack.pop()]:
                if t in waiting and t not in found:
                    found.add(t)
                    stack.append(t)
        return found

    reaches = {t: reach(t) for t in waiting}
    loops: list[list[str]] = []
    placed: set[str] = set()
    for t in waiting:
        if t in placed or t not in reaches[t]:
            continue
        loop = [u for u in waiting if u in reaches[t] and t in reaches[u]]
        loops.append(loop)
        placed.update(loop)
    return loops


SETUP_COMMAND = "/sdlc:setup"


def seed_command(
    rows: list[dict],
    factory: bool,
    ignored: bool | None,
    drafts: dict[str, dict] | None = None,
) -> str:
    """The command that starts a change from `rows` (Next up's seed rows, each with its `id`,
    `title` and `issues`), as one change: `/sdlc-factory:build <id…>` when the factory is enabled
    and build's seed path takes them, else `/sdlc:intent <id…>`. A group neither path can open
    names its fix instead: `/sdlc:setup` while `.sdlc/work/` is ignored, and the entry to fix
    while its `Issue:` line isn't `#N`. `drafts` is each seed draft folder's lead to its `holds`
    and `gone` (`run_records.seed_drafts()`, 846 R10): a seed another lead's draft holds names
    that draft, never a command, and a lone lead whose draft holds a group names build for the
    ids it holds, the one call `seed` takes again (306); an id that has gone is held by none.
    This is a copy of `factory.py`'s `cmd_seed()` refusals that hang on a seed alone and
    `_other_folders()`, pinned by `tests/test_factory_seed.py`; where it runs from, the main
    checkout on the base branch, is the person's to choose (284)."""
    if ignored:
        return SETUP_COMMAND
    drafts = drafts or {}
    lead = rows[0]["id"]
    for r in rows:
        holder = next(
            (d for d, held in drafts.items() if d != lead and r["id"] in held["holds"]), None
        )
        if holder:
            return f"held by seed {holder}'s draft"
    bad = [r["id"] for r in rows if r.get("issues") is None]
    if bad:
        return f"fix {', '.join(bad)}'s Issue: line (#N) first"
    refs = " ".join(r["id"] for r in rows)
    if factory and all(ENTRY_ID_RE.match(r["id"]) for r in rows):
        if len(rows) == 1 and (drafts.get(lead) or {}).get("holds"):
            refs = " ".join(drafts[lead]["holds"])
        return f"/sdlc-factory:build {refs}"
    return f"/sdlc:intent {refs}"


def seed_context(
    home: Path, reading=_UNREAD, standing: dict[str, str | None] | None = None
) -> tuple[bool, bool, dict[str, dict]]:
    """What `seed_command()` reads besides the rows, read once a call: whether build may be named
    (284), whether nothing can open at all, an ignored part of a change's folder included, since
    `new` refuses on either (335), and each live seed draft's lead to the ids it `holds` and those
    `gone` (306, 846 R11), by the register's `standing` its caller read
    (`run_records.seed_drafts()`: each open entry's id to the open change taking it, or None; with
    none, every draft holds its ids). Writes nothing; `next_up()` and `groom --group` word a
    group's command by it alike. `reading` is `ignore_reading()`'s for `home`, when the caller
    has it (`analyzed_ignores()`)."""
    factory = factory_enabled(home)[0]
    whole, hits = ignore_reading(home) if reading is _UNREAD else reading
    ignored = whole or bool(hits)
    drafts = {
        d["seed"]: {"holds": d["holds"], "gone": d["gone"]}
        for d in run_records.seed_drafts(home, time.time(), standing)
    }
    return factory, ignored, drafts


def next_up(home: Path, cfg: dict, holding: list[dict], today: date, reading=_UNREAD) -> dict:
    """What to work on once the open changes are done, from the main checkout's ideas, nits and
    direction doc, ordered by NEXT_RULES. Read-only, and a missing file adds nothing. Also the
    open milestones with nothing left in their groups, and `After:` lines that can never be met.
    `holding` is `analyze()`'s: the changes that hold a seed, the open ones and those shipped, which
    hold theirs until close takes the seed out of the register (541). `reading` is
    `ignore_reading()`'s for `home`, when the caller has it (`analyzed_ignores()`)."""
    ideas = [e for e in inbox_entries(home) if not is_nit(e)]
    nits, nit_problems = nit_entries(home)
    unread = not nits and any(p.startswith("can't be read:") for p in nit_problems)
    doc = direction_items(_direction_text(home, cfg))
    named = [
        (ref, f"{r['id']}-{r['slug']}")
        for r in holding
        for ref in [*ideas_of(r), *(r.get("fixes") or [])]
    ]
    holder = {e["title"]: next((c for ref, c in named if ref_matches(ref, e)), None) for e in ideas}
    building = {t for t, c in holder.items() if c}
    states = {e["title"]: "building" for e in ideas if is_building(e) or e["title"] in building}
    # What takes an `After:` seed (294 R2): the first open change naming it that isn't dropped,
    # which close will remove, whatever a dropped one names before it.
    live = {f"{r['id']}-{r['slug']}" for r in holding if r.get("stage") != "dropped"}
    taker = {
        e["title"]: next((c for ref, c in named if c in live and ref_matches(ref, e)), None)
        for e in ideas
    }
    open_titles = {
        e["title"] for e in ideas
        if e["title"] not in states or (holder[e["title"]] and not taker[e["title"]]
                                        and not is_building(e))
    }  # fmt: skip
    for e in ideas:
        states.setdefault(e["title"], _seed_state(e, open_titles, building))
    every = sorted((e for e in ideas if states[e["title"]] == "ready"), key=lambda e: e["date"])
    # High and low are ranked apart from the rules between them, so an entry without a
    # `Priority:` line ranks among the rest exactly as it did before there was one.
    high = [e for e in every if entry_priority(e) == "high"]
    low = [e for e in every if entry_priority(e) == "low"]
    ready = [e for e in every if entry_priority(e) not in ("high", "low")]
    known = {e["title"] for e in ideas}
    milestones = [i for i in doc["items"] if i["kind"] == "milestone" and i["status"] == "open"]
    words = severities(home, cfg)
    # An `After:` title no seed and no shipped change answers to can never be met: warned about,
    # and never "next in series". History is read only when one dangles.
    dangling = {t for e in ideas for t in e["after"] if t not in known}
    walked: list[list[dict]] = []

    def history() -> list[dict]:
        """Every closed change, walked once however many readers ask."""
        if not walked:
            walked.append(closed_changes(home, None, cfg["git"]["base"]))
        return walked[0]

    unmet: set[str] = set()
    if dangling:
        shipped = [i for c in history() for i in ideas_of(c)]
        unmet = {t for t in dangling if not any(same_ref(s, t) for s in shipped)}

    # The ids no theme's group may take: a draft's and a nit an open change takes in (306).
    # Each to what holds it (661): the change that takes a nit in, else the draft that holds it.
    by_change = _nit_claims(home, [n["id"] for n in nits]) if nits else {}
    for n in nits:
        c = next((c for ref, c in named if c in live and ref_matches(ref, n)), None)
        if c:
            by_change.setdefault(n["id"], c)
    # The register's standing (846 R10): each open entry to the open change taking it, or None;
    # none at all from a register that wasn't read, so every draft keeps its card (R12).
    standing: dict[str, str | None] | None = None
    if not unread:
        standing = {e["id"]: taker[e["title"]] for e in ideas}
        standing |= {n["id"]: by_change.get(n["id"]) for n in nits}
    factory, ignored, drafts = seed_context(home, reading, standing)
    holds = {
        i: f"seed {lead}'s draft" for lead, held in drafts.items() for i in held["holds"]
    } | by_change
    taken_ids = set(holds)
    # What can start now (455 R1): the ready ideas and bugs and the open nits, of any cost, less
    # every taken id; a waiting seed never counts. The board's Seeds button reads it.
    startable = sum(1 for e in [*every, *nits] if e["id"] not in taken_ids)

    def command(rows: list[dict]) -> str:
        return seed_command(rows, factory, ignored, drafts)

    def nits_command(theme: str) -> str:
        # Free words build can't take: intent's, unless nothing can open.
        return SETUP_COMMAND if ignored else f"/sdlc:intent pay down the [{theme}] nits"

    def seed(rule: str, label: str, e: dict) -> dict:
        row = {"rule": rule, "label": label, "title": e["title"], "id": e["id"],
               "kind": entry_kind(e), "theme": entry_theme(e), "issues": entry_issues(e),
               "age_days": _age_days({"created": e["date"]}, today)}  # fmt: skip
        # The entry's own lines, for the board's register view (287): status prints none of them.
        row |= {"severity": e["fields"].get("Severity") if is_bug(e) else None,
                "priority": entry_priority(e), "after": list(e["after"])}  # fmt: skip
        return row | {"command": command([row])}

    def kind_label(e: dict) -> str:
        return f"bug {e['fields'].get('Severity') or '?'}" if is_bug(e) else "idea"

    def by_severity(entries: list[dict]) -> list[dict]:
        return sorted(
            entries,
            key=lambda e: (severity_rank(e["fields"].get("Severity"), words), e["date"]),
        )

    items: list[dict] = []
    taken: set[str] = set()
    for rule, _ in NEXT_RULES:
        found: list[dict] = []
        if rule == "priority":
            ranked = by_severity([e for e in high if is_bug(e)])
            ranked += [e for e in high if not is_bug(e)]
            found = [seed(rule, f"priority high · {kind_label(e)}", e) for e in ranked]
        elif rule == "low":
            found = [seed(rule, f"priority low · {kind_label(e)}", e) for e in low]
        elif rule == "bug":
            bugs = by_severity([e for e in ready if is_bug(e)])
            found = [seed(rule, kind_label(e), e) for e in bugs]
        elif rule == "milestone":
            untaken = [e for e in ready if e["title"] not in taken]
            for m in milestones:
                first = next(
                    (e for ref in m["groups"]["seeds"] for e in untaken if ref_matches(ref, e)),
                    None,
                )
                if first:
                    found.append(seed(rule, f"{m['id']} ({m['name'] or m['title']})", first))
        elif rule == "series":
            found = [
                seed(rule, f'next in series after "{e["after"][-1]}"', e)
                for e in ready
                if e["after"] and not any(t in known or t in unmet for t in e["after"])
            ]
        elif rule == "nits":
            # Only the nits no open change or draft takes: a taken one is being paid down (506).
            cheap = [n for n in nits if n["cost"] == "S" and n["id"] not in taken_ids]
            themes = nits_summary(cheap, today)["themes"]
            for theme, t in sorted(themes.items(), key=lambda kv: kv[1]["oldest"] or ""):
                found.append({"rule": rule, "label": "nits",
                              "title": f"[{theme}] {t['count']} open, cost S",
                              "id": None, "kind": "nit", "theme": theme,
                              "age_days": t["age_days"],
                              "command": nits_command(theme)})  # fmt: skip
        else:
            found = [seed(rule, "idea", e) for e in ready]
        for item in found:
            if item["rule"] == "nits" or item["title"] not in taken:
                taken.add(item["title"])
                item["group"] = "ready" if rule in READY_RULES else "decide"
                items.append(item)

    # Waiting seeds are open too: a theme counts them, though none is a candidate yet.
    pending = [e for e in ideas if states[e["title"]] == "waiting"]
    # Each still-open `After:` seed, by its id (675 R3).
    ids = {e["title"]: e["id"] for e in ideas}
    waits = {e["title"]: [ids[t] for t in e["after"] if t in open_titles] for e in ideas}
    held = [
        (e, holder[e["title"]] or "tagged [building]")
        for e in ideas
        if states[e["title"]] == "building"
    ]
    themes, grouped = _next_themes(
        items, every + pending, nits, today, command, nits_command, pending, holds, held, waits
    )
    # Where each open entry has got to (675 R1, R2), over the rows the board's drawer filters.
    entries = [r for g in grouped for r in [*g["items"], *g["waiting"], *g["held"]]]
    not_started = sum(1 for r in entries if r["taken_by"] is None)

    done = []
    if milestones:
        open_names = [f"{r['id']}-{r['slug']}" for r in holding]
        verdicts = _milestone_verdicts(
            home, doc["items"], open_names, cfg["git"]["base"], history()
        )
        for m_id, rows in verdicts.items():
            if rows and all(
                r["verdict"] in ("closed", "shipped", "dropped", "vanished") for r in rows
            ):
                done.append(m_id)

    warnings = [
        f'"{e["title"]}" waits on "{t}", which is no seed or change'
        for e in ideas
        for t in e["after"]
        if t in unmet
    ]
    waiting = {e["title"]: e["after"] for e in ideas if states[e["title"]] == "waiting"}
    for loop in _after_loops(waiting):
        names = ", ".join(f'"{t}"' for t in loop)
        warnings.append(f"these seeds wait on each other, so none will come up: {names}")
    # What open changes build, by their `idea:` and `fixes:` lines, and what a legacy `[building]`
    # tag alone says is (`change` None): counted in status, listed under `--all`.
    being_built = [
        {"id": e["id"], "title": e["title"], "kind": entry_kind(e), "change": holder[e["title"]]}
        for e in ideas
        if states[e["title"]] == "building"
    ]
    return {"items": items, "done_milestones": done, "warnings": warnings, "themes": themes,
            "waiting": len(waiting), "building": being_built,
            "all": grouped, "seeds": _standings(ideas, states, holder, taker),
            "startable": startable, "not_started": not_started,
            "in_progress": len(entries) - not_started, "drafts": drafts,
            "standing": standing}  # fmt: skip


def _standings(
    ideas: list[dict], states: dict[str, str], holder: dict, taker: dict
) -> dict[str, dict]:
    """Each idea and bug, by id (294 R1): its `state`, the open change taking it
    (`change`), each title its `After:` names as `{id, title, open, change}` (`open` while it is
    still in the register, `change` the open change, not dropped, taking it), and `depends_on`,
    those changes' numbers, as text, ascending by value: the one reading of a seed's standing
    that `status --json`, the factory's seed path and `/sdlc:intent` share."""
    by_title = {e["title"]: e for e in ideas}
    out: dict[str, dict] = {}
    for e in ideas:
        after = []
        for t in e["after"]:
            seed = by_title.get(t)
            after.append({"id": seed["id"] if seed else None, "title": t,
                          "open": seed is not None, "change": taker.get(t)})  # fmt: skip
        numbers = {a["change"].split("-", 1)[0] for a in after if a["change"]}
        out[e["id"]] = {
            "state": states[e["title"]],
            "change": holder[e["title"]],
            "after": after,
            "depends_on": sorted(numbers, key=int),
        }
    return out


def _next_themes(
    items: list[dict],
    seeds: list[dict],
    nits: list[dict],
    today: date,
    command: Callable[[list[dict]], str],
    nits_command: Callable[[str], str],
    waiting: list[dict],
    taken: dict[str, str] | None = None,
    held: list[tuple[dict, str]] | None = None,
    waits: dict[str, list[str]] | None = None,
) -> tuple[list[dict], list[dict]]:
    """Every theme the open ideas and bugs (ready or waiting) and the open nits (of any cost)
    carry, each with its entries counted by kind, its oldest's age and its best-ranked line in
    `items`, ordered by that rank (a theme with no line, after those with one, oldest first), and
    NO_THEME last. And beside it, for `status --all`, each theme's entries in rank order: its
    ranked seeds, then its nits,
    with the command that takes the theme as one change, `command`'s for its ranked ideas and bugs
    then its nits, less the `taken` ids (a draft's, or a nit an open change takes in), offered
    while two or more are left, one an idea or a bug to lead it (284, 306), and its `waiting`
    seeds, in register order, with no command: none can start yet (287). Each row is a copy
    carrying `taken_by`, what `taken` says holds it, else None (661). Its `held` rows are the
    ideas and bugs a change holds, each `(entry, what holds it)` in `held`, `taken_by` that; a
    waiting or held row also carries `waits_on`, its `waits` (675 R3). A theme only held rows
    carry gets a group after the ordered ones, `themes` left as it is."""
    taken = taken or {}
    held = held or []
    waits = waits or {}
    rank = {i["id"]: n for n, i in enumerate(items) if i["id"]}
    rank_of_nits = {i["theme"]: n for n, i in enumerate(items) if i["rule"] == "nits"}
    by: dict[str, dict] = {}

    def add(theme: str | None, kind: str, raised: str, at: int | None) -> dict:
        t = by.setdefault(theme or NO_THEME, {"theme": theme or NO_THEME, "counts": {},
                                              "oldest": None, "rank": None})  # fmt: skip
        t["counts"][kind] = t["counts"].get(kind, 0) + 1
        if raised and (t["oldest"] is None or raised < t["oldest"]):
            t["oldest"] = raised
        if at is not None and (t["rank"] is None or at < t["rank"]):
            t["rank"] = at
        return t

    for e in seeds:
        add(entry_theme(e), entry_kind(e), e["date"], rank.get(e["id"]))
    for n in nits:
        add(n["theme"] or None, "nit", n["raised"], rank_of_nits.get(n["theme"]))
    for t in by.values():
        t["age_days"] = _age_days({"created": t["oldest"] or ""}, today)
    themes = sorted(
        by.values(),
        key=lambda t: (
            t["theme"] == NO_THEME,
            t["rank"] is None,
            t["rank"] or 0,
            t["oldest"] or "9999",
        ),  # fmt: skip
    )

    def kept(e: dict, taken_by: str | None) -> dict:
        return {"id": e["id"], "title": e["title"], "kind": entry_kind(e),
                "age_days": _age_days({"created": e["date"]}, today),
                "issues": entry_issues(e), "after": list(e["after"]),
                "severity": e["fields"].get("Severity") if is_bug(e) else None,
                "taken_by": taken_by, "waits_on": waits.get(e["title"], [])}  # fmt: skip

    named = {t["theme"] for t in themes}
    met = [entry_theme(e) or NO_THEME for e, _ in held]
    only_held = sorted(set(met) - named, key=lambda t: (t == NO_THEME, met.index(t)))
    grouped = []
    for t in [*themes, *({"theme": t} for t in only_held)]:
        name = None if t["theme"] == NO_THEME else t["theme"]
        rows = [{**i} for i in items if i["rule"] != "nits" and i["theme"] == name]
        rows += [{"rule": "nit", "label": f"nit {n['cost'] or '?'}", "title": n["title"],
                  "id": n["id"], "kind": "nit", "theme": name,
                  "age_days": _age_days({"created": n["raised"]}, today),
                  "cost": n["cost"], "issues": [], "after": [],
                  "command": nits_command(n["theme"])}
                 for n in nits if (n["theme"] or None) == name]  # fmt: skip
        for r in rows:
            r["taken_by"] = taken.get(r["id"])
        # A theme taken as one change: its ideas and bugs, ranked, then its nits, as
        # `/sdlc-factory:build` takes a group. Entries with no theme share nothing, so they are
        # never offered together.
        entries = [r for r in rows if r["id"] not in taken]
        seeds = [r for r in entries if r["kind"] != "nit"]
        group = command(entries) if name and seeds and len(entries) > 1 else None
        grouped.append({
            "theme": t["theme"], "items": rows, "command": group,
            "waiting": [kept(e, taken.get(e["id"])) for e in waiting if entry_theme(e) == name],
            "held": [kept(e, by) for e, by in held if entry_theme(e) == name],
        })  # fmt: skip
    return themes, grouped


def retro_due(home: Path, cfg: dict) -> dict:
    """Whether a retrospective is due, and why: `retro.after_releases` release tags since the last
    one (or since the start, with none yet), or any release in that range that raised the major
    version. Never runs one; `status` and release only say so."""
    since = last_retrospective(home, cfg["git"]["base"])
    every = _release_tags(home, cfg, None)
    in_range = _release_tags(home, cfg, since) if since else every
    regexes = {p["name"]: p["regex"] for p in release_tag_patterns(cfg)}

    def major(tag: str, unit: str | None) -> int | None:
        # A tag template without {version} names no version: no major rule, only the count.
        version_re = regexes.get(unit)
        m = version_re.match(tag) if version_re else None
        return _semver(m.group(1))[0] if m else None

    why = []
    threshold = cfg["retro"]["after_releases"]
    if threshold and len(in_range) >= threshold:
        names = ", ".join(t["tag"] for t in in_range)
        last = "the last retrospective" if since else "the start, with none yet"
        why.append(f"{len(in_range)} releases since {last} ({names})")
    for t in in_range:
        # Against the tag before it of the same unit: one unit's 2.x after another's 1.x is no
        # major release.
        own = [x["tag"] for x in every if x["unit"] == t["unit"]]
        i = own.index(t["tag"])
        before = major(own[i - 1], t["unit"]) if i > 0 else None
        now = major(t["tag"], t["unit"])
        if before is not None and now is not None and now > before:
            why.append(f"major release {t['tag']}")
    return {"due": bool(why), "why": why, "releases": [t["tag"] for t in in_range]}


# ---------------------------------------------------------------- grooming the register (591)
#
# A seed is written against the code as it was the day it was filed. `groom` gives each open seed's
# facts, so `/sdlc:idea --groom` reads against the code only the seeds whose code moved, and
# `groom_due()` gives status its nudge from history alone. A groom is recorded by the trailer on
# its own `inbox-commit` (`GROOM_TRAILER`), or, with the register on GitHub issues, which commits
# nothing, by `GROOM_RECORD` in the git common dir.

# A backticked token is a path when it holds a `/` or ends in one of these: a token like
# `store.load` is an attribute far more often than a file, so a bare `.<ext>` is read only for the
# kinds of file a seed cites.
CITED_EXTS = frozenset({
    "py", "md", "toml", "json", "jsonl", "yaml", "yml", "sh", "txt", "js", "mjs", "ts", "tsx",
    "jsx", "html", "css", "lock", "cfg", "ini", "sql", "go", "rs", "rb", "java", "kt", "swift",
    "c", "h", "cpp",
})  # fmt: skip
CITED_TOKEN_RE = re.compile(r"`([^`\s]+)`")
CITED_NAME_RE = re.compile(r"`([A-Za-z_][\w.]*)\([^`]*\)`")
# A cited line or span after a path, `scripts/sdlc.py:120` or `:120-140`, names the same file.
CITED_LINE_RE = re.compile(r":\d+(?:-\d+)?$")
GROOM_TRAILER = "Sdlc-Groomed"
# The part of a register commit's subject that records a groom (`_inbox_commit()`).
GROOM_SUBJECT = "Groom register"
# With the register on GitHub issues: the base branch's commit at the last groom, and when.
GROOM_RECORD = "sdlc-groomed.json"


def cited_code(entry: dict) -> dict:
    """What a register entry cites, each once, in order: `paths`, each value on its `Paths:` line,
    then each backticked token with no space and no `://` that holds a `/` or ends in a
    `CITED_EXTS` extension, a trailing `:<line>` dropped; and `names`, each backticked identifier
    called with `()`, a dotted one (`mod.fn()`) by its last part. Fenced lines are never read:
    `parse_entries()` skips them."""
    paths: list[str] = []
    for value in (entry["fields"].get("Paths") or "").split(","):
        if p := value.strip().strip("`").strip():
            paths.append(CITED_LINE_RE.sub("", p))
    lines = [entry["title"], *entry["fields"].values(), *entry["text"]]
    names: list[str] = []
    for line in lines:
        names += [m.group(1).rsplit(".", 1)[-1] for m in CITED_NAME_RE.finditer(line)]
        for m in CITED_TOKEN_RE.finditer(line):
            token = m.group(1)
            if "://" in token or "(" in token:
                continue
            ext = token.rsplit(".", 1)[-1] if "." in token.rsplit("/", 1)[-1] else ""
            if "/" in token or ext in CITED_EXTS:
                paths.append(CITED_LINE_RE.sub("", token))
    return {"paths": list(dict.fromkeys(paths)), "names": list(dict.fromkeys(names))}


def _groom_record_path(home: Path) -> Path | None:
    """Where `GROOM_RECORD` is: the git common dir every worktree shares; None outside a repo."""
    where = git_common_dir(home)
    return where / GROOM_RECORD if where else None


def last_groom(home: Path, trunk: str | None) -> dict | None:
    """The last groom of the register, the bound of `groom_due()`'s count and every seed's newest
    baseline: its `sha` and `date`. On the file backend, the newest commit on the base branch's
    first-parent line whose trailers hold `Sdlc-Groomed:`, never one whose prose names it; on
    GitHub issues, `GROOM_RECORD`'s commit while it is an ancestor of the base branch. None with
    neither, or no base branch."""
    if not trunk:
        return None
    if register_of(home) is register_github:
        path = _groom_record_path(home)
        try:
            said = json.loads(path.read_text(encoding="utf-8")) if path else None
        except (OSError, ValueError):
            said = None
        sha = said.get("sha") if isinstance(said, dict) else None
        if not isinstance(sha, str) or not sha:
            return None
        if _git(home, "merge-base", "--is-ancestor", sha, trunk) is None:
            return None
        return {"sha": sha, "date": str(said.get("at") or "")[:10]}
    fmt = f"--format=%x1e%H%x00%cs%x00%(trailers:key={GROOM_TRAILER},valueonly,separator=%x2C)"
    log = _git(home, "log", "--first-parent", f"--grep=^{GROOM_TRAILER}:", fmt, trunk) or ""
    for block in log.split("\x1e"):
        sha, _, rest = block.strip().partition("\x00")
        when, _, value = rest.partition("\x00")
        if sha and value.strip():
            return {"sha": sha, "date": when}
    return None


def _first_parent_line(home: Path, trunk: str) -> list[tuple[str, str, str]]:
    """The base branch's first-parent line, newest first: each commit's sha, committer date and
    subject. One git call, however long the register."""
    log = _git(home, "log", "--first-parent", "--format=%H%x00%cs%x00%s", trunk) or ""
    return [tuple((ln.split("\x00") + ["", ""])[:3]) for ln in log.splitlines() if ln]


def seed_baselines(
    home: Path,
    trunk: str,
    entries: list[dict],
    groom: dict | None = None,
    line: list[tuple[str, str, str]] | None = None,
) -> dict[str, dict]:
    """Each entry's baseline (591 R4), the commit its text was last true of, by id: the newest of
    the last first-parent commit before the day in its id (`filed`: a change landed on its filing
    day counts as after it, so the reading errs towards rereading a seed; the oldest commit when
    none is older), on the file backend the newest register commit whose subject's `File` or
    `Update` part names it (`filed` or `updated`), and the last groom (`groomed`, `last_groom()`).
    Each gives `sha`, `date`, `from`, and `at`, its place on `line` (0 the newest)."""
    line = _first_parent_line(home, trunk) if line is None else line
    if not line:
        return {}
    named: dict[str, tuple[int, str]] = {}
    if register_of(home) is register_file:
        for i, (_, _, subject) in enumerate(line):
            for part in subject.split("; "):
                verb, _, ids = part.partition(" ")
                if verb in ("File", "Update"):
                    for ident in ids.split(","):
                        named.setdefault(
                            ident.strip(), (i, "filed" if verb == "File" else "updated")
                        )
    at = {sha: i for i, (sha, _, _) in enumerate(line)}
    groomed = at.get(groom["sha"]) if groom else None
    rank = {"groomed": 0, "updated": 1, "filed": 2}
    out = {}
    for e in entries:
        day = next((i for i, (_, when, _) in enumerate(line) if when < e["date"]), len(line) - 1)
        found = [(day, "filed")]
        if e["id"] in named:
            found.append(named[e["id"]])
        if groomed is not None:
            found.append((groomed, "groomed"))
        i, source = min(found, key=lambda f: (f[0], rank[f[1]]))
        out[e["id"]] = {"sha": line[i][0], "date": line[i][1], "from": source, "at": i}
    return out


def _cites_path(cited: str, path: str, work: str) -> bool:
    """Whether repo path `path` is what `cited` names: the same path, a path ending in it (a seed
    may cite `sdlc.py` for `scripts/sdlc.py`), or one under it, a cited folder. A path under
    `work` (`work_rel()`), a change's own folder or the register, is one only to a cited path
    that names it from there: a bare `plan.md` or `inbox.md` is never moved by every landing."""
    c = cited.strip("/")
    if path.startswith(f"{work}/") and not c.startswith(f"{work}/"):
        return False
    return bool(c) and (f"/{path}".endswith(f"/{c}") or f"/{c}/" in f"/{path}")


def _landed_commits(home: Path, trunk: str, since: str) -> list[dict]:
    """Each commit after `since` on the base branch's first-parent line that a landed change
    brought, oldest first: its `sha`, the `paths` it touched (`core.quotePath=false`, so a
    non-ASCII path reads as itself), and the `change` and `close` of the `Close` commit that
    follows it, which holds it under that change. Commits after the last `Close` belong to no
    landed change yet, and are left out. One git call; paths alone, never a diff's content."""
    log = _git(
        home, "-c", "core.quotePath=false", "log", "--first-parent", "--reverse", "--no-renames",
        "--name-only", "--format=%x01%H%x00%s", f"{since}..{trunk}",
    ) or ""  # fmt: skip
    out, pending = [], []
    for block in log.split("\x01")[1:]:
        head, *paths = block.splitlines()
        sha, _, subject = head.partition("\x00")
        pending.append({"sha": sha, "paths": [p for p in paths if p]})
        name = subject[len(CLOSE_PREFIX) :].strip() if subject.startswith(CLOSE_PREFIX) else ""
        if DIR_RE.match(name):
            out += [c | {"change": name, "close": sha} for c in pending]
            pending = []
    return out


def _outside_work(home: Path) -> list[str]:
    """The pathspecs a name is looked for under: the whole tree but `.sdlc/work/`, where the
    register and the change folders cite names, so a seed's own words never hold one."""
    return [".", f":(exclude){work_rel(home)}/"]


def _code_now(home: Path, trunk: str, names: list[str]) -> tuple[set[str], dict[str, set[str]]]:
    """What the base branch holds now, for `cited_code()`'s paths and names: every path and
    folder tail its tree holds (`a/b/c.py` gives `c.py`, `b/c.py`, `a/b` and the rest), and each
    of `names` it holds as a whole word outside `.sdlc/work/` (`_outside_work()`), to the
    files holding it. Two git calls at most."""
    listed = _git(home, "ls-tree", "-r", "--name-only", "-z", trunk) or ""
    tails: set[str] = set()
    for path in listed.split("\0"):
        parts = path.split("/")
        tails |= {
            "/".join(parts[i:j]) for i in range(len(parts)) for j in range(i + 1, len(parts) + 1)
        }
    holding: dict[str, set[str]] = {}
    if names:
        found = _git(home, "grep", "-o", "-w", "-F", "-z", *(a for n in names for a in ("-e", n)),
                     trunk, "--", *_outside_work(home)) or ""  # fmt: skip
        for row in found.splitlines():
            where, _, name = row.partition("\0")
            holding.setdefault(name, set()).add(where.removeprefix(f"{trunk}:"))
    return tails, holding


def _seed_moves(
    home: Path,
    trunk: str,
    entries: list[dict],
    groom: dict | None,
    line: list[tuple[str, str, str]] | None = None,
) -> tuple[dict[str, dict], list[dict], dict[str, int]]:
    """The reading `groom_due()` and `groom` share. By entry id: its `cites`, its `baseline`
    (`seed_baselines()`), `landed`, each commit a landed change brought after its baseline that
    touched a cited path, with `hit`, those paths, `by_name`, each that touched a file holding a
    cited name now, and `gone`, each cited path and name the base branch no longer holds, and
    `holding`, each cited name's files now. Then every landed commit after the earliest baseline
    (`_landed_commits()`), and each first-parent commit's place (0 the newest). A fixed number of
    git calls, whatever the register holds."""
    line = _first_parent_line(home, trunk) if line is None else line
    bases = seed_baselines(home, trunk, entries, groom, line)
    if not bases:
        return {}, [], {}
    cites = {e["id"]: cited_code(e) for e in entries}
    earliest = max(bases.values(), key=lambda b: b["at"])
    landed = _landed_commits(home, trunk, earliest["sha"])
    at = {sha: i for i, (sha, _, _) in enumerate(line)}
    names = list(dict.fromkeys(n for c in cites.values() for n in c["names"]))
    tails, holding = _code_now(home, trunk, names)
    work = work_rel(home)
    out = {}
    for e in entries:
        c, base = cites[e["id"]], bases[e["id"]]
        files = {f for n in c["names"] for f in holding.get(n, ())}
        hits, by_name = [], []
        for commit in landed:
            if at.get(commit["sha"], -1) >= base["at"]:
                continue
            if hit := [
                p for p in commit["paths"] if any(_cites_path(x, p, work) for x in c["paths"])
            ]:
                hits.append(commit | {"hit": hit})
            if hit := [p for p in commit["paths"] if p in files]:
                by_name.append(commit | {"hit": hit})
        gone = [p for p in c["paths"] if p.strip("/") not in tails]
        gone += [n for n in c["names"] if n not in holding]
        out[e["id"]] = {"cites": c, "baseline": base, "landed": hits, "by_name": by_name,
                        "gone": gone, "holding": {n: sorted(holding.get(n, ()))
                                                  for n in c["names"]}}  # fmt: skip
    return out, landed, at


def groom_due(home: Path, cfg: dict) -> dict:
    """Whether status says `■ Groom due` (591 R8), from history alone: the base branch's
    `[register] groom_after_changes` is more than 0; at least that many `Close` commits landed
    since the last groom (`last_groom()`), or, with none yet, since the day of the oldest open
    seed's id, a `Drop` record never counting (`closed_changes()`); and an open seed no open
    change takes has a cited path a landed change touched after its baseline, or a cited path or
    name the base branch no longer holds. It stops at the count below the threshold, and never
    reads a diff's content, so its git calls are the same for any register (R9). `due`, `why`,
    the `count` and the ids `moved`; never due when the register can't be read."""
    threshold = base_config(home)["register"]["groom_after_changes"]
    out: dict = {"due": False, "why": None, "count": 0, "moved": []}
    trunk = cfg["git"]["base"]
    if not threshold or not trunk:
        return out
    try:
        entries = parse_entries(register_of(home).read(home) or "")
    except (OSError, UnicodeDecodeError):
        return out
    if not entries:
        return out
    groom = last_groom(home, trunk)
    line = None
    since = groom["sha"] if groom else None
    if groom is None:
        line = _first_parent_line(home, trunk)
        oldest = min(e["date"] for e in entries)
        since = next((sha for sha, when, _ in line if when < oldest), None)
    out["count"] = len(closed_changes(home, since, trunk, read=False))
    if out["count"] < threshold:
        return out
    claims = _open_claims(home)
    nits = _nit_claims(home, [e["id"] for e in entries if entry_kind(e) == "nit"])
    free = [e for e in entries
            if not (_claimed_by(e, claims) or is_building(e) or e["id"] in nits)]  # fmt: skip
    moves = _seed_moves(home, trunk, free, groom, line)[0] if free else {}
    out["moved"] = [i for i, m in moves.items() if m["landed"] or m["gone"]]
    if out["moved"]:
        start = "the last groom" if groom else f"{min(e['date'] for e in entries)}, with none yet"
        n = len(out["moved"])
        out["due"] = True
        out["why"] = (
            f"{out['count']} changes landed since {start}, and {n} open "
            f"seed{'s' if n != 1 else ''} cite{'' if n != 1 else 's'} code that moved"
        )
    return out


def _names_touched(
    home: Path, trunk: str, wanted: dict[str, set[str]], holding: dict[str, set[str]]
) -> dict[str, set[str]]:
    """For each baseline sha in `wanted`, to the names cited from it, the words on the `+` and
    `-` lines and the hunk headers of its diff to the base branch, over the files holding one of
    those names then or now (`holding`): two git calls a baseline, so a name moved out of a file,
    or renamed, still reads as touched."""
    out: dict[str, set[str]] = {}
    for sha, names in wanted.items():
        pattern = [a for n in sorted(names) for a in ("-e", n)]
        then = _git(home, "grep", "-l", "-w", "-F", "-z", *pattern, sha, "--",
                    *_outside_work(home)) or ""  # fmt: skip
        files = {p.removeprefix(f"{sha}:") for p in then.split("\0") if p}
        files |= {f for n in names for f in holding.get(n, ())}
        if not files:
            out[sha] = set()
            continue
        specs = [f":(literal){f}" for f in sorted(files)]
        diff = _git(home, "-c", "core.quotePath=false", "diff", "-U0", sha, trunk, "--", *specs)
        words: set[str] = set()
        for row in (diff or "").splitlines():
            if row.startswith(("+++", "---")) or not row.startswith(("+", "-", "@@")):
                continue
            words |= set(re.findall(r"[A-Za-z_]\w*", row))
        out[sha] = words
    return out


def _groom_unranked(home: Path, cfg: dict, entries: list[dict], today: date) -> dict:
    """`unranked`: each seed `next_up()` puts under *Needs a decision* (its `decide` group) with no
    `Priority:` line, in status's order, with its `id`, `title`, `kind`, `age_days` and
    `milestones`, the open milestones whose groups name it; and `open_milestones`, each open
    milestone's `id` and `name` (626 R3). Read from the one `next_up()` status and the board
    make, so the groom and status never disagree on what needs a decision. Writes nothing."""
    a = analyze(home, today)
    found = next_up(home, cfg, a["holding"], today, a["ignore_reading"])
    doc = direction_items(_direction_text(home, cfg))
    milestones = [i for i in doc["items"] if i["kind"] == "milestone" and i["status"] == "open"]
    by_id = {e["id"]: e for e in entries if e["id"]}
    unranked = []
    for i in found["items"]:
        if i["group"] != "decide" or i.get("priority") or i["id"] not in by_id:
            continue
        e = by_id[i["id"]]
        unranked.append({k: i[k] for k in ("id", "title", "kind", "age_days")} | {"milestones": [
            m["id"] for m in milestones if any(ref_matches(r, e) for r in m["groups"]["seeds"])
        ]})  # fmt: skip
    return {
        "unranked": unranked,
        "open_milestones": [{"id": m["id"], "name": m["name"] or m["title"]} for m in milestones],
    }


def cmd_groom(root: Path, groups: list[str]) -> int:
    """The facts a groom of the register reads (591 R5), as one JSON object, so `/sdlc:idea
    --groom` reads against the code only the seeds that moved. For each open entry: `id`,
    `kind`, `title`, `age_days`; its `baseline` (`seed_baselines()`); what it `cites`
    (`cited_code()`); `changes`, each change closed since the baseline that touched a cited path,
    or a file holding a cited name, with those paths; `names_touched`, each cited name the diff
    from its baseline changes (`_names_touched()`); `gone`, each cited path and name the base
    branch no longer holds; `named_by`, each change closed since the baseline whose intent names
    its id; `taken_by`, the open change claiming it (`_open_claims()`, `_nit_claims()`), or null;
    its `theme` and `priority`; and `moved`, whether any of the four holds something. Beside them,
    `last_groom`, `due` (`groom_due()`), `factory`, `shared`, each cited path two or more seeds
    cite, `themeless`, each open idea and bug with no theme that no change takes and that isn't
    tagged `[building]`, moved or not, `themes`, each theme the register holds with its count, and
    `_groom_unranked()`'s `unranked` and `open_milestones` (626 R2, R3). Each
    `groups` string, ids apart by spaces, adds `groups`: its ids and the command
    `seed_command()` names for them, as status would. Writes nothing (R6); exits 1, printing
    nothing on stdout, for an id the register doesn't hold or a register it can't read."""
    home = main_root(root)
    cfg = load_config(home)[0]
    trunk = cfg["git"]["base"]
    try:
        entries = parse_entries(register_of(home).read(home) or "")
    except (OSError, UnicodeDecodeError) as e:
        print(f"⚠  the register can't be read: {e}", file=sys.stderr)
        return 1
    by_id = {e["id"]: e for e in entries}
    asked = [g.split() for g in groups]
    if missing := [i for ids in asked for i in ids if i not in by_id]:
        print(f"⚠  the register has no entry {_and(missing)}", file=sys.stderr)
        return 1
    today = date.today()
    groom = last_groom(home, trunk)
    claims = _open_claims(home)
    nits = _nit_claims(home, [e["id"] for e in entries if entry_kind(e) == "nit"])
    moves, landed, at = _seed_moves(home, trunk, entries, groom) if trunk else ({}, [], {})
    wanted: dict[str, set[str]] = {}
    for m in moves.values():
        if m["cites"]["names"]:
            wanted.setdefault(m["baseline"]["sha"], set()).update(m["cites"]["names"])
    every = {n: set(files) for m in moves.values() for n, files in m["holding"].items()}
    words = _names_touched(home, trunk, wanted, every) if wanted else {}
    closes = list(dict.fromkeys((c["change"], c["close"]) for c in landed))
    intents = {
        name: _git(home, "show", f"{close}^:{work_rel(home)}/{name}/intent.md") or ""
        for name, close in closes
    }  # fmt: skip
    seeds = []
    for e in entries:
        m = moves.get(e["id"])
        if m is None:  # no base branch, or no commit on it: nothing can have moved
            m = {"cites": cited_code(e), "baseline": None, "landed": [], "by_name": [],
                 "gone": [], "holding": {}}  # fmt: skip
        base = m["baseline"]
        changed: dict[str, list[str]] = {}
        for commit in [*m["landed"], *m["by_name"]]:
            changed.setdefault(commit["change"], [])
            changed[commit["change"]] += [
                p for p in commit["hit"] if p not in changed[commit["change"]]
            ]
        said = words.get(base["sha"], set()) if base else set()
        mention = re.compile(rf"(?<![\w-]){re.escape(e['id'])}(?![\w-])")
        named_by = [
            name for name, close in closes
            if base and at.get(close, -1) < base["at"] and mention.search(intents[name])
        ]  # fmt: skip
        taken = nits.get(e["id"]) or _claimed_by(e, claims)
        row = {
            "id": e["id"], "kind": entry_kind(e), "title": e["title"],
            "age_days": _age_days({"created": e["date"]}, today),
            "baseline": {k: base[k] for k in ("sha", "date", "from")} if base else None,
            "cites": m["cites"],
            "changes": [{"change": c, "paths": p} for c, p in changed.items()],
            "names_touched": [n for n in m["cites"]["names"] if n in said],
            "gone": m["gone"], "named_by": named_by, "taken_by": taken,
            "theme": entry_theme(e), "priority": entry_priority(e),
        }  # fmt: skip
        row["moved"] = any(row[k] for k in ("changes", "names_touched", "gone", "named_by"))
        seeds.append(row)
    cited: dict[str, list[str]] = {}
    for row in seeds:
        for p in row["cites"]["paths"]:
            cited.setdefault(p, []).append(row["id"])
    counts = Counter(t for e in entries if (t := entry_theme(e)))
    report = {
        "last_groom": groom, "due": groom_due(home, cfg), "factory": factory_enabled(home)[0],
        "seeds": seeds,
        "shared": [{"path": p, "ids": ids} for p, ids in cited.items() if len(ids) > 1],
        "themeless": [
            r["id"] for e, r in zip(entries, seeds, strict=True)
            if r["kind"] != "nit" and not r["theme"] and not r["taken_by"] and not is_building(e)
        ],
        "themes": dict(sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))),
    } | _groom_unranked(home, cfg, entries, today)  # fmt: skip
    if asked:
        context = seed_context(home, standing={r["id"]: r["taken_by"] for r in seeds})
        report["groups"] = [
            {"ids": ids, "command": seed_command(
                [{"id": i, "title": by_id[i]["title"], "issues": entry_issues(by_id[i])}
                 for i in ids], *context)}
            for ids in asked
        ]  # fmt: skip
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


@command(
    "groom",
    "each open seed's facts for a groom: what it cites, what moved since; writes nothing",
    arg("--group", action="append", default=[], metavar="IDS",
        help='"<id> <id>": the command that builds these seeds together, as status names it'),
)  # fmt: skip
def cli_groom(root: Path, home: Path, args) -> int:
    return cmd_groom(root, args.group)


# Why an entry left the register without a change, by its kind. A fixed bug, a built idea or a
# nit a change takes in leaves through the ship that did it; a nit retires here as a duplicate,
# as `stale` (the code it names has moved on) or as `wontfix` (true, but not worth doing).
RETIRE_REASONS = {
    "idea": ("duplicate", "superseded", "declined"),
    "bug": ("duplicate", "not-a-bug", "wontfix", "cant-reproduce"),
    "nit": ("duplicate", "stale", "wontfix"),
}
INBOX_SUBJECTS = ("File", "Retire", "Update")
# The part of a register commit's subject naming the issues triage closed (`_inbox_commit()`).
TRIAGE_SUBJECT = "Triage"
# What triage can decide about an issue that closes it there: nothing more will be done. Anything
# else is filed as an entry or put on a change's `closes:` line, and closes when that lands.
TRIAGE_VERDICTS = ("resolved", "wontfix", "not-a-bug", "duplicate")
TRIAGE_REF_NEEDED = ("resolved", "duplicate")


def _triage_verdicts(
    triaged: list[str], whys: list[str], refusals: list[str]
) -> tuple[list[str], list[str], list[int]]:
    """`--triaged <N>=<verdict>[:<ref>]` and `--why <N>=<text>` as the `Sdlc-Triaged:` trailers,
    the `Why #N:` body lines and the issue numbers, adding to `refusals` what's malformed: a
    verdict not in TRIAGE_VERDICTS, a resolved or duplicate one with no ref, any other with no
    why. The why is the reason the issue's closing comment gives."""
    said: dict[int, str] = {}
    for w in whys:
        n, _, text = w.partition("=")
        if not n.strip().lstrip("#").isdigit() or not text.strip():
            refusals.append(f"--why {w}: give it as <N>=<one line>")
            continue
        said[int(n.strip().lstrip("#"))] = " ".join(text.split())
    trailers, body, numbers = [], [], []
    for t in triaged:
        n, _, rest = t.partition("=")
        verdict, _, ref = rest.partition(":")
        if not n.strip().lstrip("#").isdigit():
            refusals.append(f"--triaged {t}: the issue is a number, <N>=<verdict>[:<ref>]")
            continue
        number = int(n.strip().lstrip("#"))
        if verdict not in TRIAGE_VERDICTS:
            refusals.append(f"--triaged {t}: the verdict is one of {'|'.join(TRIAGE_VERDICTS)}")
            continue
        if verdict in TRIAGE_REF_NEEDED and not ref.strip():
            refusals.append(f"--triaged {t}: a {verdict} verdict names what it rests on, :<ref>")
            continue
        if verdict not in TRIAGE_REF_NEEDED and number not in said:
            refusals.append(f"--triaged {t}: give the reason as --why {number}=<one line>")
            continue
        numbers.append(number)
        trailers.append(f"Sdlc-Triaged: #{number} verdict={verdict} ref={ref.strip() or '-'}")
        if number in said:
            body.append(f"Why #{number}: {said[number]}")
    unused = sorted(set(said) - set(numbers))
    refusals += [f"--why {n}: no --triaged names #{n}" for n in unused]
    return trailers, body, numbers


# A seed's design notes (545): `run_records.FILED_NOTES`, one ignored file a seed in the main
# checkout, which the filing skill writes once `inbox-commit --notes` named its path. This script
# only moves and removes them, whole, never reading what they say, and never commits one.


def filed_notes(home: Path, ident: str) -> Path:
    """Where seed `ident`'s notes are. `ident` is always a register id (`ENTRY_ID_RE`): the
    register's own, or one `seeds_named()` read."""
    return home / run_records.FILED_NOTES / f"{ident}.md"


def read_notes(path: Path) -> str:
    """The notes at `path`, every byte kept, a line ending or a byte that isn't UTF-8 included;
    "" when there are none."""
    if not path.is_file():
        return ""
    return path.read_bytes().decode("utf-8", errors="surrogateescape")


def write_notes(path: Path, text: str) -> None:
    """Write notes `read_notes()` read, byte for byte, by a file beside `path` and `os.replace()`,
    so a write that stops leaves what was there: no history has a copy. Raises `OSError`."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    try:
        tmp.write_text(text, encoding="utf-8", errors="surrogateescape", newline="\n")
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


def seeds_named(intent: str) -> list[str]:
    """The seeds an intent's `idea:` and `fixes:` lines name by register id, each once, in order.
    A title, which an older intent may hold, has no notes and never becomes a path."""
    named = [*intent_ideas(intent), *(frontmatter_list(intent, "fixes") or [])]
    return [i for i in dict.fromkeys(named) if ENTRY_ID_RE.match(i)]


def notes_unignored(checkout: Path, rel: Path) -> str | None:
    """Why notes can't go at `rel` in `checkout`: git doesn't ignore it, so a commit could take
    them. None when it does. `.sdlc/reports/` is made to ignore itself first (`_reports_dir()`)."""
    _reports_dir(checkout)
    if _git(checkout, "check-ignore", "-q", rel.as_posix()) is not None:
        return None
    return (
        f"git doesn't ignore {rel.as_posix()} in {checkout}, so a commit could take the notes: "
        f"make {REPORTS}/.gitignore hold `*`, and `git rm --cached` the file if it is tracked"
    )


def notes_paths(home: Path, ids: list[str]) -> list[dict]:
    """For each seed `ids` names, just filed, where to write its notes: `path`, absolute, its
    folder made; or null, with `why`, when git doesn't ignore it or the folder can't be made. The
    entry is committed by now, so neither is a refusal."""
    out = []
    for ident in ids:
        path, why = filed_notes(home, ident), None
        try:
            why = notes_unignored(home, run_records.FILED_NOTES / path.name)
            if why is None:
                path.parent.mkdir(exist_ok=True)
        except OSError as e:
            why = f"{run_records.FILED_NOTES.as_posix()} can't be made: {e}"
        out.append({"id": ident, "path": None if why else str(path), "why": why})
    return out


def remove_filed_notes(home: Path, ids: list[str]) -> dict:
    """Remove the filed notes of each seed `ids` names, and only those: `notes_removed`, the ids
    whose file went, and `notes_failed`, why one didn't, each key only when it holds something, so
    a report with no notes reads as it always did. Never raises."""
    removed, failed = [], []
    for ident in ids:
        path = filed_notes(home, ident)
        try:
            path.unlink()
            removed.append(ident)
        except FileNotFoundError:
            continue
        except OSError as e:
            failed.append(f"{ident}'s notes are still at {path}: {e}")
    found = {"notes_removed": removed, "notes_failed": failed}
    return {k: v for k, v in found.items() if v}


def cmd_take_notes(root: Path, ident: str) -> int:
    """Move the filed notes of the seeds an open change takes, on its intent's `idea:` and
    `fixes:` lines, into its own checkout as `run_records.CHANGE_NOTES`, where its spec runs read
    them (545): joined after any already there (`joined_notes()`), and the filed files removed
    only once that is written, so a rerun after any stop changes no text. The report gives the ids
    taken (`notes`) and the `path` written; with none filed it writes nothing and exits 0.
    Refused, moving nothing, for an id naming no single change, one shipped or dropped, and a
    target git doesn't ignore. With the register on GitHub issues, each seed's notes are read
    from its issue (`seed_notes()`), where they stay (558 R14). It writes, so it is in neither
    `READ_ONLY` nor `ALLOW_RULES`."""
    home = main_root(root)
    report: dict = {"change": None, "notes": [], "path": None, "refusals": []}

    def emit(code: int) -> int:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return code

    folder = _one_change(root, ident)
    if folder is None:
        report["refusals"].append(f"{ident!r} names no single change folder")
        return emit(1)
    report["change"] = folder.name
    text = (folder / "intent.md").read_text(encoding="utf-8")
    stage = (frontmatter_list(text, "stage") or [""])[0]
    if stage in ("shipped", "dropped"):
        report["refusals"].append(f"{folder.name} is {stage}: nothing there would read the notes")
        return emit(1)
    try:
        found = {i: seed_notes(home, i) for i in seeds_named(text)}
    except OSError as e:
        report["refusals"].append(f"the notes on GitHub can't be read: {e}")
        return emit(1)
    ids = [i for i, said in found.items() if said.strip()]
    if not ids:
        return emit(0)
    tree = checkout_of(folder)
    target = tree / run_records.CHANGE_NOTES
    try:
        if why := notes_unignored(tree, run_records.CHANGE_NOTES):
            report["refusals"].append(why)
            return emit(1)
        had = read_notes(target)
        joined = run_records.joined_notes([had, *(found[i] for i in ids)])
        if joined != had:
            write_notes(target, joined)
    except OSError as e:
        report["refusals"].append(f"the notes weren't moved, and are where they were: {e}")
        return emit(1)
    report.update(notes=ids, path=str(target), **remove_filed_notes(home, ids))
    return emit(0)


@command(
    "take-notes",
    "move the filed design notes of the seeds a change takes into its worktree",
    arg("id", help="the change, e.g. 023"),
)
def cli_take_notes(root: Path, home: Path, args) -> int:
    return cmd_take_notes(root, args.id)


def notes_to_return(home: Path, tree: Path, intent: str) -> list[str]:
    """The seeds that get a dropped change's notes back: each its intent names that the register
    still holds, none when the change's checkout `tree` has no notes, nor with the register on
    GitHub issues, where each seed's issue holds its notes still (558 R14). Writes nothing."""
    if register_of(home) is register_github:
        return []
    if not read_notes(tree / run_records.CHANGE_NOTES).strip():
        return []
    held = {e["id"] for e in inbox_entries(home)}
    return [i for i in seeds_named(intent) if i in held]


def return_notes(home: Path, tree: Path, ids: list[str]) -> str | None:
    """Put a change's notes, whole, back at the filed path of each seed `ids` names, after any
    there, for `drop`: later edits may have mixed a group's parts, so none is taken out. Why it
    couldn't, or None; joining again changes no text, so a rerun finishes one that stopped."""
    text = read_notes(tree / run_records.CHANGE_NOTES)
    try:
        for ident in ids:
            path = filed_notes(home, ident)
            if why := notes_unignored(home, run_records.FILED_NOTES / path.name):
                return why
            had = read_notes(path)
            joined = run_records.joined_notes([had, text])
            if joined != had:
                write_notes(path, joined)
    except OSError as e:
        return f"the change's notes couldn't be put back for its seeds: {e}"
    return None


# Where a filing skill writes its edit file, in the main checkout: one a run, named by its first id,
# under the reports folder, which ignores itself, and removed once its commit is made.
REGISTER_EDITS = f"{REPORTS}/register"


def read_edits(home: Path, source: Path) -> tuple[dict | None, list[str]]:
    """The edit file at `source` (`edit_file()`), and why it can't be used, each naming the file.
    `.sdlc/reports/` is made to ignore itself first (`_reports_dir()`), so the file never counts
    as a stray change."""
    _reports_dir(home)
    try:
        read = edit_file(source.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError) as e:
        return None, [f"{source} can't be read: {e}"]
    return read, [f"{source.name}: {p}" for p in read["problems"]]


def drop_edit_file(home: Path, source: Path) -> None:
    """Remove an edit file whose commit is made, when it is under REGISTER_EDITS: a file kept
    anywhere else is the person's. One that won't go is ignored by git and harms nothing."""
    if source.resolve().is_relative_to((home / REGISTER_EDITS).resolve()):
        with suppress(OSError):
            source.unlink()


def cmd_inbox_commit(
    root: Path,
    reasons: list[str] | None = None,
    triaged: list[str] | None = None,
    whys: list[str] | None = None,
    notes: list[str] | None = None,
    source: Path | None = None,
    groomed: bool = False,
) -> int:
    """File, change and retire entries: one commit of the register alone, on the base branch in the
    main checkout, its subject `File <id>`, `Retire <id>` or `Update <id>` for each entry added,
    removed or changed. Every refusal is found before anything is written, and the whole run holds
    the lock `claim()` takes, so two sessions filing at once keep both entries.

    With `source`, an edit file (`edit_file()`), it makes the edits itself, through the register's
    backend (`register_of()`), on what the main checkout holds, which must have nothing uncommitted;
    so it gives the same commit from a change's worktree, whose own copy it never touches. When git
    refuses the commit, the register and the index are put back and the file is kept; once it is
    made, the file is removed (`drop_edit_file()`). Without `source` it records an edit made to the
    register by hand, from the main checkout alone, or the verdicts by themselves.

    A removed entry needs a reason, one of its kind's RETIRE_REASONS, on the file's `Retire` line
    or as `--reason <id>=<word>`: a bug's goes on an `Sdlc-Retired:` trailer, any other's on a
    `Reason <id>:` body line; an entry being built, or a nit an open change takes in
    (`_nit_claims()`), is never removed here. Each `--triaged` verdict adds an `Sdlc-Triaged:`
    trailer, and `Triage #N` to the subject; with nothing else to record, the commit is empty.

    `notes` names the entries this commit files that have design notes (545): the skill writes
    each beside the edit file first (`notes_beside()`), and once the commit is made they move to
    the filed path (`move_notes()`), or, on GitHub issues, are posted on the entry's issue (558
    R14); the report's `notes` gives where each went. Without `source`, it gives where each goes
    (`notes_paths()`), for the skill to write. An id it doesn't file is refused. A retired entry's
    notes are removed after its commit (`remove_filed_notes()`). The commit never holds one.

    `groomed` records a groom (591): `Groom register` (`GROOM_SUBJECT`) joins the subject and an
    `Sdlc-Groomed: open=<entries before> updated=<n> retired=<n>` trailer the message, from any
    checkout, an empty commit when there is no edit; the main checkout must hold nothing
    uncommitted. A groom never changes an entry an open change takes, a bug's or a nit's text, or
    a kind (`_groom_refusals()`). On GitHub issues, `GROOM_RECORD` is written once every write is
    done (`_inbox_issues()`)."""
    home = main_root(root)
    cfg, _, _ = load_config(home)
    report: dict = {"commit": None, "entries": [], "refusals": [], "done": []}
    refusals = report["refusals"]
    in_tree = root.resolve() != home.resolve()
    if in_tree and source is None and not groomed:
        refusals.append("from a change's worktree, give the edits: inbox-commit --from <file>")
    if in_tree and triaged:
        refusals.append(f"triage's verdicts are recorded from the main checkout ({home})")
    if source is not None and reasons:
        refusals.append("with --from, a reason is on the file's `Retire <id>: <reason>` line")
    state = {"cfg": cfg, "reasons": reasons, "triaged": triaged, "whys": whys,
             "notes": list(dict.fromkeys(notes or [])), "source": source,
             "groomed": groomed}  # fmt: skip
    with closing._main_lock(home):
        code = _inbox_commit(home, state, report)
    if source is not None and code == 0:
        drop_edit_file(home, source)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return code


@command(
    "inbox-commit",
    "commit the inbox alone, as File, Retire or Update <id>",
    arg("--from", dest="source", type=Path, metavar="FILE",
        help="the edits to make: entries to file, and Update, Set and Retire lines"),
    arg("--reason", action="append", default=[], help="<id>=<word>, for one removed by hand"),
    arg(
        "--triaged",
        action="append",
        default=[],
        help="<N>=<verdict>[:<ref>], for each issue triage closes: " + "|".join(TRIAGE_VERDICTS),
    ),
    arg("--why", action="append", default=[], help="<N>=<one line>, the reason a verdict gives"),
    arg("--notes", action="append", default=[], metavar="ID",
        help="an entry this commit files that has design notes: report where to write them"),
    arg("--groomed", action="store_true",
        help="record a groom of the register: with --from, its edits; alone, an empty commit"),
)  # fmt: skip
def cli_inbox_commit(root: Path, home: Path, args) -> int:
    return cmd_inbox_commit(
        root, args.reason, args.triaged, args.why, args.notes, args.source, args.groomed
    )


def seed_notes(home: Path, ident: str) -> str:
    """Seed `ident`'s design notes, wherever its register keeps them: on its issue, with the
    register on GitHub issues (558 R14), read fresh, or the filed file when the issue holds none, as
    a seed whose register was moved there keeps them (589 R14); else the filed file; "" with none.
    Raises `OSError` when GitHub can't answer."""
    if register_of(home) is register_github and (posted := register_github.notes_of(home, ident)):
        return posted
    return read_notes(filed_notes(home, ident))


def cmd_entries(root: Path, ids: list[str], notes: str | None = None) -> int:
    """The main checkout's register entries exactly as written, all or those `ids` names, in the
    register's order, from any checkout, so a skill drafts an edit on what the base branch holds.
    An id it doesn't hold prints nothing and exits 1, as a register it can't read does. With
    `notes`, a seed's id, it prints that seed's design notes alone (`seed_notes()`), nothing for
    none. Writes nothing."""
    home = main_root(root)
    if notes is not None:
        try:
            sys.stdout.write(seed_notes(home, notes))
        except (OSError, UnicodeDecodeError) as e:
            print(f"⚠  {notes}'s notes can't be read: {e}", file=sys.stderr)
            return 1
        return 0
    try:
        lines = (register_of(home).read(home) or "").splitlines(keepends=True)
    except (OSError, UnicodeDecodeError) as e:
        print(f"⚠  the register can't be read: {e}", file=sys.stderr)
        return 1
    spans = _entry_spans(lines)
    if missing := [i for i in ids if i not in {ident for ident, _, _ in spans}]:
        print(f"⚠  the register has no entry {_and(missing)}", file=sys.stderr)
        return 1
    for ident, start, end in spans:
        if not ids or ident in ids:
            sys.stdout.write("".join(lines[start:end]))
    return 0


@command(
    "entries",
    "the main checkout's inbox entries exactly as written; writes nothing",
    arg("ids", nargs="*", help="these entries alone, e.g. 2026-10-01-2"),
    arg("--notes", metavar="ID", help="this seed's design notes alone, wherever they are kept"),
)
def cli_entries(root: Path, home: Path, args) -> int:
    return cmd_entries(root, args.ids, args.notes)


def _open_claims(home: Path, listed=_UNREAD) -> list[tuple[str, str]]:
    """(reference, change) for each entry an open change builds or fixes, from its `idea:` and
    `fixes:` lines, which are all that mark an entry taken: nothing edits the register for it, so
    the base branch's register shows such an entry as it was filed. A shipped change claims its
    entries until close retires them; a dropped change claims nothing, so its seed is open again
    with no edit. `listed` is `_checkouts()`'s, when the caller holds it."""
    claims = []
    for p in change_dirs(home, listed):
        rec = load_change(p, home)
        if rec["stage"] == "dropped":
            continue
        claims += [(r, p.name) for r in [*ideas_of(rec), *rec["fixes"]] if r]
    return claims


# Where a change names the nits it takes in, as `/sdlc:intent` and `/sdlc:spec` write them: a
# `Nits taken in:` line (`TAKEN_RE`) in one of these sections. Copies of `factory.py`'s reader
# (`NIT_SECTIONS`, `TAKEN_RE`, `LIST_ITEM_RE`, `taken_lines()`, its `_section()` as
# `_nit_section()`), read by `inbox-commit` before it retires a nit; `tests/test_land_base.py` pins
# them.
NIT_SECTIONS = (("intent.md", "## Approach"), ("spec.md", "## Requirements"))
TAKEN_RE = re.compile(r"^\s*(?:[-*]\s+)?(?:\*\*)?nits taken in:(?:\*\*)?(.*)$", re.IGNORECASE)
# An indented line that starts a list item of its own: never a `Nits taken in:` line's wrap.
LIST_ITEM_RE = re.compile(r"^\s+(?:[-*+]|\d+\.)\s")


def taken_lines(text: str) -> str:
    """The text of `text`'s `Nits taken in:` lines after the colon, each with the lines that
    continue it (indented, up to the next blank or unindented line, or an indented one that
    starts a list item, `LIST_ITEM_RE`: a sub-bullet naming a nit to say it's left out)."""
    found, inside = [], False
    for line in text.splitlines():
        if m := TAKEN_RE.match(line):
            found.append(m.group(1))
            inside = True
        elif inside and line[:1].isspace() and line.strip() and not LIST_ITEM_RE.match(line):
            found.append(line)
        else:
            inside = False
    return "\n".join(found)


def _nit_section(text: str, heading: str) -> str:
    """The lines under `heading` in `text`, up to the next `## ` heading; empty when it has none."""
    found, inside = [], False
    for line in text.splitlines():
        if line.startswith("## "):
            inside = line.rstrip() == heading
        elif inside:
            found.append(line)
    return "\n".join(found)


def nits_taken_in(folder: Path, ids: list[str]) -> list[str]:
    """Those of `ids` the change in `folder` takes in, by id on a `Nits taken in:` line
    (`taken_lines()`) in `NIT_SECTIONS`, in `ids`' order, each matched whole, so `2026-11-17-1` is
    never named by `2026-11-17-11`: never an id in prose. As `factory.named_nits()` reads it."""
    named = "\n".join(
        taken_lines(_nit_section((folder / f).read_text(encoding="utf-8"), heading))
        for f, heading in NIT_SECTIONS if (folder / f).is_file()
    )  # fmt: skip
    return [i for i in ids if re.search(rf"(?<![\w-]){re.escape(i)}(?![\w-])", named)]


def _nit_claims(home: Path, ids: list[str], listed=_UNREAD) -> dict[str, str]:
    """Each of the nits `ids` an open change takes in, to the first such change's folder name: by
    id on a `Nits taken in:` line (`nits_taken_in()`), or on a `Retire <id>:` line of its
    `entries.md` (`held_entries()`). A dropped change claims nothing. `listed` is
    `_checkouts()`'s, when the caller holds it."""
    claims: dict[str, str] = {}
    for p in change_dirs(home, listed):
        if load_change(p, home)["stage"] == "dropped":
            continue
        held = p / ENTRIES
        text = held.read_text(encoding="utf-8") if held.is_file() else ""
        retiring = [i for i, _ in held_entries(text)["retire"] if i in ids]
        for i in [*nits_taken_in(p, ids), *retiring]:
            claims.setdefault(i, p.name)
    return claims


def _claimed_by(entry: dict, claims: list[tuple[str, str]]) -> str | None:
    """The first open change `claims` (`_open_claims()`) says builds or fixes this entry, by its
    folder name; None when none does."""
    return next((name for ref, name in claims if ref_matches(ref, entry)), None)


def _as_written(entry: dict | None) -> dict | None:
    """An entry as its own lines hold it: without `after`, which `parse_entries()` resolves to the
    title of an entry still in the file, so a neighbour's removal would read as an edit. The
    `After:` line as written stays in `fields`."""
    return entry and {k: v for k, v in entry.items() if k != "after"}


def _groom_refusals(home: Path, updated: list[str], before: dict, after: dict) -> list[str]:
    """What a groom (591 R13) may not change, among the entries it updates: one an open change
    takes (`_open_claims()`, `_nit_claims()`), a bug's or a nit's (`/sdlc:bug` owns a bug's words,
    and a nit's lines are the review's: a groom retires either, or names it), and any entry's kind,
    a retag being `/sdlc:bug --retag`'s alone. A bug whose only changed lines are
    `retro.RERANK_KEYS`, its theme and its priority, passes, as a retrospective's re-rank does
    (`retro.register_drift()`, 626 R1). One refusal an entry, each naming it."""
    found = [k for k in updated if k in before]
    if not found:
        return []
    claims = _open_claims(home)
    nits = _nit_claims(home, [k for k in found if entry_kind(before[k]) == "nit"])

    def kept(e: dict) -> tuple:
        rest = {k: v for k, v in e["fields"].items() if k not in retro.RERANK_KEYS}
        return e["status"], e["title"], e["text"], rest

    refusals = []
    for k in found:
        was, kind = before[k], entry_kind(before[k])
        by = nits.get(k) or _claimed_by(was, claims)
        if by or is_building(was):
            refusals.append(f"{k} is being built{f' by {by}' if by else ''}: a groom leaves it")
        elif kind == "bug" and kept(after[k]) == kept(was):
            continue
        elif kind in ("bug", "nit"):
            refusals.append(f"{k} is a {kind}: a groom rewords an idea alone, and retires a {kind} "
                            "with its kind's reason")  # fmt: skip
        elif entry_kind(after[k]) != kind:
            refusals.append(f"{k}'s tag would change from [{was['status']}] to "
                            f"[{after[k]['status']}]: a retag is /sdlc:bug --retag's")  # fmt: skip
    return refusals


def _inbox_commit(home: Path, state: dict, report: dict) -> int:
    """`cmd_inbox_commit()`'s work, under its lock: the exit code, with `report` filled in.
    `state` is what the command resolved before taking the lock."""
    cfg, source, groomed = state["cfg"], state["source"], state.get("groomed", False)
    reasons, triaged, whys = state["reasons"], state["triaged"], state["whys"]
    refusals = report["refusals"]
    register, edits, given = register_of(home), register_edits(), {}
    if source is not None:
        read, why = read_edits(home, source)
        refusals += why
        edits, given = (read["edits"], read["reasons"]) if read else (edits, given)
    for r in reasons or []:
        ident, _, word = r.partition("=")
        given[ident.strip()] = word.strip()
    trunk = cfg["git"]["base"]
    # On issues it commits nothing (558): no base branch to be on, and no tree to keep clean.
    issues = register is register_github
    if issues:
        if source is None and not triaged and not groomed:
            refusals.append("the register is on GitHub issues: give the edits as a file, "
                            "inbox-commit --from <file>")  # fmt: skip
    elif why := trunk_refusal(home, trunk, cfg["git"]["base_source"]):
        refusals.append(why)
    elif _git(home, "branch", "--show-current") != trunk:
        refusals.append(f"the main checkout ({home}) isn't on {trunk}")
    try:
        if source is None and register.read(home) is None:
            raise FileNotFoundError("there is none")
        plan = register.plan(home, edits)
    except (OSError, UnicodeDecodeError) as e:
        refusals.append(f"the register can't be read: {e}")
        return 1
    own = list(register.files(plan))
    changed = [] if issues else uncommitted(home)
    stray = [p for p in changed if p not in own]
    # A groom's own commit, edits or none, is made over a clean checkout alone (591 R12).
    if (source is not None or groomed) and changed:
        refusals.append(
            f"the main checkout ({home}) has uncommitted changes: " + ", ".join(changed)
        )
    elif stray:
        refusals.append(f"only {_and(own)} may be uncommitted; also changed: " + ", ".join(stray))
    elif source is None and not changed and not triaged and not groomed:
        refusals.append(f"nothing to record: {_and(own)} is unchanged")
    refusals += plan["refusals"]
    verdicts, why_lines, numbers = _triage_verdicts(triaged or [], whys or [], refusals)

    before = {e["id"]: e for e in parse_entries(register.read(home, "HEAD") or "")}
    after = {e["id"]: e for e in plan["after"]}
    actions: dict[str, list[str]] = {s: [] for s in INBOX_SUBJECTS}
    trailers: list[str] = []
    reason_lines: list[str] = []
    for k in after:
        if k not in before:
            actions["File"].append(k)
        # An edit to a fenced line alone changes nothing `parse_entries()` reads, so the plan says.
        elif _as_written(after[k]) != _as_written(before[k]) or k in plan["update"]:
            actions["Update"].append(k)
    if issues:
        # A rerun of a filing a stop cut short (558): what it filed is the register's now, and
        # still this run's to finish.
        actions["File"] += [k for k in plan["skipped"] if k not in actions["File"]]
        actions["Update"] += [k for k in plan["update"] if k not in actions["Update"]]
        actions["Retire"] += [k for k in plan["retire"] if k not in before]
    # Each entry filed or changed holds what its skill writes (428); an older one is left alone.
    touched = [after[k] for k in (*actions["File"], *actions["Update"])]
    words = severities(home, cfg) if any(is_bug(e) for e in touched) else []
    for found in entry_problems(touched, words, plan["after"]).values():
        refusals.extend(found)
    claims: list[tuple[str, str]] | None = None
    gone_nits = [k for k, e in before.items() if k not in after and entry_kind(e) == "nit"]
    nit_claims = _nit_claims(home, gone_nits) if gone_nits else {}
    for k, e in before.items():
        if k in after:
            continue
        actions["Retire"].append(k)
        kind = entry_kind(e)
        allowed = RETIRE_REASONS[kind]
        if claims is None:
            claims = _open_claims(home)
        by = _claimed_by(e, claims)
        if kind == "nit" and k in nit_claims:
            refusals.append(f"{k} is taken in by {nit_claims[k]}: its change's close retires it")
        # A nit's claim check is kept apart from `_claimed_by` on purpose: a nit is taken in by a
        # `Nits taken in:` line or a held `Retire` line (`_nit_claims()`, above), never by the
        # `idea:` and `fixes:` lines `_claimed_by` reads.
        elif kind != "nit" and (by or is_building(e)):
            refusals.append(
                f"{k} is being built{f' by {by}' if by else ''}: its change's close removes it, "
                "or /sdlc:drop says why not"
            )
        elif k not in given:
            ask = f"--reason {k}=<word>" if source is None else f"`Retire {k}: <reason>`"
            refusals.append(f"{k} is removed with no reason: give {ask}")
        elif given[k] not in allowed:
            said = f"--reason {k}={given[k]}" if source is None else f"Retire {k}: {given[k]}"
            refusals.append(
                f"{said}: a{'n' if kind == 'idea' else ''} {kind}'s reason is one of "
                f"{'|'.join(allowed)}"
            )
        elif kind == "bug":
            severity = (e["fields"].get("Severity") or "unset").replace(" ", "-")
            trailers.append(
                f"Sdlc-Retired: {k} severity={severity} reported={e['date']} reason={given[k]}"
            )
        else:
            reason_lines.append(f"Reason {k}: {given[k]}")
    unused = [k for k in given if k not in actions["Retire"]] if source is None else []
    refusals += [f"--reason {k}: no entry by that id was removed" for k in unused]
    refusals += [f"--notes {k}: this commit files no entry by that id"
                 for k in state["notes"] if k not in actions["File"]]  # fmt: skip
    if groomed:
        refusals += _groom_refusals(home, actions["Update"], before, after)
    if refusals:
        return 1
    parts = [f"{s} {', '.join(i)}" for s, i in actions.items() if i]
    if numbers:
        parts.append(f"{TRIAGE_SUBJECT} " + ", ".join(f"#{n}" for n in numbers))
    if groomed:
        parts.append(GROOM_SUBJECT)
        trailers.append(
            f"{GROOM_TRAILER}: open={len(before)} updated={len(actions['Update'])} "
            f"retired={len(actions['Retire'])}"
        )
    subject = "; ".join(parts)
    if not subject:
        refusals.append(f"nothing to record: {_and(own)} changed, but no entry did")
        return 1
    report["commit"] = subject
    report["entries"] = [{"action": s, "id": i} for s, found in actions.items() for i in found]
    report["triaged"] = numbers
    if issues:
        return _inbox_issues(home, plan, state, report, given, actions)
    trailers += verdicts
    body = why_lines + reason_lines
    message = ["-m", subject] + (["-m", "\n".join(body)] if body else [])
    message += ["-m", "\n".join(trailers)] if trailers else []
    steps = [["add", "--", *own], ["commit", "-q", *message, "--", *own]]
    if source is None and not changed:
        steps = [["commit", "-q", "--allow-empty", *message]]
    undo, why = register.write(home, plan)
    if why:
        refusals.append(f"the register wasn't written: {why}")
        return 1
    for args in steps:
        made = subprocess.run(
            ["git", "-C", str(home), *args], capture_output=True, encoding="utf-8", env=git_env()
        )
        if made.returncode != 0:
            refusals.append(f"git {args[0]} failed: {made.stderr.strip()}")
            if source is not None:
                undo()
                _git(home, "reset", "-q", "--", *own)
            return 1
    report["done"].append("commit")
    report["sha"] = _git(home, "rev-parse", "--short", "HEAD")
    report.update(remove_filed_notes(home, actions["Retire"]))
    if state["notes"] and source is None:
        report["notes"] = notes_paths(home, state["notes"])
    elif state["notes"]:
        report["notes"] = [move_notes(home, source, i) for i in state["notes"]]
    return 0


def notes_beside(source: Path | None, ident: str) -> Path | None:
    """Where the filing skill writes entry `ident`'s approved notes before `inbox-commit` runs:
    beside the edit file `source`, as `<id>.notes.md` (558 R14). None without an edit file."""
    return source.parent / f"{ident}.notes.md" if source is not None else None


def move_notes(home: Path, source: Path, ident: str) -> dict:
    """Move the notes beside edit file `source` (`notes_beside()`) to seed `ident`'s filed path,
    joined after any there, the file beside removed once they are written: `path`, where they are,
    or null, with `why`. The entry is committed by now, so neither is a refusal."""
    beside = notes_beside(source, ident)
    text = read_notes(beside)
    if not text.strip():
        # None written first: where to write them, as before 558 (`notes_paths()`).
        return notes_paths(home, [ident])[0]
    path = filed_notes(home, ident)
    try:
        if why := notes_unignored(home, run_records.FILED_NOTES / path.name):
            return {"id": ident, "path": None, "why": why}
        had = read_notes(path)
        joined = run_records.joined_notes([had, text])
        if joined != had:
            write_notes(path, joined)
        beside.unlink()
    except OSError as e:
        return {"id": ident, "path": None, "why": f"the notes stay at {beside}: {e}"}
    return {"id": ident, "path": str(path), "why": None}


def _inbox_issues(
    home: Path, plan: dict, state: dict, report: dict, given: dict, actions: dict
) -> int:
    """`_inbox_commit()`'s last step on GitHub issues (558): the backend's `write()` in place of
    the commit, then each verdict and each entry's notes posted, every write keyed in the send
    record, so a rerun after any stop writes nothing twice. `commit` is null; `issues` names what
    was written, with each URL."""
    refusals = report["refusals"]
    plan["reasons"] = {k: given[k] for k in actions["Retire"] if k in given}
    report["commit"] = None
    # A groom with no edit writes nothing on GitHub: only its record, below (591 R14).
    edited = any(actions[s] for s in INBOX_SUBJECTS)
    _, why = register_github.write(home, plan) if edited else (None, None)
    report["issues"] = plan.get("issues") or []
    for key in ("unlinked", "renamed"):
        if plan.get(key):
            report[key] = plan[key]
    if why:
        refusals.append(f"the register wasn't all written on GitHub: {why}. Run it again: what "
                        "was written is skipped")  # fmt: skip
        return 1
    report["done"].append("issues")
    for raw in state["triaged"] or []:
        number, _, rest = raw.partition("=")
        verdict, _, ref = rest.partition(":")
        said = dict(w.partition("=")[::2] for w in state["whys"] or [])
        n = int(number.strip().lstrip("#"))
        url, why = register_github.post_verdict(
            home, n, verdict.strip(), ref.strip() or "-", said.get(str(n), "").strip()
        )
        if why:
            refusals.append(f"#{n}'s verdict wasn't posted: {why}. Run it again")
            return 1
    filed = {f"{plan.get('renamed', {}).get(i, i)}": i for i in actions["File"]}
    notes = []
    for ident in state["notes"]:
        path = notes_beside(state["source"], ident)
        text = read_notes(path) if path else ""
        if not text.strip():
            notes.append({"id": ident, "url": None, "why": f"no notes at {path}"})
            continue
        url, why = register_github.post_notes(home, next(
            (new for new, old in filed.items() if old == ident), ident), text)  # fmt: skip
        notes.append({"id": ident, "url": url, "why": why})
        if why is None and path is not None:
            with suppress(OSError):
                path.unlink()
    if notes:
        report["notes"] = notes
    if state.get("groomed"):
        if why := write_groom_record(home, state["cfg"]["git"]["base"]):
            refusals.append(f"the groom wasn't recorded: {why}. Run it again: what was written "
                            "is skipped")  # fmt: skip
            return 1
        report["done"].append("groomed")
    return 0


def write_groom_record(home: Path, trunk: str | None) -> str | None:
    """Write `GROOM_RECORD`, the base branch's commit now and the time, as the issues register's
    last groom (591 R14): only once every write of the groom is done, so a refused or failed run
    leaves none. Why it couldn't, or None."""
    sha = _git(home, "rev-parse", "--verify", "-q", f"{trunk}^{{commit}}") if trunk else None
    path = _groom_record_path(home)
    if not sha or path is None:
        return f"{trunk or 'the base branch'} has no commit to record it at"
    at = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    try:
        path.write_text(json.dumps({"sha": sha, "at": at}) + "\n", encoding="utf-8", newline="\n")
    except OSError as e:
        return str(e)
    return None


def uncommitted(home: Path) -> list[str]:
    """Every path in `home` that git shows as changed or untracked, ignored ones left out, sorted:
    by name, since porcelain's columns don't survive `_git()`'s strip."""
    names = ("-c", "core.quotePath=false")
    tracked = _git(home, *names, "diff", "--name-only", "HEAD") or ""
    untracked = _git(home, *names, "ls-files", "--others", "--exclude-standard") or ""
    return sorted({p for p in (*tracked.splitlines(), *untracked.splitlines()) if p})


# ---------------------------------------------------------------- intake
#
# Issues filed on the tracker by people who don't run a session. Each one the repo records has
# one record: an inbox entry's `Issue:` line, a change's `closes:` line, or an `Sdlc-Triaged:`
# trailer on the base branch for a verdict that closed it. The core decides what each record says
# on its issue and which issue is its parent; the tracker only sets it. Every comment is fixed
# text with ids, numbers and names filled in, and a person's reason or questions as approved.

TRIAGED_RE = re.compile(r"^Why #(\d+):\s*(.+)$")


def _intake_tracker(home: Path, cfg: dict):
    """(the tracker, None) when it reads intake, or (None, why not)."""
    why = archive_unavailable(home, cfg)
    if why:
        return None, why
    found = tracker(home, cfg)
    if not hasattr(found, "intake"):
        return None, f"the {cfg['archive']['target']} tracker reads no issues people file"
    return found, None


def _verdicts(home: Path, trunk: str | None) -> dict[int, dict]:
    """Each issue an `Sdlc-Triaged:` trailer on the base branch names: its verdict, what it rests
    on, and the reason its commit gives; the newest for an issue that has several. With the
    register on issues (558), each verdict comment triage posted, read through the tracker
    (`register_github.verdicts()`), over the trailers written before."""
    out: dict[int, dict] = {}
    log = (
        (_git(home, "log", "--format=%x1e%B", "--grep=^Sdlc-Triaged:", trunk) or "")
        if trunk
        else ""
    )
    for body in reversed(log.split("\x1e")):
        whys = {int(m.group(1)): m.group(2).strip() for ln in body.splitlines()
                if (m := TRIAGED_RE.match(ln.strip()))}  # fmt: skip
        for name, fields in ((metrics.parse_trailers(body) or {}).get("triaged") or {}).items():
            n = int(str(name).lstrip("#"))
            ref = str(fields.get("ref", "-"))
            out[n] = {"verdict": str(fields.get("verdict")), "ref": ref, "why": whys.get(n, "")}
    if register_of(home) is register_github:
        out.update(register_github.verdicts(home))
    return out


def recorded_issues(home: Path, committed_only: bool = False) -> dict[int, dict]:
    """Every issue the repo records, by number, each with what it should say on the tracker: its
    `comment`, `marker`, `parent`, and `close` reason when a verdict closed it, and `filed` (the
    entry id, change name or verdict that records it). A verdict outranks a change, and a change
    an entry: the newest decision about an issue is the one its filer follows. From the base
    branch's committed register when `committed_only`, else from every checkout's too, and every
    change's `entries.md` there.

    The one reader of all three records (an entry's `Issue:` line, a change's `closes:`, an
    `Sdlc-Triaged:` trailer), and the one that decides: the tracker's `mark()`, `unmark()` and
    `needs_info()` only set what this says, so a tracker still never reads `.sdlc/work/`."""
    home = main_root(home)
    cfg = load_config(home)[0]
    trunk = cfg["git"]["base"]
    register = f"{work_rel(home)}/{register_path(work_dir(home)).name}"
    on_issues = register_of(home) is register_github
    texts = [register_of(home).read(home, trunk) or ""] if trunk or on_issues else []

    def held_in(ident: str) -> str:
        # Where the entry is: the register file, or, on issues, its holder (558).
        if not on_issues:
            return register
        n = register_github.holder_of(home, ident)
        return f"#{n}" if n else "the register on GitHub issues"

    if not committed_only:
        for checkout in dict.fromkeys([home, *(p for p, _ in worktrees(home))]):
            # Held entries too: a seed split off at ship is its issue's record from then.
            texts += _register_texts(checkout)
    out: dict[int, dict] = {}
    for text in texts:
        for e in parse_entries(text):
            issues = entry_issues(e) or []
            if not issues:
                continue
            split = next((t for t in e["text"] if t.startswith("Split from ")), None)
            # The issue holds its own entry (585 R5): told so, never labelled `triaged`.
            adopted = on_issues and register_github.holder_of(home, e["id"]) == issues[0]
            for k, n in enumerate(issues):
                if n in out:
                    continue
                first = issues[0]
                where = "on this issue" if adopted else f"in {held_in(e['id'])}"
                if k:
                    comment = f"Filed with #{first} as {e['id']}; follow #{first} for progress."
                elif split:
                    name = split[len("Split from ") :].split(":", 1)[0].strip()
                    comment = f"Not resolved by {name}; it stays open as {e['id']}"
                    comment += ", on this issue." if adopted else f" {where}."
                elif adopted:
                    comment = (f"Filed as {e['id']} ([{e['status']}]) on this issue, which the "
                               "change that takes it up will close.")  # fmt: skip
                else:
                    comment = f"Filed as {e['id']} ([{e['status']}]) {where}."
                out[n] = {
                    "filed": e["id"],
                    "comment": comment,
                    "marker": f"<!-- sdlc:intake:{e['id']} -->",
                    "parent": first if k else None,
                    "close": None,
                    "label": bool(k) or not adopted,
                }
    for path in change_dirs(home):
        rec = load_change(path, home)
        if rec["stage"] == "dropped" or not rec.get("closes"):
            continue
        name, own = path.name, int(rec["id"])
        for n in rec["closes"]:
            out[n] = {
                "filed": name,
                "comment": f"Taken on by #{own} ({name}); follow #{own} for progress.",
                "marker": f"<!-- sdlc:intake:{name} -->",
                "parent": own,
                "close": None,
            }
    for n, v in _verdicts(home, trunk).items():
        ref, verdict = v["ref"], v["verdict"]
        if verdict == "resolved":
            comment = f"Already resolved by {ref}."
        else:
            comment = f"Closed as {verdict}: {v['why']}" + ("" if v["why"].endswith(".") else ".")
        dup = re.fullmatch(r"#(\d+)", ref) if verdict == "duplicate" else None
        out[n] = {
            "filed": f"#{n} {verdict}",
            "comment": comment,
            "marker": f"<!-- sdlc:triage:#{n} -->",
            "parent": int(dup.group(1)) if dup else None,
            "close": "completed" if verdict == "resolved" else "not planned",
        }
    return out


def intake_pulls(root: Path, home: Path, cfg: dict) -> dict | None:
    """The open pull requests no change owns, as triage counts them (784 R15): `{yours, listed,
    quiet, note}`, how many are the person's, listed and counted (`unowned_proposals()`), and why
    some may be missing (`remote_proposals()`'s note); None where nothing is read. From the
    listing `status` caches, asked again only when it is due (`pr_reading.for_status()`)."""
    said = pr_reading.for_status(home, cfg, [])
    if pr_reading.LISTING not in said:
        return None
    listing = said[pr_reading.LISTING]
    theirs, note = remote_proposals(root, cfg, listing)
    unowned = unowned_proposals(listing, owned_changes(root, theirs))
    return {
        "yours": sum(1 for p in unowned["listed"] if p["yours"]),
        "listed": len(unowned["listed"]),
        "quiet": sum(unowned["quiet"].values()),
        "note": note,
    }


def cmd_intake(root: Path) -> int:
    """What /sdlc:triage reads, as JSON: the open issues no change claims and triage hasn't
    labelled, each with `filed` naming the record the repo already holds for it (so a rerun only
    labels it) or null, and `from_host` when a host's `/sdlc:bug` filed it (`UPSTREAM_MARKER`);
    the `dangling` ones, labelled `triaged` with no record, each saying whether an unpushed
    commit closes it (`waits_on_push`, null with `dangling_unread` when those commits can't be
    read); the severities; the open changes an issue could go to; and `pull_requests`, the counts
    of the open pull requests no change owns (`intake_pulls()`). Writes nothing but the cached
    listing `status` writes too."""
    home = main_root(root)
    cfg = load_config(home)[0]
    out: dict = {"unavailable": None, "issues": [], "more": False, "dangling": []}
    out["pull_requests"] = intake_pulls(root, home, cfg)
    out["severities"] = severities(home, cfg)
    # Where an issue can go: each change still being built, with its intent's path, in its own
    # worktree, for triage to add the issue to its `closes:` line. One at ship or later is past it.
    out["open_changes"] = []
    for path in change_dirs(home):
        r = load_change(path, home)
        if r["stage"] in (None, "ship", "shipped", "dropped"):
            continue
        out["open_changes"].append(
            {"id": r["id"], "slug": r["slug"], "title": r["title"], "stage": r["stage"],
             "closes": r.get("closes") or [], "intent": str(path / "intent.md")}
        )  # fmt: skip
    found, why = _intake_tracker(home, cfg)
    if found is None:
        out["unavailable"] = why
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0
    issues, more, err = found.intake()
    if issues is None:
        out["unavailable"] = err
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 1
    records = recorded_issues(home)
    # A record only on disk, an entry written and not yet committed, isn't one mark-triaged will
    # act on: the register's commit comes first, so the skill commits it before it marks.
    committed = recorded_issues(home, committed_only=True)
    out["issues"] = [
        {
            **i,
            "filed": (records.get(i["number"]) or {}).get("filed"),
            "uncommitted": i["number"] in records and i["number"] not in committed,
            # Filed upstream by a host's `/sdlc:bug`: triage writes `Origin: host` on its entry.
            "from_host": (i.get("body") or "").lstrip().startswith(upstream.UPSTREAM_MARKER),
        }
        for i in issues
    ]
    out["more"] = more
    dangling, err = found.dangling(set(records))
    # One a commit the base branch hasn't pushed closes lost its record to that commit's close:
    # it waits on the push, and isn't triage's again. Unread, none is said not to wait: each is
    # null, and `dangling_unread` says why, so triage offers none of them on a guess.
    closed_by = getattr(found, "closed_by", None)
    closing = unpushed_closes(home, cfg, closed_by) if dangling and closed_by else None
    if dangling and closing is None:
        out["dangling_unread"] = "couldn't read the commits the base branch hasn't pushed"
    out["dangling"] = [
        {**d, "waits_on_push": None if closing is None else d.get("number") in closing}
        for d in dangling or []
    ]
    if err:
        out["dangling_error"] = err
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


@command("intake", "the open issues triage has to read, as JSON; writes nothing")
def cli_intake(root: Path, home: Path, args) -> int:
    return cmd_intake(root)


# Ship's own passes beyond its four, which a hand-built change gets as the factory's reviewers
# would review it: each `preflight`'s `passes` part says applies, from the diff, the change's
# tier and spec, and the base branch's `[ui]` and `[docs]`, never the skill. A factory run (a
# `decision.md`) gets none: its own reviewers ran. `ui` is the UI and the UX review, which share
# one set of screenshots.
PASS_NAMES = ("security", "behaviour", "ui", "docs")


def _docs_list_at(home: Path, trunk: str | None) -> list[str]:
    """`[docs] context` and `[docs] reviewed` as the base branch's `.sdlc/config.toml` holds them,
    never the checkout's, so a change can't take its own docs out of the docs review: each
    unset, or not a list of text, is its `CONFIG_KEYS` default. `factory.py`'s `_docs_at()` reads
    the same two."""
    lists = _docs_lists_at(home, trunk) or {k: list(CONFIG_KEYS["docs"][k]) for k in DOCS_LISTS}
    return [p for key in DOCS_LISTS for p in lists[key]]


DOCS_LISTS = ("context", "reviewed")


def _docs_lists_at(home: Path, trunk: str | None) -> dict[str, list[str]] | None:
    """`_docs_list_at()`'s two lists apart, keyed by name, or None when there is no base branch
    `trunk` to read them from. A show that succeeds proves the branch, so the branch is probed only
    when the show fails, as `_config_at()` does (833)."""
    if not trunk:
        return None
    text = _git(home, "show", f"refs/heads/{trunk}:{HOST_DIR}/config.toml")
    if text is None and _git(home, "rev-parse", "--verify", "-q", f"refs/heads/{trunk}") is None:
        return None
    try:
        table = tomllib.loads(text or "").get("docs", {})
    except tomllib.TOMLDecodeError:
        table = {}
    table = table if isinstance(table, dict) else {}
    out = {}
    for key in DOCS_LISTS:
        value = table.get(key)
        texts = isinstance(value, list) and all(isinstance(v, str) for v in value)
        out[key] = list(value) if texts else list(CONFIG_KEYS["docs"][key])
    return out


def _docs_applies(
    checkout: Path,
    listed: list[str],
    changed: list[str],
    files: list[str] | None = None,
    diffed: list[str] | None = None,
) -> str | None:
    """Why the docs review doesn't apply to a diff touching `changed` (the change folder left
    out), or None when it does: (a) a changed path is a listed doc, (b) a listed doc names a
    changed path or its file name, (c) a `CLAUDE.md` or `AGENTS.md` sits above one, or (e) one
    lies outside `tests/`. `factory.py`'s `docs_review()` is the same rule, with (d), an earlier
    round's, which ship has none of. Only (b) needs the files `checkout` holds, so it is tried
    last: `files`, for a tree git can't list (`pull_review.py`'s), else git's tracked files and
    `diffed`, every path of the caller's `changed_paths()` reading, its untracked ones among
    them, so they are never listed twice (677)."""
    if risk_paths(changed, listed):
        return None
    if any(not c.startswith("tests/") for c in changed):
        return None
    for c in changed:
        for parent in PurePosixPath(c).parents:
            if any((checkout / parent / n).is_file() for n in ("CLAUDE.md", "AGENTS.md")):
                return None
    if files is None:
        said = _git(checkout, "ls-files", "--cached") or ""
        files = list(dict.fromkeys([*said.splitlines(), *(diffed or [])]))
    docs = [p for p in risk_paths(files, listed) if (checkout / p).is_file()]
    names = {p for c in changed for p in (c, PurePosixPath(c).name)}
    for doc in docs:
        text = (checkout / doc).read_text(encoding="utf-8", errors="replace")
        if any(n in text for n in names):
            return None
    return "the diff touches only tests/, and no doc names a path it changed"


def _passes_report(root: Path, path: Path, risk: dict | None, found=_UNREAD) -> dict:
    """Which of ship's passes apply to change `path`, each `{"applies", "why"}`, `ui` with the
    `shots` it can read (`_current_shots()`): `security` on a deep diff (`risk`), `behaviour` on a
    Tier 2 with a filled spec, `ui` when the base branch's `[ui]` is complete and the diff touches
    its paths. `why` says why one doesn't apply, or why `ui` has no shots, with none taken the
    command that takes them when `sdlc-factory` is enabled. None applies on a factory run, whose
    own reviewers ran. The diff is `found`, `_change_diff()`'s, read here when not given. Writes
    nothing."""
    home = main_root(root)
    trunk = load_config(home)[0]["git"]["base"]

    def no(why: str) -> dict:
        return {"applies": False, "why": why}

    yes = {"applies": True, "why": None}
    if (path / run_records.DECISION_FILE).exists():
        return {name: no("a factory run: its own reviewers ran") for name in PASS_NAMES}
    out: dict = {}
    if risk is None:
        out["security"] = no(f"no merge base with {trunk!r}")
    else:
        out["security"] = dict(yes) if risk["deep"] else no("the diff touches no sensitive path")
    spec = path / "spec.md"
    if load_change(path, home)["tier"] != 2:
        out["behaviour"] = no("not a Tier 2 change")
    elif not spec.is_file() or is_unfilled(spec):
        out["behaviour"] = no("no filled spec.md")
    else:
        out["behaviour"] = dict(yes)
    ui = _ui_at(home, trunk)
    found = _change_diff(root, path) if found is _UNREAD else found
    changed = list(
        dict.fromkeys(p for _, p_, to in (found or (None, []))[1] for p in (p_, to) if p)
    )
    if not ui["complete"]:
        out["ui"] = no(f"the base branch's {FACTORY_CONFIG.as_posix()} has no complete [ui]")
    elif not risk_paths(changed, ui["paths"]):
        out["ui"] = no("the diff touches no [ui] path")
    else:
        shots, why = _current_shots(checkout_of(path), path.name, ui, changed)
        # Only a pointer: ship never starts a server or takes a screenshot itself.
        if why == NO_SHOTS and not factory_enabled(home)[0]:
            why = f"{why}: sdlc-factory isn't enabled, so none can be taken"
        elif why == NO_SHOTS:
            ident = path.name.split("-", 1)[0]
            why = f"{why}: take them with factory.py shots {ident} --round 1 --role ui"
        out["ui"] = {"applies": True, "why": why, "shots": shots}
    if found is None:
        out["docs"] = no(f"no merge base with {trunk!r}")
    else:
        own = [p for p in changed if not p.startswith(work_rel(home) + "/")]
        why = _docs_applies(checkout_of(path), _docs_list_at(home, trunk), own, diffed=changed)
        out["docs"] = no(why) if why else dict(yes)
    return out


# Each pass's note lines (`PASS_LINES`), and how ship's refusal and question name each.
PASS_OF = (("security", "security"), ("behaviour", "behaviour"), ("ui", "ui"), ("ui", "ux"),
           ("docs", "docs"))  # fmt: skip
PASS_SAID = {"security": "Security review", "behaviour": "Behaviour check", "ui": "UI review",
             "ux": "UX review", "docs": "Docs review"}  # fmt: skip


def _passes_said(passes: dict, said: dict) -> dict:
    """What findings.md's note says (`said`) of each note line whose pass applies (`passes`),
    for ship's question: a line unsaid is left out, as ship refuses it anyway."""
    return {line: said[line] for name, line in PASS_OF
            if passes[name]["applies"] and said.get(line) is not None}  # fmt: skip


def _passes_clauses(passes: dict) -> list[str]:
    """Ship's question's clauses for its passes: the ones that ran in one, `after the security
    review, the behaviour check and the UI and UX reviews`, then each skip with why."""
    ran = [line for line in PASS_SAID if (passes.get(line) or {}).get("ran")]
    names = {"security": "the security review", "behaviour": "the behaviour check",
             "docs": "the docs review"}  # fmt: skip
    shown = [names[line] for line in ran if line in names]
    pages = [line.upper() for line in ("ui", "ux") if line in ran]
    if pages:
        shown.append(f"the {' and '.join(pages)} review{'s' if len(pages) > 1 else ''}")
    clauses = [f"after {_and(shown)}"] if shown else []
    for line, said in PASS_SAID.items():
        note = passes.get(line)
        if note and not note["ran"]:
            clauses.append(f"without the {said[0].lower() + said[1:] if line in names else said} "
                           f"({note['why'] or 'no reason given'})")  # fmt: skip
    return clauses


def _pass_applies(parts: dict, name: str) -> bool:
    return bool(((parts.get("passes") or {}).get(name) or {}).get("applies"))


# Ship's rare branches: each file beside skills/ship/SKILL.md, in the order ship reads them, and
# when it applies, from preflight's parts and the change's folder. Ship reads only the files this
# names, so whether a branch applies is the script's call, never the skill's.
SHIP_BRANCHES = {
    "factory.md": lambda parts, path: (path / run_records.DECISION_FILE).exists(),
    # A run's open ledger lines, whether or not it reached its approver (254).
    "assumed.md": lambda parts, path: bool(
        parts["decisions"]["assumed"] or parts["decisions"]["blocking"]
    ),
    "undone.md": lambda parts, path: bool(parts["undone"]["items"]),
    "closes.md": lambda parts, path: bool(parts["closes"]["closes"]),
    "recover.md": lambda parts, path: bool((parts["risk"] or {}).get("irreversible")),
    "fresh.md": lambda parts, path: bool((parts["risk"] or {}).get("deep")),
    "security.md": lambda parts, path: _pass_applies(parts, "security"),
    "behaviour.md": lambda parts, path: _pass_applies(parts, "behaviour"),
    "ui.md": lambda parts, path: _pass_applies(parts, "ui"),
    "docs.md": lambda parts, path: _pass_applies(parts, "docs"),
    "cases.md": lambda parts, path: bool(
        parts["cases"].get("available")
        and (parts["cases"].get("scope") or parts["cases"].get("unread"))
    ),
    # Step 0 reads it on `base`'s `resolvable`; once a resolution is recorded, every later step.
    "conflict.md": lambda parts, path: (path / CONFLICTS).is_file(),
}


def ship_branches(parts: dict, path: Path) -> list[str]:
    """The files of `SHIP_BRANCHES` that apply to change `path`, given `preflight`'s parts."""
    return [name for name, applies in SHIP_BRANCHES.items() if applies(parts, path)]


def cmd_preflight(root: Path, ident: str) -> int:
    """Everything /sdlc:ship's Step 0 looks up about a change, as one JSON object: its undone
    items, the nits its diff touches, the issues it would close, its acceptance checks, the
    findings an earlier run of its review left, the sensitive and irreversible paths it touches,
    the context docs its diff could have made wrong, each part as its own command gives it, and
    `decisions`, a factory run's open ledger lines (`run_records.open_ledger()`, 254),
    then `branches`, the files beside ship's skill that these call for, `untracked`, the untracked
    paths outside the change's own files (`_own_untracked()`), for Step 0 to ask about, and `ci`,
    CI on the base branch's tip (`base_ci()`, with `CI_FRESH`, so a landing's preflights share one
    call); neither of the last two ever adds a problem. Writes no artifact, only the CI cache in
    the git common dir, so it is allowed without a prompt. Exits 1 when a part reports problems,
    after printing every part."""
    listed = _checkouts(root)
    path = _one_change(root, ident, listed)
    if path is None:
        return 1
    home = main_root(root)
    rec = load_change(path, home)
    checkout = checkout_of(path)
    cfg = load_config(home)[0]
    trunk = cfg["git"]["base"]
    # The change's diff, read once and handed to each part that reads it (671 R3).
    found = changed_paths(checkout, trunk) if trunk else None
    parts = {
        "undone": _undone_report(root, path),
        "nits": _nits_report(root, path, None, found, listed),
        "closes": _closes_report(root, path),
        "checks": _checks_report(root, path),
        "findings": _findings_report(path),
        "risk": _risk_report(root, path, found),
        "context": _context_report(checkout, trunk, found),
        "cases": _cases_report(root, path, found),
        "decisions": run_records.open_ledger(path),
    }
    parts["passes"] = _passes_report(root, path, parts["risk"], found)
    parts["branches"] = ship_branches(parts, path)
    problems = [f"{name}: no merge base with {trunk!r}" for name, p in parts.items() if p is None]
    # After the problems: an untracked file is a question for Step 0, never a refusal here.
    tree = Path(_git(path, "rev-parse", "--show-toplevel") or checkout)
    parts["untracked"] = _own_untracked(tree, path)[1]
    parts["ci"] = ci_reading.base_ci(
        home, cfg, ci_reading.CI_FRESH
    )  # after the problems: a red base never refuses
    for name in ("nits", "checks", "findings", "decisions"):
        problems += [f"{name}: {p}" for p in (parts[name] or {}).get("problems") or []]
    out = {"change": path.name, "tier": rec["tier"], "stage": rec["stage"],
           "folder": _shown(path, root), **parts, "problems": problems}  # fmt: skip
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 1 if problems else 0


def _and(names: list[str]) -> str:
    """`A`, `A and B`, `A, B and C`."""
    return names[0] if len(names) == 1 else f"{', '.join(names[:-1])} and {names[-1]}"


def _issues(numbers: list[int]) -> str:
    """`#1`, `#1 and #2`, `#1, #2 and #3`, each number once."""
    return _and([f"#{n}" for n in sorted(set(numbers))])


def _question_head(findings: list[dict], rounds: dict | None = None) -> tuple[str, list[str], bool]:
    """How ship's question opens, its options, and whether a yes commits, from the change's
    findings: ship's recommendation leads, and `yes` takes it. Findings still `open` are fixed and
    reviewed again before any commit; ones proposed `fix` are fixed inside the yes, then committed.
    `fix all N first` is offered when more could be fixed than ship recommends: every finding not
    already `fixed`, dismissed `wrong` or `intentional`, or pre-existing. From review round 2
    (`rounds`, `question_rounds()`), when every `fix` finding is a Nit and the round raised no
    Important or is `SHIP_ROUNDS` or later, it winds down (251 R10): `yes` commits, filing them as
    nits, and `fix <ids> first` fixes them and asks again."""
    open_ = [e["id"] for e in findings if e["disposition"] == "open"]
    fix = [e for e in findings if e["disposition"] == "fix"]
    fixable = [
        e for e in findings
        if e["rank"] != "preexisting" and e["disposition"] not in ("fixed", "wrong", "intentional")
    ]  # fmt: skip
    recommended = [e["id"] for e in findings if e["disposition"] in ("open", "fix")]
    fix_all = [f"fix all {len(fixable)} first"] if len(fixable) > len(recommended) else []
    if open_:
        return (
            f"Fix {_and(recommended)}, then review again",
            ["yes", *fix_all, "edit the findings"],
            False,
        )
    if fix:
        ids = _and([e["id"] for e in fix])
        nits = "a nit" if len(fix) == 1 else "nits"
        if (
            all(e["rank"] == "nit" for e in fix)
            and rounds
            and rounds["round"] >= 2
            and (rounds["no_important"] or rounds["round"] >= SHIP_ROUNDS)
        ):
            return (
                f"Commit this after review round {rounds['round']}, filing {ids} as {nits}",
                ["yes", f"fix {ids} first", *fix_all, "edit the message"],
                True,
            )
        unfixed = (
            [f"commit without fixing, recording {ids} as {nits}"]
            if all(e["rank"] == "nit" for e in fix)
            else []
        )
        return f"Fix {ids}, then commit this", ["yes", *fix_all, *unfixed, "edit the message"], True
    return "Commit this", ["yes", *fix_all, "edit the message"], True


# The most lines a WAIT's dialog preview shows before it is cut (210). Copied into `factory.py`,
# which never imports this script, and pinned to it by a test.
PREVIEW_LINES = 40


def _preview_cut(text: str, path: str | None) -> str:
    """A WAIT's preview cut to `PREVIEW_LINES`: past it, the first lines and a closing line saying
    how many more there are, in `path`, or `shown above` when no file holds them yet. `sdlc.py`
    and `factory.py` each hold this text, since neither imports the other, pinned by a test."""
    lines = text.splitlines()
    more = len(lines) - PREVIEW_LINES
    if more <= 0:
        return text
    where = f" in {path}" if path else ", shown above"
    closing = f"… {more} more line{'s' if more > 1 else ''}{where}"
    return "\n".join([*lines[:PREVIEW_LINES], closing])


def ship_question(
    folder: str,
    closes: list[int],
    target: str | None,
    context: bool,
    nits: bool,
    closing: list[int],
    split: list[int],
    register: str,
    bugs: bool = False,
    sensitive: list[str] | None = None,
    irreversible: bool = False,
    fresh: dict | None = None,
    findings: list[dict] | None = None,
    cases: dict | None = None,
    conflicts: list[str] | None = None,
    passes: dict | None = None,
    ci: dict | None = None,
    rounds: dict | None = None,
    assumed: list[str] | None = None,
    changed: list[str] | None = None,
) -> tuple[str | None, str | None]:
    """Ship's WAIT question for change `folder` (`.sdlc/work/NNN-slug`), as (question, None), or
    (None, why) when the issues named don't partition its `closes:` line: ship asks about every
    one, so the question never leaves one out. It opens with ship's recommendation from
    `findings` and the review `rounds` (`_question_head()`). A question that commits has each
    clause only when its fact is: the sensitive paths the diff touches, a red CI on the base's
    tip (`ci`, `base_ci()`'s reading), the files a conflict with the base was resolved in
    (`conflicts`, from the change's conflicts.md), a fresh review that didn't run (`fresh`, from
    findings.md's note), skill evals that didn't run (`cases`, from the same note), ship's passes
    that ran and those skipped (`passes`, each applying pass's note line, `_passes_said()`), each
    open default in a factory run's ledger (`assumed`, its ids), confirmed as shown or, named in
    `changed`, changed as shown (254), how to recover what a revert can't undo, the context
    update shown, the
    nits recorded in `register`, the pre-existing findings filed there as bugs, the issues closed
    and split off, and the issue update unless `archive.target` is `none`."""
    named = set(closes)
    stray = sorted(n for n in {*closing, *split} if n not in named)
    if stray:
        return None, f"{_issues(stray)} not on the change's closes: line"
    both = sorted(set(closing) & set(split))
    if both:
        return None, f"{_issues(both)} given to both --closing and --split"
    left = sorted(named - set(closing) - set(split))
    if left:
        return None, f"{_issues(left)} on closes: but given to neither --closing nor --split"
    stray = [d for d in dict.fromkeys(changed or []) if d not in (assumed or [])]
    if stray:
        return None, f"--changed {', '.join(stray)}: not an open default in its ledger"
    lead, options, commits = _question_head(findings or [], rounds)
    if not commits:
        return f"{lead}? ({' / '.join(options)})", None
    clauses = []
    if sensitive:
        shown = sensitive[:RISK_SHOWN]
        more = len(sensitive) - len(shown)
        names = [*shown, f"{more} more"] if more else shown
        clauses.append(f"touching sensitive path{'s' if len(sensitive) > 1 else ''} {_and(names)}")
    if ci and ci["state"] == "red":
        clauses.append(
            f"on a base whose {ci_reading._ci_red_at(ci)}"
            + (f" ({ci['url']})" if ci["url"] else "")
        )
    if conflicts:
        shown = conflicts[:RISK_SHOWN]
        more = len(conflicts) - len(shown)
        clauses.append(f"with the conflicts in {_and([*shown, f'{more} more'] if more else shown)} "
                       "resolved")  # fmt: skip
    if fresh and not fresh["ran"]:
        clauses.append(f"without the fresh review ({fresh['why'] or 'no reason given'})")
    if cases and not cases["ran"]:
        clauses.append(f"without the skill evals ({cases['why'] or 'no reason given'})")
    clauses += _passes_clauses(passes or {})
    if assumed:
        clauses.append(_assumed_clause(assumed, set(changed or [])))
    if irreversible:
        clauses.append("with how to recover it shown")
    if context:
        clauses.append("with the context update shown")
    if nits:
        clauses.append(f"the nits shown recorded in {register}")
    if bugs:
        clauses.append(f"the bugs shown filed in {register}")
    issues = []
    if closing:
        issues.append(f"closing {_issues(closing)} when it lands")
    if split:
        seeds = "a seed" if len(set(split)) == 1 else "seeds"
        issues.append(f"splitting {_issues(split)} off as {seeds}")
    if issues:
        clauses.append(" and ".join(issues))
    stamped = f"{folder}/ stamped shipped"
    body = f", {', '.join(clauses)}, and {stamped}" if clauses else f", with {stamped}"
    then = "" if target == "none" else ", then update its issue"
    return f"{lead}{body}{then}? ({' / '.join(options)})", None


def _assumed_clause(assumed: list[str], changed: set[str]) -> str:
    """Ship's question's clause for a run's open defaults: `with assumed decisions D2 and D3
    confirmed as shown`, `… D2 confirmed as shown and D4 changed as shown`, or every one changed."""
    kept = [d for d in assumed if d not in changed]
    moved = [d for d in assumed if d in changed]
    first = kept or moved
    said = [f"{_and(kept)} confirmed as shown"] if kept else []
    said += [f"{_and(moved)} changed as shown"] if moved else []
    return f"with assumed decision{'s' if len(first) > 1 else ''} {' and '.join(said)}"


def cmd_ship_question(root: Path, ident: str, context: bool, nits: bool,
                      closing: list[int], split: list[int], bugs: bool = False,
                      changed: list[str] | None = None) -> int:  # fmt: skip
    """Print ship's WAIT question for a change, from what its Step 4 decided, its findings.md, and
    what its diff touches, CI on the base's tip (`base_ci()`), the review rounds in its ship
    marker (`review_rounds_of()`) and a factory run's open defaults
    (`run_records.open_ledger()`), which the script reads itself so the skill can't leave a
    sensitive path, a red base, a recommended fix, a round or an assumed decision out; `changed`
    names the defaults the person changed. Writes no artifact, only the CI cache."""
    path = _one_change(root, ident)
    if path is None:
        return 1
    home = main_root(root)
    cfg = load_config(home)[0]
    rel = work_rel(root)
    found = _readable_findings(path)
    if found is None:
        return 1
    found_risk = _risk_report(root, path)
    risk = found_risk or {"sensitive": [], "irreversible": []}
    passes = _passes_said(_passes_report(root, path, found_risk), found["passes"])
    question, why = ship_question(
        f"{rel}/{path.name}", load_change(path, home).get("closes") or [],
        cfg["archive"]["target"], context, nits, closing, split, f"{rel}/{INBOX}", bugs,
        risk["sensitive"], bool(risk["irreversible"]), found["fresh"], found["entries"],
        found["cases"], conflicts_resolved(path), passes,
        ci_reading.base_ci(home, cfg, ci_reading.CI_FRESH),
        question_rounds(review_rounds_of(root, path.name), found["entries"]),
        [d["id"] for d in run_records.open_ledger(path)["assumed"]], changed,
    )  # fmt: skip
    if question is None:
        print(f"⚠  {path.name}: {why}. Not asking.", file=sys.stderr)
        return 1
    print(question)
    return 0


def _readable_findings(path: Path) -> dict | None:
    """Change `path`'s findings, or None, its problems said, when findings.md won't read: ship's
    question and its preview refuse it alike."""
    found = findings_entries(path)
    if found["problems"]:
        print(
            f"⚠  {path.name}/{FINDINGS}: {'; '.join(found['problems'])}. Not asking.",
            file=sys.stderr,
        )
        return None
    return found


def ship_preview(
    folder: str,
    findings: list[dict],
    rows: list[tuple[str, str, str | None]],
    assumed: list[dict] | None = None,
    changed: set[str] | frozenset[str] = frozenset(),
) -> str:
    """What ship's yes commits, for its WAIT's dialog preview: each finding by id, rank and
    disposition, each open default of a factory run's ledger (`assumed`, `open_ledger()`'s), as
    confirmed with its first option or as `changed` (254), every path the diff touches
    (`<status> <path>`, a rename `R <old> → <new>`), and the stamp line for change `folder`, cut to
    `PREVIEW_LINES` (ship shows all of it above). The commit message comes before it, in the
    skill: the message is the model's, never the script's."""
    said = [f"{e['id']} {e['rank']} → {e['disposition']}: {e['title']}" for e in findings]
    lines = ["Findings:", *said] if said else ["Findings: none"]
    if assumed:
        lines.append("Assumed decisions:")
        for d in assumed:
            if d["id"] in changed:
                lines.append(f"{d['id']} changed: {d['text']}")
            else:
                first = f" — assumed: {d['options'][0]['option']}" if d["options"] else ""
                lines.append(f"{d['id']} confirmed: {d['text']}{first}")
    lines.append("Paths:")
    lines += [f"{s} {p} → {to}" if to else f"{s} {p}" for s, p, to in rows]
    lines.append(f"{folder}/ stamped shipped")
    return _preview_cut("\n".join(lines), None)


def cmd_ship_preview(root: Path, ident: str, changed: list[str] | None = None) -> int:
    """Print ship's WAIT preview for a change (`ship_preview()`), refusing a findings.md that won't
    read, or a `changed` id that isn't an open default, as its question does. Writes nothing."""
    path = _one_change(root, ident)
    if path is None:
        return 1
    found = _readable_findings(path)
    if found is None:
        return 1
    assumed = run_records.open_ledger(path)["assumed"]
    stray = [d for d in dict.fromkeys(changed or []) if d not in [a["id"] for a in assumed]]
    if stray:
        print(
            f"⚠  {path.name}: --changed {', '.join(stray)}: not an open default in its ledger. "
            "Not asking.",
            file=sys.stderr,
        )
        return 1
    rows = _diff_rows(root, path)
    if rows is None:
        trunk = load_config(main_root(root))[0]["git"]["base"]
        print(f"⚠  no merge base with {trunk!r}: is this a git checkout?", file=sys.stderr)
        return 1
    print(
        ship_preview(
            f"{work_rel(root)}/{path.name}", found["entries"], rows, assumed, set(changed or [])
        )
    )
    return 0


@command(
    "preflight",
    "everything ship looks up about a change, as JSON; writes nothing",
    arg("id", help="the 3-digit id, e.g. 025"),
    arg("--preview", action="store_true", help="print ship's WAIT preview instead"),
    arg("--fixes", action="store_true", help="print what the next fresh review reads instead"),
    arg("--question", action="store_true", help="print ship's WAIT question instead, from:"),
    arg("--context", action="store_true", help="a context update was proposed"),
    arg("--nits", action="store_true", help="nits are added or retired"),
    arg("--bugs", action="store_true", help="pre-existing findings are filed"),
    arg(
        "--closing", action="append", type=int, default=[], metavar="N",
        help="an issue on closes: this change resolved; repeatable",
    ),
    arg(
        "--split", action="append", type=int, default=[], metavar="N",
        help="an issue on closes: split off as a seed; repeatable",
    ),
    arg(
        "--changed", action="append", default=[], metavar="D<n>",
        help="an open default the person changed; repeatable, with --question or --preview",
    ),
    arg("--shipping", action="store_true", help=SHIPPING_HELP),
)  # fmt: skip
def cli_preflight(root: Path, home: Path, args) -> int:
    outputs = [f"--{name}" for name in ("fixes", "question", "preview") if getattr(args, name)]
    if len(outputs) > 1:
        print(
            f"⚠  preflight: {' and '.join(outputs)} are separate outputs: run each on its own.",
            file=sys.stderr,
        )
        return 1
    given = [
        f"--{name}" for name in ("context", "nits", "bugs", "closing", "split")
        if getattr(args, name)
    ]  # fmt: skip
    if args.preview and given:
        print(
            f"⚠  preflight: {', '.join(given)} only word ship's question, which --preview "
            "doesn't ask; run --question for it.",
            file=sys.stderr,
        )
        return 1
    if args.shipping:
        # Ship's question is open from the moment it is worded until a fix answer's own
        # `preflight` moves the card back to the gate.
        step = "review" if args.fixes else "gate"
        _mark_shipping(root, args.id, "asking" if args.question or args.preview else step)
    if args.preview:
        return cmd_ship_preview(root, args.id, args.changed)
    if args.question:
        return cmd_ship_question(
            root,
            args.id,
            args.context,
            args.nits,
            args.closing,
            args.split,
            args.bugs,
            args.changed,
        )
    given += ["--changed"] if args.changed else []
    if given:
        print(
            f"⚠  preflight: {', '.join(given)} only word ship's question; add --question.",
            file=sys.stderr,
        )
        return 1
    if args.fixes:
        return cmd_fixes(root, args.id)
    return cmd_preflight(root, args.id)


def cmd_fixes(root: Path, ident: str) -> int:
    """Print what a change's next fresh review reads (`fix_scope()`), as JSON, for ship's
    `fresh.md`. Writes nothing."""
    path = _one_change(root, ident)
    if path is None:
        return 1
    print(json.dumps(fix_scope(root, path), indent=2, ensure_ascii=False))
    return 0


def cmd_closes(root: Path, ident: str) -> int:
    """The issues a change's `closes:` line names, each with its title and state, as JSON, for
    /sdlc:ship to ask about one by one. Writes nothing."""
    path = _one_change(root, ident)
    if path is None:
        return 1
    print(json.dumps(_closes_report(root, path), indent=2, ensure_ascii=False))
    return 0


@command(
    "closes",
    "the issues a change's closes: line names, with titles; writes nothing",
    arg("id"),
)
def cli_closes(root: Path, home: Path, args) -> int:
    return cmd_closes(root, args.id)


def _closes_report(root: Path, path: Path) -> dict:
    """The issues change `path`'s `closes:` line names, with titles where the tracker answers,
    for `closes` and `preflight`. With the register on issues, `filed: [N]` when the change's own
    issue N is one someone filed (585 R11), or `filed_unread` with why it can't be told: the
    register can't be read, or, for a change taking a seed (`idea:` or `fixes:`), N isn't open in
    it, as when its filer closed it. It errs towards the factory's `issue` signal."""
    home = main_root(root)
    cfg = load_config(home)[0]
    rec = load_change(path, home)
    numbers = rec.get("closes") or []
    out: dict = {"change": path.name, "closes": [{"number": n} for n in numbers]}
    found, why = _intake_tracker(home, cfg)
    if numbers and found is not None:
        out["closes"] = found.titles(numbers)
    elif numbers:
        out["unavailable"] = why
    if register_of(home) is register_github and str(rec.get("id") or "").isdigit():
        own = int(rec["id"])
        try:
            filed = register_github.filed_by_someone(home, own)
        except OSError as e:
            out["filed_unread"] = str(e)
        else:
            if filed:
                out["filed"] = [own]
            elif filed is None and (rec.get("ideas") or rec.get("idea") or rec.get("fixes")):
                out["filed_unread"] = (
                    f"#{own} isn't open in the register, so whether someone filed it can't be told"
                )
    return out


def mark_issues(home: Path, found, only: set[int] | None = None) -> dict:
    """Bring every open issue the base branch and the open changes record (or those of them in
    `only`) in line with its record on the tracker: its comment once, the `triaged` label, its
    parent, and closed for a verdict that closes it. A full pass (no `only`) also sends back to
    triage each one it marked whose record went (`unmark_withdrawn()`). Never raises; what
    failed is listed."""
    report: dict = {"done": [], "failed": []}
    records = recorded_issues(home, committed_only=True)
    if only is not None:
        records = {n: r for n, r in records.items() if n in only}
    if not records and (only is not None or not hasattr(found, "unmark")):
        return report
    # A full pass (close, mark-triaged) lists each issue's marks once, where the tracker can, so an
    # issue marked already costs no view of its own. A pass over a change's own few (`only`) lists
    # the numbers alone: every open issue's comments would cost more than the views they save.
    # A marks listing that fails falls back to the numbers.
    try:
        marks = None
        if only is None and hasattr(found, "open_marks"):
            marks = found.open_marks()
        still_open = marks if marks is not None else found.open_numbers()
    except Exception as e:  # a tracker that fails here still lets close land
        report["failed"].append(f"listing open issues: {type(e).__name__}: {e}")
        return report
    if still_open is None:
        report["failed"].append("couldn't list the open issues")
        return report
    marks = marks or {}
    for n, r in sorted(records.items()):
        if n not in still_open:
            continue
        seen = marks.get(n)
        label = r.get("label", True)
        if (
            seen
            and r["parent"] is None
            and not r["close"]
            and (seen["triaged"] or not label)
            and not seen["needs_info"]
            and any(r["marker"] in body for body in seen["comments"])
        ):
            continue
        # An adopted issue (585 R5) is told without `triaged`, and only a tracker that can is asked.
        more = {} if label else {"label": False}
        err = found.mark(n, r["comment"], r["marker"], parent=r["parent"], close=r["close"], **more)
        (report["failed"] if err else report["done"]).append(err or f"#{n}: {r['filed']}")
    if only is None and hasattr(found, "unmark"):
        for k, v in unmark_withdrawn(home, found, marks).items():
            report[k] += v
    return report


# A comment core leaves on an issue: its marker names the record (`intake`, `triage`) or the one
# that let it go (`withdrawn`). Read from `open_marks()`'s comment bodies.
CORE_MARK_RE = re.compile(r"<!-- sdlc:(intake|triage|withdrawn):(.+?) -->")


def _last_core_mark(comments: list[str]) -> tuple[str, str] | None:
    """(kind, ref) of the newest comment core left on an issue, or None when it left none."""
    for body in reversed(comments):
        if m := CORE_MARK_RE.search(body):
            return m.group(1), m.group(2)
    return None


def unpushed_closes(home: Path, cfg: dict, closed_by) -> set[int] | None:
    """The issues a commit the base branch holds and its remote-tracking ref doesn't would close,
    each commit's message read by the tracker's `closed_by()`; with no tracking ref, every commit
    on the base branch, since none is known to be pushed. None when git can't say. Read locally."""
    remote, trunk = cfg["release"]["remote"], cfg["git"]["base"]
    if not trunk:
        return None
    ref = f"refs/remotes/{remote}/{trunk}"
    known = _git(home, "rev-parse", "-q", "--verify", ref) is not None
    out = _git(home, "log", "--format=%B%x03", f"{ref}..{trunk}" if known else trunk)
    if out is None:
        return None
    return {n for body in out.split("\x03") for n in closed_by(body)}


def unmark_withdrawn(home: Path, found, marks: dict[int, dict] | None) -> dict:
    """Send back to triage each open issue whose record went (an entry's `Issue:` line removed by
    hand): still `triaged`, core's newest comment on it a mark (not a withdrawal), no record the
    repo holds names it (`recorded_issues()`, every checkout's), and no commit the base branch
    hasn't pushed closes it, which close's pass, between its Close commit and the push, must
    leave for the push. Nothing on a guess: no listing of `marks`, no `closed_by()`, or git
    unable to read the unpushed commits, and nothing is unmarked. Never raises."""
    report: dict = {"done": [], "failed": []}
    closed_by = getattr(found, "closed_by", None)
    if not marks or closed_by is None:
        return report
    left = {}
    for n, seen in sorted(marks.items()):
        last = _last_core_mark(seen["comments"])
        if seen["triaged"] and last and last[0] != "withdrawn":
            left[n] = last[1]
    if not left:
        return report
    recorded = recorded_issues(home)
    left = {n: ref for n, ref in left.items() if n not in recorded}
    if not left:
        return report
    try:
        closing = unpushed_closes(home, load_config(home)[0], closed_by)
    except Exception as e:  # a tracker that fails here still lets close land
        report["failed"].append(f"reading the unpushed commits: {type(e).__name__}: {e}")
        return report
    if closing is None:
        report["failed"].append("couldn't read the unpushed commits; nothing sent back to triage")
        return report
    for n, ref in left.items():
        if n in closing:
            continue
        text = (
            f"{ref} no longer records this issue; it is open for triage again."
            if ENTRY_ID_RE.match(ref)
            else closes_texts(ref)["withdrawn"]
        )
        err = found.unmark(n, text, f"<!-- sdlc:withdrawn:{ref} -->")
        (report["failed"] if err else report["done"]).append(err or f"#{n}: back to triage")
    return report


def withdraw_issues(home: Path, found, name: str, closes: set[int]) -> dict:
    """Send back to triage, through the tracker's `unmark()`, each open issue change `name` marked
    (its `<!-- sdlc:intake:<name> -->` comment) that is still marked triaged, isn't on its
    `closes:` line now, and that no record the repo holds names (`recorded_issues()`): an issue a
    person labelled, or one another record took over, is never touched. A drop reaches `unmark()`
    through `archive()` instead. Needs `open_marks()` to see the comments; never raises."""
    report: dict = {"done": [], "failed": []}
    if not (hasattr(found, "unmark") and hasattr(found, "open_marks")):
        return report
    marker = f"<!-- sdlc:intake:{name} -->"
    try:
        marks = found.open_marks()
    except Exception as e:  # a tracker that fails here still lets sync report
        report["failed"].append(f"listing open issues: {type(e).__name__}: {e}")
        return report
    if marks is None:
        report["failed"].append("couldn't list the open issues")
        return report
    left = [
        n
        for n, seen in sorted(marks.items())
        if n not in closes and seen["triaged"] and any(marker in b for b in seen["comments"])
    ]
    if not left:
        return report
    recorded = recorded_issues(home)
    text = closes_texts(name)["withdrawn"]
    for n in left:
        if n in recorded:
            continue
        err = found.unmark(n, text, f"<!-- sdlc:withdrawn:{name} -->")
        (report["failed"] if err else report["done"]).append(err or f"#{n}: back to triage")
    return report


def cmd_mark_triaged(root: Path) -> int:
    """Label, comment on and relate each open issue the repo records, from the main checkout on
    the base branch, as /sdlc:triage's last write: after the register's commit, so a record that
    isn't committed is never marked, and a rerun finishes what a failed one left. JSON; exit 1
    when one failed."""
    home = main_root(root)
    cfg = load_config(home)[0]
    report: dict = {"done": [], "failed": [], "refusals": []}
    if root.resolve() != home.resolve():
        report["refusals"].append(f"run it from the main checkout ({home}), not a worktree")
    trunk = cfg["git"]["base"]
    if why := trunk_refusal(home, trunk, cfg["git"]["base_source"]):
        report["refusals"].append(why)
    elif _git(home, "branch", "--show-current") != trunk:
        report["refusals"].append(f"the main checkout ({home}) isn't on {trunk}")
    found, why = _intake_tracker(home, cfg)
    if found is None:
        report["refusals"].append(why)
    if report["refusals"]:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 1
    report.update(mark_issues(home, found))
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 1 if report["failed"] else 0


@command("mark-triaged", "label, comment on and relate each open issue the repo records, from main")
def cli_mark_triaged(root: Path, home: Path, args) -> int:
    return cmd_mark_triaged(root)


NEEDS_INFO_LEAD = "Needs more detail before this can be triaged:"


def cmd_needs_info(root: Path, number: int, questions_file: str) -> int:
    """Ask issue `number`'s author for what triage needs: the approved questions under a fixed
    lead line, and the `needs-info` label, so `intake` leaves it out until they reply. JSON."""
    home = main_root(root)
    cfg = load_config(home)[0]
    report: dict = {"issue": number, "done": [], "refusals": []}
    try:
        questions = Path(questions_file).read_text(encoding="utf-8").strip()
    except (OSError, UnicodeDecodeError) as e:
        questions = ""
        report["refusals"].append(f"{questions_file} can't be read: {e}")
    if not questions and not report["refusals"]:
        report["refusals"].append(f"{questions_file} holds no questions")
    found, why = _intake_tracker(home, cfg)
    if found is None:
        report["refusals"].append(why)
    if report["refusals"]:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 1
    err = found.needs_info(number, f"{NEEDS_INFO_LEAD}\n\n{questions}")
    if err:
        report["refusals"].append(err)
    else:
        report["done"].append(f"#{number}: asked")
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 1 if err else 0


@command(
    "needs-info",
    "ask an issue's author for more detail",
    arg("number", type=int),
    arg("--questions-file", required=True, help="the approved questions"),
)
def cli_needs_info(root: Path, home: Path, args) -> int:
    return cmd_needs_info(root, args.number, args.questions_file)


# ---------------------------------------------------------------- readiness
#
# What /sdlc:setup works from: each thing a repo can set up for this plugin, whether it has, and
# the commands its own task files suggest for the gate, the slow gate and the scans. Reads
# only; the skill drafts, the human approves, the skill writes.

# A task name that sounds like one of the commands setup asks about, and the key it suggests. A
# host's own `doctor` or `health` task is a scan of its own, not the plugin's `readiness`.
CANDIDATE_KEYS = {
    "check": ("check", "ci", "verify", "test", "tests", "pytest", "lint", "gate"),
    "build": ("build", "integration", "e2e", "smoke", "slow"),
    "scan": ("scan", "audit", "doctor", "health"),
    "worktree_setup": ("setup", "bootstrap", "install", "init"),
    "cases": ("eval", "evals"),
}


def _task_names(root: Path) -> list[tuple[str, str]]:
    """(command, source) for every task the repo's own task files define, each file read under
    the name the folder holds it by, since a case-insensitive disk opens a `Makefile` as
    `makefile` too."""
    found: list[tuple[str, str]] = []
    held = {p.name for p in root.iterdir() if p.is_file()} if root.is_dir() else set()
    for name in ("Makefile", "makefile", "GNUmakefile"):
        if name in held:
            text = (root / name).read_text(encoding="utf-8", errors="replace")
            for m in re.finditer(r"^([A-Za-z0-9][\w.-]*)\s*:(?!=)", text, re.M):
                if not m.group(1).startswith("."):
                    found.append((f"make {m.group(1)}", name))
    if (root / "package.json").is_file():
        try:
            scripts = json.loads((root / "package.json").read_text(encoding="utf-8"))["scripts"]
        except (ValueError, KeyError, TypeError):
            scripts = {}
        runner = next(
            (r for lock, r in (("pnpm-lock.yaml", "pnpm"), ("yarn.lock", "yarn"),
                               ("bun.lockb", "bun run")) if (root / lock).is_file()),
            "npm run",
        )  # fmt: skip
        found += [(f"{runner} {s}", "package.json") for s in scripts]
    for name in ("justfile", "Justfile", ".justfile"):
        if name in held:
            text = (root / name).read_text(encoding="utf-8", errors="replace")
            # A recipe's parameters may carry defaults (`scan target='x':`); `x := 1` is a variable.
            for m in re.finditer(r"^([A-Za-z0-9_-]+)(?:\s[^:\n]*)?:(?!=)", text, re.M):
                found.append((f"just {m.group(1)}", name))
    for name in ("mise.toml", ".mise.toml"):
        if (root / name).is_file():
            try:
                tasks = tomllib.loads((root / name).read_text(encoding="utf-8")).get("tasks", {})
            except tomllib.TOMLDecodeError:
                tasks = {}
            found += [(f"mise run {t}", name) for t in tasks]
    if (root / "pyproject.toml").is_file():
        try:
            tools = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError:
            tools = {}
        run = "uv run " if (root / "uv.lock").is_file() else ""
        for tool, command in (("pytest", "pytest"), ("ruff", "ruff check .")):
            if tool in tools.get("tool", {}):
                found.append((f"{run}{command}", "pyproject.toml"))
    for folder in (root, root / "scripts", root / "bin"):
        if folder.is_dir():
            for p in sorted(folder.glob("*.sh")):
                rel = p.relative_to(root).as_posix()
                found.append((f"./{rel}", rel))
    return found


# The script's subcommands that only read, which setup proposes allowing without a prompt. The `*`
# before the path stands in for wherever the plugin is installed, which differs per machine and
# changes when it updates; a plugin can't ship permission rules of its own. Nothing that writes
# is here: new, ship and close keep asking, and so does accept, which runs a change's own checks.
# A state cache in the git common dir, in no checkout, is not a write here: `status` and
# `preflight` keep the base's CI reading in `CI_CACHE`, and `status` each proposed change's in
# `pr_reading.PR_CACHE`. One host command runs under them:
# `preflight` runs a host's `[cases] scope` (313), offline and free by the host's contract, with no
# prompt, from a fresh checkout of the base branch's tip (`_base_tree()`, 325), the change's
# checkout passed as `{checkout}`, so the code it runs is the base branch's, never the change's;
# its paid `run` runs only in `run-cases`, which keeps asking.
READ_ONLY = (
    "status", "vet", "config", "next", "undone", "checks", "context", "readiness", "unreleased",
    "drift", "next-entry", "bugs", "intake", "closes", "preflight", "nits", "findings", "groups",
    "tune", "groom",
)  # fmt: skip
ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]
# The one Claude Code `ask` rule setup offers (428): `new` opens a change, and a public issue with
# it on a tracker, so a host that says yes is asked before each, even inside `/sdlc:intent`, whose
# grant an `ask` rule outlasts. Only on the host's yes, into `permissions.ask`; never an allow rule.
ASK_RULES = ["Bash(uv run --quiet --script */scripts/sdlc.py new *)"]
SETTINGS = ".claude/settings.json"  # as git prints it, on every platform
# Each person's own settings, which override the shared ones: read, never written.
LOCAL_SETTINGS = ".claude/settings.local.json"
# What `git.attribution = false` has setup write into the shared settings: the object form, an
# empty string hiding each line. Never `"attribution": false`, which Claude Code before v2.1.281
# rejects, skipping the whole file, allow rules and all.
ATTRIBUTION_OFF = {"commit": "", "pr": "", "sessionUrl": False}


def _allowed(root: Path, key: str = "allow") -> list[str]:
    """The rules the shared settings' `permissions.<key>` holds: `allow`, or `ask`."""
    try:
        allow = json.loads((root / SETTINGS).read_text(encoding="utf-8"))["permissions"][key]
        return [a for a in allow if isinstance(a, str)]
    except (OSError, ValueError, KeyError, TypeError):
        return []


def _settings_attribution(root: Path, rel: str) -> object | None:
    """The `attribution` a settings file holds, or None when it holds none or can't be read."""
    try:
        data = json.loads((root / rel).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return data.get("attribution") if isinstance(data, dict) else None


def attribution_status(root: Path, cfg: dict) -> tuple[str, str, str, dict | None]:
    """(name, status, detail, merge) for the host's answer on attribution against its settings:
    `merge` is the object setup writes into the shared settings, or None when there's nothing to
    write. Unset is a question setup still has to ask, never a default."""
    value = cfg["git"]["attribution"]
    if value is None:
        detail = "not chosen: setup asks whether commits and pull requests name the agent"
        return "attribution", "missing", detail, None
    if value:
        return "attribution", "ok", "on: the harness's own", None
    local = _settings_attribution(root, LOCAL_SETTINGS)
    if local is not None and local != ATTRIBUTION_OFF:
        detail = f"off, but {LOCAL_SETTINGS} sets its own attribution, which wins over {SETTINGS}"
        return "attribution", "warn", detail, None
    if _settings_attribution(root, SETTINGS) == ATTRIBUTION_OFF:
        return "attribution", "ok", f"off: {SETTINGS} hides the agent's lines", None
    detail = f"off, but {SETTINGS} doesn't hide the agent's lines yet"
    return "attribution", "missing", detail, dict(ATTRIBUTION_OFF)


def land_unchosen(root: Path) -> bool:
    """Whether setup still has the landing question to ask here (603): the checkout's own config
    parses, tracks on GitHub and holds no `land` under `[git]`. The file is read, never
    `load_config()`, where an unset `land` already reads as `"local"`. One file read, no git and no
    network, so the session-start hook can afford it: `readiness`'s `land` item and
    `setup_nudge()` both read it."""
    data, _ = _config_data(root)
    archive = (data or {}).get("archive")
    git = (data or {}).get("git")
    target = archive.get("target") if isinstance(archive, dict) else None
    return target == "github" and not (isinstance(git, dict) and "land" in git)


def direct_unchosen(root: Path) -> bool:
    """Whether setup still has the pull request defaults to offer here (782 R2): the checkout's own
    config parses, tracks on GitHub, writes `land = "pr"` under `[git]` and names no `direct`
    there. Read as `land_unchosen()` reads, the file alone, so the hook can afford it:
    `readiness`'s `direct` item and `setup_nudge()` both read it."""
    data, _ = _config_data(root)
    archive = (data or {}).get("archive")
    git = (data or {}).get("git")
    target = archive.get("target") if isinstance(archive, dict) else None
    git = git if isinstance(git, dict) else {}
    return target == "github" and git.get("land") == "pr" and "direct" not in git


# What setup offers a repo's guide file (795): the passage that says changes go through sdlc,
# `{process}` the process doc the config names.
GUIDE_PASSAGE = """## Changes go through sdlc

A change to this repo's code, config or tooling starts with `/sdlc:intent`, which sizes it and
opens it as a change. Only a Tier 0 change (a typo, a comment, formatting) goes without, and
`{process}` has the tiers. Asked for work with no word about the process, offer `/sdlc:intent`
first, and go without it only when told to.
"""
GUIDE_FILES = ("CLAUDE.md", ".claude/CLAUDE.md", "AGENTS.md")
PASSAGE_RE = re.compile(r"/sdlc:intent(?![\w-])")
IMPORT_RE = re.compile(r"@(\S+)")


def _guide_imports(root: Path, rel: str) -> list[str] | None:
    """The repo paths `rel` imports when its non-blank lines are all `@path` imports, else None
    (a file that is missing, or holds more). An import is read from `rel`'s folder and dropped
    when it is absolute, starts with `~` or leaves the repo."""
    try:
        lines = [ln.strip() for ln in (root / rel).read_text(encoding="utf-8").splitlines()]
    except (OSError, ValueError):
        return None
    lines = [ln for ln in lines if ln]
    if not all(IMPORT_RE.fullmatch(ln) for ln in lines):
        return None
    top, found = root.resolve(), []
    for line in lines:
        name = line[1:]
        if name.startswith("~") or PurePosixPath(name).is_absolute() or Path(name).is_absolute():
            continue
        try:
            found.append((root / rel).parent.joinpath(name).resolve().relative_to(top).as_posix())
        except ValueError:
            continue
    return found


def guide_passage(root: Path) -> dict:
    """Whether a guide file here says changes go through sdlc (795): `present`, the first guide
    file with a line naming `/sdlc:intent`, else None; `target`, the one file setup proposes the
    passage in; `declined`, the host's `docs.guide_passage = false`; `text`, `GUIDE_PASSAGE` for
    this repo's process doc. The guide files are the policy doc and `GUIDE_FILES`, each that only
    imports read as the files it imports, one level deep. Read as `land_unchosen()` reads, the
    files alone, so the hook can afford it: `readiness`'s `passage` item, `setup_nudge()`,
    `setup_writable()` and uninstall read it."""
    cfg = {section: dict(keys) for section, keys in CONFIG_KEYS.items()}
    data, _ = _config_data(root)
    _apply_config(cfg, data or {})
    named = (data or {}).get("docs")
    docs = cfg["docs"]
    policy = _policy_doc(root, docs["policy"], isinstance(named, dict) and "policy" in named)
    guides = list(dict.fromkeys(p for p in (policy, *GUIDE_FILES) if p))
    imports = {rel: _guide_imports(root, rel) for rel in guides if (root / rel).is_file()}
    read = [rel for g in guides for rel in (imports.get(g) or [g])]
    present = None
    for rel in dict.fromkeys(read):
        try:
            text = (root / rel).read_text(encoding="utf-8")
        except (OSError, ValueError):
            continue
        if any(PASSAGE_RE.search(line) for line in text.splitlines()):
            present = Path(rel).as_posix()
            break
    # R3: the policy doc a session loads, else the first guide holding more than imports, else
    # the first file an import-only guide names, else the AGENTS.md setup creates.
    holds = {rel for rel, got in imports.items() if got is None}
    loaded = {*GUIDE_FILES, *(p for g in GUIDE_FILES for p in imports.get(g) or [])}
    order = [policy] if policy in loaded else []
    order += ["AGENTS.md", "CLAUDE.md", ".claude/CLAUDE.md"]
    target = next((g for g in order if g in holds), None)
    target = target or next((p for g in guides for p in imports.get(g) or []), "AGENTS.md")
    process = docs["process"] or CONFIG_KEYS["docs"]["process"]
    return {
        "present": present,
        "target": Path(target).as_posix(),
        "declined": docs["guide_passage"] is False,
        "text": GUIDE_PASSAGE.replace("{process}", process),
    }


def passage_unasked(root: Path) -> bool:
    """Whether setup still has the passage to offer here (795): no guide file has it and the host
    hasn't declined it. Read as `guide_passage()` reads, the files alone, so the hook can afford it:
    `readiness`'s `passage` item and `setup_nudge()` both read it."""
    found = guide_passage(root)
    return found["present"] is None and not found["declined"]


def permissions_status(root: Path) -> tuple[str, str, str]:
    """(name, status, detail) for the read-only allowlist in the shared settings."""
    try:
        data = json.loads((root / SETTINGS).read_text(encoding="utf-8"))
        allow = data.get("permissions", {}).get("allow", [])
    except FileNotFoundError:
        allow = []
    except (ValueError, AttributeError):
        return "permissions", "warn", f"{SETTINGS} won't parse"
    missing = [r for r in ALLOW_RULES if r not in allow]
    if not missing:
        return "permissions", "ok", f"{SETTINGS} allows the read-only commands"
    return "permissions", "missing", f"{len(missing)} read-only rule(s) not in {SETTINGS}"


def detect_candidates(root: Path) -> dict[str, list[dict]]:
    """For each command key setup asks about, and `cases`, which it only points to, the repo's
    tasks whose names suggest it."""
    out: dict[str, list[dict]] = {key: [] for key in CANDIDATE_KEYS}
    for command, source in _task_names(root):
        words = set(re.split(r"[^a-z0-9]+", command.lower().rsplit("/", 1)[-1]))
        for key, hints in CANDIDATE_KEYS.items():
            if words & set(hints):
                out[key].append({"command": command, "source": source})
    return out


def setup_owned(root: Path) -> set[str]:
    """The paths setup owns in `root`, as git prints them: the config, its record, the shared
    settings, `.gitignore`, each doc the record names and each file it created."""
    manifest = read_manifest(root)[0] or {}
    docs = manifest.get("docs") if isinstance(manifest.get("docs"), dict) else {}
    created = manifest.get("created") if isinstance(manifest.get("created"), list) else []
    owned = {f"{HOST_DIR}/config.toml", MANIFEST, SETTINGS, ".gitignore", *created}
    owned |= {d["path"] for d in docs.values() if isinstance(d, dict) and d.get("path")}
    return {Path(p).as_posix() for p in owned if isinstance(p, str)}


def setup_uncommitted(root: Path) -> list[str]:
    """The paths setup owns (`setup_owned()`) that `git status` lists in `root`. Never read into
    `complete`: a refresh left uncommitted is set up, and only its commit is still to make."""
    owned = setup_owned(root)
    dirty = set(_dirty_paths(root))
    rel = FACTORY_CONFIG.as_posix()
    if rel in dirty:
        committed, working = _factory_state(root, load_config(root)[0]["git"]["base"])
        if committed is not None and working is not None and _factory_removed(committed, working):
            owned.add(rel)
    return sorted(owned & dirty)


# The commands a repo may leave unset by choice: `missing` all the same, but never a gap that keeps
# setup from being complete.
UNSET_IS_A_CHOICE = ("commands.build", "commands.scan")


def cmd_readiness(root: Path) -> int:
    """Whether this repo is set up for the plugin, item by item, as JSON. Writes nothing.

    `required` items stop a skill until fixed; the rest the plugin works without, less well. A
    re-run on a repo that is set up is how setup says so: `complete` is true when every item is
    answered (but the `UNSET_IS_A_CHOICE` ones, listed in `unset`, and an `archive.target` of
    `none`) and `drift` has nothing in `breaking`, `refresh` or `report` (`drift_pending()`), and
    setup then stops before its drafts, having read its `SKILL.md` alone. On the GitHub tracker a
    `land` item asks whether changes land through pull requests until the file answers
    (`land_unchosen()`), and, landing through them, a `direct` item asks for the pull request
    defaults until the file names a `direct` (`direct_unchosen()`, 782); a `passage` item asks
    until a guide file says changes start with `/sdlc:intent` or the host declines it
    (`passage_unasked()`, 795); `setup_nudge()` shares every rule."""
    home = main_root(root)
    cfg, warnings, parsed = load_config(root)
    items: list[dict] = []

    def item(name: str, status: str, detail: str, required: bool = False) -> None:
        items.append({"name": name, "status": status, "detail": detail, "required": required})

    ignored, hits = ignore_reading(home)
    if ignored is None:
        item("work", "n/a", "not a git repo")
    elif ignored:
        item("work", "missing", ignored_message(home), required=True)
    elif hits:
        item("work", "missing", ignores_message(hits), required=True)
    else:
        item("work", "ok", f"{work_rel(home)}/ is committed", required=True)
    cfg_file = root / HOST_DIR / "config.toml"
    if not cfg_file.is_file():
        item("config", "missing", f"no {HOST_DIR}/config.toml: every setting is its default")
    else:
        item(
            "config",
            "ok" if parsed and not warnings else "warn",
            "; ".join(warnings) or f"{HOST_DIR}/config.toml parses",
            required=not parsed,
        )
    # The base branch setup asks for when there is none to use (621): refused, or none found. A
    # base set to a branch this clone lacks is no question setup asks, so it says so and stops
    # nothing.
    base, source = cfg["git"]["base"], cfg["git"]["base_source"]
    if ignored is None:
        item("git.base", "n/a", "not a git repo")
    elif not base:
        item("git.base", "missing", trunk_refusal(home, base, source), required=True)
    else:
        item("git.base", "ok", trunk_refusal(home, base, source) or f"{base} ({source})")
    for key in ("process", "review", "policy"):
        rel = cfg["docs"][key]
        found = doc_path(root, key, rel) if rel else None
        if not found or not found["exists"]:
            item(f"docs.{key}", "missing", f"{rel} doesn't exist")
        elif found["source"] == "plugin":
            item(f"docs.{key}", "missing", f"{rel} doesn't exist; the plugin's guide stands in")
        elif is_unfilled(Path(found["path"]) if Path(found["path"]).is_absolute() else root / rel):
            item(f"docs.{key}", "warn", f"{rel} is still the template: fill in its `<` prompts")
        else:
            item(f"docs.{key}", "ok", rel)
    fields, problems = project_doc(root, cfg)
    rel = cfg["docs"]["project"]
    if problems:
        item("docs.project", "warn", "; ".join(problems))
    elif not rel or not (root / rel).is_file():
        item("docs.project", "ok", f"off: no {rel or 'project doc'}, so issues get labels only")
    else:
        item("docs.project", "ok", f"{rel}: " + (", ".join(fields) or "no field on"))
    product = product_doc(root, cfg)
    rel = cfg["docs"]["product"]
    evidence = cfg["retro"]["evidence"]
    if product is None:
        item("docs.product", "ok", f"off: no {rel or 'product doc'}, so no outcomes to serve")
        item(
            "retro.evidence",
            "warn" if evidence else "n/a",
            "set, but it runs only with a product doc" if evidence else "no product doc",
        )
    else:
        live = [i["id"] for i in product["items"] if i["status"] == "open"]
        item(
            "docs.product",
            "warn" if product["problems"] else "ok",
            "; ".join(product["problems"])
            or f"{rel}: {len(live)} open outcome(s)" + (f" ({', '.join(live)})" if live else ""),
        )
        item(
            "retro.evidence",
            "ok",
            f"{len(evidence)} command(s)" if evidence else "none: the product pass has no evidence",
        )
    context = [rel for rel in cfg["docs"]["context"] if (root / rel).is_file()]
    item(
        "context",
        "ok" if context else "missing",
        ", ".join(context)
        if context
        else "no CLAUDE.md or AGENTS.md: sessions start with no context here",
    )
    passage = guide_passage(root)
    if passage_unasked(root):
        item(
            "passage",
            "missing",
            f"no guide file says changes start with /sdlc:intent: setup offers the passage for "
            f"{passage['target']}",
        )
    elif passage["present"]:
        item("passage", "ok", passage["present"])
    else:
        item("passage", "ok", "left out: `docs.guide_passage = false`")
    for key in ("check", "build", "scan"):
        value = cfg["commands"][key]
        item(f"commands.{key}", "ok" if value else "missing", value or "unset")
    # What the scan's findings mean. Off with no scan to explain; with one, worth drafting.
    rel = cfg["docs"]["health"]
    if not cfg["commands"]["scan"]:
        item("docs.health", "n/a", "no commands.scan, so no findings to route")
    elif not rel or not (root / rel).is_file():
        item(
            "docs.health",
            "missing",
            f"{rel or 'no health doc'}: findings route by the health check's defaults alone",
        )
    elif is_unfilled(root / rel):
        item("docs.health", "warn", f"{rel} is still the template: fill in its `<` prompts")
    else:
        item("docs.health", "ok", rel)
    unavailable = archive_unavailable(home, cfg)
    item(
        "archive",
        "ok" if not unavailable else "warn",
        f"{cfg['archive']['target']}" + (f": {unavailable}" if unavailable else ""),
    )
    if not unavailable:
        for name, status, detail in tracker(home, cfg).readiness():
            item(name, status, detail)
    item(*permissions_status(root))
    # An offer, never a gap: a host that said no is as set up as one that said yes.
    asked = all(r in _allowed(root, "ask") for r in ASK_RULES)
    item("ask", "ok", f"{SETTINGS} asks before `sdlc.py new`" if asked else "not asked: offered")
    name, status, detail, merge = attribution_status(root, cfg)
    item(name, status, detail)
    if cfg["archive"]["target"] == "github":
        if land_unchosen(root):
            item(
                "land",
                "missing",
                "not chosen: setup asks whether changes land through pull requests",
            )
        else:
            land = cfg["git"]["land"]
            how = "through pull requests on GitHub" if land == "pr" else "on the base branch here"
            item("land", "ok", f"{land}: changes land {how}")
        if direct_unchosen(root):
            item(
                "direct",
                "missing",
                "not chosen: setup offers admins a direct landing and turns on auto-merge",
            )
        elif cfg["git"]["land"] == "pr":
            floor = cfg["git"]["direct"]
            if floor in DIRECT_FLOORS:
                item("direct", "ok", f"{floor}: an account of {floor} or above may land directly")
            else:
                item("direct", "ok", f"{DIRECT_NOBODY}: nobody lands directly")
    found = drift(root) if cfg_file.is_file() else None
    if found is None:
        item("drift", "n/a", "not set up yet")
    else:
        changed = len(found["breaking"]) + len(found["refresh"])
        item(
            "drift",
            "warn" if changed else "ok",
            f"{len(found['breaking'])} breaking, {len(found['refresh'])} doc(s) to refresh, "
            f"{len(found['report'])} to look at"
            if changed
            else "setup matches this plugin's defaults",
        )

    unset = [i["name"] for i in items if i["name"] in UNSET_IS_A_CHOICE and i["status"] != "ok"]
    # A repo tracked locally archives nowhere by its own answer: a warning, never a gap.
    chosen = {*unset, *(["archive"] if cfg["archive"]["target"] == "none" else [])}
    out = {
        "ready": all(i["status"] in ("ok", "n/a") for i in items if i["required"]),
        # Nothing for setup to draft: every item answered, and nothing the plugin changed under it.
        "complete": found is not None
        and all(i["status"] in ("ok", "n/a") or i["name"] in chosen for i in items)
        and not drift_pending(found),
        # The commands a repo usually sets, left unset, which a complete run lists.
        "unset": unset,
        # The refresh waiting on its pull request (554), which setup goes on with before anything.
        "proposal": _setup_proposed(root),
        # The paths setup owns with uncommitted changes, which its report names the commit for.
        "uncommitted": setup_uncommitted(root),
        "items": items,
        "candidates": detect_candidates(root),
        "permissions": {
            "file": SETTINGS,
            "rules": ALLOW_RULES,
            "missing": [r for r in ALLOW_RULES if r not in _allowed(root)],
        },
        # The `ask` rule setup offers as its own question, default no (428), and whether it's there.
        "ask": {"file": SETTINGS, "rules": ASK_RULES, "present": asked},
        # The host's answer, and the object setup merges into the shared settings for it.
        "attribution": {"value": cfg["git"]["attribution"], "merge": merge},
        # Whether a guide file says changes go through sdlc, and the passage setup offers (795).
        "passage": passage,
        # What setup copies from, when the repo has none of its own.
        "defaults": {key: str(DEFAULTS_DIR / name) for key, name in HOST_DOCS.items()},
        # The issue forms setup offers a repo tracked on GitHub, where each goes, and whether it is
        # there already: one that is, is the host's, never written over.
        "issue_forms": {
            rel: {"from": str(DEFAULTS_DIR / name), "present": (home / rel).is_file()}
            for rel, name in ISSUE_FORMS.items()
        }
        if cfg["archive"]["target"] == "github"
        else {},
    }
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


@command("readiness", "whether this repo is set up for the plugin, as JSON; writes nothing")
def cli_readiness(root: Path, home: Path, args) -> int:
    return cmd_readiness(root)


# Setup's life after the first run. A host owns the docs setup copied from `defaults/`, so a newer
# plugin can't just overwrite them; `record` keeps a hash of each block of each default as it was
# copied, and `drift` compares three ways (the default now, that hash, the host's text) to tell
# what the plugin changed from what the host did. Neither writes a host doc: setup drafts the
# refresh, behind its one WAIT.
MANIFEST = f"{HOST_DIR}/setup.json"
# Each [docs] key setup fills from a default, and the default it copies.
HOST_DOCS = {
    "process": "SDLC.md",
    "review": "REVIEW.md",
    "project": "PROJECT.md",
    "product": "PRODUCT.md",
    "health": "HEALTH.md",
}
# The issue forms setup offers a repo tracked on GitHub, by where each goes, from `defaults/`, so
# a person filing a bug gives what a `[bug]` entry needs. The host's once written: never drifted,
# never removed by uninstall.
ISSUE_FORMS = {
    ".github/ISSUE_TEMPLATE/sdlc-bug.yml": "issue-forms/sdlc-bug.yml",
    ".github/ISSUE_TEMPLATE/sdlc-request.yml": "issue-forms/sdlc-request.yml",
}
# A config key a release renamed or removed: `section.old` → {"now": the key that replaced it, or
# None, "since": the version, "do": what a host does about it}. A host still setting one has a
# setting the plugin no longer reads, which is breaking. Each entry is a shim, registered in
# `.sdlc/deprecations.toml` and removed in the release its entry names; after that, drift reports
# the key as one it doesn't read.
RETIRED_KEYS: dict[str, dict[str, str | None]] = {}
# A top-level key of the base branch's `.sdlc/factory.toml` the factory is dropping or has dropped
# (357): what replaces it, the release that stops reading it, and the value that makes its line a
# no-op. One entry per key the factory is dropping (a deprecation table of its own while it still
# reads the key) or has dropped (its `REMOVED_KEYS`), which it may outlive: an entry stays here past
# its `until`, so drift reports the key as `breaking` once the factory no longer reads it
# (`_factory_drift()`), and is dropped by hand in a later release. Pinned by
# `tests/test_machine.py`.
FACTORY_KEYS: dict[str, dict] = {
    "gate_jobs": {"now": "[machine] slots", "until": "1.16.0", "default": 1},
}
# What the script reads from each template, so a host's override that lacks one would be misread.
# Frontmatter keys, `## ` headings and literal placeholders; a template with nothing read has no
# entry.
TEMPLATE_READS: dict[str, dict[str, tuple[str, ...]]] = {
    "intent.md": {
        "keys": (
            "id",
            "slug",
            "tier",
            "impact",
            "stage",
            "created",
            "updated",
            "idea",
            "depends_on",
        ),
        "headings": ("Problem", "Outcome", "Open questions"),
    },
    "issue.md": {"placeholders": ("{{artifacts}}",)},
    # `{{date}}` is left out: a host's changelog may not date its releases.
    "changelog.md": {"placeholders": ("{{version}}", "{{notes}}")},
    # `release --check` shows this section beside the version it proposes.
    "direction.md": {"headings": ("Next major release",)},
    # The board's plan hint counts the paths this section names.
    "plan.md": {"headings": ("Files to change",)},
    # The report's scorecard, spend and indicators views (`retro.render_report()`); the next
    # retrospective reads the last one's scorecard and indicator tables back. The pillar sections
    # are optional: an override without one just doesn't show it.
    "retro.md": {
        "headings": ("Scorecard", "Spend", "Indicators"),
        "placeholders": ("{{scorecard}}", "{{spend}}", "{{indicators}}"),
    },
}
# Classes a refresh proposes text for; the rest are reported or left alone.
PROPOSED = ("added", "refreshed", "removed")
WORKTREES_LINE = ".claude/worktrees/"
# A line in a context doc that names the plugin, which uninstall lists rather than edits.
MENTIONS_RE = re.compile(r"/sdlc:|\.sdlc/|(?<![\w.])work/")
PLUGIN_RULE_RE = re.compile(r"^Bash\(uv run --quiet --script \*/scripts/sdlc\.py [a-z-]+ \*\)$")


def plugin_version() -> str | None:
    """The version in this copy of the plugin's manifest."""
    try:
        path = PLUGIN_DIR / ".claude-plugin" / "plugin.json"
        return json.loads(path.read_text(encoding="utf-8"))["version"]
    except (OSError, ValueError, KeyError, TypeError):
        return None


def _older(a: str | None, b: str | None) -> bool:
    """Whether version `a` comes before `b`; False when either isn't X.Y.Z."""
    try:
        return _semver(a or "") < _semver(b or "")
    except ValueError:
        return False


def read_manifest(root: Path) -> tuple[dict | None, str | None]:
    """(the manifest, why it couldn't be read). Neither when there is none: a repo set up before
    the manifest existed, which drift compares two ways."""
    path = root / MANIFEST
    if not path.is_file():
        return None, None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as e:
        return None, f"{MANIFEST} won't parse: {e}"
    if not isinstance(data, dict) or not isinstance(data.get("docs", {}), dict):
        return None, f"{MANIFEST} isn't a manifest"
    return data, None


def _copy_source(key: str) -> tuple[Path, str]:
    """The plugin text a host doc tracks, and its name: the guide for the process and review docs
    (which hold the host's answers to it), else the default setup copied."""
    if key in GUIDES:
        return GUIDE_DIR / GUIDES[key], GUIDES[key]
    return DEFAULTS_DIR / HOST_DOCS[key], HOST_DOCS[key]


def cmd_record(root: Path, created: list[str], gitignore_line: bool) -> int:
    """Write `.sdlc/setup.json`: this plugin's version, its config keys, and a hash of each block
    of each default behind a host doc, as of now. Writes nothing else. Setup runs it after every
    write, so the next drift compares against what the host was last offered.

    The process and review docs hold only the host's answers to the guide: each gets
    `layout: answers` and a hash of the whole guide, so drift can say when the guide changed,
    and no block hashes, since nothing of the guide's is in it."""
    if not (root / HOST_DIR / "config.toml").is_file():
        print(f"⚠  no {HOST_DIR}/config.toml: run /sdlc:setup first", file=sys.stderr)
        return 1
    bad = [p for p in created if Path(p).is_absolute() or ".." in Path(p).parts]
    if bad:
        print(f"⚠  --created takes paths inside the repo: {', '.join(bad)}", file=sys.stderr)
        return 1
    cfg = load_config(root)[0]
    before = read_manifest(root)[0] or {}
    docs = {}
    for key in HOST_DOCS:
        rel = cfg["docs"][key]
        if not rel or not (root / rel).is_file():
            continue
        source, name = _copy_source(key)
        text = source.read_text(encoding="utf-8")
        if key in GUIDES:
            docs[key] = {"path": rel, "layout": "answers", "guide": unit_hash(text)}
        else:
            units = {k: unit_hash(v) for k, v in doc_units(text)}
            docs[key] = {"path": rel, "default": name, "units": units}
    manifest = {
        "version": plugin_version(),
        "config_keys": sorted(f"{s}.{k}" for s, keys in CONFIG_KEYS.items() for k in keys),
        "docs": docs,
        "templates": {
            p.name: unit_hash(p.read_text(encoding="utf-8"))
            for p in sorted(TEMPLATE_DIR.glob("*.md"))
        },
        "created": sorted({*before.get("created", []), *(Path(p).as_posix() for p in created)}),
        "gitignore_line": bool(before.get("gitignore_line")) or gitignore_line,
        # Setup's: the host answered off, and the shared settings hide the agent's lines.
        "attribution": cfg["git"]["attribution"] is False
        and _settings_attribution(root, SETTINGS) == ATTRIBUTION_OFF,
    }
    (root / MANIFEST).write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    print(f"  wrote  {MANIFEST}  (plugin {manifest['version']}, {len(docs)} doc(s))")
    return 0


@command(
    "record",
    "write .sdlc/setup.json: the defaults setup offered, for the next drift",
    arg("--created", nargs="*", default=[], help="the paths setup created"),
    arg(
        "--gitignore-line", action="store_true", help=f"setup added {WORKTREES_LINE} to .gitignore"
    ),
)
def cli_record(root: Path, home: Path, args) -> int:
    return cmd_record(root, args.created, args.gitignore_line)


def setup_writable(home: Path, cfg: dict) -> set[str]:
    """Every path setup may commit (436): what it owns (`setup_owned()`), each doc of
    `HOST_DOCS` the config names (which `record` names once it exists: `--check` runs before
    it), `.sdlc/factory.toml`, the context docs it proposes edits to, the guide file it proposes
    the passage in (`guide_passage()`'s `target`), the issue forms it offers, and a template
    override `reset` deletes. Never anything under `work_rel()`: the register and
    the change folders are `inbox-commit`'s and close's."""
    docs = cfg["docs"]
    found = setup_owned(home) | {FACTORY_CONFIG.as_posix(), *ISSUE_FORMS}
    named = [docs.get("policy"), *(docs.get("context") or []), *(docs.get(k) for k in HOST_DOCS)]
    named.append(guide_passage(home)["target"])
    found |= {Path(p).as_posix() for p in named if isinstance(p, str) and p}
    work = work_rel(home)
    return {p for p in found if p != work and not p.startswith(f"{work}/")}


def _setup_path_refusal(given: str, writable: set[str]) -> str | None:
    """Why `given` isn't a path setup may commit, or None. A backslash reads as a slash."""
    rel = given.replace("\\", "/")
    parts = rel.split("/")
    if PureWindowsPath(given).is_absolute() or rel.startswith("/") or ".." in parts:
        return f"{given}: setup commits paths inside the repo only"
    templates = f"{HOST_DIR}/templates"
    if rel in writable or (len(parts) == 3 and "/".join(parts[:2]) == templates and parts[2]):
        return None
    return f"{given}: not a path setup writes"


def _setup_commit(home: Path, report: dict) -> int:
    """`cmd_setup_commit()`'s write, under the main lock: stage the paths, commit only them, and
    on a refused commit unstage them again. The exit code, with `report` filled in."""
    paths = report["commit"]
    steps = [["add", "-A", "--", *paths], ["commit", "-q", "-m", report["subject"], "--", *paths]]
    for args in steps:
        made = subprocess.run(
            ["git", "-C", str(home), "--literal-pathspecs", *args],
            capture_output=True, encoding="utf-8", env=git_env(),
        )  # fmt: skip
        if made.returncode != 0:
            report["refusals"].append(f"git {args[0]} failed: {made.stderr.strip()}")
            _git(home, "--literal-pathspecs", "reset", "-q", "--", *paths)
            return 1
    report["sha"] = _git(home, "rev-parse", "--short", "HEAD")
    return 0


def cmd_setup_commit(
    root: Path, paths: list[str], check_only: bool = False, approved: str | None = None
) -> int:
    """Commit what setup wrote, behind its one yes (436): one commit, on the base branch in the
    main checkout, of the named paths that changed and `.sdlc/setup.json`, its subject from
    `SETUP_SUBJECTS` (the first setup's when `HEAD` holds no config, else a refresh naming this
    plugin's version), with no body and no trailer. Every refusal is found before anything is
    staged; a commit git refuses is unstaged again, so either every path is committed or none.
    It holds `_main_lock()`, stages by literal pathspec, never the tree whole, only the paths
    `setup_writable()` allows, and never pushes the base branch.

    `--check` writes nothing and holds no lock: it gives the refusals but "nothing to commit",
    the subject, and `dirty`, each named path that already differs from `HEAD` with its diff (an
    untracked file whole), so setup's question shows every byte its yes commits; run before that
    question, it is no write before a WAIT.

    With `[git] land = "pr"` on the base branch, or a refresh already proposed, the commit goes
    through a pull request of its own instead (`land_record._record_pr()`, 554), `approved` the key
    of what its question named, and a later run with no path named takes that one on."""
    home = main_root(root)
    cfg = load_config(home)[0]
    trunk = cfg["git"]["base"]
    report: dict = {"subject": None, "commit": [], "unchanged": [], "dirty": {}, "refusals": [],
                    "sha": None}  # fmt: skip
    refusals = report["refusals"]

    def emit(code: int) -> int:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return code

    if root.resolve() != home.resolve():
        refusals.append(f"run it from the main checkout ({home}), not a change's worktree")
    if why := trunk_refusal(home, trunk, cfg["git"]["base_source"]):
        refusals.append(why)
    elif _git(home, "branch", "--show-current") != trunk:
        refusals.append(f"the main checkout ({home}) isn't on {trunk}")
    here = list(refusals)
    writable = setup_writable(home, cfg)
    named = []
    for given in paths:
        if why := _setup_path_refusal(given, writable):
            refusals.append(why)
        else:
            named.append(given.replace("\\", "/"))
    named = list(dict.fromkeys([*named, MANIFEST]))
    status = dict((p, xy) for xy, p in _status_entries(home))
    staged = [p for p in named if p in status and status[p][0] not in " ?"]
    if staged:
        refusals.append("staged changes setup didn't make: " + ", ".join(staged))
    first = _git(home, "cat-file", "-e", f"HEAD:{HOST_DIR}/config.toml") is None
    report["subject"] = SETUP_SUBJECTS[0] if first else SETUP_SUBJECTS[1] + str(plugin_version())
    report["commit"] = [p for p in named if p in status]
    report["unchanged"] = [p for p in named if p not in status]
    if check_only:
        for p in report["commit"]:
            if status[p] == "??":
                report["dirty"][p] = (home / p).read_text(encoding="utf-8", errors="replace")
            else:
                report["dirty"][p] = _git(home, "diff", "HEAD", "--", p) or ""
    elif not report["commit"]:
        refusals.append("nothing to commit: no path named differs from HEAD")
    land, in_flight = _base_land(home, cfg), "setup" in record_proposals(home)
    if not in_flight and (why := _base_land_refusal(home, cfg)):
        refusals.append(why)
    if check_only:
        report["land"] = land
    if land != LAND_MODES[0] or in_flight:
        r = land_record._RecordPr(home, cfg, "setup", land, check_only, approved, report)
        r.subject, r.paths = report["subject"], report["commit"]
        unfit = refusals[len(here) :]
        report.update(refusals=[], done=[])
        code = land_record._record_pr(r, here, unfit)
        if code is not None:
            return code
        for key in ("done", "state", "pr"):
            report.pop(key, None)
        report["land"] = land
        refusals = report["refusals"] = [*here, *unfit]
    if check_only:
        return emit(1 if refusals else 0)
    if refusals:
        return emit(1)
    with closing._main_lock(home):
        code = _setup_commit(home, report)
        if code == 0 and in_flight:
            land_record._leave_record(r, report)
        return emit(code)


@command(
    "setup-commit",
    "commit the paths setup wrote, on the base branch, behind setup's one yes",
    arg("paths", nargs="*", help="the paths this setup wrote; .sdlc/setup.json is always added"),
    arg("--check", action="store_true", help="write nothing: the refusals, subject and diffs"),
    arg("--approved", help=RECORD_KEY_HELP),
)
def cli_setup_commit(root: Path, home: Path, args) -> int:
    return cmd_setup_commit(root, args.paths, args.check, args.approved)


AUTO_MERGE_TIMEOUT = 15.0  # seconds each of `allow-auto-merge`'s calls to GitHub may take
# Where a person turns the setting on by hand, which every refusal names.
AUTO_MERGE_WHERE = (
    'turn on "Allow auto-merge" in the repo\'s settings on GitHub (Settings, General, Pull '
    "Requests)"
)


# A repo on GitHub as `allow-auto-merge --repo` takes it (794 R4): an owner, then a name that is
# neither `.` nor `..`.
GITHUB_REPO_RE = re.compile(r"[A-Za-z0-9-]+/(?!\.\.?\Z)[A-Za-z0-9._-]+")


def cmd_allow_auto_merge(root: Path, repo: str) -> int:
    """Turn on GitHub's "Allow auto-merge" in `repo`, `owner/name` (782 R8, 794 R4 to R6), the
    one setting on GitHub the plugin changes, run by setup's Step 5 alone, after a yes whose
    question named it and that repo. Refused, exit 1 with no write, off the GitHub tracker, for a
    `repo` not shaped `owner/name` (before any call), where GitHub can't be read, where the repo
    whose settings GitHub gives here isn't `repo` (case aside, before the already-on check) or
    for an account below admin, each naming where a person turns it on. Already on, exit 0,
    `changed` false. Otherwise one write, through the tracker's `allow_auto_merge()`, to `repo`
    alone, and the setting read back: `on` is what GitHub then says, and exit 1 unless it is on.
    Writes nothing here."""
    home = main_root(root)
    cfg = load_config(home)[0]

    def said(code: int, on: bool | None, why: str | None, changed: bool = False) -> int:
        print(json.dumps({"changed": changed, "on": on, "why": why}, indent=2))
        return code

    target = cfg["archive"]["target"]
    if target != "github":
        return said(1, None, f'archive.target is {target!r}, not "github": no repo on GitHub to '
                    "change")  # fmt: skip
    if not GITHUB_REPO_RE.fullmatch(repo):
        return said(1, None, f"--repo {repo!r} isn't a repo on GitHub as owner/name: nothing was "
                    "changed")  # fmt: skip
    found = tracker(home, cfg)
    allows = {} if (away := found.unavailable()) else found.proposal(None)
    if allows.get("auto_merge") is None:
        why = away or allows.get("why") or "GitHub didn't say what the repo allows"
        return said(1, None, f"GitHub can't be read: {why}. Nothing was changed: "
                    f"{AUTO_MERGE_WHERE}")  # fmt: skip
    named = allows.get("repo")
    if not named or named.lower() != repo.lower():
        here = f"GitHub reads {named}'s settings here" if named else "GitHub named no repo here"
        return said(1, None, f"setup's yes named {repo}, but {here}. Nothing was changed: "
                    f"{AUTO_MERGE_WHERE}")  # fmt: skip
    if allows["auto_merge"]:
        return said(0, True, None)
    read = found.permission(AUTO_MERGE_TIMEOUT)
    if read["role"] != "admin":
        who = (f"the account's role on the repo is {read['role']}" if read["role"]
               else f"the account's role on the repo couldn't be read: {read['why']}")  # fmt: skip
        return said(1, False, f"{who}, and only an admin may change the setting: an admin can "
                    f"{AUTO_MERGE_WHERE}")  # fmt: skip
    made = found.allow_auto_merge(repo, AUTO_MERGE_TIMEOUT)
    if made["why"]:
        return said(1, False, f"GitHub refused it: {made['why']}")
    on = found.proposal(None).get("auto_merge")
    if on is not True:
        return said(1, on, f"GitHub took the change, but says auto-merge is "
                    f"{'off' if on is False else 'unknown'}: {AUTO_MERGE_WHERE}")  # fmt: skip
    return said(0, True, None, changed=True)


@command(
    "allow-auto-merge",
    "turn on GitHub's \"Allow auto-merge\" in the repo setup's yes named: refused off the "
    "GitHub tracker, below admin or where GitHub reads another repo here; changes that one "
    "setting and nothing here",
    arg(
        "--repo",
        required=True,
        help="owner/name: the repo setup's question named, from pr-check --setup's "
        "pr_defaults.auto_merge.repo; refused where GitHub reads another",
    ),
)
def cli_allow_auto_merge(root: Path, home: Path, args) -> int:
    return cmd_allow_auto_merge(root, args.repo)


def _classify(
    default: list[tuple[str, str]], host: list[tuple[str, str]], base: dict[str, str] | None
) -> list[dict]:
    """Each block of a host doc against its default, by key: what the plugin changed (`added`,
    `refreshed`, `removed`), what the host did (`own`, `edited`, `host-removed`), both (`conflict`),
    or neither (`current`). With no base, only `current`, `added`, `own` and `differs`."""
    d, h = dict(default), dict(host)
    out = []
    for key in dict.fromkeys([k for k, _ in default] + [k for k, _ in host]):
        dt, ht = d.get(key), h.get(key)
        dh, hh = (unit_hash(t) if t is not None else None for t in (dt, ht))
        bh = base.get(key) if base is not None else None
        if dt is not None and ht is not None:
            if dh == hh:
                cls = "current"
            elif base is None:
                cls = "differs"
            elif bh == hh:
                cls = "refreshed"
            elif bh == dh:
                cls = "edited"
            else:
                cls = "conflict"
        elif dt is not None:
            cls = "host-removed" if bh is not None else "added"
        elif base is None or bh is None:
            cls = "own"
        else:
            cls = "removed" if bh == hh else "conflict"
        out.append({"unit": key, "class": cls, "host": ht, "default": dt})
    return out


def _apply(host_text: str, default: list[tuple[str, str]], entries: list[dict]) -> str:
    """The host doc with each proposed block taken: a refreshed one replaced, a removed one
    dropped, an added one put after the nearest block before it in the default that the host
    has. Every other block stays exactly as the host wrote it."""
    by = {e["unit"]: e for e in entries if e["class"] in PROPOSED}
    blocks: list[list] = []  # [key, text, touched]
    for key, text in doc_units(host_text):
        e = by.get(key)
        if e is None:
            blocks.append([key, text, False])
        elif e["class"] == "refreshed":
            blocks.append([key, e["default"], True])
    for i, (key, text) in enumerate(default):
        e = by.get(key)
        if not e or e["class"] != "added":
            continue
        keys = [b[0] for b in blocks]
        anchor = next((k for k, _ in reversed(default[:i]) if k in keys), None)
        e["anchor"] = anchor
        at = keys.index(anchor) + 1 if anchor else int(bool(keys) and keys[0] == "#")
        blocks.insert(at, [key, text, True])
    # Where a taken block meets its neighbour, a blank line before a heading and none between two
    # bullets, so a list stays tight. Elsewhere the host's spacing is left as it is.
    texts = []
    for i, (_, text, touched) in enumerate(blocks):
        last = i == len(blocks) - 1
        if last and touched:
            text = text.rstrip("\n")
        elif not last and (touched or blocks[i + 1][2]):
            text = text.rstrip("\n") + ("" if blocks[i + 1][0].endswith("**") else "\n")
        texts.append(text)
    body = _body_of(host_text)
    head = host_text[: len(host_text) - len(body)]
    return head + "\n".join(texts) + ("\n" if host_text.endswith("\n") else "")


def _template_misses(name: str, text: str) -> list[str]:
    reads = TEMPLATE_READS.get(name, {})
    lines = {line.strip().lower() for line in text.splitlines()}
    return [
        *(
            f"the `{k}:` frontmatter key"
            for k in reads.get("keys", ())
            if frontmatter_list(text, k) is None
        ),
        *(
            f"the `## {h}` heading"
            for h in reads.get("headings", ())
            if f"## {h}".lower() not in lines
        ),
        *(f"the `{p}` placeholder" for p in reads.get("placeholders", ()) if p not in text),
    ]


def _under_guide(key: str, guide_keys: set[str]) -> bool:
    """Whether a host block's key is a guide block's, or sits under one: the only places an answer
    can stand in for, or follow, what the guide says."""
    while True:
        if key in guide_keys:
            return True
        if " > " not in key:
            return False
        key = key.rsplit(" > ", 1)[0]


def _answers_drift(
    rel: str, guide: Path, host_text: str, recorded: dict | None, version: str | None
) -> list[dict]:
    """What a person should read about an answers file: the guide changed since setup's record
    (a note, never a refresh, since nothing of the guide's is in the host's file), and each host
    block whose heading the guide has nowhere, which no reader can place."""
    text = guide.read_text(encoding="utf-8")
    found = []
    if recorded and recorded.get("guide") not in (None, unit_hash(text)):
        detail = f"the plugin's {guide.name} changed since {version}: read it"
        found.append({"what": "doc", "where": rel, "class": "guide-changed",
                      "guide": str(guide), "detail": detail})  # fmt: skip
    keys = {k for k, _ in doc_units(text)}
    found += [
        {
            "what": "doc",
            "where": rel,
            "class": "unknown",
            "unit": k,
            "detail": f"no heading in the plugin's {guide.name} to place it under",
        }  # fmt: skip
        for k, _ in doc_units(host_text)
        if k != "#" and not _under_guide(k, keys)
    ]
    return found


def key_line(text: str, key: str) -> int | None:
    """The 1-based line of `text` setting `key` at the top level, before the first table header,
    as a bare `key = value` (indented or not, a `#` comment after it or not); None otherwise, a
    quoted key or one only in a comment included. A line scan, never TOML round-tripped (357
    R10). The factory's `key_line()`, copied and pinned by `tests/test_machine.py`."""
    pattern = re.compile(rf"{re.escape(key)}\s*=")
    for n, line in enumerate(text.split("\n"), 1):
        stripped = line.strip()
        if stripped.startswith("["):
            return None
        if pattern.match(stripped):
            return n
    return None


def _without_lines(text: str, lines: set[int]) -> str:
    """`text` less its 1-based `lines`, every other byte as it was."""
    return "\n".join(p for n, p in enumerate(text.split("\n"), 1) if n not in lines)


def _factory_text(tree: Path, ref: str | None) -> str | None:
    """`.sdlc/factory.toml` as git holds it at `ref`, or the working file in `tree` with no
    `ref`: read as bytes, never stripped or newline-translated, so a line number and an exact
    compare hold. None when there is none."""
    rel = FACTORY_CONFIG.as_posix()
    if ref is None:
        path = tree / FACTORY_CONFIG
        return path.read_bytes().decode("utf-8", errors="replace") if path.is_file() else None
    try:
        out = subprocess.run(
            ["git", "-C", str(tree), "show", f"{ref}:{rel}"], capture_output=True, env=git_env()
        )
    except FileNotFoundError:
        return None
    return out.stdout.decode("utf-8", errors="replace") if out.returncode == 0 else None


def _factory_removed(committed: str, working: str) -> set[str]:
    """The `FACTORY_KEYS` whose lines alone `working` took out of `committed`, when it is exactly
    that text less one or more of them (357 R7); empty for any other edit. Compared with `\\r\\n`
    read as `\\n` on both sides, so a CRLF checkout of an LF blob (`core.autocrlf`) still matches.
    """
    committed, working = committed.replace("\r\n", "\n"), working.replace("\r\n", "\n")
    found = {k: n for k in FACTORY_KEYS if (n := key_line(committed, k))}
    for size in range(1, len(found) + 1):
        for keys in itertools.combinations(sorted(found), size):
            if _without_lines(committed, {found[k] for k in keys}) == working:
                return set(keys)
    return set()


def _factory_state(root: Path, trunk: str | None) -> tuple[str | None, str | None]:
    """(the base branch's `factory.toml`, this checkout's working one): the second only when this
    checkout is on the base branch, the one place setup may edit it (357 R5, R6)."""
    if not trunk:
        return None, None
    committed = _factory_text(main_root(root), f"refs/heads/{trunk}")
    on_base = _git(root, "symbolic-ref", "--short", "-q", "HEAD") == trunk
    return committed, (_factory_text(root, None) if on_base else None)


def _factory_drift(root: Path, trunk: str | None, plugin: str | None) -> tuple[list, list]:
    """(report, breaking): each `FACTORY_KEYS` key the base branch's `.sdlc/factory.toml` sets
    (357 R2–R7). Deprecated while the plugin is older than its `until`, a `report` entry; retired
    after, a `breaking` one. Read from the base branch's committed file alone, so a change's own
    neither hides nor invents one; on the base branch's checkout, `proposed` is the working file
    less the key's one line, and a removal waiting for its commit is no entry. Nothing when there
    is no base branch, no file, or one that won't parse: its errors are `factory.py config`'s."""
    committed, working = _factory_state(root, trunk)
    try:
        data = tomllib.loads(committed) if committed is not None else {}
    except tomllib.TOMLDecodeError:
        return [], []
    try:
        mine = tomllib.loads(working) if working is not None else None
    except tomllib.TOMLDecodeError:
        mine = None
    rel = FACTORY_CONFIG.as_posix()
    report, breaking = [], []
    for key, entry in FACTORY_KEYS.items():
        if key not in data or (mine is not None and key not in mine):
            continue
        n = key_line(committed or "", key)
        default, value = entry["default"], data[key]
        if type(value) is type(default) and value == default:
            fix = f"remove the line: {default} is the default, so removing it changes nothing"
        else:
            fix = f"remove the line: {entry['now']} replaces it"
        found = {
            "what": "factory",
            "where": f"{rel}: {key}",
            "line": n,
            "text": committed.split("\n")[n - 1].rstrip("\r") if n and committed else None,
            "now": entry["now"],
            "until": entry["until"],
        }
        at = key_line(working, key) if working is not None else None
        if at:
            found |= {"path": rel, "proposed": _without_lines(working, {at})}
        elif working is None:
            fix += f"; run /sdlc:setup from the main checkout, on {trunk}, to have it removed"
        else:
            fix += "; remove it by hand: it isn't a plain top-level `key = value` line"
        if plugin and not _older(plugin, entry["until"]):
            found["detail"] = f"retired in {entry['until']}: the plugin no longer reads it"
            breaking.append({**found, "fix": fix})
        else:
            found["detail"] = f"deprecated: {entry['until']} stops reading it"
            report.append({**found, "class": "deprecated", "fix": fix})
    return report, breaking


def drift(root: Path) -> dict:
    """What a newer plugin changed under a host's setup, read-only. `breaking` is what the plugin
    would now misread (a retired config key, an override lacking what the script reads, a doc the
    script can't parse); `refresh` the blocks of each host doc it can propose text for, with the
    doc as it would read (`proposed`); `report` the rest a person should see and decide."""
    cfg, _, parsed = load_config(root)
    manifest, unreadable = read_manifest(root)
    plugin = plugin_version()
    version = (manifest or {}).get("version")
    out: dict = {
        "base": "manifest" if manifest else "none",
        "version": {"manifest": version, "plugin": plugin},
        "breaking": [],
        "refresh": [],
        "report": [],
        "docs": {},
    }
    if unreadable:
        out["report"].append(
            {
                "what": "manifest",
                "where": MANIFEST,
                "class": "unreadable",
                "detail": unreadable,
            }
        )
    downgrade = _older(plugin, version)
    if downgrade:
        out["report"].append(
            {
                "what": "manifest",
                "where": MANIFEST,
                "class": "downgrade",
                "detail": f"recorded by {version}, newer than this {plugin}: nothing proposed",
            }
        )

    for key in HOST_DOCS:
        rel = cfg["docs"][key]
        if not rel or not (root / rel).is_file():
            continue
        host_text = (root / rel).read_text(encoding="utf-8")
        source, name = _copy_source(key)
        recorded = (manifest or {}).get("docs", {}).get(key)
        if key in GUIDES:
            out["docs"][key] = {"path": rel, "layout": "answers", "guide": str(source)}
            out["report"] += _answers_drift(rel, source, host_text, recorded, version)
            continue
        default = doc_units(source.read_text(encoding="utf-8"))
        if recorded and recorded.get("path") != rel:
            out["report"].append(
                {
                    "what": "doc",
                    "where": rel,
                    "class": "moved",
                    "detail": f"recorded at {recorded.get('path')}, now docs.{key} = {rel}",
                }
            )
        entries = _classify(default, doc_units(host_text), recorded["units"] if recorded else None)
        classes: dict[str, list[str]] = {}
        for e in entries:
            classes.setdefault(e["class"], []).append(e["unit"])
        out["docs"][key] = {"path": rel, "default": name, "classes": classes}
        changes = [e for e in entries if e["class"] in PROPOSED]
        if changes and not downgrade:
            proposed = _apply(host_text, default, changes)
            out["refresh"].append({"doc": key, "path": rel, "units": changes, "proposed": proposed})
        out["report"] += [
            {
                "what": "doc",
                "where": rel,
                "class": e["class"],
                "unit": e["unit"],
                "host": e["host"],
                "default": e["default"],
            }
            for e in entries
            if e["class"] in ("conflict", "differs")
        ]

    cfg_file = root / HOST_DIR / "config.toml"
    if cfg_file.is_file() and not parsed:
        out["breaking"].append(
            {
                "what": "config",
                "where": cfg_file.relative_to(root).as_posix(),
                "detail": "won't parse",
                "fix": "fix the TOML",
            }
        )
    elif cfg_file.is_file():
        data = tomllib.loads(cfg_file.read_text(encoding="utf-8"))
        for section, values in data.items():
            keys = values if isinstance(values, dict) else {None: values}
            for k in keys:
                where = f"{section}.{k}" if k is not None else f"[{section}]"
                if section in CONFIG_KEYS and k in CONFIG_KEYS[section]:
                    continue
                if where in RETIRED_KEYS:
                    r = RETIRED_KEYS[where]
                    out["breaking"].append(
                        {
                            "what": "config",
                            "where": where,
                            "now": r.get("now"),
                            "detail": f"retired in {r.get('since')}: the plugin no longer reads it",
                            "fix": r.get("do"),
                        }
                    )
                else:
                    out["report"].append(
                        {
                            "what": "config",
                            "where": where,
                            "class": "unknown",
                            "detail": "the plugin doesn't read it",
                        }
                    )
    factory_report, factory_breaking = _factory_drift(root, cfg["git"]["base"], plugin)
    out["report"] += factory_report
    out["breaking"] += factory_breaking
    if manifest:
        known = set(manifest.get("config_keys", []))
        for section, keys in CONFIG_KEYS.items():
            for k, value in keys.items():
                if f"{section}.{k}" not in known:
                    out["report"].append(
                        {
                            "what": "config",
                            "where": f"{section}.{k}",
                            "class": "new",
                            "default": value,
                            "detail": f"new since {version}; docs/REFERENCE.md says what it does",
                        }
                    )

    templates = root / HOST_DIR / "templates"
    for p in sorted(templates.glob("*.md")) if templates.is_dir() else []:
        where = f"{HOST_DIR}/templates/{p.name}"
        plugin_t = TEMPLATE_DIR / p.name
        if not plugin_t.is_file():
            out["report"].append(
                {
                    "what": "template",
                    "where": where,
                    "class": "unknown",
                    "detail": "no plugin template has this name: nothing reads it",
                }
            )
            continue
        for miss in _template_misses(p.name, p.read_text(encoding="utf-8")):
            out["breaking"].append(
                {
                    "what": "template",
                    "where": where,
                    "detail": f"lacks {miss}, which the plugin reads",
                    "fix": f"add it back, or `/sdlc:setup reset {p.name}` to use the plugin's",
                }
            )
        recorded = (manifest or {}).get("templates", {}).get(p.name)
        now = unit_hash(plugin_t.read_text(encoding="utf-8"))
        if recorded and recorded != now:
            out["report"].append(
                {
                    "what": "template",
                    "where": where,
                    "class": "changed",
                    "detail": f"the plugin's {p.name} changed since {version}",
                    "plugin": str(plugin_t),
                }
            )

    out["breaking"] += [
        {
            "what": "doc",
            "where": f"docs.project ({cfg['docs']['project']})",
            "detail": problem,
            "fix": "fix the doc's frontmatter",
        }
        for problem in project_doc(root, cfg)[1]
    ]
    product = product_doc(root, cfg)
    out["breaking"] += [
        {
            "what": "doc",
            "where": f"docs.product ({cfg['docs']['product']})",
            "detail": problem,
            "fix": "fix the outcome lines",
        }
        for problem in (product or {"problems": []})["problems"]
    ]
    return out


def cmd_drift(root: Path) -> int:
    print(json.dumps(drift(root), indent=2, ensure_ascii=False))
    return 0


@command("drift", "what changed under this repo's setup since it ran, as JSON; writes nothing")
def cli_drift(root: Path, home: Path, args) -> int:
    return cmd_drift(root)


def drift_pending(found: dict) -> bool:
    """Whether `drift()` found anything setup would draft from: with `land_unchosen()`,
    `direct_unchosen()` and `passage_unasked()`, the rule `readiness`'s `complete` and
    `setup_nudge()` share, so setup never says complete while status sends the person to it."""
    return bool(found["breaking"] or found["refresh"] or found["report"])


def _setup_proposed(root: Path) -> dict | None:
    """What a setup refresh in flight waits on (`record_said()`), or None; the config is read only
    with one, since the hook asks at every session's start."""
    home = main_root(root)
    if "setup" not in record_proposals(home):
        return None
    return record_said(home, load_config(home)[0]["git"]["base"], "setup")


def setup_nudge(root: Path) -> str | None:
    """One line for status (and the hook) when setup has something to do since the plugin it last
    recorded: no record, one that won't read, or one older than the running plugin with
    `drift_pending()`, the landing question still unasked (`land_unchosen()`, 603) or the pull
    request defaults still unoffered (`direct_unchosen()`, 782), or the guide's passage still
    unoffered (`passage_unasked()`, 795). None when
    the repo isn't set up, the record is current (one file read, no drift), or an older record has
    neither, which is where setup would stop at `complete`.
    A drift that can't be read keeps the line. A refresh already proposed (554) is what it waits on
    instead, read from its record alone, whatever the versions say."""
    if not (root / HOST_DIR / "config.toml").is_file():
        return None
    if waiting := _setup_proposed(root):
        return waiting["line"]
    manifest, unreadable = read_manifest(root)
    plugin = plugin_version()
    if unreadable:
        return f"{unreadable}  /sdlc:setup"
    if manifest is None:
        return f"no record of the plugin version that set this repo up (now {plugin})  /sdlc:setup"
    if not _older(manifest.get("version"), plugin):
        return None
    line = f"set up with {manifest.get('version')}, the plugin is {plugin}  /sdlc:setup"
    try:
        unasked = land_unchosen(root) or direct_unchosen(root) or passage_unasked(root)
        return line if unasked or drift_pending(drift(root)) else None
    except (OSError, ValueError):  # it can't tell: the line stays, never a crash
        return line


# ---------------------------------------------------------------- the plugin's installs
#
# Where releases are tagged, whether the running copy is read in place, and the installs
# `claude plugin list` reports: read by the update check (`scripts/updates.py`), upstream bugs
# (`scripts/upstream.py`) and the retrospective, so they stay here, where each reads them.
UPDATE_TIMEOUT = 10  # seconds, for `git ls-remote` and for `claude plugin list`, each
# The plugins one release carries, in the order their steps run, and the marketplace they're from.
UPDATE_PLUGINS = ("sdlc", "sdlc-factory")
UPDATE_MARKETPLACE = "sdlc"
# Least specific first: the order steps run in, and the reverse of which install wins.
SCOPE_ORDER = ("user", "project", "local")


def release_source() -> str | None:
    """The running manifest's `repository`, where releases are tagged; None when it names none."""
    try:
        path = PLUGIN_DIR / ".claude-plugin" / "plugin.json"
        repo = json.loads(path.read_text(encoding="utf-8")).get("repository")
    except (OSError, ValueError, AttributeError):
        return None
    if isinstance(repo, dict):
        repo = repo.get("url")
    return repo if isinstance(repo, str) and repo else None


def in_place() -> bool:
    """Whether the running copy is a checkout (a clone registered as a marketplace from its path,
    or a `--plugin-dir` worktree) rather than Claude Code's cached copy, which has no `.git`.
    A `.git` whose read is refused (the skills' cases' sandbox, 267) is in place: something is
    there, and the answer that checks and tells nothing is the safe one."""
    try:
        os.stat(PLUGIN_DIR / ".git")
    except (FileNotFoundError, NotADirectoryError):
        return False
    except OSError:
        return True
    return True


def _scope_rank(scope: str | None) -> int:
    return SCOPE_ORDER.index(scope) if scope in SCOPE_ORDER else len(SCOPE_ORDER)


def parse_installs(rows, home: Path) -> list[dict]:
    """The `sdlc@sdlc` and `sdlc-factory@sdlc` rows of `claude plugin list --json`, as
    `{plugin, scope, version, project, local_source, applies}`, sdlc first, then by scope. One
    applies here when its scope is `user`, or `project`/`local` with a project path that is this
    repo's main checkout, both resolved and compared `as_posix()`. `local_source`: read from a
    folder (`readFromFolder`), whose version a release says nothing about."""
    here = home.resolve().as_posix()
    found = []
    for row in rows if isinstance(rows, list) else []:
        if not isinstance(row, dict):
            continue
        plugin, _, market = str(row.get("id", "")).partition("@")
        if market != UPDATE_MARKETPLACE or plugin not in UPDATE_PLUGINS:
            continue
        scope, project = row.get("scope"), row.get("projectPath")
        project = (
            Path(project).resolve().as_posix() if isinstance(project, str) and project else None
        )
        found.append({
            "plugin": plugin,
            "scope": scope,
            "version": row.get("version"),
            "project": project,
            "local_source": bool(row.get("readFromFolder")),
            "applies": scope == "user" or (scope in ("project", "local") and project == here),
        })  # fmt: skip
    return sorted(found, key=lambda i: (UPDATE_PLUGINS.index(i["plugin"]), _scope_rank(i["scope"])))


def plugin_installs(home: Path) -> tuple[list[dict], str | None]:
    """(every sdlc and sdlc-factory install `claude plugin list` reports, why it couldn't read
    them), from `_plugin_rows()`; any failure is `[]` and a reason, never a traceback."""
    rows, why = _plugin_rows(home)
    if rows is None:
        return [], why
    return parse_installs(rows, home), None


def _plugin_rows(home: Path) -> tuple[list | None, str | None]:
    """(every row `claude plugin list --json` prints, why it couldn't read them): the one reader
    of it, for `plugin_installs()` and `harness` (431). `claude` is found with `shutil.which`, so
    Windows finds `claude.cmd`; any failure is None and a reason, never a traceback."""
    claude = shutil.which("claude")
    if not claude:
        return None, "no claude on PATH"
    try:
        out = subprocess.run(
            [claude, "plugin", "list", "--json"],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            cwd=home,
            timeout=UPDATE_TIMEOUT,
        )
    except (OSError, subprocess.TimeoutExpired) as e:
        return None, f"claude plugin list failed: {e}"
    if out.returncode:
        return None, f"claude plugin list exited {out.returncode}"
    try:
        rows = json.loads(out.stdout)
    except ValueError:
        return None, "claude plugin list --json printed no JSON"
    if not isinstance(rows, list):
        return None, "claude plugin list --json printed no list"
    return rows, None


def most_specific(installs: list[dict], plugin: str) -> dict | None:
    """The install of `plugin` that applies here at the most specific scope (local, then project,
    then user), the newest if two share it; None when none applies."""
    here = [i for i in installs if i["applies"] and i["plugin"] == plugin]
    if not here:
        return None

    def rank(i: dict) -> tuple:
        version = i["version"] if SEMVER_RE.match(i["version"] or "") else "0.0.0"
        return (_scope_rank(i["scope"]) if i["scope"] in SCOPE_ORDER else -1, _semver(version))

    return max(here, key=rank)


def _checked_now() -> str:
    """The time a cache is written, as the update and CI caches' `checked` hold it: UTC, to the
    second, with its offset, which `datetime.fromisoformat()` reads back."""
    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%S+00:00")


@command(
    "update",
    "whether a newer release is out, and this host's steps to take it, as JSON",
    exclusive(
        arg(
            "--hook", action="store_true", help="the SessionStart hook's line, from the day's check"
        ),
        arg("--installed", action="store_true", help="whether to restart before setup; no network"),
    ),
)
def cli_update(root: Path, home: Path, args) -> int:
    return updates.cmd_update(
        root, home, "hook" if args.hook else "installed" if args.installed else None
    )


@command(
    "upstream",
    "file a bug in the plugin on its own repo, as JSON: --render shows it, --send files it",
    exclusive(
        arg("--render", action="store_true", help="the title and body, built from the input file"),
        arg("--send", action="store_true", help="file the body --render showed under --key"),
    ),
    arg("--key", help="the key --render printed with the body the person saw"),
)
def cli_upstream(root: Path, home: Path, args) -> int:
    if args.send and not args.key:
        return _refused("--send files only the body --render showed: pass its --key")
    if args.send:
        out, code = upstream.upstream_send(root, args.key)
    elif args.render:
        out = upstream.upstream_render(root)
        code = 1 if "refusals" in out else 0
    else:
        out, code = upstream.upstream_info(root), 0
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return code


@command(
    "review-pr",
    "read a teammate's pull request for ship's reviewers, as JSON: --render shows the drafted "
    "review, post-review posts it",
    arg("ref", nargs="?", help="the pull request to read: its number, or its link"),
    exclusive(
        arg("--render", type=int, metavar="N", help="the draft as each verdict would post it"),
        arg("--clear", type=int, metavar="N", help="remove what reading it wrote; posts nothing"),
    ),
)
def cli_review_pr(root: Path, home: Path, args) -> int:
    if sum(map(bool, (args.ref, args.render, args.clear))) != 1:
        return _refused("name one: a pull request to read, --render or --clear")
    if args.render:
        out = pull_review.review_render(root, args.render)
    elif args.clear:
        out = pull_review.review_clear(root, args.clear)
    else:
        out = pull_review.review_read(root, args.ref)
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 1 if "refusals" in out else 0


@command(
    "post-review",
    "post the review review-pr --render showed, once, under the person's login, as JSON; a "
    "command of its own, so no rule for review-pr covers it",
    arg("number", type=int, metavar="N", help="the pull request's number"),
    arg("--key", help="the key --render printed with the review the person saw"),
)
def cli_post_review(root: Path, home: Path, args) -> int:
    if not args.key:
        return _refused(
            "post-review sends only the review review-pr --render showed: pass its --key"
        )
    out = pull_review.review_post(root, args.number, args.key)
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 1 if "refusals" in out else 0


def _tracked(home: Path, rel: str) -> list[str]:
    return [p for p in (_git(home, "ls-files", "--", rel) or "").splitlines() if p]


def cmd_reset(root: Path, name: str, check_only: bool = False) -> int:
    """Delete one template override in `.sdlc/templates/`, so the plugin's own is used again. It
    takes a bare file name and refuses anything else, and an override with uncommitted edits,
    which history couldn't bring back."""
    rel = f"{HOST_DIR}/templates/{name}"
    if not name or name != Path(name).name or name in (".", "..") or not name.endswith(".md"):
        print(
            f"⚠  reset takes a template's file name, e.g. intent.md, not {name!r}", file=sys.stderr
        )
        return 1
    if not (root / rel).is_file():
        print(f"⚠  no override {rel}: the plugin's own {name} is in use", file=sys.stderr)
        return 1
    if rel in _dirty_paths(root):
        print(f"⚠  {rel} has uncommitted edits: commit or discard them first", file=sys.stderr)
        return 1
    print(json.dumps({"remove": [rel], "then": str(TEMPLATE_DIR / name)}, indent=2))
    if not check_only:
        (root / rel).unlink()
    return 0


@command(
    "reset",
    "delete one .sdlc/templates/ override",
    arg("name", help="the template's file name, e.g. intent.md"),
    arg("--check", action="store_true", help="preconditions only, write nothing"),
)
def cli_reset(root: Path, home: Path, args) -> int:
    return cmd_reset(root, args.name, args.check)


def uninstall_plan(root: Path) -> dict:
    """What `uninstall` would remove and what it leaves, and why it refuses, if it does. It
    removes only setup's: `.sdlc/`'s committed files, the plugin's allow rules, and the worktrees
    ignore line when setup recorded adding it. A change still open, standing in a worktree or
    shipped and not closed refuses it, as does an uncommitted edit to anything it would remove:
    what it removes has to be in history."""
    home = main_root(root)
    cfg = load_config(home)[0]
    manifest = read_manifest(home)[0] or {}
    refused, named = [], set()
    for rec in analyze(home)["open"]:
        named.add(f"{rec['id']}-{rec['slug']}")
        refused.append(f"{rec['id']}-{rec['slug']} is open: ship and close it, or drop it")
    for rec in ready_to_close(home):
        named.add(rec["branch"])
        refused.append(f"{rec['branch']} is {rec['kind']} but not closed: /sdlc:close {rec['id']}")
    for tree, branch in worktrees(home):
        if DIR_RE.match(branch) and tree.resolve() != home.resolve() and branch not in named:
            refused.append(f"worktree {branch} still stands at {tree}")
    touched = (f"{HOST_DIR}/", SETTINGS, ".gitignore")
    # The change folder sits under `.sdlc/`, but it is the repo's record, never setup's to remove.
    own = f"{work_rel(home)}/"
    refused += [
        f"{p} has uncommitted changes: commit or discard them first"
        for p in _dirty_paths(home)
        if (p.startswith(touched[0]) and not p.startswith(own)) or p in touched[1:]
    ]
    remove = [p for p in _tracked(home, HOST_DIR) if not p.startswith(own)]
    plan: dict = {"refused": refused, "remove": remove, "edit": [], "left": []}
    left = (
        sorted(
            p.relative_to(home).as_posix()
            for p in (home / HOST_DIR).rglob("*")
            if p.is_file()
            and p.relative_to(home).as_posix() not in plan["remove"]
            and not p.relative_to(home).as_posix().startswith(own)
        )
        if (home / HOST_DIR).is_dir()
        else []
    )
    plan["left"] += [{"path": p, "why": "not in git, so not setup's to remove"} for p in left]
    rules = [r for r in _allowed(home) if PLUGIN_RULE_RE.match(r)]
    asks = [r for r in _allowed(home, "ask") if PLUGIN_RULE_RE.match(r)]
    attribution = _settings_attribution(home, SETTINGS)
    # Setup's object goes only when its record says setup wrote it and nobody changed it since.
    ours = bool(manifest.get("attribution")) and attribution == ATTRIBUTION_OFF
    if attribution is not None and not ours:
        why = "its attribution isn't setup's, or changed since setup wrote it"
        plan["left"].append({"path": f"{SETTINGS} attribution", "why": why})
    if rules or asks or ours:
        created = SETTINGS in manifest.get("created", [])
        plan["edit"].append(
            {
                "path": SETTINGS,
                "remove_rules": rules,
                "remove_ask_rules": asks,
                "remove_attribution": ours,
                "remove_if_empty": created,
            }  # fmt: skip
        )
    ignore = home / ".gitignore"
    if ignore.is_file() and WORKTREES_LINE in ignore.read_text(encoding="utf-8").splitlines():
        if manifest.get("gitignore_line"):
            # Setup's own file goes too, once its line was all it held.
            created = ".gitignore" in manifest.get("created", [])
            plan["edit"].append(
                {"path": ".gitignore", "remove_line": WORKTREES_LINE, "remove_if_empty": created}
            )
        else:
            plan["left"].append(
                {
                    "path": ".gitignore",
                    "why": f"no record that setup added "
                    f"{WORKTREES_LINE}: remove the line yourself if it did",
                }
            )
    plan["left"].append({"path": f"{work_rel(home)}/", "why": "the repo's record of its changes"})
    for rel in ISSUE_FORMS:
        if (home / rel).is_file():
            plan["left"].append({"path": rel, "why": "an issue form: the repo's once written"})
    if cfg["archive"]["target"] != "none":
        plan["left"].append(
            {
                "path": f"{cfg['archive']['target']} issues",
                "why": "the archive: nothing on the tracker is touched",
            }
        )
    mentions = []
    guide = guide_passage(home)
    passage = {ln.strip() for ln in guide["text"].splitlines() if ln.strip()}
    read = [cfg["docs"]["policy"], *cfg["docs"]["context"], guide["present"]]
    # One path however it is written: `Path` drops a leading `./`.
    for rel in dict.fromkeys(Path(r).as_posix() for r in read if r):
        path = home / rel
        if path.is_file():
            for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                if MENTIONS_RE.search(line) or line.strip() in passage:
                    mentions.append({"path": rel, "line": n, "text": line.strip()})
    plan["mentions"] = mentions
    return plan


def cmd_uninstall(root: Path, check_only: bool = False) -> int:
    """Take setup back out of the main checkout, after `uninstall_plan()`'s refusals. Commits
    nothing, and leaves `.sdlc/work/`, the context docs and the tracker alone."""
    home = main_root(root)
    plan = uninstall_plan(root)
    print(json.dumps(plan, indent=2, ensure_ascii=False))
    if plan["refused"]:
        return 1
    if check_only:
        return 0
    for rel in plan["remove"]:
        (home / rel).unlink(missing_ok=True)
    for folder in sorted((home / HOST_DIR).rglob("*"), reverse=True):
        if folder.is_dir() and not any(folder.iterdir()):
            folder.rmdir()
    if (home / HOST_DIR).is_dir() and not any((home / HOST_DIR).iterdir()):
        (home / HOST_DIR).rmdir()
    for edit in plan["edit"]:
        path = home / edit["path"]
        if "remove_rules" in edit:
            data = json.loads(path.read_text(encoding="utf-8"))
            if edit["remove_rules"]:
                allow = data["permissions"]["allow"]
                data["permissions"]["allow"] = [r for r in allow if r not in edit["remove_rules"]]
            if edit.get("remove_ask_rules"):
                ask = data["permissions"]["ask"]
                data["permissions"]["ask"] = [r for r in ask if r not in edit["remove_ask_rules"]]
                if not data["permissions"]["ask"]:
                    del data["permissions"]["ask"]
            if edit.get("remove_attribution"):
                data.pop("attribution", None)
            # Setup's own file goes too, once its rules and its attribution were all it held.
            stub = data in ({}, {"permissions": {"allow": []}}, {"permissions": {}})
            if edit.get("remove_if_empty") and stub:
                path.unlink()
            else:
                text = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
                path.write_text(text, encoding="utf-8", newline="\n")
        else:
            lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
            kept = [ln for ln in lines if ln.rstrip("\r\n") != edit["remove_line"]]
            if edit.get("remove_if_empty") and not "".join(kept).strip():
                path.unlink()
            else:
                path.write_text("".join(kept), encoding="utf-8", newline="\n")
    return 0


@command(
    "uninstall",
    "remove what setup wrote, refusing while any change is live",
    arg("--check", action="store_true", help="the plan only, write nothing"),
)
def cli_uninstall(root: Path, home: Path, args) -> int:
    return cmd_uninstall(root, args.check)


def changed_paths(root: Path, base: str) -> tuple[str, list[tuple[str, str, str | None]]] | None:
    """The merge base with `base`, and (status, path, renamed to) for everything this checkout
    changes since it: committed, uncommitted and untracked, since /sdlc:ship asks before the
    commit. None outside git or without `base`."""
    mb = _git(root, "merge-base", base, "HEAD")
    out = (
        _git(root, "-c", "core.quotePath=false", "diff", "--name-status", "-M", mb) if mb else None
    )
    if mb is None or out is None:
        return None
    rows: list[tuple[str, str, str | None]] = []
    for line in out.splitlines():
        parts = line.split("\t")
        rows.append((parts[0][0], parts[1], parts[2] if parts[0][0] == "R" else None))
    untracked = _git(
        root, "-c", "core.quotePath=false", "ls-files", "--others", "--exclude-standard"
    )
    rows += [("A", p, None) for p in (untracked or "").splitlines()]
    return mb, rows


def cmd_context(root: Path, base: str | None = None) -> int:
    """The context docs a change could have made wrong, as JSON, for /sdlc:ship's context pass.
    Writes nothing.

    `docs`: every `docs.context` file that exists, plus each CLAUDE.md or AGENTS.md in a folder
    above a changed path, since an agent loads that one whenever it works there. Both, when a
    folder has both: a CLAUDE.md importing AGENTS.md can still say things of its own. `stale`:
    their lines naming a
    path the diff deletes or renames, the way context goes wrong most often and most quietly.
    Whether anything else in them needs to change is judgment, and the skill's. `reviewed`: the
    `docs.reviewed` entries, the base branch's and the checkout's (`_context_report()`). The diff
    is taken against `base`, the base branch (`git.base`, from the main checkout's config, so a
    change can't steer it, 413) unless given."""
    base = base or load_config(main_root(root))[0]["git"]["base"]
    out = _context_report(root, base)
    if out is None:
        print(
            f"⚠  no merge base with {base!r}: is this a git checkout with that branch?",
            file=sys.stderr,
        )
        return 1
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


@command(
    "context",
    "the context docs this checkout's diff could have made wrong, as JSON",
    arg("--base", help="what the diff is taken against (git.base)"),
)
def cli_context(root: Path, home: Path, args) -> int:
    return cmd_context(root, args.base)


def _context_report(root: Path, base: str | None, found=_UNREAD) -> dict | None:
    """`context`'s report for checkout `root` against `base`, for `context` and `preflight`, its
    diff `found` when the caller has read it. None when there is no merge base. Its docs lists
    are the base branch's first, then the checkout's, each once (`_docs_lists_at()`), so a
    change adds to them and never takes from them; `reviewed` is both `[docs] reviewed` lists, as
    the config writes them, for ship's docs reviewer."""
    cfg, _, _ = load_config(root)
    if found is _UNREAD:
        found = changed_paths(root, base) if base else None
    if found is None:
        return None
    mb, rows = found
    at = _docs_lists_at(root, base) or {k: [] for k in DOCS_LISTS}
    lists = {k: list(dict.fromkeys([*at[k], *cfg["docs"][k]])) for k in DOCS_LISTS}
    out = {"base": base, "merge_base": mb, "changed": len(rows)}
    return out | _context_of(root, lists["context"], rows) | {"reviewed": lists["reviewed"]}


def _context_of(root: Path, listed: list[str], rows: list[tuple[str, str, str | None]]) -> dict:
    """`context`'s `docs` and `stale` for the files in folder `root`, whose changes are `rows`
    (`changed_paths()`'s shape), over the `listed` context docs. It asks git nothing, so a pull
    request's tree is read as a checkout is (`pull_review.py`)."""
    docs: dict[str, str] = {}
    for rel in listed:
        if (root / rel).is_file():
            docs.setdefault(rel, "docs.context")
    for _, path, to in rows:
        for p in filter(None, (path, to)):
            for parent in Path(p).parents:
                for name in ("CLAUDE.md", "AGENTS.md"):
                    cand = str(parent / name)
                    if (root / cand).is_file():
                        docs.setdefault(cand, f"above {p}")
    gone = [(path, st, to) for st, path, to in rows if st in ("D", "R")]
    stale = []
    for doc in docs:
        text = (root / doc).read_text(encoding="utf-8", errors="replace")
        for n, line in enumerate(text.splitlines(), start=1):
            for path, st, to in gone:
                if path in line:
                    stale.append(
                        {
                            "doc": doc,
                            "line": n,
                            "text": line.strip(),
                            "path": path,
                            "status": "renamed" if st == "R" else "deleted",
                            "to": to,
                        }
                    )
    return {"docs": [{"path": p, "why": why} for p, why in docs.items()], "stale": stale}


def _print_units(rel: dict, a: dict, in_flight: list) -> None:
    """Status's Unreleased line for each release unit: its plan, or what stands in its way. None
    for one the release `in_flight` holds, which has its own line."""
    for problem in rel["problems"]:
        print(f"    ⚠  {problem}")
    width = max(len(u["name"]) for u in rel["units"])
    for u in [u for u in rel["units"] if u["name"] not in in_flight]:
        head = f"    {u['name']:<{width}}  "
        shared = set(rel["problems"])
        own = [p for p in u["problems"] if p not in shared]
        if u["missing"]:
            print(f"{head}no tag {u['missing']['tag']} for the current version: "
                  f"{u['missing']['hint']}")  # fmt: skip
        elif own:
            for problem in own:
                print(f"{head}⚠  {problem}")
        elif shared:
            print(f"{head}held by the problems above")
        elif u["nothing"] or not u["next"]:
            print(f"{head}nothing to release since {u['since']}")
        else:
            due = u.get("due") or {}
            line = f"{head}since {u['since']} → {u['next']} ({u['bump']})"
            tail = f"/sdlc:release {u['name']}" if due.get("due") else _not_due(due, a)
            print(f"{line}  {tail}")


def _not_due(due: dict, a: dict) -> str:
    """The Unreleased line's tail below the threshold: how far the batch is from due."""
    n, days = a.get("release_due_after", (0, 0))
    parts = [f"{due.get('minor', 0)} of {n} minor changes"] if n else []
    if days and due.get("oldest") is not None:
        parts.append(f"oldest {due['oldest']}d of {days}")
    return "not due: " + ", ".join(parts) if parts else "not due"


# How wide a line `print_status()` cuts a stopped run's problem to, so each stays one line.
STATUS_WIDTH = 100


def _cut(text: str, width: int) -> str:
    """`text` on one line of at most `width` characters, ending `…` when cut."""
    text = " ".join(text.split())
    return text if len(text) <= width else text[: width - 1].rstrip() + "…"


# `status`'s sections for the open changes, the board's columns in its order (`column()`), Needs
# you printed last, after Problems.
STATUS_STATES = (
    ("planned", "Planned"), ("designing", "Designing"), ("building", "Building"),
    ("ready", "Ready"), ("landing", "Landing"),
)  # fmt: skip
STATUS_TILDE = "    ~ = scaffolded from the template, not written yet"


def _by_state(a: dict) -> dict[str, tuple[list[dict], list[dict]]]:
    """Each state's open changes and its changes waiting on close, by each record's `column`, in
    `analyze()`'s order. A record read without one (a caller printing `analyze()` alone) sits
    where `column()` places it with nothing more to read than its stage and its errors."""
    shown: dict[str, tuple[list[dict], list[dict]]] = {
        key: ([], []) for key in (*(k for k, _ in STATUS_STATES), "stalled", "needs-you")
    }
    for rec in a["open"]:
        key = rec.get("column") or column(
            {"stage": rec["stage"], "problems": rec.get("errors") or [], "mode": "manual"} | rec
        )
        shown[key][0].append(rec)
    for rec in a.get("ready") or []:
        shown[rec.get("column") or "landing"][1].append(rec)
    return shown


def _change_lines(rec: dict, a: dict) -> list[str]:
    """An open change's line, its title, and a stopped run's `⚠` and `→` lines."""
    tier = rec["tier"] if rec["tier"] is not None else "?"
    stage = rec["stage"] or "?"
    age = f"{rec['age_days']}d" if rec["age_days"] is not None else "?"
    have = (
        " ".join(
            n.removesuffix(".md") + ("~" if n in rec["unfilled"] else "") for n in rec["artifacts"]
        )
        or "(empty)"
    )
    undone = f"  · {len(rec['undone'])} undone" if rec.get("undone") else ""
    if rec.get("open_questions"):
        undone += f"  · {rec['open_questions']} open question(s)"
    if rec.get("behind"):
        undone += f"  · behind {a.get('trunk')} by {rec['behind']}: /sdlc:ship brings it up to date"
    if "quiet" in rec:
        ago = rec["touched_ago"]
        touched = f"touched {_ago(ago)} ago" if ago is not None else "never touched"
        mark = (
            "mending, " if rec.get("mend_running")
            else "answering, " if rec.get("answering")
            else "stopped, " if rec.get("stopped")
            else "quiet, " if rec["quiet"]
            else ""
        )  # fmt: skip
        undone += f"  · {mark}{touched}"
    gate = rec.get("gate")
    if gate and gate["current"]:
        undone += "  · gate green" if gate["verdict"] == "PASS" else "  · gate red"
    if rec.get("shipping"):
        # A ship by hand under way (245), at the step its marker names.
        undone += f"  · shipping: {rec['shipping']['step']}"
    if rec.get("opened_by"):
        # Opened with no person's yes (216): autopilot's, and said so wherever it is listed.
        undone += f"  · opened by {rec['opened_by']}"
    if rec.get("waits_on"):
        undone += f"  · waits on {', '.join(rec['waits_on'])}"
    lines = [f"    {rec['id']}  T{tier} {stage:<8} {age:>4}  {rec['slug']:<28} {have}{undone}"]
    indent = " " * 30
    if rec["title"]:
        lines.append(f"{indent}{rec['title']}")
    if mend := rec.get("mend_running"):
        # A stop its supervisor is mending (233): what it waits on, not the stop's way on.
        lines.append(f"{indent}→ the factory is mending the {mend['role']}: wait for it")
    elif answer := rec.get("answering"):
        lines.append(f"{indent}→ {answer_words(answer)}")
    elif rec.get("stopped"):
        for problem in rec["stopped"]["problems"]:
            lines.append(f"{indent}⚠ {_cut(problem, STATUS_WIDTH - len(indent) - 2)}")
        lines.append(f"{indent}→ {rec['stopped']['next']}")
    elif rec.get("parked"):
        # The park's line in two, at its `; `, since its stamps alone fill most of a line.
        held, _, when = park_line(rec["parked"]).partition("; ")
        lines.append(f"{indent}⏸ {_cut(held + ';', STATUS_WIDTH - len(indent) - 2)}")
        lines.append(f"{indent}  {when}")
    elif step := held_step(rec):
        # A change held until what it waits on lands (291): the wait, then the build.
        lines.append(f"{indent}→ {step}")
    return lines


def culprit_line(reading: dict) -> str | None:
    """Who holds the memory, from the factory's last reading (468 R14): `memory held by <name>,
    <x> GB; the factory's own steps hold <y> GB` while it says pressure and names `mem_outside`
    (`run_records.read_reading()`'s, its name cleaned), the factory's share left out when it
    wasn't read; else None. The board's strip says the same words (`machineLine()`)."""
    outside = reading.get("mem_outside")
    if reading.get("pressure") is not True or not outside:
        return None
    line = f"memory held by {outside['name']}, {_gb(outside['bytes'])} GB"
    if reading.get("mem_own") is not None:
        line += f"; the factory's own steps hold {_gb(reading['mem_own'])} GB"
    return line


def unfinished_said(trunk: str | None, number: str) -> str:
    """What `status` says of a change landed on `trunk` whose close stopped part way (792 R8)."""
    return f"landed on {trunk}, its close unfinished: /sdlc:close {number} finishes it"


def _close_line(rec: dict, a: dict) -> str:
    """A shipped or dropped change's line, naming `/sdlc:close`, or `/sdlc-factory:land` for one a
    stopped train put back (`put_back()`, 487): marked dropped, or behind the base branch while its
    landing hasn't stopped (a stopped one says so on its `needs you:` line). While a patch round
    runs on a put-back one, the wait for it in place of both (`patching_step()`, 519). One waiting
    on a pull request says so instead, with its link (`proposal_said()`, 527), and one landed on
    the base whose close stopped part way says that before either (`unfinished_said()`, 792)."""
    if wait := patching_step(rec | {"stage": rec.get("kind")}):
        return f"    {rec['id']}  {rec['slug']:<28} → {wait}"
    if rec.get("unfinished"):
        said = unfinished_said(a.get("trunk"), rec["id"])
        return f"    {rec['id']}  {rec['slug']:<28} → {said}"
    if waits := rec.get("proposal"):
        return (
            f"    {rec['id']}  {rec['slug']:<28} → {waits['said']}  {waits['url'] or ''}".rstrip()
        )
    mark = "  (dropped)" if rec.get("kind") == "dropped" else ""
    if not mark and rec.get("behind") and not rec.get("needs"):
        mark = f"  (behind {a.get('trunk')} by {rec['behind']}: rebase and ship again)"
    step = "/sdlc-factory:land" if rec.get("put_back") else "/sdlc:close"
    return f"    {rec['id']}  {rec['slug']:<28} → {step} {rec['id']}{mark}"


# How `status` names each count of `unowned_proposals()`'s `quiet`, in `UNOWNED_QUIET`'s order.
QUIET_WORDS = {"merging": "merging itself", "running": "with checks running", "draft": "draft"}


def _unowned_lines(unowned: dict) -> list[str]:
    """`■ Pull requests no change owns`, its lines, then what needs nobody yet in one line, the
    parts that are none left out; [] with nothing listed or counted (784 R8)."""
    listed, quiet = unowned.get("listed") or [], unowned.get("quiet") or {}
    counted = sum(quiet.values())
    if not listed and not counted:
        return []
    lines = [f"\n■ Pull requests no change owns: {len(listed)}"]
    for p in listed:
        kind = f" ({p['by']})" if p["by"] in ("bot", "fork") else ""
        lines.append(
            f"    #{p['number']}  {p['title']}  {p['author']}{kind}  {p['said']} → {p['step']}  "
            f"{p['url'] or ''}".rstrip()
        )
    if counted:
        parts = [f"{quiet[k]} {QUIET_WORDS[k]}" for k in UNOWNED_QUIET if quiet.get(k)]
        lines.append(f"    {counted} more need nobody yet: {', '.join(parts)}")
    return lines


def print_status(a: dict) -> None:
    print(f"{a['work']} — {len(a['open'])} open, {len(a['changes'])} total   today: {a['today']}")
    # What the status skill reads its side file for (524): said only when it is enabled, so a host
    # without the factory is told nothing of it.
    if a.get("factory"):
        print("■ Factory: enabled")

    states = _by_state(a)
    # A landed change's deploy its close still runs is on its way, under Landing; every other
    # open deploy is the person's, under Needs you (488 R9).
    running = [d for d in a.get("deploys") or [] if d.get("running")]
    # The `~` legend once, after the last section that showed one.
    tildes = [k for k, (recs, _) in states.items() if any(r["unfilled"] for r in recs)]
    for key, label in STATUS_STATES:
        recs, closing = states[key]
        landing = running if key == "landing" else []
        print(f"\n■ {label}: {len(recs) + len(closing) + len(landing)}")
        for rec in recs:
            for line in _change_lines(rec, a):
                print(line)
        for rec in closing:
            print(_close_line(rec, a))
        for d in landing:
            print(f"  ⧗ {d['said']}")
        if tildes and tildes[-1] == key:
            print(STATUS_TILDE)

    # The factory's train under way (524): left out with none, which is most of the time.
    if train := a.get("train"):
        print(f"\n■ Train: {len(train['changes'])}")
        for line in _train_lines(train):
            print(line)

    # A change whose branch is on the remote with no checkout here (535), with what GitHub says of
    # its pull request when it has one open (536), one never fetched included; and why some may be
    # missing. Left out with neither.
    theirs = {p["change"]: p for p in a.get("remote_proposals") or []}
    on_remote = sorted({*(a.get("on_remote") or []), *theirs}, key=lambda n: (_number(n), n))
    if on_remote or a.get("remote_note"):
        print(f"\n■ On the remote: {len(on_remote)}")
        for name in on_remote:
            line = f"→ sdlc.py checkout {name.split('-', 1)[0]}"
            p = theirs.get(name)
            print(f"    {name}  {p['said']} {line}  {p['url']}" if p else f"    {name} {line}")
        if a.get("remote_note"):
            print(f"    {a['remote_note']}")

    # The open pull requests no change owns (784), the person's first, then a count of those that
    # need nobody yet; left out with neither. Why some may be missing is On the remote's note.
    for line in _unowned_lines(a.get("unowned") or {}):
        print(line)

    # The steps waiting for the machine's slots (309 R15, 355 R15), each with its kind, weight and
    # step, in the order freed slots go to them, and which wait it is (665 R13); left out with
    # none waiting, which is most of the time.
    if queue := a.get("gate_queue"):
        print(f"\n■ Gate queue: {len(queue)}")
        for i, q in enumerate(queue, 1):
            step = f" {q['step']}" if q.get("step") else ""
            by = f" ({q['urgent_by']})" if q.get("urgent_by") else ""
            said = q.get("said") or CAUSE_WORDS.get(q.get("cause"), CAUSE_WORDS["unknown"])
            print(f"    {i}. {q['change']}  {q['kind']} ({q['weight']}){step}  {q['level']}{by}  "
                  f"{q['dependents']} open changes wait on it  waited {q['waited']}s  "
                  f"{said}")  # fmt: skip

    # The slots live holds take, by kind, and how they were admitted (366 R13), and a newer
    # `claude`'s rule matching (425): left out while nothing holds any and the note is unset,
    # which is most of the time. The last reading's figures end it (449, 464 R10), each only
    # while read: the CPU load over the usable cores, and memory wanted over has, each as a ratio
    # with its parts, then how long ago it was taken (459), so an old reading never reads as
    # current.
    # 468 R14: and while the last reading says pressure and names the largest process outside the
    # factory, with nothing held too, that process and the factory's own share, on a line of its
    # own.
    reading = ((m := a.get("machine")) or {}).get("reading") or {}
    culprit = culprit_line(reading)
    # 602: and while a host's remote last warned, its warning, dated so an old one never reads as
    # current.
    if m and (m["used"] or m.get("rules") or culprit or m.get("remote_warning")):
        kinds = ", ".join(f"{k} {n}" for k, n in m["by_kind"].items())
        by = m["by_admission"]
        r = m.get("reading") or {}
        cpu = ""
        if r.get("load") is not None and r.get("cores") is not None:
            load, cores, stalled = r["load"], r["cores"], ", stalled" if r.get("stalled") else ""
            cpu = f" · cpu {load / cores:.1f}× ({load:.1f} on {cores} cores{stalled})"
        if r.get("mem_wanted") is not None and r.get("mem_has") is not None:
            wanted, has = r["mem_wanted"], r["mem_has"]
            note = ", pressure" if r.get("pressure") else ""
            note = ", critical" if r.get("mem_critical") else note
            cpu += f" · mem {wanted / has:.1f}× ({_gb(wanted)} GB of {_gb(has, True)}{note})"
        # The culprit's line too is dated by it, so an old one never reads as current (468).
        if (cpu or culprit) and (taken := run_records._run_time(r.get("at"))):
            cpu += f" · {_ago(time.time() - taken.timestamp())} ago"
        # 598 R8: the agents' room after the kinds, and the small commands' where it is open, so
        # an agent's `slots full` wait can be checked against it.
        rooms = ""
        if agents := m.get("agents"):
            rooms = f"agents {agents['used']} of {agents['size']}"
            if small := m.get("small"):
                rooms += f", small commands {small['used']} of {small['size']}"
            rooms += "; "
        print(
            f"\n■ Machine: {m['used']} of {m['slots']} slots in use ({kinds}); {rooms}"
            f"slots by measured fit {by['fit']}, by fixed weight {by['weight']}{cpu}"
            if m["used"]
            else f"\n■ Machine{cpu}"
        )
        if culprit:
            print(f"    {culprit}")
        if m.get("rules"):
            print(f"    ⚠  {m['rules']}")
        if warned := m.get("remote_warning"):
            age = time.time() - run_records._run_time(warned["at"]).timestamp()
            print(f"    ⚠  [commands] {warned['remote']} warns: {warned['text']} · {_ago(age)} ago")

    # Left out where releasing isn't set up and nothing has landed: most repos, most of the time.
    rel = a.get("release")
    shims = rel.get("deprecations", {}) if rel else {}
    said = a.get("release_said")
    if rel and (rel["changes"] or not rel["configure"] or any(shims.values()) or said):
        # A release merged and not finished has no tag yet, so what is counted and listed since
        # the last one would be every change that ever landed.
        untagged = said and any(
            u["missing"] for u in rel.get("units", [rel]) if u.get("name") in said["units"]
        )
        changes = [] if untagged else rel["changes"]
        print("\n■ Unreleased" + ("" if untagged else f": {len(changes)}"))
        if said:
            # In place of the next release's line, and of the hint that would tag it by hand (534).
            print(f"    {said['subject']}  → {said['said']}  {said['url'] or ''}".rstrip())
        if "units" in rel:
            _print_units(rel, a, said["units"] if said else [])
        elif said:
            pass
        elif rel["configure"]:
            print("    set release.version_files in .sdlc/config.toml to release them")
        elif rel["missing"]:
            missing = rel["missing"]
            print(f"    no tag {missing['tag']} for the current version: {missing['hint']}")
        elif rel["problems"]:
            for problem in rel["problems"]:
                print(f"    ⚠  {problem}")
        elif rel["nothing"]:
            print(f"    nothing to release since {rel['since']}")
        else:
            due = rel.get("due") or {}
            line = f"    since {rel['since']} → {rel['next']} ({rel['bump']})"
            print(f"{line}  /sdlc:release" if due.get("due") else f"{line}  {_not_due(due, a)}")
        # Warned about, never a problem: an overdue shim mustn't fail every change's gate.
        for kind, state in SHIM_STATES.items():
            for s in shims.get(kind, []):
                print(f"    ⚠  shim {s['name']}{state}: remove in {s['remove_in']} ({s['where']})")
        untouched = [] if untagged else rel.get("untouched") or []
        for c in [c for c in changes if c not in untouched]:
            landed = "" if c["closed"] else "  (landed, not closed)"
            units = f"  {', '.join(c['units'])}" if c.get("units") else ""
            print(f"    {c['id']}  {c['slug']:<28} {c['impact'] or '?'}{units}{landed}")
        if untouched:
            print("    releases nothing:")
        for c in untouched:
            landed = "" if c["closed"] else "  (landed, not closed)"
            print(f"    {c['id']}  {c['slug']:<28} {c['impact'] or '?'}{landed}")

    # Left out with no bug open, as Unreleased is with nothing landed.
    bugs = a.get("bugs")
    if bugs and bugs["open"]:
        counts = ", ".join(f"{k} {n}" for k, n in bugs["by_severity"].items())
        oldest = f", oldest {bugs['oldest_days']}d" if bugs["oldest_days"] is not None else ""
        print(f"\n■ Bugs: {bugs['open']} open ({counts}){oldest}  → /sdlc:bug")

    # Left out when the registers hold nothing to put forward and no seed is in progress, as
    # Unreleased is (678).
    nxt = a.get("next_up")
    if nxt and (
        nxt["items"]
        or nxt["themes"]
        or nxt["done_milestones"]
        or nxt["warnings"]
        or nxt["in_progress"]
    ):
        print(f"\n■ Next up: {len(nxt['items'])}")
        # Where the open entries have got to, as the board's Seeds button counts them (675 R14).
        print(f"    Not started: {nxt['not_started']} · In progress: {nxt['in_progress']}")

        def line(item: dict, indent: str) -> str:
            age = f"{item['age_days']}d" if item["age_days"] is not None else "?"
            # A nits line names its theme in its title already.
            theme = f"[{item['theme']}] " if item["theme"] and item["rule"] != "nits" else ""
            return f"{indent}{item['label']}  {theme}{item['title']}  ({age})  → {item['command']}"

        if a.get("all"):
            for group in nxt["all"]:
                # A theme only waiting or held seeds carry has no line here (675 R15).
                if not group["items"]:
                    continue
                print(f"    {group['theme']}")
                for item in group["items"]:
                    print(line({**item, "theme": None}, "      "))
                if group.get("command"):
                    print(f"      → {group['command']}  (the theme as one change)")
        else:
            # What's ready to build first, then what needs the person's decision, sharing one cap.
            ready = [i for i in nxt["items"] if i.get("group") == "ready"]
            decide = [i for i in nxt["items"] if i.get("group") != "ready"]
            shown = (ready + decide)[:NEXT_SHOWN]
            low = sum(1 for i in decide if i["rule"] == "low")
            print(f"    Ready to build: {len(ready)}")
            for item in shown[: len(ready)]:
                print(line(item, "      "))
            print(f"    Needs a decision: {len(decide)}" + (f" ({low} low)" if low else ""))
            for item in shown[len(ready) :]:
                print(line(item, "      "))
            if len(nxt["items"]) > NEXT_SHOWN:
                print(f"    (+{len(nxt['items']) - NEXT_SHOWN} more: status --all)")
            if nxt["themes"]:
                print("    Themes:")
            for t in nxt["themes"]:
                total = sum(t["counts"].values())
                kinds = ", ".join(
                    f"{n} {k}s" if n > 1 else f"{n} {k}"
                    for k in ("bug", "idea", "nit")
                    if (n := t["counts"].get(k))
                )
                age = f", oldest {t['age_days']}d" if t["age_days"] is not None else ""
                print(f"      {t['theme']}  {total} ({kinds}){age}")
        if nxt["waiting"]:
            print(f"    {nxt['waiting']} waiting on earlier seeds")
        if a.get("all"):
            for w in [w for g in nxt["all"] for w in g["waiting"]]:
                print(f"      {w['id']} {w['title']} — waits on {', '.join(w['waits_on'])}")
        if nxt["building"]:
            print(f"    {len(nxt['building'])} being built")
        if a.get("all"):
            for b in nxt["building"]:
                by = b["change"] or "tagged [building]"
                print(f"      {b['id']} {b['title']} — {by}")
        for m in nxt["done_milestones"]:
            print(f"    {m} has nothing left in its groups: /sdlc:retro decides whether it's done")
        for w in nxt["warnings"]:
            print(f"    ⚠  {w}")

    # The person's open instructions about the queue (434 R8): standing notes the supervisor
    # keeps, never a step waiting on the person, so a section of their own, not Needs you.
    if a.get("instructions") or a.get("instruction_problems"):
        print(f"\n■ Your instructions: {len(a.get('instructions') or [])}")
        for line in a.get("instructions") or []:
            print(instruction_line(line))
        for p in a.get("instruction_problems") or []:
            print(f"    ⚠  {p}")

    # Nudges, not gates: one line each, only when it applies, and nothing runs. Never a problem:
    # `vet --strict` refuses on a problem, and a plugin update mustn't fail every host's.
    if a.get("setup"):
        print(f"\n■ Setup: {a['setup']}")
    if a.get("update"):
        print(f"\n■ Update: {a['update']}")
    if a.get("register_said"):
        print(f"\n■ Register: {a['register_said']}")
    if up := a.get("unpushed"):
        print(f"\n■ Unpushed: {unpushed_line(up)}  /sdlc:publish")
    if nudge := a.get("cases_nudge"):
        print(f"\n■ Skill evals: {nudge}")
    # Not for what a release in flight carries: its own line, under Unreleased, says what is next.
    in_flight = said["units"] if said else []
    rdue = (rel or {}).get("due")
    if rdue and rdue["due"] and None not in in_flight:
        print(f"\n■ Release due: {'; '.join(rdue['why'])}  /sdlc:release")
    dues = [u for u in (rel or {}).get("units") or []
            if (u.get("due") or {}).get("due") and u["name"] not in in_flight]  # fmt: skip
    if dues:
        why = "; ".join(f"{u['name']}: {', '.join(u['due']['why'])}" for u in dues)
        print(f"\n■ Release due: {why}  /sdlc:release")
    due = a.get("retro_due")
    if proposed := a.get("retro_said"):  # in place of due: it is taken, and waits to land (554)
        print(f"\n■ Retro: {proposed['line']}")
    elif due and due["due"]:
        print(f"\n■ Retro due: {'; '.join(due['why'])}  /sdlc:retro")
    if moving := a.get("register_move"):  # a register move in flight (589 R12)
        print(f"\n■ Register move: {moving['line']}")
    if (groom := a.get("groom_due")) and groom["due"]:
        print(f"\n■ Groom due: {groom['why']}  /sdlc:idea --groom")

    print(f"\n■ Problems: {len(a['problems'])}")
    if not a["problems"]:
        print("    none ✅")
    for pr in a["problems"]:
        print(f"    ⚠  {pr['dir']}: {pr['detail']}")

    # A factory change idle at a step its supervisor owes (435 R11): left out with none, which is
    # most of the time, and just above Needs you, since the person may have to take it.
    if stalled := states["stalled"][0]:
        print(f"\n■ Stalled: {len(stalled)}")
        indent = " " * 30
        for rec in stalled:
            for line in _change_lines(rec, a):
                print(line)
            st = rec["stalled"]
            print(
                f"{indent}stalled at {st['step']} for {idle_for(st['since'], a.get('now'))}: "
                f"{st['command']}"
            )

    # Last, so the answer to "what needs me?" is the line the eye ends on: the board's last state.
    recs, closing = states["needs-you"]
    # A landed change's open deploy that isn't running (448 R11, 488 R9) is the person's too: no
    # change, just its line, and a stopped one's kept lines under it, exactly as kept.
    deploys = [d for d in a.get("deploys") or [] if not d.get("running")]
    print(f"\n■ Needs you: {len(recs) + len(closing) + len(deploys)}")
    if not recs and not closing and not deploys:
        print("    nothing")
    for d in deploys:
        print(f"  ⧗ {d['said']}")
        tail = d.get("tail") if isinstance(d.get("tail"), dict) else {}
        for stream in ("stdout", "stderr"):
            if lines := tail.get(stream) or []:
                print(f"      {stream}:")
                for line in lines:
                    print(f"        {line}")
    indent = " " * 30
    for rec in recs + closing:
        lines = _change_lines(rec, a) if rec in recs else [_close_line(rec, a)]
        for line in lines:
            print(line)
        needs = ", ".join(rec.get("needs") or []) or f"stage {rec.get('stage') or '?'}"
        step = decide_step(rec)
        print(f"{indent}needs you: {needs}" + (f"  {step}" if step else ""))
    if tildes and tildes[-1] == "needs-you":
        print(STATUS_TILDE)


def _alive(a: dict, ready: list[dict]) -> list[str]:
    """Every change still open by name: `analyze()`'s open ones and those in `ready` but dropped."""
    return [f"{r['id']}-{r['slug']}" for r in a["open"]] + [
        r["branch"] for r in ready if r["kind"] != "dropped"
    ]


def _stalled_changes(root: Path, home: Path, a: dict, trunk: str | None) -> list[dict]:
    """Each open change in `analyze()`'s order, its `change`, `stage` and `stalled` (435 R11), read
    as the text `status` reads it: no other field of its reading. When it was last touched is read
    only for a run with nothing on it and no owed record (524), the one case that turns on it."""
    stall = _stall_reading(home)
    clock = datetime.now(UTC)
    now = clock.strftime("%Y-%m-%dT%H:%M:%SZ")
    statuses: dict = {}
    out = []
    for rec in a["open"]:
        folder = Path(root, rec["dir"])
        reading = rec | {
            "mode": run_mode(folder),
            "change": f"{rec['id']}-{rec['slug']}",
            "now": now,
        }
        reading |= stall(folder, reading)
        if reading["owed"] is None and reading["live"] is False:
            touched = last_touched(root, rec, trunk, statuses)
            reading["touched_ago"] = None if touched is None else clock.timestamp() - touched
        out.append({"change": reading["change"], "stage": rec["stage"],
                    "stalled": stalled_of(reading)})  # fmt: skip
    return out


@command(
    "status",
    "what's open, at what stage (the default)",
    arg("--all", action="store_true", help="every candidate in Next up, grouped by theme"),
    arg(
        "--json",
        action="store_true",
        help="Next up's ranked items, each seed's standing and the open instructions as JSON",
    ),
)
def cli_status(root: Path, home: Path, args) -> int:
    # One `worktree list`, the same from any checkout, for every reader below (671 R8).
    listed = _checkouts(root)
    a = analyze(root, listed=listed)
    if getattr(args, "json", False):
        # The factory's autopilot reads its candidates here (216 R10): `next_up()`'s items, in
        # rank order, each with its `id`, `group`, `rule`, `label`, `kind` and `theme`. Read-only.
        # Beside them, the direction doc's open goals and milestones, a run's goal (231 R1), and
        # the product doc's open outcome ids, null with no doc: the `serves:` an intent autopilot
        # opens may name (253).
        cfg = load_config(home)[0]
        found = next_up(
            home, cfg, a["holding"], date.fromisoformat(a["today"]), analyzed_ignores(a, root, home)
        )
        product = product_doc(home, cfg)
        outcomes = None if product is None else [
            i["id"] for i in product["items"] if i["status"] == "open"
        ]  # fmt: skip
        # And each seed's standing (294): its state, its `After:` seeds and the changes taking
        # them, which build's seed path and `/sdlc:intent <id>` read.
        # And the person's open instructions about the queue (434 R8).
        closable = ready_to_close(root, listed) + held_by_rebase(home, listed)
        alive = _alive(a, closable)
        lines, _ = instructions(home, cfg["git"]["base"], alive)
        # And each change close is for, and whether its close is unfinished (792 R8).
        ready = [{"change": r["branch"], "kind": r["kind"],
                  "unfinished": close_unfinished(home, r, cfg["git"]["base"])}
                 for r in closable]  # fmt: skip
        # And each open change with its `stalled` (435 R11), `stalled_of()`'s, or null, and the
        # train under way as the text shows it, or null (524).
        print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"],
                                      "seeds": found["seeds"], "startable": found["startable"],
                                      "not_started": found["not_started"],
                                      "in_progress": found["in_progress"],
                                      "drafts": found["drafts"]},
                          "direction": direction_open(home, cfg),
                          "outcomes": outcomes, "instructions": lines,
                          "changes": _stalled_changes(root, home, a, cfg["git"]["base"]),
                          "ready": ready, "train": train_of(home),
                          "deploys": deploys_of(home)}))  # fmt: skip
        return 0
    a["ready"] = ready_to_close(root, listed) + held_by_rebase(home, listed)
    a["deploys"] = deploys_of(home)
    a["factory"] = factory_enabled(home)[0]
    a["train"] = train_of(home)
    a["on_remote"] = remote_changes(home, load_config(home)[0], listed)
    # Unconfigured, status shows only a count, so the intents behind it aren't read.
    cfg = load_config(home)[0]
    a["trunk"] = cfg["git"]["base"]
    # A problem here, not in `analyze()`: every change refuses to start without a base branch,
    # but `vet --strict` refuses on any problem, and a repo whose `main` has no commit yet has
    # none to name.
    if not a["trunk"]:
        detail = trunk_refusal(home, None, cfg["git"]["base_source"])
        a["problems"].append({"dir": "git.base", "detail": detail})
    # And a red CI on its tip, read through the tracker at most once in `CI_EVERY`.
    if ci := ci_reading.ci_problem(
        ci_reading.base_ci(home, cfg, ci_reading.CI_EVERY), cfg["release"]["remote"]
    ):
        a["problems"].append(ci)
    # Here, not in `analyze()`: a stale base is a nudge, and `vet --strict` refuses on any problem.
    for rec in a["open"] + a["ready"]:
        rec["behind"] = behind_trunk(home, f"{rec['id']}-{rec['slug']}", a["trunk"])
    now = datetime.now(UTC).timestamp()
    # The clock every reading below takes as its `now`, and the Stalled lines say a stall from.
    a["now"] = datetime.fromtimestamp(now, UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    # Read once, not per change: each read is a `git show` of the base branch, its text shared
    # with the machine's budget below (671 R9).
    factory_text = _base_factory_text(home, a["trunk"])
    deadline = _park_deadline_at(home, a["trunk"], factory_text)
    loop_idle = _loop_reading(home)
    stall = _stall_reading(home)
    statuses: dict = {}
    for rec in a["open"]:
        touched = last_touched(root, rec, a["trunk"], statuses)
        rec["touched_ago"] = None if touched is None else now - touched
        rec["quiet"] = touched is None or now - touched > QUIET_HOURS * 3600
        # A factory run its supervisor recorded as stopped waits on the person, never quiet.
        rec["stopped"] = (
            run_records.read_stop(Path(root, rec["dir"])) if rec["stage"] == "build" else None
        )
        # The mend its supervisor started on that stop (233), read as the board reads it.
        rec["mending"] = run_records.mending(Path(root, rec["dir"])) if rec["stopped"] else None
        # A builder acting on the person's answer now (638), as the board reads it.
        rec["answering"] = (
            answer_running(home, f"{rec['id']}-{rec['slug']}")
            if rec["stage"] == "build" and not rec["stopped"]
            else None
        )
        # A park the run left at `build` (222 R16), shown under its line and, past its deadline,
        # a need.
        rec["parked"] = (
            run_records.park(Path(root, rec["dir"]), deadline) if rec["stage"] == "build" else None
        )
        # A gate run by hand (`gate`) says whether the build as it stands is green; a factory
        # run's gate is its own while it builds, and at `test` the hand gate clears a `gate` reason.
        folder = Path(root, rec["dir"])
        hand = not (folder / "runs").is_dir() or rec["stage"] == "test"
        rec["gate"] = hand_gate(folder, home, a["trunk"]) if hand else None
        # What it needs from the person, by the rules the board reads (`needs_of()`); a factory
        # run's decision and ledger only where it ran, and nothing but the two answers kept.
        # The records ledger vouches for what the build was sent and a patch round (456 R4).
        where = _ledger_dir(home)
        ledger = where / run_records.RECORDS_LEDGER if where else None
        seen = (
            run_records.reading(folder, ledger) if (folder / "runs").is_dir() else {"problems": []}
        )
        reading = rec | seen | {
            "problems": rec["errors"] + seen["problems"],
            "spec_filled": "spec.md" in rec["artifacts"] and "spec.md" not in rec["unfilled"],
            # A landing stopped before its commit; one stopped after is in the ready list.
            "land_stop": run_records.read_land_stop(folder) if rec["stage"] == "test" else None,
            "mode": run_mode(folder),
            "change": f"{rec['id']}-{rec['slug']}",
            "now": a["now"],
        }  # fmt: skip
        # A landing in flight, and a record that won't read, as the board reads them.
        reading["in_flight"], problem = run_records.landing(folder, rec["stage"])
        reading["problems"] += [problem] if problem else []
        # A train landing whose loop isn't running (401), as the board reads it.
        reading["loop_idle"] = loop_idle(folder, rec["stage"])
        # A step its supervisor owes, with nothing running on it (435), as the board reads it.
        reading |= stall(folder, reading)
        rec["stalled"] = reading["stalled"] = stalled_of(reading)
        # A ship by hand under way (245), read as the board reads it.
        rec["shipping"] = reading["shipping"] = shipping_of(
            home, reading["change"], rec["stage"], now
        )
        rec["needs"], rec["answered"] = needs_of(reading), answered(reading)
        rec["mend_running"] = mend_running(reading)
        # Its board column, by the one rule: how far a change built by hand has got, too.
        reading["needs"] = rec["needs"]
        reading["seen"] = seen_stage(reading, folder, home, a["trunk"])
        rec["column"] = column(reading)
    proposed = proposals(home)
    # What GitHub says of each now (536), asked at most once in `pr_reading.PR_EVERY`.
    shipped = [rec["branch"] for rec in a["ready"] if rec["kind"] == "shipped"]
    said_now = pr_reading.for_status(home, cfg, shipped)
    listing = said_now.get(pr_reading.LISTING)
    a["remote_proposals"], a["remote_note"] = remote_proposals(root, cfg, listing)
    # And the open pull requests no change owns (784), from the same listing.
    owned = owned_changes(root, a["remote_proposals"], listed)
    a["unowned"] = unowned_proposals(listing, owned)
    for rec in a["ready"]:
        # One waiting on its pull request (527), from close's record and that reading.
        name = rec["branch"]
        entry = proposed.get(name) if rec["kind"] == "shipped" else None
        rec["proposal"] = proposal_said(name, entry, rec.get("behind"), said_now.get(name))
        rec["unfinished"] = close_unfinished(home, rec, a["trunk"])
        folder = work_dir(Path(rec["worktree"])) / rec["branch"]
        # A shipped change a stopped train put back lands again through the factory (487).
        rec["put_back"] = rec["kind"] == "shipped" and put_back(home, rec["branch"], a["trunk"])
        # And whether a patch round runs on it (519), read as the board reads it: with no records
        # ledger, none; and whether a done one is in its landing commit (846 R7).
        where = _ledger_dir(home) if rec["put_back"] else None
        ledger = where / run_records.RECORDS_LEDGER if where else None
        rec["patch"] = where and run_records.patch_reading(folder, ledger)
        patch = rec["patch"] or {}
        amended = patch.get("state") == "done" and run_records.round_amended(
            folder, patch["round"], ledger
        )
        # A shipped change whose landing stopped waits on the person, as on the board. At
        # `shipped`, `needs_of()` reads only `problems`, `land_stop`, `loop_idle` (with `id`) and
        # what `land_fix()` reads: a field it comes to read there must be added to this `reading`.
        reading = {
            "stage": rec["kind"],
            "id": rec["id"],
            "problems": [],
            "land_stop": run_records.read_land_stop(folder),
            "loop_idle": loop_idle(folder, rec["kind"]),
            "in_flight": run_records.landing(folder, rec["kind"])[0],
            "put_back": rec["put_back"],
            "patch": rec["patch"],
            "patch_amended": amended,
        }
        rec["needs"] = needs_of(reading)
        rec["column"] = column(reading | {"needs": rec["needs"], "mode": None})
    # What each open change waits on to land (291), by the one rule the board reads too, and
    # whether a hold recorded it.
    alive = _alive(a, a["ready"])
    for rec in a["open"]:
        rec["waits_on"] = waiting_on(rec, alive)
        holding = rec["stage"] in ("plan", "design")
        rec["held"] = run_records.held(Path(root, rec["dir"])) if holding else None
        rec["held_approves"] = (
            run_records.held_approves(Path(root, rec["dir"])) if rec["held"] else None
        )
    a["all"] = getattr(args, "all", False)
    open_ids = [f"{r['id']}-{r['slug']}" for r in a["open"]]
    versioned = bool(cfg["release"]["version_files"]) or bool(named_units(cfg))
    a["release"] = unreleased(home, cfg, open_ids, read=versioned)
    a["release_said"] = release_said(home, a["trunk"])
    rel_cfg = cfg["release"]
    a["release_due_after"] = (rel_cfg["due_after_changes"], rel_cfg["due_after_days"])
    a["retro_due"] = retro_due(home, cfg)
    a["retro_said"] = record_said(home, a["trunk"], "retro")
    a["register_move"] = record_said(home, a["trunk"], "register")
    # From history alone, never the seeds' text against the code (591 R8, R9).
    a["groom_due"] = groom_due(home, cfg)
    a["unpushed"] = _nudge(home, cfg)
    a["cases_nudge"] = cases_nudge(_cases_report(home, None))
    # Here, not in `analyze()`: `vet` never reads the registers for what comes next.
    a["next_up"] = next_up(
        home, cfg, a["holding"], date.fromisoformat(a["today"]), analyzed_ignores(a, root, home)
    )
    words = severities(home, cfg)
    # As Next up holds its seed: a fix that has shipped is being built until close retires it.
    fixing = {f for r in a["holding"] for f in r.get("fixes") or []}
    bugs = [b for b in bug_entries(home, words)[0] if b["id"] not in fixing]
    a["bugs"] = bugs_summary(bugs, words, date.fromisoformat(a["today"]))
    a["setup"] = setup_nudge(root)
    a["update"] = updates.update_nudge(root)
    a["gate_queue"] = gate_queue(home)
    a["machine"] = machine_use(home, cfg["git"]["base"], factory_text)
    a["instructions"], a["instruction_problems"] = instructions(home, a["trunk"], alive)
    # How old the copy of the register on GitHub issues is, when GitHub couldn't be read (558).
    a["register_said"] = (
        register_github.status_line(home) if register_of(home) is register_github else None
    )
    print_status(a)
    return 0


@command(
    "vet",
    "vet the change folders against each one's tier and stage",
    arg("--strict", action="store_true", help="exit 1 if any problem is found"),
)
def cli_vet(root: Path, home: Path, args) -> int:
    a = analyze(root)
    print(f"■ Problems: {len(a['problems'])}")
    for pr in a["problems"]:
        print(f"    ⚠  {pr['dir']}: {pr['detail']}")
    if not a["problems"]:
        print("    none ✅")
    return 1 if (args.strict and a["problems"]) else 0


def main() -> int:
    _utf8_streams()
    ap = _parser(
        "Track the change artifacts under .sdlc/work/ (see the repo's process doc).", False
    )
    # Before parsing: the change's own script may take a flag this copy doesn't know.
    root = repo_root() if len(sys.argv) > 1 and sys.argv[1] in OWN_SCRIPT_CMDS else None
    if root is not None and (own := _own_script(root)):
        code = _run_own(own, sys.argv[1:])
        if code is not None:
            return code
    args = ap.parse_args()
    root = root or repo_root()
    # State, the lock and the worktree list belong to the main checkout; change folders are found
    # from here in every checkout (`change_dirs`). `config` reads this checkout's .sdlc/, which a
    # change's branch may be editing.
    home = main_root(root)
    run = COMMANDS[args.cmd].run if args.cmd else cli_status
    try:
        return run(root, home, args)
    except UsageError as e:
        ap.error(str(e))


if __name__ == "__main__":
    raise SystemExit(main())
