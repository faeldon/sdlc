# Build report: 470, round 1

The change is built, and every targeted test I ran passes. The full check never ran: it waited in line for gate slots, then hit the background time limit and was stopped. The factory's own gate will run it on this build.

## Slices built

1. **The slow gate as its own step.**
   - `gate --land --build` now records the landing step `build`, with its own `SINCE:`, in `_gate_step()`. The plain gate still records `gate`.
   - `build` is added to `LAND_STEPS` in `factory.py` and to its pinned copy in `scripts/factory_records.py`.
   - On the board, `build` sits at the gate's position with the label `slow gate`.
   - `build` is also added to `LAND_TIMES_STEPS`, so its typical time comes from its own rows in `land-times.jsonl` and is never folded into the gate's.
2. **The changes below the tip.** A new `landing.train_gating(root, folder, step)` runs when `gate --land` (or `--build`) starts on a change in a train. Every live change before it in the train records the same step, with its own `TRAIN: k of n`. Because the gated change is always the last change of the prefix being gated, this covers the tip and a bisected prefix with the same code. It skips a change that isn't stacked where the train wants it, one with no checkout, and one whose record is a stop or eject.
3. **A bisect prefix.** This needed no code beyond slice 2; it has its own test.

`docs/REFERENCE.md`'s description of the landing track now names the slow gate and says the changes in a train below the gated one show that step too.

## Tests added and what they prove
- **`test_gate_build_records_its_own_landing_step`**: `gate --land --build` records `build` with a new `SINCE:`, and the gate before it leaves its own `gate` row in `land-times.jsonl`.
- **`test_a_trains_lower_changes_show_its_gate_and_build`**: in a train of three, after the tip's gate all three read `gate`, and after its build all three read `build`, each with its own `TRAIN: k of 3`.
- **`test_a_bisected_gate_marks_only_its_prefix`**: a check that fails only with change 3 drives the train to a bisected gate at prefix 2. After that gate, change 1 reads `gate` and change 3 stays at `wait`.
- **The board's tables** (`LANDS`, `LABELS`) gain `build`. The existing parametrised track test then checks its position and the `slow gate` label, and the existing pin tests check it is in both copies of `LAND_STEPS`.

## Red, then green
- The three new train tests failed for the expected reasons: the record said `gate` instead of `build`, and changes 1 and 2 were still at `ship` or `wait`.
- I did not see the board's `build` case fail. My `-k` filter left it out of the red run. Without the change it would still have failed on `set(LANDS) == set(factory.LAND_STEPS)`.
- After the code went in, two other tests went red:
  - `test_modules`'s script/module boundary test: `train_gating` had to join `LANDING_NAMES`.
  - `test_a_green_train_of_three_gates_once`: the train's landing steps made 162 git calls against a bound of 156. I got it back within the bound without touching the bound:
    - the train state's `worktree` replaces listing the worktrees;
    - the `_rebasing()` check is gone, because the train never names a gate while a rebase is under way;
    - each lower change's record is written from the gating checkout. `_record_land()` reads only the train state and the base branch's `[land]` there, and both are the same from any checkout.

## Named runs
- The 4 new or affected train tests: 4 passed.
- Module pins and the board's landing tests: 145 passed, 14 skipped.
- The new tests with the board's track test: 18 passed.
- `ruff check` and `ruff format --check` on the 7 changed files: clean.

## plan.md
Written first. It now has an *As built* note on how `train_gating` finds each checkout and why it writes from the gating checkout, for the git-call bound. It also lists the `test_modules.py` change.

## notes.md
Nothing left.

The intent's open question is settled as the intent says: only `gate` and `build`, which run at the tip alone, are copied to the changes below it. `recheck` and `review` are not.

- BUILT: none
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_train.py::test_a_green_train_of_three_gates_once tests/test_train.py::test_a_trains_lower_changes_show_its_gate_and_build tests/test_train.py::test_a_bisected_gate_marks_only_its_prefix tests/test_train.py::test_gate_build_records_its_own_landing_step
$ uv run --group dev pytest -q tests/test_modules.py tests/test_board.py -k "line_between or pinned or land_steps or landing or open_ended or stops_status"
$ uv run --group dev pytest -q tests/test_train.py::test_gate_build_records_its_own_landing_step tests/test_train.py::test_a_trains_lower_changes_show_its_gate_and_build tests/test_train.py::test_a_bisected_gate_marks_only_its_prefix tests/test_board.py::test_a_landing_card_shows_its_landing_track
$ uv run --group dev ruff check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py scripts/board.py scripts/factory_records.py tests/test_train.py tests/test_board.py tests/test_modules.py
$ uv run --group dev ruff format --check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py scripts/board.py scripts/factory_records.py tests/test_train.py tests/test_board.py tests/test_modules.py
```
