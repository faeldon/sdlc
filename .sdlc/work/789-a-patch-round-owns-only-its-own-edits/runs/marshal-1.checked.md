CALL: 1 plan 789-a-patch-round-owns-only-its-own-edits
FAILURE: none
RULING: CONTINUE
WHY: the two overlap only each other, on landing.py, the factory README and test_stage_lifecycle.py; 792 is the larger change and touches more sensitive paths (train.py, closing.py, land_change.py, trackers/github.py), so it stays last, and neither depends on the other
OUTCOME: acted
