# Decisions

- [x] D1 (builder round 1, default): R14 puts `Not started · In progress` first under `■ Next up`, but R4 says the Ready to build / Needs a decision printing tests pass unedited. Two of them (`test_status_prints_ten_then_counts_the_rest`, `test_status_splits_next_up_into_ready_then_decide`) find their lines by position. I changed only where each one splits the output, to just after the new line; every ranking assertion is unchanged. Going ahead with that unless told otherwise. → settled by the approver: R14 puts the new line first under `■ Next up`, so the two tests that find their lines by position needed a new split point. R4's real aim was an unchanged ranking, and every ranking assertion in those tests is untouched (build/round-1.md, spec R4 and R14).
  - OPTION: edit the two split points — R14 holds as written, the ranking checks are unchanged, and the tests now also pin where the line goes; R4's "unedited" doesn't hold for these two
  - OPTION: print the line after the Themes block instead — both tests stay unedited; R14's "first line" doesn't hold, and the count sits below ten ranked lines
  - WHY: R4 is there to keep the ranking unchanged, and it still is; R14 is the specific instruction on where the line goes.
  - REASON: spec
- [x] D2 (behaviour round 1, default): D1 in `decisions.md` is the builder's, and it is unanswered. The builder edited where two status-printing tests split the output, so R14's "first line" and R4's "unedited" can both hold. I found nothing wrong with that. I recommend keeping it, as the builder did. → settled by the approver: it is the behaviour reviewer's note on D1, and it found nothing wrong with the edit (reviews/round-1/behaviour.md). It settles with D1 and carries no separate choice.
  - REASON: spec
