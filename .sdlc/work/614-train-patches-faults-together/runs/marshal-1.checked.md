CALL: 1 plan 614-train-patches-faults-together
FAILURE: none
RULING: ORDER 625-tunes-are-pointed-to, 614-train-patches-faults-together
WHY: 625 is small with no sensitive paths, and 614 is large and edits train.py, landing.py and autopilot.py; their one shared file (docs/REFERENCE.md) doesn't set an order, and neither depends on the other, so the small safe change goes first and the risky one last
OUTCOME: acted
