# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 171eb7ac-6501-412f-b773-83e4f1449c93
Task: review

### Call 1

Command:
    cd .sdlc/work/582-cite-only-unpiped-runs && ls; cat intent.md; cat checks.md; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1)
Exit: 0
Output:
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 15a9e6c0ac5a115b52d4148ba5c8f899bbdfbf1c
    Changed: 3fda33f6470df8f1772be1adb628ef902ce8d26e31c6f0b4ad9bd5f8ab6e7ad1
    Build: 8f1f9e4475aa1bc8
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 495.9s, ended 2026-12-26T01:16:05Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    e70f484a File 2026-12-26-9
    65452162 File 2026-12-26-5, 2026-12-26-6, 2026-12-26-7, 2026-12-26-8
    82ad3385 Close 555-factory-lands-through-prs
     plugins/factory/agents/builder.md  |  9 +++++----
     plugins/factory/agents/resolver.md |  9 +++++----
     tests/test_evidence_record.py      | 16 +++++++++-------
     3 files changed, 19 insertions(+), 15 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/582-cite-only-unpiped-runs && git diff HEAD~0 --stat; git status --short | head; git diff main -- plugins tests | head -120; uv run --group dev pytest -q tests/test_evidence_record.py 2>&1 | tail -5
Exit: 0
Output:
     SAYS_WHAT_RAN = (
         "**End with `## Evidence`:** what you ran and what it showed, in prose, for the approver and "
    @@ -859,10 +860,11 @@ SAYS_WHAT_RAN = (
     @pytest.mark.portable
     def test_the_evidence_prompts_ask_for_citations() -> None:
         """R12, 550 R15, 563: the builder and the resolver are asked to cite each command their claims
    -    rest on, a green run of it, and told no more of how to run or word one: the script matches a
    -    citation by what ran. The behaviour check is asked for prose, with no citation syntax: its
    +    rest on, a green run of it, and told no more of how to word one: the script matches a citation
    +    by what ran. The behaviour check is asked for prose, with no citation syntax: its
         record alone is judged. 573: they are told the record keeps each command's exit and its
    -    output's last `EVIDENCE_TAIL` lines, and how a pipeline's exit is read (`_pipefail()`)."""
    +    output's last `EVIDENCE_TAIL` lines. 582: as they write the citations, they are asked to cite
    +    a command only if its last run was unpiped, and to rerun one that wasn't before citing it."""
         assert f"the last {factory.evidence.EVIDENCE_TAIL} lines of its output" in CITES_GREEN
         for name in ("builder.md", "resolver.md"):
             text = " ".join((AGENTS / name).read_text(encoding="utf-8").split())
    ........................................................................ [ 61%]
    ..............................................                           [100%]
    118 passed in 17.43s

