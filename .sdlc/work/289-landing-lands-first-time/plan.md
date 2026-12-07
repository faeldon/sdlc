---
id: 289
slug: landing-lands-first-time
kind: plan
created: 2026-12-07
updated: 2026-12-07
---

# 289 — A landing lands the first time: a stale build meets main before its gate, a fix for each change, and checks that survive a rewrap · plan

> Written after reading `landing.py` (`land_signals()`, `cmd_land_check()`, `cmd_resolve()`,
> `_train_begin()`, `_train_reading()`, `_put_back()`, `_train_eject()`, `_train_stop()`,
> `_run_plan()`, `_train_fix()`, `land_verdict()`), `factory.py`'s `_land()`, `vouched()`,
> `_vouch()` and `_land_task()`, and the train's tests and driver.

## Files to change

- `plugins/factory/scripts/factory.py`: `DEFAULTS["land"]` gains `behind: 20`; `_land()` accepts
  it beside `batch` and `moves`, its docstring and warning naming it; `cli_train`'s `--fix` gets
  `action="append"`; `_land_task("land-review")` words a replayed resolution (`replayed` part)
  where no `build/land-<n>.md` was written.
- `plugins/factory/prompts/land-review.md`: a `## replayed` part beside `## resolved`, chosen when
  `runs/land-resolved`'s third line is `replayed` (written by `--continue` on a replayed round).
- `plugins/factory/scripts/landing.py`:
  - `SIGNAL_KINDS` gains `behind`; `land_signals()` takes `behind` (count, shared paths) from
    `cmd_land_check()`, which counts it (`_behind_base()`, reusing `factory._changed_paths()`).
  - `cmd_resolve()`: at `--onto`'s conflict, read `ls-files -u -z` stages into `mine["conflict"]`,
    then try `_replay()`; at `--continue`, hash each resolved file (`hash-object -w`) and write the
    vouched `runs/land-resolution`, staged with the other records; clear `conflict`/`replayed`.
  - `_train_eject()`: remove the record when `cause` is `review` or `refusal`, before
    `_amend_record()`; both eject and stop clear `conflict`/`replayed`.
  - `_train_reading()`: `resolve` carries `replayed`; fixes read per change (`mine["fix"]`), a
    state's old top-level `fix` read as its change's.
  - `_run_plan()`: on `resolve` with `replayed`, skip the agent command.
  - `_train_begin()` / `cmd_train()`: `fix` a list; refusals for a repeat or an outsider;
    output `fixes`.
  - `_train_fix()`: marks the fix on whichever form the state holds (`_fix_of()`).
  - `factory.vouched_text()`: `vouched()` for a record's text read from a commit, which the
    replay checks.
- `templates/checks.md`, `plugins/factory/agents/builder.md` (the verbatim copy): the command
  prompt says a check pinning prose greps a short token or joins lines first.
- `.sdlc/setup.json`: re-recorded by `sdlc.py record`.
- `plugins/factory/agents/reviewer-test.md`: a phrase grepped as one line of prose is a CHANGE.
- `plugins/factory/skills/land/SKILL.md`: Step 2 and Step 3, a fix for one or more changes.
- `plugins/factory/README.md`: `behind = 20` in `[land]`; `--fix` once per change; a gate
  ejection keeps its resolution. `docs/REFERENCE.md`'s `[land]` sentence names `behind`.
- `tests/train_driver.py`: the `resolve` step skips the resolution callback when `replayed`.
- `tests/test_land.py`: `behind` signal and bound (R1, R2), the rewrap runner test (R15).
- `tests/test_train.py`: the conflict stages (R3), the record (R4), eject/stop keep or drop it
  (R5), replay and no replay (R6), replay's review (R7), fixes (R8–R11).
- `.sdlc/work/289-landing-lands-first-time/checks.md` (new): R12, R13, R14, R16.

## Work order

1. **Fixes per change (R8–R11).** `--fix` append, `_train_begin()` refusals and storage, reading,
   `_train_fix()`, output `fixes`; update `test_train_run_makes_the_stored_fix_once`'s `fix` key,
   add the two-fix train, the refusals and the old-state resume tests.
2. **The `behind` signal (R1, R2).** Default and `_land()`; the count and shared paths in
   `cmd_land_check()`; `SIGNAL_KINDS`. Tests in `test_land.py`.
3. **The conflict's stages and the record (R3, R4).** `--onto` stores stages; `--continue`
   writes `runs/land-resolution`, vouched, staged. Tests.
4. **Eject and stop (R5).** Keep on gate and stop, remove on review/refusal. Tests.
5. **Replay (R6, R7).** `_replay()`, `replayed` in the reading, the loop skipping the agent, the
   driver skipping the callback, the review prompt. Tests: gate-eject then re-land replays with no
   resolver; a changed side replays nothing; a replayed round's verdict and signal.
6. **Checks that survive a rewrap (R13–R15).** Template + builder brief, `record`; reviewer-test;
   the runner test.
7. **Docs (R12, R16)** and `checks.md`.

## Tests

- R1: `test_land.py::test_a_far_behind_change_signals_behind` (19 behind with bound 20 → none; 25
  → a `behind` signal naming the count, the shared path and `leave one out`, in `signal_kinds`,
  the batch not clear); `test_autopilot.py::test_every_signal_has_a_kind` reaches `behind`.
- R2: `test_land.py::test_the_behind_bound_is_the_base_branchs`.
- R3, R4: `test_train.py::test_a_stack_conflict_keeps_its_stages_and_records_its_resolution`
  (the resolver `git add`s first; the record is in the stacked commit and vouched).
- R5: `test_train.py::test_a_gate_ejection_keeps_its_resolution_and_a_review_one_drops_it`,
  `test_a_stopped_train_keeps_its_resolution`.
- R6, R7: `test_train.py::test_a_gate_ejected_resolution_is_replayed_on_the_next_stack` (no
  resolver, `replayed: true`, the round asks every reviewer, no stop for a missing
  `build/land-<n>.md`, `LANDING_RESOLVED` until the review passes, the review's prompt names the
  replay), `test_a_resolution_whose_side_changed_is_not_replayed`,
  `test_train_run_skips_the_resolver_on_a_replay`; the replayed review prompt's golden copy,
  `tests/prompts/land-review-replayed.txt` (`test_prompts.py`'s `land-review-replayed` case).
- R8: `test_train.py::test_a_train_makes_a_fix_for_each_change_before_the_gate`.
- R9: `test_train.py::test_train_begin_refuses_a_bad_fix` (four ways, nothing written).
- R10: `test_train.py::test_a_train_state_with_one_top_level_fix_still_makes_it`.
- R11: `test_train_run_makes_the_stored_fix_once` asserts `fixes`, and no `fix` key.
- R12, R13, R14, R16: `checks.md` sections; R13's builder copy by
  `test_defaults.py::test_the_factory_builder_starts_checks_from_the_same_text_as_the_template`.
- R15: `test_land.py::test_a_check_joining_lines_survives_a_rewrap`, which runs the template's own
  example through `sdlc.py accept`.

## Rollback

`git revert` undoes the code and docs. Not covered: `runs/land-resolution` records and their
ledger lines already written in a host's change folders, and the unreferenced blobs
`hash-object -w` wrote, which `git gc` prunes; a reverted factory ignores all three. A train state
written by this version holds `fix` on each change's entry and no top-level `fix`: a reverted
factory reading a train begun with a fix under way would not make it, so finish or
`train --stop` any train under way before reverting.
