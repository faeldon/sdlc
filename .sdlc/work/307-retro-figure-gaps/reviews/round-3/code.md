VERDICT: PASS

## Notes

D1's answer, to fall back whenever `spec_counts()` has no writer, is built as decided:

- **Code:** `sdlc.with_hand_spec()` is the one merge point, and both close (`_spec_trailer()`) and the history path in `spec_view()` go through it.
- **What it keeps:** a spec-writer's counts come back untouched. A hand spec the factory built keeps its run's escalation and restart fields and gains drift.
- **Errors:** both calls sit inside the existing `try`, so a failure still can't stop a close.
- **Tests:** `test_a_hand_spec_the_factory_built_gets_drift` and the new `004-built` row in the history test both depend on the merge.

I found nothing the rework broke. I add no new decision.

Both round 2 nits are still true:

- NIT: [correctness] scripts/factory_records.py:996: `_autopilot_calls()` compares answers as exact text. A person's `→ decided:` that keeps autopilot's answer but adds ` @ <version>`, or reads `CONFIRMED` where autopilot wrote `KEPT_ANSWER`, counts as `overturned`. Drop a trailing version and treat the two confirmation phrases as one answer. {robustness S low}
- NIT: scripts/sdlc.py:2547: `cmd_mark_spec()` repeats `cmd_upgrade()`'s checks (base branch, this checkout's change, `intent.md` present) almost line for line, and `_stamp()`'s frontmatter-bounds code. A shared helper for the "this checkout's change" checks would keep the two from drifting apart. {refactor S low}

**Done well:** the fallback is a small function with the writer rule stated once, so close and the retrospective can't disagree about which specs get drift.

**What I ran:** these named tests in the foreground, 7 passed:

- `test_a_hand_spec_the_factory_built_gets_drift`
- `test_a_hand_spec_with_a_recorded_hash_gets_drift` (both cases)
- `test_a_hand_spec_without_its_approved_text_has_no_drift` (both cases)
- `test_close_writes_the_spec_line`
- `test_spec_view_reads_a_hand_specs_drift_from_history`

The round 3 gate record shows `./check.sh` passing with exit 0. Its last 80 lines don't include a test count.
