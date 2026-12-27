CALL: 1 plan 604-marshal-adds-ready-changes
FAILURE: none
RULING: ORDER 619-retro-times-every-gate, 621-setup-and-github-follow-ups, 604-marshal-adds-ready-changes
WHY: 604 is the largest and riskiest change (sensitive landing.py and train.py) and the only one the others overlap, so stacked last it resolves both overlaps once, and a patch or put-back there disturbs nothing below; 619 touches nothing sensitive, so it goes before 621.
OUTCOME: acted
