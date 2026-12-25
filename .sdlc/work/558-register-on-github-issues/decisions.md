# Decisions

- [x] D1 (builder round 1, default): Raise `tests/test_train.py`'s `TRAIN_GIT_BOUND` from 515 to 532, the exact count after this change's reading of the base branch's `[register] backend`? Going ahead with 532 unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: 532 — the measured count exactly, so the next added git call shows at once; but no headroom
  - OPTION: 585 (532 plus 10%) — the margin earlier bounds kept; a small regression could slip in unnoticed
  - WHY: before this change the base branch sat exactly at its bound of 515, and the cuts in `notes.md` (*The train's git bound*) brought this change down from 563 to 532
  - REASON: policy
