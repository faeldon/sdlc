# Decisions

- [x] D1 (builder round 1, default): Raise two skill budgets for the pull's every-run text? Going ahead with the raise unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: raise them — ship's SKILL.md from 488 to 491 lines, build's from 31,800 to 31,900 bytes, each with its reason noted in `tests/test_skills.py` as 210, 245, 254, 629 and 651 did; costs about 100 bytes and 3 lines read on every run
  - OPTION: trim other prose in those skills to fit — no growth; edits text this change doesn't own
  - WHY: R20 and the spec's Design need Step 0 and `fresh`'s paragraph to say it, and build had only 26 bytes of headroom.
  - REASON: policy
