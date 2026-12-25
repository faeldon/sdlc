# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 72e88d6d-8717-4cfa-a651-6bfef0704d90
Task: review

### Call 1

Command:
    cd .sdlc/work/563-behaviour-evidence-by-what-ran && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md; git log --oneline -3; git diff --stat $(git merge-base HEAD main)..HEAD | tail -15
Exit: 0
Output:
      for it, as prose for readers, but the script no longer stops a reply for lacking it; the record is
      the evidence.

    ## Approach

    In `_judged()`, branch on `role in RUNS_THE_CHANGE` after the record checks (no record, unvouched,
    unrecorded, which stay): read the record's latest run, and return one problem when it holds no call
    that started and gave an exit, else none, without calling `cited_commands()`. Name the new problem's
    words once beside `EVIDENCE_CITES_NOTHING` and have `mend_causes()` read them back. Update the
    module docstring's opening and *The judgement* to say the behaviour role is judged by its record
    alone. Rewrite the `## Evidence` paragraph of `agents/reviewer-behaviour.md` and the behaviour mend's
    words. Correct the README and REFERENCE lines that say a behaviour check's citations are matched.
    Tests: a behaviour reply citing as list items with a record of runs passes; one with no `## Evidence`
    and a record of runs passes; one whose record holds only refused calls, or none, stops; a builder
    reply with the list-item shape still stops as today; and a replay of the committed behaviour replies
    in history gives no problem where the session ran a command.
    [31m[bat error][0m: 'checks.md': No such file or directory (os error 2)
    b0ff63e0 File 2026-12-25-5
    49c2479a Close 557-release-leftover-kept-through-a-kill
    d7eaac4f A release proposal killed before its record still knows its leftover commit for its own

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/563-behaviour-evidence-by-what-ran; cat .sdlc/work/563-behaviour-evidence-by-what-ran/build/round-1.gate.md | head -20; git status --short | head; git diff HEAD --stat | tail -12; git diff HEAD -- plugins/factory/scripts | head -250
Exit: 0
Output:
         (evidence.CITED_HOOK_REFUSED, "hook-refused"),
         (evidence.CITED_NEVER_RAN, "never-run"), (evidence.CITED_NO_EXIT, "no-exit"),
    @@ -9988,10 +9989,13 @@ def mend_problems(

     def evidence_mend(problems: list[str], where: str) -> str:
         """The evidence mend's prompt for the reply at `where`, naming every problem found in it
    -    (those starting with its path), joined by `; `, and no other reply's."""
    -    return prompt_part(
    -        "mend", "evidence", problems="; ".join(p for p in problems if p.startswith(where))
    -    )
    +    (those starting with its path), joined by `; `, and no other reply's. A behaviour check's,
    +    under `reviews/`, is the `behaviour-evidence` part, which asks for no citation: its record
    +    alone is judged (563)."""
    +    found = "; ".join(p for p in problems if p.startswith(where))
    +    if where.startswith("reviews/"):
    +        return prompt_part("mend", "behaviour-evidence", problems=found)
    +    return prompt_part("mend", "evidence", problems=found)


     def _land_task(root: Path, folder: Path, task: str, role: str) -> tuple[str, Path, bool] | str:

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/563-behaviour-evidence-by-what-ran; grep -n "^## Attempt\|^Verdict\|^Scope" .sdlc/work/563-behaviour-evidence-by-what-ran/build/round-1.gate.md; grep -n '"## Run \|## Run ' plugins/factory/scripts/evidence.py | head; SDLC_CPUS=2 timeout 600 uv run --group dev pytest -q -n 2 tests/test_evidence_record.py tests/test_factory_agent.py 2>&1 | tail -8
Exit: 0
Output:
    3:## Attempt 1
    5:Verdict: FAIL
    7:Scope: round
    101:## Attempt 2
    103:Verdict: PASS
    105:Scope: round
    14:`## Run <k>` section a run,
    174:# no reader of rounds or reviews looks (`evidence_record()`). A `## Run <k>` section a run,
    381:    lines = [f"## Run {k}", "", f"Session: {session}", f"Task: {task}"]
    405:        if line.startswith("## Run "):
    1358:        latest = sum(1 for line in _lines(kept) if line.startswith("## Run "))
    1440:    k = sum(1 for line in _lines(before) if line.startswith("## Run ")) + 1
    bringing up nodes...

    ........................................................................ [ 24%]
    ........................................................................ [ 49%]
    ........................................................................ [ 73%]
    ........................................................................ [ 98%]
    .....                                                                    [100%]
    293 passed in 56.11s

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/563-behaviour-evidence-by-what-ran; git diff HEAD -- plugins/factory/agents plugins/factory/prompts plugins/factory/README.md; grep -rn "behaviour" docs/REFERENCE.md | grep -i "cit" | head
Exit: 0
Output:
    -failed is your evidence for a CHANGE, never a stop; one you never ran is a stop.
    +**End with `## Evidence`:** what you ran and what it showed, in prose, for the approver and the
    +person to read. The script reads none of it: it checks only that the record it keeps of your
    +session holds a command that started and gave an exit. A command that failed is your evidence for
    +a CHANGE, never a stop.
    diff --git a/plugins/factory/prompts/mend.md b/plugins/factory/prompts/mend.md
    index 86c4af0d..6b39538b 100644
    --- a/plugins/factory/prompts/mend.md
    +++ b/plugins/factory/prompts/mend.md
    @@ -9,6 +9,10 @@

     The script can't accept your evidence: ${problems}. Run each command named again, then reply again, the whole reply, ending with ## Evidence.

    +## behaviour-evidence
    +
    +The script can't accept your evidence: ${problems}. It reads none of your reply's lines for it: it checks only that the record it writes of your session holds a command that started and gave an exit. Run what your verdict rests on, then re
    +
     ## verdict

     Your reply holds VERDICT: lines that disagree, so the script can't read your verdict. Reply again, the whole reply, with one VERDICT: line as the first line and nothing before it.

