CALL: 1 plan 669-fake-gh-in-process
FAILURE: none
RULING: ORDER 670-tests-fewer-launches-one-parse-no-clock-waits, 669-fake-gh-in-process
WHY: The two overlap each other and neither depends on the other, so the tiebreak is size and risk. 669 is larger and edits the sensitive scripts/trackers/github.py, so it goes on top, after 670, which changes only tests and docs.
OUTCOME: acted
