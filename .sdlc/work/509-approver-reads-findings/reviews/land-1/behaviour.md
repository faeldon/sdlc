VERDICT: PASS

The spec names no end-to-end command, since this change only edits a prompt. The closest path is the change's own tests, which I ran. The new test `test_the_approver_never_escalates_on_a_finding_line` passes, and so do the two tests nearby. The approver prompt now says an unticked `finding` line is never a reason to escalate, never an `- ESCALATED:` line, never a look, and never listed under *Decisions to confirm*. Its ESCALATE list reads "a blocking decision (never a `finding` line) … still unticked". That matches the intent's Outcome.

## Notes
- The landing gate record `build/land-1.gate.md` shows `GATE: PASS` (`./check.sh`, exit 0). I did not rerun the gate.
- The change has no `checks.md` and no `spec.md`. It is Tier 1, so the intent's Approach served as the spec. No acceptance checks exist to read.
- The diff touches no script, record or skill, and I found nothing preexisting that fails.

## Evidence
```
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_skills.py::test_the_approver_never_escalates_on_a_finding_line tests/test_skills.py::test_the_build_session_brings_the_persons_decisions_to_them tests/test_skills.py::test_the_approver_weighs_each_open_default
```
