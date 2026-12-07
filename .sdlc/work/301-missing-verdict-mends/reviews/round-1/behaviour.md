VERDICT: PASS

## Notes

**End-to-end path.** I ran `factory.py verdicts 008` as a CLI on scratch changes built with the tests' helpers:

| Case | Result |
|---|---|
| Code review with only a sentence, no `VERDICT:` line | `mend` for `code`, then `reask` once the mend is recorded |
| Empty code review | `mend` for `code` |
| Behaviour reply with only a sentence | `mend` for `behaviour` |
| `Every round passed. DECISION: READY` on one line | `mend` for `approver`, then `reask` |
| Missing review file | no stop; `next: review` with `missing: ['code']` |
| `VERDICT: CHANGES` with no change listed | still `rerun` |

**Rest of the ladder.** The CLI script wrote the mend record by hand and ran no agent. The named tests cover the rest with a fake `claude`:
- The mend resumes the role's own session and the reask starts a fresh one.
- Both prompts say which line is missing.
- The cause is recorded as `verdict-lines` or `decision-lines`.
- After the reask the way is `hand`.

**Tests against the old code.** Both new ladder tests fail on `main`'s code with `rerun` instead of `mend`, as the intent requires.

**The gate.** The round 1 gate record, `build/round-1.gate.md`, is green. I did not run the whole suite.

**`checks.md`.** The change folder has none, so there is no acceptance check to predict.

**Landing.** A landing reply with no `VERDICT:` line still stops without a mend. The plan and `notes.md` say so, the intent is about the build loop, and I did not run that path.

## Evidence

$ uv run --group dev pytest -q tests/test_factory_agent.py::test_a_reviewer_s_missing_verdict_is_mended_then_reasked_then_handed tests/test_factory_agent.py::test_an_approver_s_late_decision_is_mended_then_reasked_then_handed tests/test_factory_agent.py::test_an_approver_s_disagreeing_decisions_are_mended_by_the_approver tests/test_factory_agent.py::test_a_second_reply_never_replaces_the_verdict tests/test_factory_agent.py::test_a_verdict_after_prose_is_read tests/test_factory_loop.py::test_a_stop_names_its_way "tests/test_prompts.py"
$ uv run --group dev python -B /tmp/b301.2cEqR8/e2e.py <path-to-clone>/.claude/worktrees/301-missing-verdict-mends /tmp/b301.2cEqR8
$ d=$(mktemp -d /tmp/b301base.XXXXXX) && git archive main plugins scripts templates defaults guide .claude-plugin tests pyproject.toml uv.lock | tar -x -C $d && cp tests/test_factory_agent.py $d/tests/ && uv run --project $d --directory $d --group dev pytest -q -p no:cacheprovider tests/test_factory_agent.py::test_a_reviewer_s_missing_verdict_is_mended_then_reasked_then_handed tests/test_factory_agent.py::test_an_approver_s_late_decision_is_mended_then_reasked_then_handed
