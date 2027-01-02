"""run_records — the one reader of the files a factory run leaves in a change's folder.

`sdlc-factory` is optional: the core never imports or runs `factory.py`, and the factory never
imports `sdlc.py`. Both read a run's records (its decision, ledger, rounds, gate records, step and
landing records, costs and sessions) through this one module, which ships in `sdlc` (495).
`sdlc.py` loads it from beside itself, and `factory.py` from beside the `sdlc.py` of its own
version that `sdlc_path()` names, so a record is parsed in one place, by one version's rules. It
holds no copy: a record the factory adds or changes is read here alone, under one name, and
`tests/test_modules.py` refuses a second definition of any of its names in the factory's scripts.
The reader of a seed group's private folder, `.sdlc/reports/seeds/<lead>/`, which the board shows
before any change exists, lives here too; nothing else in core opens one of those files its own
way or spells its name (`tests/test_modules.py`). `status`, the hand gate and `vet` read through
it in `sdlc.py`, and the board, close's measure step and the retrospective's `autonomy` and `spec`
through `sdlc`'s binding, as `sdlc.run_records.<name>`; `factory.py` reads it as
`run_records.<name>`, and the modules bound to it as `factory.run_records.<name>`.

What lives here: each constant, regex and path that names or reads a record, and each function
that turns a record's text, or a change folder's record files, into fields, beside core's own
readers over them (`reading()`, `card_reading()`, `run_counts()` and the rest). And the one
cleaner of what a command printed into a record a change commits (`redacted()`, `cleaned_record()`,
839): each credential shape and each match of the base branch's `[evidence] redact`, as the
factory's evidence record, gates and acceptance checks and the hand gate write it. What stays in
`sdlc.py`: core's own rules over those fields (`needs_of()`, `column()`, `seen_stage()`,
`answered()`, `decide_step()`, `FACTORY_STOP_NEEDS`), the hand gate's runner and writer, and the
copies of what isn't a run's record (`factory.toml`'s slots and `[ui]`). A few names are defined
both here and in a factory script for different things (`landing()`, `gate_kind()`,
`look_mark()` and the rest): `tests/test_modules.py` lists each pair in `KEPT_APART`, with how
the two mean different things. A factory name that differed only in what it was given reads
through the one here under a name of its own (515).

Pure, like `metrics.py`: loaded by path, once by `sdlc.py` and once by `factory.py`, with nothing
bound into it, no subprocess and nothing done at load but defining names. It reads files on disk
in a change folder. A record that must come from git history (close's measure step reads the
branch, the retrospective a closed change's own commit) comes in through the caller's callables:
`show(rel) -> str | None` reads `<folder>/<rel>`, and `listing(rel) -> str` lists every path under
`<folder>/<rel>`, one a line, relative to the folder. The module never runs git.

Two readers of the ledger sit side by side, as they were before they moved: `reading()`, what
`status` and `needs_of()` read, and `card_reading()`, a board card's. Merging them would change a
card's fields; that is for a change that means to. A third, `open_ledger()`, is ship's: the same
rule over open lines, with each default's alternatives and line number, which ship shows, asks
about and ticks (254). A fourth, `ledger_reasons()`, is core's own and no copy: the reason a
question gives (442), read for the retrospective alone, which `factory.py` files and never reads.

A rework run's spend is shared by what sent the build back (`rework_causes()`, 344), from the
records alone: a `rework` run by its round's KEPT lines, counted by reviewer role; a later round's
`decided` and `direct` runs wholly under `answer` and `direction`; a later round's `build`,
`review` and `arbitrate` runs equally among the runs that sent the round before back. What the
records can't say is `unattributed`, never dropped or folded into a cause, and every share is in
whole units with leftovers by largest remainder, so a run's shares sum to it exactly.
"""

from __future__ import annotations

import getpass
import hashlib
import json
import re
import tempfile
from collections import Counter
from collections.abc import Iterator
from datetime import UTC, datetime, timedelta
from fractions import Fraction
from pathlib import Path

# ---------------------------------------------------------------- the run's records
#
# The files, by name: the approver's decision and the ledger in the folder, a builder's sessions.
DECISION_FILE = "decision.md"
LEDGER_FILE = "decisions.md"
# An escalated decision a restart kept, `decision-<n>.md` beside the current one: a past escalation.
ARCHIVE_RE = re.compile(r"^decision-(\d+)\.md$")
# A restart's record, `build/round-<R>.restart.md`: its first line names the archive it kept.
RESTART_RE = re.compile(r"^RESTART: (decision-(\d+)\.md)\s*$")
# The person's words for a revised spec draft, in `decisions.md`: `R<k>` ids of their own, never a
# requirement's.
REVISION_RE = re.compile(r"^- \[x\] (R\d+) \(person, revise\): (.+?)\s*$")
# The mends `agent` filed: `<role> <round>` for a build's, `<role> land-<n>` for a landing's.
MENDED = Path("runs") / "mended"
# Each mend's cause (290): its `MENDED` line, a space, then its causes `,`-joined.
MEND_CAUSES = Path("runs") / "mend-causes"
MEND_CAUSE_NAMES = (
    "no-evidence", "no-record", "read-cited", "never-run", "no-exit", "red-run", "part-run",
    "verdict-lines", "decision-lines", "uncarried-default", "no-reason", "arbiter-answers",
    "refused", "copied", "hook-refused", "change-lines", "unrun", "other",
)  # fmt: skip
# Each citation a mend refused as never ran (490): one JSON line, `mend` its `MENDED` line and
# `shape` one of `NEVER_RAN_SHAPES`. Written only before 642, when citations were judged; read for
# the changes that hold it.
NEVER_RAN = Path("runs") / "never-ran.jsonl"
NEVER_RAN_SHAPES = ("inside", "pipe", "chain", "cd", "alike", "unseen")
# A reviewer's reply in a change's folder, `reviews/<round>/<role>.md`, and a path its finding
# names that is an evidence record (642 R9): where a claim the record contradicts is found now.
REVIEW_REPLY_RE = re.compile(r"^reviews/[^/]+/([a-z-]+)\.md$")
EVIDENCE_PATH_RE = re.compile(r"\S\.evidence\.md\b")
BUILDER_SESSIONS = Path("runs") / "builder.sessions"
SESSIONS = ".sessions"
# A Tier 2's spec-writer: its sessions, one id a line, each added as it starts, and the draft it
# returns, which waits there for the person's yes (`factory.py`'s `agent --task spec`).
SPEC_SESSIONS = Path("runs") / "spec-writer.sessions"
# Where a spec-writer's reply is filed: the draft, cut from its questions, each whole.
SPEC_DRAFT = Path("runs") / "spec-draft.md"

# First lines the loop reads, and each required change a reviewer lists below its verdict.
VERDICT_RE = re.compile(r"^VERDICT: (PASS|CHANGES)\s*$")
DECISION_RE = re.compile(r"^DECISION: (READY|ESCALATE)\s*$")
CHANGE_RE = re.compile(r"^\s*- CHANGE:\s*(.+?)\s*$")
# The ledger, `decisions.md`: one line each, ticked once a person has decided it.
# A third kind, `look`, is an approver's reason only the person can clear by acknowledging it
# (`escalation_reasons()`), filed by `decisions`, never raised by an agent. A fourth, `finding`,
# is what an agent tells the person at once and asks nothing of them (378 R6, R7): never pending,
# assumed or a reason, so it stops nothing; open until the person ticks it.
LEDGER_RE = re.compile(
    r"^- \[( |x)\] (D\d+) \(([^,)]+), (blocking|default|look|finding)\): (.+?)\s*$"
)
# The reasons a question can give (442 R2): a gap in the spec, a policy call, the change's scope,
# a version to approve. Any other word is filed as `other`. For the retrospective alone: no stop,
# hold, depth or signal reads one. Filed as an indented `- REASON:` line, the last under its
# ledger line, which no reader of the ledger's lines matches.
QUESTION_REASONS = ("spec", "policy", "scope", "version")
QUESTION_REASON_RE = re.compile(r"^\s+- REASON:\s*(\S+)\s*$")
# The approver's reasons beyond the ledger, `- ESCALATED: gate: …` or `look: …` (any other word
# but `D<n>` a look), and the source `decisions` files a look line under; with the factory's
# `newest_round()`, what tells a current look line from history.
REASON_RE = re.compile(r"^\s*- ESCALATED:\s*([^\s:]+):\s*(.+?)\s*$")
# A line in one pair of backticks, round all of it past its indent or round what follows its
# bullet: an approver that wraps its `- ESCALATED:` line still gives it (246). Nothing else
# before the bullet is read, so a quoted example in prose is never a reason.
WRAPPED_RE = re.compile(r"^(\s*)(?:`(- .*)`|(- )`(.*)`)\s*$")
REASON_KINDS = ("gate", "look")
LOOK_SOURCE_RE = re.compile(r"^approver round (\d+)$")
# A look's risk (465 R5): the line indented under its `- ESCALATED: look:` line, `- RISK: <word>:
# <what breaks if it is wrong>`, the word one of `RISK_WORDS` in any case; filed under the look's
# ledger line as `  - RISK: <word>: <breaks>`, which no reader of the ledger's lines matches.
RISK_RE = re.compile(r"^\s*- RISK:\s*([A-Za-z]+)\s*:\s*(.+?)\s*$")
RISK_WORDS = ("critical", "high", "medium", "low")
# What the approver shows the person at the landing, on either decision (465 R1): `- SHOWN: <what>
# — <why>`, read from the current `decision.md` alone (`landing.decision_shown()`), never a reason,
# never a ledger line; the landing's yes records it as seen.
SHOWN_RE = re.compile(r"^\s*- SHOWN:\s*(.+?)\s*$")
# The approver's note on what no reviewer checked (831 R1): `- UNCHECKED: <what> — <why>`, read
# as `SHOWN_RE` is (`unchecked_items()`), never a reason; the one kind of note the landing asks for.
UNCHECKED_RE = re.compile(r"^\s*- UNCHECKED:\s*(.+?)\s*$")
# A look's answers, as `/sdlc-factory:decide` writes them (465 R6): accepted as built, filed in the
# register (held in `entries.md` at the landing, R7), or sent back for a fix a patch round builds
# (R8). Any other answer, `seen` or the person's own words from before, reads as accepted.
LOOK_ACCEPTED = "accepted as built"
LOOK_FILE_RE = re.compile(r"^file as (seed|bug):\s*(.+?)\s*$")
LOOK_FIX_RE = re.compile(r"^fix:\s*(.+?)\s*$")
RECONSIDER_KEEP = "keep as built"
DECIDED = " → decided: "
# A line autopilot answered (216 R5): ticked, so the run goes on, but never the person's word.
# `answer --by autopilot` alone writes it, and every reader keeps it apart from `DECIDED`.
DECIDED_AUTOPILOT = " → decided by autopilot: "
# Autopilot's log of what it did in a change, committed with it, and one call's line in it (307):
# copies of `autopilot.py`'s `note()` path and the line `record_calls()` writes through it,
# `- <stamp> decided by autopilot: D<n> (<kind>): <answer>`, pinned by a test that renders one.
AUTOPILOT_NOTES = Path("runs") / "autopilot.md"
AUTOPILOT_NOTE_RE = re.compile(r"^- \S+ decided by autopilot: (D\d+) \(([^)]*)\): (.*?)\s*$")
# The mark `factory.py decisions` ticks a default with when the approver settled it: never the
# person's answer, so no reader counts it as one.
SETTLED = " → settled by the approver: "
# A settled call the person overturned in decide (693 R13): its line rewritten to the person's
# ` → decided: <answer>`, and the approver's reason kept as the last indented line under it.
# Read only there, and only under a default the person decided (`overturned_reason()`).
OVERTURNED_RE = re.compile(r"^\s+- OVERTURNED:\s*(.+?)\s*$")
# What the person's landing yes adds as the last indented line under each settled line its
# question showed (693 R16): `factory.py`'s `_see_settled()` writes it, core reads it back.
SHOWN_AT_LANDING = "  - SHOWN AT LANDING"
SHOWN_AT_LANDING_RE = re.compile(r"^\s+- SHOWN AT LANDING\s*$")
# A default a later one replaced, ticked by `decisions` (never the person's answer); the answer
# `/sdlc-factory:decide` writes when the person keeps a default; the one the landing writes on
# every default still open at its yes, which `KEPT_ANSWER` is a prefix of; and a look the person
# acknowledged as it stood, as the decide skill worded it before 465, which the retrospective
# still counts (core's own name: `factory.py` has none).
SUPERSEDED = " → superseded by "
# The answer `/sdlc-factory:decide` writes when the person keeps the default the build assumed.
KEPT_ANSWER = "the assumed default, confirmed"
CONFIRMED = "the assumed default, confirmed when landing"
LOOK_SEEN = "seen"
# A before-build step's ledger line opens with this, and the options it is filed with are these
# words: one answered either, trimmed and any case, asks the build for nothing (483).
BEFORE_BUILD_TEXT = "Before the slow gate: "
BEFORE_BUILD_ANSWERS = ("done", "not needed")
KEPT_RE = re.compile(r"^\s*- KEPT:\s*([a-z]+):\s*(.+?)\s*$")
DROPPED_RE = re.compile(r"^\s*- DROPPED:\s*([a-z]+):\s*(.+?)\s*$")
# The arbiter's answer to each `CHANGE:` of a round, in `reviews/round-<N>/verified.md`: kept for
# the builder, or dropped with why (after the last ` — `).
VERIFIED = "verified.md"
# The heading an escalation a run's rounds ran out on holds, in `decision.md`.
RECONSIDER = "## Reconsider the approach"
# A decision's alternatives, the default first, and why it was chosen: indented lines straight
# after its `- DECISION:` line in a reply (or an approver's `- ESCALATED:` line), and after its line
# in the ledger, where `decisions` files them. No reader of the ledger's lines ever matches one.
OPTION_RE = re.compile(r"^\s+- OPTION:\s*(.+?)\s+—\s+(.+?)\s*$")
WHY_RE = re.compile(r"^\s+- WHY:\s*(.+?)\s*$")
# The text that opens the line a `RECONSIDER` section is filed as (`reconsider_look()`): a blocking
# line since 465 R9, a look line on a ledger from before.
RECONSIDER_LOOK = "reconsider the approach"
# An open box the ledger can't read: a problem, never an answered decision.
OPEN_BOX = "- [ ]"
GARBLED_LEDGER = "decisions.md: an open line that doesn't read as a decision"
# A reply or a decision with no answer `opening()` reads, worded as `factory.py`'s `_no_verdict()`
# and `NO_DECISION` word it.
NO_DECISION = (
    "decision.md holds no DECISION: READY or DECISION: ESCALATE the script reads (first, or the "
    "only answer it gives)"
)
# The reviewers a round's replies come from, in `costs.jsonl`'s `role`.
REVIEWERS = ("code", "security", "test", "behaviour", "ui", "ux", "docs")
# A red attempt of the factory's script gate, in `build/round-<N>.gate.md`.
GATE_FAIL_RE = re.compile(r"^Verdict: FAIL\s*$")
# A stopped run's record, which `factory.py verdicts --record` writes and removes.
STOPPED = Path("runs") / "stopped.md"
# A stopped run's record, written and removed only by `verdicts --record`, read by the board and
# `sdlc.py status`, never by the loop.
STOPPED_RE = re.compile(r"^STOPPED: (mend|rerun|ship|parked|reask|hand)\s*$")
NEXT_RE = re.compile(r"^NEXT: (.+?)\s*$")
PROBLEM_RE = re.compile(r"^- PROBLEM: (.+?)\s*$")
# The step a run's last `verdicts --record` read.
STEP = Path("runs") / "step.md"
STEP_RE = re.compile(r"^STEP: ([a-z]+)\s*$")
# A run stopped early (`early_stop()`): each `- STUCK:` line a change kept two rounds running;
# its `- UNTESTABLE:` lines read with `UNTESTABLE_RE`, the builder report's own shape.
STUCK_RE = re.compile(r"^- STUCK: (.+?)\s*$")
# A builder report's requirement no test the repo can run could show, `<requirement>: <why>`: once
# its round is reviewed and verified, the run goes to the approver, never to another rework. An
# empty answer (`none`, `n/a`, any case, a period or not) is no requirement, so it never matches.
UNTESTABLE_RE = re.compile(r"^\s*- UNTESTABLE:\s*(?!\s*(?i:none|n/?a)\.?\s*$)(.+?)\s*$")
ROUND_RE = re.compile(r"^ROUND: ?(\d*)\s*$")
LIMIT_RE = re.compile(r"^LIMIT: ?(\d*)\s*$")
REVIEWERS_RE = re.compile(r"^REVIEWERS: ?(.*?)\s*$")
# The depth the reading reviews at (`depth()`), from 175 on: a run never lightens, so its last
# record's is its deepest; a record without the line has none, never `light`.
DEPTH_RE = re.compile(r"^DEPTH: (full|light)\s*$")
SINCE_RE = re.compile(r"^SINCE: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s*$")
AFTER_RE = re.compile(r"^AFTER: ([a-z]+)\s*$")
# The role a `mend` step answers for, which `factory.py agent --task mend` writes as it starts.
ROLE_RE = re.compile(r"^ROLE: ([a-z-]+)\s*$")
# A reviewer the run's builder left out of its light panel, and why (569 R10): one line a skip
# that stood, as `verdicts` read the panel (`panel_reading()`), for the board's label.
SKIPPED_RE = re.compile(r"^SKIPPED: ([a-z]+): (.+?)\s*$")
# A reviewer a round left out by the script's own reading (651): a landing's behaviour review
# after a clean rebase, in `runs/land-step.md`, or a UI reviewer whose screenshots matched the
# base's, in `runs/step.md`, each with why.
LEFT_OUT_RE = re.compile(r"^LEFT-OUT: ([a-z]+): (.+?)\s*$")
AGENT_TIMEOUT = 3 * 3600
# A change parked on a host resource (222): `runs/parked.md`, written only by `gate` (vouched
# first, as a gate record is), on a build round's busy answer or a slot wait past `SLOT_WAIT`, and
# removed by the next attempt that isn't busy, by `verdicts --record` once it is stale, and by
# `park --clear` once past its deadline. Key lines, then `- NOTE:` lines, as `runs/stopped.md`;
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
# What `read_park()` drops from a park's resource and holder: every C0 and C1 control character.
CONTROL_RE = re.compile(r"[\x00-\x1f\x7f-\x9f]")
# The hold's record: the ids the change waits on, and when it was held.
HELD = Path("runs") / "held.md"
HELD_RE = re.compile(r"^HELD: (.+?)\s*$")
# Each held id's kind (650 R5): `<id> dependency` (on `depends_on:`, or an unread path) or `<id>
# overlap` (a wait that didn't hold), comma-separated in `HELD:`'s order; a record from before 650
# has no such line.
KINDS_RE = re.compile(r"^KINDS: (.+?)\s*$")
HELD_KINDS = ("dependency", "overlap")
# An approving hold (303): what its yes approves, until `hold --release` spends it.
APPROVES_RE = re.compile(r"^APPROVES: (build|spec)\s*$")
RELEASED_RE = re.compile(r"^RELEASED: (\S+)\s*$")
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
# The steps that pause a run for the person, each recorded with `AFTER:`, the step it paused at.
PAUSES = ("decide", "move", "amend", "rewrite", "upgrade", "spec")
# A run upgraded to Tier 2 part way: `build/round-<P>.upgraded.md`, round P the upgraded run's
# first, which `upgraded()` reads.
UPGRADED_FILE_RE = re.compile(r"^round-(\d+)\.upgraded\.md$")
# The step a landing is at, written by each landing command as it starts (`factory.py`'s
# `_record_land()`): a `stop`, and a train's `eject`, name the step it stopped after and why.
# `LAND_STOPS` are the steps the board and `status` read as a stop, and `LAND_STEPS` the steps the
# board's track places (its `LAND_AT`), which are `factory.py`'s.
LAND_STEP = Path("runs") / "land-step.md"
LAND_STOPS = ("stop", "eject")
# The `AFTER:` of the stop `train --begin` records for a change it leaves out (583), which no
# landing step names: `needs_of()` words that stop from its problem, the reason and the way on.
BEGIN_AFTER = "begin"
# The steps a landing records: `checks` and `cases` (its acceptance checks and skills' cases,
# before its commit; after a rebase the checks run inside the gate's step), `ship` (its commit),
# `rebase` (a landing again), `stack` (the train stacking it), `wait` (a train's change waiting its
# turn), `resolve` (an agent on a conflict), `gate`, `build` (the slow gate, `gate --land --build`),
# `recheck` (the acceptance checks again, after the commit), `review`, `mend`, `arbitrate`,
# `patch` (a patch round the train opened on it, running until it is amended in, 581), `close`,
# `eject` (the train put it back, a stop with its reason) and `stop`. In a train, the changes under
# the one gated or built record its `gate` or `build` too (`landing.train_gating()`, 470).
LAND_STEPS = (
    "checks", "cases", "ship", "rebase", "stack", "wait", "resolve", "gate", "build", "recheck",
    "review", "mend", "arbitrate", "patch", "close", "eject",
)  # fmt: skip
# The lock a `train --run` (`train.py`) holds in the git common dir for its whole life: held by
# another process, a train in flight is being landed; free, no loop runs it.
TRAIN_RUN_LOCK = "sdlc-factory-train-run.lock"
# The train under way, in the git common dir, which `train.py` writes: core reads whether its
# `order` names a change, for a landed change's deploy's way on (463), and each change's state in
# it, for `status`'s Train section (524), and nothing else.
TRAIN_STATE = "sdlc-factory-train.json"
# What the supervisor owes a change at `stage: build`, and since when (435): `runs/owed.md`, which
# each factory command writes as it ends (`factory.py`'s `_record_owed()`), never read by the loop;
# and the busy lock each `agent`, `gate`, `check` and `precheck` holds in the git common dir for its
# life, which `sdlc.py`'s `busy_held()` tries read-only. A change whose step is the supervisor's,
# with nothing running on it for more than `STALL_MINUTES`, is stalled (`sdlc.py`'s `stalled_of()`).
OWED = Path("runs") / "owed.md"
OWED_RE = re.compile(r"^OWED: (supervisor|person|wait)\s*$")
OWED_BY_RE = re.compile(r"^BY: (.+?)\s*$")
OWED_AT_RE = re.compile(r"^AT: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s*$")
# Whether anything the factory started is running on a change (435 R1): each `agent` about a
# change, `gate`, `check` and `precheck` (`BUSY_STEPS`) holds a lock of its own, named for the
# change and a token, in the git common dir for its whole life, on an open descriptor the OS frees
# however the process ends, taken before any wait for slots. The dot keeps one change's glob from
# matching another's longer slug (a slug holds no dot). `sweep` and `sdlc.py` (`busy_held()`,
# through this module) try each read-only and never remove one; a holder
# removes its own file on its way out, and a dead one of its change older than `BUSY_STALE`.
BUSY_NAME = "sdlc-factory-busy-{}.{}.lock"
BUSY_GLOB = "sdlc-factory-busy-{}.*.lock"
# A running `agent`'s session record beside its busy lock (629), named by `factory.py`'s
# `SESSION_NAME`, a JSON row: `factory.py` sweeps and stops by this glob, and core reads it only
# for a builder acting on the person's answer, a `decided` or `direct` task (`ANSWERING_TASKS`,
# 638, `read_answer()`), and only while the same token's lock is held (`sdlc.py`'s
# `answer_running()`).
SESSION_GLOB = "sdlc-factory-session-{}.*.json"
ANSWERING_TASKS = ("decided", "direct")
STAMP_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
# The person's stop of a build-loop session (629): `runs/stopped-by-person.md`, written by the
# stopped `factory.py agent` alone, vouched in the records ledger, its key lines `ROLE:`, `TASK:`,
# `ROUND:`, `SESSION:` and `AT:`; spent by `factory.py rerun`'s `RERUN: <stamp>` line, behind the
# rerun's yes, and kept as history.
PERSON_STOP = Path("runs") / "stopped-by-person.md"
PERSON_STOP_RE = re.compile(r"^(ROLE|TASK|ROUND|SESSION|AT|RERUN): ?(.*?)\s*$")
# Minutes a step the supervisor owes may sit with nothing running before `sweep`, `status` and
# the board call the change stalled (R5): fixed, as `sdlc.py`'s `QUIET_HOURS` is.
STALL_MINUTES = 10
# A name a record from before the verifier became the arbiter holds, read as its name now: a role
# (`costs.jsonl`'s `role`, `runs/<role>.sessions`), a build step or a landing step. `factory.py`'s.
RENAMED = {"verifier": "arbiter", "verify": "arbitrate", "land-verify": "land-arbitrate"}
MOVES_RE = re.compile(r"^MOVES: ?(\d*)\s*$")
# The change's place in a landing train, `TRAIN: <k> of <n>`, on a record of a change a train names.
TRAIN_RE = re.compile(r"^TRAIN: (\d+) of (\d+)\s*$")
# What a change in a train waits on, `WAITS: stack on <change>` or `WAITS: close after <change>`,
# on its `wait` record: the live change before it.
WAITS_RE = re.compile(r"^WAITS: (.+?)\s*$")
# How many patch rounds came before a stop (846 R1), on a `stop` or `eject` record alone: a round
# numbered above it was opened after the stop. A record without it can't tell the order.
PATCHED_RE = re.compile(r"^PATCH-ROUNDS: (\d+)\s*$")
# Each landing step's time, a row as the next step replaces it (`_record_land()`), amended into the
# change's commit with the rest of its records: what the board's typical landing times read.
LAND_TIMES = Path("runs") / "land-times.jsonl"
# What a ready change waited on, for close's split of `ready_wait` (308): `precheck`'s rows in the
# change's folder, and every train's span in the git common dir.
READY_WAITS = Path("runs") / "ready-waits.jsonl"
# The word of the row `factory.py stage <NNN> test` appends to `READY_WAITS` each time it hands a
# change back (518), `{"mark": HANDBACK, "at": <stamp>}`: close's `handed` wait starts there.
HANDBACK = "handback"
TRAIN_LOG = "sdlc-factory-trains.jsonl"
# A `precheck` attempt's line in `LAND_ACCEPT`: run during the build, a stop for nobody.
PRECHECK_BY = "By: precheck"
# The lines of an attempt a loop's `accept` ran unasked (316): the train loop's and autopilot's.
TRAIN_BY = "By: train"
AUTOPILOT_BY = "By: autopilot"
# Each agent run's figures, one JSON object a line, beside the `.sessions` files measuring reads.
COSTS = Path("runs") / "costs.jsonl"
# What each row of `COSTS` was for, the parts that bought nothing, and the record of a train's
# ejection or stop: `factory.py`'s, read by `spend_rows()`.
PURPOSES = ("spec", "build", "rework", "gate-fix", "mend", "rerun", "land")
WASTE = ("rework", "gate-fix", "mend", "rerun", "ejected", "dropped")
EJECTIONS = Path("runs") / "ejections.jsonl"
# Core's own record of the files `sdlc.py resolve` merged, read by `resolved_files()`.
CONFLICTS = "conflicts.md"
# A train change's record of its train (each gate it took part in, `GATE: <prefix> <verdict>
# <commit> <file>`) and the acceptance checks a landing ran, in the gate file's shape.
LAND_TRAIN = Path("runs") / "land-train.md"
TRAIN_GATE_RE = re.compile(r"^GATE: (\d+) (PASS|FAIL) ([0-9a-f]+) (\S+)\s*$")
LAND_ACCEPT = Path("build") / "land-accept.md"
# A fix the person asked for at landing, round <n>, as `factory.py`'s `land_ask_path()` places it,
# relative to the folder: core's own name, pinned to that function.
LAND_ASK_RE = re.compile(r"^build/land-(\d+)\.ask\.md$")
# The parts a row's spend lands in (`spend_rows()`), core's own: each purpose, what became of the
# change (`ejected`, `dropped`), and a row from before purposes (`untagged`), which is never waste.
PARTS = (*PURPOSES, "ejected", "dropped", "untagged")
# The tasks that are the build in the run's first round and rework after it: `factory.py`'s.
ROUND_PURPOSE = ("build", "review", "arbitrate", "decided", "direct")
# What sent a build back, core's own (`rework_causes()`): each reviewer whose KEPT lines a rework
# addressed, a ledger answer (the person's or autopilot's), the person's direction, a KEPT role no
# reviewer has, and a run whose records can't say.
REWORK_CAUSES = (*REVIEWERS, "answer", "direction", "other", "unattributed")


def opening(lines: list[str], regex: re.Pattern) -> tuple[int, re.Match] | None:
    """A factory reply's answer line, `(index, match)`, or None."""
    if lines and (m := regex.match(lines[0])):
        return 0, m
    found = [(i, m) for i, line in enumerate(lines) if (m := regex.match(line))]
    if found and len({m.group(1) for _, m in found}) == 1:
        return found[0]
    return None


def no_verdict(n: int, role: str, kind: str = "round") -> str:
    return (
        f"reviews/{kind}-{n}/{role}.md holds no VERDICT: PASS or VERDICT: CHANGES the script "
        "reads (first, or the only answer it gives)"
    )


def read_stop(folder: Path) -> dict | None:
    """The stop a factory run recorded in its folder's `runs/stopped.md`: its way on (`ship`,
    `mend`, `rerun` or `parked`), the sentence saying it, and its problems as the factory worded
    them. None without a record. Never raises: a record that won't read is a stop whose one
    problem says so, since what it stands for is still a run waiting on the person."""
    path = folder / STOPPED
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except FileNotFoundError:
        return None
    except OSError as e:
        lines, why = [], str(e)
    else:
        why = f"{STOPPED.as_posix()} doesn't open with STOPPED: and its NEXT: line"
    way = STOPPED_RE.match(lines[0]) if lines else None
    nxt = [m.group(1) for m in map(NEXT_RE.match, lines) if m]
    if not way or not nxt:
        return {"way": None, "next": f"read {STOPPED.as_posix()}", "problems": [why]}
    found = [m.group(1) for m in map(PROBLEM_RE.match, lines) if m]
    return {"way": way.group(1), "next": nxt[0], "problems": found}


def read_park(text: str) -> dict | None:
    """`runs/parked.md`'s fields, or None when it doesn't open with `PARKED:` or lacks any key
    line: `step`, `round`, `resource`, `holder`, `since`, `retry`, `deadline` (stamps, as text),
    `attempts` and its `notes`, its resource, holder and notes with every C0 and C1 control
    character dropped (299, 318)."""
    lines = text.splitlines()
    step = PARKED_RE.match(lines[0]) if lines else None
    if not step:
        return None

    def field(regex: re.Pattern) -> str | None:
        found = [m.group(1) for m in map(regex.match, lines) if m]
        return found[0] if found else None

    keys = {"round": ROUND_RE, "resource": RESOURCE_RE, "holder": HOLDER_RE, "since": SINCE_RE,
            "retry": RETRY_RE, "deadline": DEADLINE_RE, "attempts": ATTEMPTS_RE}  # fmt: skip
    out = {key: field(regex) for key, regex in keys.items()}
    if not all(out.values()):
        return None
    out.update(step=step.group(1), round=int(out["round"]), attempts=int(out["attempts"]))
    for key in ("resource", "holder"):
        out[key] = CONTROL_RE.sub("", out[key])
    out["notes"] = [CONTROL_RE.sub("", m.group(1)) for m in map(NOTE_RE.match, lines) if m]
    return out


STAMP_FORMAT = "%Y-%m-%dT%H:%M:%SZ"


def capped_park(park: dict, minutes: int) -> dict:
    """`park` with its deadline cut to `SINCE` plus `minutes`, the base branch's `[park]
    deadline`, and its retry to that deadline (229). The one cut: the factory's park readers
    (`parking.park_now()`, `run_state`'s) call it with the config's minutes (515 R5)."""

    def when(stamp: str) -> datetime:
        return datetime.strptime(stamp, STAMP_FORMAT).replace(tzinfo=UTC)

    cap = when(park["since"]) + timedelta(minutes=minutes)
    deadline = min(when(park["deadline"]), cap)
    retry = min(when(park["retry"]), deadline)
    return {**park, "deadline": deadline.strftime(STAMP_FORMAT),
            "retry": retry.strftime(STAMP_FORMAT)}  # fmt: skip


def park(folder: Path, minutes: int) -> dict | None:
    """The park a factory run left in `folder` (`read_park()`), its deadline cut by the base
    branch's `[park] deadline`, `minutes` (`capped_park()`), as `verdicts` reads it, for `status`
    and the board; None without one or for one that won't read: the run's own `verdicts` reads
    that as a stop, which `runs/stopped.md` then shows. Never raises."""
    try:
        text = (folder / PARKED).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    found = read_park(text)
    return capped_park(found, minutes) if found else None


def held(folder: Path) -> list[str] | None:
    """The ids `runs/held.md` says the change was held on, or None without a readable record.
    Never raises."""
    try:
        text = (folder / HELD).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    for line in text.splitlines():
        if m := HELD_RE.match(line):
            return [i.strip() for i in m.group(1).split(",") if i.strip()]
    return None


def held_since(folder: Path) -> str | None:
    """When the change was held (455 R8): `runs/held.md`'s first `SINCE:` stamp, as
    `holding.held_record()` reads it, or None where that reads no record (no readable file, or no
    `HELD:` line) or the record has no `SINCE:`. Pinned to it by a test. Never raises."""
    try:
        text = (folder / HELD).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    lines = text.splitlines()
    if held(folder) is None:
        return None
    return next((m.group(1) for m in map(SINCE_RE.match, lines) if m), None)


def held_kinds(folder: Path) -> dict[str, str | None] | None:
    """Each id `held()` reads, mapped to its `KINDS:` word, `dependency` or `overlap` (650 R6), or
    None where the line names it with no such word or not at all; None without a readable record,
    a `HELD:` line or a `KINDS:` line, as a record from before 650 reads. Never raises."""
    ids = held(folder)
    if ids is None:
        return None
    try:
        text = (folder / HELD).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    line = next((m.group(1) for m in map(KINDS_RE.match, text.splitlines()) if m), None)
    if line is None:
        return None
    said: dict[str, str] = {}
    for item in line.split(","):
        ident, _, kind = item.strip().partition(" ")
        if kind.strip() in HELD_KINDS:
            said.setdefault(ident, kind.strip())
    return {i: said.get(i) for i in ids}


def held_approves(folder: Path) -> str | None:
    """What an unspent hold approves (303 R9): `build` or `spec`, from its `APPROVES:` line, or
    None for a plain hold, one with no `HELD:` line, or one `hold --release` spent. Never
    raises."""
    try:
        text = (folder / HELD).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    lines = text.splitlines()
    if not any(HELD_RE.match(x) for x in lines) or any(RELEASED_RE.match(x) for x in lines):
        return None
    return next((m.group(1) for m in map(APPROVES_RE.match, lines) if m), None)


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
# `start`, the hold and the landing decide the same whatever it holds.
SUPERVISOR_LEDGER = "sdlc-factory-supervisor.jsonl"
INSTRUCTION_UNTIL_RE = re.compile(r"^(?:lands:(\d+)|said)$")
INSTRUCTION_LINE_KEYS = ("id", "at", "by", "words", "names", "until", "points")
INSTRUCTION_ID_RE = re.compile(r"^S(\d+)$")


def read_instructions(text: str) -> tuple[list[dict], list[str]]:
    """The supervisor ledger's rows, in order, and a problem for each line that won't read: not
    JSON, not an object, a `line`, `close` or `set` row missing a field, a `line` row whose
    `words` isn't text or whose `names` or `points` isn't a list of text (442 R13), a `set` row
    setting nothing, or a `line` or `set` row whose `rank` is neither a whole number of at least 1
    nor null, or whose `check` or `name` is neither text nor null (485 R9, 494), or a `line` row
    whose `clarified_from` is neither text, null nor absent (497 R7)."""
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
            and (row.get("clarified_from") is None or isinstance(row["clarified_from"], str))
        ) or kind == "set" and not {"rank", "check", "name"} & set(row) or not (
            _rank_ok(row.get("rank"))
            and all(row.get(k) is None or isinstance(row[k], str) for k in ("check", "name"))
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
    """Each `line` row with its state: `rank`, `check` and `name` (494), as the line gave them and
    each `set` row since changed them, in file order, the latest winning per field (a `set` row
    naming no line changes nothing); `clarified_from`, the person's own words a clarified line
    restates, null when it has none (497 R7); `open`, `why` (`said` for a `close` row, `landed`
    once its `lands:<NNN>` change is among `closed_names`, else None), `closed_at` and `stale`, an
    open `lands:` line whose change is neither closed nor among `open_names` (with `open_names`
    given).
    The ranked lines first, by rank then by the number of `S<n>`, then the unranked by `S<n>` (485
    R8). The caller reads the closed and open changes."""
    closes, sets = {}, {}
    for row in rows:
        if row["kind"] == "close":
            closes.setdefault(row["id"], row)
        elif row["kind"] == "set":
            given = sets.setdefault(row["id"], {})
            given.update({k: row[k] for k in ("rank", "check", "name") if k in row})
    out = []
    for row in rows:
        if row["kind"] != "line":
            continue
        line = {k: row[k] for k in INSTRUCTION_LINE_KEYS}
        given = {k: row.get(k) for k in ("rank", "check", "name")}
        line |= given | sets.get(row["id"], {})
        line["clarified_from"] = row.get("clarified_from")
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


def mending(folder: Path) -> dict | None:
    """The mend `factory.py agent --task mend` recorded in `runs/step.md` as it started (233):
    `role`, `round`, `since` and `deadline`, the agent's own timeout past `since`, as stamps. None
    for any other step, a record with no `SINCE:` or none at all. Only `verdicts --record` writes
    the record over, so a mend it names is newer than the stop beside it. Never raises."""
    try:
        rec = read_step((folder / STEP).read_text(encoding="utf-8", errors="replace"))
    except OSError:
        return None
    if not rec or rec["step"] != "mend" or not rec["since"]:
        return None
    since = datetime.strptime(rec["since"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)
    deadline = datetime.fromtimestamp(since.timestamp() + AGENT_TIMEOUT, UTC)
    return {
        "role": rec["role"], "round": rec["round"], "since": rec["since"],
        "deadline": deadline.strftime("%Y-%m-%dT%H:%M:%SZ"),
    }  # fmt: skip


def read_answer(text: str) -> dict | None:
    """A running session record's row (`SESSION_GLOB`) as a builder acting on the person's answer
    (638): `task` (`ANSWERING_TASKS`), `decided` (the `D<n>` a `decided` task answers, else None),
    `round` and `since`, its start, as a stamp. None for any other role or task, or a row that
    won't read. Never raises."""
    try:
        row = json.loads(text)
    except ValueError:
        return None
    if not isinstance(row, dict) or row.get("role") != "builder":
        return None
    task, since, rnd, decided = (row.get(k) for k in ("task", "started", "round", "decided"))
    if task not in ANSWERING_TASKS or not isinstance(since, str) or not STAMP_RE.match(since):
        return None
    return {
        "task": task, "decided": decided if isinstance(decided, str) else None,
        "round": rnd if type(rnd) is int else None, "since": since,
    }  # fmt: skip


def read_owed(text: str) -> dict | None:
    """`runs/owed.md`'s fields, or None unless it opens with `NEXT:` and holds `OWED:` and
    `AT:`."""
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


def owed(folder: Path) -> dict | None:
    """The owed record in `folder`, read by `read_owed()`; None without one that reads. Never
    raises."""
    try:
        return read_owed((folder / OWED).read_text(encoding="utf-8", errors="replace"))
    except OSError:
        return None


def read_land_stop(folder: Path) -> dict | None:
    """The stop a factory landing recorded in `folder`'s `runs/land-step.md`, a `stop` or a train's
    `eject` (`LAND_STOPS`, as the board reads them): the step it stopped after (`after`, None when
    the record names none), its problems as the factory worded them, the plain line first, and
    `patched`, how many patch rounds came before it (`PATCH-ROUNDS:`, 846), None on a record
    written before that line, whose order with a round can't be told. None
    for a landing under way, no record, or one that won't read: a landing is the factory's until
    its record says it stopped, so `status` never says it did on a guess; the board reads a
    garbled record as a problem of its own."""
    try:
        lines = (folder / LAND_STEP).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    lines = lines.splitlines()
    step = STEP_RE.match(lines[0]) if lines else None
    if not step or step.group(1) not in LAND_STOPS:
        return None
    after = [m.group(1) for m in map(AFTER_RE.match, lines) if m]
    patched = [int(m.group(1)) for m in map(PATCHED_RE.match, lines) if m]
    return {
        "after": after[0] if after else None,
        "problems": [m.group(1) for m in map(PROBLEM_RE.match, lines) if m],
        "patched": patched[0] if patched else None,
    }


def landing(folder: Path, stage: str | None) -> tuple[bool, str | None]:
    """Whether a factory landing is in flight in `folder`, and the problem its record makes: at
    `test` or `shipped`, a `runs/land-step.md` opening with a `STEP:` line that names a step of
    the landing's track (`LAND_STEPS`) other than a stop (`LAND_STOPS`). A record that doesn't open
    with `STEP:` is the board's problem, worded as it words it; no record, or one at any other
    stage, is neither. Never raises. The board and `status` both read it, so `column()` sees one
    answer."""
    if stage not in ("test", "shipped"):
        return False, None
    try:
        text = (folder / LAND_STEP).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return False, None
    lines = text.splitlines()
    step = STEP_RE.match(lines[0]) if lines else None
    if not step:
        return False, f"{LAND_STEP.as_posix()} doesn't open with STEP:"
    name = RENAMED.get(step.group(1), step.group(1))
    return name in LAND_STEPS and name not in LAND_STOPS, None


# The impact a change recorded before 546, and what it is read as: a reading of history, which is
# never rewritten, so it is kept for good and is no shim. Used where a recorded impact enters the
# code (an intent, an approver's line, a train's state, a landing's trailer), and nowhere after.
IMPACT_WAS = {"major": "breaking"}


def impact_now(value: str) -> str:
    """What a recorded impact is read as: `breaking` for the old `major`, any other as written."""
    return IMPACT_WAS.get(value, value)


# Who passed the batch's gate, on each landed change's commit: the person, or no one (`auto`).
LANDED = "Sdlc-Landed"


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


def landed_tip(body: str, intent: str) -> bool:
    """Whether a branch tip is a landing's commit, from its message and its `intent.md` there:
    `Sdlc-Landed:` on a line of the message, and the intent at `stage: shipped`. A tip with no
    intent is "" and never one. `train.py`'s `_landing_commit()` reads a tip by it, and `sdlc`'s
    status and board a change a train put back (487). Pure."""
    if f"\n{LANDED}: " not in "\n" + body.strip():
        return False
    return frontmatter(intent.strip()).get("stage") == "shipped"


def in_train(folder: Path, stage: str | None) -> bool:
    """Whether a factory landing in flight in `folder` (`landing()`) has a place in a train
    (`TRAIN: k of n`), so a `train --run` takes its steps, and the train's run lock
    (`TRAIN_RUN_LOCK`) says whether one runs (401). Never raises."""
    if not landing(folder, stage)[0]:
        return False
    try:
        rec = read_land_step((folder / LAND_STEP).read_text(encoding="utf-8", errors="replace"))
    except OSError:
        return False
    return bool(rec and rec["train"])


def _train_table(text: str) -> dict | None:
    """The train state's `text` parsed, exactly when `factory.py`'s `read_train()` would accept it:
    a dict with a list `order` and a dict `changes`; else None."""
    try:
        data = json.loads(text)
    except ValueError:
        return None
    ok = isinstance(data, dict) and isinstance(data.get("order"), list)
    return data if ok and isinstance(data.get("changes"), dict) else None


def train_order(text: str) -> list | None:
    """The train state's `order` from its `text`, exactly when `factory.py`'s `read_train()` would
    accept it (`_train_table()`), else None (463 R10). Opens no file: the caller reads
    `TRAIN_STATE`."""
    train = _train_table(text)
    return train["order"] if train is not None else None


def train_members(text: str) -> list[dict] | None:
    """Each change of the train state's `text`, in its order: its name (`change`) and its `state`,
    as `member_state()` gives it, None for one with no entry that reads; None for a text
    `factory.py`'s `read_train()` wouldn't accept (524). An item of the order that is no name is
    passed over, so a garbled state never raises. Opens no file, as `train_order()`. A proposed
    one also carries its pull request's `number` (555 R19), None when its record names none, and
    one the marshal added `joined: true` (604 R13)."""
    train = _train_table(text)
    if train is None:
        return None
    entries = {k: v for k, v in train["changes"].items() if isinstance(v, dict)}
    names = [n for n in train["order"] if isinstance(n, str)]
    found = []
    for n in names:
        state = member_state({"changes": entries}, n)
        member = {"change": n, "state": state}
        if state == "proposed":
            said = entries[n]["proposed"]
            member["number"] = said.get("number") if isinstance(said, dict) else None
        # One the marshal added while the train ran (604 R13).
        if (entries.get(n) or {}).get("joined"):
            member["joined"] = True
        found.append(member)
    return found


def train_next(text: str) -> list[dict] | None:
    """Each change the train state's `text` proposed for the next landing (604 R13): its
    `change` and `why`, both text, in order; an entry that doesn't read is passed over. None for
    a text `factory.py`'s `read_train()` wouldn't accept (`_train_table()`). Opens no file."""
    train = _train_table(text)
    if train is None:
        return None
    said = train.get("next")
    return [
        {"change": e["change"], "why": e["why"]}
        for e in (said if isinstance(said, list) else [])
        if isinstance(e, dict)
        and isinstance(e.get("change"), str)
        and isinstance(e.get("why"), str)
    ]


def upgraded(folder: Path) -> bool:
    """Whether a factory run in `folder` was upgraded to Tier 2 part way: any
    `build/round-<P>.upgraded.md`, so its factory run, not a hand, drafts its spec (401). Never
    raises: a folder that won't list is none."""
    try:
        return any(UPGRADED_FILE_RE.match(p.name) for p in (folder / "build").iterdir())
    except OSError:
        return False


def built_by(folder: Path) -> str:
    """Whose build change folder `folder` holds (597): `"factory"` once a builder session has
    started (`BUILDER_SESSIONS` is a file, written as the session starts and committed with the
    folder), else `"hand"`. A seed's spec records alone build nothing. Never raises: a folder that
    can't be read is `"hand"`."""
    try:
        return "factory" if (folder / BUILDER_SESSIONS).is_file() else "hand"
    except OSError:
        return "hand"


def plan_owed(folder: Path, stage: str | None, shipping: bool) -> bool:
    """Whether a Tier 2 change in `folder` owes `plan.md` (597): at a stage the table's
    `owes_plan` names, or whatever its stage when `shipping`, and only for a build `owes_plan_by`
    names (`built_by()`). The one reading of the rule, for `sdlc.py`'s `artifact_gaps()`, `vet`,
    `status` and the board."""
    due = shipping or stage in STAGE_LIFECYCLE["owes_plan"]
    return due and built_by(folder) in STAGE_LIFECYCLE["owes_plan_by"]


def builder_started(folder: Path) -> float | None:
    """When the run's first builder session started (`runs/builder.sessions`' mtime), or None
    without one."""
    path = folder / BUILDER_SESSIONS
    return path.stat().st_mtime if path.is_file() else None


def _text_or_empty(path: Path) -> str:
    """`path`'s text, read as UTF-8 with a byte that won't decode replaced, or "" with no file. An
    `OSError` is the caller's, each reader handling it its own way. A reader that must refuse an
    undecodable file (`open_ledger()`) or agree with a strict copy in `factory.py` keeps its own
    read, saying why."""
    return path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""


def specifying(folder: Path) -> bool:
    """Whether a run's spec is under way: its draft waits for the person's yes
    (`runs/spec-draft.md`), an upgraded run's last reading named `spec` (`runs/step.md`), or the
    newest spec-writer session has no `runs/costs.jsonl` row yet, so it hasn't returned (a first
    draft records no step). A returned session whose draft is gone is none. Never raises."""
    try:
        if (folder / SPEC_DRAFT).is_file():
            return True
        if (read_step(_text_or_empty(folder / STEP)) or {}).get("step") == "spec":
            return True
        ids = _text_or_empty(folder / SPEC_SESSIONS).split()
        if not ids:
            return False
        text = _text_or_empty(folder / COSTS)
    except OSError:
        return False
    return ids[-1] not in {row.get("session") for row in _json_rows(text)}


def spec_running(folder: Path, now: float) -> float | None:
    """When the running spec-writer session of a change's or a seed's `folder` started (319), or
    None when none runs or a file won't read. A first draft: the newest id in
    `runs/spec-writer.sessions` has no `runs/costs.jsonl` row, so it hasn't returned, and the file
    is younger than `AGENT_TIMEOUT` at `now`, timed from its mtime. A revision resumes that
    session and appends no id, so its row is already there: it runs while `decisions.md` holds a
    `(person, revise)` line (`REVISION_RE`) and is newer than `runs/spec-draft.md`, which the
    revised draft rewrites, and younger than `AGENT_TIMEOUT`, timed from its mtime."""
    try:
        path = folder / SPEC_SESSIONS
        if not path.is_file():
            return None
        ids = path.read_text(encoding="utf-8", errors="replace").split()
        mtime = path.stat().st_mtime
        text = _text_or_empty(folder / COSTS)
        ledger, draft = folder / LEDGER_FILE, folder / SPEC_DRAFT
        revised = None
        if draft.is_file() and ledger.is_file():
            lines = ledger.read_text(encoding="utf-8", errors="replace").splitlines()
            asked = ledger.stat().st_mtime
            if any(map(REVISION_RE.match, lines)) and asked > draft.stat().st_mtime:
                revised = asked
    except OSError:
        return None
    if not ids:
        return None
    if now - mtime < AGENT_TIMEOUT and ids[-1] not in {r.get("session") for r in _json_rows(text)}:
        return mtime
    return revised if revised is not None and now - revised < AGENT_TIMEOUT else None


def newest_round(folder: Path) -> int:
    """The newest round built or reviewed: one past it is the round a restart or an upgrade
    starts."""
    names = [p.stem[6:] for p in (folder / "build").glob("round-*.md")]
    built = max((int(n) for n in names if n.isdigit()), default=0)
    reviewed = [
        int(p.name[6:]) for p in (folder / "reviews").glob("round-*")
        if p.is_dir() and p.name[6:].isdigit()
    ]  # fmt: skip
    return max([built, *reviewed])


def unwrapped(line: str) -> str:
    """`line` with the one pair of backticks `WRAPPED_RE` finds taken off, as `factory.py`'s
    `unwrapped()` does (a test pins the two); else `line` as it is."""
    m = WRAPPED_RE.match(line)
    if not m:
        return line
    return m.group(1) + (m.group(2) if m.group(2) is not None else m.group(3) + m.group(4))


def reasons(lines: list[str]) -> list[dict]:
    """A decision's `gate` and `look` reasons, as `factory.py`'s `escalation_reasons()` reads them
    (a test pins the two): each `{"kind", "text"}`, a look's with its `risk` (`look_risk()`, 465
    R5), in order, its Reconsider section last, kind `reconsider` (`reconsider_look()`, R9)."""
    found = []
    raw = "\n".join(lines)
    lines = [unwrapped(line) for line in lines]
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


def ledger_refs(lines: list[str]) -> list[str]:
    """Each `D<n>` a decision's `- ESCALATED: D<n>: <why>` lines name, read as `reasons()` reads
    its lines (unwrapped), in order and once each (471): the reasons `reasons()` leaves out."""
    found = []
    for line in lines:
        m = REASON_RE.match(unwrapped(line))
        if m and re.fullmatch(r"D\d+", m.group(1)) and m.group(1) not in found:
            found.append(m.group(1))
    return found


def look_risk(line: str, rest: list[str]) -> dict | None:
    """A look's risk, `{"severity", "breaks"}`, or None."""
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


def question_lines(line: str, lines: list[str]) -> tuple[list[str], int]:
    """The lines `line` continues in, from `lines`, and how many it takes."""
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


def shown_items(lines: list[str]) -> list[str]:
    """A decision's `- SHOWN:` notes (465 R1), the plain ones, which ask nothing (831 R3), by
    `_note_items()`'s rule. On a READY or an ESCALATE alike; never a reason and never a ledger
    line. The one rule: the landing reads the current `decision.md` through it
    (`landing.decision_shown()`, 515 R6)."""
    return _note_items(lines, SHOWN_RE)


def unchecked_items(lines: list[str]) -> list[str]:
    """A decision's `- UNCHECKED:` notes (831 R2), by `_note_items()`'s rule, read by the landing
    through `landing.decision_unchecked()`: never a reason and never a ledger line."""
    return _note_items(lines, UNCHECKED_RE)


def _note_items(lines: list[str], note: re.Pattern) -> list[str]:
    """The approver's notes of one kind, from a decision's lines: each `note` line's text in order,
    each once, read at any indent and unwrapped from one pair of backticks (`unwrapped()`), the
    lines indented deeper under it joined to it with single spaces (`question_lines()`). A deeper
    note of either kind (`SHOWN_RE`, `UNCHECKED_RE`) is one of its own, never joined (831 R2)."""
    lines = [unwrapped(line) for line in lines]
    found: list[str] = []
    for i, line in enumerate(lines):
        if m := note.match(line):
            rest = lines[i + 1 :]
            stop = next(
                (j for j, x in enumerate(rest) if SHOWN_RE.match(x) or UNCHECKED_RE.match(x)),
                len(rest),
            )
            more, _ = question_lines(line, rest[:stop])
            text = " ".join([m.group(1), *more])
            if text not in found:
                found.append(text)
    return found


def approver_line(source: str, kind: str, text: str) -> bool:
    """Whether a ledger line is one an approver's round files, whose currency `reading()` checks:
    a look, or the blocking line a reconsider section is filed as (465 R9), `factory.py`'s
    `is_reconsider()`."""
    return kind == "look" or (
        kind == "blocking" and bool(LOOK_SOURCE_RE.match(source))
        and text.startswith(RECONSIDER_LOOK)
    )  # fmt: skip


def reading(folder: Path, ledger: Path | None = None) -> dict:
    """What `needs_of()` reads from a factory run's folder, as the board reads it: the approver's
    decision, whether it still asks to reconsider the approach (a `RECONSIDER` section whose look,
    `reconsider_look()`, the person hasn't answered), the ledger's open blocking (`pending`)
    and default (`assumed`) decisions, its count of decision lines (a default the approver settled
    is none: it is no answer of the person's; a `look` line is none either), and `problems`: an
    open box the ledger can't read, or a file that won't. `reasons` are the current decision's
    `gate` and `look` reasons, each with whether it is `filed` (a look with a current ledger line)
    and `cleared` (a look answered; a gate never here: `needs_of()` reads the hand gate), and
    `looks` the current look lines still open, `findings` the open finding lines (378 R7), never
    pending, assumed or a decision line, and `specifying`, whether its spec is under way
    (`specifying()`). A look line is current only while it names the newest round and the
    current decision gives it word for word. `unbuilt`, the answers the build doesn't follow
    (`unbuilt()`), and `patch`, the newest patch round (`patch_reading()`), each read with the
    records `ledger` (456 R4): with none, no directed record or patch round counts. The
    Reconsider section is filed as a blocking line (465 R9), current by the same rule, pending
    while open and history after a restart; a look line a ledger from before filed it as still
    reads, and clears it with any answer. `restart` is the current reconsider line answered
    anything but `RECONSIDER_KEEP`. `shown` is the decision's `- SHOWN:` notes (R1), which ask
    nothing. `refs` is each `D<n>` the decision's `- ESCALATED: D<n>:` lines name, in order, once
    (`ledger_refs()`), as `{"id", "ticked"}`: ticked only when the ledger has that line answered
    (`→ decided:`, the person's or autopilot's), never settled, superseded or missing (471).
    Never raises."""
    found = {"decision": None, "reconsider": False, "pending": [], "assumed": [],
             "ledger_lines": 0, "problems": [], "reasons": [], "looks": [],
             "specifying": False, "findings": [], "unbuilt": [], "patch": None,
             "restart": False, "shown": [], "refs": []}  # fmt: skip
    try:
        lines = _text_or_empty(folder / DECISION_FILE).splitlines()
        answer = opening(lines, DECISION_RE)
        found["decision"] = answer[1].group(1) if answer else None
        text = _text_or_empty(folder / LEDGER_FILE)
    except OSError as e:
        found["problems"].append(str(e))
        return found
    given = reasons(lines)
    looked = {r["text"] for r in given if r["kind"] == "look"}
    reconsidered = {r["text"] for r in given if r["kind"] == "reconsider"}
    newest = f"approver round {newest_round(folder)}" if looked or reconsidered else None
    garbled, filed, seen, ticked = False, set(), set(), set()
    for line in text.splitlines():
        m = LEDGER_RE.match(line)
        garbled = garbled or not m and line.startswith("- [ ]")
        if not m:
            continue
        if m.group(1) == "x" and (DECIDED in line or DECIDED_AUTOPILOT in line):
            ticked.add(m.group(2))
        if approver_line(m.group(3), m.group(4), m.group(5)):
            words, robot, answer = m.group(5).partition(DECIDED_AUTOPILOT)
            if not robot:
                words, _, answer = words.partition(DECIDED)
            words, look = words.strip(), m.group(4) == "look"
            if m.group(3) != newest or words not in (
                looked | reconsidered if look else reconsidered
            ):
                continue  # history: an older decision's, or a restart's
            filed.add(words)
            found["ledger_lines"] += not look
            item = {"id": m.group(2), "by": m.group(3), "text": words}
            if m.group(1) == "x":
                seen.add(words)
                found["restart"] = found["restart"] or (
                    not look and answer.strip() != RECONSIDER_KEEP
                )
            else:
                found["looks" if look else "pending"].append(item)
            continue
        if m.group(4) == "finding":
            # What an agent told the person (378 R7): no decision, never pending or assumed.
            if m.group(1) == " ":
                found["findings"].append({"id": m.group(2), "by": m.group(3), "text": m.group(5)})
            continue
        found["ledger_lines"] += SETTLED not in line
        if m.group(1) == " ":
            item = {"id": m.group(2), "by": m.group(3), "text": m.group(5)}
            found["pending" if m.group(4) == "blocking" else "assumed"].append(item)
    found["reasons"] = [
        r | {"filed": r["kind"] == "gate" or r["text"] in filed,
             "cleared": r["kind"] != "gate" and r["text"] in seen}
        for r in given
    ]  # fmt: skip
    found["refs"] = [{"id": d, "ticked": d in ticked} for d in ledger_refs(lines)]
    # The approver's Reconsider section asks for the approach to be reconsidered only until the
    # person answers its line (262, 465 R9).
    note = reconsider_look("\n".join(lines))
    found["reconsider"] = note is not None and note not in seen
    found["shown"] = shown_items(lines)
    if garbled:
        found["problems"].append(GARBLED_LEDGER)
    found["specifying"] = specifying(folder)
    found["unbuilt"] = unbuilt(folder, ledger)
    found["patch"] = patch_reading(folder, ledger)
    return found


# A builder report's line saying it built a default another role raised (218): `- BUILT: D8: ...`.
BUILT_RE = re.compile(r"^\s*- BUILT:\s*(D\d+)\b")
# A decision an agent can't make: a person's call. `blocking` stops the run until they answer;
# `default` goes ahead on the agent's stated default, recorded as assumed until they confirm it.
# Its reason, why it asks (442), is optional inside the brackets, `[blocking: spec]`: group 2, the
# text before any `]`, so no shape of reason loses the question, which is group 3.
RAISED_RE = re.compile(r"^\s*- DECISION:\s*\[(blocking|default)(?:\s*:\s*([^\]]*))?\]\s*(.+?)\s*$")
# A later default naming the one it replaces, `- DECISION: [default] (supersedes D2) …`; `decisions`
# ticks the named line with SUPERSEDED, which every reader of an unticked line then passes over.
SUPERSEDES_RE = re.compile(r"^\(supersedes (D\d+)\)\s*(.+)$")
# A round a person's direction, or a decided line's answer, was sent to (273 R3):
# `build/round-<N>.directed.md`, one `DIRECTED: <id>` line for each, `R<k>` or `D<k>`, `N` the
# round of the report the builder's reply went to. Written by `agent` after the reply is filed,
# vouched by the records ledger before it is written; it proves only that the prompt was sent.
DIRECTED_RE = re.compile(r"^DIRECTED: ([RD]\d+)\s*$")
# A round only answers wrote (257): `build/round-<N>.answered.md`, each answer's id on an
# `ANSWERED:` line, then the hash of the report as the last answer left it. Written by
# `agent --task decided` alone, vouched by the records ledger before it is written.
ANSWERED_RE = re.compile(r"^ANSWERED: (D\d+)\s*$")
ANSWER_REPORT_RE = re.compile(r"^REPORT: ([0-9a-f]{64})\s*$")
# The version of an artifact a person approved, one token at the end of their answer (274):
# `→ decided: approved @ fig-v12`. What a version is stays the host's: it is carried as text.
VERSION_RE = re.compile(r"^(.*\S) @ (\S+)$")
# A fence's opening or closing line, as CommonMark reads one: its character and its length.
FENCE_MARK_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
# A patch round (456): another build round at `stage: test`, or on a change a train put back,
# started only from the person's words, its files named apart from the loop's rounds
# (`build/patch-<k>.*`, `reviews/patch-<k>/`), so `verdicts`, `newest_round()` and the round counts
# never read one. Its ask record opens it (`cmd_patch()`), and a done or a stop record ends it
# (`patch-verdicts --record`), each vouched before it is written; its builder report is
# `build/patch-<k>.md`.
PATCH_REPORT_RE = re.compile(r"^patch-(\d+)\.md$")
PATCH_ASK_RE = re.compile(r"^patch-(\d+)\.ask\.md$")
PATCH_WHY_RE = re.compile(r"^WHY: (.+?)\s*$")
# The ask record's lines (456 R10), defined here alone (516 R12): `factory.py`'s
# `read_patch_ask()` reads them as `run_records.<name>`, and `patch_ask_builds()` here.
PATCH_ANSWER_RE = re.compile(r"^ANSWER: (D\d+)\s*$")
PATCH_KEPT_RE = re.compile(r"^KEPT: ((?:land|patch)-\d+): ([a-z]+): (.+?)\s*$")
PATCH_DIRECTION_RE = re.compile(r"^DIRECTION: (R\d+)\s*$")
PATCH_BASE_RE = re.compile(r"^BASE-TREE: ([0-9a-f]{40,64})\s*$")
PATCH_UNTRACKED_RE = re.compile(r"^UNTRACKED: (.+?)\s*$")
# A round a landing train opened (581 R4): the train, by its `began`; why (`gate`, a red the
# bisection laid on the change, or `review`, a landing round's kept lines); the red it was opened
# for, as `<gate file> attempt <n>`; and the terms the landing showed, `<kind>: <item>` each.
PATCH_OPENED_RE = re.compile(r"^OPENED-BY: train (\S+)\s*$")
PATCH_CAUSE_RE = re.compile(r"^CAUSE: (gate|review)\s*$")
PATCH_GATE_RE = re.compile(r"^GATE: (\S+) attempt (\d+)\s*$")
PATCH_TERMS_RE = re.compile(r"^TERMS: ([a-z]+): (.+?)\s*$")
# One of a pair of train rounds run at once (614 R3): the lower change's ask names the change
# above it (`ABOVE`), the upper's the change below it (`BELOW`).
PATCH_PAIRED_RE = re.compile(r"^PAIRED-(ABOVE|BELOW): (\S+)\s*$")
# A paired upper round's done record (614 R6): gated at the tip, never by a round gate of its own.
PATCH_GATE_TIP = "GATE: tip"
# A paired upper round the train set aside (614 R8), `build/patch-<k>.aside.md`: its `WHY:`, each
# path it shared with the lower round, and the worktree's tree as it was set aside.
PATCH_SHARED_RE = re.compile(r"^SHARED: (.+?)\s*$")
PATCH_ASIDE_TREE_RE = re.compile(r"^ASIDE-TREE: ([0-9a-f]{40,64})\s*$")
PATCH_RECORDS = {
    "ask": "build/patch-{k}.ask.md", "report": "build/patch-{k}.md",
    "gate": "build/patch-{k}.gate.md", "done": "build/patch-{k}.done.md",
    "stop": "build/patch-{k}.stop.md", "snapshot": "build/patch-{k}.snapshot",
    "amended": "build/patch-{k}.amended", "fixes": "build/patch-{k}.fixes",
    "aside": "build/patch-{k}.aside.md", "reviews": "reviews/patch-{k}",
}  # fmt: skip


def unfenced_lines(text: str) -> Iterator[str]:
    """Each line of `text` outside a fenced code block."""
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


# A landing train's marshal (596): its reply to call `<k>` in a change's folder, filed by
# `factory.py agent --task marshal`, and the train's record of that call, the ruling as read and
# its outcome, written beside it by the reading that read it (R14); both vouched before written.
# `<k>` is the call's number, the next free in that folder (`marshal_path()`).
MARSHAL_REPLY = Path("runs") / "marshal-<k>.md"
MARSHAL_CHECKED = Path("runs") / "marshal-<k>.checked.md"
# The answers a ruling may give (R11), and its lines: the ruling, why, and a red's quoted lines.
RULINGS = ("CONTINUE", "STOP", "PUT BACK", "ORDER", "FAULT")
RULING_RE = re.compile(r"^RULING:\s*(.*?)\s*$", re.I)
RULING_WHY_RE = re.compile(r"^WHY:\s*(.+?)\s*$", re.I)
RULING_EVIDENCE_RE = re.compile(r"^EVIDENCE:\s*(.+?)\s*$", re.I)
RULING_BODY_RE = re.compile(r"^(CONTINUE|STOP|PUT BACK|ORDER|FAULT)\b\s*(.*)$", re.I)
RULING_CHANGE_RE = re.compile(r"^\d+(?:-[a-z0-9][a-z0-9-]*)?$")
# A change the marshal adds to the train (604 R1), beside whatever its ruling is.
RULING_ADD_RE = re.compile(r"^ADD:\s*(.*?)\s*$", re.I)
# What an agent wraps a line in: backticks, bold or italic marks, a list's dash.
RULING_WRAP_RE = re.compile(r"^(?:[-*]\s+)?[`*_]*(.*?)[`*_]*$")


def marshal_path(k: int, checked: bool = False) -> Path:
    """Call `k`'s reply (`MARSHAL_REPLY`) or its checked record (`MARSHAL_CHECKED`), from the
    change's folder."""
    return Path((MARSHAL_CHECKED if checked else MARSHAL_REPLY).as_posix().replace("<k>", str(k)))


def _unwrapped(line: str) -> str:
    """`line` without its indent, a list's dash, and the backticks or bold around it."""
    return RULING_WRAP_RE.match(line.strip()).group(1).strip()


def read_ruling(text: str) -> dict | None:
    """A marshal's reply read (596 R11): its last `RULING:` line outside a fence, as `kind` (one of
    `RULINGS`), `changes` (the numbers or folder names it names, in its order), `said` (the ruling
    as read), `why` (its last `WHY:` line) and `evidence` (each `EVIDENCE:` line, in order). The
    shapes agents write read: a line in backticks or bold, indented, a lowercase keyword, a
    trailing period, changes split by commas or spaces. None when no such line names an answer
    with the changes it takes: `PUT BACK` one, `ORDER` and `FAULT` one or more (614 R1), the
    others none.
    `adds` (604 R1) is every change an `ADD:` line outside a fence names, in order and once each,
    read in the same shapes, a line naming anything else kept as `{"unread": <its text>}`."""
    lines = [_unwrapped(line) for line in unfenced_lines(text)]
    rulings = [m.group(1) for m in map(RULING_RE.match, lines) if m]
    if not rulings:
        return None
    body = _unwrapped(rulings[-1]).rstrip(".").strip()
    m = RULING_BODY_RE.match(body)
    if not m:
        return None
    kind = " ".join(m.group(1).upper().split())
    changes = [c.strip("`*.").lower() for c in re.split(r"[,\s]+", m.group(2)) if c.strip("`*.")]
    if not all(RULING_CHANGE_RE.match(c) for c in changes):
        return None
    # `ORDER` and `FAULT` name one or more (614 R1: how many a `FAULT` may is `marshal_check()`'s).
    wants = {"PUT BACK": 1}.get(kind, 0)
    if kind in ("ORDER", "FAULT"):
        if not changes:
            return None
    elif len(changes) != wants:
        return None
    whys = [w.group(1) for w in map(RULING_WHY_RE.match, lines) if w]
    evidence = [_unwrapped(e.group(1)) for e in map(RULING_EVIDENCE_RE.match, lines) if e]
    said = " ".join([kind, ", ".join(changes)]).strip()
    adds: list = []
    for found in map(RULING_ADD_RE.match, lines):
        for added in _added(found.group(1)) if found else []:
            if added not in adds:
                adds.append(added)
    return {"kind": kind, "changes": changes, "said": said, "why": whys[-1] if whys else None,
            "evidence": [e for e in evidence if e], "adds": adds}  # fmt: skip


def _added(body: str) -> list:
    """What one `ADD:` line's `body` names (604 R1): each change number or folder name, split by
    commas or spaces; or, when any word is neither, the line as `{"unread": <its text>}`."""
    text = _unwrapped(body).rstrip(".").strip()
    names = [c.strip("`*.").lower() for c in re.split(r"[,\s]+", text) if c.strip("`*.")]
    if names and all(RULING_CHANGE_RE.match(c) for c in names):
        return names
    return [{"unread": text}]


# A builder report's reviewer left out of a light run's panel (569 R1), `- SKIP REVIEW: <reviewer>:
# <why>`: the tag in any case, the reviewer bare or in backticks and in any case, then `:`, ` — `
# or ` - ` before the reason. Read by `skipped_reviews()` alone, from the run's first report alone
# (`factory.py`'s `record_panel()`).
SKIP_REVIEW_RE = re.compile(r"^\s*[-*]\s+SKIP REVIEW:\s*(.*?)\s*$", re.I)
SKIP_WHO_RE = re.compile(r"`?([A-Za-z]+)`?")
SKIP_SEP_RE = re.compile(r"\s*(?::|—|–|-(?=\s|$))\s*")


def _says_none(text: str) -> bool:
    """Whether `text`'s first word, lower-cased and bare of brackets and stops, is `none`,
    `n/a` or `na`, whatever words follow it (648)."""
    words = text.split()
    return bool(words) and words[0].lower().strip("().,;:") in ("none", "n/a", "na")


def skipped_reviews(text: str) -> tuple[list[tuple[str, str]], str | None]:
    """A builder report's skip lines outside a code fence (569 R1), as `(reviewer, why)` pairs in
    the report's order, and None; or no pairs and the problem with the first bad line: one with
    no reason, naming no reviewer `REVIEWERS` holds, or naming one twice. A line, or a reason,
    that starts with `none` or `n/a` is no skip, as `- UNTESTABLE: none` is no requirement.
    Which skips stand is the factory's (`panel_reading()`), never this reader's."""
    pairs: list[tuple[str, str]] = []
    for line in unfenced_lines(text):
        m = SKIP_REVIEW_RE.match(line)
        if not m:
            continue
        body = m.group(1)
        if _says_none(body):
            continue
        said = f"`{line.strip()}`"
        who = SKIP_WHO_RE.match(body)
        name = who.group(1).lower() if who else body
        rest = body[who.end() :] if who else ""
        sep = SKIP_SEP_RE.match(rest)
        why = rest[sep.end() :].strip() if sep else rest.strip()
        if sep and _says_none(why):
            continue
        if name not in REVIEWERS:
            return [], f"{said}: {name!r} is no reviewer, one of {', '.join(REVIEWERS)}"
        if rest.strip() and not sep:
            return [], f"{said}: no `:` between the reviewer and its reason"
        if not why:
            return [], f"{said}: no reason, which every skip owes"
        if any(name == n for n, _ in pairs):
            return [], f"{said}: names {name} twice"
        pairs.append((name, why))
    return pairs, None


# The panel record (569 R2), `build/round-<N>.panel.md`, which `factory.py agent --task build`
# writes beside the run's first report, vouched: a `SKIP: <reviewer>: <why>` line for each skip as
# `skipped_reviews()` read it, else `SKIP: none`, or `UNREAD: <why>` for a list that didn't read.
PANEL_RECORD_RE = re.compile(r"^round-(\d+)\.panel\.md$")
PANEL_SKIP_RE = re.compile(r"^SKIP: ([a-z]+): (.+?)\s*$")
PANEL_NONE = "SKIP: none"
PANEL_UNREAD_RE = re.compile(r"^UNREAD: (.+?)\s*$")


def read_panel(text: str) -> dict | None:
    """A panel record's `{"skips": [(reviewer, why)], "unread": why or None}`, or None when its
    lines are none of the three shapes the factory writes."""
    lines = [line for line in text.splitlines() if line.strip()]
    if lines == [PANEL_NONE]:
        return {"skips": [], "unread": None}
    if len(lines) == 1 and (m := PANEL_UNREAD_RE.match(lines[0])):
        return {"skips": [], "unread": m.group(1)}
    skips = [m.groups() for m in map(PANEL_SKIP_RE.match, lines) if m]
    if lines and len(skips) == len(lines):
        return {"skips": [tuple(s) for s in skips], "unread": None}
    return None


def _vouched_record(folder: Path, rel: str, ledger: Path | None) -> str | None:
    """Record `rel` of change `folder` as it stands, only while `ledger` vouches for it; None with
    no ledger, which errs towards Needs you, never Ready (R4)."""
    if ledger is None:
        return None
    try:
        text = (folder / rel).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None
    return text if vouched_in(ledger, folder.name, rel, text) else None


def _sent_answers(folder: Path, ledger: Path | None) -> set[str]:
    """The ids a vouched directed or answered record names: `factory.py`'s `directed_ids()` and
    `answered_ids()` together, the answers a builder was sent in the loop."""
    found: set[str] = set()
    for path in (folder / "build").glob("round-*.md"):
        name = path.name
        if name.endswith(".directed.md"):
            text = _vouched_record(folder, f"build/{name}", ledger)
            ids = [DIRECTED_RE.match(x) for x in (text or "").splitlines() if x]
            if ids and None not in ids:
                found |= {m.group(1) for m in ids}
        elif name.endswith(".answered.md"):
            text = _vouched_record(folder, f"build/{name}", ledger)
            lines = [x for x in (text or "").splitlines() if x.strip()]
            if not lines or not ANSWER_REPORT_RE.match(lines[-1]):
                continue
            ids = [ANSWERED_RE.match(x) for x in lines[:-1]]
            if ids and None not in ids:
                found |= {m.group(1) for m in ids}
    return found


def _restart_answers(folder: Path, ledger: Path | None) -> list[tuple[int, set[str]]]:
    """Each restart record `ledger` vouches for, as its round and the changed defaults its
    `ANSWER:` lines name: a copy of `factory.py`'s `restart_answers()` (760), none with no
    ledger."""
    found = []
    for path in (folder / "build").glob("round-*.restart.md"):
        n = path.name[len("round-") : -len(".restart.md")]
        text = _vouched_record(folder, f"build/{path.name}", ledger) if n.isdigit() else None
        lines = (text or "").splitlines()
        if lines and RESTART_RE.match(lines[0]):
            ids = {a.group(1) for a in map(PATCH_ANSWER_RE.match, lines[1:]) if a}
            found.append((int(n), ids))
    return found


def unbuilt(folder: Path, ledger: Path | None = None) -> list[dict]:
    """The decided lines whose answer the build doesn't follow: a copy of `factory.py`'s
    `unbuilt_answers()` (456 R4), pinned by `tests/test_modules.py` over the same fixtures, but
    that its directed and answered records, and a patch round's ask and done records, count only
    while `ledger` vouches for them, and none with no ledger. A current look answered `fix:` is a
    changed answer (465 R8); the reconsider line never is (R9), nor a before-build step answered
    with one of its options (483, `factory.py`'s `slow_gate_settled()`), nor a kept default naming
    a builder default the build follows (649, `_echoes_followed_builder()`); a settled call the
    person overturned is changed until a done patch round sent it builds it (693 R14), and a
    default answered the other way is built by no `BUILT` line alone (760): only a directed or
    answered record, a done patch round sent it, or a round from a restart record naming it on
    (`_restart_answers()`), each vouched. Each `{id, source, question, why}`."""
    try:
        text = _text_or_empty(folder / LEDGER_FILE)
    except OSError:
        return []
    done = _done_patches(folder, ledger)
    rounds: dict[str, int] = {}
    patched: set[str] = set()
    for path in (folder / "build").glob("*.md"):
        m, p = re.fullmatch(r"round-(\d+)\.md", path.name), PATCH_REPORT_RE.match(path.name)
        if not (m or (p and int(p.group(1)) in done)):
            continue
        try:
            body = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for line in unfenced_lines(body):
            if b := BUILT_RE.match(line):
                if p:
                    patched.add(b.group(1))
                else:
                    rounds[b.group(1)] = max(rounds.get(b.group(1), 0), int(m.group(1)))
    sent: set[str] | None = None
    restarts: list[tuple[int, set[str]]] | None = None
    found = []
    # A current look answered `fix:` (465 R8): the current decision's looks, of the newest round.
    try:
        given = reasons(_text_or_empty(folder / DECISION_FILE).splitlines())
    except OSError:
        given = []
    looked = {r["text"] for r in given if r["kind"] == "look"}
    newest = f"approver round {newest_round(folder)}" if looked else None
    # The answers a done patch round was sent: only such a round builds an overturned call (693).
    to_patch: set[str] = set()
    for k in done:
        ask = _vouched_record(folder, PATCH_RECORDS["ask"].format(k=k), ledger)
        builds = patch_ask_builds(ask) if ask is not None else None
        to_patch.update((builds or {}).get("answers") or [])
    lines = text.splitlines()
    for i, line in enumerate(lines):
        m = LEDGER_RE.match(line)
        if not m or m.group(1) != "x":
            continue
        if m.group(4) == "blocking" and approver_line(m.group(3), m.group(4), m.group(5)):
            continue  # the reconsider line: a restart or nothing, never built (R9)
        look = m.group(4) == "look"
        if look:
            words, _, answer = m.group(5).partition(DECIDED)
            if not (m.group(3) == newest and words.strip() in looked
                    and LOOK_FIX_RE.match(answer.strip())):  # fmt: skip
                continue
        elif m.group(4) not in ("blocking", "default"):
            continue
        rest, _, settled = m.group(5).partition(SETTLED)
        rest, robot, answer = rest.partition(DECIDED_AUTOPILOT)
        if not robot:
            rest, _, answer = rest.partition(DECIDED)
        rest, _, by = rest.partition(SUPERSEDED)
        if by.strip() or settled.strip():
            continue
        words = answer.strip()
        if v := VERSION_RE.match(words):
            words = v.group(1)
        source = m.group(3)
        if (m.group(4) == "blocking" and rest.strip().startswith(BEFORE_BUILD_TEXT)
                and words.lower() in BEFORE_BUILD_ANSWERS):  # fmt: skip
            continue  # a slow-gate step done or not needed: nothing to build (483)
        if overturned_reason(m.group(1), m.group(4), m.group(5), lines[i + 1 :]):
            # A settled call overturned (693 R14): built only by a done patch round sent it.
            if not (m.group(2) in patched and m.group(2) in to_patch):
                found.append(
                    {"id": m.group(2), "source": source, "question": rest.strip(), "why": "changed"}
                )
            continue
        if look or words not in (KEPT_ANSWER, CONFIRMED):
            why = "changed"
        elif m.group(4) == "default" and not source.startswith("builder"):
            if _echoes_followed_builder(m.group(2), rest, text):
                continue
            why = "kept"
        else:
            continue
        if m.group(4) == "default" and why == "changed":
            # A `BUILT` line may say the default was built, not the answer (760).
            if m.group(2) in patched and m.group(2) in to_patch:
                continue
            restarts = _restart_answers(folder, ledger) if restarts is None else restarts
            if any(m.group(2) in ids and rounds.get(m.group(2), 0) >= r for r, ids in restarts):
                continue
        else:
            raised = re.search(r"round (\d+)$", source)
            if rounds.get(m.group(2), 0) > (int(raised.group(1)) if raised else 0):
                continue
            if m.group(2) in patched:
                continue
            if _built_after_raise(folder, m.group(2), source, m.group(4), rest.strip()):
                continue
        if why == "changed":
            sent = _sent_answers(folder, ledger) if sent is None else sent
            if m.group(2) in sent:
                continue
        found.append({"id": m.group(2), "source": source, "question": rest.strip(), "why": why})
    return sorted(found, key=lambda d: int(d["id"][1:]))


def _echoes_followed_builder(did: str, question: str, text: str) -> bool:
    """Whether ledger line `did`, its `question` read from ledger `text`, names a builder default
    the build follows, and only such builder lines: a copy of `factory.py`'s
    `echoes_followed_builder()` (649), pinned."""
    lines = {}
    raw = text.splitlines()
    for i, line in enumerate(raw):
        if m := LEDGER_RE.match(line):
            rest, _, settled = m.group(5).partition(SETTLED)
            rest, robot, answer = rest.partition(DECIDED_AUTOPILOT)
            if not robot:
                rest, _, answer = rest.partition(DECIDED)
            by = rest.partition(SUPERSEDED)[2].strip()
            words = answer.strip()
            if v := VERSION_RE.match(words):
                words = v.group(1)
            followed = bool(settled.strip()) or (
                m.group(1) == "x"
                and not by
                and bool(answer)
                and words in (KEPT_ANSWER, CONFIRMED)
                and not overturned_reason(m.group(1), m.group(4), m.group(5), raw[i + 1 :])
            )
            lines[m.group(2)] = (m.group(3), m.group(4), by, followed)
    named = []
    for n in re.findall(r"\bD(\d+)\b", question):
        seen, ident = set(), f"D{n}"
        while ident in lines and lines[ident][2] and ident not in seen:
            seen.add(ident)
            ident = lines[ident][2]
        if ident in lines and ident != did and lines[ident][0].startswith("builder"):
            named.append(lines[ident])
    return bool(named) and all(kind == "default" and followed for _, kind, _, followed in named)


def _built_after_raise(folder: Path, did: str, source: str, kind: str, question: str) -> bool:
    """Whether line `did`, one the builder raised, is built in its own round's report, after the
    line that raised it: a copy of `factory.py`'s `built_after_raise()` (456 R28), pinned."""
    raised = re.fullmatch(r"builder round (\d+)", source)
    try:
        text = (folder / "build" / f"round-{raised.group(1)}.md").read_text(
            encoding="utf-8", errors="replace"
        )
    except (AttributeError, OSError):
        return False
    seen = False
    for line in unfenced_lines(text):
        if not seen and (m := RAISED_RE.match(line)) and m.group(1) == kind:
            first = m.group(3)
            seen = question == first or question.startswith(first + " ")
        elif seen and (b := BUILT_RE.match(line)) and b.group(1) == did:
            return True
    return False


def _done_patches(folder: Path, ledger: Path | None) -> set[int]:
    """The patch rounds `ledger` vouches ended `done`: `factory.py`'s `done_patches()`."""
    found = [PATCH_ASK_RE.match(p.name) for p in (folder / "build").glob("patch-*.ask.md")]
    done = set()
    for k in (int(m.group(1)) for m in found if m):
        name = {key: rel.format(k=k) for key, rel in PATCH_RECORDS.items()}
        if all(_vouched_record(folder, name[r], ledger) is not None for r in ("ask", "done")):
            done.add(k)
    return done


# A patch round's lifecycle (519), declared here once: its states, what moves it from one to the
# next (from, to, the factory command), and the states a landing may take. `None` is no round, as
# both readers of the state, `patch_reading()` and `factory.py`'s `patch_state()`, give it, so it is
# no state of its own. Nothing stores the state: it is worked out from the vouched records on every
# read. Every function that reads it answers for each state in `tests/test_patch_lifecycle.py`'s
# table.
PATCH_LIFECYCLE = {
    "states": ("running", "done", "stopped", "aside"),
    "transitions": (
        (None, "running", "patch"),
        ("done", "running", "patch"),
        ("stopped", "running", "patch"),
        # A landing train's own round, behind the landing's yes (581 R4).
        (None, "running", "train --patch"),
        ("done", "running", "train --patch"),
        ("running", "done", "patch-verdicts --record"),
        ("running", "stopped", "patch-verdicts --record"),
        # A paired upper round whose paths the lower round's share, run again (614 R8).
        ("running", "aside", "train --aside"),
        ("aside", "running", "train --patch"),
        ("aside", "running", "patch"),
    ),
    "lands": (None, "done"),
}
# A landed change's deploy (523), in the same shape. Its record (`sdlc.py`'s `DEPLOY_RECORD`) holds
# `deploying` both while a close runs it and once a close ended before it did, told apart by the
# close's lock, so `running` is a `deploying` entry whose lock is held. `closes` holds the states
# of one change's deploy in which another change may close. `tests/test_deploy_lifecycle.py`.
DEPLOY_LIFECYCLE = {
    "states": ("running", "deploying", "stopped", "waiting"),
    "transitions": (
        (None, "running", "close"),
        (None, "stopped", "close"),  # its lock couldn't be taken
        ("running", None, "close"),
        ("running", "stopped", "close"),
        ("running", "waiting", "close"),
        ("running", "deploying", "close"),  # the close ended before the deploy did
        ("deploying", "running", "close"),  # run again
        ("deploying", None, "deployed"),
        ("stopped", None, "deployed"),
        ("waiting", None, "deployed"),
    ),
    "closes": (None,),
}


def deploy_state(entry: dict | None, held: bool) -> str | None:
    """A landed change's deploy's state, one of `DEPLOY_LIFECYCLE`'s, from its `entry` in the
    deploy record (None with none) and whether a close holds its lock (`held`), both the caller's
    to read. A state this plugin never writes reads as its own word, and an entry that names none
    as `unknown`: neither is ever no deploy."""
    if entry is None:
        return None
    state = str(entry.get("state") or "unknown")
    return "running" if state == "deploying" and held else state


# The landing train (523), as two tables: a train under way can hold a landed change and a live one,
# so one state can't say both. `TRAIN_LIFECYCLE` is the train's own, `running` while a `train --run`
# holds its lock; `begins` holds the states a second one may begin in. `MEMBER_LIFECYCLE` is one
# change's in it; `builds` holds the states a build may start on the change in. How a train ended,
# stopped or done, and whether a branch was put back are no states: no record of the train says so.
# `tests/test_train_lifecycle.py`.
TRAIN_LIFECYCLE = {
    "states": ("under way", "running"),
    "transitions": (
        (None, "under way", "train --begin"),
        ("under way", "running", "train --run"),
        ("running", "under way", "train --run"),  # it stopped
        ("running", "under way", "train --cancel"),
        ("running", None, "train --run"),  # nothing was left
        ("under way", None, "train --stop"),
        ("under way", None, "train"),  # nothing was left
    ),
    "begins": (None,),
}
MEMBER_LIFECYCLE = {
    "states": ("live", "proposed", "landed", "ejected"),
    "transitions": (
        (None, "live", "train --begin"),
        (None, "ejected", "train --begin"),  # it couldn't be brought up to date
        (None, "live", "train"),  # the marshal added it, ready since the train began (604)
        ("live", None, "train"),  # added, then refused before its commit (604)
        ("live", "landed", "land --close"),
        ("live", "proposed", "land --close"),  # its pull request opened (555)
        ("proposed", "landed", "land --close"),  # GitHub merged it, and close finished it
        # A named check red on its open pull request (708 R8): back in line, `reproposes` kept.
        ("proposed", "live", "land --close"),
        ("live", "ejected", "train --eject"),
        ("live", None, "train --stop"),
        ("proposed", None, "train --stop"),  # left proposed, for /sdlc:close
        ("landed", None, "train --stop"),
        ("ejected", None, "train --stop"),
        ("landed", None, "train"),  # the train ended
        ("ejected", None, "train"),
    ),
    "builds": (None, "landed", "ejected"),
}


def train_state(train: dict | None, held: bool) -> str | None:
    """The landing train's state, one of `TRAIN_LIFECYCLE`'s, from its state file as
    `read_train()` gives it (None with none, or one that won't read) and whether a `train --run`
    holds the run lock (`held`), both the caller's to read."""
    if train is None:
        return None
    return "running" if held else "under way"


def member_state(train: dict | None, name: str) -> str | None:
    """Change `name`'s state in `train`, as `read_train()` gives it, one of `MEMBER_LIFECYCLE`'s:
    None with no train, or one that doesn't name it. `proposed` is one whose pull request is open
    and not yet finished (555 R18): a `proposed` record and no `landed`."""
    mine = (train or {}).get("changes", {}).get(name)
    if mine is None:
        return None
    if mine.get("landed"):
        return "landed"
    return "ejected" if mine.get("ejected") else "proposed" if mine.get("proposed") else "live"


# A change's stage (523), its intent's `stage:` line, which is the state: no function gives it. The
# states are in the order a change goes through them, `spike` aside, which is entered from any open
# stage and left to any (nothing records which it came from, so the table can't say `back`). `by
# hand` is a person's, or a skill's, edit of the line. A hand-built change ships from whatever
# stage its line says, since nothing moves that line between `plan` and `shipped`. `stays` is each
# stage a command may run in without moving it. The guards, each read where its step is taken:
# `starts` (a build) and `holds` by tier and stage, `patches` (a patch round), `prechecks`, `lands`
# and `closes`; `owes_spec` and `owes_plan` are the stages a Tier 2 owes each file at, and
# `owes_plan_by` the builds that owe the plan (`built_by()`, 597): a factory build's is its
# builder's choice. Where a restart or an upgrade may begin is `starts_from()`.
# `tests/test_stage_lifecycle.py`.
_OPEN = ("plan", "spike", "design", "build", "test", "ship")
STAGE_LIFECYCLE = {
    "states": (*_OPEN, "shipped", "dropped"),
    "transitions": (
        (None, "plan", "new"),
        *(
            (source, to, by)
            for source, to in (
                ("plan", "design"), ("plan", "build"), ("design", "build"), ("build", "test"),
                ("spike", "plan"), ("spike", "design"), ("spike", "build"), ("spike", "test"),
            )
            for by in ("stage", "by hand")
        ),
        ("test", "ship", "by hand"),
        ("spike", "ship", "by hand"),
        *((source, "spike", "by hand") for source in _OPEN if source != "spike"),
        ("build", "plan", "upgrade"),
        ("test", "build", "restart"),
        *((source, "shipped", "ship") for source in _OPEN),
        *((source, "dropped", "drop") for source in (*_OPEN, "shipped")),
        ("shipped", None, "close"),
        ("dropped", None, "close"),
    ),
    "stays": (("plan", "upgrade"),),
    "starts": ((1, "plan"), (1, "build"), (2, "plan"), (2, "design"), (2, "build")),
    "holds": ((1, "plan"), (2, "plan"), (2, "design")),
    "patches": ("test", "shipped"),
    "prechecks": ("build",),
    "owes_spec": ("design", "build", "test", "ship", "shipped"),
    "owes_plan": ("build", "test", "ship", "shipped"),
    "owes_plan_by": ("hand",),
    "lands": ("test", "shipped"),
    "closes": ("shipped", "dropped"),
}  # fmt: skip


def starts_from(table: dict, command: str) -> tuple[str | None, ...]:
    """The states `command` may run in by lifecycle `table`, in its order: each it moves from, and
    each its `stays` says it leaves as it is."""
    moves = {source for source, _, by in table["transitions"] if by == command}
    stays = {state for state, by in table.get("stays", ()) if by == command}
    return tuple(s for s in (None, *table["states"]) if s in moves | stays)


def moves_to(table: dict, source: str | None, command: str) -> tuple[str | None, ...]:
    """The states `command` may move `source` to by lifecycle `table`, in its order."""
    to = {to for at, to, by in table["transitions"] if (at, by) == (source, command)}
    return tuple(s for s in (None, *table["states"]) if s in to)


# A change landing through a pull request (527), in the same shape. Its record is its entry in
# `sdlc.py`'s `PROPOSALS`; `stale` is a proposal another change's landing, a new ship of this one or
# a teammate's commits on its branch (533) left behind. `None` is no pull request yet, so a stopped
# first run is simply run again. `direct` is a direct landing (682): its `Close` built and recorded,
# pushed to the base branch or on its way there, and the local finish not yet run, which a rerun
# does once the remote holds it, or forgets it when it doesn't. `by hand` is a move no command of
# the plugin makes. `refreshes` holds the states close pushes again from, `finishes` the ones it
# tidies up from. `tests/test_proposal_lifecycle.py`.
PROPOSAL_LIFECYCLE = {
    "states": ("proposed", "stale", "merged", "closed", "direct"),
    "transitions": (
        (None, "proposed", "close"),
        (None, "direct", "close"),
        ("direct", None, "close"),
        ("proposed", "stale", "by hand"),  # another landed, this one shipped again, a fixup pushed
        ("stale", "proposed", "close"),
        ("proposed", "merged", "by hand"),  # on GitHub, as each of these four
        ("stale", "merged", "by hand"),
        ("proposed", "closed", "by hand"),
        ("stale", "closed", "by hand"),
        ("closed", "proposed", "by hand"),
        ("merged", None, "close"),
        ("proposed", None, "close"),  # these three of a dropped change
        ("stale", None, "close"),
        ("closed", None, "close"),
    ),
    "refreshes": ("stale",),
    "finishes": ("merged",),
}


def proposal_state(entry: dict | None, answer: str | None, moved: bool) -> str | None:
    """A proposed change's state, one of `PROPOSAL_LIFECYCLE`'s, from its `entry` in the record
    (None with none), the tracker's `answer` for its pull request (`open`, `merged`, `closed`, or
    anything else for one not read now, when the record's last reading stands), and whether the
    base, the change, a teammate's commits to fold or an unfinished push `moved` it on from what was
    proposed. An answer that couldn't be read never makes a change merged or closed. An entry
    holding `direct` is a direct landing, whatever else it holds (682). Pure: the caller reads all
    three."""
    if entry and entry.get("direct"):
        return "direct"
    if not entry or entry.get("number") is None:
        return None
    if answer not in ("open", "merged", "closed"):
        answer = (entry.get("seen") or {}).get("state")
    if answer in ("merged", "closed"):
        return answer
    return "stale" if moved else "proposed"


# A release landing through a pull request (534), in the same shape. Its record is `sdlc.py`'s
# `RELEASE_RECORD`, one release at a time; `stale` is a base that moved, an unfinished push, or
# another plan than the approved one. `None` is no pull request yet. `begins` holds the states with
# no release in flight, where one is proposed afresh, or made here when the key says so; `refreshes`
# the ones whose commit is made again, `finishes` the ones that are tagged.
# `tests/test_release_lifecycle.py`.
RELEASE_LIFECYCLE = {
    "states": ("proposed", "stale", "merged", "closed"),
    "transitions": (
        (None, "proposed", "release"),
        ("proposed", "stale", "by hand"),  # the base branch moved
        ("proposed", "stale", "release"),  # another version or unit, its commit not pushed yet
        ("stale", "proposed", "release"),
        ("proposed", "merged", "by hand"),  # on GitHub, as each of these five
        ("stale", "merged", "by hand"),
        ("proposed", "closed", "by hand"),
        ("stale", "closed", "by hand"),
        ("closed", "proposed", "by hand"),
        ("merged", None, "release"),
        ("closed", None, "release"),  # begun again, through a new pull request or here
    ),
    "begins": (None, "closed"),
    "refreshes": ("stale",),
    "finishes": ("merged",),
}


def release_state(entry: dict | None, answer: str | None, moved: bool) -> str | None:
    """A proposed release's state, one of `RELEASE_LIFECYCLE`'s, read as `proposal_state()` reads a
    change's: an answer that couldn't be read never makes it merged or closed."""
    return proposal_state(entry, answer, moved)


# A retrospective and a setup refresh landing through a pull request (554), in the same shape, one
# of each at a time. Their records are `sdlc.py`'s `RECORDS`; `stale` is a base that moved or an
# unfinished push. `None` is no pull request yet. `begins` holds the states with none in flight,
# where one is proposed, or made here when the key says so; `refreshes` the ones whose commit is
# made again on the newer base, `finishes` the ones a merge is brought in from.
# `tests/test_record_lifecycle.py`.
RETRO_RECORD_LIFECYCLE = {
    "states": ("proposed", "stale", "merged", "closed"),
    "transitions": (
        (None, "proposed", "retro-commit"),
        ("proposed", "stale", "by hand"),  # the base branch moved
        ("stale", "proposed", "retro-commit"),
        ("proposed", "merged", "by hand"),  # on GitHub, as each of these five
        ("stale", "merged", "by hand"),
        ("proposed", "closed", "by hand"),
        ("stale", "closed", "by hand"),
        ("closed", "proposed", "by hand"),
        ("merged", None, "retro-commit"),
        ("closed", None, "retro-commit"),  # begun again, through a new pull request or here
    ),
    "begins": (None, "closed"),
    "refreshes": ("stale",),
    "finishes": ("merged",),
}
SETUP_RECORD_LIFECYCLE = {
    "states": ("proposed", "stale", "merged", "closed"),
    "transitions": (
        (None, "proposed", "setup-commit"),
        ("proposed", "stale", "by hand"),
        ("stale", "proposed", "setup-commit"),
        ("proposed", "merged", "by hand"),
        ("stale", "merged", "by hand"),
        ("proposed", "closed", "by hand"),
        ("stale", "closed", "by hand"),
        ("closed", "proposed", "by hand"),
        ("merged", None, "setup-commit"),
        ("closed", None, "setup-commit"),
    ),
    "begins": (None, "closed"),
    "refreshes": ("stale",),
    "finishes": ("merged",),
}
# A register moved to GitHub issues through a pull request (589): the same, `register` moving it.
REGISTER_RECORD_LIFECYCLE = {
    "states": ("proposed", "stale", "merged", "closed"),
    "transitions": (
        (None, "proposed", "register"),
        ("proposed", "stale", "by hand"),
        ("stale", "proposed", "register"),
        ("proposed", "merged", "by hand"),
        ("stale", "merged", "by hand"),
        ("proposed", "closed", "by hand"),
        ("stale", "closed", "by hand"),
        ("closed", "proposed", "by hand"),
        ("merged", None, "register"),
        ("closed", None, "register"),
    ),
    "begins": (None, "closed"),
    "refreshes": ("stale",),
    "finishes": ("merged",),
}
RECORD_LIFECYCLES = {
    "retro": RETRO_RECORD_LIFECYCLE,
    "setup": SETUP_RECORD_LIFECYCLE,
    "register": REGISTER_RECORD_LIFECYCLE,
}


def record_state(entry: dict | None, answer: str | None, moved: bool) -> str | None:
    """The state of a retrospective, a setup refresh or a register move in flight, one of
    `RECORD_LIFECYCLES`', read
    as `proposal_state()` reads a change's: an answer that couldn't be read never makes it merged
    or closed."""
    return proposal_state(entry, answer, moved)


def patch_reading(folder: Path, ledger: Path | None = None) -> dict | None:
    """The newest patch round whose ask record `ledger` vouches for, `{round, state, why}`: a copy
    of `factory.py`'s `patch_state()`, pinned; None with none, or with no ledger (456 R4)."""
    for k in reversed(_patch_asked(folder)):
        name = {key: rel.format(k=k) for key, rel in PATCH_RECORDS.items()}
        if _vouched_record(folder, name["ask"], ledger) is None:
            continue
        return {"round": k, **_patch_end(folder, name, ledger)}
    return None


def round_amended(folder: Path, k: int, ledger: Path | None = None) -> bool:
    """Whether patch round `k`'s `build/patch-<k>.amended` is vouched in `ledger`: the round is in
    the change's landing commit, as `patch_round.py`'s `patch_amended()` reads it, less its check
    of the commit (846 R3). False with no ledger. A file read alone: no git."""
    return _vouched_record(folder, PATCH_RECORDS["amended"].format(k=k), ledger) is not None


def _patch_asked(folder: Path) -> list[int]:
    """Every patch round an ask record names, in order, vouched or not."""
    found = [PATCH_ASK_RE.match(p.name) for p in (folder / "build").glob("patch-*.ask.md")]
    return sorted(int(m.group(1)) for m in found if m)


def _patch_end(folder: Path, name: dict[str, str], ledger: Path | None) -> dict:
    """How a patch round whose records are `name` stands, `{state, why}`: `done` with a vouched
    done record, `stopped` with a vouched stop record (its `WHY:`), `aside` with a vouched aside
    record (its `WHY:`, 614 R8), else `running`."""
    if _vouched_record(folder, name["done"], ledger) is not None:
        return {"state": "done", "why": None}
    for record, state in (("stop", "stopped"), ("aside", "aside")):
        text = _vouched_record(folder, name[record], ledger)
        if text is not None:
            why = next(
                (m.group(1) for x in text.splitlines() if (m := PATCH_WHY_RE.match(x))), None
            )
            return {"state": state, "why": why or "no WHY: line"}
    return {"state": "running", "why": None}


def patch_ask_builds(text: str) -> dict | None:
    """What an ask record's round builds, by id alone (516 R11), `{answers, directions, kept}`,
    `kept` each `<round> <role>` (`land-1 code`), never its words; None when a line of it won't
    read or it holds other than exactly one `BASE-TREE:` line, as `factory.py`'s
    `read_patch_ask()` reads it (pinned)."""
    out: dict = {"answers": [], "directions": [], "kept": []}
    bases = 0
    for line in filter(None, text.splitlines()):
        if m := PATCH_ANSWER_RE.match(line):
            out["answers"].append(m.group(1))
        elif m := PATCH_KEPT_RE.match(line):
            out["kept"].append(f"{m.group(1)} {m.group(2)}")
        elif m := PATCH_DIRECTION_RE.match(line):
            out["directions"].append(m.group(1))
        elif PATCH_BASE_RE.match(line):
            bases += 1
        elif not any(r.match(line) for r in TRAIN_ASK_RES):
            return None
    return out if bases == 1 else None


# The ask record's lines besides what it builds (`PATCH_UNTRACKED_RE`'s, and a train round's, 581).
TRAIN_ASK_RES = (
    PATCH_UNTRACKED_RE, PATCH_OPENED_RE, PATCH_CAUSE_RE, PATCH_GATE_RE, PATCH_TERMS_RE,
    PATCH_PAIRED_RE,
)  # fmt: skip


def patch_opener(text: str) -> dict:
    """Who opened a patch round, from its ask record's text (581 R5): `{"by": "train", "train":
    <began>}` for a round whose `OPENED-BY: train <began>` line a landing train wrote, else
    `{"by": "person"}`, the person's yes to the build skill's question."""
    for line in text.splitlines():
        if m := PATCH_OPENED_RE.match(line):
            return {"by": "train", "train": m.group(1)}
    return {"by": "person"}


def patch_ask_gate(text: str) -> dict | None:
    """The red landing gate an ask record's round was opened for, `{file, attempt}`, its
    `PATCH_GATE_RE` line as `factory.py`'s `read_patch_ask()` reads it (pinned); None with none."""
    for line in text.splitlines():
        if m := PATCH_GATE_RE.match(line):
            return {"file": m.group(1), "attempt": int(m.group(2))}
    return None


def _own_land_gate(folder: Path, ask: str) -> dict | None:
    """Which of change `folder`'s own landing gates its ask record's round answers (849 R6),
    `{round, attempt}`, only for a `GATE:` line naming `<change>/build/land-<n>.gate.md` of this
    change: another change's red is the stack's, never matched."""
    gate = patch_ask_gate(ask)
    own = rf"{re.escape(folder.name)}/build/land-(\d+)\.gate\.md"
    m = gate and re.fullmatch(own, gate["file"])
    return {"round": int(m.group(1)), "attempt": gate["attempt"]} if m else None


def patch_round_rows(
    folder: Path, ledger: Path | None, unrun: dict[str, str] | None = None
) -> list[dict]:
    """Each patch round whose ask record `ledger` vouches for, in order, as a card's row (516
    R11): its records read as `_round()` reads a build or landing round's (`build/patch-<k>.md`,
    its vouched gate, `reviews/patch-<k>/`), its `state` and `why` by `patch_reading()`'s rule
    (`_patch_end()`), `builds`, the ids its ask record names (`patch_ask_builds()`), and
    `answers`, the landing gate of this change it was opened for (`_own_land_gate()`, 849 R6),
    None for an ask record that won't read. No row for an unvouched ask record, and none with no
    ledger."""
    rows = []
    for k in _patch_asked(folder):
        name = {key: rel.format(k=k) for key, rel in PATCH_RECORDS.items()}
        ask = _vouched_record(folder, name["ask"], ledger)
        if ask is None:
            continue
        row = _round(folder, "patch", k, unrun or {}, [], ledger)
        builds = patch_ask_builds(ask)
        answers = _own_land_gate(folder, ask) if builds is not None else None
        rows.append({**row, **_patch_end(folder, name, ledger), "builds": builds,
                     "answers": answers})  # fmt: skip
    return rows


def _land_answered(folder: Path, n: int, rows: list[dict], ledger: Path | None) -> int | None:
    """The newest done patch round of `rows` whose `answers` names landing round `n`'s vouched
    gate at its last attempt (849 R6), by its number; None with none. No pass is read from
    `LAND_TIMES`, which nothing vouches for."""
    text = _vouched_record(folder, f"build/land-{n}.gate.md", ledger)
    last = len(read_gate_attempts(text)) if text is not None else 0
    done = [r["round"] for r in rows if r["state"] == "done"
            and r["answers"] == {"round": n, "attempt": last}]  # fmt: skip
    return max(done) if last and done else None


def indented_run(lines: list[str]) -> list[str]:
    """The indented lines `lines` starts with, the lines straight under a ledger line."""
    run = []
    for line in lines:
        if not line[:1].isspace() or not line.strip():
            break
        run.append(line)
    return run


def last_indented(lines: list[str]) -> str | None:
    """The last of the indented lines `lines` starts with (`indented_run()`); None with none."""
    run = indented_run(lines)
    return run[-1] if run else None


def overturned_reason(box: str, kind: str, text: str, under: list[str]) -> str | None:
    """The approver's reason a settled call the person overturned keeps (693 R13): the last
    indented line of `under`, the lines straight after a ledger line, when it is
    `OVERTURNED_RE`'s and the line is a ticked default the person decided (`DECIDED`, never
    autopilot's, superseded or settled). None for any other line, whose stray mark is ignored."""
    if box != "x" or kind != "default" or DECIDED not in text or DECIDED_AUTOPILOT in text:
        return None
    if SETTLED in text or SUPERSEDED in text:
        return None
    m = OVERTURNED_RE.match(last_indented(under) or "")
    return m.group(1) if m else None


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


def open_ledger(folder: Path) -> dict:
    """The ledger's lines still open, as ship reads them (254): `assumed`, each unticked default
    as `{"id", "by", "text", "options", "why", "line"}` (`sub_lines()`, `line` from 1), `blocking`,
    each unticked blocking line as `{"id", "by", "text", "line"}`, and `problems`: `GARBLED_LEDGER`
    for an open box that won't read, a line for each open blocking line (ship's yes can't answer
    one), or a file that won't read. A look or finding line is never listed, open or not, nor is
    any ticked line: superseded, settled, decided or autopilot's, nor a reconsider line a restart
    made history (465 R9). Empty with no ledger. Never raises."""
    found: dict = {"assumed": [], "blocking": [], "problems": []}
    path = folder / LEDGER_FILE
    # Strict, not `_text_or_empty()`: ship's yes ticks defaults in this file, so a byte that
    # won't decode is a problem it shows, never a line it reads past.
    try:
        lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    except (OSError, UnicodeDecodeError) as e:
        found["problems"].append(f"{LEDGER_FILE}: {e}")
        return found
    garbled = False
    for i, line in enumerate(lines):
        m = LEDGER_RE.match(line)
        garbled = garbled or not m and line.startswith(OPEN_BOX)
        if not m or m.group(1) != " " or m.group(4) in ("look", "finding"):
            continue
        if approver_line(m.group(3), m.group(4), m.group(5)) and not any(
            p["id"] == m.group(2) for p in reading(folder)["pending"]
        ):
            continue  # a reconsider line a restart made history (465 R9)
        item = {"id": m.group(2), "by": m.group(3), "text": m.group(5)}
        if m.group(4) == "default":
            options, why = sub_lines(lines[i + 1 :])
            found["assumed"].append(item | {"options": options, "why": why, "line": i + 1})
        else:
            found["blocking"].append(item | {"line": i + 1})
            found["problems"].append(
                f"{m.group(2)} ({m.group(3)}, blocking) is still open at {LEDGER_FILE}:{i + 1}: "
                "ship's yes can't answer it; it needs the person's answer first"
            )
    if garbled:
        found["problems"].append(GARBLED_LEDGER)
    return found


def confirmed_defaults(folder: Path) -> set[str]:
    """The ids of the ledger's defaults ticked exactly as the landing ticks one, `DECIDED +
    CONFIRMED` (254 R8): what a rerun of ship's `--confirmed` may name again. Never raises."""
    try:
        text = _text_or_empty(folder / LEDGER_FILE)
    except OSError:
        return set()
    return {
        m.group(2)
        for m in map(LEDGER_RE.match, text.splitlines())
        if m and m.group(1) == "x" and m.group(4) == "default"
        and m.group(5).partition(DECIDED)[2] == CONFIRMED
    }  # fmt: skip


def read_unrun(text: str) -> dict[str, str]:
    """`UNRUN`'s text as `{reply path from the folder: why}`."""
    found = {}
    for line in text.splitlines():
        rel, sep, why = line.partition(": ")
        if sep:
            found[rel] = why
    return found


def ever_vouched_in(ledger: Path, change: str, record: str) -> bool:
    """Whether `ledger` ever vouched for a version of `record` in change folder `change`: a
    script's line naming both, never a person's-write row (`from`), as `factory.py`'s
    `ever_vouched()` reads it. A missing or unreadable ledger vouches nothing."""
    try:
        lines = ledger.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError):
        return False
    for line in lines:
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if (
            isinstance(row, dict) and row.get("change") == change
            and row.get("record") == record and "from" not in row
        ):  # fmt: skip
            return True
    return False


def _unrun(folder: Path, ledger: Path | None, problems: list[str]) -> dict[str, str]:
    """The replies change `folder`'s `UNRUN` note lists (`read_unrun()`), with the problem
    `verdicts` gives added to `problems` (421): `UNRUN_CHANGED` for a note the records ledger at
    `ledger` once vouched for that is now edited or gone, `UNRUN_FORGED` for one it never did.
    With no ledger to ask, the note is read as it stands: its replies are never shown as a
    verdict."""
    path = folder / UNRUN
    rel = UNRUN.as_posix()
    if not path.is_file():
        if ledger is not None and ever_vouched_in(ledger, folder.name, rel):
            problems.append(UNRUN_CHANGED)
        return {}
    try:
        text = _text_or_empty(path)
    except OSError:
        text = ""
    if ledger is not None and not vouched_in(ledger, folder.name, rel, text):
        ever = ever_vouched_in(ledger, folder.name, rel)
        problems.append(UNRUN_CHANGED if ever else UNRUN_FORGED)
    return read_unrun(text)


def card_reading(folder: Path, problems: list[str], ledger: Path | None = None) -> dict:
    """What a factory run left, as a board card shows it: its rounds, its landing rounds, each
    with the done patch round that `answered` its red gate (`_land_answered()`, 849 R6), its
    patch rounds' rows (`patch_round_rows()`, 516), the approver's decision, the ledger, the
    cost, the last acceptance run's verdict and whether its spec is under way (`specifying()`),
    each file that won't parse a line added to `problems`. A reply the
    `UNRUN` note lists shows its verdict as `UNRUN`, never the one it wrote, since `verdicts`
    never counts it (421); `ledger`, the records ledger's path, vouches for the note."""
    unrun = _unrun(folder, ledger, problems)
    base = folder / "reviews"
    dirs = [p for p in base.glob("round-*") if p.is_dir() and p.name[6:].isdigit()]
    rounds = [
        _round(folder, "round", int(p.name[6:]), unrun, problems, ledger)
        for p in sorted(dirs, key=lambda p: int(p.name[6:]))
    ]
    # The landing's rounds (455 R19), from its review folders and its gate records alike; a
    # landing reply that won't read is its own track's to say, never a problem here.
    landed = {int(p.name[5:]) for p in base.glob("land-*") if p.is_dir() and p.name[5:].isdigit()}
    landed |= {
        int(m.group(1))
        for p in (folder / "build").glob("land-*.gate.md")
        if (m := re.match(r"^land-(\d+)\.gate\.md$", p.name))
    }
    patch_rows = patch_round_rows(folder, ledger, unrun)
    land_rounds = [
        {**_round(folder, "land", n, unrun, [], ledger),
         "answered": _land_answered(folder, n, patch_rows, ledger)}
        for n in sorted(landed)
    ]  # fmt: skip
    built = sorted(
        int(p.stem[6:]) for p in (folder / "build").glob("round-*.md") if p.stem[6:].isdigit()
    )
    decision = None
    path = folder / DECISION_FILE
    if path.is_file() and (text := _card_text(folder, path, problems)) is not None:
        lines = text.splitlines()
        answer = opening(lines, DECISION_RE)
        m = answer[1] if answer else None
        decision = m.group(1) if m else None
        if not m:
            problems.append(NO_DECISION)
    pending, assumed, ledger_lines, garbled = [], [], 0, False
    ledger_text = _card_text(folder, folder / LEDGER_FILE, problems, missing="") or ""
    for line in ledger_text.splitlines():
        m = LEDGER_RE.match(line)
        garbled = garbled or not m and line.startswith(OPEN_BOX)
        # A look line, or the reconsider line (465 R9), is the approver's reason, read with the
        # decision (`reading()`, which gives the reconsider line while current); a finding asks
        # nothing (378 R7), and `reading()` gives it.
        if m and (m.group(4) == "finding" or approver_line(m.group(3), m.group(4), m.group(5))):
            continue
        ledger_lines += bool(m) and SETTLED not in line
        if m and m.group(1) == " ":
            item = {"id": m.group(2), "by": m.group(3), "text": m.group(5)}
            (pending if m.group(4) == "blocking" else assumed).append(item)
    if garbled:
        problems.append(GARBLED_LEDGER)
    # The approver's `gate` and `look` reasons, the look lines still open and whether it still
    # asks to reconsider the approach, as `status` reads them: `reading()` itself, so the card
    # and `status` can't say two things.
    read = reading(folder, ledger)
    # The current reconsider line, as `reading()` gives it: pending while open, a decision line.
    asked = [p for p in read["pending"] if approver_line(p["by"], "blocking", p["text"])]
    ledger_lines += sum(r["kind"] == "reconsider" and r["filed"] for r in read["reasons"])
    return {
        "rounds": rounds, "built": built, "decision": decision, "pending": pending + asked,
        "assumed": assumed, "cost": cost(folder), "reconsider": read["reconsider"],
        "restart": read["restart"], "shown": read["shown"],
        "ledger_lines": ledger_lines, "reasons": read["reasons"], "refs": read["refs"],
        "looks": read["looks"],
        "accept": accept_verdict(folder), "specifying": read["specifying"],
        "findings": read["findings"], "land_rounds": land_rounds,
        "unbuilt": read["unbuilt"], "patch": read["patch"],
        "patch_rounds": patch_rows,
    }  # fmt: skip


def empty_card_reading() -> dict:
    """`card_reading()`'s shape with nothing read, for a card whose reading raised (`board.py`'s
    `_entry()`), so the rest of the card still shows."""
    return {
        "rounds": [], "built": [], "decision": None, "pending": [], "assumed": [], "cost": None,
        "reconsider": False, "restart": False, "shown": [], "ledger_lines": 0, "reasons": [],
        "refs": [], "looks": [], "accept": None, "specifying": False, "findings": [],
        "land_rounds": [], "unbuilt": [], "patch": None, "patch_rounds": [],
    }  # fmt: skip


def _card_text(
    folder: Path, path: Path, problems: list[str], missing: str | None = ""
) -> str | None:
    """`path`'s text for a card, or None when it won't open (unreadable, a folder in its place, a
    link to nothing), a line naming it relative to `folder` added to `problems`; `missing` when
    there is nothing at `path` at all."""
    if not path.exists() and not path.is_symlink():
        return missing
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError as e:
        problems.append(f"{path.relative_to(folder).as_posix()} couldn't be read: {e.strerror}")
        return None


def _round(
    folder: Path, kind: str, n: int, unrun: dict[str, str], problems: list[str],
    ledger: Path | None,
) -> dict:  # fmt: skip
    """One review round of `kind` (`round`, or a landing's `land`), as a card shows it: each
    reply's verdict and its changes (`UNRUN` for one the `UNRUN` note lists, one with no verdict
    a line added to `problems`), the arbiter's kept and dropped counts, whether its builder
    reported (`build/<kind>-<n>.md`), and its gate (`round_gate()`)."""
    path = folder / "reviews" / f"{kind}-{n}"
    reviews = {}
    for file in sorted(path.glob("*.md")):
        if file.name == VERIFIED:
            continue
        if f"reviews/{path.name}/{file.name}" in unrun:
            reviews[file.stem] = {"verdict": "UNRUN", "changes": 0}
            continue
        text = _card_text(folder, file, problems)
        if text is None:
            continue
        lines = text.splitlines()
        answer = opening(lines, VERDICT_RE)
        if not answer:
            problems.append(no_verdict(n, file.stem, kind))
            continue
        at, m = answer
        changes = sum(1 for line in lines[at + 1 :] if CHANGE_RE.match(line))
        reviews[file.stem] = {"verdict": m.group(1), "changes": changes}
    verified = None
    text = _card_text(folder, path / VERIFIED, problems, missing=None)
    if text is not None:
        lines = text.splitlines()
        verified = {
            "kept": sum(1 for line in lines if KEPT_RE.match(line)),
            "dropped": sum(1 for line in lines if DROPPED_RE.match(line)),
        }
    built = (folder / "build" / f"{kind}-{n}.md").is_file()
    gate = gate_of(folder, kind, n, ledger)
    return {"round": n, "built": built, "reviews": reviews, "verified": verified, "gate": gate}


def gate_of(folder: Path, kind: str, n: int, ledger: Path | None) -> str | None:
    """`round_gate()` of round `n` of `kind` (`round`, or a landing's `land`), its record
    `build/<kind>-<n>.gate.md`."""
    return round_gate(folder, f"build/{kind}-{n}.gate.md", ledger)


def round_gate(folder: Path, rel: str, ledger: Path | None) -> str | None:
    """The last verdict of the gate record at `rel` in `folder` (455 R19), as `file_notes()` reads
    it, only while the records ledger at `ledger` vouches for it: None with no record, no ledger,
    an unvouched record or no verdict, so an unvouched gate never reads green."""
    try:
        text = (folder / rel).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    if ledger is None or not vouched_in(ledger, folder.name, rel, text):
        return None
    verdicts = [a["verdict"] for a in read_gate_attempts(text)]
    return verdicts[-1] if verdicts else None


def accept_verdict(folder: Path) -> str | None:
    """The verdict of the last attempt in the landing's acceptance record (`LAND_ACCEPT`), `PASS`
    or `FAIL`; None before one ran, or when its last attempt has no verdict line."""
    try:
        attempts = gate_attempts(folder / LAND_ACCEPT)
    except OSError:
        return None
    return attempts[-1]["verdict"] if attempts else None


def reviewed(folder: Path, n: int) -> int:
    """How many replies in `reviews/round-<n>/` hold a verdict `opening()` reads, `verified.md`
    aside."""
    count = 0
    for file in (folder / "reviews" / f"round-{n}").glob("*.md"):
        if file.name == VERIFIED:
            continue
        lines = file.read_text(encoding="utf-8", errors="replace").splitlines()
        count += opening(lines, VERDICT_RE) is not None
    return count


# ---------------------------------------------------------------- the code-review trial (769)
#
# A temporary trial, the factory's `trial.py`: its three files under `runs/`, so no `round-*.md`
# reader meets them, and the readers of its record and of the arbiter's marks in a trial round.
TRIAL_RECORD = Path("runs") / "trial.md"
TRIAL_REPLY = Path("runs") / "trial-reply.md"
TRIAL_DIFF = Path("runs") / "trial.diff"
TRIAL_LINE_RE = re.compile(r"^(TAKEN|LEFT|IDENTITY|FAILED|UNCOUNTED|FILED|VERSION|HEAD|FINDING)"
                           r"(?::\s*(.*?))?\s*$")  # fmt: skip
TRIAL_SECURITY = "[security] "
# The arbiter's mark after a trial round's `code` id (769 R12).
TRIAL_MARKS = ("important", "minor", "false", "spec")
TRIAL_MARK_RE = re.compile(r"^(important|minor|false|spec|same (C\d+))\s*:")


def read_trial(text: str) -> dict | None:
    """A trial record's fields (769 R3, R9, R10): `taken`, the identity it was taken under, or
    `left`, why it was left out, with `identity`; the `failed` attempts' whys, `uncounted` (its why,
    `""` with none) once it was left after them, or `filed`, with the `version` of `claude`, the
    round's `head` and the `findings`, each `{"text", "security"}`; and `settled`, once nothing is
    owed. None for a record whose first line is neither `TAKEN:` nor `LEFT:`."""
    out: dict = {"taken": None, "left": None, "identity": None, "failed": [], "uncounted": None,
                 "filed": False, "version": None, "head": None, "findings": []}  # fmt: skip
    lines = [line for line in text.splitlines() if line.strip()]
    for i, line in enumerate(lines):
        m = TRIAL_LINE_RE.match(line)
        if not m:
            continue
        key, value = m.group(1), (m.group(2) or "").strip()
        if i == 0 and key not in ("TAKEN", "LEFT"):
            return None
        if key == "TAKEN":
            out["taken"] = out["identity"] = value
        elif key == "LEFT":
            out["left"] = value
        elif key == "IDENTITY":
            out["identity"] = value
        elif key == "FAILED":
            out["failed"].append(value)
        elif key == "UNCOUNTED":
            out["uncounted"] = value
        elif key == "FILED":
            out["filed"] = True
        elif key in ("VERSION", "HEAD"):
            out[key.lower()] = value or None
        else:
            security = value.startswith(TRIAL_SECURITY)
            said = value[len(TRIAL_SECURITY) :] if security else value
            out["findings"].append({"text": said, "security": security})
    if not lines or not (out["taken"] or out["left"]):
        return None
    out["settled"] = bool(out["left"] or out["filed"] or out["uncounted"] is not None)
    return out


def trial_marks(text: str) -> dict[str, dict]:
    """The arbiter's marks on a trial round's `code` answers in `verified.md`'s `text` (769 R12),
    by id: `{"kept", "mark", "same"}`, `mark` one of `TRIAL_MARKS`, `same` for a join (`same` then
    the `C<k>` it names), or None for no mark read. The first answer of an id is its mark; a line
    of another role, or one with no id, is no mark."""
    out: dict[str, dict] = {}
    for line in text.splitlines():
        kept = KEPT_RE.match(line)
        m = kept or DROPPED_RE.match(line)
        if not m or m.group(1) != "code":
            continue
        ident = re.match(r"^C(\d+):\s*(.*)$", m.group(2))
        if not ident or f"C{ident.group(1)}" in out:
            continue
        mark = TRIAL_MARK_RE.match(ident.group(2))
        said = None if not mark else "same" if mark.group(2) else mark.group(1)
        out[f"C{ident.group(1)}"] = {"kept": bool(kept), "mark": said,
                                     "same": mark.group(2) if mark else None}  # fmt: skip
    return out


# ---------------------------------------------------------------- the board's run and file notes
#
# What the board's card and drawer show of a run beyond its rounds (450): when the run started
# and ended, and a note for each file of its folder, each read by the module's own parsers.

# A reply in a review round or a landing round: `reviews/round-<n>/<role>.md` or
# `reviews/land-<n>/<role>.md`, `verified.md` among them.
REPLY_RE = re.compile(r"^reviews/(?:round|land)-\d+/([^/]+\.md)$")
# A gate or acceptance record: `factory.py`'s `gate_path()` and `land_gate_path()`, `HAND_GATE`
# and `LAND_ACCEPT`, pinned by `tests/test_modules.py`.
GATE_RECORD_RE = re.compile(r"^build/(?:(?:round|land)-\d+\.gate|gate|land-accept)\.md$")
# A verdict's tone on the page: a word, never the colour alone.
TONES = {"PASS": "pass", "CHANGES": "changes", "FAIL": "stop", "READY": "pass", "ESCALATE": "stop"}


def gate_record(rel: str) -> bool:
    """Whether `rel`, a path in a change's folder, is a gate or acceptance record."""
    return bool(GATE_RECORD_RE.match(rel))


def run_span(folder: Path, stage: str | None, decided: bool) -> dict | None:
    """A factory run's `{"started", "ended"}`, as stamps, or None with neither source (450 R1).
    `started` is the earliest start among `COSTS`' timed rows (`timed_rows()`), else
    `builder_started()`. `ended` is set only once `decided` at `test` or past it: the latest end of
    an `approver` row that began before the run's first landing step (`land_sinces()`), the mark
    close's lead time takes as `ready`; else None. It reads no clock."""
    rows = timed_rows(_text_or_empty(folder / COSTS))
    started = min(r[0] for r in rows).timestamp() if rows else builder_started(folder)
    if started is None:
        return None
    ended = None
    if decided and stage in ("test", "shipped", "dropped"):
        sinces = land_sinces(_text_or_empty(folder / LAND_TIMES))
        landing = min(sinces) if sinces else None
        done = [r[1] for r in rows if r[2] == "approver" and (landing is None or r[0] < landing)]
        ended = max(done).timestamp() if done else None
    return {"started": started, "ended": ended}


def _reply_note(lines: list[str], rel: str, unrun: dict[str, str]) -> dict:
    """A review reply's note: its verdict word, `CHANGES` with its count, `UNRUN` for one the
    `UNRUN` note lists, or `no verdict`, as `card_reading()` reads each."""
    if rel in unrun:
        return {"note": "UNRUN", "tone": None}
    answer = opening(lines, VERDICT_RE)
    if not answer:
        return {"note": "no verdict", "tone": "stop"}
    at, m = answer
    word = m.group(1)
    if word == "CHANGES":
        word = f"CHANGES {sum(1 for line in lines[at + 1 :] if CHANGE_RE.match(line))}"
    return {"note": word, "tone": TONES[m.group(1)]}


def _file_note(folder: Path, rel: str, unrun: dict[str, str], ledger: Path | None) -> dict | None:
    """One file's note, or None for a file that says nothing the board shows."""
    reply = REPLY_RE.match(rel)
    if not (reply or rel in (DECISION_FILE, LEDGER_FILE) or gate_record(rel)):
        return None
    text = _text_or_empty(folder / rel)
    lines = text.splitlines()
    if reply and reply.group(1) == VERIFIED:
        kept = sum(1 for line in lines if KEPT_RE.match(line))
        dropped = sum(1 for line in lines if DROPPED_RE.match(line))
        return {"note": f"kept {kept} · dropped {dropped}", "tone": None}
    if reply:
        return _reply_note(lines, rel, unrun)
    if rel == DECISION_FILE:
        answer = opening(lines, DECISION_RE)
        if not answer:
            return {"note": "no decision", "tone": "stop"}
        return {"note": answer[1].group(1), "tone": TONES[answer[1].group(1)]}
    if rel == LEDGER_FILE:
        open_lines = sum(1 for m in map(LEDGER_RE.match, lines) if m and m.group(1) == " ")
        return {"note": f"{open_lines} open", "tone": None} if open_lines else None
    if ledger is None or not vouched_in(ledger, folder.name, rel, text):
        return {"note": "unvouched", "tone": "stop"}
    verdicts = [a["verdict"] for a in read_gate_attempts(text)]
    if not verdicts:
        return {"note": "no attempt", "tone": None}
    return {"note": "→".join(v or "no verdict" for v in verdicts), "tone": TONES.get(verdicts[-1])}


def file_notes(folder: Path, files: list[str], ledger: Path | None) -> dict[str, dict]:
    """`{path: {"note", "tone"}}` for each of `files`, paths in change `folder`, that is a run's
    record the board notes (450 R2): a review reply its verdict, `verified.md` its kept and dropped
    counts, `decision.md` its word, `decisions.md` its open lines while any is left, and a gate or
    acceptance record its attempts' verdicts joined by `→` while the records ledger at `ledger`
    vouches for it (`vouched_in()`), else `unvouched`. `tone` is `pass`, `changes`, `stop` or None.
    A file that won't read is `unreadable`. Any other file gets no entry."""
    try:
        unrun = read_unrun(_text_or_empty(folder / UNRUN))
    except OSError:
        unrun = {}
    notes = {}
    for rel in files:
        try:
            note = _file_note(folder, rel, unrun, ledger)
        except OSError:
            note = {"note": "unreadable", "tone": "stop"}
        if note:
            notes[rel] = note
    return notes


def read_step(text: str) -> dict | None:
    """`runs/step.md`'s fields, as `factory.py`'s `read_step()` reads them (a test pins the two),
    or None when it doesn't open with a `STEP:` line."""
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
        "skipped": [{"role": m.group(1), "why": m.group(2)}
                    for m in map(SKIPPED_RE.match, lines) if m],
        "left_out": [{"role": m.group(1), "why": m.group(2)}
                     for m in map(LEFT_OUT_RE.match, lines) if m],
    }  # fmt: skip


def read_land_step(text: str) -> dict | None:
    """`runs/land-step.md`'s fields, as `factory.py`'s `read_land_step()` reads them (a test pins
    the two), or None when it doesn't open with a `STEP:` line."""
    lines = text.splitlines()
    step = STEP_RE.match(lines[0]) if lines else None
    if not step:
        return None

    def field(regex: re.Pattern) -> str | None:
        found = [m.group(1) for m in map(regex.match, lines) if m]
        return found[0] if found else None

    rnd, moves, limit = field(ROUND_RE), field(MOVES_RE), field(LIMIT_RE)
    patched = field(PATCHED_RE)
    train = next((m for m in map(TRAIN_RE.match, lines) if m), None)
    return {
        "step": step.group(1), "round": int(rnd) if rnd else None,
        "moves": int(moves) if moves else None, "limit": int(limit) if limit else None,
        "since": field(SINCE_RE), "after": field(AFTER_RE),
        "problems": [m.group(1) for m in map(PROBLEM_RE.match, lines) if m],
        "train": {"k": int(train.group(1)), "n": int(train.group(2))} if train else None,
        "waits": field(WAITS_RE),
        "left_out": [{"role": m.group(1), "why": m.group(2)}
                     for m in map(LEFT_OUT_RE.match, lines) if m],
        "patched": int(patched) if patched else None,
    }  # fmt: skip


def read_land_times(text: str) -> list[dict]:
    """`runs/land-times.jsonl`'s rows, as `factory.py`'s `read_land_times()` reads them (a test
    pins the two over a shared table): each `{"step", "round", "seconds"}`, a row that won't read
    passed over."""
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


def parse_costs(data: bytes) -> dict:
    """`runs/costs.jsonl` held as `data`, parsed: its `rows` (each a dict naming its `session`, in
    order), the `usd` of each session's last reported total, split `by_role` and `by_model`, the
    `runs` and the `unknown` lines, one that won't parse or decode or a session with no total.
    The one parser of its totals: `cost()` and `factory.py`'s `costs_of()` each build on it (752).
    Each line is parsed by `json.loads()` from bytes, so a byte that won't decode is a
    `ValueError`, counted unknown like a line that won't parse (401)."""
    rows: list[dict] = []
    unknown = 0
    for line in data.splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            row = None
        if not isinstance(row, dict) or not isinstance(row.get("session"), str):
            unknown += 1 if line.strip() else 0
            continue
        rows.append(row)
    last = session_lasts(rows)
    usd, by_role, by_model = 0.0, {}, {}
    for row in last.values():
        value = row.get("cost_usd")
        if not isinstance(value, int | float):
            unknown += 1
            continue
        usd += value
        for split, key in ((by_role, "role"), (by_model, "model")):
            name = str(row.get(key) or "unknown")
            split[name] = round(split.get(name, 0.0) + value, 4)
    return {
        "rows": rows, "usd": round(usd, 4), "by_role": by_role, "by_model": by_model,
        "runs": len(rows), "unknown": unknown,
    }  # fmt: skip


def session_lasts(rows: list[dict]) -> dict[str, dict]:
    """`parse_costs()`'s `rows` by session, in order, each its last line reporting a total, else
    its first: the line whose `cost_usd` is the session's total."""
    last: dict[str, dict] = {}
    for row in rows:
        if isinstance(row.get("cost_usd"), int | float) or row["session"] not in last:
            last[row["session"]] = row
    return last


def cost(folder: Path) -> dict | None:
    """What the run's agents cost, from `runs/costs.jsonl` (`parse_costs()`), plus their time: None
    without the file."""
    path = folder / COSTS
    if not path.is_file():
        return None
    out = parse_costs(path.read_bytes())
    rows = out.pop("rows")
    out["duration_ms"] = sum(
        r["duration_ms"] for r in rows if isinstance(r.get("duration_ms"), int)
    )
    return out


# ---------------------------------------------------------------- a run's files in history
#
# Close's measure step reads them on the change's branch, through the caller's `show` and
# `listing` (see the docstring); the board's typical times read the gate files at a `Close`
# commit's parent with its own walk.


def run_counts(show, listing) -> dict | None:
    """What the factory left in the change's commit, as counts: review rounds, each reviewer's
    `CHANGES` verdicts, change requests and requests the arbiter dropped (`dropped`, from each
    round's `verified.md`), the approver's decision, the ledger's blocking and default decisions,
    the defaults still open and those the approver settled, and the script gate's red attempts
    (`gate_fail`, only when a gate file exists). `defaults_settled` counts a settled call the
    person overturned too (693), as the approver did settle it. None for a change built by hand
    (no `decision.md`)."""
    decision = show(DECISION_FILE)
    if decision is None:
        return None
    answer = opening(decision.splitlines(), DECISION_RE)
    m = answer[1] if answer else None
    listed = listing("reviews") or ""
    rounds: set[str] = set()
    reviews: dict[str, dict] = {}
    for path in listed.splitlines():
        parts = path.split("/")  # reviews, round-N, role.md
        if len(parts) != 3 or not parts[1].startswith("round-") or not parts[2].endswith(".md"):
            continue
        rounds.add(parts[1])
        lines = (show(path) or "").splitlines()
        if parts[2] == VERIFIED:
            # The arbiter's answers, counted on the reviewer whose request it dropped.
            for m in filter(None, map(DROPPED_RE.match, lines)):
                r = reviews.setdefault(m.group(1), {"changes": 0, "requests": 0})
                r["dropped"] = r.get("dropped", 0) + 1
            continue
        answer = opening(lines, VERDICT_RE)
        at, verdict = answer if answer else (0, None)
        r = reviews.setdefault(parts[2].removesuffix(".md"), {"changes": 0, "requests": 0})
        r["changes"] += int(bool(verdict) and verdict.group(1) == "CHANGES")
        r["requests"] += sum(1 for line in lines[at + 1 :] if CHANGE_RE.match(line))
    if any(p.endswith(f"/{VERIFIED}") for p in listed.splitlines()):
        # A run with an arbiter says `dropped` for every reviewer, 0 included; one from before
        # it says nothing, so its trailer reads as unknown there, never as nothing dropped.
        for r in reviews.values():
            r.setdefault("dropped", 0)
    ledger = show(LEDGER_FILE) or ""
    entries = [e for e in map(LEDGER_RE.match, ledger.splitlines()) if e]
    defaults = [e for e in entries if e.group(4) == "default"]
    # A settled call the person overturned was settled all the same (693): it still counts.
    turned = sum(v == "overturned" for v in ledger_settled_marks(ledger.splitlines()).values())
    found = {
        "rounds": len(rounds),
        "reviews": reviews,
        "decision": m.group(1) if m else None,
        "blocking": sum(1 for e in entries if e.group(4) == "blocking"),
        "defaults": len(defaults),
        "defaults_open": sum(1 for e in defaults if e.group(1) == " "),
        "defaults_settled": sum(1 for e in defaults if SETTLED in e.group(5)) + turned,
    }
    # The script gate's red attempts, known only for a run that had the gate: one from before it,
    # or with no gate configured, says nothing, never 0.
    built = listing("build") or ""
    gates = [p for p in built.splitlines() if p.endswith(".gate.md")]
    if gates:
        found["gate_fail"] = sum(
            1 for p in gates for line in (show(p) or "").splitlines() if GATE_FAIL_RE.match(line)
        )
    return found


def autonomy_counts(show, listing) -> dict | None:
    """How often the run needed the person, from what it left in the change's commit: the
    escalations (the current decision and each restart's archive, `ARCHIVE_RE`), each ledger line
    by its mark, and the mends (`MENDED`), a build's apart from a landing's; and those mends by
    `causes`, each under every cause its `MEND_CAUSES` line names (`unknown` with none, as a record
    from before has, `other` for a token no cause is), and by `roles` (`RENAMED` applied). A
    reask counts in neither. `never_ran` (490): those mends whose cause is `never-run`, by
    `roles`, read from `MEND_CAUSES` so a change from before counts too; their refused citations
    in `runs/never-ran.jsonl` by `shapes`, a name not in `NEVER_RAN_SHAPES` as `other`, a line
    that isn't a JSON object skipped, and one whose `mend` is no counted mend (a reask's) left
    out; and `unshaped`, those mends with no line there (`_never_ran()`). A decision file whose
    answer `opening()` can't read is listed in `unread` and never counted. `autopilot_calls`,
    autopilot's calls by whether the person overturned them (`_autopilot_calls()`, 307).
    `asked_roles`, `asked_rounds` and `asked_reasons` split exactly the questions the
    retrospective's `asked` sums (blocking lines answered, defaults kept or changed, looks seen or
    checked) by the role of the source (`RENAMED` applied), its round (`first` or `later`) and the
    line's reason (`ledger_reasons()`, `look` for a look), each `unknown` where the line doesn't
    say (442). `record_findings` (642 R9): the reviewers' `- CHANGE:` lines naming an evidence
    record (`_record_findings()`). `settled_calls` (693 R17), by `ledger_settled_marks()`:
    `shown`, the settled lines a person's landing yes marked plus those overturned, and
    `overturned`, the lines the person overturned in decide, which count in no default's mark and
    in nothing `asked` sums. None for a change built by hand (no `decision.md`). Never raises."""
    decision = show(DECISION_FILE)
    if decision is None:
        return None
    archives = sorted(
        path
        for path in (listing("") or "").splitlines()
        if "/" not in path and ARCHIVE_RE.match(path)
    )
    escalations, unread = 0, []
    for rel, text in [(DECISION_FILE, decision), *((p, show(p)) for p in archives)]:
        answer = opening((text or "").splitlines(), DECISION_RE)
        if answer is None:
            unread.append(rel)
        elif answer[1].group(1) == "ESCALATE":
            escalations += 1
    defaults = dict.fromkeys(
        ("kept", "changed", "confirmed", "settled", "superseded", "open", "autopilot"), 0
    )
    blocking = {"answered": 0, "open": 0, "autopilot": 0}
    looks = dict.fromkeys((*LOOK_ASKED, "open", "autopilot"), 0)
    by_id = {}
    ledger_lines = (show(LEDGER_FILE) or "").splitlines()
    said_reasons = ledger_reasons(ledger_lines)
    marks = ledger_settled_marks(ledger_lines)
    splits: dict[str, dict[str, int]] = {"roles": {}, "rounds": {}, "reasons": {}}

    def asked(e: re.Match) -> None:
        """Count a question the person answered by its raiser's role, round and reason (442)."""
        m = re.fullmatch(r"(\S+) round (\d+)", e.group(3))
        role = RENAMED.get(m.group(1), m.group(1)) if m else "unknown"
        rnd = "unknown" if not m else "first" if int(m.group(2)) == 1 else "later"
        reason = "look" if e.group(4) == "look" else said_reasons.get(e.group(2), "unknown")
        for split, name in (("roles", role), ("rounds", rnd), ("reasons", reason)):
            splits[split][name] = splits[split].get(name, 0) + 1

    for e in filter(None, map(LEDGER_RE.match, ledger_lines)):
        by_id[e.group(2)] = e
        kind, text = e.group(4), e.group(5)
        if kind == "finding":
            continue  # what an agent told the person (378): no call, so none of these counts
        answer = text.split(DECIDED, 1)[1].strip() if DECIDED in text else ""
        if DECIDED_AUTOPILOT in text and e.group(1) == "x":
            # Autopilot's call, never the person's answer nor an override (216 R23).
            {"default": defaults, "blocking": blocking}.get(kind, looks)["autopilot"] += 1
            continue
        if marks.get(e.group(2)) == "overturned":
            continue  # a settled call overturned (693 R17): in `settled_calls` alone
        if kind == "default":
            # Only a default carries `SUPERSEDED` or `SETTLED`: `factory.py decisions` writes those
            # marks on defaults alone, so a blocking or look line never needs the check.
            mark = (
                "superseded" if SUPERSEDED in text
                else "settled" if SETTLED in text
                else "open" if e.group(1) == " "
                else "confirmed" if answer == CONFIRMED
                else "kept" if answer == KEPT_ANSWER
                else "changed"
            )  # fmt: skip
            defaults[mark] += 1
        elif kind == "blocking":
            mark = "open" if e.group(1) == " " else "answered"
            blocking[mark] += 1
        else:
            mark = look_mark(e.group(1), answer)
            looks[mark] += 1
        # Exactly the marks `asked` sums: blocking answered, defaults kept or changed, and every
        # look mark but `open` (autopilot's left above).
        if mark in ("answered", "kept", "changed", *LOOK_ASKED):
            asked(e)
    mends = {"build": 0, "landing": 0}
    said = {}
    for line in (show(MEND_CAUSES.as_posix()) or "").splitlines():
        head, _, names = line.rpartition(" ")
        said[head] = names.split(",")
    causes: dict[str, int] = {}
    roles: dict[str, int] = {}
    # Each never-run mend's `MENDED` line, and its role (490).
    never: dict[str, str] = {}
    for line in (show(MENDED.as_posix()) or "").splitlines():
        if re.fullmatch(r"\S+ \d+", line):
            mends["build"] += 1
        elif re.fullmatch(r"\S+ land-\d+", line):
            mends["landing"] += 1
        else:
            continue
        role = line.split(" ", 1)[0]
        role = RENAMED.get(role, role)
        roles[role] = roles.get(role, 0) + 1
        named = said.get(line)
        found = ["unknown"] if named is None else [
            c if c in MEND_CAUSE_NAMES else "other" for c in named
        ]  # fmt: skip
        for cause in dict.fromkeys(found):
            causes[cause] = causes.get(cause, 0) + 1
        if "never-run" in (named or ()):
            never[line] = role
    return {
        "escalations": escalations, "unread": unread, "blocking": blocking,
        "defaults": defaults, "looks": looks, "mends": mends, "causes": causes, "roles": roles,
        "autopilot_calls": _autopilot_calls(show(AUTOPILOT_NOTES.as_posix()) or "", by_id),
        "asked_roles": splits["roles"], "asked_rounds": splits["rounds"],
        "asked_reasons": splits["reasons"], "never_ran": _never_ran(show, never),
        "record_findings": _record_findings(show, listing),
        "settled_calls": {
            "shown": sum(v in ("shown", "overturned") for v in marks.values()),
            "overturned": sum(v == "overturned" for v in marks.values()),
        },
    }  # fmt: skip


def _record_findings(show, listing) -> int:
    """`autonomy_counts()`'s `record_findings` (642 R9): every reviewer's `- CHANGE:` line
    (`CHANGE_RE`), in each `reviews/<round>/<role>.md` but the arbiter's `verified.md`, whose text
    names an evidence record (`EVIDENCE_PATH_RE`). 0 for a change with none. Never raises."""
    found = 0
    for rel in (listing("reviews") or "").splitlines():
        m = REVIEW_REPLY_RE.match(rel)
        if not m or m.group(1) == "verified":
            continue
        for line in (show(rel) or "").splitlines():
            change = CHANGE_RE.match(line)
            found += bool(change and EVIDENCE_PATH_RE.search(change.group(1)))
    return found


def _never_ran(show, never: dict[str, str]) -> dict:
    """`autonomy_counts()`'s `never_ran` (490 R12), from `never`, each never-run mend's `MENDED`
    line and its role: the mends by role, their citations in `runs/never-ran.jsonl` by shape,
    and the mends with none. Never raises."""
    shapes: Counter = Counter()
    shaped: set[str] = set()
    for line in (show(NEVER_RAN.as_posix()) or "").splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if not isinstance(row, dict) or row.get("mend") not in never:
            continue
        shape = row.get("shape")
        shapes[shape if shape in NEVER_RAN_SHAPES else "other"] += 1
        shaped.add(row["mend"])
    return {
        "roles": dict(Counter(never.values())),
        "shapes": dict(shapes),
        "unshaped": sum(1 for line in never if line not in shaped),
    }


# A look's marks the person gave (465 R13): before 465, `seen` and any other words (`checked`);
# since, accepted as built, filed or sent back for a fix. The retrospective's `asked` sums them.
LOOK_ASKED = ("seen", "checked", "accepted", "filed", "fixed")


def look_mark(box: str, answer: str) -> str:
    """A look line's mark from its box and the person's answer: `open` unticked, else
    `LOOK_ASKED`'s word for the answer, `checked` for words of the person's own."""
    if box == " ":
        return "open"
    if answer == LOOK_SEEN:
        return "seen"
    if answer == LOOK_ACCEPTED:
        return "accepted"
    if LOOK_FILE_RE.match(answer):
        return "filed"
    return "fixed" if LOOK_FIX_RE.match(answer) else "checked"


def ledger_settled_marks(lines: list[str]) -> dict[str, str]:
    """Each settled call's mark (693 R17), by id: `overturned` for a line the person overturned
    in decide (`overturned_reason()`), `shown` for a line still settled with
    `SHOWN_AT_LANDING_RE` among the indented lines straight under it, as a person's landing yes
    writes it. A line with neither, as every line from before 693, is left out. Core's own
    reader: `factory.py` writes the marks and never counts them."""
    found: dict[str, str] = {}
    for i, line in enumerate(lines):
        if not (m := LEDGER_RE.match(line)):
            continue
        under = lines[i + 1 :]
        if overturned_reason(m.group(1), m.group(4), m.group(5), under):
            found[m.group(2)] = "overturned"
        elif (
            m.group(4) == "default"
            and SETTLED in m.group(5)
            and any(SHOWN_AT_LANDING_RE.match(x) for x in indented_run(under))
        ):
            found[m.group(2)] = "shown"
    return found


def ledger_reasons(lines: list[str]) -> dict[str, str]:
    """Each ledger line's reason (442), by id: the first `QUESTION_REASON_RE` match among the
    indented lines straight under it, a word not in `QUESTION_REASONS` as `other`. A line with
    none is left out. Core's own reader, not a copy: `factory.py` never reads a reason back."""
    found: dict[str, str] = {}
    owner = None
    for line in lines:
        if m := LEDGER_RE.match(line):
            owner = m.group(2)
        elif not line[:1].isspace() or owner is None:
            owner = None
        elif (r := QUESTION_REASON_RE.match(line)) and owner not in found:
            word = r.group(1).lower()
            found[owner] = word if word in QUESTION_REASONS else "other"
    return found


def _autopilot_calls(notes: str, by_id: dict) -> dict:
    """Each call autopilot's log records (`AUTOPILOT_NOTE_RE`, the last line for an id winning)
    against the landed ledger's line for it (`by_id`): `stood` while that line still reads
    `DECIDED_AUTOPILOT`, or the person's `DECIDED` with the same answer; `overturned` by the
    person's `DECIDED` with another; `unread` for anything else (gone, open, or another mark),
    never guessed to be either."""
    calls = {m.group(1): m.group(3).strip() for m in map(AUTOPILOT_NOTE_RE.match,
                                                         notes.splitlines()) if m}  # fmt: skip
    out = {"stood": 0, "overturned": 0, "unread": 0}
    for ident, said in calls.items():
        e = by_id.get(ident)
        text = e.group(5) if e and e.group(1) == "x" else ""
        if DECIDED_AUTOPILOT in text:
            out["stood"] += 1
        elif DECIDED in text and SUPERSEDED not in text and SETTLED not in text:
            out["stood" if text.split(DECIDED, 1)[1].strip() == said else "overturned"] += 1
        else:
            out["unread"] += 1
    return out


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
    """The `look` reason a decision's `## Reconsider the approach` section stands for (262):
    `reconsider the approach — <its first sentence>`, or the prefix alone for an empty section;
    None when it has none."""
    section = reconsider_section(text)
    if section is None:
        return None
    body = " ".join(line.strip() for line in section.splitlines()[1:] if line.strip())
    first = re.match(r"(.+?[.!?])(?=\s|$)", body)
    sentence = first.group(1) if first else body
    return f"{RECONSIDER_LOOK} — {sentence}" if sentence else RECONSIDER_LOOK


def spec_counts(show, listing) -> dict | None:
    """What a run left about its spec, for the `Sdlc-Spec` line (240): `draft`, the approved
    `SPEC_DRAFT`'s text or None; `writer`, whether a draft or a spec-writer session
    (`SPEC_SESSIONS`) exists; `models`, the distinct, sorted models of the `COSTS` rows whose role
    is `spec-writer`; `revisions`, the `REVISION_RE` lines in the ledger with a draft (0 for none),
    else None; `untestable`, the distinct `UNTESTABLE_RE` entries across every builder report
    (`build/round-<N>.md`), as a sorted list of their leading `R<n>` ids, or their whole text where
    they have none; `decisions`, the current decision and each archive (`ARCHIVE_RE`), each
    `{rel, escalate, said}`, `said` its `reasons()` text and its `reconsider_section()`, and a file
    `opening()` can't read never escalating; and `restarts`, the archive each restart record
    names (`RESTART_RE`). None when the folder holds no draft, spec-writer session or decision.
    Never raises: a read that fails reads as no file."""

    def read(rel: str) -> str | None:
        try:
            text = show(rel)
        except Exception:
            return None
        return text if isinstance(text, str) else None

    def paths(rel: str) -> list[str]:
        try:
            return str(listing(rel) or "").splitlines()
        except Exception:
            return []

    draft, decision = read(SPEC_DRAFT.as_posix()), read(DECISION_FILE)
    writer = draft is not None or read(SPEC_SESSIONS.as_posix()) is not None
    if not writer and decision is None:
        return None
    models = set()
    for row in _json_rows(read(COSTS.as_posix()) or ""):
        if row.get("role") == "spec-writer" and isinstance(row.get("model"), str):
            models.add(row["model"])
    ledger = (read(LEDGER_FILE) or "").splitlines()
    revisions = sum(1 for line in ledger if REVISION_RE.match(line)) if draft is not None else None
    untestable: set[str] = set()
    restarts: list[str] = []
    for path in sorted(paths("build")):
        name = path.split("/")[-1]
        if re.fullmatch(r"round-\d+\.md", name):
            for m in filter(None, map(UNTESTABLE_RE.match, (read(path) or "").splitlines())):
                ident = re.match(r"R\d+(?![\w-])", m.group(1))
                untestable.add(ident.group(0) if ident else m.group(1))
        elif re.fullmatch(r"round-\d+\.restart\.md", name):
            lines = (read(path) or "").splitlines()
            if lines and (m := RESTART_RE.match(lines[0])):
                restarts.append(m.group(1))
    archives = sorted(p for p in paths("") if "/" not in p and ARCHIVE_RE.match(p))
    decisions = []
    for rel in ([DECISION_FILE] if decision is not None else []) + archives:
        text = decision if rel == DECISION_FILE else read(rel) or ""
        answer = opening(text.splitlines(), DECISION_RE)
        said = [r["text"] for r in reasons(text.splitlines())]
        said.append(reconsider_section(text) or "")
        decisions.append({
            "rel": rel,
            "escalate": bool(answer) and answer[1].group(1) == "ESCALATE",
            "said": "\n".join(said).strip(),
        })  # fmt: skip
    return {
        "draft": draft, "writer": writer, "models": sorted(models), "revisions": revisions,
        "untestable": sorted(untestable), "decisions": decisions, "restarts": restarts,
    }  # fmt: skip


def resolved_files(text: str) -> list[str]:
    """Every file a change's `conflicts.md` (`CONFLICTS`, core's own record, which `sdlc.py
    resolve` writes) says a resolution merged, each once, in order: its `- ` lines. The one rule
    `sdlc.py`'s `conflicts_resolved()` and `pipeline_counts()` both read it by."""
    return list(dict.fromkeys(ln[2:].strip() for ln in text.splitlines() if ln.startswith("- ")))


def pipeline_counts(show, listing) -> dict | None:
    """The pipeline's raw figures from what a run left in the change's commit, for the
    retrospective's `pipeline` (175): `gates`, each gate attempt (`gate_kind()`: a round's, a
    landing's, a patch round's or the slow gate's, never the hand gate's) as its `kind`, `seconds`,
    `waited`, `verdict`, `scope` (321), `remote` (572) and `source` (559); `scoped`, whether any
    round attempt ran a round check; `builds`, each round gate file with attempts, whether any
    failed; `landed`, whether `LAND_STEP` exists, and `moves`, its last `MOVES:`; `ejections`,
    `EJECTIONS`' rows by cause, and `gate_ejections`, those whose cause is `gate`; `train_gates`,
    each `GATE:` line of `LAND_TRAIN` as `(prefix, verdict, commit, file)`, and `train_size`, the
    `n` of its `TRAIN: k of n` line (None without one, 484 R12); `accepts`, the landing's attempts
    in `LAND_ACCEPT` a person ran (`landing_accepts()`), and `check_times`, its check lines' seconds
    (`accept_check_times()`, 619); `check_steps`, the seconds of the `checks` rows of `LAND_TIMES`;
    `resolves`, the `resolve` rows of `LAND_TIMES`; `conflicts`, the files `CONFLICTS` names; and
    `depth`, `STEP`'s `DEPTH:`; `skipped`, the reviewers its last run's builder skipped that stood
    (569 R15): None with no panel record (`build/round-<N>.panel.md`) in the commit, else `STEP`'s
    `SKIPPED:` reviewers, as the last reading kept them, none for a record whose skips were refused;
    `machine_waits`, its steps' waits for the machine (`machine_waits()`, 359 R15); and
    `machine_use`, what they used once they held their slots (`machine_use()`, 360 R13). A figure no
    record holds is None or empty, never a zero made up. None for a change built by hand (no
    `decision.md`). Never raises."""
    if show(DECISION_FILE) is None:
        return None
    gates, builds = [], []
    panelled = False
    for path in sorted((listing("build") or "").splitlines()):
        parts = path.split("/")
        panelled = panelled or (len(parts) == 2 and bool(PANEL_RECORD_RE.match(parts[1])))
        kind = gate_kind(parts[1]) if len(parts) == 2 else None
        if kind is None:
            continue
        attempts = read_gate_attempts(show(path) or "")
        gates += [
            {"kind": kind, "seconds": a["seconds"], "waited": a["waited"], "verdict": a["verdict"],
             "scope": a["scope"], "remote": a["remote"], "source": a["source"]}
            for a in attempts
        ]  # fmt: skip
        if kind == "round" and attempts:
            builds.append(any(a["verdict"] == "FAIL" for a in attempts))
    step_text = show(LAND_STEP.as_posix())
    land = read_land_step(step_text or "")
    ejections: dict[str, int] = {}
    for row in _json_rows(show(EJECTIONS.as_posix()) or ""):
        cause = str(row.get("cause") or "refusal")
        ejections[cause] = ejections.get(cause, 0) + 1
    train_text = (show(LAND_TRAIN.as_posix()) or "").splitlines()
    train = [
        (int(m.group(1)), m.group(2), m.group(3), m.group(4))
        for m in map(TRAIN_GATE_RE.match, train_text)
        if m
    ]
    size = next((int(m.group(2)) for m in map(TRAIN_RE.match, train_text) if m), None)
    step = read_step(show(STEP.as_posix()) or "")
    accepted = show(LAND_ACCEPT.as_posix()) or ""
    land_times = read_land_times(show(LAND_TIMES.as_posix()) or "")
    return {
        "gates": gates, "builds": builds, "landed": step_text is not None,
        "scoped": any(g["kind"] == "round" and g["scope"] == "round" for g in gates),
        "gate_ejections": ejections.get("gate", 0),
        "moves": land["moves"] if land else None, "ejections": ejections, "train_gates": train,
        "train_size": size,
        "accepts": landing_accepts(accepted),
        "check_times": accept_check_times(accepted),
        "check_steps": [r["seconds"] for r in land_times if r["step"] == "checks"],
        "resolves": sum(1 for r in land_times if r["step"] == "resolve"),
        "conflicts": len(resolved_files(show(CONFLICTS) or "")),
        "depth": step["depth"] if step else None,
        "skipped": [s["role"] for s in (step or {}).get("skipped") or []] if panelled else None,
        "machine_waits": machine_waits(show(MACHINE_WAITS.as_posix()) or ""),
        "machine_use": machine_use(show(MACHINE_USE.as_posix()) or ""),
    }  # fmt: skip


def session_roles(show, listing) -> dict[str, str]:
    """The sessions the factory ran as its agents, by session id, from the change's
    `runs/<role>.sessions`: one id a line, written by `factory.py agent`, a role from before read
    as its name now (`RENAMED`). A transcript names no `--agent` role, so this is how measuring
    tells a builder's session from the person's."""
    roles: dict[str, str] = {}
    for path in (listing("runs") or "").splitlines():
        parts = path.split("/")
        if len(parts) != 2 or not parts[1].endswith(SESSIONS):
            continue
        role = parts[1].removesuffix(SESSIONS)
        for line in (show(path) or "").splitlines():
            if line.strip():
                roles[line.strip()] = RENAMED.get(role, role)
    return roles


def session_models(show) -> dict[str, str]:
    """The model each factory session ran on, by session id, from the change's
    `runs/costs.jsonl`, which `factory.py agent` appends a row to for every run. A line that
    doesn't parse, or names no session or model, is skipped; no file gives none."""
    models: dict[str, str] = {}
    for line in (show(COSTS.as_posix()) or "").splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        model = row.get("model") if isinstance(row, dict) else None
        if isinstance(row, dict) and isinstance(row.get("session"), str) and isinstance(model, str):
            models[row["session"]] = model
    return models


# What each session the factory starts started with (454 R5): one JSON row a new session, its
# `session`, `role`, `model`, `effort` and `model_from`, appended before `claude` runs and vouched
# whole at each append, so a `--resume` keeps its model and effort whatever the config says now.
SESSION_STARTS = Path("runs") / "session-start.jsonl"


def builder_model(folder: Path) -> dict | None:
    """The builder's `{"model", "effort"}` for a card (455 R16): the newest `builder` row of
    `SESSION_STARTS`, written as its session starts, else of `COSTS`, written as it ends; a row
    that won't parse, or names no model, is passed over; None without one. Display only: it
    decides nothing, and reads no ledger."""
    for rel in (SESSION_STARTS, COSTS):
        rows = _json_rows(_text_or_empty(folder / rel))
        found = [r for r in rows if r.get("role") == "builder" and isinstance(r.get("model"), str)]
        if found:
            effort = found[-1].get("effort")
            return {"model": found[-1]["model"],
                    "effort": effort if isinstance(effort, str) else None}  # fmt: skip
    return None


def gate_kind(name: str) -> str | None:
    """Which gate a file in `build/` records: `round` for a round's script gate
    (`round-<N>.gate.md`), `land` for a landing's (`land-<N>.gate.md`), `patch` for a patch
    round's (`patch-<k>.gate.md`), `build` for the slow gate a train's tip ran
    (`land-<n>.build.md`, 619), else None. A reader of one kind matches it exactly."""
    if name.startswith("land-") and name.endswith(".build.md"):
        return "build"
    if not name.endswith(".gate.md"):
        return None
    return next((k for k in ("round", "land", "patch") if name.startswith(f"{k}-")), None)


# A check's line in `LAND_ACCEPT` (`factory.py`'s `_accept_attempt()`): its name, how it ended,
# and since 619 its seconds; the output under it is indented, so never one.
ACCEPT_CHECK_RE = re.compile(
    r"^- (.+): (?:exit \S+, (?:passed|failed)|timed out after \d+s)(?:, (\d+(?:\.\d+)?)s)?"
    r"(?:, left .*)?$"
)


def accept_check_times(text: str) -> list[dict]:
    """Each check line of `LAND_ACCEPT`'s `text`, every attempt's, oldest first, as `{"name",
    "seconds"}`: seconds None for a line written before they were kept (619), never 0."""
    found = []
    for m in map(ACCEPT_CHECK_RE.match, text.splitlines()):
        if m:
            found.append({"name": m.group(1), "seconds": float(m.group(2)) if m.group(2) else None})
    return found


def gate_seconds(text: str) -> list[float]:
    """Every attempt's `Seconds:` in a gate record's text."""
    return [float(m.group(1)) for m in map(SECONDS_RE.match, text.splitlines()) if m]


# The factory's run files' times (`factory.py`'s `_utc_now()`), read with this copy of its format.
RUN_TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"


def _run_time(value: object) -> datetime | None:
    try:
        return datetime.strptime(value, RUN_TIME_FORMAT).replace(tzinfo=UTC)
    except (TypeError, ValueError):
        return None


def _json_rows(text: str) -> list[dict]:
    rows = []
    for line in text.splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if isinstance(row, dict):
            rows.append(row)
    return rows


def timed_rows(text: str) -> list[tuple[datetime, datetime, str]]:
    """`runs/costs.jsonl`'s rows that say when they ran, as `(started, ended, role)`, in order:
    `record_cost()`'s `started` and `ended`. A row without them, or out of order, is passed
    over."""
    out = []
    for row in _json_rows(text):
        start, end = _run_time(row.get("started")), _run_time(row.get("ended"))
        if start and end and start <= end:
            out.append((start, end, str(row.get("role") or "")))
    return out


def ejections(show) -> list[dict]:
    """`runs/ejections.jsonl`'s rows, read through `show`, in order: each time a train put the
    change back, `{"at", "land", "cause", "train"}` (`train`, the train's `began`, from 180 on). A
    line that doesn't parse as an object is passed over."""
    return _json_rows(show(EJECTIONS.as_posix()) or "")


def land_asks(listing) -> int:
    """How many fixes the person asked for at landing: the change's `build/land-<n>.ask.md`
    files (`LAND_ASK_RE`), read through `listing`."""
    return sum(1 for path in (listing("build") or "").splitlines() if LAND_ASK_RE.match(path))


def spend_rows(show, dropped: bool = False) -> dict:
    """Each agent run's spend in a change's `runs/costs.jsonl`, read through `show`, in order:
    `{"rows": [...], "unknown": n, "untagged": n}`, each row its `usd`, `minutes`, `role`,
    `model`, `session`, `part` (one of `PARTS`) and `effort` (the row's, None without one, 616).

    A row's `cost_usd` is its session's running total across `--resume`, so its `usd` is that
    total less the highest an earlier row of the session reported, floored at 0; a row with no
    cost has `usd` None and counts in `unknown`, and the next that reports one carries its spend.
    Its part, in this order: `untagged` with no purpose (never waste); `dropped` for every row of a
    `dropped` change; `ejected` for a landing's run (`land`) that ended at or before an ejection
    in `runs/ejections.jsonl`; else its purpose. A row naming no session is skipped, as `cost()`
    skips it."""
    ejected_at = [t for t in (_run_time(r.get("at")) for r in ejections(show)) if t]
    highest: dict[str, float] = {}
    rows, unknown, untagged = [], 0, 0
    for row in _json_rows(show(COSTS.as_posix()) or ""):
        session = row.get("session")
        if not isinstance(session, str):
            continue
        total = row.get("cost_usd")
        if isinstance(total, int | float) and not isinstance(total, bool):
            usd = round(max(0.0, total - highest.get(session, 0.0)), 6)
            highest[session] = max(highest.get(session, 0.0), total)
        else:
            usd, unknown = None, unknown + 1
        ended = _run_time(row.get("ended"))
        if row.get("purpose") not in PURPOSES:
            part, untagged = "untagged", untagged + 1
        elif dropped:
            part = "dropped"
        elif row.get("land") is not None and ended and any(ended <= at for at in ejected_at):
            part = "ejected"
        else:
            part = row["purpose"]
        ms = row.get("duration_ms")
        minutes = ms / 60000 if isinstance(ms, int | float) and not isinstance(ms, bool) else 0.0
        task, rnd, effort = row.get("task"), row.get("round"), row.get("effort")
        rows.append({
            "usd": usd, "minutes": round(minutes, 4), "role": str(row.get("role") or "unknown"),
            "model": str(row.get("model") or "unknown"), "session": session, "part": part,
            "effort": effort if isinstance(effort, str) else None,
            "task": task if isinstance(task, str) else None,
            "round": rnd if isinstance(rnd, int) and not isinstance(rnd, bool) else None,
        })  # fmt: skip
    return {"rows": rows, "unknown": unknown, "untagged": untagged}


# Why a rework share is `unattributed`, as `rework_causes()` gives it, in the order a change's
# reason is picked when its runs give several.
NO_ROUNDS = "runs recorded before rounds"
NO_ARBITER = "no arbiter record"
NO_SENDER = "no round sent it back"
REWORK_MISSING = (NO_ROUNDS, NO_ARBITER, NO_SENDER)
# The tasks whose run sends a round back, and the cause of an answer's and a direction's.
SENDERS = {"decided": "answer", "direct": "direction"}


def _apportion(units: int, weights: dict[str, Fraction]) -> dict[str, int]:
    """`units` shared by `weights` (summing to 1) in whole units: each its floor, then the leftover
    one apiece to the largest remainders, a tie to the cause first in `REWORK_CAUSES`."""
    exact = {cause: units * w for cause, w in weights.items()}
    whole = {cause: int(x) for cause, x in exact.items()}  # floor: units and weights are >= 0
    order = sorted(exact, key=lambda c: (-(exact[c] - whole[c]), REWORK_CAUSES.index(c)))
    for cause in order[: units - sum(whole.values())]:
        whole[cause] += 1
    return whole


def rework_causes(show, rows: list[dict]) -> list[dict | None]:
    """What sent each of `spend_rows()`'s `rows` back, parallel to them: None for a row whose part
    isn't `rework`, else `{"sent", "usd", "minutes", "why"}`, `usd` and `minutes` each a share by
    cause (`REWORK_CAUSES`), `sent` the round sent back, and `why` the reason a share is
    `unattributed` (None when none is).

    A round R's senders are its rows, of any part, of the `rework` task (shared by the role of each
    KEPT line in `reviews/round-R/verified.md`, read through `show`; DROPPED lines never count, and
    a role outside `REVIEWERS` is `other`), `decided` (`answer`) and `direct` (`direction`). A
    `rework`, `decided` or `direct` row in the `rework` part is its own sender's share, sent R; a
    `build`, `review` or `arbitrate` row is shared by round R−1's senders, each weighing the same,
    sent R−1. A row with no task or round, a `rework` row with no KEPT line, a follower with no
    sender, and any other task are `unattributed`. Shares are exact: whole micro-dollars and
    ten-thousandths of a minute, leftovers by largest remainder (`_apportion()`), so a row's shares
    sum to its dollars and minutes; a row with no dollars shares none, but its minutes."""
    kept: dict[int, Counter] = {}

    def own(row: dict) -> tuple[dict[str, Fraction], str | None]:
        if row["task"] in SENDERS:
            return {SENDERS[row["task"]]: Fraction(1)}, None
        rnd = row["round"]
        if rnd not in kept:
            text = show(f"reviews/round-{rnd}/{VERIFIED}") or ""
            roles = (m.group(1) for m in map(KEPT_RE.match, text.splitlines()) if m)
            kept[rnd] = Counter(r if r in REVIEWERS else "other" for r in roles)
        lines = kept[rnd]
        if not lines:
            return {"unattributed": Fraction(1)}, NO_ARBITER
        total = sum(lines.values())
        return {role: Fraction(n, total) for role, n in lines.items()}, None

    senders: dict[int, list[dict]] = {}
    for row in rows:
        if row["round"] is not None and (row["task"] == "rework" or row["task"] in SENDERS):
            senders.setdefault(row["round"], []).append(row)

    out: list[dict | None] = []
    for row in rows:
        if row["part"] != "rework":
            out.append(None)
            continue
        task, rnd = row["task"], row["round"]
        sent, why = None, None
        if task is None or rnd is None:
            weights, why = {"unattributed": Fraction(1)}, NO_ROUNDS
        elif task == "rework" or task in SENDERS:
            (weights, why), sent = own(row), rnd
        elif task in ROUND_PURPOSE and senders.get(rnd - 1):
            sent, weights, whys = rnd - 1, Counter(), []
            group = senders[rnd - 1]
            for sender in group:
                shares, said = own(sender)
                whys.append(said)
                for cause, w in shares.items():
                    weights[cause] += w / len(group)
            why = next((w for w in whys if w), None)
        else:
            weights, why = {"unattributed": Fraction(1)}, NO_SENDER
        usd = _apportion(round((row["usd"] or 0) * 1_000_000), weights)
        minutes = _apportion(round(row["minutes"] * 10_000), weights)
        out.append({
            "sent": sent, "why": why,
            "usd": {c: round(usd[c] / 1_000_000, 6) for c in REWORK_CAUSES if c in weights},
            "minutes": {c: round(minutes[c] / 10_000, 4) for c in REWORK_CAUSES if c in weights},
        })  # fmt: skip
    return out


def land_sinces(text: str) -> list[datetime]:
    """When each landing step in `runs/land-times.jsonl` began (`_record_land()`'s `since`)."""
    return [t for t in (_run_time(r.get("since")) for r in _json_rows(text)) if t]


def landing_accepts(text: str) -> int:
    """How many attempts in `LAND_ACCEPT`'s `text` a person ran, each a stop for the person:
    every `## Attempt` section but those carrying `PRECHECK_BY` (308), which the build's `precheck`
    ran, or held, with no one asked, and `TRAIN_BY` or `AUTOPILOT_BY` (316), which a loop ran
    unasked. The output under an attempt is indented, so a line of it never reads as a marker."""
    unasked = {PRECHECK_BY, TRAIN_BY, AUTOPILOT_BY}
    sections = re.split(r"(?m)^## Attempt ", text)[1:]
    return sum(1 for s in sections if not unasked & set(s.splitlines()))


def ready_waits(text: str) -> dict[str, list[tuple[datetime, datetime]]]:
    """`runs/ready-waits.jsonl`'s rows (`READY_WAITS`, `precheck`'s) as `since` to `until` by
    `cause`; a row without both times, or out of order, is passed over, as a handback row is
    (`handbacks()`, its reader)."""
    out: dict[str, list[tuple[datetime, datetime]]] = {}
    for row in _json_rows(text):
        since, until = _run_time(row.get("since")), _run_time(row.get("until"))
        if since and until and since <= until and isinstance(row.get("cause"), str):
            out.setdefault(row["cause"], []).append((since, until))
    return out


def handbacks(text: str) -> list[datetime]:
    """When each handback row in `runs/ready-waits.jsonl`'s `text` says the change was handed
    back (`HANDBACK`, 518), in the file's order; a row with another `mark`, or no readable `at`,
    is passed over."""
    rows = (r for r in _json_rows(text) if r.get("mark") == HANDBACK)
    return [t for t in (_run_time(r.get("at")) for r in rows) if t]


# The tasks whose run starts only on an answer (343): a blocking decision answered, a direction
# given, a reask's yes (`factory.py`'s `TASKS`, which `test_answer_tasks_are_the_factorys` pins).
# Core's own grouping of the factory's names, so no copy of a value `factory.py` holds.
ANSWER_TASKS = ("decided", "direct", "reask")


def idle_waits(show, listing, ready: datetime) -> dict:
    """What a factory change's idle time waited on, from its branch through `show` and `listing`
    (343): `decide`, one span for each `runs/costs.jsonl` row whose `task` is in `ANSWER_TASKS`,
    from the latest `ended` among the rows that started before it to its own `started` (none for a
    row with nothing before it, or a span with no length); and `gate` and `slot`, every attempt's
    `Seconds:` and `Waited:` summed over the round gate files (`gate_kind()`'s `round`) of the
    rounds up to the highest `round` of an approver row that ended by `ready`, a round after it
    never idle time. A row without times, and an attempt without the line, add nothing. And
    `pool` and `memory`, the spans of the branch's `MACHINE_WAITS` rows (`machine_spans()`, 359
    R13): with that file on the branch, the round gates' `Waited:` is the rows' and never `slot`,
    so no wait counts twice. And for a stall (692), `busy`, the spans of the branch's
    `MACHINE_USE` rows that ran a gate or a check (`GATE_USE_STEPS`), and `hold`, the change's
    hold (`hold_spans()`), only with a readable one."""
    rows = []
    for row in _json_rows(show(COSTS.as_posix()) or ""):
        start, end = _run_time(row.get("started")), _run_time(row.get("ended"))
        if start and end and start <= end:
            rows.append((start, end, row))
    starts = [s for s, _, _ in rows]
    decide = []
    for start, _, row in rows:
        if row.get("task") not in ANSWER_TASKS:
            continue
        before = [e for s, e, _ in rows if s < start]
        if before and max(before) < start:
            decide.append((max(before), start))
    rounds = [
        r["round"]
        for _, e, r in rows
        if r.get("role") == "approver" and e <= ready
        and isinstance(r.get("round"), int) and not isinstance(r.get("round"), bool)
    ]  # fmt: skip
    gate = slot = 0.0
    last = max(rounds, default=0)
    for path in (listing("build") or "").splitlines():
        name = path.rpartition("/")[2]
        number = name[len("round-") : -len(".gate.md")]
        if gate_kind(name) != "round" or not number.isdigit() or int(number) > last:
            continue
        for attempt in read_gate_attempts(show(path) or ""):
            gate += attempt["seconds"] or 0
            slot += attempt["waited"] or 0
    rows = show(MACHINE_WAITS.as_posix())
    spans = machine_spans(machine_waits(rows or ""))
    if rows is not None:
        slot = 0.0
    busy = [(r["since"], r["until"]) for r in machine_use(show(MACHINE_USE.as_posix()) or "")
            if r["step"] in GATE_USE_STEPS]  # fmt: skip
    held = hold_spans(show(HELD.as_posix()), starts)
    found = {"decide": sorted(decide), "gate": gate, "slot": slot, **spans, "busy": busy}
    return found if held is None else {**found, "hold": held}


# The steps of `MACHINE_USE` that run a gate or a check (692): their spans are the machine's
# work, never a stall, whichever process started them.
GATE_USE_STEPS = ("gate", "check", "remote-gate")


def hold_spans(text: str | None, starts: list[datetime]) -> list[tuple[datetime, datetime]] | None:
    """The span the change was held on another (692), from `runs/held.md`'s `text`: its first
    `SINCE:` to its `RELEASED:`, or, a plain hold or one whose release can't be read, to the
    first of `starts` after it (none, with none after it, or a release before it). None with no
    text, no `HELD:` line or no readable `SINCE:`. Never raises."""
    lines = (text or "").splitlines()
    if not any(HELD_RE.match(x) for x in lines):
        return None
    since = next((_run_time(m.group(1)) for m in map(SINCE_RE.match, lines) if m), None)
    if since is None:
        return None
    released = next((_run_time(m.group(1)) for m in map(RELEASED_RE.match, lines) if m), None)
    end = released or min((s for s in starts if s > since), default=None)
    return [(since, end)] if end is not None and end > since else []


def train_spans(text: str, closed: datetime) -> list[tuple[datetime, datetime]]:
    """Every train's span in the train log (`TRAIN_LOG`): each `began` to the `ended` logged with
    it, or to `closed` while none is, a train still under way; a begin whose end was lost is
    ended by the next train's begin, since only one is ever under way."""
    spans: list[list] = []
    for row in _json_rows(text):
        began = _run_time(row.get("began"))
        if began is None:
            continue
        ended = _run_time(row.get("ended"))
        if ended is None:
            # Only one train is ever under way: a begin whose end was lost ends at the next.
            for s in spans:
                if s[1] is None and s[0] != began:
                    s[1] = max(s[0], began)
            spans.append([began, None])
            continue
        # An end closes the latest open begin with its `began`, else stands alone.
        at = next((s for s in reversed(spans) if s[0] == began and s[1] is None), None)
        if at is not None:
            at[1] = ended
        else:
            spans.append([began, ended])
    found = [(s, e if e is not None else closed) for s, e in spans]
    return [(s, e) for s, e in found if s <= e]


# ---------------------------------------------------------------- the gate record
#
# `sdlc.py gate` records a hand gate's attempt in the change's `build/gate.md`, in the shape
# `factory.py gate` writes `build/round-<N>.gate.md`, so the board and status read both alike.
CLONE_MARK = "<path-to-clone>"
HOME_MARK = "<home>"
TMP_MARK = "<tmp>"
USER_MARK = "<user>"
ATTEMPT_VERDICT_RE = re.compile(r"^Verdict: (PASS|FAIL)\s*$")
BUILD_RE = re.compile(r"^Build: ([0-9a-f]+)\s*$")
# How long an attempt ran, which the board reads from a closed change's history for its estimates.
SECONDS_RE = re.compile(r"^Seconds: (\d+(?:\.\d+)?)\s*$")
# The slot wait before the attempt, from 175 on: an attempt without it has no wait, never 0.
WAITED_RE = re.compile(r"^Waited: (\d+(?:\.\d+)?)\s*$")
# The heading the gate's output tail follows, each of its lines indented by four spaces.
TAIL_RE = re.compile(r"^Last \d+ lines of its output:\s*$")
# A round check's attempt (321), a landing's run of `land_rest` (484 R10), or a bisected train
# prefix's run of `bisect_check` (564 R6), or, where a pull request's named checks are the gate
# (708), a landing's run of `pr_rest` and the red those checks gave (`pr`): the line after
# `Command:`; an attempt without it is full.
SCOPE_RE = re.compile(r"^Scope: (round|land_rest|bisect|pr_rest|pr)\s*$")
# Where an attempt ran when a remote decided it (572 R7): the last line before `Build:`. `Scope:`
# still says what part of the check ran; an attempt without this line ran here, a remote's 75
# fallback included.
REMOTE_RE = re.compile(r"^Remote: (round_remote|land_remote|bisect_remote)\s*$")
# An accept attempt's checks that ran out of time, `<name> (<n>s)` each, in one that failed for
# nothing else (529): the `Verdict: FAIL` above it stands, so a reader of verdicts alone still
# reads checks that haven't passed.
TIMED_OUT_RE = re.compile(r"^Timed out: (.+?)\s*$")
# A round's attempt taken from a `factory.py check` run on the same tree (559), where a gate's
# `Seconds:` and `Waited:` stand: how long that run took and when it ended. Those two lines are
# left out, since its time is already the builder's own and its wait `MACHINE_WAITS`' row.
FROM_CHECK_RE = re.compile(r"^From: (check), \d+(?:\.\d+)?s, ended \S+\s*$")
# The record, in the change's folder: beside the factory's round files, and matched by none of
# their readers (`round-*`, `*.gate.md`).
HAND_GATE = Path("build") / "gate.md"
# A run's records by the paths a host's ignore rule could catch (335): `sdlc.py`'s `PROBE_PATHS`
# asks git about each, so a rule on `runs/`, `build/`, `reviews/` or one record is named before
# a change opens, and ship refuses a folder that would land without it. Relative to the change's
# folder, `/`-separated; a round's files by round 1's names, which every run writes first.
RECORD_PROBES = (
    DECISION_FILE,
    LEDGER_FILE,
    BUILDER_SESSIONS.as_posix(),
    COSTS.as_posix(),
    STEP.as_posix(),
    HAND_GATE.as_posix(),
    (HAND_GATE.parent / "round-1.md").as_posix(),
    (Path("reviews") / "round-1" / VERIFIED).as_posix(),
)


# The records ledger: one JSON line for each version of a gate, build or accept record the script
# wrote, and of the lists a landing reads as one, `build/land-<k>.untracked`, `runs/unrecorded`
# and `runs/unrun` (`_vouch()`, 298 R3, R4, 421), in the git common dir beside the train's state
# and the gate slots, outside every worktree, so an agent editing the change's folder can't vouch
# for a record it wrote itself. A record is read as a verdict only while `vouched()`. The factory
# keeps three rows of its own there that vouch for nothing, which core never reads: a person's
# write of `decisions.md` (`from`), what an intent `closes`, and what a `check` ran (`check`, 559),
# which `factory.py snapshot` may take as a round's attempt, vouched then as any is. Lines are
# never rewritten: a `train --eject`'s `reset --keep` back to an older version still reads.
# `sdlc.py gate` appends the hand gate's line through `ledger_line()`, as the factory does. It
# guards against a write in a worktree, never one into the git common dir itself.
RECORDS_LEDGER = "sdlc-factory-records.jsonl"
RECORDS_LOCK = "sdlc-factory-records.lock"


def record_digest(text: str) -> str:
    """A record's hash: sha256 of its text with `\\r\\n` read as `\\n`."""
    return hashlib.sha256(text.replace("\r\n", "\n").encode("utf-8")).hexdigest()


def ledger_line(change: str, record: str, text: str) -> str:
    """The ledger's line for one version of `record` (its path from the change's folder, POSIX)
    in change folder `change`."""
    row = {"change": change, "record": record, "sha256": record_digest(text)}
    return json.dumps(row) + "\n"


def vouched_in(ledger: Path, change: str, record: str, text: str) -> bool:
    """Whether `ledger` holds the line for this version of the record, as `factory.py`'s
    `vouched()` reads it: a missing or unreadable ledger vouches nothing, a garbled line is
    skipped."""
    want = json.loads(ledger_line(change, record, text))
    # Strict, not `_text_or_empty()`: an undecodable ledger vouches nothing here as in `vouched()`.
    try:
        lines = ledger.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError):
        return False
    for line in lines:
        try:
            if json.loads(line) == want:
                return True
        except ValueError:
            continue
    return False


def gate_attempts(path: Path) -> list[dict]:
    """A gate record's attempts on disk (`read_gate_attempts()`), [] without the file."""
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except FileNotFoundError:
        return []
    return read_gate_attempts(text)


def read_gate_attempts(text: str) -> list[dict]:
    """A gate record's attempts, oldest first, each its verdict, build, exit, seconds and slot
    wait (`waited`, None for an attempt from before the `Waited:` line), the command it ran
    (`command`, None before the `Command:` line), its `scope` (`round` for a round check's
    attempt, `land_rest` for a landing's remainder, `bisect` for a bisected prefix's, `pr_rest`
    and `pr` for a pull request gate's remainder and its checks' red (708), else `full`), the
    remote that decided it (`remote`, the key `REMOTE_RE` reads, else None, 572), the acceptance
    checks that ran
    out of time (`timed_out`, as `TIMED_OUT_RE` reads them, else None), its `source` (`check` for
    one taken from a `factory.py check`, 559, else None) and its output's tail,
    unindented (`tail`, [] for none), read by line as `factory.py`'s `read_gate_file()` reads one:
    the output is indented, so a line of it never reads as the record's."""
    attempts: list[dict] = []
    in_tail = False
    for line in text.splitlines():
        if line.startswith("## Attempt "):
            attempts.append(
                {"verdict": None, "build": None, "exit": None, "seconds": None, "waited": None,
                 "command": None, "scope": "full", "remote": None, "timed_out": None,
                 "source": None, "tail": []}
            )  # fmt: skip
            in_tail = False
        elif in_tail and line.startswith("    "):
            attempts[-1]["tail"].append(line[4:])
        elif attempts and line.startswith("Command: "):
            attempts[-1]["command"] = line[len("Command: ") :].strip()
        elif attempts and (m := SCOPE_RE.match(line)):
            attempts[-1]["scope"] = m.group(1)
        elif attempts and (m := REMOTE_RE.match(line)):
            attempts[-1]["remote"] = m.group(1)
        elif attempts and (m := TIMED_OUT_RE.match(line)):
            attempts[-1]["timed_out"] = m.group(1)
        elif attempts and (m := FROM_CHECK_RE.match(line)):
            attempts[-1]["source"] = m.group(1)
        elif attempts and TAIL_RE.match(line):
            in_tail = True
        elif attempts and (m := ATTEMPT_VERDICT_RE.match(line)):
            attempts[-1]["verdict"] = m.group(1)
        elif attempts and (m := BUILD_RE.match(line)):
            attempts[-1]["build"] = m.group(1)
        elif attempts and line.startswith("Exit: "):
            attempts[-1]["exit"] = line[len("Exit: ") :].strip()
        elif attempts and (m := SECONDS_RE.match(line)):
            attempts[-1]["seconds"] = float(m.group(1))
        elif attempts and (m := WAITED_RE.match(line)):
            attempts[-1]["waited"] = float(m.group(1))
    return attempts


def _login() -> str | None:
    """The login name, as pytest names its temp folder by it; None when the platform can't say."""
    try:
        return getpass.getuser() or None
    except (OSError, KeyError, ImportError):
        return None


def placeholders(text: str, root: Path, main: Path) -> str:
    """`text` with the main checkout's root (`main`, which the caller reads from git), then
    `root` when it lies elsewhere, written as `CLONE_MARK`, then the home directory as `HOME_MARK`
    and the temp directory as `TMP_MARK`: in that order, so a checkout under the home directory
    reads `<path-to-clone>/…`, never `<home>/…`, and a home under the temp directory `<home>/…`.
    Each path is matched as given and resolved (macOS prints `/private/var` for `/var`), and in
    its POSIX form too, only as a whole path: never inside a longer one. Then the login name,
    where no letter or digit borders it inside a path a mark begins, is `USER_MARK`, and never in
    prose. Last, each shape the repo's scan refuses is its placeholder (`DEFUSE`), and each local
    term `TERM_MARK`. Git names `main` resolved, so right after it, before `root`, each other
    absolute path that resolves under it, through a symlink, is marked too (`_through_links()`,
    305). A copy of `factory.py`'s `_placeholders()`, pinned to it by a test: the record is
    committed with the change, and a machine's layout never reaches its history."""
    text = _through_links(_marked(text, main, CLONE_MARK), main)
    text = _marked(text, root, CLONE_MARK)
    for path, mark in ((Path.home(), HOME_MARK), (Path(tempfile.gettempdir()), TMP_MARK)):
        text = _marked(text, path, mark)
    if login := _login():
        name = re.compile(rf"(?<![A-Za-z0-9]){re.escape(login)}(?![A-Za-z0-9])")
        marked = "|".join(re.escape(m) for m in (CLONE_MARK, HOME_MARK, TMP_MARK))
        text = re.sub(rf"(?:{marked})[^\s'\"]*", lambda m: name.sub(USER_MARK, m[0]), text)
    for shape, mark in DEFUSE:
        text = re.sub(shape, mark, text, flags=re.IGNORECASE)
    for term in _terms(main):
        text = re.sub(term, TERM_MARK, text, flags=re.IGNORECASE)
    return text


def _marked(text: str, path: Path, mark: str) -> str:
    """`text` with `path` written as `mark`, as given and resolved, in its POSIX form too, only as
    a whole path: never inside a longer one, nor right after a mark, whose path it is part of
    (548), so a text marked twice reads as it did once. Any other `>`, a redirect's, is no mark."""
    forms = {str(path), path.as_posix(), str(path.resolve()), path.resolve().as_posix()}
    marks = "".join(f"(?<!{re.escape(m)})" for m in (CLONE_MARK, HOME_MARK, TMP_MARK, USER_MARK))
    for form in sorted(forms - {"", "/", "."}, key=len, reverse=True):
        text = re.sub(rf"(?<![\w.-]){marks}{re.escape(form)}(?![\w-])", mark, text)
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


def _terms(home: Path) -> list[str]:
    """The regexes in the main checkout's `TERMS_FILE`, as `tests/test_nothing_local.py` reads
    them: one a line, blank lines and `#` comments skipped, and a line that isn't a regex left
    out. Read strictly, so a file that won't decode gives no terms rather than mangled regexes.
    The one rule: the factory finds the main checkout from any root and reads through it
    (`factory._main_terms()`, 515 R8)."""
    path = home / TERMS_FILE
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
# The scan's own terms, in the main checkout's gitignored file, and the mark a record writes
# for one.
TERMS_FILE = Path(".sdlc", "terms.local")
TERM_MARK = "<term>"


# What a committed record never holds of what a command printed (round 1, security C1; 839): a
# credential, each shape written as `REDACTED`, before the output is cut to its tail, so a key
# block cut in half is still found. Conservative: any name holding a secret's word is a secret's,
# a suffix after the word included (`SECRET_KEY_BASE`, `DB_PASSWORD_PROD`), but for `tokens`, a
# count of them (`max_tokens: 4096`), never a token (280). `==` is one separator, so a comparison's
# value is hidden, and `::` none, so a test id's class keeps its test's name (839).
REDACTED = "<redacted>"
SECRET_NAME = (
    r"[A-Za-z0-9_-]*(?:token(?!s)|secret|password|passwd|passphrase|api[-_]?key|apikey|private"
    r"|credential)[A-Za-z0-9_]*"
)
PRIVATE_BEGIN = r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----"
PRIVATE_END = r"-----END [A-Z0-9 ]*PRIVATE KEY-----"
SECRET_SHAPES = (
    # A text that starts inside a private key's body, its `BEGIN` line cut away: its base64 lines
    # up to the key's end, and nothing else, so a text that only names an end line keeps the
    # lines before it.
    (re.compile(rf"\A(?:[ \t]*[A-Za-z0-9+/=]+[ \t]*\n)+[ \t]*{PRIVATE_END}"), REDACTED),
    # A PEM private key block, its end line or the text's end closing it.
    (re.compile(rf"{PRIVATE_BEGIN}.*?(?:{PRIVATE_END}|\Z)", re.S), REDACTED),
    (re.compile(PRIVATE_END), REDACTED),
    # `NAME=value`, `NAME: value`, `NAME == value`, `"name": "value"`, a name holding a secret's
    # word.
    (
        re.compile(
            rf"""(\b{SECRET_NAME}["']?\s*(?:==?|:(?!:))\s*)("[^"\n]*"|'[^'\n]*'|[^\s,;]+)""",
            re.I,
        ),
        rf"\g<1>{REDACTED}",
    ),  # fmt: skip
    (re.compile(r"(\bauthorization\s*:\s*)[^\n]+", re.I), rf"\g<1>{REDACTED}"),
    (re.compile(r"(\bbearer\s+)[A-Za-z0-9._~+/=-]+", re.I), rf"\g<1>{REDACTED}"),
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}"), REDACTED),
    (re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}"), REDACTED),
    (re.compile(r"\bsk-[A-Za-z0-9_-]{16,}"), REDACTED),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), REDACTED),
    (re.compile(r"\bxox[abpr]-[A-Za-z0-9-]{10,}"), REDACTED),
)


def redacted(text: str, shapes: tuple[re.Pattern, ...] = ()) -> str:
    """`text` with each credential shape (`SECRET_SHAPES`), then each of the host's `shapes` (the
    base branch's `[evidence] redact`, `redact_shapes()`), written as `REDACTED`. A host's shape
    never matches inside a mark already written, so cleaning twice gives what cleaning once
    gave."""
    for shape, mark in SECRET_SHAPES:
        text = shape.sub(mark, text)
    for shape in shapes:
        text = REDACTED.join(shape.sub(REDACTED, part) for part in text.split(REDACTED))
    return text


def evidence_table(table: object) -> tuple[dict, list[str]]:
    """An `[evidence]` table read (354): `redact`, a list of regular expressions, empty unless
    set. A pattern that won't compile, or that matches the empty string (it would mark every gap
    in a record), is a warning naming it and is left out, the rest kept, so a bad one never stops
    a run part way."""
    out: dict = {"redact": []}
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


def redact_shapes(table: object) -> tuple[re.Pattern, ...]:
    """An `[evidence]` table's `redact`, compiled, its bad patterns left out (`evidence_table()`).
    The caller reads the table from the base branch, so a change can't turn its own off."""
    return tuple(re.compile(p) for p in evidence_table(table)[0]["redact"])


# The records that keep what a command printed (839), by their paths from the change's folder:
# the factory's gates (`gate_kind()`), its acceptance checks' and the hand gate's. In each, the
# output is the lines indented by four spaces, with `Fallback:`'s reason and `- problem:` lines.
OUTPUT_LINES = ("Fallback: ", "- problem: ")


def output_record(rel: str) -> bool:
    """Whether the record at `rel`, a `/`-separated path from the change's folder, keeps what a
    command printed."""
    if rel in (LAND_ACCEPT.as_posix(), HAND_GATE.as_posix()):
        return True
    head, _, name = rel.rpartition("/")
    return head == "build" and gate_kind(name) is not None


def cleaned_block(lines: list[str], shapes: tuple[re.Pattern, ...] = ()) -> list[str]:
    """An output block's `lines`, unindented, cleaned as one text (`redacted()`): what a writer
    indents into a record, after its placeholders and its cut, and what `cleaned_record()` reads
    back, so a record the script wrote is never one that cleaning would change. A writer cleans
    the whole output before it is cut too, so a secret the cut falls inside is hidden whole."""
    return redacted("\n".join(lines), shapes).split("\n")


def output_text(text: str, shapes: tuple[re.Pattern, ...], marked) -> str:
    """A line of a command's words that a record keeps whole (`Fallback:`'s reason, a
    `- problem:` line): cleaned, then `marked` (the caller's placeholders), then cleaned again as
    `cleaned_record()` reads it, so the checker finds nothing the writer left."""
    return redacted(marked(redacted(text, shapes)), shapes)


def cleaned_record(text: str, shapes: tuple[re.Pattern, ...] = ()) -> str:
    """An output record's `text` with what its commands printed cleaned (`redacted()`): each
    block of lines indented by four spaces as one text, so a key that runs over lines, or an
    output that starts inside one, is hidden whole, and each `OUTPUT_LINES` line after its key.
    The record's own lines are left as they are, so every reader reads it as before."""
    out: list[str] = []
    block: list[str] = []

    def flush() -> None:
        if block:
            out.extend(f"    {line}" for line in cleaned_block(block, shapes))
            block.clear()

    for line in text.split("\n"):
        if line.startswith("    "):
            block.append(line[4:])
            continue
        flush()
        key = next((k for k in OUTPUT_LINES if line.startswith(k)), None)
        out.append(key + redacted(line[len(key) :], shapes) if key else line)
    flush()
    return "\n".join(out)


# The queue for the slots (309). A step that waits leaves a ticket beside the slot locks: its
# content in `TICKET_NAME` (change, level, dependents, pid, since, and its `kind` and `weight`, the
# slots it waits to take, 355 R13) and its liveness in
# `TICKET_LOCK`, a lock held on an open descriptor as a slot is, taken before the content is
# written, so a ticket whose lock no process holds is a gate gone. A freed slot goes to the best
# live ticket by `queue_order()`: level (`QUEUE_LEVELS`), then dependents, then the longest wait.
# `urgent` is the person's alone, in `URGENT_FILE`, which only `factory.py urgent` writes; a
# `normal` ticket waiting `URGENT_AFTER` counts as urgent. `sdlc.py`'s hand gate, `status` and the
# board read through this module.
TICKET_NAME = "sdlc-factory-gate-ticket-{}.json"
TICKET_LOCK = "sdlc-factory-gate-ticket-{}.lock"
TICKET_GLOB = "sdlc-factory-gate-ticket-*.json"
URGENT_FILE = "sdlc-factory-gate-urgent.json"
URGENT_AFTER = 30 * 60
QUEUE_LEVELS = ("land", "urgent", "normal")
# What a ticket waits for: a UI reviewer's is an `agent` ticket, its weight 2.
TICKET_KINDS = ("gate", "accept", "agent")
# Why a waiting step waits (359 R2): its slots not free, free with the machine short of memory,
# or free with its cores not fitting (366 R6).
TICKET_CAUSES = ("slots", "memory", "cpu")
# What a gate (or an accept) weighs: three quarters of the pool (355 R2).
GATE_SHARE = (3, 4)
STEP_KINDS = ("gate", "accept", "agent", "ui-agent")


def read_ticket(text: str) -> dict | None:
    """A ticket's fields from its JSON, or None for one that won't read: `change` a string,
    `level` `land` or `normal`, `dependents` and `pid` whole numbers, `dependents` never below 0,
    `since` a number of seconds, `kind` one of `TICKET_KINDS` and `weight` a whole number of 1 or
    more; a ticket without the last two, an older writer's, is `kind: gate` with `weight: 1`.
    `cause`, why it waits (359 R1), is one of `TICKET_CAUSES` as written, else None: a cause
    never takes a ticket out of the queue. `turn`, whether it needs a gate's turn (370 R1), is
    False only for the JSON boolean `false`, so an older writer's ticket and the hand gate's need
    one. `wide`, whether it waits in the wide room (598 R4), is True only for the JSON boolean
    `true`, so an older writer's ticket and the hand gate's keep the agents' room."""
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
    cause, step, task = data.get("cause"), data.get("step"), data.get("task")
    return {
        **{k: data[k] for k in fields},
        "cause": cause if cause in TICKET_CAUSES else None,
        "turn": data.get("turn") is not False,
        "wide": data.get("wide") is True,
        # 665 R1: which wait it is, the step that waits and an agent session's task, each None
        # when it won't read, never a reason to leave the queue.
        "wait": read_wait(data.get("wait")),
        "step": step if isinstance(step, str) and step in STEP_LABELS else None,
        "task": task if isinstance(task, str) and TASK_WORD_RE.fullmatch(task) else None,
    }


# Which wait a waiting ticket is (665): each kind's cause (`None` for none, `any` for every one of
# `TICKET_CAUSES`), the facts it must carry and those it may. A kind's facts are `machine_slots()`'s
# at the moment of the wait, which no later reader could work out, so the ticket keeps them.
WAIT_KINDS = {
    "deciding": (None, (), ()),
    "turn-held": ("slots", (), ("holder",)),
    "behind": ("any", ("ahead",), ()),
    "turn-kept": ("any", ("ahead",), ()),
    "room-full": ("slots", ("size", "wide"), ()),
    "pool-full": ("slots", ("slots", "holders", "others"), ()),
    "short": ("slots", ("need", "free"), ()),
    "mem-own": ("memory", ("own", "has"), ("critical",)),
    "mem-outside": ("memory", ("name", "bytes", "own"), ("critical",)),
    "mem-unread": ("memory", (), ("critical",)),
    "cpu-behind": ("cpu", ("ahead",), ()),
    "cpu-stalled": ("cpu", ("load", "cores"), ()),
    "cpu-booked": ("cpu", ("need", "reserved", "cores", "load", "owed", "others"), ("holder",)),
    "cpu-busy": ("cpu", ("need", "load", "cores"), ()),
}  # fmt: skip
# Each fact's type: a whole number of 0 or more, a finite number of 0 or more, a bool, a process's
# name, or a step that waits or holds (`who`), alone or as a list.
WAIT_FACTS = {
    "slots": "whole", "others": "whole", "free": "whole", "size": "whole", "own": "whole",
    "has": "whole", "bytes": "whole", "need": "number", "reserved": "number", "cores": "number",
    "load": "number", "owed": "number", "wide": "flag", "critical": "flag", "name": "name",
    "holder": "who", "ahead": "who", "holders": "whos",
}  # fmt: skip
# The step a ticket or a hold is (665 R11), by its key, and its words.
STEP_LABELS = {
    "round-check": "round check", "landing-gate": "landing gate", "slow-gate": "slow gate",
    "fallback": "fallback after a remote", "remote-check": "remote check", "check": "check",
    "precheck": "precheck", "accept": "acceptance checks", "session": "agent session",
    "screenshots": "screenshots", "small-command": "small command",
    "suite-command": "suite command", "remote-command": "remote command", "command": "command",
    "hand-gate": "hand gate",
}  # fmt: skip
# An agent session's task as a ticket keeps it: a lowercase word, hyphens between its parts.
TASK_WORD_RE = re.compile(r"(?=.{1,24}\Z)[a-z]+(?:-[a-z]+)*")
# The command sizes `command_kind()` gives, each its step's key.
COMMAND_STEPS = {"small": "small-command", "suite": "suite-command", "remote": "remote-command"}


def _fact(kind: str, value: object) -> tuple[bool, object]:
    """Whether `value` is a fact of type `kind` (`WAIT_FACTS`), and the value cleaned."""
    if kind == "whole":
        return _whole(value) and value >= 0, value
    if kind == "number":
        ok = isinstance(value, int | float) and not isinstance(value, bool)
        return ok and 0 <= value < 1e9, value
    if kind == "flag":
        return isinstance(value, bool), value
    if kind == "name":
        name = CONTROL_RE.sub("", value)[:PROCESS_NAME_CUT] if isinstance(value, str) else ""
        return bool(name), name
    if kind == "who":
        who = _who(value)
        return who is not None, who
    if kind == "whos":
        whos = [_who(v) for v in value] if isinstance(value, list) else [None]
        return None not in whos, whos
    return False, value


def _who(value: object) -> dict | None:
    """A step a wait names (665 R5, R9): its `change`, its `step` key (None when it isn't one),
    and, as given, the `slots` it holds, the `cores` it declares and the `cause` it waits on, each
    None when it won't read. None with no change."""
    if not isinstance(value, dict) or not isinstance(value.get("change"), str):
        return None
    change = CONTROL_RE.sub("", value["change"])
    if not change:
        return None
    step = value.get("step")
    who = {
        "change": change,
        "step": step if isinstance(step, str) and step in STEP_LABELS else None,
    }
    for key, kind in (("slots", "whole"), ("cores", "number")):
        if key in value:
            ok, _ = _fact(kind, value[key])
            who[key] = value[key] if ok else None
    if "cause" in value:
        who["cause"] = value["cause"] if value["cause"] in TICKET_CAUSES else None
    return who


def read_wait(value: object) -> dict | None:
    """A ticket's `wait` (665 R1): `{"kind": ...}` with the facts its kind carries, each of its
    type (`WAIT_FACTS`), names cleaned of control characters and cut as a reading's are; None for
    a kind not in `WAIT_KINDS`, a fact it must carry missing, or any fact of the wrong type. An
    optional fact that is absent or null is left out; any other key is dropped. Pure."""
    if not isinstance(value, dict) or value.get("kind") not in WAIT_KINDS:
        return None
    kind = value["kind"]
    _, required, optional = WAIT_KINDS[kind]
    out: dict = {"kind": kind}
    for name in (*required, *optional):
        if name not in value or (name in optional and value[name] is None):
            if name in required:
                return None
            continue
        ok, clean = _fact(WAIT_FACTS[name], value[name])
        if not ok:
            return None
        out[name] = clean
    return out


def wait_moved(written: dict | None, wait: dict | None) -> bool:
    """Whether a waiting step rewrites its ticket's `wait` (665 R10): a slots wait only when its
    kind or a change or step it names moves, so a wait that stays the same writes once; a memory
    or CPU wait at each of its polls. Never for no wait. Pure."""
    if wait is None:
        return False
    if written is None or WAIT_KINDS.get(wait["kind"], ("",))[0] not in ("slots", "any"):
        return True
    return _names_of(written) != _names_of(wait)


def _names_of(wait: dict) -> tuple:
    """A wait's kind and the change and step of each it names."""
    named = [wait.get("holder"), wait.get("ahead"), *(wait.get("holders") or [])]
    return wait["kind"], [(w["change"], w.get("step")) for w in named if isinstance(w, dict)]


def shown_wait(ticket: dict) -> dict | None:
    """The wait a ticket shows (665 R2): its `wait` when that belongs to its `cause`, else None,
    so the cause's own words show. `deciding` belongs to no cause, `behind` and `turn-kept` to
    every one, and each other kind to the cause `WAIT_KINDS` gives it. Pure."""
    wait, cause = ticket.get("wait"), ticket.get("cause")
    if not isinstance(wait, dict) or wait.get("kind") not in WAIT_KINDS:
        return None
    owner = WAIT_KINDS[wait["kind"]][0]
    if owner is None:
        return wait if cause is None else None
    if owner == "any":
        return wait if cause in TICKET_CAUSES else None
    return wait if owner == cause else None


def step_label(
    kind: str, step: str | None, level: str, size: str | None = None, fallback: bool = False
) -> str | None:
    """The key of the step that waits (665 R11), from what `machine_slots()` is given: its `kind`,
    its `step` (`kind` when None), its `level` and `size`, and `fallback`, the local run after a
    remote's exit 75; None for a step it doesn't know. Pure."""
    step = step or kind
    if fallback:
        return "fallback"
    if step == "gate":
        return "landing-gate" if level == "land" else "round-check"
    if step == "build":
        return "slow-gate"
    if step == "remote-gate":
        return "remote-check"
    if step == "agent":
        return "session"
    if step == "shots":
        return "screenshots"
    if step == "command":
        return COMMAND_STEPS.get(size or "", "command")
    return step if step in ("check", "precheck", "accept", "hand-gate") else None


def step_words(step: str | None, task: str | None = None) -> str | None:
    """A step key's words (`STEP_LABELS`), a session's as `<task> session` when it names its task;
    None for no step."""
    if step not in STEP_LABELS:
        return None
    return f"{task} session" if step == "session" and task else STEP_LABELS[step]


def step_weight(kind: str, slots: int) -> int:
    """The slots a step of `kind` takes from a pool of `slots` (355 R3): a gate and an accept the
    pool's `GATE_SHARE`, an agent 1, taken by each command its session runs but a slot-free read
    (`command-run`, 363, 560) or, under the fallback, by the whole session, a UI reviewer's (whose
    hold covers its screenshots) 2; each between 1 and `slots`. The plugin's alone: no host key
    sets one. The fixed weight: a step admitted by measured fit takes `fit_weight()`, never more
    than this, and falls back to this with no history or CPU reading (366). Pure."""
    if kind in ("gate", "accept"):
        weight = max(1, slots * GATE_SHARE[0] // GATE_SHARE[1])
    elif kind == "agent":
        weight = 1
    elif kind == "ui-agent":
        weight = 2
    else:
        raise ValueError(f"no weight for a step of kind {kind!r}: one of {', '.join(STEP_KINDS)}")
    return max(1, min(weight, slots))


def gate_turns(slots: int) -> range:
    """The gates' turn (355 R2): slot 0, which every gate on its fixed weight holds, so a second
    such gate never starts beside it; one turn, which no config sets (475, 481). A gate admitted by
    fit takes no turn (370): its cores already bound it. Pure."""
    return range(0, min(slots, 1))


def slot_range(kind: str, slots: int, wide: bool = False) -> range:
    """The slots a ticket of `kind` may lock in a pool of `slots` (355 R6): an agent only the top
    `slots - gate_weight + 1`, the agents' room, so a check inside one always finds the rest; a
    gate or an accept any, a gate's turn among them (`gate_turns()`). With `wide`, an agent's is
    the wide room, every slot but the gates' turn, never narrower than the agents' room (598 R1):
    only an agent's `small` command on a base branch whose round gates run remotely first takes
    it, a hold that never waits on a check inside its session, so the guarantee stands for every
    hold that may. Pure."""
    if kind == "agent":
        gate = step_weight("gate", slots)
        return range(min(1, gate - 1) if wide else gate - 1, slots)
    return range(0, slots)


def slot_pick(
    kind: str, weight: int, left: set[int], slots: int, *, turn: bool = True, wide: bool = False
) -> list[int]:
    """The slots of `left` a ticket of `kind` would take, at most `weight`, best first: an agent
    the highest of its range, the wide room's with `wide` (598 R1), so it fills the agents' room
    before going below it; a gate the lowest free turn, none without one, and then the lowest
    slots that are no turn before another gate's turn; an accept the same order, with no turn of
    its own, and so a gate with `turn` False, admitted by fit, which takes no turn (370 R2).
    Pure."""
    if kind == "agent":
        return [k for k in reversed(slot_range(kind, slots, wide)) if k in left][:weight]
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
    (370 D1). A ticket saying `wide` (False when absent) picks from the wide room, but only while
    no `gate` or `accept` ticket is in the queue, wherever it stands: one waiting keeps every
    ticket to the agents' room, so no new small command takes a slot it waits for (598 R5).
    Pure."""
    found = _plan_walk(queue, mine, free, slots, strict)
    if found is None:
        return None
    ticket, _, _, avail, _ = found
    return avail if len(avail) >= ticket["weight"] else None


def _plan_walk(
    queue: list[dict], mine: str, free: set[int], slots: int, strict: bool
) -> tuple[dict, bool, bool, list[int], dict[int, tuple[dict, bool]]] | None:
    """`take_plan()`'s walk, which `slot_wait()` shares (665 R4): ticket `mine`, the `turn` and
    `wide` it picks with, the slots it may take of what the tickets ahead left, and each free
    slot a ticket ahead claimed, with whether it was a kept turn (370 D1). None when `mine` isn't
    in `queue`."""
    left, claims = set(free), {}
    open_wide = not any(t["kind"] in ("gate", "accept") for t in queue)
    for ticket in queue:
        turn = ticket.get("turn", True)
        wide = open_wide and ticket.get("wide", False)
        avail = slot_pick(ticket["kind"], ticket["weight"], left, slots, turn=turn, wide=wide)
        if ticket["token"] == mine:
            return ticket, turn, wide, avail, claims
        if strict and (len(avail) < ticket["weight"] or ticket.get("cause") == "cpu"):
            continue
        left -= set(avail)
        claims.update((k, (ticket, False)) for k in avail)
        if ticket["kind"] == "gate" and not turn and ticket.get("cause") == "cpu":
            kept = slot_pick("gate", 1, left, slots)
            left -= set(kept)
            claims.update((k, (ticket, True)) for k in kept)
    return None


# How many holds a full pool's wait names by change and step (665 R5); the rest are a count.
HOLDERS_NAMED = 3


def slot_wait(
    queue: list[dict], mine: str, free: set[int], slots: int, strict: bool = False,
    holds: list[dict] | None = None,
) -> dict | None:  # fmt: skip
    """Which slots wait ticket `mine` is (665 R4, R5), or None exactly when `take_plan()` gives it
    its slots, by the walk the two share: `turn-held`, a gate on its turn with slot 0 not free,
    naming its holder; `behind`, its whole weight free but a ticket ahead claiming what it would
    take, named with its cause, or `turn-kept` when that claim is the turn a fit gate ahead keeps;
    `room-full`, an agent whose room has no free slot while the pool has one; `pool-full`, no slot
    in its range free, naming the `HOLDERS_NAMED` holds with the most slots and counting the rest;
    else `short`, its need and the free slots it could take. `holds` are `read_hold()`'s with each
    one's `label`, read by the caller, and only named. Pure."""
    found = _plan_walk(queue, mine, free, slots, strict)
    if found is None:
        return None
    ticket, turn, wide, avail, claims = found
    kind, weight = ticket["kind"], ticket["weight"]
    if len(avail) >= weight:
        return None
    holds = holds or []
    if kind == "gate" and turn and not any(k in free for k in gate_turns(slots)):
        holder = next((h for h in holds if set(h["slots"]) & set(gate_turns(slots))), None)
        return {"kind": "turn-held", **({"holder": _held_by(holder)} if holder else {})}
    whole = slot_pick(kind, weight, set(free), slots, turn=turn, wide=wide)
    claim = next((claims[k] for k in whole if k in claims), None)
    if len(whole) >= weight and claim is not None:
        ahead, kept = claim
        named = {**_held_by(ahead), "cause": ahead.get("cause")}
        return {"kind": "turn-kept" if kept else "behind", "ahead": named}
    room = slot_range(kind, slots, wide)
    if kind == "agent" and free and not any(k in free for k in room):
        return {"kind": "room-full", "size": len(room), "wide": wide}
    if not any(k in free for k in room):
        ranked = sorted(holds, key=lambda h: (-h["weight"], h["change"]))
        named = [{**_held_by(h), "slots": h["weight"]} for h in ranked[:HOLDERS_NAMED]]
        return {"kind": "pool-full", "slots": slots, "holders": named,
                "others": max(0, len(holds) - HOLDERS_NAMED)}  # fmt: skip
    usable = slot_pick(kind, slots, set(free), slots, turn=turn, wide=wide)
    return {"kind": "short", "need": weight, "free": len(usable)}


def _held_by(record: dict) -> dict:
    """A ticket or a hold as a wait names it: its change and its step's key, a hold's `label`."""
    step = record.get("label", record.get("step"))
    return {"change": record["change"], "step": step if step in STEP_LABELS else None}


def wait_words(wait: dict) -> str:
    """A wait in the words `status` and the board say (665 R13): a change by its leading digits,
    a step by its words, GB of 2³⁰ and cores to one decimal, the usable cores whole. One renderer,
    so the two never differ. Pure."""
    kind = wait["kind"]
    if kind == "deciding":
        return "deciding"
    if kind == "turn-held":
        holder = wait.get("holder")
        return "gates' turn held" + (f" by {_named(holder)}" if holder else "")
    if kind == "behind":
        ahead = wait["ahead"]
        why = {"memory": ", which waits for memory", "cpu": ", which waits for cores"}
        return f"behind {_change_number(ahead['change'])} in line{why.get(ahead.get('cause'), '')}"
    if kind == "turn-kept":
        return f"behind {_named(wait['ahead'])}, which waits for cores"
    if kind == "room-full":
        who = "small commands'" if wait["wide"] else "agents'"
        return f"{who} room full: {wait['size']} of {wait['size']} held"
    if kind == "pool-full":
        named = [f"{_named(h)} ({h['slots']})" for h in wait["holders"]]
        named += [f"{wait['others']} more"] if wait["others"] else []
        held = f" by {_and_listed(named)}" if named else ""
        return f"slots full: {wait['slots']} of {wait['slots']} held{held}"
    if kind == "short":
        return f"needs {wait['need']} slots, {wait['free']} free"
    if kind.startswith("mem-"):
        said = "critical memory pressure" if wait.get("critical") else "memory pressure"
        if kind == "mem-own":
            gb = f"{_in_gb(wait['own'])} of {_in_gb(wait['has'])} GB"
            return f"{said}: the factory's steps hold {gb}"
        if kind == "mem-outside":
            out = f"{wait['name']} holds {_in_gb(wait['bytes'])} GB"
            return f"{said} from outside: {out} (factory {_in_gb(wait['own'])} GB)"
        return f"{said} (whose can't be read)"
    if kind == "cpu-behind":
        ahead = wait["ahead"]
        needs = f" (needs {ahead['cores']:.1f})" if ahead.get("cores") is not None else ""
        return f"behind {_change_number(ahead['change'])}, which waits for cores{needs}"
    cores = _whole_cores(wait["cores"])
    if kind == "cpu-stalled":
        return f"CPU stalled: load {wait['load']:.1f} of {cores}"
    if kind == "cpu-busy":
        return f"CPU busy: needs {wait['need']:.1f}, load {wait['load']:.1f} of {cores}"
    holder, need = wait.get("holder"), f"needs {wait['need']:.1f}"
    if holder and not wait["others"]:
        booked = f"{_named(holder)} holds {wait['reserved']:.1f} of {cores}"
    elif holder:
        most = f"the most by {_named(holder)} ({holder.get('cores') or 0.0:.1f})"
        booked = f"{wait['reserved']:.1f} of {cores} booked, {most}"
    else:
        booked = f"{wait['reserved']:.1f} of {cores} booked"
    owed = f"; {wait['owed']:.1f} owed to steps ahead" if wait["owed"] else ""
    return f"cores booked: {need}, {booked} (load {wait['load']:.1f}){owed}"


def _change_number(change: str) -> str:
    """A change as a wait names it: its leading digits, else its whole name."""
    found = re.match(r"\d+", change)
    return found.group(0) if found else change


def _named(who: dict) -> str:
    """A step a wait names: `660's remote check`, or the change alone with no step."""
    words = step_words(who.get("step"))
    return f"{_change_number(who['change'])}'s {words}" if words else _change_number(who["change"])


def _and_listed(parts: list[str]) -> str:
    return parts[0] if len(parts) == 1 else f"{', '.join(parts[:-1])} and {parts[-1]}"


def _in_gb(size: int) -> str:
    return f"{size / 2**30:.1f}"


def _whole_cores(cores: float) -> str:
    return f"{cores:.0f}" if float(cores).is_integer() else f"{cores:.1f}"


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
    so two readers always agree. And `urgent_by` (665 R12), why one ranks `urgent`: `marked`, the
    person's mark, which wins over age, or `aged`; None for every ticket that doesn't. Pure."""

    def urgent_by(t: dict) -> str | None:
        if t["level"] == "land":
            return None
        if t["change"] in urgent:
            return "marked"
        return "aged" if now - t["since"] >= URGENT_AFTER else None

    ranked = []
    for t in tickets:
        by = urgent_by(t)
        level = "land" if t["level"] == "land" else "urgent" if by else "normal"
        ranked.append({**t, "effective": level, "urgent_by": by})
    return sorted(
        ranked,
        key=lambda t: (QUEUE_LEVELS.index(t["effective"]), -t["dependents"], t["since"],
                       t["token"]),
    )  # fmt: skip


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
# `sdlc.py`'s `machine_use()` reads them for the board.
HOLD_NAME = "sdlc-factory-gate-hold-{}.json"
HOLD_LOCK = "sdlc-factory-gate-hold-{}.lock"
HOLD_GLOB = "sdlc-factory-gate-hold-*.json"
MACHINE_READING = "sdlc-factory-machine-reading.json"
MACHINE_WAITS = Path("runs") / "machine-waits.jsonl"
MACHINE_USE = Path("runs") / "machine-use.jsonl"
# How a hold was admitted (366 R12): by its measured fit, or by its fixed weight.
ADMISSIONS = ("fit", "weight")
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
# Why a wait went on, as `machine_waits()` gives a row's seconds: the pool's slots, memory, or a
# row that names neither.
WAIT_CAUSES = ("pool", "memory", "unknown")


def _whole(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def read_hold(text: str) -> dict | None:
    """A hold's fields from its JSON, or None for one that won't read: `change` and `step`
    strings, `kind` one of `TICKET_KINDS`, `weight` a whole number of 1 or more, `slots` a list
    of whole numbers and `since` a number of seconds. And how it was admitted (366 R12):
    `admitted`, one of `ADMISSIONS` as written, else `weight`, and `cores`, a finite number of 0
    or more as written, else None, which an older writer's hold is. And `label`, its step's key
    in `STEP_LABELS` as its ticket named it, else None (665 R11)."""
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
    admitted, label = data.get("admitted"), data.get("label")
    return {
        **{k: data[k] for k in ("change", "kind", "step", "weight", "slots", "since")},
        "admitted": admitted if admitted in ADMISSIONS else "weight",
        "cores": cores,
        # 665 R11: the step's key, as its ticket named it; None for an older writer's.
        "label": label if isinstance(label, str) and label in STEP_LABELS else None,
    }


def read_reading(text: str) -> dict | None:
    """`MACHINE_READING`'s `pressure` (True, False, or None for no reading) and `at`, its UTC
    stamp; None when it won't read. And the CPU reading taken with it (449), each None unless
    well-formed, as an older factory's file has none: `load`, a finite number of 0 or more, as
    `read_hold()` checks `cores`; `cores`, a whole number of 1 or more; `stalled`, a bool. And
    memory wanted and has (464 R4), each None unless well formed, as an older factory's file has
    none: `mem_wanted`, a whole number of 0 or more; `mem_has`, of 1 or more; `mem_parts`, an
    object of which only `MEMORY_PARTS` are kept, each a whole number of 0 or more; and
    `mem_critical`, a bool. And whose memory it is (468 R14), each None unless well formed:
    `mem_own`, a whole number of 0 or more; `mem_outside`, `{name, bytes}`, its name a non-empty
    string once its C0 and C1 control characters are dropped, cut to `PROCESS_NAME_CUT`, its
    bytes a whole number of 0 or more."""
    try:
        data = json.loads(text)
    except ValueError:
        return None
    if not isinstance(data, dict) or _run_time(data.get("at")) is None:
        return None
    pressure, load, cores, stalled = (data.get(k) for k in ("pressure", "load", "cores", "stalled"))
    if isinstance(load, bool) or not isinstance(load, int | float) or not 0 <= load < 1e9:
        load = None
    wanted, has, parts, critical = (
        data.get(k) for k in ("mem_wanted", "mem_has", "mem_parts", "mem_critical")
    )
    if isinstance(parts, dict):
        parts = {k: parts[k] for k in MEMORY_PARTS if _whole(parts.get(k)) and parts[k] >= 0}
    return {
        "pressure": pressure if isinstance(pressure, bool) else None,
        "at": data["at"],
        "load": load,
        "cores": cores if _whole(cores) and cores >= 1 else None,
        "stalled": stalled if isinstance(stalled, bool) else None,
        "mem_wanted": wanted if _whole(wanted) and wanted >= 0 else None,
        "mem_has": has if _whole(has) and has >= 1 else None,
        "mem_parts": parts if isinstance(parts, dict) else None,
        "mem_critical": critical if isinstance(critical, bool) else None,
        "mem_own": own if _whole(own := data.get("mem_own")) and own >= 0 else None,
        "mem_outside": _outside_of(data.get("mem_outside")),
    }


# The longest process name a reading keeps (468): `factory.py`'s `PROCESS_NAME_CUT`.
PROCESS_NAME_CUT = 64


def _outside_of(value: object) -> dict | None:
    """A reading's `mem_outside`, cleaned (468 R14), or None for one that won't read."""
    if not isinstance(value, dict) or not isinstance(value.get("name"), str):
        return None
    name = CONTROL_RE.sub("", value["name"])[:PROCESS_NAME_CUT]
    size = value.get("bytes")
    if not name or not _whole(size) or size < 0:
        return None
    return {"name": name, "bytes": size}


# The parts of memory wanted a reading may name (464 R4), as `machine_pool.py`'s `figures_of()`
# names them: in use, compressed, the compressor's own pages, and swapped.
MEMORY_PARTS = ("in_use", "compressed", "compressor", "swapped")


# The newest Claude Code release whose Bash rule matching was rechecked, and the record of the
# `claude` the newest per-command session ran under, in the git common dir (425), for `status`.
RULES_MATCH_CONFIRMED = (2, 1, 346)
# The `claude` version the newest per-command session ran under, in the git common dir: written by
# `command_slots()` from the version it already read, read by `start` and `status`; and `told`,
# the version an agent's exit last said the note for (`rules_told()`, 487).
CLAUDE_SEEN = "sdlc-factory-claude-seen.json"


def rules_note(version: object) -> str | None:
    """The one line saying a `claude` version, as dotted text, is newer than
    `RULES_MATCH_CONFIRMED`, with the person's recheck; None for one no newer, or that won't read.
    `factory.py` and `run_records.py` hold the same source. Pure."""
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
    and `run_records.py` hold the same source. Pure."""
    try:
        data = json.loads(text)
    except ValueError:
        return None
    return rules_note(data.get("version")) if isinstance(data, dict) else None


# 602: the last warning a host's remote printed on an `SDLC-REMOTE-WARN:` line (a budget running
# low), in the git common dir: written by `factory.py`'s `_held_run()`, `{text, remote, at}`, and
# removed by the next remote run that prints none; read by `status`. Its text is cut to
# `WARNING_CUT` characters, its control characters dropped.
REMOTE_WARNING = "sdlc-factory-remote-warning.json"
WARNING_CUT = 300
REMOTE_KEY_RE = re.compile(r"[a-z][a-z_]*")
CONTROL_RE = re.compile(r"[\x00-\x1f\x7f-\x9f]")


def read_remote_warning(text: str) -> dict | None:
    """`REMOTE_WARNING`'s JSON text as `{text, remote, at}`, or None for one that won't read: not
    an object, a `text` empty, longer than `WARNING_CUT` or holding a control character, a
    `remote` that isn't a `[commands]` key's shape, or an `at` that isn't a run time. Pure."""
    try:
        data = json.loads(text)
    except ValueError:
        return None
    if not isinstance(data, dict):
        return None
    said, remote, at = data.get("text"), data.get("remote"), data.get("at")
    if not isinstance(said, str) or not said.strip() or len(said) > WARNING_CUT:
        return None
    if CONTROL_RE.search(said):
        return None
    if not isinstance(remote, str) or not REMOTE_KEY_RE.fullmatch(remote):
        return None
    if _run_time(at) is None:
        return None
    return {"text": said, "remote": remote, "at": at}


def _seconds_of(value: object) -> float:
    if isinstance(value, bool) or not isinstance(value, int | float) or value < 0:
        return 0.0
    return float(value)


def machine_waits(text: str) -> list[dict]:
    """`MACHINE_WAITS`' rows, in order (359 R11): each with its `step` (`unknown` when it names
    none), `kind` (None when it names none), `since` and `until` as datetimes, the seconds under
    each of `WAIT_CAUSES`, and `took` (None when it says neither). A row whose `pool` and
    `memory` are both missing or no number counts its whole span as `unknown`; one without both
    times, or with them out of order, is passed over. Never raises."""
    out = []
    for row in _json_rows(text):
        since, until = _run_time(row.get("since")), _run_time(row.get("until"))
        if not (since and until and since <= until):
            continue
        pool, memory = _seconds_of(row.get("pool")), _seconds_of(row.get("memory"))
        span = (until - since).total_seconds()
        out.append({
            "step": row["step"] if isinstance(row.get("step"), str) else "unknown",
            "kind": row["kind"] if isinstance(row.get("kind"), str) else None,
            "since": since, "until": until, "pool": pool, "memory": memory,
            "unknown": 0.0 if pool or memory else span,
            "took": row["took"] if isinstance(row.get("took"), bool) else None,
        })  # fmt: skip
    return out


def _number(value: object) -> float | None:
    """A number of 0 or more, as a float; None for anything else, a bool included."""
    if isinstance(value, bool) or not isinstance(value, int | float) or value < 0:
        return None
    return float(value)


def _whole_or_none(value: object) -> int | None:
    return value if _whole(value) and value >= 0 else None


def machine_use(text: str) -> list[dict]:
    """`MACHINE_USE`'s rows, in order (360 R9): each with its `step` (`unknown` when it names
    none), `kind` and `level` (None when not named), `since` and `until` as datetimes, `wall`
    and `cpu` seconds, and `peak_kb`, `share`, `weight`, `nested` and `pool`, each a whole number
    or None when missing or not one. A row without both times, with them out of order, or whose
    `wall` or `cpu` is missing, negative or no number, is passed over. A measure, never a
    verdict: nothing vouches for it. Never raises."""
    out = []
    for row in _json_rows(text):
        since, until = _run_time(row.get("since")), _run_time(row.get("until"))
        wall, cpu = _number(row.get("wall")), _number(row.get("cpu"))
        if not (since and until and since <= until) or wall is None or cpu is None:
            continue
        out.append({
            "step": row["step"] if isinstance(row.get("step"), str) else "unknown",
            "kind": row["kind"] if isinstance(row.get("kind"), str) else None,
            "level": row["level"] if isinstance(row.get("level"), str) else None,
            "since": since, "until": until, "wall": wall, "cpu": cpu,
            **{k: _whole_or_none(row.get(k)) for k in ("peak_kb", "share", "weight", "nested",
                                                       "pool")},
        })  # fmt: skip
    return out


def use_by_step(rows: list[dict]) -> dict[str, dict]:
    """`machine_use()`' rows summed by step, in the order each step first appears (360 R10), the
    one sum close's `Sdlc-Use` and the retrospective build on: `runs`; `wall` and `cpu`, summed;
    `share_s`, core-seconds given (`share` times `wall`), and `slots_s`, slot-seconds held
    (`weight` times `wall`), each over the rows that name it; and `peak_kb`, the largest known,
    else None. Never adds one step into another: a check inside an agent's session is in both
    rows, and summing them would count its seconds twice."""
    out: dict[str, dict] = {}
    for row in rows:
        s = out.setdefault(row["step"], {"runs": 0, "wall": 0.0, "cpu": 0.0, "share_s": 0.0,
                                         "slots_s": 0.0, "peak_kb": None})  # fmt: skip
        s["runs"] += 1
        s["wall"] += row["wall"]
        s["cpu"] += row["cpu"]
        s["share_s"] += (row["share"] or 0) * row["wall"]
        s["slots_s"] += (row["weight"] or 0) * row["wall"]
        if row["peak_kb"] is not None:
            s["peak_kb"] = max(s["peak_kb"] or 0, row["peak_kb"])
    return out


def machine_spans(rows: list[dict]) -> dict[str, list[tuple[datetime, datetime]]]:
    """`machine_waits()`' rows as spans by cause, for close's splits: each row's span laid out as
    `pool` first, then `memory`, each its share of the span by its seconds. A row with neither is
    no span: its time is no cause's."""
    out: dict[str, list[tuple[datetime, datetime]]] = {"pool": [], "memory": []}
    for row in rows:
        total = row["pool"] + row["memory"]
        if not total:
            continue
        cut = row["since"] + (row["until"] - row["since"]) * (row["pool"] / total)
        if row["pool"]:
            out["pool"].append((row["since"], cut))
        if row["memory"]:
            out["memory"].append((cut, row["until"]))
    return out


# Autopilot's run lock (216 R1), in the git common dir, held by `autopilot --run` for its whole
# life on an open descriptor, as `train --run` holds its own; its children are told by
# `AUTOPILOT_RUN_ENV`, which names the lock file. `--by autopilot` is accepted only while that env
# names this repo's lock and another process holds it (`autopilot_running()`, R2), so no skill, no
# person and no other loop can record a call as autopilot's.
AUTOPILOT_RUN_LOCK = "sdlc-factory-autopilot-run.lock"
# The run's state, beside `TRAIN_STATE` in the git common dir, never in a tree: the bounds as
# approved, the base branch's `[autopilot]` fixed at `--begin`, and every change and call.
AUTOPILOT_STATE = "sdlc-factory-autopilot.json"
# Where the eval and the review write, uncommitted: a folder that ignores itself, so a run never
# dirties a checkout and needs nothing of setup.
REPORTS = Path(".sdlc") / "reports"
# The supervisor's design notes, never committed. A seed's, `<id>.md` in this folder of the main
# checkout, are written when it is filed (545), beside `SEEDS` and never in it, where each folder
# reads as a draft, and never in the register: they move with the change that takes the seed and
# are removed with the entry. A change's are one file in its own checkout (486), which its spec
# runs read. Only the functions `test_nothing_else_names_the_notes` lists touch either, and the
# factory script reads two fixed shapes in them, a spike mark and a spike's heading (608), and
# nothing else of what they say.
FILED_NOTES = REPORTS / "notes"
CHANGE_NOTES = REPORTS / "notes.md"
# The two files of a run's report folder the board serves, by the names its route takes.
AUTOPILOT_FILES = ("escalations", "summary")
# `autopilot.py`'s weight for a signal kind its weights don't name.
RISK_OTHER = 1
AUTOPILOT_TIME = "%Y-%m-%dT%H:%M:%SZ"


def joined_notes(texts: list[str]) -> str:
    """Several design notes as one text, in the order given, a blank line between them, one alone
    byte for byte. A text the joined ones already hold whole is skipped, so notes that several
    seeds repeat are kept once and joining again changes nothing. Compared by whole lines: a short
    text inside a longer line isn't held, since the file it came from is removed after."""
    out = ""
    for text in texts:
        body = text.strip("\n")
        if not out.strip("\n"):
            out = text
        elif body and f"\n{body}\n" not in "\n" + out.strip("\n") + "\n":
            out = out.rstrip("\n") + "\n\n" + text
    return out


def review_debt(state: dict) -> dict:
    """The run's review debt (245), the sum over its calls of each kind's weight, every call
    counted once by its kind, change and id."""
    weights = state["config"]["debt_weights"]
    seen, by_kind = set(), {}
    for call in state.get("calls") or []:
        key = (call.get("kind"), call.get("change"), call.get("id"))
        if key in seen or call.get("kind") not in weights:
            continue
        seen.add(key)
        by_kind[call["kind"]] = by_kind.get(call["kind"], 0) + weights[call["kind"]]
    return {"spent": sum(by_kind.values()), "limit": state["config"]["debt"], "by_kind": by_kind}


def change_risk(state: dict) -> dict:
    """The run's change risk (245) over the changes it landed, each one's signal kinds' weights
    summed, each kind once (`impact` at its weight only for a breaking impact), times `pushed` when
    its close pushed and `stacked` when its train held more."""
    weights = state["config"]["risk_weights"]
    by_change = {}
    for name, mine in (state.get("changes") or {}).items():
        if mine.get("place") != "landed":
            continue
        total = 0.0
        for kind in sorted({k for k, _ in mine.get("signals") or []}):
            texts = [t for k, t in mine["signals"] if k == kind]
            said = {impact_now(t.removeprefix("impact: ")) for t in texts}
            if kind == "impact" and "breaking" not in said:
                total += RISK_OTHER
            else:
                total += weights.get(kind, RISK_OTHER)
        if mine.get("pushed"):
            total *= weights["pushed"]
        if mine.get("stacked"):
            total *= weights["stacked"]
        by_change[name] = round(total, 2)
    spent = round(sum(by_change.values()), 2)
    return {"spent": spent, "limit": state["config"]["risk"], "by_change": by_change}


def _stamp_ok(value: object) -> bool:
    if not isinstance(value, str):
        return False
    try:
        datetime.strptime(value, AUTOPILOT_TIME)
    except ValueError:
        return False
    return True


def autopilot_state(text: str) -> tuple[dict | None, str | None]:
    """Autopilot's state as the board's band reads it: `(state, None)`, or `(None, why)` when the
    text isn't a JSON object, or lacks or garbles a field the band reads: `id`, `started`,
    `bounds`, `config` (with its budgets' limits and weights, `pushed` and `stacked` among the
    risk's), `waves`, `changes` (each with its `name`, `worktree` and `place`, and its `signals`,
    when it has any, as `[kind, text]` pairs), `calls`, and `ended` when present."""
    try:
        state = json.loads(text)
    except ValueError as e:
        return None, f"autopilot's state won't parse: {e}"
    if not isinstance(state, dict):
        return None, "autopilot's state isn't a JSON object"
    want = {"id": str, "bounds": dict, "config": dict, "waves": list, "changes": dict,
            "calls": list}  # fmt: skip
    for key, kind in want.items():
        if not isinstance(state.get(key), kind):
            return None, f"autopilot's state has no {key} the board can read"
    if not _stamp_ok(state.get("started")):
        return None, "autopilot's state has no started the board can read"
    cfg = state["config"]
    if not all(isinstance(cfg.get(k), dict) for k in ("debt_weights", "risk_weights")) or not all(
        isinstance(cfg.get(k), int | float) for k in ("debt", "risk")
    ):
        return None, "autopilot's state has no budgets the board can read"
    if not all(isinstance(cfg["risk_weights"].get(k), int | float) for k in ("pushed", "stacked")):
        return None, "autopilot's state has no risk weights the board can read"
    if not all(
        isinstance(m, dict)
        and all(isinstance(m.get(k), str) for k in ("name", "worktree", "place"))
        for m in state["changes"].values()
    ):
        return None, "autopilot's state has a change the board can't read"
    for mine in state["changes"].values():
        signals = mine.get("signals") or []
        if not isinstance(signals, list) or not all(
            isinstance(s, list) and len(s) == 2 for s in signals
        ):
            return None, f"autopilot's state has signals of {mine['name']} the board can't read"
    if not all(isinstance(c, dict) for c in state["calls"]):
        return None, "autopilot's state has a call the board can't read"
    if "ended" in state:
        end = state["ended"]
        if not isinstance(end, dict) or not _stamp_ok(end.get("at")):
            return None, "autopilot's state has an end the board can't read"
    return state, None


# ---------------------------------------------------------------- a seed's private folder (287)
#
# `/sdlc-factory:build <register id>` drafts a seed group in `.sdlc/reports/seeds/<lead>/` in the
# main checkout before any change exists: `entry.md` (the group's entries, in order), the draft
# `intent.md`, and for a Tier 2 the spec-writer's `runs/` records. `open-seed` writes `opened` the
# moment the change is made, then removes the folder. The board shows each folder as a card until
# then.
SEEDS = REPORTS / "seeds"
SEED_ENTRY = "entry.md"
SEED_OPENED = "opened"
# A register entry's heading, `## [<id>] [<tag>] <title>`, by its id; a heading at level one or
# two ends it, a deeper one is its own.
ENTRY_RE = re.compile(r"^##\s*\[(\d{4}-\d{2}-\d{2}-\d+)\]\s*\[[^\]]+\]")
DRAFT_TITLE_RE = re.compile(r"^# NNN — (.+?)\s*$", re.M)
ENTRY_TITLE_RE = re.compile(r"^##\s*\[[^\]]+\]\s*\[[^\]]+\]\s*(.*?)\s*$", re.M)
SEED_STATES = ("intent", "specifying", "waits", "undrafted")


# A spike on a seed (584): `factory.py spike` keeps its state in `.sdlc/reports/spikes/<id>/` of the
# main checkout, which ignores itself, and only `SPIKE_RECORDS` outlives the spike's end, one row a
# spike. `open-seed` carries those rows into the change's `SPIKE_ROWS`, which close reads
# (`spike_rows()`) for `Sdlc-Spike`'s `seed*` keys. A row holds `SPIKE_ROW_KEYS` and nothing else:
# numbers and names, no question, path or session id.
SPIKES = REPORTS / "spikes"
SPIKE_RECORDS = "records.jsonl"
SPIKE_ROWS = Path("runs") / "spike.jsonl"
SPIKE_ROW_KEYS = ("seed", "started", "ended", "kept", "base", "figures", "why")


def spike_rows(text: str) -> list[dict]:
    """The rows of a spike record (`SPIKE_RECORDS` or a change's `SPIKE_ROWS`), in order: each line
    a JSON object with a `seed` and a boolean `kept`, its keys among `SPIKE_ROW_KEYS`; any other
    line is skipped."""
    rows = []
    for line in text.splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if (
            isinstance(row, dict)
            and isinstance(row.get("seed"), str)
            and isinstance(row.get("kept"), bool)
            and set(row) <= set(SPIKE_ROW_KEYS)
        ):
            rows.append(row)
    return rows


def seed_entries(text: str) -> list[tuple[str, str]]:
    """A seed folder's `entry.md` as `(id, text)` pairs, in order."""
    found: list[tuple[str, list[str]]] = []
    for line in text.splitlines():
        if m := ENTRY_RE.match(line):
            found.append((m.group(1), []))
        if found:
            found[-1][1].append(line)
    return [(i, "\n".join(lines).strip() + "\n") for i, lines in found]


def _draft_tier(text: str) -> str | None:
    """The `tier:` line of a draft's frontmatter, as text, as `factory.py`'s `frontmatter()`
    reads it; None without one."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    for line in lines[1:]:
        if line.strip() == "---":
            break
        key, sep, value = line.partition(":")
        if sep and key.strip() == "tier":
            return value.strip()
    return None


def seed_draft(folder: Path, now: float) -> dict | None:
    """A seed folder's card: None with no `entry.md` (as `factory.py`'s `_other_folders()` skips
    one) or with `opened` (the change it opened has its own card). Else `seed` (the folder's lead),
    `ids` (`entry.md`'s, in order), `title` (the draft's `# NNN — <title>`, else the lead entry's
    heading title), `tier` (the draft's `tier:` line, as text), `state` and `since`, and
    `problems`, one line for each file that won't read. `state` is one of SEED_STATES, by the rule
    `specifying()` applies to a change: `intent` with no draft; `specifying` while a spec-writer
    session runs, a first draft or a revision, by `spec_running()` (`since` when it started);
    `waits` for a Tier 1's draft, or a Tier 2's
    `runs/spec-draft.md`; else `undrafted`. A draft whose tier won't read follows a Tier 2's rule.
    Never raises on a file's contents."""
    if not (folder / SEED_ENTRY).is_file() or (folder / SEED_OPENED).exists():
        return None
    problems: list[str] = []

    def read(rel: str) -> str | None:
        path = folder / rel
        if not path.is_file():
            return None
        try:
            return path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as e:
            problems.append(f"{rel} couldn't be read: {e}")
            return None

    entries = seed_entries(read(SEED_ENTRY) or "")
    draft = read("intent.md")
    m = DRAFT_TITLE_RE.search(draft or "")
    lead = ENTRY_TITLE_RE.search(entries[0][1]) if entries else None
    title = m.group(1) if m else lead.group(1) if lead else ""
    tier = _draft_tier(draft) if draft is not None else None
    since = None
    if not (folder / "intent.md").exists():
        state = "intent"
    elif tier is not None and tier != "2":
        state = "waits"
    else:
        # Read through `read()` too, so a file that won't decode is still a problem on the card.
        if (read(SPEC_SESSIONS.as_posix()) or "").split():
            read(COSTS.as_posix())
        if (started := spec_running(folder, now)) is not None:
            state, since = "specifying", started
        elif (folder / SPEC_DRAFT).is_file():
            state = "waits"
        else:
            state = "undrafted"
    return {"seed": folder.name, "ids": [i for i, _ in entries], "title": title, "tier": tier,
            "state": state, "since": since, "problems": problems}  # fmt: skip


def seed_drafts(
    home: Path, now: float, standing: dict[str, str | None] | None = None
) -> list[dict]:
    """Every seed folder under the main checkout's SEEDS that is still a draft (`seed_draft()`), in
    name order; none when the folder isn't there or won't list. `standing` is the register's, the
    caller's to read (846 R10): each open entry's id to the open change taking it, or None. With
    it, each card's `gone` is one `{id, by}` for each of its ids the standing lacks (`by` None) or
    an open change takes (`by` that change), its `holds` the rest, or none once its lead has gone,
    and a card whose ids have all gone is left out. With no standing, a register that wasn't read,
    every card is kept, `gone` empty and `holds` its ids. Nothing is deleted."""
    try:
        folders = sorted(p for p in (home / SEEDS).iterdir() if p.is_dir())
    except OSError:
        return []
    cards = []
    for card in (seed_draft(f, now) for f in folders):
        if card is None:
            continue
        gone = [] if standing is None else [
            {"id": i, "by": standing.get(i)} for i in card["ids"]
            if i not in standing or standing[i] is not None
        ]  # fmt: skip
        if gone and len(gone) == len(card["ids"]):
            continue
        left = {g["id"] for g in gone}
        lead_gone = bool(card["ids"]) and card["ids"][0] in left
        holds = [] if lead_gone else [i for i in card["ids"] if i not in left]
        cards.append({**card, "gone": gone, "holds": holds})
    return cards
