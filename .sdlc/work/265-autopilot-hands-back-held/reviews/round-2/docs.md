VERDICT: PASS

The rework made both kept changes: `land_signals()` now raises a `held` signal, and an ESCALATE test was added. The docs are accurate against the diff.

## Notes
- NIT: plugins/factory/README.md:717: "READY or ESCALATE" is stated for the hold, but the end-of-run retry in `hand_back()` only moves a change whose `verdicts` read `done`. A reader could take the retry to cover an ESCALATE the hold failed to move. The sentence could say the retry covers the `done` ones. {docs S low}
- Done well:
  - The README's land-signal list names the new `held` kind, which comes from `runs/autopilot.md`.
  - The new README sentence says why the landing always asks.
  - Tests cover the READY hand-back with its `held` signal, the ESCALATE hand-back, a run that isn't `done`, and the end-of-run retry.
- Read:
  - Docs: `git diff` for the README, the `autopilot.py` and `landing.py` changes, and the test names.
  - Greps: `held:` and `hold(` in `autopilot.py`, and `held` and `ESCALATE` in `tests/test_autopilot.py`.
- I did not read AGENTS.md, README.md, docs/CONTRIBUTING.md or docs/REFERENCE.md in full. The diff changes only `plugins/factory/README.md` among the docs, and none of those four names anything this diff changes.
