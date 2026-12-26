DECISION: READY

**Why:** The change only touches `tests/test_run_records.py`. It adds two cases built from real builder reports. 586's `- SKIP REVIEW:` line reads as `("behaviour", <reason>)`. 590's prose mention reads as `([], None)`. The builder showed each case can fail: it broke the reader two ways and each case went red. The code and docs reviews both PASS, and `build/round-1.gate.md` is `GATE: PASS`. The reviewers found nothing blocking.

**Open items**
- None. The code reviewer's one nit (F1, the `[]` expectation in the 590 case reads like "no case") is already in `findings.md` as `minor`. The rest of the filing bar is the factory's call.

**Decisions to confirm**
- None. D1 is an unticked `finding` line, not a blocking decision or a default, so it is shown but never a reason to escalate.

**What the person should see at the landing**
- SHOWN: D1, the remote gate failed `tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses` with "runs/session-start.jsonl isn't a record the script wrote", while it passes locally. This diff doesn't touch that code, and the final remote gate attempt passed. The remote runner may turn other changes' rounds red the same way.

**For the person at ship**
- Look first at the new `test_a_real_builder_report_reads_as_its_builder_meant` in `tests/test_run_records.py`. It holds the `586-skip-line` and `590-prose-mention` cases.
- The builder also dropped one invented bare-`behaviour:` case from the shapes test, because 586's real line now tests that shape. The intent's Approach allows this.
- `skipped_reviews()` is unchanged. No published interface is touched.

- IMPACT: none — it adds test cases only, and nothing anyone receives changes.

There is no `notes.md` in the change folder, so there are no unticked `- [ ]` items and no `- UNDONE:` lines. None of the irreversible paths the prompt asks about is in the diff, so there are no `- RECOVER:` lines.
