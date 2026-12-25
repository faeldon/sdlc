# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2eb53f53-9d24-4363-b4a1-8f9270220476
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/578-evidence-note-and-unused-role; git diff --stat ad4f1fea35cc36acf01850e0b63efea3ea1029a0...HEAD | tail -20; cat .sdlc/work/578-*/intent.md | head -60; cat .sdlc/work/578-*/checks.md; ls .sdlc/work/578-*/build/
Exit: 0
Output:
    ```sh
    grep -q '^def _wrong(text: str, run: Run) -> str | None:$' plugins/factory/scripts/evidence.py && grep -q 'wrong := _wrong(part or command, run):' plugins/factory/scripts/evidence.py && ! grep -q '_wrong(.*role' plugins/factory/scripts/evid
    ```

    ## The evidence note says whose replies are checked against the record

    Only rewording the note back could fail it.

    ```sh
    python3 -c 'import ast, sys; t = ast.parse(open("plugins/factory/scripts/evidence.py").read()); n = [ast.literal_eval(a.value) for a in t.body if isinstance(a, ast.Assign) and getattr(a.targets[0], "id", "") == "EVIDENCE_NOTE"][0]; sys.exit
    ```
    land-1.gate.md
    land-2.gate.md
    land-accept.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/578-evidence-note-and-unused-role; git diff ad4f1fea35cc36acf01850e0b63efea3ea1029a0...HEAD -- plugins tests; head -15 .sdlc/work/578-*/build/land-2.gate.md; grep -n "_wrong" plugins/factory/scripts/evidence.py; grep -rn "_wrong(" plugins tests | grep -v evidence.py: | head
Exit: 0
Output:
                     at = f"`{shown}`: `{_shown(part)}`" if part else f"`{shown}`"
                     problems.append(_problem(f"{where}: {at}: {wrong}"))
             if runs:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --remote
    Remote: land_remote
    Build: e541ec99ba6c09e9
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 630.6
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:
    1300:def _wrong(text: str, run: Run) -> str | None:
    1383:            if wrong := _wrong(part or command, run):

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/578-evidence-note-and-unused-role; grep -rln "EVIDENCE_NOTE" tests | head; SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests -k "evidence_note or EVIDENCE_NOTE or modules" 2>&1 | tail -5
Exit: 0
Output:
    tests/test_modules.py

    ........................................................................ [ 35%]
    ........................................................................ [ 70%]
    ...........................................................              [100%]
    203 passed in 18.38s

