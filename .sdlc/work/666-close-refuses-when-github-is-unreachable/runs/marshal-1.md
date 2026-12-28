I put 666 last and left the other two ahead of it.

- **No conflicts:** none of the three changes overlaps another, and none depends on another, so any order is valid.
- **668 first:** it only changes `tests/test_train.py` (+49 −23) and is the lowest-risk change.
- **667 second:** it is small (+52 −2) and touches only `scripts/board.py` and its tests, neither of which is on the sensitive list.
- **666 last:** it is the largest (+149 −10) and the only one that edits a sensitive path, `scripts/closing.py`. If it fails at the gate, the two smaller changes below it are already stacked cleanly.

Nothing is added, because no change became ready after the train began.

RULING: ORDER 668-train-tests-keep-light-listing, 667-next-up-box-skips-held-seeds, 666-close-refuses-when-github-is-unreachable
WHY: no overlaps or dependencies among the three, so the order runs by risk and size: 668 (tests only) and 667 (small, not sensitive) go first, and 666, the largest and the only one touching the sensitive scripts/closing.py, goes last
