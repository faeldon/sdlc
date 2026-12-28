CALL: 1 plan 645-bisect-names-remote-failures
FAILURE: none
RULING: CONTINUE
WHY: the two changes overlap each other, so I'm ordering by size. 645 is small and narrow and goes first. 646 is about three times its size and touches `AGENTS.md`, `tests/conftest.py` and the round-gate tests, so it stacks last, on 645's `check.sh`. Neither depends on the other.
OUTCOME: acted
