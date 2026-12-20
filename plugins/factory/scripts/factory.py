#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""factory — the mechanical half of the optional sdlc-factory layer.

The factory's skills hand a change's spec, plan, build and review to agents, inside the change
loop the `sdlc` plugin runs. This script does what must not be left to a model's reading: which
change a session is in and whether its stage lets a step start, where `HEAD` was when a run began,
what verdict each review file holds (`opening()`), which step the loop takes next, and the one
frontmatter line a step moves.

It never imports `sdlc.py`. Installed from the marketplace, each plugin is cached on its own, so
it reads the change folder itself, the same way: frontmatter by line, edited by line, never
round-tripped (`sdlc.py`'s `stamp_shipped` rule). For `fresh`, `upgrade` and landing alone it runs
the `sdlc.py` of its own version, beside it (`sdlc_path()`), so ship, base, resolve, upgrade and
close keep one implementation.

    uv run --script factory.py config
    uv run --script factory.py start 008 --for build
    uv run --script factory.py seed 2026-12-04-34
    uv run --script factory.py start 2026-12-04-34 --for build
    uv run --script factory.py open-seed 2026-12-04-34
    uv run --script factory.py fresh 008
    uv run --script factory.py decisions 008
    uv run --script factory.py ask 008 --answered D2,D3
    uv run --script factory.py verdicts 008 --head 1a2b3c4 --record
    uv run --script factory.py gate 008
    uv run --script factory.py check 008
    uv run --script factory.py carry 008
    uv run --script factory.py stage 008 test
    uv run --script factory.py write-spec 008
    uv run --script factory.py upgrade 008
    uv run --script factory.py agent 008 --task review --role code
    uv run --script factory.py ready
    uv run --script factory.py land-check
    uv run --script factory.py train --begin 008 009 --by auto
    uv run --script factory.py train
    uv run --script factory.py train --run
    uv run --script factory.py train --cancel
    uv run --script factory.py land 008 --by auto
    uv run --script factory.py resolve 009 --onto <commit>
    uv run --script factory.py train --eject 009
    uv run --script factory.py land 008 --close

Every command prints JSON and writes only where its name says: `decisions` to `decisions.md`,
`carry` to `notes.md`, `stage` to `intent.md`, `write-spec` the approved draft to `spec.md`,
`upgrade` its record to `build/round-<P>.upgraded.md` (and, through `sdlc.py upgrade`, the tier and
stage to `intent.md` and the scaffolds a Tier 2 owes),
`gate` its attempt to `build/round-<N>.gate.md` (with its `Seconds:` and its slot wait, `Waited:`),
`verdicts --record` a stop to `runs/stopped.md` (or removes it once the run is clear) and the step
it read, with since when and its depth (`DEPTH:`), to `runs/step.md`, which `agent --task mend`
writes as it starts (`_record_mend()`),
`agent` the reply an agent session returned (a spec draft to `runs/spec-draft.md` and its
questions to `runs/spec-questions.md`, never to `spec.md`), and its id and figures under `runs/`.
A seed's commands write only its private folder, `.sdlc/reports/seeds/<id>/`, before the yes:
`seed` its `entry.md` (`--discard` removes the folder), `agent <id> --task spec` the scaffold
`spec.md` and the spec-writer's run under `runs/`, and `start <id> --for build` the hashes of what
it showed, `shown`; after the yes, `open-seed` runs `sdlc.py new` and `sync`, writes the change's
`intent.md` and `runs/spec-draft.md`, moves the run's records into its folder and removes the
seed's (261).
The landing's commands (`land`, `land --close`, `resolve`, `gate --land`, `agent` on a landing
task, `train --eject` and `--stop`, and `land-verdicts --record` on a stop) each write the step
they take to `runs/land-step.md` (`_record_land()`), for the board's landing track; `land --close`
and `--eject` write the change's place in its train to `runs/land-train.md`.
Nothing is written outside the change's folder, and nothing under `.git/`, but by the landing and
`fresh`: `land` commits the change's own branch, the train (`train`, `resolve --onto`, `land
--close`) rebases it, puts it back (`--eject`, `--stop`) and keeps its state in
`sdlc-factory-train.json` in the git common dir, and `sdlc.py close` lands it; `train --run`
takes the train's steps itself through those same commands, holding a lock on
`sdlc-factory-train-run.lock` in the git common dir while it runs, and `train --cancel` writes
`sdlc-factory-train.cancel` beside it, which the loop removes; `fresh`, before a
run, moves the change's own branch onto the base through `sdlc.py base` and `resolve`, and
commits nothing that stays. `gate` also holds a lock on a slot file,
`sdlc-factory-gate-<k>.lock` in the git common dir, made once and never written, and so does
`check`, an agent's full run of the same command, which writes nothing; `sdlc.py gate`,
the gate run by hand, takes the same lock files while this plugin is enabled. A command about
one change runs in its worktree, found from the main checkout when the supervisor runs there
(`change_root()`).

**Decisions that are a person's.** An agent that reaches a call it shouldn't make (a trade-off, a
policy, scope) raises a `- DECISION: [blocking] ...` or `- DECISION: [default] ...` line in its
reply. `decisions` gathers them into `decisions.md`; `verdicts` says `decide` while a blocking one
is unanswered, and the session running the build, the only one that can talk to the person, asks
them. A default one lets the run go on, recorded as assumed until the person confirms it. Each
can continue its question in lines indented under it, folded into its ledger line, and carry its
alternatives, indented `- OPTION:` lines and a `- WHY:` after them, which `decisions` files under
that line. It may give why it asks inside the brackets, `[blocking: spec]` (`QUESTION_REASONS`,
any other word `other`), filed once, with its line, as an indented `- REASON:` line after the
alternatives: for the retrospective alone, read by no stop, hold or signal (442). The approver
weighs every open default: one it settles from the spec, the code or a round
(`- SETTLED: D<n>: <reason>`) `decisions` ticks `→ settled by the approver:`, its own mark and
never the person's; one it carries to the landing (`- CONFIRM: D<n>: <reason>`)
stays open, for the landing's yes to confirm, and lets the decision be READY, unless the diff
touches a sensitive path or the change `closes:` an issue (`no_confirm_why()`); one it escalates
stays open, and the change with it. A READY resting on an open default it may not carry is a stop
the approver mends once (`run_state.uncarried()`). `ask`, read-only, lists what is
left for the person at `stage: test`, for `/sdlc-factory:decide`, and given the ids answered says
what the change needs next.

**An upgrade to Tier 2.** A Tier 1 change found bigger than its Approach is upgraded only by the
person's answer to a blocking decision, one that starts `upgrade to Tier 2`: `verdicts` names
`upgrade`, then `spec` until the approved spec moves the change to `stage: build`, then `build` at
round P, the upgraded run's first, which resumes the builder. Once only, and never back.
"""

from __future__ import annotations

import argparse
import fnmatch
import functools
import getpass
import hashlib
import importlib.util
import json
import ntpath
import os
import posixpath
import re
import shlex
import shutil
import socket
import stat
import subprocess
import sys
import tempfile
import threading
import time
import tomllib
import uuid
from collections.abc import Iterator
from contextlib import ExitStack, contextmanager, nullcontext, redirect_stderr, suppress
from datetime import UTC, date, datetime
from pathlib import Path, PurePosixPath, PureWindowsPath
from string import Template
from typing import BinaryIO
from urllib.parse import urlparse


class _Names:
    """This module's own names, read when evidence.py, landing.py, run_state.py, autopilot.py,
    parking.py or holding.py uses them, so a test's stand-in reaches it. The factory's own, as
    `sdlc.py`'s is its: the factory never imports `sdlc.py`."""

    def __init__(self, names: dict) -> None:
        self.__dict__ = names


def _load_evidence():
    """`evidence.py`, beside this file: the evidence check (292), its docstring the rules, kept
    apart so a change to it needn't reopen this whole file. Loaded by path, never imported, and
    bound to a live view of this module's globals as `factory`. Loaded here, before any other
    name, since this module reads its words while it loads (`MEND_MARKERS`); it reads nothing of
    this module's while it loads, so the names defined below reach it by the time it runs."""
    spec = importlib.util.spec_from_file_location(
        "factory_evidence", Path(__file__).resolve().parent / "evidence.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.factory = _Names(globals())
    return mod


evidence = _load_evidence()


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
    "config", "start", "seed", "open-seed", "fresh", "verdicts", "decisions", "ask", "carry",
    "defuse", "snapshot", "gate", "check", "park", "shots", "write-spec", "stage", "hold",
    "urgent", "restart", "upgrade", "move", "precheck",
    "agent", "sdlc-path", "land-check", "land", "resolve", "train", "land-verdicts", "accept",
    "cases", "ready", "sweep", "escapes", "report-dir", "score", "slice", "answer",
    "autopilot",
)  # fmt: skip


# The change-folder names `sdlc.py` gives: three digits at least, then the slug.
DIR_RE = re.compile(r"^(\d{3,})-([a-z0-9][a-z0-9-]*)$")
# A conflict marker as git writes it, a whole line: never a run of the signs quoted mid-line, as
# a check like this one, or a register naming it, holds. A copy of `sdlc.py`'s, pinned by a test.
CONFLICT_MARKER_RE = re.compile(r"^(?:<{7} |={7}$|>{7} )", re.M)
# Every role a model can be set for, and the reviewers a repo can choose among.
ROLES = (
    "spec-writer", "builder", "code", "security", "test", "behaviour", "ui", "ux", "docs",
    "arbiter", "approver", "resolver",
)  # fmt: skip
REVIEWERS = ("code", "security", "test", "behaviour", "ui", "ux", "docs")
# The reviewers that look at the page a change shows, from `factory.py shots`: never chosen in
# `reviewers`, they join a round once the base branch's `[ui]` is complete and the diff touches its
# `paths`, at either depth, and never make a run's depth full.
UI_REVIEWERS = ("ui", "ux")
# The reviewers never chosen in `reviewers`, each joining a round on its own at either depth and
# never making a run's depth full: the UI ones (`ui_review()`), and the docs reviewer
# (`docs_review()`), on a diff that could make a doc false.
JOINING = (*UI_REVIEWERS, "docs")
# `reviewers` and `rounds` are the full depth; `light` the one a diff touching no path in the
# base branch's `[review] sensitive` gets, once a host lists any.
DEFAULTS: dict = {
    "reviewers": ["code", "security", "test", "behaviour"],
    "rounds": 3,
    "light": {"reviewers": ["code"], "rounds": 2},
    "models": {},
    # Each session's effort by role and case (454), the base branch's alone (`_effort()`), over
    # `EFFORT_DEFAULTS`.
    "effort": {},
    "mode": "auto",
    # `probe`: the host's command `land-check` runs for each change from the base branch's tree
    # (365), unset by default.
    "land": {"auto": True, "batch": 5, "moves": 3, "behind": 20, "probe": None},
    # A repo's front end: the dev server to start (`{port}`), where it answers, the pages to shoot,
    # the paths that count as UI, the screenshot command (`{url}`, `{width}`, `{height}`, `{out}`),
    # the window sizes, how long the server gets to answer, and the data it serves: a path in the
    # checkout, copied afresh for each shot and passed as `{fixture}`. Unset, no UI review runs.
    "ui": {
        "serve": None, "url": "http://127.0.0.1:{port}", "pages": ["/"], "paths": [],
        "shoot": None, "widths": [[1280, 800], [390, 844]], "timeout": 60, "fixture": None,
    },
    # Autopilot's table (216), read from the base branch alone by `autopilot.autopilot_config()`.
    "autopilot": {},
    # The machine's budget (355), the base branch's alone (`_machine()`): `slots`, the pool every
    # heavy step takes its weight from (`step_weight()`). Unset, the usable cores.
    "machine": {"slots": None},
    # A host resource the check waits on (222), the base branch's alone (`parking._park()`): the
    # exit code meaning "busy", opt-in with no default; how many minutes a park may last; and how
    # many minutes to wait before asking again when the host names no `SDLC-BUSY-UNTIL`.
    "park": {"exit": None, "deadline": 60, "retry": 5},
    # What an evidence record never holds beyond a credential (354), the base branch's alone
    # (`_evidence()`): regular expressions a host's own content check refuses, each match written
    # as `evidence.REDACTED` (`evidence_redact()`). Unset, only the credential shapes are.
    "evidence": {"redact": []},
    # A patch round's review (456 R13), the base branch's alone (`_patch_cfg()`): reviewed past
    # this many lines added and removed, 0 for every round.
    "patch": {"review_lines": 200},
}  # fmt: skip
# A top-level key of `factory.toml` the factory no longer reads (475): what replaces it. A host
# still setting one is told, once, by `config` (`_removed_warnings()`), never as an unknown key;
# core's `FACTORY_KEYS` holds each too, for setup's drift, pinned by `tests/test_machine.py`.
REMOVED_KEYS = {
    "gate_jobs": {"now": "[machine] slots"},
}  # fmt: skip
MAX_ROUNDS = 5
# The permission modes `claude -p` takes, for the agent sessions the supervisor starts: none of
# them can answer a prompt, so the mode is chosen before the run, and named at its gate.
MODES = ("acceptEdits", "auto", "bypassPermissions", "manual", "dontAsk", "plan")
# The model each role runs on unless `factory.models` sets one: what builds, decides or looks for
# exploits on the strongest; the other reviewers (`SCALED`) on `sonnet` at either depth and tier,
# since a light round on `haiku` passed what its landing then kept (README, *Why these defaults*);
# the resolver on `sonnet`, since merging two finished changes is narrower work than building one,
# and the gate and the landing review read what it merged.
# The supervisor is the person's own session, never set here.
FIXED_MODELS = {
    "spec-writer": "opus", "builder": "opus", "security": "opus", "arbiter": "sonnet",
    "approver": "opus", "resolver": "sonnet",
}  # fmt: skip
SCALED = ("code", "test", "behaviour", "ui", "ux", "docs")
# Each session's effort (454): what `claude --effort` takes, and `default`, which passes no flag,
# for a host whose model takes none. The keys of `[effort]`: every role, autopilot's two, and two
# cases `effort_for()` decides, the builder of a Tier 2 touching `[review] sensitive` and any
# session on Fable. Depth where misses cost most, the model's own medium elsewhere, never `max`
# unless a host sets it.
EFFORT_LEVELS = ("low", "medium", "high", "xhigh", "max", "default")
EFFORT_KEYS = (*ROLES, "autopilot-planner", "intent-writer", "sensitive-builder", "fable")
EFFORT_DEFAULTS = {
    key: "high" if key in ("spec-writer", "security", "sensitive-builder", "fable") else "medium"
    for key in EFFORT_KEYS
}
# Fable (454): only the builder runs on it by the person's word, a new session alone; what the
# question says it spends.
FABLE = "fable"
FABLE_ROLES = ("builder",)
FABLE_SPEND = (
    "Fable draws on your plan's Fable share, then on usage credits, which a headless session "
    "spends without asking"
)
# The stages a factory step moves a change between. `shipped` stays `sdlc ship`'s alone.
STAGES = ("plan", "design", "build", "test")
# What each step may start from. A build left at `stage: build` by a run that stopped resumes; a
# Tier 2 at `plan` starts with the spec-writer's draft, shown before the run's one gate.
STARTS = {
    "spec": {(2, "plan")},
    "build": {(2, "plan"), (2, "design"), (2, "build"), (1, "plan"), (1, "build")},
}
# First lines the loop reads, and each required change a reviewer lists below its verdict.
VERDICT_RE = re.compile(r"^VERDICT: (PASS|CHANGES)\s*$")
# The approver's answer on a `checks.md` changed since the person's yes (`--task land-checks`).
CHECKS_RE = re.compile(r"^CHECKS: (HARMLESS|ESCALATE)\s*$")
DECISION_RE = re.compile(r"^DECISION: (READY|ESCALATE)\s*$")
CHANGE_RE = re.compile(r"^\s*- CHANGE:\s*(.+?)\s*$")
# A problem in code the change didn't touch: filed for later, never reworked.
PREEXISTING_RE = re.compile(r"^\s*- PREEXISTING:\s*(.+?)\s*$")
# A reviewer's nit, under its `## Notes`: recorded in findings.md, never verified or reworked.
# (`NIT_RE` is the register's `[nit]` heading.)
FINDING_NIT_RE = re.compile(r"^\s*- NIT:\s*(.+?)\s*$")
# A nit's weights, which its reviewer writes at its end by the process doc's rubric: `{<theme>
# <cost> <value>}`, one word each. Read off the nit's text; a nit without them, or with a word the
# rubric doesn't have, keeps its text whole and is never weighed. `NIT_COSTS` and `NIT_VALUES` are
# what a filed `[nit]` may hold, copies of `sdlc.py`'s, pinned by a test: `L` cost is an idea and
# `high` value is never a nit, so neither is filed.
NIT_WEIGHT_RE = re.compile(r"^(.*?)\s*\{([a-z][a-z0-9-]*)\s+(S|M|L)\s+(high|med|low)\}$")
NIT_COSTS = ("S", "M")
NIT_VALUES = ("med", "low")
# The pass a finding opens with, `[context] docs/a.md:3: …`: one of the four `sdlc.py` counts
# (`FINDING_PASSES`). Without one, or with another word, its role's pass (`ROLE_PASS`, else
# correctness), and an unknown tag stays in the text.
PASSES = ("correctness", "contract", "cost", "context")
PASS_TAG_RE = re.compile(r"^\[([a-z]+)\]\s*(.*)$")
ROLE_PASS = {"security": "contract", "docs": "context"}
# The arbiter's answer to each `CHANGE:` of a round, in `reviews/round-<N>/verified.md`: kept for
# the builder, or dropped with why (after the last ` — `).
VERIFIED = "verified.md"
KEPT_RE = re.compile(r"^\s*- KEPT:\s*([a-z]+):\s*(.+?)\s*$")
# A builder report's requirement no test the repo can run could show, `<requirement>: <why>`: once
# its round is reviewed and verified, the run goes to the approver, never to another rework. An
# empty answer (`none`, `n/a`, any case, a period or not) is no requirement, so it never matches.
UNTESTABLE_RE = re.compile(r"^\s*- UNTESTABLE:\s*(?!\s*(?i:none|n/?a)\.?\s*$)(.+?)\s*$")
# A builder report's step for a person at the landing, `<what, who runs it>` (250): it sends the
# run nowhere, and the landing shows it for the person to run or confirm (`person_steps()`). An
# empty answer is no step, as for `UNTESTABLE_RE`.
PERSON_RE = re.compile(r"^\s*- PERSON:\s*(?!\s*(?i:none|n/?a)\.?\s*$)(.+?)\s*$")
# A person's step the slow gate needs done first (448 R15): `[before build]` right after
# `- PERSON:`, any case, any run of spaces inside, in one pair of backticks or none. Filed as a
# blocking ledger line, `BEFORE_BUILD_TEXT` and the step, that autopilot never answers (R16, R17).
BEFORE_BUILD_RE = re.compile(r"^`?\[\s*before\s+build\s*\]`?\s*", re.I)
BEFORE_BUILD_TEXT = "Before the slow gate: "
# The options `decisions` files a before-build line with (448 R16), and their words: a line
# answered one of them, trimmed and any case, asks the build for nothing (483).
BEFORE_BUILD_OPTIONS = (
    ("done", "you did it: the build goes on to its slow gate"),
    ("not needed", "the slow gate doesn't need it: the build goes on"),
)
BEFORE_BUILD_ANSWERS = tuple(option for option, _ in BEFORE_BUILD_OPTIONS)
# The person's answers that take a before-build step off the landing's list (R18).
BEFORE_BUILD_SETTLED_RE = re.compile(r"^\s*(done|not needed)\b", re.I)
DROPPED_RE = re.compile(r"^\s*- DROPPED:\s*([a-z]+):\s*(.+?)\s*$")
DROP_WHY = " — "
# An answer may open with its change's id, `C<n>`, as the arbitrate prompt numbers them
# (`asked_changes()`), then say the change in its own words.
ID_RE = re.compile(r"^C(\d+):\s*(.*)$")
# What an approver must write when the rounds ran out with changes still kept.
RECONSIDER = "## Reconsider the approach"
# The text that opens the line a `RECONSIDER` section is filed as (`reconsider_look()`): a blocking
# line since 465 R9, a look line on a ledger from before.
RECONSIDER_LOOK = "reconsider the approach"
# An escalated change sent back to the factory: its `decision.md` kept as `decision-<n>.md`, and
# `build/round-<R>.restart.md`, written by `restart` beside the gate files, marking round R as the
# new run's first. Its first line names the archive; `WORDS:` the person's own words, when they gave
# any, as a ticked `R<k> (person, restart)` line in `decisions.md`, which the ledger reads past.
RESTART_RE = re.compile(r"^RESTART: (decision-(\d+)\.md)\s*$")
WORDS_RE = re.compile(r"^WORDS: (R\d+)\s*$")
RESTART_WORDS_RE = re.compile(r"^- \[x\] (R\d+) \(person, restart\): (.+?)\s*$")
ARCHIVE_RE = re.compile(r"^decision-(\d+)\.md$")
# A Tier 1 change upgraded to Tier 2 during its run, on the person's answer to a blocking decision,
# which starts `upgrade to Tier 2` in any case: `upgrade` writes `build/round-<P>.upgraded.md`
# beside the gate files, naming that decision, then has `sdlc.py upgrade` set the tier. Round P is
# the upgraded run's first, as a restart's round is. `sdlc.py` keeps a copy of the file's pattern.
UPGRADED_RE = re.compile(r"^UPGRADED: (D\d+)\s*$")
UPGRADED_FILE_RE = re.compile(r"^round-(\d+)\.upgraded\.md$")
UPGRADE_ANSWER_RE = re.compile(r"^upgrade to tier 2\b", re.I)
# A Tier 2 requirement moved to the spec's Verification (241), on the person's answer to the
# builder's round-1 blocking decision, which starts `move R<n> to Verification` in any case:
# `move` edits `spec.md` (`move_spec()`), and the spec itself is the record of it.
MOVE_ANSWER_RE = re.compile(r"^move (R\d+) to verification\b", re.I)
# A requirement added to a Tier 2 spec (378 R11), on the person's answer to a blocking decision,
# which starts `add a requirement:` in any case, its words after it, read before any ` @ <version>`:
# `amend` adds one numbered item to `## Requirements` (`amend_spec()`), marked `(added by D<n>)`,
# and the spec itself is the record of it.
AMEND_ANSWER_RE = re.compile(r"^add a requirement:\s*(\S.*?)\s*$", re.I)
# A requirement's first line in `## Requirements`: a list marker and `**` may come before `R<n>.`.
REQ_ITEM_RE = re.compile(r"^(\s*(?:\d+\.\s+|[-*]\s+)?(\*\*)?(R\d+)\.(?(2)\*\*)?)\s*(.*)$")
# A line that starts another item, any list marker or a requirement's id, ending the one before.
ITEM_START_RE = re.compile(r"^\s*(?:\d+\.\s|[-*]\s|(?:\*\*)?R\d+\.)")
# A Markdown heading of any level, which ends an item too.
HEADING_LINE_RE = re.compile(r"^ {0,3}#{1,6}(?:\s|$)")
# Any requirement's id at the start of a line, in whatever shape a spec-writer wrote it (`R<n>.`,
# `**R<n>**`, `R<n>:`, `- R<n> (…)`), for `amend_spec()`'s count alone (bug 2026-12-19-19).
REQ_ID_RE = re.compile(r"^\s*(?:\d+\.\s+|[-*]\s+)?(?:\*\*)?R(\d+)(?=[.:)*\s]|$)")
MOVED = "Moved to Verification by D"
MOVED_LINE_RE = re.compile(r"^- R\d+ \(moved by D\d+\), ")
# The gate, the base branch's `[commands] check`, which this script runs on each build before any
# reviewer, into `build/round-<N>.gate.md`: its first line the latest attempt's verdict, then one
# `## Attempt <k>` section each. A red gate sends the builder back at most `GATE_FIXES` times a
# round; one more red is a stop. A fix never counts as a round, which stays a reviewed one.
GATE_TIMEOUT = 30 * 60
# How long a timed-out host command's output is waited for once its process group is killed
# (458), as `sdlc.py`'s, pinned by a test.
CASE_KILL_GRACE = 2
# The longest a gate or `check` waits for a slot before giving up (222 R12): a gate past it parks
# on the slot, a check exits 1. Two gates' worth, so a wait behind one full gate never parks.
SLOT_WAIT = 2 * GATE_TIMEOUT
GATE_FIXES = 2
# What a build round's `[commands] round_check` is told (321): the changed paths, one a line, and
# the merge base. `child_env()` strips both, so only a round check is ever given them.
ROUND_ENV = ("SDLC_CHANGED", "SDLC_FORK")
# The most bytes of joined paths a round check is told; past it, the round runs `check`.
CHANGED_MAX = 16384
# A round check's attempt says so on the line after `Command:`, as does a landing's run of the
# base branch's `land_rest` (484 R4); an attempt without it is full.
SCOPE_RE = re.compile(r"^Scope: (round|land_rest)\s*$")
# What a build or patch round's attempt ran on (484 R1): `worktree_tree()` of the checkout, taken
# in the slot before the check ran, and, for a round-scope attempt, the sha256 of the exact
# `SDLC_CHANGED` it was told. A landing may reuse the attempt on a tree that matches
# (`landing.reusable_gate()`). A landing's attempt that stands on one names it on `Reused:`.
WORKTREE_RE = re.compile(r"^Worktree: ([0-9a-f]+)\s*$")
# How many paths outside the change folders were untracked when it ran (484): a check reading
# git's index (`git ls-files`) saw none of them, and sees them once `land` commits them, so a
# landing never stands on such an attempt (217 R2). No line is none.
UNTRACKED_RE = re.compile(r"^Untracked: (\d+)\s*$")
CHANGED_RE = re.compile(r"^Changed: ([0-9a-f]{64})\s*$")
REUSED_LINE_RE = re.compile(r"^Reused: (.+?)\s*$")
# The most paths an answer's round may change and still be reviewed narrowed (`answer_round()`):
# past it, the round's reviewers are the run's whole list again.
ANSWER_DELTA_PATHS = 5
GATE_TAIL = 80
# What the recorded output says in place of the main checkout's root, the home directory, the temp
# directory and, inside a path one of those begins, the login name (pytest's `pytest-of-<login>`):
# the record is committed with the change, and a machine's layout never reaches its history.
CLONE_MARK = "<path-to-clone>"
HOME_MARK = "<home>"
TMP_MARK = "<tmp>"
USER_MARK = "<user>"
ATTEMPT_VERDICT_RE = re.compile(r"^Verdict: (PASS|FAIL)\s*$")
BUILD_RE = re.compile(r"^Build: ([0-9a-f]+)\s*$")
# How long an attempt ran, which the board reads from a closed change's history for its estimates.
SECONDS_RE = re.compile(r"^Seconds: (\d+(?:\.\d+)?)\s*$")
# How long it waited for its slots first (`machine_slots()`'s `waited`, 0.0 for none), for the
# retrospective's gate figures: an attempt from before the line has no wait, never 0.
WAITED_RE = re.compile(r"^Waited: (\d+(?:\.\d+)?)\s*$")
# The heading the gate's output tail follows, each of its lines indented by four spaces.
TAIL_RE = re.compile(r"^Last \d+ lines of its output:\s*$")
# A decision an agent can't make: a person's call. `blocking` stops the run until they answer;
# `default` goes ahead on the agent's stated default, recorded as assumed until they confirm it.
# Its reason, why it asks (442), is optional inside the brackets, `[blocking: spec]`: group 2, the
# text before any `]`, so no shape of reason loses the question, which is group 3.
RAISED_RE = re.compile(r"^\s*- DECISION:\s*\[(blocking|default)(?:\s*:\s*([^\]]*))?\]\s*(.+?)\s*$")
# The reasons a question can give (442 R2): a gap in the spec, a policy call, the change's scope,
# a version to approve. Any other word is filed as `other`. For the retrospective alone: no stop,
# hold, depth or signal reads one. Filed as an indented `- REASON:` line, the last under its
# ledger line, which no reader of the ledger's lines matches.
QUESTION_REASONS = ("spec", "policy", "scope", "version")
QUESTION_REASON_RE = re.compile(r"^\s+- REASON:\s*(\S+)\s*$")
# The ledger, `decisions.md`: one line each, ticked once a person has decided it.
# A third kind, `look`, is an approver's reason only the person can clear by acknowledging it
# (`escalation_reasons()`), filed by `decisions`, never raised by an agent. A fourth, `finding`,
# is what an agent tells the person at once and asks nothing of them (378 R6, R7): never pending,
# assumed or a reason, so it stops nothing; open until the person ticks it.
LEDGER_RE = re.compile(
    r"^- \[( |x)\] (D\d+) \(([^,)]+), (blocking|default|look|finding)\): (.+?)\s*$"
)
# A finding in an agent's reply, read where `- DECISION:` lines are (`raised_findings()`).
FINDING_RE = re.compile(r"^\s*- FINDING:\s*(.+?)\s*$")
DECIDED = " → decided: "
# A line autopilot answered (216 R5): ticked, so the run goes on, but never the person's word.
# `answer --by autopilot` alone writes it, and every reader keeps it apart from `DECIDED`.
DECIDED_AUTOPILOT = " → decided by autopilot: "
# A later default naming the one it replaces, `- DECISION: [default] (supersedes D2) …`; `decisions`
# ticks the named line with SUPERSEDED, which every reader of an unticked line then passes over.
SUPERSEDES_RE = re.compile(r"^\(supersedes (D\d+)\)\s*(.+)$")
SUPERSEDED = " → superseded by "
# A decision's alternatives, the default first, and why it was chosen: indented lines straight
# after its `- DECISION:` line in a reply (or an approver's `- ESCALATED:` line), and after its line
# in the ledger, where `decisions` files them. No reader of the ledger's lines ever matches one.
OPTION_RE = re.compile(r"^\s+- OPTION:\s*(.+?)\s+—\s+(.+?)\s*$")
WHY_RE = re.compile(r"^\s+- WHY:\s*(.+?)\s*$")
# The approver's weighing of each open default, in `decision.md`: settled from the spec, the code
# or a round, which `decisions` ticks with SETTLED (never the person's word); carried to the
# landing, whose yes confirms it (CONFIRM: the line stays open, so the landing still shows it as
# assumed); or escalated to them.
SETTLED_RE = re.compile(r"^\s*- SETTLED:\s*(D\d+):\s*(.+?)\s*$")
CONFIRM_RE = re.compile(r"^\s*- CONFIRM:\s*(D\d+):\s*(.+?)\s*$")
ESCALATED_RE = re.compile(r"^\s*- ESCALATED:\s*(D\d+):\s*(.+?)\s*$")
# Any other reason the approver escalates for, a line each with its kind, which says how it clears:
# `gate` (a green `[commands] check` on the change would show it fixed: the hand gate's record,
# `sdlc.py gate`) or `look` (the person decides it in `/sdlc-factory:decide`, 465). A word that is
# neither, nor `D<n>`, still needs the person: it reads as a look.
REASON_RE = re.compile(r"^\s*- ESCALATED:\s*([^\s:]+):\s*(.+?)\s*$")
REASON_KINDS = ("gate", "look")
# A look's risk (465 R5): the line indented under its `- ESCALATED: look:` line, `- RISK: <word>:
# <what breaks if it is wrong>`, the word one of `RISK_WORDS` in any case; filed under the look's
# ledger line as `  - RISK: <word>: <breaks>`, which no reader of the ledger's lines matches.
RISK_RE = re.compile(r"^\s*- RISK:\s*([A-Za-z]+)\s*:\s*(.+?)\s*$")
RISK_WORDS = ("critical", "high", "medium", "low")
# What the approver shows the person at the landing, on either decision (465 R1): `- SHOWN: <what>
# — <why>`, read from the current `decision.md` alone (`landing.shown_items()`), never a reason,
# never a ledger line; the landing's yes records it as seen.
SHOWN_RE = re.compile(r"^\s*- SHOWN:\s*(.+?)\s*$")
# A look's answers, as `/sdlc-factory:decide` writes them (465 R6): accepted as built, filed in the
# register (held in `entries.md` at the landing, R7), or sent back for a fix a patch round builds
# (R8). Any other answer, `seen` or the person's own words from before, reads as accepted.
LOOK_ACCEPTED = "accepted as built"
LOOK_FILE_RE = re.compile(r"^file as (seed|bug):\s*(.+?)\s*$")
LOOK_FIX_RE = re.compile(r"^fix:\s*(.+?)\s*$")
# A bug filing's words, `<severity>: <path>[, <path>…]: <title>` (R7); its paths may be empty, which
# the landing holds as a seed saying why.
LOOK_BUG_RE = re.compile(r"^([^:]+?)\s*:\s*([^:]*?)\s*:\s*(.+?)\s*$")
# The reconsider section's line (465 R9): a blocking line the approver's round files, its options a
# restart or the build kept; any answer but the second is a restart.
RECONSIDER_RESTART = "restart"
RECONSIDER_KEEP = "keep as built"
RECONSIDER_OPTIONS = [
    {"option": RECONSIDER_RESTART, "notes": "the decision kept, the run started again from the "
     "spec on another approach; every round is run again"},
    {"option": RECONSIDER_KEEP, "notes": "the build stands as it is; the approach is never "
     "reconsidered"},
]  # fmt: skip
RECONSIDER_WHY = "the approver's `## Reconsider the approach` section in decision.md says why"
# A line in one pair of backticks, round all of it past its indent or round what follows its
# bullet: an approver that wraps its `- ESCALATED:` line still gives it (246). Nothing else
# before the bullet is read, so a quoted example in prose is never a reason.
WRAPPED_RE = re.compile(r"^(\s*)(?:`(- .*)`|(- )`(.*)`)\s*$")
LOOK_SOURCE_RE = re.compile(r"^approver round (\d+)$")
SETTLED = " → settled by the approver: "
# The answer `/sdlc-factory:decide` writes when the person keeps the default the build assumed.
KEPT_ANSWER = "the assumed default, confirmed"
# A builder report's line saying it built a default another role raised (218): `- BUILT: D8: ...`.
BUILT_RE = re.compile(r"^\s*- BUILT:\s*(D\d+)\b")
# The version of an artifact a person approved, one token at the end of their answer (274):
# `→ decided: approved @ fig-v12`. What a version is stays the host's: it is carried as text.
VERSION_RE = re.compile(r"^(.*\S) @ (\S+)$")
# A builder report's line naming the version it built a decision from: `- VERSION: D3: fig-v12`.
VERSION_LINE_RE = re.compile(r"^\s*- VERSION:\s*(D\d+):\s*(.+?)\s*$")
# How `carry` starts a `notes.md` the change doesn't have yet: a copy of `sdlc`'s
# `templates/notes.md`, which this plugin's cached copy can't read. A test keeps the two the same.
NOTES_HEAD = """\
# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.
"""
# How `carry` and `_note_line()` start a `findings.md` the change doesn't have yet: a copy of
# `sdlc`'s `templates/findings.md` title and note, pinned by a test as `NOTES_HEAD` is.
FINDINGS_HEAD = """\
# Findings

> What a change's review found, one `## ` section a finding, committed with the change.
> `/sdlc:ship` writes it after every review, and the factory's `carry`, and its landing's rounds,
> write their agents' findings into it; `By:` names who raised one: `fresh` for ship's
> fresh-context reviewer, a factory role (`code`, `test`, …) for an agent, and no line on ship's
> own. A rerun keeps each id, marks one the diff no longer shows `fixed`, and never raises again
> one the person answered `wrong`, `intentional` or `minor`; an agent's `wrong` is its arbiter's,
> never the person's, and the same fault worded differently is one more. `sdlc.py` reads each
> heading and its `Evidence:`, `Class:`, `Disposition:`, `Reason:`, `By:` and `Fix:` lines, counts
> ship's own alone into the `Sdlc-Findings` trailer (its `agents=` says how many it left out),
> words ship's question from the ones proposed `fix`, and `ship` refuses while one is still `open`
> or `fix`. On a diff that touches a sensitive path, this note also says `Fresh review: ran`, or
> `Fresh review: skipped, <why>`. Each of ship's further passes that applies says the same on a
> line of its own: `Security review:`, `Behaviour check:`, `UI review:` and `UX review:`, and
> their findings' `By:` is `ship-security`, `ship-behaviour`, `ship-ui` or `ship-ux`, counted as
> ship's own (`passes=` says how many). A behaviour check that ran ends the file with an
> `## Evidence` section: each command on a `$ ` line, then the tail of its output.
"""
# What `carry` writes for each agent finding: its `By:` is the role, its `Class:` names the round,
# and a nit's `Reason:` says no one weighed it.
FINDING_HEAD_RE = re.compile(r"^## F(\d+)\.")
NIT_REASON = "raised by an agent; not weighed or filed"
# What a weighed nit's `Reason:` says when it isn't filed as one (`agent_findings()`): a later
# round of its review didn't raise it again, or raised it again reworded (`REPEAT_REASON`, filled
# with that round), or its value is below the factory's filing bar.
FIXED_REASON = "not raised again by a later round of its review"
REPEAT_REASON = "raised again, reworded, by round {round} of its review, which it is filed from"
LOW_REASON = "weighed low value: below the factory's filing bar"
HIGH_REASON = "weighed high value: never a nit; carried to notes.md"
IDEA_REASON = "weighed L cost: an idea, not a nit; carried to notes.md"
NIT_CAP = 5
CAP_REASON = f"past the cap of {NIT_CAP} nits a change files"
NO_PATH_REASON = "names no path, so it can't be filed as a nit"
LEAD_RE = re.compile(r"^`?([^\s:`]*[./][^\s:`]*?)(?::(\d+(?:[-–]\d+)?))?`?:\s+(.+)$")
CONFIG_FILE = Path(".sdlc") / "factory.toml"


# What git has been asked in one question's span, while `git_memo()` holds it open (310), else
# None.
_GIT_MEMO: dict | None = None
# The git verbs whose answer depends on refs and objects alone, which a reading keeps
# (`_git_class()`); and those that read the working tree or the index, which it never keeps.
_GIT_KEPT = frozenset(
    {"rev-parse", "show", "log", "merge-base", "rev-list", "cat-file", "ls-tree", "for-each-ref"}
)
_GIT_PASSED = frozenset({"status", "ls-files", "check-ignore"})
# What a `tag` that only lists may carry (438): the flags that put it in list mode, those of them
# that take a commit (as the next argument or after `=`), and those it reads beside them.
_TAG_LISTING = frozenset({"--list", "-l", "--contains", "--merged", "--no-merged", "--points-at"})
_TAG_VALUED = frozenset({"--contains", "--merged", "--no-merged", "--points-at"})
_TAG_SHAPING = ("--sort=", "--format=")
# The flags a kept `grep` may carry, none taking a value but `-e`'s pattern (438); another flag
# (`--cached`, `--untracked`, `--no-index`, one taking a value) leaves it a `pass`.
_GREP_FLAGS = frozenset({"-I", "-c", "--count", "-l", "--name-only", "-n", "-h", "-H", "-i", "-w",
                         "-z", "-E", "-F", "-q", "--full-name"})  # fmt: skip


def _main_thread() -> bool:
    """Whether this is the process's main thread, the only one the memo serves (388 R7)."""
    return threading.current_thread() is threading.main_thread()


@contextmanager
def git_memo():
    """A memo of git's answers for one question's span (310): opened by `main()` for a whole
    command (385 R1), and, for a call made without `main()` (a test's, the train driver's, a
    host's in-process caller), by every command function for its own call (`memo_call`, 388 R1)
    and by one `load_config()` call. Emptied on its way out, an exception included, so nothing
    outlives the call that opened it, and at every boundary it can't see across
    (`_git_forget()`). Opened again inside one already open, it is the same memo; closed for a
    span by `git_memo_off()`. On any thread but the main one it opens nothing and leaves the
    memo as it is (388 R7): autopilot's workers would otherwise share one dict."""
    global _GIT_MEMO
    if _GIT_MEMO is not None or not _main_thread():
        yield
        return
    _GIT_MEMO = {}
    try:
        yield
    finally:
        _GIT_MEMO = None


def memo_call(fn):
    """`fn` run under `git_memo()` for each call (388 R1): every command function carries it,
    `factory.py`'s as a decorator and each loaded module's by `_memo_commands()` as it is bound,
    so a call made without `main()` asks each read once, and inside `main()`'s memo it is the
    same one. `git_memo` is this module's global, read as the call starts, so a test's stand-in
    reaches it. The wrapper is marked `_memo_call`, which `tests/test_git_reads.py` checks every
    command function for."""

    @functools.wraps(fn)
    def call(*args, **kwargs):
        with globals()["git_memo"]():
            return fn(*args, **kwargs)

    call._memo_call = True
    return call


def _memo_commands(mod) -> None:
    """Every `cmd_*` of a module loaded by path wrapped with `memo_call` in place, as it is bound:
    it can't name `factory` while it is defined. Its own calls by bare name reach the wrapped one,
    and nest into the same memo."""
    for name, fn in list(vars(mod).items()):
        if name.startswith("cmd_") and callable(fn) and not getattr(fn, "_memo_call", False):
            setattr(mod, name, memo_call(fn))


_memo_commands(evidence)  # loaded before `memo_call` was defined


@contextmanager
def git_memo_off():
    """No memo for the `with` block, whatever is open outside it (385 R4): the two long-running
    loops, `landing._run_loop()` (`train --run`) and `autopilot.run_loop()`, run under it, since
    each runs for minutes or hours beside other processes and autopilot's steps run on threads
    that would share one dict. Each step, a process of its own, opens its own memo in `main()`.
    Entered on the main thread alone. The outer memo is put back emptied on the way out, an
    exception included."""
    global _GIT_MEMO
    outer, _GIT_MEMO = _GIT_MEMO, None
    try:
        yield
    finally:
        if outer is not None:
            outer.clear()
        _GIT_MEMO = outer


def _git_class(args: tuple[str, ...] | list[str]) -> str:
    """How the memo treats a git command's `args` (310): `keep`, a read of refs and objects
    (`_GIT_KEPT`, `diff` naming two revisions, `branch --show-current`, `worktree list
    --porcelain`, a `tag` that only lists, a `grep` naming a revision); `pass`, a read of the
    working tree or the index (an index path, `:<path>`, included), run every time; `write`,
    anything else, an argv not recognised included, which empties the memo before it runs. A
    leading `-c <key>=<value>` is read past (438), so the verb after it decides."""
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
    """Whether `git tag <rest>` only lists (438): a list-mode flag among its arguments, and every
    argument one of `_TAG_LISTING`, a `--sort=`/`--format=`, the commit one of `_TAG_VALUED`
    takes, or a pattern. In list mode git reads every other argument as a pattern; a flag not
    named here (`-d`, `-f`, `-a`) or no list-mode flag at all makes it a write."""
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
    """Whether `git grep <rest>` reads a revision's tree, not the working tree or the index (438):
    only `_GREP_FLAGS` and `-e <pattern>` before `--`, and a revision after the pattern (the
    first other argument, unless `-e` gave it). A path given without `--` would read as one,
    which the scripts' own calls never give."""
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


def _git_forget() -> None:
    """Empty the open memo, if one is: a command it can't see into may have moved a ref. Called
    by `_git_call()` before a write, `_sdlc()`, `_run_check()` before a host's command,
    `cmd_gate()` once its slot is taken, and `landing._git_run()` before a write (326); and
    (385) before every child process the scripts start, again once a `Popen` child has ended,
    by `_try_lock()` on each lock it takes, and after every sleep, so another process's move
    made meanwhile is read anew. `tests/test_git_reads.py` holds every call site to that."""
    if _GIT_MEMO is not None:
        _GIT_MEMO.clear()


def _git_call(root: Path, args: tuple[str, ...] | list[str], kind: str) -> tuple[int, str]:
    """Every git command the factory reads through: its exit and stdout, run in `root`, UTF-8,
    no shell; -1 and nothing when git is absent. While `git_memo()` is open, a `keep` command's
    answer is kept under `(root, kind, args)` (`kind` is `text` for `_git()`, `z` for `_git_z()`,
    so neither's reading reaches the other's, 246), a failure kept as one; a `write` empties
    the memo before it runs. With no memo open, git runs every time; and on any thread but the
    main one a read is neither served from the memo nor kept in it, though a write still empties
    it (388 R7)."""
    args = tuple(args)
    memo = _GIT_MEMO if _main_thread() else None
    cls = _git_class(args) if _GIT_MEMO is not None else "pass"
    key = (str(root), kind, args)
    if cls == "keep" and memo is not None and key in memo:
        return memo[key]
    if cls == "write":
        _git_forget()
    try:
        done = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8",
            env=git_env(),
        )  # fmt: skip
        answer = (done.returncode, done.stdout)
    except FileNotFoundError:
        answer = (-1, "")
    if cls == "keep" and memo is not None:
        memo[key] = answer
    return answer


def _git(root: Path, *args: str) -> str | None:
    """stdout of a git command run in `root`, or None if git is absent or the command fails."""
    code, out = _git_call(root, args, "text")
    return out.strip() if code == 0 else None


def _git_z(root: Path, *args: str) -> list[str] | None:
    """The `\\0`-separated fields a git listing run with `-z` prints in `root`, read as git printed
    them: never through `_git()`, whose strip takes a first path's leading space (246). None if git
    is absent or the command fails."""
    code, out = _git_call(root, args, "z")
    return [f for f in out.split("\0") if f] if code == 0 else None


def _utf8_streams() -> None:
    """Write UTF-8 to stdout and stderr whatever the console's code page, which on Windows has no
    `■` or `→`. A stream that can't be reconfigured (a test's capture) is left as it is."""
    for stream in (sys.stdout, sys.stderr):
        with suppress(AttributeError, ValueError, OSError):
            stream.reconfigure(encoding="utf-8")


def _sh(command: str) -> list[str]:
    """The argv that runs the host's gate, and `[ui]`'s server and screenshots, through `sh -c`
    on every platform, as `sdlc.py` runs a host's commands: `/bin/sh`, and on Windows the `sh` on
    PATH, Git for Windows', never `cmd.exe`. Raises OSError when Windows has none. Copied from
    `sdlc.py`, pinned by a test."""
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
    """A copy of `sdlc.py`'s `host_env()`, pinned by a test: `env` (`os.environ`) without the
    running script's own virtual environment, its `PATH` entries and a `VIRTUAL_ENV` naming it,
    which `child_env()` and `_sdlc()` start from (332)."""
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
    """A copy of `sdlc.py`'s `python_found()`, pinned by a test: the gate record's `Python:`, the
    first `python`, else `python3`, `env`'s `PATH` finds, or `none on PATH` (332 R9)."""
    path = next((v for k, v in env.items() if k.upper() == "PATH"), None)
    found = path and (shutil.which("python", path=path) or shutil.which("python3", path=path))
    return found or "none on PATH"


def repo_root() -> Path:
    out = _git(Path.cwd(), "rev-parse", "--show-toplevel")
    return Path(out) if out else Path.cwd()


def names_change(name: str, ident: str) -> bool:
    """Whether `ident`, as a person types it (`8`, `008`, `008-slug`), names `name`. Copied from
    `sdlc.py`: never a string prefix, since ids run past three digits."""
    m = DIR_RE.match(name)
    if not m:
        return False
    if ident.isdigit():
        return int(m.group(1)) == int(ident)
    return name == ident or name.startswith(f"{ident}-")


def worktrees(root: Path) -> list[tuple[Path, str]]:
    """(path, branch) for every checkout of this repo with a branch out, the main one included.
    Copied from `sdlc.py`, and pinned to it by a test."""
    out = _git(root, "worktree", "list", "--porcelain") or ""
    found: list[tuple[Path, str]] = []
    path: Path | None = None
    for line in out.splitlines():
        if line.startswith("worktree "):
            path = Path(line[len("worktree ") :])
        elif line.startswith("branch refs/heads/") and path is not None:
            found.append((path, line[len("branch refs/heads/") :]))
    return found


def change_root(root: Path, ident: str) -> Path:
    """The checkout a command about change `ident` works in: this one when it is on the change's
    branch, else the change's own worktree, so the supervisor, a session in the main checkout,
    runs every step there. Unchanged when the change has no worktree: `find_change` refuses it."""
    if names_change(current_branch(root), ident):
        return root
    trees = [p for p in _all_checkouts(root) if names_change(current_branch(p), ident)]
    return trees[0] if trees else root


def current_branch(root: Path) -> str:
    """The branch `root` has out, or, mid-rebase, the one being rebased, which git keeps in
    `rebase-merge/head-name` while HEAD is detached: a landing's conflict is still its change's."""
    branch = _git(root, "branch", "--show-current") or ""
    if branch:
        return branch
    for name in ("rebase-merge", "rebase-apply"):
        where = _git(root, "rev-parse", "--git-path", f"{name}/head-name")
        path = Path(where) if where else None
        if path is not None and not path.is_absolute():
            path = root / path
        if path is not None and path.is_file():
            return path.read_text(encoding="utf-8").strip().removeprefix("refs/heads/")
    return ""


def _rebasing(root: Path) -> bool:
    """Whether a rebase is under way in `root`, stopped at a conflict: git keeps its state in
    `rebase-merge/` (or `rebase-apply/`) until it ends. Never `REBASE_HEAD`, which outlives it.
    Both paths from one `rev-parse`, a line each (407)."""
    out = _git(root, "rev-parse", "--git-path", "rebase-merge", "--git-path", "rebase-apply")
    for where in (out or "").splitlines():
        path = Path(where) if where else None
        if path is not None and not path.is_absolute():
            path = root / path
        if path is not None and path.is_dir():
            return True
    return False


def _all_checkouts(root: Path) -> list[Path]:
    """Every checkout of this repo, a detached one (a rebase under way) included."""
    out = _git(root, "worktree", "list", "--porcelain") or ""
    return [
        Path(line[len("worktree ") :]) for line in out.splitlines() if line.startswith("worktree ")
    ]


def load_config(root: Path, text: str | None = None) -> tuple[dict, list[str]]:
    """`.sdlc/factory.toml` over the defaults, and what was wrong with it. A bad key is a warning,
    never quietly ignored: a reviewer spelled `secruity` would otherwise never run. With `text`,
    that is the file's text, read in place of this checkout's (`_run_fields()`). The base
    branch's file is read once a call, each table's reader asking the same (`git_memo()`, 310)."""
    with git_memo():
        return _load_config(root, text)


def _load_config(root: Path, text: str | None) -> tuple[dict, list[str]]:
    light = DEFAULTS["light"]
    cfg = {
        "reviewers": list(DEFAULTS["reviewers"]),
        "rounds": DEFAULTS["rounds"],
        # `chosen`: whether `[light] reviewers` was set, so a Tier 2's default isn't applied over
        # a host's own list (`light_reviewers()`).
        "light": {
            "reviewers": list(light["reviewers"]),
            "rounds": light["rounds"],
            "chosen": False,
        },
        "models": {},
    }
    cfg["mode"], warnings = _mode(root)
    cfg["land"], land_warnings = _land(root)
    warnings += land_warnings
    cfg["ui"], ui_warnings = _ui(root)
    warnings += ui_warnings
    cfg["machine"], machine_warnings = _machine(root)
    warnings += machine_warnings
    cfg["park"], park_warnings = parking._park(root)
    warnings += park_warnings
    cfg["evidence"], evidence_warnings = _evidence(root)
    warnings += evidence_warnings
    cfg["patch"], patch_warnings = _patch_cfg(root)
    warnings += patch_warnings
    base_models = _base_factory(root).get("models", {})
    cfg["models"], models_warnings = _models(base_models)
    warnings += models_warnings
    base_effort = _base_factory(root).get("effort", {})
    cfg["effort"], effort_warnings = _effort(base_effort)
    warnings += effort_warnings
    removed = _removed_warnings(root, None, "")
    warnings += removed
    path = root / CONFIG_FILE
    if text is None:
        if not path.is_file():
            return cfg, warnings
        text = path.read_text(encoding="utf-8")
    try:
        data = tomllib.loads(text)
    except tomllib.TOMLDecodeError as e:
        return cfg, [*warnings, f"{CONFIG_FILE} won't parse: {e}"]
    if not removed:
        warnings += _removed_warnings(root, data, text)
    warnings += [
        f"unknown key {key}" for key in data if key not in DEFAULTS and key not in REMOVED_KEYS
    ]
    _depth_keys(data, cfg, "", warnings)
    table = data.get("light", {})
    if not isinstance(table, dict):
        warnings.append("light must be a table of reviewers and rounds")
    else:
        warnings += [f"unknown key light.{key}" for key in table if key not in light]
        cfg["light"]["chosen"] = _depth_keys(table, cfg["light"], "light.", warnings)
    if "models" in data and data.get("models") != base_models:
        warnings.append(
            f"models is read from the base branch's {CONFIG_FILE.as_posix()}: this checkout's "
            "[models] applies once it lands"
        )
    if "effort" in data and data.get("effort") != base_effort:
        warnings.append(
            f"effort is read from the base branch's {CONFIG_FILE.as_posix()}: this checkout's "
            "[effort] applies once it lands"
        )
    if "mode" in data and data.get("mode") != cfg["mode"]:
        warnings.append(
            f"mode is read from the base branch's {CONFIG_FILE.as_posix()}: this checkout's "
            f"{data.get('mode')!r} applies once it lands"
        )
    if "machine" in data and data.get("machine") != _base_factory(root).get("machine"):
        warnings.append(
            f"machine is read from the base branch's {CONFIG_FILE.as_posix()}: this checkout's "
            "[machine] applies once it lands"
        )
    if "park" in data and data.get("park") != _base_factory(root).get("park"):
        warnings.append(
            f"park is read from the base branch's {CONFIG_FILE.as_posix()}: this checkout's "
            "[park] applies once it lands"
        )
    if "patch" in data and data.get("patch") != _base_factory(root).get("patch"):
        warnings.append(
            f"patch is read from the base branch's {CONFIG_FILE.as_posix()}: this checkout's "
            "[patch] applies once it lands"
        )
    if "evidence" in data and _evidence_table(data.get("evidence"))[0] != cfg["evidence"]:
        warnings.append(
            f"evidence is read from the base branch's {CONFIG_FILE.as_posix()}: this checkout's "
            "[evidence] applies once it lands"
        )
    if "ui" in data and _ui_table(data.get("ui"))[0] != cfg["ui"]:
        warnings.append(
            f"ui is read from the base branch's {CONFIG_FILE.as_posix()}: this checkout's [ui] "
            "applies once it lands"
        )
    return cfg, warnings


# The base branch's `factory.toml` as text, or None where its commit has none, by `(common dir,
# commit id, path)` (388 R5): a commit id names fixed content, so this is never stale, and the
# common dir keeps one repo's entry from answering another's read.
_BASE_FILES: dict[tuple[Path, str, str], str | None] = {}


def _base_factory(root: Path) -> dict:
    """The base branch's `factory.toml`, never this checkout's: what a change may do unasked is
    set where the change can't edit it. Empty when there is none, or it won't parse. Read at the
    base's tip commit (`_base_tip()`), once a commit a process (`_BASE_FILES`), and parsed on
    every call, so no caller shares a dict; a moved base is a new commit id, read anew."""
    base, tip = _base_tip(root)
    if not base:
        return {}
    common = _slot_dir(root)
    key = (common, tip, CONFIG_FILE.as_posix()) if common and tip else None
    if key is not None and key in _BASE_FILES:
        text = _BASE_FILES[key]
    else:
        text = _git(root, "show", f"{tip or base}:{CONFIG_FILE.as_posix()}")
        if key is not None:
            _BASE_FILES[key] = text
    try:
        return tomllib.loads(text or "")
    except tomllib.TOMLDecodeError:
        return {}


def _models(table: object) -> tuple[dict, list[str]]:
    """`[models]`, the base branch's (`load_config()`): a change can't pick its own agents'
    models, and a setting committed on the base branch reaches a change whose worktree predates
    it. Each bad entry is a warning that leaves the role's rule (`model_for()`)."""
    if not isinstance(table, dict):
        return {}, ["models must be a table of role = model"]
    out, warnings = {}, []
    for role, model in table.items():
        if role not in ROLES:
            warnings.append(f"unknown role {role!r} in models: one of {', '.join(ROLES)}")
        elif not isinstance(model, str):
            warnings.append(f"models.{role} must be a model name")
        else:
            out[role] = model
    return out, warnings


def _effort(table: object) -> tuple[dict, list[str]]:
    """`[effort]`, the base branch's (`load_config()`, 454 R1), over `EFFORT_DEFAULTS`: a change
    can't raise its own agents' effort. An unknown key or a value not in `EFFORT_LEVELS` is a
    warning that leaves the default."""
    out = dict(EFFORT_DEFAULTS)
    if not isinstance(table, dict):
        return out, ["effort must be a table of role = effort"]
    warnings = []
    for key, value in table.items():
        if key not in EFFORT_KEYS:
            warnings.append(f"unknown key {key!r} in effort: one of {', '.join(EFFORT_KEYS)}")
        elif value not in EFFORT_LEVELS:
            warnings.append(
                f"effort.{key} must be one of {', '.join(EFFORT_LEVELS)}, so "
                f"{EFFORT_DEFAULTS[key]} runs"
            )
        else:
            out[key] = value
    return out, warnings


def _mode(root: Path) -> tuple[str, list[str]]:
    """`mode`, the permission mode agent sessions run in, as the base branch's `factory.toml`
    holds it: a change can't widen what its own agents may do unasked."""
    mode = _base_factory(root).get("mode", DEFAULTS["mode"])
    if mode not in MODES:
        return DEFAULTS["mode"], [
            f"mode must be one of {', '.join(MODES)}, so {DEFAULTS['mode']} runs"
        ]
    return mode, []


def _land(root: Path) -> tuple[dict, list[str]]:
    """`[land]` as the base branch holds it: `auto`, whether a batch with no risk signal lands
    without asking, `batch`, the most changes one landing takes, `moves`, the most times a
    landing follows the base branch moving under a change before it closes, and `behind`, how
    many commits behind the base branch a change is before `land-check` signals it (289 R1), and
    `probe`, the host's command `land-check` runs for each change (`landing.run_probe()`, 365 R1),
    a non-blank string. A change can't turn any of them for itself."""
    table = _base_factory(root).get("land", {})
    out, warnings = dict(DEFAULTS["land"]), []
    if not isinstance(table, dict):
        return out, ["land must be a table of auto, batch, moves, behind and probe"]
    for key, value in table.items():
        if key == "auto" and isinstance(value, bool):
            out["auto"] = value
        elif (
            key in ("batch", "moves", "behind")
            and isinstance(value, int)
            and not isinstance(value, bool)
            and value > 0
        ):
            out[key] = value
        elif key == "probe" and isinstance(value, str) and value.strip():
            out["probe"] = value
        else:
            warnings.append(
                f"land.{key} must be auto = true|false, batch, moves or behind = a whole number, "
                "or probe = a command"
            )
    return out, warnings


def _machine(root: Path) -> tuple[dict, list[str]]:
    """The machine's budget as the base branch holds it (355 R1, 475 R1): `machine_of()` its
    `[machine] slots`, else the usable cores, the gates' turns fixed at one. A change can't give
    its own steps more of the machine. A bad value or key is a warning that leaves the default."""
    base = _base_factory(root)
    table, warnings = base.get("machine", {}), []
    slots = None
    if not isinstance(table, dict):
        warnings.append("machine must be a table holding slots, a whole number of 1 or more")
        table = {}
    warnings += [f"unknown key machine.{key}" for key in table if key not in DEFAULTS["machine"]]
    if "slots" in table:
        value = table["slots"]
        if isinstance(value, int) and not isinstance(value, bool) and value >= 1:
            slots = value
        else:
            warnings.append(
                "machine.slots must be a whole number of 1 or more, so the usable cores run"
            )
    return machine_of(slots or usable_cores()), warnings


def key_line(text: str, key: str) -> int | None:
    """The 1-based line of `text` setting `key` at the top level, before the first table header,
    as a bare `key = value` (indented or not, a `#` comment after it or not); None otherwise, a
    quoted key or one only in a comment included. A line scan, never TOML round-tripped, so a
    caller can name or remove that one line (357 R10). `sdlc.py` keeps a copy, pinned."""
    pattern = re.compile(rf"{re.escape(key)}\s*=")
    for n, line in enumerate(text.split("\n"), 1):
        stripped = line.strip()
        if stripped.startswith("["):
            return None
        if pattern.match(stripped):
            return n
    return None


def _removed_warnings(root: Path, data: dict | None, text: str) -> list[str]:
    """One warning for each of `REMOVED_KEYS` a `factory.toml` still sets (475 R3), naming the
    file and the key's line as written, so a host that never runs setup knows what to edit. With
    `data` None, the base branch's file, its text read only when it sets one; else this
    checkout's, parsed as `data` from `text`."""
    on_base = data is None
    set_keys = [key for key in REMOVED_KEYS if key in (_base_factory(root) if on_base else data)]
    if not set_keys:
        return []
    if on_base:
        base = _base(root)
        code, text = _git_call(root, ("show", f"{base}:{CONFIG_FILE.as_posix()}"), "text")
        text, file = (text if code == 0 else ""), f"{CONFIG_FILE.as_posix()} on {base}"
    else:
        file = f"this checkout's {CONFIG_FILE.as_posix()}"
    warnings = []
    for key in set_keys:
        entry = REMOVED_KEYS[key]
        where, n = file, key_line(text, key)
        if n:
            where += f", line {n}: {text.split(chr(10))[n - 1].strip()}"
        warnings.append(
            f"{key} is no longer read ({where}): {entry['now']} sets the machine's budget, and a "
            "gate on its fixed weight takes the plugin's share of it; remove the line"
        )
    return warnings


def machine_of(slots: int) -> dict:
    """The machine's budget a step reads: `slots` and a gate's weight in the pool. The gates'
    turns are one, which no config sets (475), so no key holds them (481)."""
    slots = max(1, slots)
    return {"slots": slots, "gate_weight": step_weight("gate", slots)}


# What a gate (or an accept) weighs: three quarters of the pool (355 R2).
GATE_SHARE = (3, 4)
STEP_KINDS = ("gate", "accept", "agent", "ui-agent")


def step_weight(kind: str, slots: int) -> int:
    """The slots a step of `kind` takes from a pool of `slots` (355 R3): a gate and an accept the
    pool's `GATE_SHARE`, an agent 1,
    taken by each command its session runs (`command-run`, 363) or, under the fallback, by the
    whole session, a UI reviewer's (whose hold covers its screenshots) 2; each between 1 and
    `slots`. The plugin's alone: no host key sets one. The fixed weight: a step admitted by
    measured fit takes `fit_weight()`, never more than this, and falls back to this with no
    history or CPU reading (366). Pure; `factory_records.py` keeps a copy, pinned."""
    if kind in ("gate", "accept"):
        weight = max(1, slots * GATE_SHARE[0] // GATE_SHARE[1])
    elif kind == "agent":
        weight = 1
    elif kind == "ui-agent":
        weight = 2
    else:
        raise ValueError(f"no weight for a step of kind {kind!r}: one of {', '.join(STEP_KINDS)}")
    return max(1, min(weight, slots))


def _evidence(root: Path) -> tuple[dict, list[str]]:
    """`[evidence]` as the base branch holds it (354): a change can't turn its own records'
    redaction off, or name what its own records hide."""
    return _evidence_table(_base_factory(root).get("evidence", {}))


def _evidence_table(table: object) -> tuple[dict, list[str]]:
    """An `[evidence]` table over the defaults: `redact`, a list of regular expressions. A pattern
    that won't compile, or that matches the empty string (it would mark every gap in a record), is
    a warning naming it and is left out, the rest kept, so a bad one never stops a run part way."""
    out = {"redact": list(DEFAULTS["evidence"]["redact"])}
    if not isinstance(table, dict):
        return out, ["evidence must be a table holding redact, a list of regular expressions"]
    warnings = [f"unknown key evidence.{key}" for key in table if key != "redact"]
    patterns = table.get("redact", [])
    if not isinstance(patterns, list) or not all(isinstance(p, str) for p in patterns):
        return out, [*warnings, "evidence.redact must be a list of regular expressions"]
    for pattern in patterns:
        try:
            empty = re.compile(pattern).search("") is not None
        except re.error as e:
            warnings.append(f"evidence.redact {pattern!r} isn't a regular expression ({e}), so "
                            "it redacts nothing")  # fmt: skip
            continue
        if empty:
            warnings.append(f"evidence.redact {pattern!r} matches the empty string, so it "
                            "redacts nothing")  # fmt: skip
        else:
            out["redact"].append(pattern)
    return out, warnings


def evidence_redact(root: Path) -> tuple[re.Pattern, ...]:
    """The base branch's `[evidence] redact`, compiled, its bad patterns left out (`_evidence()`):
    what `evidence.py` writes as `REDACTED` in a record, and in a citation before it is matched
    against one, so the two never disagree. Empty when unset."""
    return tuple(re.compile(p) for p in _evidence(root)[0]["redact"])


# The minutes `[park] deadline` and `retry` may be: at least one, and at most a day.
PARK_MINUTES = (1, 1440)


def _ui(root: Path) -> tuple[dict, list[str]]:
    """`[ui]` as the base branch holds it: the dev server a UI review starts runs unasked once the
    run is approved, so a change can't name its own."""
    return _ui_table(_base_factory(root).get("ui", {}))


def _ui_table(table: object) -> tuple[dict, list[str]]:
    """A `[ui]` table over the defaults, each bad value a warning that leaves its default."""
    out = {k: list(v) if isinstance(v, list) else v for k, v in DEFAULTS["ui"].items()}
    if not isinstance(table, dict):
        return out, [
            "ui must be a table of serve, url, pages, paths, shoot, widths, timeout and fixture"
        ]
    warnings = []
    for key, value in table.items():
        texts = isinstance(value, list) and all(isinstance(v, str) for v in value)
        sizes = isinstance(value, list) and value and all(
            isinstance(v, list) and len(v) == 2
            and all(isinstance(n, int) and not isinstance(n, bool) and n > 0 for n in v)
            for v in value
        )  # fmt: skip
        text = isinstance(value, str) and bool(value.strip())
        if key in ("serve", "url", "shoot") and text or key == "fixture" and _inside(value):
            out[key] = value
        elif key in ("pages", "paths") and texts:
            out[key] = list(value)
        elif key == "widths" and sizes:
            out[key] = [list(v) for v in value]
        elif (
            key == "timeout"
            and isinstance(value, int)
            and not isinstance(value, bool)
            and value > 0
        ):
            out[key] = value
        elif key == "fixture":
            warnings.append("ui.fixture must be a path inside the checkout, so none is served")
        elif key in DEFAULTS["ui"]:
            warnings.append(f"ui.{key} has the wrong shape, so its default stands")
        else:
            warnings.append(f"unknown key ui.{key}")
    if "{fixture}" in (out["serve"] or "") and not out["fixture"]:
        warnings.append("ui.serve names {fixture}, but no ui.fixture is set")
    return out, warnings


def _inside(value: object) -> bool:
    """Whether `value` is a path that stays inside the checkout, on any platform: relative, with
    no drive and no `..`."""
    if not isinstance(value, str) or not value.strip():
        return False
    posix = PurePosixPath(value.replace("\\", "/"))
    return not (posix.is_absolute() or PureWindowsPath(value).anchor or ".." in posix.parts)


def ui_complete(ui: dict) -> bool:
    """Whether `[ui]` says enough for a UI review: a server, a screenshot command and its paths."""
    return bool(ui.get("serve") and ui.get("shoot") and ui.get("paths"))


def model_for(role: str, cfg: dict, tier: int | None, level: str) -> str:
    """The model `role` runs on: `factory.models`' entry, else `FIXED_MODELS`, the scaled
    reviewers on `sonnet`. `tier` and `level` give the same answer at every value today; they are
    kept so `start`'s `models_at` and the landing name the model a depth runs on, if they part."""
    if role in cfg["models"]:
        return cfg["models"][role]
    return "sonnet" if role in SCALED else FIXED_MODELS[role]


def is_fable(model: str | None) -> bool:
    """Whether `model` is Fable: the alias, or any full name holding it."""
    return FABLE in (model or "").lower()


def effort_for(
    root: Path, folder: Path | None, role: str, cfg: dict, tier: int | None, model: str
) -> str:
    """The effort a new session of `role` on `model` starts at (454 R3), from the base branch's
    `[effort]` (`cfg["effort"]`): a session on Fable `fable`; the builder of a Tier 2 change
    touching the base branch's `[review] sensitive` `sensitive-builder`, where touching is its
    diff as it stands or a tracked path its intent and spec name (a named directory standing for
    every tracked path under it), matched by `risk_paths()`; anything else its role's own key.
    `default` passes no flag (`effort_args()`)."""
    effort = cfg["effort"]
    if is_fable(model):
        return effort["fable"]
    if role == "builder" and tier == 2 and folder is not None and touches_sensitive(root, folder):
        return effort["sensitive-builder"]
    return effort[role]


def touches_sensitive(root: Path, folder: Path) -> bool:
    """Whether change `folder` touches the base branch's `[review] sensitive` (`effort_for()`):
    its diff from `root` as it stands, or a tracked path its intent and spec name. False with no
    base or no list."""
    base = _base(root)
    patterns = _sensitive(root, base) if base else []
    if not patterns:
        return False
    tracked = holding._tracked(root, base)
    files, dirs = holding.named_paths(tracked, holding.change_texts(folder))
    named = files | {p for p in tracked if any(p.startswith(d + "/") for d in dirs)}
    return bool(risk_paths([*_changed_paths(root, base), *sorted(named)], patterns))


def effort_args(effort: str | None) -> list[str]:
    """The `--effort` flag a session starts with (454 R4): none for `default` or no effort."""
    return [] if effort in (None, "default") else ["--effort", effort]


def _depth_keys(data: dict, into: dict, prefix: str, warnings: list[str]) -> bool:
    """A depth's `reviewers` and `rounds` from `data` into `into`, the top level's or `[light]`'s,
    each bad value a warning that leaves the default in place. Whether `data`'s own `reviewers`
    were taken."""
    taken = False
    reviewers = data.get("reviewers", into["reviewers"])
    if not isinstance(reviewers, list) or not all(isinstance(r, str) for r in reviewers):
        warnings.append(f"{prefix}reviewers must be a list of names")
    else:
        chosen = [r for r in REVIEWERS if r not in JOINING]
        unknown = [r for r in reviewers if r not in chosen]
        warnings += [
            f"{r!r} joins on its own when [ui] is set, never in {prefix}reviewers"
            if r in UI_REVIEWERS
            else f"{r!r} joins on its own, never in {prefix}reviewers"
            if r in JOINING
            else f"unknown reviewer {r!r} in {prefix}reviewers: one of {', '.join(chosen)}"
            if prefix
            else f"unknown reviewer {r!r}: one of {', '.join(chosen)}"
            for r in unknown
        ]
        known = [r for r in dict.fromkeys(reviewers) if r in chosen]
        if known:
            into["reviewers"] = known
            taken = "reviewers" in data
        else:
            warnings.append(f"no known reviewer is configured in {prefix or 'the top level'}, so "
                            "the defaults run")  # fmt: skip
    rounds = data.get("rounds", into["rounds"])
    if isinstance(rounds, int) and not isinstance(rounds, bool) and 1 <= rounds <= MAX_ROUNDS:
        into["rounds"] = rounds
    else:
        warnings.append(f"{prefix}rounds must be a whole number from 1 to {MAX_ROUNDS}")
    return taken


def light_reviewers(cfg: dict, tier: int | None) -> list[str]:
    """The reviewers the light depth expects of a change at `tier`: `[light] reviewers` as a host
    set them, at either tier; unset, the default with the behaviour reviewer added at either tier,
    the landing's own first check, and the test reviewer for a Tier 2, whose spec numbers
    requirements for it to read the tests against, each only when the full depth runs it too, in
    `REVIEWERS` order."""
    light = cfg["light"]
    if light.get("chosen"):
        return list(light["reviewers"])
    extra = {"behaviour"} | ({"test"} if tier == 2 else set())
    wanted = {*light["reviewers"], *(extra & set(cfg["reviewers"]))}
    return [r for r in REVIEWERS if r in wanted]


def change_tier(folder: Path) -> int | None:
    """The tier `intent.md` gives, or None when there is none that reads as a number."""
    path = folder / "intent.md"
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    tier = frontmatter(text).get("tier", "")
    return int(tier) if tier.isdigit() else None


def frontmatter(text: str) -> dict[str, str]:
    """The `key: value` lines of a `---` block, as text. Enough for `tier` and `stage`."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    out: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        key, sep, value = line.partition(":")
        if sep:
            out[key.strip()] = value.strip()
    return out


def find_change(root: Path, ident: str) -> tuple[Path | None, str | None]:
    """The change folder this checkout's branch holds, or why not. A factory step works in the
    change's own worktree (`change_root()` finds it from the main checkout), so its agents do."""
    branch = current_branch(root)
    if not names_change(branch, ident):
        return None, (
            f"run it from change {ident}'s own worktree, or from the main checkout once "
            f"/sdlc:intent has made one: this checkout is on {branch or '?'!r}, and no worktree "
            "has that change's NNN-slug branch"
        )
    rel = work_rel(root)
    folder = root / rel / branch
    if not (folder / "intent.md").is_file():
        return None, f"{rel}/{branch}/intent.md doesn't exist on this branch"
    return folder, None


def work_rel(root: Path) -> str:
    """The change folder, relative to the checkout: `.sdlc/work`, as `sdlc.py`'s `work_rel()` says,
    kept here because this script never imports that one."""
    return ".sdlc/work"


def max_runs(cfg: dict) -> int:
    """The most agent runs one build can take, at the full depth: the builder, the approver, and
    each round's reviewers, arbiter, builder resume and the builder's fixes of a red gate. An
    upper bound to show before a person approves the cost, whatever depth the diff turns out to
    need. The docs reviewer is counted in every round, and with `[ui]` complete the UI reviewers
    too, since any round's diff can call them in."""
    ui = len(UI_REVIEWERS) if ui_complete(cfg.get("ui", {})) else 0
    return 2 + cfg["rounds"] * (len(cfg["reviewers"]) + ui + 1 + 2 + GATE_FIXES)


# The base branch's review lists, read here because the factory's cached copy has no `sdlc.py`.
SDLC_CONFIG = Path(".sdlc") / "config.toml"


def _base(root: Path) -> str | None:
    """The branch a change lands on: `[git] base` in the main checkout's `.sdlc/config.toml`
    (`main_checkout()`), never a change's worktree's, which would let a change pick whose policy
    governs it (367); else `main` when it exists. None when neither is a branch here."""
    return _base_tip(root)[0]


def _base_tip(root: Path) -> tuple[str | None, str | None]:
    """`_base()`'s branch and its tip's commit id, which the same `rev-parse --verify` prints
    (388 R5); `(None, None)` when there is no base branch."""
    try:
        data = tomllib.loads((main_checkout(root) / SDLC_CONFIG).read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError):
        data = {}
    git = data.get("git")
    named = git.get("base") if isinstance(git, dict) else None
    for ref in (named, "main"):
        if isinstance(ref, str) and ref and (tip := _git(root, "rev-parse", "--verify", "-q", ref)):
            return ref, tip
    return None, None


def _review_list(root: Path, base: str, key: str) -> list[str]:
    """`[review] <key>` as the base branch holds it, never this checkout's: a change can't lighten
    its own review by editing the list."""
    try:
        data = tomllib.loads(_git(root, "show", f"{base}:{SDLC_CONFIG.as_posix()}") or "")
    except tomllib.TOMLDecodeError:
        return []
    review = data.get("review")
    listed = review.get(key) if isinstance(review, dict) else None
    return [p for p in listed if isinstance(p, str)] if isinstance(listed, list) else []


# `[docs] context`'s default, a copy of `sdlc.py`'s `CONFIG_KEYS`, pinned by a test: what a host
# that sets no `[docs]` has its docs reviewer read.
CONTEXT_DEFAULT = ("CLAUDE.md", ".claude/CLAUDE.md", "AGENTS.md")


def _docs_at(root: Path, base: str) -> tuple[list[str], list[str]]:
    """`[docs] context` (else `CONTEXT_DEFAULT`) and `[docs] reviewed` (else none) as the base
    branch holds them, never this checkout's: a change can't take its own docs out of review."""
    try:
        data = tomllib.loads(_git(root, "show", f"{base}:{SDLC_CONFIG.as_posix()}") or "")
    except tomllib.TOMLDecodeError:
        data = {}
    table = data.get("docs")
    table = table if isinstance(table, dict) else {}

    def texts(key: str, default: list[str]) -> list[str]:
        value = table.get(key)
        if isinstance(value, list) and all(isinstance(v, str) for v in value):
            return list(value)
        return default

    return texts("context", list(CONTEXT_DEFAULT)), texts("reviewed", [])


def reviewed_docs(root: Path, base: str) -> list[str]:
    """The files the docs reviewer reads, sorted: every file in the checkout, tracked or not, that
    the base branch's `[docs]` lists (`_docs_at()`), each entry read as `risk_paths()` reads one,
    a folder when it ends in `/`, else a glob."""
    context, reviewed = _docs_at(root, base)
    tracked = _git(root, "ls-files", "--cached", "--others", "--exclude-standard") or ""
    files = [p for p in dict.fromkeys(tracked.splitlines()) if p and (root / p).is_file()]
    return sorted(risk_paths(files, [*context, *reviewed]))


def docs_review(docs: list[str], rounds: list[dict], changed: list[str], root: Path) -> bool:
    """Whether the docs reviewer joins, from files and paths alone, the first that holds: (a) a
    changed path is a reviewed doc (`docs`); (b) one of `docs` names a changed path, or its file
    name; (c) a `CLAUDE.md` or `AGENTS.md` sits above a changed path; (d) an earlier round ran
    it; (e) a changed path lies outside `tests/`. `changed` leaves out the change folder
    (`_changed_paths()`), so a diff touching it alone never calls the reviewer in."""
    if set(changed) & set(docs):
        return True
    names = {p for c in changed for p in (c, PurePosixPath(c).name)}
    for doc in docs:
        text = (root / doc).read_text(encoding="utf-8", errors="replace")
        if any(n in text for n in names):
            return True
    for c in changed:
        for parent in PurePosixPath(c).parents:
            if any((root / parent / n).is_file() for n in ("CLAUDE.md", "AGENTS.md")):
                return True
    if any("docs" in r["reviews"] for r in rounds):
        return True
    return any(not c.startswith("tests/") for c in changed)


def docs_stale(root: Path, base: str, docs: list[str]) -> list[str]:
    """Each line of `docs` naming a path the diff deletes or renames, as `<doc>:<line> names
    <path>, deleted` or `…, renamed to <path>`: `sdlc.py context`'s `stale`, worked out here from
    the same `--name-status -M` reading, since this script never imports that one."""
    fork = _git(root, "merge-base", base, "HEAD")
    rows = (_git(root, "diff", "--name-status", "-M", fork) or "") if fork else ""
    gone = []
    for row in rows.splitlines():
        cols = row.split("\t")
        if cols[0][:1] == "D" and len(cols) == 2:
            gone.append((cols[1], "deleted"))
        elif cols[0][:1] == "R" and len(cols) == 3:
            gone.append((cols[1], f"renamed to {cols[2]}"))
    out = []
    for doc in docs:
        path = root / doc
        text = path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""
        for n, line in enumerate(text.splitlines(), start=1):
            out += [f"{doc}:{n} names {p}, {how}" for p, how in gone if p in line]
    return out


def docs_prompt(root: Path, base: str) -> str:
    """What the docs reviewer's prompt adds: the docs it reads and their stale lines."""
    docs = reviewed_docs(root, base)
    stale = docs_stale(root, base, docs)
    return f" Docs: {', '.join(docs) or 'none'}. Stale lines: {'; '.join(stale) or 'none'}."


def _sensitive(root: Path, base: str) -> list[str]:
    return _review_list(root, base, "sensitive")


def _irreversible(root: Path, base: str) -> list[str]:
    return _review_list(root, base, "irreversible")


def _base_command(root: Path, base: str, key: str) -> str | None:
    """`[commands] <key>` as the base branch holds it (`check`, `build`, `build_when`), never this
    checkout's: a change can't edit the gate it is judged by. None when the base branch names
    none, or only blanks."""
    try:
        data = tomllib.loads(_git(root, "show", f"{base}:{SDLC_CONFIG.as_posix()}") or "")
    except tomllib.TOMLDecodeError:
        return None
    commands = data.get("commands")
    value = commands.get(key) if isinstance(commands, dict) else None
    return value if isinstance(value, str) and value.strip() else None


def _base_check(root: Path, base: str) -> str | None:
    """`[commands] check` as the base branch holds it (`_base_command()`)."""
    return _base_command(root, base, "check")


def _changed_with_fork(root: Path, base: str) -> tuple[str | None, list[str]]:
    """Where the change left the base branch (`merge-base`, None with none) and every path it
    touches against it, uncommitted and untracked included, both sides of a rename, leaving out
    the change folders. Read with `-z`, so a path is as `git status -z` names it, never
    git-quoted: the landing matches the two (246)."""
    fork = _git(root, "merge-base", base, "HEAD")
    tracked = _git_z(root, "diff", "--name-only", "-z", "--no-renames", fork) if fork else None
    untracked = _git_z(root, "ls-files", "-z", "--others", "--exclude-standard")
    paths = (tracked or []) + (untracked or [])
    return fork or None, sorted({p for p in paths if p and not p.startswith(work_rel(root) + "/")})


def changed_digest(changed: str) -> str:
    """The sha256 of a round check's exact `SDLC_CHANGED` text (484 R1): what its attempt's
    `Changed:` line holds, and what a landing's own list must match to run `land_rest` (R4)."""
    return hashlib.sha256(changed.encode("utf-8")).hexdigest()


def _unseen_paths(root: Path) -> list[str]:
    """The untracked paths in checkout `root` outside the change folders and the id counter `new`
    writes beside them (`COUNTER`, untracked until ship commits it) (484): what a check reading
    git's index can't see until they are committed. [] when git can't say."""
    work = work_rel(root) + "/"
    found = _git_z(root, "ls-files", "-z", "--others", "--exclude-standard") or []
    return [p for p in found if p and not p.startswith(work) and p != COUNTER]


def _changed_paths(root: Path, base: str) -> list[str]:
    """The paths `_changed_with_fork()` gives."""
    return _changed_with_fork(root, base)[1]


def _round_command(root: Path, base: str, check: str) -> tuple[str, str, str | None, dict | None]:
    """What a build round's gate runs (321): the base branch's `[commands] round_check`, told the
    round's changed paths and fork in `ROUND_ENV`, as `(command, "round", None, env)`; else
    `check`, as `(check, "full", why, None)`, `why` None when no `round_check` is set, and saying
    which rule sent it back when a path holds a newline, the list is over `CHANGED_MAX` bytes or
    there is no merge base."""
    fast = _base_command(root, base, "round_check")
    if fast is None:
        return check, "full", None, None
    fork, paths = _changed_with_fork(root, base)
    joined = "\n".join(paths)
    if fork is None:
        why = "no merge base with the base branch"
    elif any("\n" in p for p in paths):
        why = "a changed path holds a newline"
    elif len(joined.encode("utf-8")) > CHANGED_MAX:
        why = f"the changed paths are longer than {CHANGED_MAX} bytes"
    else:
        return fast, "round", None, dict(zip(ROUND_ENV, (joined, fork), strict=True))
    return check, "full", f"ran [commands] check: {why}", None


def _patch_command(
    root: Path, base: str, check: str, base_tree: str
) -> tuple[str, str, str | None, dict | None]:
    """`_round_command()` for a patch round (456 R12): `round_check`, told in `ROUND_ENV` the paths
    that differ from the round's `base_tree` and the change's fork, else `check`."""
    fast = _base_command(root, base, "round_check")
    if fast is None:
        return check, "full", None, None
    fork = _git(root, "merge-base", base, "HEAD")
    _, paths = _patch_diff(root, base_tree)
    joined = "\n".join(paths or [])
    if fork is None or paths is None:
        why = "no merge base with the base branch, or no diff git could read"
    elif any("\n" in p for p in paths):
        why = "a changed path holds a newline"
    elif len(joined.encode("utf-8")) > CHANGED_MAX:
        why = f"the changed paths are longer than {CHANGED_MAX} bytes"
    else:
        return fast, "round", None, dict(zip(ROUND_ENV, (joined, fork), strict=True))
    return check, "full", f"ran [commands] check: {why}", None


def risk_paths(paths: list[str], patterns: list[str]) -> list[str]:
    """The `paths` any of `patterns` names, in order: an entry ending in `/` names every path under
    it, any other is an fnmatch glob over the repo-relative path, its `*` crossing `/`. Copied
    from `sdlc.py`, and pinned to it by a test."""

    def named(p: str) -> bool:
        return any(
            p.startswith(pat) if pat.endswith("/") else fnmatch.fnmatchcase(p, pat)
            for pat in patterns
        )

    return [p for p in paths if named(p)]


def depth(
    root: Path,
    cfg: dict,
    rounds: list[dict],
    starts: list[int] = (),
    tier: int | None = None,
    excused: int | None = None,
    strayed: int | None = None,
) -> dict:
    """The depth this run reviews at, from the diff as it stands: `full` with no sensitive list
    (every run, as before there was a choice), when the diff touches a listed path, or once any
    round ran beyond `[light]` (a run never lightens); `light` otherwise. A round's place against
    `[light]`'s rounds is its place in its own run, counted from the newest restart at or before
    it (`starts`, the restarts' rounds), so a restart never deepens a light run. The tier says only
    which reviewers the light depth expects (`light_reviewers()`), never which depth runs, so a
    Tier 2's own test reviewer never counts as beyond `[light]`. Round `excused`, a light run's
    docs round (`docs_round()`), never counts as beyond `[light]` (271); round `strayed`, a docs
    round whose build left the docs, makes the run full before any reviewer has read it. Writes
    nothing."""

    def place(n: int) -> int:
        return n - max((s for s in starts if s <= n), default=1) + 1

    base = _base(root)
    listed = _sensitive(root, base) if base else []
    changed = _changed_paths(root, base) if base else []
    hit = risk_paths(changed, listed)
    light = {"reviewers": light_reviewers(cfg, tier), "rounds": cfg["light"]["rounds"]}
    beyond = any(
        place(r["round"]) > light["rounds"]
        or set(r["reviews"]) - set(light["reviewers"]) - set(JOINING)
        for r in rounds
        if r["round"] != excused
    )
    if not listed:
        level, why = "full", "the base branch lists no [review] sensitive paths"
    elif hit:
        shown = ", ".join(hit[:5]) + (f" and {len(hit) - 5} more" if len(hit) > 5 else "")
        level, why = "full", f"the diff touches sensitive path(s) {shown}"
    elif beyond:
        level, why = "full", "an earlier round ran at the full depth, and a run never lightens"
    elif strayed:
        level, why = "full", f"round {strayed}, the docs round, changed more than the docs"
    else:
        level, why = "light", "the diff touches no sensitive path"
    chosen = cfg if level == "full" else light
    return {"depth": level, "sensitive": hit, "why": why, "changed": changed,
            "reviewers": list(chosen["reviewers"]), "rounds": chosen["rounds"]}  # fmt: skip


def snapshot_path(folder: Path, n: int) -> Path:
    return folder / "build" / f"round-{n}.files"


def read_snapshot(folder: Path, n: int) -> dict[str, str] | None:
    """`build/round-<N>.files` as path → hash, or None when there is none."""
    return read_snapshot_file(snapshot_path(folder, n))


def read_snapshot_file(path: Path) -> dict[str, str] | None:
    """A snapshot file as path → hash, or None when there is none."""
    if not path.is_file():
        return None
    found = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        digest, sep, name = line.partition("  ")
        if sep and name:
            found[name] = digest
    return found


def reworked(folder: Path, n: int) -> list[str] | None:
    """The paths round `n`'s build changed since round `n - 1`'s, by their snapshots: every
    changed path in round 1. None when a snapshot is missing, so the reviewers read it all."""
    now = read_snapshot(folder, n)
    if now is None:
        return None
    if n == 1:
        return sorted(now)
    before = read_snapshot(folder, n - 1)
    if before is None:
        return None
    return sorted(p for p in set(now) | set(before) if now.get(p) != before.get(p))


# A round only answers wrote (257): `build/round-<N>.answered.md`, each answer's id on an
# `ANSWERED:` line, then the hash of the report as the last answer left it. Written by
# `agent --task decided` alone, vouched by the records ledger before it is written.
ANSWERED_RE = re.compile(r"^ANSWERED: (D\d+)\s*$")
ANSWER_REPORT_RE = re.compile(r"^REPORT: ([0-9a-f]{64})\s*$")


def answered_path(folder: Path, n: int) -> Path:
    return folder / "build" / f"round-{n}.answered.md"


def answered_text(ids: list[str], report: str) -> str:
    """The answered record for `ids`, the report's text as it stands being `report`."""
    lines = [f"ANSWERED: {i}" for i in ids] + [f"REPORT: {_record_digest(report)}"]
    return "\n".join(lines) + "\n"


def read_answered(folder: Path, n: int) -> dict | None:
    """Round `n`'s answered record as `{"decisions", "report"}`, or None when it is missing or a
    line of it won't read: the ids in order, then the one `REPORT:` line, last."""
    path = answered_path(folder, n)
    try:
        lines = [x for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]
    except (OSError, UnicodeDecodeError):
        return None
    if not lines or not (last := ANSWER_REPORT_RE.match(lines[-1])):
        return None
    ids = [m.group(1) if (m := ANSWERED_RE.match(x)) else None for x in lines[:-1]]
    if not ids or None in ids:
        return None
    return {"decisions": ids, "report": last.group(1)}


def answered_ids(root: Path, folder: Path) -> list[str]:
    """Every id a vouched answered record of any round names (`read_answered()`), each once, by
    round: the answers `agent --task decided` sent a builder session in the loop (456 R2)."""
    rounds = []
    for path in (folder / "build").glob("round-*.answered.md"):
        if (n := path.name[len("round-") : -len(".answered.md")]).isdigit():
            rounds.append(int(n))
    found: list[str] = []
    for n in sorted(rounds):
        got = read_answered(folder, n)
        if got and vouched(root, folder, answered_path(folder, n)):
            found += got["decisions"]
    return list(dict.fromkeys(found))


def record_answer(root: Path, folder: Path, report: Path, decided: str, before: str | None) -> bool:
    """Write round `report`'s answered record for `decided`, after the ledger vouches for it, and
    say whether it was written: when `decided` created the report (`before` None), or added to
    one whose record is vouched and holds the hash of `before`, the report before the append.
    Any other report holds work besides the answers, and gets none."""
    n = int(report.name[len("round-") : -len(".md")])
    path = answered_path(folder, n)
    ids = [decided]
    if before is not None:
        old = read_answered(folder, n)
        if old is None or old["report"] != _record_digest(before):
            return False
        if not vouched(root, folder, path):
            return False
        ids = list(dict.fromkeys([*old["decisions"], decided]))
    text = answered_text(ids, report.read_text(encoding="utf-8"))
    try:
        _vouch(root, folder, path, text)
    except OSError:
        return False
    path.write_text(text, encoding="utf-8", newline="\n")
    return True


# A round a person's direction, or a decided line's answer, was sent to (273 R3):
# `build/round-<N>.directed.md`, one `DIRECTED: <id>` line for each, `R<k>` or `D<k>`, `N` the
# round of the report the builder's reply went to. Written by `agent` after the reply is filed,
# vouched by the records ledger before it is written; it proves only that the prompt was sent.
DIRECTED_RE = re.compile(r"^DIRECTED: ([RD]\d+)\s*$")


def directed_path(folder: Path, n: int) -> Path:
    return folder / "build" / f"round-{n}.directed.md"


def read_directed(folder: Path, n: int) -> list[str] | None:
    """Round `n`'s directed record as its ids in order, or None when it is missing, empty, or a
    line of it won't read."""
    try:
        text = directed_path(folder, n).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None
    ids = [m.group(1) if (m := DIRECTED_RE.match(x)) else None for x in text.splitlines() if x]
    return ids if ids and None not in ids else None


def directed_ids(root: Path, folder: Path, lo: int, hi: int | None = None) -> list[str]:
    """Every id a vouched directed record of a round from `lo` to `hi` (no bound when None)
    names, each once, by round: what the builder session started at round `lo` was sent."""
    found: list[str] = []
    rounds = []
    for path in (folder / "build").glob("round-*.directed.md"):
        if (n := path.name[len("round-") : -len(".directed.md")]).isdigit():
            rounds.append(int(n))
    for n in sorted(rounds):
        if n < lo or (hi is not None and n > hi):
            continue
        ids = read_directed(folder, n)
        if ids and vouched(root, folder, directed_path(folder, n)):
            found += ids
    return list(dict.fromkeys(found))


def record_directed(root: Path, folder: Path, n: int, ids: list[str]) -> bool:
    """Add `ids` to round `n`'s directed record, after the ledger vouches for it, and say whether
    it was written. A record the ledger doesn't vouch for is no record: it is written anew."""
    path = directed_path(folder, n)
    old = (read_directed(folder, n) or []) if vouched(root, folder, path) else []
    text = "".join(f"DIRECTED: {i}\n" for i in dict.fromkeys([*old, *ids]))
    try:
        _vouch(root, folder, path, text)
    except OSError:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return True


# The reviewers who always review a round only answers wrote; the docs and UI reviewers join it
# by its delta, and security only when the whole list returns (`answer_round()`).
ANSWER_REVIEWERS = ("code", "test", "behaviour")


def answer_round(
    root: Path,
    folder: Path,
    cfg: dict,
    run: dict,
    rounds: list[dict],
    n: int,
    first: int,
    listed: list[str],
    docs: list[str],
) -> dict | None:
    """Round `n`'s reading as an answer's round (257), or None when it has no answered record:
    `reviewers`, the list the round is judged against, narrowed to what its delta (`reworked()`)
    calls for (`ANSWER_REVIEWERS`, the docs reviewer by `docs_review()` on the delta, the UI
    reviewers by `[ui] paths`, never security) only when every rule holds, else the run's whole
    list, the first rule that fails its `why`: the record vouched and bearing out the report as it
    stands, both snapshots there, round `n - 1` settled in this run (at or after `first`,
    complete, arbitrated) with no change kept, no path of the base branch's sensitive list
    (`listed`) touched, at most `ANSWER_DELTA_PATHS` paths, and someone left to review. `rounds`
    are read with their `complete` already judged up to round `n - 1`."""
    path = answered_path(folder, n)
    if not path.is_file():
        return None
    record = read_answered(folder, n)
    delta = reworked(folder, n)
    full = list(run["reviewers"])
    ids = record["decisions"] if record else []
    out = {"round": n, "narrowed": False, "decisions": ids, "delta": delta, "reviewers": full}
    report = folder / "build" / f"round-{n}.md"
    text = report.read_text(encoding="utf-8") if report.is_file() else None
    prev = next((r for r in rounds if r["round"] == n - 1), None)
    unarbitrated = (
        bool(prev)
        and prev["verified"] is None
        and any(v["verdict"] == "CHANGES" for v in prev["reviews"].values())
    )
    ui = cfg.get("ui") or {}
    borne = bool(record) and text is not None and record["report"] == _record_digest(text)
    if not borne or not vouched(root, folder, path):
        why = f"round {n}'s report holds work besides the answer"
    elif delta is None:
        why = f"no snapshot to read round {n}'s delta from"
    elif prev is None or n - 1 < first or not prev["complete"] or unarbitrated:
        why = f"round {n - 1} isn't a settled round of this run"
    elif (prev["verified"] or {}).get("kept"):
        why = f"round {n - 1} kept changes no rework made"
    elif hit := risk_paths(delta, listed):
        shown = ", ".join(hit[:5]) + (f" and {len(hit) - 5} more" if len(hit) > 5 else "")
        why = f"the delta touches sensitive path(s) {shown}"
    elif len(delta) > ANSWER_DELTA_PATHS:
        why = f"the delta changes {len(delta)} paths, past {ANSWER_DELTA_PATHS}"
    else:
        calls = set(ANSWER_REVIEWERS)
        if docs_review(docs, [], delta, root):
            calls.add("docs")
        if run.get("ui") and risk_paths(delta, ui.get("paths") or []):
            calls.update(UI_REVIEWERS)
        narrowed = [r for r in full if r in calls]
        if not narrowed:
            why = "no reviewer of this run is one an answer's delta calls for"
        else:
            shown = ", ".join(ids)
            why = f"round {n}'s only new work is the answer to {shown}, on {len(delta)} path(s)"
            out.update(narrowed=True, reviewers=narrowed)
    return out | {"why": why}


def docs_round(
    folder: Path, cfg: dict, rounds: list[dict], n: int, first: int, docs: list[str]
) -> dict | None:
    """Round `n`'s reading as a light run's docs round (271), or None when the run has none: one
    more rework after the last light round, reviewed by the docs reviewer alone. Due only when
    `[light] rounds` is below `rounds`, `n` is the round after the run's last light round
    (`first + [light] rounds`), and round `n - 1` is complete, arbitrated, keeps at least one
    change, every one on a reviewed doc (`docs`, by `_change_path()`), and is neither stuck nor
    untestable (`run_state.early_stop()`). `built` once round `n`'s report exists; `light` while
    it is unbuilt, or built with a delta (`reworked()`) neither empty nor reaching past `docs`.
    The depth is the caller's to read; `rounds` are read with `complete` judged up to `n - 1`."""
    light_rounds = cfg["light"]["rounds"]
    if light_rounds >= cfg["rounds"] or n != first + light_rounds:
        return None
    prev = next((r for r in rounds if r["round"] == n - 1), None)
    if not prev or not prev["complete"] or not prev["verified"]:
        return None
    kept = prev["verified"]["kept"]
    if not kept or any(_change_path(k["change"]) not in docs for k in kept):
        return None
    stuck, untestable = run_state.early_stop(folder, [r for r in rounds if r["round"] < n], first)
    if stuck or untestable:
        return None
    built = build_round(folder) >= n
    delta = reworked(folder, n) if built else None
    paths = ", ".join(sorted({_change_path(k["change"]) for k in kept}))
    out = {"round": n, "reviewers": ["docs"], "built": built, "delta": delta, "paths": paths}
    if not built:
        return out | {"light": True, "why": f"round {n - 1} kept changes to {paths} alone"}
    if delta is None:
        return out | {"light": False, "why": f"no snapshot to read round {n}'s delta from"}
    if not delta or set(delta) - set(docs):
        return out | {"light": False, "why": f"round {n}'s delta isn't the docs alone"}
    return out | {"light": True, "why": f"round {n} changed {', '.join(delta)} alone"}


def emit(out: dict, code: int = 0) -> int:
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return code


@memo_call
def cmd_config(root: Path) -> int:
    cfg, warnings = load_config(root)
    return emit({"config_file": str(CONFIG_FILE), **cfg, "warnings": warnings})


@command(
    "config",
    f"{CONFIG_FILE} over the defaults, as JSON",
)
def cli_config(root: Path, args) -> int:
    return cmd_config(root)


def behind_base(root: Path) -> dict:
    """`base`, the branch the change lands on, and `behind`, how many of its commits `HEAD`
    lacks: both None when there is no base branch. Reads only."""
    base = _base(root)
    count = _git(root, "rev-list", "--count", f"HEAD..{base}") if base else None
    return {"base": base, "behind": int(count) if count and count.isdigit() else None}


def _listed(names: list[str]) -> str:
    """`a`, `a and b`, `a, b and c`; `no reviewer` for none, which the config allows."""
    if not names:
        return "no reviewer"
    return names[0] if len(names) == 1 else f"{', '.join(names[:-1])} and {names[-1]}"


# The most lines a WAIT's dialog preview shows before it is cut (210).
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


# What `start --for build` says on Windows (330 R8), where Claude Code may give a headless session
# `PowerShell` and no `Bash`: a warning and the preview's last line, never a refusal.
SHELL_UNKNOWN = (
    "Shell: on Windows a headless agent session gets the Bash or the PowerShell tool by Claude "
    "Code's own settings, which the script can't read without a paid run; every factory agent "
    "that runs commands lists both, and a session given neither stops at its first evidence check"
)


def shell_note(platform: str) -> str | None:
    """`SHELL_UNKNOWN` on Windows (`win32`), else None: which shell a session gets is Claude Code's
    choice, read by nothing here, and `claude` is never run to learn it (330 R8)."""
    return SHELL_UNKNOWN if platform == "win32" else None


# What the build question and its preview add after the light depth's rounds where a light run
# can take its docs round (271).
DOCS_ROUND_CLAUSE = ", plus one docs-only round"


def _docs_round_can(start: dict) -> bool:
    """Whether a light run can take its docs round (`docs_round()`): `[light] rounds` below
    `rounds`, as `start` reads them."""
    return start["light"]["rounds"] < start["rounds"]


# The fields of a run a build's yes approves, as its question and preview name them (303 R2): with
# the base branch's `[commands] check` (and `round_check`, when set) and `[review] sensitive`,
# `run_digest()` hashes them.
RUN_KEYS = (
    "tier", "reviewers", "rounds", "light", "models_at", "max_runs", "mode", "ui", "efforts_at",
    "fable",
)  # fmt: skip


def run_digest(
    start: dict, check: str | None, sensitive: list[str], round_check: str | None = None
) -> str:
    """The SHA-256 of the run a yes approves (303 R2): a canonical JSON, keys sorted, of
    `start`'s `RUN_KEYS`, the gate `check` and the `sensitive` list, and the build rounds' gate
    `round_check` when the base branch sets one (321), so a digest from before the key still
    reads. Any other field of `start` (the change, its head) changes nothing."""
    row = {k: start.get(k) for k in RUN_KEYS} | {"check": check, "sensitive": list(sensitive)}
    if round_check is not None:
        row["round_check"] = round_check
    canon = json.dumps(row, sort_keys=True, ensure_ascii=False, default=str)
    return hashlib.sha256(canon.encode("utf-8")).hexdigest()


def _run_fields(
    root: Path, tier: int | None, folder: Path | None = None, fable: bool = False
) -> dict:
    """The run's `RUN_KEYS` for a change of `tier`, from the base branch's `factory.toml` alone,
    so a change and the seed it opened as read the same run, and a run approved before a fresh
    reads the base branch's config as a run started after it would. With the change's or seed's
    `folder`, each role's effort and the builder's Fable as `start` reads them (454 R12): on Fable
    when `fable` (`--model fable`, shown before its record) or the folder's record names the run,
    `fable` then its `chosen`, `round` and `roles`, else None."""
    base = _base(root)
    text = (_git(root, "show", f"{base}:{CONFIG_FILE.as_posix()}") if base else None) or ""
    cfg, _ = load_config(root, text=text)
    first = next_first(folder)
    chosen = fable or (folder is not None and fable_recorded(root, folder, first))
    models_at, efforts_at = run_models(root, folder, cfg, tier, chosen)
    offer = {"chosen": True, "round": first, "roles": list(FABLE_ROLES)} if chosen else None
    return {
        "tier": tier, "reviewers": cfg["reviewers"], "rounds": cfg["rounds"],
        "light": {**cfg["light"], "reviewers": light_reviewers(cfg, tier)},
        "models_at": models_at, "max_runs": max_runs(cfg), "mode": cfg["mode"], "ui": cfg["ui"],
        "efforts_at": efforts_at, "fable": offer,
    }  # fmt: skip


def build_question(start: dict, check: str | None, sensitive: list[str]) -> str:
    """The build gate's question, worded here so the skill never words its own, from `start`'s
    output and the base branch's `[commands] check` and `[review] sensitive`: the restart form for
    a `restart`, the upgraded form for an `upgraded` run, the spec-draft form for a `spec`, the
    plain form otherwise. The gate clause reads `, with no gate configured` with no check; the
    light parenthesis appears only with a sensitive list, since every run is full without one, and
    names the docs round only where one can run (`_docs_round_can()`); the
    UI clause only when `[ui]` has `serve`, `shoot` and `paths`, since no UI review runs without
    all three."""
    change, restart, upgraded = start["change"], start.get("restart"), start.get("upgraded")
    if restart:
        archive = restart["archive"]
        opening = (
            f"Send {change} back to the factory: decision.md kept as {archive}, the builder "
            f"rebuilds from round {restart['round']} with the approver's reasons"
        )
    elif upgraded:
        opening = (
            f"Write this spec and carry on {change}'s factory run as Tier 2: the builder, "
            f"resumed, rewrites plan.md against it and builds round {upgraded['round']}"
        )
    elif start.get("spec"):
        opening = (
            f"Write this spec and run the factory on {change}: the builder plans and builds it"
        )
    else:
        opening = f"Run the factory on {change}: the builder plans and builds it"
    if reask := start.get(REASK):
        opening = (
            f"Run the factory on {change} again, first asking {_listed(reask_roles(reask))} "
            f"afresh for round {reask['round']}'s reply (one fresh session each, a paid run)"
        )
    revise = "revise a requirement / " if upgraded or start.get("spec") else ""
    clauses = run_clauses(start, check, sensitive)
    rest = f"{revise}change the reviewers or rounds / no"
    # A restart's Fable answer (454 R10): first, with its reasons, when recommended.
    offer = start.get("fable") or {}
    if restart and offer.get("offered"):
        if offer["recommended"]:
            return (
                f"{opening}{clauses} Recommended: yes, on Fable, the builder on Fable, since "
                f"{_listed(offer['why'])} ({FABLE_SPEND}). (yes, on Fable / yes / {rest})"
            )
        return (
            f"{opening}{clauses} Or yes, on Fable, the builder on Fable ({FABLE_SPEND}). "
            f"(yes / yes, on Fable / {rest})"
        )
    return f"{opening}{clauses} (yes / {rest})"


def run_clauses(start: dict, check: str | None, sensitive: list[str]) -> str:
    """The build gate's run clauses, from the gate to `stage: test`, as `build_question()` and
    `seed_question()` both ask them: each starts `, `, and the last ends with the `?`."""
    restart, upgraded = start.get("restart"), start.get("upgraded")
    more = " more" if restart or upgraded else ""

    def rounds(n: int) -> str:
        return f"{n}{more} round{'s' if n != 1 else ''}"

    gate = (
        f", the base branch's gate {check} runs on each build before any reviewer "
        "(up to 2 fixes a round)"
        if check
        else ", with no gate configured"
    )
    review = f", {_listed(start['reviewers'])} review it in up to {rounds(start['rounds'])}"
    if sensitive:
        light = start["light"]
        n = light["rounds"]
        docs = (
            DOCS_ROUND_CLAUSE + " when the last keeps only doc changes,"
            if _docs_round_can(start)
            else ""
        )
        review += (
            f" (or {_listed(light['reviewers'])} in up to {n} round{'s' if n != 1 else ''}{docs} "
            "when the diff touches no sensitive path)"
        )
    ui = start["ui"]
    if ui.get("serve") and ui.get("shoot") and ui.get("paths"):
        review += (
            f", and, on a diff touching {', '.join(ui['paths'])}, the ui and ux reviewers, "
            f"which start {ui['serve']}"
        )
    # 454 R9: each role on Fable at the full depth, and what Fable spends.
    if on := on_fable(start):
        review += f", {_listed([role_name(r) for r in on])} on Fable ({FABLE_SPEND})"
    again = " again" if restart else ""
    runs = f"at most {start['max_runs']}{' more' if upgraded else ''} agent runs"
    # 308 R9: `precheck`, the step the run takes once the decision is in.
    tail = (
        f", an arbiter weighs each round's findings, the approver decides{again}, its acceptance "
        "checks run before stage: test when every command is on the read-only list, "
        f"{runs}, agents in {start['mode']}, all left uncommitted at stage: test?"
    )
    return f"{gate}{review}{tail}"


def build_preview(
    start: dict, check: str | None, spec: str | None = None, sensitive: list[str] = (),
    waits: list[dict] | None = None, note: str | None = None,
) -> str:  # fmt: skip
    """The build gate's dialog preview (210), from the same `start` output and base-branch check
    `build_question()` words the question from, so the two never disagree: the gate, each depth's
    rounds and reviewers, `max_runs`, every role's model at each depth, and, with a `restart`, the
    archive and the round, or, with `upgraded`, its record and `spec`, the spec.md it wrote. The
    docs round is named where the question names it (`_docs_round_can()`), with a `sensitive`
    list; with a hold, a `Waits on:` line first for each of `waits`. Cut to `PREVIEW_LINES`: the
    skill shows all of it above; a `note` (`shell_note()`) is its last line, after the cut."""
    gate = (
        f"Gate: {check}, on each build before any reviewer (up to 2 fixes a round)"
        if check
        else "Gate: no gate configured"
    )
    light = start["light"]
    rounds = (
        f"Rounds: full, up to {start['rounds']} ({_listed(start['reviewers'])}); light, up to "
        f"{light['rounds']} ({_listed(light['reviewers'])})"
        f"{DOCS_ROUND_CLAUSE if sensitive and _docs_round_can(start) else ''}; at most "
        f"{start['max_runs']} agent runs"
    )
    lines = [*holding.wait_lines(waits), gate, rounds]
    for level in ("full", "light"):
        models, efforts = start["models_at"][level], (start.get("efforts_at") or {}).get(level, {})
        lines.append(f"Models, {level}: " + ", ".join(
            " ".join([r, m, *([efforts[r]] if r in efforts else [])]) for r, m in models.items()
        ))  # fmt: skip
    if on := on_fable(start):
        lines.append(f"Fable: {', '.join(on)}; {FABLE_SPEND}")
    if restart := start.get("restart"):
        lines.append(
            f"Restart: decision.md kept as {restart['archive']}; the builder rebuilds from round "
            f"{restart['round']}"
        )
    if reask := start.get(REASK):
        lines += [
            f"Reask: {who}, round {reask['round']}: one fresh session, a paid run"
            for who in reask_roles(reask)
        ]
    if upgraded := start.get("upgraded"):
        lines.append(
            f"Upgraded: before round {upgraded['round']}, on {upgraded['decision']}: "
            f"{upgraded['answer']}"
        )
        lines += (spec or "").splitlines()
    cut = _preview_cut("\n".join(lines), None)
    return f"{cut}\n{note}" if note else cut


def on_fable(start: dict) -> list[str]:
    """Each role the run puts on Fable at the full depth (454 R9), by the person's word or the
    base branch's `[models]`."""
    full = (start.get("models_at") or {}).get("full") or {}
    return [r for r, m in full.items() if is_fable(m)]


def role_name(role: str) -> str:
    """A role as a question names it: `the code reviewer`, `the builder`."""
    return f"the {role} reviewer" if role in REVIEWERS else f"the {role}"


def reask_roles(reask: dict) -> list[str]:
    """Each role a reask asks afresh, as the build gate's question names it: `the code
    reviewer`, `the builder`."""
    return [role_name(r) for r in reask["roles"]]


def start_reask(root: Path, ident: str) -> dict | None:
    """The reask a rerun's yes approves (264 R12): `round` and `roles`, when the run's reading is
    a `stop` whose way is `reask`; None otherwise, or when it can't be read."""
    state, refusal = run_state.loop_state(root, ident, None)
    if refusal or state.get("next") != "stop" or state.get("way") != REASK:
        return None
    return {
        "round": max(mend_round(state, r) for r in state[REASK]),
        "roles": list(state[REASK]),
    }


def _upgraded_spec(root: Path, folder: Path) -> str:
    """The spec.md an upgraded run's `upgrade` wrote, for the build gate's preview: its
    Requirements, or, while it is still the scaffold, that the spec-writer's draft holds them."""
    path = folder / "spec.md"
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    if _scaffold(text):
        return (
            f"{path.relative_to(root).as_posix()} is still the scaffold upgrade wrote: the "
            "spec-writer's draft holds the requirements"
        )
    return _requirements_preview(text, path.relative_to(root))


def spec_question(root: Path, change: str) -> str:
    """The spec gate's question, worded here as `build_question()` is, so the skill never words
    its own: the folder its yes writes `spec.md` into, and the stage it moves to."""
    return (
        f"Write this as {work_rel(root)}/{change}/spec.md and advance the change to stage: design? "
        "(yes / revise a requirement)"
    )


# ---------------------------------------------------------------- what a build waits on (291)
# The code is `holding.py`'s, its docstring the rules; its constants stay here, for the pins.

# The hold's record: the ids the change waits on, and when it was held. `factory_records.py`
# holds a copy, pinned.
HELD = Path("runs") / "held.md"
HELD_RE = re.compile(r"^HELD: (.+?)\s*$")
# An approving hold (303): what its yes approves, the digest of the run it approved
# (`run_digest()`), and when `hold --release` spent it. `factory_records.py` copies the first and
# the last, pinned. Its `SINCE:` line reads with the step record's `SINCE_RE`, bound below.
APPROVES_RE = re.compile(r"^APPROVES: (build|spec)\s*$")
RUN_RE = re.compile(r"^RUN: ([0-9a-f]{64})\s*$")
RELEASED_RE = re.compile(r"^RELEASED: (\S+)\s*$")
# The other open changes the yes saw as overlaps the train absorbs (302 R9): a release never reads
# them as a new wait.
SEEN_RE = re.compile(r"^SEEN: (.+?)\s*$")
# How often `hold --wait` reads what the hold waits on, and the most it waits in one call (under
# the two hours a background command may run): past it, it prints the reading, still waiting.
HOLD_POLL = 30
HOLD_WAIT = 6600
# Where a hold may start: a change no builder has started.
HOLDS = {(1, "plan"), (2, "plan"), (2, "design")}
DEP_ID_RE = re.compile(r"[^\s\[\],'\"]+")
DEP_ITEM_RE = re.compile(r"^\s+-\s*(\S.*?)\s*$")
NAMED_SPAN_RE = re.compile(r"`([^`\n]+)`")
NAMED_TOKEN_RE = re.compile(r"[\w./-]+")
NAMED_EXT_RE = re.compile(r"\w\.[A-Za-z0-9]+$")


def depends_ids(text: str) -> list[str]:
    """The ids an intent's `depends_on:` names, as text, in order: `[288, 290]`, `288`, or a block
    list. Never through YAML, which reads `012` as octal."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return []
    for i, line in enumerate(lines[1:], 1):
        if line.strip() == "---":
            break
        key, sep, value = line.partition(":")
        if not sep or key.strip() != "depends_on":
            continue
        if value.strip():
            return DEP_ID_RE.findall(value)
        items = []
        for item in lines[i + 1 :]:
            if not (m := DEP_ITEM_RE.match(item)):
                break
            items += DEP_ID_RE.findall(m.group(1))
        return items
    return []


SYMBOL_SPAN_RE = re.compile(r"^(?:[A-Za-z_]\w*\.)*([A-Za-z_]\w*)(?:\(\))?$")
# A single-asterisk italic, which may cross one newline but never a blank line.
ITALIC_RE = re.compile(r"(?<![*\w])\*(?![\s*])((?:[^*\n]|\n(?![ \t]*\n))+?)(?<!\s)\*(?![*\w])")
# Stands for a `*` inside a code span while the italics are read, so it opens or closes none.
CODE_STAR = "\0"
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
DEF_RE = re.compile(
    r"^(\s*)(?:export\s+(?:default\s+)?)?(?:async\s+)?(?:def|class|function)\s+([A-Za-z_$][\w$]*)"
)
TOP_NAME_RE = re.compile(r"^([A-Za-z_]\w*)\s*(?::(?!:)|=(?!=))")
DATA_SUFFIXES = (".toml", ".yaml", ".yml", ".json")


HUNK_RE = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+", re.M)


# The words `holding.release_state()` opens a `why` with when an approving hold's changes are still
# open: its own condition, never a reason to spend its yes (421).
STILL_WAITS = "still waits on "


def only_waiting(why: list[str]) -> bool:
    """Whether an approving hold's `why` (`holding.release_state()`) says only that it still
    waits on its changes (`STILL_WAITS`): no other reason, so its yes still stands (421)."""
    return bool(why) and all(w.startswith(STILL_WAITS) for w in why)


@memo_call
def cmd_start(root: Path, ident: str, purpose: str, model: str | None = None) -> int:
    """Whether a factory step may start on this change now, and what it will run with
    (`_start_out()`); with none refused, what the change closes, recorded in the ledger. An
    approving hold that doesn't start (`released.starts` false) leads to the question, so its yes
    is spent first (`spend_hold()`, 303 D5), its stamp `released.voided`: whatever the person
    answers now is the answer, and a cause that clears later starts nothing. A hold whose only
    reason is that it still waits on its changes (`only_waiting()`) is left unspent, so
    it still starts by itself once they land (421). Never under autopilot, which asks nothing.
    `model` `fable` shows the run with the builder on Fable (454 R8), recorded by `fable` after the
    yes, never here. A spec or a build that may start gives `notes`, the design notes' absolute
    path in this checkout (`CHANGE_NOTES`), whether they exist and their lines, having made
    `.sdlc/reports/` ignore itself first, so notes the supervisor writes there are never
    committed (486 R7); null otherwise."""
    out, folder = _start_out(root, ident, purpose, fable=model == FABLE)
    released = out.get("released")
    asks = released and not released["starts"] and not only_waiting(released["why"])
    if asks and not out["refusals"] and not autopilot_running(root):
        # A stop that asks spends the yes (303 D5): the answer to the question it asks wins. A
        # hold only still waiting on its changes isn't one: its yes still stands (421).
        try:
            released["voided"] = holding.spend_hold(root, folder)
        except OSError as e:
            out["refusals"].append(f"couldn't spend the hold's yes before asking again: {e}")
    if not out["refusals"]:
        # What the change closes, fixed before any agent can edit its intent (219).
        try:
            record_closes(root, folder)
        except OSError as e:
            out["refusals"].append(f"couldn't record the intent's closes: in the ledger: {e}")
    # Where the supervisor may write the design notes, ignored by git before they exist (486 R7).
    out["notes"] = None
    if purpose in ("spec", "build") and not out["refusals"]:
        _reports(root)
        out["notes"] = _notes(root / CHANGE_NOTES, str(root.resolve() / CHANGE_NOTES))
    return emit(out, 1 if out["refusals"] else 0)


def _start_out(
    root: Path, ident: str, purpose: str, fable: bool = False
) -> tuple[dict, Path | None]:
    """`start`'s reading, and the change folder, writing nothing: `hold --release`, `hold --wait`
    and the landing's `released_by()` read a change as `start` would. With `fable`, the run
    `--model fable` names, or why it can't (`fable_refusals()`, 454 R8); `fable` (the command)
    reads it the same way."""
    cfg, warnings = load_config(root)
    out: dict = {"change": None, "folder": None, "for": purpose, "tier": None, "stage": None}
    out.update(head=_git(root, "rev-parse", "--short", "HEAD"), **cfg, max_runs=max_runs(cfg))
    out.update(behind_base(root), warnings=warnings, refusals=[], question=None, preview=None)
    out["instructions"] = []
    out["fable"] = None
    out["patch"] = None
    # A `claude` newer than the one whose rule matching was rechecked, as the last per-command
    # session found it (425): said once, never a refusal.
    where = _slot_dir(root)
    with suppress(OSError, UnicodeDecodeError):
        seen = (where / CLAUDE_SEEN).read_text(encoding="utf-8") if where is not None else ""
        if rules := seen_note(seen):
            out["warnings"].append(rules)
    folder, refusal = find_change(root, ident)
    if refusal:
        out["refusals"].append(refusal)
        return out, None
    meta = frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    tier = int(meta["tier"]) if meta.get("tier", "").isdigit() else None
    stage = meta.get("stage") or None
    out.update(change=folder.name, folder=str(folder), worktree=str(root), tier=tier, stage=stage)
    # The person's open instructions naming the change (434 R10): read, and never acted on.
    lines, problems = open_instructions(root, out["base"])
    out["instructions"] = instructions_naming(lines, folder.name)
    out["warnings"] += problems
    # A Tier 2 at `plan` has no spec yet: the spec-writer drafts it before the run's gate.
    out["spec"] = purpose == "build" and (tier, stage) == (2, "plan")
    # A run upgraded to Tier 2 part way: the gate's question is asked in its upgraded form.
    upgrade, _ = read_upgrade(folder)
    keys = ("round", "decision", "answer")
    out["upgraded"] = {k: upgrade[k] for k in keys} if upgrade else None
    # The light depth's reviewers for this change's tier, as `depth()` will expect them.
    out["light"] = {**cfg["light"], "reviewers": light_reviewers(cfg, tier)}
    # A park the run left (222 R11): reported, with whether it is past its deadline, so the skill
    # clears an expired one after the yes; written by nothing here.
    out["parked"] = parking.park_now(root, folder, cfg, _clock()) if purpose == "build" else None
    if purpose == "build" and stage in ("test", "shipped") and tier in (1, 2):
        # Another build round, a patch round (456 R9): a READY, an ESCALATE with only answers to
        # build, or a change a train put back; written only by `patch`, after the yes.
        patch, why = patch_offer(root, folder, stage)
        if patch:
            out["patch"] = patch
        elif stage == "shipped":
            out["refusals"].append(why or f"{folder.name} is shipped: there is nothing to build")
        else:
            # An escalated change, sent back: reported here, written only by `restart`, after
            # the yes.
            restart, why = restart_state(folder)
            if restart:
                out["restart"] = restart
            else:
                out["refusals"].append(why)
    elif (tier, stage) not in STARTS[purpose]:
        allowed = " or ".join(f"tier {t} at stage: {s}" for t, s in sorted(STARTS[purpose]))
        out["refusals"].append(
            f"{purpose} starts from {allowed}; {folder.name} is tier {tier} at stage: {stage}"
        )
        if purpose == "spec" and tier == 1:
            out["refusals"].append("a Tier 1 change has no spec: its intent's Approach is the spec")
    if fable:
        out["refusals"] += fable_refusals(root, purpose, stage, out)
    # Each role's model and effort, at either depth, so the gate shows the run's cost before it
    # starts: the builder on Fable by `--model fable`, or by the person's record for the run
    # (454 R8, R11), so a rerun inside a Fable run shows it too.
    restart = out.get("restart")
    first = restart["round"] if restart else next_first(folder)
    chosen = fable or (purpose == "build" and fable_recorded(root, folder, first))
    out["models_at"], out["efforts_at"] = run_models(root, folder, cfg, tier, chosen)
    if fable:
        # The round `fable_recorded()` is asked about above, so what `fable` records is read back
        # (456 R26): the restart's round, else the run's first, never one past the newest.
        out["fable"] = fable_offer(True, first)
    elif restart and purpose == "build":
        offered = not chosen and not is_fable(model_for("builder", cfg, tier, "full"))
        why = fable_reasons(root, ident, folder, restart) if offered else []
        out["fable"] = fable_offer(False, restart["round"], offered, why)
    # Each gate's question, worded by the script. The build gate's gate and depth clauses are the
    # base branch's, so with none it refuses rather than say there is no gate.
    if purpose == "spec" and not out["refusals"]:
        out["question"] = spec_question(root, folder.name)
    if purpose == "build" and not out["refusals"] and out["base"] is None:
        out["refusals"].append("no base branch: set [git] base in .sdlc/config.toml")
    # A stop a rerun alone can't clear (264): its reask is named by this yes, and run after it.
    building = purpose == "build" and stage == "build" and not out["refusals"]
    if building and (reask := start_reask(root, ident)):
        out[REASK] = reask
    out["waits_on"], out["hold"], out["released"] = [], None, None
    if purpose == "build" and not out["refusals"] and out["patch"]:
        base = out["base"]
        check = _base_command(root, base, "round_check") or _base_check(root, base)
        out["question"] = patch_question(folder.name, out["patch"], check)
        out["preview"] = patch_preview(folder.name, out["patch"], check)
    elif purpose == "build" and not out["refusals"]:
        base = out["base"]
        check = _base_check(root, base)
        deps = depends_ids((folder / "intent.md").read_text(encoding="utf-8"))
        out["waits_on"], warned = holding.waits_on(
            root, base, deps, folder.name, holding.change_texts(folder)
        )
        out["warnings"] += warned
        fresh = (tier, stage) in HOLDS and not (out.get("restart") or out["upgraded"])
        out["question"] = build_question(out, check, _sensitive(root, base))
        if out["waits_on"] and fresh and not out.get(REASK):
            run = run_digest(
                _run_fields(root, tier, folder, fable), check, _sensitive(root, base),
                _base_command(root, base, "round_check"),
            )  # fmt: skip
            out["question"], out["hold"] = holding.held_question(
                out["question"], out["waits_on"], folder.name, seed=False, run=run
            )
        waits = out["waits_on"] if out["hold"] else None
        spec = _upgraded_spec(root, folder) if out["upgraded"] else None
        note = shell_note(sys.platform)
        out["warnings"] += [note] if note else []
        out["preview"] = build_preview(
            out, check, spec, _sensitive(root, base), waits=waits, note=note
        )
        # The preview the Fable answer carries (454 R8, R10): the run as shown, or, offered on a
        # restart, the run with the builder on Fable.
        if offer := out["fable"]:
            if offer["chosen"]:
                offer["preview"] = out["preview"]
            elif offer["offered"]:
                models, efforts = run_models(root, folder, cfg, tier, True)
                offer["preview"] = build_preview(
                    {**out, "models_at": models, "efforts_at": efforts}, check, spec,
                    _sensitive(root, base), waits=waits, note=note,
                )  # fmt: skip
        # An approving hold, read only where a hold may stand; a spent one approves nothing.
        if (tier, stage) in HOLDS and holding.held_approves(folder):
            out["released"] = holding.release_state(root, folder, out)
    return out, folder


@command(
    "start",
    "whether a factory step may start on the change",
    arg("id"),
    arg("--for", dest="purpose", choices=sorted(STARTS), required=True),
    arg("--model", choices=[FABLE], help="show the run with its builder on Fable (454)"),
)
def cli_start(root: Path, args) -> int:
    if ENTRY_ID_RE.match(args.id):
        # A register id: the seed form, which opens no change before the yes (261 R4).
        return cmd_seed_start(root, args.id, args.purpose, args.model)
    return cmd_start(root, args.id, args.purpose, args.model)


def opening(lines: list[str], regex: re.Pattern) -> tuple[int, re.Match] | None:
    """A reply's answer line, `(index, match)`, or None: its first line when that matches;
    otherwise the first line that does, when every line that matches names the same answer, the
    prose before it kept where it stands; otherwise (none, or lines that disagree) no answer. The
    one reader of a verdict or a decision: `board.py` and `sdlc.py` read with copies, pinned by
    a shared table of cases (`tests/fixtures/opening-cases.json`)."""
    if lines and (m := regex.match(lines[0])):
        return 0, m
    found = [(i, m) for i, line in enumerate(lines) if (m := regex.match(line))]
    if found and len({m.group(1) for _, m in found}) == 1:
        return found[0]
    return None


def read_rounds(
    folder: Path, reviewers: list[str], kind: str = "round", unrun: dict[str, str] | None = None
) -> tuple[list[dict], list[str]]:
    """Every `reviews/round-<N>/`, in order (the landing's `reviews/land-<n>/` with `kind`
    `land`): each reviewer's verdict, the changes it asks for, the pre-existing problems it found
    and its nits, the arbiter's answer when there is one, and whether the round is complete for
    `reviewers`, the ones the run's depth expects. A file with no verdict `opening()` reads is a
    problem, never a guess; so is a reply `unrun` lists (`{reply path from the folder: why}`,
    `unrun_replies()`, 419 R8), whose session ran nothing its verdict could rest on: left out,
    never counted."""
    unrun = unrun or {}
    base = folder / "reviews"
    found = []
    problems = []
    cut = len(kind) + 1
    dirs = [p for p in base.glob(f"{kind}-*") if p.is_dir() and p.name[cut:].isdigit()]
    for path in sorted(dirs, key=lambda p: int(p.name[cut:])):
        n = int(path.name[cut:])
        reviews = {}
        for role in REVIEWERS:
            file = path / f"{role}.md"
            if not file.is_file():
                continue
            rel = f"reviews/{kind}-{n}/{role}.md"
            if rel in unrun:
                problems.append(unrun_problem(rel, unrun[rel]))
                continue
            lines = file.read_text(encoding="utf-8").splitlines()
            answer = opening(lines, VERDICT_RE)
            if not answer:
                problems.append(_no_verdict(n, role, kind))
                continue
            at, m = answer
            after = lines[at + 1 :]
            changes = [c.group(1) for c in map(CHANGE_RE.match, after) if c]
            if m.group(1) == "CHANGES" and not changes:
                # Nothing to verify or rework: its reviewer's to give again (419 R1).
                problems.append(_bare_changes(n, role, kind))
                continue
            preexisting = [c.group(1) for c in map(PREEXISTING_RE.match, after) if c]
            nits = [read_nit(c.group(1)) for c in map(FINDING_NIT_RE.match, after) if c]
            reviews[role] = {"verdict": m.group(1), "changes": changes, "preexisting": preexisting,
                             "nits": nits}  # fmt: skip
        verified, wrong = read_verified(
            path / VERIFIED, n, reviews, f"reviews/{kind}-{n}/{VERIFIED}"
        )
        problems += wrong
        complete = set(reviewers) <= set(reviews)
        found.append({"round": n, "kind": kind, "reviews": reviews, "complete": complete,
                      "verified": verified})  # fmt: skip
    return found, problems


def read_nit(line: str) -> dict:
    """A `- NIT:` line's text and its weights (`NIT_WEIGHT_RE`): `theme`, `cost` and `value`, each
    None when the line has none the rubric reads, its text then as written."""
    m = NIT_WEIGHT_RE.match(line)
    if not m:
        return {"text": line, "theme": None, "cost": None, "value": None}
    return {"text": m.group(1), "theme": m.group(2), "cost": m.group(3), "value": m.group(4)}


def _no_verdict(n: int, role: str, kind: str = "round") -> str:
    """The problem a round's reply with no verdict `opening()` reads is (none first, and none
    that all its verdict lines agree on), word for word as the board shows it."""
    return (
        f"reviews/{kind}-{n}/{role}.md holds no VERDICT: PASS or VERDICT: CHANGES the script "
        "reads (first, or the only answer it gives)"
    )


def _bare_changes(n: int, role: str, kind: str = "round") -> str:
    """The problem a round's reply is when its verdict is CHANGES and it lists no change (419)."""
    return f"reviews/{kind}-{n}/{role}.md says VERDICT: CHANGES but {NO_CHANGE_LINE}"


# The words a bare CHANGES problem holds, its mend's cause marker (`MEND_MARKERS`).
NO_CHANGE_LINE = "lists no - CHANGE: line"


def bare_changes(path: Path) -> bool:
    """Whether a reply's verdict `opening()` reads is CHANGES with no `- CHANGE:` line after it
    (419 R1): nothing to arbitrate or rework, which a mend may ask the reviewer to give again."""
    if not path.is_file():
        return False
    lines = path.read_text(encoding="utf-8").splitlines()
    answer = opening(lines, VERDICT_RE)
    if not answer or answer[1].group(1) != "CHANGES":
        return False
    return not any(map(CHANGE_RE.match, lines[answer[0] + 1 :]))


def unread_problem(n: int, role: str, kind: str, path: Path) -> str:
    """The problem a reply `verdict_unread()` names is, word for word as the round's reading
    says it, so a stop's mendable problem and the round's are one string: a bare CHANGES's
    (`_bare_changes()`), else `_no_verdict()`'s."""
    return _bare_changes(n, role, kind) if bare_changes(path) else _no_verdict(n, role, kind)


# The note of each reviewer reply whose session couldn't run its commands for the machine's room
# (419 R7): `<reply path from the folder>: <k> of <n> commands refused for room` a line, written by
# `agent` alone from the session's stream (`unrun_reply()`, `_note_unrun()`), vouched in the
# records ledger, and read by `verdicts` and `land-verdicts` (`unrun_replies()`).
UNRUN = Path("runs") / "unrun"
# Why every reply stops when `UNRUN` is there and the records ledger doesn't vouch for it (R9).
UNRUN_FORGED = f"{UNRUN.as_posix()} isn't a record the script wrote: remove it, then rerun"
# Why every reply stops when the ledger once vouched for `UNRUN` and it is now edited or gone
# (421): removing it can't clear that, so the way out is the version the script wrote, kept as the
# copy `runs/edited.md` names when a session changed it, or the landing by hand.
UNRUN_CHANGED = (
    f"{UNRUN.as_posix()} was changed or removed after the script wrote it: restore the version "
    f"the script wrote (the {UNRUN.as_posix()}.<session>.before copy runs/edited.md names), then "
    "rerun; with no copy, ship it by hand"
)
# The words an unrun reply's problem holds, its mend's cause marker (`MEND_MARKERS`) and the sign
# a mend or reask reads to tell it the `unrun` part (`unrun_told()`).
UNRUN_MARK = "its commands were refused for the machine's room, so its verdict isn't read"


def unrun_problem(rel: str, why: str) -> str:
    """The problem a reply `runs/unrun` lists is (419 R8): its path, why, and `UNRUN_MARK`."""
    return f"{rel}: {why}: {UNRUN_MARK}"


def unrun_told(problems: list[str], where: str) -> bool:
    """Whether `problems` name the reply at `where` (its path from the folder) unrun (419 R11)."""
    return any(p.startswith(f"{where}: ") and UNRUN_MARK in p for p in problems)


def read_unrun(text: str) -> dict[str, str]:
    """`UNRUN`'s text as `{reply path from the folder: why}`, a later line for a reply over an
    earlier one, a line with no `: ` skipped. Pure; `factory_records.py`'s copy is pinned to it."""
    found = {}
    for line in text.splitlines():
        rel, sep, why = line.partition(": ")
        if sep:
            found[rel] = why
    return found


def unrun_replies(root: Path, folder: Path) -> tuple[dict[str, str], str | None]:
    """The replies `UNRUN` lists, `{reply path from the folder: why}`, and a problem when the note
    is there and the records ledger doesn't vouch for it (419 R9), so a line deleted by hand never
    lets a reply's verdict count, or when it is gone after the ledger vouched for it (421), since
    the script never removes it; else None. The problem is `UNRUN_CHANGED` once the ledger ever
    vouched for a version, whose way out is restoring it, else `UNRUN_FORGED`, whose way out is
    removing it. No note ever written, no reply, no problem."""
    path = folder / UNRUN
    ever = ever_vouched(root, folder, UNRUN.as_posix())
    if not path.exists():
        return {}, UNRUN_CHANGED if ever else None
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        text = ""
    if vouched(root, folder, path):
        return read_unrun(text), None
    return read_unrun(text), UNRUN_CHANGED if ever else UNRUN_FORGED


def _note_unrun(root: Path, folder: Path, target: Path, why: str | None) -> None:
    """`UNRUN` with the reply at `target`'s line dropped, and, when `why` is given (this run's
    session was unrun, `unrun_reply()`), its line added (419 R7), as `evidence._note_unrecorded()`
    keeps `runs/unrecorded`: each version vouched in the records ledger before it is written, a
    note the ledger doesn't vouch for kept unvouched, so the stop it is survives another reply's
    run, as is one written where a vouched note was removed (421), and a note that can't be
    written left."""
    path = folder / UNRUN
    rel = target.relative_to(folder).as_posix()
    try:
        old = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        lines = [line for line in old if not line.startswith(f"{rel}: ")]
        fresh = not path.exists() and not ever_vouched(root, folder, UNRUN.as_posix())
        trusted = fresh or vouched(root, folder, path) or (bool(old) and not lines)
        if why is not None:
            lines.append(f"{rel}: {why}")
        if lines or path.is_file():
            text = "".join(f"{line}\n" for line in lines)
            if trusted:
                with suppress(OSError):
                    _vouch(root, folder, path, text)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")
    except (OSError, UnicodeDecodeError):
        pass


def preamble(path: Path) -> bool:
    """Whether a reply holds verdict lines but `opening()` reads none: lines that disagree, none
    of them first, which the run may mend once by asking again. Never read as either verdict."""
    return _disagrees(path, VERDICT_RE)


def _disagrees(path: Path, regex: re.Pattern) -> bool:
    if not path.is_file():
        return False
    lines = path.read_text(encoding="utf-8").splitlines()
    return any(map(regex.match, lines)) and opening(lines, regex) is None


def unanswered(path: Path, regex: re.Pattern) -> bool:
    """Whether a reply holds no line `regex` reads at all (301): a session that ended before its
    answer, or an answer run onto a line of prose. Beside `_disagrees()`, never part of it; a
    missing reply is neither, its role still to run."""
    if not path.is_file():
        return False
    return not any(map(regex.match, path.read_text(encoding="utf-8").splitlines()))


def verdict_unread(path: Path) -> bool:
    """Whether a reviewer's reply has no verdict the round can use and a mend may ask for one:
    verdict lines that disagree (`preamble()`), none at all (`unanswered()`), or a CHANGES that
    lists no change (`bare_changes()`, 419)."""
    return preamble(path) or unanswered(path, VERDICT_RE) or bare_changes(path)


def reviewer_told(problems: list[str], folder: Path, reply: Path) -> str:
    """A reviewer's mend or reask words for the stop's `problems`: the `unrun` part when they name
    its reply unrun (419 R11), chosen first, since an unrun reply may be unread too; else
    `verdict_told()`'s for a reply with no verdict read; else the evidence mend's."""
    where = reply.relative_to(folder).as_posix()
    if unrun_told(problems, where):
        return prompt_part("mend", "unrun")
    return verdict_told(reply) if verdict_unread(reply) else evidence_mend(problems, where)


def verdict_told(path: Path) -> str:
    """The mend's words for a reply `verdict_unread()` names, saying which the script found."""
    if bare_changes(path):
        return prompt_part("mend", "no-change")
    return prompt_part("mend", "verdict" if preamble(path) else "no-verdict")


def asked_changes(reviews: dict) -> list[tuple[str, str, str]]:
    """The changes a round's `CHANGES` verdicts ask for, as `(id, role, text)`: each `(role,
    text)` once, numbered `C1`… in `REVIEWERS` order (any other role after, by name), then each
    file's line order. The arbitrate prompt and `read_verified()` both number from here, so an id
    means the same change to the arbiter and to the script."""
    roles = [r for r in REVIEWERS if r in reviews] + sorted(set(reviews) - set(REVIEWERS))
    asked = dict.fromkeys(
        (role, c)
        for role in roles
        if reviews[role]["verdict"] == "CHANGES"
        for c in reviews[role]["changes"]
    )
    return [(f"C{i}", role, c) for i, (role, c) in enumerate(asked, 1)]


def _change_lead(change: str) -> str | None:
    """A `CHANGE:`'s `path:line` lead, `src/a.py:42: what` → `src/a.py:42`, or None without one."""
    parts = finding_pass("", change)[1].split(":", 2)
    if len(parts) < 3 or not parts[1].strip().isdigit():
        return None
    return f"{_change_path(change)}:{parts[1].strip()}"


def _resolve(role: str, text: str, asked: list, label: str) -> tuple[str | None, str]:
    """The asked change an answer in round `label` (`round 1`, `land-1`) names, by its id, else its
    exact text, else a `path:line` lead only one of its role's changes has: the reviewer's text, or
    None and why it names none."""
    if m := ID_RE.match(text):
        ident = f"C{m.group(1)}"
        match = next((a for a in asked if a[0] == ident), None)
        if not match:
            return None, f"{ident}, which no change of {label} is"
        if match[1] != role:
            return None, f"{ident}, which is {match[1]}'s change, not {role}'s"
        return match[2], ""
    if any(a[1:] == (role, text) for a in asked):
        return text, ""
    lead = _change_lead(text)
    leads = [a[2] for a in asked if a[1] == role and lead and _change_lead(a[2]) == lead]
    if len(leads) == 1:
        return leads[0], ""
    if len(leads) > 1:
        return None, f"{text}, whose lead {lead} {len(leads)} of {role}'s changes open with"
    return None, f"{text}, which no review of {label} asks for"


def read_verified(
    path: Path, n: int, reviews: dict, where: str | None = None
) -> tuple[dict | None, list[str]]:
    """The arbiter's `KEPT` and `DROPPED` lines for round `n`, or None before it answered. Each
    answer is resolved to the change it names (`_resolve()`) and carries the reviewer's text, so
    every reader sees the change as it was asked. Every `CHANGE:` the round's `CHANGES` verdicts
    ask for is answered exactly once, and every answer names one: anything else is a problem, so
    no change is reworked or dropped unread. `where` names the file in a problem: a build round's
    unless a landing round's is given."""
    if not path.is_file():
        return None, []
    asked = asked_changes(reviews)
    where = where or f"reviews/round-{n}/{VERIFIED}"
    # The round's kind is its folder's: a landing round's is `land-<n>`, never a build round's.
    label = f"land-{n}" if path.parent.name == f"land-{n}" else f"round {n}"
    kept, dropped, problems = [], [], []
    for line in path.read_text(encoding="utf-8").splitlines():
        if m := KEPT_RE.match(line):
            role, text, why = m.group(1), m.group(2), None
        elif m := DROPPED_RE.match(line):
            change, sep, why = m.group(2).rpartition(DROP_WHY)
            role, text, why = m.group(1), (change if sep else m.group(2)).strip(), why.strip()
        else:
            continue
        change, wrong = _resolve(role, text, asked, label)
        if change is None:
            problems.append(f"{where} answers {role}: {wrong}")
            continue
        if why is None:
            kept.append({"role": role, "change": change})
        else:
            dropped.append({"role": role, "change": change, "why": why})
    answered = [(a["role"], a["change"]) for a in kept + dropped]
    problems = [
        f"{where} answers {role}: {c} {answered.count((role, c))} times, not once"
        for _, role, c in asked
        if answered.count((role, c)) != 1
    ] + problems
    return {"kept": kept, "dropped": dropped}, problems


def ui_review(cfg: dict, rounds: list[dict], changed: list[str]) -> bool:
    """Whether the UI reviewers join: `[ui]` is complete and the diff touches one of its `paths`,
    or an earlier round already ran them, so a run that looked at the page keeps looking."""
    ui = cfg.get("ui", {})
    if not ui_complete(ui):
        return False
    ran = any(set(r["reviews"]) & set(UI_REVIEWERS) for r in rounds)
    return ran or bool(risk_paths(changed, ui["paths"]))


def _rounds_at_depth(root: Path, folder: Path, cfg: dict) -> tuple[list[dict], list[str], dict]:
    """The rounds, their problems and the run's depth, each round's `complete` judged against the
    reviewers that depth expects, the UI reviewers among them when they join (`ui_review()`) and
    the docs reviewer when it does (`docs_review()`), and
    its `start` whether a restart or the upgrade starts a run there; and the newest restart
    (`restart`, or None) and the upgrade (`upgrade`, or None), whose round starts the run, the
    newer of the two; and the docs round's reading (`docs_round`, or None, 271), a round complete
    once its docs reviewer replied and never beyond `[light]`; and the replies `runs/unrun` lists
    (`unrun`, 419), each left out of its round, an unvouched note a problem (`UNRUN_FORGED`,
    `UNRUN_CHANGED`)."""
    unrun, forged = unrun_replies(root, folder)
    rounds, problems = read_rounds(folder, cfg["reviewers"], unrun=unrun)
    problems += [forged] if forged else []
    restarts, wrong = read_restarts(folder)
    problems += wrong
    upgrade, wrong = read_upgrade(folder)
    problems += wrong
    starts = [r["round"] for r in restarts] + ([upgrade["round"]] if upgrade else [])
    for r in rounds:
        r["start"] = r["round"] in starts
    restart = restarts[-1] if restarts else None
    first = max(restart["round"] if restart else 1, upgrade["round"] if upgrade else 1)
    base = _base(root)
    docs = reviewed_docs(root, base) if base else []
    listed = _sensitive(root, base) if base else []
    tier = change_tier(folder)
    # The one round that may be a light run's docs round (271), read as one at first: the depth
    # and each round's `complete` are judged with it excused, then read again without it when
    # it turns out not to be one, once it is built or reviewed.
    n = first + cfg["light"]["rounds"]
    run = depth(root, cfg, rounds, starts, tier, excused=n)
    _judge_rounds(root, folder, cfg, run, rounds, first, listed, docs)
    reading = docs_round(folder, cfg, rounds, n, first, docs) if run["depth"] == "light" else None
    there = build_round(folder) >= n or any(r["round"] == n for r in rounds)
    if there and not (reading and reading["light"]):
        strayed = n if reading else None
        run = depth(root, cfg, rounds, starts, tier, strayed=strayed)
        _judge_rounds(root, folder, cfg, run, rounds, first, listed, docs)
        reading = None
    run["docs_round"] = reading
    if reading:
        for r in rounds:
            if r["round"] == n:
                r["complete"] = set(reading["reviewers"]) <= set(r["reviews"])
    run["restart"], run["upgrade"] = restart, upgrade
    run["unrun"] = unrun
    return rounds, problems, run


def _judge_rounds(
    root: Path,
    folder: Path,
    cfg: dict,
    run: dict,
    rounds: list[dict],
    first: int,
    listed: list[str],
    docs: list[str],
) -> None:
    """Add to `run` the reviewers that join it, the UI reviewers (`ui_review()`) and the docs
    reviewer (`docs_review()`), and each answer's round's reading (`answered`), and judge each
    round's `complete` against them, in place."""
    run["ui"] = ui_review(cfg, rounds, run["changed"])
    if run["ui"]:
        run["reviewers"] += [r for r in UI_REVIEWERS if r not in run["reviewers"]]
    run["docs"] = docs_review(docs, rounds, run["changed"], root)
    if run["docs"] and "docs" not in run["reviewers"]:
        run["reviewers"].append("docs")
    # Each round only answers wrote is judged against its own reading (257), in order, so the
    # round after reads this one's `complete` as judged.
    run["answered"] = {}
    for n in sorted({r["round"] for r in rounds} | {build_round(folder)} - {0}):
        reading = answer_round(root, folder, cfg, run, rounds, n, first, listed, docs)
        if reading:
            run["answered"][n] = reading
        expected = reading["reviewers"] if reading else run["reviewers"]
        for r in rounds:
            if r["round"] == n:
                r["complete"] = set(expected) <= set(r["reviews"])


def finding_pass(role: str, text: str) -> tuple[str, str]:
    """A reviewer's finding's pass and its text: the `[<pass>] ` it opens with, taken off, when
    the pass is one of the four, else its role's and the text as written."""
    m = PASS_TAG_RE.match(text)
    if m and m.group(1) in PASSES:
        return m.group(1), m.group(2)
    return ROLE_PASS.get(role, "correctness"), text


def _change_path(change: str) -> str:
    """The path a `CHANGE:` names, `path/to/file.py:42: what` → `path/to/file.py`, past a pass
    tag it opens with."""
    return finding_pass("", change)[1].split(":", 1)[0].strip().strip("`")


def build_round(folder: Path) -> int:
    """The newest builder report's round, `build/round-<N>.md`; 0 before the first."""
    names = [p.stem[6:] for p in (folder / "build").glob("round-*.md")]
    return max((int(n) for n in names if n.isdigit()), default=0)


def person_step(line: str) -> tuple[str, bool] | None:
    """A `- PERSON:` line's step, its whitespace collapsed and its `[before build]` marker
    (`BEFORE_BUILD_RE`) dropped, and whether it had one (448 R15); None for no step."""
    m = PERSON_RE.match(line)
    if not m:
        return None
    text = m.group(1)
    marked = BEFORE_BUILD_RE.match(text)
    step = " ".join(text[marked.end() :].split()) if marked else " ".join(text.split())
    return (step, bool(marked)) if step else None


def person_lines(folder: Path) -> list[tuple[int, str, bool]]:
    """Each person's step the current run's builder reports name, once, as (the round that first
    names it, its step, whether it is marked before build), in round then line order: from
    `build/round-<N>.md` alone, N from the run's first round (the newer of the newest restart's
    and the upgrade's, as `_rounds_at_depth()` reads them) to the newest; an earlier run's were
    sent back with its code, and a gate's or a landing's record is no builder report (250 R2)."""
    restarts, upgrade = read_restarts(folder)[0], read_upgrade(folder)[0]
    first = max([1] + [r["round"] for r in restarts[-1:]] + ([upgrade["round"]] if upgrade else []))
    found: list[tuple[int, str, bool]] = []
    for n in range(first, build_round(folder) + 1):
        path = folder / "build" / f"round-{n}.md"
        lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        for step, before in filter(None, map(person_step, lines)):
            if all(step != s for _, s, _ in found):
                found.append((n, step, before))
    return found


def person_steps(folder: Path) -> list[str]:
    """The person's steps the current run's builder reports name (`person_lines()`), each once,
    a before-build step's marker dropped (448 R15), leaving out a before-build step whose ledger
    line the person decided `done` or `not needed` (R18): it was done, or needed by nothing, before
    the slow gate, so the landing never names it again. After them, each `- PERSON:` line of the
    current `decision.md` (465 R10), read unwrapped, its `[before build]` mark dropped, a step
    already named left out: a check only the person runs that the builder's reports didn't name.
    `person_lines()` never reads `decision.md`, so the approver's step raises nothing."""
    settled = {
        d["text"]
        for d in read_ledger(folder)
        if d["kind"] == "blocking" and d.get("decided_by") == "person"
        and BEFORE_BUILD_SETTLED_RE.match(d.get("answer") or "")
    }  # fmt: skip
    steps = [s for _, s, before in person_lines(folder)
             if not (before and BEFORE_BUILD_TEXT + s in settled)]  # fmt: skip
    path = folder / "decision.md"
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    for step, _ in filter(None, (person_step(unwrapped(line)) for line in lines)):
        if step not in steps:
            steps.append(step)
    return steps


def before_build_raises(
    folder: Path,
) -> list[tuple[str, str, str, list[dict], str | None, str, str | None]]:
    """Each before-build step of the current run's builder reports (448 R16) as a raise in
    `raised_decisions()`'s shape: a blocking line, `BEFORE_BUILD_TEXT` and the step, from the
    builder's round that first names it, its options `done` and `not needed`. Its why names the
    step, so no two steps read as one raise (`reraise_of()`, `cmd_decisions()`'s `by_alts`)."""
    options = [{"option": option, "notes": notes} for option, notes in BEFORE_BUILD_OPTIONS]
    found = []
    for n, step, before in person_lines(folder):
        if before:
            text = BEFORE_BUILD_TEXT + step
            why = f"the builder marked `{step}` as needed before the slow gate runs"
            found.append((f"builder round {n}", "blocking", text, options, why, text, None))
    return found


NO_DECISION = (
    "decision.md holds no DECISION: READY or DECISION: ESCALATE the script reads (first, or the "
    "only answer it gives)"
)


def read_decision(folder: Path, exhausted: bool = False) -> tuple[str | None, str | None]:
    """The approver's decision, or what's wrong with it. After a run whose rounds ran out with
    changes still kept, or that stopped early (`early_stop()`), only an ESCALATE that asks the
    person to reconsider the approach will do."""
    path = folder / "decision.md"
    if not path.is_file():
        return None, None
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    found = opening(lines, DECISION_RE)
    if not found:
        return None, NO_DECISION
    m = found[1]
    if exhausted and (m.group(1) != "ESCALATE" or RECONSIDER not in lines):
        return None, (
            f"the run can't converge (its rounds ran out with changes kept, a change was kept "
            f"twice, or a requirement can't be tested), so decision.md must be ESCALATE with a "
            f"`{RECONSIDER}` section"
        )
    return m.group(1), None


def restart_path(folder: Path, n: int) -> Path:
    return folder / "build" / f"round-{n}.restart.md"


def read_restart_words(folder: Path, ident: str) -> str | None:
    """The person's words for restart `ident` (`R2`) in `decisions.md`, or None."""
    path = folder / "decisions.md"
    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
        m = RESTART_WORDS_RE.match(line)
        if m and m.group(1) == ident:
            return m.group(2)
    return None


def read_restarts(folder: Path) -> tuple[list[dict], list[str]]:
    """Every restart record, `build/round-<R>.restart.md`, oldest first, as its round, the archived
    decision it names, the id of the person's words (or None) and its own path in the folder; and
    what's wrong with any that won't read: a first line that isn't `RESTART: decision-<n>.md`, an
    archive that doesn't exist, or a `WORDS:` id no `(person, restart)` line holds."""
    found, problems = [], []
    suffix = ".restart.md"
    paths = [
        p for p in (folder / "build").glob(f"round-*{suffix}") if p.name[6 : -len(suffix)].isdigit()
    ]
    for path in sorted(paths, key=lambda p: int(p.name[6 : -len(suffix)])):
        where = f"build/{path.name}"
        lines = path.read_text(encoding="utf-8").splitlines()
        m = RESTART_RE.match(lines[0]) if lines else None
        if not m:
            problems.append(f"{where} doesn't open with RESTART: decision-<n>.md")
            continue
        archive = m.group(1)
        if not (folder / archive).is_file():
            problems.append(f"{where} names {archive}, which doesn't exist")
            continue
        words = next((w.group(1) for w in map(WORDS_RE.match, lines[1:]) if w), None)
        if words and read_restart_words(folder, words) is None:
            problems.append(
                f"{where} names {words}, which no `- [x] {words} (person, restart): …` line in "
                "decisions.md is"
            )
            continue
        n = int(path.name[6 : -len(suffix)])
        found.append({"round": n, "archive": archive, "words": words, "record": where})
    return found, problems


def upgraded_path(folder: Path, n: int) -> Path:
    return folder / "build" / f"round-{n}.upgraded.md"


def upgrade_answer(ledger: list[dict]) -> dict | None:
    """The first ledger line that upgrades the change: blocking, ticked and decided by the person
    (never superseded), its answer starting `upgrade to Tier 2`. An open line, a default, or any
    other answer is None: an agent asking is never the person deciding."""
    for d in ledger:
        if d["kind"] == "blocking" and d["decided"] and UPGRADE_ANSWER_RE.match(d["answer"] or ""):
            return d
    return None


def move_answers(ledger: list[dict], by: str = "person") -> list[dict]:
    """Every ledger line that moves a requirement to Verification (241 R8): blocking, ticked and
    decided by `by`, the person unless asked otherwise (never superseded), its answer starting
    `move R<n> to Verification`. An open line, a default, or any other answer is none. Only the
    person's move a requirement; `move` asks for autopilot's to say why it refuses."""
    return [
        d for d in ledger
        if d["kind"] == "blocking" and d["decided_by"] == by
        and MOVE_ANSWER_RE.match(d["answer"] or "")
    ]  # fmt: skip


def amend_answers(ledger: list[dict], by: str = "person") -> list[dict]:
    """Every ledger line that adds a requirement to the spec (378 R11): blocking, ticked and
    decided by `by`, the person unless asked otherwise (never superseded), its answer, before any
    ` @ <version>`, starting `add a requirement:` with words after it. Each with `words`, those
    words. Only the person's add a requirement; `amend` and autopilot's holds ask for
    autopilot's."""
    found = []
    for d in ledger:
        m = AMEND_ANSWER_RE.match(answer_version(d["answer"] or "")[0])
        if d["kind"] == "blocking" and d["decided_by"] == by and m:
            found.append(d | {"words": m.group(1)})
    return found


def added_by(decision: str) -> str:
    """The mark that ends an item `amend` added on `decision`: its record and its rerun's guard."""
    return f"(added by {decision})"


def amend_spec(text: str, words: str, decision: str) -> tuple[str, str] | None:
    """`text` with one requirement added by `decision` (378 R12), and its id: `R<k>. <words>
    (added by D<n>)`, `<k>` one past the highest `R<n>` id starting any line of `## Requirements`
    (`REQ_ID_RE`, every shape, so a nit's `**R21**` counts too), its prefix the last item's
    with the id changed (its list marker and bold kept), on its own line right after the last
    item's block (the item and any lines straight after it, up to a blank line or a heading, so
    its sub-bullets stay its own). None when `## Requirements` holds no item."""
    items = requirement_items(text)
    if not items:
        return None
    last, lines = items[-1], text.splitlines(keepends=True)
    head = next(i for i, x in enumerate(lines) if x.rstrip() == "## Requirements")
    end = next((i for i in range(head + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    ids = [int(m.group(1)) for x in lines[head + 1 : end] if (m := REQ_ID_RE.match(x))]
    k = 1 + max(ids)
    prefix = re.sub(r"R\d+", f"R{k}", last["prefix"], count=1)
    at = last["end"]
    while at < end and lines[at].strip() and not HEADING_LINE_RE.match(lines[at]):
        at += 1
    if not lines[at - 1].endswith("\n"):
        lines[at - 1] += "\n"
    lines[at:at] = [f"{prefix} {words} {added_by(decision)}\n"]
    return "".join(lines), f"R{k}"


def requirement_items(text: str) -> list[dict]:
    """`spec.md`'s `## Requirements` items, each its id, its first and past-last line (in
    `text.splitlines(keepends=True)`), its prefix (marker and `R<n>.`), its text with the prefix
    dropped and its lines joined by single spaces, and whether it is `moved`. An item runs on
    until a blank line, a line starting another item, or a heading of any level."""
    lines = text.splitlines(keepends=True)
    start = next((i for i, x in enumerate(lines) if x.rstrip() == "## Requirements"), None)
    if start is None:
        return []
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    items, i = [], start + 1
    while i < end:
        m = REQ_ITEM_RE.match(lines[i].rstrip("\r\n"))
        if not m:
            i += 1
            continue
        j = i + 1
        while (
            j < end
            and lines[j].strip()
            and not (ITEM_START_RE.match(lines[j]) or HEADING_LINE_RE.match(lines[j]))
        ):
            j += 1
        words = [m.group(4).strip()] + [x.strip() for x in lines[i + 1 : j]]
        body = " ".join(w for w in words if w)
        items.append({"id": m.group(3), "start": i, "end": j, "prefix": m.group(1),
                      "text": body, "moved": body.startswith(MOVED)})  # fmt: skip
        i = j
    return items


def move_spec(text: str, requirement: str, decision: str) -> str | None:
    """`text` with `requirement` moved to Verification by `decision` (241 R11): its item replaced
    in place by its prefix and the moved line, and the item's text added as one line at the end
    of `## Verification`, after a blank line. None when the spec has no `## Verification`, or not
    exactly one unmoved item for it."""
    found = [x for x in requirement_items(text) if x["id"] == requirement]
    if len(found) != 1 or found[0]["moved"]:
        return None
    item, lines = found[0], text.splitlines(keepends=True)
    moved = f"{item['prefix']} {MOVED}{decision[1:]}: the person checks it, not the factory.\n"
    lines[item["start"] : item["end"]] = [moved]
    head = next((i for i, x in enumerate(lines) if x.rstrip() == "## Verification"), None)
    if head is None:
        return None
    end = next((i for i in range(head + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    while end > head + 1 and not lines[end - 1].strip():
        end -= 1
    if not lines[end - 1].endswith("\n"):
        lines[end - 1] += "\n"
    line = f"- {requirement} (moved by {decision}), the person's to check: {item['text']}\n"
    lines[end:end] = ([] if MOVED_LINE_RE.match(lines[end - 1]) else ["\n"]) + [line]
    return "".join(lines)


def read_upgrade(folder: Path) -> tuple[dict | None, list[str]]:
    """The upgrade record, `build/round-<P>.upgraded.md`, as its round, the decision it names, that
    decision's question and the person's answer, and its own path in the folder; and what's wrong
    with it: a second record (a change is upgraded once), a first line that isn't `UPGRADED:
    D<n>`, or a decision that isn't a decided upgrade answer. (None, []) with no record."""
    found = []
    for path in (folder / "build").glob("round-*.upgraded.md"):
        m = UPGRADED_FILE_RE.match(path.name)
        if m:
            found.append((int(m.group(1)), path))
    if not found:
        return None, []
    found.sort()
    problems = []
    if len(found) > 1:
        names = ", ".join(f"build/{p.name}" for _, p in found)
        problems.append(f"{names}: a change is upgraded once, and these are {len(found)} records")
    n, path = found[0]
    where = f"build/{path.name}"
    lines = path.read_text(encoding="utf-8").splitlines()
    m = UPGRADED_RE.match(lines[0]) if lines else None
    if not m:
        return None, [*problems, f"{where} doesn't open with UPGRADED: D<n>"]
    entry = next((d for d in read_ledger(folder) if d["id"] == m.group(1)), None)
    if entry is None or upgrade_answer([entry]) is None:
        return None, [*problems, (
            f"{where} names {m.group(1)}, which isn't a decided blocking line in decisions.md "
            "answered `upgrade to Tier 2`"
        )]  # fmt: skip
    return {
        "round": n, "decision": entry["id"], "question": entry["text"], "answer": entry["answer"],
        "record": where,
    }, problems  # fmt: skip


def newest_round(folder: Path) -> int:
    """The newest round built or reviewed: one past it is the round a restart or an upgrade
    starts."""
    reviewed = [
        int(p.name[6:]) for p in (folder / "reviews").glob("round-*")
        if p.is_dir() and p.name[6:].isdigit()
    ]  # fmt: skip
    return max([build_round(folder), *reviewed])


def next_archive(folder: Path) -> int:
    """The number the next archived decision takes: one past the highest `decision-<n>.md`."""
    names = [ARCHIVE_RE.match(p.name) for p in folder.glob("decision-*.md")]
    taken = [int(m.group(1)) for m in names if m]
    return max(taken, default=0) + 1


def reconsider_section(text: str) -> str | None:
    """A decision's `## Reconsider the approach` section, its heading and lines up to the next
    `## ` heading, word for word; None when it has none."""
    lines = text.splitlines()
    if RECONSIDER not in [line.strip() for line in lines]:
        return None
    start = [line.strip() for line in lines].index(RECONSIDER)
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return "\n".join(lines[start:end]).rstrip()


def reconsider_look(text: str) -> str | None:
    """The reason a decision's `## Reconsider the approach` section stands for (262), the text of
    the blocking line `decisions` files it as (465 R9), or of the look line a ledger from before
    holds: `reconsider the approach — <its first sentence>`, its lines joined on one line, or
    `reconsider the approach` alone for an empty section; None when it has none."""
    section = reconsider_section(text)
    if section is None:
        return None
    body = " ".join(line.strip() for line in section.splitlines()[1:] if line.strip())
    first = re.match(r"(.+?[.!?])(?=\s|$)", body)
    sentence = first.group(1) if first else body
    return f"{RECONSIDER_LOOK} — {sentence}" if sentence else RECONSIDER_LOOK


def restart_state(folder: Path) -> tuple[dict | None, str | None]:
    """Whether a change at `stage: test` can go back to the factory, and how, or why not: the one
    reading `start` reports and `restart` acts on. An ESCALATE in `decision.md` goes back as
    `decision-<n>.md`, its new run starting at round R, one past the newest round built or
    reviewed. With no `decision.md`, a restart record for a round not yet built, whose archive
    exists, is a restart cut short, to finish. A READY, a decision that won't read, or neither,
    is refused. Writes nothing."""
    path = folder / "decision.md"
    newest = newest_round(folder)
    if path.is_file():
        decision, problem = read_decision(folder)
        if problem:
            return None, problem
        if decision == "READY":
            return None, (
                f"{folder.name}'s decision is READY: ship it with /sdlc:ship, or land it with "
                "/sdlc-factory:land; only an ESCALATE goes back to the factory"
            )
        archive, rnd, under_way = f"decision-{next_archive(folder)}.md", newest + 1, False
    else:
        restarts, _ = read_restarts(folder)
        last = restarts[-1] if restarts else None
        if not last or last["round"] <= newest:
            return None, (
                f"{folder.name} is at stage: test with no decision.md: there is no ESCALATE to "
                "send back"
            )
        archive, rnd, under_way = last["archive"], last["round"], True
    text = (folder / ("decision.md" if not under_way else archive)).read_text(encoding="utf-8")
    record = restart_path(folder, rnd).relative_to(folder).as_posix()
    return {
        "archive": archive, "round": rnd, "reconsider": reconsider_section(text) is not None,
        "reasons": text, "record": record, "under_way": under_way,
    }, None  # fmt: skip


def answer_version(answer: str) -> tuple[str, str | None]:
    """An answer's words and the version it approved (`VERSION_RE`), or the whole answer and
    None: the one place the ` @ <version>` form is parsed (274)."""
    m = VERSION_RE.match(answer)
    return (m.group(1), m.group(2)) if m else (answer, None)


def read_ledger(folder: Path) -> list[dict]:
    """`decisions.md` as records: id, who raised it and when, blocking or default, the question,
    the person's answer once the line is ticked, and `superseded_by`, the default that replaced
    it. `decided` is a ticked line the person answered, `open` an unticked one: a superseded line
    is neither, so no reader counts it as assumed or as the person's word, and nor is a line the
    approver `settled` (its reason). `options` (each `{"option", "notes"}`, the default first) and
    `why` are the indented lines under it (`sub_lines()`): empty on a line with none. A `look`
    line is `current` while it stands for a reason of the current decision (`look_current()`), and
    open only then: an old one is history, asked by no one. `version` is the version a line the
    person decided approved (`answer_version()`), never a look's or autopilot's; `answer` keeps
    it in its text."""
    path = folder / "decisions.md"
    if not path.is_file():
        return []
    found = []
    lines = path.read_text(encoding="utf-8").splitlines()
    for i, line in enumerate(lines):
        m = LEDGER_RE.match(line)
        if m:
            text, _, settled = m.group(5).partition(SETTLED)
            text, robot, answer = text.partition(DECIDED_AUTOPILOT)
            if not robot:
                text, _, answer = text.partition(DECIDED)
            text, _, by = text.partition(SUPERSEDED)
            ticked, by, settled = m.group(1) == "x", by.strip() or None, settled.strip() or None
            options, why = sub_lines(lines[i + 1 :])
            look = m.group(4) == "look" or is_reconsider(m.group(3), m.group(4), text.strip())
            current = look_current(folder, m.group(3), text.strip()) if look else True
            person = ticked and not by and not settled and not robot
            asks = m.group(4) in ("blocking", "default")
            version = answer_version(answer.strip())[1] if person and asks else None
            found.append(
                {"id": m.group(2), "source": m.group(3), "kind": m.group(4), "text": text.strip()}
                | {
                    "decided": ticked and not by and not settled,
                    "open": not ticked and current,
                    "answer": answer.strip() or None,
                    "current": current,
                    # Who decided a decided line: `autopilot` for its own answer, else the person.
                    "decided_by": (
                        ("autopilot" if robot else "person")
                        if ticked and not by and not settled
                        else None
                    ),
                }
                | {"superseded_by": by, "settled": settled, "options": options, "why": why}
                | {"version": version, "risk": ledger_risk(lines[i + 1 :])}
            )
    return found


def is_reconsider(source: str, kind: str, text: str) -> bool:
    """Whether a ledger line is the one a `## Reconsider the approach` section is filed as (465
    R9): a blocking line an approver's round filed, its text opening with `RECONSIDER_LOOK`."""
    return (
        kind == "blocking" and bool(LOOK_SOURCE_RE.match(source))
        and text.startswith(RECONSIDER_LOOK)
    )  # fmt: skip


def approver_lined(d: dict) -> bool:
    """Whether ledger record `d` is a line an approver's round filed: a look, or the reconsider
    line (`is_reconsider()`), each replying to `decision.md`."""
    return d["kind"] == "look" or is_reconsider(d["source"], d["kind"], d["text"])


def restart_answered(ledger: list[dict]) -> bool:
    """Whether the current reconsider line (465 R9) is answered anything but `RECONSIDER_KEEP`:
    the person chose a restart, which no patch round stands in for."""
    return any(
        is_reconsider(d["source"], d["kind"], d["text"]) and d["current"] and d["decided"]
        and (d["answer"] or "") != RECONSIDER_KEEP
        for d in ledger
    )  # fmt: skip


# What decide offers for a look (465 R6), each with the answer it records: `<title>`, `<words>` and
# the bug's parts are the person's, asked as text before decide's WAIT.
LOOK_CHOICES = [
    {"choice": "accept as built", "records": LOOK_ACCEPTED},
    {"choice": "file it", "records": (
        "file as seed: <title> or file as bug: <severity>: <path>[, <path>…]: <title>"
    )},
    {"choice": "fix it", "records": "fix: <words>"},
]  # fmt: skip


def ledger_risk(lines: list[str]) -> dict | None:
    """The risk filed under a ledger line (465 R5): the first `RISK_RE` line among the indented
    lines straight after it, as `{"severity", "breaks"}`; None with none."""
    for line in lines:
        if not line[:1].isspace():
            return None
        if m := RISK_RE.match(line):
            return {"severity": m.group(1).lower(), "breaks": m.group(2)}
    return None


def sub_lines(lines: list[str]) -> tuple[list[dict], str | None]:
    """The run of `OPTION_RE` and `WHY_RE` lines `lines` starts with, as options in their order
    and the first why; the first line that is neither ends it."""
    options, why = [], None
    for line in lines:
        if m := OPTION_RE.match(line):
            options.append({"option": m.group(1), "notes": m.group(2)})
        elif m := WHY_RE.match(line):
            why = why or m.group(1)
        else:
            break
    return options, why


def sub_text(options: list[dict], why: str | None) -> list[str]:
    """The ledger's lines for a decision's alternatives, under its line: `sub_lines()` reversed."""
    lines = [f"  - OPTION: {o['option']} — {o['notes']}\n" for o in options]
    return lines + ([f"  - WHY: {why}\n"] if why else [])


def question_lines(line: str, lines: list[str]) -> tuple[list[str], int]:
    """The lines a raised decision's question `line` continues in, from `lines`, the reply's
    lines after it: each line indented deeper than `line`, blank lines between them included,
    stripped and a leading `- ` or `* ` dropped, up to the `- OPTION:`/`- WHY:` run or the first
    line that isn't deeper; and how many of `lines` they take, blank lines before that run
    included, so the run reads from there."""
    indent = len(line) - len(line.lstrip())
    found, taken = [], 0
    for i, text in enumerate(lines):
        if not text.strip():
            continue
        if OPTION_RE.match(text) or WHY_RE.match(text):
            return found, i
        if len(text) - len(text.lstrip()) <= indent:
            break
        found.append(re.sub(r"^[-*]\s+", "", text.strip()))
        taken = i + 1
    return found, taken


def normal_reason(raw: str | None) -> str | None:
    """A raised decision's reason as filed (442 R2): a `QUESTION_REASONS` word as itself, case and
    spaces aside, any other word `other`, and None for none or an empty one."""
    word = (raw or "").strip().lower()
    return None if not word else word if word in QUESTION_REASONS else "other"


def raised_decisions(
    folder: Path,
) -> list[tuple[str, str, str, list[dict], str | None, str, str | None]]:
    """Every `- DECISION:` line an agent's reply holds, oldest first, as (source, kind, text,
    options, why, first, reason): its text is the line's with the lines it continues in folded
    in, one space between (`question_lines()`), `first` the line's text alone, its alternatives
    the `sub_lines()` straight after them, and its reason `normal_reason()`'s: the builder's
    reports in `build/round-<N>.md`, and the reviews in `reviews/round-<N>/<role>.md`."""
    found = []
    for path, source in _reply_sources(folder):
        lines = path.read_text(encoding="utf-8").splitlines()
        for i, line in enumerate(lines):
            m = RAISED_RE.match(line)
            if m:
                more, taken = question_lines(line, lines[i + 1 :])
                text, rest = " ".join([m.group(3), *more]), lines[i + 1 + taken :]
                found.append((source, m.group(1), text, *sub_lines(rest), m.group(3),
                              normal_reason(m.group(2))))  # fmt: skip
    return found + before_build_raises(folder)


def _reply_sources(folder: Path) -> list[tuple[Path, str]]:
    """The replies an agent's raised lines are read from, oldest first, each with its source: the
    builder's reports, `build/round-<N>.md`, then each round's `reviews/round-<N>/*.md`."""

    def rounds(base: Path, pattern: str) -> list[Path]:
        hits = [p for p in base.glob(pattern) if p.stem.split("-")[-1].isdigit()]
        return sorted(hits, key=lambda p: int(p.stem.split("-")[-1]))

    sources = [(p, f"builder round {p.stem[6:]}") for p in rounds(folder / "build", "round-*.md")]
    for path in rounds(folder / "reviews", "round-*"):
        sources += [(f, f"{f.stem} round {path.name[6:]}") for f in sorted(path.glob("*.md"))]
    return sources


def raised_findings(folder: Path) -> list[tuple[str, str]]:
    """Every `- FINDING:` line an agent's reply holds (378 R6), from the replies
    `raised_decisions()` reads, oldest first, as (source, text): a line in one pair of backticks
    read unwrapped (`unwrapped()`), its text with the lines it continues in folded in
    (`question_lines()`), up to the next raised line; one that says there is none
    (`no_finding()`, 471) is no finding."""
    found = []
    for path, source in _reply_sources(folder):
        lines = [unwrapped(x) for x in path.read_text(encoding="utf-8").splitlines()]
        for i, line in enumerate(lines):
            m = FINDING_RE.match(line)
            if not m:
                continue
            rest = lines[i + 1 :]
            stop = next(
                (j for j, x in enumerate(rest) if FINDING_RE.match(x) or RAISED_RE.match(x)),
                len(rest),
            )
            more, _ = question_lines(line, rest[:stop])
            text = " ".join([m.group(1), *more])
            if not no_finding(text):
                found.append((source, text))
    return found


def no_finding(text: str) -> bool:
    """Whether a `- FINDING:` line's text says there is none (471): only `none`, in any case and
    with any punctuation round it (`None.`, `- none`), or nothing at all."""
    return re.sub(r"[\W_]+", "", text).lower() in ("", "none")


def unwrapped(line: str) -> str:
    """`line` with the one pair of backticks `WRAPPED_RE` finds taken off, the backticks inside it
    kept; else `line` as it is. `factory_records.py` holds a copy, pinned by a test."""
    m = WRAPPED_RE.match(line)
    if not m:
        return line
    return m.group(1) + (m.group(2) if m.group(2) is not None else m.group(3) + m.group(4))


def approver_weighing(
    folder: Path,
) -> tuple[list[tuple[str, str]], dict[str, dict], dict[str, str]]:
    """What the current `decision.md` says of the open defaults, never an archived one: each
    `- SETTLED: D<n>: <reason>` as (id, reason) in its order, each `- ESCALATED: D<n>: <why>`
    by id, the first of each, with the `sub_lines()` under it, as {"why", "options", "chose"}, and
    each `- CONFIRM: D<n>: <reason>`, a default carried to the landing's yes, by id, the first of
    each."""
    path = folder / "decision.md"
    if not path.is_file():
        return [], {}, {}
    settles, escalated, confirms = [], {}, {}
    lines = path.read_text(encoding="utf-8").splitlines()
    for i, line in enumerate(lines):
        if m := SETTLED_RE.match(line):
            settles.append((m.group(1), m.group(2)))
        elif m := CONFIRM_RE.match(line):
            confirms.setdefault(m.group(1), m.group(2))
        elif (m := ESCALATED_RE.match(unwrapped(line))) and m.group(1) not in escalated:
            options, chose = sub_lines(lines[i + 1 :])
            escalated[m.group(1)] = {"why": m.group(2), "options": options, "chose": chose}
    return settles, escalated, confirms


def escalation_reasons(folder: Path) -> list[dict]:
    """The current `decision.md`'s `gate` and `look` reasons in order, never an archived
    decision's, each `{"kind", "text"}`, a look's with its `risk` too (`look_risk()`, 465 R5): a
    word other than `gate`, `look` or `D<n>` is a `look`, its word kept in its text; and a `##
    Reconsider the approach` section one more reason, kind `reconsider`, last
    (`reconsider_look()`, R9). [] without a decision."""
    path = folder / "decision.md"
    if not path.is_file():
        return []
    found = []
    raw = path.read_text(encoding="utf-8")
    lines = [unwrapped(line) for line in raw.splitlines()]
    for i, line in enumerate(lines):
        m = REASON_RE.match(line)
        if not m or re.fullmatch(r"D\d+", m.group(1)):
            continue
        word, text = m.group(1), m.group(2)
        if word == "gate":
            found.append({"kind": word, "text": text})
            continue
        said = text if word == "look" else f"{word}: {text}"
        found.append({"kind": "look", "text": said, "risk": look_risk(line, lines[i + 1 :])})
    if look := reconsider_look(raw):
        found.append({"kind": "reconsider", "text": look})
    return found


def look_risk(line: str, rest: list[str]) -> dict | None:
    """A look's risk (465 R5): the first `RISK_RE` line among the lines of `rest` indented deeper
    than the look's `line`, blank lines between them passed over, each read unwrapped, its word one
    of `RISK_WORDS` in any case and the lines indented deeper under it joined to it with single
    spaces (`question_lines()`), as `{"severity", "breaks"}`; None with none that reads."""
    indent = len(line) - len(line.lstrip())
    for i, text in enumerate(rest):
        if not text.strip():
            continue
        if len(text) - len(text.lstrip()) <= indent:
            return None
        m = RISK_RE.match(unwrapped(text))
        if m:
            if m.group(1).lower() not in RISK_WORDS:
                return None
            more, _ = question_lines(text, [unwrapped(x) for x in rest[i + 1 :]])
            return {"severity": m.group(1).lower(), "breaks": " ".join([m.group(2), *more])}
    return None


def look_current(folder: Path, source: str, text: str) -> bool:
    """Whether a `look` line, or the blocking line a reconsider section is filed as (465 R9),
    sourced `approver round <R>` with `text`, stands for a reason of the current decision: R is the
    newest round, and the current `decision.md` gives that look, or that section, word for word. A
    look line from before 465 that a reconsider section was filed as reads the same. Any other is
    history (a restart's, or an older decision's)."""
    m = LOOK_SOURCE_RE.match(source)
    if not m or int(m.group(1)) != newest_round(folder):
        return False
    return any(
        r["kind"] in ("look", "reconsider") and r["text"] == text
        for r in escalation_reasons(folder)
    )


def _working_closes(folder: Path) -> str | None:
    """The issues change `folder`'s `intent.md` says it closes (`closes:`) as it stands, as text,
    never through YAML; None when the key is absent or empty (`[]`)."""
    path = folder / "intent.md"
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    value = frontmatter(text).get("closes", "").strip()
    return None if value in ("", "[]") else value


def _closes_items(value: str | None) -> list[str]:
    """A `closes:` value's issues, as text: `[12, 15]` or `12, 15` gives `["12", "15"]`."""
    inner = (value or "").strip().removeprefix("[").removesuffix("]")
    return [item.strip() for item in inner.split(",") if item.strip()]


def intent_closes(folder: Path) -> str | None:
    """The issues change `folder` closes: the union of what the records ledger recorded of its
    intent's `closes:` (`recorded_closes()`) and the working copy's, so a build can add an issue
    and never drop one. The working copy's text when it holds every recorded issue (as before
    219), else the union as `[a, b]`, recorded issues first; None when neither names one."""
    value = _working_closes(folder)
    working = _closes_items(value)
    items: list[str] = []
    for item in [i for r in recorded_closes(folder) for i in _closes_items(r)] + working:
        if item not in items:
            items.append(item)
    if set(items) == set(working):
        return value
    return f"[{', '.join(items)}]"


def no_confirm_why(sensitive: list[str], closes: str | None) -> list[str]:
    """Why no open default of a change may be carried to the landing with `- CONFIRM:`: the
    `[review] sensitive` paths its diff touches (`depth()`'s, from the base branch), and the issue
    its intent closes. Empty when it may."""
    why = []
    if sensitive:
        shown = ", ".join(sensitive[:5]) + (
            f" and {len(sensitive) - 5} more" if len(sensitive) > 5 else ""
        )
        why.append(f"the diff touches sensitive path(s) {shown}")
    if closes:
        why.append(f"the change closes an issue (closes: {closes})")
    return why


# A READY decision that rests on an open default it may not carry to the landing: no `- CONFIRM:`
# line for it, or a CONFIRM `no_confirm_why()` bars. Its problems open with this; the approver is
# asked again once a round (`mend.md`'s `confirm`).
UNCARRIED = "decision.md is READY on an open default it may not carry to the landing"
# An ESCALATE that gives the person nothing the script reads to decide (246 R12): no open ledger
# line, no escalated default, no `gate` or `look` reason and no `RECONSIDER` section. A stop the
# approver mends once a round (`mend.md`'s `reason`), never a run handed on with nothing to decide.
NO_REASON = (
    "decision.md is ESCALATE with no reason the script reads: give each reason its own "
    "`- ESCALATED:` line with its kind, never inside backticks"
)
# A look the approver escalated with no risk the script reads (465 R5): mended under `no-reason`,
# the problem naming the look and the exact line that fixes it (`run_state.no_risk_text()`).
NO_RISK = "decision.md escalates a look with no risk the script reads"


def weigh_text(ledger: list[dict], sensitive: list[str] = (), closes: str | None = None) -> str:
    """What the approve prompt asks of the open defaults in `ledger`, named by id: one `SETTLED`,
    `CONFIRM` or `ESCALATED` line each, what it may never settle, and the options owed for each
    bare one it escalates; with no `CONFIRM` on offer, and why, when the diff touches `sensitive`
    paths or the change `closes` an issue (`no_confirm_why()`). Empty with none open."""
    open_ids = [d["id"] for d in ledger if d["kind"] == "default" and d["open"]]
    if not open_ids:
        return ""
    barred = no_confirm_why(list(sensitive), closes)
    if barred:
        text = " " + prompt_part(
            "common", "weigh-no-confirm", ids=", ".join(open_ids), why=" and ".join(barred)
        )
    else:
        text = " " + prompt_part("common", "weigh", ids=", ".join(open_ids))
    bare = [d["id"] for d in ledger if d["id"] in open_ids and len(d["options"]) < 2]
    if bare:
        text += " " + prompt_part("common", "weigh-bare", ids=", ".join(bare))
    return text


def _settle_refusal(ledger: list[dict], target: str) -> str | None:
    """Why the approver can't settle `target`, or None when it can: an open default alone."""
    entry = next((d for d in ledger if d["id"] == target), None)
    if entry is None:
        return f"there is no {target} in decisions.md"
    if entry["kind"] in ("look", "finding"):
        return f"{target} is the person's to decide"
    if entry["kind"] != "default":
        return f"{target} is blocking: only the person answers it"
    if entry["superseded_by"]:
        return f"{target} is superseded by {entry['superseded_by']}"
    if entry["decided"]:
        return f"{target} is decided by the person"
    return None


def _supersede_refusal(ledger: list[dict], target: str, new: str) -> str | None:
    """Why default `new` can't supersede `target`, or None when it can."""
    entry = next((d for d in ledger if d["id"] == target), None)
    if target == new:
        return f"{new} names itself"
    if entry is None:
        return f"there is no {target} in decisions.md"
    if entry["kind"] != "default":
        return f"{target} is not a default: a blocking decision is the person's to answer"
    if entry["superseded_by"]:
        return f"{target} is already superseded by {entry['superseded_by']}"
    if entry["decided"]:
        return f"{target} is decided by the person: raise a blocking decision instead"
    return None


def raiser(source: str) -> str:
    """The role a ledger line's `source` names, its round dropped: `builder round 3` is
    `builder`, `approver round 2` `approver`."""
    return source.rsplit(" round ", 1)[0]


def reraise_of(
    ledger: list[dict], source: str, kind: str, text: str, first: str,
    options: list[dict], why: str | None,
) -> dict | None:  # fmt: skip
    """The decided line (the person's or autopilot's) a raise asks again (273 R5), or None: one
    from the same raiser role (`raiser()`), of the same kind, holding the raise's text or first
    line, or, with two options or more, its options and why. The raise that filed the line, its
    own source and text, is never one."""
    alts = tuple((o["option"], o["notes"]) for o in options)
    for d in ledger:
        if not d["decided"] or d["kind"] != kind or raiser(d["source"]) != raiser(source):
            continue
        worded = d["text"] in (text, first)
        if worded and d["source"] == source:
            continue
        same = len(options) >= 2 and alts == tuple((o["option"], o["notes"]) for o in d["options"])
        if worded or (same and why == d["why"]):
            return d
    return None


@memo_call
def cmd_decisions(root: Path, ident: str) -> int:
    """Bring every decision the agents raised into `decisions.md`, once each, with a stable id,
    and say which blocking ones are still waiting for the person. The ledger is the one place a
    person answers: ticking a line with ` → decided: <answer>` is the answer. A default raised as
    `(supersedes D<n>)` ticks D<n>'s line with ` → superseded by D<m>`, that line alone, and only
    when D<n> is a default still open (`unmarked` says why not); the prefix stays out of the new
    line's text, which is what keeps it from being added twice.

    A raise is already filed when a line holds its text, its first line alone (a ledger written
    before a question's continuation was read, `raised_decisions()`), or, when it has two options or
    more, the same source, kind, options and why: a resumed agent rewording a decision it raised,
    whose earlier reply is gone. A raise asking again a line the person or autopilot decided
    (`reraise_of()`: the same raiser role in any round) is filed as nothing and listed in
    `reraised`, `{"id", "source"}` (273 R5). A raise's alternatives (`sub_lines()`) are filed under
    its new line. A line with no options is filled once, by the first that `decisions` reads of a
    later raise of the same text with options or the approver's `- ESCALATED:` line for it with
    options, and never again (`bare` lists the open defaults still short of two). The approver's
    `- SETTLED: D<n>: <reason>`, read from the current `decision.md` alone, ticks an open default
    with ` → settled by the approver: <reason>`, never the person's mark; one naming any other line,
    or an id named twice, marks nothing and is listed in `unsettled` with why. Each `look` reason of
    the current decision (`escalation_reasons()`) is filed once for the newest round, `(approver
    round <R>, look)`, its `- RISK:` line under it (465 R5), for the person to decide, and its
    Reconsider section as a blocking line, `restart` or `keep as built` (R9), never in `pending`:
    the person's at `stage: test`, never a question the running build stops for. A rerun writes
    nothing. Like `cmd_answer()`, it rewrites the ledger with no lock, safe only while no other
    writer of the same change's ledger runs beside it, which autopilot's loop keeps (228 R5)."""
    folder, refusal = find_change(root, ident)
    if refusal:
        return emit({"refusals": [refusal]}, 1)
    ledger = read_ledger(folder)
    asks = ("blocking", "default")
    by_text = {d["text"]: d for d in ledger if d["kind"] in asks}
    added, new_lines, marks, unmarked, fills, reraised = [], [], {}, [], {}, []

    def fill(entry: dict, options: list[dict], why: str | None) -> None:
        if options and entry["open"] and not entry["options"]:
            entry.update(options=options, why=why)
            fills[entry["id"]] = sub_text(options, why)

    def alternatives(source: str, kind: str, options: list[dict], why: str | None) -> tuple:
        return source, kind, tuple((o["option"], o["notes"]) for o in options), why

    # Only a real choice, two options or more, is matched by its alternatives: one shared option
    # and why could stand under two different decisions (nit 2026-11-20-8).
    by_alts = {alternatives(d["source"], d["kind"], d["options"], d["why"]): d
               for d in ledger if d["kind"] in asks and len(d["options"]) >= 2}  # fmt: skip
    for source, kind, raised, options, why, first, reason in raised_decisions(folder):
        named = SUPERSEDES_RE.match(raised) if kind == "default" else None
        text = named.group(2) if named else raised
        # A ledger written before a question's continuation was read holds its first line alone.
        alone = SUPERSEDES_RE.match(first) if named else None
        # A question the person already answered, asked again by its raiser: filed as nothing,
        # and the builder told the answer (273 R5, R6).
        again = reraise_of(ledger, source, kind, text, alone.group(2) if alone else first,
                           options, why)  # fmt: skip
        if again is not None:
            reraised.append({"id": again["id"], "source": source})
            continue
        known = by_text.get(text) or by_text.get(alone.group(2) if alone else first)
        if known is None and len(options) >= 2:
            known = by_alts.get(alternatives(source, kind, options, why))
        if known is not None:
            fill(known, options, why)
            continue
        added.append(f"D{len(ledger) + 1}")
        ledger.append(
            {"id": added[-1], "source": source, "kind": kind, "text": text}
            | {"decided": False, "open": True, "answer": None, "superseded_by": None}
            | {"settled": None, "options": options, "why": why, "current": True}
        )
        by_text[text] = ledger[-1]
        if len(options) >= 2:
            by_alts[alternatives(source, kind, options, why)] = ledger[-1]
        new_lines.append(f"- [ ] {added[-1]} ({source}, {kind}): {text}\n")
        new_lines += sub_text(options, why)
        # Its reason, last under it (442 R3): `fill()` inserts straight after the line, above it.
        new_lines += [f"  - REASON: {reason}\n"] if reason else []
        if named:
            refused = _supersede_refusal(ledger, named.group(1), added[-1])
            if refused:
                unmarked.append({"id": added[-1], "supersedes": named.group(1), "why": refused})
                continue
            entry = next(d for d in ledger if d["id"] == named.group(1))
            entry.update(superseded_by=added[-1], open=False)
            marks[entry["id"]] = f"{SUPERSEDED}{added[-1]}"
    # Each finding once, by its text, after the decisions (378 R6): never a re-raise, since a
    # finding the person has seen is in the ledger by that text already.
    found = {d["text"] for d in ledger if d["kind"] == "finding"}
    for source, text in raised_findings(folder):
        if text in found:
            continue
        found.add(text)
        added.append(f"D{len(ledger) + 1}")
        ledger.append(
            {"id": added[-1], "source": source, "kind": "finding", "text": text}
            | {"decided": False, "open": True, "answer": None, "current": True}
            | {"superseded_by": None, "settled": None, "options": [], "why": None}
        )
        new_lines.append(f"- [ ] {added[-1]} ({source}, finding): {text}\n")
    settles, escalated, confirms = approver_weighing(folder)
    # A CONFIRM marks nothing: its line stays open, assumed, for the landing's yes. An id given two
    # of SETTLED, ESCALATED and CONFIRM is named twice.
    weighed, settled, unsettled = set(escalated) | set(confirms), [], []
    for target in sorted(set(escalated) & set(confirms), key=lambda t: int(t[1:])):
        unsettled.append({"id": target, "why": f"{target} is named twice in decision.md"})
    for target, reason in settles:
        entry = next((d for d in ledger if d["id"] == target), None)
        if target in weighed:
            unsettled.append({"id": target, "why": f"{target} is named twice in decision.md"})
            continue
        weighed.add(target)
        if entry is not None and entry["settled"] is not None:
            continue
        refused = _settle_refusal(ledger, target)
        if refused:
            unsettled.append({"id": target, "why": refused})
            continue
        entry.update(settled=reason, open=False)
        marks[target] = f"{SETTLED}{reason}"
        settled.append(target)
    for target, said in escalated.items():
        entry = next((d for d in ledger if d["id"] == target), None)
        if entry is not None:
            fill(entry, said["options"], said["chose"])
    # Each look reason of the current decision, once for its round: a restart's new decision files
    # its own, whatever its words, so an old answer never answers a new build.
    source = f"approver round {newest_round(folder)}"
    filed = {
        (d["source"], d["text"])
        for d in ledger
        if d["kind"] == "look" or is_reconsider(d["source"], d["kind"], d["text"])
    }
    for reason in escalation_reasons(folder):
        if reason["kind"] == "gate" or (source, reason["text"]) in filed:
            continue
        filed.add((source, reason["text"]))
        added.append(f"D{len(ledger) + 1}")
        # A reconsider section is a restart's choice (465 R9): a blocking line with two options.
        kind = "blocking" if reason["kind"] == "reconsider" else "look"
        options, why = (RECONSIDER_OPTIONS, RECONSIDER_WHY) if kind == "blocking" else ([], None)
        risk = reason.get("risk")
        ledger.append(
            {"id": added[-1], "source": source, "kind": kind, "text": reason["text"]}
            | {"decided": False, "open": True, "answer": None, "current": True}
            | {"superseded_by": None, "settled": None, "options": options, "why": why}
            | {"risk": risk}
        )
        new_lines.append(f"- [ ] {added[-1]} ({source}, {kind}): {reason['text']}\n")
        new_lines += sub_text(options, why)
        # Its risk, under it (R5): `ledger_risk()` reads it back.
        new_lines += [f"  - RISK: {risk['severity']}: {risk['breaks']}\n"] if risk else []
    if new_lines or marks or fills:
        path = folder / "decisions.md"
        body = path.read_text(encoding="utf-8") if path.is_file() else "# Decisions\n\n"
        body += "" if body.endswith("\n") else "\n"
        lines = []
        for line in (body + "".join(new_lines)).splitlines(keepends=True):
            m = LEDGER_RE.match(line)
            if m and m.group(1) == " " and m.group(2) in marks:
                ticked = "- [x]" + line.rstrip("\r\n")[len("- [ ]") :]
                line = f"{ticked}{marks[m.group(2)]}\n"
            lines.append(line)
            if m and m.group(2) in fills:
                lines += fills[m.group(2)]
        path.write_text("".join(lines), encoding="utf-8", newline="\n")
    pending = [d["id"] for d in ledger if d["kind"] == "blocking" and d["open"]
               and not is_reconsider(d["source"], d["kind"], d["text"])]  # fmt: skip
    assumed = [d["id"] for d in ledger if d["kind"] == "default" and d["open"]]
    bare = [d for d in assumed if len(next(e for e in ledger if e["id"] == d)["options"]) < 2]
    superseded = [k for k, v in marks.items() if v.startswith(SUPERSEDED)]
    return emit(
        {"change": folder.name, "decisions": ledger, "added": added}
        | {"pending": pending, "assumed": assumed, "superseded": superseded, "unmarked": unmarked}
        | {"settled": settled, "unsettled": unsettled, "bare": bare, "reraised": reraised}
    )


@command(
    "decisions",
    "the agents' decisions into decisions.md",
    arg("id"),
)
def cli_decisions(root: Path, args) -> int:
    return cmd_decisions(root, args.id)


def reply_path(source: str) -> str | None:
    """The reply a ledger line's `source` names, relative to the change folder: `builder round 3`
    is `build/round-3.md`, `code round 2` is `reviews/round-2/code.md`; None for any other."""
    m = re.fullmatch(r"([a-z-]+) round (\d+)", source)
    if not m:
        return None
    if m.group(1) == "builder":
        return f"build/round-{m.group(2)}.md"
    return f"reviews/round-{m.group(2)}/{m.group(1)}.md"


# A patch round (456): another build round at `stage: test`, or on a change a train put back,
# started only from the person's words, its files named apart from the loop's rounds
# (`build/patch-<k>.*`, `reviews/patch-<k>/`), so `verdicts`, `newest_round()` and the round counts
# never read one. Its ask record opens it (`cmd_patch()`), and a done or a stop record ends it
# (`patch-verdicts --record`), each vouched before it is written; its builder report is
# `build/patch-<k>.md`. `sdlc`'s `factory_records.py` keeps copies, pinned.
PATCH_REPORT_RE = re.compile(r"^patch-(\d+)\.md$")
PATCH_ASK_RE = re.compile(r"^patch-(\d+)\.ask\.md$")
PATCH_RECORDS = {
    "ask": "build/patch-{k}.ask.md", "report": "build/patch-{k}.md",
    "gate": "build/patch-{k}.gate.md", "done": "build/patch-{k}.done.md",
    "stop": "build/patch-{k}.stop.md", "snapshot": "build/patch-{k}.snapshot",
    "amended": "build/patch-{k}.amended", "fixes": "build/patch-{k}.fixes",
    "reviews": "reviews/patch-{k}",
}  # fmt: skip
# The ask record's lines (R10), and the end records' (R14).
PATCH_ANSWER_RE = re.compile(r"^ANSWER: (D\d+)\s*$")
PATCH_KEPT_RE = re.compile(r"^KEPT: ((?:land|patch)-\d+): ([a-z]+): (.+?)\s*$")
PATCH_DIRECTION_RE = re.compile(r"^DIRECTION: (R\d+)\s*$")
PATCH_BASE_RE = re.compile(r"^BASE-TREE: ([0-9a-f]{40,64})\s*$")
PATCH_UNTRACKED_RE = re.compile(r"^UNTRACKED: (.+?)\s*$")
PATCH_WHY_RE = re.compile(r"^WHY: (.+?)\s*$")
PATCH_REVIEWED_RE = re.compile(r"^REVIEWED: (yes|no)\s*$")


def patch_path(folder: Path, k: int, record: str) -> Path:
    """Patch round `k`'s record `record` (a `PATCH_RECORDS` key) in change `folder`."""
    return folder / PATCH_RECORDS[record].format(k=k)


def patch_rounds(folder: Path) -> list[int]:
    """Every patch round an ask record names, in order, vouched or not."""
    found = [PATCH_ASK_RE.match(p.name) for p in (folder / "build").glob("patch-*.ask.md")]
    return sorted(int(m.group(1)) for m in found if m)


def read_patch_ask(folder: Path, k: int) -> dict | None:
    """Patch round `k`'s ask record (R10) as `{answers, kept, directions, base, untracked}`, `kept`
    each `{round, role, change}`; None when it is missing, a line of it won't read, or it holds
    other than exactly one `BASE-TREE:` line."""
    try:
        lines = patch_path(folder, k, "ask").read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError):
        return None
    out: dict = {"answers": [], "kept": [], "directions": [], "base": None, "untracked": []}
    for line in filter(None, lines):
        if m := PATCH_ANSWER_RE.match(line):
            out["answers"].append(m.group(1))
        elif m := PATCH_KEPT_RE.match(line):
            out["kept"].append({"round": m.group(1), "role": m.group(2), "change": m.group(3)})
        elif m := PATCH_DIRECTION_RE.match(line):
            out["directions"].append(m.group(1))
        elif m := PATCH_BASE_RE.match(line):
            if out["base"] is not None:
                return None
            out["base"] = m.group(1)
        elif m := PATCH_UNTRACKED_RE.match(line):
            out["untracked"].append(m.group(1))
        else:
            return None
    return out if out["base"] is not None else None


def patch_asks(root: Path, folder: Path) -> dict[int, dict]:
    """Every patch round's ask record the records ledger vouches for, by round."""
    found = {}
    for k in patch_rounds(folder):
        if vouched(root, folder, patch_path(folder, k, "ask")) and (
            ask := read_patch_ask(folder, k)
        ):
            found[k] = ask
    return found


def patch_state(root: Path, folder: Path) -> dict | None:
    """The newest patch round whose ask record the records ledger vouches for, as `{round, state,
    why}`: `done` with a vouched done record, `stopped` with a vouched stop record (its `WHY:`),
    else `running`; None with none. An ask record the ledger doesn't vouch for opens nothing."""
    for k in reversed(patch_rounds(folder)):
        if not vouched(root, folder, patch_path(folder, k, "ask")):
            continue
        if vouched(root, folder, patch_path(folder, k, "done")):
            return {"round": k, "state": "done", "why": None}
        stop = patch_path(folder, k, "stop")
        if vouched(root, folder, stop):
            lines = stop.read_text(encoding="utf-8").splitlines()
            why = next((m.group(1) for x in lines if (m := PATCH_WHY_RE.match(x))), None)
            return {"round": k, "state": "stopped", "why": why or "no WHY: line"}
        return {"round": k, "state": "running", "why": None}
    return None


def done_patches(root: Path, folder: Path) -> set[int]:
    """The patch rounds that ended `done`: a vouched ask record and a vouched done record."""
    return {
        k
        for k in patch_rounds(folder)
        if vouched(root, folder, patch_path(folder, k, "ask"))
        and vouched(root, folder, patch_path(folder, k, "done"))
    }


def built_lines(folder: Path, done: set[int]) -> tuple[dict[str, int], set[str]]:
    """Every unfenced `- BUILT: D<n>` line the builder wrote (`unfenced_lines()`): by id, the newest
    loop round whose report (`build/round-<R>.md`) holds one, and the ids the report of a patch
    round in `done` (`build/patch-<k>.md`) holds (R15): a running or stopped round's builds
    nothing yet."""
    rounds: dict[str, int] = {}
    patched: set[str] = set()
    for path in (folder / "build").glob("*.md"):
        m, p = re.fullmatch(r"round-(\d+)\.md", path.name), PATCH_REPORT_RE.match(path.name)
        if not (m or (p and int(p.group(1)) in done)):
            continue
        for line in unfenced_lines(path.read_text(encoding="utf-8", errors="replace")):
            if b := BUILT_RE.match(line):
                if p:
                    patched.add(b.group(1))
                else:
                    rounds[b.group(1)] = max(rounds.get(b.group(1), 0), int(m.group(1)))
    return rounds, patched


def built_after_raise(folder: Path, d: dict) -> bool:
    """Whether ledger line `d`, one the builder raised (`builder round <N>`), is built in its own
    round (456 R28): the round's report, `build/round-<N>.md`, holds an unfenced `- BUILT: D<n>`
    line after the unfenced `- DECISION:` line of `d`'s kind that raised it, its first line's text
    (any `(supersedes D<n>)` taken off) the start of `d`'s question, as the builder's reply to
    `agent --task decided` is appended there."""
    raised = re.fullmatch(r"builder round (\d+)", d["source"])
    try:
        text = (folder / "build" / f"round-{raised.group(1)}.md").read_text(
            encoding="utf-8", errors="replace"
        )
    except (AttributeError, OSError):
        return False
    seen = False
    for line in unfenced_lines(text):
        if not seen and (m := RAISED_RE.match(line)) and m.group(1) == d["kind"]:
            named = SUPERSEDES_RE.match(m.group(3))
            first = named.group(2) if named else m.group(3)
            seen = d["text"] == first or d["text"].startswith(first + " ")
        elif seen and (b := BUILT_RE.match(line)) and b.group(1) == d["id"]:
            return True
    return False


def slow_gate_settled(kind: str, text: str, words: str) -> bool:
    """Whether a decided line is a before-build step (`BEFORE_BUILD_TEXT`) the person answered with
    one of its options, `words` its answer with any version dropped, trimmed and in any case
    (`BEFORE_BUILD_ANSWERS`): the step was done, or is needed by nothing, so the build has nothing
    to follow (483). An answer in the person's own words is still a changed answer."""
    return (
        kind == "blocking"
        and text.startswith(BEFORE_BUILD_TEXT)
        and words.strip().lower() in BEFORE_BUILD_ANSWERS
    )


def unbuilt_answers(root: Path, folder: Path) -> list[dict]:
    """The decided lines whose answer the build doesn't follow (456 R1), read from disk alone: a
    blocking or default line the person or autopilot decided that is a *changed answer* (its words,
    any ` @ <version>` dropped, neither `KEPT_ANSWER` nor `CONFIRMED`) or a *kept default* a role
    other than the builder raised (218). Built when a builder report of a round past the one its
    `source` names, or a `done` patch round's report (`done_patches()`, R15), holds an unfenced
    `- BUILT: D<n>` line for it, or, for a line the builder raised, its own round's report after
    the line that raised it (`built_after_raise()`, R28); a changed answer also when a vouched
    directed record names it (`record_directed()`), or a vouched answered record
    (`record_answer()`, which a first `agent --task decided` writes in its place, 456 R2): the
    answer a builder was sent in the loop, which is how a run from before the `BUILT` rule reads
    its loop answers built (R2). Settled, superseded and finding lines never are, nor the
    reconsider line, whose answer is a restart or none (465 R9), nor a before-build step answered
    with one of its options (`slow_gate_settled()`, 483); a look only while current and
    answered `fix: <words>` (`LOOK_FIX_RE`, R8), as a changed answer, a restart making it history.
    Each as `{id, source, question, why}`, `why` `changed` or `kept`, in id order."""
    rounds, patched = built_lines(folder, done_patches(root, folder))
    directed: set[str] | None = None
    found = []
    looked = {r["text"] for r in escalation_reasons(folder) if r["kind"] == "look"}
    for d in sorted(read_ledger(folder), key=lambda d: int(d["id"][1:])):
        if not d["decided"] or is_reconsider(d["source"], d["kind"], d["text"]):
            continue
        fix = (
            d["kind"] == "look" and d["current"] and d["text"] in looked
            and LOOK_FIX_RE.match(d["answer"] or "")
        )  # fmt: skip
        if d["kind"] not in ("blocking", "default") and not fix:
            continue
        words = answer_version(d["answer"] or "")[0]
        if slow_gate_settled(d["kind"], d["text"], words):
            continue
        if fix or words not in (KEPT_ANSWER, CONFIRMED):
            why = "changed"
        elif d["kind"] == "default" and not d["source"].startswith("builder"):
            why = "kept"
        else:
            continue
        # A source naming no round (a supervisor's) reads as round 0: any `- BUILT:` line counts.
        raised = re.search(r"round (\d+)$", d["source"])
        if rounds.get(d["id"], 0) > (int(raised.group(1)) if raised else 0) or d["id"] in patched:
            continue
        if built_after_raise(folder, d):
            continue
        if why == "changed":
            if directed is None:
                directed = {*directed_ids(root, folder, 1), *answered_ids(root, folder)}
            if d["id"] in directed:
                continue
        found.append({"id": d["id"], "source": d["source"], "question": d["text"], "why": why})
    return found


def approved_versions(folder: Path) -> str:
    """Each line the person decided approving a version, `D3 @ fig-v12`, in id order, joined by
    `; `: what every builder prompt of the run names (274 R5). Empty with none."""
    found = sorted(
        (d for d in read_ledger(folder) if d.get("version")), key=lambda d: int(d["id"][1:])
    )
    return "; ".join(f"{d['id']} @ {d['version']}" for d in found)


def version_mismatches(folder: Path, rnd: int) -> list[dict]:
    """Each line the person decided approving a version that the builder's reports up to round
    `rnd` (`build/round-<R>.md`, R <= `rnd`) don't name: the newest `- VERSION: D<n>:` line outside
    a code fence (`unfenced_lines()`) is compared, trimmed, with the version approved (274 R6).
    Each as `{"id", "approved", "named", "round"}`, `named` and `round` None when none names it."""
    named: dict[str, tuple[int, str]] = {}
    for path in sorted((folder / "build").glob("round-*.md")):
        m = re.fullmatch(r"round-(\d+)\.md", path.name)
        if not m or int(m.group(1)) > rnd:
            continue
        r = int(m.group(1))
        for line in unfenced_lines(path.read_text(encoding="utf-8")):
            # Files sort as text (`round-10` before `round-2`): the higher round wins.
            v = VERSION_LINE_RE.match(line)
            if v and r >= named.get(v.group(1), (0, ""))[0]:
                named[v.group(1)] = (r, v.group(2))
    found = []
    for d in sorted(read_ledger(folder), key=lambda d: int(d["id"][1:])):
        if not d.get("version"):
            continue
        r, text = named.get(d["id"], (None, None))
        if text != d["version"]:
            found.append({"id": d["id"], "approved": d["version"], "named": text, "round": r})
    return found


@memo_call
def cmd_ask(root: Path, ident: str, answered: str | None) -> int:
    """What the person has to decide on a change at `stage: test`, for `/sdlc-factory:decide`,
    writing nothing: the approver's `decision`; `items`, every open ledger line in id order, each
    with the reply that raised it (`reply_path()`), its question, its options (the default first;
    none on a ledger from before them), why the default was chosen, and the approver's reason for
    escalating it from the current `decision.md` (`escalated`), or for carrying it to the landing
    (`confirm`, a READY's `- CONFIRM:` line); and `settled`, the defaults the approver settled,
    with its reasons; a `look` line replies to `decision.md`. `gate` is each `gate` reason of the
    current decision, whether a green hand gate cleared it (`hand_gate_state()`), and the record's
    path; None with none; and `autopilot`, each line autopilot answered (`DECIDED_AUTOPILOT`), its
    id, kind, question and answer. A run still building asks its own, so any other stage is
    refused.

    With `answered`, the ids the person just answered, comma-separated (never their words), it
    also says `next`: `decide` while any line is open; `rebuild` while any answer in the whole
    ledger is one the build doesn't follow (`unbuilt`, `unbuilt_answers()`, listed with any
    `next`, 456 R3), `then` naming `/sdlc-factory:build NNN`, whose patch round builds it, for a
    READY as for an ESCALATE; `gate` while a `gate` reason isn't cleared, `then` `sdlc.py gate
    NNN`; `ship` otherwise. Before `rebuild`, `restart` while the current reconsider line is
    answered anything but `RECONSIDER_KEEP` (`restart_answered()`, 465 R9), `then`
    `/sdlc-factory:build NNN`, which offers the restart. An id that isn't a decided line is
    refused. A look item has its `risk` and the `choices` decide offers (`LOOK_CHOICES`, R6); a
    look or the reconsider line replies to `decision.md`."""
    folder, refusal = find_change(root, ident)
    if refusal:
        return emit({"refusals": [refusal]}, 1)
    stage = frontmatter((folder / "intent.md").read_text(encoding="utf-8")).get("stage")
    if stage != "test":
        return emit({"refusals": [(
            f"{folder.name} is at stage: {stage}, not stage: test: a run still building asks "
            "its own blocking decisions, through the session running it"
        )]}, 1)  # fmt: skip
    ledger = read_ledger(folder)
    decision, _ = read_decision(folder)
    _, escalated, confirms = approver_weighing(folder)
    items = [
        {"id": d["id"], "kind": d["kind"], "source": d["source"]}
        | {"reply": "decision.md" if approver_lined(d) else reply_path(d["source"])}
        | {"question": d["text"], "options": d["options"]}
        | {"why": d["why"], "escalated": (escalated.get(d["id"]) or {}).get("why")}
        | {"confirm": confirms.get(d["id"])}
        # A look's risk and the three choices decide offers for it (465 R6).
        | ({"risk": d["risk"], "choices": LOOK_CHOICES} if d["kind"] == "look" else {})
        for d in sorted(ledger, key=lambda d: int(d["id"][1:]))
        if d["open"]
    ]
    out = {"change": folder.name, "decision": decision, "items": items}
    out["gate"] = gate_reasons(root, folder)
    out["settled"] = [
        {"id": d["id"], "text": d["text"], "reason": d["settled"]} for d in ledger if d["settled"]
    ]
    # The lines autopilot answered while the person was away (216 R5): its calls, never theirs,
    # listed apart so the person can weigh each and overturn it.
    out["autopilot"] = [
        {"id": d["id"], "kind": d["kind"], "question": d["text"], "answer": d["answer"]}
        for d in ledger if d["decided_by"] == "autopilot"
    ]  # fmt: skip
    if answered is not None:
        ids = [i.strip() for i in answered.split(",") if i.strip()]
        by_id = {d["id"]: d for d in ledger}
        wrong = [i for i in ids if not (by_id.get(i) or {}).get("decided")]
        if wrong or not ids:
            said = ", ".join(wrong) or "no id"
            return emit({"refusals": [f"{said} isn't a decided line in decisions.md"]}, 1)
        number = folder.name.split("-", 1)[0]
        gate = out["gate"]
        # The whole ledger's, never only the ids passed (456 R3): an answer given at an earlier
        # decide, never built, is still one the build doesn't follow.
        out["unbuilt"] = unbuilt_answers(root, folder)
        if items:
            out["next"] = "decide"
        elif restart_answered(ledger):
            # The approach to reconsider (465 R9): a restart, never a patch round.
            out["next"], out["then"] = "restart", f"/sdlc-factory:build {number}"
        elif out["unbuilt"]:
            # A patch round builds them, for a READY as for an ESCALATE (R9).
            out["next"], out["then"] = "rebuild", f"/sdlc-factory:build {number}"
        elif gate and not all(r["cleared"] for r in gate["reasons"]):
            out["next"], out["then"] = "gate", f"sdlc.py gate {number}"
        else:
            out["next"] = "ship"
    return emit(out)


@command(
    "ask",
    "what the person has to decide on a change, read-only",
    arg("id"),
    arg("--answered", help="the ids just answered, comma-separated: says `next`"),
)
def cli_ask(root: Path, args) -> int:
    return cmd_ask(root, args.id, args.answered)


AUTOPILOT_UPGRADES = (
    "autopilot never upgrades a change: an answer of `upgrade to Tier 2` is the person's"
)

AUTOPILOT_MOVES = "moving a requirement to Verification is the person's"

AUTOPILOT_FINDINGS = "a finding is the person's to read: autopilot never answers one"

AUTOPILOT_LOOKS = "a look is the person's choice to make: autopilot never answers one"

AUTOPILOT_RECONSIDERS = "reconsidering the approach is the person's: autopilot never answers it"

AUTOPILOT_AMENDS = "adding a requirement to the spec is the person's"

AUTOPILOT_PERSON = "a step before the slow gate is the person's to do: autopilot never answers one"


def autopilot_answer(entry: dict) -> tuple[str | None, str | None]:
    """What autopilot answers an open ledger line with, and why it can't: a default its assumed
    default (`KEPT_ANSWER`), a blocking line the first `- OPTION:` its raiser gave, its
    recommendation. A blocking line with none, or whose first is `upgrade to Tier 2` (216 R18) or
    `move R<n> to Verification` (241 R15), is the person's; so is a look, and the reconsider line
    (465 R12): an actionable look and the approach are the person's choice."""
    if entry["kind"] == "default":
        return KEPT_ANSWER, None
    if entry["kind"] == "look":
        return None, AUTOPILOT_LOOKS
    if is_reconsider(entry["source"], entry["kind"], entry["text"]):
        return None, AUTOPILOT_RECONSIDERS
    if entry["kind"] == "finding":
        return None, AUTOPILOT_FINDINGS
    if entry["text"].startswith(BEFORE_BUILD_TEXT):
        # Ticking `done` would say a step nobody ran was run (448 R17).
        return None, AUTOPILOT_PERSON
    if not entry["options"]:
        return None, f"{entry['id']} is blocking with no option recommended: it is the person's"
    answer = entry["options"][0]["option"]
    if UPGRADE_ANSWER_RE.match(answer):
        return None, AUTOPILOT_UPGRADES
    if MOVE_ANSWER_RE.match(answer):
        return None, AUTOPILOT_MOVES
    return answer, None


@memo_call
def cmd_answer(root: Path, ident: str, decision: str, by: str) -> int:
    """Answer open ledger line `decision` as autopilot (216 R5, R17): ticked, with
    `DECIDED_AUTOPILOT` and `autopilot_answer()`'s answer, never `DECIDED`, the person's word.
    Refused, writing nothing, outside a live run's children (R2), for a line that isn't open, and
    for a call `autopilot_answer()` leaves the person.

    It reads and rewrites `decisions.md` with no lock. That is safe only because the loop never
    runs `answer` or `decisions` for a change while another command of that change runs: it
    answers a change's lines one after another, and the only commands it starts together are a
    review's roles, which never write the ledger (228 R5, pinned by
    `test_no_ledger_writer_runs_beside_another_step_of_its_change`). Anything that starts `answer`
    beside another writer of the same change's ledger must add a lock first."""
    if why := by_refusal(root, by) or (
        None if by == "autopilot" else "answer needs --by autopilot"
    ):
        return emit({"refusals": [why]}, 1)
    folder, refusal = find_change(root, ident)
    if refusal:
        return emit({"refusals": [refusal]}, 1)
    entry = next((d for d in read_ledger(folder) if d["id"] == decision), None)
    if entry is None or not entry["open"]:
        return emit(
            {"change": folder.name, "refusals": [f"{decision} isn't open in decisions.md"]}, 1
        )
    answer, why = autopilot_answer(entry)
    if why:
        return emit({"change": folder.name, "refusals": [why]}, 1)
    path = folder / "decisions.md"
    lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
    for i, line in enumerate(lines):
        m = LEDGER_RE.match(line)
        if m and m.group(2) == decision:
            body = line.rstrip("\r\n").replace("- [ ] ", "- [x] ", 1)
            lines[i] = f"{body}{DECIDED_AUTOPILOT}{answer}\n"
            break
    path.write_text("".join(lines), encoding="utf-8", newline="\n")
    return emit({"change": folder.name, "decision": decision, "kind": entry["kind"],
                 "answer": answer, "by": "autopilot"})  # fmt: skip


@command(
    "answer",
    "answer an open ledger line as autopilot, under its run lock",
    arg("id"),
    arg("decision", help="the ledger id, D<n>"),
    arg("--by", choices=("autopilot",), required=True),
)
def cli_answer(root: Path, args) -> int:
    return cmd_answer(root, args.id, args.decision, args.by)


def stop_text(
    change: str,
    way: str,
    problems: list[str],
    stuck: list[str] | tuple = (),
    untestable: list[str] | tuple = (),
    park: dict | None = None,
) -> str:
    """`runs/stopped.md`'s text: the way on, its short sentence, the longer one (`WAYS_WHY`), each
    problem on a line of its own, and under them the reasons the run had stopped early, if it had
    (`early_lines()`), so the record says the whole of where the run stands. A `parked` stop's
    sentences name the park's resource and holder."""
    ident = change.split("-", 1)[0]
    park = park or {}
    words = {"id": ident, "resource": park.get("resource") or "the resource",
             "holder": park.get("holder") or "unknown"}  # fmt: skip
    lines = [f"STOPPED: {way}", f"NEXT: {WAYS[way].format(**words)}", ""]
    lines += [WAYS_WHY[way].format(**words), ""]
    lines += [f"- PROBLEM: {' '.join(p.split())}" for p in problems]
    lines += early_lines(stuck, untestable)
    return "\n".join(lines) + "\n"


def early_lines(stuck: list[str], untestable: list[str]) -> list[str]:
    """The lines a record carries for a run stopped early (`early_stop()`): `- STUCK:` for each
    change its arbiter kept two rounds running, `- UNTESTABLE:` for each requirement its builder
    says no test can show. For the board's card; the loop never reads them back."""
    lines = [f"- STUCK: {' '.join(s.split())}" for s in stuck or ()]
    return lines + [f"- UNTESTABLE: {' '.join(u.split())}" for u in untestable or ()]


def _utc_now() -> str:
    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def read_step(text: str) -> dict | None:
    """`runs/step.md`'s fields, or None when it doesn't open with a `STEP:` line."""
    lines = text.splitlines()
    step = STEP_RE.match(lines[0]) if lines else None
    if not step:
        return None

    def field(regex: re.Pattern) -> str | None:
        found = [m.group(1) for m in map(regex.match, lines) if m]
        return found[0] if found else None

    rnd, limit, names = field(ROUND_RE), field(LIMIT_RE), field(REVIEWERS_RE)
    return {
        "step": step.group(1), "round": int(rnd) if rnd else None,
        "limit": int(limit) if limit else None,
        "reviewers": [n.strip() for n in (names or "").split(",") if n.strip()],
        "since": field(SINCE_RE), "after": field(AFTER_RE),
        "stuck": [m.group(1) for m in map(STUCK_RE.match, lines) if m],
        "untestable": [m.group(1) for m in map(UNTESTABLE_RE.match, lines) if m],
        "depth": field(DEPTH_RE), "role": field(ROLE_RE),
    }  # fmt: skip


def step_text(out: dict, since: str, after: str | None = None) -> str:
    """`runs/step.md`'s text for one `verdicts` reading: the step, its round, the run's round
    limit and expected reviewers, since when, on a pause (`PAUSES`) the step it paused at, the
    depth it reviews at (`DEPTH:`, when the reading has one), on a `mend` the role it mends
    (`ROLE:`), and on a run stopped early why (`early_lines()`, from the reading's `stuck` and
    `untestable`)."""
    rnd = "" if out.get("round") is None else str(out["round"])
    lines = [
        f"STEP: {out['next']}", f"ROUND: {rnd}", f"LIMIT: {out.get('limit') or ''}",
        f"REVIEWERS: {', '.join(out.get('reviewers') or [])}", f"SINCE: {since}",
    ]  # fmt: skip
    if after:
        lines.append(f"AFTER: {after}")
    if out.get("depth") in ("full", "light"):
        lines.append(f"DEPTH: {out['depth']}")
    if out.get("role"):
        lines.append(f"ROLE: {out['role']}")
    lines += early_lines(out.get("stuck") or [], out.get("untestable") or [])
    return "\n".join(line.rstrip() for line in lines) + "\n"


def _record_step(folder: Path, out: dict) -> None:
    """Write `runs/step.md` for this reading, keeping the record's `SINCE:` while its step and
    round hold, and on a pause (`PAUSES`) the step it paused at."""
    path = folder / STEP
    try:
        old = read_step(path.read_text(encoding="utf-8", errors="replace"))
    except OSError:
        old = None
    same = old and old["step"] == out["next"] and old["round"] == out.get("round")
    since = old["since"] if same and old["since"] else _utc_now()
    after = None
    if out["next"] in PAUSES and old:
        after = old["after"] if old["step"] in PAUSES else old["step"]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(step_text(out, since, after), encoding="utf-8", newline="\n")


def _record_mend(folder: Path, rnd: int, role: str) -> str | None:
    """Write `runs/step.md` as a `mend` of `role` for round `rnd`, since now, as `agent --task
    mend` starts its session, so the board and `status` show the stop being mended rather than
    waiting on the person (233), and return the record's text before, or None without one, for a
    failed session to put back (`_unrecord_mend()`). The last reading's limit, reviewers and depth
    are kept; the next `verdicts --record` writes the record over, and `runs/stopped.md` stays
    its own."""
    path = folder / STEP
    try:
        before = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        before = None
    old = read_step(before or "") or {}
    out = {"next": "mend", "round": rnd, "limit": old.get("limit"), "role": role,
           "reviewers": old.get("reviewers") or [], "depth": old.get("depth")}  # fmt: skip
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(step_text(out, _utc_now()), encoding="utf-8", newline="\n")
    return before


def _unrecord_mend(folder: Path, before: str | None) -> None:
    """Put `runs/step.md` back as it was before a mend whose session failed, so no card says
    `mending` while no session runs."""
    path = folder / STEP
    if before is None:
        path.unlink(missing_ok=True)
    else:
        path.write_text(before, encoding="utf-8", newline="\n")


def owed_by(out: dict, stopped: str | None) -> str:
    """Whose step a `verdicts` reading names (435 R3): `person` for a decision, a written spec
    awaiting the yes, and a stop whose way isn't `mend` once `runs/stopped.md` records that way
    (`stopped`, the way it holds, or None); `wait` for a park and a run that is done; every
    other step, a `mend` stop and a stop not yet recorded among them, `supervisor`."""
    step = out["next"]
    if step in PERSON_STEPS or (step == "spec" and out.get("written")):
        return "person"
    if step in WAIT_STEPS:
        return "wait"
    if step == "stop" and out.get("way") != "mend" and stopped == out.get("way"):
        return "person"
    return "supervisor"


def owed_text(out: dict, owed: str, by: str, at: str) -> str:
    """`runs/owed.md`'s text for one reading (R2)."""
    step = "mend" if out["next"] == "stop" and out.get("way") == "mend" else out["next"]
    rnd = "" if out.get("round") is None else str(out["round"])
    lines = [f"NEXT: {step}", f"ROUND: {rnd}", f"OWED: {owed}", f"BY: {by}", f"AT: {at}"]
    return "\n".join(line.rstrip() for line in lines) + "\n"


def read_owed(text: str) -> dict | None:
    """`runs/owed.md`'s fields, or None unless it opens with `NEXT:` and holds `OWED:` and `AT:`.
    `sdlc`'s `factory_records.py` keeps a copy, pinned."""
    lines = text.splitlines()
    step = NEXT_RE.match(lines[0]) if lines else None

    def field(regex: re.Pattern) -> str | None:
        found = [m.group(1) for m in map(regex.match, lines) if m]
        return found[0] if found else None

    owed, at, rnd = field(OWED_RE), field(OWED_AT_RE), field(ROUND_RE)
    if not step or not owed or not at:
        return None
    return {"next": step.group(1), "round": int(rnd) if rnd else None, "owed": owed,
            "by": field(OWED_BY_RE), "at": at}  # fmt: skip


def _stopped_way(folder: Path) -> str | None:
    """The way `runs/stopped.md` records, or None without one that reads."""
    try:
        first = (folder / STOPPED).read_text(encoding="utf-8", errors="replace").partition("\n")[0]
    except OSError:
        return None
    found = STOPPED_RE.match(first)
    return found.group(1) if found else None


def _record_owed(root: Path, ident: str, by: str) -> None:
    """Write `runs/owed.md` for change `ident` as a command ends (R2), only while its `stage:`
    reads `build`, from a fresh `loop_state()` reading with no `--head`. Advisory: a failure to
    read or write is swallowed, so it never turns a step's result into another."""
    try:
        folder, refusal = find_change(root, ident)
        if refusal:
            return
        if frontmatter((folder / "intent.md").read_text(encoding="utf-8")).get("stage") != "build":
            return
        # The command may have moved what git answered before it ran.
        _git_forget()
        out, refusal = run_state.loop_state(root, ident, None)
        if refusal:
            return
        text = owed_text(out, owed_by(out, _stopped_way(folder)), by, _utc_now())
        path = folder / OWED
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    except Exception:
        return


def read_land_step(text: str) -> dict | None:
    """`runs/land-step.md`'s fields, or None when it doesn't open with a `STEP:` line."""
    lines = text.splitlines()
    step = STEP_RE.match(lines[0]) if lines else None
    if not step:
        return None

    def field(regex: re.Pattern) -> str | None:
        found = [m.group(1) for m in map(regex.match, lines) if m]
        return found[0] if found else None

    rnd, moves, limit = field(ROUND_RE), field(MOVES_RE), field(LIMIT_RE)
    train = next((m for m in map(TRAIN_RE.match, lines) if m), None)
    return {
        "step": step.group(1), "round": int(rnd) if rnd else None,
        "moves": int(moves) if moves else None, "limit": int(limit) if limit else None,
        "since": field(SINCE_RE), "after": field(AFTER_RE),
        "problems": [m.group(1) for m in map(PROBLEM_RE.match, lines) if m],
        "train": {"k": int(train.group(1)), "n": int(train.group(2))} if train else None,
        "waits": field(WAITS_RE),
    }  # fmt: skip


def read_land_times(text: str) -> list[dict]:
    """`runs/land-times.jsonl`'s rows, each `{"step", "round", "seconds"}`, in order: a row that
    isn't an object with a text `step`, an integer or null `round` and a number of `seconds` not
    below 0 is passed over. The board keeps a copy, pinned over a shared table."""
    rows = []
    for line in text.splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if not isinstance(row, dict) or not isinstance(row.get("step"), str):
            continue
        rnd, seconds = row.get("round"), row.get("seconds")
        if rnd is not None and (not isinstance(rnd, int) or isinstance(rnd, bool)):
            continue
        if not isinstance(seconds, int | float) or isinstance(seconds, bool) or seconds < 0:
            continue
        rows.append({"step": row["step"], "round": rnd, "seconds": float(seconds)})
    return rows


def land_step_text(
    out: dict, since: str, after: str | None = None, problems: list[str] = ()
) -> str:
    """`runs/land-step.md`'s text: the step, the landing round, the moves followed and their
    bound, since when, the change's place in a train (`TRAIN: k of n`, when `out` has `train`),
    and on a stop the step it stopped after and why, each problem one line."""
    rnd = "" if out.get("round") is None else str(out["round"])
    lines = [
        f"STEP: {out['step']}", f"ROUND: {rnd}", f"MOVES: {out.get('moves') or 0}",
        f"LIMIT: {out.get('limit') or ''}", f"SINCE: {since}",
    ]  # fmt: skip
    if train := out.get("train"):
        lines.append(f"TRAIN: {train['k']} of {train['n']}")
    if waits := out.get("waits"):
        lines.append(f"WAITS: {waits}")
    if after:
        lines.append(f"AFTER: {after}")
    lines += [f"- PROBLEM: {' '.join(p.split())}" for p in problems]
    return "\n".join(line.rstrip() for line in lines) + "\n"


def _record_land(
    root: Path, folder: Path, step: str, problems: list[str] = (), waits: str | None = None
) -> None:
    """Write `runs/land-step.md` for landing step `step`, keeping `SINCE:` while the step and
    round hold (the reviewers started together share one start); a `stop` or an `eject` records
    the step it stopped after, the one the record named, and `problems`; a change a train names
    carries its place, `TRAIN: k of n`, and the train's moves; a `wait` what it waits on
    (`WAITS:`). When the step or round changes, the one replaced (never a stop) is added to
    `runs/land-times.jsonl` with its seconds since its `SINCE:` and that `since`, for the board's
    typical times and `sdlc`'s close, which times the landing from the earliest. Each problem
    is written through `_placeholders()`, as the other records the change commits, so a refusal
    naming this machine's paths never fails the repo's scan."""
    path = folder / LAND_STEP
    try:
        old = read_land_step(path.read_text(encoding="utf-8", errors="replace"))
    except OSError:
        old = None
    moves = folder / LAND_MOVES
    out = {
        "step": step, "round": land_round(folder) or None,
        "moves": len(moves.read_text(encoding="utf-8").splitlines()) if moves.is_file() else 0,
        "limit": load_config(root)[0]["land"]["moves"],
    }  # fmt: skip
    train = read_train(root)
    if train and folder.name in train["order"]:
        out["moves"] = train["moves"]
        out["train"] = {"k": train["order"].index(folder.name) + 1, "n": len(train["order"])}
    if waits:
        out["waits"] = waits
    same = old and old["step"] == step and old["round"] == out["round"]
    now = _utc_now()
    since = old["since"] if same and old["since"] else now
    after = None
    if step in ("stop", "eject") and old:
        after = old["after"] if old["step"] in ("stop", "eject") else old["step"]
    path.parent.mkdir(parents=True, exist_ok=True)
    if old and not same and old["since"] and old["step"] not in ("stop", "eject"):
        fmt = "%Y-%m-%dT%H:%M:%SZ"
        took = datetime.strptime(now, fmt) - datetime.strptime(old["since"], fmt)
        row = {"step": old["step"], "round": old["round"],
               "seconds": max(0.0, took.total_seconds()), "since": old["since"]}  # fmt: skip
        with (folder / LAND_TIMES).open("a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(row) + "\n")
    problems = [_placeholders(p, root) for p in problems]
    path.write_text(land_step_text(out, since, after, problems), encoding="utf-8", newline="\n")


# A stopped run's record (`STOPPED_RE` reads its line): here, above `verdicts`, whose help names it.
STOPPED = Path("runs") / "stopped.md"


@memo_call
def cmd_verdicts(
    root: Path, ident: str, head: str | None, record: bool = False, now: datetime | None = None
) -> int:
    """The review rounds and the decision so far, and the step the loop takes next:

    - `build`: no builder report yet: run the builder (`build/round-1.md`).
    - `gate`: run `gate` on `round`'s build, which no attempt has judged as it stands now.
    - `parked`: the host answered `round`'s gate busy (`runs/parked.md`, `parked`): wait until its
      `retry` (`park --wait`), then read again; past its `deadline` the park is a `stop` whose
      way is `parked`.
    - `fix`: the gate is red on `round`'s build: resume the builder with
      `build/round-<round>.gate.md`; its report is added to `build/round-<round>.md`. A red gate
      more than `GATE_FIXES` times in a round is a `stop`.
    - `review`: run the reviewers for `round` (all of them, or the `missing` ones), once its
      gate is green or the base branch names none (`gate` null, `gate_why`).
    - `arbitrate`: run the arbiter on `round`'s changes, before any rework.
    - `rework`: resume the builder with `round`'s kept changes; its report is
      `build/round-<round+1>.md`. Never when the round stopped the run early (`early_stop()`):
      `stuck`, the changes its arbiter kept two rounds running, or `untestable`, the requirements
      its builder report says no test can show. A person's step (`person`, `person_steps()`)
      stops nothing: it waits for the landing.
    - `approve`: carry what's unresolved to notes.md and run the approver; `exhausted` when the
      rounds ran out with changes kept or the run stopped early, and the approver must escalate.
    - `decide`: a blocking decision in `decisions.md` is waiting for the person (`pending`).
    - `move`: the person answered `moving`, a blocking decision, `move R<n> to Verification`, on
      a Tier 2 change: run `move`.
    - `amend`: the person answered `amending`, a blocking decision, `add a requirement: <words>`,
      on a Tier 2 change whose spec doesn't hold it yet: run `amend`, then `decided` (378 R11).
    - `upgrade`: the person answered `upgrading`, a blocking decision, `upgrade to Tier 2`, on a
      Tier 1 change: run `upgrade`. A record left with the tier still 1 names it again, to finish.
    - `spec`: an upgraded change (`upgraded`) owes its spec before round `round` builds: draft it
      and ask for it, `written` true once `spec.md` is no longer its scaffold. At `stage: build`,
      `build` at that round, the builder resumed.
    - `done`: the decision is in.
    - `stop`: a problem, or `HEAD` moved: an agent committed, which none may. An agent's edit of
      `decisions.md` or `spec.md` in its own session (the vouched `runs/edited.md`,
      `edit_problems()`) is one, never mended: the person restores the file. So is a checkout
      that changes the register against where the change left the base
      (`run_state.register_problems()`,
      412), read before any gate or reviewer, its way `rerun`.

    What has been built and what has been reviewed are compared by round: a builder report newer
    than the last complete review round is always reviewed, whether it came from a rework or from
    an answer the person gave, so no build reaches the approver unreviewed.

    A stop names its `way` on (`WAYS`): `ship` when `HEAD` moved, `mend` when every problem is a
    missing `## Evidence`, a last-round reply with no verdict read, its lines disagreeing
    (`preamble()`) or none at all (`unanswered()`, 301), the arbiter's unread answers in the last
    round, or a decision with none read, its lines disagreeing (`decision_preamble()`) or none at
    all, with the roles that have a mend left in `mend`; when every such reply
    problem's role has used its mend, `reask` with the roles to ask afresh in `reask` (264), and
    once those are used too, `hand`; `parked` when the one problem is a park past its deadline,
    `rerun` otherwise. A role is mended once a round and asked afresh once a round, each counted
    from `runs/mended` (`mended()`, `reasked()`).

    Run `decisions` first: this reads the ledger as it stands, and writes nothing, but with
    `--record`, which only the supervisor passes and only with `--head`: then a stop is written to
    `runs/stopped.md` (`stop_text()`) for the board and status, from this same reading, and any
    other step removes it; and every reading is written to `runs/step.md` (`step_text()`) for the
    board's step track, its `SINCE:` kept while the step and round hold; and a stale park
    (another round's, or one whose gate has run since) is removed. Nothing in the loop reads
    either record back. `now` is the clock a park is read against, the real one by default.

    Beside the step: the run's `depth` (`depth()`), `reworked` (the paths the round to review
    changed since the last, from the snapshots), `settled` (what earlier rounds answered, never
    raised again), and for the arbiter, `repeats` (a change raised again) and `untouched` (one on
    a path the change doesn't touch: pre-existing, never reworked); and `handed`, the cheap nits
    (`cheap_nits()`) a `rework` gives the builder beside its kept changes, or that the `review`
    after it names to the roles that raised them. Nits never make a step: a round with nits and no
    kept change goes to `approve`. At a `review` step, `answered` is the round's reading as a round
    only answers wrote (`answer_round()`): whether its reviewers narrowed, why, the answers, the
    delta and the list it is judged against; null at any other step or with no record.
    """
    if record and not head:
        why = "--record needs --head: without it a stop for HEAD moving would be removed"
        return emit({"refusals": [why]}, 1)
    out, refusal = run_state.loop_state(root, ident, head, now)
    if refusal:
        return emit({"refusals": [refusal]}, 1)
    if record:
        folder, _ = find_change(root, ident)
        path = folder / STOPPED
        if out["park_stale"]:
            (folder / PARKED).unlink(missing_ok=True)
        if out["next"] == "stop":
            path.parent.mkdir(parents=True, exist_ok=True)
            text = stop_text(
                folder.name, out["way"], out["problems"], out["stuck"], out["untestable"],
                out["parked"],
            )  # fmt: skip
            path.write_text(text, encoding="utf-8", newline="\n")
        else:
            path.unlink(missing_ok=True)
        _record_step(folder, out)
    return emit(out)


@command(
    "verdicts",
    "the review rounds, the decision, the next step",
    arg("id"),
    arg("--head", help="HEAD as `start` printed it; a move is a stop"),
    arg(
        "--record", action="store_true", help=f"write a stop to {STOPPED.as_posix()}, or remove it"
    ),
)
def cli_verdicts(root: Path, args) -> int:
    return cmd_verdicts(root, args.id, args.head, args.record)


@memo_call
def cmd_carry(root: Path, ident: str) -> int:
    """Each change the last complete round still asks for and the arbiter kept (every one, in a
    round from before there was an arbiter), every pre-existing problem a reviewer found, and each
    nit weighed `high` or `L` (`agent_findings()`'s `note`), as an unticked `- [ ]` line in
    notes.md, so `/sdlc:ship` must give each a disposition. Once only: a line already there,
    ticked or not, isn't added again. Then the record: every agent finding of every complete
    round, in `findings.md` beside notes.md (`write_findings()`), each nit left unfiled with its
    `Reason:` (`agent_findings()`)."""
    cfg, _ = load_config(root)
    folder, refusal = find_change(root, ident)
    if refusal:
        return emit({"refusals": [refusal]}, 1)
    rounds, _, _ = _rounds_at_depth(root, folder, cfg)
    done = [r for r in rounds if r["complete"]]
    wanted = []
    if done:
        last = done[-1]
        if last["verified"] is not None:
            wanted += [f"{k['role']}: {k['change']}" for k in last["verified"]["kept"]]
        else:
            for role, review in last["reviews"].items():
                if review["verdict"] == "CHANGES":
                    wanted += [f"{role}: {text}" for text in review["changes"]]
    for r in rounds:
        for review in r["reviews"].values():
            wanted += [f"pre-existing: {text}" for text in review["preexisting"]]
    # A nit weighed `high` or `L` is no nit: left undone, for the approver to propose like any.
    wanted += [f"{i['role']}: {i['text']}" for i in agent_findings(rounds) if i["note"]]
    wanted = list(dict.fromkeys(wanted))
    notes = folder / "notes.md"
    text = notes.read_text(encoding="utf-8") if notes.is_file() else ""
    added = [item for item in wanted if item not in text]
    if added:
        if not text:
            text = NOTES_HEAD
        if not text.endswith("\n"):
            text += "\n"
        text += "\n" + "".join(f"- [ ] {item}\n" for item in added)
        notes.write_text(text, encoding="utf-8", newline="\n")
    findings = write_findings(folder, rounds)
    return emit({"change": folder.name, "notes": str(notes), "added": added, "findings": findings})


@command(
    "carry",
    "unresolved changes to notes.md as `- [ ]` items",
    arg("id"),
)
def cli_carry(root: Path, args) -> int:
    return cmd_carry(root, args.id)


def agent_findings(rounds: list[dict]) -> list[dict]:
    """Every distinct `(role, text)` the complete `rounds` raised, as the record's findings, in
    round order (the build's rounds, then the landing's), then `REVIEWERS` order, then each file's
    order (its changes, its pre-existing problems, its nits): a change the arbiter kept is
    `fixed`, or `recorded` while the last complete build round still carries it to notes.md, or
    the last landing round kept it and no later one followed; one it dropped is `wrong` with its
    why; a pre-existing problem `recorded`. In a round from before there was an arbiter, every
    change counts as kept. A change asked under a `PASS` verdict was never asked. The same
    `(role, text)` in a build round and a landing round is one finding, the first.

    A nit is keyed by its text without its weights, which the latest complete build round that
    raised it gives, and disposed of by them, never by a model: without weights it is `minor`;
    `high` value is never a nit but an `important` finding, and `L` cost an idea, each `recorded`
    and `note`d for notes.md. Any other is filed from its role's last round only (230 R1, R2):
    one a later complete build round of its role (a restart's or an upgrade's first round
    included) doesn't raise again word for word is never filed, whatever its weights, but `minor`
    with `REPEAT_REASON` when a nit of that later round names the same path, since it is that one
    reworded, and `fixed` with `FIXED_REASON` when none does; the path only labels it. Of the
    rest, `low` value is `minor` (`LOW_REASON`), and every other is `recorded`, to file as a
    `[nit]` entry (`file`), but one naming no path, and any past the first `NIT_CAP`, `minor`.
    Only the build's rounds are weighed, so what the landing filed is what the record says: a nit
    only a landing round raised, after the filing, is `minor`."""
    done = [r for r in rounds if r["complete"]]

    def kept_of(r: dict) -> list[tuple[str, str]]:
        if r["verified"] is not None:
            return [(k["role"], k["change"]) for k in r["verified"]["kept"]]
        return [(role, c) for _, role, c in asked_changes(r["reviews"])]

    carried = set()
    for kind in ("round", "land"):
        last = [r for r in done if r.get("kind", "round") == kind][-1:]
        carried |= set(kept_of(last[0])) if last else set()
    kept = {k for r in done for k in kept_of(r)}
    why = {(d["role"], d["change"]): d["why"] for r in done
           for d in (r["verified"] or {"dropped": []})["dropped"]}  # fmt: skip
    found: dict[tuple[str, str], dict] = {}
    latest: dict[tuple[str, str], tuple[int, dict]] = {}
    for r in done:
        for role in [x for x in REVIEWERS if x in r["reviews"]]:
            review = r["reviews"][role]
            asked = review["changes"] if review["verdict"] == "CHANGES" else []
            nits = review.get("nits") or []
            for nit in nits if r.get("kind", "round") == "round" else ():
                latest[(role, nit["text"])] = (r["round"], nit)
            for kind, texts in (("change", asked), ("pre-existing", review["preexisting"]),
                                ("nit", [n["text"] for n in nits])):  # fmt: skip
                for text in texts:
                    if (role, text) in found:
                        continue
                    item = {"role": role, "text": text, "round": r["round"], "reason": None,
                            "kind": r.get("kind", "round"), "file": None,
                            "note": False}  # fmt: skip
                    if kind == "pre-existing":
                        item.update(rank="pre-existing", disposition="recorded")
                    elif kind == "nit":
                        item.update(rank="nit")
                    elif (role, text) in carried:
                        item.update(rank="important", disposition="recorded")
                    elif (role, text) in kept:
                        item.update(rank="important", disposition="fixed")
                    elif (role, text) in why:
                        item.update(rank="important", disposition="wrong", reason=why[(role, text)])
                    else:
                        continue
                    found[(role, text)] = item
    built = [r for r in rounds if r.get("kind", "round") == "round"]
    nit_paths: dict[str, list[tuple[int, str | None]]] = {}  # each role's nits' paths, by round
    filed = 0
    for (role, text), item in found.items():
        if item["rank"] != "nit":
            continue
        if (role, text) not in latest:
            item.update(disposition="minor", reason=NIT_REASON)
            continue
        last, nit = latest[(role, text)]
        later = [r for r in built if r["complete"] and r["round"] > last and role in r["reviews"]]
        if nit["cost"] is None:
            item.update(disposition="minor", reason=NIT_REASON)
            continue
        item.update(theme=nit["theme"], cost=nit["cost"], value=nit["value"])
        if nit["value"] == "high":
            item.update(rank="important", disposition="recorded", reason=HIGH_REASON, note=True)
        elif nit["cost"] == "L":
            item.update(disposition="recorded", reason=IDEA_REASON, note=True)
        elif later:
            if role not in nit_paths:
                nit_paths[role] = [(r["round"], _nit_path(role, n["text"])) for r in built
                                   if r["complete"] and role in r["reviews"]
                                   for n in r["reviews"][role].get("nits") or []]  # fmt: skip
            path = _nit_path(role, text)
            again = [rnd for rnd, at in nit_paths[role] if rnd > last and path and at == path]
            if again:
                item.update(disposition="minor", reason=REPEAT_REASON.format(round=again[-1]))
            else:
                item.update(disposition="fixed", reason=FIXED_REASON)
        elif nit["value"] == "low":
            item.update(disposition="minor", reason=LOW_REASON)
        else:
            pass_, said = finding_pass(role, text)
            m = LEAD_RE.match(said)
            if not m:
                item.update(disposition="minor", reason=NO_PATH_REASON)
            elif filed >= NIT_CAP:
                item.update(disposition="minor", reason=CAP_REASON)
            else:
                filed += 1
                item.update(disposition="recorded")
                item["file"] = {
                    "title": first_sentence(m.group(3)).strip() or said, "text": said,
                    "theme": nit["theme"], "paths": [m.group(1)], "cost": nit["cost"],
                    "value": nit["value"], "pass": pass_, "role": role, "round": item["round"],
                }  # fmt: skip
    return list(found.values())


def earlier_nits(
    rounds: list[dict], rnd: int, role: str, handed: list[str]
) -> tuple[int | None, list[str]]:
    """The nits `role` raised in its latest complete build round before `rnd` (a restart's or an
    upgrade's earlier run included), as that round and each nit's text with its weights put back,
    for the review of `rnd` to raise again any still true (230 R4); but the ones `handed` already
    names. Read from the rounds alone."""
    before = [r for r in rounds
              if r["round"] < rnd and r.get("complete") and r.get("kind", "round") == "round"
              and role in r["reviews"]]  # fmt: skip
    if not before:
        return None, []
    nits = [
        n["text"] + (f" {{{n['theme']} {n['cost']} {n['value']}}}" if n["cost"] else "")
        for n in before[-1]["reviews"][role].get("nits") or []
        if n["text"] not in handed
    ]
    return before[-1]["round"], nits


def _nit_path(role: str, text: str) -> str | None:
    """The path a nit's text leads with (`LEAD_RE`), its pass taken off first; None without one."""
    m = LEAD_RE.match(finding_pass(role, text)[1])
    return m.group(1) if m else None


def finding_section(n: int, item: dict) -> str:
    """One agent finding as findings.md's `## F<n>. [rank] [pass] title` section: its title the
    text after its lead, to the first sentence's end; its whole line below; `Evidence:` its
    leading `path[:line]`, else the review file it is in."""
    pass_, text = finding_pass(item["role"], item["text"])
    kind = item.get("kind", "round")
    where = f"reviews/{kind}-{item['round']}/{item['role']}.md"
    m = LEAD_RE.match(text)
    cited = (m.group(1) + (f":{m.group(2)}" if m.group(2) else "")) if m else where
    title = first_sentence(m.group(3) if m else text).strip() or text
    which = "landing round" if kind == "land" else "round"
    lines = [f"## F{n}. [{item['rank']}] [{pass_}] {title}", "", text, "",
             f"Evidence: {cited}", f"Class: {item['role']} review, {which} {item['round']}",
             f"Disposition: {item['disposition']}"]  # fmt: skip
    if item.get("file"):
        lines += [f"Theme: {item['theme']}", f"Cost: {item['cost']}", f"Value: {item['value']}"]
    if item["reason"]:
        lines.append(f"Reason: {item['reason']}")
    lines.append(f"By: {item['role']}")
    return "\n".join(lines) + "\n"


def write_findings(folder: Path, rounds: list[dict]) -> int:
    """findings.md with the agents' findings (`agent_findings()`) in place of the ones a run of
    this wrote before, found by their `By:` naming a factory role: its title and note, a line
    `_note_line()` set in it included, and every other section, ship's own, kept as written, and
    the agents' numbered after the highest id kept. Started from `FINDINGS_HEAD` when missing.
    With no complete round, an existing file is left as it is. How many agent findings it holds."""
    path = folder / "findings.md"
    text = path.read_text(encoding="utf-8") if path.is_file() else FINDINGS_HEAD
    if not any(r["complete"] for r in rounds):
        if not path.is_file():
            path.write_text(text, encoding="utf-8", newline="\n")
        return 0
    head, sections, fenced = [], [], False
    for line in text.splitlines():
        if FENCE_RE.match(line):
            fenced = not fenced
        if not fenced and line.startswith("## "):
            sections.append([line])
        elif sections:
            sections[-1].append(line)
        else:
            head.append(line)
    agents = {f"By: {r}" for r in REVIEWERS}
    kept = [sec for sec in sections if not agents & {ln.strip() for ln in sec}]
    top = max((int(m.group(1)) for sec in kept if (m := FINDING_HEAD_RE.match(sec[0]))), default=0)
    items = agent_findings(rounds)
    parts = ["\n".join(head).rstrip("\n") + "\n"]
    parts += ["\n".join(sec).rstrip("\n") + "\n" for sec in kept]
    parts += [finding_section(top + i, item) for i, item in enumerate(items, 1)]
    path.write_text("\n".join(parts), encoding="utf-8", newline="\n")
    return len(items)


def _tree_hashes(root: Path, base: str) -> dict[str, str]:
    """Every path the change touches, as path → its content's sha256, or `deleted`. A snapshot,
    the gate's compare and the acceptance digest read it less what can never land
    (`_landing_hashes()`, 422)."""
    found = {}
    for p in _changed_paths(root, base):
        file = root / p
        found[p] = hashlib.sha256(file.read_bytes()).hexdigest() if file.is_file() else "deleted"
    return found


def _landing_hashes(root: Path, base: str) -> dict[str, str]:
    """`_tree_hashes()` less every path that can never land (`landing._unlanded()`, 415), a
    gate's output the base ignores: the one rule a round's snapshot, the gate's before/after
    compare and `accept_build()`'s digest share, so ignored output never moves any of them (422).
    Nothing is deleted: such a path is only not counted."""
    hashes = _tree_hashes(root, base)
    never = landing._unlanded(root, base, list(hashes))
    return {p: digest for p, digest in hashes.items() if p not in never}


@memo_call
def cmd_snapshot(root: Path, ident: str, n: int) -> int:
    """Write `build/round-<N>.files`: a hash of every path the change touches as round `n`'s build
    left it, so the next round's reviewers read what the rework changed, but a path that can never
    land (`landing._unlanded()`, 415), a gate's output the base ignores. A file in the change's
    folder, never a commit, a stash or anything under `.git/`."""
    folder, refusal = find_change(root, ident)
    if refusal:
        return emit({"refusals": [refusal]}, 1)
    if n < 1:
        return emit({"refusals": ["a round is 1 or more"]}, 1)
    base = _base(root)
    if base is None:
        return emit({"refusals": ["no base branch: set [git] base in .sdlc/config.toml"]}, 1)
    lines = [f"{digest}  {p}\n" for p, digest in _landing_hashes(root, base).items()]
    path = snapshot_path(folder, n)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(lines), encoding="utf-8", newline="\n")
    rel = path.relative_to(root).as_posix()
    return emit({"change": folder.name, "snapshot": rel, "paths": len(lines)})


@command(
    "snapshot",
    "hash what a round's build left, for the next",
    arg("id"),
    arg("--round", dest="round", type=int, required=True),
)
def cli_snapshot(root: Path, args) -> int:
    return cmd_snapshot(root, args.id, args.round)


def gate_path(folder: Path, n: int) -> Path:
    return folder / "build" / f"round-{n}.gate.md"


def build_hash(folder: Path, n: int) -> str:
    """Round `n`'s build as the gate judges it: its report and its snapshot together. A fix adds
    to the report and is snapshotted again, so it is always a new build, gated again."""
    digest = hashlib.sha256()
    for path in (folder / "build" / f"round-{n}.md", snapshot_path(folder, n)):
        digest.update(path.read_bytes() if path.is_file() else b"")
        digest.update(b"\0")
    return digest.hexdigest()[:16]


def land_gate_path(folder: Path, n: int) -> Path:
    """The gate on a change rebased while landing, landing round `n`: beside the builder's
    reports, never under `reviews/land-<n>/`, whose every file the landing reads as a review."""
    return folder / "build" / f"land-{n}.gate.md"


def land_build_path(folder: Path, n: int) -> Path:
    """The base branch's `[commands] build` on a landing train's tip, landing round `n`, in the gate
    file's shape (`gate --land --build`): beside the gate's record."""
    return folder / "build" / f"land-{n}.build.md"


def land_checks_path(folder: Path, n: int) -> Path:
    """The approver's judgement of a `checks.md` changed since the person's yes, landing round
    `n` (`agent --task land-checks`): never under `reviews/land-<n>/`, read there as a review."""
    return folder / "build" / f"land-{n}.checks.md"


def read_gate_file(path: Path) -> dict | None:
    """A gate file's attempts, oldest first, or None when there is none: each its verdict, build,
    exit, the command it ran (None before the `Command:` line), its `scope` (`round` for a round
    check's attempt, `land_rest` for a landing's remainder, else `full`), the tree it ran on
    (`worktree`), its changed paths' digest (`changed`), the attempt it stands on (`reused`), each
    None when absent (484 R1), how many paths outside the change folders were untracked as it ran
    (`untracked`, 0 when absent), and its output's tail, unindented ([] for none)."""
    if not path.is_file():
        return None
    attempts: list[dict] = []
    in_tail = False
    for line in path.read_text(encoding="utf-8").splitlines():
        # The gate's output is indented, so a line of it never reads as a record's.
        if line.startswith("## Attempt "):
            attempts.append({"verdict": None, "build": None, "exit": None, "command": None,
                             "scope": "full", "worktree": None, "changed": None,
                             "untracked": 0, "reused": None, "tail": []})  # fmt: skip
            in_tail = False
        elif in_tail and line.startswith("    "):
            attempts[-1]["tail"].append(line[4:])
        elif attempts and line.startswith("Command: "):
            attempts[-1]["command"] = line[len("Command: ") :].strip()
        elif attempts and (m := SCOPE_RE.match(line)):
            attempts[-1]["scope"] = m.group(1)
        elif attempts and (m := WORKTREE_RE.match(line)):
            attempts[-1]["worktree"] = m.group(1)
        elif attempts and (m := CHANGED_RE.match(line)):
            attempts[-1]["changed"] = m.group(1)
        elif attempts and (m := UNTRACKED_RE.match(line)):
            attempts[-1]["untracked"] = int(m.group(1))
        elif attempts and (m := REUSED_LINE_RE.match(line)):
            attempts[-1]["reused"] = m.group(1)
        elif attempts and TAIL_RE.match(line):
            in_tail = True
        elif attempts and (m := ATTEMPT_VERDICT_RE.match(line)):
            attempts[-1]["verdict"] = m.group(1)
        elif attempts and (m := BUILD_RE.match(line)):
            attempts[-1]["build"] = m.group(1)
        elif attempts and line.startswith("Exit: "):
            attempts[-1]["exit"] = line[len("Exit: ") :].strip()
    fails = sum(a["verdict"] == "FAIL" for a in attempts)
    return {"attempts": attempts, "fails": fails}


# The records ledger: one JSON line for each version of a gate, build or accept record the script
# wrote, and of the lists a landing reads as one, `build/land-<k>.untracked`, `runs/unrecorded`
# and `runs/unrun` (`_vouch()`, 298 R3, R4, 421), in the git common dir beside the train's state
# and the gate slots, outside every worktree, so an agent editing the change's folder can't vouch
# for a record it wrote itself. A record is read as a verdict only while `vouched()`. Lines are
# never rewritten: a `train --eject`'s `reset --keep` back to an older version still reads.
# `sdlc.py gate` appends the hand gate's line through core's copies
# (`factory_records.ledger_line()`), pinned to these by `tests/test_records_ledger.py`. It guards
# against a write in a worktree, never one into the git common dir itself.
RECORDS_LEDGER = "sdlc-factory-records.jsonl"
RECORDS_LOCK = "sdlc-factory-records.lock"
RECORDS_LOCK_WAIT = 30.0
# Every record the ledger vouches for, as globs from the change's folder.
RECORD_GLOBS = (
    "build/round-*.gate.md",
    "build/land-*.gate.md",
    "build/land-*.build.md",
    "build/land-accept.md",
    "build/gate.md",
    "build/*.evidence.md",
    "build/round-*.answered.md",
    "build/round-*.directed.md",
    "runs/parked.md",
    "runs/edited.md",
    "build/land-*.untracked",
    "runs/unrecorded",
    "runs/unrun",
)


def _record_digest(text: str) -> str:
    """A record's hash: sha256 of its text with `\\r\\n` read as `\\n`, so a CRLF checkout of
    the same record reads alike."""
    return hashlib.sha256(text.replace("\r\n", "\n").encode("utf-8")).hexdigest()


def _ledger_line(change: str, record: str, text: str) -> str:
    """The ledger's line for one version of a record: change folder's name, the record's path from
    the folder (POSIX) and `_record_digest()`."""
    row = {"change": change, "record": record, "sha256": _record_digest(text)}
    return json.dumps(row) + "\n"


def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    """Append the ledger's line for `text`, about to be written to `path` in change `folder`.
    Raises OSError when it can't, so the caller writes no record the ledger doesn't hold."""
    _append_ledger(root, _ledger_line(folder.name, path.relative_to(folder).as_posix(), text))


def _append_ledger(root: Path, line: str) -> None:
    """Append `line` to the records ledger under an exclusive lock on `RECORDS_LOCK`, waited for
    up to `RECORDS_LOCK_WAIT` seconds. Raises OSError when it can't."""
    where = _slot_dir(root)
    if where is None:
        raise OSError("no git common dir to keep the records ledger in")
    fd = os.open(where / RECORDS_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
    try:
        start = time.monotonic()
        while not _try_lock(fd):
            if time.monotonic() - start >= RECORDS_LOCK_WAIT:
                raise OSError(f"{RECORDS_LOCK} stayed locked for {RECORDS_LOCK_WAIT:g}s")
            time.sleep(0.05)
            _git_forget()
        try:
            with open(where / RECORDS_LEDGER, "a", encoding="utf-8", newline="\n") as f:
                f.write(line)
        finally:
            _unlock(fd)
    finally:
        os.close(fd)


def vouched(root: Path, folder: Path, path: Path) -> bool:
    """Whether the record at `path`, in change `folder`, is one the script wrote: a ledger line
    names this change, this record's path and the hash of the file as it stands. A missing or
    unreadable file or ledger vouches nothing, and a line that won't parse is skipped."""
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return False
    return vouched_text(root, folder, path.relative_to(folder).as_posix(), text)


def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
    """`vouched()` for a record's `text` read from anywhere, a commit included: a ledger line
    names change `folder`, `record` (its POSIX path from the folder) and `text`'s hash."""
    where = _slot_dir(root)
    if where is None:
        return False
    try:
        want = json.loads(_ledger_line(folder.name, record, text))
        lines = (where / RECORDS_LEDGER).read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError, ValueError):
        return False
    for line in lines:
        try:
            if json.loads(line) == want:
                return True
        except ValueError:
            continue
    return False


def ever_vouched(root: Path, folder: Path, record: str) -> bool:
    """Whether the records ledger ever vouched for a version of `record` (its POSIX path from
    change `folder`): a script's line naming both, never a person's-write row (`from`), so a
    record the script never removes that is now gone was removed by someone else (421). False
    without a ledger; a line that won't parse is skipped."""
    where = _slot_dir(root)
    try:
        lines = (where / RECORDS_LEDGER).read_text(encoding="utf-8").splitlines() if where else []
    except (OSError, UnicodeDecodeError):
        return False
    for line in lines:
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if (
            isinstance(row, dict) and row.get("change") == folder.name
            and row.get("record") == record and "from" not in row
        ):  # fmt: skip
            return True
    return False


# The roles whose agents can edit the change's worktree, its folder included: those `agent` watches.
EDITS_ROLES = ("builder", "resolver")
# The record of an agent's edit to a file that is the person's or the script's alone (276).
EDITED = Path("runs") / "edited.md"
# The files no agent may change in its own session: the person's answers, the approved spec, the
# record of an edit to either, so a later session can't clear a stop by removing it, and the note
# of a reply whose evidence record couldn't be written, so a session can't put back a version the
# ledger vouched before its latest line (`evidence.UNRECORDED`, 298 R6), and the note of a reply
# whose session couldn't run its commands, for the same reason (`UNRUN`, 421).
WATCHED = ("decisions.md", "spec.md", EDITED.as_posix(), "runs/unrecorded", UNRUN.as_posix())


# The marker of an agent's own session (378 R4): `_claude()` gives it to every session, an agent's
# own commands keep it (`session_marker()`), and `child_env()` strips it from every host command.
# `tell`, the person's write, refuses while it is set. Like `AUTOPILOT_RUN_ENV`, a guard against
# an agent running `tell` by accident, not a boundary against one that unsets it on purpose.
AGENT_SESSION_ENV = "SDLC_FACTORY_AGENT_SESSION"
# The ledger's third row (378 R2): the person's write of `decisions.md` through `tell`, from the
# text it read (`from`, its `_record_digest()`, or `PERSON_FROM_MISSING`) to the text it wrote
# (`sha256`). With `from`, it never equals a `_ledger_line()` row, so it vouches for no record.
PERSON_FROM_MISSING = "missing"


def session_marker() -> dict[str, str]:
    """`AGENT_SESSION_ENV` as this process has it, to give back to an agent's own command, which
    `child_env()` would strip; empty outside a session."""
    value = os.environ.get(AGENT_SESSION_ENV)
    return {AGENT_SESSION_ENV: value} if value else {}


def _text_digest(text: bytes | str | None) -> str:
    """A text's `_record_digest()`, `PERSON_FROM_MISSING` for a file that isn't there."""
    if text is None:
        return PERSON_FROM_MISSING
    if isinstance(text, bytes):
        text = text.decode("utf-8", errors="replace")
    return _record_digest(text)


def _write_row(
    root: Path, folder: Path, record: str, was: str | None, text: str, said: str
) -> None:
    """Append the person's-write row for `record` in change `folder`, from `was` (None: it wasn't
    there) to `text`, before the write, its `id` the line `said` (`R<n>` or `D<n>`), for a stop
    to name (412). Raises OSError when it can't, so nothing is written."""
    row = {"change": folder.name, "record": record, "from": _text_digest(was)}
    _append_ledger(root, json.dumps(row | {"sha256": _text_digest(text), "id": said}) + "\n")


def person_rows(root: Path, folder: Path) -> list[dict]:
    """Change `folder`'s person's-write rows for `decisions.md`, oldest first: [] without a
    ledger. `agent` counts them as a session starts, so `session_edits()` sees those added during
    it (412)."""
    where = _slot_dir(root)
    try:
        lines = (where / RECORDS_LEDGER).read_text(encoding="utf-8").splitlines() if where else []
    except (OSError, UnicodeDecodeError):
        return []
    rows = []
    for line in lines:
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if (
            isinstance(row, dict) and row.get("change") == folder.name
            and row.get("record") == "decisions.md" and "from" in row
        ):  # fmt: skip
            rows.append(row)
    return rows


def person_chain(root: Path, folder: Path, before: bytes | None, now: bytes | None) -> bool:
    """Whether `decisions.md` went from `before` to `now` by the person's writes alone (378 R3):
    a chain of this change's person's-write rows, each one's `from` the last one's `sha256`, from
    `before`'s digest to `now`'s. An agent's edit anywhere on the way breaks it. Bounded by the
    rows; False without a ledger."""
    steps: dict[str, set[str]] = {}
    for row in person_rows(root, folder):
        steps.setdefault(str(row["from"]), set()).add(str(row.get("sha256")))
    reached, edge, goal = {_text_digest(before)}, {_text_digest(before)}, _text_digest(now)
    for _ in range(sum(len(v) for v in steps.values())):
        edge = {n for e in edge for n in steps.get(e, ())} - reached
        if not edge:
            break
        reached |= edge
    return goal in reached and goal != _text_digest(before)


def watched_texts(folder: Path) -> dict[str, bytes | None]:
    """Each of `WATCHED` as it stands in change `folder`, its bytes, or None when it isn't there."""
    out: dict[str, bytes | None] = {}
    for rel in WATCHED:
        try:
            out[rel] = (folder / rel).read_bytes()
        except OSError:
            out[rel] = None
    return out


def session_edits(
    root: Path,
    folder: Path,
    role: str,
    task: str,
    session: str,
    before: dict[str, bytes | None],
    rows: int | None = None,
) -> str | None:
    """The stop an agent's session is when it changed a `WATCHED` file from `before`, its texts as
    the session started, or None when it changed none. With `rows`, how many `person_rows()` the
    change had as the session started, it is a stop too when the person told words during the
    session (rows added since) and `decisions.md` ends as it began, not as the newest row wrote
    it: the agent removed them (412). That section's `WAS:` is the newest row's digest, its
    `TOLD:` the ids the rows name, and it keeps no copy. Each changed file gets a section of the
    vouched `EDITED` record, which starts from the record as it was when the session changed it,
    and a file there before gets a copy of it as it was, `runs/<name>.<session>.before`, written
    over whatever stands there and named on the section's `COPY:` line, for the person to restore
    from (`edit_problems()` cites it only while it still holds `WAS:`). The script writes either
    file only between sessions, so none of its writes is read as an agent's. A record the ledger
    can't take is said in the stop, never a pass."""
    now = watched_texts(folder)
    changed = [rel for rel in WATCHED if now[rel] != before.get(rel)]
    # The person's own words, written by `tell` while the session ran (378 R3): never the agent's.
    if "decisions.md" in changed and person_chain(
        root, folder, before.get("decisions.md"), now["decisions.md"]
    ):
        changed.remove("decisions.md")
    told: list[dict] = []
    if rows is not None and "decisions.md" not in changed:
        added = person_rows(root, folder)[rows:]
        if added and str(added[-1].get("sha256")) != _text_digest(now["decisions.md"]):
            told = added
    if not changed and not told:
        return None
    path = folder / EDITED
    old = before.get(EDITED.as_posix())
    text = (old if EDITED.as_posix() in changed else now[EDITED.as_posix()]) or b""
    text = text.decode("utf-8", errors="replace")
    for rel in changed:
        was = before.get(rel)
        digest = hashlib.sha256(was).hexdigest() if was is not None else "missing"
        text += "" if not text or text.endswith("\n\n") else "\n" if text.endswith("\n") else "\n\n"
        text += f"EDITED: {rel}\nBY: {role}, task {task}, session {session}\nWAS: {digest}\n"
        if was is not None and rel != EDITED.as_posix():
            # A session id is read from `runs/<agent>.sessions`, which the agent can edit.
            tag = re.sub(r"[^A-Za-z0-9-]", "_", session)
            copy = Path("runs") / f"{Path(rel).name}.{tag}.before"
            (folder / copy).parent.mkdir(parents=True, exist_ok=True)
            (folder / copy).write_bytes(was)
            text += f"COPY: {copy.as_posix()}\n"
    ids = ", ".join(dict.fromkeys(str(r.get("id") or "a direction") for r in told))
    if told:
        text += "" if not text or text.endswith("\n\n") else "\n" if text.endswith("\n") else "\n\n"
        text += (f"EDITED: decisions.md\nBY: {role}, task {task}, session {session}\n"
                 f"WAS: {told[-1].get('sha256')}\nTOLD: {ids}\n")  # fmt: skip
    stops = [f"changed {', '.join(changed)}"] if changed else []
    stops += [f"removed {ids} from decisions.md, the person's words told meanwhile"] if told else []
    stop = f"the {role} {' and '.join(stops)} in its own session ({task}), which no agent may"
    try:
        _vouch(root, folder, path, text)
    except OSError as e:
        return f"{stop}; and its record couldn't be written: {e}"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return f"{stop}: see {EDITED.as_posix()}"


def edit_problems(root: Path, folder: Path) -> list[str]:
    """The stop an `EDITED` record in change `folder` is, one problem a file it names, for
    `verdicts` and `land-verdicts`: never mended, since only the person restores the file. A
    record the ledger doesn't vouch for is a stop too. A section's `COPY:` is offered to restore
    from only while its hash is the section's `WAS:`: a copy the agent replaced, or wrote ahead of
    the script, is never one."""
    path = folder / EDITED
    rel = EDITED.as_posix()
    if not path.is_file():
        return []
    if not vouched(root, folder, path):
        return [f"{rel} isn't a record the script wrote: remove it, then rerun"]
    sections: list[dict[str, str]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        key, _, value = line.partition(": ")
        if key == "EDITED":
            sections.append({"EDITED": value.strip()})
        elif key in ("BY", "WAS", "COPY", "TOLD") and sections:
            sections[-1][key] = value.strip()
    problems = []
    for section in sections:
        name, was, copy = section["EDITED"], section.get("WAS", "missing"), section.get("COPY")
        if told := section.get("TOLD"):
            # The person's words removed in the session they were told in (412): no copy holds them.
            problems.append(
                f"an agent removed {told} from {name}, the person's words told during its session "
                f"({section.get('BY', 'unnamed')}): tell them again (the text whose sha256 is WAS "
                f"{was} held them), then remove {rel} and rerun"
            )
            continue
        try:
            held = hashlib.sha256((folder / copy).read_bytes()).hexdigest() if copy else None
        except OSError:
            held = None
        if held is not None and held == was:
            fix = f"restore it (as it was: {copy})"
        elif was == "missing":
            fix = "remove it (it wasn't there)"
        else:
            fix = f"restore it to the text whose sha256 is WAS {was}"
        problems.append(
            f"an agent changed {name} in its own session ({section.get('BY', 'unnamed')}): {fix}, "
            f"then remove {rel} and rerun"
        )
    return problems or [f"{rel} names no edit: remove it, then rerun"]


# The ledger's other row: what a change's intent said it closes (`closes:`, as text) when a run
# started on it, `{"change", "closes"}`. With no `record` or `sha256` it never vouches for a
# record. Appended by `record_closes()` before any agent runs and never rewritten, so a build
# that edits its own intent can add an issue to what the change closes, never drop one (219).
# The factory's alone: core never reads it.


def _closes_line(change: str, value: str) -> str:
    """The ledger's line recording that change folder `change`'s intent closes `value`."""
    return json.dumps({"change": change, "closes": value}) + "\n"


def recorded_closes(folder: Path) -> list[str]:
    """Every `closes:` value the ledger recorded for change `folder`, oldest first; [] without a
    ledger. A line that won't parse is skipped. It reads the whole ledger on every call, with no
    cache: an `agent` run calls it twice (its reading's `intent_closes()` and `record_closes()`),
    and each such run starts a whole agent session, so a cache inside one process would save one
    read of a small file (228 R7, pinned by `test_an_agent_run_reads_the_closes_once`)."""
    where = _slot_dir(folder)
    try:
        lines = (where / RECORDS_LEDGER).read_text(encoding="utf-8").splitlines() if where else []
    except (OSError, UnicodeDecodeError):
        return []
    found = []
    for line in lines:
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if isinstance(row, dict) and row.get("change") == folder.name and "closes" in row:
            found.append(str(row["closes"]))
    return found


def record_closes(root: Path, folder: Path) -> None:
    """Record change `folder`'s intent's `closes:` as it stands, unless it has none or the ledger
    already holds that value. Raises OSError when the ledger can't be appended to."""
    value = _working_closes(folder)
    if value is not None and value not in recorded_closes(folder):
        _append_ledger(root, _closes_line(folder.name, value))


def _unvouched_refusal(root: Path, folder: Path, path: Path) -> str | None:
    """Why a writer won't append to the record at `path`: it exists and isn't `vouched()`, so a
    genuine attempt written after a forged one would vouch for both. None to go ahead."""
    if not path.is_file() or vouched(root, folder, path):
        return None
    rel = path.relative_to(folder).as_posix()
    return (f"{rel} isn't a record the script wrote: remove it, then run this again; nothing "
            "was run")  # fmt: skip


# What each session the factory starts started with (454 R5): one JSON row a new session, its
# `session`, `role`, `model`, `effort` and `model_from`, appended before `claude` runs and vouched
# whole at each append, so a `--resume` keeps its model and effort whatever the config says now.
SESSION_STARTS = Path("runs") / "session-start.jsonl"
# The person's word that a run's new builder sessions run on Fable (454 R11): `FABLE: <round>`, the
# first round of the run, a line each, written by `fable` alone and vouched.
FABLE_RECORD = Path("runs") / "fable.md"
FABLE_LINE_RE = re.compile(r"^FABLE: (\d+)\s*$")


def record_session_start(root: Path, folder: Path, row: dict) -> None:
    """Append `row` to `folder`'s `SESSION_STARTS`, vouched as the whole file it makes. Raises
    OSError when the ledger can't take it, writing nothing, which the callers let pass: that
    session then resumes as one with no row. The caller refuses an unvouched file first
    (`_unvouched_refusal()`), so an edited row is never vouched by the next."""
    path = folder / SESSION_STARTS
    before = path.read_text(encoding="utf-8") if path.is_file() else ""
    text = before + ("\n" if before and not before.endswith("\n") else "") + json.dumps(row) + "\n"
    _vouch(root, folder, path, text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def session_start(root: Path, folder: Path, session: str) -> dict | None:
    """The row `session` started with (`record_session_start()`), or None: no row, a file the
    ledger doesn't vouch for, or a row without a model."""
    path = folder / SESSION_STARTS
    if not vouched(root, folder, path):
        return None
    for line in reversed(path.read_text(encoding="utf-8").splitlines()):
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if isinstance(row, dict) and row.get("session") == session:
            return row if isinstance(row.get("model"), str) and row["model"] else None
    return None


def started_as(
    root: Path, folder: Path, session: str, resumed: bool, role: str, cfg: dict,
    tier: int | None, level: str, rnd: int | None,
) -> tuple[str, str | None, str]:  # fmt: skip
    """A session's `(model, effort, model_from)` (454 R5): a resumed one's from the row it started
    with, else `model_for()`'s model and no effort; a new one's from `run_model()` and
    `effort_for()`."""
    if resumed:
        row = session_start(root, folder, session)
        if row is None:
            return model_for(role, cfg, tier, level), None, "config"
        effort = row.get("effort") if isinstance(row.get("effort"), str) else None
        return row["model"], effort, "person" if row.get("model_from") == "person" else "config"
    model, model_from = run_model(root, folder, role, cfg, tier, level, rnd)
    return model, effort_for(root, folder, role, cfg, tier, model), model_from


def run_first(folder: Path, rnd: int) -> int:
    """The first round of the run round `rnd` belongs to: the newest of 1 and the restart rounds
    at or before it (`read_restarts()`)."""
    return max([1, *(r["round"] for r in read_restarts(folder)[0] if r["round"] <= rnd)])


def fable_recorded(root: Path, folder: Path, first: int) -> bool:
    """Whether the person's `fable` put the run starting at round `first` on Fable: a vouched
    `FABLE_RECORD` holding `FABLE: <first>`."""
    path = folder / FABLE_RECORD
    if not vouched(root, folder, path):
        return False
    lines = path.read_text(encoding="utf-8").splitlines()
    return any((m := FABLE_LINE_RE.match(line)) and int(m.group(1)) == first for line in lines)


def run_model(
    root: Path, folder: Path, role: str, cfg: dict, tier: int | None, level: str, rnd: int | None
) -> tuple[str, str]:
    """A new session's model and whose choice it was (454 R11): `fable`, `person`, for a builder
    (`FABLE_ROLES`) of round `rnd` whose run the person put on Fable (`fable_recorded()`);
    otherwise `model_for()`'s, `config`."""
    model = model_for(role, cfg, tier, level)
    if role not in FABLE_ROLES or rnd is None or is_fable(model):
        return model, "config"
    if fable_recorded(root, folder, run_first(folder, rnd)):
        return FABLE, "person"
    return model, "config"


def next_first(folder: Path | None) -> int:
    """The first round of the run a build's `start` would approve, as the record reads it: the
    run the newest round belongs to, or round 1 before any (a restart's is its own round)."""
    return run_first(folder, max(newest_round(folder), 1)) if folder is not None else 1


def run_models(
    root: Path, folder: Path | None, cfg: dict, tier: int | None, fable: bool
) -> tuple[dict, dict]:
    """`start`'s `models_at` and `efforts_at` (454 R9): each role's model at either depth, the
    builder on Fable when `fable`, and the effort `effort_for()` gives that model."""
    models_at, efforts_at = {}, {}
    for level in ("light", "full"):
        models = {
            role: FABLE if fable and role in FABLE_ROLES else model_for(role, cfg, tier, level)
            for role in ROLES
        }
        models_at[level] = models
        efforts_at[level] = {
            role: effort_for(root, folder, role, cfg, tier, model) for role, model in models.items()
        }
    return models_at, efforts_at


def fable_reasons(root: Path, ident: str, folder: Path, restart: dict) -> list[str]:
    """Why a restart's question recommends `yes, on Fable` (454 R10): the archived decision's
    `## Reconsider the approach`, the run's rounds run out, a stuck or untestable stop
    (`run_state.loop_state()`), or an earlier restart; none, no recommendation."""
    why = []
    if restart.get("reconsider"):
        why.append(f"the approver wrote {RECONSIDER}")
    state, refusal = run_state.loop_state(root, ident, None)
    if not refusal:
        if state.get("ran_out"):
            why.append("the run's rounds ran out")
        if state.get("stuck"):
            why.append("the run stopped as stuck")
        if state.get("untestable"):
            why.append("the run stopped as untestable")
    if any(r["round"] != restart["round"] for r in read_restarts(folder)[0]):
        why.append("this would be a second restart")
    return why


def fable_offer(chosen: bool, rnd: int, offered: bool = False, why: list[str] = ()) -> dict:
    """`start`'s `fable` (454 R8, R10): `chosen` by `--model fable`, the `round` its record names,
    the `roles` on Fable, whether a restart's question `offered` `yes, on Fable` and
    `recommended` it, for the reasons `why`, and the `preview` that answer carries, set once the
    preview is."""
    return {"chosen": chosen, "round": rnd, "roles": list(FABLE_ROLES), "offered": offered,
            "recommended": bool(offered and why), "why": list(why), "preview": None}  # fmt: skip


def fable_refusals(root: Path, purpose: str, stage: str | None, start: dict) -> list[str]:
    """Why `--model fable` can't name Fable for this run (454 R8): autopilot's run, a spec's
    gate, or a next builder session that would be resumed, not new: a patch round's always is
    (456 R9)."""
    out = []
    if autopilot_running(root):
        out.append("autopilot never runs a session on Fable: only the person's word puts one there")
    if purpose != "build":
        out.append(f"--model fable is for --for build: the builder alone runs on Fable, not a "
                   f"{purpose}")  # fmt: skip
    if stage == "build" or start.get("upgraded") or start.get(REASK) or start.get("patch"):
        out.append(
            "the run's next builder session would be resumed, not new: Fable starts only with a "
            "new session"
        )
    return out


@memo_call
def cmd_fable(root: Path, ident: str) -> int:
    """The person's word that the run `start --model fable` showed runs its new builder sessions on
    Fable (454 R11): `FABLE: <round>` appended to `runs/fable.md`, vouched, the round `start`'s
    `fable.round`, once. Refused, writing nothing, in an agent's session, under autopilot, wherever
    `start --for build --model fable` refuses, and on a record the script didn't write. Writes
    nothing else."""
    if why := _agent_refusal("fable"):
        return emit({"refusals": [why]}, 1)
    out, folder = _start_out(root, ident, "build", fable=True)
    if out["refusals"]:
        return emit({"change": out["change"], "refusals": out["refusals"]}, 1)
    rnd, path = out["fable"]["round"], folder / FABLE_RECORD
    done = {"change": folder.name, "round": rnd, "record": FABLE_RECORD.as_posix()}
    if why := _unvouched_refusal(root, folder, path):
        return emit({**done, "refusals": [why]}, 1)
    before = path.read_text(encoding="utf-8") if path.is_file() else ""
    if f"FABLE: {rnd}" in before.splitlines():
        return emit({**done, "written": False, "refusals": []})
    text = before + ("\n" if before and not before.endswith("\n") else "") + f"FABLE: {rnd}\n"
    try:
        _vouch(root, folder, path, text)
    except OSError as e:
        return emit({**done, "refusals": [f"couldn't record it in the ledger: {e}"]}, 1)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return emit({**done, "written": True, "refusals": []})


@command(
    "fable",
    "record the person's word that this run's new builder sessions run on Fable",
    arg("id"),
)
def cli_fable(root: Path, args) -> int:
    return cmd_fable(root, args.id)


def landed_build(root: Path) -> str:
    """The change as a landing gates it: its commit, rebased onto the base branch."""
    return (_git(root, "rev-parse", "HEAD") or "")[:16]


# The gate a person runs by hand, `sdlc.py gate NNN`, and its record `build/gate.md`: on a factory
# run at `stage: test` it clears the approver's `gate` reasons, while its last attempt is a PASS on
# the build as it stands. Copies of `sdlc.py`'s `HAND_GATE`, `_hand_paths()`, `_hand_digests()`,
# `_hand_hash()` and `hand_build()`, pinned to them by `tests/test_hand_gate.py`; the record reads
# through `read_gate_file()`. Never a round's: `verdicts` and the gate history never read it.
HAND_GATE = Path("build") / "gate.md"


def _hand_paths(checkout: Path, base: str) -> tuple[str | None, list[str]]:
    fork = _git(checkout, "merge-base", base, "HEAD")
    if not fork:
        return None, []
    tracked = _git(checkout, "diff", "-z", "--name-only", "--no-renames", fork) or ""
    untracked = _git(checkout, "ls-files", "-z", "--others", "--exclude-standard") or ""
    own = (f"{work_rel(checkout)}/", COUNTER)
    paths = {p for p in (tracked.split("\0") + untracked.split("\0")) if p}
    return fork, sorted(p for p in paths if not p.startswith(own))


def _hand_digests(checkout: Path, paths: list[str]) -> dict[str, str]:
    found = {p: "deleted" for p in paths if not (checkout / p).is_file()}
    present = [p for p in paths if p not in found]
    listed = [p for p in present if "\n" not in p and "\r" not in p]
    out = subprocess.run(
        ["git", "-C", str(checkout), "hash-object", "--stdin-paths"],
        input="".join(f"{p}\n" for p in listed), capture_output=True, encoding="utf-8",
        env=git_env(),
    )  # fmt: skip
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


def hand_build(checkout: Path, base: str) -> str:
    fork, paths = _hand_paths(checkout, base)
    return _hand_hash(fork, _hand_digests(checkout, paths))


def hand_gate_state(root: Path, folder: Path) -> dict:
    """The hand gate as it stands on change `folder`, in checkout `root`: its `record` path (from
    `root`), the last attempt's `verdict` and number (`attempt`), and `green`, a PASS on the build
    as it stands (`hand_build()`), on the change's own branch. A record that is missing or won't
    read, or that the script didn't write (`vouched()`), is never green."""
    path = folder / HAND_GATE
    out = {"record": path.relative_to(root).as_posix(), "verdict": None, "attempt": 0,
           "green": False}  # fmt: skip
    try:
        record = read_gate_file(path)
    except (OSError, UnicodeDecodeError):
        return out
    attempts = (record or {}).get("attempts") or []
    if not attempts:
        return out
    last = attempts[-1]
    out.update(verdict=last["verdict"], attempt=len(attempts))
    base = _base(root)
    on_branch = current_branch(root) == folder.name
    out["green"] = bool(
        base
        and on_branch
        and last["verdict"] == "PASS"
        and last["build"]
        and last["build"] == hand_build(root, base)
        and vouched(root, folder, path)
    )
    return out


def gate_reasons(root: Path, folder: Path) -> dict | None:
    """The current decision's `gate` reasons, each `{"text", "cleared"}`, and the hand gate's
    `record` path: one green hand gate clears them all, and a later edit makes it stale. None
    without a `gate` reason."""
    texts = [r["text"] for r in escalation_reasons(folder) if r["kind"] == "gate"]
    if not texts:
        return None
    state = hand_gate_state(root, folder)
    return {
        "reasons": [{"text": t, "cleared": state["green"]} for t in texts],
        "record": state["record"],
    }


def _login() -> str | None:
    """The login name, as pytest names its temp folder by it; None when the platform can't say."""
    try:
        return getpass.getuser() or None
    except (OSError, KeyError, ImportError):
        return None


def _placeholders(text: str, root: Path) -> str:
    """`text` with the main checkout's root, then `root` when it lies elsewhere, written as
    `CLONE_MARK`, then the home directory as `HOME_MARK` and the temp directory as `TMP_MARK`: in
    that order, so a checkout under the home directory reads `<path-to-clone>/…`, never
    `<home>/…`, and a home under the temp directory `<home>/…`. Each path is matched as given and
    resolved (macOS prints `/private/var` for `/var`), and in its POSIX form too, only as a whole
    path: never inside a longer one, so `/tmp` leaves `/var/tmp` and `/tmpfoo` as they are. Then
    the login name, where no letter or digit borders it inside a path a mark begins, is
    `USER_MARK`, and never in prose, where a short name can be an ordinary word. Last, each shape
    the repo's scan refuses, its local terms included, is its placeholder (`_defused()`). Git
    names the main checkout resolved, so right after it, before `root`, each other absolute path
    that resolves under it, through a symlink, is marked too (`_through_links()`, 305)."""
    checkouts = _all_checkouts(root)
    main = checkouts[0] if checkouts else root
    text = _through_links(_marked(text, main, CLONE_MARK), main)
    text = _marked(text, root, CLONE_MARK)
    for path, mark in ((Path.home(), HOME_MARK), (Path(tempfile.gettempdir()), TMP_MARK)):
        text = _marked(text, path, mark)
    if login := _login():
        name = re.compile(rf"(?<![A-Za-z0-9]){re.escape(login)}(?![A-Za-z0-9])")
        marked = "|".join(re.escape(m) for m in (CLONE_MARK, HOME_MARK, TMP_MARK))
        text = re.sub(rf"(?:{marked})[^\s'\"]*", lambda m: name.sub(USER_MARK, m[0]), text)
    return _defused(text, root)


def _marked(text: str, path: Path, mark: str) -> str:
    """`text` with `path` written as `mark`, as given and resolved, in its POSIX form too, only as
    a whole path: never inside a longer one."""
    forms = {str(path), path.as_posix(), str(path.resolve()), path.resolve().as_posix()}
    for form in sorted(forms - {"", "/", "."}, key=len, reverse=True):
        text = re.sub(rf"(?<![\w.-]){re.escape(form)}(?![\w-])", mark, text)
    return text


# An absolute path in a text, not one a mark already begins: what `_through_links()` resolves.
PATH_TOKEN_RE = re.compile(r"(?<![\w.<>~-])/[^\s'\"`,;:()<>|&*]+")


def _through_links(text: str, main: Path) -> str:
    """`text` with each absolute path that resolves under the main checkout `main` written as
    `CLONE_MARK` and its place there (305): a path through a symlink, which git never names,
    reads as the checkout it reaches, a trailing `/` kept. Only its leading part is resolved, the
    shortest that reaches the checkout or a place under it, past which no `..` is written, and the
    rest is kept as written, so a link inside the checkout that points out of it (`.venv/bin/
    python`) reads as a direct citation of it does (318). One that resolves elsewhere, or can't be
    resolved, is left."""
    try:
        home = main.resolve()
    except (OSError, RuntimeError):
        return text

    def mark(m: re.Match) -> str:
        parts = Path(m[0]).parts
        for i in range(1, len(parts) + 1):
            if ".." in parts[i:]:
                continue
            try:
                rel = Path(*parts[:i]).resolve().relative_to(home)
            except (OSError, RuntimeError, ValueError):
                continue
            slash = "/" if m[0].endswith("/") else ""
            return CLONE_MARK + "".join(f"/{part}" for part in (*rel.parts, *parts[i:])) + slash
        return m[0]

    return PATH_TOKEN_RE.sub(mark, text)


# The shapes `tests/test_nothing_local.py` refuses anywhere in the repo (its `PATTERNS`, pinned
# to them by a test), each with the form a filed record writes instead: a change cited by a bare
# number as that number in `<` and `>`, and another machine's home as its placeholder. A record
# quotes test output, and the tests' fixtures hold these shapes on purpose.
DEFUSE = (
    (r"\bwork/\d{3,}\b(?!-)", lambda m: f"{m[0][:5]}<{m[0][5:]}>"),
    (r"/Users/[\w.-]+/", "/Users/<name>/"),
    (r"/home/[\w.-]+/", "/home/<name>/"),
    (r"~/[\w-]+/", "~/<dir>/"),
)


# The scan's own terms: one regex a line in the main checkout's gitignored file, never committed,
# and `TERM_MARK` where a filed record quotes one. Only the mark is ever written or printed.
TERMS_FILE = Path(".sdlc", "terms.local")
TERM_MARK = "<term>"


def _terms(root: Path | None) -> list[str]:
    """The regexes in the main checkout's `TERMS_FILE`, as `tests/test_nothing_local.py` reads
    them: one a line, blank lines and `#` comments skipped. None without `root` or the file, or
    for a line that isn't a regex."""
    if root is None:
        return []
    checkouts = _all_checkouts(root)
    path = (checkouts[0] if checkouts else root) / TERMS_FILE
    try:
        lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    except (OSError, UnicodeDecodeError):
        return []
    terms = []
    for line in (line.strip() for line in lines):
        try:
            if line and not line.startswith("#") and re.compile(line):
                terms.append(line)
        except re.error:
            continue
    return terms


def _defused(text: str, root: Path | None = None) -> str:
    """`text` with each shape the repo's own scan refuses (`DEFUSE`) written as its placeholder,
    and, given `root`, each of its terms (`_terms()`) as `TERM_MARK`, so a record the factory
    files, a gate's output, an agent's reply or a nit taken from one, never fails the gate it is
    committed under."""
    for shape, mark in DEFUSE:
        text = re.sub(shape, mark, text, flags=re.IGNORECASE)
    for term in _terms(root):
        text = re.sub(term, TERM_MARK, text, flags=re.IGNORECASE)
    return text


def _host_redacted(text: str, root: Path) -> str:
    """`text` with each match of the base branch's `[evidence] redact` (`evidence_redact()`)
    written as `evidence.REDACTED`, as the evidence record writes it (414): a filed reply and its
    record never disagree. Autopilot's planner and intent-writer replies
    (`cmd_autopilot_agent()`) and a seed's spec draft (`cmd_seed_spec()`, which `open-seed` and
    `write-spec` commit with the change) are filed through it too, though they owe no record
    (440). `text` as it is when none matches or none is set."""
    for shape in evidence_redact(root):
        text = shape.sub(evidence.REDACTED, text)
    return text


def forbidden_lines(folder: Path, root: Path | None = None) -> list[str]:
    """Each line of a file in the change's folder that a shape in `DEFUSE` matches, or, given
    `root`, one of its terms (`_terms()`), or, in a reply that has an evidence record
    (`evidence.evidence_record()`), a match of the base branch's `[evidence] redact` (414), as
    `<path>:<line>`, the text never quoted: what the repo's scan, or the host's own content check,
    would refuse once it is committed."""
    shapes = [shape for shape, _ in DEFUSE] + _terms(root)
    pattern = re.compile("|".join(shapes), re.IGNORECASE)
    hosted = evidence_redact(root) if root is not None else ()
    found = []
    for path in sorted(p for p in folder.rglob("*") if p.is_file()):
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError):
            continue
        reply = hosted and evidence.evidence_record(folder, path) is not None
        rel = path.relative_to(folder).as_posix()
        found += [
            f"{rel}:{n}"
            for n, line in enumerate(lines, 1)
            if pattern.search(line) or (reply and any(s.search(line) for s in hosted))
        ]
    return found


def _leak_output(leaks: list[str]) -> str:
    """A landing gate's output for the lines the leak scan refuses (`landing.leak_lines()`, 484
    D6): each `<change>/<path>:<line>`, never the text, and the command that rewrites them."""
    said = "\n".join(f"  {line}" for line in leaks)
    return (
        "gate: not run: the leak scan refuses these lines in the change folders close would push "
        "(a home path, a change cited by its bare number, a term in .sdlc/terms.local):\n"
        f"{said}\nrewrite them (factory.py defuse <id> rewrites the shapes), then land again\n"
    )


@memo_call
def cmd_defuse(root: Path, ident: str) -> int:
    """Rewrite each line in the change's folder that `forbidden_lines()` names, through
    `_own_folder()` and `_defused()`, and a reply with an evidence record through
    `_host_redacted()` too (414), as the factory would have filed it: a record filed before the
    rule, or by hand. Writes only those files, and only those shapes; prints what it changed and
    what is still refused (none, unless a file isn't text)."""
    folder, refusal = find_change(root, ident)
    if refusal:
        return emit({"refusals": [refusal]}, 1)
    changed = []
    for rel in sorted({line.rsplit(":", 1)[0] for line in forbidden_lines(folder, root)}):
        path = folder / rel
        text = path.read_text(encoding="utf-8")
        new = _defused(_own_folder(text, folder.name), root)
        if evidence.evidence_record(folder, path) is not None:
            new = _host_redacted(new, root)
        if new != text:
            path.write_text(new, encoding="utf-8", newline="\n")
            changed.append(rel)
    left = forbidden_lines(folder, root)
    return emit({"change": folder.name, "changed": changed, "left": left}, 1 if left else 0)


@command(
    "defuse",
    "rewrite the refused shapes in a change's records",
    arg("id"),
)
def cli_defuse(root: Path, args) -> int:
    return cmd_defuse(root, args.id)


def _own_folder(text: str, name: str) -> str:
    """`text` with each citation of the change's own folder by its bare number, `work/NNN`,
    `work/NNN/…` or the glob `work/NNN*`, written as its full name `work/NNN-slug`, which the
    repo's own scan accepts in a committed record. Another change's number, a longer one and a
    citation already followed by `-` are left as they are, as is `work/NNN*x`: the `*` is taken
    possessively, never backtracked off for the lookahead to pass on it."""
    number = name.split("-", 1)[0]
    return re.sub(rf"\bwork/{re.escape(number)}\*?+(?![\w-])", f"work/{name}", text)


# The machine's pool (355): each of `[machine] slots` is a lock on a file of its own in the git
# common dir, which every worktree shares and no `git status` shows; never `sdlc.py`'s
# `sdlc.lock`, which `new` claims numbers under. A lock held on an open descriptor, never a file
# whose existence is the lock, so the OS frees it when its step ends, however it ends. The files
# stay, under the names `gate_jobs` slots had, so a process of an older version shares the pool;
# the gates' turns, which `gate_jobs` once counted, are fixed at one (475).
# `sdlc.py gate`, the gate run by hand, takes the same slots through copies of these, pinned by
# `tests/test_hand_gate.py`.
SLOT_NAME = "sdlc-factory-gate-{}.lock"
SLOT_POLL = 0.25
# How long a gate that finds too few slots free tries again, every `SLOT_GRACE_POLL`, before it
# counts as waiting (309 R12): a gate ahead that has just taken its slot still holds its ticket for
# a moment, and a gate with a slot to spare would otherwise say it waits behind it.
SLOT_GRACE = 0.25
SLOT_GRACE_POLL = 0.01


# A checkout's git common dir, by the checkout resolved: it can't change while a process runs, so
# it is asked once a process (385 R7). A failed read is never kept: `git init` can still make it a
# repo.
_COMMON_DIRS: dict[Path, Path] = {}


def _slot_dir(root: Path) -> Path | None:
    """`root`'s git common dir, where the slot locks, the queue and the ledgers live; None outside
    git. Kept in `_COMMON_DIRS` once read."""
    key = root.resolve()
    if key in _COMMON_DIRS:
        return _COMMON_DIRS[key]
    common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    if not common:
        return None
    _COMMON_DIRS[key] = Path(common)
    return _COMMON_DIRS[key]


def _try_lock(fd: int, forget: bool = True) -> bool:
    """Take an exclusive lock on `fd` without waiting: True when taken, False when another holds
    it. Each platform's module is imported here only, never at the top: neither exists on both.
    A lock taken empties the memo (`_git_forget()`, 385 R3): another process may have moved a
    ref while this one waited for it. Not with `forget` false, for a probe alone that lets the
    lock go at once, reading nothing under it (`landing.train_running()`)."""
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
    else:
        import fcntl

        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return False
    if forget:
        _git_forget()
    return True


def _unlock(fd: int) -> None:
    """Let go of `_try_lock()`'s lock on `fd`, which stays open: a gate waiting its turn lets a
    slot go and tries it again on the same descriptor (309), so a flock is unlocked here too, not
    left to the descriptor's close."""
    if os.name == "nt":
        import msvcrt

        os.lseek(fd, 0, os.SEEK_SET)
        msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
        return
    import fcntl

    fcntl.flock(fd, fcntl.LOCK_UN)


# The queue for the slots (309). A step that waits leaves a ticket beside the slot locks: its
# content in `TICKET_NAME` (change, level, dependents, pid, since, and its `kind` and `weight`, the
# slots it waits to take, 355 R13) and its liveness in
# `TICKET_LOCK`, a lock held on an open descriptor as a slot is, taken before the content is
# written, so a ticket whose lock no process holds is a gate gone. A freed slot goes to the best
# live ticket by `queue_order()`: level (`QUEUE_LEVELS`), then dependents, then the longest wait.
# `urgent` is the person's alone, in `URGENT_FILE`, which only `factory.py urgent` writes; a
# `normal` ticket waiting `URGENT_AFTER` counts as urgent. `sdlc.py`'s hand gate, `status` and the
# board read through `factory_records.py`'s copies, pinned by `tests/test_gate_queue.py`.
TICKET_NAME = "sdlc-factory-gate-ticket-{}.json"
TICKET_LOCK = "sdlc-factory-gate-ticket-{}.lock"
TICKET_GLOB = "sdlc-factory-gate-ticket-*.json"
URGENT_FILE = "sdlc-factory-gate-urgent.json"
URGENT_AFTER = GATE_TIMEOUT
QUEUE_LEVELS = ("land", "urgent", "normal")
# What a ticket waits for: a UI reviewer's is an `agent` ticket, its weight 2.
TICKET_KINDS = ("gate", "accept", "agent")
# Why a waiting step waits (359 R2): its slots not free, or free with the machine short of memory,
# or, for a step admitted by fit, free with its cores not fitting (366 R6).
TICKET_CAUSES = ("slots", "memory", "cpu")


def read_ticket(text: str) -> dict | None:
    """A ticket's fields from its JSON, or None for one that won't read: `change` a string,
    `level` `land` or `normal`, `dependents` and `pid` whole numbers, `dependents` never below 0,
    `since` a number of seconds, `kind` one of `TICKET_KINDS` and `weight` a whole number of 1 or
    more; a ticket without the last two, an older writer's, is `kind: gate` with `weight: 1`.
    `cause`, why it waits (359 R1), is one of `TICKET_CAUSES` as written, else None: a cause
    never takes a ticket out of the queue. `turn`, whether it needs a gate's turn (370 R1), is
    False only for the JSON boolean `false`, so an older writer's ticket and the hand gate's need
    one."""
    try:
        data = json.loads(text)
    except ValueError:
        return None
    if not isinstance(data, dict):
        return None
    data = {"kind": "gate", "weight": 1, **data}
    whole = [data.get(k) for k in ("dependents", "pid", "weight")]
    if (
        not isinstance(data.get("change"), str)
        or data.get("level") not in ("land", "normal")
        or any(isinstance(v, bool) or not isinstance(v, int) for v in whole)
        or data["dependents"] < 0
        or data["weight"] < 1
        or data["kind"] not in TICKET_KINDS
        or isinstance(data.get("since"), bool)
        or not isinstance(data.get("since"), int | float)
    ):
        return None
    fields = ("change", "level", "dependents", "pid", "since", "kind", "weight")
    cause = data.get("cause")
    return {
        **{k: data[k] for k in fields},
        "cause": cause if cause in TICKET_CAUSES else None,
        "turn": data.get("turn") is not False,
    }


def read_urgent(text: str) -> set[str]:
    """The changes `URGENT_FILE` marks urgent: the keys of its `changes` object. A file that
    won't read marks none: never an error a gate stops on."""
    try:
        data = json.loads(text)
    except ValueError:
        return set()
    marks = data.get("changes") if isinstance(data, dict) else None
    return set(marks) if isinstance(marks, dict) else set()


def queue_order(tickets: list[dict], urgent: set[str], now: float) -> list[dict]:
    """The tickets in the order a freed slot goes to them, each a copy with `effective`, the level
    it ranks at: `land` as asked; else `urgent` when its change is marked or it has waited
    `URGENT_AFTER`; else `normal`. Then the more `dependents`, the earlier `since`, and the token,
    so two readers always agree. Pure."""

    def effective(t: dict) -> str:
        if t["level"] == "land":
            return "land"
        if t["change"] in urgent or now - t["since"] >= URGENT_AFTER:
            return "urgent"
        return "normal"

    ranked = [{**t, "effective": effective(t)} for t in tickets]
    return sorted(
        ranked,
        key=lambda t: (QUEUE_LEVELS.index(t["effective"]), -t["dependents"], t["since"],
                       t["token"]),
    )  # fmt: skip


def gate_turns(slots: int) -> range:
    """The gates' turn (355 R2): slot 0, which every gate on its fixed weight holds, so a second
    such gate never starts beside it; one turn, which no config sets (475, 481). A gate admitted by
    fit takes no turn (370): its cores already bound it. Pure; `factory_records.py` keeps a copy,
    pinned."""
    return range(0, min(slots, 1))


def slot_range(kind: str, slots: int) -> range:
    """The slots a ticket of `kind` may lock in a pool of `slots` (355 R6): an agent only the top
    `slots - gate_weight + 1`, so a check inside one always finds the rest; a gate or an accept
    any, a gate's turn among them (`gate_turns()`). Pure; `factory_records.py` keeps a copy,
    pinned."""
    if kind == "agent":
        return range(step_weight("gate", slots) - 1, slots)
    return range(0, slots)


def slot_pick(
    kind: str, weight: int, left: set[int], slots: int, *, turn: bool = True
) -> list[int]:
    """The slots of `left` a ticket of `kind` would take, at most `weight`, best first: an agent
    the highest of its range; a gate the lowest free turn, none without one, and then the lowest
    slots that are no turn before another gate's turn; an accept the same order, with no turn of
    its own, and so a gate with `turn` False, admitted by fit, which takes no turn (370 R2). Pure;
    `factory_records.py` keeps a copy, pinned."""
    if kind == "agent":
        return [k for k in reversed(slot_range(kind, slots)) if k in left][:weight]
    turns = gate_turns(slots)
    first = []
    if kind == "gate" and turn:
        first = [k for k in turns if k in left][:1]
        if not first:
            return []
    rest = [k for k in range(turns.stop, slots) if k in left]
    rest += [k for k in turns if k in left and k not in first]
    return (first + rest)[:weight]


def take_plan(
    queue: list[dict], mine: str, free: set[int], slots: int, strict: bool = False
) -> list[int] | None:
    """The slots ticket `mine` takes now, or None while it waits (355 R5): `queue` in
    `queue_order()`'s order, each ticket with its `kind`, `weight` and `turn` (True when absent,
    370 R2); `free`, the slots free now.
    Each ticket ahead claims, of the free slots, those `slot_pick()` gives it, up to its weight,
    so a light step behind never starves a heavy one; one that may take none of them (an agent
    with its room full, a gate with no turn free) claims nothing, so no step waits behind one
    that couldn't start. With `strict`, a check inside an agent's session, a ticket ahead claims
    only when its whole weight fits now: the agent waiting on the check holds slots a gate ahead
    may wait for; nor does one waiting for cores (`cause` `cpu`), which that agent's held cores
    may keep from starting before the check (476). A fit gate ahead waiting for cores (`turn`
    False, `cause` `cpu`) also keeps a free turn from those behind it, as it did when it took one
    (370 D1). Pure; `factory_records.py` keeps a copy, pinned."""
    left = set(free)
    for ticket in queue:
        turn = ticket.get("turn", True)
        avail = slot_pick(ticket["kind"], ticket["weight"], left, slots, turn=turn)
        if ticket["token"] == mine:
            return avail if len(avail) >= ticket["weight"] else None
        if strict and (len(avail) < ticket["weight"] or ticket.get("cause") == "cpu"):
            continue
        left -= set(avail)
        if ticket["kind"] == "gate" and not turn and ticket.get("cause") == "cpu":
            left -= set(slot_pick("gate", 1, left, slots))
    return None


def gate_dependents(root: Path, change: str) -> int:
    """How many open changes wait on `change` (309 R6): each change worktree's own, not `stage:
    dropped` and not `change` itself, whose `depends_on:` or `runs/held.md` names it, matched by
    `names_change()`, each counted once. A tree whose `intent.md` won't read (not UTF-8, or gone
    under a close) is skipped: an ordering hint never stops a gate. Its own reading, never
    `_change_trees()`'s, so `dep_states()` keeps its own."""
    count = 0
    for path, name in worktrees(root):
        if name == change or not DIR_RE.match(name):
            continue
        folder = path / work_rel(path) / name
        try:
            text = (folder / "intent.md").read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        if frontmatter(text).get("stage") == "dropped":
            continue
        ids = [*depends_ids(text), *(holding.held(folder) or [])]
        count += any(names_change(change, i) for i in ids)
    return count


def _write_atomic(path: Path, text: str) -> None:
    """Write `text` to `path` through a temp file in its directory and `os.replace()`, so a reader
    never meets it half written."""
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".sdlc-factory-tmp-")
    os.close(fd)
    try:
        Path(tmp).write_text(text, encoding="utf-8", newline="\n")
        os.replace(tmp, path)
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise


def _take_ticket(
    where: Path, change: str, level: str, dependents: int, kind: str = "gate", weight: int = 1,
    turn: bool = True,
) -> tuple[str, int]:  # fmt: skip
    """Put a ticket in line: its lock taken first, then its content written, so a ticket is never
    readable without a live holder. `turn` False for a gate that needs no turn (370 R1). Returns
    its token and the lock's descriptor."""
    token = f"{os.getpid()}-{os.urandom(4).hex()}"
    fd = os.open(where / TICKET_LOCK.format(token), os.O_RDWR | os.O_CREAT, 0o644)
    try:
        _try_lock(fd)
        ticket = {"change": change, "level": level, "dependents": dependents,
                  "pid": os.getpid(), "since": time.time(), "kind": kind,
                  "weight": weight, "turn": turn}  # fmt: skip
        _write_atomic(where / TICKET_NAME.format(token), json.dumps(ticket))
    except BaseException:
        os.close(fd)
        (where / TICKET_LOCK.format(token)).unlink(missing_ok=True)
        raise
    return token, fd


def _drop_ticket(where: Path, token: str, fd: int | None) -> None:
    """Take a ticket out of line: its content first, then its lock let go and its file removed.
    `fd` None for a dead ticket's, whose lock the caller holds no descriptor of."""
    _drop_pair(where / TICKET_NAME.format(token), where / TICKET_LOCK.format(token), fd)


def _drop_pair(content: Path, lock: Path, fd: int | None) -> None:
    """Remove a ticket's or a hold's `content`, then let its `lock` go (`fd`, when this process
    holds it) and remove it, each step on its own: a step that fails never stops the next."""
    for step in ("json", "fd", "lock"):
        try:
            if step == "json":
                content.unlink(missing_ok=True)
            elif step == "fd" and fd is not None:
                _unlock(fd)
                os.close(fd)
            elif step == "lock":
                lock.unlink(missing_ok=True)
        except OSError:
            pass  # another reader cleared it first, or Windows holds it open a moment longer


# What the machine's pool shows the board (359): each recording write goes through
# `_record_write()`, and an `OSError` from any of them is dropped, so recording never stops a step
# nor changes when it starts (R3). A step holding its slots keeps a hold beside them, its content
# in `HOLD_NAME` (change, kind, step, weight, the slots held, since) and its liveness in
# `HOLD_LOCK`, held on an open descriptor and taken before the content is written, as a ticket's
# is (R4); only `machine_slots()` removes a dead one (`_clear_dead_holds()`). Each memory reading
# is kept in `MACHINE_READING` (R5), under pressure with whose memory it is (468): the bytes the
# factory's own steps hold (`mem_own`) and the largest process outside the factory by name
# (`mem_outside`), a name that stays in the git common dir, never in a tree. `outside_pressure()`
# reads it before an agent session starts, which parks rather than start into pressure it can't
# free (`PARKED: agent`). A step that waited appends its wait to its change's
# `MACHINE_WAITS` (R10), and, once it held its block, what it used in `MACHINE_USE` (360 R1).
# `sdlc`'s `factory_records.py` keeps copies of these names, pinned by `tests/test_modules.py`;
# `sdlc.py`'s `machine_use()` reads them for the board.
HOLD_NAME = "sdlc-factory-gate-hold-{}.json"
HOLD_LOCK = "sdlc-factory-gate-hold-{}.lock"
HOLD_GLOB = "sdlc-factory-gate-hold-*.json"
MACHINE_READING = "sdlc-factory-machine-reading.json"
MACHINE_WAITS = Path("runs") / "machine-waits.jsonl"
MACHINE_USE = Path("runs") / "machine-use.jsonl"
# How a hold was admitted (366 R12): by its measured fit, or by its fixed weight.
ADMISSIONS = ("fit", "weight")


def _whole(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def read_hold(text: str) -> dict | None:
    """A hold's fields from its JSON, or None for one that won't read: `change` and `step`
    strings, `kind` one of `TICKET_KINDS`, `weight` a whole number of 1 or more, `slots` a list
    of whole numbers and `since` a number of seconds. And how it was admitted (366 R12):
    `admitted`, one of `ADMISSIONS` as written, else `weight`, and `cores`, a finite number of 0
    or more as written, else None, which an older writer's hold is. `factory.py` and
    `factory_records.py` hold the same source, pinned by `tests/test_modules.py`."""
    try:
        data = json.loads(text)
    except ValueError:
        return None
    if not isinstance(data, dict):
        return None
    slots = data.get("slots")
    if (
        not isinstance(data.get("change"), str)
        or not isinstance(data.get("step"), str)
        or data.get("kind") not in TICKET_KINDS
        or not _whole(data.get("weight"))
        or data["weight"] < 1
        or not isinstance(slots, list)
        or not all(_whole(k) for k in slots)
        or isinstance(data.get("since"), bool)
        or not isinstance(data.get("since"), int | float)
    ):
        return None
    cores = data.get("cores")
    if isinstance(cores, bool) or not isinstance(cores, int | float) or not 0 <= cores < 1e9:
        cores = None
    admitted = data.get("admitted")
    return {
        **{k: data[k] for k in ("change", "kind", "step", "weight", "slots", "since")},
        "admitted": admitted if admitted in ADMISSIONS else "weight",
        "cores": cores,
    }


def _record_write(path: Path, text: str, append: bool = False) -> None:
    """Write one of the machine's records: replaced atomically, or with `append` added to the end
    of `path`, its folder made first. Raises what the write raises; every caller drops `OSError`.
    An append never follows a symlink (409): a record in a change's tree is the builder's to
    replace, so a link there raises `OSError` rather than writing where it points, and where `os`
    has `O_NOFOLLOW` (not on Windows) the open refuses one swapped in after the check too."""
    if not append:
        _write_atomic(path, text)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.is_symlink():
        raise OSError(f"{path} is a symlink")
    flags = os.O_WRONLY | os.O_APPEND | os.O_CREAT
    flags |= getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_BINARY", 0)
    with open(os.open(path, flags, 0o666), "a", encoding="utf-8", newline="\n") as f:
        f.write(text)


def _note_cause(where: Path, token: str, cause: str) -> None:
    """Rewrite ticket `token` with why it waits (359 R2), everything else as written."""
    path = where / TICKET_NAME.format(token)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            _record_write(path, json.dumps({**data, "cause": cause}))
    except (OSError, ValueError):
        pass


def _note_ticket(where: Path, token: str, **fields: object) -> None:
    """Rewrite ticket `token` with `fields` over it, everything else as written: a step admitted
    by fit that falls back to its fixed weight rewrites its `weight` (366 R8)."""
    path = where / TICKET_NAME.format(token)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            _record_write(path, json.dumps({**data, **fields}))
    except (OSError, ValueError):
        pass


# The raw reading `_short_of_memory()` made last (True, False or None), for `MACHINE_READING`; a
# stand-in for it sets none, and its answer is kept instead.
_READING: dict[str, bool | None] = {}
# The last reading `_read_memory()` kept, as it wrote it (468), for `outside_pressure()` alone:
# `agent`'s start and `command-run`'s give-up line read it, admission never.
_LAST_READING: dict[str, dict] = {}


def _read_memory(where: Path, cpu: dict | None = None) -> bool:
    """`_short_of_memory()`, with its reading kept in `MACHINE_READING` (359 R5), and beside it,
    with `cpu`, the last CPU reading the step took (`_read_cpu()`'s, as it entered or as it last
    polled), its 1-minute `load`, the usable `cores` and whether PSI said `stalled` (449): a
    record of a reading already taken, never a new one, nor an input to admission; with none, the
    memory reading alone. And memory wanted and has (464 R3), `memory_figures()`'s, as
    `mem_wanted`, `mem_has`, `mem_parts` and, where the platform names a level, `mem_critical`:
    a record too, left out when they won't read, and never passed back, so no ratio of them ever
    admits or holds a step. Under pressure alone, `mem_own`, the bytes the factory's own steps
    hold, and `mem_outside`, the largest process outside them by name and bytes (468 R4), left
    out when the process list won't read; the dict kept is left in `_LAST_READING` for
    `outside_pressure()`, the one rule that reads it, never for admission."""
    _READING.clear()
    short = _short_of_memory()
    kept: dict = {"pressure": _READING.pop("pressure", short), "at": _utc_now()}
    if cpu is not None:
        kept.update(load=cpu["load"], cores=usable_cores(), stalled=cpu["stalled"])
    figures = None
    with suppress(Exception):  # figures that won't read are left out, never a failed step
        figures = memory_figures()
    if isinstance(figures, dict):
        kept.update(mem_wanted=figures.get("wanted"), mem_has=figures.get("has"),
                    mem_parts=figures.get("parts"))  # fmt: skip
        if figures.get("critical") is not None:
            kept["mem_critical"] = figures["critical"]
    # Under pressure alone, whose memory it is (468 R4): the factory's own share and the largest
    # process outside it, left out when the list won't read.
    if kept["pressure"] is True:
        procs = None
        with suppress(Exception):
            procs = process_list()
        if procs:
            split = memory_split(procs, _factory_roots(where))
            kept.update(mem_own=split["own"], mem_outside=split["outside"])
    _LAST_READING["reading"] = kept
    with suppress(OSError):
        _record_write(where / MACHINE_READING, json.dumps(kept))
    return short


def _take_hold(where: Path, hold: dict) -> tuple[str | None, int | None]:
    """Keep `hold` beside the slots (359 R4): its lock taken first, then its content written.
    Its token and the lock's descriptor, or `(None, None)` when it couldn't be kept."""
    token = f"{os.getpid()}-{os.urandom(4).hex()}"
    lock = where / HOLD_LOCK.format(token)
    try:
        fd = os.open(lock, os.O_RDWR | os.O_CREAT, 0o644)
    except OSError:
        return None, None
    try:
        _try_lock(fd)
        _record_write(where / HOLD_NAME.format(token), json.dumps(hold))
    except OSError:
        _drop_pair(where / HOLD_NAME.format(token), lock, fd)
        return None, None
    return token, fd


def _clear_dead_holds(where: Path) -> None:
    """Remove every hold whose lock no process holds, json first: the factory's alone."""
    head, tail = HOLD_NAME.split("{}")
    try:
        found = sorted(where.glob(HOLD_GLOB))
    except OSError:
        return
    for path in found:
        lock = where / HOLD_LOCK.format(path.name[len(head) : -len(tail)])
        if not _ticket_alive(lock):
            _drop_pair(path, lock, None)


def _append_wait(record: Path, row: dict) -> None:
    """Add a step's wait to its change's `MACHINE_WAITS` (359 R10), only into a `runs/` the change
    already has, as `_use_end()` writes (374 R13): core reads that folder as the mark of a factory
    run, so a `check` on a change built by hand that waits leaves it as it was. A factory run has
    its `runs/` before its first held step."""
    if not (record / MACHINE_WAITS).parent.is_dir():
        return
    with suppress(OSError):
        _record_write(record / MACHINE_WAITS, json.dumps(row) + "\n", append=True)


def _children_usage() -> tuple[float, int] | None:
    """The CPU seconds (user + system) of this process's children that have ended and been
    waited for, and the largest `ru_maxrss` among them in KiB (360 R2): the operating system's
    own accounting, `getrusage(RUSAGE_CHILDREN)`. `ru_maxrss` is bytes on macOS, KiB on Linux.
    None where there is none (`resource` is POSIX only, imported here alone, R5) or reading it
    fails in any way: measuring never stops a step (R6)."""
    try:
        import resource

        usage = resource.getrusage(resource.RUSAGE_CHILDREN)
        peak = int(usage.ru_maxrss)
        return (
            float(usage.ru_utime) + float(usage.ru_stime),
            peak // 1024 if sys.platform == "darwin" else peak,
        )
    except Exception:  # any failure to read is no reading, never a failed step
        return None


def _use_start() -> tuple[tuple[float, int] | None, float, str]:
    """What `_use_end()` measures a block from: the children's usage, the clock and the stamp."""
    return _children_usage(), time.monotonic(), _utc_now()


def _use_end(record: Path | None, start: tuple, fields: dict, where: Path | None = None) -> None:
    """Add a held block's use to its change's `MACHINE_USE` (360 R1): `fields` (step, kind,
    level, share, weight, nested, pool, admitted) with when it ran, its `wall` and `cpu` seconds,
    and `peak_kb`, null unless the block raised the children's peak (R2). Nothing with no
    `record` or no accounting at either end (R5); a failure of any kind writes nothing (R6). Only
    into a `runs/` the change already has: core reads that folder as the mark of a factory run
    (the hand gate, the board, `status`), so a `check` on a change built by hand leaves it as it
    was. And, with `where`, the git common dir, its cores added to `MACHINE_HISTORY` first, with
    or without a `record` (366 R4), so a `check` by hand teaches the history too, but only for a
    block that held `HISTORY_MIN_WALL` or longer (375)."""
    keep = record is not None and (record / MACHINE_USE).parent.is_dir()
    if not keep and where is None:
        return
    try:
        before, t0, since = start
        after = _children_usage()
        if before is None or after is None:
            return
        wall = round(time.monotonic() - t0, 3)
        cpu = round(max(0.0, after[0] - before[0]), 3)
        if where is not None and wall >= HISTORY_MIN_WALL:
            _append_history(where, {"step": fields["step"], "level": fields["level"],
                                    "cores": round(cpu / wall, 3), "at": _utc_now()})  # fmt: skip
        if not keep:
            return
        row = {
            **fields, "since": since, "until": _utc_now(), "wall": wall, "cpu": cpu,
            "peak_kb": after[1] if after[1] > before[1] else None,
        }  # fmt: skip
        _record_write(record / MACHINE_USE, json.dumps(row) + "\n", append=True)
    except Exception:  # measuring never stops a step, nor masks what the step raised
        pass


def _append_history(where: Path, row: dict) -> None:
    """Add `row` to `MACHINE_HISTORY` in `where` (366 R4), and past `HISTORY_BYTES` rewrite it,
    atomically, keeping the last `HISTORY_ROWS` rows of each `(step, level)` in order. A trim that
    races another step's append may drop that row: history is a measure, never a verdict. A
    failure of any kind writes nothing more and raises nothing."""
    path = where / MACHINE_HISTORY
    try:
        _record_write(path, json.dumps(row) + "\n", append=True)
        if path.stat().st_size <= HISTORY_BYTES:
            return
        rows = _history_rows(where)
        counts: dict[tuple, int] = {}
        kept = []
        for old in reversed(rows):
            key = (old.get("step"), old.get("level"))
            counts[key] = counts.get(key, 0) + 1
            if counts[key] <= HISTORY_ROWS:
                kept.append(old)
        _record_write(path, "".join(json.dumps(r) + "\n" for r in reversed(kept)))
    except Exception:  # the history never stops a step
        pass


def _history_rows(where: Path) -> list[dict]:
    """`MACHINE_HISTORY`'s rows in `where`, each line a JSON object; a line that won't read is
    skipped, and a file that won't read is no rows."""
    try:
        text = (where / MACHINE_HISTORY).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return []
    rows = []
    for line in text.splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if isinstance(row, dict):
            rows.append(row)
    return rows


def _ticket_alive(lock: Path) -> bool:
    """Whether another process holds a ticket's lock now: a lock file that is gone, or that this
    process can take, is a gate gone. Opened read-only, never created."""
    try:
        fd = os.open(lock, os.O_RDONLY)
    except OSError:
        return False
    try:
        if _try_lock(fd):
            _unlock(fd)
            return False
        return True
    finally:
        os.close(fd)


def _live_tickets(where: Path, mine: str | None = None) -> list[dict]:
    """Every live ticket in line, each with its `token`; a dead one is removed, json first
    (309 R9). `mine` is this gate's own, never tried."""
    head, tail = TICKET_NAME.split("{}")
    out = []
    for path in sorted(where.glob(TICKET_GLOB)):
        token = path.name[len(head) : -len(tail)]
        if token != mine and not _ticket_alive(where / TICKET_LOCK.format(token)):
            _drop_ticket(where, token, None)
            continue
        try:
            ticket = read_ticket(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError):
            ticket = None
        if ticket is not None:
            out.append({**ticket, "token": token})
    return out


def gate_queue_at(where: Path, mine: str | None = None) -> list[dict]:
    """The queue now, in order: every live ticket, the person's urgent marks, the clock."""
    try:
        urgent = read_urgent((where / URGENT_FILE).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError):
        urgent = set()
    return queue_order(_live_tickets(where, mine), urgent, time.time())


# Whether anything the factory started is running on a change (435 R1): each `agent` about a
# change, `gate`, `check` and `precheck` (`BUSY_STEPS`) holds a lock of its own, named for the
# change and a token, in the git common dir for its whole life, on an open descriptor the OS frees
# however the process ends, taken before any wait for slots. The dot keeps one change's glob from
# matching another's longer slug (a slug holds no dot). `sweep` and `sdlc.py` (`busy_held()`,
# through `factory_records.py`'s copies, pinned) try each read-only and never remove one; a holder
# removes its own file on its way out, and a dead one of its change older than `BUSY_STALE`.
BUSY_NAME = "sdlc-factory-busy-{}.{}.lock"
BUSY_GLOB = "sdlc-factory-busy-{}.*.lock"
BUSY_STEPS = ("agent", "gate", "check", "precheck")
# A dead busy file younger than this is never removed: its holder may be between creating it and
# taking its lock. Seconds.
BUSY_STALE = 60
# How long a new holder tries its own lock, in seconds, while a reader's probe holds it a moment.
BUSY_TAKE = 5.0


@contextmanager
def _busy(root: Path, ident: str) -> Iterator[None]:
    """Hold change `ident`'s busy lock for the `with` block (R1): none outside git or for an id
    that names no change, the block running all the same. Once held, its file holds this
    process's pid (468 R3). Its file is removed on the way out."""
    folder, refusal = find_change(root, ident)
    where = _slot_dir(root)
    if refusal or where is None:
        yield
        return
    for path in where.glob(BUSY_GLOB.format(folder.name)):
        with suppress(OSError):
            if time.time() - path.stat().st_mtime > BUSY_STALE and not _ticket_alive(path):
                path.unlink()
    lock = where / BUSY_NAME.format(folder.name, uuid.uuid4().hex[:12])
    try:
        fd = os.open(lock, os.O_RDWR | os.O_CREAT, 0o644)
    except OSError:
        yield
        return
    held = False
    try:
        end = time.monotonic() + BUSY_TAKE
        while not (held := _try_lock(fd, forget=False)) and time.monotonic() < end:
            time.sleep(0.01)
            _git_forget()
        if held:
            # Its own pid, a root of the factory's own memory (468 R3); a write that fails
            # leaves the lock held as it was.
            with suppress(OSError):
                os.write(fd, str(os.getpid()).encode("ascii"))
        yield
    finally:
        with suppress(OSError):
            if held:
                _unlock(fd)
        os.close(fd)
        with suppress(OSError):
            lock.unlink()


# Autopilot's run lock (216 R1), in the git common dir, held by `autopilot --run` for its whole
# life on an open descriptor, as `train --run` holds its own; its children are told by
# `AUTOPILOT_RUN_ENV`, which names the lock file. `--by autopilot` is accepted only while that env
# names this repo's lock and another process holds it (`autopilot_running()`, R2), so no skill, no
# person and no other loop can record a call as autopilot's.
AUTOPILOT_RUN_LOCK = "sdlc-factory-autopilot-run.lock"
AUTOPILOT_RUN_ENV = "SDLC_FACTORY_AUTOPILOT_RUN"
BY_AUTOPILOT_REFUSED = "--by autopilot is autopilot's alone: no autopilot --run holds its lock"
# The run's state, beside `TRAIN_STATE` in the git common dir, never in a tree: the bounds as
# approved, the base branch's `[autopilot]` fixed at `--begin`, and every change and call.
AUTOPILOT_STATE = "sdlc-factory-autopilot.json"
# Who passed a landing's gate, or answered a call: the person, the batch itself (no risk signal),
# or autopilot. Three values, never folded into one another (216 R4).
BY_VALUES = ("auto", "person", "autopilot")


# The loops' markers this process was started with (`AUTOPILOT_RUN_ENV`, `landing.TRAIN_RUN_ENV`),
# taken out of its own environment as it starts (`take_markers()`, 216 R2), so no process it
# starts inherits one: not the host's check, `sdlc.py` (and the acceptance checks it runs), git
# and any hook, a dev server, nor an agent session. Only a loop's own children are given one,
# by `loop_env()`, which `autopilot.run_step()` and the train's `_run_env()` build on.
LOOP_MARKERS: dict[str, str] = {}


def take_markers() -> None:
    """Move the loops' markers from `os.environ` into `LOOP_MARKERS`: `main()`'s first step."""
    for name in (AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV):
        if name in os.environ:
            LOOP_MARKERS[name] = os.environ.pop(name)


def loop_marker(name: str) -> str | None:
    """A loop's marker as this process was started with it (or, in process, as it is set now)."""
    return LOOP_MARKERS.get(name) or os.environ.get(name)


def loop_env() -> dict[str, str]:
    """The environment for a loop's own `factory.py` child: this one with the markers this process
    was started with put back, to which the loop adds its own."""
    return {**os.environ, **LOOP_MARKERS}


def autopilot_running(root: Path) -> bool:
    """Whether this process is one of a live `autopilot --run`'s children in this repo: the env
    names this repo's lock file, and another descriptor holds that lock now. A lock file that
    isn't there, or an env naming any other path, is never a run."""
    said, where = loop_marker(AUTOPILOT_RUN_ENV), _slot_dir(root)
    if not said or where is None:
        return False
    lock = where / AUTOPILOT_RUN_LOCK
    try:
        if Path(said).resolve() != lock.resolve():
            return False
        fd = os.open(lock, os.O_RDWR)
    except OSError:
        return False
    try:
        took = _try_lock(fd)
        if took:
            _unlock(fd)
        return not took
    finally:
        os.close(fd)


def by_refusal(root: Path, by: str | None) -> str | None:
    """`BY_AUTOPILOT_REFUSED` for `--by autopilot` outside a live run's children, else None."""
    return BY_AUTOPILOT_REFUSED if by == "autopilot" and not autopilot_running(root) else None


class SlotWaitExpired(Exception):
    """`machine_slots()` waited `SLOT_WAIT` seconds without its weight free: `waited`, the
    seconds, and `what`, the slots it waited for (`_slots_text()`)."""

    def __init__(self, waited: float, what: str = "gate slot") -> None:
        super().__init__(f"no {what} came free in {waited:g}s")
        self.waited = waited


class MemoryWaitExpired(SlotWaitExpired):
    """`machine_slots()` found its weight free but the machine still short of memory at
    `SLOT_WAIT` (237 R9): a `SlotWaitExpired`, so every handler of one catches it, naming
    memory. `reading` is the last reading the wait took (`_LAST_READING`'s, 468 R11), or None,
    for `command-run`'s line alone."""

    def __init__(self, waited: float, reading: dict | None = None) -> None:
        super().__init__(waited)
        self.args = (f"no memory came free in {waited:g}s",)
        self.reading = reading


def _short_of_memory() -> bool:
    """Whether the machine reports memory pressure now: a reading that is missing, or that fails
    in any way, is no pressure (237 R7). The raw reading is left in `_READING` (359 R5)."""
    try:
        reading = memory_pressure()
    except Exception:  # any failure to read is no reading, never a failed gate
        reading = None
    _READING["pressure"] = reading if isinstance(reading, bool) else None
    return reading is True


def _slots_text(kind: str, need: int) -> str:
    """What a step of `kind` waits for, in words: `a gate slot`, `7 gate slots`, `an agent slot`."""
    if need == 1:
        return f"{'an' if kind[0] in 'aeiou' else 'a'} {kind} slot"
    return f"{need} {kind} slots"


def _use_text(kind: str, free: list[int], slots: int) -> str:
    """How full the pool is, for a waiting step of `kind`: an agent's own room told first, since
    its room can be full with the pool half free."""
    if kind != "agent":
        return f"{slots - len(free)} of {slots} in use"
    room = slot_range(kind, slots)
    busy = sum(k not in free for k in room)
    pool = f"{slots - len(free)} of {slots} in the pool"
    return f"{busy} of the {len(room)} slots agents may hold in use; {pool}"


def _place_line(change: str, place: int, ticket: dict, waited: float, what: str) -> str:
    """What a waiting step says of its place in line (309 R13), counted from 1."""
    return (
        f"{change}: place {place + 1} in line for {what} ({ticket['effective']}; "
        f"{ticket['dependents']} open changes wait on it; waited {int(waited)}s)"
    )


def _take_place(
    fds: list[int], queue: list[dict], mine: str, slots: int, strict: bool
) -> tuple[list[int] | None, list[int]]:
    """The slots `take_plan()` gives ticket `mine` now, held, and every slot found free: each slot
    is tried in turn, the free ones held for a moment while the plan is made, then all but the
    plan's let go. None while it waits: a ticket ahead of this one is owed them."""
    free = [k for k, fd in enumerate(fds) if _try_lock(fd)]
    plan = take_plan(queue, mine, set(free), slots, strict)
    for k in free:
        if k not in (plan or []):
            _unlock(fds[k])
    return plan, free


@contextmanager
def machine_slots(
    root: Path, machine: dict, change: str, kind: str = "gate", level: str = "normal",
    held: int = 0, *, step: str | None = None, record: Path | None = None,
    wait: float | None = None,
) -> Iterator[tuple[int | None, float]]:  # fmt: skip
    """Hold a step's weight in the machine's pool for the `with` block (355 R4), waiting its turn
    in the queue (309) and until the machine reports no memory pressure, and yield the first slot
    held (`k`) and how many seconds the wait took (0.0 for none). `machine` is `_machine()`'s;
    the weight `step_weight(kind, ...)`, less `held`, what the step's caller already holds (an
    agent's, for a check inside its session, R7): a need of 0 takes nothing and doesn't wait.
    While it waits it keeps a ticket at `level` (`land` or `normal`), of its kind and need, with
    the dependents `gate_dependents()` counts once, and takes its slots only when `take_plan()`
    gives them; the ticket goes once it holds them, and on every other way out. Slots found free
    under pressure are let go at once and memory read again every `MEMORY_POLL` (237 R8, R10), by
    the head and by a step behind it alike (317): with none of its slots free, memory is not read.
    Each wait says so once, on stderr, and the place line again when the place or the level
    changes; the waits share one clock of at most `wait` seconds (`SLOT_WAIT` when not given; an
    agent's command waits `COMMAND_WAIT`, 363 R7): past it, `SlotWaitExpired`
    (`MemoryWaitExpired` when its slots were free but memory short) is raised as the block is
    entered, holding nothing. Outside a git repo there is no pool: `(None, 0.0)`, and the step
    runs unlimited, with no memory wait.

    What it publishes (359), none of which changes when the step starts: its ticket's `cause`
    each time the reason it waits changes (R2), each memory reading (R5), a hold for as long as
    it holds its slots (R4), and, for `step` (the command, `kind` when not given) with a change
    folder `record`, the wait's row once it waited past the grace, taken or run out (R10).
    And, with a `record`, what the block used once it held it, on every way out of it (360 R1,
    R3), by `_use_end()`: a wait that ran out held nothing and writes none (R4). Measuring adds
    no wait and no lock, and changes no weight, share or slot taken (R6).

    Admitted by measured fit (366): as it enters, with `measured_cores()` of its step and level
    from `MACHINE_HISTORY` and a CPU reading (`cpu_reading()`), its weight is `fit_weight()` of
    them, never above the fixed one, and once its slots are free it starts only while the CPU is
    not stalled and the cores in use (`_cpu_busy()`, with those the steps ahead of it in line wait
    for on CPU, `_waiting_cores()`, so it never overtakes them) plus its own fit `usable_cores()`;
    else it lets them go, says `cpu` and its cores on its ticket and `waiting for cores` once, and
    reads again every `CPU_POLL`, on the same clock, past which it is a `SlotWaitExpired`. Alone in
    the pool it never waits on cores (R7) but behind a step ahead of it in line waiting for them,
    which then has none ahead and starts, so every CPU wait ends; nor does a check inside an
    agent's session (`held`).
    With no measure or no reading as it enters it admits by the fixed weight exactly as before,
    and a reading that fails mid-wait falls back to it for good (R5, R8). Its hold and its use
    row say `admitted`; its share stays the fixed weight's (R10). A gate the cores check governs
    (admitted by fit, `held` 0) takes no turn, its ticket saying `turn: false`, until a fallback
    to the fixed weight, which takes one again (370 R1, R5)."""
    where = _slot_dir(root)
    limit = SLOT_WAIT if wait is None else wait
    slots = machine["slots"]
    weight = step_weight(kind, slots)
    need = max(0, weight - held)
    used = {
        "step": step or ("agent" if kind == "ui-agent" else kind),
        "kind": "agent" if kind == "ui-agent" else kind, "level": level,
        "share": machine_share(weight, slots), "weight": need, "nested": held, "pool": slots,
        "admitted": "weight",
    }  # fmt: skip
    # Its mode, decided once as it enters (366 R5): `fit` only with a measure for its step and
    # level and a CPU reading now; else `weight`, today's, with no CPU read past this one.
    # `seen`, the last CPU reading it took, is kept with each memory reading (449), never read
    # for it: a step admitted by weight reads none, and keeps none.
    cores, seen = None, None
    if where is not None and need > 0:
        cores = measured_cores(_history_rows(where), used["step"], level)
        if cores is not None and (seen := _read_cpu()) is None:
            cores = None
    fixed_need = need
    if cores is not None:
        need = max(0, fit_weight(cores, slots, weight) - held)
        used.update(weight=need, admitted="fit")
    if where is None or need == 0:
        measured = _use_start()
        try:
            yield None, 0.0
        finally:
            _use_end(record, measured, used, where)
        return
    kind = "agent" if kind == "ui-agent" else kind
    what = _slots_text(kind, need)
    # A gate whose start the cores check governs takes no turn (370 R1, R2): its cores bound it.
    turn = not (kind == "gate" and cores is not None and held == 0)
    start, fds, taken, token, ticket_fd = time.monotonic(), [], None, None, None
    hold_token, hold_fd, since = None, None, _utc_now()
    # The seconds waited under each cause, each poll's time charged to the cause it decided.
    spent, cause, mark = {"slots": 0.0, "memory": 0.0, "cpu": 0.0}, None, start

    def charge(now_cause: str | None) -> None:
        nonlocal cause, mark
        now = time.monotonic()
        if now_cause or cause:
            spent[now_cause or cause] += now - mark
        mark = now
        if now_cause and now_cause != cause:
            cause = now_cause
            _note_cause(where, token, now_cause)

    def row(took: bool) -> None:
        if record is not None:
            _append_wait(record, {
                "step": step or kind, "kind": kind, "since": since, "until": _utc_now(),
                "pool": round(spent["slots"] + spent["cpu"], 1),
                "memory": round(spent["memory"], 1), "took": took,
            })  # fmt: skip

    try:
        for k in range(slots):
            fds.append(os.open(where / SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT, 0o644))
        dependents = gate_dependents(root, change)
        token, ticket_fd = _take_ticket(where, change, level, dependents, kind, need, turn)
        said = short_said = cpu_said = False
        told = None
        while taken is None:
            queue = gate_queue_at(where, token)
            place = next(i for i, t in enumerate(queue) if t["token"] == token)
            taken, free = _take_place(fds, queue, token, slots, held > 0)
            if taken is None and not said and time.monotonic() - start < SLOT_GRACE:
                time.sleep(SLOT_GRACE_POLL)
                _git_forget()
                continue
            # A step behind the head reads memory too while it could take a free slot (317, 355
            # R10): under pressure the head lets its slots go, and the true reason to wait is
            # memory. A gate with no turn free could take none, so it waits on the slot.
            mine = slot_pick(kind, need, set(free), slots, turn=turn)
            if (taken is not None or mine) and _read_memory(where, seen):
                for k in taken or []:
                    _unlock(fds[k])
                taken = None
                charge("memory")
                if not short_said:
                    print(f"{change}: waiting for memory (the machine reports memory pressure)",
                          file=sys.stderr, flush=True)  # fmt: skip
                    short_said = True
                if time.monotonic() - start >= limit:
                    charge(None)
                    row(False)
                    waited = round(time.monotonic() - start, 1)
                    raise MemoryWaitExpired(waited, _LAST_READING.get("reading"))
                time.sleep(MEMORY_POLL)
                _git_forget()
                continue
            # Admitted by fit, its cores must fit too, read where memory is (366 R6, R9). Never a
            # check inside an agent's session (`held > 0`): the session waits on it, so a CPU wait
            # behind another session doing the same could last until `SLOT_WAIT`, and the slots
            # its session holds already bound it.
            if cores is not None and held == 0 and (taken is not None or mine):
                seen = reading = _read_cpu()
                if reading is None:
                    # No reading now: the fixed weight for the rest of the wait (R8).
                    for k in taken or []:
                        _unlock(fds[k])
                    taken, cores, need, turn = None, None, fixed_need, True
                    used.update(weight=need, admitted="weight")
                    what = _slots_text(kind, need)
                    _note_ticket(where, token, weight=need, turn=True)
                    # Said once (411): `cores` is None now, so this branch never runs again.
                    print(f"{change}: no CPU reading now, so this step waits on its fixed "
                          f"weight: {what}", file=sys.stderr, flush=True)  # fmt: skip
                    continue
                busy = _cpu_busy(where, reading, slots)
                # A step waiting for cores ahead in line is owed them first: its declared cores
                # count as in use, so a lighter step behind never overtakes it on CPU (R9).
                owed = _waiting_cores(where, queue[:place])
                if busy is None:
                    # Alone in the pool it starts whatever the reading says (R7), but only with
                    # no step ahead waiting for cores: the first of those has none ahead of it,
                    # so it starts, and every CPU wait still ends.
                    busy, short, stalled = reading["load"] + owed, owed > 0, False
                else:
                    busy, stalled = busy + owed, reading["stalled"]
                    short = stalled or busy + cores > usable_cores()
                if short:
                    for k in taken or []:
                        _unlock(fds[k])
                    taken = None
                    if cause != "cpu":
                        _note_ticket(where, token, cores=cores)
                    charge("cpu")
                    if not cpu_said:
                        stall = "; CPU is stalled" if stalled else ""
                        print(f"{change}: waiting for cores ({busy:.1f} of {usable_cores()} in "
                              f"use, this step needs {cores:.1f}{stall})", file=sys.stderr,
                              flush=True)  # fmt: skip
                        cpu_said = True
                    if time.monotonic() - start >= limit:
                        charge(None)
                        row(False)
                        bare = what.split(" ", 1)[1] if need == 1 else what
                        raise SlotWaitExpired(round(time.monotonic() - start, 1), bare)
                    time.sleep(CPU_POLL)
                    _git_forget()
                    continue
            if taken is None:
                charge("slots")
                if not said:
                    print(f"{change}: waiting for {what} ({_use_text(kind, free, slots)})",
                          file=sys.stderr, flush=True)  # fmt: skip
                    said = True
                if (place, queue[place]["effective"]) != told:
                    told = (place, queue[place]["effective"])
                    waited = time.monotonic() - start
                    line = _place_line(change, place, queue[place], waited, what)
                    print(line, file=sys.stderr, flush=True)
                if time.monotonic() - start >= limit:
                    charge(None)
                    row(False)
                    bare = what.split(" ", 1)[1] if need == 1 else what
                    raise SlotWaitExpired(round(time.monotonic() - start, 1), bare)
                time.sleep(SLOT_POLL)
                _git_forget()
        _drop_ticket(where, token, ticket_fd)
        token = None
        charge(None)
        waited = round(time.monotonic() - start, 1) if said or short_said or cpu_said else 0.0
        if waited:
            row(True)
        _clear_dead_holds(where)
        hold_token, hold_fd = _take_hold(where, {
            "change": change, "kind": kind, "step": step or kind, "weight": need,
            "slots": taken, "since": time.time(), "admitted": used["admitted"],
            "cores": cores if cores is not None else used["share"],
        })  # fmt: skip
        measured = _use_start()
        try:
            yield taken[0], waited
        finally:
            _use_end(record, measured, used, where)
            if hold_token is not None:
                _drop_pair(where / HOLD_NAME.format(hold_token),
                           where / HOLD_LOCK.format(hold_token), hold_fd)  # fmt: skip
            for k in taken:
                _unlock(fds[k])
    finally:
        if token is not None:
            _drop_ticket(where, token, ticket_fd)
        for fd in fds:
            os.close(fd)


def _read_cpu() -> dict | None:
    """`cpu_reading()`, with a stand-in's or a failing reading's answer checked: a dict with a
    finite number `load` and a bool `stalled`, else None (366 R3, R5, R8)."""
    try:
        reading = cpu_reading()
    except Exception:  # any failure to read is no reading, never a failed step
        return None
    if not isinstance(reading, dict):
        return None
    load, stalled = reading.get("load"), reading.get("stalled")
    if isinstance(load, bool) or not isinstance(load, int | float) or load != load:
        return None
    if load in (float("inf"), float("-inf")) or not isinstance(stalled, bool):
        return None
    return {"load": float(load), "stalled": stalled}


def _cpu_busy(where: Path, reading: dict, slots: int) -> float | None:
    """The cores in use now, for a step admitted by fit (366 R6, R7): the larger of the load and
    the cores every other live hold declares (`read_hold()`'s, an older writer's estimated from
    its weight, R12). None while no other live hold exists: a lone step waits on CPU only behind a
    step ahead in line waiting for cores (`_waiting_cores()`)."""
    head, tail = HOLD_NAME.split("{}")
    total, found = 0.0, False
    try:
        paths = sorted(where.glob(HOLD_GLOB))
    except OSError:
        paths = []
    for path in paths:
        token = path.name[len(head) : -len(tail)]
        if not _ticket_alive(where / HOLD_LOCK.format(token)):
            continue
        try:
            hold = read_hold(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError):
            hold = None
        if hold is None:
            continue
        found = True
        cores = hold["cores"]
        total += cores if cores is not None else usable_cores() * hold["weight"] / max(1, slots)
    return max(reading["load"], total) if found else None


def _waiting_cores(where: Path, ahead: list[dict]) -> float:
    """The cores the tickets `ahead` (the queue before a step, `gate_queue_at()`'s) wait for on
    CPU: each whose `cause` is `cpu`, by the `cores` its writer put in it as it began to wait.
    A ticket that won't read, or has no such number, counts none."""
    total = 0.0
    for ticket in ahead:
        if ticket.get("cause") != "cpu":
            continue
        try:
            data = json.loads((where / TICKET_NAME.format(ticket["token"])).read_text("utf-8"))
        except (OSError, ValueError, UnicodeDecodeError):
            continue
        value = data.get("cores") if isinstance(data, dict) else None
        if isinstance(value, int | float) and not isinstance(value, bool) and 0 <= value < 1e9:
            total += value
    return total


# The machine's share each step is given (237, 355 R11), by `child_env()`: `SDLC_CPUS`, the
# usable cores times the step's weight over the pool (`machine_share()`), so the steps holding the
# pool, each running one worker per core it is given, fill the machine once. A host's check may
# read it (`pytest -n "${SDLC_CPUS:-auto}"`) or ignore it; an agent is asked to keep within it.
# Set by the script over any value already in the environment. `sdlc.py`'s hand gate keeps
# copies, pinned by `tests/test_hand_gate.py`.
SDLC_CPUS = "SDLC_CPUS"
# The weight an agent session holds (355 R7), in its environment alone: a `factory.py check` it
# runs waits only for the gate's weight less this. A scheduling hint, not a boundary: an agent
# that forged it would only jump its own check's wait. `child_env()` strips it from every host
# command.
MACHINE_HELD = "SDLC_MACHINE_HELD"


def usable_cores() -> int:
    """The cores this process may use: `process_cpu_count()` where Python has it (affinity and
    limits), else the affinity's size where the platform has one, else `cpu_count()`, else 1."""
    count = getattr(os, "process_cpu_count", None)
    cores = count() if count else None
    if not cores and hasattr(os, "sched_getaffinity"):
        cores = len(os.sched_getaffinity(0))
    return cores or os.cpu_count() or 1


def machine_share(weight: int, slots: int) -> int:
    """A step's share of the machine (355 R11): the usable cores times its `weight` over the
    pool's `slots`, rounded down, never below 1."""
    return max(1, usable_cores() * weight // max(1, slots))


def held_weight() -> int:
    """The weight this process's agent session holds, from `MACHINE_HELD`: 0 when unset or not a
    whole number of 1 or more."""
    said = os.environ.get(MACHINE_HELD, "")
    return int(said) if said.isdigit() and int(said) > 0 else 0


# Admission by measured fit (366): what a step's `(step, level)` has used, from the history every
# measured block adds to (`MACHINE_HISTORY`, in the git common dir, R4): the 90th percentile by
# nearest rank of its last `HISTORY_ROWS` runs, once `HISTORY_MIN` exist (R1). High on purpose:
# 360's CPU figure is a lower bound. A measure, never a verdict: it is not vouched, and a fit weight
# never exceeds the fixed one (R2), so a forged history buys no more slots than today.
HISTORY_ROWS = 20
HISTORY_MIN = 5
# A held block shorter than this, in seconds, adds no history row (375): a command that never
# started or failed at once would pull its step's measure, and so its fit weight, down to 1.
HISTORY_MIN_WALL = 2.0
HISTORY_PERCENTILE = 90
# Past this size the history is rewritten keeping the last `HISTORY_ROWS` rows of each key (R4).
HISTORY_BYTES = 256 * 1024
MACHINE_HISTORY = "sdlc-factory-machine-history.jsonl"


def _row_cores(row: object) -> float | None:
    """A history row's cores: its `cores`, else its `cpu / wall` with `wall` above 0; None for a
    row that gives neither as a finite number of 0 or more."""
    if not isinstance(row, dict):
        return None
    value = row.get("cores")
    if value is None:
        cpu, wall = row.get("cpu"), row.get("wall")
        numbers = all(isinstance(v, int | float) and not isinstance(v, bool) for v in (cpu, wall))
        if not numbers or wall <= 0:
            return None
        value = cpu / wall
    if isinstance(value, bool) or not isinstance(value, int | float):
        return None
    value = float(value)
    return value if value >= 0 and value != float("inf") and value == value else None


def measured_cores(rows: list, step: str, level: str) -> float | None:
    """The cores a step of `step` at `level` has used (366 R1): of the rows of that step and level
    whose cores read (`_row_cores()`), the last `HISTORY_ROWS`, and their `HISTORY_PERCENTILE`th
    percentile by nearest rank; None with fewer than `HISTORY_MIN`. Pure."""
    found = []
    for row in rows:
        if isinstance(row, dict) and row.get("step") == step and row.get("level") == level:
            cores = _row_cores(row)
            if cores is not None:
                found.append(cores)
    found = found[-HISTORY_ROWS:]
    if len(found) < HISTORY_MIN:
        return None
    ranked = sorted(found)
    rank = -(-HISTORY_PERCENTILE * len(ranked) // 100)  # the ceiling, so nearest rank
    return ranked[max(1, rank) - 1]


def fit_weight(cores: float, slots: int, fixed: int) -> int:
    """The slots a step measured at `cores` takes from a pool of `slots` (366 R2): its cores'
    share of the pool, rounded up, never below 1 and never above `fixed`, `step_weight()`'s, so
    `slot_range()`'s room for a check inside an agent still holds."""
    share = -(-cores * slots // usable_cores())
    return max(1, min(int(share), fixed))


# Memory pressure, which a gate waits out before it takes a free slot (237 R6, R8): read every
# `MEMORY_POLL` seconds while a slot is free and the machine reports pressure. Pressure is macOS's
# kernel level of 2 (warn) or more, Linux's PSI `some avg10` of `MEMORY_PSI` or more (else, with no
# PSI, `MemAvailable` under `MEMORY_FREE` of `MemTotal`), Windows' memory load of `MEMORY_LOAD` or
# more. A reading that is missing or fails is None, which never waits. `sdlc.py`'s hand gate keeps
# copies, pinned by `tests/test_hand_gate.py`.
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


# Memory wanted and has (464), a record beside the pressure reading, never a wait's input: the
# wait stays the kernel's pressure level (`memory_pressure()`). macOS's figures come from
# `vm_stat` and one `sysctl` (its memory, swap and pressure level), each given
# `FIGURES_TIMEOUT` seconds; Linux's from `/proc/meminfo`; Windows' from `GlobalMemoryStatusEx`.
MACOS_VM_STAT = ("vm_stat",)
MACOS_FIGURES = (
    "sysctl", "-n", "hw.memsize", "vm.swapusage", "kern.memorystatus_vm_pressure_level",
)  # fmt: skip
FIGURES_TIMEOUT = 5
# macOS's kernel pressure level at which it is critical, not only warn.
MACOS_CRITICAL = 4
_SWAP_UNITS = {"K": 2**10, "M": 2**20, "G": 2**30}


def figures_of(system: str, *texts: str) -> dict | None:
    """Memory `wanted` and `has`, in whole bytes, the `parts` of wanted and whether the kernel says
    `critical` (None where it names no level), from a platform's raw text (464 R1): `darwin`,
    `vm_stat`'s output and `MACOS_FIGURES`' (memory, swap and the pressure level), wanted the
    wired, anonymous and compressed pages plus swap used, over `hw.memsize`; `linux`,
    `/proc/meminfo`, `MemTotal − MemAvailable` plus swap used, over `MemTotal`; `win32`,
    `<ullTotalPageFile> <ullAvailPageFile> <ullTotalPhys>`, the commit charge over physical memory.
    None for text that won't parse, a has of 0, and any other `system`. Pure."""
    try:
        if system == "darwin":
            vm, sysctl = texts
            page = int(re.search(r"page size of (\d+) bytes", vm).group(1))
            counts = {}
            for line in vm.splitlines():
                name, _, rest = line.partition(":")
                if rest.strip():
                    counts[name.strip()] = rest.strip().rstrip(".")
            wired, anon, stored, occupied = (
                int(counts[k]) * page for k in (
                    "Pages wired down", "Anonymous pages", "Pages stored in compressor",
                    "Pages occupied by compressor",
                )
            )  # fmt: skip
            memsize, swap, level = sysctl.strip().splitlines()
            used = re.search(r"used = ([\d.]+)([KMG])", swap)
            swapped = round(float(used.group(1)) * _SWAP_UNITS[used.group(2)])
            has = int(memsize.strip())
            parts = {"in_use": wired + anon, "compressed": stored, "compressor": occupied,
                     "swapped": swapped}  # fmt: skip
            figures = {"wanted": wired + anon + stored + swapped, "has": has, "parts": parts,
                       "critical": int(level.strip()) >= MACOS_CRITICAL}  # fmt: skip
        elif system == "linux":
            (text,) = texts
            kb = {}
            for line in text.splitlines():
                name, _, rest = line.partition(":")
                if rest.split():
                    kb[name.strip()] = int(rest.split()[0])
            total, free = kb["MemTotal"], kb["MemAvailable"]
            in_use = max(0, total - free) * 1024
            swapped = max(0, kb.get("SwapTotal", 0) - kb.get("SwapFree", 0)) * 1024
            parts = {"in_use": in_use, "swapped": swapped}
            figures = {"wanted": in_use + swapped, "has": total * 1024, "parts": parts,
                       "critical": None}  # fmt: skip
        elif system == "win32":
            (text,) = texts
            page_total, page_free, phys = (int(v) for v in text.split())
            figures = {"wanted": max(0, page_total - page_free), "has": phys, "parts": {},
                       "critical": None}  # fmt: skip
        else:
            return None
    except (ValueError, KeyError, AttributeError, TypeError):
        return None
    return figures if figures["has"] > 0 and figures["wanted"] >= 0 else None


def memory_figures() -> dict | None:
    """This machine's memory wanted and has (`figures_of()`, 464 R2): None where it has no
    reading, on any failure (a raise, a timeout, a non-zero exit), and while `NO_MEMORY_READING` is
    `1`, the test suite's switch. Never raises. Each platform's means is opened or imported here
    alone, `ctypes` only on Windows, and each subprocess runs with no shell and no stdin."""
    try:
        if os.environ.get(NO_MEMORY_READING) == "1":
            return None
        if sys.platform == "darwin":
            texts = []
            for cmd in (MACOS_VM_STAT, MACOS_FIGURES):
                done = subprocess.run(
                    list(cmd), capture_output=True, encoding="utf-8", errors="replace",
                    stdin=subprocess.DEVNULL, timeout=FIGURES_TIMEOUT,
                )  # fmt: skip
                if done.returncode != 0:
                    return None
                texts.append(done.stdout)
            return figures_of("darwin", *texts)
        if sys.platform.startswith("linux"):
            return figures_of("linux", Path("/proc/meminfo").read_text(encoding="utf-8"))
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
            text = f"{status.ullTotalPageFile} {status.ullAvailPageFile} {status.ullTotalPhys}"
            return figures_of("win32", text)
    except Exception:  # any failure to read is no figures, never a failed step
        return None
    return None


# Whose memory it is (468): under pressure alone, one `ps` lists every process, and the processes
# of the factory's live steps (`_factory_roots()`) and everything under them are its own share;
# the largest of the rest is named, a name that stays in the git common dir's reading, `status`
# and the board, never in a committed file. `outside_pressure()` is the one rule that reads it.
PROCESS_LIST = ("ps", "-A", "-o", "pid=,ppid=,rss=,comm=")
PROCESS_NAME_CUT = 64


def processes_of(text: str) -> list[dict] | None:
    """`PROCESS_LIST`'s output as `{pid, ppid, bytes, name}` a process (468 R1): `bytes` its rss
    KiB × 1024, `name` the last path part of `comm` (which may hold spaces), its C0 and C1
    control characters dropped, cut to `PROCESS_NAME_CUT`. A line that won't parse is skipped;
    None when none parses. Pure."""
    found = []
    # Split on `\n` alone: `splitlines()` would also break a name at a C1 `\x85`.
    for line in text.split("\n"):
        parts = line.split(None, 3)
        if len(parts) != 4 or not all(p.isdigit() for p in parts[:3]):
            continue
        name = CONTROL_RE.sub("", parts[3].strip().rsplit("/", 1)[-1])[:PROCESS_NAME_CUT]
        if name:
            found.append({"pid": int(parts[0]), "ppid": int(parts[1]),
                          "bytes": int(parts[2]) * 1024, "name": name})  # fmt: skip
    return found or None


def memory_split(processes: list[dict], roots: set[int]) -> dict:
    """The factory's own share and the largest process outside it (468 R2): `own`, the bytes of
    every root and every process under one by `ppid`; `outside`, `{name, bytes}` of the process
    with the most bytes that is neither own nor pid 0, the lowest pid on a tie, or None. A root
    not listed adds nothing, and a `ppid` cycle still ends. Pure."""
    children: dict[int, list[int]] = {}
    for p in processes:
        children.setdefault(p["ppid"], []).append(p["pid"])
    own, todo = set(), list(roots)
    while todo:
        pid = todo.pop()
        if pid not in own:
            own.add(pid)
            todo.extend(children.get(pid, []))
    rest = [p for p in processes if p["pid"] not in own and p["pid"] != 0]
    top = min(rest, key=lambda p: (-p["bytes"], p["pid"]), default=None)
    return {
        "own": sum(p["bytes"] for p in processes if p["pid"] in own),
        "outside": {"name": top["name"], "bytes": top["bytes"]} if top else None,
    }


def outside_pressure(reading: dict | None) -> bool:
    """Whether a reading's memory pressure is outside the factory's own (468 R5): the one rule by
    which the reading decides anything, read only as `agent` starts a session and as
    `command-run` gives up; `machine_slots()`' admission never reads it. True only under
    `pressure`, with `mem_wanted`, `mem_has`, `mem_own` and `mem_outside` all read, freeing all
    the factory holds still leaving more wanted than the machine has, and one process outside
    holding more than the whole factory. Any figure missing is False, today's behaviour. Pure."""
    if not isinstance(reading, dict) or reading.get("pressure") is not True:
        return False
    wanted, has, own = (reading.get(k) for k in ("mem_wanted", "mem_has", "mem_own"))
    outside = reading.get("mem_outside")
    size = outside.get("bytes") if isinstance(outside, dict) else None
    if not all(_whole(v) for v in (wanted, has, own, size)):
        return False
    return wanted - own > has and size > own


def process_list() -> list[dict] | None:
    """Every process now (`processes_of()` of one `PROCESS_LIST`, 468 R4), on macOS and Linux
    alone, with no shell and no stdin, in `FIGURES_TIMEOUT`: None on Windows and while
    `NO_MEMORY_READING` is `1`, running nothing, and None on any failure. Never raises."""
    try:
        if os.environ.get(NO_MEMORY_READING) == "1":
            return None
        if sys.platform != "darwin" and not sys.platform.startswith("linux"):
            return None
        done = subprocess.run(
            list(PROCESS_LIST), capture_output=True, encoding="utf-8", errors="replace",
            stdin=subprocess.DEVNULL, timeout=FIGURES_TIMEOUT,
        )  # fmt: skip
        return processes_of(done.stdout) if done.returncode == 0 else None
    except Exception:  # any failure to read is no list, never a failed step
        return None


def _factory_roots(where: Path) -> set[int]:
    """The pids of the factory's live steps (468 R3), each read only while its lock is held
    (`_ticket_alive()`): every live hold's token, `<pid>-<hex>`, and every live busy lock's
    content, the pid `_busy()` writes once it holds it. A dead one, or one that won't read, adds
    none."""
    roots = set()
    head, tail = HOLD_NAME.split("{}")
    with suppress(OSError):
        for path in where.glob(HOLD_GLOB):
            token = path.name[len(head) : -len(tail)]
            pid = token.split("-", 1)[0]
            if pid.isdigit() and _ticket_alive(where / HOLD_LOCK.format(token)):
                roots.add(int(pid))
    with suppress(OSError):
        for path in where.glob(BUSY_GLOB.format("*")):
            if not _ticket_alive(path):
                continue
            with suppress(OSError, UnicodeDecodeError):
                text = path.read_text(encoding="utf-8").strip()
                if text.isdigit():
                    roots.add(int(text))
    return roots


# The CPU a step admitted by fit reads (366 R3): the 1-minute load average, the one figure every
# POSIX platform gives with no subprocess, and on Linux, where it reads, whether CPU PSI's `some
# avg10` is `CPU_PSI` or more (`stalled`), a veto: PSI is stall time, never cores. A step whose
# cores don't fit reads again every `CPU_POLL` (R6). None wherever there is no reading, which
# admits by the fixed weight (R5, R8). Like memory's, the suite's own switch is
# `NO_CPU_READING`, which `tests/conftest.py` sets for every test not marked `real_cpu` (R15).
CPU_PSI = 50.0
CPU_PSI_FILE = Path("/proc/pressure/cpu")
CPU_POLL = 5.0
NO_CPU_READING = "SDLC_NO_CPU_READING"


def cpu_of(text: str) -> bool | None:
    """Whether `/proc/pressure/cpu`'s `text` says CPU is stalled: its `some avg10` of `CPU_PSI` or
    more. None for text that won't parse. Pure."""
    for line in text.splitlines():
        if line.startswith("some "):
            fields = dict(f.split("=", 1) for f in line.split()[1:] if "=" in f)
            try:
                return float(fields["avg10"]) >= CPU_PSI
            except (KeyError, ValueError):
                return None
    return None


def cpu_reading() -> dict | None:
    """This machine's CPU now (366 R3): `{"load": float, "stalled": bool}`, `load` from
    `os.getloadavg()` (reached by `getattr`: Windows has none), `stalled` True only on Linux when
    `cpu_of()` says so. None with no `getloadavg`, on any failure, with a load that is no finite
    number, and while `NO_CPU_READING` is `1`. Never a subprocess."""
    try:
        if os.environ.get(NO_CPU_READING) == "1":
            return None
        loadavg = getattr(os, "getloadavg", None)
        if loadavg is None:
            return None
        load = float(loadavg()[0])
        if load != load or load in (float("inf"), float("-inf")):
            return None
        stalled = False
        if sys.platform.startswith("linux"):
            try:
                text = CPU_PSI_FILE.read_text(encoding="utf-8")
            except OSError:
                text = ""
            stalled = cpu_of(text) is True
        return {"load": load, "stalled": stalled}
    except Exception:  # any failure to read is no reading, never a failed step
        return None


# The person's effort setting, never a session's (454 R7), and the switch that keeps a session
# from starting workflow agents.
EFFORT_ENV = "CLAUDE_CODE_EFFORT_LEVEL"
NO_WORKFLOWS_ENV = "CLAUDE_CODE_DISABLE_WORKFLOWS"


def child_env(cpus: int | None = None) -> dict[str, str]:
    """The environment for every host command and agent session the factory starts (293): the
    check and the build, the worktree setup, the UI server, the screenshot command and `claude`.
    This one without the loops' markers (`AUTOPILOT_RUN_ENV`, `landing.TRAIN_RUN_ENV`), even when
    they are set here, so no host command or agent, nor anything it runs, is ever one of a loop's
    own children (216 R2), nor `MACHINE_HELD`, an agent's own hint (355 R7), nor
    `AGENT_SESSION_ENV`, which an agent's own commands get back (`session_marker()`, 378 R4); with
    `cpus`,
    `SDLC_CPUS` set to it over any value already set (237 R3, 355 R11), and without, `SDLC_CPUS`
    as this process has it. `take_markers()` still guards what
    this doesn't reach: git and its hooks, which get `git_env()` (333), and `sdlc.py`. Never
    `ROUND_ENV` either, which only `_run_check()` sets, for a round check (321 R5). It starts
    from `host_env()`, so none of them finds the plugin's own virtual environment on `PATH`
    (332). Nor a session's own `CLAUDE_CODE_SHELL_PREFIX` (363): a wrapper `_claude()` wrote is
    taken out, a host's own kept. Nor the person's `CLAUDE_CODE_EFFORT_LEVEL`, and always
    `CLAUDE_CODE_DISABLE_WORKFLOWS=1` (454 R7): a session's effort is its `--effort` flag alone, and
    no setting of the person's fans out workflow agents the factory neither sees nor counts."""
    markers = (
        AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV, *ROUND_ENV, MACHINE_HELD, AGENT_SESSION_ENV,
        EFFORT_ENV,
    )  # fmt: skip
    env = {k: v for k, v in host_env().items() if k not in markers}
    env[NO_WORKFLOWS_ENV] = "1"
    # A session's own command wrapper (363) reaches nothing it runs; a host's own prefix does.
    if COMMAND_PREFIX_RE.match(PurePosixPath(env.get(SHELL_PREFIX_ENV, "")).name):
        del env[SHELL_PREFIX_ENV]
    if cpus is not None:
        env[SDLC_CPUS] = str(cpus)
    return env


def _kill_group(proc: subprocess.Popen) -> tuple | None:
    """End a timed-out host command and everything it started (458): its process group, by
    `killpg` on POSIX, by `taskkill /T` on Windows, then a bounded wait for its output, returned as
    `(stdout, stderr)`, or None when the wait ran out. A copy of `sdlc.py`'s, pinned by a test."""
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
    Windows (458). A copy of `sdlc.py`'s, pinned by a test."""
    if os.name == "nt":
        return {"creationflags": getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0x200)}
    return {"start_new_session": True}


def _communicate_whole(proc: subprocess.Popen, timeout: float) -> tuple:
    """`proc.communicate(timeout=timeout)` for a host's command started with `_own_group()`: on a
    timeout, or a Ctrl-C, which a session of its own never receives, its whole group is ended
    (`_kill_group()`), not only the `sh` (458), and the exception raised on, a timeout carrying the
    output read before the group ended, as `subprocess.run`'s does. A copy of `sdlc.py`'s,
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


def _run_check(
    root: Path, command: str, capture: bool, cpus: int, extra: dict[str, str] | None = None
) -> subprocess.CompletedProcess:
    """Run the base branch's `[commands] check` in `root`, within `GATE_TIMEOUT`, with `cpus`, the
    gate's share, in `SDLC_CPUS`: the one function that runs a host's check and build, for `gate`
    (`capture`, its output into the record) and `check` (its output straight through to the
    caller); and `[commands] build` the same way for `gate --land --build`, once at a landing
    train's tip, and `[commands] round_check` for a build round's `gate` (321). The host's other
    commands are `open-seed`'s worktree setup, `_run_setup()`, and `shots()`'s `[ui] serve` and
    `[ui] shoot`. A check's environment is `child_env(cpus)`, with `extra` over it: a round check's
    `ROUND_ENV`, given by `gate` alone. An open memo is emptied first: the host's command, or a
    git hook it fires, may move a ref (326). It runs in a process group of its own, which a timeout
    or a Ctrl-C ends whole (`_communicate_whole()`, 458). Raises what `subprocess.run` raises."""
    _git_forget()
    pipe = subprocess.PIPE if capture else None
    argv = _sh(command)
    proc = subprocess.Popen(
        argv, cwd=root, stdout=pipe, stderr=pipe, encoding="utf-8", errors="replace",
        stdin=subprocess.DEVNULL, env={**child_env(cpus), **(extra or {})}, **_own_group(),
    )  # fmt: skip
    try:
        stdout, stderr = _communicate_whole(proc, GATE_TIMEOUT)
    finally:
        # Beside this process until it ends, it may have moved a ref the memo holds (385 R2).
        _git_forget()
    return subprocess.CompletedProcess(argv, proc.returncode, stdout, stderr)


# A change parked on a host resource (222): `runs/parked.md`, written only by `gate` (vouched
# first, as a gate record is), on a build round's busy answer or a slot wait past `SLOT_WAIT`, and
# removed by the next attempt that isn't busy, by `verdicts --record` once it is stale, and by
# `park --clear` once past its deadline. Key lines, then `- NOTE:` lines, as `runs/stopped.md`;
# `sdlc`'s `factory_records.py` keeps copies of these and of `parking.read_park()`, pinned by tests.
# The park's rules are `parking.py`'s docstring.
PARKED = Path("runs") / "parked.md"
# The step a park stands in front of: a gate's, or an agent session's under memory pressure from
# outside the factory (468), which `agent` writes (`parking._agent_busy()`).
PARKED_RE = re.compile(r"^PARKED: (gate|agent)\s*$")
RESOURCE_RE = re.compile(r"^RESOURCE: (.+?)\s*$")
HOLDER_RE = re.compile(r"^HOLDER: (.+?)\s*$")
RETRY_RE = re.compile(r"^RETRY: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s*$")
DEADLINE_RE = re.compile(r"^DEADLINE: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s*$")
ATTEMPTS_RE = re.compile(r"^ATTEMPTS: (\d+)\s*$")
NOTE_RE = re.compile(r"^- NOTE: (.+?)\s*$")
# What a busy host prints (R3), each line optional, the last of each counting: `UNTIL` is a UTC
# time or whole minutes from now, and sets only the next retry, never the deadline.
BUSY_RE = re.compile(r"^SDLC-BUSY-(RESOURCE|HOLDER|UNTIL):[ \t]*(.*?)[ \t\r]*$", re.M)
BUSY_CUT = 200
# What a busy line drops once its whitespace is folded: every C0 and C1 control character.
CONTROL_RE = re.compile(r"[\x00-\x1f\x7f-\x9f]")
UNTIL_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
STAMP_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
# What a slot wait past `SLOT_WAIT` parks on, with or without `[park] exit` (R12).
SLOT_BUSY = {"resource": "gate slot", "holder": "another gate", "until": None}
# What a memory wait past `SLOT_WAIT` parks on, which a landing's gate names in its `problem`
# (237 R9). A gate parks on it after its wait, whoever holds the memory; an agent session doesn't
# start into pressure from outside the factory, and parks on `OUTSIDE_BUSY` instead (468).
MEMORY_BUSY = {"resource": "memory", "holder": "other processes", "until": None}
# What an agent step parks on when `outside_pressure()` reads its one reading as pressure from
# outside the factory (468 R6): fixed words, since `runs/parked.md` reaches history with the
# change, so the process's own name stays in the reading, `status` and the board.
OUTSIDE_BUSY = {"resource": "memory", "holder": "a process outside the factory", "until": None}


def _clock() -> datetime:
    """Now, to the second, in UTC: the one clock a park reads, which the tests stand in for."""
    return datetime.now(UTC).replace(microsecond=0)


def _stamp_time(stamp: str) -> datetime:
    return datetime.strptime(stamp, STAMP_FORMAT).replace(tzinfo=UTC)


def _stamp_of(when: datetime) -> str:
    return when.strftime(STAMP_FORMAT)


@memo_call
def cmd_check(root: Path, ident: str) -> int:
    """Run the base branch's `[commands] check` in the change's worktree, as `gate` does, holding
    a gate's weight in the machine's pool while it runs, less what the agent session that runs it
    already holds (`MACHINE_HELD`, 355 R7), its output straight through and its exit code
    the command's: an agent's full run of the suite, waiting its turn with the gates. Writes
    only the machine's own records (its wait's and use's rows, 359, 360, into a factory run's
    `runs/`) and proves nothing to the script: the gate's record stays the one proof of a build.
    With the base branch's `[park] exit` set, the output is caught and printed once the command
    ends, so a busy answer's lines can be read: its code is returned unchanged, with one
    `busy:` line on stderr (222 R14). A wait for a slot past `SLOT_WAIT` exits 1 (R12)."""
    folder, refusal = find_change(root, ident)
    if refusal:
        return emit({"refusals": [refusal]}, 1)
    base = _base(root)
    if base is None:
        return emit({"refusals": ["no base branch: set [git] base in .sdlc/config.toml"]}, 1)
    command = _base_check(root, base)
    if command is None:
        why = "the base branch's .sdlc/config.toml has no [commands] check"
        return emit({"refusals": [why]}, 1)
    cfg = load_config(root)[0]
    catch = cfg["park"]["exit"] is not None
    machine = cfg["machine"]
    cpus = machine_share(machine["gate_weight"], machine["slots"])
    try:
        with machine_slots(
            root,
            machine,
            folder.name,
            "gate",
            "normal",
            held_weight(),
            step="check",
            record=folder,
        ):
            sys.stdout.flush()
            try:
                done = _run_check(root, command, catch, cpus)
            except subprocess.TimeoutExpired:
                print(f"{folder.name}: timed out after {GATE_TIMEOUT}s", file=sys.stderr,
                      flush=True)  # fmt: skip
                return 1
            except OSError as e:
                print(f"{folder.name}: didn't run: {e}", file=sys.stderr, flush=True)
                return 1
    except SlotWaitExpired as e:
        print(f"{folder.name}: {e}, so the check didn't run", file=sys.stderr, flush=True)
        return 1
    if catch:
        sys.stdout.write(done.stdout or "")
        sys.stdout.flush()
        sys.stderr.write(done.stderr or "")
        busy = parking.busy_of(
            done.returncode, (done.stdout or "") + (done.stderr or ""), cfg, root
        )
        if busy:
            print(f"{folder.name}: {parking.busy_line(busy)}", file=sys.stderr, flush=True)
    return done.returncode


@command(
    "check",
    "the base branch's check, in a gate slot, recording nothing",
    arg("id"),
)
def cli_check(root: Path, args) -> int:
    return cmd_check(root, args.id)


def _gate_step(root: Path, ident: str, land: bool, build: bool, patch: bool = False) -> int:
    """`cmd_gate()`'s body, under its command's memo (`memo_call`)."""
    folder, refusal = find_change(root, ident)
    if refusal:
        return emit({"refusals": [refusal]}, 1)
    if patch and (land or build):
        return emit({"refusals": ["--patch gates a patch round: never with --land or --build"]}, 1)
    if patch and autopilot_running(root):
        return emit({"refusals": [NO_PATCH_AUTOPILOT]}, 1)
    if build and not land:
        why = "--build runs only with --land: the build runs once at a landing train's tip"
        return emit({"refusals": [why]}, 1)
    base = _base(root)
    if base is None:
        return emit({"refusals": ["no base branch: set [git] base in .sdlc/config.toml"]}, 1)
    key = "build" if build else "check"
    command = _base_command(root, base, key)
    if command is None:
        why = f"the base branch's .sdlc/config.toml has no [commands] {key}"
        return emit({"refusals": [why]}, 1)
    scope, fallback, extra, rest, ran_on, unseen, leaks = "full", None, None, None, None, 0, []
    if patch:
        # A patch round's gate (456 R12): `round_check`, told the paths that differ from the
        # round's `BASE-TREE`, else `check`; its build the round's own diff.
        state = patch_state(root, folder)
        if not state or state["state"] != "running":
            return emit({"refusals": ["no patch round is running: patch opens one"]}, 1)
        n = state["round"]
        ask = patch_asks(root, folder)[n]
        path, built = patch_path(folder, n, "gate"), patch_build_id(root, ask["base"])
        if built is None:
            return emit({"refusals": ["git couldn't read the patch round's diff"]}, 1)
        if why := _unvouched_refusal(root, folder, path):
            return emit({"change": folder.name, "refusals": [why]}, 1)
        command, scope, fallback, extra = _patch_command(root, base, command, ask["base"])
    elif not land:
        # A build round runs the base branch's `round_check` when it names one (321 R2).
        command, scope, fallback, extra = _round_command(root, base, command)
    if land:
        n = land_round(folder)
        # In a train, a change that never moved opened no round, and is gated all the same: at
        # the tip of a train of one, or at a bisected prefix. Its record goes where round 1's
        # would.
        if n == 0 and landing.train_names(root, folder) is not None:
            n = 1
        if n == 0:
            return emit({"refusals": ["no landing round is under way: run land first"]}, 1)
        named = None if build else landing.train_names(root, folder)
        # 484 D6: the folders close pushes, scanned at every landing gate, whatever it would run;
        # a hit is red with nothing run, so no reuse or remainder is looked for.
        leaks = [] if build else landing.leak_lines(root, folder)
        found = landing.reusable_gate(named[0], folder.name) if named and not leaks else None
        if ran := landing.land_rest_for(root, base, found):
            # 484 R4: what the round check left out, on the tree it passed, told the same paths.
            (command, extra), scope = ran, "land_rest"
            rest = {
                "from": f"{found['from']} attempt {found['attempt']}, tree {found['tree'][:16]}"
            }
        path = (land_build_path if build else land_gate_path)(folder, n)
        if why := _unvouched_refusal(root, folder, path):
            return emit({"change": folder.name, "refusals": [why]}, 1)
        built = landed_build(root)
        # Before the tree is hashed, so the gate finds it as the record leaves it. The slow gate
        # is a step of its own (470), and in a train the changes under this one show it too.
        _record_land(root, folder, "build" if build else "gate")
        landing.train_gating(root, folder, "build" if build else "gate")
    elif not patch:
        n = build_round(folder)
        if n == 0:
            return emit({"refusals": ["no builder report yet: build/round-1.md comes first"]}, 1)
        path, built = gate_path(folder, n), build_hash(folder, n)
        if why := _unvouched_refusal(root, folder, path):
            return emit({"change": folder.name, "refusals": [why]}, 1)
    cfg = load_config(root)[0]
    # A landing's gate goes ahead of every build round's (309 R5).
    level = "land" if land else "normal"
    machine = cfg["machine"]
    cpus = machine_share(machine["gate_weight"], machine["slots"])
    if leaks:
        # Red with nothing run, so no slot is taken: no check's verdict could clear it (484 D6).
        slot, waited, seconds, before, after, busy = None, 0, 0.0, {}, {}, None
        code, exit_text, output = None, "leak", _leak_output(leaks)
    else:
        try:
            with machine_slots(
                root,
                machine,
                folder.name,
                "gate",
                level,
                step="build" if build else "gate",
                record=folder,
            ) as (slot, waited):
                # Another worktree's close may have moved the base while this gate waited (326).
                _git_forget()
                # The tree a round's attempt ran on (484 R1): a PASS leaves it as it found it, so
                # the tree taken before the run is the tree that passed. A landing's records none.
                ran_on = None if land else worktree_tree(root)
                unseen = 0 if land else len(_unseen_paths(root))
                before = _landing_hashes(root, base)
                start = time.monotonic()
                try:
                    done = _run_check(root, command, True, cpus, extra)
                    code, output = done.returncode, done.stdout + done.stderr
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
                after = _landing_hashes(root, base)
        except SlotWaitExpired as e:
            # The check never ran, so it changed nothing.
            before = after = {}
            busy = dict(MEMORY_BUSY if isinstance(e, MemoryWaitExpired) else SLOT_BUSY)
        else:
            busy = parking.busy_of(code, output, cfg, root)
    changed = sorted(p for p in set(before) | set(after) if before.get(p) != after.get(p))
    # Busy only with the tree as the check found it: a check that edited the change and answered
    # busy is a failed attempt, or the next attempt's snapshot would take the edit in unseen.
    if busy and not changed and patch:
        # A patch round never parks: the person reruns it once the resource is free.
        why = f"the check said its resource is busy: rerun gate {ident} --patch once it is free"
        return emit({"change": folder.name, "refusals": [why]}, 1)
    if busy and not changed:
        return parking._gate_busy(root, folder, n, busy, cfg, land)
    verdict = "PASS" if code == 0 and not changed else "FAIL"
    # Checked again after the slot wait and the run, before the earlier record is read: one
    # rewritten by hand meanwhile would be vouched along with this attempt.
    if why := _unvouched_refusal(root, folder, path):
        why = why.replace("nothing was run", "this attempt was not recorded")
        return emit({"change": folder.name, "refusals": [why]}, 1)
    attempt = len((read_gate_file(path) or {"attempts": []})["attempts"]) + 1
    output = _placeholders(output, root)
    # The `python` the check's `PATH` finds first, so an interpreter not the host's shows (332).
    python = _placeholders(python_found(child_env()), root)
    tail = "".join(f"    {line}\n" for line in output.rstrip().splitlines()[-GATE_TAIL:])
    tail = tail or "    (no output)\n"
    tree = f"changed: {', '.join(changed)}" if changed else "unchanged"
    # Only a round check's attempt says its scope, so a full one reads as it always has (R3).
    said = f"Scope: {scope}\n" if scope != "full" else ""
    # 484 R1, R4: the tree a round ran on and its changed paths' digest; a landing's remainder
    # the round attempt it stands on.
    if ran_on and not land:
        said += f"Worktree: {ran_on}\n"
    if ran_on and unseen:
        said += f"Untracked: {unseen}\n"
    if scope == "round" and extra:
        said += f"Changed: {changed_digest(extra['SDLC_CHANGED'])}\n"
    if rest is not None:
        said += f"Reused: {rest['from']}\n"
    section = (
        f"## Attempt {attempt}\n\nVerdict: {verdict}\nCommand: {command}\n{said}"
        f"Build: {built}\nExit: {exit_text}\nPython: {python}\nSeconds: {seconds}\n"
        f"Waited: {waited}\n"
        f"Tree: {tree}\n\n"
        f"Last {GATE_TAIL} lines of its output:\n\n{tail}"
    )
    # The first line is the latest verdict; the attempts before it stay as they were.
    earlier = path.read_text(encoding="utf-8").partition("\n")[2] if path.is_file() else ""
    earlier = earlier.rstrip("\n") + "\n" if earlier.strip() else ""
    path.parent.mkdir(parents=True, exist_ok=True)
    head = "BUILD" if build else "GATE"
    text = f"{head}: {verdict}\n{earlier}\n{section}"
    # Vouched before it is written: a stop between the two leaves a hash no file holds, never a
    # record the ledger doesn't.
    try:
        _vouch(root, folder, path, text)
    except OSError as e:
        why = f"couldn't vouch for {path.relative_to(folder).as_posix()}, so wrote nothing: {e}"
        return emit({"change": folder.name, "refusals": [why]}, 1)
    path.write_text(text, encoding="utf-8", newline="\n")
    if not land and not patch:
        # An attempt that wasn't busy ends a build round's park (R5), never an agent's (475 R7).
        parking.drop_gate_park(folder)
    out = {"change": folder.name, "round": n, "attempt": attempt, "verdict": verdict}
    if patch:
        out.update(round=None, patch=n)
    out.update(exit=exit_text, seconds=seconds, waited=waited, slot=slot, tree=tree, scope=scope)
    if rest is not None:
        out["reused"] = rest["from"]
    if fallback:
        out["why"] = fallback
    out["to"] = path.relative_to(root).as_posix()
    return emit(out, 0 if verdict == "PASS" else 1)


@memo_call
def cmd_gate(
    root: Path, ident: str, land: bool = False, build: bool = False, patch: bool = False
) -> int:
    """Run the base branch's `[commands] check` in the change's worktree on its newest build, and
    add the attempt to `build/round-<N>.gate.md`; with `land`, on the change as a landing rebased
    it, into `build/land-<n>.gate.md`. With `land` and `build`, its `[commands] build` instead,
    once at a landing train's tip (`landing._train_build()`), into `build/land-<n>.build.md`,
    first line `BUILD:`; never in a build round. A build round runs `[commands] round_check` in
    `check`'s place when the base branch names both (`_round_command()`, 321), its attempt marked
    `Scope: round`, and the output names the `scope` (and `why`, when the round fell back to
    `check`). A round attempt records the tree it ran on (`Worktree:`) and a round-scope one its
    changed paths' digest (`Changed:`, 484 R1). With `land`, in a train, on a change whose round
    gate a landing may stand on with its remainder (`landing.land_rest_for()`), the base branch's
    `[commands] land_rest` runs in `check`'s place, its attempt `Scope: land_rest` with a
    `Reused:` line (R4). PASS only on exit 0, within `GATE_TIMEOUT`, with
    the tree as it found it. Writes only that file, its copy of the output holding no path of
    this machine's (`_placeholders()`): the record is committed with the change. git's answers
    are kept for this call alone (`memo_call`, 326, 388 R8), emptied once its slot is taken. With
    `patch`, on the running patch round's build, into `build/patch-<k>.gate.md` (456 R12)."""
    return _gate_step(root, ident, land, build, patch)


@command(
    "gate",
    "run the base branch's gate on the newest build",
    arg("id"),
    arg("--land", action="store_true", help="on the change as a landing rebased it"),
    arg("--build", action="store_true", help="with --land: [commands] build, at a train's tip"),
    arg("--patch", action="store_true", help="on the running patch round's build (456)"),
)
def cli_gate(root: Path, args) -> int:
    return cmd_gate(root, args.id, args.land, args.build, args.patch)


# How often `park --wait` reads the record again, in seconds.
PARK_POLL = 5


@command(
    "park",
    "wait out a parked change's retry, or clear a park past its deadline",
    arg("id"),
    exclusive(
        arg("--wait", action="store_true", help="until its retry or deadline; writes nothing"),
        arg("--clear", action="store_true", help=f"remove an expired {PARKED.as_posix()}"),
        required=True,
    ),
)
def cli_park(root: Path, args) -> int:
    return parking.cmd_park(root, args.id, args.wait, args.clear)


def set_stage(text: str, stage: str, today: str) -> tuple[str, list[str]]:
    """`text` with its frontmatter's `stage:` and `updated:` lines set, every other line as it
    was, and the keys it couldn't find. Edited by line, never round-tripped through YAML, which
    would turn `id: 008` into 8 and reorder the keys."""
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != "---":
        return text, ["a --- frontmatter block"]
    wanted = {"stage": stage, "updated": today}
    seen = set()
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            break
        key = lines[i].split(":", 1)[0].strip()
        if key in wanted:
            end = "\n" if lines[i].endswith("\n") else ""
            lines[i] = f"{key}: {wanted[key]}{end}"
            seen.add(key)
    return "".join(lines), [k for k in wanted if k not in seen]


@memo_call
def cmd_stage(root: Path, ident: str, stage: str) -> int:
    folder, refusal = find_change(root, ident)
    if refusal:
        return emit({"refusals": [refusal]}, 1)
    if stage not in STAGES:
        return emit({"refusals": [f"a factory step sets one of {', '.join(STAGES)}"]}, 1)
    intent = folder / "intent.md"
    text, unplaced = set_stage(intent.read_text(encoding="utf-8"), stage, date.today().isoformat())
    if unplaced:
        return emit({"refusals": [f"intent.md has no {', '.join(unplaced)} line"]}, 1)
    intent.write_text(text, encoding="utf-8", newline="\n")
    out = {"change": folder.name, "stage": stage}
    if stage == "test":
        out["cost"] = run_cost(folder)
    return emit(out)


@command(
    "stage",
    "set the intent's stage: line, in place",
    arg("id"),
    arg("stage"),
)
def cli_stage(root: Path, args) -> int:
    return cmd_stage(root, args.id, args.stage)


@command(
    "hold",
    "hold a change until what it waits on lands: its depends_on:, and no agent until then",
    arg("id"),
    arg("--on", help="the changes it waits on, by number: 288,290"),
    arg("--approves", choices=("build", "spec"),
        help="the hold's answer approved this run: it starts once what it waits on lands"),
    arg("--run", help="the digest of the run start showed (its hold.run)"),
    arg("--release", action="store_true",
        help="spend an approving hold on its run, once nothing waits and nothing changed"),
    arg("--wait", action="store_true",
        help="wait until nothing the hold waits on is open, then print start's released"),
)  # fmt: skip
def cli_hold(root: Path, args) -> int:
    return holding.cmd_hold(
        root, args.id, args.on, args.approves, args.run, args.release, args.wait
    )


@memo_call
def cmd_urgent(root: Path, ident: str, clear: bool = False) -> int:
    """Mark change `ident` urgent in the gate queue (309 R7), or take the mark away with `clear`:
    `URGENT_FILE` in the git common dir, `{"changes": {"<NNN-slug>": "<UTC stamp>"}}`, written by
    temp file and `os.replace()`, never a file in a tree. A ticket already waiting reads it on its
    next poll. The person's alone (R8): refused, writing nothing, under a live autopilot run and
    for no such change. A clear of no mark writes nothing and exits 0."""
    if autopilot_running(root):
        return emit({"refusals": ["urgent is the person's call: never under autopilot"]}, 1)
    folder, refusal = find_change(root, ident)
    if refusal:
        return emit({"refusals": [refusal]}, 1)
    where = _slot_dir(root)
    if where is None:
        return emit({"refusals": ["no git common dir: the gate queue lives there"]}, 1)
    path = where / URGENT_FILE
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError):
        data = None
    marks = data.get("changes") if isinstance(data, dict) else None
    marks = dict(marks) if isinstance(marks, dict) else {}
    if clear and folder.name in marks:
        del marks[folder.name]
        _write_atomic(path, json.dumps({"changes": marks}, indent=2) + "\n")
    elif not clear:
        marks[folder.name] = _stamp_of(_clock())
        _write_atomic(path, json.dumps({"changes": marks}, indent=2) + "\n")
    return emit({"change": folder.name, "urgent": not clear})


@command(
    "urgent",
    "put a change's gates ahead of the other build rounds' in the gate queue: the person's call",
    arg("id"),
    arg("--clear", action="store_true", help="take the mark away"),
)
def cli_urgent(root: Path, args) -> int:
    return cmd_urgent(root, args.id, args.clear)


# `sdlc.py`'s scaffold rule, copied (never imported) and pinned by `tests/test_factory_agent.py`:
# a file with this many lines opening a `<…>` prompt is still the template it was scaffolded from.
PROMPT_RE = re.compile(r"^<[^>]", re.M)
UNFILLED_THRESHOLD = 2


def _scaffold(text: str) -> bool:
    """Whether `text` is still a scaffold, as `sdlc.py`'s `is_unfilled()` reads one."""
    return len(PROMPT_RE.findall(text)) >= UNFILLED_THRESHOLD


@memo_call
def cmd_write_spec(root: Path, ident: str, by: str | None = None) -> int:
    """Copy `runs/spec-draft.md` into `spec.md`, byte for byte, once the person said yes, or, with
    `by` `autopilot`, once its run's yes did (216 R11), only in a live run's children (R2). Refused,
    writing nothing, with no draft, for a change that isn't a Tier 2 at `stage: plan`, or once
    `spec.md` is no longer its scaffold, so a person's text is never written over."""
    if why := by_refusal(root, by):
        return emit({"refusals": [why]}, 1)
    folder, refusal = find_change(root, ident)
    if refusal:
        return emit({"refusals": [refusal]}, 1)
    meta = frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    draft, spec = folder / SPEC_DRAFT, folder / "spec.md"
    refusals = []
    if not draft.is_file():
        refusals.append(f"no {SPEC_DRAFT.as_posix()}: run agent --task spec first")
    if meta.get("tier") != "2" or meta.get("stage") != "plan":
        refusals.append(
            f"write-spec is for a Tier 2 change at stage: plan, not tier {meta.get('tier')} at "
            f"stage: {meta.get('stage')}"
        )
    try:
        written = not _scaffold(spec.read_text(encoding="utf-8"))
    except OSError:
        written = True
    if written:
        refusals.append("spec.md is no longer the scaffold: a person's text is never written over")
    if refusals:
        return emit({"change": folder.name, "refusals": refusals}, 1)
    shutil.copyfile(draft, spec)
    return emit({"change": folder.name, "to": spec.relative_to(root).as_posix()})


@command(
    "write-spec",
    "copy runs/spec-draft.md into spec.md, once",
    arg("id"),
    arg("--by", choices=("autopilot",), help="autopilot's run, under its lock: no other value"),
)
def cli_write_spec(root: Path, args) -> int:
    return cmd_write_spec(root, args.id, args.by)


@memo_call
def cmd_upgrade(root: Path, ident: str) -> int:
    """Upgrade a Tier 1 change to Tier 2 during its run, once the person's answer to a blocking
    decision said so: refused unless `verdicts` names `upgrade`. Writes
    `build/round-<P>.upgraded.md`, `P` one past the newest round built or reviewed, then runs
    `sdlc.py upgrade` of this factory's own version, which sets `tier: 2` and `stage: plan` and
    scaffolds what a Tier 2 owes. The record first, so a rerun after a stop between the two
    finishes the same upgrade, writing no second record. Commits nothing."""
    state, refusal = run_state.loop_state(root, ident, None)
    if refusal:
        return emit({"refusals": [refusal]}, 1)
    if state["next"] != "upgrade":
        why = f"verdicts says {state['next']!r}, not 'upgrade'"
        return emit({"change": state["change"], "refusals": [why]}, 1)
    folder, _ = find_change(root, ident)
    stage = frontmatter((folder / "intent.md").read_text(encoding="utf-8")).get("stage")
    if stage not in ("plan", "build"):
        why = f"upgrade takes a Tier 1 change at stage: plan or build, not stage: {stage}"
        return emit({"change": folder.name, "refusals": [why]}, 1)
    upgrade = state["upgraded"]
    rnd = upgrade["round"] if upgrade else newest_round(folder) + 1
    record = upgraded_path(folder, rnd)
    out = {"change": folder.name, "round": rnd, "decision": state["upgrading"]}
    out["record"] = record.relative_to(folder).as_posix()
    if not upgrade:
        record.parent.mkdir(parents=True, exist_ok=True)
        record.write_text(f"UPGRADED: {state['upgrading']}\n", encoding="utf-8", newline="\n")
    code, data, said = _sdlc(["upgrade", folder.name], root)
    if code or data is None:
        why = "; ".join((data or {}).get("refusals") or []) or said.strip()[-500:]
        return emit({**out, "refusals": [f"sdlc.py upgrade refused: {why}"]}, 1)
    out.update({k: data.get(k) for k in ("tier", "stage", "created", "kept")})
    return emit({**out, "refusals": []})


@command(
    "upgrade",
    "make a Tier 1 change Tier 2 on the person's answer",
    arg("id"),
)
def cli_upgrade(root: Path, args) -> int:
    return cmd_upgrade(root, args.id)


@memo_call
def cmd_move(root: Path, ident: str) -> int:
    """Move a Tier 2 requirement to the spec's Verification, once the person's answer to a
    blocking decision said so (241 R11, R12): refused unless `verdicts` names `move`, and for a
    line autopilot decided, a Tier 1 change, or a spec with no `## Verification`. One fixed edit
    of `spec.md` (`move_spec()`), no model in it; a rerun finds nothing left to move. Commits
    nothing, and writes nothing else."""
    folder, refusal = find_change(root, ident)
    if refusal:
        return emit({"refusals": [refusal]}, 1)
    out = {"change": folder.name}
    if change_tier(folder) != 2:
        return emit({**out, "refusals": ["move takes a Tier 2 change: a Tier 1 has no "
                                         "numbered requirements to move"]}, 1)  # fmt: skip
    robot = [d["id"] for d in move_answers(read_ledger(folder), "autopilot")]
    state, refusal = run_state.loop_state(root, ident, None)
    if refusal:
        return emit({**out, "refusals": [refusal]}, 1)
    if state["next"] != "move":
        why = f"verdicts says {state['next']!r}, not 'move'"
        if robot:
            why += f": {', '.join(robot)} was decided by autopilot, and a move is the person's"
        return emit({**out, "refusals": [why]}, 1)
    moving = state["moving"]
    out.update(decision=moving["decision"], requirement=moving["requirement"])
    spec = folder / "spec.md"
    text = move_spec(spec.read_text(encoding="utf-8"), moving["requirement"], moving["decision"])
    if text is None:
        why = "spec.md has no ## Verification to move the requirement to: edit it by hand"
        return emit({**out, "refusals": [why]}, 1)
    spec.write_text(text, encoding="utf-8", newline="\n")
    return emit({**out, "spec": spec.relative_to(root).as_posix(), "refusals": []})


@command(
    "move",
    "move a Tier 2 requirement to the spec's Verification on the person's answer",
    arg("id"),
)
def cli_move(root: Path, args) -> int:
    return cmd_move(root, args.id)


@memo_call
def cmd_amend(root: Path, ident: str) -> int:
    """Add a requirement to a Tier 2 spec, once the person's answer to a blocking decision said
    so (378 R11, R12): refused unless `verdicts` names `amend`, and for a line autopilot decided
    or a Tier 1 change. One fixed edit of `spec.md` (`amend_spec()`), no model in it; a rerun finds
    the `(added by D<n>)` item, and `verdicts` names `amend` no more. Commits nothing, and writes
    nothing else."""
    folder, refusal = find_change(root, ident)
    if refusal:
        return emit({"refusals": [refusal]}, 1)
    out = {"change": folder.name}
    if change_tier(folder) != 2:
        return emit({**out, "refusals": ["amend takes a Tier 2 change: a Tier 1 has no "
                                         "numbered requirements to add to"]}, 1)  # fmt: skip
    robot = [d["id"] for d in amend_answers(read_ledger(folder), "autopilot")]
    state, refusal = run_state.loop_state(root, ident, None)
    if refusal:
        return emit({**out, "refusals": [refusal]}, 1)
    if state["next"] != "amend":
        why = f"verdicts says {state['next']!r}, not 'amend'"
        if robot:
            why += (f": {', '.join(robot)} was decided by autopilot, and a requirement is the "
                    "person's to add")  # fmt: skip
        return emit({**out, "refusals": [why]}, 1)
    amending = state["amending"]
    out["decision"] = amending["decision"]
    spec = folder / "spec.md"
    done = amend_spec(spec.read_text(encoding="utf-8"), amending["words"], amending["decision"])
    if done is None:
        why = "spec.md's ## Requirements holds no requirement to add after: edit it by hand"
        return emit({**out, "refusals": [why]}, 1)
    text, out["requirement"] = done
    spec.write_text(text, encoding="utf-8", newline="\n")
    return emit({**out, "spec": spec.relative_to(root).as_posix(), "refusals": []})


@command(
    "amend",
    "add a requirement to a Tier 2 spec on the person's answer",
    arg("id"),
)
def cli_amend(root: Path, args) -> int:
    return cmd_amend(root, args.id)


# Where the build skill puts the person's words for `tell`, with `Write`: never on a command line.
TELL_FILE = Path("runs") / "tell.md"
# The person's direction line `tell` appends, and any `R<n>` line it counts past.
R_LINE_RE = re.compile(r"^- \[[ x]\] R(\d+) \(")


@memo_call
def cmd_tell(root: Path, ident: str, to: str) -> int:
    """Write the person's words from `runs/tell.md` into `decisions.md` (378 R1, R10): with `to`
    `direction`, `- [x] R<n> (person, direction): <words>` at the end, `<n>` one past the highest
    `R` there, under a `# Decisions` heading where there is no ledger; with `to` an open finding's
    `D<n>`, that line ticked with ` → decided: <words>`. The person's-write row goes to the records
    ledger first (`_write_row()`), so a session running meanwhile reads the change as the
    person's (`person_chain()`), then the words file is removed; its output gives the `words` it
    wrote, for the supervisor to show the person. Refused, writing nothing, inside
    an agent's session (`AGENT_SESSION_ENV`, R4), at any stage but `build`, with no words, words
    over more than one line, an `R` id that would clash, or a `D<n>` that isn't an open finding.
    The person's own write: nothing else runs it, and it commits nothing."""
    if os.environ.get(AGENT_SESSION_ENV):
        why = f"tell is the person's write, never an agent's: {AGENT_SESSION_ENV} is set"
        return emit({"refusals": [why]}, 1)
    folder, refusal = find_change(root, ident)
    if refusal:
        return emit({"refusals": [refusal]}, 1)
    out = {"change": folder.name, "to": to}
    stage = frontmatter((folder / "intent.md").read_text(encoding="utf-8")).get("stage")
    if stage != "build":
        why = (f"{folder.name} is at stage: {stage}: tell writes to a run at stage: build; at "
               "stage: test the person answers through /sdlc-factory:decide")  # fmt: skip
        return emit({**out, "refusals": [why]}, 1)
    words_path = folder / TELL_FILE
    try:
        words = words_path.read_text(encoding="utf-8").strip()
    except OSError:
        return emit({**out, "refusals": [f"there is no {TELL_FILE.as_posix()} to read"]}, 1)
    if not words:
        return emit({**out, "refusals": [f"{TELL_FILE.as_posix()} is empty"]}, 1)
    if "\n" in words:
        why = f"{TELL_FILE.as_posix()} runs over more than one line: give the words as one line"
        return emit({**out, "refusals": [why]}, 1)
    path = folder / "decisions.md"
    was = path.read_text(encoding="utf-8") if path.is_file() else None
    lines = (was or "").splitlines(keepends=True)
    if to == "direction":
        n = 1 + max((int(m.group(1)) for m in map(R_LINE_RE.match, lines) if m), default=0)
        ident_r = f"R{n}"
        if re.search(rf"\b{ident_r} \(", was or ""):
            why = f"{ident_r} is in decisions.md already, in a line tell doesn't read: fix it"
            return emit({**out, "refusals": [why]}, 1)
        body = was if was is not None else "# Decisions\n\n"
        body += "" if not body or body.endswith("\n") else "\n"
        text = f"{body}- [x] {ident_r} (person, direction): {words}\n"
        out["id"] = ident_r
    else:
        entry = next((d for d in read_ledger(folder) if d["id"] == to), None)
        if entry is None or entry["kind"] != "finding" or not entry["open"]:
            why = f"{to} isn't an open finding in decisions.md: tell answers a finding or directs"
            return emit({**out, "refusals": [why]}, 1)
        for i, line in enumerate(lines):
            m = LEDGER_RE.match(line)
            if m and m.group(2) == to:
                body = line.rstrip("\r\n").replace("- [ ] ", "- [x] ", 1)
                lines[i] = f"{body}{DECIDED}{words}\n"
                break
        text = "".join(lines)
        out["id"] = to
    try:
        _write_row(root, folder, "decisions.md", was, text, out["id"])
    except OSError as e:
        return emit({**out, "refusals": [f"the records ledger couldn't take the write: {e}"]}, 1)
    path.write_text(text, encoding="utf-8", newline="\n")
    with suppress(OSError):  # written: a file left behind is no reason to send it twice (438)
        words_path.unlink()
    return emit({**out, "words": words, "refusals": []})


@command(
    "tell",
    "write the person's words from runs/tell.md into decisions.md, mid-run",
    arg("id"),
    arg("--to", required=True, help="`direction`, or an open finding's D<n>"),
)
def cli_tell(root: Path, args) -> int:
    return cmd_tell(root, args.id, args.to)


# ---------------------------------------------------------------- the supervisor ledger (434)
#
# The person's instructions about the queue, across changes or before a change exists (`hold B
# until we've read A`, `land A alone first`, `refactor the deploy handling`): one append-only JSON
# line a row, in the git common dir beside the train's state, so it never rides a change's branch.
# A `line` row holds the person's words, of any length, read from `INSTRUCTION_FILE` alone, the
# ids it names (none, maybe), an optional `rank` (1 at the top: a focus item; none: a standing
# instruction) and optional how-to-check words (`check`, from `INSTRUCTION_CHECK_FILE`, stored
# unread). It still carries the keys an older reader needs: `until` (null now; a row from before
# 485 holds `lands:<NNN>` or `said`, and an old `lands:` line still closes on landing) and
# `points` (empty now). A `set` row gives a line a new rank or check, the latest winning per
# field; a `close` row ends one when the person says so. A line's state is read, never stored
# (`instruction_state()`), and nothing is rewritten. It records and reminds, and never acts:
# `start`, the hold and the landing decide the same whatever it holds. `factory_records.py`'s
# copies of `SUPERVISOR_LEDGER`, `read_instructions()` and `instruction_state()` are pinned.
SUPERVISOR_LEDGER = "sdlc-factory-supervisor.jsonl"
SUPERVISOR_LOCK = "sdlc-factory-supervisor.lock"
SUPERVISOR_LOCK_WAIT = 30.0
# Where the build skill puts the person's words for `instruct`, with `Write`, in the main
# checkout: an instruction may name no change yet, and `.sdlc/reports/` ignores itself.
INSTRUCTION_FILE = Path(".sdlc") / "reports" / "instruction.md"
# And the how-to-check words the supervisor drafted and showed the person, beside it (485 R4).
INSTRUCTION_CHECK_FILE = Path(".sdlc") / "reports" / "instruction-check.md"
INSTRUCTION_UNTIL_RE = re.compile(r"^(?:lands:(\d+)|said)$")
INSTRUCTION_RANK_RE = re.compile(r"^[1-9][0-9]*$")
INSTRUCTION_LINE_KEYS = ("id", "at", "by", "words", "names", "until", "points")
INSTRUCTION_ID_RE = re.compile(r"^S(\d+)$")


def read_instructions(text: str) -> tuple[list[dict], list[str]]:
    """The supervisor ledger's rows, in order, and a problem for each line that won't read: not
    JSON, not an object, a `line`, `close` or `set` row missing a field, a `line` row whose
    `words` isn't text or whose `names` or `points` isn't a list of text (442 R13), a `set` row
    setting nothing, or a `line` or `set` row whose `rank` is neither a whole number of at least 1
    nor null, or whose `check` is neither text nor null (485 R9). Pure."""
    rows, problems = [], []
    for n, raw in enumerate(text.splitlines(), 1):
        if not raw.strip():
            continue
        try:
            row = json.loads(raw)
        except ValueError:
            problems.append(f"line {n}: not JSON")
            continue
        kind = row.get("kind") if isinstance(row, dict) else None
        need = {"line": INSTRUCTION_LINE_KEYS, "close": ("id", "at", "by", "why"),
                "set": ("id", "at", "by")}.get(kind)  # fmt: skip
        if need is None or any(k not in row for k in need) or not (
            isinstance(row["id"], str) and INSTRUCTION_ID_RE.match(row["id"])
        ) or kind == "line" and not (
            isinstance(row["words"], str)
            and all(isinstance(row[k], list) and all(isinstance(x, str) for x in row[k])
                    for k in ("names", "points"))
        ) or kind == "set" and "rank" not in row and "check" not in row or not (
            _rank_ok(row.get("rank")) and (row.get("check") is None
                                           or isinstance(row["check"], str))
        ):  # fmt: skip
            problems.append(f"line {n}: not a line, close or set row")
            continue
        rows.append(row)
    return rows, problems


def _rank_ok(rank: object) -> bool:
    """Whether `rank` is a line's rank as the ledger keeps it: null, or a whole number of at least
    1, never a `bool`."""
    return rank is None or (type(rank) is int and rank >= 1)


def _names_closed(ident: str, names: list[str]) -> bool:
    """Whether change number `ident` is one of `names`, change folders, by number."""
    return any((m := re.match(r"^(\d+)-", n)) and int(m.group(1)) == int(ident) for n in names)


def instruction_state(
    rows: list[dict], closed_names: list[str], open_names: list[str] | None = None
) -> list[dict]:
    """Each `line` row with its state: `rank` and `check`, as the line gave them and each `set`
    row since changed them, in file order, the latest winning per field (a `set` row naming no
    line changes nothing); `open`, `why` (`said` for a `close` row, `landed` once its
    `lands:<NNN>` change is among `closed_names`, else None), `closed_at` and `stale`, an open
    `lands:` line whose change is neither closed nor among `open_names` (with `open_names`
    given). The ranked lines first, by rank then by the number of `S<n>`, then the unranked by
    `S<n>` (485 R8). Pure: the caller reads the closed and open changes."""
    closes, sets = {}, {}
    for row in rows:
        if row["kind"] == "close":
            closes.setdefault(row["id"], row)
        elif row["kind"] == "set":
            given = sets.setdefault(row["id"], {})
            given.update({k: row[k] for k in ("rank", "check") if k in row})
    out = []
    for row in rows:
        if row["kind"] != "line":
            continue
        line = {k: row[k] for k in INSTRUCTION_LINE_KEYS}
        line |= {"rank": row.get("rank"), "check": row.get("check")} | sets.get(row["id"], {})
        m = INSTRUCTION_UNTIL_RE.match(str(row["until"]))
        lands = m.group(1) if m else None
        landed = lands is not None and _names_closed(lands, closed_names)
        close = closes.get(row["id"])
        why = "said" if close else ("landed" if landed else None)
        stale = (
            not why and lands is not None and open_names is not None
            and not _names_closed(lands, open_names)
        )  # fmt: skip
        out.append({**line, "open": why is None, "why": why,
                    "closed_at": close["at"] if close else None, "stale": bool(stale)})  # fmt: skip
    return sorted(out, key=_instruction_order)


def _instruction_order(line: dict) -> tuple[int, int, int]:
    """A line's place: the ranked first, by rank, then by the number of its `S<n>`."""
    n = int(INSTRUCTION_ID_RE.match(line["id"]).group(1))
    return (0, line["rank"], n) if line["rank"] is not None else (1, 0, n)


def _open_names(root: Path) -> list[str]:
    """Every open change with a worktree, by folder name: not dropped."""
    trees = holding._change_trees(root)
    return [n for n, t in trees.items() if t["stage"] != "dropped"]


def open_instructions(root: Path, base: str | None = None) -> tuple[list[dict], list[str]]:
    """The open lines of the supervisor ledger, as `--list` prints them, and the problems of
    reading it: none without a ledger, one when it can't be read. Reads only: no lock is taken."""
    where = _slot_dir(root)
    if where is None:
        return [], []
    try:
        text = (where / SUPERVISOR_LEDGER).read_text(encoding="utf-8")
    except FileNotFoundError:
        return [], []
    except (OSError, UnicodeDecodeError) as e:
        return [], [f"couldn't read {SUPERVISOR_LEDGER}: {e}"]
    rows, problems = read_instructions(text)
    base = base or _base(root)
    closed = list(closes(root, base)[0]) if base else []
    keys = ("id", "at", "words", "names", "until", "points", "stale", "rank", "check")
    lines = [
        {k: s[k] for k in keys}
        for s in instruction_state(rows, closed, _open_names(root))
        if s["open"]
    ]
    return lines, [f"{SUPERVISOR_LEDGER}: {p}" for p in problems]


def instructions_naming(lines: list[dict], change: str | None, ids: list[str] = ()) -> list[dict]:
    """The lines of `lines` naming change folder `change` (by `names_change()`) or any of `ids`."""
    return [
        line for line in lines
        if any((change and names_change(change, n)) or n in ids for n in line["names"])
    ]  # fmt: skip


def append_instruction(root: Path, row: dict, refuse=None) -> dict:
    """Append `row` to the supervisor ledger under `SUPERVISOR_LOCK`, waited for up to
    `SUPERVISOR_LOCK_WAIT` seconds: a `line` row given the next `S<n>`, and each its `at` when it
    has none. `refuse(rows)`, read under the lock, may name why not, raised as ValueError, writing
    nothing. The row as written; OSError when the ledger can't take it."""
    where = _slot_dir(root)
    if where is None:
        raise OSError("no git common dir to keep the supervisor ledger in")
    fd = os.open(where / SUPERVISOR_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
    try:
        start = time.monotonic()
        while not _try_lock(fd):
            if time.monotonic() - start >= SUPERVISOR_LOCK_WAIT:
                raise OSError(f"{SUPERVISOR_LOCK} stayed locked for {SUPERVISOR_LOCK_WAIT:g}s")
            time.sleep(0.05)
            _git_forget()
        try:
            path = where / SUPERVISOR_LEDGER
            try:
                text = path.read_text(encoding="utf-8")
            except FileNotFoundError:
                text = ""
            rows, _ = read_instructions(text)
            if refuse and (why := refuse(rows)):
                raise ValueError(why)
            row = dict(row)
            if row.get("kind") == "line":
                row = {"kind": "line", "id": f"S{_highest_id(text) + 1}", **row}
            row.setdefault("at", _stamp_of(_clock()))
            lead = "" if not text or text.endswith("\n") else "\n"
            _record_write(path, lead + json.dumps(row) + "\n", append=True)
            return row
        finally:
            _unlock(fd)
    finally:
        os.close(fd)


def _highest_id(text: str) -> int:
    """The highest `S<n>` any row of the ledger's `text` carries, one that won't read in full
    included, so no id is handed out twice; 0 with none."""
    found = 0
    for raw in text.splitlines():
        with suppress(ValueError):
            row = json.loads(raw)
            if isinstance(row, dict) and (m := INSTRUCTION_ID_RE.match(str(row.get("id")))):
                found = max(found, int(m.group(1)))
    return found


def _agent_refusal(what: str) -> str | None:
    if os.environ.get(AGENT_SESSION_ENV):
        return f"{what} is the person's write, never an agent's: {AGENT_SESSION_ENV} is set"
    return None


def _rank_refusal(rank: str | None, clear: bool = False) -> tuple[int | None, str | None]:
    """`--rank` as given: (the rank, None), a whole number of at least 1, or None left out (or
    `none`, with `clear`, as `--set` takes it); else (None, why not)."""
    if rank is None or (clear and rank == "none"):
        return None, None
    if INSTRUCTION_RANK_RE.match(rank):
        return int(rank), None
    takes = "a whole number of at least 1" + (", or none" if clear else "")
    return None, f"--rank takes {takes}, not {rank!r}"


def _instruction_text(root: Path, rel: Path) -> tuple[str | None, str | None]:
    """The text of `rel` in the main checkout, stripped at both ends and kept byte for byte
    otherwise (no newline translated): (text, None), `None` text with no file; (None, why) when
    it can't be read."""
    try:
        return (main_checkout(root) / rel).read_bytes().decode("utf-8").strip(), None
    except FileNotFoundError:
        return None, None
    except (OSError, UnicodeDecodeError) as e:
        return None, f"couldn't read {rel.as_posix()}: {e}"


def _remove_read(root: Path, *rels: Path) -> None:
    """Remove the files `instruct` read, once its row is written: one left behind is no reason to
    send it twice (438)."""
    for rel in rels:
        with suppress(OSError):
            (main_checkout(root) / rel).unlink()


@memo_call
def cmd_instruct(root: Path, names: str | None, rank: str | None) -> int:
    """Write the person's words from `INSTRUCTION_FILE`, in the main checkout, as a `line` row of
    the supervisor ledger (434 R1, 485 R1): words of any length, stripped at both ends and kept
    byte for byte otherwise; `names` (change numbers or seed ids, comma-separated, or none);
    `rank` (a whole number of at least 1, or none); and the how-to-check words from
    `INSTRUCTION_CHECK_FILE` when it holds any, stored as given and never read for what they name
    (485 R4). Then remove both files; its output gives the `id`, `words`, `rank`, `check` and
    `names`. Refused, writing nothing and leaving both files, inside an agent's session
    (`AGENT_SESSION_ENV`), with no words, a name that is no id or a rank that is none (485 R3).
    The person's own write: it holds, starts and commits nothing."""
    if why := _agent_refusal("instruct"):
        return emit({"refusals": [why]}, 1)
    shown = INSTRUCTION_FILE.as_posix()
    words, why = _instruction_text(root, INSTRUCTION_FILE)
    if why or words is None:
        return emit({"refusals": [why or f"there is no {shown} to read"]}, 1)
    if not words:
        return emit({"refusals": [f"{shown} is empty"]}, 1)
    named = [n.strip() for n in (names or "").split(",") if n.strip()]
    if bad := [n for n in named if not (n.isdigit() or ENTRY_ID_RE.match(n))]:
        why = f"--names takes change numbers or seed ids: {', '.join(bad)}"
        return emit({"refusals": [why]}, 1)
    ranked, why = _rank_refusal(rank)
    if why:
        return emit({"refusals": [why]}, 1)
    check, why = _instruction_text(root, INSTRUCTION_CHECK_FILE)
    if why:
        return emit({"refusals": [why]}, 1)
    row = {"by": "person", "words": words, "names": named, "until": None, "points": [],
           "rank": ranked, "check": check or None}  # fmt: skip
    try:
        row = append_instruction(root, {"kind": "line", **row})
    except OSError as e:
        return emit({"refusals": [f"the supervisor ledger couldn't take the line: {e}"]}, 1)
    _remove_read(root, INSTRUCTION_FILE, INSTRUCTION_CHECK_FILE)
    return emit({"id": row["id"], "words": words, "rank": ranked, "check": check or None,
                 "names": named, "refusals": []})  # fmt: skip


@memo_call
def cmd_instruct_set(root: Path, ident: str, rank: str | None) -> int:
    """`instruct --set S<n>` (485 R5): append a `set` row holding only what was given, `--rank
    <n>` or `--rank none`, the how-to-check words from `INSTRUCTION_CHECK_FILE`, or both, then
    remove the check file; the latest `set` row wins per field and nothing earlier is rewritten.
    Refused, writing nothing, in an agent's session, with nothing to set or a bad rank, and,
    under the ledger's lock, for an id with no line or a closed one."""
    if why := _agent_refusal("instruct --set"):
        return emit({"refusals": [why]}, 1)
    ranked, why = _rank_refusal(rank, clear=True)
    if why:
        return emit({"refusals": [why]}, 1)
    check, why = _instruction_text(root, INSTRUCTION_CHECK_FILE)
    if why:
        return emit({"refusals": [why]}, 1)
    given = ({"rank": ranked} if rank is not None else {}) | ({"check": check} if check else {})
    if not given:
        why = f"nothing to set: give --rank, or write {INSTRUCTION_CHECK_FILE.as_posix()}"
        return emit({"refusals": [why]}, 1)

    def refuse(rows: list[dict]) -> str | None:
        state = next((s for s in instruction_state(rows, []) if s["id"] == ident), None)
        if state is None:
            return f"{ident} is no line in the supervisor ledger"
        return None if state["open"] else f"{ident} is closed"

    try:
        append_instruction(root, {"kind": "set", "id": ident, "by": "person", **given}, refuse)
    except ValueError as e:
        return emit({"refusals": [str(e)]}, 1)
    except OSError as e:
        return emit({"refusals": [f"the supervisor ledger couldn't take the set: {e}"]}, 1)
    if "check" in given:
        _remove_read(root, INSTRUCTION_CHECK_FILE)
    return emit({"set": ident, **given, "refusals": []})


@memo_call
def cmd_instruct_hook(root: Path) -> int:
    """`instruct --hook` (485 R12), the factory's `SessionStart` hook after a context summary:
    plain text, never JSON, for the session's context. In an agent's session
    (`AGENT_SESSION_ENV`) nothing. Else a line telling the session to read `orienting.md` again,
    by its path in the running plugin; then, inside git, the open lines in rank order, or that
    none is open, and any problem reading the ledger. Writes nothing, opens no lock, and exits 0
    whatever it meets."""
    if os.environ.get(AGENT_SESSION_ENV):
        return 0
    out = [f"After a context summary, read {(PROMPTS_DIR / 'orienting.md').as_posix()} again."]
    try:
        if _slot_dir(root) is not None:
            lines, problems = open_instructions(root)
            out.append("Your open instructions, ranked first:" if lines else
                       "No open instructions.")  # fmt: skip
            for line in lines:
                rank = f" #{line['rank']}" if line["rank"] is not None else ""
                out.append(f"- {line['id']}{rank}: {line['words']}")
            out += [f"- problem: {p}" for p in problems]
    except Exception as e:  # noqa: BLE001 - a hook never fails the session it starts
        out.append(f"- problem: couldn't read the supervisor ledger: {e}")
    with suppress(OSError, ValueError):
        print("\n".join(out))
    return 0


@memo_call
def cmd_instruct_close(root: Path, ident: str) -> int:
    """`instruct --close S<n>` (434 R5): append a `close` row, `why: said`, for an open line;
    refused, writing nothing, in an agent's session, or for an id with no line or one closed."""
    if why := _agent_refusal("instruct --close"):
        return emit({"refusals": [why]}, 1)

    def refuse(rows: list[dict]) -> str | None:
        state = next((s for s in instruction_state(rows, []) if s["id"] == ident), None)
        if state is None:
            return f"{ident} is no line in the supervisor ledger"
        return None if state["open"] else f"{ident} is closed already"

    try:
        append_instruction(root, {"kind": "close", "id": ident, "by": "person", "why": "said"},
                           refuse)  # fmt: skip
    except ValueError as e:
        return emit({"refusals": [str(e)]}, 1)
    except OSError as e:
        return emit({"refusals": [f"the supervisor ledger couldn't take the close: {e}"]}, 1)
    return emit({"closed": ident, "refusals": []})


@memo_call
def cmd_instruct_list(root: Path) -> int:
    """`instruct --list` (434 R7): every open line, as JSON, and any problem reading the ledger.
    Writes nothing and takes no lock."""
    lines, problems = open_instructions(root)
    return emit({"instructions": lines, "problems": problems})


@command(
    "instruct",
    "record the person's instruction about the queue, from .sdlc/reports/instruction.md",
    exclusive(
        arg("--close", metavar="S<n>", help="close an open line, as the person says"),
        arg("--list", action="store_true", help="print the open lines, writing nothing"),
        arg("--set", metavar="S<n>", help="re-rank a line, or give it new how-to-check words"),
        arg("--hook", action="store_true", help="after a context summary: point the session "
            "back to prompts/orienting.md and the open lines, writing nothing"),
    ),
    arg("--names", help="the change numbers or seed ids it names, comma-separated (optional)"),
    arg("--rank", help="1 at the top; with --set, `none` unranks it"),
)  # fmt: skip
def cli_instruct(root: Path, args) -> int:
    alone = args.list or args.close or args.hook
    if alone and (args.names is not None or args.rank is not None) or (
        args.set and args.names is not None
    ):  # fmt: skip
        why = "--names and --rank go with a new line; --set takes --rank alone"
        return emit({"refusals": [why]}, 1)
    if args.hook:
        return cmd_instruct_hook(root)
    if args.list:
        return cmd_instruct_list(root)
    if args.close:
        return cmd_instruct_close(root, args.close)
    if args.set:
        return cmd_instruct_set(root, args.set, args.rank)
    return cmd_instruct(root, args.names, args.rank)


@memo_call
def cmd_restart(root: Path, ident: str, words: str | None) -> int:
    """Send an escalated change back to the factory, once the person said yes: the checks `start`
    made (`restart_state()`), then `build/round-<R>.restart.md`, then `decision.md` renamed to
    `decision-<n>.md`, byte for byte, then `stage: build`. With `words`, the id of the person's
    `(person, restart)` line in `decisions.md`, named in the record. Writes only the change's
    folder, commits nothing, never writes over an archive; a rerun finishes a restart cut short."""
    folder, refusal = find_change(root, ident)
    if refusal:
        return emit({"refusals": [refusal]}, 1)
    intent = folder / "intent.md"
    meta = frontmatter(intent.read_text(encoding="utf-8"))
    tier = int(meta["tier"]) if meta.get("tier", "").isdigit() else None
    stage = meta.get("stage") or None
    if stage != "test" or tier not in (1, 2):
        why = f"restart takes a tier 1 or 2 change at stage: test; {folder.name} is tier {tier} "
        return emit({"refusals": [why + f"at stage: {stage}"]}, 1)
    restart, why = restart_state(folder)
    if why:
        return emit({"refusals": [why]}, 1)
    if words and read_restart_words(folder, words) is None:
        why = f"{words} isn't a `- [x] {words} (person, restart): …` line in decisions.md"
        return emit({"refusals": [why]}, 1)
    today = date.today().isoformat()
    text, unplaced = set_stage(intent.read_text(encoding="utf-8"), "build", today)
    if unplaced:
        return emit({"refusals": [f"intent.md has no {', '.join(unplaced)} line"]}, 1)
    archive = folder / restart["archive"]
    if not restart["under_way"]:
        if archive.exists():
            why = f"{restart['archive']} exists already: an archived decision is never written over"
            return emit({"refusals": [why]}, 1)
        record = folder / restart["record"]
        record.parent.mkdir(parents=True, exist_ok=True)
        body = f"RESTART: {restart['archive']}\n" + (f"WORDS: {words}\n" if words else "")
        record.write_text(body, encoding="utf-8", newline="\n")
        (folder / "decision.md").rename(archive)
    intent.write_text(text, encoding="utf-8", newline="\n")
    out = {"change": folder.name, "archive": restart["archive"], "round": restart["round"]}
    return emit(out | {"record": restart["record"], "words": words, "stage": "build"})


@command(
    "restart",
    "send an escalated change back for another build",
    arg("id"),
    arg("--words", help="the person's words in decisions.md (R1), if any"),
)
def cli_restart(root: Path, args) -> int:
    return cmd_restart(root, args.id, args.words)


# ---------------------------------------------------------------- the patch round (456)
#
# Another build round at `stage: test`, or on a change a train put back, opened only by the
# person's yes to the build skill's question (`start`'s `patch`, R9): the builder resumed on the
# answers the build doesn't follow (`unbuilt_answers()`), the landing's kept lines, a carried fix,
# or the person's words; the base branch's round check on its own paths; a review only when due
# (`patch_review_due()`); and a done or a stop record. `decision.md`, `spec.md` and the stage are
# never touched (R16), and no approver runs. Its steps are `patch-verdicts`' (`PATCH_STEPS`), each
# a row of the factory README's patch table, and autopilot takes none of them (R23).
PATCH_TASKS = ("patch", "patch-fix", "patch-review", "patch-mend")
PATCH_STEPS = ("build", "gate", "fix", "review", "mend", "done", "stop")
# The step `patch-verdicts` must name for each task to run.
PATCH_TASK_STEP = {"patch": "build", "patch-fix": "fix", "patch-review": "review",
                   "patch-mend": "mend"}  # fmt: skip
# The person's words for a patch round, written by the build skill after the yes (R10).
PATCH_WORDS_RE = re.compile(r"^- \[x\] (R\d+) \(person, patch\): (.+?)\s*$")
# A red patch gate goes back to the builder this many times; the next red stops the round (R12).
PATCH_FIXES = 2
PATCH_DONE, PATCH_STOP = "DONE", "STOP"
NO_PATCH_AUTOPILOT = "autopilot never runs a patch round: it is the person's, behind their yes"


def read_patch_words(folder: Path, ident: str) -> str | None:
    """The words of `ident` (`R3`) for a patch round: the person's `(person, patch)` line, or a
    carried fix's `(person, fix)` line (`landing.read_fix_words()`); None for neither."""
    path = folder / "decisions.md"
    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
        m = PATCH_WORDS_RE.match(line)
        if m and m.group(1) == ident:
            return m.group(2)
    return landing.read_fix_words(folder, ident)


def worktree_tree(root: Path) -> str | None:
    """The worktree as git would commit it with every change staged, untracked files included and
    ignored ones not: a tree object written through a temporary index, a copy of the real one so
    an unchanged file isn't hashed again, never the real index. Unreferenced, so `git gc` prunes
    it; it dirties no checkout and moves no ref (R10). None when git can't write it."""
    index = _git(root, "rev-parse", "--git-path", "index")
    if index is None:
        return None
    real = Path(index) if Path(index).is_absolute() else root / index
    with tempfile.TemporaryDirectory() as tmp:
        temp = Path(tmp) / "index"
        steps = [["add", "-A"], ["write-tree"]]
        if real.is_file():
            shutil.copyfile(real, temp)
        else:
            steps.insert(0, ["read-tree", "HEAD"])
        done = None
        for step in steps:
            _git_forget()
            try:
                done = subprocess.run(
                    ["git", "-C", str(root), *step], capture_output=True, encoding="utf-8",
                    env=git_env({"GIT_INDEX_FILE": str(temp)}),
                )  # fmt: skip
            except OSError:
                return None
            if done.returncode:
                return None
    return done.stdout.strip() or None if done else None


def _patch_diff(root: Path, base_tree: str) -> tuple[str | None, list[str] | None]:
    """The worktree's tree now (`worktree_tree()`) and the paths that differ from `base_tree`
    outside the change folders, or `(None, None)` when git can't say."""
    now = worktree_tree(root)
    if now is None:
        return None, None
    names = _git_z(root, "diff-tree", "-r", "--name-only", "-z", "--no-renames", base_tree, now)
    if names is None:
        return now, None
    work = work_rel(root) + "/"
    return now, sorted(p for p in names if not p.startswith(work))


def patch_build_id(root: Path, base_tree: str) -> str | None:
    """A patch round's build as its gate judges it (R12): a hash of its diff from `base_tree`
    outside the change folders, so its own records never make it a new build."""
    now = worktree_tree(root)
    if now is None:
        return None
    raw = _git(
        root, "diff-tree", "-r", "--no-renames", base_tree, now, "--", ".",
        f":(exclude){work_rel(root)}",
    )  # fmt: skip
    if raw is None:
        return None
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]


def patch_lines(root: Path, base_tree: str, now: str) -> int | None:
    """The lines a patch round added and removed outside the change folders (`--numstat`), or None
    when a binary file is among them, which counts as past any limit (R13), or git can't say."""
    out = _git(
        root, "diff-tree", "-r", "--numstat", "--no-renames", base_tree, now, "--", ".",
        f":(exclude){work_rel(root)}",
    )  # fmt: skip
    if out is None:
        return None
    total = 0
    for line in out.splitlines():
        added, _, rest = line.partition("\t")
        removed = rest.partition("\t")[0]
        if not (added.isdigit() and removed.isdigit()):
            return None
        total += int(added) + int(removed)
    return total


def _patch_cfg(root: Path) -> tuple[dict, list[str]]:
    """`[patch]`, the base branch's alone (R13): `review_lines`, a whole number, 0 for always."""
    table = _base_factory(root).get("patch", {})
    out = dict(DEFAULTS["patch"])
    if not isinstance(table, dict):
        return out, ["patch must be a table: review_lines"]
    warnings = [f"unknown key patch.{k}" for k in table if k not in out]
    lines = table.get("review_lines", out["review_lines"])
    if isinstance(lines, int) and not isinstance(lines, bool) and lines >= 0:
        out["review_lines"] = lines
    else:
        warnings.append("patch.review_lines must be a whole number, 0 for every round")
    return out, warnings


def patch_review_due(
    root: Path, cfg: dict, paths: list[str], lines: int | None
) -> tuple[bool, str]:
    """Whether a patch round's diff is reviewed (R13), and why: its `paths` match the base
    branch's `[review] sensitive`, or its `lines` (`patch_lines()`, None past any limit) exceed the
    base branch's `[patch] review_lines`, 0 meaning always. The change's own `factory.toml` is
    never read for it."""
    base = _base(root)
    hit = risk_paths(paths, _sensitive(root, base)) if base else []
    if hit:
        return True, f"it touches a sensitive path: {', '.join(hit)}"
    limit = cfg["patch"]["review_lines"]
    if limit == 0:
        return True, "the base branch's [patch] review_lines is 0: every patch round is reviewed"
    if lines is None:
        return True, "it changes a binary file, which counts as past [patch] review_lines"
    if lines > limit:
        return (
            True,
            f"it changes {lines} lines, past the base branch's [patch] review_lines {limit}",
        )
    return False, f"it changes {lines} lines and no sensitive path"


def patch_mended(folder: Path, k: int) -> set[str]:
    """The roles mended once in patch round `k`, from `runs/mended`'s `<role> patch-<k>` lines,
    which `mended()` and `reasked()` skip."""
    path = folder / MENDED
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    return {role for role, _, rnd in (ln.partition(" ") for ln in lines) if rnd == f"patch-{k}"}


def patch_fixes(folder: Path, k: int) -> int:
    """How many times patch round `k`'s builder was sent its red gate (`build/patch-<k>.fixes`)."""
    path = patch_path(folder, k, "fixes")
    return len(path.read_text(encoding="utf-8").split()) if path.is_file() else 0


def patch_reviews(folder: Path, k: int, roles: list[str]) -> dict[str, dict]:
    """Patch round `k`'s replies by role, each `{verdict, changes}` as `opening()` reads it, its
    verdict None when it reads none."""
    found = {}
    for role in roles:
        path = patch_path(folder, k, "reviews") / f"{role}.md"
        if not path.is_file():
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        hit = opening(lines, VERDICT_RE)
        changes = (
            [c.group(1) for c in map(CHANGE_RE.match, lines[hit[0] + 1 :]) if c] if hit else []
        )
        found[role] = {"verdict": hit[1].group(1) if hit else None, "changes": changes}
    return found


def patch_kept(root: Path, folder: Path, asks: dict[int, dict]) -> list[str]:
    """The kept lines a patch round is offered (R9), `<round>: <role>: <change>`: the newest
    landing round's kept lines (`landing.kept_at_landing()`) while no ask names that round, and
    the changes a stopped patch round's review asked for while no later ask names that round."""
    named = {kept["round"] for ask in asks.values() for kept in ask["kept"]}
    out = []
    seen = landing.kept_at_landing(folder)
    if seen and f"land-{seen['round']}" not in named:
        out += [f"land-{seen['round']}: {line}" for line in seen["lines"]]
    for k in sorted(asks, reverse=True):
        if not vouched(root, folder, patch_path(folder, k, "stop")):
            break
        if f"patch-{k}" in named:
            break
        reviews = patch_reviews(folder, k, list(REVIEWERS))
        asked = [f"patch-{k}: {role}: {c}" for role, r in reviews.items() for c in r["changes"]]
        if asked:
            out += asked
            break
    return out


def _unlanded_shipped(root: Path, folder: Path) -> bool:
    """Whether a change at `stage: shipped` is one a train put back: no `Close` commit for it on
    the base branch, and its landing commit (`landing._landing_commit()`) in its worktree."""
    base = _base(root)
    if base is None:
        return False
    closed = _git(root, "log", f"refs/heads/{base}", "--first-parent", "--format=%s",
                  f"--grep=^Close {folder.name}$")  # fmt: skip
    return not closed and landing._landing_commit(root, folder.name) is not None


def patch_offer(root: Path, folder: Path, stage: str | None) -> tuple[dict | None, str | None]:
    """The patch round `start --for build` offers (R9), or None and why not, writing nothing:
    `{round, answers, kept, carried, words_required, review, running}`. At `stage: test` for a READY
    always; for an ESCALATE only with answers the build doesn't follow, nothing open (no pending
    or assumed line, no current look) and no `## Reconsider the approach` but one whose line the
    person answered `RECONSIDER_KEEP` (465 R9), else None (a restart);
    at `stage: shipped` for a change a train put back (`_unlanded_shipped()`). `words_required`
    when there is nothing to build: no answer, no kept line and no carried fix. A round already
    running is offered again to resume, `running` true."""
    if stage == "shipped":
        if not _unlanded_shipped(root, folder):
            return None, f"{folder.name} is shipped and landed: there is nothing to patch"
    elif stage == "test":
        decision, problem = read_decision(folder)
        if problem or decision not in ("READY", "ESCALATE"):
            return None, None  # `restart_state()` says why
        if decision == "ESCALATE":
            ledger = read_ledger(folder)
            opened = [
                d for d in ledger if d["open"] and d["kind"] in ("blocking", "default", "look")
            ]
            text = (folder / "decision.md").read_text(encoding="utf-8")
            # The approach reconsidered stands in the way only until its line says to keep the
            # build (465 R9): any other answer is a restart.
            kept = any(
                is_reconsider(d["source"], d["kind"], d["text"]) and d["current"] and d["decided"]
                and d["answer"] == RECONSIDER_KEEP
                for d in ledger
            )  # fmt: skip
            reconsider = reconsider_section(text) is not None and not kept
            if opened or reconsider or not unbuilt_answers(root, folder):
                return None, None
    else:
        return None, None
    asks = patch_asks(root, folder)
    state = patch_state(root, folder)
    running = bool(state and state["state"] == "running")
    ledger = {d["id"]: d for d in read_ledger(folder)}
    answers = [{**u, "answer": ledger[u["id"]]["answer"]} for u in unbuilt_answers(root, folder)]
    carried = landing.carried_fix(root, folder)
    if carried:
        done = done_patches(root, folder)
        if any(carried["ask"] in asks[k]["directions"] for k in done if k in asks):
            carried = None
    kept = patch_kept(root, folder, asks)
    base = _base(root)
    sensitive = bool(base and risk_paths(_changed_paths(root, base), _sensitive(root, base)))
    rnd = state["round"] if running else max(patch_rounds(folder), default=0) + 1
    out = {
        "round": rnd, "answers": answers, "kept": kept, "carried": carried,
        "words_required": not (answers or kept or carried), "running": running,
        "review": {"sensitive": sensitive, "lines": _patch_cfg(root)[0]["review_lines"]},
    }  # fmt: skip
    return out, None


def patch_question(name: str, patch: dict, check: str | None) -> str:
    """The build skill's question for a patch round (R9), worded by the script."""
    if patch["running"]:
        return (f"Go on with patch round {patch['round']} on {name}, where its steps stopped? "
                "(yes / no)")  # fmt: skip
    built = [u["id"] for u in patch["answers"]]
    what = []
    if built:
        what.append(f"the answers {', '.join(built)}")
    if patch["kept"]:
        what.append(f"{len(patch['kept'])} kept change(s)")
    if patch["carried"]:
        what.append(f"the carried fix {patch['carried']['ask']}")
    builds = " and ".join(what) or "your words"
    gate = f"the base branch's round check ({check})" if check else "no gate"
    review = (
        "reviewed at full depth"
        if patch["review"]["sensitive"] or patch["review"]["lines"] == 0
        else f"reviewed only past {patch['review']['lines']} lines or on a sensitive path"
    )
    answers = "(yes, <words> / no)" if patch["words_required"] else "(yes / yes, <words> / no)"
    return (
        f"Patch {name} in patch round {patch['round']}: the builder, resumed, builds {builds}, "
        f"{gate} gates it (up to {PATCH_FIXES} fixes), {review}, the decision and the stage "
        f"stand, all left uncommitted? {answers}"
    )


def patch_preview(name: str, patch: dict, check: str | None) -> str:
    """What a patch round's yes approves, for the question's preview."""
    lines = [f"Patch round {patch['round']} on {name}", ""]
    if patch["running"]:
        lines += ["Resumes the round where its steps stopped.", ""]
    lines.append("Answers the build doesn't follow:")
    lines += [f"  {u['id']} ({u['source']}): {u['question']} → {u['answer']}"
              for u in patch["answers"]] or ["  none"]  # fmt: skip
    lines.append("Kept changes:")
    lines += [f"  {k}" for k in patch["kept"]] or ["  none"]
    carried = patch["carried"]
    lines.append(f"Carried fix: {carried['ask']}: {carried['words']}" if carried else
                 "Carried fix: none")  # fmt: skip
    if patch["words_required"]:
        lines.append("Nothing to build: the yes needs your words, `yes, <words>`.")
    lines += [
        "",
        f"Gate: {check or 'none'}, on the round's own paths, up to {PATCH_FIXES} fixes",
        f"Review: full depth on a sensitive path or past {patch['review']['lines']} lines "
        "(0: always)",
        "Writes: code by the builder; build/patch-<k>.ask.md, .md, .gate.md, .fixes, "
        ".done.md or .stop.md, .snapshot; reviews/patch-<k>/ when reviewed",
        "Never: decision.md, spec.md, the stage, an approver",
    ]
    return "\n".join(lines)


@memo_call
def cmd_patch(root: Path, ident: str, words: str | None) -> int:
    """Open a patch round, once the person said yes (R10): `build/patch-<k>.ask.md`, vouched before
    it is written, naming each answer the build doesn't follow (`ANSWER:`), each kept line
    (`KEPT:`), the direction (`DIRECTION:`, the person's words `words` or a carried fix), the
    worktree's tree as the round opens (`BASE-TREE:`, `worktree_tree()`) and each untracked path
    outside the folder (`UNTRACKED:`). Writes nothing else. Refused, writing nothing, in an
    agent's session, under autopilot, while a round runs, and wherever `start` offers none."""
    if os.environ.get(AGENT_SESSION_ENV):
        why = f"a patch round is the person's, never an agent's: {AGENT_SESSION_ENV} is set"
        return emit({"refusals": [why]}, 1)
    if autopilot_running(root):
        return emit({"refusals": [NO_PATCH_AUTOPILOT]}, 1)
    folder, refusal = find_change(root, ident)
    if refusal:
        return emit({"refusals": [refusal]}, 1)
    meta = frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    patch, why = patch_offer(root, folder, meta.get("stage") or None)
    if patch is None:
        return emit({"refusals": [why or f"start offers no patch round on {folder.name}"]}, 1)
    if patch["running"]:
        why = f"patch round {patch['round']} is running: go on with patch-verdicts"
        return emit({"refusals": [why]}, 1)
    if words and read_patch_words(folder, words) is None:
        why = f"{words} isn't a `- [x] {words} (person, patch): …` line in decisions.md"
        return emit({"refusals": [why]}, 1)
    if patch["words_required"] and not words:
        why = "there is nothing to build: the round needs the person's words (--words R<n>)"
        return emit({"refusals": [why]}, 1)
    tree = worktree_tree(root)
    if tree is None:
        return emit({"refusals": ["git couldn't write the worktree's tree"]}, 1)
    untracked = _git_z(root, "ls-files", "-z", "--others", "--exclude-standard") or []
    work = work_rel(root) + "/"
    directions = [d for d in (words, (patch["carried"] or {}).get("ask")) if d]
    lines = [f"ANSWER: {u['id']}" for u in patch["answers"]]
    lines += [f"KEPT: {k}" for k in patch["kept"]]
    lines += [f"DIRECTION: {d}" for d in dict.fromkeys(directions)]
    lines.append(f"BASE-TREE: {tree}")
    lines += [f"UNTRACKED: {p}" for p in sorted(untracked) if not p.startswith(work)]
    text = "\n".join(lines) + "\n"
    path = patch_path(folder, patch["round"], "ask")
    try:
        _vouch(root, folder, path, text)
    except OSError as e:
        return emit({"refusals": [f"couldn't vouch for the ask record, so wrote nothing: {e}"]}, 1)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    out = {"change": folder.name, "round": patch["round"], "to": path.relative_to(root).as_posix()}
    out.update(answers=[u["id"] for u in patch["answers"]], kept=patch["kept"],
               directions=list(dict.fromkeys(directions)))  # fmt: skip
    return emit(out)


@command(
    "patch",
    "open a patch round on a change at stage test, after the person's yes",
    arg("id"),
    arg("--words", help="the person's words in decisions.md (R1), if any"),
)
def cli_patch(root: Path, args) -> int:
    return cmd_patch(root, args.id, args.words)


def patch_verdicts(root: Path, folder: Path, cfg: dict) -> dict:
    """A patch round's next step (R14), one of `PATCH_STEPS`, from its records alone: `build` with
    no report; `mend` once (`patch_mended()`) for a report whose evidence fails, or a reviewer's
    reply with no verdict or failing evidence; `gate` while no attempt judges the build as it
    stands; `fix` after a red attempt, at most `PATCH_FIXES` times; `review` while a due review
    (`patch_review_due()`) lacks a reviewer at the run's full depth; `done` once the report reads,
    the gate's newest attempt is a vouched PASS on this build and every due reviewer passed; else
    `stop`, with `why`: an agent's edit of `decisions.md` or `spec.md` (`edit_problems()`), an
    unvouched record, a reply still unread after its mend, a third red gate, or a review that asked
    for changes, which the next round is offered as kept. A round already ended reads as its
    record. Writes nothing."""
    out: dict = {"change": folder.name, "round": None, "next": None, "why": None,
                 "problems": [], "missing": [], "mend": [], "review": None,
                 "recorded": False}  # fmt: skip
    state = patch_state(root, folder)
    if state is None:
        num = folder.name.split("-")[0]
        return {**out, "next": "stop", "why": f"no patch round is open: /sdlc-factory:build {num}"}
    k = out["round"] = state["round"]
    if state["state"] != "running":
        nxt = "done" if state["state"] == "done" else "stop"
        return {**out, "next": nxt, "why": state["why"], "recorded": True}

    def stop(why: str, problems: list[str] = ()) -> dict:
        return {**out, "next": "stop", "why": why, "problems": list(problems) or [why]}

    ask = patch_asks(root, folder)[k]
    if edits := edit_problems(root, folder):
        return stop(edits[0], edits)
    report = patch_path(folder, k, "report")
    if not report.is_file():
        return {**out, "next": "build"}
    mended_ = patch_mended(folder, k)
    if problems := evidence.evidence_problems(root, folder, report, "builder"):
        if "builder" in mended_:
            return stop(f"the builder's report still fails its evidence after its mend: "
                        f"{problems[0]}", problems)  # fmt: skip
        return {**out, "next": "mend", "mend": ["builder"], "problems": problems}
    gate = patch_path(folder, k, "gate")
    if gate.is_file() and not vouched(root, folder, gate):
        return stop(f"{gate.relative_to(folder).as_posix()} isn't a record the script wrote")
    attempts = (read_gate_file(gate) or {"attempts": []})["attempts"]
    built = patch_build_id(root, ask["base"])
    last = attempts[-1] if attempts else None
    if last is None:
        return {**out, "next": "gate"}
    if last["verdict"] != "PASS":
        if patch_fixes(folder, k) >= len(attempts):
            return {**out, "next": "gate"}
        if len(attempts) > PATCH_FIXES:
            return stop(f"the gate was red {len(attempts)} times")
        return {**out, "next": "fix"}
    if last["build"] != built:
        return {**out, "next": "gate"}
    now, paths = _patch_diff(root, ask["base"])
    if paths is None:
        return stop("git couldn't read the patch round's diff")
    due, why = patch_review_due(root, cfg, paths, patch_lines(root, ask["base"], now))
    out["review"] = {"due": due, "why": why}
    if due:
        roles = list(cfg["reviewers"])
        where = patch_path(folder, k, "reviews")
        missing = [r for r in roles if not (where / f"{r}.md").is_file()]
        if missing:
            return {**out, "next": "review", "missing": missing}
        unread, problems = [], []
        for role in roles:
            reply = where / f"{role}.md"
            said = []
            if verdict_unread(reply):
                said = [f"{reply.relative_to(folder).as_posix()}: no verdict reads"]
            elif role in evidence.RUNS_THE_CHANGE:
                said = evidence.evidence_problems(root, folder, reply, role)
            if said:
                unread.append(role)
                problems += said
        if again := [r for r in unread if r in mended_]:
            return stop(f"the {', '.join(again)} reply still won't read after its mend", problems)
        if unread:
            return {**out, "next": "mend", "mend": unread, "problems": problems}
        reviews = patch_reviews(folder, k, roles)
        asked = sum(len(r["changes"]) for r in reviews.values() if r["verdict"] == "CHANGES")
        if asked:
            num = folder.name.split("-")[0]
            return stop(f"the review asked for {asked} change(s): /sdlc-factory:build {num} "
                        "offers them in the next patch round")  # fmt: skip
    return {**out, "next": "done"}


def _record_patch_end(root: Path, folder: Path, out: dict) -> str | None:
    """`patch-verdicts --record`'s writes (R14), each vouched before it is written: on `done`, the
    round's snapshot (`build/patch-<k>.snapshot`, `_landing_hashes()`, a build round's shape) and
    `build/patch-<k>.done.md` saying whether it was reviewed; on `stop`,
    `build/patch-<k>.stop.md` with its `WHY:`. Why not, or None."""
    k = out["round"]
    base = _base(root)
    if out["next"] == "done":
        if base is None:
            return "no base branch: set [git] base in .sdlc/config.toml"
        snap = "".join(f"{d}  {p}\n" for p, d in _landing_hashes(root, base).items())
        reviewed = "yes" if (out["review"] or {}).get("due") else "no"
        done = f"{PATCH_DONE}\nREVIEWED: {reviewed}\n"
        writes = [(patch_path(folder, k, "snapshot"), snap), (patch_path(folder, k, "done"), done)]
    else:
        why = " ".join((out["why"] or "stopped").split())
        writes = [(patch_path(folder, k, "stop"), f"{PATCH_STOP}\nWHY: {why}\n")]
    for path, text in writes:
        try:
            _vouch(root, folder, path, text)
        except OSError as e:
            return f"couldn't vouch for {path.relative_to(folder).as_posix()}: {e}"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    return None


@memo_call
def cmd_patch_verdicts(root: Path, ident: str, record: bool) -> int:
    """Print the patch round's next step (`patch_verdicts()`); with `record`, write its end on
    `done` or `stop` (`_record_patch_end()`), never under autopilot (R23)."""
    folder, refusal = find_change(root, ident)
    if refusal:
        return emit({"refusals": [refusal]}, 1)
    if record and autopilot_running(root):
        return emit({"refusals": [NO_PATCH_AUTOPILOT]}, 1)
    cfg, _ = load_config(root)
    out = patch_verdicts(root, folder, cfg)
    if record and out["next"] in ("done", "stop") and not out["recorded"] and out["round"]:
        if why := _record_patch_end(root, folder, out):
            return emit({**out, "refusals": [why]}, 1)
        out["recorded"] = True
    return emit(out)


@command(
    "patch-verdicts",
    "name a patch round's next step",
    arg("id"),
    arg("--record", action="store_true", help="write its done or stop record"),
)
def cli_patch_verdicts(root: Path, args) -> int:
    return cmd_patch_verdicts(root, args.id, args.record)


def _patch_task(root: Path, folder: Path, task: str, role: str) -> tuple[str, Path, bool] | str:
    """A patch round's prompts (R11), each only at the step `patch-verdicts` names: the builder
    resumed on the round's answers, kept lines and direction (`patch`), on its red gate
    (`patch-fix`, added to its report), a reviewer of the run's full depth reading the round's diff
    against its `BASE-TREE` (`patch-review`), and one mend of a reply (`patch-mend`)."""
    cfg, _ = load_config(root)
    v = patch_verdicts(root, folder, cfg)
    step = PATCH_TASK_STEP[task]
    if v["next"] != step or v["recorded"]:
        return f"patch-verdicts says {v['next']!r}, not {step!r}"
    if task == "patch-review" and role not in v["missing"]:
        return f"patch-verdicts names no review by {role}: {', '.join(v['missing'])}"
    if task == "patch-mend" and role not in v["mend"]:
        return f"patch-verdicts names no mend for {role}: {', '.join(v['mend'])}"
    k = v["round"]
    ask = patch_asks(root, folder)[k]
    rel = folder.relative_to(root).as_posix()
    head = prompt_part("common", "head", rel=rel, root=root) + " "
    report = patch_path(folder, k, "report")
    where = patch_path(folder, k, "reviews")
    if task == "patch":
        ledger = {d["id"]: d for d in read_ledger(folder)}
        told = [head + prompt_part("patch", "main", round=k, rel=rel)]
        if ask["answers"]:
            answers = "".join(
                f"\n{i}: {ledger[i]['text']} → {ledger[i]['answer']}"
                for i in ask["answers"]
                if i in ledger
            )
            told.append(prompt_part("patch", "answers", answers=answers + "\n"))
        if ask["kept"]:
            kept = "".join(f"\n{c['round']}: {c['role']}: {c['change']}" for c in ask["kept"])
            told.append(prompt_part("patch", "kept", kept=kept + "\n"))
        for d in ask["directions"]:
            if (words := read_patch_words(folder, d)) is not None:
                told.append(prompt_part("patch", "direction", id=d, words=words))
        prompt = " ".join(told)
        if versions := approved_versions(folder):
            prompt += "\n\n" + prompt_part("common", "versions", versions=versions)
        return f"{prompt}\n\n{check_line(folder)}", report, False
    if task == "patch-fix":
        told = prompt_part("patch", "fix", round=k, rel=rel)
        return f"{told}\n\n{check_line(folder)}", report, True
    if task == "patch-review":
        _, paths = _patch_diff(root, ask["base"])
        listed = ", ".join(paths or []) or "none"
        told = prompt_part("patch-review", "main", round=k, base=ask["base"], paths=listed)
        return head + told, where / f"{role}.md", False
    reply = report if role == "builder" else where / f"{role}.md"
    told = (
        reviewer_told(v["problems"], folder, reply)
        if role != "builder"
        else evidence_mend(v["problems"], reply.relative_to(folder).as_posix())
    )
    return told, reply, False


# ---------------------------------------------------------------- the agents, as sessions
#
# The supervisor starts each agent as a headless session of its own in the change's worktree, in
# the background, so it stays free while one runs and can take another change. `agent` is the one
# place this script runs `claude`: it composes the prompt from the loop's state, picks the model
# and the session, files the reply where the build's rules say, and records the session's id in
# `runs/<agent>.sessions`, which is how measuring tells an agent's session from the person's.

AGENT_TIMEOUT = 3 * 3600
# Each agent run's figures, one JSON object a line, beside the `.sessions` files measuring reads.
COSTS = Path("runs") / "costs.jsonl"
# What each row of `COSTS` was for (`purpose_of()`), fixed when it is written; the parts of a run's
# spend that bought nothing (`WASTE`), which `ejected` and `dropped` join when the retrospective
# reads what later became of the change; the steps whose second run in a round is a `rerun`; and
# the record an ejection or a train's stop leaves in each change it put back, a JSON object a line.
# `sdlc`'s `factory_records.py` keeps copies, pinned by a test.
PURPOSES = ("spec", "build", "rework", "gate-fix", "mend", "rerun", "land")
WASTE = ("rework", "gate-fix", "mend", "rerun", "ejected", "dropped")
RERUNNABLE = (
    "build", "rework", "review", "arbitrate", "approve", "mend", "land-review", "land-arbitrate",
    "land-mend",
)  # fmt: skip
EJECTIONS = Path("runs") / "ejections.jsonl"
# A train change's place in its train and every gate it took part in (`landing.train_record()`),
# each `GATE: <prefix> <verdict> <commit> <file>`; and the acceptance checks a landing ran
# (`cmd_accept()`), in the gate file's shape. `sdlc`'s `factory_records.py` keeps copies, pinned.
LAND_TRAIN = Path("runs") / "land-train.md"
TRAIN_GATE_RE = re.compile(r"^GATE: (\d+) (PASS|FAIL) ([0-9a-f]+) (\S+)\s*$")
LAND_ACCEPT = Path("build") / "land-accept.md"
# A stopped run's record, written and removed only by `verdicts --record`, read by the board and
# `sdlc.py status` (each with its own copies of these, pinned by tests), never by the loop.
STOPPED_RE = re.compile(r"^STOPPED: (mend|rerun|ship|parked|reask|hand)\s*$")
NEXT_RE = re.compile(r"^NEXT: (.+?)\s*$")
PROBLEM_RE = re.compile(r"^- PROBLEM: (.+?)\s*$")
# The step the supervisor's last reading named, and since when: written on every reading by
# `verdicts --record`, and as a `mend` by `agent --task mend` (`_record_mend()`), read by the
# board (with its own copies of these, pinned by a test), never by the loop. `SINCE:` holds while
# `STEP:` and `ROUND:` do; `AFTER:` is the step a pause held.
STEP = Path("runs") / "step.md"
STEP_RE = re.compile(r"^STEP: ([a-z]+)\s*$")
# A run stopped early (`early_stop()`): each `- STUCK:` line a change kept two rounds running;
# its `- UNTESTABLE:` lines read with `UNTESTABLE_RE`, the builder report's own shape.
STUCK_RE = re.compile(r"^- STUCK: (.+?)\s*$")
ROUND_RE = re.compile(r"^ROUND: ?(\d*)\s*$")
LIMIT_RE = re.compile(r"^LIMIT: ?(\d*)\s*$")
REVIEWERS_RE = re.compile(r"^REVIEWERS: ?(.*?)\s*$")
# The depth the reading reviews at (`depth()`), from 175 on: a run never lightens, so its last
# record's is its deepest; a record without the line has none, never `light`.
DEPTH_RE = re.compile(r"^DEPTH: (full|light)\s*$")
SINCE_RE = re.compile(r"^SINCE: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s*$")
AFTER_RE = re.compile(r"^AFTER: ([a-z]+)\s*$")
# The role a `mend` step answers for (`_record_mend()`), written only on that step.
ROLE_RE = re.compile(r"^ROLE: ([a-z-]+)\s*$")
# The step a landing is at, and since when: written by each landing command as it starts the step
# (`_record_land()`), read by the board (with its own copies, pinned by a test), never by the
# landing. `ROUND:` is the landing round, `MOVES:` the base branch's moves followed so far,
# `LIMIT:` its `[land] moves`; a `stop` names the step it stopped after (`AFTER:`) and why
# (`- PROBLEM:` lines). Beside `runs/step.md`, whose shape stays the build's.
LAND_STEP = Path("runs") / "land-step.md"
MOVES_RE = re.compile(r"^MOVES: ?(\d*)\s*$")
# The change's place in a landing train, `TRAIN: <k> of <n>`, on a record of a change a train names.
TRAIN_RE = re.compile(r"^TRAIN: (\d+) of (\d+)\s*$")
# What a change in a train waits on, `WAITS: stack on <change>` or `WAITS: close after <change>`,
# on its `wait` record: the live change before it.
WAITS_RE = re.compile(r"^WAITS: (.+?)\s*$")
# Each landing step's time, a row as the next step replaces it (`_record_land()`), amended into the
# change's commit with the rest of its records: what the board's typical landing times read.
LAND_TIMES = Path("runs") / "land-times.jsonl"
# What a change waited on before it was ready that close splits its `ready_wait` by (308): a row
# `{"cause": "checks", "since", "until"}` for each run of its acceptance checks by `precheck`,
# committed with the change. And every train's span, in the git common dir beside `TRAIN_STATE`:
# `{"began"}` as `train --begin` starts one, `{"began", "ended"}` as it ends (`done` or `--stop`).
# `sdlc`'s `factory_records.py` keeps copies of both names, pinned.
READY_WAITS = Path("runs") / "ready-waits.jsonl"
TRAIN_LOG = "sdlc-factory-trains.jsonl"
# The line a `precheck` attempt carries in `build/land-accept.md` under its `Build:`, so the
# retrospective's count of the landing's accept stops leaves it out: it stopped nobody.
PRECHECK_BY = "By: precheck"
# The lines an attempt `accept` ran unasked carries there, for the same count (316): the train
# loop's, on a change as stacked (`landing.RUN_STEPS`), and autopilot's, before its train
# (`autopilot.land_batch()`). A person's run, at the landing or behind a train's `accept` stop,
# carries no `By:` line, and is the only stop counted.
TRAIN_BY = "By: train"
AUTOPILOT_BY = "By: autopilot"
# The steps a landing records: `checks` and `cases` (its acceptance checks and skills' cases,
# before its commit; after a rebase the checks run inside the gate's step), `ship` (its commit),
# `rebase` (a landing again), `stack` (the train stacking it), `wait` (a train's change waiting its
# turn), `resolve` (an agent on a conflict), `gate`, `build` (the slow gate, `gate --land --build`),
# `recheck` (the acceptance checks again, after the commit), `review`, `mend`, `arbitrate`, `close`,
# `eject` (the train put it back, a stop with its reason) and `stop`. In a train, the changes under
# the one gated or built record its `gate` or `build` too (`landing.train_gating()`, 470).
LAND_STEPS = (
    "checks", "cases", "ship", "rebase", "stack", "wait", "resolve", "gate", "build", "recheck",
    "review", "mend", "arbitrate", "close", "eject",
)  # fmt: skip
# The landing tasks `agent` runs, and the step each records as it starts: the approver judging a
# changed `checks.md` is the checks' own step after the commit, `recheck`.
LAND_TASK_STEP = {
    "resolve": "resolve", "train-resolve": "resolve", "land-review": "review",
    "land-arbitrate": "arbitrate", "land-mend": "mend", "land-checks": "recheck",
    "land-reask": "mend",
}  # fmt: skip
# The steps that pause a run for the person, each recorded with `AFTER:`, the step it paused at: a
# decision to answer, a move or an amendment of the spec, and an upgrade with the spec it owes. The
# board keeps a copy, pinned.
PAUSES = ("decide", "move", "amend", "upgrade", "spec")
# What moves a stopped run on, by its way: the record's `NEXT:` line, the command and a few words,
# so it reads in two lines of a card at phone width (the board's `next:`, `status`'s `→` line).
WAYS = {
    "ship": "read the commit, then /sdlc:ship {id}",
    "mend": "rerun /sdlc-factory:build {id}, or /sdlc:ship {id}",
    "rerun": "fix its cause, then /sdlc-factory:build {id}, or /sdlc:ship {id}",
    "parked": "free {resource} (held by {holder}), then /sdlc-factory:build {id}",
    "reask": "rerun /sdlc-factory:build {id} to ask afresh, once, or /sdlc:ship {id}",
    "hand": "ship it by hand: /sdlc:ship {id}",
}
# The longer sentence under it, in the record's body, which the board's drawer shows. No reader
# parses it: it matches none of `STOPPED_RE`, `NEXT_RE` or `PROBLEM_RE`.
WAYS_WHY = {
    "ship": "An agent committed, which no agent may: read the commit, then ship it by hand with"
    " /sdlc:ship {id}.",
    "mend": (
        "A reply lacked its ## Evidence, held answers that disagree, or no answer line the script"
        " reads. Rerunning"
        " /sdlc-factory:build {id} asks an agent again, once, for the reply in its shape; if that"
        " reply still lacks it, a rerun can ask it once more in a fresh session, or ship it by hand"
        " with /sdlc:ship {id}."
    ),
    "reask": (
        "A reply still won't read after the agent was asked again, and a rerun alone would read the"
        " same reply. Rerunning /sdlc-factory:build {id} asks that agent once more, in a fresh"
        " session (a paid run, behind its question), and writes its reply over the old one; or ship"
        " it by hand with /sdlc:ship {id}."
    ),
    "hand": (
        "A reply still won't read after the agent was asked again and then asked afresh, so no"
        " rerun can change it. Ship it by hand with /sdlc:ship {id}, which reviews the change"
        " afresh."
    ),
    "rerun": (
        "Fix the cause the problems below name, then rerun /sdlc-factory:build {id}, or ship it by"
        " hand with /sdlc:ship {id}."
    ),
    "parked": (
        "The host's check kept answering busy until the park's deadline: {resource} is held by"
        " {holder}. Free it, or wait for its holder to, then rerun /sdlc-factory:build {id}, which"
        " clears the expired park after its yes and gates the build again."
    ),
}
# Every step `verdicts` can name (222 R17), each a row of the factory README's *The loop's states*
# table with what moves it on and what bounds it: `tests/test_factory_park.py` reads every value
# `run_state.py` gives `out["next"]` and holds it to this list and the table.
STEPS = (
    "build", "gate", "fix", "review", "arbitrate", "rework", "approve", "decide", "move",
    "amend", "upgrade", "spec", "parked", "direct", "precheck", "handback", "done", "stop",
)  # fmt: skip
# What the supervisor owes a change, and since when (435 R2): written by each command in
# `OWED_WRITERS` (and `verdicts --record`) as it ends on a change at `stage: build`, from a fresh
# `loop_state()` reading with no `--head` (`_record_owed()`), never by the loop's own reading and
# never read back by it (R4): advisory, so never vouched. `NEXT:` is the step (`mend` for a stop
# whose way is `mend`), `OWED:` whose it is (`owed_by()`), `BY:` the command that wrote it, `AT:`
# when. `sweep` and `sdlc.py`'s status and board read it (`factory_records.py`'s copies, pinned).
OWED = Path("runs") / "owed.md"
OWED_RE = re.compile(r"^OWED: (supervisor|person|wait)\s*$")
OWED_BY_RE = re.compile(r"^BY: (.+?)\s*$")
OWED_AT_RE = re.compile(r"^AT: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s*$")
OWED_WRITERS = (
    "agent", "gate", "check", "precheck", "tell", "move", "amend", "upgrade", "restart", "park",
)  # fmt: skip
# Minutes a step the supervisor owes may sit with nothing running before `sweep`, `status` and
# the board call the change stalled (R5): fixed, as `sdlc.py`'s `QUIET_HOURS` is.
STALL_MINUTES = 10
# The steps the person takes, and those that wait on the clock or are done: every other is the
# supervisor's (R3).
PERSON_STEPS = ("decide",)
WAIT_STEPS = ("parked", "done")
# The run's own token counts, as `runs/costs.jsonl` names them, from the result's `usage`.
USAGE_FIELDS = {
    "in": "input_tokens", "out": "output_tokens",
    "cache_create": "cache_creation_input_tokens", "cache_read": "cache_read_input_tokens",
}  # fmt: skip
TASKS = (
    "spec", "build", "fix", "review", "arbitrate", "rework", "decided", "direct", "mend", "approve",
    "resolve", "train-resolve", "land-review", "land-arbitrate", "land-mend",
    "land-checks", "reask", "land-reask", "patch", "patch-fix", "patch-review", "patch-mend",
)  # fmt: skip
# The role each task runs as; `review`, `mend` and `land-review` are told theirs.
TASK_ROLE = {
    "spec": "spec-writer", "build": "builder", "fix": "builder", "arbitrate": "arbiter",
    "rework": "builder", "decided": "builder", "direct": "builder", "approve": "approver",
    "resolve": "builder",
    "train-resolve": "resolver", "land-arbitrate": "arbiter",
    "land-checks": "approver", "patch": "builder", "patch-fix": "builder",
}  # fmt: skip
# Each task's purpose, but those `purpose_of()` reads from the round (`ROUND_PURPOSE`).
TASK_PURPOSE = {
    "spec": "spec", "approve": "build", "rework": "rework", "fix": "gate-fix", "mend": "mend",
    "land-mend": "mend", "resolve": "land", "train-resolve": "land",
    "land-review": "land", "land-arbitrate": "land", "land-checks": "land",
    "reask": "rerun", "land-reask": "rerun",
    # A patch round's (456 R11): the purposes a build's rework, fix and mend already have.
    "patch": "rework", "patch-fix": "gate-fix", "patch-review": "rework", "patch-mend": "mend",
}  # fmt: skip
# The tasks that are the build in the run's first round and rework after it.
ROUND_PURPOSE = ("build", "review", "arbitrate", "decided", "direct")
# The landing's tasks: the builder resolving a rebase's conflicts, the resolver resolving a
# train's, the review of the change as it now stands on the base branch, and the mend and the
# reask of a landing reply `land-verdicts` names. Never steps of the build's loop, so `verdicts`
# names none.
LAND_TASKS = (
    "resolve", "train-resolve", "land-review", "land-arbitrate", "land-mend",
    "land-checks", "land-reask",
)  # fmt: skip
# The step `verdicts` must name for a task to run, so no step is taken out of turn.
TASK_STEP = {"build": "build", "fix": "fix", "review": "review", "arbitrate": "arbitrate",
             "rework": "rework", "approve": "approve", "direct": "direct"}  # fmt: skip
# What the builder resumes on when a task carries on its own session. Never `train-resolve`: the
# resolver is a session of its own, with every change in the train, not one change's builder.
RESUMES = ("fix", "rework", "decided", "direct", "mend", "resolve", "patch", "patch-fix")
# The mends `agent` has filed, `<role> <round>` a line: the record that holds each to once a round;
# and its reasks (264), `<role> <round> reask` (`<role> land-<n> reask` at landing), once a round
# too, which the mends' readers skip.
MENDED = Path("runs") / "mended"
REASK = "reask"
# Each mend's and reask's cause (290), its `runs/mended` line then the causes, `,`-joined in
# `MEND_CAUSE_NAMES` order: `builder 2 never-run,no-exit`. Written by `agent` alone, just before
# its `runs/mended` line, and read only by the retrospective (`factory_records.py`'s copy): no
# step of the run reads it. `mend_causes()` names each cause from the stop's problems.
MEND_CAUSES = Path("runs") / "mend-causes"
MEND_CAUSE_NAMES = (
    "no-evidence", "no-record", "read-cited", "never-run", "no-exit", "red-run", "part-run",
    "verdict-lines", "decision-lines", "uncarried-default", "no-reason", "arbiter-answers",
    "refused", "copied", "hook-refused", "change-lines", "unrun", "other",
)  # fmt: skip
# Each citation a mend's stop refused as never ran (490 R1), one JSON line each: `mend`, the mend's
# own `runs/mended` line; `reply`, the reply's path in the folder; `cited`, the citation, and
# `named`, the calls its refusal names, each as the evidence record writes it; and `shape`, one
# of `NEVER_RAN_SHAPES` (`evidence.never_ran_findings()`). Appended by `agent` alone, beside its
# `runs/mend-causes` line, never vouched or rewritten, and read only by the retrospective
# (`factory_records.py`'s copy): no step of the run reads it.
NEVER_RAN = Path("runs") / "never-ran.jsonl"
NEVER_RAN_SHAPES = ("inside", "pipe", "chain", "cd", "alike", "unseen")
# The names a record from before the verifier became the arbiter holds, each read as the name it
# has now: a role (`costs.jsonl`'s `role`, `runs/<role>.sessions`, `runs/mended`), a build step
# (`STEP:`) or a landing step. It reads history, so it stays for good, and only readers apply it;
# never to `verified.md`, a reviewer's role or `[models]`. `sdlc`'s `factory_records.py` keeps a
# copy, pinned by a test.
RENAMED = {"verifier": "arbiter", "verify": "arbitrate", "land-verify": "land-arbitrate"}
# Every prompt an agent is sent is text in the plugin's own `prompts/<file>.md` (`PROMPTS_DIR`),
# never a host's: a `# ` title, a `>` note, then one `## <part>` section per piece of text, its
# placeholders `string.Template`'s (`${name}`, `$$` a literal `$`), so a filled value is never read
# as one. The script picks the parts a prompt needs, as its `if`s always did, and joins them. This
# table is what each file must hold: its parts, and exactly the placeholders the script fills in
# each; `_prompt_file()` refuses a file that differs, before any session starts.
PROMPT_PARTS: dict[str, dict[str, frozenset[str]]] = {
    name: {key: frozenset(names.split()) for key, names in parts.items()}
    for name, parts in {
        "common": {"head": "rel root", "check": "script ident", "land-diff": "fork base",
                   "direction": "ids words",
                   "weigh": "ids", "weigh-no-confirm": "ids why", "weigh-bare": "ids",
                   "versions": "versions"},
        "spec": {"draft": "", "upgraded": "round decision question answer before",
                 "revise": "words", "recheck": "", "autopilot": "policy", "seed": "",
                 "nits": "nits", "notes": "path"},
        "build": {"first": "", "restart": "before rel archive round", "restart-words": "words",
                  "upgraded": "decision answer round rel", "autopilot": "policy"},
        "fix": {"main": "round rel"},
        "review": {"main": "round", "upgraded": "decision", "reworked": "reworked kept settled",
                   "directed": "directions",
                   "raise-again": "", "handed": "handed", "earlier": "before nits",
                   "answered": "round before answers delta settled",
                   "versions": "mismatches"},
        "arbitrate": {"main": "round", "counts": "untouched repeats settled",
                      "directed": "directions"},
        "rework": {"main": "round rel verified", "handed": "", "docs": "paths"},
        "approve": {"main": "", "upgraded": "round decision", "stuck": "round before stuck",
                    "untestable": "untestable", "person": "person", "next-step": "reconsider",
                    "exhausted": "",
                    "undone": "", "irreversible": "base touched", "autopilot": "policy",
                    "directed": "directions"},
        "decided": {"main": "decided answer", "version": "decided version",
                    "reviews": "round rel", "again": "decided answer"},
        "mend": {"evidence": "problems", "verdict": "", "no-verdict": "", "no-change": "",
                 "unrun": "", "decision": "",
                 "no-decision": "", "confirm": "problems", "reason": "", "risk": "problems",
                 "arbitrate": "problems"},
        "reask": {"builder": "rel round"},
        "resolve": {"main": "files", "gone": "gone inbox"},
        "train-resolve": {"main": "count base change files",
                          "change": "name this title pre rel spec", "this": "",
                          "deleted": "path side commit base kept stage moved"},
        "land-review": {"main": "round what diff", "rebased": "base why", "resolved": "round",
                        "replayed": "", "clean": ""},
        "land-arbitrate": {"main": "round diff"},
        "land-checks": {"main": "approved current changed removed"},
        "patch": {"main": "round rel", "answers": "answers", "kept": "kept",
                  "direction": "id words", "fix": "round rel"},
        "patch-review": {"main": "round base paths"},
        "autopilot": {"wave": "brief", "intent": "brief seed template"},
    }.items()
}  # fmt: skip
# The prompts a session reads itself, never sent to an agent and never parsed into parts: the
# supervisor's own (485), which the build and land skills name and `instruct --hook` points back to
# after a context summary. A file of `PROMPTS_DIR` is one of these or a key of `PROMPT_PARTS`.
SESSION_PROMPTS = ("orienting",)
# The files each task's prompt reads beyond `common`: a mend reads a review's opening, a landing's
# mend the landing review's.
TASK_PROMPTS = {
    "land-mend": ("mend", "land-review"), "mend": ("mend", "review"), "direct": ("decided",),
    "reask": ("reask", "mend", "review", "approve", "arbitrate"),
    "land-reask": ("mend", "land-review", "land-arbitrate"),
    "patch": ("patch",), "patch-fix": ("patch",), "patch-review": ("patch-review",),
    "patch-mend": ("mend", "patch-review"),
    **{t: (t,) for t in ("spec", "build", "fix", "review", "arbitrate", "rework", "approve",
                         "decided", "resolve", "train-resolve", "land-review",
                         "land-arbitrate", "land-checks")},
    "wave": ("autopilot",), "intent": ("autopilot",),
}  # fmt: skip
# Autopilot's own tasks (216): judgments with no change of their own, run only in its run's
# children (`autopilot_running()`), each reply filed in the run's report folder, its cost too,
# never a change's, so no change's purposes count it. The planner picks the next wave of seeds;
# the intent-writer drafts one seed's intent. Both read and reply alone.
AUTOPILOT_TASKS = {"wave": "autopilot-planner", "intent": "intent-writer"}
AUTOPILOT_MODEL = "opus"
# The build's tasks that, under autopilot, are told to say a contract they'd break or relax (R20).
CONTRACT_TASKS = ("spec", "build", "approve")
PART_RE = re.compile(r"^## ([a-z][a-z0-9-]*)$")


def _prompt_file(name: str) -> dict[str, str] | str:
    """Prompt file `name`'s parts, each its lines under its `## <part>` heading with the blank
    lines around them dropped; or why it can't be sent: missing, a part missing or extra, a stray
    `$`, or a placeholder the script doesn't fill or a fill the part doesn't name
    (`PROMPT_PARTS`). Read on every call, never cached, from the plugin alone (`PROMPTS_DIR`);
    text mode reads a CRLF checkout as LF."""
    shown = f"prompts/{name}.md"
    declared = PROMPT_PARTS[name]
    try:
        text = (PROMPTS_DIR / f"{name}.md").read_text(encoding="utf-8")
    except OSError:
        return f"{shown} is missing from the factory plugin: reinstall sdlc-factory"
    found: dict[str, list[str]] = {}
    key = None
    for line in text.splitlines():
        if m := PART_RE.match(line):
            key = m.group(1)
            if key in found:
                return f"{shown}, part {key}: there twice"
            found[key] = []
        elif key is not None:
            found[key].append(line)
    for key in sorted(found.keys() - declared.keys()):
        return f"{shown}, part {key}: a part the script never sends"
    for key in sorted(declared.keys() - found.keys()):
        return f"{shown}, part {key}: missing, and the script sends it"
    parts = {}
    for key, lines in found.items():
        body = "\n".join(lines).strip("\n")
        template = Template(body)
        if not template.is_valid():
            return f"{shown}, part {key}: a $ that names no placeholder (write $$ for a $)"
        named = set(template.get_identifiers())
        if extra := sorted(named - declared[key]):
            shown_names = ", ".join(f"${{{n}}}" for n in extra)
            return f"{shown}, part {key}: names {shown_names}, which the script doesn't fill"
        if unnamed := sorted(declared[key] - named):
            shown_names = ", ".join(f"${{{n}}}" for n in unnamed)
            return f"{shown}, part {key}: never names {shown_names}, which the script fills"
        parts[key] = body
    return parts


def prompt_refusal(task: str) -> str | None:
    """Why `task`'s prompt can't be sent, from the first of its files that doesn't match what the
    script fills (`_prompt_file()`), even in a part this run wouldn't send; None when all do."""
    for name in (*TASK_PROMPTS.get(task, ()), "common"):
        parts = _prompt_file(name)
        if isinstance(parts, str):
            return parts
    return None


def prompt_part(name: str, key: str, /, **values: object) -> str:
    """Part `key` of prompt file `name`, its placeholders filled with `values`, each as it is: the
    filled text is never read for placeholders. `_task()` has refused a file that doesn't match
    before any part is asked for, so a mismatch here is the script's own bug. `name` and `key`
    are positional, so a placeholder may be called either."""
    parts = _prompt_file(name)
    if isinstance(parts, str):
        raise ValueError(parts)
    if values.keys() != PROMPT_PARTS[name][key]:
        raise ValueError(f"prompts/{name}.md, part {key}: filled with {sorted(values)}")
    return Template(parts[key]).substitute({k: str(v) for k, v in values.items()})


# The person's words for a revised spec draft, written to `decisions.md` before the run's gate:
# the only way free text reaches an agent session, never through a shell argument.
REVISION_RE = re.compile(r"^- \[x\] (R\d+) \(person, revise\): (.+?)\s*$")


def read_revision(folder: Path, ident: str) -> str | None:
    """The person's words for revision `ident` (`R1`) in `decisions.md`, or None."""
    path = folder / "decisions.md"
    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
        m = REVISION_RE.match(line)
        if m and m.group(1) == ident:
            return m.group(2)
    return None


# The person's direction for a running build (273 R1), written to `decisions.md` by the build
# skill from their own words, in the `R` id space `revise`, `restart` and `fix` share: never a
# ledger entry (`LEDGER_RE` reads `D` lines alone), and never on a command line.
DIRECTION_RE = re.compile(r"^- \[x\] (R\d+) \(person, direction\): (.+?)\s*$")


def read_directions(folder: Path) -> list[dict]:
    """The person's directions in `decisions.md`, in the file's order, each `{"id", "words"}`."""
    path = folder / "decisions.md"
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    return [{"id": m.group(1), "words": m.group(2)} for m in map(DIRECTION_RE.match, lines) if m]


# Where a spec-writer's reply is filed: the draft, cut from its questions, each whole.
SPEC_DRAFT = Path("runs") / "spec-draft.md"
SPEC_QUESTIONS = Path("runs") / "spec-questions.md"
# A fence's opening or closing line, as CommonMark reads one: its character and its length.
FENCE_MARK_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


def unfenced_lines(text: str) -> Iterator[str]:
    """Each line of `text` outside a fenced code block, as `split_draft()` reads a fence: it
    opens on three or more backticks or tildes, closes only on the same character, at least as
    long, with nothing after it, and one that never closes runs to the end (228 R8). The fence
    lines themselves are never yielded."""
    fence = None
    for line in text.splitlines():
        m = FENCE_MARK_RE.match(line)
        if fence:
            if (
                m
                and m.group(1)[0] == fence[0]
                and len(m.group(1)) >= len(fence)
                and not m.group(2).strip()
            ):
                fence = None
        elif m and not (m.group(1)[0] == "`" and "`" in m.group(2)):
            fence = m.group(1)
        else:
            yield line


def split_draft(reply: str) -> tuple[str | None, str, str | None]:
    """A spec-writer's reply as (preamble, draft, questions). The draft runs from the first bare
    `---` line, its frontmatter's opening, up to the last bare `---` after the frontmatter's
    closing that sits outside a fenced block; the questions are what follows that line. A fence
    closes only on its own character, at least as long, so a `---` inside one is the draft's text.
    With no such line the draft runs to the end and there are no questions; with no frontmatter
    at all, the whole reply is the draft. Text before the frontmatter is the preamble, never the
    draft's. Nothing is re-joined: the draft is the reply's own characters.

    A draft wrapped whole in a fence (the preamble's last line opens one) ends instead at the
    wrapper's closing line, the first one after the frontmatter that would close it and is
    followed, past blank lines, by a bare `---` or the reply's end; the questions follow that
    `---` (`_wrapped_end()`, 266). A wrapper never closed so is read as if there were none."""
    lines = reply.splitlines(keepends=True)
    bare = [i for i, line in enumerate(lines) if line.rstrip("\r\n") == "---"]
    if not bare:
        return None, reply, None
    start = bare[0]
    preamble = "".join(lines[:start]).strip() or None
    closing = next((i for i in bare if i > start), None)
    if closing is not None and (wrapped := _wrapped_end(lines, start, closing)):
        end, sep = wrapped
        questions = "".join(lines[sep + 1 :]) if sep is not None else None
        return preamble, "".join(lines[start:end]), questions
    cut, fence = None, None
    for i in range(closing + 1 if closing is not None else len(lines), len(lines)):
        text = lines[i].rstrip("\r\n")
        m = FENCE_MARK_RE.match(text)
        if fence:
            if (
                m
                and m.group(1)[0] == fence[0]
                and len(m.group(1)) >= len(fence)
                and not m.group(2).strip()
            ):
                fence = None
        elif m and not (m.group(1)[0] == "`" and "`" in m.group(2)):
            fence = m.group(1)
        elif text == "---":
            cut = i
    if cut is None:
        return preamble, "".join(lines[start:]), None
    return preamble, "".join(lines[start:cut]), "".join(lines[cut + 1 :])


def _wrapped_end(lines: list[str], start: int, closing: int) -> tuple[int, int | None] | None:
    """For a draft whose frontmatter opens at `start` inside a fence, the wrapper's closing line
    and the separator after it (None at the reply's end); None when the draft isn't wrapped, or
    its wrapper never closes. The closing line is the first after the frontmatter's `closing` of
    the wrapper's character, at least as long, with no info string, whose next non-blank line is
    a bare `---` or none: a `bash` block's own closing line inside the draft is followed by more
    draft, so it never ends the wrapper (246)."""
    before = [i for i in range(start) if lines[i].strip()]
    m = FENCE_MARK_RE.match(lines[before[-1]].rstrip("\r\n")) if before else None
    if not m:
        return None
    fence = m.group(1)
    for i in range(closing + 1, len(lines)):
        c = FENCE_MARK_RE.match(lines[i].rstrip("\r\n"))
        if not c or c.group(1)[0] != fence[0] or len(c.group(1)) < len(fence) or c.group(2).strip():
            continue
        after = next((j for j in range(i + 1, len(lines)) if lines[j].strip()), None)
        if after is None:
            return i, None
        if lines[after].rstrip("\r\n") == "---":
            return i, after
    return None


def mend_round(state: dict, role: str) -> int:
    """The round a mend for `role` answers for: the builder's report's, or the last review's."""
    if role == "builder":
        return state["built"]
    return state["rounds"][-1]["round"] if state.get("rounds") else 0


def mended(folder: Path) -> set[tuple[str, int]]:
    """(role, round) for each mend `agent` has filed, from `runs/mended`: each role is mended once
    a round, and a second reply that still needs one is a stop like any other. A role a record
    from before holds is read as its name now (`RENAMED`)."""
    path = folder / MENDED
    found = set()
    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
        role, _, rnd = line.partition(" ")
        if rnd.strip().isdigit():
            found.add((RENAMED.get(role, role), int(rnd)))
    return found


def reasked(folder: Path) -> set[tuple[str, int]]:
    """(role, round) for each reask `agent` has filed (264), from `runs/mended`'s
    `<role> <round> reask` lines, which `mended()` skips: a role is asked afresh once a round,
    after its mend, and a reply that still won't read is shipped by hand."""
    path = folder / MENDED
    found = set()
    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
        parts = line.split()
        if len(parts) == 3 and parts[1].isdigit() and parts[2] == REASK:
            found.add((RENAMED.get(parts[0], parts[0]), int(parts[1])))
    return found


# A reviewer's fresh review after a reply unrun by memory held outside the factory (468 R13),
# `<role> <round> outside` in `runs/mended`: once a role a round, never a mend nor a reask, which
# every reader of the file skips (`mended()`, `reasked()`, `factory_records.autonomy_counts()`).
OUTSIDE = "outside"


def outside_unrun(why: str | None) -> bool:
    """Whether an unrun reply's reason (`unrun_reply()`) carries `OUTSIDE_MARK` (468 R12)."""
    return bool(why) and why.endswith(f", {OUTSIDE_MARK}")


def outside_reruns(folder: Path) -> set[tuple[str, int]]:
    """(role, round) for each fresh review `agent` started after an outside-unrun reply (468 R13),
    from `runs/mended`'s `<role> <round> outside` lines."""
    path = folder / MENDED
    found = set()
    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
        parts = line.split()
        if len(parts) == 3 and parts[1].isdigit() and parts[2] == OUTSIDE:
            found.add((RENAMED.get(parts[0], parts[0]), int(parts[1])))
    return found


def _outside_rerun_due(root: Path, folder: Path, target: Path, role: str, rnd: int) -> bool:
    """Whether a `review` of `role` in round `rnd` is the one fresh review its outside-unrun
    reply at `target` is owed (468 R13): `runs/unrun` lists the reply with `OUTSIDE_MARK`, and
    `runs/mended` has no `<role> <rnd> outside` line yet."""
    rel = target.relative_to(folder).as_posix()
    why = unrun_replies(root, folder)[0].get(rel)
    return outside_unrun(why) and (role, rnd) not in outside_reruns(folder)


def _append_line(path: Path, line: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


def _drop_line(path: Path, line: str) -> None:
    """Remove the last `line` from `path`, every other line as it was."""
    with suppress(OSError):
        lines = path.read_text(encoding="utf-8").splitlines()
        if line in lines:
            del lines[len(lines) - 1 - lines[::-1].index(line)]
            path.write_text("".join(f"{x}\n" for x in lines), encoding="utf-8", newline="\n")


def verdict_mend(folder: Path, state: dict, role: str | None) -> bool:
    """Whether `mend` for `role` resumes that agent's own session to answer in its shape: a
    reviewer whose reply in the last round holds no verdict the script reads (`verdict_unread()`)
    or whose session couldn't run its commands (`unrun_told()`, 419, so it keeps what it read),
    the approver, or the arbiter. A behaviour check owing evidence runs afresh instead."""
    if role in ("approver", "arbiter"):
        return True
    rnd = state["rounds"][-1]["round"] if state.get("rounds") else 0
    reply = folder / "reviews" / f"round-{rnd}" / f"{role}.md"
    unrun = unrun_told(state.get("problems") or [], f"reviews/round-{rnd}/{role}.md")
    return bool(rnd) and role in REVIEWERS and (unrun or verdict_unread(reply))


def agent_name(role: str) -> str:
    """The agent definition a role runs as: `reviewer-<role>` for a reviewer."""
    return f"reviewer-{role}" if role in REVIEWERS else role


def _figures(results: list[dict]) -> dict | None:
    """A session's figures from its `result` events, numbers only, or None when they hold none.
    Each result's `usage`, `duration_ms` and `num_turns` are its own turn's, so they are summed;
    `total_cost_usd` is the session's total so far, the last result's, which on a `--resume`
    includes the runs before it, so `run_cost()` takes a session's last one. A field no result
    holds as a number is None."""

    def num(value: object) -> int | float | None:
        return value if isinstance(value, int | float) and not isinstance(value, bool) else None

    def total(values: list) -> int | float | None:
        found = [v for v in map(num, values) if v is not None]
        return sum(found) if found else None

    usages = [r["usage"] if isinstance(r.get("usage"), dict) else {} for r in results]
    figures = {
        "cost_usd": num(results[-1].get("total_cost_usd")) if results else None,
        "duration_ms": total([r.get("duration_ms") for r in results]),
        "turns": total([r.get("num_turns") for r in results]),
        **{key: total([u.get(field) for u in usages]) for key, field in USAGE_FIELDS.items()},
    }
    return figures if any(v is not None for v in figures.values()) else None


def _stream(stdout: str) -> tuple[list[str], list[dict]]:
    """A session's replies and its `result` events, in order, from `--output-format stream-json
    --verbose`: one JSON object a line, a line that isn't one skipped. A reply is an `assistant`
    event's text blocks joined, or a `result` event's `result` unless it repeats the reply
    before it. A background task's notice wakes a session after its reply, adding a reply and a
    result of its own (`tests/fixtures/stream-two-replies.jsonl`)."""
    replies: list[str] = []
    results: list[dict] = []
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if not isinstance(event, dict):
            continue
        text = None
        if event.get("type") == "assistant":
            message = event.get("message")
            content = message.get("content") if isinstance(message, dict) else None
            blocks = [
                b["text"]
                for b in (content if isinstance(content, list) else [])
                if isinstance(b, dict)
                and b.get("type") == "text"
                and isinstance(b.get("text"), str)
            ]
            text = "\n\n".join(blocks).strip()
        elif event.get("type") == "result":
            results.append(event)
            result = event.get("result")
            text = result.strip() if isinstance(result, str) else None
            if replies and text == replies[-1]:
                continue
        if text:
            replies.append(text)
    return replies, results


def _claude(
    argv: list[str], cwd: Path
) -> tuple[int, list[str], str | None, dict | None, list[dict] | None]:
    """Run one headless agent session and return its exit, its replies in order (`_stream()`),
    what went wrong, its figures (`_figures()`), a failed session's included, and the Bash calls
    it ran (`session_calls()`, None with no stream). A session fails on a non-zero exit, no
    `result` event, an error on the last one, or no reply with any text, and then returns no
    reply. Text mode in UTF-8 whatever the locale, no shell, nothing read from stdin.

    With per-command holds (`AGENT_HOLD["commands"]`, 363), the session holds nothing: it is
    started with `CLAUDE_CODE_SHELL_PREFIX` naming a wrapper of its own (`command_prefix()`), so
    each shell command it runs goes through `command-run`, and each Bash call takes an agent's
    weight for as long as it runs; its environment is `child_env()` with an agent's share, no
    `MACHINE_HELD`, and the Bash tool's timeouts raised by `COMMAND_WAIT` (`bash_timeouts()`); a
    call's own `timeout` is raised as much by a `PreToolUse` hook of its own, given in
    `--settings` (`command_timeout_hook()`, 374 R7). Once it ends, its stream is audited
    (`command_audit()`, R11), the note left in `AGENT_HOLD["note"]`, and its wrappers and log are
    removed. Under the fallback, its
    environment is `child_env()` with the share of the weight `agent_hold()` holds for it for
    its whole life (355 R11), so a builder's own runs leave room for the steps beside it, and
    that weight in `MACHINE_HELD` (R7), so a `check` it runs counts it. Either way `--by
    autopilot` and a train's in-loop steps stay the loops' alone, whatever a session runs with
    its `Bash`."""
    slots = load_config(cwd)[0]["machine"]["slots"]
    plan = AGENT_HOLD.get("commands")
    log = prefix = hook = None
    if plan is not None:
        key = uuid.uuid4().hex
        log = plan["where"] / COMMAND_LOG.format(key)
        prefix = plan["where"] / COMMAND_PREFIX.format(key)
        hook = plan["where"] / COMMAND_TIMEOUT_HOOK.format(key)
        timeouts = bash_timeouts()
        try:
            prefix.write_text(command_prefix(plan, log), encoding="utf-8", newline="\n")
            prefix.chmod(0o700)
            hook.write_text(command_timeout_hook(int(timeouts["BASH_MAX_TIMEOUT_MS"])),
                            encoding="utf-8", newline="\n")  # fmt: skip
            hook.chmod(0o700)
        except OSError as e:
            for made in (prefix, hook):
                with suppress(OSError):
                    made.unlink(missing_ok=True)
            return 127, [], f"the session's command wrapper couldn't be written: {e}", None, None
        argv = [*argv, "--settings", hook_settings(hook)]
        weight, told = 1, {SHELL_PREFIX_ENV: str(prefix), **timeouts}
    else:
        weight = AGENT_HOLD["weight"] or 1
        told = {MACHINE_HELD: str(weight)}
    told[AGENT_SESSION_ENV] = "1"
    done = None
    _git_forget()  # the session may commit, rebase or move a branch (385 R2)
    try:
        done = subprocess.run(
            argv, cwd=cwd, capture_output=True, encoding="utf-8", errors="replace",
            stdin=subprocess.DEVNULL, timeout=AGENT_TIMEOUT,
            env={**child_env(machine_share(weight, slots)), **told},
        )  # fmt: skip
    except subprocess.TimeoutExpired:
        return 124, [], f"the agent ran past {AGENT_TIMEOUT // 60} minutes", None, None
    except OSError as e:
        return 127, [], f"claude couldn't be run: {e}", None, None
    finally:
        if log is not None and prefix is not None:
            # A newer `claude`'s rule matching (425), then the audit's finding: one line.
            notes = (rules_told(plan["where"], plan["version"]), command_audit(plan, log, done))
            AGENT_HOLD["note"] = "; ".join(n for n in notes if n) or None
            with suppress(OSError):
                prefix.unlink(missing_ok=True)
            with suppress(OSError):
                hook.unlink(missing_ok=True)
    replies, results = _stream(done.stdout or "")
    figures = _figures(results)
    calls = evidence.session_calls(done.stdout or "")
    if done.returncode or not results or results[-1].get("is_error") or not replies:
        tail = (done.stderr or done.stdout or "").strip()[-500:]
        why = f"the agent session failed: {tail or 'no reply'}"
        return done.returncode or 1, [], why, figures, calls
    return 0, replies, None, figures, calls


# What this process's agent session holds in the machine's pool while `agent_hold()`'s block
# runs: `weight`, 0 outside it and with per-command holds; `commands`, the per-command plan
# (`command_slots()`), when its commands take the weight instead (363); and `note`, what the
# audit of its stream found (R11). What `_claude()` tells the session, and how it starts it.
AGENT_HOLD: dict = {"weight": 0}

# An agent session's commands, not the session, take its weight of the pool (363). A session
# `factory.py agent` starts is given `CLAUDE_CODE_SHELL_PREFIX` (D7), naming a wrapper of its own
# in the git common dir (`command_prefix()`), so Claude Code runs every shell command of the
# session through `command-run`: a Bash call's script holds an agent's weight for as long as it
# runs, and anything else the harness runs that way (a host's hook, an MCP server) runs as it
# would, holding nothing, as the session itself holds nothing. Where that can't be relied on
# (`command_slots()`), the session holds its weight for its whole life, as before.
# The Claude Code release whose prefix shape (one argument, the Bash tool's whole script) was
# seen working; an older `claude` keeps the whole-session hold.
COMMAND_SLOTS_FROM = (2, 1, 346)
# How Claude Code matches Bash permission rules with a prefix set (376), as a recorded capture
# shows (`tests/fixtures/shell-prefix/permissions.json`, `rules_finding()`): Bash permission
# rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346. So a
# host's `allow` rules leave holds per command; its `deny` and `ask` rules still fall back
# whatever the finding (D1), so a later `claude` that matched the wrapper could never unbind one,
# and so does a settings file whose rules can't be known (`rules_fall_back()`).
# `RULES_MATCH_FROM` is a lower bound, as `COMMAND_SLOTS_FROM` is: an older `claude` has no
# finding, and any Bash rule falls back.
RULES_MATCH = "command"
RULES_MATCH_FROM = (2, 1, 346)
# The newest Claude Code release a person confirmed Bash rule matching on, by rerunning the
# capture (425): a later `claude` is trusted on the same reading, and `rules_note()` says so.
# Raised only with a new capture of that release, pinned by `tests/test_machine.py`. `sdlc`'s
# `factory_records.py` keeps copies of it, `CLAUDE_SEEN`, `rules_note()` and `seen_note()`,
# pinned by `tests/test_modules.py`, for `status`.
RULES_MATCH_CONFIRMED = (2, 1, 346)
# The `claude` version the newest per-command session ran under, in the git common dir: written by
# `command_slots()` from the version it already read, read by `start` and `status`; and `told`,
# the version an agent's exit last said the note for (`rules_told()`, 487).
CLAUDE_SEEN = "sdlc-factory-claude-seen.json"


def rules_note(version: object) -> str | None:
    """The one line saying a `claude` version, as dotted text, is newer than
    `RULES_MATCH_CONFIRMED`, with the person's recheck; None for one no newer, or that won't read.
    `factory.py` and `factory_records.py` hold the same source. Pure."""
    if not isinstance(version, str) or not re.fullmatch(r"\d+(?:\.\d+)+", version):
        return None
    if tuple(int(n) for n in version.split(".")) <= RULES_MATCH_CONFIRMED:
        return None
    confirmed = ".".join(map(str, RULES_MATCH_CONFIRMED))
    return (
        f"claude {version} is newer than {confirmed}, the newest whose Bash rule matching was "
        "rechecked: per-command holds still read Bash rules as matching the agent's own command; "
        "a person rechecks it by the recipe in the factory README's Per-command slots"
    )


def seen_note(text: str) -> str | None:
    """`rules_note()` for `CLAUDE_SEEN`'s JSON text, or None for one that won't read. `factory.py`
    and `factory_records.py` hold the same source. Pure."""
    try:
        data = json.loads(text)
    except ValueError:
        return None
    return rules_note(data.get("version")) if isinstance(data, dict) else None


def rules_told(where: Path, version: str) -> str | None:
    """`rules_note()` for an agent's exit, said once a version (487): the note the first exit
    under `version` meets, recorded as `CLAUDE_SEEN`'s `told`, and None at a later exit whose
    `told` already names it. `start` and `status` read `version` alone and say it as before. A
    record that won't read or write leaves the note said, never dropped."""
    note = rules_note(version)
    if note is None:
        return None
    path = where / CLAUDE_SEEN
    try:
        seen = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        seen = None
    seen = seen if isinstance(seen, dict) else {"version": version}
    if seen.get("told") == version:
        return None
    with suppress(OSError):
        _record_write(path, json.dumps({**seen, "told": version}) + "\n")
    return note


# Written only by the audit (`command_audit()`, R11) when a session's command ran unheld: the
# `claude` version it ran under, so a newer one tries again; a person may delete it.
COMMAND_SLOTS_OFF = "sdlc-factory-command-slots-off.json"
# Each session's held calls, one line each, in the git common dir: written by `command-run`, read
# and removed by the audit once the session ends.
COMMAND_LOG = "sdlc-factory-command-log-{}.txt"
# Each session's wrapper, the executable `CLAUDE_CODE_SHELL_PREFIX` names, removed with its log.
COMMAND_PREFIX = "sdlc-factory-command-run-{}.sh"
COMMAND_PREFIX_RE = re.compile(r"^sdlc-factory-command-run-[0-9a-f]+\.sh$")
# Each per-command session's `PreToolUse` hook (374 R7), beside its prefix with the same key: it
# runs `command-timeout`, so a call's own timeout is raised by its wait for a slot. Removed with
# the prefix; a fallback session has none.
COMMAND_TIMEOUT_HOOK = "sdlc-factory-command-timeout-{}.sh"
COMMAND_TIMEOUT_HOOK_RE = re.compile(r"^sdlc-factory-command-timeout-[0-9a-f]+\.sh$")
SHELL_PREFIX_ENV = "CLAUDE_CODE_SHELL_PREFIX"
# The Bash tool's script as Claude Code hands it to the prefix: the agent's command `eval`'d, then
# the shell's directory written for the next call. Only such a script takes a slot. The
# ` < /dev/null` is left out for a command with a heredoc or a `<` of its own (374 R5).
BASH_TOOL_RE = re.compile(r"\beval .* (?:< /dev/null )?&& pwd -P >\| \S+\s*$", re.S)


def rules_finding(capture: dict) -> str | None:
    """What a permission capture (376 R1) shows Bash rules match with a prefix set: `"command"`
    when, under `default`, the allowed command ran and the plain one was refused, and, under
    `bypassPermissions`, the denied one was refused and the plain one ran; `"wrapper"` when the
    allowed one was refused under `default` and the denied one ran under `bypassPermissions`;
    None for anything else, a missing mode or command included. Pure."""
    runs = capture.get("runs") if isinstance(capture, dict) else None
    modes, commands = ("default", "bypassPermissions"), ("allowed", "denied", "asked", "plain")
    try:
        seen = {(m, c, k): runs[m][c][k] is True
                for m in modes for c in commands for k in ("ran", "refused")}  # fmt: skip
    except (KeyError, TypeError):
        return None
    if (seen["default", "allowed", "ran"] and seen["default", "plain", "refused"]
            and seen["bypassPermissions", "denied", "refused"]
            and seen["bypassPermissions", "plain", "ran"]):  # fmt: skip
        return "command"
    if seen["default", "allowed", "refused"] and seen["bypassPermissions", "denied", "ran"]:
        return "wrapper"
    return None


# How long an agent's command waits for its slot before it gives up, never running (R7), in
# seconds; the Bash tool's timeouts are raised by as much (`bash_timeouts()`).
COMMAND_WAIT = 5 * 60
COMMAND_BUSY_EXIT = 75
# The one line `command-run` prints on stderr past that wait (R7), `what` one of `ROOM_WHAT`, and
# the regex that reads it back out of a session's stream (419 R6): built from the line itself, so
# the writer and the reader can't drift. Named apart from parking's `BUSY_RE`, a host's own line.
# Its third `what` names memory held outside the factory (468 R11), when the wait's last reading
# is `outside_pressure()`: a running session can't be parked, but its reply can say why, and
# `unrun_reply()` marks it with `OUTSIDE_MARK`, the same words.
ROOM_LINE = "{change}: {what} stayed short for {waited}s, so the command didn't run"
OUTSIDE_MARK = "memory held outside the factory"
ROOM_WHAT = ("the machine's slots", "memory", OUTSIDE_MARK)
ROOM_RE = re.compile(
    "^"
    + re.escape(ROOM_LINE)
    .replace(re.escape("{change}"), r"\S+")
    .replace(re.escape("{what}"), "(?P<what>" + "|".join(map(re.escape, ROOM_WHAT)) + ")")
    .replace(re.escape("{waited}"), r"[0-9.e+-]+")
    + r"[ \t\r]*$",
    re.M,
)
# The Bash tool's own timeouts, in milliseconds, and the variables a host sets them by.
BASH_TIMEOUTS = {"BASH_DEFAULT_TIMEOUT_MS": 120_000, "BASH_MAX_TIMEOUT_MS": 600_000}
# The permission modes under which a host's rules can't be bypassed or newly refused (D6).
COMMAND_SLOTS_MODES = ("bypassPermissions", "auto")
# Where Claude Code reads managed settings, by platform: a file and a folder of them.
MANAGED_SETTINGS = {
    "darwin": Path("/Library/Application Support/ClaudeCode"),
    "linux": Path("/etc/claude-code"),
}
# A permission rule for the Bash tool: `Bash`, or `Bash(...)`.
BASH_RULE_RE = re.compile(r"^\s*Bash\s*(?:\(|$)")


def _windows() -> bool:
    return os.name == "nt"


def _claude_version() -> tuple[int, ...] | None:
    """The running `claude`'s version, the dotted number `claude --version` starts with, or None
    when it won't run or read (R1). Run beside `_claude()` alone, on `agent`'s path."""
    try:
        done = subprocess.run(
            ["claude", "--version"], capture_output=True, encoding="utf-8", errors="replace",
            stdin=subprocess.DEVNULL, timeout=30, env=child_env(),
        )  # fmt: skip
    except (OSError, subprocess.SubprocessError):
        return None
    m = re.match(r"\s*(\d+(?:\.\d+)+)", done.stdout or "")
    if done.returncode or not m:
        return None
    return tuple(int(n) for n in m.group(1).split("."))


def _version_text(version: tuple[int, ...]) -> str:
    return ".".join(map(str, version))


def settings_sources(root: Path) -> list[Path]:
    """Every settings file a session in `root` reads permission rules and `env` from (D6): the
    user's (`CLAUDE_CONFIG_DIR`, else `~/.claude`), the project's, and, from a linked worktree,
    the main checkout's (`main_checkout()`, 374 R9: a linked worktree shares its project config,
    and `settings.local.json` is gitignored, so it lives there alone), and the managed ones
    (`MANAGED_SETTINGS`, the file and each in its `.d` folder), whether or not each exists, none
    listed twice."""
    user = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
    found = [user / "settings.json", user / "settings.local.json"]
    for project in (root, main_checkout(root)):
        found += [
            project / ".claude" / "settings.json",
            project / ".claude" / "settings.local.json",
        ]
    managed = MANAGED_SETTINGS.get("linux" if sys.platform.startswith("linux") else sys.platform)
    if managed is not None:
        found.append(managed / "managed-settings.json")
        folder = managed / "managed-settings.d"
        with suppress(OSError):
            found += sorted(folder.glob("*.json")) if folder.is_dir() else []
    seen, out = set(), []
    for path in found:
        try:
            key = path.resolve()
        except (OSError, RuntimeError):
            key = path
        if key not in seen:
            seen.add(key)
            out.append(path)
    return out


def _settings_files(root: Path) -> Iterator[tuple[Path, dict | None]]:
    """Each settings file a session in `root` reads (`settings_sources()`) that exists, with what
    it holds: its JSON object, or None for one that won't read as one (374 R11)."""
    for path in settings_sources(root):
        try:
            if not path.is_file():
                continue
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            yield path, None
            continue
        yield path, data if isinstance(data, dict) else None


def bash_rules(root: Path) -> list[tuple[str, frozenset[str]]]:
    """The settings files a session in `root` reads (`_settings_files()`) that hold a permission
    rule for the Bash tool, each with its kinds (376 R4): the lists holding one, of `allow`,
    `deny` and `ask`, and `allow-narrow` when a Bash `allow` rule is other than the bare `Bash`
    (`Bash` or `Bash()`; `Bash(*)` is narrow). A file whose rules can't be known (no JSON object,
    a `permissions` that is no object, an `allow`, `deny` or `ask` present and no list, or a rule
    that is no string, 374 R12) is named as `unknown` alone (D6). Bash permission rules match the
    agent's own command, not the wrapper, as seen on Claude Code 2.1.346 (`RULES_MATCH`), so what
    each kind means for the per-command hold is `rules_fall_back()`'s."""
    unknown = frozenset({"unknown"})
    named = []
    for path, data in _settings_files(root):
        rules = data.get("permissions") if data is not None else None
        if data is None or (rules is not None and not isinstance(rules, dict)):
            named.append((path.as_posix(), unknown))
            continue
        lists = {k: (rules or {}).get(k) for k in ("allow", "deny", "ask")}
        if any(v is not None and not isinstance(v, list) for v in lists.values()):
            named.append((path.as_posix(), unknown))
            continue
        if any(not isinstance(r, str) for v in lists.values() for r in v or []):
            named.append((path.as_posix(), unknown))
            continue
        kinds = set()
        for kind, listed in lists.items():
            bash = [r for r in listed or [] if BASH_RULE_RE.match(r)]
            if bash:
                kinds.add(kind)
            bare = ("Bash", "Bash()")
            if kind == "allow" and any(re.sub(r"\s", "", r) not in bare for r in bash):
                kinds.add("allow-narrow")
        if kinds:
            named.append((path.as_posix(), frozenset(kinds)))
    return named


def rules_fall_back(
    found: list[tuple[str, frozenset[str]]], finding: str | None, mode: str
) -> list[str]:
    """The settings files, of `bash_rules()`'s `found`, whose Bash rules a prefix could change the
    answer to, so the session holds its weight whole (376 R5–R7): a file whose rules can't be
    known, or with a `deny` or `ask` Bash rule, always, whatever the finding (D1: only `allow`
    rules are lifted, so a later matcher could never unbind a deny); with no `finding`, every
    file; where rules match the agent's own command, no other; where they match the wrapper,
    under `auto` one with an `allow` other than the bare `Bash` (it could stop matching and newly
    send a call to the classifier; under `bypassPermissions` an allow rule changes no answer).
    Pure."""

    def falls(kinds: frozenset[str]) -> bool:
        if kinds & {"unknown", "deny", "ask"} or finding not in ("command", "wrapper"):
            return True
        return finding == "wrapper" and mode == "auto" and "allow-narrow" in kinds

    return [path for path, kinds in found if falls(kinds)]


def prefix_settings(root: Path) -> list[str]:
    """The settings files a session in `root` reads (`_settings_files()`) that set
    `CLAUDE_CODE_SHELL_PREFIX` in their `env`, which would replace the factory's own prefix (374
    R11); a file that won't read, or whose `env` is present and no object, is named too, since
    what it sets can't be known."""
    named = []
    for path, data in _settings_files(root):
        env = data.get("env") if data is not None else None
        unknown = data is None or (env is not None and not isinstance(env, dict))
        if unknown or (isinstance(env, dict) and SHELL_PREFIX_ENV in env):
            named.append(path.as_posix())
    return named


def command_slots(root: Path, change: str, level: str, record: Path | None) -> dict | None:
    """The per-command plan for a session about to start (R1), on by default (374 R1), or None
    for the fallback, the whole-session hold: with no pool (`_slot_dir()`), on Windows, or with a
    `CLAUDE_CODE_SHELL_PREFIX` of the host's own already set, in this process's environment or in
    a settings file's `env` (`prefix_settings()`, 374 R11); with the base branch's `mode` neither
    `bypassPermissions` nor `auto`; with a `claude` whose version won't read or is older than
    `COMMAND_SLOTS_FROM`; with a settings file the session reads whose Bash permission rules a
    prefix could change the answer to (`bash_rules()`, `rules_fall_back()`, D6, 376): Bash
    permission rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346
    (`RULES_MATCH`), so from that `claude` on only a file with a `deny` or `ask` Bash rule, or
    whose rules can't be known, falls back (D1); or with a
    `claude` `COMMAND_SLOTS_OFF` names. The plan names the session's checkout, change, level and
    change folder, the git common dir and the version."""
    if _windows() or SHELL_PREFIX_ENV in os.environ:
        return None
    where = _slot_dir(root)
    mode = load_config(root)[0]["mode"] if where is not None else None
    if mode not in COMMAND_SLOTS_MODES:
        return None
    if prefix_settings(root):
        return None
    version = _claude_version()
    if version is None or version < COMMAND_SLOTS_FROM:
        return None
    finding = RULES_MATCH if version >= RULES_MATCH_FROM else None
    if rules_fall_back(bash_rules(root), finding, mode):
        return None
    with suppress(OSError, ValueError, AttributeError):
        off = json.loads((where / COMMAND_SLOTS_OFF).read_text(encoding="utf-8"))
        if off.get("version") == _version_text(version):
            return None
    with suppress(OSError):
        seen = {"version": _version_text(version), "at": _utc_now()}
        # The version an agent's exit last told (`rules_told()`, 487), kept across sessions.
        with suppress(OSError, ValueError, AttributeError):
            told = json.loads((where / CLAUDE_SEEN).read_text(encoding="utf-8")).get("told")
            seen |= {"told": told} if isinstance(told, str) else {}
        _record_write(where / CLAUDE_SEEN, json.dumps(seen) + "\n")
    return {"root": root, "change": change, "level": level, "record": record, "where": where,
            "version": _version_text(version)}  # fmt: skip


def command_prefix(plan: dict, log: Path) -> str:
    """The wrapper a per-command session's `CLAUDE_CODE_SHELL_PREFIX` names (R3): a `sh` script
    that hands the script Claude Code gives it to this very file's `command-run`, for the plan's
    change, its level, its folder and the session's `log`, so the wrapper, `command-run` and the
    session's launcher are always one version's code. Claude Code runs the prefix as one path,
    never split into words, so the arguments live here. Pure but for finding `uv` on PATH."""
    words = [shutil.which("uv") or "uv", "run", "--quiet", "--script", str(FACTORY_SCRIPT),
             "command-run", "--root", str(plan["root"]), "--change", plan["change"],
             "--level", plan["level"], "--log", str(log)]  # fmt: skip
    if plan["record"] is not None:
        words += ["--record", str(plan["record"])]
    return f'#!/bin/sh\nexec {shlex.join(words)} -- "$@"\n'


def command_timeout_hook(cap: int) -> str:
    """The wrapper a per-command session's `PreToolUse` hook names (374 R7): a `sh` script that
    hands the hook's stdin to this very file's `command-timeout`, its cap the session's raised
    `BASH_MAX_TIMEOUT_MS`. Pure but for finding `uv` on PATH."""
    words = [shutil.which("uv") or "uv", "run", "--quiet", "--script", str(FACTORY_SCRIPT),
             "command-timeout", "--max", str(cap)]  # fmt: skip
    return f"#!/bin/sh\nexec {shlex.join(words)}\n"


def hook_settings(hook: Path) -> str:
    """The `--settings` a per-command session is started with (374 R7): one `PreToolUse` hook,
    matcher `Bash`, running `hook`. A `command` hook is run by a shell, so the path is quoted: a
    git common dir whose path holds a space or `(` still runs it."""
    entry = {"matcher": "Bash", "hooks": [{"type": "command", "command": shlex.quote(str(hook))}]}
    return json.dumps({"hooks": {"PreToolUse": [entry]}})


def raised_input(text: str, cap: int) -> dict | None:
    """What `command-timeout` prints for the hook's JSON `text` (374 R8): for a Bash call with a
    positive number `timeout`, a `PreToolUse` `hookSpecificOutput` whose `updatedInput` is the
    tool input with `timeout` raised by `COMMAND_WAIT`, capped at `cap` and never lowered, every
    other field as given; None for anything else. Never a `permissionDecision`. Pure."""
    try:
        data = json.loads(text)
    except ValueError:
        return None
    if not isinstance(data, dict) or data.get("tool_name") != "Bash":
        return None
    given = data.get("tool_input")
    timeout = given.get("timeout") if isinstance(given, dict) else None
    if isinstance(timeout, bool) or not isinstance(timeout, int | float) or not timeout > 0:
        return None
    raised = max(timeout, min(timeout + COMMAND_WAIT * 1000, cap))
    return {"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                   "updatedInput": {**given, "timeout": raised}}}  # fmt: skip


@memo_call
def cmd_command_timeout(text: str, cap: int) -> int:
    """Print `raised_input()`'s answer for the hook's JSON, when there is one; exit 0 always, so
    a broken hook never blocks a call (374 R8)."""
    out = raised_input(text, cap)
    if out is not None:
        print(json.dumps(out), flush=True)
    return 0


@command(
    "command-timeout",
    "raise a per-command session's Bash call's own timeout by its wait for a slot (a hook)",
    arg("--max", type=int, help="the session's raised BASH_MAX_TIMEOUT_MS, the cap"),
)
def cli_command_timeout(root: Path, args) -> int:
    try:
        text = sys.stdin.read()
    except (OSError, ValueError):
        return 0
    cap = args.max if args.max else int(bash_timeouts()["BASH_MAX_TIMEOUT_MS"])
    return cmd_command_timeout(text, cap)


def bash_timeouts() -> dict[str, str]:
    """The Bash tool's timeouts a per-command session is given (R7): the host's own (from this
    process's environment) or the tool's defaults, each raised by `COMMAND_WAIT`, so a command
    that waits for its slot keeps at least the time it had to run."""
    out = {}
    for name, default in BASH_TIMEOUTS.items():
        given = os.environ.get(name, "")
        base = int(given) if given.isdigit() and int(given) > 0 else default
        out[name] = str(base + COMMAND_WAIT * 1000)
    return out


def ran_shell_calls(stdout: str) -> int | None:
    """How many shell calls (`evidence.SHELL_TOOLS`) a session's stream shows ran, a sub-agent's
    included (which `evidence.session_calls()` leaves out): each whose result is no error, or an
    error that reports an exit (`Exit code <n>`); a call refused before it ran, or with no
    result, isn't counted. What the audit compares with the session's log (R11). None when no
    line is an event."""
    shell, ran, events = set(), 0, 0
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if not isinstance(event, dict) or not isinstance(event.get("type"), str):
            continue
        events += 1
        message = event.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        for block in content if isinstance(content, list) else []:
            if not isinstance(block, dict):
                continue
            if event["type"] == "assistant" and block.get("type") == "tool_use":
                if block.get("name") in evidence.SHELL_TOOLS:
                    shell.add(str(block.get("id")))
            elif event["type"] == "user" and block.get("type") == "tool_result":
                if str(block.get("tool_use_id")) not in shell:
                    continue
                shell.discard(str(block.get("tool_use_id")))
                first = evidence._result_text(block.get("content")).partition("\n")[0]
                if block.get("is_error") is not True or evidence.EXIT_CODE_RE.match(first.strip()):
                    ran += 1
    return ran if events else None


def command_audit(plan: dict, log: Path, done: object) -> str | None:
    """Whether every shell call of a per-command session that ran was held (R11): the calls its
    stream shows ran (`ran_shell_calls()`) against the lines `command-run` wrote in its `log`.
    Fewer lines writes `COMMAND_SLOTS_OFF`, naming the `claude` version and how many were
    missed, and returns the note saying so; never a problem. The log is removed either way; no
    stream (`done` None, or no event in it) is no audit."""
    try:
        logged = len(log.read_text(encoding="utf-8").splitlines()) if log.is_file() else 0
    except OSError:
        logged = 0
    with suppress(OSError):
        log.unlink(missing_ok=True)
    stdout = getattr(done, "stdout", None)
    ran = ran_shell_calls(stdout) if isinstance(stdout, str) else None
    missed = (ran or 0) - logged
    if missed <= 0:
        return None
    off = {"version": plan["version"], "missed": missed, "at": _utc_now()}
    with suppress(OSError):
        (plan["where"] / COMMAND_SLOTS_OFF).write_text(json.dumps(off) + "\n", encoding="utf-8",
                                                       newline="\n")  # fmt: skip
    return (
        f"{missed} of the session's {ran} commands ran without taking their slot, so "
        f"per-command holds are off for claude {plan['version']}: its sessions hold their weight "
        "whole, as before"
    )


@contextmanager
def agent_hold(
    root: Path, machine: dict, change: str, kind: str = "agent", level: str = "normal",
    record: Path | None = None, whole: bool = False,
) -> Iterator[tuple[int | None, float]]:  # fmt: skip
    """`machine_slots()` for an agent session (355 R4), its wait recorded in `record`, the change
    folder, when there is one (359 R10). With per-command holds (`command_slots()`, 363), the
    session's commands take its weight and the session itself none: it takes nothing and waits
    for nothing (R2), but still writes its use row, at weight 0, and `AGENT_HOLD` holds the plan
    for `_claude()`. Under the fallback it holds `kind`'s weight for the whole session, as
    before: `agent`, or `ui-agent` for a UI reviewer whose hold covers its screenshots, its
    weight in `AGENT_HOLD` for the block. `whole` takes the fallback whatever `command_slots()`
    would say (419 R11): the session waits its turn for its weight and holds it while it runs,
    and its commands, run with no wrapper, can't be refused for room."""
    weight = step_weight(kind, machine["slots"])
    plan = None if whole else command_slots(root, change, level, record)
    held = weight if plan is not None else 0
    with machine_slots(
        root, machine, change, kind, level, held, step="agent", record=record
    ) as got:
        AGENT_HOLD.update(weight=0 if plan is not None else weight, commands=plan, note=None)
        try:
            yield got
        finally:
            AGENT_HOLD.clear()
            AGENT_HOLD["weight"] = 0


def _agent_reading(root: Path) -> dict | None:
    """The one memory reading `agent` takes before its hold (468 R6), as `_read_memory()` kept
    it, or None outside a git repo, where there is no pool, or when it won't read."""
    where = _slot_dir(root)
    if where is None:
        return None
    _LAST_READING.clear()
    with suppress(Exception):  # a reading that fails is none: the session starts as today
        _read_memory(where)
    return _LAST_READING.get("reading")


def _agent_wait_problem(e: SlotWaitExpired) -> str:
    """What an agent past the machine's wait reports (355 R8): the slots or the memory."""
    what = "memory" if isinstance(e, MemoryWaitExpired) else "the machine's slots"
    return f"no agent session ran: {e}, so {what} stayed short past the wait"


def _agent_shell(command: str) -> list[str]:
    """The argv that runs a script Claude Code handed `command-run` (R5): in the shell the Bash
    tool runs it in, `CLAUDE_CODE_SHELL`, else `SHELL`, each only when it is bash or zsh, else
    `bash`, so the script (its snapshot, its `eval` and its `pwd`) runs as Claude Code wrote it.
    A second shell launcher beside `_sh()`, for an agent's own commands alone, never a host's
    `[commands]`, which go through `_sh()`."""
    for name in ("CLAUDE_CODE_SHELL", "SHELL"):
        given = os.environ.get(name) or ""
        if PurePosixPath(given).name in ("bash", "zsh"):
            return [given, "-c", command]
    return ["bash", "-c", command]


@contextmanager
def command_hold(
    root: Path, machine: dict, change: str, level: str = "normal", record: Path | None = None,
    wait: float | None = None,
) -> Iterator[tuple[int | None, float]]:  # fmt: skip
    """`machine_slots()` for one of an agent's commands (R5): an agent's weight, kind `agent`,
    step `command`, at the session's `level`, its wait and use recorded in `record`, the change
    folder, when there is one; past `wait` (`COMMAND_WAIT` when not given), `SlotWaitExpired`."""
    with machine_slots(
        root, machine, change, "agent", level, step="command", record=record,
        wait=COMMAND_WAIT if wait is None else wait,
    ) as got:  # fmt: skip
        yield got


def _run_unheld(command: str) -> int:
    """A script the harness runs through the prefix that is no Bash call (a host's hook, an MCP
    server), run as it would run without the prefix, holding nothing: the session holds
    nothing either (R2)."""
    sys.stdout.flush()
    _git_forget()
    done = subprocess.run(_agent_shell(command), env={**child_env(), **session_marker()})
    return 128 - done.returncode if done.returncode < 0 else done.returncode


@memo_call
def cmd_command_run(
    root: Path, change: str, level: str, record: Path | None, command: str,
    log: Path | None = None,
) -> int:  # fmt: skip
    """Run a script a per-command session's prefix hands over (R5). The Bash tool's script
    (`BASH_TOOL_RE`) is noted in the session's `log` and run holding an agent's weight of the
    machine's pool: in this process's working directory, with its stdin, stdout and stderr,
    through `_agent_shell()`, its environment `child_env()` with `SDLC_CPUS` its share and
    `MACHINE_HELD` its weight, and exits with its exit (`128 + n` for a signal). Nothing of the
    wait is printed (R6). Past `COMMAND_WAIT` the command never runs: one line on stderr, and
    `COMMAND_BUSY_EXIT` (R7). Any other script runs unheld (`_run_unheld()`)."""
    try:
        if not BASH_TOOL_RE.search(command):
            return _run_unheld(command)
    except OSError as e:
        print(f"{change}: the command couldn't be run: {e}", file=sys.stderr, flush=True)
        return 127
    if log is not None:
        with suppress(OSError), log.open("a", encoding="utf-8", newline="\n") as f:
            f.write(f"{_utc_now()}\n")
    machine = load_config(root)[0]["machine"]
    weight = step_weight("agent", machine["slots"])
    try:
        with ExitStack() as stack:
            with redirect_stderr(open(os.devnull, "w", encoding="utf-8", newline="\n")) as sink:
                try:
                    stack.enter_context(command_hold(root, machine, change, level, record))
                finally:
                    sink.close()
            sys.stdout.flush()
            sys.stderr.flush()
            _git_forget()
            try:
                done = subprocess.run(
                    _agent_shell(command),
                    env={**child_env(machine_share(weight, machine["slots"])),
                         MACHINE_HELD: str(weight), **session_marker()},
                )  # fmt: skip
            except OSError as e:
                print(f"{change}: the command couldn't be run: {e}", file=sys.stderr, flush=True)
                return 127
    except SlotWaitExpired as e:
        what = ROOM_WHAT[0]
        if isinstance(e, MemoryWaitExpired):
            what = ROOM_WHAT[2] if outside_pressure(e.reading) else ROOM_WHAT[1]
        print(ROOM_LINE.format(change=change, what=what, waited=f"{e.waited:g}"),
              file=sys.stderr, flush=True)  # fmt: skip
        return COMMAND_BUSY_EXIT
    return 128 - done.returncode if done.returncode < 0 else done.returncode


@command(
    "command-run",
    "run a factory session's shell command, a Bash call holding its slot in the machine's pool",
    arg("--root", required=True, help="the session's checkout"),
    arg("--change", required=True, help="the change or step the session is for"),
    arg("--level", choices=["land", "normal"], default="normal"),
    arg("--record", help="the change folder its wait and use are recorded in"),
    arg("--log", help="the session's log of held calls, which the audit reads"),
    arg("command", nargs="+", help="the script Claude Code hands its shell prefix"),
)
def cli_command_run(root: Path, args) -> int:
    record = Path(args.record) if args.record else None
    log = Path(args.log) if args.log else None
    script = args.command[0] if len(args.command) == 1 else shlex.join(args.command)
    return cmd_command_run(Path(args.root), args.change, args.level, record, script, log)


def holds(role: str, reply: str, task: str | None = None) -> bool:
    """Whether a reply holds what `role` is asked to give: a reviewer's `VERDICT:` line, the
    approver's `DECISION:` line (its `CHECKS:` line for `land-checks`), the arbiter's `- KEPT:`
    or `- DROPPED:` line, the builder's `## Evidence`, or the spec-writer's draft (a bare `---`,
    its frontmatter's opening, as `split_draft()` finds it). It only picks which of a session's
    replies `agent` files, never what the reply says: `verdicts` and `land-verdicts` still read
    the file."""
    lines = reply.splitlines()
    if role in REVIEWERS:
        return any(map(VERDICT_RE.match, lines)) or unrun_said(reply)
    if role == "approver":
        return any(map(CHECKS_RE.match if task == "land-checks" else DECISION_RE.match, lines))
    if role == "arbiter":
        return any(KEPT_RE.match(line) or DROPPED_RE.match(line) for line in lines)
    if role in ("spec-writer", "intent-writer"):
        return any(line.rstrip("\r\n") == "---" for line in lines)
    if role == "autopilot-planner":
        return any(re.match(r"^\s*(- WAVE:|NONE\s*$)", line) for line in lines)
    return evidence.EVIDENCE in [line.strip() for line in lines]


# A reviewer's first line saying what couldn't run for the machine's room (419 R15): no verdict,
# and believed only beside a refusal its session's stream shows (`unrun_reply()`).
UNRUN_RE = re.compile(r"^\s*UNRUN:")


def unrun_said(reply: str) -> bool:
    """Whether a reply's first line that isn't blank opens `UNRUN:` (419 R13)."""
    first = next((line for line in reply.splitlines() if line.strip()), "")
    return bool(UNRUN_RE.match(first))


def _refused_for_room(call: dict) -> bool:
    """Whether a shell call exited `COMMAND_BUSY_EXIT` with `command-run`'s line (`ROOM_RE`):
    refused for the machine's slots or memory, never run. A 75 of the command's own isn't."""
    return call.get("exit") == COMMAND_BUSY_EXIT and bool(ROOM_RE.search(call.get("output") or ""))


def unrun_reply(calls: list[dict] | None, reply: str) -> str | None:
    """Why a reviewer's session couldn't run its commands, `<k> of <n> commands refused for room`,
    or None (419 R5): read from the calls its own stream shows (`evidence.session_calls()`), never
    the reply's claims alone. Unrun when the session started a call and every started call was
    refused for room (`_refused_for_room()`), or when one was and the reply opens `UNRUN:`
    (`unrun_said()`). A call the harness refused before it ran (`evidence._refused()`) never
    started; no stream (None), no call, or a 75 without the line is never unrun. Pure."""
    if not calls:
        return None
    started = [c for c in calls if not evidence._refused(c)]
    refused = [c for c in started if _refused_for_room(c)]
    if not refused or (len(refused) < len(started) and not unrun_said(reply)):
        return None
    why = f"{len(refused)} of {len(started)} commands refused for room"
    # Every refusal for memory held outside the factory marks it (468 R12), so the reviewer gets
    # one fresh rerun rather than spending its mend (R13).
    if all(_refused_outside(c) for c in refused):
        why += f", {OUTSIDE_MARK}"
    return why


def _refused_outside(call: dict) -> bool:
    """Whether a call refused for room (`_refused_for_room()`) names memory held outside the
    factory (`ROOM_WHAT`'s third value, 468 R12)."""
    found = ROOM_RE.search(call.get("output") or "")
    return bool(found) and found.group("what") == OUTSIDE_MARK


def purpose_of(
    task: str, role: str, rnd: int | None, first: int, land: int | None, earlier: list[dict]
) -> str:
    """What a run of `task` for `role` is for, one of `PURPOSES`: a `rerun` when a row `earlier`
    in the change's `costs.jsonl` ran the same `RERUNNABLE` task for the same role in the same
    round (`rnd`) or landing round (`land`); else the task's own (`TASK_PURPOSE`), or, for
    `ROUND_PURPOSE`'s tasks, `build` in the run's `first` round (a restart's or an upgrade's) and
    `rework` after it. A row with no `task`, from before purposes, never matches. A run whose
    `claude` reported no figures writes no row (`cmd_agent()`), so the next try of the same task
    in the same round is never a `rerun` of it (nit -36)."""
    if task in RERUNNABLE:
        key, value = ("land", land) if task in LAND_TASKS else ("round", rnd)
        if any(
            r.get("task") == task and r.get("role") == role and r.get(key) == value for r in earlier
        ):
            return "rerun"
    if task in ROUND_PURPOSE:
        return "rework" if rnd is not None and rnd > first else "build"
    return TASK_PURPOSE[task]


def cost_rows(folder: Path) -> list[dict]:
    """The rows of the change's `runs/costs.jsonl` so far, each a dict; a line that isn't one is
    skipped, as `run_cost()` skips it."""
    path = folder / COSTS
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if isinstance(row, dict):
            rows.append(row)
    return rows


def record_cost(
    folder: Path, session: str, role: str, model: str, figures: dict,
    started: str | None = None, ended: str | None = None, tagged: dict | None = None,
    *, effort: str | None = None, model_from: str = "config",
) -> None:  # fmt: skip
    """Add one run's figures to the change's `runs/costs.jsonl`, with its session, role and
    model, the `effort` it passed (None when it passed no flag, `effort_args()`) and whose choice
    the model was, `person` or `config` (454 R6), when it `started` and `ended` (`_utc_now()`'s
    form, taken around the `claude` call: what `sdlc`'s close times the change's lead from), and
    what `tagged` says it was for: its `purpose`, `task`, and `round` or `land` (`cmd_agent()`).
    Numbers and names only, never a prompt or a reply."""
    path = folder / COSTS
    path.parent.mkdir(parents=True, exist_ok=True)
    times = {k: v for k, v in (("started", started), ("ended", ended)) if v}
    passed = effort if effort_args(effort) else None
    row = {"session": session, "role": role, "model": model, "effort": passed,
           "model_from": model_from, **figures, **times, **(tagged or {})}  # fmt: skip
    line = json.dumps(row)
    with path.open("a", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


def run_cost(folder: Path) -> dict:
    """What the change's agent runs cost so far, from `runs/costs.jsonl`: `usd`, each session's
    last reported total summed (Claude Code's API-equivalent figure, not a bill), split `by_role`
    and `by_model`; `tokens`, every run's own usage summed; `runs`, the lines read; and `unknown`,
    the sessions that reported no cost and the lines that don't parse, which are skipped. Read as
    bytes, so a line holding a byte that won't decode is one that doesn't parse (401)."""
    path = folder / COSTS
    last: dict[str, dict] = {}
    tokens = dict.fromkeys(USAGE_FIELDS, 0)
    runs = unknown = 0
    for line in path.read_bytes().splitlines() if path.is_file() else []:
        try:
            row = json.loads(line)
        except ValueError:
            row = None
        if not isinstance(row, dict) or not isinstance(row.get("session"), str):
            unknown += 1 if line.strip() else 0
            continue
        runs += 1
        for key in tokens:
            tokens[key] += row.get(key) if isinstance(row.get(key), int) else 0
        if isinstance(row.get("cost_usd"), int | float) or row["session"] not in last:
            last[row["session"]] = row
    usd, by_role, by_model = 0.0, {}, {}
    for row in last.values():
        cost = row.get("cost_usd")
        if not isinstance(cost, int | float):
            unknown += 1
            continue
        usd += cost
        for split, key in ((by_role, "role"), (by_model, "model")):
            name = str(row.get(key) or "unknown")
            split[name] = round(split.get(name, 0.0) + cost, 4)
    return {
        "usd": round(usd, 4), "by_role": by_role, "by_model": by_model,
        "runs": runs, "unknown": unknown, "tokens": tokens,
    }  # fmt: skip


def check_line(folder: Path) -> str:
    """The sentence that tells the builder and the resolver how to run the whole suite in a gate
    slot: this factory's own `check`, by its absolute path, which is never committed (a reply
    quoting it is filed through `_placeholders()`)."""
    script = shlex.quote(FACTORY_SCRIPT.as_posix())
    return prompt_part("common", "check", script=script, ident=folder.name.split("-", 1)[0])


def direction_text(state: dict) -> str:
    """What a builder prompt adds for the person's directions its session hasn't been sent
    (`state["directions"]`, 273 R2) and each decided line it raised again (`state["again"]`,
    R6): the `common.direction` part, then a `decided.again` part each; empty with neither."""
    told = []
    if directions := state.get("directions") or []:
        words = "".join(f"\n{d['id']}: {d['words']}" for d in directions) + "\n"
        ids = ", ".join(d["id"] for d in directions)
        told.append(prompt_part("common", "direction", ids=ids, words=words))
    for again in state.get("again") or []:
        told.append(prompt_part("decided", "again", decided=again["id"], answer=again["answer"]))
    return " ".join(told)


def followed(root: Path, folder: Path, state: dict, upto: int | None = None) -> str:
    """The person's directions the builder's session was sent by round `upto` (every round when
    None), as `R<k>: <words>` joined by `; `, for a reviewer, the arbiter or the approver (273
    R8): what a vouched directed record names, from the session's first round, a restart's or
    1; empty with none."""
    restart = state.get("restart")
    sent = set(directed_ids(root, folder, restart["round"] if restart else 1, upto))
    return "; ".join(f"{d['id']}: {d['words']}" for d in read_directions(folder) if d["id"] in sent)


def _builds(task: str, role: str | None) -> bool:
    """Whether `task` run as `role` is a builder step of the build's loop, never the landing's or a
    patch round's, which names its own direction (456): the steps that carry the person's
    directions (273 R2)."""
    builder = TASK_ROLE.get(task) == "builder" or (task in ("mend", REASK) and role == "builder")
    return builder and task not in LAND_TASKS and task not in PATCH_TASKS


def decided_after_decision(folder: Path, decided: str) -> str:
    """Why `decided` won't resume the builder once the run has a decision (406 R1, R2): a build
    made after `decision.md` would reach `stage: test` with no gate, reviewer or decision on it.
    Any `decision.md` counts, READY, ESCALATE or one that won't read; a restart's archive,
    `decision-<n>.md`, doesn't. The answer already written stays in `decisions.md`, unbuilt, as
    the README's *Decisions* and the build skill's `decide` step say."""
    number = folder.name.split("-", 1)[0]
    decision = read_decision(folder)[0]
    then = [f"/sdlc-factory:decide {number} records and asks it after handback"]
    if decision != "ESCALATE":
        then.append(f"/sdlc:ship {number} reworks a READY by hand")
    if decision != "READY":
        then.append(f"an ESCALATE goes back to build instead, with /sdlc-factory:build {number}")
    read = f" ({decision})" if decision else " (unreadable)"
    return (
        f"the change's decision is in, decision.md{read}, so no builder is resumed after it; "
        f"{decided}'s answer, already written, stays in decisions.md unbuilt: " + "; ".join(then)
    )


def _task(
    root: Path,
    folder: Path,
    state: dict,
    task: str,
    role: str,
    decided: str | None,
    revise: str | None = None,
    recheck: bool = False,
) -> tuple[str, Path | None, bool] | str:
    """The prompt a task sends, the file its reply goes to (for the spec draft `runs/spec-draft.md`,
    never `spec.md`, which waits for the person's yes), and whether the reply is added to that
    file: or why it can't run now.
    The wording is in the plugin's `prompts/` (`prompt_part()`), and a file that doesn't match
    what the script fills refuses the task before anything else is read (`prompt_refusal()`);
    every builder report goes to `build/round-<R+1>.md`, `<R>` the highest review round so far,
    unless it answers a decision before its round's review.
    Every prompt the builder is sent ends with the person's directions it hasn't been sent and
    the answers to what it raised again (`direction_text()`), then `check_line()`; the landing's
    add their own. A builder task outside the landing also names the versions the person approved
    (`approved_versions()`), before that line."""
    refusal = prompt_refusal(task) or (state.get("again") and prompt_refusal("decided"))
    if refusal:
        return refusal
    planned = _task_prompt(root, folder, state, task, role, decided, revise, recheck)
    if isinstance(planned, str) or not _builds(task, role):
        return planned
    prompt, target, append = planned
    # Every builder task of the run is told the versions the person approved (274 R5).
    if TASK_ROLE.get(task) == "builder" and (versions := approved_versions(folder)):
        prompt += "\n\n" + prompt_part("common", "versions", versions=versions)
    if told := direction_text(state):
        prompt = f"{prompt}\n\n{told}" if prompt else told
    return f"{prompt}\n\n{check_line(folder)}", target, append


def _task_prompt(
    root: Path,
    folder: Path,
    state: dict,
    task: str,
    role: str,
    decided: str | None,
    revise: str | None = None,
    recheck: bool = False,
) -> tuple[str, Path | None, bool] | str:
    rel = folder.relative_to(root).as_posix()
    head = prompt_part("common", "head", rel=rel, root=root) + " "
    step = TASK_STEP.get(task)
    if step and state["next"] != step:
        return f"verdicts says {state['next']!r}, not {step!r}"
    rnd = state["round"]
    reviews_dir = folder / "reviews" / f"round-{rnd}"
    if task in LAND_TASKS:
        return _land_task(root, folder, task, role)
    if task in PATCH_TASKS:
        return _patch_task(root, folder, task, role)
    if task == REASK:
        return _reask_prompt(root, folder, state, role, head, rel)
    # The design notes in the change's checkout (486 R4): a draft and a revision end with them,
    # never a recheck.
    notes = notes_part(root / CHANGE_NOTES, CHANGE_NOTES.as_posix()) if task == "spec" else ""
    if task == "spec" and revise:
        words = read_revision(folder, revise)
        if words is None:
            return f"{revise} isn't a `- [x] {revise} (person, revise): …` line in decisions.md"
        return prompt_part("spec", "revise", words=words) + notes, folder / SPEC_DRAFT, False
    if task == "spec" and recheck:
        return prompt_part("spec", "recheck"), folder / SPEC_DRAFT, False
    upgrade = state.get("upgraded")
    if task == "spec":
        prompt = head + prompt_part("spec", "draft")
        if upgrade and state["next"] == "spec":
            prompt += " " + prompt_part(
                "spec", "upgraded", round=upgrade["round"], decision=upgrade["decision"],
                question=upgrade["question"], answer=upgrade["answer"],
                before=upgrade["round"] - 1,
            )  # fmt: skip
        # The open nits on the intent's paths, but those it already names (371 R10).
        intent = (folder / "intent.md").read_text(encoding="utf-8")
        named = TAKEN_ID_RE.findall(taken_lines(intent) + "\n" + _section(intent, "## Problem"))
        prompt += offer_part(main_checkout(root), _base(root), [intent], named) + notes
        return prompt, folder / SPEC_DRAFT, False
    restart = state.get("restart")
    if task == "build" and restart and rnd == restart["round"]:
        # A fresh builder, told why the approver escalated: never resumed on the old approach.
        text = (folder / restart["archive"]).read_text(encoding="utf-8")
        prompt = head + prompt_part(
            "build", "restart", before=rnd - 1, rel=rel, archive=restart["archive"], round=rnd
        )
        section = reconsider_section(text)
        if section:
            prompt += "\n\n" + section
        if restart["words"]:
            words = read_restart_words(folder, restart["words"])
            prompt += "\n\n" + prompt_part("build", "restart-words", words=words)
        return prompt, folder / "build" / f"round-{rnd}.md", False
    if task == "build" and upgrade and rnd == upgrade["round"]:
        # The builder resumed, its context kept: told the answer, the spec, and to replan first.
        prompt = head + prompt_part(
            "build", "upgraded", decision=upgrade["decision"], answer=upgrade["answer"],
            round=rnd, rel=rel,
        )  # fmt: skip
        return prompt, folder / "build" / f"round-{rnd}.md", False
    if task == "build":
        return head + prompt_part("build", "first"), folder / "build" / "round-1.md", False
    if task == "fix":
        # Added to the round's report, as an answer before review is: the round isn't reviewed.
        return (
            prompt_part("fix", "main", round=rnd, rel=rel),
            folder / "build" / f"round-{rnd}.md",
            True,
        )
    if task == "review":
        if role not in state["missing"]:
            return f"{role} isn't among round {rnd}'s missing reviewers: {state['missing']}"
        prompt = head + prompt_part("review", "main", round=rnd)
        if upgrade and rnd == upgrade["round"]:
            prompt += " " + prompt_part("review", "upgraded", decision=upgrade["decision"])
        before = [r for r in state["rounds"] if r["round"] < rnd and role in r["reviews"]]
        answered = state.get("answered") or {}
        if answered.get("narrowed"):
            # A round only answers wrote (257): told each answer and what it changed, in place of
            # the rework's part; the round before kept nothing, so nothing is raised again.
            ledger = {d["id"]: d for d in read_ledger(folder)}
            answers = [
                f"{i}: {(ledger.get(i) or {}).get('answer') or 'not answered in decisions.md'}"
                for i in answered["decisions"]
            ]
            prompt += " " + prompt_part(
                "review", "answered", round=rnd, before=rnd - 1, answers="; ".join(answers),
                delta=", ".join(answered["delta"] or []) or "nothing",
                settled="; ".join(state["settled"]) or "none",
            )  # fmt: skip
        elif before and state["reworked"] is not None:
            prev = next((r for r in state["rounds"] if r["round"] == rnd - 1), None)
            kept = (prev or {}).get("verified") or {"kept": []}
            prompt += " " + prompt_part(
                "review", "reworked",
                reworked=", ".join(state["reworked"]) or "nothing",
                kept="; ".join(k["role"] + ": " + k["change"] for k in kept["kept"]) or "none",
                settled="; ".join(state["settled"]) or "none",
            )  # fmt: skip
            if kept["kept"]:
                prompt += " " + prompt_part("review", "raise-again")
        handed = [h["text"] for h in state.get("handed") or [] if h["role"] == role]
        if handed:
            prompt += " " + prompt_part("review", "handed", handed="; ".join(handed))
        if directions := followed(root, folder, state, rnd):
            prompt += " " + prompt_part("review", "directed", directions=directions)
        before, nits = earlier_nits(state["rounds"], rnd, role, handed)
        if nits:
            prompt += " " + prompt_part("review", "earlier", before=before, nits="; ".join(nits))
        if mismatches := version_mismatches(folder, rnd):
            # One reviewer raises it, so the arbiter weighs one CHANGE (274 R7): `code` when it
            # reviews the round, else the first expected in `REVIEWERS` order.
            expected = (state.get("answered") or state).get("reviewers") or []
            told = "code" if "code" in expected else next(
                (r for r in REVIEWERS if r in expected), None
            )  # fmt: skip
            if role == told:
                said = [
                    f"{m['id']}: approved @ {m['approved']}, "
                    + (f"round {m['round']}'s report names {m['named']}" if m["named"]
                       else "the builder's reports name none")
                    for m in mismatches
                ]  # fmt: skip
                prompt += " " + prompt_part("review", "versions", mismatches="; ".join(said))
        return prompt, reviews_dir / f"{role}.md", False
    if task == "arbitrate":
        current = next(r for r in state["rounds"] if r["round"] == rnd)
        asked = [f"- {i}: {name}: {c}" for i, name, c in asked_changes(current["reviews"])]
        counts = prompt_part(
            "arbitrate", "counts",
            untouched="; ".join(state["untouched"]) or "none",
            repeats="; ".join(state["repeats"]) or "none",
            settled="; ".join(state["settled"]) or "none",
        )  # fmt: skip
        if directions := followed(root, folder, state, rnd):
            counts += " " + prompt_part("arbitrate", "directed", directions=directions)
        return (
            head + prompt_part("arbitrate", "main", round=rnd) + "\n" + "\n".join(asked) + "\n"
            + counts,
            reviews_dir / VERIFIED,
            False,
        )  # fmt: skip
    if task == "rework":
        # Each kept change in the reviewer's own words, as `read_verified()` resolved it: the
        # arbiter's line is its own summary, by id.
        current = next(r for r in state["rounds"] if r["round"] == rnd)
        kept = (current["verified"] or {"kept": []})["kept"]
        prompt = (
            prompt_part("rework", "main", round=rnd, rel=rel, verified=VERIFIED) + "\n"
            + "\n".join(f"- {k['role']}: {k['change']}" for k in kept)
        )  # fmt: skip
        if state.get("docs_round"):
            # A light run's docs round (271): the kept docs alone, and no nits handed.
            paths = sorted(dict.fromkeys(_change_path(k["change"]) for k in kept))
            prompt += "\n\n" + prompt_part("rework", "docs", paths=", ".join(paths))
        if state.get("handed"):
            prompt += (
                "\n"
                + prompt_part("rework", "handed")
                + "\n"
                + "\n".join(f"- {h['role']}: {h['text']}" for h in state["handed"])
            )
        return prompt, folder / "build" / f"round-{rnd + 1}.md", False
    if task == "approve":
        prompt = head + prompt_part("approve", "main")
        if upgrade:
            prompt += " " + prompt_part(
                "approve", "upgraded", round=upgrade["round"], decision=upgrade["decision"]
            )
        stuck, untestable = state.get("stuck") or [], state.get("untestable") or []
        if stuck:
            prompt += " " + prompt_part(
                "approve", "stuck", round=rnd, before=rnd - 1, stuck="; ".join(stuck)
            )
        if untestable:
            prompt += " " + prompt_part("approve", "untestable", untestable="; ".join(untestable))
        if stuck or untestable:
            prompt += " " + prompt_part("approve", "next-step", reconsider=RECONSIDER)
        elif state["exhausted"]:
            prompt += " " + prompt_part("approve", "exhausted")
        if person := state.get("person") or []:
            prompt += " " + prompt_part("approve", "person", person="; ".join(person))
        if directions := followed(root, folder, state):
            prompt += " " + prompt_part("approve", "directed", directions=directions)
        prompt += weigh_text(
            read_ledger(folder), state.get("sensitive") or [], intent_closes(folder)
        )
        prompt += " " + prompt_part("approve", "undone")
        base = _base(root)
        touched = risk_paths(_changed_paths(root, base), _irreversible(root, base)) if base else []
        if touched:
            prompt += " " + prompt_part(
                "approve", "irreversible", base=base, touched=", ".join(touched)
            )
        return prompt, folder / "decision.md", False
    reviewed = state["rounds"][-1]["round"] if state["rounds"] else 0
    if task == "decided":
        upgrading = state.get("upgrading") or (upgrade or {}).get("decision")
        if decided == upgrading:
            return (
                f"{decided} upgraded the change: `upgrade`, the spec and the builder's round "
                f"{(upgrade or {}).get('round') or 'P'} answer it, never `decided`"
            )
        if state["next"] == "move":
            moving = state["moving"]
            return (
                f"verdicts says 'move': {moving['decision']} moves {moving['requirement']} to "
                "Verification first, with `factory.py move`, so the builder is resumed on the spec "
                "it builds to"
            )
        if state["next"] in ("upgrade", "spec") or (
            upgrade and state["next"] == "build" and rnd == upgrade["round"]
        ):
            return (
                f"verdicts says {state['next']!r}: the upgrade comes first, and the builder it "
                "resumes is told every decided line"
            )
        entry = next((d for d in read_ledger(folder) if d["id"] == decided), None)
        if entry is None or not entry["decided"]:
            return f"{decided} isn't a decided line in decisions.md"
        if (folder / "decision.md").is_file():
            return decided_after_decision(folder, decided)
        prompt = prompt_part("decided", "main", decided=decided, answer=entry["answer"])
        if entry.get("version"):
            prompt += " " + prompt_part("decided", "version", decided=decided,
                                        version=entry["version"])  # fmt: skip
        if not entry["source"].startswith("builder"):
            prompt += " " + prompt_part("decided", "reviews", round=reviewed, rel=rel)
        target = folder / "build" / f"round-{reviewed + 1}.md"
        return prompt, target, target.is_file() and state["built"] == reviewed + 1
    if task == "direct":
        # The person's words, or an answer asked again, and nothing else (`direction_text()`,
        # which `_task()` adds): filed as a `decided` reply is (273 R4).
        target = folder / "build" / f"round-{reviewed + 1}.md"
        return "", target, target.is_file() and state["built"] == reviewed + 1
    # mend: the stops a run mends itself, once each: a reviewer resumed to give one verdict first,
    # the approver one decision, the arbiter resumed to answer in its shape, the builder resumed
    # for its evidence, or a new behaviour check for its own.
    if role == "approver":
        carried = [p[len(UNCARRIED) + 2 :] for p in state["problems"] if p.startswith(UNCARRIED)]
        if carried:
            told = prompt_part("mend", "confirm", problems="; ".join(carried))
            return told, folder / "decision.md", False
        if NO_REASON in state["problems"]:
            return prompt_part("mend", "reason"), folder / "decision.md", False
        risky = [p[len(NO_RISK) + 2 :] for p in state["problems"] if p.startswith(NO_RISK)]
        if risky:
            told = prompt_part("mend", "risk", problems="; ".join(risky))
            return told, folder / "decision.md", False
        late = unanswered(folder / "decision.md", DECISION_RE)
        return (
            prompt_part("mend", "no-decision" if late else "decision"),
            folder / "decision.md",
            False,
        )
    if role == "arbiter":
        where = f"reviews/round-{reviewed}/{VERIFIED}"
        found = [p for p in state["problems"] if p.startswith(where)]
        return (
            prompt_part("mend", "arbitrate", problems="; ".join(found)),
            folder / "reviews" / f"round-{reviewed}" / VERIFIED,
            False,
        )
    if verdict_mend(folder, state, role):
        reply = folder / "reviews" / f"round-{reviewed}" / f"{role}.md"
        return reviewer_told(state["problems"], folder, reply), reply, False
    if role == "builder":
        where = f"build/round-{state['built']}.md"
        return evidence_mend(state["problems"], where), folder / where, False
    if role in evidence.RUNS_THE_CHANGE:
        where = f"reviews/round-{reviewed}/{role}.md"
        return (
            head + prompt_part("review", "main", round=reviewed) + " "
            + evidence_mend(state["problems"], where),
            folder / where,
            False,
        )  # fmt: skip
    return (
        f"only the builder and {', '.join(evidence.RUNS_THE_CHANGE)} owe evidence; a reviewer, "
        "the approver and the arbiter are mended to answer in their shape"
    )


def _reask_prompt(
    root: Path, folder: Path, state: dict, role: str, head: str, rel: str
) -> tuple[str, Path, bool] | str:
    """A reask's prompt (264), for a fresh session of `role`: its own task's prompt for the stop's
    round (the builder's `reask` part, which builds nothing new), then what the script found in
    its last reply, as that role's mend words it; and the file the mend writes, written over. Only
    for a role `verdicts` names in a `reask` stop's `reask`."""
    if state["next"] != "stop" or state.get("way") != REASK or role not in state.get(REASK, []):
        return f"verdicts says {state['next']!r}, not a reask for {role}"
    reviewed = state["rounds"][-1]["round"] if state["rounds"] else 0
    if role == "builder":
        where = f"build/round-{state['built']}.md"
        told = evidence_mend(state["problems"], where)
        own = prompt_part("reask", "builder", rel=rel, round=state["built"])
        return f"{head}{own} {told}", folder / where, False
    if role in ("approver", "arbiter"):
        task = "approve" if role == "approver" else "arbitrate"
        own = _task_prompt(
            root, folder, {**state, "next": task, "round": reviewed}, task, role, None
        )
        mend = _task_prompt(root, folder, state, "mend", role, None)
        if isinstance(own, str) or isinstance(mend, str):
            return own if isinstance(own, str) else mend
        return f"{own[0]}\n\n{mend[0]}", mend[1], False
    where = f"reviews/round-{reviewed}/{role}.md"
    reply = folder / where
    told = reviewer_told(state["problems"], folder, reply)
    return f"{head}{prompt_part('review', 'main', round=reviewed)} {told}", reply, False


# Each problem's marker and the cause it is (290 R3), the first that a problem holds naming it, so
# a more specific marker comes before one it holds (`READ_NOT_RUN` before `CITED_NEVER_RAN`).
MEND_MARKERS = (
    (NO_DECISION, "decision-lines"), (UNCARRIED, "uncarried-default"), (NO_REASON, "no-reason"),
    (NO_RISK, "no-reason"), (UNRUN_MARK, "unrun"), ("holds no VERDICT", "verdict-lines"),
    (NO_CHANGE_LINE, "change-lines"),
    (evidence.EVIDENCE_NO_SECTION, "no-evidence"),
    (evidence.EVIDENCE_CITES_NOTHING, "no-evidence"), (evidence.EVIDENCE_NO_RECORD, "no-record"),
    (evidence.READ_NOT_RUN, "read-cited"), (evidence.CITED_REFUSED, "refused"),
    (evidence.CITED_HOOK_REFUSED, "hook-refused"),
    (evidence.CITED_COPIED, "copied"), (evidence.CITED_NEVER_RAN, "never-run"),
    (evidence.CITED_NO_EXIT, "no-exit"), (evidence.CITED_PART_RUN, "part-run"),
    (evidence.CITED_RED_RUN, "red-run"),
)  # fmt: skip


def replaced_digest(target: Path, root: Path | None = None) -> str | None:
    """The digest of the citations of the reply at `target` (`evidence.citations_digest()`),
    which a mending session is about to write over (337 R6); None when it has no `## Evidence`
    or can't be read. The reply was filed through `_placeholders()`, and, given `root`, each
    citation is redacted by the base branch's `[evidence] redact` as the judge redacts it (354),
    so its keys are the ones the judge computes."""
    try:
        cited = evidence.cited_commands(target.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError):
        return None
    if cited is None:
        return None
    shapes = evidence_redact(root) if root is not None else ()
    return evidence.citations_digest([evidence._redacted(c, shapes) for c in cited])


def mend_causes(role: str, problems: list[str]) -> list[str]:
    """The causes of a mend or reask of `role` answering `problems` (290 R3): each problem's
    `MEND_MARKERS` cause, every arbiter problem `arbiter-answers`, one of no known shape `other`,
    and `other` alone when no problem names the reply. Each cause once, in `MEND_CAUSE_NAMES`
    order. Pure: `agent` records it in `runs/mend-causes`, which nothing in the run reads."""
    found = {
        "arbiter-answers"
        if role == "arbiter"
        else next((cause for marker, cause in MEND_MARKERS if marker in p), "other")
        for p in problems
    } or {"other"}
    return [c for c in MEND_CAUSE_NAMES if c in found]


def never_ran_line(root: Path, folder: Path, mend: str, target: Path, finding: dict) -> str:
    """One line of the never-ran record (490 R1, R3) for `finding`, a citation of the reply at
    `target` its mend `mend` (its `runs/mended` line) answers (`evidence.never_ran_findings()`):
    JSON on one line, the citation and each call named as the evidence record writes them,
    through `_own_folder()` and `_placeholders()`, each credential shape and each match of the
    base branch's `[evidence] redact` as `<redacted>`. Pure but for the base branch's config."""
    shapes = evidence_redact(root)

    def recorded(text: str) -> str:
        redacted = evidence._redacted(text, shapes)
        return _placeholders(_own_folder(redacted, folder.name), root)

    row = {
        "mend": mend,
        "reply": target.relative_to(folder).as_posix(),
        "cited": recorded(finding["cited"]),
        "shape": finding["shape"],
        "named": [recorded(n) for n in finding["named"]],
    }
    return json.dumps(row, ensure_ascii=False) + "\n"


def mend_problems(
    root: Path, folder: Path, cfg: dict, state: dict, task: str, target: Path
) -> list[str]:
    """The problems a mend or reask of the reply at `target` answers: those of the verdict state
    its prompt is built from (`state`, the build loop's; `land_verdict()`'s for a landing) that
    start with its path, the rule `evidence_mend()` keeps (290 R3)."""
    if task in LAND_TASKS:
        state = landing.land_verdict(root, folder, cfg, land_round(folder))
    if task in PATCH_TASKS:
        state = patch_verdicts(root, folder, cfg)
    where = target.relative_to(folder).as_posix()
    return [p for p in state["problems"] if p.startswith(where)]


def evidence_mend(problems: list[str], where: str) -> str:
    """The evidence mend's prompt for the reply at `where`, naming every problem found in it
    (those starting with its path), joined by `; `, and no other reply's."""
    return prompt_part(
        "mend", "evidence", problems="; ".join(p for p in problems if p.startswith(where))
    )


def _land_task(root: Path, folder: Path, task: str, role: str) -> tuple[str, Path, bool] | str:
    """The landing's prompts: the builder, resumed, resolving the files a rebase left conflicted,
    or making the fix the person asked for at landing (`build/land-<n>.ask.md`); the resolver in a
    fresh session of its own (`train-resolve`), told every change in the train, its spec and its
    diff, for a conflict while stacking; a reviewer
    reading the change's diff from the commit the round rebased it onto (`_land_diff()`); the
    arbiter on what they asked for, against that diff. Each reply goes under
    `reviews/land-<n>/`, the builder's and the resolver's to `build/land-<n>.md`."""
    n = land_round(folder)
    if not n:
        return "no landing round is under way: run land first"
    rel = folder.relative_to(root).as_posix()
    head = prompt_part("common", "head", rel=rel, root=root) + " "
    where = folder / "reviews" / f"land-{n}"
    base = _base(root) or "the base branch"
    if task == "resolve":
        files = _conflicted(root)
        if not files:
            return "no conflicted file: run resolve first"
        prompt = prompt_part("resolve", "main", files=", ".join(files))
        if INBOX.as_posix() in files:
            text = (folder / "intent.md").read_text(encoding="utf-8")
            ids = [*frontmatter_ids(text, "idea"), *frontmatter_ids(text, "fixes")]
            gone = [*ids, *named_nits(root, folder)]
            if gone:
                prompt += " " + prompt_part(
                    "resolve", "gone", gone=", ".join(dict.fromkeys(gone)), inbox=INBOX.as_posix()
                )
        return (
            f"{prompt}\n\n{check_line(folder)}",
            folder / "build" / f"land-{n}.md",
            False,
        )
    if task == "train-resolve":
        files = _conflicted(root)
        if not files:
            return "no conflicted file: run resolve --onto first"
        named = landing.train_names(root, folder)
        if named is None:
            return f"no train names {folder.name}: run train --begin first"
        state, _ = named
        listed = []
        for name in state["order"]:
            each = state["changes"][name]
            if each.get("ejected") or not each.get("pre"):
                continue
            rel_each = f"{work_rel(root)}/{name}"
            intent = _git(root, "show", f"{each['pre']}:{rel_each}/intent.md") or ""
            title = next(
                (ln[2:].strip() for ln in intent.splitlines() if ln.startswith("# ")), name
            )
            spec = "spec.md" if frontmatter(intent).get("tier") == "2" else "intent.md"
            this = " " + prompt_part("train-resolve", "this") if name == folder.name else ""
            listed.append(
                prompt_part(
                    "train-resolve",
                    "change",
                    name=name,
                    this=this,
                    title=title,
                    pre=each["pre"],
                    rel=rel_each,
                    spec=spec,
                )  # fmt: skip
            )
        main = prompt_part(
            "train-resolve", "main", count=len(listed), base=base, change=folder.name,
            files=", ".join(files),
        )  # fmt: skip
        # A modify/delete conflict: which side deleted the file and where its content went.
        for each in deleted_sides(root):
            main += " " + prompt_part(
                "train-resolve", "deleted", path=each["path"], side=each["side"],
                commit=(each["commit"] or "a commit git didn't find")[:12], base=each["base"][:12],
                kept=each["kept"], stage=each["stage"], moved=", ".join(each["moved"]) or "none",
            )  # fmt: skip
        return (
            head + main + "\n" + "\n".join(listed) + f"\n\n{check_line(folder)}",
            folder / "build" / f"land-{n}.md",
            False,
        )
    if task == "land-checks":
        # Only the step the train names (185 R6): a live train's change whose `checks.md` changed
        # since the yes, every changed command on the read-only list, and no current judgement.
        named = landing.train_names(root, folder)
        if named is None:
            return f"no train under way names {folder.name}: land-checks judges a train's change"
        cleared = landing.checks_clearance(root, folder, named[1])
        if cleared["step"] != "checks":
            return f"the train names no judgement of {folder.name}'s checks: {cleared['why']}"

        def listed(checks: list[dict]) -> str:
            return "; ".join(f"{c['name']}: {json.dumps(c['command'])}" for c in checks) or "none"

        main = prompt_part(
            "land-checks", "main", approved=listed(cleared["approved"]),
            current=listed(cleared["current"]), changed=listed(cleared["changed"]),
            removed=listed(cleared["removed"]),
        )  # fmt: skip
        return head + main, land_checks_path(folder, n), False
    if task == "land-mend":
        cfg, _ = load_config(root)
        state = landing.land_verdict(root, folder, cfg, n)
        if state["next"] != "mend" or role not in state.get("mend", []):
            return f"land-verdicts says {state['next']!r}, not a mend for {role}"
        if role == "arbiter":
            gone = [p for p in state["problems"] if p.startswith(f"reviews/land-{n}/{VERIFIED}")]
            told = prompt_part("mend", "arbitrate", problems="; ".join(gone))
            return told, where / VERIFIED, False
        reply = where / f"{role}.md"
        if unrun_told(state["problems"], f"reviews/land-{n}/{role}.md") or verdict_unread(reply):
            return reviewer_told(state["problems"], folder, reply), reply, False
        planned = _land_task(root, folder, "land-review", role)
        if isinstance(planned, str):
            return planned
        told = evidence_mend(state["problems"], f"reviews/land-{n}/{role}.md")
        return planned[0] + " " + told, planned[1], False
    if task == "land-reask":
        # A fresh session of the role (264 R8), told its own landing task and what the script
        # found: the reviewer's `land-review`, the arbiter's `land-arbitrate`.
        cfg, _ = load_config(root)
        state = landing.land_verdict(root, folder, cfg, n)
        if state["next"] != REASK or role not in state.get(REASK, []):
            return f"land-verdicts says {state['next']!r}, not a reask for {role}"
        own = _land_task(
            root, folder, "land-arbitrate" if role == "arbiter" else "land-review", role
        )
        if isinstance(own, str):
            return own
        if role == "arbiter":
            gone = [p for p in state["problems"] if p.startswith(f"reviews/land-{n}/{VERIFIED}")]
            told = prompt_part("mend", "arbitrate", problems="; ".join(gone))
        else:
            told = reviewer_told(state["problems"], folder, where / f"{role}.md")
        return f"{own[0]} {told}", own[1], False
    if task == "land-review":
        if role not in REVIEWERS:
            return f"land-review needs --role, one of {', '.join(REVIEWERS)}"
        marker = folder / "runs" / "land-resolved"
        said = marker.read_text(encoding="utf-8").splitlines() if marker.is_file() else []
        if said[2:3] == [landing.REPLAYED]:
            why = prompt_part("land-review", "replayed")
        elif marker.is_file():
            why = prompt_part("land-review", "resolved", round=n)
        else:
            why = prompt_part("land-review", "clean")
        what = prompt_part("land-review", "rebased", base=base, why=why)
        if (diff := _land_diff(root, base)) is None:
            return _NO_FORK.format(base=base)
        return (
            head + prompt_part("land-review", "main", round=n, what=what, diff=diff),
            where / f"{role}.md",
            False,
        )
    reviews = {}
    for file in where.glob("*.md"):
        lines = file.read_text(encoding="utf-8").splitlines()
        found = opening(lines, VERDICT_RE) if file.name != VERIFIED else None
        if found:
            at, m = found
            changes = [c.group(1) for c in map(CHANGE_RE.match, lines[at + 1 :]) if c]
            reviews[file.stem] = {"verdict": m.group(1), "changes": changes}
    asked = [f"- {i}: {name}: {c}" for i, name, c in asked_changes(reviews)]
    if not asked:
        return f"landing round {n} asks for no change: there is nothing to verify"
    if (diff := _land_diff(root, base)) is None:
        return _NO_FORK.format(base=base)
    return (
        head + prompt_part("land-arbitrate", "main", round=n, diff=diff) + "\n" + "\n".join(asked),
        where / VERIFIED,
        False,
    )


_NO_FORK = "no fork point between {base} and HEAD: the landing can't be reviewed"


def _land_diff(root: Path, base: str) -> str | None:
    """The diff a landing round's reviewers and arbiter read: from the commit the round rebased
    the change onto, `HEAD`'s merge base with the base branch, which a later move of the branch
    leaves where it is (the amend that adds the landing's record keeps `HEAD`'s parent). Never
    the branch's tip, where a commit that landed since reads as one the change deleted: None when
    there is no merge base, for the caller to refuse (`_NO_FORK`)."""
    fork = _git(root, "merge-base", base, "HEAD")
    named = read_train(root)
    stacked_on = ((named or {}).get("changes") or {}).get(current_branch(root), {}).get("on")
    if named and stacked_on and current_branch(root) in landing.train_live(named):
        # In a train the round stacked the change on the one before it, whose own changes are
        # never this change's to review: the diff starts where its own commits do.
        fork = stacked_on
    if not fork:
        return None
    return prompt_part("common", "land-diff", fork=fork, base=base)


def _file_draft(root: Path, folder: Path, reply: str) -> dict:
    """Write a spec-writer's reply as `runs/spec-draft.md` and `runs/spec-questions.md`, each over
    the last draft's, and say where: `questions` is None, and its old file gone, when the reply
    has no separator, so a revision never shows the questions of the draft before it."""
    preamble, draft, questions = split_draft(reply)
    path = folder / SPEC_QUESTIONS
    for text, to in ((draft, folder / SPEC_DRAFT), (questions, path)):
        if text is None:
            to.unlink(missing_ok=True)
        else:
            end = "" if text.endswith("\n") else "\n"
            to.write_text(text + end, encoding="utf-8", newline="\n")
    shown = path.relative_to(root).as_posix() if questions is not None else None
    return {"questions": shown, "preamble": preamble, "preview": _spec_preview(root, folder)}


def _spec_preview(root: Path, folder: Path) -> str | None:
    """The spec draft's `## Requirements`, the part the gate's yes approves, as its WAIT's dialog
    preview (210), cut against `runs/spec-draft.md`, which holds the rest. None with no draft."""
    path = folder / SPEC_DRAFT
    if not path.is_file():
        return None
    return _requirements_preview(path.read_text(encoding="utf-8"), path.relative_to(root))


def _requirements_preview(text: str, path: Path) -> str:
    """`text`'s `## Requirements` section, heading and all, cut to `PREVIEW_LINES` against `path`;
    a line saying it has none when it has none."""
    body = _section(text, "## Requirements").strip("\n")
    if not body:
        return f"{path.as_posix()} has no ## Requirements section"
    return _preview_cut(f"## Requirements\n\n{body}", path.as_posix())


@memo_call
def cmd_agent(
    root: Path,
    ident: str,
    task: str,
    role: str | None,
    decided: str | None,
    revise: str | None = None,
    recheck: bool = False,
) -> int:
    """Run one agent for one step of the change's loop, as a session of its own in the change's
    worktree, and file its reply: the builder resumed with its context for a rework, an answer or
    a mend, the spec-writer for a revision or a recheck of its draft, every other agent a fresh
    session, a reask (264) a fresh one never recorded as the role's, so its next step resumes the
    one that did the work. Writes only in the change's folder: the reply, `runs/<agent>.sessions`,
    the run's figures in `runs/costs.jsonl`, and, for a reply that owes evidence
    (`EVIDENCE_ROLES`), its evidence record (`write_evidence_record()`), with the records ledger's
    line. A failed session files no reply, only its figures when it reported any, and is
    reported, never retried. A session of a role that edits (`EDITS_ROLES`) that changed a
    `WATCHED` file is a `problem` naming it, its reply filed, with the vouched `runs/edited.md`
    (`session_edits()`)."""
    state, refusal = run_state.loop_state(root, ident, None)
    if refusal:
        return emit({"refusals": [refusal]}, 1)
    cfg, _ = load_config(root)
    folder, _ = find_change(root, ident)
    if task == "train-resolve" and role not in (None, "resolver"):
        why = f"train-resolve runs the resolver, never the {role}: drop --role, or pass resolver"
        return emit({"refusals": [why]}, 1)
    if task == "land-checks" and role not in (None, "approver"):
        why = f"land-checks runs the approver, never the {role}: drop --role, or pass approver"
        return emit({"refusals": [why]}, 1)
    role = role or TASK_ROLE.get(task)
    if task == "review" and role not in REVIEWERS:
        return emit({"refusals": [f"review needs --role, one of {', '.join(REVIEWERS)}"]}, 1)
    if task == "land-mend" and role is None:
        why = "land-mend needs --role: one `land-verdicts` names in `mend`"
        return emit({"refusals": [why]}, 1)
    if task == "mend" and role is None:
        why = "mend needs --role: one `verdicts` names in `mend`"
        return emit({"refusals": [why]}, 1)
    # A patch round is the person's (456 R11, R23): never autopilot's, each step in its turn.
    if task in PATCH_TASKS:
        if autopilot_running(root):
            return emit({"refusals": [NO_PATCH_AUTOPILOT]}, 1)
        if task == "patch-review" and role not in REVIEWERS:
            why = f"patch-review needs --role, one of {', '.join(REVIEWERS)}"
            return emit({"refusals": [why]}, 1)
        if task == "patch-mend" and role is None:
            why = "patch-mend needs --role: one `patch-verdicts` names in `mend`"
            return emit({"refusals": [why]}, 1)
    # A reask is a paid session the person's yes named (264 R6): never autopilot's, never out of
    # turn, and once a role a round.
    if task in (REASK, "land-reask"):
        named = "verdicts" if task == REASK else "land-verdicts"
        if role is None:
            return emit({"refusals": [f"{task} needs --role: one `{named}` names in `reask`"]}, 1)
        if autopilot_running(root):
            why = f"{task} is a paid session behind the person's prompt: autopilot never asks one"
            return emit({"refusals": [why]}, 1)
    if task == REASK and (role, mend_round(state, role)) in reasked(folder):
        why = f"{role} was asked afresh once in round {mend_round(state, role)}: ship it by hand"
        return emit({"refusals": [why]}, 1)
    if task == "mend" and (role, mend_round(state, role)) in mended(folder):
        why = f"{role} was mended once in round {mend_round(state, role)}: a second is a stop"
        return emit({"refusals": [why]}, 1)
    # A mend answers the stop `verdicts` names, for a role it names: never a landing round's
    # reply, which `land-mend` mends under `reviews/land-<n>/`.
    if task == "mend" and not (
        state["next"] == "stop" and state.get("way") == "mend" and role in state["mend"]
    ):
        return emit({"refusals": [f"verdicts says {state['next']!r}, not a mend for {role}"]}, 1)
    if task == "decided" and not decided:
        return emit({"refusals": ["decided needs --decision D<n>"]}, 1)
    if (revise or recheck) and task != "spec":
        return emit({"refusals": ["--revise and --recheck are for --task spec"]}, 1)
    # Design notes git doesn't ignore never reach a session, which a commit could then take (486).
    if task == "spec" and (why := notes_refusal(root, root / CHANGE_NOTES)):
        return emit({"refusals": [why]}, 1)
    planned = _task(root, folder, state, task, role, decided, revise, recheck)
    if isinstance(planned, str):
        return emit({"refusals": [planned]}, 1)
    prompt, target, append = planned
    # A mend's causes are the stop it answers, read before its session changes the reply (290).
    mending = task in ("mend", "land-mend", REASK, "land-reask", "patch-mend")
    # The patch round a patch task works on (456).
    patching = (patch_state(root, folder) or {}).get("round") if task in PATCH_TASKS else None
    # And what it writes over, known by its citations' digest before it is gone, so the judge can
    # tell a reply that repeats it (337 R6).
    replaced = replaced_digest(target, root) if mending else None
    if mending:
        causes = mend_causes(role, mend_problems(root, folder, cfg, state, task, target))
    # And each citation it refused as never ran, judged before the session writes over the reply
    # (490 R1), for the retrospective alone.
    never_ran = (
        evidence.never_ran_findings(root, folder, target, role)
        if mending
        and role in evidence.EVIDENCE_ROLES
        and "never-run" in causes
        and target.is_file()
        else []
    )
    # A mend or reask of a reply whose session couldn't run its commands holds its session whole,
    # so it waits for room and none of its commands can be refused for it (419 R11).
    starved = (
        mending
        and role in REVIEWERS
        and target.relative_to(folder).as_posix() in unrun_replies(root, folder)[0]
    )
    # Under autopilot alone, the spec-writer, builder and approver are asked to name a contract
    # they'd break or relax (R20), which holds the change.
    if task in CONTRACT_TASKS and autopilot_running(root):
        prompt += "\n\n" + autopilot_part(task, policy_doc(root))
    # The file the approver judges, hashed before it reads it: the record's first line.
    judged = landing.checks_sha(folder)[:16] if task == "land-checks" else None
    shooting = role in UI_REVIEWERS and task in ("review", "land-review", REASK, "land-reask")
    if shooting and not ui_complete(cfg["ui"]):
        return emit({"refusals": ["the base branch's [ui] needs serve, shoot and paths"]}, 1)
    # The docs reviewer reads the base branch's list, and the lines the diff left stale.
    reviewing = ("review", "land-review", REASK, "land-reask")
    if role == "docs" and task in reviewing and (base := _base(root)):
        prompt += docs_prompt(root, base)
    sessions = folder / "runs" / f"{agent_name(role)}.sessions"
    resumed = (role == "builder" and task in RESUMES) or bool(
        task == "spec" and (revise or recheck)
    )
    resumed = resumed or (task == "mend" and verdict_mend(folder, state, role))
    # An upgraded run's first build carries on the builder that raised the upgrade.
    upgrade = state.get("upgraded")
    at_p = bool(upgrade) and state["next"] == "build" and state["round"] == upgrade["round"]
    resumed = resumed or (task == "build" and at_p)
    resumed = resumed or bool(
        task == "land-mend" and (role == "arbiter" or starved or verdict_unread(target))
    )
    # A patch round's mend resumes the session that wrote the reply (456 R11).
    resumed = resumed or task == "patch-mend"
    if resumed:
        # A run in flight across the rename holds its arbiter's session under the old name.
        old = [k for k, v in RENAMED.items() if v == agent_name(role)]
        if not sessions.is_file() and old and (sessions.parent / f"{old[0]}.sessions").is_file():
            sessions = sessions.parent / f"{old[0]}.sessions"
        ids = sessions.read_text(encoding="utf-8").split() if sessions.is_file() else []
        if not ids:
            first = {"builder": "build", "spec-writer": "spec", "approver": "approve",
                     "arbiter": "arbitrate"}.get(role, "review")  # fmt: skip
            return emit({"refusals": [f"no {role} session to resume: run --task {first} first"]}, 1)
        session, how = ids[-1], "--resume"
    else:
        session, how = str(uuid.uuid4()), "--session-id"
    meta = frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    tier = int(meta["tier"]) if meta.get("tier", "").isdigit() else None
    # The round the session works on, none at the landing or in a patch round.
    if task in LAND_TASKS or task in PATCH_TASKS:
        rnd = None
    elif task in ("mend", REASK):
        rnd = mend_round(state, role)
    elif task in ("decided", "direct"):
        rnd = state["round"] or state["built"]
    else:
        rnd = state["round"]
    # Its model and effort, kept from its start by a resume (454 R5); never Fable under autopilot
    # (R13), and never a row added to a record the script didn't write.
    model, effort, model_from = started_as(
        root, folder, session, resumed, role, cfg, tier, state["depth"], rnd
    )
    if is_fable(model) and autopilot_running(root):
        why = f"autopilot never runs a session on Fable: the {role} would run on {model}"
        return emit({"change": folder.name, "task": task, "role": role, "problem": why}, 1)
    if not resumed and (why := _unvouched_refusal(root, folder, folder / SESSION_STARTS)):
        return emit({"refusals": [why]}, 1)
    # A step's session never starts into memory pressure from outside the factory (468 R6, R7):
    # one reading, after every refusal and before any hold, and under outside pressure the
    # change parks for the round `verdicts` named, writing nothing else.
    if task in TASK_STEP and outside_pressure(_agent_reading(root)):
        out = {"change": folder.name, "task": task, "role": role, "round": state["round"]}
        mine = role if task == "review" else None
        return parking._agent_busy(root, folder, state["round"], cfg, out, mine)
    # The session's weight in the machine's pool (355 R4), taken once nothing that needs no hold
    # is left to refuse it, before the screenshots and anything the run records, and held until
    # the session ends; past the wait, a problem, the folder as it was but for the wait's row
    # (R8, 359 R10).
    level = "land" if task in LAND_TASKS else "normal"
    hold = ExitStack()
    try:
        hold.enter_context(
            agent_hold(
                root,
                cfg["machine"],
                folder.name,
                "ui-agent" if shooting else "agent",
                level,
                record=folder,
                whole=starved,
            )
        )
    except SlotWaitExpired as e:
        out = {"change": folder.name, "task": task, "role": role}
        return emit({**out, "problem": _agent_wait_problem(e)}, 1)
    with hold:
        if shooting:
            rnd = state["round"] if task == "review" else mend_round(state, role)
            label = f"land-{land_round(folder)}" if task in LAND_TASKS else f"round-{rnd}"
            # With per-command holds the session holds nothing, so the screenshots, which run
            # outside it, hold a UI reviewer's weight of their own, let go before `claude`
            # starts (363 R10); under the fallback the session's hold covers them.
            try:
                with (
                    machine_slots(
                        root,
                        cfg["machine"],
                        folder.name,
                        "ui-agent",
                        level,
                        step="shots",
                        record=folder,
                    )  # fmt: skip
                    if AGENT_HOLD.get("commands") is not None
                    else nullcontext()
                ):
                    paths, record = shots(root, folder, label, cfg["ui"], role)
            except SlotWaitExpired as e:
                out = {"change": folder.name, "task": task, "role": role}
                return emit({**out, "problem": _agent_wait_problem(e)}, 1)
            if record["problem"]:
                why = f"the screenshots failed, so the {role} review doesn't run blind: "
                return emit({"refusals": [why + record["problem"]], "shots": record}, 1)
            base = _base(root)
            changed = _changed_paths(root, base) if base else []
            prompt += (
                f" Screenshots: {', '.join(p.as_posix() for p in paths)}. "
                f"Changed: {', '.join(changed) or 'nothing'}."
            )
        # Autopilot never runs `start`, so the first agent of a run records `closes:` (219): the
        # last check that can refuse, so a refused agent leaves no session and no landing step
        # (228 R6).
        try:
            record_closes(root, folder)
        except OSError as e:
            return emit(
                {"refusals": [f"couldn't record the intent's closes: in the ledger: {e}"]}, 1
            )
        # What a new session starts with, before it runs (454 R5): the last check that can refuse.
        if not resumed:
            row = {"session": session, "role": role, "model": model, "effort": effort,
                   "model_from": model_from}  # fmt: skip
            # A row the ledger can't take is left out: its resume then runs as one with no
            # row, on `model_for()`'s model and no effort (R5), never a stop.
            with suppress(OSError):
                record_session_start(root, folder, row)
        # A reask's session is never the role's to resume (264 R5): its next step resumes the one
        # that did the work.
        if not resumed and task not in (REASK, "land-reask"):
            sessions.parent.mkdir(parents=True, exist_ok=True)
            with sessions.open("a", encoding="utf-8", newline="\n") as f:
                f.write(session + "\n")
        # Once nothing is left to refuse it, the landing's step this session takes.
        if task in LAND_TASK_STEP:
            _record_land(root, folder, LAND_TASK_STEP[task])
        elif task in ("mend", REASK):
            step_before = _record_mend(folder, mend_round(state, role), role)
        argv = ["claude", "-p", prompt, "--agent", f"sdlc-factory:{agent_name(role)}"]
        argv += ["--model", model, *effort_args(effort), "--permission-mode", cfg["mode"]]
        argv += ["--output-format", "stream-json", "--verbose", how, session]
        # What the run is for, fixed now, from the task, its round and the rows before it (174).
        where = {"land": land_round(folder)} if task in LAND_TASKS else {"round": rnd}
        if patching is not None:
            where = {"round": None, "patch": patching}
        first = state.get("first") or 1
        rnd, land = where.get("round"), where.get("land")
        purpose = purpose_of(task, role, rnd, first, land, cost_rows(folder))
        tagged = {"purpose": purpose, "task": task, **where}
        # What the person and the script alone write, as the session finds it, for an agent that
        # can edit: read again the moment it ends, before the script writes anything (276).
        watched = watched_texts(folder) if role in EDITS_ROLES else None
        # The person's writes so far, so words told during the session and removed by it are seen.
        rows_before = len(person_rows(root, folder)) if watched is not None else None
        started = _utc_now()
        # The session starts, so the park in front of its step is done (468 R9), but a sibling
        # reviewer's (478).
        parking.drop_agent_park(folder, task, role, rnd)
        # A fresh review after a reply unrun by memory held outside the factory is recorded as
        # it starts, once a role a round, never a mend (468 R13).
        rerun = task == "review" and _outside_rerun_due(root, folder, target, role, rnd)
        if rerun:
            _append_line(folder / MENDED, f"{role} {rnd} {OUTSIDE}")
        # A stand-in for `_claude()` may give four values: no stream, so no record (R6).
        code, replies, problem, figures, *streamed = _claude(argv, root)
        # What the audit of the session's commands found (363 R11): a note, never a problem.
        note = AGENT_HOLD.get("note")
    edited = (
        session_edits(root, folder, role, task, session, watched, rows_before) if watched else None
    )
    calls = streamed[0] if streamed else None
    if figures:
        record_cost(folder, session, role, model, figures, started, _utc_now(), tagged,
                    effort=effort, model_from=model_from)  # fmt: skip
    out = {"change": folder.name, "task": task, "role": role, "model": model, "session": session}
    out["effort"] = effort if effort_args(effort) else None
    out.update(to=target.relative_to(root).as_posix() if target else None, exit=code)
    if task == "spec":
        # The notes the prompt named, if any (486 R5): never on a recheck.
        sent = (root / CHANGE_NOTES).is_file() and (bool(revise) or not recheck)
        out["notes"] = CHANGE_NOTES.as_posix() if sent else None
    if note:
        out["note"] = note
    if problem:
        if task in ("mend", REASK):
            _unrecord_mend(folder, step_before)
        if rerun:
            # The rerun didn't happen, so it is still owed (468 R13).
            _drop_line(folder / MENDED, f"{role} {rnd} {OUTSIDE}")
        return emit({**out, "problem": "; ".join(p for p in (problem, edited) if p)}, 1)
    target.parent.mkdir(parents=True, exist_ok=True)
    # The last reply that holds the role's answer, else the last: a background task's notice
    # answered after the verdict never replaces it (`holds()`). `replies[-1]` is safe: `_claude()`
    # returns a non-empty list whenever it returns no problem.
    reply = next((r for r in reversed(replies) if holds(role, r, task)), replies[-1])
    # The reply is committed with the change: an agent quoting a command's output never files
    # this machine's paths, only the marks (`_placeholders()`), cites its own change's folder by
    # its full name (`_own_folder()`), and holds no shape the repo's scan refuses (`_defused()`),
    # nor one the host's `[evidence] redact` names, as its record writes it (`_host_redacted()`).
    reply = _host_redacted(_placeholders(_own_folder(reply, folder.name), root), root)
    if task == "spec":
        return emit({**out, **_file_draft(root, folder, reply)})
    text = reply if reply.endswith("\n") else reply + "\n"
    if judged:
        text = f"Judged: {judged}\n\n{text}"
    before = target.read_text(encoding="utf-8") if append else None
    if before is not None:
        text = before + ("" if before.endswith("\n") else "\n") + "\n" + text
    target.write_text(text, encoding="utf-8", newline="\n")
    # A round only answers wrote is recorded, so its review reads what they changed (257).
    if task == "decided":
        out["answered"] = record_answer(root, folder, target, decided, before)
    # The directions and answers the prompt carried, recorded for the round the reply went to,
    # so the session is never sent them again (273 R3); words written mid-session wait.
    sent = state.get("directing") or []
    m = re.fullmatch(r"round-(\d+)\.md", target.name) if sent and _builds(task, role) else None
    if m and record_directed(root, folder, int(m.group(1)), sent):
        out["directed"] = sent
    # What the session ran, from its own stream, beside the reply that owes evidence for it: a
    # record that can't be written is noted in `runs/unrecorded`, and the reply stops (280).
    if role in evidence.EVIDENCE_ROLES and evidence.evidence_record(folder, target) is not None:
        out["evidence"] = evidence._record_evidence(
            root, folder, target, session, task, calls, replaced
        )
    # Whether a reviewer's session could run its commands, from its own stream: its line in
    # `runs/unrun` dropped, and added only when this run's session couldn't (419 R7).
    if role in REVIEWERS and task in (*reviewing, "mend", "land-mend"):
        why = unrun_reply(calls, reply)
        _note_unrun(root, folder, target, why)
        if why:
            out["unrun"] = why
    # A patch round's fix, counted so its next red gate goes back to the builder at most twice.
    if task == "patch-fix":
        with patch_path(folder, patching, "fixes").open("a", encoding="utf-8", newline="\n") as f:
            f.write(f"fix-{patch_fixes(folder, patching) + 1}\n")
    if mending:
        landed = task in LAND_TASKS
        rnd = f"land-{land_round(folder)}" if landed else mend_round(state, role)
        rnd = f"patch-{patching}" if patching is not None else rnd
        kind = f" {REASK}" if task in (REASK, "land-reask") else ""
        with (folder / MEND_CAUSES).open("a", encoding="utf-8", newline="\n") as f:
            f.write(f"{role} {rnd}{kind} {','.join(causes)}\n")
        if never_ran:
            with (folder / NEVER_RAN).open("a", encoding="utf-8", newline="\n") as f:
                for finding in never_ran:
                    f.write(never_ran_line(root, folder, f"{role} {rnd}{kind}", target, finding))
        with (folder / MENDED).open("a", encoding="utf-8", newline="\n") as f:
            f.write(f"{role} {rnd}{kind}\n")
    # The reply is filed for the person to read, and the run stops on the edit (276).
    if edited:
        return emit({**out, "problem": edited}, 1)
    # The approver's decision ends the build: a line the repo's scan would refuse, anywhere in
    # the folder the change will commit, is said now, not first at the landing's gate.
    if task == "approve" and (lines := forbidden_lines(folder, root)):
        why = f"the folder holds lines the repo's scan refuses: {', '.join(lines[:5])}"
        more = f" and {len(lines) - 5} more" if len(lines) > 5 else ""
        return emit(
            {**out, "problem": why + more + f"; factory.py defuse {folder.name.split('-', 1)[0]}"},
            1,
        )
    return emit(out)


@command(
    "agent",
    "run one agent session for a step, and file its reply",
    arg("id", nargs="?", help="the change; none for autopilot's wave and intent"),
    arg("--task", choices=[*TASKS, *AUTOPILOT_TASKS], required=True),
    arg("--seed", help="the seed an intent is drafted for, for --task intent"),
    arg("--role", choices=[*REVIEWERS, "builder", "approver", "arbiter", "resolver"]),
    arg("--decision", help="the decided ledger id, for --task decided"),
    arg("--revise", help="the person's revision in decisions.md (R1), for spec"),
    arg("--recheck", action="store_true", help="send a spec draft back once"),
)
def cli_agent(root: Path, args) -> int:
    if args.task in AUTOPILOT_TASKS:
        if args.id:
            raise UsageError(f"--task {args.task} is autopilot's, about no change: drop the id")
        return cmd_autopilot_agent(root, args.task, args.seed)
    if not args.id:
        raise UsageError(f"--task {args.task} needs the change's id")
    if ENTRY_ID_RE.match(args.id):
        # A seed has no change yet: only its spec-writer runs before the yes (261 R3).
        if args.task != "spec":
            raise UsageError(f"{args.id} is a seed, not a change: only --task spec takes one")
        return cmd_seed_spec(root, args.id, args.revise, args.recheck)
    return cmd_agent(root, args.id, args.task, args.role, args.decision, args.revise, args.recheck)


def policy_doc(root: Path) -> str:
    """The policy doc's path as `sdlc.py config` resolves it, for the prompt's autopilot part."""
    _, cfg, _ = _sdlc(["config"], root)
    doc = ((cfg or {}).get("docs") or {}).get("policy")
    return str(doc["path"]) if isinstance(doc, dict) and doc.get("path") else "the policy doc"


def autopilot_part(task: str, policy: str) -> str:
    """The autopilot part of `task`'s prompt (R20), sent only in autopilot's run: the
    `- CONTRACT:` and `- RELAX:` lines it asks for, naming the policy doc."""
    return prompt_part(task, "autopilot", policy=policy)


def autopilot_prompt(task: str, brief: str, seed: str | None, template: str) -> str:
    """The planner's (`wave`) or the intent-writer's (`intent`) prompt, naming its brief."""
    if task == "wave":
        return prompt_part("autopilot", "wave", brief=brief)
    return prompt_part("autopilot", "intent", brief=brief, seed=seed, template=template)


def _intent_template(main: Path) -> str:
    """The intent template `sdlc.py new` scaffolds from: the host's override, else the plugin's."""
    host = main / ".sdlc" / "templates" / "intent.md"
    if host.is_file():
        return host.relative_to(main).as_posix()
    path, _ = sdlc_path()
    return (path.parents[1] / "templates" / "intent.md").as_posix() if path else "intent.md"


@memo_call
def cmd_autopilot_agent(root: Path, task: str, seed: str | None) -> int:
    """Run autopilot's planner (`wave`) or its intent-writer (`intent --seed`) as a fresh session
    in the main checkout, and file its reply in the run's report folder (216 R11): only in a live
    run's children, and only with the brief the loop wrote for it. Writes only under the run's
    `.sdlc/reports/autopilot/<id>/`: the reply, the session's id and its figures."""
    if not autopilot_running(root):
        return emit(
            {"refusals": [f"--task {task} runs only in autopilot's run: {BY_AUTOPILOT_REFUSED}"]}, 1
        )
    trees = worktrees(root)
    main = trees[0][0] if trees else root
    where = _slot_dir(main)
    try:
        state = json.loads((where / AUTOPILOT_STATE).read_text(encoding="utf-8"))
    except (OSError, ValueError, TypeError):
        return emit({"refusals": ["no autopilot run's state to read"]}, 1)
    if task == "intent" and not seed:
        return emit({"refusals": ["--task intent needs --seed <id>"]}, 1)
    run = main / REPORTS / "autopilot" / state["id"]
    brief = run / "briefs" / ("wave.md" if task == "wave" else f"intent-{seed}.md")
    if not brief.is_file():
        return emit({"refusals": [f"no brief for --task {task}: the loop writes it first"]}, 1)
    if refusal := prompt_refusal(task):
        return emit({"refusals": [refusal]}, 1)
    role = AUTOPILOT_TASKS[task]
    rel = brief.relative_to(main).as_posix()
    prompt = autopilot_prompt(task, rel, seed, _intent_template(main))
    if task == "wave":
        done = len(list((run / "waves").glob("wave-*.md")))
        target = run / "waves" / f"wave-{done + 1}.md"
    else:
        target = run / "intents" / f"{seed}.md"
    cfg, _ = load_config(main)
    # Its effort, by its own key (454 R4), recorded as it starts (R5).
    effort = effort_for(main, None, role, cfg, None, AUTOPILOT_MODEL)
    if why := _unvouched_refusal(main, run, run / SESSION_STARTS):
        return emit({"refusals": [why]}, 1)
    # Its weight in the machine's pool (355 R4), before anything is written; past the wait, a
    # problem with nothing recorded (R8).
    try:
        with agent_hold(main, cfg["machine"], f"autopilot-{task}"):
            session = str(uuid.uuid4())
            row = {"session": session, "role": role, "model": AUTOPILOT_MODEL, "effort": effort,
                   "model_from": "config"}  # fmt: skip
            # A row the ledger can't take is left out: its resume then runs as one with no
            # row, on `model_for()`'s model and no effort (R5), never a stop.
            with suppress(OSError):
                record_session_start(main, run, row)
            sessions = run / "runs" / f"{role}.sessions"
            sessions.parent.mkdir(parents=True, exist_ok=True)
            with sessions.open("a", encoding="utf-8", newline="\n") as f:
                f.write(session + "\n")
            argv = ["claude", "-p", prompt, "--agent", f"sdlc-factory:{role}"]
            argv += ["--model", AUTOPILOT_MODEL, *effort_args(effort)]
            argv += ["--permission-mode", cfg["mode"]]
            argv += ["--output-format", "stream-json", "--verbose", "--session-id", session]
            started = _utc_now()
            code, replies, problem, figures, *_ = _claude(argv, main)
            note = AGENT_HOLD.get("note")
    except SlotWaitExpired as e:
        return emit({"task": task, "role": role, "problem": _agent_wait_problem(e)}, 1)
    if figures:
        record_cost(run, session, role, AUTOPILOT_MODEL, figures, started, _utc_now(),
                    {"purpose": "autopilot", "task": task}, effort=effort)  # fmt: skip
    out = {"task": task, "role": role, "model": AUTOPILOT_MODEL, "session": session,
           "to": target.relative_to(main).as_posix(), "exit": code}  # fmt: skip
    if note:
        out["note"] = note
    if problem:
        return emit({**out, "problem": problem}, 1)
    reply = next((r for r in reversed(replies) if holds(role, r, task)), replies[-1])
    reply = _host_redacted(_placeholders(reply, main), main)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(reply if reply.endswith("\n") else reply + "\n", encoding="utf-8",
                      newline="\n")  # fmt: skip
    return emit(out)


@command(
    "ready",
    "the changes ready to land, in the order to land them",
)
def cli_ready(root: Path, args) -> int:
    return parking.cmd_ready(root)


def busy_live(root: Path, change: str) -> bool | None:
    """Whether another process holds a busy lock for `change` now (435 R1, R5): each tried
    read-only, never created or removed (`_ticket_alive()`); None outside git, where none can be
    tried."""
    where = _slot_dir(root)
    if where is None:
        return None
    return any(_ticket_alive(p) for p in where.glob(BUSY_GLOB.format(change)))


def stalled(owed: str, live: bool | None, since: str | None, now: datetime) -> bool | None:
    """Whether a change is stalled (R5): its step the supervisor's, nothing running on it, and
    idle more than `STALL_MINUTES` since `since`; None when liveness or the time can't be read."""
    if live is None or since is None:
        return None
    idle = (now - _stamp_time(since)).total_seconds() > STALL_MINUTES * 60
    return owed == "supervisor" and not live and idle


@memo_call
def cmd_sweep(root: Path, now: datetime | None = None) -> int:
    """Each open change at `stage: build`, in every checkout of the repo, as the supervisor would
    find it now (435 R5): `next` and `round` from a fresh `loop_state()` reading with no
    `--head`, `owed` (`owed_by()`), `live` (`busy_live()`), `idle_since` (the owed record's
    `AT:`, None without one) and `stalled` (`stalled()`). Read-only: it writes, creates and
    removes nothing (R8), and takes no step; a change listed stalled is taken by reading
    `verdicts` for it, as the build skill's Step 0 does."""
    now = now or _clock()
    found = []
    for path, branch in worktrees(root):
        folder = path / work_rel(path) / branch
        if not DIR_RE.match(branch) or not (folder / "intent.md").is_file():
            continue
        if frontmatter((folder / "intent.md").read_text(encoding="utf-8")).get("stage") != "build":
            continue
        out, refusal = run_state.loop_state(path, branch, None, now)
        if refusal:
            found.append({"change": branch, "refusals": [refusal]})
            continue
        owed = owed_by(out, _stopped_way(folder))
        try:
            record = read_owed((folder / OWED).read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError):
            record = None
        since = record["at"] if record else None
        live = busy_live(path, branch)
        step = "mend" if out["next"] == "stop" and out.get("way") == "mend" else out["next"]
        found.append({
            "change": branch, "next": step, "round": out.get("round"), "owed": owed,
            "live": live, "idle_since": since, "stalled": stalled(owed, live, since, now),
        })  # fmt: skip
    return emit({"changes": found})


@command(
    "sweep",
    "each change at stage: build, what its supervisor owes it and whether it is stalled",
)
def cli_sweep(root: Path, args) -> int:
    return cmd_sweep(root)


# ---------------------------------------------------------------- landing, through sdlc's own code
#
# `/sdlc-factory:land` lands a batch of ready changes as a train: each one shipped and committed,
# stacked on the one before it, gated once at the tip, and closed, by `sdlc.py`'s own `ship` and
# `close`, never a copy of them (the train's own rebase stacks; `base` is `fresh`'s, before a run).
# The two plugins always release as one version, so the `sdlc.py` this runs is the one of
# its own version, beside it: the clone's, read in place, or the marketplace cache's. It is run,
# never imported, and only for landing. The batch's one gate passes itself when no change in it
# carries a risk signal (`land-check`), recorded on each change's commit as `Sdlc-Landed: by=auto`.

FACTORY_ROOT = Path(__file__).resolve().parents[1]
# Where every agent's prompt is read from (`_prompt_file()`): the plugin's own, never a host's.
PROMPTS_DIR = FACTORY_ROOT / "prompts"
# This script, as the builder and the resolver are told to run its `check` (`check_line()`), and
# as the train runs each step (`landing.py`'s `_run_one()`).
FACTORY_SCRIPT = Path(__file__).resolve()
SDLC_TIMEOUT = 3600
# The variable that stops `sdlc.py`'s own-script handoff: a copy of its `OWN_SCRIPT_ENV`, pinned.
OWN_SCRIPT_ENV = "SDLC_OWN_SCRIPT"
# The environment a landing step runs `sdlc.py` in: without a flag that would stop close handing
# itself to the main checkout's script and then the merged one, and without this session's
# virtualenv, so `uv` builds the script's own, and from `host_env()`, so nothing `sdlc.py` runs
# finds this script's environment on `PATH` behind its own (332). The landing's `ship` and
# `preflight` are pinned (`_sdlc(..., pinned=True)`) to this factory's own version, never the
# change's, so the half of a landing that calls them and the half that answers always come from
# one tree (269).
UNSET_FOR_SDLC = ("SDLC_CLOSE_RAN", OWN_SCRIPT_ENV, "VIRTUAL_ENV", MACHINE_HELD)
# What the approver proposes as the change's release impact, read by land.
# The release impacts, a copy of `sdlc.py`'s `IMPACTS`, pinned by `tests/test_train.py`: what a
# person may give a change at the landing (`train --begin --impact`, 275).
IMPACTS = ("major", "minor", "patch", "none")
IMPACT_RE = re.compile(r"^\s*- IMPACT:\s*(major|minor|patch|none)\b")
# Who passed the batch's gate, on each landed change's commit: the person, or no one (`auto`).
LANDED = "Sdlc-Landed"

FRESH_SKIPPED = "Fresh review: skipped, the factory's rounds stand in"
# What the approver proposes for each undone notes.md item, and for each irreversible path the
# diff touches: read by land-check, which shows them, and by land, which writes them. A
# `pre-existing:` item may be proposed as a bug, `→ bug: <severity>: <path>[, <path>…]: <title>`,
# and any item as a nit, `→ nit: <path>[, <path>…]: <title> {<theme> <cost> <value>}` (371): the
# bug's `paths: title` split, less the severity, and the reviewers' weights, any cost and value
# read so the landing can say why one outside the rubric is carried as a seed instead.
UNDONE_RE = re.compile(r"^\s*- UNDONE:\s*(.+?)\s+→\s+(seed|dropped|bug|nit):\s*(.+?)\s*$")
BUG_PROPOSAL_RE = re.compile(r"^([^\s:]+):\s*(.*?):\s+(.+)$")
NIT_PROPOSAL_RE = re.compile(r"^(.*?):\s+(.+)$")
NIT_PROPOSAL_WEIGHT_RE = re.compile(r"^(.*?)\s*\{\s*([a-z][a-z0-9-]*)\s+(\S+)\s+(\S+)\s*\}$")
PREEXISTING_ITEM = "pre-existing:"
# An item's way back may be its indented lines alone (`- RECOVER: <path>:`, its steps below).
RECOVER_RE = re.compile(r"^\s*- RECOVER:\s*(.+?):(?:\s+(.+?))?\s*$")
# A notes.md item a landing (or ship) gave its disposition, as `land_message()` reads it back.
# An unticked note, as `sdlc.py`'s `OPEN_ITEM_RE` reads one.
OPEN_NOTE_RE = re.compile(r"^\s*[-*] \[ \] (.+?)\s*$")
TICKED_RE = re.compile(r"^\s*[-*] \[x\] (.+?) → (seed|dropped|bug): (.+?)\s*$")
# findings.md's note lines ship reads, and the cost ceiling of a change's run of the skills'
# cases: copies of `sdlc.py`'s `FRESH_RE`, `CASES_RE` and `CASE_CAP["change"]`, pinned by a test.
FRESH_RE = re.compile(r"^>?\s*Fresh review:\s*(ran|skipped)\b,?\s*(.*)$")
CASES_RE = re.compile(r"^>?\s*Skill evals:\s*(ran|skipped)\b,?\s*(.*)$")
CASE_CAP_USD = 5
CONFIRMED = "the assumed default, confirmed when landing"
# The lists `sdlc.py`'s `cases_note()` puts after `ran, <passed> of <cases>`, each `<word>: …`.
CASES_NOTE_LISTS = {"failed": "failed", "environment": "environment",
                    "passed on rerun": "passed_on_rerun"}  # fmt: skip


def read_cases_note(folder: Path) -> dict | None:
    """findings.md's `Skill evals:` line, read: whether it `ran`, its `skipped` why, the cases it
    lists as `failed`, `environment` and `passed_on_rerun`, and its `run` folder. None without
    the line."""
    path = folder / "findings.md"
    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
        if line.startswith("## "):
            break
        m = CASES_RE.match(line.strip())
        if not m:
            continue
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
    return None


def _plugin(root: Path) -> dict:
    try:
        data = json.loads((root / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def sdlc_path(factory: Path = FACTORY_ROOT) -> tuple[Path | None, str | None]:
    """The `sdlc` plugin's `scripts/sdlc.py` of this factory's own version, or why there is none:
    the clone's, when the factory is read in place from `plugins/factory/` inside it, else the
    marketplace cache's, `<cache>/<marketplace>/sdlc/<version>/` beside the factory's
    `<cache>/<marketplace>/sdlc-factory/<version>/`. A copy of another version is refused: landing
    runs the code this factory was released with."""
    mine = _plugin(factory).get("version")
    candidates = [factory.parents[1], factory.parents[1] / "sdlc" / str(mine)]
    for root in candidates:
        found = _plugin(root)
        if found.get("name") == "sdlc" and (root / "scripts" / "sdlc.py").is_file():
            if found.get("version") != mine:
                return None, (
                    f"sdlc at {root} is version {found.get('version')}, this factory {mine}: "
                    "update both to one version"
                )
            return root / "scripts" / "sdlc.py", None
    return None, f"no sdlc {mine} beside this factory: install sdlc, which the factory depends on"


def _sdlc(
    args: list[str], cwd: Path, *, pinned: bool = False, cpus: int | None = None
) -> tuple[int, dict | None, str]:
    """Run `sdlc.py <args>` of this factory's own version from `cwd`, and return its exit, its
    JSON when it printed one, and its output. Text mode in UTF-8, no shell, nothing on stdin.
    `pinned` stops `sdlc.py` handing the command to a change's own `scripts/` (`OWN_SCRIPT_ENV`),
    so this version answers it too; `cpus`, a step's share of the machine, is set as `SDLC_CPUS`
    over any value already there, for the acceptance checks `accept` runs (355 R11)."""
    path, why = sdlc_path()
    if path is None:
        return 1, None, why or ""
    _git_forget()  # what it runs may move a ref the open memo kept (310)
    uv = shutil.which("uv")
    argv = [uv, "run", "--quiet", "--script"] if uv else [sys.executable]
    env = {k: v for k, v in host_env().items() if k not in UNSET_FOR_SDLC}
    if pinned:
        env[OWN_SCRIPT_ENV] = "factory"
    if cpus is not None:
        env[SDLC_CPUS] = str(cpus)
    try:
        done = subprocess.run(
            [*argv, str(path), *args], cwd=cwd, capture_output=True, encoding="utf-8",
            errors="replace", stdin=subprocess.DEVNULL, env=env, timeout=SDLC_TIMEOUT,
        )  # fmt: skip
    except (OSError, subprocess.TimeoutExpired) as e:
        return 1, None, f"sdlc.py {args[0]} couldn't run: {e}"
    try:
        data = json.loads(done.stdout)
    except ValueError:
        data = None
    return done.returncode, data if isinstance(data, dict) else None, done.stdout + done.stderr


def fresh_branch(root: Path, name: str, base: str | None) -> tuple[str, str | None, str | None]:
    """`fresh`'s move of change `name`'s branch onto `base` in its worktree `root`, whatever its
    stage: `sdlc.py base`, and `sdlc.py resolve` when `base` refuses on a conflict it can take on,
    a real conflict aborted (`resolve --abort`) and left for the person, no agent run. Its state
    (`current`, `fast-forwarded`, `rebased` or `resolved`), the undo, and why it refused, or None.
    `cmd_fresh()` before a run, and the landing train's begin for a far-behind change (415)."""
    _, based, said = _sdlc(["base", name], root)
    action = (based or {}).get("action")
    if based is None:
        return "refused", None, f"sdlc.py base didn't run: {said.strip()[-500:]}"
    if action in ("current", "fast-forwarded", "rebased"):
        return action, based.get("undo"), None
    reason = str(based.get("reason") or said).strip()
    if not based.get("resolvable"):
        return "refused", None, f"sdlc.py base refused: {reason[-500:]}"
    _, resolved, said = _sdlc(["resolve", name], root)
    state = (resolved or {}).get("state")
    if state in ("clean", "current"):
        return "resolved", resolved.get("undo"), None
    if state != "conflict":
        why = (resolved or {}).get("reason") or said
        return "refused", None, f"sdlc.py resolve refused: {str(why).strip()[-500:]}"
    files = ", ".join(resolved.get("conflicted") or [])
    way = (
        f"{name} conflicts with {base or 'the base branch'} in {files}: left as it was, for the "
        "person to resolve with /sdlc:ship from its worktree, or sdlc.py resolve"
    )
    _, aborted, said = _sdlc(["resolve", name, "--abort"], root)
    if (aborted or {}).get("state") != "aborted":
        why = (aborted or {}).get("reason") or said
        undo = resolved.get("undo")
        way = f"{way}; resolve --abort refused ({str(why).strip()[-300:]}): undo: {undo}"
    return "refused", None, way


@memo_call
def cmd_fresh(root: Path, ident: str) -> int:
    """Bring change `ident`'s branch up to date with the base branch before a run starts, through
    `sdlc.py base` of this factory's own version, and `sdlc.py resolve` when `base` refuses on a
    conflict it can take on: so `base`'s and `resolve`'s rules (only the change's own branch
    moves; never a stash, a merge of the base or a force) stay in one implementation. Its `state`:
    `current`, `fast-forwarded`, `rebased` or `resolved`, each with the `undo`; `held` for a run
    that stopped part way, or a change `start` offers a patch round (456 R9), whose rounds were
    gated and reviewed on the base they had; or `refused`,
    with why, the worktree as `fresh` found it. A real conflict is aborted (`resolve --abort`),
    left for the person: no agent runs before the run's yes."""
    out: dict = {"change": None, "state": "refused", **behind_base(root), "from": None}
    out.update(head=None, undo=None, refusals=[])
    out["from"] = out["head"] = _git(root, "rev-parse", "--short", "HEAD")

    def refuse(why: str) -> int:
        out["refusals"].append(why)
        out["head"] = _git(root, "rev-parse", "--short", "HEAD")
        return emit(out, 1)

    folder, refusal = find_change(root, ident)
    if refusal:
        return refuse(refusal)
    out["change"] = folder.name
    meta = frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    tier = int(meta["tier"]) if meta.get("tier", "").isdigit() else None
    stage = meta.get("stage") or None
    if any(UPGRADED_FILE_RE.match(p.name) for p in (folder / "build").glob("round-*.upgraded.md")):
        out.update(state="held", reason=(
            f"{folder.name} was upgraded to Tier 2 part way through its run: its rounds so far "
            "were gated and reviewed on the base they had, so it carries on there, and landing "
            "rebases and gates it again"
        ))  # fmt: skip
        return emit(out)
    if stage == "build":
        out.update(state="held", reason=(
            f"{folder.name} stopped part way at stage: build: its rounds were gated and reviewed "
            "on the base they had, so it resumes there, and landing rebases and gates it again"
        ))  # fmt: skip
        return emit(out)
    if stage in ("test", "shipped") and patch_offer(root, folder, stage)[0] is not None:
        # 456 R9: a patch round builds on the branch as its rounds left it, as a stopped run does.
        out.update(state="held", reason=(
            f"{folder.name} takes a patch round at stage: {stage}: its rounds were gated and "
            "reviewed on the base they had, so it is patched there, and landing rebases and gates "
            "it again"
        ))  # fmt: skip
        return emit(out)
    if stage == "test" and tier in (1, 2):
        restart, why = restart_state(folder)
        if restart is None:
            return refuse(why)
    elif (tier, stage) not in STARTS["build"]:
        allowed = " or ".join(f"tier {t} at stage: {s}" for t, s in sorted(STARTS["build"]))
        here = f"{folder.name} is tier {tier} at stage: {stage}"
        return refuse(f"build starts from {allowed}; {here}")
    state, undo, why = fresh_branch(root, folder.name, out["base"])
    if why:
        return refuse(why)
    out.update(state=state, undo=undo)
    out["head"] = _git(root, "rev-parse", "--short", "HEAD")
    return emit(out)


@command(
    "fresh",
    "bring the change's branch up to the base before a run",
    arg("id"),
)
def cli_fresh(root: Path, args) -> int:
    return cmd_fresh(root, args.id)


@memo_call
def cmd_sdlc_path() -> int:
    path, why = sdlc_path()
    return emit(
        {"sdlc": str(path) if path else None, "refusals": [why] if why else []}, 0 if path else 1
    )


@command(
    "sdlc-path",
    "the sdlc.py of this factory's own version, which land runs",
)
def cli_sdlc_path(root: Path, args) -> int:
    return cmd_sdlc_path()


def land_ask_path(folder: Path, n: int) -> Path:
    """The person's words for a fix asked at landing, round `n`: beside the builder's reports,
    never under `reviews/land-<n>/`, whose every file the landing reads as a review."""
    return folder / "build" / f"land-{n}.ask.md"


def land_ask(folder: Path, n: int) -> str | None:
    """The fix the person asked for in landing round `n`, or None when the round has none."""
    path = land_ask_path(folder, n)
    return path.read_text(encoding="utf-8").strip() if n and path.is_file() else None


def first_sentence(text: str) -> str:
    """`text`'s first sentence, up to a `.`, `!` or `?` and a space; all of it without one."""
    return re.split(r"(?<=[.!?])\s", text, maxsplit=1)[0] if text else ""


# Where a change names the nits it takes in, as `/sdlc:intent` and `/sdlc:spec` write them: a
# `Nits taken in:` line (`TAKEN_RE`) in one of these sections. An id anywhere else, in these
# sections' prose too (a nit named to say it is left to a later change), is never taken in.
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


def _section(text: str, heading: str) -> str:
    """The lines under `heading` in `text`, up to the next `## ` heading; empty when it has none."""
    found, inside = [], False
    for line in text.splitlines():
        if line.startswith("## "):
            inside = line.rstrip() == heading
        elif inside:
            found.append(line)
    return "\n".join(found)


def named_nits(root: Path, folder: Path, text: str | None = None) -> list[str]:
    """The open `[nit]` entries of the checkout's register (or of the register `text`, as another
    commit holds it) that the change takes in, by id on a `Nits taken in:` line (`taken_lines()`)
    in `NIT_SECTIONS`, in the register's order: each id matched whole, so `2026-11-17-1` is never
    named by `2026-11-17-11`. Never inferred from the diff, nor from an id in prose."""
    named = "\n".join(
        taken_lines(_section((folder / f).read_text(encoding="utf-8"), heading))
        for f, heading in NIT_SECTIONS if (folder / f).is_file()
    )  # fmt: skip
    register = root / INBOX
    if text is None:
        text = register.read_text(encoding="utf-8") if register.is_file() else ""
    found, fenced = [], False
    for line in text.splitlines():
        if FENCE_RE.match(line):
            fenced = not fenced
        elif not fenced and (m := NIT_RE.match(line)):
            found.append(m.group(1))
    return [i for i in found if re.search(rf"(?<![\w-]){re.escape(i)}(?![\w-])", named)]


# A register entry's heading, `## [<id>] [<tag>] <title>`, by its id; a heading at level one or
# two ends it, a deeper one is its own.
ENTRY_RE = re.compile(r"^##\s*\[(\d{4}-\d{2}-\d{2}-\d+)\]\s*\[[^\]]+\]")
ENTRY_END_RE = re.compile(r"^#{1,2}(?!#)")
ENTRY_ID_RE = re.compile(r"^\d{4}-\d{2}-\d{2}-\d+$")


def frontmatter_ids(text: str, key: str) -> list[str]:
    """The register ids an intent's `key:` names (`idea: 2026-11-17-6`, `fixes: [a, b]`), read as
    text: a value naming its seed by title is skipped, never matched."""
    value = frontmatter(text).get(key, "").strip()
    if value.startswith("[") and value.endswith("]"):
        value = value[1:-1]
    found = [v.strip().strip("'\"") for v in value.split(",")]
    return [v for v in found if ENTRY_ID_RE.match(v)]


def accept_path(folder: Path) -> Path:
    """The change's acceptance checks as the landing ran them: beside the landing's gate files."""
    return folder / LAND_ACCEPT


def _commit_failed(root: Path, folder: Path) -> bool:
    """Whether a landing stopped after `sdlc.py ship` and before its commit: `HEAD`'s message has
    no `Sdlc-Landed:` line and `HEAD`'s `intent.md` isn't shipped. One a person shipped and
    committed by hand says `stage: shipped` in `HEAD`, and is never committed again."""
    if f"\n{LANDED}: " in "\n" + (_git(root, "log", "-1", "--format=%B") or ""):
        return False
    rel = (folder / "intent.md").relative_to(root).as_posix()
    return frontmatter(_git(root, "show", f"HEAD:{rel}") or "").get("stage") != "shipped"


def accept_build(root: Path, folder: Path) -> str:
    """The build an accept attempt ran on: before the landing commits the change (`stage: build`,
    where `precheck` runs, and `stage: test`, the same digest at both, 308 R6), a digest of every
    path it touches outside its folder but what can never land (`_landing_hashes()`, 422) and of
    its `checks.md`, so the record, in the folder, never changes the identity it records; after,
    its commit (`landed_build()`). A change ship stamped whose commit failed (`_commit_failed()`)
    keeps the digest: ship writes only in its folder, so a rerun matches the `PASS` it shipped
    on, and an edit since doesn't (308 R12)."""
    meta = frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    stage = meta.get("stage")
    uncommitted = stage == "shipped" and _commit_failed(root, folder)
    if stage not in ("build", "test") and not uncommitted:
        return landed_build(root)
    base = _base(root)
    digest = hashlib.sha256()
    for p, h in sorted((_landing_hashes(root, base) if base else {}).items()):
        digest.update(f"{h}  {p}\n".encode())
    checks = folder / "checks.md"
    digest.update(checks.read_bytes() if checks.is_file() else b"")
    return digest.hexdigest()[:16]


def _accept_by() -> str | None:
    """The `By:` line for an attempt `cmd_accept()` records: `TRAIN_BY` for a `train --run`
    child, `AUTOPILOT_BY` for an `autopilot --run` child (each told by its loop's marker,
    `loop_marker()`), else None, a person's run."""
    if loop_marker(landing.TRAIN_RUN_ENV):
        return TRAIN_BY
    if loop_marker(AUTOPILOT_RUN_ENV):
        return AUTOPILOT_BY
    return None


@memo_call
def cmd_accept(root: Path, ident: str) -> int:
    """Run change `ident`'s acceptance checks through `sdlc.py accept`, in its worktree, and add
    the attempt to `build/land-accept.md`, in the gate file's shape: never reading or running
    `checks.md` itself. No skill's rule grants it, so the harness asks before a person's run; a
    landing train's loop runs it unasked only on a change as stacked whose checks
    `landing.checks_clearance()` clears: the commands the person's yes covered word for word, or
    changed ones both the read-only list and the approver cleared; and autopilot before its
    train. A loop's attempt carries its `By:` line (`_accept_by()`), so only a person's is counted
    as a stop. Before
    the landing's commit it records the landing step `checks` (`_record_land()`), for the board;
    after, `recheck`, its own step after the gate. Both after it holds an accept's weight in the
    machine's pool at `land` (355 R4): past the wait, a refusal with no attempt recorded (R8),
    only the wait's own row (359 R10)."""
    folder, refusal = find_change(root, ident)
    if refusal:
        return emit({"refusals": [refusal]}, 1)
    path = accept_path(folder)
    if why := _unvouched_refusal(root, folder, path):
        return emit({"change": folder.name, "refusals": [why]}, 1)
    build = accept_build(root, folder)
    machine = load_config(root)[0]["machine"]
    try:
        with machine_slots(
            root, machine, folder.name, "accept", "land", step="accept", record=folder
        ):
            _record_land(root, folder, "checks" if _before_commit(folder) else "recheck")
            cpus = accept_share(machine)
            out, why = _accept_attempt(root, folder, build, _accept_by(), cpus)
    except SlotWaitExpired as e:
        why = f"{e}, so no check ran and no attempt was recorded"
    if why:
        return emit({"change": folder.name, "refusals": [why]}, 1)
    return emit(out, 0 if out["verdict"] == "PASS" else 1)


@command(
    "accept",
    "run a change's acceptance checks through sdlc.py accept; never pre-approved",
    arg("id"),
)
def cli_accept(root: Path, args) -> int:
    return cmd_accept(root, args.id)


def accept_share(machine: dict) -> int:
    """An accept's share of the machine, for its acceptance checks' `SDLC_CPUS` (355 R11)."""
    weight = step_weight("accept", machine["slots"])
    return machine_share(weight, machine["slots"])


def _accept_attempt(
    root: Path, folder: Path, build: str, by: str | None = None, cpus: int | None = None
) -> tuple[dict, str | None]:
    """Run change `folder`'s acceptance checks through `sdlc.py accept`, told `cpus` as their
    `SDLC_CPUS`, and add the attempt on `build` to `build/land-accept.md`, vouched: what
    `cmd_accept()` and `cmd_precheck()` both run, each holding its weight in the machine's pool.
    `sdlc.py accept`'s JSON with the `verdict`, `attempt` and `to`; or why nothing was recorded."""
    path = accept_path(folder)
    code, found, said = _sdlc(["accept", folder.name], root, cpus=cpus)
    if found is None:
        return {}, f"sdlc.py accept: {said.strip()[-500:]}"
    verdict = "PASS" if code == 0 and found.get("passed") else "FAIL"
    # Checked again after the checks ran, before the earlier record is read, as `cmd_gate()` does:
    # one rewritten meanwhile would be vouched along with this attempt.
    if why := _unvouched_refusal(root, folder, path):
        return {}, why.replace("nothing was run", "this attempt was not recorded")
    lines = []
    for check in found.get("checks") or []:
        mark = "passed" if check.get("passed") else "failed"
        left = f", left {', '.join(check['left'])}" if check.get("left") else ""
        lines.append(f"- {check.get('name')}: exit {check.get('exit')}, {mark}{left}\n")
        output = _placeholders(str(check.get("output") or ""), root).rstrip().splitlines()
        lines += [f"    {line}\n" for line in output[-GATE_TAIL:]] or ["    (no output)\n"]
    lines += [f"- problem: {_placeholders(str(w), root)}\n" for w in found.get("problems") or []]
    attempt, why = _write_accept(root, folder, verdict, f"Verdict: {verdict}", build, lines, by)
    if why:
        return {}, why
    return {**found, "verdict": verdict, "attempt": attempt,
            "to": path.relative_to(root).as_posix()}, None  # fmt: skip


def _write_accept(
    root: Path,
    folder: Path,
    head: str,
    mark: str,
    build: str,
    lines: list[str],
    by: str | None = None,
) -> tuple[int, str | None]:
    """Add an attempt to `build/land-accept.md`, vouched before it is written: `ACCEPT: <head>`
    first, the latest, the attempts before it as they were, then `## Attempt <n>` with its `mark`
    line (`Verdict: PASS`, `Verdict: FAIL`, or a held attempt's `Held: <why>`, which no reader
    takes for a verdict), its `Build:`, `by` (`PRECHECK_BY`, `TRAIN_BY` or `AUTOPILOT_BY`) when
    given, and `lines`. The attempt's number, or why nothing was written."""
    path = accept_path(folder)
    attempt = len((read_gate_file(path) or {"attempts": []})["attempts"]) + 1
    by_line = f"{by}\n" if by else ""
    section = f"## Attempt {attempt}\n\n{mark}\nBuild: {build}\n{by_line}\n" + (
        "".join(lines) or "- no checks\n"
    )
    earlier = path.read_text(encoding="utf-8").partition("\n")[2] if path.is_file() else ""
    earlier = earlier.rstrip("\n") + "\n" if earlier.strip() else ""
    path.parent.mkdir(parents=True, exist_ok=True)
    text = f"ACCEPT: {head}\n{earlier}\n{section}"
    try:
        _vouch(root, folder, path, text)
    except OSError as e:
        return 0, f"couldn't vouch for {path.relative_to(folder).as_posix()}, so wrote nothing: {e}"
    path.write_text(text, encoding="utf-8", newline="\n")
    return attempt, None


@command(
    "precheck",
    "run a change's read-only acceptance checks before stage test, or hold them; at stage build",
    arg("id"),
)
def cli_precheck(root: Path, args) -> int:
    return landing.cmd_precheck(root, args.id)


def _before_commit(folder: Path) -> bool:
    """Whether the landing hasn't committed the change yet: it is still at `stage: test`."""
    meta = frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    return meta.get("stage") == "test"


def _note_line(folder: Path, line_re: re.Pattern, line: str) -> None:
    """Set `line` in `findings.md`'s note, by line: in place of the one `line_re` reads, else after
    the note's last line, before the first finding. A missing file is started from
    `FINDINGS_HEAD`."""
    path = folder / "findings.md"
    text = path.read_text(encoding="utf-8") if path.is_file() else FINDINGS_HEAD
    lines = text.splitlines()
    end = next((i for i, ln in enumerate(lines) if ln.startswith("## ")), len(lines))
    at = next((i for i in range(end) if line_re.match(lines[i].strip())), None)
    if at is not None:
        lines[at] = line
    else:
        at = end
        while at > 0 and not lines[at - 1].strip():
            at -= 1
        lines[at:at] = ["", line] if at and lines[at - 1].startswith(("# ", ">")) else [line]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


@memo_call
def cmd_cases(root: Path, ident: str, skip: str | None = None) -> int:
    """Run the skills' cases change `ident`'s diff calls for through `sdlc.py run-cases`, under its
    own cost cap, and write what ship reads into `findings.md`'s note: run-cases' own `note`, as
    it worded it (`Skill evals: ran, …`), when cases fail too, which exits 1, or `skipped, <why>`.
    With `skip`, the person's decline of the paid run: `Skill evals: skipped, <skip>`, nothing run,
    refused for an empty why or a change whose cases already ran. Never `eval` in its name, and no
    skill's rule grants it: each run is paid, so the harness asks first. Before the landing's
    commit it records the landing step `cases` (`_record_land()`), for the board."""
    folder, refusal = find_change(root, ident)
    if refusal:
        return emit({"refusals": [refusal]}, 1)
    if skip is not None:
        said = read_cases_note(folder)
        if not skip.strip():
            return emit({"change": folder.name, "refusals": ["--skip needs a why"]}, 1)
        if said and said["ran"]:
            why = f"{folder.name}'s skills' cases already ran: its note says so"
            return emit({"change": folder.name, "refusals": [why]}, 1)
        if _before_commit(folder):
            _record_land(root, folder, "cases")
        note = f"Skill evals: skipped, {' '.join(skip.split())}"
        _note_line(folder, CASES_RE, note)
        return emit({"change": folder.name, "skipped": skip.strip(), "note": note})
    if _before_commit(folder):
        _record_land(root, folder, "cases")
    code, found, said = _sdlc(["run-cases", folder.name], root)
    if found is None:
        why = f"sdlc.py run-cases: {said.strip()[-500:]}"
        return emit({"change": folder.name, "refusals": [why]}, 1)
    out = {**found, "change": folder.name}
    if found.get("skipped"):
        note = f"Skill evals: skipped, {found['skipped']}"
    elif isinstance(found.get("note"), str) and CASES_RE.match(found["note"]):
        note = found["note"]
    else:
        why = "sdlc.py run-cases printed no note to write"
        return emit({**out, "note": None, "refusals": [why]}, 1)
    _note_line(folder, CASES_RE, note)
    return emit({**out, "note": note}, 1 if code else 0)


@command(
    "cases",
    "run a change's skills' cases through sdlc.py run-cases; paid, never allowed",
    arg("id"),
    arg("--skip", metavar="WHY", help="the person declined the paid run: write why, run nothing"),
)
def cli_cases(root: Path, args) -> int:
    return cmd_cases(root, args.id, args.skip)


def land_round(folder: Path) -> int:
    """The landing review round under way: `reviews/land-<n>/`, the highest, 0 before any."""
    found = [p.name[5:] for p in (folder / "reviews").glob("land-*") if p.is_dir()]
    return max((int(n) for n in found if n.isdigit()), default=0)


LAND_MOVES = Path("runs") / "land-moves"


def _record_move(root: Path, folder: Path, cfg: dict) -> str | None:
    """One more move of the base branch, the tip it saw, a line of `runs/land-moves`; or why not:
    the base branch's `[land] moves` already followed."""
    path = folder / LAND_MOVES
    seen = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    base = _base(root) or "the base branch"
    if len(seen) >= cfg["land"]["moves"]:
        num = folder.name.split("-")[0]
        return (
            f"{base} moved {cfg['land']['moves']} times while {folder.name} landed: run "
            f"/sdlc-factory:land again, or /sdlc:close {num} by hand once /sdlc:ship {num} has "
            "brought it up to date"
        )
    tip = _git(root, "rev-parse", f"refs/heads/{base}") or "unknown"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(f"{s}\n" for s in [*seen, tip]), encoding="utf-8", newline="\n")
    return None


def _moved(folder: Path) -> dict:
    moves = len((folder / LAND_MOVES).read_text(encoding="utf-8").splitlines())
    return {"change": folder.name, "state": "moved", "moves": moves}


def read_train(root: Path) -> dict | None:
    """The train under way, or None: no file, or one that won't read."""
    path = landing.train_path(root)
    if path is None or not path.is_file():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    ok = isinstance(data, dict) and isinstance(data.get("order"), list)
    return data if ok and isinstance(data.get("changes"), dict) else None


def _conflicted(root: Path) -> list[str]:
    """The files a rebase left unmerged in `root`, each as it is named (`-z`): never git's quoted
    form of a path holding non-ASCII characters, which no file is called (bug 2026-11-18-73), and
    never through `_git()`, whose strip would take a leading space. Empty when git fails."""
    try:
        done = subprocess.run(
            ["git", "-C", str(root), "diff", "--name-only", "--diff-filter=U", "-z"],
            capture_output=True, encoding="utf-8", check=True, env=git_env(),
        )  # fmt: skip
    except (subprocess.CalledProcessError, FileNotFoundError):
        return []
    return [p for p in done.stdout.split("\0") if p]


# A modify/delete conflict mid-rebase, by the index stages its path holds beside the base's (1):
# who deleted the file, the stage holding the side that kept it, the side that kept it and the side
# that deleted it. Stage 2 alone is git's `UD`: the commit being replayed (this change) deleted it;
# stage 3 alone is `DU`: the commit it is replayed onto did.
DELETED = {
    frozenset("12"): ("this change", 2, "HEAD", "REBASE_HEAD"),
    frozenset("13"): ("the change it is stacked on", 3, "REBASE_HEAD", "HEAD"),
}


def _changed_since(root: Path, base: str, tip: str, kind: str) -> set[str]:
    """The paths `tip` deleted (`D`) or changed (`M`) since `base`, renames never paired, so a
    split stays a deletion and its additions. Empty when git fails."""
    listed = _git(
        root, "diff", "--no-renames", "--name-only", "-z", f"--diff-filter={kind}", base, tip
    )
    return set(filter(None, (listed or "").split("\0")))


def deleted_sides(root: Path) -> list[dict]:
    """Each modify/delete conflict a rebase left in `root` (`DELETED`), as the resolver is told it
    (bug 2026-11-20-14): its `path`, the `side` that deleted it, the index `stage` holding the text
    the other side kept, the merge `base` and the side that `kept` it (`git diff <base> <kept> --
    <path>` is what that side changed), the `commit` that deleted it, and `moved`: the files that
    commit added or changed, outside the change folders and the counter, still in the tree, which
    is where the deleted content may have gone. The resolver judges which it went to: a split is
    rarely a rename git detects. A conflict is read from the index's unmerged stages or, once its
    deletion is staged and they are gone (a resolver's `git rm`, bug 2026-11-20-23), from the
    commits: a path out of the index that one side deleted since the base and the other changed.
    A path someone staged as kept is no deletion. Empty when git fails or there is none."""
    try:
        done = subprocess.run(
            ["git", "-C", str(root), "ls-files", "--stage", "-z"],
            capture_output=True, encoding="utf-8", check=True, env=git_env(),
        )  # fmt: skip
    except (subprocess.CalledProcessError, FileNotFoundError):
        return []
    stages: dict[str, set[str]] = {}
    for entry in filter(None, done.stdout.split("\0")):
        info, _, path = entry.partition("\t")
        stages.setdefault(path, set()).add(info.split()[-1])
    paths = {p: DELETED[frozenset(s)] for p, s in stages.items() if frozenset(s) in DELETED}
    base = _git(root, "merge-base", "HEAD", "REBASE_HEAD") or ""
    # `REBASE_HEAD` outlives its rebase: the commits are read only while one is under way.
    if base and _rebasing(root):
        for how in DELETED.values():
            _, _, kept, gone = how
            staged = _changed_since(root, base, gone, "D") & _changed_since(root, base, kept, "M")
            for path in sorted(staged - set(stages)):
                paths.setdefault(path, how)
    if not paths:
        return []
    work = work_rel(root) + "/"
    found = []
    for path, (side, stage, kept, gone) in paths.items():
        commit = base and _git(
            root, "log", "-1", "--format=%H", "--no-renames", "--diff-filter=D", f"{base}..{gone}",
            "--", path,
        )  # fmt: skip
        listed = commit and _git(
            root, "diff-tree", "--no-commit-id", "-r", "--name-only", "-z", "--diff-filter=AM",
            commit,
        )  # fmt: skip
        moved = [
            p for p in (listed or "").split("\0")
            if p and not p.startswith(work) and p != COUNTER and (root / p).is_file()
        ]  # fmt: skip
        found.append({"path": path, "side": side, "stage": stage, "base": base, "kept": kept,
                      "commit": commit or None, "moved": moved})  # fmt: skip
    return found


# The change's own records a resolve run writes mid-rebase, the builder's or the resolver's (its
# cost line, its step and the time of the step it left, `_record_land()`'s `LAND_TIMES`, a fresh
# session's id, its session's wait for the machine, 359, and what it used, 360): staged by
# `--continue`, so they go into the rebased commit and the rebase never refuses on them.
RESOLVE_RECORDS = (
    COSTS, LAND_STEP, LAND_TIMES, Path("runs") / "builder.sessions",
    Path("runs") / "resolver.sessions", MACHINE_WAITS, MACHINE_USE, SESSION_STARTS,
)  # fmt: skip


COUNTER = ".sdlc/last-id"
# The most commits `resolve` carries past a conflict in the counter alone, so it never spins.
RESOLVE_STEPS = 20


# ---------------------------------------------------------------- what escaped, and old code
#
# The eval replays the reviewers on the diffs that let real bugs through, and the review looks at
# code no change touches. Both read what `sdlc.py` writes (the register's `[bug]` entries, the
# `Close` commits' `Sdlc-Fixes` and `Sdlc-Base` lines) with copies of its parsing, pinned to it by
# tests, since this plugin's cached copy has no `sdlc.py`. Neither writes the register: a review's
# bugs reach it only through `/sdlc:bug`.

INBOX = Path(".sdlc") / "work" / "inbox.md"
BUG_RE = re.compile(r"^##\s*\[(\d{4}-\d{2}-\d{2})-(\d+)\]\s*\[bug\]\s*(.+)$")
NIT_RE = re.compile(r"^##\s*\[(\d{4}-\d{2}-\d{2}-\d+)\]\s*\[nit\]")
FIELD_RE = re.compile(r"^(Severity|Paths|Introduced by):\s*(.+)$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
TRAILER_RE = re.compile(r"^Sdlc-(Fixes|Base):\s*(.*)$")
CLOSE_PREFIX = "Close "
# Where the eval and the review write, uncommitted: a folder that ignores itself, so a run never
# dirties a checkout and needs nothing of setup.
REPORTS = Path(".sdlc") / "reports"
REPORT_KINDS = ("eval", "review")
SCORE_RE = re.compile(r"^- ([a-z]+): (\d+) of (\d+) caught")


def _words(rest: str) -> tuple[str | None, dict[str, str]]:
    """An `Sdlc-*` line's value: its leading name, when the first word isn't `key=value`, and its
    `key=value` words. Copied from `metrics.parse_trailers`, values kept as text."""
    words = rest.split()
    name = words[0] if words and "=" not in words[0] else None
    fields = {}
    for word in words[1:] if name else words:
        k, _, v = word.partition("=")
        fields[k] = v
    return name, fields


def bug_paths(raw: object) -> list[str] | None:
    """A bug's paths, from the register (a list) or an `Sdlc-Fixes` line's `paths=` (text, or
    `unknown`); None when nobody recorded them. Copied from `sdlc.py`'s `_bug_paths()`."""
    if isinstance(raw, list):
        return raw or None
    if not isinstance(raw, str) or raw in ("", "unknown"):
        return None
    return [p for p in raw.split(",") if p]


def on_paths(said: str, paths: list[str] | None) -> bool | None:
    """Whether a finding's path is one of a bug's paths, under one, or holds one; None when the
    bug's paths are unknown. Copied from `sdlc.py`'s `_on_paths()`."""
    if paths is None:
        return None
    where = (said.split() or [""])[0].split(":", 1)[0].strip("`").rstrip("/")
    for p in paths:
        p = p.strip("`").rstrip("/")
        if where and p and (where == p or where.startswith(p + "/") or p.startswith(where + "/")):
            return True
    return False


def open_bugs(root: Path) -> list[dict]:
    """The register's `[bug]` entries: id, title, reported date, severity, paths and the change
    they were introduced by, read as `sdlc.py`'s `bug_entries()` reads them."""
    path = root / INBOX
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    found: list[dict] = []
    current: dict | None = None
    fenced = False
    for line in text.splitlines():
        if FENCE_RE.match(line):
            fenced = not fenced
            continue
        if fenced:
            continue
        if m := BUG_RE.match(line):
            current = {"id": f"{m.group(1)}-{m.group(2)}", "title": m.group(3).strip(),
                       "reported": m.group(1), "fields": {}}  # fmt: skip
            found.append(current)
        elif line.startswith("#"):
            current = None
        elif current is not None and (f := FIELD_RE.match(line.strip())):
            current["fields"].setdefault(f.group(1), f.group(2).strip())
    out = []
    for b in found:
        fields = b.pop("fields")
        paths = fields.get("Paths", "")
        by = (fields.get("Introduced by") or "").strip() or None
        out.append({**b, "severity": fields.get("Severity", "").strip(),
                    "paths": [p.strip().strip("`") for p in paths.split(",") if p.strip()],
                    "introduced_by": by})  # fmt: skip
    return out


def closes(root: Path, base: str) -> tuple[dict[str, dict], list[dict]]:
    """Every `Close <name>` on the base branch's first-parent line: the change's own commit (the
    close's parent) and the `Sdlc-Base:` it recorded, by name; and every `Sdlc-Fixes:` line on
    them, as the bugs those changes fixed."""
    log = _git(root, "log", "--first-parent", "--format=%x1e%H%x00%P%x00%B", base) or ""
    by_name: dict[str, dict] = {}
    fixed: list[dict] = []
    for record in log.split("\x1e"):
        sha, _, rest = record.partition("\x00")
        parents, _, body = rest.partition("\x00")
        subject = body.strip().splitlines()[0] if body.strip() else ""
        if not subject.startswith(CLOSE_PREFIX) or not parents.split():
            continue
        name = subject[len(CLOSE_PREFIX) :].strip()
        rec = {"commit": parents.split()[0], "base": None}
        for line in body.splitlines():
            if m := TRAILER_RE.match(line.strip()):
                if m.group(1) == "Base":
                    rec["base"] = m.group(2).strip() or None
                else:
                    bug, fields = _words(m.group(2))
                    if bug:
                        fixed.append({"id": bug, **fields})
        by_name.setdefault(name, rec)
    return by_name, fixed


@memo_call
def cmd_escapes(root: Path, limit: int) -> int:
    """The bugs that escaped a review and the change each came in with, newest reported first: the
    fixed ones from `Sdlc-Fixes`, the open ones from the register. Each with the diff to replay:
    from the close's `Sdlc-Base:` to the change's commit, or its last commit alone (`partial`)
    when the close recorded no base. Read-only."""
    base = _base(root)
    if base is None:
        return emit({"refusals": ["no base branch: set [git] base in .sdlc/config.toml"]}, 1)
    by_name, fixed = closes(root, base)
    bugs = [
        {"id": f["id"], "title": None, "reported": f.get("reported"), "severity": f.get("severity"),
         "paths": bug_paths(f.get("paths")), "introduced_by": f.get("introduced_by")}
        for f in fixed
    ] + [{**b, "paths": b["paths"] or None} for b in open_bugs(root)]  # fmt: skip
    found, unattributed, unknown = [], 0, 0
    for b in bugs:
        by = b["introduced_by"]
        if not by or by == "unknown":
            unattributed += 1
            continue
        name = next((n for n in by_name if names_change(n, by)), None)
        if name is None:
            unknown += 1
            continue
        rec = by_name[name]
        start = rec["base"] or f"{rec['commit']}^"
        found.append({**b, "change": name, "commit": rec["commit"], "base": start,
                      "partial": rec["base"] is None})  # fmt: skip
    found.sort(key=lambda e: str(e.get("reported") or ""), reverse=True)
    return emit({"escapes": found[:limit], "listed": len(found), "limit": limit,
                 "unattributed": unattributed, "unknown_change": unknown})  # fmt: skip


@command(
    "escapes",
    "escaped bugs and the diffs that let them in",
    arg("--limit", type=int, default=10),
)
def cli_escapes(root: Path, args) -> int:
    return cmd_escapes(root, args.limit)


def _reports(root: Path) -> Path:
    """`.sdlc/reports/`, made with the `.gitignore` that keeps everything in it out of git."""
    reports = root / REPORTS
    reports.mkdir(parents=True, exist_ok=True)
    ignore = reports / ".gitignore"
    if not ignore.is_file():
        ignore.write_text("*\n", encoding="utf-8", newline="\n")
    return reports


# ---------------------------------------------------------------- a seed built in one answer (261)
#
# `/sdlc-factory:build <seed id> …` opens and builds one register seed, or a group of them as one
# change (285), behind one question. Before the yes, everything is a private draft in the folder
# of the group's first id, its lead, under `.sdlc/reports/`, which ignores itself: `seed` writes
# `entry.md` (every entry, in order: the group's one record), the supervisor its draft `intent.md`
# (and `decisions.md` for a revision's words), `agent <lead> --task spec` the scaffold `spec.md`
# and the spec-writer's run records under `runs/`, and `start <lead> --for build` the hashes of
# what it showed, `shown`. No branch, worktree, issue, commit or number exists, and no host
# command runs, until `open-seed`, after the yes, runs `sdlc.py new` and the setup command the
# question named, and moves what was shown into the change it made, then removes the folder.

SEEDS = REPORTS / "seeds"
SEED_ENTRY, SEED_SHOWN, SEED_OPENED = "entry.md", "shown", "opened"
# Written by `open-seed` just before it runs the setup command, so a rerun never runs it twice.
SEED_SETUP = "setup"
# What `open-seed` moves from the seed folder into the change's, as they are: the spec-writer's
# session and figures, so the change's cost counts its run, its questions, and the revisions'
# words, so a later `--revise` id follows on.
SEED_MOVES = (
    Path("runs") / "spec-writer.sessions",
    COSTS,
    SPEC_QUESTIONS,
    Path("decisions.md"),
    SESSION_STARTS,
)
# The supervisor's design notes of the discussion a change was designed in (486), never
# committed: a seed's in its folder, then a change's in its worktree's `.sdlc/reports/`, where its
# spec-writer runs, which ignores itself. Read by the spec-writer alone; the script only counts
# their lines, hashes them for `shown` and moves them, never reading what they say.
SEED_NOTES = "notes.md"
CHANGE_NOTES = REPORTS / "notes.md"


def _notes(path: Path, shown: str) -> dict:
    """The notes at `path`, as `start` gives them: `path` as `shown`, whether they `exist`, and
    their `lines`, null with none."""
    if not path.is_file():
        return {"path": shown, "exists": False, "lines": None}
    text = path.read_text(encoding="utf-8", errors="replace")
    return {"path": shown, "exists": True, "lines": len(text.splitlines())}


def notes_part(path: Path, rel: str) -> str:
    """The spec prompt's `notes` part naming `rel`, with a space before it, when the notes at
    `path` exist; else nothing, so a run with none sends the prompt it always did."""
    return " " + prompt_part("spec", "notes", path=rel) if path.is_file() else ""


def notes_refusal(checkout: Path, path: Path) -> str | None:
    """Why a spec run can't read the notes at `path`: they exist and git doesn't ignore them,
    tracked or under no ignore, so a commit could take them. `.sdlc/reports/` is made to ignore
    itself in `checkout` first (`_reports()`)."""
    _reports(checkout)
    if not path.is_file():
        return None
    rel = path.relative_to(checkout).as_posix()
    if _git(checkout, "check-ignore", "-q", rel) is not None:
        return None
    return (
        f"the design notes {rel} aren't ignored by git, so a commit could take them: remove it "
        f"from git (git rm --cached {rel}), then run it again"
    )


# The line `sdlc.py new` ends with, naming the change it made, and the one naming the issue it
# opened. `CREATED_RE` is a copy of autopilot's, pinned by a test.
CREATED_RE = re.compile(r"^■ (\d{3,}-[a-z0-9][a-z0-9-]*) — tier")
ISSUE_OPENED_RE = re.compile(r"^\s*opened\s+(\S+)\s*$")
# The template's heading, `# NNN — TITLE`, as a draft keeps it, and its title. A copy of
# autopilot's `NNN_HEADING_RE`, pinned by a test.
NNN_HEADING_RE = re.compile(r"^# NNN\b", re.M)
DRAFT_TITLE_RE = re.compile(r"^# NNN — (.+?)\s*$", re.M)
# An entry's `Origin:` and `Issue:` lines, read as `/sdlc:intent` reads them.
ORIGIN_LINE_RE = re.compile(r"^Origin:\s*(\S+)", re.M)
ISSUE_LINE_RE = re.compile(r"^Issue:\s*(.*?)\s*$", re.M)
ENTRY_TAG_RE = re.compile(r"^##\s*\[[^\]]+\]\s*\[([^\]]+)\]")
SEED_INTENT = "/sdlc:intent {seed} and its `yes, for the factory`"


# A checkout's main checkout, by the checkout resolved, asked once a process (385 R7), as
# `_COMMON_DIRS`: a failed read is never kept.
_MAIN_CHECKOUTS: dict[Path, Path] = {}


def main_checkout(root: Path) -> Path:
    """The repo's main checkout, the first git lists, from any of its checkouts. Kept in
    `_MAIN_CHECKOUTS` once read; `root` itself, unkept, when git lists none."""
    key = root.resolve()
    if key in _MAIN_CHECKOUTS:
        return _MAIN_CHECKOUTS[key]
    found = _all_checkouts(root)
    if not found:
        return root
    _MAIN_CHECKOUTS[key] = found[0]
    return found[0]


def seed_folder(main: Path, seed: str) -> Path:
    """Where seed `seed`'s private drafts live until the yes: `.sdlc/reports/seeds/<id>/`."""
    return main / SEEDS / seed


def entry_text(main: Path, seed: str) -> str:
    """The register entry for `seed`, its heading and its lines, from the main checkout. A copy of
    autopilot's `seed_text()`, pinned by a test."""
    path = main / INBOX
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    out, inside = [], False
    for line in lines:
        m = ENTRY_RE.match(line)
        if m:
            inside = m.group(1) == seed
        elif inside and ENTRY_END_RE.match(line):
            inside = False
        if inside:
            out.append(line)
    return "\n".join(out).strip() + "\n"


def entry_fields(text: str) -> dict:
    """An entry's `kind` (its tag), `closes` (its `Issue:` numbers, None when a line isn't `#N`)
    and `origin` (`host` only on `Origin: host`), read from `entry_text()`'s text."""
    tag = ENTRY_TAG_RE.match(text)
    closes: list[int] | None = []
    for value in ISSUE_LINE_RE.findall(text):
        found = [p.strip() for p in value.split(",") if p.strip()]
        if not found or not all(re.fullmatch(r"#\d+", p) for p in found):
            closes = None
            break
        closes += [int(p[1:]) for p in found if int(p[1:]) not in closes]
    origin = ORIGIN_LINE_RE.search(text)
    return {
        "kind": tag.group(1) if tag else None,
        "closes": closes,
        "origin": "host" if origin and origin.group(1).lower() == "host" else "self",
    }


def template_file(main: Path, name: str) -> Path | None:
    """The template `sdlc.py new` scaffolds `name` from: the host's override, else the plugin's
    of this factory's own version; None when neither can be found."""
    host = main / ".sdlc" / "templates" / name
    if host.is_file():
        return host
    path, _ = sdlc_path()
    return path.parents[1] / "templates" / name if path else None


def _seed_items(main: Path) -> tuple[list[dict], list[str] | None, str | None, dict]:
    """`sdlc.py status --json`'s `next_up` items, the product doc's open outcome ids (None with no
    product doc), or why they can't be read, and each seed's standing by id (`next_up.seeds`,
    294): its `state`, `change`, `after` and `depends_on`."""
    code, data, said = _sdlc(["status", "--json"], main)
    if code or data is None:
        return [], None, f"sdlc.py status couldn't be read: {said.strip()[-300:]}", {}
    found = data.get("next_up") or {}
    items = list(found.get("items") or [])
    seeds = found.get("seeds") if isinstance(found.get("seeds"), dict) else {}
    outcomes = data.get("outcomes")
    return items, list(outcomes) if isinstance(outcomes, list) else None, None, seeds


def not_open(ident: str, seeds: dict) -> str:
    """Why seed `ident` isn't open, from its standing in `seeds` (294 R6): it waits on its
    `After:` seeds, each named with the change that took it or none; an open change takes it, or
    a `[building]` tag; or no entry in the register has that id."""
    seed = seeds.get(ident)
    if seed is None:
        return f"{ident}: no entry in the register has that id"
    if seed.get("state") == "waiting":
        after = [
            f"{a.get('id') or a.get('title')} ("
            + (f"taken by {a['change']}" if a.get("change") else "no change has taken it") + ")"
            for a in seed.get("after") or [] if a.get("open")
        ]  # fmt: skip
        return (
            f"{ident} waits on its After: seeds, {_listed(after)}: it opens once a change has "
            "taken each"
        )
    if seed.get("state") == "building":
        if seed.get("change"):
            return f"{ident} is already taken by open change {seed['change']}"
        return f"{ident} is tagged [building]: an open change takes it"
    return f"{ident} isn't ready to open"


def after_warnings(ident: str, seeds: dict) -> list[str]:
    """A taken `After:` seed of `ident` with no change to name, a legacy `[building]` tag, which
    sets no wait (294 R5)."""
    seed = seeds.get(ident) or {}
    if seed.get("state") != "ready":
        return []
    return [
        f"{ident} comes after {a.get('id') or a.get('title')}, tagged [building] with no open "
        "change to name: no wait is set on it"
        for a in seed.get("after") or [] if a.get("open") and not a.get("change")
    ]  # fmt: skip


def group_depends(ids: list[str], seeds: dict) -> list[str]:
    """The numbers of the changes the group's `After:` seeds wait on, once each, ascending by
    value: the union of each id's `depends_on` (294 R5)."""
    found = {n for i in ids for n in (seeds.get(i) or {}).get("depends_on") or []}
    return sorted(found, key=int)


def _seed_config(main: Path) -> tuple[dict, str | None]:
    """`sdlc.py config`, or why it can't be read."""
    code, data, said = _sdlc(["config"], main)
    if code or data is None:
        return {}, f"sdlc.py config couldn't be read: {said.strip()[-300:]}"
    return data, None


def _outcome_names(config: dict, open_ids: list[str] | None) -> list[dict] | None:
    """Each open outcome's `id` and `name`, from `config`'s product doc; None without one."""
    product = (config.get("docs") or {}).get("product") or {}
    if not product.get("exists") or open_ids is None:
        return None
    listed = [o for o in product.get("outcomes") or [] if isinstance(o, dict)]
    return [{"id": o.get("id"), "name": o.get("name")} for o in listed if o.get("id") in open_ids]


def _location_refusals(root: Path, main: Path) -> list[str]:
    """Why the seed path can't run from `root`: only from the main checkout, on the base branch,
    where the spec is drafted on the code `new` branches the change from."""
    if root.resolve() != main.resolve():
        return [f"run it from the main checkout, {main.as_posix()}: the seed path drafts there"]
    base = _base(main)
    if base is None:
        return ["no base branch: set [git] base in .sdlc/config.toml"]
    if current_branch(main) != base:
        return [f"the main checkout is on {current_branch(main)!r}, not the base branch {base}"]
    return []


def seed_entries(text: str) -> list[tuple[str, str]]:
    """A seed folder's `entry.md` as `(id, text)` pairs, in the order `seed` wrote them: split at
    each entry's heading (`ENTRY_RE`), each text as `entry_text()` gives it."""
    found: list[tuple[str, list[str]]] = []
    for line in text.splitlines():
        if m := ENTRY_RE.match(line):
            found.append((m.group(1), []))
        if found:
            found[-1][1].append(line)
    return [(i, "\n".join(lines).strip() + "\n") for i, lines in found]


def seed_ids(folder: Path) -> list[str] | None:
    """The ids `folder`'s `entry.md` holds, in order; None with no `entry.md`."""
    path = folder / SEED_ENTRY
    if not path.is_file():
        return None
    return [i for i, _ in seed_entries(path.read_text(encoding="utf-8"))]


def _base_setup(main: Path) -> str | None:
    """`[commands] worktree_setup` as the base branch holds it (`_base_command()`): what `start`
    names in the question and `open-seed` runs, the same for both."""
    base = _base(main)
    return _base_command(main, base, "worktree_setup") if base else None


def _nits_reader(main: Path):
    """One reading of `sdlc.py nits`, taken at the first call and kept for every later one, so
    two checks of one step share it (423)."""
    kept: list = []

    def read() -> tuple:
        if not kept:
            kept.append(_sdlc(["nits"], main))
        return kept[0]

    return read


def _seed_nits(main: Path, read=None) -> tuple[list[str], str | None]:
    """The ids of the register's nits no open change claims (`sdlc.py nits`'s `building` and
    `taken_by` both null), or why they can't be read; from `read` (`_nits_reader()`) when
    given."""
    code, data, said = (read or _nits_reader(main))()
    if data is None:
        return [], f"sdlc.py nits couldn't be read: {said.strip()[-300:] or f'exit {code}'}"
    return [
        n.get("id") for n in data.get("nits") or []
        if n.get("building") is None and n.get("taken_by") is None
    ], None  # fmt: skip


def offered_nits(
    main: Path, base: str | None, texts: list[str], exclude: list[str]
) -> tuple[list[dict], str | None]:
    """The register's open nits a change naming `texts` is offered (371 R9), as `/sdlc:intent` and
    `/sdlc:spec` offer them by hand: those no open change claims (`sdlc.py nits`'s `building` and
    `taken_by` both null), not in `exclude`, with a path that is a file `holding.named_paths()`
    reads in `texts` on `base`, sits under a directory it reads, or is a directory holding one;
    each with its id, title, theme, cost, value and paths, in the register's order. `sdlc.py nits`
    is read once, and only when `texts` name a path. ([], why) when it can't be read: never a
    stop."""
    files, dirs = holding.named_paths(holding._tracked(main, base), texts) if base else ((), ())
    named = set(files) | set(dirs)
    if not named:
        return [], None
    code, data, said = _sdlc(["nits"], main)
    if data is None:
        why = said.strip()[-300:] or f"exit {code}"
        return [], f"sdlc.py nits couldn't be read, so no nits are offered: {why}"

    def touches(path: str) -> bool:
        p = path.strip().strip("`").rstrip("/")
        return bool(p) and (
            p in named
            or any(p.startswith(d + "/") for d in dirs)
            or any(n.startswith(p + "/") for n in named)
        )

    return [
        {k: n.get(k) for k in ("id", "title", "theme", "cost", "value", "paths")}
        for n in data.get("nits") or []
        if n.get("building") is None and n.get("taken_by") is None and n.get("id") not in exclude
        and any(touches(p) for p in n.get("paths") or [])
    ], None  # fmt: skip


def offer_part(main: Path, base: str | None, texts: list[str], exclude: list[str]) -> str:
    """The spec prompt's `nits` part for `offered_nits()`, a space before it, each nit as
    `<id> "<title>" (<cost> <value>, <theme>; <paths>)`; empty when none is offered or under
    autopilot, which takes no nit unasked (371 R10, R11). A register that can't be read is said
    on stderr, and offers none."""
    if autopilot_running(main):
        return ""
    nits, why = offered_nits(main, base, texts, exclude)
    if why:
        print(f"⚠  {why}", file=sys.stderr)
    if not nits:
        return ""
    listed = "; ".join(
        f'{n["id"]} "{n["title"]}" ({n["cost"]} {n["value"]}, {n["theme"]}; '
        f"{', '.join(n['paths'] or [])})"
        for n in nits
    )
    return " " + prompt_part("spec", "nits", nits=listed)


ENTRY_TITLE_RE = re.compile(r"^##\s*\[[^\]]+\]\s*\[[^\]]+\]\s*(.*?)\s*$", re.M)


def _group_fields(entries: list[dict]) -> dict:
    """A group's own fields from its entries (R1): `idea` its ideas and bugs, `fixes` its bugs,
    `nits` its nits, `closes` every `Issue:` number once, `origin` `host` when any entry is."""
    closes: list[int] = []
    for e in entries:
        closes += [n for n in e["closes"] or [] if n not in closes]
    return {
        "idea": [e["id"] for e in entries if e["kind"] != "nit"],
        "fixes": [e["id"] for e in entries if e["kind"] == "bug"],
        "nits": [e["id"] for e in entries if e["kind"] == "nit"],
        "closes": closes,
        "origin": "host" if any(e["origin"] == "host" for e in entries) else "self",
    }


def _other_folders(main: Path, lead: str, ids: list[str]) -> list[str]:
    """Why another seed folder stands in the group's way: one whose `entry.md` names one of
    `ids`, or the lead's own holding a different group."""
    found = []
    seeds = main / SEEDS
    for folder in sorted(seeds.iterdir()) if seeds.is_dir() else []:
        held = seed_ids(folder) if folder.is_dir() else None
        if held is None:
            continue
        if folder.name == lead:
            if held != ids:
                found.append(
                    f"{lead}'s folder holds another group ({', '.join(held)}): run seed {lead} "
                    "--discard first"
                )  # fmt: skip
        elif shared := [i for i in ids if i in held]:
            found.append(
                f"{', '.join(shared)} already in seed {folder.name}'s folder: build it there, or "
                f"run seed {folder.name} --discard first"
            )  # fmt: skip
    return found


@memo_call
def cmd_seed(root: Path, ids: list[str] | str, discard: bool = False) -> int:
    """Prepare the private draft folder of the seed group `ids` (one or more register ids, a
    repeat once, the first its lead), `.sdlc/reports/seeds/<lead>/`, writing only its `entry.md`,
    every entry's text in the order given, and say what the skill drafts its intent from; or, with
    `discard` and the lead alone, remove that folder and nothing else, refused once `open-seed`
    made the change. Refused whole, writing nothing, for a batch, an id that isn't an open seed or
    an open, unclaimed nit, an `Issue:` line that isn't `#N`, an id another seed folder holds, a
    lead's folder holding another group, a checkout that isn't the main one on the base branch,
    and a repo whose `.sdlc/work/` is ignored. A `commands.worktree_setup` is named, never run.
    The register is never edited. Its `offered_nits` are the open nits on the paths the entries
    name, the group's own left out (`offered_nits()`, 371 R12)."""
    main = main_checkout(root)
    ids = list(dict.fromkeys([ids] if isinstance(ids, str) else ids))
    ident = ids[0]
    out: dict = {"seed": ident, "folder": None, "refusals": []}
    for word in ids:
        if ";" in word:
            out["refusals"].append(
                f"{word!r} is a batch: build one change at a time, or open the batch with "
                + SEED_INTENT.format(seed=word)
            )
        elif not ENTRY_ID_RE.match(word):
            out["refusals"].append(f"{word!r} isn't a register id (YYYY-MM-DD-N)")
    if out["refusals"]:
        return emit(out, 1)
    folder = seed_folder(main, ident)
    out["folder"] = folder.relative_to(main).as_posix()
    opened = folder / SEED_OPENED
    if discard:
        if len(ids) > 1:
            out["refusals"].append(
                f"--discard takes the group's lead alone: seed {ident} --discard"
            )
            return emit(out, 1)
        if opened.is_file():
            name = opened.read_text(encoding="utf-8").split()[0]
            out["refusals"].append(
                f"{ident} was opened as {name}: finish it with open-seed {ident}, never discard"
            )
            return emit(out, 1)
        existed = folder.is_dir()
        if existed:
            shutil.rmtree(folder)
        return emit({**out, "discarded": existed})
    out["refusals"] = _location_refusals(root, main)
    if out["refusals"]:
        return emit(out, 1)
    config, why = _seed_config(main)
    items, open_ids, why_items, seeds = _seed_items(main) if not why else ([], None, None, {})
    for problem in (why, why_items):
        if problem:
            out["refusals"].append(problem)
    work = config.get("work") or {}
    way = SEED_INTENT.format(seed=" ".join(ids))
    if work.get("ignored"):
        out["refusals"].append(f".sdlc/work/ is ignored, so new refuses: {way} says how to fix it")
    texts = {i: entry_text(main, i) for i in ids}
    kinds = {i: (m.group(1) if (m := ENTRY_TAG_RE.match(texts[i])) else None) for i in ids}
    nits = [i for i in ids if kinds[i] == "nit"]
    free_nits, why_nits = _seed_nits(main) if nits and not out["refusals"] else ([], None)
    if why_nits:
        out["refusals"].append(why_nits)
    entries = []
    for i in ids:
        fields = entry_fields(texts[i])
        item = next((x for x in items if x.get("id") == i), None)
        if kinds[i] == "nit":
            if not why_nits and i not in free_nits:
                out["refusals"].append(
                    f"{i} isn't an open nit: unknown, or an open change takes it"
                )  # fmt: skip
        elif not (why or why_items) and item is None:
            hint = ""
            if i == ident and opened.is_file():
                hint = f"; it was opened: finish it with open-seed {i}"
            out["refusals"].append(not_open(i, seeds) + hint)
        if fields["closes"] is None or (item is not None and item.get("issues") is None):
            out["refusals"].append(
                f"{i}'s Issue: line isn't #N, so its closes: can't be written: fix the entry first"
            )
        title = ENTRY_TITLE_RE.match(texts[i])
        entries.append({
            "id": i, "kind": (item or {}).get("kind") or fields["kind"] or kinds[i],
            "title": (item or {}).get("title") or (title.group(1) if title else None),
            "closes": fields["closes"], "origin": fields["origin"],
        })  # fmt: skip
    if not out["refusals"]:
        out["refusals"] += _other_folders(main, ident, ids)
    if out["refusals"]:
        return emit(out, 1)
    _reports(main)
    folder.mkdir(parents=True, exist_ok=True)
    text = "\n".join(texts[i] for i in ids)
    (folder / SEED_ENTRY).write_text(text, encoding="utf-8", newline="\n")
    group = _group_fields(entries)
    # The open nits on the entries' paths, for a Tier 1's Approach to take in (371 R12).
    offered, why_offered = offered_nits(main, _base(main), [text], ids)
    out.update(
        ids=ids, entries=entries, kind=entries[0]["kind"], title=entries[0]["title"],
        **group, intent_template=_intent_template(main), outcomes=_outcome_names(config, open_ids),
        ids_from=(config.get("archive") or {}).get("ids_from"), base=_base(main),
        worktree_setup=_base_setup(main), depends_on=group_depends(ids, seeds),
        warnings=[w for i in ids for w in after_warnings(i, seeds)]
        + ([why_offered] if why_offered else []),
        offered_nits=offered,
    )  # fmt: skip
    return emit(out)


@command(
    "seed",
    "prepare a seed group's private draft folder for /sdlc-factory:build, or --discard it",
    arg("id", nargs="+", help="the register ids, YYYY-MM-DD-N, the first the group's lead"),
    arg("--discard", action="store_true", help="remove the lead's draft folder, and nothing else"),
)
def cli_seed(root: Path, args) -> int:
    return cmd_seed(root, args.id, args.discard)


def _seed_draft(folder: Path) -> tuple[str | None, dict, str | None]:
    """The seed's draft `intent.md`, its frontmatter, and its title (`# NNN — <title>`, else the
    slug, de-hyphenated, as `new` titles a change with none); (None, {}, None) with no draft."""
    path = folder / "intent.md"
    if not path.is_file():
        return None, {}, None
    text = path.read_text(encoding="utf-8")
    meta = frontmatter(text)
    m = DRAFT_TITLE_RE.search(text)
    return text, meta, m.group(1) if m else (meta.get("slug") or "").replace("-", " ")


def seed_scaffold(main: Path, slug: str, title: str) -> str | None:
    """The spec template as `sdlc.py`'s `render_template()` renders it for `new`, but with `NNN`
    kept, since no number exists before the yes: the slug, today and the title filled."""
    path = template_file(main, "spec.md")
    if path is None or not path.is_file():
        return None
    text = path.read_text(encoding="utf-8")
    stamp = date.today().isoformat()
    return text.replace("SLUG", slug).replace("YYYY-MM-DD", stamp).replace("TITLE", title)


def seed_spec_prompt(main: Path, folder: Path, words: str | None, recheck: bool) -> str:
    """The seed's spec-writer prompt: a revision's or a recheck's part to the session resumed,
    else `common.head` naming the seed folder and the main checkout, `spec.draft`, and
    `spec.seed`, which says the change isn't opened and its scaffold's `NNN` stays, then the open
    nits on the draft intent's paths, the group's own left out (`offer_part()`, 371 R11). A first
    draft and a revision end with the seed's design notes, when it has them (`notes_part()`, 486
    R3); a recheck, about the draft's form, never does."""
    notes = notes_part(folder / SEED_NOTES, (folder / SEED_NOTES).relative_to(main).as_posix())
    if words is not None:
        return prompt_part("spec", "revise", words=words) + notes
    if recheck:
        return prompt_part("spec", "recheck")
    rel = folder.relative_to(main).as_posix()
    head = prompt_part("common", "head", rel=rel, root=main)
    intent = folder / "intent.md"
    texts = [intent.read_text(encoding="utf-8")] if intent.is_file() else []
    offer = offer_part(main, _base(main), texts, seed_ids(folder) or [])
    return f"{head} {prompt_part('spec', 'draft')} {prompt_part('spec', 'seed')}{offer}{notes}"


@memo_call
def cmd_seed_spec(root: Path, seed: str, revise: str | None, recheck: bool) -> int:
    """Run the spec-writer on seed `seed`'s draft intent before any change exists, as a session in
    the main checkout, and file its reply in the seed folder's `runs/` as `agent` files a change's
    (`_file_draft()`). Writes only in that folder: the scaffold `spec.md` before a first draft,
    the draft and its questions, `runs/spec-writer.sessions` and `runs/costs.jsonl`. `--revise`
    (words from the folder's `decisions.md`) and `--recheck` resume the session. Refused, running
    no agent, with no seed folder, no draft intent, or a draft that isn't Tier 2."""
    main = main_checkout(root)
    folder = seed_folder(main, seed)
    rel = folder.relative_to(main).as_posix()
    text, meta, title = _seed_draft(folder)
    refusals = []
    if not folder.is_dir():
        refusals.append(f"no seed folder {rel}: run seed {seed} first")
    elif text is None:
        refusals.append(f"no draft intent.md in {rel}: draft the intent first")
    elif meta.get("tier") != "2":
        refusals.append(f"the draft is tier {meta.get('tier')}: only a Tier 2 has a spec")
    if not refusals and (why := prompt_refusal("spec")):
        refusals.append(why)
    words = read_revision(folder, revise) if revise and not refusals else None
    if revise and not refusals and words is None:
        refusals.append(
            f"{revise} isn't a `- [x] {revise} (person, revise): …` line in decisions.md"
        )
    sessions = folder / "runs" / "spec-writer.sessions"
    resumed = bool(revise or recheck)
    ids = sessions.read_text(encoding="utf-8").split() if sessions.is_file() else []
    if resumed and not refusals and not ids:
        refusals.append("no spec-writer session to resume: run --task spec first")
    scaffold = None if refusals or resumed else seed_scaffold(main, meta.get("slug") or "", title)
    if not refusals and not resumed and scaffold is None:
        refusals.append("no spec.md template: install sdlc beside the factory")
    # Design notes git doesn't ignore never reach a session, which a commit could then take (486).
    if not refusals and (why := notes_refusal(main, folder / SEED_NOTES)):
        refusals.append(why)
    if refusals:
        return emit({"seed": seed, "refusals": refusals}, 1)
    cfg, _ = load_config(main)
    role = "spec-writer"
    # Its model and effort, a resume's from its start (454 R5); never Fable under autopilot (R13).
    session = ids[-1] if resumed else str(uuid.uuid4())
    model, effort, model_from = started_as(main, folder, session, resumed, role, cfg, 2, "full",
                                           None)  # fmt: skip
    if is_fable(model) and autopilot_running(main):
        why = f"autopilot never runs a session on Fable: the {role} would run on {model}"
        return emit({"seed": seed, "task": "spec", "role": role, "problem": why}, 1)
    if not resumed and (why := _unvouched_refusal(main, folder, folder / SESSION_STARTS)):
        return emit({"seed": seed, "refusals": [why]}, 1)
    hold = ExitStack()
    # Its weight in the machine's pool (355 R4), before anything is written (R8).
    try:
        hold.enter_context(agent_hold(main, cfg["machine"], f"seed-{seed}"))
    except SlotWaitExpired as e:
        return emit({"seed": seed, "task": "spec", "role": role,
                     "problem": _agent_wait_problem(e)}, 1)  # fmt: skip
    with hold:
        how = "--resume" if resumed else "--session-id"
        if not resumed:
            row = {"session": session, "role": role, "model": model, "effort": effort,
                   "model_from": model_from}  # fmt: skip
            # A row the ledger can't take is left out: its resume then runs as one with no
            # row, on `model_for()`'s model and no effort (R5), never a stop.
            with suppress(OSError):
                record_session_start(main, folder, row)
        (folder / "runs").mkdir(parents=True, exist_ok=True)
        if scaffold is not None:
            (folder / "spec.md").write_text(scaffold, encoding="utf-8", newline="\n")
        if not resumed:
            with sessions.open("a", encoding="utf-8", newline="\n") as f:
                f.write(session + "\n")
        argv = ["claude", "-p", seed_spec_prompt(main, folder, words, recheck)]
        argv += ["--agent", f"sdlc-factory:{role}", "--model", model, *effort_args(effort)]
        argv += ["--permission-mode", cfg["mode"], "--output-format", "stream-json", "--verbose"]
        argv += [how, session]
        tagged = {"purpose": purpose_of("spec", role, None, 1, None, cost_rows(folder)),
                  "task": "spec", "round": None}  # fmt: skip
        started = _utc_now()
        code, replies, problem, figures, *_ = _claude(argv, main)
        note = AGENT_HOLD.get("note")
    if figures:
        record_cost(folder, session, role, model, figures, started, _utc_now(), tagged,
                    effort=effort, model_from=model_from)  # fmt: skip
    out = {"seed": seed, "task": "spec", "role": role, "model": model, "session": session,
           "to": (folder / SPEC_DRAFT).relative_to(main).as_posix(), "exit": code}  # fmt: skip
    # The notes the prompt named, if any (486 R5): never on a recheck.
    sent = (folder / SEED_NOTES).is_file() and (bool(revise) or not recheck)
    out["notes"] = (folder / SEED_NOTES).relative_to(main).as_posix() if sent else None
    if note:
        out["note"] = note
    if problem:
        return emit({**out, "problem": problem}, 1)
    reply = next((r for r in reversed(replies) if holds(role, r)), replies[-1])
    reply = _host_redacted(_placeholders(reply, main), main)
    return emit({**out, **_file_draft(main, folder, reply)})


OUTCOME_ID_RE = re.compile(r"\bO\d+\b")


def serving_clause(serves: str, outcomes: list[dict] | None) -> str | None:
    """`/sdlc:intent`'s serving clause for a draft's `serves:` value: each outcome with its name,
    `serving no outcome` for `none` or no line (as `sdlc.py`'s `serves_errors()` reads it, 410),
    and None, no clause, without a product doc (`outcomes`)."""
    if outcomes is None:
        return None
    names = {o.get("id"): o.get("name") for o in outcomes}
    ids = list(dict.fromkeys(OUTCOME_ID_RE.findall(serves or "")))
    if not ids:
        return "serving no outcome"
    return "serving " + _listed([f"{i} ({names[i]})" if names.get(i) else i for i in ids])


def seed_question(
    start: dict, check: str | None, sensitive: list[str], serving: str | None, origin: str,
    ids_from: str | None, *, setup: str | None = None,
) -> str:  # fmt: skip
    """The build gate's question for a seed group, worded here so the skill never words its own:
    open every id (`start`'s `ids`, else its `seed`) as a change of its tier (`NNN` until `new`
    claims the number), each nit its drafts take in beyond the group (`nits_beyond`, 371 R13),
    what it serves and where it came from as `/sdlc:intent` asks them, the
    GitHub issue a yes opens, the worktree and the `setup` command that runs on it, as
    configured, a Tier 2's spec and its spend so far, then `build_question()`'s run clauses,
    unchanged. A Tier 2 offers `revise a requirement` and leaves `no` to a dismissed dialog; a
    Tier 1 offers `no`."""
    tier, base = start["tier"], start["base"]
    seeds = _listed(start.get("ids") or [start["seed"]])
    parts = [f"Open {seeds} as Tier {tier} change NNN-{start['slug']} (NNN if still free when "
             "created)"]  # fmt: skip
    if beyond := start.get("nits_beyond"):
        # Each nit taken in beyond the group, which the yes takes off the register (371 R13).
        parts.append(f"taking in nit{'s' if len(beyond) > 1 else ''} {_listed(beyond)} from "
                     "the register")  # fmt: skip
    if serving:
        parts.append(serving)
    parts.append("found in a host" if origin == "host" else "found here")
    question = ", ".join(parts)
    if ids_from == "github":
        question += ", opening its GitHub issue with this title and intent"
    question += f", in a new worktree and branch off {base}"
    if setup:
        question += f", set up by running `{setup}` from the main checkout"
    if tier == 2 and not start.get("hold_only"):
        question += ", write this spec (the spec-writer's draft run already spent)"
    question += ", and run the factory on it: the builder plans and builds it"
    question += run_clauses(start, check, sensitive)
    answers = (
        "yes / edit the intent / revise a requirement / change the tier"
        if tier == 2
        else "yes / edit the intent / change the tier / no"
    )
    return f"{question} ({answers})"


def _frontmatter_lines(text: str) -> list[str]:
    """The lines inside `text`'s `---` block, as written."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return []
    end = next((i for i, ln in enumerate(lines) if i and ln.strip() == "---"), len(lines))
    return lines[1:end]


def seed_preview(
    intent: str, spec: str | None, start: dict, check: str | None, *, setup: str | None = None,
    waits: list[dict] | None = None, notes: dict | None = None,
) -> str:  # fmt: skip
    """The seed gate's dialog preview: with a hold, a `Waits on:` line for each of `waits`; the
    draft intent's frontmatter, `## Problem` and `## Outcome`, a Tier 2's spec draft's
    `## Requirements`, a Tier 1's `Nits taken in:` line from its Approach (371 R13), the
    worktree's `setup` command, the design notes' one line when they exist (`_notes()`, 486 R8),
    then `build_preview()`'s run, cut to `PREVIEW_LINES`; the skill shows all of it above, the
    notes whole."""
    lines = [*holding.wait_lines(waits), *_frontmatter_lines(intent)]
    for text, heading in (
        (intent, "## Problem"),
        (intent, "## Outcome"),
        (spec, "## Requirements"),
    ):
        if text is not None:
            lines += ["", heading, "", _section(text, heading).strip("\n")]
    # A Tier 1's nits taken in are on its Approach, which the preview shows no more of (371 R13);
    # a Tier 2's are on the Requirements above.
    if start.get("tier") == 1 and (taken := taken_lines(_section(intent, "## Approach"))):
        lines += ["", f"Nits taken in: {' '.join(taken.split())}"]
    if setup:
        lines += ["", f"Worktree setup: {setup}"]
    if notes and notes["exists"]:
        lines += ["", f"Design notes: {notes['path']} ({notes['lines']} lines), read by the "
                      "spec-writer and kept, ignored, in the change's worktree"]  # fmt: skip
    lines += ["", build_preview(start, check)]
    return _preview_cut("\n".join(lines), None)


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def missing_nits(folder: Path, tier: int) -> list[str]:
    """The group's nits (`entry.md`'s `[nit]` entries) the seed's drafts don't take in: not on a
    `Nits taken in:` line (`taken_lines()`) of the draft intent's `## Approach` for a Tier 1, or
    the spec draft's `## Requirements` for a Tier 2, each id matched whole, as `named_nits()`
    reads a change's. Never an id in prose."""
    entry = folder / SEED_ENTRY
    text = entry.read_text(encoding="utf-8") if entry.is_file() else ""
    nits = [
        i for i, e in seed_entries(text) if (m := ENTRY_TAG_RE.match(e)) and m.group(1) == "nit"
    ]
    named = drafts_taken(folder, tier)
    return [i for i in nits if not re.search(rf"(?<![\w-]){re.escape(i)}(?![\w-])", named)]


def drafts_taken(folder: Path, tier: int) -> str:
    """The seed's drafts' `Nits taken in:` text (`taken_lines()`): the draft intent's
    `## Approach` for a Tier 1, the spec draft's `## Requirements` for a Tier 2."""
    path, heading = (folder / "intent.md", "## Approach") if tier == 1 else (
        folder / SPEC_DRAFT, "## Requirements")  # fmt: skip
    draft = path.read_text(encoding="utf-8") if path.is_file() else ""
    return taken_lines(_section(draft, heading))


TAKEN_ID_RE = re.compile(r"(?<![\w-])\d{4}-\d{2}-\d{2}-\d+(?![\w-])")


def nits_beyond(folder: Path, tier: int) -> list[str]:
    """The ids the seed's drafts take in (`drafts_taken()`) that aren't the group's own, once
    each, in order: nits from the register the drafts took in on their paths (371 R13). A Tier 2
    reads its intent's Approach line after its spec draft's, since the landing retires both
    (`NIT_SECTIONS`)."""
    group = seed_ids(folder) or []
    taken = drafts_taken(folder, tier)
    if tier == 2:
        taken += "\n" + drafts_taken(folder, 1)
    found = TAKEN_ID_RE.findall(taken)
    return [i for i in dict.fromkeys(found) if i not in group]


def beyond_refusals(
    main: Path, folder: Path, tier: int, seed: str, read=None
) -> tuple[list[str], list[str]]:
    """The nits the seed's drafts take in beyond the group (`nits_beyond()`), and why each can't
    be taken now (371 R14): one no longer an open nit, or one an open change claims, named with
    the change (`sdlc.py nits`'s `building`, else `taken_by`). `start` asks it before the
    question, and `open-seed` again at the yes, since a change opened between the two can claim
    the same nit (412). `sdlc.py nits` is read only when the drafts take one in, from `read`
    (`_nits_reader()`) when given."""
    beyond = nits_beyond(folder, tier)
    if not beyond:
        return [], []
    code, data, said = (read or _nits_reader(main))()
    if data is None:
        return beyond, [f"sdlc.py nits couldn't be read: {said.strip()[-300:] or f'exit {code}'}"]
    held = {n.get("id"): n.get("building") or n.get("taken_by") for n in data.get("nits") or []}
    way = f"take it off the `Nits taken in:` line, then run start {seed} again"
    return beyond, [
        f"the drafts take in {i}, which isn't an open nit in the register: {way}"
        if i not in held else f"the drafts take in {i}, which open change {held[i]} claims: {way}"
        for i in beyond if i not in held or held[i]
    ]  # fmt: skip


def _group_has_nit(folder: Path) -> bool:
    """Whether the group `entry.md` holds has a nit among it."""
    entry = folder / SEED_ENTRY
    text = entry.read_text(encoding="utf-8") if entry.is_file() else ""
    return any((m := ENTRY_TAG_RE.match(e)) and m.group(1) == "nit" for _, e in seed_entries(text))


def missing_waits(folder: Path, seeds: dict) -> list[str]:
    """The numbers the group's `After:` seeds wait on (`group_depends()`, from `status --json`'s
    standing) that the draft intent's `depends_on:` leaves out (294 R8), matched by value, so
    `9` and `009` are one number."""
    ids = seed_ids(folder) or []
    path = folder / "intent.md"
    have = depends_ids(path.read_text(encoding="utf-8")) if path.is_file() else []
    values = {int(h) for h in have if h.isdigit()}
    return [n for n in group_depends(ids, seeds) if int(n) not in values]


@memo_call
def cmd_seed_start(root: Path, seed: str, purpose: str, model: str | None = None) -> int:
    """Whether a build may start on seed `seed`'s drafts, and what it will run with, as `start`
    says for a change: the run's fields for the draft's tier, the seed's, and the question and
    preview the script words (`seed_question()`, `seed_preview()`), for the group `entry.md` holds
    (`ids`) and the base branch's `commands.worktree_setup`. Its one write is `shown`, in the seed
    folder: the hashes of the draft intent and a Tier 2's spec draft, the ids and the setup
    command, and the design notes' hash or null, which `open-seed` checks before it makes the
    change. Refused, writing nothing, for
    any purpose but a build, with no `entry.md` or no draft, a tier that isn't 1 or 2, no slug, a
    Tier 2 with no spec draft, a nit of the group missing from the drafts' `Nits taken in:` line
    (`missing_nits()`), a `depends_on:` that leaves out a change the group's `After:` seeds wait
    on (`missing_waits()`), or no base. A Tier 2 with no spec draft, no nit in the group and a
    `depends_on:` wait is asked the hold alone (`hold_only`, 294 R9): it opens with no spec,
    held at `stage: plan`, and its spec is drafted when the hold is released. `model` `fable`
    shows the run with its builder on Fable, as `start` does for a change (454 R8), refused under
    autopilot. It always gives `notes`, the seed's design notes (`SEED_NOTES`), relative to the
    main checkout, whether they exist and their lines; with them, the preview names them in one
    line and `shown` holds their hash (486 R8, R9)."""
    main = main_checkout(root)
    fable = model == FABLE
    folder = seed_folder(main, seed)
    cfg, warnings = load_config(main)
    text, meta, _ = _seed_draft(folder)
    ids = seed_ids(folder)
    tier = int(meta["tier"]) if meta.get("tier") in ("1", "2") else None
    out: dict = {"seed": seed, "folder": folder.relative_to(main).as_posix(), "for": purpose,
                 "tier": tier, "slug": meta.get("slug") or None, "spec": tier == 2}  # fmt: skip
    out.update(**cfg, max_runs=max_runs(cfg), base=_base(main), warnings=warnings)
    # A seed has no patch round (456 R9): `patch` is `start`'s offer, never the `[patch]` config.
    out.update(refusals=[], question=None, preview=None, waits_on=[], hold=None, patch=None)
    # The person's open instructions naming the seed (434 R10): read, and never acted on.
    lines, problems = open_instructions(main, out["base"])
    out["instructions"] = instructions_naming(lines, None, [seed])
    out["warnings"] += problems
    refusals = out["refusals"]
    # The supervisor's design notes, shown beside the drafts and hashed with them (486 R8, R9).
    notes = folder / SEED_NOTES
    out["notes"] = _notes(notes, notes.relative_to(main).as_posix())
    spec_draft = folder / SPEC_DRAFT
    no_spec = f"no spec draft yet: run agent {seed} --task spec first"
    if purpose != "build":
        refusals.append(f"a seed starts only a build, not a {purpose}: /sdlc-factory:build {seed}")
    elif ids is None:
        refusals.append(f"no entry.md in {out['folder']}: run seed {seed} first")
    elif text is None:
        refusals.append(f"no draft intent.md in {out['folder']}: run seed {seed}, then draft it")
    elif tier is None or not out["slug"]:
        refusals.append("the draft intent needs a slug and tier: 1 or 2")
    elif tier == 2 and not spec_draft.is_file() and _group_has_nit(folder):
        refusals.append(no_spec)
    elif missing := missing_nits(folder, tier):
        where = "the intent's ## Approach" if tier == 1 else "the spec draft's ## Requirements"
        refusals.append(
            f"the drafts don't take in {_listed(missing)} on a `Nits taken in:` line in {where}: "
            f"add it, then run start {seed} again"
        )
    if fable:
        refusals += fable_refusals(main, purpose, None, out)
    out["ids"] = ids
    # A nit the drafts take in beyond the group must be free (371 R14): `sdlc.py nits` is read
    # only then, so drafts taking in none cost no `sdlc.py` call.
    beyond, held = beyond_refusals(main, folder, tier, seed) if not refusals else ([], [])
    out["nits_beyond"] = beyond
    refusals += held
    if not refusals and out["base"] is None:
        refusals.append("no base branch: set [git] base in .sdlc/config.toml")
    config, why = _seed_config(main) if not refusals else ({}, None)
    _, open_ids, why_items, seeds = (
        _seed_items(main) if not refusals and not why else ([], None, None, {})
    )
    refusals += [p for p in (why, why_items) if p]
    if not refusals and (gap := missing_waits(folder, seeds)):
        refusals.append(
            f"the draft's depends_on: leaves out {_listed(gap)}, the changes its After: seeds "
            f"wait on: add them, then run start {seed} again"
        )
    # What the change would wait on (291): the draft's `depends_on:`, and the open changes whose
    # diffs touch a path the drafts name. A seed is no change yet, so nothing waits on it.
    spec = spec_draft.read_text(encoding="utf-8") if tier == 2 and spec_draft.is_file() else None
    texts = [text, spec] if spec is not None else [text]
    waits, warned = [], []
    if not refusals:
        waits, warned = holding.waits_on(main, out["base"], depends_ids(text), None, texts)
    hold_only = tier == 2 and spec is None
    if hold_only and not refusals and not any("depends_on" in w["why"].split("; ") for w in waits):
        refusals.append(no_spec)
    out["hold_only"] = hold_only
    if refusals:
        return emit(out, 1)
    out["light"] = {**cfg["light"], "reviewers": light_reviewers(cfg, tier)}
    out["models_at"], out["efforts_at"] = run_models(main, folder, cfg, tier, fable)
    out["fable"] = fable_offer(True, 1) if fable else None
    base = out["base"]
    check = _base_check(main, base)
    serving = serving_clause(meta.get("serves") or "", _outcome_names(config, open_ids))
    ids_from = (config.get("archive") or {}).get("ids_from")
    setup = out["worktree_setup"] = _base_setup(main)
    out["question"] = seed_question(
        out, check, _sensitive(main, base), serving, meta.get("origin") or "self", ids_from,
        setup=setup,
    )  # fmt: skip
    out["waits_on"] = waits
    out["warnings"] += warned
    if out["waits_on"]:
        run = run_digest(_run_fields(main, tier, folder, fable), check, _sensitive(main, base),
                         _base_command(main, base, "round_check"))  # fmt: skip
        out["question"], out["hold"] = holding.held_question(
            out["question"], out["waits_on"], f"NNN-{out['slug']}", seed=True,
            spec_on_release=hold_only, run=run,
        )  # fmt: skip
    out["preview"] = seed_preview(
        text, spec, out, check, setup=setup, waits=waits or None, notes=out["notes"]
    )
    if out["fable"]:
        out["fable"]["preview"] = out["preview"]
    shown = {"intent": _sha(folder / "intent.md"), "spec": _sha(spec_draft) if spec else None,
             "ids": ids, "setup": setup, "hold_only": hold_only,
             "notes": _sha(notes) if notes.is_file() else None}  # fmt: skip
    (folder / SEED_SHOWN).write_text(json.dumps(shown) + "\n", encoding="utf-8", newline="\n")
    return emit(out)


def _split_frontmatter(text: str) -> tuple[list[str], str] | None:
    """`text`'s frontmatter block, its `---` lines included, each with its line ending, and the
    rest, byte for byte; None when it opens with no closed block."""
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != "---":
        return None
    end = next((i for i, ln in enumerate(lines) if i and ln.strip() == "---"), None)
    if end is None:
        return None
    return lines[: end + 1], "".join(lines[end + 1 :])


def _numbered(body: str, number: str) -> str:
    """`body` with its first `# NNN` heading given the change's number."""
    return NNN_HEADING_RE.sub(f"# {number}", body, count=1)


def seeded_intent(scaffold: str, draft: str, values: dict[str, str], number: str) -> str:
    """The change's `intent.md` from the seed's approved draft: the frontmatter `new` scaffolded,
    kept line for line (`id:` as written, never through YAML), each of `values` set in place or
    added before its closing `---`, then the draft's body byte for byte, its first `# NNN` heading
    numbered. No `opened_by:`: the person's yes opened it, as autopilot's `opened_intent()` marks
    its own."""
    split, body = _split_frontmatter(scaffold), _split_frontmatter(draft)
    if split is None or body is None:
        raise ValueError("the scaffold or the draft has no frontmatter")
    block = split[0]
    head = block[1:-1]
    for key, value in values.items():
        line = f"{key}: {value}".rstrip() + "\n"
        at = next((i for i, ln in enumerate(head) if ln.startswith(f"{key}:")), None)
        if at is None:
            head.append(line)
        else:
            head[at] = line
    return "".join([block[0], *head, block[-1]]) + _numbered(body[1], number)


def seeded_spec(scaffold: str, draft: str, number: str) -> str:
    """The seed's spec draft as the change's `runs/spec-draft.md`: the change's scaffold `spec.md`
    frontmatter, line for line, over the draft's body, its first `# NNN` heading numbered."""
    split, body = _split_frontmatter(scaffold), _split_frontmatter(draft)
    if split is None:
        raise ValueError("the change's spec.md scaffold has no frontmatter")
    rest = body[1] if body is not None else draft
    return "".join(split[0]) + _numbered(rest, number)


def _shown_refusals(main: Path, folder: Path, seed: str, tier: str | None) -> list[str]:
    """Why the drafts aren't the ones `start` showed: never shown, or changed since, the group
    `entry.md` holds, the base branch's `commands.worktree_setup` and the design notes (added,
    edited or removed, 486 R9) included."""
    try:
        shown = json.loads((folder / SEED_SHOWN).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return [f"nothing was shown: run start {seed} --for build and ask first"]
    found = []
    if seed_ids(folder) != shown.get("ids"):
        found.append(f"the seed group changed since start showed it: run start {seed} again")
    if _base_setup(main) != shown.get("setup"):
        found.append(
            f"commands.worktree_setup changed since start showed it: run start {seed} again"
        )
    spec = folder / SPEC_DRAFT
    # A hold-only Tier 2 (294 R10) was shown with no spec draft, and opens with none.
    if tier == "2" and shown.get("hold_only") is True:
        if spec.is_file():
            found.append(
                f"a spec draft appeared since start showed none: run start {seed} again"
            )  # fmt: skip
    elif tier == "2" and (not spec.is_file() or shown.get("spec") != _sha(spec)):
        found.append(f"the spec draft changed since start showed it: run start {seed} again")
    intent = folder / "intent.md"
    if not intent.is_file() or shown.get("intent") != _sha(intent):
        found.append(f"the draft intent.md changed since start showed it: run start {seed} again")
    # The design notes, added, edited or removed since (486 R9); a `shown` from before them has
    # no `notes`, read as none.
    notes = folder / SEED_NOTES
    if shown.get("notes") != (_sha(notes) if notes.is_file() else None):
        found.append(f"the design notes changed since start showed them: run start {seed} again")
    return found


# How long `open-seed` waits on a host's `commands.worktree_setup` before reporting it timed out.
SETUP_TIMEOUT = 15 * 60


def _run_setup(main: Path, command: str, tree: Path) -> dict:
    """Run the base branch's `commands.worktree_setup` once, from the main checkout, `{worktree}`
    and `{main}` filled as written (`_fill()`), as `/sdlc:intent` runs it: `open-seed`'s one host
    command, after build's yes alone, kept apart from `_run_check()`, whose slots, CPU share and
    timeout are the gate's. Its `command` as configured, `exit` (None when it timed out or
    couldn't start) and `output`'s tail; never raises."""
    filled = _fill(command, worktree=tree.as_posix(), main=main.as_posix())
    _git_forget()
    try:
        # In a process group of its own, so a timeout ends all it started (458).
        proc = subprocess.Popen(
            _sh(filled), cwd=main, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, env=child_env(),
            **_own_group(),
        )  # fmt: skip
        stdout, stderr = _communicate_whole(proc, SETUP_TIMEOUT)
    except subprocess.TimeoutExpired:
        return {"command": command, "exit": None, "output": f"timed out after {SETUP_TIMEOUT}s"}
    except OSError as e:
        return {"command": command, "exit": None, "output": f"couldn't run: {e}"}
    finally:
        # Beside this process until it ends, it may have moved a ref the memo holds (385 R2).
        _git_forget()
    output = (stdout or "") + (stderr or "")
    return {"command": command, "exit": proc.returncode, "output": output[-300:]}


def _group_of(folder: Path) -> list[dict]:
    """Each entry `entry.md` holds, as `seed` gave it: `id`, `kind` (its tag), `closes` and
    `origin` (`entry_fields()`)."""
    path = folder / SEED_ENTRY
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    return [{"id": i, **entry_fields(e)} for i, e in seed_entries(text)]


def _group_closed(main: Path, group: list[dict], read=None) -> list[str]:
    """Why the group can't open now: an idea or bug no longer among `status`'s open seeds, said
    as `seed` says it (`not_open()`), or a nit an open change took (`_seed_nits()`, read only
    when the group holds a nit, from `read` when given)."""
    items, _, why, seeds = _seed_items(main)
    if why:
        return [why]
    found = [
        not_open(e["id"], seeds)
        for e in group if e["kind"] != "nit" and not any(i.get("id") == e["id"] for i in items)
    ]  # fmt: skip
    nits = [e["id"] for e in group if e["kind"] == "nit"]
    if nits:
        free, why = _seed_nits(main, read)
        found += [why] if why else [
            f"{i} is no longer an open nit: another change took it, or it left the register"
            for i in nits if i not in free
        ]  # fmt: skip
    return found


def _shown_setup(folder: Path) -> str | None:
    """The setup command `start` showed, from `shown`; None when it showed none."""
    try:
        shown = json.loads((folder / SEED_SHOWN).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return shown.get("setup") if isinstance(shown, dict) else None


def _listed_value(ids: list[str]) -> str:
    """A frontmatter value as intent writes it: `[a, b]`."""
    return f"[{', '.join(ids)}]"


@memo_call
def cmd_open_seed(root: Path, seed: str) -> int:
    """After the person's yes, open seed group `seed` (its lead) as the change its drafts
    describe: refused, running nothing, under a live autopilot run (`autopilot_running()`), and,
    running no `new`, while a draft, the group or the base branch's `commands.worktree_setup`
    differs from what `start` showed (`shown`), one of the group is no longer open
    (`_group_closed()`), or a nit its drafts take in beyond the group is no longer free
    (`beyond_refusals()`, 412), the two reading `sdlc.py nits` once between them (423). Then
    `sdlc.py new` makes the change (its worktree, branch and,
    with GitHub numbering, its issue), `opened` records its name in the seed folder at once, so a
    rerun after a stop never runs `new` twice, and the rest follows, each step safe to repeat: the
    setup
    command shown run once (`_run_setup()`, the `setup` marker written first, so a rerun never
    runs it again; a failure reported, never a stop), the approved intent written
    (`seeded_intent()`, the group on `idea:`, `fixes:` and `closes:`), a Tier 2's spec draft moved
    into the change's `runs/` (`seeded_spec()`), the spec-writer's run records and the revisions'
    words moved (`SEED_MOVES`), the design notes moved to the worktree's ignored
    `.sdlc/reports/notes.md` (`CHANGE_NOTES`, never the change's folder, 486 R10), the closes
    recorded in the ledger, `sdlc.py sync` run (a failure reported, never a refusal), and the
    seed folder removed last. A change to the notes since `start` refuses, as a draft's does."""
    main = main_checkout(root)
    folder = seed_folder(main, seed)
    out: dict = {"seed": seed, "change": None, "worktree": None, "head": None, "issue": None,
                 "sync": None, "setup": None, "setup_ok": None, "refusals": []}  # fmt: skip
    if autopilot_running(main):
        out["refusals"].append("autopilot never opens a seed through build: run it yourself")
        return emit(out, 1)
    if not folder.is_dir():
        out["refusals"].append(f"no seed folder for {seed}: run seed {seed} first")
        return emit(out, 1)
    text, meta, title = _seed_draft(folder)
    opened = folder / SEED_OPENED
    if opened.is_file():
        name, *rest = opened.read_text(encoding="utf-8").split()
        issue = rest[0] if rest else None
    else:
        out["refusals"] = _shown_refusals(main, folder, seed, meta.get("tier"))
        nits = _nits_reader(main)
        if not out["refusals"]:
            out["refusals"] += _group_closed(main, _group_of(folder), nits)
        if not out["refusals"] and meta.get("tier") in ("1", "2"):
            # A nit beyond the group claimed between `start`'s question and the yes (412).
            out["refusals"] += beyond_refusals(main, folder, int(meta["tier"]), seed, nits)[1]
        if out["refusals"]:
            return emit(out, 1)
        argv = ["new", meta.get("slug") or "", "--tier", meta.get("tier") or "", "--title"]
        code, _, said = _sdlc([*argv, title or "", "--worktree"], main)
        lines = said.splitlines()
        name = next((m.group(1) for ln in lines if (m := CREATED_RE.match(ln))), None)
        issue = next((m.group(1) for ln in lines if (m := ISSUE_OPENED_RE.match(ln))), None)
        if code or not name:
            out["refusals"].append(f"sdlc.py new refused: {said.strip()[-300:]}")
            return emit(out, 1)
        record = name + "\n" + (f"{issue}\n" if issue else "")
        opened.write_text(record, encoding="utf-8", newline="\n")
    out.update(change=name, issue=issue)
    tree = next((p for p, b in worktrees(main) if b == name), None)
    if tree is None:
        out["refusals"].append(f"{name} has no worktree: make it with git worktree add, then rerun")
        return emit(out, 1)
    change = tree / work_rel(tree) / name
    number = name.split("-", 1)[0]
    command = _shown_setup(folder)
    if command and (folder / SEED_SETUP).is_file():
        out["setup"] = {"command": command, "skipped": "ran before this rerun"}
    elif command:
        (folder / SEED_SETUP).write_text(command + "\n", encoding="utf-8", newline="\n")
        out["setup"] = _run_setup(main, command, tree)
        out["setup_ok"] = out["setup"]["exit"] == 0
    group = _group_fields(_group_of(folder))
    values = {"depends_on": meta.get("depends_on", "")}
    if group["idea"]:
        values["idea"] = (
            group["idea"][0] if len(group["idea"]) == 1 else _listed_value(group["idea"])
        )
    values.update({k: meta[k] for k in ("serves",) if k in meta})
    values["origin"] = "host" if group["origin"] == "host" else meta.get("origin") or "self"
    if group["closes"]:
        values["closes"] = _listed_value([str(n) for n in group["closes"]])
    if group["fixes"]:
        values["fixes"] = _listed_value(group["fixes"])
    intent = change / "intent.md"
    if text is not None:
        written = seeded_intent(intent.read_text(encoding="utf-8"), text, values, number)
        intent.write_text(written, encoding="utf-8", newline="\n")
    draft = folder / SPEC_DRAFT
    if draft.is_file() and meta.get("tier") == "2":
        target = change / SPEC_DRAFT
        target.parent.mkdir(parents=True, exist_ok=True)
        scaffold = (change / "spec.md").read_text(encoding="utf-8")
        moved = seeded_spec(scaffold, draft.read_text(encoding="utf-8"), number)
        target.write_text(moved, encoding="utf-8", newline="\n")
        draft.unlink()
    # The sessions' start rows, vouched under the seed's folder, are vouched again under the
    # change's, so its first new session can add to them (454 R5).
    starts = folder / SESSION_STARTS
    trusted = starts.read_text(encoding="utf-8") if vouched(main, folder, starts) else None
    for rel in SEED_MOVES:
        if (folder / rel).is_file():
            (change / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.move(folder / rel, change / rel)
    if trusted is not None:
        with suppress(OSError):
            _vouch(main, change, change / SESSION_STARTS, trusted)
    # The design notes go to the worktree's ignored `.sdlc/reports/`, where the change's later
    # spec runs read them, never into its folder, which is committed (486 R10). A rerun finds
    # them moved.
    notes = folder / SEED_NOTES
    if notes.is_file():
        target = tree / CHANGE_NOTES
        _reports(tree)
        target.unlink(missing_ok=True)
        shutil.move(notes, target)
    try:
        record_closes(main, change)
    except OSError as e:
        out["refusals"].append(f"couldn't record the intent's closes: in the ledger: {e}; rerun")
        return emit(out, 1)
    code, data, said = _sdlc(["sync", number], main)
    out["sync"] = data if data is not None else {"error": said.strip()[-300:] or f"exit {code}"}
    out["synced"] = code == 0
    out.update(worktree=str(tree), head=_git(tree, "rev-parse", "--short", "HEAD"))
    shutil.rmtree(folder)
    return emit(out)


@command(
    "open-seed",
    "after the yes, open a seed's change from its shown drafts, through sdlc.py new",
    arg("id", help="the register id, YYYY-MM-DD-N"),
)
def cli_open_seed(root: Path, args) -> int:
    return cmd_open_seed(root, args.id)


# ---------------------------------------------------------------- the page a change shows
#
# The UI reviewers judge screenshots, never a browser of their own: `shots` starts the dev server
# the base branch's `[ui]` names, takes each page at each width with its `shoot` command, and stops
# the server it started, so no agent starts, drives or kills a process. The images go under
# `.sdlc/reports/shots/`, which ignores itself, so none reaches a commit.

SHOT_TIMEOUT = 120
STOP_GRACE = 5
# Starts of `[ui] serve`, each on a new port, before a port lost to another process is a problem.
SERVE_TRIES = 3


def _free_port() -> int:
    """A port nothing on this machine listens on, for one dev server."""
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def _answers(host: str, port: int) -> bool:
    """Whether something accepts on `host`:`port`, `host` resolved to every address it has, so a
    server bound to `localhost` on IPv6 alone answers too."""
    try:
        with socket.create_connection((host, port), timeout=1):
            return True
    except OSError:
        return False


def _fill(command: str, **values: object) -> str:
    """`command` with each `{key}` named in `values` replaced, and nothing else: a host's shell
    braces (`${HOME}`) stay as written."""
    for key, value in values.items():
        command = command.replace("{" + key + "}", str(value))
    return command


def _page_name(page: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "-", page.strip("/")).strip("-") or "index"


def _stop(proc: subprocess.Popen) -> None:
    """Stop the process group `shots` started, and only it: its children with it, whatever they
    are, and never anything found by name or port."""
    if os.name == "nt":
        subprocess.run(
            ["taskkill", "/T", "/F", "/PID", str(proc.pid)],
            capture_output=True, encoding="utf-8", errors="replace",
        )  # fmt: skip
        with suppress(subprocess.TimeoutExpired):
            proc.wait(timeout=STOP_GRACE)
        return
    import signal

    with suppress(ProcessLookupError, PermissionError):
        os.killpg(proc.pid, signal.SIGTERM)
    with suppress(subprocess.TimeoutExpired):
        proc.wait(timeout=STOP_GRACE)
    with suppress(ProcessLookupError, PermissionError):
        os.killpg(proc.pid, signal.SIGKILL)
    proc.wait()


def _fixture_copy(root: Path, where: Path, fixture: str | None) -> tuple[str, str | None]:
    """A fresh copy of `[ui] fixture` at `where/fixture/` (a file inside it, by its name), and its
    path relative to the checkout, for `{fixture}`: ("", None) without one, and ("", a problem)
    when the checkout lacks it. Only that folder is replaced, which only `shots` writes, so a
    server that writes into its data never touches the committed fixture, nor the next shot's."""
    if not fixture:
        return "", None
    source = root / fixture
    if not source.exists():
        return "", f"ui.fixture {fixture} doesn't exist in the checkout, so no server started"
    copy = where / "fixture"
    if copy.exists():
        # A git repo a server built in its copy holds read-only objects Windows won't remove.
        for path in copy.rglob("*"):
            with suppress(OSError):
                path.chmod(stat.S_IWRITE | stat.S_IREAD | (stat.S_IEXEC if path.is_dir() else 0))
        shutil.rmtree(copy)
    if source.is_dir():
        shutil.copytree(source, copy, symlinks=True)
        served = copy
    else:
        copy.mkdir(parents=True)
        served = copy / source.name
        shutil.copy2(source, served)
    return served.relative_to(root).as_posix(), None


def _binds(host: str, port: int) -> bool:
    """Whether `host`:`port` binds now, the socket closed straight after: a port that won't is held
    by another process, or on Linux by a TIME_WAIT alone (`_only_time_wait()`). `SO_REUSEADDR`
    lets a port whose last connection is in TIME_WAIT bind, as a server restarting on it would,
    while one another socket holds, listening or bound, still won't; on Linux only when the server
    that left the TIME_WAIT set it too. On Windows it would let a held port bind too, and TIME_WAIT
    never blocks a bind there. The wildcard address is probed too: on macOS a port a server holds
    on `0.0.0.0` still lets `host` bind beside it."""
    for address in dict.fromkeys((host, "0.0.0.0")):
        try:
            with socket.socket() as s:
                if os.name != "nt":
                    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
                s.bind((address, port))
        except OSError:
            return False
    return True


# Linux's tables of TCP sockets, which name a socket that is a process's (listening or connected)
# and one left in TIME_WAIT, which no process holds.
PROC_TCP = (Path("/proc/net/tcp"), Path("/proc/net/tcp6"))
TIME_WAIT = "06"


def _only_time_wait(port: int, tables: tuple[Path, ...] = PROC_TCP) -> bool:
    """Whether the sockets the tables list on local `port` are all in TIME_WAIT, and there is one:
    a port no process holds, which Linux still won't bind. False with no table (not Linux) or no
    entry, so the bind's word stands; a socket bound but not listening is in no table, and is
    read as held."""
    states = []
    for table in tables:
        try:
            lines = table.read_text(encoding="utf-8").splitlines()[1:]
        except OSError:
            continue
        for line in lines:
            fields = line.split()
            if len(fields) > 3 and fields[1].rpartition(":")[2].upper() == f"{port:04X}":
                states.append(fields[3])
    return bool(states) and all(s == TIME_WAIT for s in states)


def _lost(host: str, port: int) -> bool:
    """Whether a server that has exited lost `port` to another process, so a new one is worth
    trying: only when the port won't bind (`_binds()`) and something besides a TIME_WAIT holds it
    (`_only_time_wait()`). One that binds means the server failed on its own. The one place a
    serve's end is judged, whichever way it ended."""
    return not _binds(host, port) and not _only_time_wait(port)


def _up(proc: subprocess.Popen, host: str, port: int, timeout: float) -> tuple[str | None, bool]:
    """Whether the server `proc` came up on `port`: (None, False) once it answers, else why not and
    whether the port was lost (`_lost()`, for every way the server ended). A port that answers
    after `proc` exited is never shot. A timeout is the server's own, never lost."""
    deadline = time.monotonic() + timeout
    answered = False
    while proc.poll() is None:
        if _answers(host, port):
            answered = True
            # Answering, and still running after: up.
            if proc.poll() is None:
                return None, False
            break
        if time.monotonic() > deadline:
            return f"the dev server didn't answer on {port} in {timeout}s", False
        time.sleep(0.2)
        _git_forget()
    if answered:
        why = f"port {port} answered, but the dev server had exited {proc.returncode}"
    else:
        why = f"the dev server exited {proc.returncode} before answering on {port}"
    return why, _lost(host, port)


def _serve(
    root: Path, where: Path, ui: dict, record: dict, sink: BinaryIO
) -> tuple[subprocess.Popen | None, int | None]:
    """Start `[ui] serve` on a free port and wait until it answers, up to `SERVE_TRIES` times: a
    port another process took between `_free_port()` and the serve (it already answers, or won't
    bind once the server has exited, however it ended: `_lost()`) is tried again on a new one, each
    lost try in `record`'s `retries`. A server that exits on a port that binds, doesn't answer in
    time, or can't start, failed on its own and isn't retried. The process
    started and its port, or (None, …) with `record`'s `problem` set; a fresh fixture copy each
    try, since a server may have written into the last."""
    group = (
        {"creationflags": getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)}
        if os.name == "nt"
        else {"start_new_session": True}
    )
    port = None
    for _ in range(SERVE_TRIES):
        port = _free_port()
        served, problem = _fixture_copy(root, where, ui.get("fixture"))
        # `{fixture}` only with one set: unset, `serve` runs as written.
        record["serve"] = _fill(ui["serve"], port=port, **({"fixture": served} if served else {}))
        record["port"], record["problem"] = port, problem
        if problem:
            # No data to serve, no server.
            return None, port
        # Wait where the shots will go: `[ui] url`'s host, not one assumed.
        host = urlparse(_fill(ui["url"], port=port)).hostname or "127.0.0.1"
        if _answers(host, port):
            lost = f"port {port} already answered before the dev server started"
            record["retries"].append({"port": port, "why": lost})
            record["problem"] = lost
            continue
        # The server runs beside this process until `shots()` stops it, which empties the memo
        # again once it has ended (385 R2).
        _git_forget()
        try:
            proc = subprocess.Popen(
                _sh(record["serve"]), cwd=root, stdin=subprocess.DEVNULL, stdout=sink,
                stderr=subprocess.STDOUT, env=child_env(), **group,
            )  # fmt: skip
        except OSError as e:
            record["problem"] = f"the dev server couldn't be started: {e}"
            return None, port
        why, lost = _up(proc, host, port, ui["timeout"])
        if why is None:
            return proc, port
        _stop(proc)
        _git_forget()
        record["problem"] = why
        if not lost:
            return None, port
        record["retries"].append({"port": port, "why": why})
    record["problem"] = (
        f"the dev server came up on none of {SERVE_TRIES} ports: {record['problem']}"
    )
    return None, port


def shots(root: Path, folder: Path, label: str, ui: dict, role: str) -> tuple[list[Path], dict]:
    """Each page of `[ui]` at each width, as PNGs under
    `.sdlc/reports/shots/<change>/<label>/<role>/`, with `shots.json` saying what ran and how it
    ended: `problem` is None only when every shot was written. A label already shot for the role
    without a problem is reused, not shot again. Each role has its folder, fixture copy and server
    of its own, so a round's ui and ux reviewers can take theirs at once. With `fixture` set, the
    server is given a fresh copy of it (`_fixture_copy()`), or isn't started at all."""
    where = _reports(root) / "shots" / folder.name / label / role
    record_path = where / "shots.json"
    want = [
        (page, w, h, where / f"{_page_name(page)}-{w}x{h}.png")
        for page in ui["pages"]
        for w, h in ui["widths"]
    ]
    paths = [p for *_, p in want]
    with suppress(OSError, ValueError):
        before = json.loads(record_path.read_text(encoding="utf-8"))
        if before.get("problem") is None and all(p.is_file() for p in paths):
            return paths, before
    where.mkdir(parents=True, exist_ok=True)
    record: dict = {"serve": None, "port": None, "shots": [], "problem": None, "retries": []}
    log = where / "serve.log"
    with log.open("wb") as sink:
        proc = None
        try:
            proc, port = _serve(root, where, ui, record, sink)
            for page, w, h, path in want if record["problem"] is None else []:
                url = _fill(ui["url"], port=port).rstrip("/") + "/" + page.lstrip("/")
                # Relative to the checkout, where the command runs: the record names no machine.
                out = path.relative_to(root).as_posix()
                command = _fill(ui["shoot"], url=url, width=w, height=h, out=out)
                _git_forget()
                try:
                    done = subprocess.run(
                        _sh(command), cwd=root, capture_output=True, encoding="utf-8",
                        errors="replace", stdin=subprocess.DEVNULL, timeout=SHOT_TIMEOUT,
                        env=child_env(),
                    )  # fmt: skip
                    code, tail = done.returncode, (done.stderr or done.stdout or "").strip()[-500:]
                except subprocess.TimeoutExpired:
                    code, tail = 124, f"ran past {SHOT_TIMEOUT}s"
                except OSError as e:
                    code, tail = 127, str(e)
                record["shots"].append({"command": command, "exit": code, "tail": tail})
                if code or not path.is_file():
                    record["problem"] = (
                        f"`{command}` exited {code} and wrote no {path.name}: {tail}"
                    )
                    break
        finally:
            if proc:
                _stop(proc)
                _git_forget()  # the server has ended (385 R2)
    if record["problem"]:
        served = log.read_text(encoding="utf-8", errors="replace").strip()[-500:]
        record["server_tail"] = served
    record_path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8", newline="\n")
    return paths, record


@memo_call
def cmd_shots(root: Path, ident: str, n: int, role: str) -> int:
    """Round `n`'s screenshots of the change's pages, for its `role` UI reviewer (`shots()`)."""
    folder, refusal = find_change(root, ident)
    if refusal:
        return emit({"refusals": [refusal]}, 1)
    ui = load_config(root)[0]["ui"]
    if not ui_complete(ui):
        return emit({"refusals": ["the base branch's [ui] needs serve, shoot and paths"]}, 1)
    paths, record = shots(root, folder, f"round-{n}", ui, role)
    out = {"change": folder.name, "shots": [p.relative_to(root).as_posix() for p in paths]}
    return emit({**out, **record}, 1 if record["problem"] else 0)


@command(
    "shots",
    "screenshot the change's pages for its UI reviewers",
    arg("id"),
    arg("--round", dest="round", type=int, required=True),
    arg("--role", choices=UI_REVIEWERS, required=True),
)
def cli_shots(root: Path, args) -> int:
    return cmd_shots(root, args.id, args.round, args.role)


@memo_call
def cmd_report_dir(root: Path, kind: str) -> int:
    """A fresh run folder under `.sdlc/reports/`, which ignores itself, for an eval or a review to
    write into: `<kind>-<date>-<n>/`."""
    reports = _reports(root)
    stamp = f"{kind}-{date.today().isoformat()}"
    n = 1 + sum(1 for p in reports.glob(f"{stamp}-*") if p.is_dir())
    run = reports / f"{stamp}-{n}"
    run.mkdir()
    return emit({"run": run.relative_to(root).as_posix()})


@command(
    "report-dir",
    "a fresh run folder under .sdlc/reports/",
    arg("--kind", choices=REPORT_KINDS, required=True),
)
def cli_report_dir(root: Path, args) -> int:
    return cmd_report_dir(root, args.kind)


def _run_order(path: Path) -> tuple[str, int]:
    """A run's place among its kind: its date, then its number within the day."""
    stem = path.name.removesuffix(".md")
    day, _, n = stem.rpartition("-")
    return day, int(n) if n.isdigit() else 0


@memo_call
def cmd_score(root: Path, run_rel: str) -> int:
    """Score an eval's run: a reviewer caught a bug when one of its `CHANGE:` lines sits on the
    bug's paths, missed it when none does, and is `unknown` when the paths weren't recorded, never
    missed. Write `<run>.md` beside the run, with each reviewer's score against the last eval's."""
    run = root / run_rel
    data = json.loads((run / "escapes.json").read_text(encoding="utf-8"))
    escapes = data["escapes"] if isinstance(data, dict) else data
    scores: dict[str, dict] = {}
    bugs = []
    for b in escapes:
        results = {}
        for reply in sorted((run / b["id"]).glob("*.md")):
            role = reply.stem
            changes = [
                c.group(1)
                for c in map(CHANGE_RE.match, reply.read_text(encoding="utf-8").splitlines())
                if c
            ]
            hits = [c for c in changes if on_paths(c, b.get("paths"))]
            result = "unknown" if b.get("paths") is None else "caught" if hits else "missed"
            results[role] = {"result": result, "lines": hits}
            s = scores.setdefault(role, {"caught": 0, "scored": 0})
            if result != "unknown":
                s["scored"] += 1
                s["caught"] += result == "caught"
        bugs.append({"id": b["id"], "change": b.get("change"), "results": results})
    earlier = [p for p in (root / REPORTS).glob("eval-*.md") if _run_order(p) < _run_order(run)]
    previous: dict[str, tuple[int, int]] = {}
    if earlier:
        last = max(earlier, key=_run_order)
        for line in last.read_text(encoding="utf-8").splitlines():
            if m := SCORE_RE.match(line):
                previous[m.group(1)] = (int(m.group(2)), int(m.group(3)))
    lines = [f"# Eval {run.name}", "", "## Reviewers", ""]
    for role, s in sorted(scores.items()):
        was = previous.get(role)
        then = f" (was {was[0]} of {was[1]})" if was else ""
        lines.append(f"- {role}: {s['caught']} of {s['scored']} caught{then}")
        s["previous"] = {"caught": was[0], "scored": was[1]} if was else None
    lines += ["", "## Bugs", ""]
    for b in bugs:
        lines.append(f"### {b['id']} ({b['change']})")
        for role, r in sorted(b["results"].items()):
            lines.append(f"- {role}: {r['result']}")
            lines += [f"  - `{text}`" for text in r["lines"]]
        lines.append("")
    report = run.parent / f"{run.name}.md"
    report.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8", newline="\n")
    return emit({"report": report.relative_to(root).as_posix(), "reviewers": scores, "bugs": bugs})


@command(
    "score",
    "score an eval's run against the last one",
    arg("run"),
)
def cli_score(root: Path, args) -> int:
    return cmd_score(root, args.run)


def _open_change_paths(root: Path, base: str) -> set[str]:
    """Every path an open change's worktree touches: a review of old code leaves them alone."""
    listing = _git(root, "worktree", "list", "--porcelain") or ""
    touched: set[str] = set()
    tree = None
    for line in listing.splitlines():
        if line.startswith("worktree "):
            tree = Path(line[len("worktree ") :])
        elif line.startswith("branch refs/heads/") and tree is not None:
            branch = line[len("branch refs/heads/") :]
            if DIR_RE.match(branch) and tree.resolve() != root.resolve():
                touched |= set(_changed_paths(tree, base))
    return touched


@memo_call
def cmd_slice(root: Path, paths: list[str], limit: int) -> int:
    """The code a review looks at: the paths named; else the tracked files under the base
    branch's `[review] sensitive`; else the `limit` least recently changed tracked files. Paths an
    open change touches are always left out. Read-only."""
    base = _base(root)
    if base is None:
        return emit({"refusals": ["no base branch: set [git] base in .sdlc/config.toml"]}, 1)
    # The change folders and the register are the process's records, not code to review.
    tracked = [
        p
        for p in (_git(root, "ls-files") or "").splitlines()
        if not p.startswith(work_rel(root) + "/")
    ]
    if paths:
        chosen, why = list(paths), "the paths named"
    elif hit := risk_paths(tracked, _sensitive(root, base)):
        chosen, why = hit[:limit], "the base branch's [review] sensitive paths"
    else:
        # One walk, newest first: the first time a path shows up is when it last changed.
        last: dict[str, int] = {}
        stamp = 0
        log = _git(root, "log", "--format=%x00%ct", "--name-only", "HEAD") or ""
        for line in log.splitlines():
            if line.startswith("\x00"):
                stamp = int(line[1:] or 0)
            elif line and line not in last:
                last[line] = stamp
        oldest = sorted(tracked, key=lambda p: (last.get(p, 0), p))
        chosen, why = oldest[:limit], f"the {limit} least recently changed tracked files"
    busy = _open_change_paths(root, base)
    left_out = [p for p in chosen if p in busy]
    return emit({"paths": [p for p in chosen if p not in busy], "why": why,
                 "left_out": left_out, "limit": limit})  # fmt: skip


@command(
    "slice",
    "the code a review of old code looks at",
    arg("--paths", nargs="*", default=[]),
    arg("--limit", type=int, default=10),
)
def cli_slice(root: Path, args) -> int:
    return cmd_slice(root, args.paths, args.limit)


def _load_landing():
    """`landing.py`, beside this file: land, land-check, train, resolve and land-verdicts, kept
    apart so `[review] sensitive` can name them without naming this whole file. Loaded by path,
    never imported, and bound to a live view of this module's globals as `factory`."""
    spec = importlib.util.spec_from_file_location(
        "factory_landing", Path(__file__).resolve().parent / "landing.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.factory = _Names(globals())
    _memo_commands(mod)
    return mod


landing = _load_landing()


def _load_run_state():
    """`run_state.py`, beside this file: the build loop's one reading (`loop_state()`) and the
    helpers only it calls, kept apart from the CLI around them. Loaded by path, never imported,
    and bound to a live view of this module's globals as `factory`."""
    spec = importlib.util.spec_from_file_location(
        "factory_run_state", Path(__file__).resolve().parent / "run_state.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.factory = _Names(globals())
    _memo_commands(mod)
    return mod


run_state = _load_run_state()


def _load_parking():
    """`parking.py`, beside this file: the park (the host's busy answer, `runs/parked.md`, `park`)
    and the readiness list (`ready`), its docstring their rules, kept apart so a change to them
    needn't reopen this whole file. Loaded by path, never imported, and bound to a live view of
    this module's globals as `factory`."""
    spec = importlib.util.spec_from_file_location(
        "factory_parking", Path(__file__).resolve().parent / "parking.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.factory = _Names(globals())
    _memo_commands(mod)
    return mod


parking = _load_parking()


def _load_holding():
    """`holding.py`, beside this file: what a build waits on and the hold (`runs/held.md`,
    `hold`), its docstring their rules, kept apart so a change to them needn't reopen this whole
    file. Loaded by path, never imported, and bound to a live view of this module's globals as
    `factory`."""
    spec = importlib.util.spec_from_file_location(
        "factory_holding", Path(__file__).resolve().parent / "holding.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.factory = _Names(globals())
    _memo_commands(mod)
    return mod


holding = _load_holding()


def _load_autopilot():
    """`autopilot.py`, beside this file: the run from seed to landing (216), kept apart so
    `[review] sensitive` can name it. Loaded by path, never imported, and bound to a live view of
    this module's globals as `factory`."""
    spec = importlib.util.spec_from_file_location(
        "factory_autopilot", Path(__file__).resolve().parent / "autopilot.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.factory = _Names(globals())
    _memo_commands(mod)
    return mod


autopilot = _load_autopilot()


@command(
    "autopilot",
    "run the factory from seed to landing, unattended, within bounds",
    exclusive(
        arg("--preview", dest="mode", action="store_const", const="preview"),
        arg("--begin", dest="mode", action="store_const", const="begin"),
        arg("--run", dest="mode", action="store_const", const="run"),
        arg("--cancel", dest="mode", action="store_const", const="cancel"),
        arg("--summary", dest="mode", action="store_const", const="summary"),
        required=True,
    ),
    arg("--seeds", nargs="+", metavar="ID", help="only these seeds"),
    arg("--themes", nargs="+", metavar="THEME", help="only seeds of these themes"),
    arg("--usd", type=float, help="the dollar cap"),
    arg("--hours", type=float, help="the hours it may run"),
    arg("--level", type=int, choices=(1, 2), help="the highest tier it opens (default 2)"),
    arg("--goal", help="the run's goal: G<n> or M<n> of the direction doc, theme:<name>, or text"),
)
def cli_autopilot(root: Path, args) -> int:
    return autopilot.cmd_autopilot(
        root, args.mode, args.seeds, args.themes, args.usd, args.hours, args.level, args.goal
    )


@command(
    "land-check",
    "the batch to land, its signals, and whether clear",
    arg("ids", nargs="*"),
)
def cli_land_check(root: Path, args) -> int:
    return landing.cmd_land_check(root, args.ids)


@command(
    "land",
    "ship, commit and rebase a change; or close it",
    arg("id"),
    arg("--by", choices=BY_VALUES),
    arg("--close", action="store_true", help="close it, from the main checkout"),
)
def cli_land(root: Path, args) -> int:
    if args.close:
        return landing.cmd_land_close(root, args.id)
    if not args.by:
        return emit({"refusals": ["land needs --by auto|person|autopilot, or --close"]}, 1)
    return landing.cmd_land(root, args.id, args.by)


@command(
    "resolve",
    "leave a conflicting rebase for the builder",
    arg("id"),
    exclusive(
        arg("--continue", dest="cont", action="store_true"),
        arg("--onto", help="the train's stack onto this commit; outside a train, the base branch"),
        required=True,
    ),
)
def cli_resolve(root: Path, args) -> int:
    return landing.cmd_resolve(root, args.id, args.cont, args.onto)


@command(
    "train",
    "the landing train: what it does next",
    arg("--begin", nargs="+", metavar="NNN", help="start one over these changes"),
    arg("--by", choices=BY_VALUES, help="who passed the batch's gate"),
    arg("--eject", metavar="NNN", help="put the change at fault back, and go on"),
    arg("--stop", action="store_true", help="put every unlanded change back"),
    arg("--run", action="store_true", help="take every step until done or a stop"),
    arg("--cancel", action="store_true", help="stop a running loop between steps"),
    arg(
        "--impact",
        action="append",
        metavar="NNN=<part>",
        help="with --begin: the impact the person gives a change",
    ),
)
def cli_train(root: Path, args) -> int:
    return landing.cmd_train(
        root,
        args.begin,
        args.by,
        args.eject,
        args.stop,
        args.run,
        args.cancel,
        args.impact,
    )


@command(
    "land-verdicts",
    "the landing review, and its next step",
    arg("id"),
    arg("--record", action="store_true", help=f"write a stop to {LAND_STEP.as_posix()}"),
)
def cli_land_verdicts(root: Path, args) -> int:
    return landing.cmd_land_verdicts(root, args.id, args.record)


def main() -> int:
    _utf8_streams()
    take_markers()
    ap = _parser("The sdlc-factory layer's mechanism.", True)
    args = ap.parse_args()
    # Git's read-only answers are kept for the whole command (385 R1), emptied at every write,
    # child process, lock and wait (`_git_forget()`); `git_memo` is the module's global, read as
    # the command starts, so a test's stand-in reaches it.
    with git_memo():
        root = repo_root()
        # A command about one change runs in its checkout; `seed`'s ids (a list) name register
        # entries, never a change, so they leave `root` as it is.
        if isinstance(ident := getattr(args, "id", None), str) and ident:
            root = change_root(root, ident)
        try:
            return run_command(root, args)
        except UsageError as e:
            ap.error(str(e))


def run_command(root: Path, args) -> int:
    """Run the parsed command, as `main()` does once it has the checkout (435): a step in
    `BUSY_STEPS` about a change holds its busy lock for its whole run (`_busy()`), so every real
    process does, the supervisor's, a train's and autopilot's children alike, and a test calling
    a `cmd_*` in-process takes none; and a command in `OWED_WRITERS`, or `verdicts --record`,
    writes the owed record as it ends, refused or failed included (`_record_owed()`), before the
    lock is let go, so no reading finds the lock free and the record older than the step."""
    ident = getattr(args, "id", None)
    about = isinstance(ident, str) and bool(ident) and not ENTRY_ID_RE.match(ident)
    owes = args.cmd in OWED_WRITERS or (args.cmd == "verdicts" and getattr(args, "record", False))
    with _busy(root, ident) if about and args.cmd in BUSY_STEPS else nullcontext():
        try:
            return COMMANDS[args.cmd].run(root, args)
        finally:
            if about and owes:
                by = [args.cmd, getattr(args, "task", None), getattr(args, "role", None)]
                _record_owed(root, ident, " ".join(w for w in by if w))


if __name__ == "__main__":
    sys.exit(main())
