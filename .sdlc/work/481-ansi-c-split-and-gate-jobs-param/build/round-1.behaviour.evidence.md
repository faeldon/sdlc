# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6a37a6cf-c41f-44bb-85ab-0846bc6098ad
Task: review

### Call 1

Command:
    cd .sdlc/work/481-ansi-c-split-and-gate-jobs-param && ls; cat intent.md; ls build; cat build/round-1.gate.md | head -30; cat checks.md 2>/dev/null; git log --oneline -3; git diff --stat $(git merge-base HEAD origin/HEAD 2>/dev/null || echo HEAD~1) HEAD | tail -10
Exit: 0
Output:
    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
    393a2b25 Close 479-findings-never-hold-a-change
    cb91beb3 An informational finding never holds a change in Needs you; the landing lists it and its yes records it as seen
    403cb2a7 Close 475-retire-gate-jobs

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/481-ansi-c-split-and-gate-jobs-param && git status --short | head -30; grep -rn "gate_jobs" --include=*.py plugins scripts tests | head -20; git diff HEAD -- plugins/factory/scripts/evidence.py
Exit: 0
Output:
                 return whole, UNSPLIT_SUBSHELL
             elif command.startswith("<<<", i):
    @@ -1279,7 +1308,7 @@ def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[
             return [f"{where} {EVIDENCE_NO_SECTION}: each command your claims rest on, as "
                     "`$ <command>`"]  # fmt: skip
         cited = [_redacted(command, shapes) for command in cited]
    -    printed = {_command_key(line) for call in recorded for line in call["output"].splitlines()}
    +    printed = {_command_key(line) for call in recorded for line in _lines(call["output"])}
         last = {_command_key(call["command"]): call for call in calls}
         own = _own_checkout(root)
         problems, citing, cited_home = [], 0, {own, BARE_CLONE}
    @@ -1392,7 +1421,7 @@ def write_evidence_record(
         if not before:
             name = target.relative_to(folder).as_posix()
             before = f"# Evidence: {name}\n\n{EVIDENCE_NOTE}\n\n"
    -    k = sum(1 for line in before.splitlines() if line.startswith("## Run ")) + 1
    +    k = sum(1 for line in _lines(before) if line.startswith("## Run ")) + 1
         shapes = factory.evidence_redact(root)
         told = evidence_run_text(k, session, task, redacted_calls(calls, shapes), replaced)
         run = factory._placeholders(factory._own_folder(told, folder.name), root)

### Call 3

Command:
    cd plugins/factory/scripts && python3 -I - <<'EOF'
    import importlib.util,sys
    sys.path.insert(0,'.')
    s=importlib.util.spec_from_file_location('ev','evidence.py');m=importlib.util.module_from_spec(s)
    try:
        s.loader.exec_module(m)
    except Exception as e: print("load",e)
    c="echo $'it\\'s' && true"
    print(m._split(c)); print(m._still_open(c)); print(m._still_open("echo $'it\\'s"))
    print(m.command_parts(c))
    t=m.evidence_run_text(1,"s","t",[{"command":"echo $'a\u2028b'","exit":0,"output":"x\u2028y\n","why":None}],None) if hasattr(m,'evidence_run_text') else None
    print(repr(t)); print(m.read_evidence_record(t))
    EOF
Exit: 0
Output:
    ([('', "echo $'it\\'s'"), ('&&', 'true')], None)
    False
    True
    [('', "echo $'it\\'s'"), ('&&', 'true')]
    "## Run 1\n\nSession: s\nTask: t\n\n### Call 1\n\nCommand:\n    echo $'a\u2028b'\nExit: 0\nOutput:\n    x\u2028y\n\n"
    [{'run': 1, 'command': "echo $'a\u2028b'", 'exit': 0, 'why': None, 'output': 'x\u2028y'}]

### Call 4

Command:
    uv run --group dev pytest -q -n 2 tests/test_evidence_record.py tests/test_machine.py tests/test_modules.py tests/test_gate_queue.py tests/test_hand_gate.py 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...


    no tests ran in 0.19s

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/481-ansi-c-split-and-gate-jobs-param && uv run --group dev pytest -q -n 2 tests/test_evidence_record.py tests/test_machine.py tests/test_modules.py tests/test_gate_queue.py tests/test_hand_gate.py 2>&1 | tail -5
Exit: 0
Output:
    ........................................................................ [ 80%]
    ........................................................................ [ 89%]
    ........................................................................ [ 97%]
    .........................                                                [100%]
    889 passed in 87.65s (0:01:27)

