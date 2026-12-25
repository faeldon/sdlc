# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 32e689e3-1be7-4ae2-982a-7e00bb3824f5
Task: review

### Call 1

Command:
    cd .sdlc/work/573-evidence-record-keeps-the-tail && ls; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md; ls build; cat build/round-1.gate.md | head -30; git diff --stat $(git merge-base HEAD main) HEAD | tail -15
Exit: 0
Output:
    From: check, 587.5s, ended 2026-12-25T11:04:21Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: d08fac7938773b193910271e8c26c6ec0fe9d26d
    Changed: 3fda33f6470df8f1772be1adb628ef902ce8d26e31c6f0b4ad9bd5f8ab6e7ad1
    Build: 06792b630db3b29d
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 429.2
    Waited: 0.0
    Tree: unchanged

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/573-evidence-record-keeps-the-tail && git diff $(git merge-base HEAD main) HEAD -- plugins tests | head -80; grep -n "EVIDENCE_TAIL =" plugins/factory/scripts/evidence.py; SDLC_CPUS=1 uv run --group dev pytest tests/test_evidence_record.py -q -n 0 2>&1 | tail -5
Exit: 0
Output:
    184:EVIDENCE_TAIL = 20
    ........................................................................ [ 61%]
    ..............................................                           [100%]
    118 passed in 28.37s

### Call 3

Command:
    git status --short | head; git diff HEAD -- plugins tests | head -60; grep -n "script reads" plugins/factory/agents/*.md
Exit: 0
Output:
    -    "cite a green run. The script reads each exit from your session; behind a pipe or before a `;` "
    -    "it can't. A check whose success is a non-zero exit is cited negated: `! git grep -n \"<old "
    -    'name>" -- docs`.'
    +    "cite a green run. The script reads each exit from your session, and its record keeps each "
    +    "command's exit and the last 20 lines of its output, so a `| tail` or `| head` adds nothing to "
    +    "your evidence and hides the exit: behind a pipe the exit is the last stage's, unless `set -o "
    +    "pipefail` is on earlier in the same call, and before a `;` it can't be read. A check whose "
    +    'success is a non-zero exit is cited negated: `! git grep -n "<old name>" -- docs`.'
     )
     SAYS_WHAT_RAN = (
         "**End with `## Evidence`:** what you ran and what it showed, in prose, for the approver and "
    @@ -859,7 +861,9 @@ def test_the_evidence_prompts_ask_for_citations() -> None:
         """R12, 550 R15, 563: the builder and the resolver are asked to cite each command their claims
         rest on, a green run of it, and told no more of how to run or word one: the script matches a
         citation by what ran. The behaviour check is asked for prose, with no citation syntax: its
    -    record alone is judged."""
    plugins/factory/agents/approver.md:141:    risk the script reads is asked again, once. The person decides it in `/sdlc-factory:decide`,
    plugins/factory/agents/builder.md:332:green run. The script reads each exit from your session, and its record keeps each command's exit
    plugins/factory/agents/resolver.md:73:green run. The script reads each exit from your session, and its record keeps each command's exit
    plugins/factory/agents/reviewer-behaviour.md:132:person to read. The script reads none of it: it checks only that the record it keeps of your

### Call 4

Command:
    sed -n 255,300p plugins/factory/scripts/evidence.py
Exit: 0
Output:
                return {"record": path.relative_to(root).as_posix(), "problem": None}
        _note_unrecorded(root, folder, target, problem)
        return {"record": None, "problem": problem}


    def _note_unrecorded(root: Path, folder: Path, target: Path, why: str | None) -> None:
        """`UNRECORDED` with the reply at `target`'s line dropped, and, when `why` is given, its line
        for this run added, through `_own_folder()` and `_placeholders()`: an OSError's why names a
        path. Each version is vouched in the records ledger before it is written, and written
        unvouched when the ledger can't take it, since an unvouched note is a stop and silence isn't
        (298 R4). A note there that the ledger doesn't vouch for stays unvouched when rewritten, so
        the stop it is survives another reply's run, but for one whose every line was this reply's
        own (its vouch failed): this run's outcome replaces all of it. A note that can't be written
        is left: a reply with no record is a stop without it."""
        path = folder / UNRECORDED
        rel = target.relative_to(folder).as_posix()
        try:
            old = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
            lines = [line for line in old if not line.startswith(f"{rel}: ")]
            trusted = (

### Call 5

Command:
    grep -n "def _pipefail" -A22 plugins/factory/scripts/evidence.py
Exit: 0
Output:
    846-    it `;`, or none) and isn't piped itself, and not turned off (`+o pipefail`) since."""
    847-    on = False
    848-    for j in range(before):
    849-        if any(sep not in ("", ";") for sep, _ in parts[1 : j + 1]):
    850-            break
    851-        words = parts[j][1].split()
    852-        if words[:1] != ["set"] or (j + 1 < len(parts) and parts[j + 1][0] == "|"):
    853-            continue
    854-        for flag, word in zip(words, words[1:], strict=False):
    855-            if word == "pipefail" and flag[:1] in "-+" and flag.endswith("o"):
    856-                on = flag[0] == "-"
    857-    return on
    858-
    859-
    860-def _piped(parts: list[tuple[str, str]], i: int) -> bool:
    861-    """Whether part `i` is a pipeline's earlier stage, piped into the next, with no
    862-    `set -o pipefail` on for it (`_pipefail()`), so the call's exit never tells its own (263)."""
    863-    if i + 1 >= len(parts) or parts[i + 1][0] != "|":
    864-        return False
    865-    while i and parts[i][0] == "|":

