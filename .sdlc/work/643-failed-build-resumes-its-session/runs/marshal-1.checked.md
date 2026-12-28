CALL: 1 plan 643-failed-build-resumes-its-session
FAILURE: none
RULING: CONTINUE
WHY: 643 and 644 overlap only each other and neither depends on the other. They're close in size, and 644 changes how gate freshness is judged, so it goes last, which is where the current order already puts it.
OUTCOME: acted
