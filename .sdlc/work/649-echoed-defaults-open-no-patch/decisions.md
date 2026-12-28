# Decisions

- [x] D1 (builder round 1, default): A reviewer default naming a builder line whose answer changed reads unbuilt, even after that changed answer was built. Going ahead with this unless told otherwise. → settled by the approver: The intent's Outcome says a reviewer default naming a builder line whose answer changed "reads as today" (unbuilt). The build follows that, and the test cases D5 and D13 pin it. The Approach's "or one built after its raise" is looser, and the builder's choice of the Outcome is the safer reading.
  - OPTION: unbuilt — follows the Outcome ("names one whose answer changed what was built, reads as today"). Confirming the reviewer's restatement of the old default conflicts with the new answer, so a builder should look.
  - OPTION: built once the builder line is built — follows the Approach's "or one built after its raise"; fewer patch rounds, but it can hide a reviewer line that contradicts the person's answer.
  - WHY: the Outcome and the Approach disagree here, and the Outcome is the safer reading.
  - REASON: spec
- [x] D2 (builder round 1, default): A reviewer default naming a builder line that is still open reads `kept`, as today. Going ahead with this unless told otherwise. → settled by the approver: The Outcome counts only builder lines that were kept, confirmed or settled. A builder line still open therefore leaves the echo as `kept`, which test case D12 pins. `ask` also says `decide` while any line is open.
  - OPTION: kept — only kept, confirmed or settled builder lines count, as the Outcome lists; `ask` says `decide` while any line is open anyway.
  - OPTION: built — the code already is the open default; but the person's later answer could change it.
  - WHY: the Outcome names only decided or settled builder lines.
  - REASON: spec
