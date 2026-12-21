# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 13d97090-62a8-49d3-ad6e-d47d8b7f81ac
Task: review

### Call 1

Command:
    cd .sdlc/work/509-approver-reads-findings && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -120 && cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -20; git log --oneline -3; git diff --stat $(git merge-base HEAD main) HEAD | tail -15
Exit: 0
Output:
    Verdict: FAIL
    Command: ./check.sh --round
    Scope: round
    Worktree: ec53a02cc2c6dbb3423daaab5f9e3e9ea4eb2da7
    Changed: 4e744a9d732ae7291db4f37a39faca2f56c55a689fe0ea983975bb3b217b2099
    Build: 92a553c0f2b993e2
    Exit: 1
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 252.8
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

        ........................................................................ [ 46%]
        ........................................................................ [ 47%]
    483aa447 Close 506-status-leaves-out-taken-nits
    3e993046 Status leaves out the nits an open change already takes
    9248798b Close 505-tests-nits-from-502

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/509-approver-reads-findings && grep -n "Attempt\|Verdict" .sdlc/work/509-approver-reads-findings/build/round-1.gate.md; git status --short; git diff HEAD -- plugins tests
Exit: 0
Output:
    @@ -2183,6 +2183,19 @@ def test_the_approver_weighs_each_open_default() -> None:
         assert "→ settled by the approver:" in flat and "never the person's word" in flat


    +def test_the_approver_never_escalates_on_a_finding_line() -> None:
    +    """509: an unticked ledger line of kind `finding` is neither a blocking decision nor a
    +    default, so the approver never escalates on it, and its ESCALATE list names a blocking
    +    decision, never a finding line."""
    +    flat = " ".join((FACTORY / "agents" / "approver.md").read_text(encoding="utf-8").split())
    +    assert "parentheses end `finding`" in flat
    +    assert (
    +        "neither a blocking decision nor a default: never a reason to escalate, never an "
    +        "`- ESCALATED: D<n>:` line, never a look, and never listed under *Decisions to confirm*"
    +    ) in flat
    +    assert "a blocking decision (never a `finding` line) in `decisions.md` still unticked" in flat
    +
    +
     def test_the_approver_doc_offers_confirm() -> None:
         """202 R1: the approver may carry a default to the landing with a CONFIRM line, READY when
         every open default is SETTLED or CONFIRM, and no longer escalates for any default open."""

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_skills.py::test_the_approver_never_escalates_on_a_finding_line tests/test_skills.py::test_the_build_session_brings_the_persons_decisions_to_them tests/test_skills.py::test_the_approver_weighs_each_open_default
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 0.10s

