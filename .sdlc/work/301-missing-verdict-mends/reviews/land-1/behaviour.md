VERDICT: PASS

## Notes

**End-to-end path.** The intent names no command, so I ran the real `factory.py verdicts`, `agent --task mend` and `agent --task reask` on two scratch changes. A fake `claude` never answered in the shape the script reads.

| Case | What happened |
| --- | --- |
| Code review with no `VERDICT:` line | `mend` for `code`, cause recorded as `verdict-lines`, then `reask`, then `hand` |
| `DECISION: READY` run on after a sentence | `mend` for `approver`, cause recorded as `decision-lines`, then `reask`, then `hand` |
| Reply file removed | No mend and no problem: the next step was `review` for the reviewer and `approve` for the approver |

This matches the intent's Outcome. The wording of the mend prompt is covered by the diff and the named tests, not by the scratch run.

**Landing round.** D1 was answered "add it here". The named `test_land.py` tests passed, including the one where a landing reply with no verdict is mended, then reasked, then stopped. My scratch run covered only the build loop.

**Other stops.** `test_a_stop_names_its_way` passed.

**Tests.** The pytest run had 24 passes, with 79 tests deselected by the name filter. That filter applies to every file named in the command, not only `test_prompts.py`. The whole suite's result for this round is the gate record, `build/land-1.gate.md`, which is green. I did not run the suite again.

**checks.md.** The change folder has no `checks.md`, so there were no acceptance checks to read.

**Scratch files.** I copied the end-to-end script and the fake `claude` into a new scratch directory, `/tmp/behaviour301.PunRwa`, and ran them there.

## Evidence

$ uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_agent.py::test_a_reviewer_s_missing_verdict_is_mended_then_reasked_then_handed tests/test_factory_agent.py::test_an_approver_s_late_decision_is_mended_then_reasked_then_handed tests/test_factory_agent.py::test_an_approver_s_disagreeing_decisions_are_mended_by_the_approver tests/test_factory_agent.py::test_a_verdict_after_prose_is_read tests/test_land.py::test_a_landing_verdict_that_disagrees_is_mended tests/test_land.py::test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped tests/test_factory_loop.py::test_a_stop_names_its_way "tests/test_prompts.py" -k "mend or stop or verdict or decision or reply or approver or reviewer"

$ PATH="/tmp/behaviour301.PunRwa/bin:$PATH" PYTHONDONTWRITEBYTECODE=1 uv run --group dev python /tmp/behaviour301.PunRwa/e2e.py "$PWD" /tmp/behaviour301.PunRwa
