I built the change, left uncommitted in the worktree. Autopilot now hands a held change back at `stage: test` once its `verdicts` reads `done`. It does this at the hold, then once more as the run ends for any held change still at `stage: build`. The tests prove both moves, but nothing here re-ran run 20261204T074031Z, the run that held 250, 251 and 252.

**What changed** (`plugins/factory/scripts/autopilot.py`)
- **At the hold:** when `finish()` finds a reason to hold a change, it first runs the existing `factory.py stage <NNN> test`, the supervisor's step 3. If that move is refused, the change is not held for it; the run's-end pass retries it. The hold reasons and their wording are unchanged, the change stays held, and autopilot never lands it.
- **At the run's end:** a new `hand_back()` runs first in `end_run()`. For each held change whose last reading was `done` and whose intent still says `stage: build`, it retries the move. It writes the result to the change's `runs/autopilot.md`: "handed back at stage: test, held for your landing" if the move worked, "not handed back at stage: test: …" if it didn't.

**Tests added** (`tests/test_autopilot.py`, all running the real `stage` command)
- `test_a_held_ready_change_is_handed_back_at_stage_test`: a READY change held on a guarded path ends at `stage: test`. `factory.ready()`, the list `land-check` reads, includes it. It stays held and no train begins.
- `test_a_held_change_whose_run_is_not_done_stays_at_build`: a change held on a `verdicts` stop gets no move to `test` and stays at `build`. This test passed before the code change too; it guards against the fix overreaching.
- `test_the_run_s_end_hands_back_a_held_change_it_missed`: the first move to `test` is refused, the run's end makes it (two attempts in all), and the record says so.

The first and third tests failed before the code change for the expected reason: the stage stayed `build`. All 102 tests in `tests/test_autopilot.py` pass. With `test_modules`, `test_feature_map` and `test_nothing_local` added, it's 183 passed, and ruff check and format are clean on both files. I didn't run the whole suite; the gate does that.

**Other files**
- `plan.md` is new; the build matches it.
- `plugins/factory/README.md` gets one sentence under *What it holds*.
- Nothing was left in `notes.md`.

One thing I chose not to do: `hand_back()` still runs when a run ends because the plugin's own code changed under it. I let it, since it is one plain `stage` move.

- UNTESTABLE: none
- DECISION: [default] Hand back a held ESCALATE at `stage: test` as well as a held READY, as the supervisor's step 3 does for any finished run. Going ahead unless told otherwise.
  - OPTION: both READY and ESCALATE — matches the supervisor and the run that isn't held (`finish()` already moves an ESCALATE it doesn't hold to `test`); `land-check` still reports an ESCALATE as one
  - OPTION: READY only — a held ESCALATE stays at `build`, so the person moves it by hand, the step this change removes
  - WHY: the intent's open question; one rule for both decisions matches what the supervisor does

## Evidence

$ uv run --group dev ruff check plugins/factory/scripts/autopilot.py tests/test_autopilot.py && uv run --group dev ruff format --check plugins/factory/scripts/autopilot.py tests/test_autopilot.py
$ uv run --group dev pytest -q -n auto tests/test_autopilot.py tests/test_modules.py tests/test_feature_map.py tests/test_nothing_local.py
