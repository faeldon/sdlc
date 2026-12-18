---
id: 435
slug: flag-a-factory-change-idle-at-a-supervisor-step
kind: spec
created: 2026-12-18
updated: 2026-12-18
---

# 435 — Flag a factory change left idle at a supervisor step · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

1. R1. **The busy lock.** For their whole life, `factory.py agent` (with a change id), `gate`, `check` and `precheck` each hold a lock named `sdlc-factory-busy-<change>.<token>.lock` in the git common dir. It is held on an open descriptor, so the OS frees it however the process ends, and the process removes its own file on a normal exit. The lock is taken before any wait for machine slots, so a step queued for slots counts as live. Check: `tests/test_factory_sweep.py::test_a_running_step_holds_its_busy_lock`. It runs a stand-in `claude` that blocks, and fails if no busy lock for the change is held while the stand-in runs, or if one is still held or its file is still there after the stand-in exits.
2. R2. **The owed record.** Each of these factory commands, when it ends on a change at `stage: build`, writes `runs/owed.md`: `agent`, `gate`, `check`, `precheck`, `tell`, `move`, `amend`, `upgrade`, `restart`, `park`, and `verdicts --record`. It also writes it when the command ends with a `problem`. The record is `run_state.loop_state(root, ident, None)`'s reading at that moment. Its lines are `NEXT:` (the step, or `mend` for a stop whose way is `mend`), `ROUND:`, `OWED:` (`supervisor`, `person` or `wait`, by `owed_by()`), `BY:` (the command and its task or role) and `AT:` (a UTC stamp). Check: `tests/test_factory_sweep.py::test_each_writer_leaves_the_owed_record`, parametrized over the commands named here. It fails if any of them leaves no record, or a record whose `NEXT:` differs from what `verdicts` prints right after.
3. R3. **Whose step it is.** `owed_by()` returns `person` for `decide`, for `spec` with `written` true, and for a stop whose way isn't `mend` once `runs/stopped.md` records it. It returns `wait` for `parked` and `done`. Every other step returns `supervisor`: `build`, `gate`, `fix`, `review`, `arbitrate`, `rework`, `approve`, `direct`, `move`, `amend`, `upgrade`, `spec` not yet written, `precheck`, `handback`, a `mend` stop, and any stop `stopped.md` doesn't hold yet. Check: `tests/test_factory_sweep.py::test_owed_by_covers_every_step`, which runs over `STEPS` and fails on a step with no answer, or on any answer other than the ones listed here.
4. R4. **Nothing reads the record back.** No loop step reads `runs/owed.md`: neither `loop_state()` nor `verdicts` nor `agent`'s task building. It is advisory, not a verdict, so it isn't vouched. Check: `tests/test_factory_sweep.py::test_the_loop_never_reads_owed`. It fails if `run_state.py`, or any function `cmd_verdicts` or `cmd_agent` calls, names `OWED`.
5. R5. **`factory.py sweep`.** A new read-only command. For each open change at `stage: build` in the repo, it prints `change`, `next` (a fresh `loop_state` reading with no `--head`), `owed`, `live`, `idle_since` and `stalled`. `live` is true when a busy lock for the change is held, false when none is, and null outside a git repo. `idle_since` is the owed record's `AT:`, or null without one. `stalled` is true only when `owed` is `supervisor`, `live` is false, and `idle_since` is more than `STALL_MINUTES` ago. It is null when `live` or `idle_since` is null, and false otherwise. Check: `tests/test_factory_sweep.py::test_sweep_lists_a_change_idle_at_gate` (a finished builder, no newer reading, an owed record older than `STALL_MINUTES`: `stalled` true at `gate`).
6. R6. **A live step is never stalled.** Check: `tests/test_factory_sweep.py::test_sweep_never_flags_a_live_session`. A busy lock is held by a child process and the owed record is days old, and the test fails if `stalled` isn't false. A second case with no git common dir fails if `stalled` isn't null.
7. R7. **A READY change shows at `handback`.** Check: `tests/test_factory_sweep.py::test_sweep_lists_a_ready_change_at_handback`. The change holds an approver's READY `decision.md` at `stage: build` with no `checks.md`, and the test fails unless `sweep` lists it stalled at `handback`, and core's `status --json` gives it a `stalled` field with step `handback`.
8. R8. **The sweep writes nothing.** `sweep` writes, creates and removes no file, and creates no lock. Check: `tests/test_factory_sweep.py::test_sweep_writes_nothing`. It snapshots the worktree's and the git common dir's file list, contents and mtimes before and after, and fails on any difference.
9. R9. **Core's reading.** `factory_records.py` gains pinned copies of `OWED`, `read_owed()`, `BUSY_NAME`/`BUSY_GLOB` and `STALL_MINUTES`. `sdlc.py` gains `busy_held(home, change)`, which tries each matching lock the way `_ticket_alive()` does: opened read-only, never created or removed. It also gains `stalled_of(rec)` beside `needs_of()`, which reads nothing itself, the clock included. It returns `{step, round, since, by, command}` (the command is `/sdlc-factory:build NNN`) only when `rec` is at `stage: build`, its mode is `factory`, its owed record says `supervisor`, `live` is false, and `now` is more than `STALL_MINUTES` past `since`. Otherwise it returns None. Check: `tests/test_stalled.py::test_stalled_of_*` (one case per condition) and `tests/test_modules.py`'s pin of the four copies against `factory.py`'s globals.
10. R10. **Autopilot's own changes.** A change whose intent has `opened_by: autopilot` is never stalled while autopilot's run lock (`AUTOPILOT_RUN_LOCK`) is held, because its loop is that change's supervisor. Check: `tests/test_stalled.py::test_autopilot_changes_are_not_stalled_while_its_loop_runs`.
11. R11. **The Stalled column and section.** `column()` returns `stalled` for an entry with `stalled` set and no `needs`, checked straight after Needs you and before Landing. `status` prints a **Stalled** section. Each line in it names the change, the step, idle since when, and `/sdlc-factory:build NNN`. `status --json` gives every open change a `stalled` field, an object or null. The board's `COLUMNS` gains `{key: "stalled", label: "Stalled"}`, and its card names the step and command, built with `textContent`. Checks: `tests/test_stalled.py::test_column_puts_a_stalled_change_in_stalled`, `::test_status_prints_a_stalled_section`, `::test_status_json_has_stalled`, `::test_board_state_carries_stalled`, and the existing `tests/test_board*.py` check that every `column()` value has a `COLUMNS` key.
12. R12. **Status stays read-only and cheap.** `status` and the board make no `claude` call, run no host command and no `factory.py`, and write nothing for this. Check: `tests/test_stalled.py::test_status_reading_writes_nothing`, which snapshots as R8 does around `status --json` with a held busy lock and a stale owed record, and the existing `test_sdlc_loads_nothing_from_plugins`.
13. R13. **The skills' lines.** The build skill tells the supervisor to run `factory.py sweep` after a context summary and before answering "what's next", and to take each stalled change's step as `verdicts` names it. The land skill says the same for a train whose loop isn't running. Each skill gets a `Bash(...)` rule for that command. Checks: `tests/test_skills.py` (every command has a rule, every rule is used), and the `checks.md` section *Skills read the sweep*, which greps both `SKILL.md` files for the line.
14. R14. **Docs.** `docs/REFERENCE.md` describes the Stalled section and column and `status --json`'s `stalled`. `plugins/factory/README.md` adds `sweep` to its commands and `runs/owed.md` and the busy lock to its records. `docs/FEATURES.md` maps `sweep`. AGENTS.md's factory paragraph adds the busy locks and `runs/owed.md` to what core reads. Checks: `tests/test_feature_map.py` (fails on an unmapped `@command`), and the `checks.md` section *Docs name the stalled reading*.
15. R15. **Windows.** No platform-only module is imported at the top of any script this change touches. The busy lock uses the existing `_try_lock`/`_unlock` and `_ticket_alive()`. Every new write passes `newline="\n"`. Check: `tests/test_windows.py`, and `tests/test_factory_sweep.py::test_busy_lock_roundtrip`, marked `portable`.

## Design

**Assumptions, checked in the code.**
- A supervisor takes each step only when a background `factory.py` process exits (build skill, Step 3, `run_in_background`).
- `runs/step.md` is written only by `verdicts --record` (`_record_step()`) and by a mend's start (`_record_mend()`).
- With per-command holds, an agent session holds no slots of its own (`agent_hold()`: "the session itself none"), so the holds can't tell a live session.
- `loop_state()` writes nothing and runs only git (`run_state.py`'s docstring), so it is safe to run at a process's exit and from a sweep.
- Core never runs or imports `factory.py`, and reads the factory's files only through `factory_records.py`'s pinned copies (AGENTS.md, *The factory*).
- `_ticket_alive()` already tries another process's lock read-only, on both platforms (`train_run_held()`, `machine_use()`).

**Two facts, each with one writer.** The missed wake-up skips only the supervisor's read. The process whose exit was missed did run to its end. So the factory records two things, and core reads both without running anything:

1. **Is anything running on the change now?** This is the busy lock (R1). It is taken by `_busy(root, change)`, a context manager in `factory.py` written like `landing.run_lock()`. The file is `sdlc-factory-busy-<change>.<token>.lock` in `_slot_dir(root)`. The dot separator keeps `012-foo`'s glob from matching `012-foo-bar` (slugs hold no dot). Each holder removes its own file as it exits. A file left by a killed process isn't held, so it reads as not live. The next `_busy` removes dead files of its own change. `sweep` and core never remove anything. `cmd_agent`, `cmd_gate`, `cmd_check` and `landing.cmd_precheck` each enter `_busy` first. Autopilot's `wave`/`intent` sessions concern no change and take none.
2. **What does the supervisor owe, and since when?** This is `runs/owed.md` (R2). `_record_owed(root, folder, by)` runs `run_state.loop_state(root, folder.name, None)`, maps it through `owed_by()` (R3), and writes `owed_text()`. It is called in a `finally` at the end of each writing command R2 names, only while `stage:` reads `build`. A failure to write the record is swallowed: the record is advisory and must never turn a step's success into a failure. `verdicts --record` writes it too, so `AT:` is the time of the last factory process to end or the last supervisor read, whichever came later. That covers both failures the intent describes. If the supervisor missed the exit, the record is the exiting process's own reading. If it read the decision and forgot the follow-up, the record names `handback` from that read, and nothing runs after it.

The reading at exit has no `--head`, so it can't see a commit an agent made (way `ship`). The stalled line says what the last factory process read. Running `/sdlc-factory:build NNN` reads `verdicts` again with `--head`, and that reading decides. `runs/step.md` keeps its contract unchanged: its `SINCE:` holds while a step and round hold, it carries the pause's `AFTER:`, and a mend writes it. The board's step track stays the supervisor's.

**`factory.py sweep`** (R5–R8) is the supervisor's live reading. For each change folder at `stage: build` (found the way `parking.cmd_ready()` finds open changes), it computes a fresh `loop_state`, `owed_by()` of it, the busy lock tried read-only, and the owed record's `AT:`. It prints JSON, one object per change, and writes nothing. It goes in `HELP_ORDER` after `ready`. The build skill runs it after a context summary and before answering "what's next". For each `stalled` change, the skill runs Step 0 for that change, which reads `verdicts` with `--head`.

**Core** (R9–R12) reads the same two facts. In `cmd_status`'s loop over open changes, `reading["owed"] = factory_records.owed(folder)` is read only at `stage: build`. `reading["live"] = busy_held(home, change)` is tried only when the owed record says `supervisor`, so a repo with no factory run opens no lock. `reading["autopilot_held"]` is tried once a reading, as `_loop_reading()` tries the train's lock, and only for a change opened by autopilot. Then `rec["stalled"] = stalled_of(reading)` runs, and `reading["stalled"]` is set before `column()`. The board fills the same fields the same way. `stalled_of()` is pure and lives beside `needs_of()`. `column()` stays the one rule. A change that both needs the person and is stalled stays in Needs you (a stop already shows there once `stopped.md` holds it), and its line still carries the stalled note. Core never computes `next` itself: it reads the step the factory recorded.

**`STALL_MINUTES = 10`** is a fixed figure in `factory.py`, pinned in `factory_records.py`. Its precedent is `QUIET_HOURS` and `CI_EVERY`, which are fixed too. A queued gate holds its busy lock, so waiting for slots never counts toward it. The only gap a healthy supervisor leaves between a process's exit and the next start is seconds.

**Edge cases.**
- No git common dir: `live` is null, so `stalled` is null and nothing is flagged (the Constraints' "says it can't tell").
- No owed record (a run from before this change): nothing is flagged.
- The person edits `decisions.md` by hand rather than through `tell`: the record still says `decide`, which is the person's, so nothing is flagged until the next factory process writes the record.
- A reviewer ends while its siblings still run: its record may say `review`, but a sibling's busy lock is held, so the change isn't stalled.
- A process killed outright writes no record: the older record stands, nothing is live, and the change is stalled at the older step, which the supervisor still owes.
- A change moved to `stage: test`: it is out of scope, and `loop_idle` covers a train.

**Boundaries.** The change always records and reads. It never takes a step: neither `sweep`, nor status, nor the board starts, stops or records a step for the supervisor. It asks first about nothing new. It never writes from `status` or the board, never runs `factory.py` from core, never makes `runs/owed.md` a verdict or a loop input, and never touches the landing's records.

## Contracts touched

- **Core never imports or runs `factory.py`, and reads a run's files only through `factory_records.py`'s pinned copies** (AGENTS.md, *The factory*). Core reads `runs/owed.md` through `factory_records.owed()`. It tries the busy locks by name from the pinned `BUSY_NAME`. It runs nothing. AGENTS.md's list of what core reads gains both, as a description: no rule changes.
- **`status` and the board write nothing** (*The board*). `busy_held()` opens each lock read-only and never creates or removes one, as `_ticket_alive()` and `machine_use()` already do. R12 tests this.
- **`column()` is the one rule both share.** The new column comes from `column()` alone, which both callers already use.
- **`verdicts` "reads no state file but …"** (*The factory*, `run_state.py`'s docstring). `runs/owed.md` is never read by the loop (R4), so that list stays true.
- **A record is a verdict only while the ledger vouches for it.** `runs/owed.md` decides nothing, so it isn't vouched. A forged one could at most show or hide a Stalled line.
- **Writes before a WAIT.** No new write comes before a WAIT. The owed record and busy lock are written only by commands already running under the build's yes, or the landing's. The lock lives in the git common dir beside the slot locks and tickets the factory already keeps there, and dirties no checkout.
- **The scripts run on Windows.** R15: the existing lock helpers, no top-level `fcntl`/`msvcrt`, and `newline="\n"`.
- **Narrow `allowed-tools`.** R13 adds one `Bash(...)` rule per skill for the exact `sweep` line.
- **Skills that write keep exactly one WAIT.** The added line is a read, outside the WAIT.

No invariant needs to change.

## Alternatives rejected

- **Core computes `next` itself from the run's files.** That would need a pinned copy of `loop_state()`, hundreds of lines that read the rounds, ledger, gate, park and evidence. Two copies of the loop's one reading would drift, and AGENTS.md keeps that reading in `run_state.py` alone. Core reads the step the factory recorded instead.
- **Core runs `factory.py sweep`.** Core never runs `factory.py` (*The factory*), and `status` would start a `uv` process per reading.
- **Write `runs/step.md` at each exit.** Its `SINCE:` and `AFTER:` are the supervisor's step track, and a mend's start writes it too. Mixing in exit readings would change what the board's track means. A record of its own keeps both contracts.
- **Tell liveness from the session's stream file's age, or `runs/costs.jsonl`'s last row.** A builder thinking for minutes writes nothing to its stream, so age would flag a live session (against the Constraints). A cost row arrives only after a session ends. A lock the OS frees is the one signal that is never wrong in the live direction.
- **Use the machine holds (`HOLD_NAME`).** Per-command sessions hold nothing between commands (`agent_hold()`), as the intent notes.
- **Make the threshold a config key.** No status threshold is configurable today (`QUIET_HOURS`, `CI_EVERY`). A healthy gap is seconds, so no host has a reason to tune it. It can become a key later without breaking anything.
- **Subtraction: remove the supervisor's need to remember the exit**, for example by having each background process run the next step itself. That would turn every `agent` and `gate` into a loop driver, which is `train --run`'s and autopilot's design, with a run lock and a yes of its own. It is a far larger change, and it moves where the person's approval sits. Recording what is owed keeps the supervisor as the only one that takes steps.

## Verification

Run by the factory, with no person present:

- `uv run --group dev pytest -q tests/test_factory_sweep.py tests/test_stalled.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py tests/test_windows.py`: every test passes.
- `uv run --group dev pytest -q -m portable`: passes, `test_busy_lock_roundtrip` included.
- `./check.sh`: ruff check, ruff format --check, the full suite and `claude plugin validate --strict` all pass.
- The `checks.md` sections *Skills read the sweep* and *Docs name the stalled reading* each exit 0.

The person's, since each needs a live factory run (paid agent sessions):

- Start `/sdlc-factory:build` on a small Tier 1 change, and once a reviewer has exited, end the supervisor session without letting it read `verdicts`. After ten minutes, `/sdlc:status` shows the change under **Stalled** at `arbitrate` (or `review`), with `/sdlc-factory:build NNN`, and the board shows it in the Stalled column. Running that command takes the step.
- While a builder session is mid-run, `/sdlc:status` shows the change under Building, never Stalled.
- After a context summary in a supervisor session, the build skill runs `factory.py sweep` before answering "what's next".
