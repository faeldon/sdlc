I put 636 first and 634 second.

- **Shared files:** the two changes both edit `plugins/factory/README.md` and `plugins/factory/scripts/landing.py`, so neither sits apart from the other.
- **Size and risk:** 636 is small (+65 -35) and touches one sensitive path. 634 is much larger (+515 -57) and touches two sensitive paths, `landing.py` and `train.py`. The large, riskier change goes last.
- **Dependencies:** neither depends on the other, so either order is allowed.

No change became ready since the train began, so there is nothing to add.

RULING: ORDER 636-unseen-cases-under-their-head, 634-put-back-keeps-a-stopped-rounds-edits
WHY: the two overlap on landing.py and the factory README and neither depends on the other, so the small 636 (+65 -35, one sensitive path) goes first and the large 634 (+515 -57, sensitive landing.py and train.py) stacks last on top of it
