VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read. The change is Tier 1 and the intent's Approach names no end-to-end command.
- I took the closest path to be the change's own tests, which drive `autopilot` through its commands, including `--cancel` on a crashed run followed by `--begin`.
- D1 and D2 in `decisions.md` are the builder's defaults. They are unanswered, but neither blocks the verdict.
- I raised no findings against the spec.

## Evidence
- The gate record `build/round-1.gate.md` shows `GATE: PASS` for `./check.sh --round --remote` (scope: round, exit 0). I didn't run the gate again.
- I ran `pytest tests/test_autopilot.py tests/test_modules.py::test_the_bands_figures_are_autopilots -k "landed or mid_train or cancel or train or preview or bands or cap" -n 2`. All 40 selected tests passed.
- The selected tests cover each Outcome item:
  - Two landed changes reach the dollar cap.
  - A cap, hours limit or cancel reached mid-train sends one `train --cancel`.
  - A proposed train is left under way.
  - A train that isn't the run's own holds no change; a moving train makes the run wait, and a standing one ends it naming the train.
  - A change that landed during a crash counts as landed.
  - `--cancel` ends a crashed run, and `--begin` then works.
  - `--preview` warns of a train under way.
  - The board's figure matches `run_usd()` for a landed change.
- `round-1.md` records that the builder broke each requirement in turn and the matching test went red.
