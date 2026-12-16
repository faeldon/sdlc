VERDICT: PASS

Every requirement has a test or a check that fails without the change. I found nothing to change.

## Notes

**Coverage by requirement**
- **R1, R2:** `test_decided_is_refused_once_a_decision_is_in` is parametrized over READY, ESCALATE and an unreadable `decision.md`. It asserts that the refusal is the only one and that `_claude` is never called. It compares the whole change folder byte for byte before and after, which covers the round, answered, session and cost files and `decisions.md`. It also checks the next-step text in each case.
- **R3:** the existing "isn't a decided line" tests are untouched. The new guard sits after that check in `_task_prompt`, so order and wording hold.
- **R4:** the test runs a real `cmd_restart` on an ESCALATE, then `decided`. It asserts exactly one session starts, so it fails if `decision-1.md` were read as a decision.
- **R5:** parametrized over stage (build, test) and decision (READY, ESCALATE). It covers a report newer than the last review, the same report with a `checks.md` present (the `precheck` path), and a report with no review round at all. It first asserts the pre-state reads `handback` or `done`, so the stop is shown to be new.
- **R6 (#369):** it builds the real scenario with a READY, a `- CONFIRM:` default D2 and D2 answered. `decided` is refused, no `round-2.md` appears, and the next `verdicts` is still `handback` on round 1. A hand-written round 2 then gives the R5 stop.
- **R7:** it pins the `TASK_STEP` refusal with an unsent direction and a builder session to resume.
- **R8:** it monkeypatches `autopilot_running` to true and asserts the refusal is identical to the non-autopilot one.

**The two checks in `checks.md`**
- **R9, `## The build skill says what an answer after the decision does`:** the awk span runs from the `decide` bullet (line 704) to the `direct` bullet (line 748). The new paragraph at lines 721–725 is inside it. The three fixed phrases are in the skill text. The check passes now and fails if the paragraph is removed. It leaves the tree unchanged.
- **R10, `## The factory README says what an answer after the decision does`:** whitespace is squeezed before the grep, so a rewrap can't break it. All three phrases are in the README, one under *Decisions* and two in the paragraph under the loop-states table. It leaves the tree unchanged.
- I only read these two checks and the files they grep. I did not run them.

**Gate and run:** `build/round-1.gate.md` records `GATE: PASS` for `./check.sh`, exit 0, with the tree unchanged. I ran no tests myself.

- NIT: tests/test_factory_decisions.py:2294: R2 says the refusal names `/sdlc:ship` for a READY and `/sdlc-factory:build` for an ESCALATE. The test only asserts the opposite option is absent for READY and ESCALATE if the code never names it. That is fine as written, but adding `assert "/sdlc:ship" not in said` for ESCALATE would pin the "only what applies" wording. {tests S low}
