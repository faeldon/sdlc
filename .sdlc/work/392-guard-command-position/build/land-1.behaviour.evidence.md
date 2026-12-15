# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4c30734e-764e-4428-8042-25f12a75f2d4
Task: land-review

### Call 1

Command:
    git diff c88e1cc3f3adef2dad7ab4d517256694e50395fc...HEAD --stat && ls .sdlc/work/392-guard-command-position .sdlc/work/392-guard-command-position/build
Exit: 0
Output:
    checks.md
    decision.md
    decisions.md
    entries.md
    findings.md
    intent.md
    notes.md
    plan.md
    reviews
    runs
    spec.md

    .sdlc/work/392-guard-command-position/build:
    land-1.gate.md
    land-accept.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 2

Command:
    uv run --group dev pytest tests/test_guard.py -q -n 2 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...

    ........................................................................ [ 63%]
    ..........................................                               [100%]
    114 passed in 29.44s

### Call 3

Command:
    S=$(mktemp -d) && printf '%s\n' '{"tool_name":"Bash","tool_input":{"command":"cat > i.md <<'"'"'EOF'"'"'\ndon'"'"'t run sdlc.py retro\nEOF"},"transcript_path":"/nonexistent"}' | python3 scripts/guard.py; echo "mention exit $?"; printf '%s\n' '{"tool_name":"Bash","tool_input":{"command":"uv run --quiet --script \"${CLAUDE_PLUGIN_ROOT}\"/scripts/sdlc.py inbox-commit"},"transcript_path":"/nonexistent"}' | python3 scripts/guard.py; echo "run exit $?"
Exit: none (PreToolUse:Bash hook error: `sdlc.py retro` is a step of /sdlc:retro; `sdlc.py inbox-commit` is a step of /sdlc:bug or /sdlc:idea or /sdlc:triage, a skill only the person starts. Ask the person to start /sdlc:bug or /sdlc:idea or /sdlc:retr)
Output:
    PreToolUse:Bash hook error: `sdlc.py retro` is a step of /sdlc:retro; `sdlc.py inbox-commit` is a step of /sdlc:bug or /sdlc:idea or /sdlc:triage, a skill only the person starts. Ask the person to start /sdlc:bug or /sdlc:idea or /sdlc:retr

### Call 4

Command:
    python3 - <<'PY'
    import json,subprocess
    n="sdlc"+".py"
    cases={"mention":"cat > i.md <<'EOF'\ndon't run %s retro\nEOF"%n,
    "run":"uv run --quiet --script x/%s inbox-commit"%n,
    "commit":'git commit -m "about %s close 012"'%n,
    "subst":'git commit -m "$(uv run --script x/%s new x)"'%n}
    for k,c in cases.items():
        p=subprocess.run(["python3","scripts/guard.py"],input=json.dumps({"tool_name":"Bash","tool_input":{"command":c},"transcript_path":"/nonexistent"}),capture_output=True,text=True)
        print(k,p.returncode,p.stdout[:120])
    PY
Exit: 0
Output:
    mention 0 {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permissionDecisionReason": "The sdl
    run 0 {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permissionDecisionReason": "The sdl
    commit 0 {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permissionDecisionReason": "The sdl
    subst 0 {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permissionDecisionReason": "The sdl

### Call 5

Command:
    python3 - <<'PY'
    import json,subprocess
    n="sdlc"+".py"
    c="cat > i.md <<'EOF'\ndon't run %s retro\nEOF"%n
    p=subprocess.run(["python3","scripts/guard.py"],input=json.dumps({"tool_name":"Bash","tool_input":{"command":c},"transcript_path":"/nonexistent"}),capture_output=True,text=True)
    print(p.stdout,p.stderr)
    import importlib.util
    s=importlib.util.spec_from_file_location("g","scripts/guard.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    print(m.run_steps(c), m.subcommands(c))
    PY
    git rev-parse HEAD; git status --short | head
Exit: 0
Output:
    {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permissionDecisionReason": "The sdlc guard couldn't tell whether the person started the skill that runs `sdlc.py retro`: the session's transcript couldn't

    ['retro'] ['retro']
    ce04b9e89cac2e0b662dbd8a2e354d49e9143b53
     M .sdlc/work/392-guard-command-position/build/land-accept.md
     M .sdlc/work/392-guard-command-position/runs/land-step.md
     M .sdlc/work/392-guard-command-position/runs/land-times.jsonl
     M .sdlc/work/392-guard-command-position/runs/machine-use.jsonl
     M .sdlc/work/392-guard-command-position/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/392-guard-command-position/build/land-1.gate.md

### Call 6

Command:
    python3 - <<'PY'
    import importlib.util
    s=importlib.util.spec_from_file_location("g","scripts/guard.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    n="sdlc"+".py"
    for c in ["cat > i.md <<'EOF'\ndon't run %s retro\nEOF"%n,"cat > i.md <<'EOF'\nsee %s retro here\nEOF"%n,"cat > i.md <<'EOF'\nsee %s retro here\nEOF\n"%n,"cat <<'EOF'\ndon't %s retro\nEOF"%n]:
        try: print(repr(c[:30]), m._scan(c,0) if hasattr(m,'_scan') else None)
        except Exception as e: print(repr(c[:30]),'EXC',type(e).__name__)
        print(m.run_steps(c))
    PY
Exit: 0
Output:
    "cat > i.md <<'EOF'\ndon't run s" EXC TypeError
    ['retro']
    "cat > i.md <<'EOF'\nsee sdlc.py" EXC TypeError
    ['retro']
    "cat > i.md <<'EOF'\nsee sdlc.py" EXC TypeError
    ['retro']
    "cat <<'EOF'\ndon't sdlc.py retr" EXC TypeError
    ['retro']

### Call 7

Command:
    grep -n "def run_steps" -A40 scripts/guard.py | head -80; grep -n "issue-391" -B2 -A8 tests/test_guard.py | head -40
Exit: 0
Output:
    154-        nonlocal word, quoted, redirect
    155-        if word is None:
    156-            return
    157-        value = "".join(word)
    158-        if redirect in ("here", "here-"):
    159-            pending.append((value, redirect == "here-", quoted, cur))
    160-        elif redirect == "string":
    161-            cur.bodies.append((value, False))
    162-        elif redirect != "drop":
    352-    "command",
    353-    [
    354:        pytest.param(ISSUE_391, id="issue-391-heredoc"),
    355-        pytest.param("tee notes.md <<'EOF'\nthen sdlc.py new x, don't\nEOF", id="tee-heredoc"),
    356-        pytest.param(
    357-            'gh issue create --title t --body-file - <<"EOF"\nsdlc.py ship 012 it\'s\nEOF',
    358-            id="gh-heredoc",
    359-        ),  # fmt: skip
    360-        pytest.param("cat > b.md <<EOF\nrun sdlc.py new x later\nEOF", id="unquoted-heredoc"),
    361-        pytest.param('git commit -m "Say why sdlc.py close 012 refuses"', id="commit-message"),
    362-        pytest.param(

### Call 8

Command:
    python3 - <<'PY'
    import importlib.util,traceback
    s=importlib.util.spec_from_file_location("g","scripts/guard.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    n="sdlc"+".py"
    c="cat <<'EOF'\nsee %s retro\nEOF"%n
    f=[]
    try: m._scan(c,0,0,f);print(f)
    except BaseException: traceback.print_exc()
    print(m.run_steps(c))
    PY
    python3 --version; which python3
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 6, in <module>
      File "scripts/guard.py", line 270, in _scan
        return _finish(text, start, n, depth, found, commands)
      File "scripts/guard.py", line 279, in _finish
        _judge(command, depth, found)
      File "scripts/guard.py", line 404, in _judge
        for a, b in zip(words, words[1:], strict=False):
    TypeError: zip() takes no keyword arguments
    ['retro']
    Python 3.9.18
    /opt/homebrew/anaconda3/bin/python3

### Call 9

Command:
    cat hooks/hooks.json | head -30; head -12 scripts/guard.py
Exit: 0
Output:
                "command": "uv run --quiet --script \"${CLAUDE_PLUGIN_ROOT}\"/scripts/guard.py",
                "timeout": 10
              }
            ]
          }
        ]
      }
    }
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

### Call 10

Command:
    cat > /tmp/g392.py <<'PY'
    import json,subprocess
    n="sdlc"+".py"
    cases={"mention":"cat > i.md <<'EOF'\ndon't run %s retro\nEOF"%n,
    "run":"uv run --quiet --script x/%s inbox-commit"%n,
    "commit":'git commit -m "about %s close 012"'%n,
    "subst":'git commit -m "$(uv run --script x/%s new x)"'%n,
    "bashheredoc":"bash <<'EOF'\nuv run --script x/%s new x\nEOF"%n,
    "unterminated_run":'uv run --quiet --script x/%s new x; echo "oops'%n,
    "unterminated_mention":'git commit -m "about %s new x'%n}
    for k,c in cases.items():
        p=subprocess.run(["uv","run","--quiet","--script","scripts/guard.py"],input=json.dumps({"tool_name":"Bash","tool_input":{"command":c},"transcript_path":"/nonexistent"}),capture_output=True,text=True)
        print(k,p.returncode,repr(p.stdout[:90]))
    PY
    python3 /tmp/g392.py
Exit: 0
Output:
    mention 0 ''
    run 0 '{"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permi'
    commit 0 ''
    subst 0 '{"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permi'
    bashheredoc 0 '{"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permi'
    unterminated_run 0 '{"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permi'
    unterminated_mention 0 ''

### Call 11

Command:
    git diff c88e1cc3f3adef2dad7ab4d517256694e50395fc...HEAD -- docs/REFERENCE.md; sed -n 12,60p scripts/guard.py
Exit: 0
Output:
    """

    from __future__ import annotations

    import importlib.util
    import json
    import re
    import sys
    from pathlib import Path

    HERE = Path(__file__).resolve().parent
    SKILLS = HERE.parent / "skills"
    # `sdlc.py`'s `READ_ONLY`, copied since that script can't be loaded here; pinned by
    # `tests/test_guard.py::test_guard_read_only_is_sdlcs`.
    READ_ONLY = (
        "status", "vet", "config", "next", "undone", "checks", "context", "readiness", "unreleased",
        "drift", "next-entry", "bugs", "intake", "closes", "preflight", "nits", "findings", "groups",
    )  # fmt: skip
    SHELL_TOOLS = ("Bash", "PowerShell")
    # A run of `sdlc.py <subcommand>`, wherever the plugin is installed: a quoted path ends in a quote.

