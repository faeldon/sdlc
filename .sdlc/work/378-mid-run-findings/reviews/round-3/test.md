VERDICT: PASS

## Notes

The one change kept from last round was made. `plugins/factory/README.md:209-210` now lists "a finding no person has read" after "an open or assumed decision". Comparing `round-2.files` with `round-3.files`, the README is the only listed file that differs.

No test is needed for that sentence. The behaviour it describes is covered by `test_the_landing_reads_an_unread_finding_as_no_decision` in `tests/test_factory_decisions.py`.

Both round 2 nits are still true:

- NIT: tests/test_factory_edits.py: no test fails if `person_chain()` drops its `change == folder.name` filter, which R3 names ("for this change") {tests S low}
- NIT: tests/test_autopilot.py: nothing covers `build_step` holding a reading whose `next` is `amend` with `AUTOPILOT_AMENDS` {tests S low}

**Checks in `checks.md`** (read, not run):
- **Docs name directions, findings and the amendment:** I expect it to pass on this build and fail on a revert. The rework removed none of the tokens it greps for.
- **REFERENCE drops the redundant version clause:** I expect the same. The diff removes "which no finding covers" and keeps the phrase the check looks for.

**The run:** `build/round-3.gate.md` reads `Verdict: PASS`, `Command: ./round-check.sh`, `Scope: round`, `Exit: 0`, `Tree: unchanged`. The output it keeps gives no test count. I ran no tests myself, since nothing here rested on one.
