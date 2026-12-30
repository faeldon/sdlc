CALL: 1 plan 695-a-feature-change-leaves-agents-md-alone
FAILURE: none
RULING: ORDER 733-a-landing-trusts-only-what-a-patch-round-did, 695-a-feature-change-leaves-agents-md-alone
WHY: the two overlap each other equally (factory.py, landing.py) and neither depends on the other, so the larger, riskier 695 (19 paths, 5 sensitive) goes last, above the narrower 733 (8 paths, 1 sensitive)
OUTCOME: acted
