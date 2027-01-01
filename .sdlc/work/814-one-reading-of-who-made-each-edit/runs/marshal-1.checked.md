CALL: 1 plan 814-one-reading-of-who-made-each-edit
FAILURE: none
RULING: ORDER 820-landing-tests-check-one-answer-directly, 814-one-reading-of-who-made-each-edit
WHY: 820 only changes tests and touches nothing sensitive. 814 is larger and edits the sensitive landing.py and train.py, so it goes last. They share only tests/test_train_patch.py, and neither depends on the other.
OUTCOME: acted
