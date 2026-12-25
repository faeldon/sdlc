# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 002ebcdf-fb8b-4fba-81f7-6d69ae0b8cb6
Task: review

### Call 1

Command:
    cd .sdlc/work/578-evidence-note-and-unused-role && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md; cat build/round-1.gate.md | head -30; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) | tail -15
Exit: 0
Output:
    From: check, 489.8s, ended 2026-12-25T14:13:43Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 833e27ff449f49ab79e7c34d1e05feb26128992a
    Changed: ec0230bec7026525aa07808c7d96d286a645ba62d183e121cfd983df250db559
    Remote: round_remote
    Build: 075552345134144c
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
     plugins/factory/scripts/evidence.py | 15 ++++++++-------
     1 file changed, 8 insertions(+), 7 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/578-evidence-note-and-unused-role && git diff $(git merge-base HEAD main) -- plugins/factory/scripts/evidence.py; grep -n "_wrong(" plugins/factory/scripts/evidence.py; uv run --group dev pytest -q -n 2 tests -k "evidence" 2>&1 | tail -5
Exit: 0
Output:
    +    its `` `<citation>`: ``; None when it did what was expected."""
         call, whole, known, piped, flip = run
         why, shown = call["why"], _shown(call["command"])
         if _refused(call):
    @@ -1379,7 +1380,7 @@ def _judged(root: Path, folder: Path, reply: Path, role: str) -> list[dict]:
                 continue
             citing += 1
             for part, run in runs:
    -            if wrong := _wrong(part or command, run, role):
    +            if wrong := _wrong(part or command, run):
                     at = f"`{shown}`: `{_shown(part)}`" if part else f"`{shown}`"
                     problems.append(_problem(f"{where}: {at}: {wrong}"))
             if runs:
    1300:def _wrong(text: str, run: Run) -> str | None:
    1383:            if wrong := _wrong(part or command, run):

    ........................................................................ [ 42%]
    ........................................................................ [ 85%]
    ........................                                                 [100%]
    168 passed in 22.12s

