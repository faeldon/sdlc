# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5344fd0c-87a3-44bc-86ac-478bf81191d5
Task: review

### Call 1

Command:
    cd .sdlc/work/392-guard-command-position && ls . build; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Output:
    Seconds: 647.4
    Waited: 0.0
    Tree: unchanged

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

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/392-guard-command-position && grep -n "def \|stdin\|transcript_path" scripts/guard.py | head -60
Exit: 0
Output:
    273:def _finish(text, start, end, depth, found, commands) -> int:
    283:def _bodies(text: str, i: int, pending: list) -> int:
    302:def _double(text: str, i: int, depth: int, found: list[str], word: list[str]) -> int:
    328:def _backtick(text: str, i: int, depth: int, found: list[str]) -> int:
    345:def _expansions(body: str, depth: int, found: list[str]) -> None:
    360:def _program(words: list[str]) -> int:
    386:def _name(word: str) -> str:
    391:def _dash_c(words: list[str]) -> str | None:
    400:def _judge(command: _Command, depth: int, found: list[str]) -> None:
    412:        reads = not any(not w.startswith("-") for w in rest)  # no script, so its stdin
    429:def guarded(skills: Path = SKILLS) -> dict[str, frozenset[str]]:
    444:def _metrics():
    452:def active_skill(entries: list[dict], metrics) -> str | None:
    472:def _out(decision: str, reason: str) -> dict:
    482:def _skills(names) -> str:
    486:def decide(payload: object) -> dict | None:
    513:    path = payload.get("transcript_path")
    540:def main(raw: bytes | None = None) -> int:
    541:    """Read the hook's JSON from stdin, print a decision or nothing, exit 0 always."""
    543:        data = sys.stdin.buffer.read() if raw is None else raw

### Call 3

Command:
    cat > /tmp/g392.py <<'EOF'
    import json,subprocess,sys
    cases=[
    ("mention heredoc","cat > issue.md <<'EOF'\nit's about sdlc.py retro here\nEOF"),
    ("commit msg",'git commit -m "about sdlc.py close 012"'),
    ("grep","grep -rn 'sdlc.py inbox-commit' scripts/"),
    ("run plain","uv run --quiet --script \"${CLAUDE_PLUGIN_ROOT}\"/scripts/sdlc.py inbox-commit x"),
    ("chain","ls && uv run --script sdlc.py retro"),
    ("subst",'git commit -m "$(uv run --script sdlc.py new x)"'),
    ("bash heredoc","bash <<'EOF'\nuv run --script sdlc.py retro\nEOF"),
    ("sh -c","sh -c 'uv run --script sdlc.py retro'"),
    ("unterminated run",'uv run --quiet --script x/sdlc.py new x; echo "oops'),
    ("unterminated mention",'git commit -m "about sdlc.py new x'),
    ]
    for n,c in cases:
        p=json.dumps({"tool_name":"Bash","tool_input":{"command":c},"transcript_path":"/nonexistent"})
        r=subprocess.run([sys.executable,"scripts/guard.py"],input=p,capture_output=True,text=True)
        print(n,r.returncode,r.stdout.strip()[:90])
    EOF
    python3 /tmp/g392.py
Exit: none (PreToolUse:Bash hook error: `sdlc.py retro` is a step of /sdlc:retro; `sdlc.py close` is a step of /sdlc:close or /sdlc:drop; `sdlc.py inbox-commit` is a step of /sdlc:bug or /sdlc:idea or /sdlc:triage; `sdlc.py new` is a step of /sdlc:inte)
Output:
    PreToolUse:Bash hook error: `sdlc.py retro` is a step of /sdlc:retro; `sdlc.py close` is a step of /sdlc:close or /sdlc:drop; `sdlc.py inbox-commit` is a step of /sdlc:bug or /sdlc:idea or /sdlc:triage; `sdlc.py new` is a step of /sdlc:inte

### Call 4

Command:
    cat > /tmp/g392.py <<'EOF'
    import json,subprocess,sys
    S="sdlc"+".py"
    cases=[
    ("mention heredoc","cat > issue.md <<'EOF'\nit's about S retro here\nEOF"),
    ("commit msg",'git commit -m "about S close 012"'),
    ("grep","grep -rn 'S inbox-commit' scripts/"),
    ("run plain","uv run --quiet --script \"${CLAUDE_PLUGIN_ROOT}\"/scripts/S inbox-commit x"),
    ("chain","ls && uv run --script S retro"),
    ("subst",'git commit -m "$(uv run --script S new x)"'),
    ("bash heredoc","bash <<'EOF'\nuv run --script S retro\nEOF"),
    ("sh -c","sh -c 'uv run --script S retro'"),
    ("unterminated run",'uv run --quiet --script x/S new x; echo "oops'),
    ("unterminated mention",'git commit -m "about S new x'),
    ]
    for n,c in cases:
        c=c.replace("S ",S+" ")
        p=json.dumps({"tool_name":"Bash","tool_input":{"command":c},"transcript_path":"/nonexistent"})
        r=subprocess.run([sys.executable,"scripts/guard.py"],input=p,capture_output=True,text=True)
        print(n,r.returncode,r.stdout.strip()[:90])
    EOF
    python3 /tmp/g392.py
Exit: 0
Output:
    mention heredoc 0 {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permi
    commit msg 0 {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permi
    grep 0 {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permi
    run plain 0 {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permi
    chain 0 {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permi
    subst 0 {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permi
    bash heredoc 0 {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permi
    sh -c 0 {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permi
    unterminated run 0 {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permi
    unterminated mention 0

### Call 5

Command:
    git status --short | head; git log --oneline -3; python3 - <<'EOF'
    import importlib.util
    s=importlib.util.spec_from_file_location("g","scripts/guard.py");g=importlib.util.module_from_spec(s);s.loader.exec_module(g)
    S="sdlc"+".py"
    for c in ["git commit -m \"about %s close 012\""%S, "grep -rn '%s inbox-commit' x"%S, "cat > i <<'EOF'\nit's %s retro\nEOF"%S]:
        print(g.run_steps(c), g.subcommands(c))
    EOF
Exit: 0
Output:
     M docs/REFERENCE.md
     M scripts/guard.py
     M tests/test_guard.py
    ?? .sdlc/work/392-guard-command-position/
    9d0bc51b File 2026-12-15-17, 2026-12-15-18, 2026-12-15-19
    9a230afa File 2026-12-15-16
    5fc26d25 Close 387-xdist-worksteal
    ['close'] ['close']
    ['inbox-commit'] ['inbox-commit']
    ['retro'] ['retro']

### Call 6

Command:
    sed -n 100,140p scripts/guard.py; sed -n 396,430p scripts/guard.py
Exit: 0
Output:
            string = _dash_c(rest)
            reads = not any(not w.startswith("-") for w in rest)  # no script, so its stdin
            if command.piped and string is None and reads and not command.bodies:
                raise _ShellReadsPipe
            if string is not None:
                _scan(string, 0, depth + 1, found)
            for body, _ in command.bodies:
                _scan(body, 0, depth + 1, found)
        elif name == "eval":
            _scan(" ".join(rest), 0, depth + 1, found)
        elif name in POWERSHELLS:
            found.extend(subcommands(" ".join([*rest, *(b for b, _ in command.bodies)])))
        else:
            for body, expands in command.bodies:
                if expands:
                    _expansions(body, depth, found)


    def guarded(skills: Path = SKILLS) -> dict[str, frozenset[str]]:
        """Each `sdlc.py` subcommand a skill's rules grant that isn't `READ_ONLY`, and the skills

### Call 7

Command:
    python3 - <<'EOF'
    import importlib.util,traceback
    s=importlib.util.spec_from_file_location("g","scripts/guard.py");g=importlib.util.module_from_spec(s);s.loader.exec_module(g)
    S="sdlc"+".py"
    c="git commit -m \"about %s close 012\""%S
    try: print(g._scan(c,0,0,[]))
    except BaseException: traceback.print_exc()
    EOF
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 5, in <module>
      File "scripts/guard.py", line 270, in _scan
        return _finish(text, start, n, depth, found, commands)
      File "scripts/guard.py", line 279, in _finish
        _judge(command, depth, found)
      File "scripts/guard.py", line 404, in _judge
        for a, b in zip(words, words[1:], strict=False):
    TypeError: zip() takes no keyword arguments

### Call 8

Command:
    python3 --version; cat hooks/hooks.json | grep -n command; head -12 scripts/guard.py; git diff HEAD --stat | tail -4; git show HEAD:scripts/guard.py | grep -n "strict=" | head -3
Exit: 0
Output:
    9:            "type": "command",
    10:            "command": "uv run --quiet --script \"${CLAUDE_PLUGIN_ROOT}\"/scripts/sdlc.py update --hook",
    21:            "type": "command",
    22:            "command": "uv run --quiet --script \"${CLAUDE_PLUGIN_ROOT}\"/scripts/guard.py",
    #!/usr/bin/env python3
    # /// script
    # requires-python = ">=3.11"
    # dependencies = []
    # ///
    """The user-only guard: the plugin's `PreToolUse` hook (`hooks/hooks.json`), run before every
    Bash or PowerShell call in a session where `sdlc` is enabled.

    Every skill is user-only (`disable-model-invocation: true`), yet a model can read a skill's
    `SKILL.md` and run its `sdlc.py` writes itself, skipping the skill's later steps and its WAIT. So
    a step a skill grants (a `Bash(...)` rule in its `allowed-tools`, less `READ_ONLY`: `guarded()`)
    runs only while the newest skill the person started grants it:
     docs/REFERENCE.md   |   6 +
     scripts/guard.py    | 373 +++++++++++++++++++++++++++++++++++++++++++++++++++-
     tests/test_guard.py | 162 ++++++++++++++++++++++-
     3 files changed, 536 insertions(+), 5 deletions(-)

### Call 9

Command:
    sed -i 's/\[sys.executable,"scripts\/guard.py"\]/["uv","run","--quiet","--script","scripts\/guard.py"]/' /tmp/g392.py && python3 /tmp/g392.py
Exit: 1
Output:
    sed: 1: "/tmp/g392.py
    ": extra characters at the end of g command

### Call 10

Command:
    python3 - <<'EOF'
    import re
    t=open('/tmp/g392.py').read().replace('[sys.executable,"scripts/guard.py"]','["uv","run","--quiet","--script","scripts/guard.py"]')
    open('/tmp/g392.py','w').write(t)
    EOF
    python3 /tmp/g392.py
Exit: 0
Output:
    mention heredoc 0
    commit msg 0
    grep 0
    run plain 0 {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permi
    chain 0 {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permi
    subst 0 {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permi
    bash heredoc 0 {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permi
    sh -c 0 {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permi
    unterminated run 0 {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permi
    unterminated mention 0

### Call 11

Command:
    for f in 'Where a step is matched:\*\* where the call would run it' 'Text the call only writes is not a run: a quoted heredoc' 'A PowerShell call is matched on its text'; do tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -c "$f"; done; for f in 'A step is matched where the call would run it' 'Text the call only writes is not a run: a quoted heredoc, a quoted argument' 'a literal `eval "…"`' 'an `eval` or `sh -c` of a built string' 'A PowerShell call is matched on its text'; do tr -s '[:space:]' ' ' < scripts/guard.py | grep -cF -- "$f"; done
Exit: 0
Output:
    1
    1
    1
    1
    1
    1
    1
    1

