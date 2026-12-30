# Round 1: autopilot keeps to its budget around a landing, waits for other trains, and can be ended after a crash

All four problems are fixed and each has a test that failed on the old code. The full gate passed: `factory.py check 729` ended in `✔ Validation passed`. Nothing is committed.

## Slices built

1. **The dollar cap counts landed changes (2026-12-30-51).**
   - Each pass of the loop now keeps every change's cost in its entry in the run's state (`usd`).
   - When a change lands, its cost is read again from its own commit's `runs/costs.jsonl`, the parent of the `Close` commit, and the higher figure is kept.
   - `run_usd()` and the board's `_autopilot_running()` both use the higher of the folder's figure and the kept one. A state written before this change has no kept figure and still loads; a folder that's gone then counts nothing, as before.
   - `factory.run_cost()` now hands its parsing to a new `factory.costs_of(bytes)`, so a commit's copy of the file can be read the same way.
2. **A train already landing can be stopped (2026-12-30-52).**
   - While a train runs, the loop wakes at least every `PARK_SLICE` seconds instead of waiting with no timeout.
   - On a cancel, or a spent budget, dollar cap or hours limit, it sends `train --cancel` once.
   - A budget's stop is not the person's cancel: it records `train_stopped` and leaves `state["cancel"]` unset. Each change the train puts back is held as `the train was stopped: <budget>`, and the run's end reason names the budget.
   - Where a change in that train is already proposed, `train_ran()` leaves the train under way and never runs `train --stop`.
   - Once a budget is spent, the loop doesn't re-read a proposed train again.
3. **A train already under way holds nothing (2026-12-30-53).** Before landing a batch, `starts()` reads the train:
   - **The run's own train, with no loop running:** `resume_train()` runs the acceptance checks still due, then `train --run`.
   - **Any train with a loop running:** nothing begins, the changes stay `ready`, and the loop sleeps as it does for a parked change.
   - **Another's train, standing still:** the run ends naming the train and `/sdlc-factory:land`.
   - Before any of that, a `ready` change whose `Close` commit is already on the base branch is placed `landed`.
   - `--preview` warns while a train is under way.
   - `land_batch()`'s tail is now `_land_train()`, so a resumed train reuses it.
4. **A crashed run can be ended (2026-12-30-54).** With no loop holding the lock and a run with no end, `--cancel` ends it through `end_run()` as a cancelled run, which writes the summary. It names any train the run left, with the two ways on (`/sdlc-factory:land`, `train --stop`), and doesn't touch it. With no unfinished run it refuses as before. After it, `--begin` works.

Docs: the factory README's *Autopilot*, the autopilot skill (the cost, a train under way, and `--cancel` on a stopped run), and `autopilot.py`'s module docstring.

## Tests added
All in `tests/test_autopilot.py` unless named:
- `test_two_landed_changes_reach_the_cap`: two changes cost $12 as last read and $15 at their commits, with their folders removed. They reach a $20 cap and the summary sums $30. The same state without kept figures sums $0.
- `test_a_landed_change_keeps_its_higher_figure`
- `test_a_budget_or_cancel_reached_mid_train_stops_it_once[usd|hours|cancel]`
- `test_a_cancelled_train_with_a_proposal_is_left_under_way`
- `test_a_spent_budget_never_reads_the_proposed_train_again`
- `test_the_runs_own_train_still_there_is_run_again`
- `test_a_train_moving_holds_nothing_and_begins_nothing[autopilot|person]`
- `test_a_train_standing_still_ends_the_run_naming_it`
- `test_a_change_landed_during_a_crash_counts_as_landed`
- `test_cancel_ends_a_crashed_run_and_begin_then_works`
- `test_the_preview_warns_of_a_train_under_way`
- `tests/test_modules.py::test_the_bands_figures_are_autopilots` now has a landed change whose folder is gone, and checks that the board's band gives the same figure as `run_usd()`.
- `tests/test_train_lifecycle.py`: the four new readers of the train's state are listed. `train_there` has its own cells: no train None, under way not moving, running moving.

## Each requirement broken, and the test that went red
Each break was made with Edit and restored with Edit; afterwards a grep of the diff found none left, and the 15 tests were green.
- **Commit cost on landing** (`landed()` without `landed_usd`): the two-landed-changes test failed with `[12.0, 12.0] == [15.0, 15.0]`.
- **Cost kept each pass** (`keep_costs` body set to `pass`): the same test failed with `[None, None] == [12.0, 12.0]`. Its first break hit a `KeyError`, so I changed the assertion to `.get` and broke it again.
- **Board uses the kept figure** (max removed): `test_the_bands_figures_are_autopilots` failed with `3.75 == 7.75`.
- **Loop wakes while a train runs** (`timed = parked`): all three mid-train cases failed with "the loop never cancelled the train".
- **A budget's stop is no cancel** (`and not budget` removed): the `usd` and `hours` cases failed, the reason reading `cancelled by autopilot --cancel`.
- **A proposed train is left under way** (cancel-with-proposal branch removed): its test failed, `['train','--stop']` having run.
- **No re-read once spent** (`not stops` removed): its test failed with `'train' not in {...}`.
- **A train there begins nothing** (`if there is None` set to `if True`): the moving tests and the standing-still test failed.
- **Its own train runs its checks first** (the `accept_due` append skipped): the own-train test failed with `[['train','--run']] == [['accept','002'], ...]`.
- **The end reason names the train** (`end_reason` branch disabled): the standing-still test failed, the reason reading `no candidate is left…`.
- **A landed change is counted** (`landed_meanwhile` loop emptied): the crash test failed with `'train' not in`.
- **`--cancel` ends a crashed run** (branch disabled): its test failed on `1 == 0`, the command refusing.
- **The preview warns** (warning disabled): the preview test failed on its `any(...)` assertion.

## Tests run, by name
- The 15 new and changed tests: 15 passed.
- `tests/test_autopilot.py`, `tests/test_land_pr.py` and `tests/test_modules.py`: 508 passed and 3 failed. Those three test states have entries with no `name`; I now pass the name explicitly, and the 4 tests selected by their names passed.
- `tests/test_train_lifecycle.py`: 43 passed. It must be run with `SDLC_FACTORY_AGENT_SESSION` unset: this session's marker makes its fixture's `train --begin --by auto` refuse, which is how the code should behave, not a fault in this change.
- The first full check had one red, the lifecycle listing test, which named the four new readers. I listed them.
- The second full check passed. A third reported the code already passed and ran nothing.

No `plan.md`. `notes.md` holds two lines:
- A resumed train carries no signal kinds, so its landings add no change risk.
- `costs_of()` could serve the board's own parser too.

- DECISION: [default] A resumed train's landings count each change's signals only as the state kept them, which is none before a change lands, so after a crash those landings add no change risk. Going ahead with that unless told otherwise.
  - OPTION: kept signals only — no new state, and no second `land-check` on changes already in a train; change risk is low for those landings
  - OPTION: keep the kinds at `train --begin` — the risk is exact after a crash; the worker has to hand its `land-check` result to the state before `train --run`
  - WHY: the intent asks for no new state beyond the cost figure, and it's only the crash path; the gap is in `notes.md`
- DECISION: [default] `--cancel` on a crashed run ends it through `end_run()` as the Approach says, and that includes `hand_back()`'s `stage NNN test` for a held change whose last reading was `done`. Going ahead with that.
  - OPTION: keep `hand_back()` — the crashed run ends as a live one would, held finished changes ready for the person's landing; `--cancel` runs a stage move
  - OPTION: skip `hand_back()` on `--cancel` — `--cancel` runs no subprocess at all; such a change stays at `stage: build` until a later `--run`
  - WHY: a stage move starts, stops and lands nothing, and the Approach names `end_run()`

- UNTESTABLE: none

No `- SKIP REVIEW:` line: the diff touches `plugins/factory/scripts/autopilot.py`, which this repo lists in `[review] sensitive`.

## Evidence

- **New tests failing first:** `uv run --group dev pytest -q tests/test_autopilot.py -k "<the 11 new tests>" -p no:randomly` gave 13 failed and 1 passed. The one that passed was the higher-figure test, which guards against lowering the figure, so it passes before the change too. After implementing, 12 then 2 passed.
- **Each break and restore:** run by name; the red results are under *Each requirement broken*. The final run of all 15 by name: 15 passed.
- **The three affected files:** `uv run --group dev pytest -q -n 1 tests/test_autopilot.py tests/test_land_pr.py tests/test_modules.py` gave 508 passed and 3 failed (`KeyError: 'name'`). After the fix, the 4 tests selected by `-k "deploy_stop or waiting_deploy or builds_on_while"` passed.
- **Lifecycle:** `env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_train_lifecycle.py -n 1` gave 43 passed.
- **Lint:** `uv run --group dev ruff check .` passed. `ruff format --check .` gave 534 files already formatted, after reformatting `autopilot.py`.
- **Full gate:** the first `factory.py check 729` went red on `test_no_reader_of_either_state_is_left_out`. After listing the readers, the second ended in `✔ Validation passed`. A third said the code had already passed and ran nothing.
- **The docs' lists:** `git grep -n "autopilot --cancel\|run_usd\|costs_of\|run_cost" -- README.md docs plugins/factory/README.md plugins/factory/skills scripts/board.py AGENTS.md` found only the skill's `--cancel` lines, which I updated, and the board docstring. The diff adds no command, key or step.
