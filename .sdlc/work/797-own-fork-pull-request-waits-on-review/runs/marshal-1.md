The two changes share no paths and neither depends on the other. 797 is the risky one: it touches `scripts/trackers/github.py`, which is on the sensitive list, plus `scripts/sdlc.py`, and it's slightly larger (+183 -13). 806 only changes eval grader prose and `tests/test_evals.py`.

So 806 goes first and 797 goes on top. That puts the sensitive change last, so if the tip goes red, 806 isn't caught up in it. No change has become ready since the train began, so nothing is added.

RULING: ORDER 806-cases-pass-a-right-question-in-code-marks, 797-own-fork-pull-request-waits-on-review
WHY: no overlaps or dependencies between them; 797 edits the sensitive scripts/trackers/github.py and core scripts/sdlc.py, so it goes last and 806, which only touches eval graders and a test, lands under it
