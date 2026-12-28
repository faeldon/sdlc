CALL: 1 plan 666-close-refuses-when-github-is-unreachable
FAILURE: none
RULING: ORDER 668-train-tests-keep-light-listing, 667-next-up-box-skips-held-seeds, 666-close-refuses-when-github-is-unreachable
WHY: no overlaps or dependencies among the three, so the order runs by risk and size: 668 (tests only) and 667 (small, not sensitive) go first, and 666, the largest and the only one touching the sensitive scripts/closing.py, goes last
OUTCOME: acted
