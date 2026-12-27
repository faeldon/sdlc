I've rerun the two commands the script refused, this time unpiped. Neither edits anything, so the full gate's green result still stands. The change is built and the full gate passed. All work is left uncommitted.

## Slices built

1. **Reading `ADD:` lines (R1).** `read_ruling()` now returns `adds`, with duplicates removed. A line it can't read is kept as `{"unread": …}` so it gets refused, not dropped.
2. **Deciding whether an addition may join (R2–R7).** `train.addition_refusal()` checks in this order:
   - autopilot's train, or a train begun before 604 (R7);
   - a line that names no change;
   - who may join (R2): not already in the train, ready now but not ready at begin, no landing commit, intent at `stage: test`, no open instruction;
   - dependencies (R5);
   - the batch limit (R6);
   - `landing.change_entry()`, which `land-check`'s own per-change reading now calls. A change with a signal or an exclusion goes to "proposed for the next landing", not into the train (R3).
   - With `[land] auto` off, nothing joins (R4).
3. **Settling and joining (R8–R10).**
   - `_settle_call()` takes additions only on a vouched ruling that isn't STOP. They ride on a FAULT call too.
   - `_join()` puts the change on top with `by: auto`.
   - A joined change refused before its commit leaves the train (`_unjoin()`).
   - `_gating()` keeps a joined change that was never gated out of the red tip's reading. Without it, an accepted FAULT was lost and the train bisected.
4. **Records and output (R11–R13).**
   - The landing commit's line gets `joined=mid-train`.
   - The checked record gets `ADD:` lines, and the loop prints `train: ADD …`.
   - The exit JSON gets `joined` and `next`.
   - `status` shows "(joined mid-train)" and "proposed for the next landing: …".
5. **Lifecycle, prompt, question and docs (R14–R17).**
   - `MEMBER_LIFECYCLE` gains None→live and live→None, both by `train`. The `docs/PROCESS.md` diagram is updated to match.
   - The marshal's prompt lists the candidates (`${candidates}`).
   - The landing question says the marshal may add changes.
   - README, `resume.md`, REFERENCE.md and the `metrics.py` docstring are updated, and `checks.md` checks them.

## Fixes after the first full gate

It was red on three tests:
- **`test_a_fourth_round_stops_the_train`**: my new test helper `_adding` had the same name as an existing helper and replaced it. Mine is now `_ruling_adding`.
- **The `MEMBER_LIFECYCLE` diagram** in `docs/PROCESS.md` was redrawn to what the test prints, with a sentence on joining.
- **The stage-reader list**: `train._join_refusal` was added to `tests/test_stage_lifecycle.py`'s `test` group, since it reads `stage: test`.

## Proving each requirement can fail

Each break was made with Edit, its test run by name went red on its assertion, and the code was restored and the test rerun green.
- R1: dropped the unread check → `test_read_ruling_reads_add_lines_in_every_shape` red.
- R2: skipped the `ready_at_begin` check → `test_an_addition_outside_the_newly_ready_is_refused` red.
- R3: ignored signals → `test_an_addition_with_a_signal_is_proposed_for_the_next_landing` red.
- R4: ignored `land.auto` → `test_with_land_auto_off_nothing_joins` red.
- R5: returned no dependency refusal → `test_an_addition_whose_dependency_is_still_open_is_refused` red.
- R6: changed `>=` to `>` → `test_an_addition_past_the_batch_limit_is_refused` red.
- R7: removed the autopilot check → `test_autopilots_train_takes_no_addition` red. The pre-604 case is in `test_a_train_from_before_the_marshal_lands_as_before`.
- R8: allowed additions on STOP → `test_a_stop_takes_no_addition` red.
- R9: committed with `by=state["by"]` → `test_the_marshal_adds_a_change_that_became_ready` red.
- R10: inverted the unjoin condition → `test_a_joined_change_refused_at_its_commit_leaves_the_train` red.
- R11: dropped the `joined` field → `test_land_message_says_a_change_joined_mid_train` red.
- R12: dropped `next` from the exit JSON → `test_an_addition_with_a_signal_is_proposed_for_the_next_landing` red.
- R13: dropped the joined label → `test_status_names_a_joined_change_and_the_next_landing` red.
- R14: the moves' tests in `test_train_lifecycle.py` were red before the table rows existed.
- R15: skipped the candidates → `test_the_marshal_prompt_lists_the_changes_that_may_join` red.
- R16: dropped the `joins` words → the R16 extension in `test_land.py` red.
- `_gating()`: removed it → `test_an_addition_rides_on_a_fault_call` red (the train bisected).
- R17: proved by the `checks.md` check "The docs name joining mid-train" (`factory.py accept 604`: PASS).
- R18: the existing test passes, unchanged.
- R19: proved by the full gate below.

## Test runs

- The 604 train tests plus the fourth-round test: 16 passed (rerun unpiped).
- `test_land`, `test_status`, `test_train_lifecycle`, `test_prompts`, `test_modules`: 720 passed.
- The three tests that were red, with `test_lifecycles.py`, `test_stage_lifecycle.py` and `test_feature_map.py`: 103 passed.
- ruff format and ruff check: clean.
- The full gate through `factory.py check 604`: ran on the remote and reached "✔ Validation passed", the last step of `check.sh`.

## Docs that restate the table

`git grep` for `MEMBER_LIFECYCLE` finds three places:
- `docs/PROCESS.md`: the diagram, updated.
- `docs/CONTRIBUTING.md`: its row names the table, its reader and its tests, none of which changed.
- `plugins/factory/README.md`: a pointer only.

## Other notes

- `plan.md` is filled in. It now also lists `docs/PROCESS.md` and `tests/test_stage_lifecycle.py`.
- Nothing is left in `notes.md`.
- Running `accept` by hand also wrote `build/land-accept.md`, a PASS record. It's still there, because removing it would have voided the gate.
- R7 is checked first, so autopilot's and pre-604 trains refuse before any other check. The "already in this train" check comes before "ready at begin", so each refusal reads differently.
- The remote gate warns that the mirror's Actions budget runs out about 2026-12-28, before the month resets on 2027-01-01. Raising it by $55 would last until then. Until then, gates fall back to running on this machine.
- No `SKIP REVIEW` lines: the diff touches `train.py` and `landing.py`, which are sensitive paths.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_train.py -k "addition or adds or joins or joined or join or before_the_marshal or fourth_round or marshal_prompt or read_ruling"
$ uv run --group dev pytest -q -p no:randomly tests/test_train.py::test_a_fourth_round_stops_the_train tests/test_lifecycles.py tests/test_stage_lifecycle.py tests/test_feature_map.py
$ uv run --group dev pytest -q tests/test_train.py::test_an_addition_whose_dependency_is_still_open_is_refused
$ uv run --group dev ruff format --check .
$ uv run --group dev ruff check .
$ git grep -n "MEMBER_LIFECYCLE" -- docs README.md plugins/factory/README.md
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 604
```
