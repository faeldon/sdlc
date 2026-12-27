# Decisions

- [x] D1 (builder round 1, default): Only a result under cases that are due leaves a change out (R6, R7). A stale note on a change whose diff no longer reaches a case is ignored. Going ahead with this unless told otherwise. → settled by the approver: Spec R6 and R7 leave a change out only for a result under cases that are due. `cases_unseen()` returns None for a stale note, and the reviewers' tests cover that edge case. A stale failure the question could never show would otherwise block the change for good.
  - OPTION: only when due — matches "under its cases"; costs one preflight at `--begin`, and only when an unseen result exists
  - OPTION: any note result — simpler; but a stale failure the question can never show leaves the change out every time, so it never lands
  - WHY: the second option would leave that change stuck for good, since no question could ever show the result
  - REASON: spec
- [x] D2 (builder round 1, default): When `--begin` refuses because every change is left out, a cases refusal reads `<NNN-slug>: <reason>: <way on>`, while a bring-up refusal keeps its old words. Going ahead with this unless told otherwise. → settled by the approver: Spec R6 asks that each change left out over its cases be named with its way on. The bring-up refusal text was not in scope, and `test_begin_refuses_a_batch_whose_every_change_has_an_unseen_cases_result` covers the new form.
  - OPTION: name only the new ones — R6 asks for each to be named with its way on; the existing refusal text is untouched
  - OPTION: name all — reads alike; changes a refusal this change wasn't asked to change
  - WHY: the spec covers only changes left out over their cases
  - REASON: spec
