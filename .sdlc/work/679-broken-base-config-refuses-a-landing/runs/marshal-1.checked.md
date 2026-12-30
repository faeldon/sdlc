CALL: 1 plan 679-broken-base-config-refuses-a-landing
FAILURE: none
RULING: ORDER 680-static-set-drops-its-cpu-budget, 679-broken-base-config-refuses-a-landing
WHY: no overlaps or dependencies between them, so the small, non-sensitive 680 goes first and the larger 679, which edits the sensitive landing.py and closing.py, goes last
OUTCOME: acted
