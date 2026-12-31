CALL: 1 plan 797-own-fork-pull-request-waits-on-review
FAILURE: none
RULING: ORDER 806-cases-pass-a-right-question-in-code-marks, 797-own-fork-pull-request-waits-on-review
WHY: no overlaps or dependencies between them; 797 edits the sensitive scripts/trackers/github.py and core scripts/sdlc.py, so it goes last and 806, which only touches eval graders and a test, lands under it
OUTCOME: acted
