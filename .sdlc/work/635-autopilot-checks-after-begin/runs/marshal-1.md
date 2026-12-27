I'm putting 639 first and 635 second. Neither change depends on the other, and they overlap each other equally, so size and risk decide the order. 639 is small (+87 −7) and touches one sensitive path, `train.py`. 635 is about five times larger (+420 −95) and touches three sensitive paths: `autopilot.py`, `landing.py` and `train.py`.

Gating 639 first means that if 635 conflicts in `train.py` or `tests/test_train.py`, 635's patch round deals with it. The smaller fix in 639 doesn't wait on the larger change's patches. I don't add any change, because none has become ready since the train began.

RULING: ORDER 639-put-back-removes-inside-its-worktree, 635-autopilot-checks-after-begin
WHY: the two overlap only in train.py and tests/test_train.py and neither depends on the other, so small 639 (+87 −7, 1 sensitive path) stacks first and large, riskier 635 (+420 −95, 3 sensitive paths) stacks last
