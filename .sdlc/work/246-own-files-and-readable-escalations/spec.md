---
id: 246
slug: own-files-and-readable-escalations
kind: spec
created: 2026-12-04
updated: 2026-12-04
---

# 246 — Ship stages only the change's own files, and an escalation always shows its reasons · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

**Ship's staging (2026-12-04-18)**

1. **R1.** `sdlc.py ship` stages every tracked path the checkout has uncommitted, as it does today
   but `--leave`, every path under the change's own folder (untracked ones included), and each
   `STATE_FILES` path its `new` wrote. An untracked path outside those is staged only when named by
   a new, repeatable `--add PATH`. `test_ship_stages_an_untracked_file_only_when_added`
   (`tests/test_sdlc.py`) fails if an untracked `drafts.py` named by `--add` isn't staged, or if
   the change folder's untracked `entries.md` or `.sdlc/last-id` isn't.
2. **R2.** An untracked path outside the change's own files that neither `--add` nor `--leave`
   names makes `ship` refuse before its first write: `intent.md` is unchanged, nothing is staged,
   and the ship marker stays. The refusal names each such path and both flags.
   `test_ship_refuses_an_untracked_file_nothing_claims_before_any_write` writes a stray
   `tool.lock`, and fails if `ship` exits 0, stages anything or stamps the intent.
3. **R3.** `--add` refuses before any write when it names a path that isn't such an untracked path
   (a tracked file, a path in the change's folder, a misspelling, a directory), or a path `--leave`
   names too. `test_an_added_path_that_is_not_an_unclaimed_untracked_file_refuses` is parametrized
   over the five cases and fails if any of them exits 0.
4. **R4.** Ship's `git add` still names each path after `--`, and never passes `-A`, `.` or a
   directory. `test_ship_adds_named_paths_only` records `_git_err`'s arguments and fails on any of
   those.
5. **R5.** `sdlc.py preflight` gains a part, `untracked`: the untracked paths outside the change's
   folder and `STATE_FILES`, as `git status --porcelain -z --untracked-files=all` names them and in
   its order. It is empty when there are none, and never adds a problem.
   `test_preflight_lists_untracked_paths_outside_the_change` (`tests/test_preflight.py`) fails if a
   stray `tool.lock` is missing from it, or if the change folder's own untracked file is in it.
6. **R6.** `skills/ship/SKILL.md`'s check for unrelated work reads `preflight`'s `untracked` part
   and asks about each path in it. Step 6 passes `--add PATH` for each path the person keeps and
   `--leave PATH` for each they set apart, and no sentence still says `ship` stages everything the
   checkout has uncommitted. Two checks cover this. `tests/test_skills.py`'s rule tests pass with
   the new flag, and a new test there, `test_ship_skill_names_untracked_and_add`, fails if the skill
   names neither `untracked` nor `--add`, or still says ship stages everything uncommitted.

**The factory's landing**

7. **R7.** `land`'s ship step passes `--add` for each untracked path, outside the change's folder
   and `STATE_FILES`, that the newest build round's snapshot names (`build/round-N.files`, where N
   is `build_round()`). Any other such path, a stray written after the snapshot, refuses the ship
   step through `_land_refused()`, naming it, as a ship by hand does: a stray left in the
   worktree would stop the train at its next step and at close anyway (revised at ship, finding
   F8). `test_land_commits_the_builds_new_file_and_refuses_a_stray` (`tests/test_land.py`) writes
   `drafts.py` before the snapshot and `tool.lock` after it. It fails if the landing goes on with
   `tool.lock` there, or if, once it is removed, the change's commit lacks `drafts.py`.
8. **R8.** When a landing finds an untracked path outside the change's own files and there is no
   snapshot for the newest build round, it refuses its ship step through `_land_refused()`. The
   refusal names the paths, and nothing is staged or stamped. Two tests check this.
   `test_land_without_a_snapshot_refuses_an_untracked_path` fails if the landing goes on. A rerun
   case added to `test_land_commits_the_builds_new_file_and_refuses_a_stray` fails if the rerun
   after a failed commit (`_commit_failed()`) passes different flags.

**Readable escalations (2026-12-04-19)**

9. **R9.** `escalation_reasons()` reads a reason line wrapped in one pair of backticks as the same
   line unwrapped. That holds whether the whole line is wrapped (`` `- ESCALATED: look: x — y` ``)
   or only what follows its bullet (`` - `ESCALATED: look: x — y` ``). The reason's text drops
   only the wrapping backticks, and keeps any backticks inside it.
   `test_a_backticked_look_line_is_a_reason` (`tests/test_factory_decisions.py`) fails today: the
   reason list is empty, and `decisions` files no look line.
10. **R10.** `approver_weighing()` reads a backticked `- ESCALATED:` line for a default (`D` and its
    number) in both wrapped forms, along with the `OPTION` and `WHY` lines under it.
    `test_a_backticked_escalated_default_is_weighed` fails if the default is missing from
    `escalated`.
11. **R11.** `scripts/factory_records.py`'s `reasons()` reads both wrapped forms exactly as
    `escalation_reasons()` does. The backticked lines are added to the test that pins the two, which
    fails if the copies differ on them.
12. **R12.** An ESCALATE decision with no reason the script can read is a stop in `verdicts`. A
    decision has no readable reason when it has none of these: an open blocking or default line in
    the ledger, an escalated default in `approver_weighing()`, a `gate` or `look` reason in
    `escalation_reasons()`, or a `## Reconsider the approach` section. The stop is `next: stop`
    with a new problem, `NO_REASON`. The approver may mend it once a round (`way: mend`); once that
    mend is spent, the way is `rerun`. It is never `done`, so the change never reaches
    `/sdlc-factory:decide` with nothing to decide. Two tests in `tests/test_factory_loop.py` check
    it. `test_an_escalate_with_no_reason_it_reads_is_a_stop` fails today. Its pair,
    `test_an_escalate_with_one_look_reason_is_done`, fails if one readable look reason, or a
    `## Reconsider the approach` section alone, is reported as a stop.

## Design

**What a change owns.** One function in `sdlc.py`, `_own_untracked(tree, path)`, splits the
untracked (`??`) entries from `_status_entries()` into two lists:

- *own*: paths under the change's folder (`path` relative to `tree`, compared `as_posix()` with a
  trailing slash), and the paths `STATE_FILES` names under `.sdlc/`;
- *unclaimed*: every other untracked path.

Tracked entries (anything but `??`) are the change's diff, as today. This change doesn't try to
tell a stray edit to a tracked file from a real one.

**Ship.** `cmd_ship()` takes `--add` beside `--leave`. It refuses when an `--add` path isn't in
*unclaimed*, or is named by `--leave` too (R3), and when a path in *unclaimed* is named by neither
(R2). Those checks sit with the existing `--leave` checks, before `stamp_shipped`, so every refusal
still comes before the first write. `_stage_change(tree, leave, add)` then adds the tracked
entries except `leave`, plus *own* and `add`, named after `--` and never through `-A` (R1, R4). The
`staged` lines it prints are unchanged.

**Preflight.** `cmd_preflight()` gains `"untracked"`, the *unclaimed* list (R5). AGENTS.md says a
new list ship needs is a new part of `cmd_preflight()`, and this is one. It only reads git, so
`preflight` stays read-only. Ship's existing check for unrelated work shows the list, and Step 6
turns the person's answers into `--add` and `--leave` flags (R6). Ship's WAIT, its question and
its preview are unchanged.

**Landing.** At both of its `_sdlc(["ship", ...])` calls, `landing.py`:

1. reads the worktree's `??` entries with its own `_status_entries()`, and drops the change's
   folder and `STATE_FILES`. That is the factory's own copy of the name, pinned to core's by a test
   like the others.
2. reads `read_snapshot(folder, build_round(folder))`. Each remaining path the snapshot names goes
   to `--add`; any other path refuses through `_land_refused()`, naming it (R7).
3. when paths remain and there is no snapshot, refuses through `_land_refused()` before ship runs
   (R8).

The snapshot is the build as the reviewers and the gate judged it. A file a tool wrote after it,
like the lock file in the bug, was never reviewed, so it is never committed. The landing refuses
it, naming it, as a ship by hand does. Leaving it out was the first design, but ship's review
found (F8) that a stray left in the worktree stops the train anyway: every later step's
`_amend_record()` refuses anything dirty outside the change's folder, and close refuses an
untracked file before it merges. So the person decides at the first step, before anything is
written: remove the stray, or add it to the change. Close itself is untouched.

**Reading escalations.** `REASON_RE` and `ESCALATED_RE` in `factory.py`, and `REASON_RE` in
`factory_records.py`, accept the two wrapped forms and no other leading punctuation, so a quoted
example in prose still isn't a reason (R9 to R11). The plan picks between a widened regex and one
small helper that unwraps a line. Either way the core copy stays identical and pinned, and the
capture groups that callers read keep their numbers.

**The backstop.** `run_state.loop_state()` already holds the decision and the ledger. After
`uncarried()`, a new `unreasoned(folder, ledger, decision)` returns `[factory.NO_REASON]` when the
decision is ESCALATE and it has no readable reason, as R12 defines one. The problem goes into
`problems` and into `mendable["approver"]`, as `UNCARRIED` does, so the existing once-a-round mend
asks the approver again with the problem's text in front of it. `NO_REASON` says what shape is
wanted: "decision.md is ESCALATE with no reason the script reads: give each reason its own
`- ESCALATED:` line with its kind, never inside backticks". `approver.md` isn't edited: the script
reads what it is given, and refuses what it can't read.

**Boundaries.** The change always stages its own folder, its own diff and the files its steps
wrote, and always names an untracked file it leaves out. In a ship by hand, it asks first about any
other untracked file, through ship's check for unrelated work. It never uses `git add -A`. It
doesn't change close's or resolve's staging as 243 left them, ship's WAIT, how a tracked edit is
staged, or `approver.md`.

## Contracts touched

- **Staging names its paths** (the intent's Constraints; `_stage_change()`'s docstring): paths
  still go after `--`, never `-A`, `.` or a directory (R4).
- **Ship's refusals come before the first write** (`cmd_ship()`'s docstring): the new checks sit
  with the `--leave` checks, before `stamp_shipped` and before the ship marker is removed (R2, R3).
- **Writes before a WAIT** (AGENTS.md): no new one. Ship stages after its WAIT, as today, and
  `preflight` writes nothing new.
- **A new list ship needs is a new part of `cmd_preflight()`** (AGENTS.md, *Ship*): `untracked` is
  that part, and `preflight` stays in `READ_ONLY`.
- **Narrow `allowed-tools`** (`tests/test_skills.py`): ship's existing rule for `sdlc.py ship`
  covers the new flag. Its bash blocks stay plain commands, and which path goes where is decided in
  the skill's prose and the person's answer, never in bash logic.
- **Only the named steps push** (`test_only_the_named_steps_push`): neither ship nor the landing
  pushes. Nothing here moves a push.
- **The factory never imports `sdlc.py`; core's copies of factory parsing live in
  `factory_records.py` alone, pinned** (AGENTS.md, *The factory*): the landing calls ship as a
  subprocess through `sdlc_path()`, which refuses an `sdlc` of any other version, so the
  `sdlc.py` it calls always knows `--add`. `REASON_RE`'s copy changes in step with the factory's
  under its pin, and the landing's copy of `STATE_FILES` gets a pin of its own.
- **Landing is the one place the factory commits** (AGENTS.md): it still commits only through
  `sdlc`'s own `ship`, and only the paths it passes change.
- **`verdicts` decides from the rounds alone, reading no state file but `runs/mended` and the
  vouched `runs/parked.md`** (AGENTS.md; `run_state.py`'s docstring): the backstop reads only
  `decision.md` and the ledger, which `loop_state()` already reads.
- **A run mends once a round for each role** (AGENTS.md): `NO_REASON` joins
  `mendable["approver"]`, and its mend is spent through `runs/mended`, like `NO_DECISION` and
  `UNCARRIED`.
- **Agents that judge have no Write** (AGENTS.md): unchanged. The approver's mend is a fresh reply,
  and the script still writes the ledger.
- **The scripts run on Windows** (`tests/test_windows.py`): paths come from the `-z` status listing
  and are compared as git prints them, and the change's folder is compared `as_posix()`. New tests
  that need no shebang fake are marked `portable`.
- **Nothing about a project or a workspace** (`tests/test_nothing_local.py`): test data uses
  neutral names (`drafts.py`, `tool.lock`, `reopen-drafts`).
- **The skills' cases** (AGENTS.md, *The skills' cases*): the diff reaches `skills/ship/`, so its
  cases are due. They are a paid run, so they are the person's, in Verification.

No invariant has to change.

## Alternatives rejected

- **Leave an unclaimed untracked file out silently in a ship by hand.** A new test or module the
  person wrote would miss the commit unseen: the gate runs in the worktree, where the file still
  exists. Refusing and naming the file costs one answer.
- **Refuse in the factory's landing as well.** Any tool that writes a lock file during the gate
  would stop every unattended landing. The snapshot is a record of what was reviewed, so leaving
  everything else out and naming it is safe there.
- **Judge "untracked since the branch began" by modification times.** Rebases, checkouts and copies
  reset them, and git keeps no record to check them against.
- **Stage untracked files under the directories the diff touches.** A lock file in the repo root,
  or beside a changed file, would pass; that is the bug's own case.
- **Rely on `.gitignore`.** It is the host's file; the plugin can't know every tool's files, and the
  bug says one got through.
- **Take the builder sessions' recorded calls as the record of what the change wrote.**
  `session_calls()` reads Bash calls alone, so a file written any other way would be missed, while
  the snapshot already holds every path the reviewed build touched.
- **Only a rule in `approver.md` against backticks.** A prompt is advice, and the next approver can
  still wrap a line, so the script has to read what it gets. A rule alone would also still let an
  ESCALATE whose reasons the script can't read be treated as having nothing to decide.
- **Only the backstop (R12), without reading backticks.** Every wrapped line would cost a mend
  round, for a shape the script can read with certainty.
- **Read any leading punctuation before `- ESCALATED:`.** A blockquote or a quoted example in the
  approver's prose would become a reason the person has to clear. Only the two wrapped forms are
  read.
- **Wait for 243.** It has already landed in this branch's base.

## Verification

```bash
./check.sh
```

Healthy: `ruff check` and `ruff format --check` are clean, every test passes (the new ones and the
updated ship tests among them), and `claude plugin validate --strict` passes.

```bash
uv run --group dev pytest -q tests/test_sdlc.py tests/test_preflight.py -k "ship or untracked"
uv run --group dev pytest -q tests/test_land.py -k "stray or snapshot"
uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_factory_loop.py -k "backtick or reason"
uv run --group dev pytest -q tests/test_modules.py tests/test_skills.py
```

Healthy: all pass. Run against today's code, R2's, R9's and R12's tests fail the way the bugs
describe: the stray file is staged, the reason list is empty, and `verdicts` says `done`.

The person's own checks, none of them a requirement's check:

- Run the ship skill's cases with `uv run --quiet --script scripts/sdlc.py run-cases`. It is a paid
  run, and its result goes on `findings.md`'s `Skill evals:` line.
- A manual pass: in a scratch change's worktree, write `tool.lock` and run `/sdlc:ship`. Step 0
  should name `tool.lock`. Answering that it is set apart passes `--leave tool.lock`, and
  `git status --short` afterwards shows it unstaged, as `?? tool.lock`.
- A manual pass on a factory change: write a stray file after its last build, land the change, and
  check that the landing refuses at its commit step naming the file, with nothing staged.

