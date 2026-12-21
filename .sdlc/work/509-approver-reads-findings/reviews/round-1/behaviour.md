VERDICT: PASS

The change does what the intent's Outcome says. `plugins/factory/agents/approver.md` now says an unticked `finding` ledger line is neither a blocking decision nor a default. It also says the line is never a reason to escalate, an `- ESCALATED: D<n>:` line, a look, or an item under *Decisions to confirm*. The *ESCALATE when* list now reads "a blocking decision (never a `finding` line) in `decisions.md` still unticked".

## Notes
- This is a Tier 1 prompt-only change, so there is no command a person runs end to end. The closest path is the tests that read the prompt. The new test and the two neighbouring tests all pass.
- The updated assertion in `test_the_build_session_brings_the_persons_decisions_to_them` follows the reworded ESCALATE phrase, so it still pins that sentence.
- The gate record, `build/round-1.gate.md`, has Attempt 1 as FAIL and Attempt 2 as PASS. I read the PASS as the round's result and did not rerun the gate.
- `checks.md` does not exist, so there are no acceptance checks to read.
- The intent says the landing still shows open findings and that `/sdlc-factory:decide` still offers them. The diff touches no script or skill, so both are unchanged.

## Evidence
```
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_skills.py::test_the_approver_never_escalates_on_a_finding_line tests/test_skills.py::test_the_build_session_brings_the_persons_decisions_to_them tests/test_skills.py::test_the_approver_weighs_each_open_default
```
