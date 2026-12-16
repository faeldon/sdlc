VERDICT: PASS

Both kept changes from round 1 were made, so I found nothing new.

- The two docs findings are fixed. All three places now say the same thing. The README (lines 682–686), the build skill (lines 721–727) and the refusal text in `decided_after_decision()` all say two things:
  - `/sdlc-factory:decide NNN` records and asks the line after handback.
  - An ESCALATE goes back to build with `/sdlc-factory:build NNN`.
  
  The README, the skill and the refusal text also agree on the rule: `decided` refuses once `decision.md` is in, and an answer already written stays in `decisions.md` unbuilt.
- I read the code and docs but ran no tests. The round-2 gate record is `build/round-2.gate.md`. It says `GATE: PASS` with exit 0, and the run took 427 seconds. I did not read its test count.

## Notes
- NIT: tests/test_factory_decisions.py:2294: R2 says the refusal names `/sdlc:ship` for a READY and `/sdlc-factory:build` for an ESCALATE. The test only asserts the opposite option is absent for READY and ESCALATE if the code never names it. That is fine as written, but adding `assert "/sdlc:ship" not in said` for ESCALATE would pin the "only what applies" wording. {tests S low}
  - The assertion is still absent: I grepped `tests/test_factory_decisions.py` for it and found nothing.
  - I didn't re-read the test body this round, so the 2294 line number may have moved.
- This change has no `checks.md` section that I reviewed.
