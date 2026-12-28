CALL: 1 plan 655-budget-warning-reads-again
FAILURE: none
RULING: CONTINUE
WHY: no overlaps or dependencies, so the order is free; 655 is small and its only sensitive path is a test helper, so it goes first and the larger 656, which changes factory.py, goes last
OUTCOME: acted
