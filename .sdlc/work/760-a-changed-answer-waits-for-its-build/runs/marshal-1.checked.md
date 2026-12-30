CALL: 1 plan 760-a-changed-answer-waits-for-its-build
FAILURE: none
RULING: CONTINUE
WHY: 760 and 771 share no paths and neither depends on the other, so 760 stays first. 771 is the larger change and the only one editing sensitive paths (closing.py, land_change.py, register_github.py), so it stays last.
OUTCOME: acted
