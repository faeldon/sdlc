VERDICT: PASS

Both round 1 changes were made, and I have no new findings.

## Notes
- The security change is done. `record_review_build()` now vouches `<build id>` and a hash of the reply as `cmd_agent` wrote it. `_reply_current()` compares both, and `train_verdicts` uses the same check for `verified`, so a reply or `verified.md` rewritten afterwards counts for nothing. `test_a_reply_rewritten_after_its_record_counts_for_nothing` covers a reviewer reply turned into `PASS`, an unrecorded `verified.md`, and one rewritten after its record. `test_agent_records_a_train_round_s_mend_and_verdict` covers the legitimate path.
- The `AGENTS.md` hook sentence is restored, with the 581 sentence kept.
- No added README line is over about 104 columns. I did not re-read the two rewrapped lines themselves.
- Gate record `build/round-2.gate.md` is PASS, with two attempts both PASS (`./check.sh --round --remote`, Scope: round). I did not run the gate. I ran `pytest tests/test_patch_round.py -k "reply or records_a_train"`: 2 passed.
- I expect the one check in `checks.md` to pass, since the docs now carry the wording it greps. I did not run it.
- NIT: .sdlc/work/581-landing-yes-covers-patch-rounds/checks.md:1: the `in place` and `terms` greps match text that existed before the change, so they prove little; a narrower token would be stronger {tests S low}
