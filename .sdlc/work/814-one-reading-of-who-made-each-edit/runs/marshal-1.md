I put 820 ahead of 814.

- **820 first:** it changes only tests (+626 −680) and touches nothing on the sensitive list.
- **814 last:** it is the larger change (+800 −315) and edits `landing.py` and `train.py`, both on the sensitive list.
- **The overlap:** the two share one file, `tests/test_train_patch.py`, so either order would overlap. Neither depends on the other, and no change has become ready to join, so there is nothing to add.

RULING: ORDER 820-landing-tests-check-one-answer-directly, 814-one-reading-of-who-made-each-edit
WHY: 820 only changes tests and touches nothing sensitive. 814 is larger and edits the sensitive landing.py and train.py, so it goes last. They share only tests/test_train_patch.py, and neither depends on the other.
