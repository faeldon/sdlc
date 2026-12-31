I'm keeping the current order: 789 stacks first and 792 goes on top.

- **They overlap each other equally.** Both edit `plugins/factory/scripts/landing.py`, `plugins/factory/README.md` and `tests/test_stage_lifecycle.py`, so the "overlapped changes first" rule doesn't pick between them.
- **792 is larger and riskier.** It is +1031 against 789's +110 smaller change (+862). It also touches five sensitive paths against 789's one: `train.py`, `closing.py`, `land_change.py` and `trackers/github.py`, besides `landing.py`.
- **Nothing forces a different order.** Neither change depends on the other, there have been no earlier calls or failures, and you've left no open instructions.

No change has become ready since the train began, so there is nothing to add.

I ruled from the prompt's summary and didn't open either change folder.

RULING: CONTINUE
WHY: the two overlap only each other, on landing.py, the factory README and test_stage_lifecycle.py; 792 is the larger change and touches more sensitive paths (train.py, closing.py, land_change.py, trackers/github.py), so it stays last, and neither depends on the other
