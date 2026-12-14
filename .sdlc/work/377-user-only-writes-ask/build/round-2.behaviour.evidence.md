# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: fee81e8a-14ae-4be6-b0a6-de88e6349531
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/377-user-only-writes-ask; ls .sdlc/work/377-user-only-writes-ask .sdlc/work/377-user-only-writes-ask/*/; git log --oneline | head -8; git status --short; echo $SDLC_CPUS
Exit: 0
Output:
    9a3dd56b Close 376-bash-rules-keep-holds
    0186b5bb Let per-command holds reach hosts whose Bash rules the wrapper can't change
    470cfa14 Close 373-round-gate-narrows
    c7210cb9 Make a round gate run what its round changed, and measure what it misses
    3cbb8aa1 Close 374-machine-holds-by-default
     M .sdlc/setup.json
     M AGENTS.md
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M guide/process.md
     M hooks/hooks.json
     M skills/setup/drafts.md
     M tests/test_round_tests.py
     M tests/test_skills.py
     M tests/test_windows.py
    ?? .sdlc/work/377-user-only-writes-ask/
    ?? scripts/guard.py
    ?? tests/test_guard.py
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/377-user-only-writes-ask; grep -nE -A3 "^(COMMAND_RE|SKILL_RE)|^def (_lines|_entry_text|_harness|_only_tool_results)" scripts/metrics.py; cat hooks/hooks.json; cat .sdlc/work/377-user-only-writes-ask/reviews/round-1/behaviour.md
Exit: 0
Output:
            try:
                e = json.loads(line)
            except ValueError:
                continue
            if e.get("type") != "user" or e.get("isMeta"):
                continue
            c = (e.get("message") or {}).get("content")
            t = c if isinstance(c, str) else " ".join(
                b.get("text", "") for b in c or [] if isinstance(b, dict) and b.get("type") == "text")
            first = re.match(r"\s*<(command-[a-z]+)>", t)
            if first and re.search(r"<command-name>/sdlc[^<]*</command-name>", t):
                count[first[1]] += 1
    print("typed sdlc commands in real transcripts, by their first tag:", dict(count))
    EOF

    $ uv run --group dev pytest -q -n 1 tests/test_guard.py

    $ uv run --quiet --script scripts/sdlc.py drift

    $ echo '{"tool_name":"Bash","tool_input":{"command":"ls"}}' | uv run --quiet --script scripts/guard.py

### Call 3

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/377-user-only-writes-ask/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets"
            ]
          }
        }
      }
    }

### Call 4

Command:
    uv run --group dev pytest -q -n 1 tests/test_guard.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..........................................................               [100%]
    58 passed in 0.59s

### Call 5

Command:
    python3 -I - "$PWD" <<'EOF'
    import json, subprocess, sys, tempfile
    from pathlib import Path

    root = Path(sys.argv[1])

    def u(text, **kw):
        return {"type": "user", "message": {"role": "user", "content": text}, **kw}

    def typed(name):
        return u(f"<command-message>{name}</command-message>\n<command-name>/{name}</command-name>\n<command-args></command-args>")

    cases = {
        "typed /sdlc:intent (as recorded)": [typed("sdlc:intent")],
        "... then a reply opening with /tmp": [typed("sdlc:intent"), u("/tmp is where drafts live")],
        "... then /sdlc-factory:land (as recorded)": [typed("sdlc:intent"), typed("sdlc-factory:land")],
        "... then /other:thing (as recorded)": [typed("sdlc:intent"), typed("other:thing")],
        "text form ' /sdlc:intent'": [u(" /sdlc:intent reopen drafts")],
        "typed /sdlc:status": [typed("sdlc:status")],
        "task notification quoting the tag": [u("<command-name>/sdlc:intent</command-name>", origin={"kind": "task-notification"})],
    }
    with tempfile.TemporaryDirectory() as tmp:
        for label, entries in cases.items():
            t = Path(tmp) / "s.jsonl"
            t.write_text("".join(json.dumps(e) + "\n" for e in entries))
            hook = {"tool_name": "Bash", "transcript_path": str(t), "tool_input": {
                "command": f'uv run --quiet --script "{root}"/scripts/sdlc.py new reopen-drafts'}}
            r = subprocess.run(["uv", "run", "--quiet", "--script", str(root / "scripts/guard.py")],
                               input=json.dumps(hook), capture_output=True, encoding="utf-8")
            got = json.loads(r.stdout)["hookSpecificOutput"]["permissionDecision"] if r.stdout.strip() else "(nothing printed)"
            print(f"{label}: exit {r.returncode}: {got}{' STDERR ' + r.stderr if r.stderr else ''}")
    EOF
Exit: 0
Output:
    typed /sdlc:intent (as recorded): exit 0: (nothing printed)
    ... then a reply opening with /tmp: exit 0: (nothing printed)
    ... then /sdlc-factory:land (as recorded): exit 0: deny
    ... then /other:thing (as recorded): exit 0: deny
    text form ' /sdlc:intent': exit 0: (nothing printed)
    typed /sdlc:status: exit 0: deny
    task notification quoting the tag: exit 0: deny

### Call 6

Command:
    python3 -I - "$PWD" <<'EOF'
    import collections, importlib.util, re, sys
    from pathlib import Path

    root = Path(sys.argv[1])
    def load(n):
        s = importlib.util.spec_from_file_location(n, root / "scripts" / f"{n}.py")
        m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
    sys.dont_write_bytecode = True
    guard, metrics = load("guard"), load("metrics")
    grants = guard.guarded()
    typed, steps = collections.Counter(), collections.Counter()
    for f in (Path.home() / ".claude" / "projects").glob("*/*.jsonl"):
        entries = metrics._lines(f) or []
        skill = None
        for e in entries:
            m = e.get("message") if isinstance(e.get("message"), dict) else {}
            c = m.get("content")
            if e.get("type") == "user" and not e.get("isMeta") and not metrics._harness(e) and not metrics._only_tool_results(c):
                t = metrics._entry_text(c)
                found = re.match(r"\s*(?:<command-message>[^<]*</command-message>\s*)?<command-name>/(sdlc:[a-z-]+)</command-name>", t)
                if found:
                    typed["recognised" if guard.active_skill([e], metrics) == found[1] else "MISSED"] += 1
            new = guard.active_skill([e], metrics) if e.get("type") == "user" else None
            if e.get("type") == "user" and not e.get("isMeta") and not metrics._harness(e) and not metrics._only_tool_results(c):
                t = guard.MESSAGE_RE.sub("", metrics._entry_text(c), count=1)
                if metrics.COMMAND_RE.match(t) or guard.TEXT_COMMAND_RE.match(t):
                    skill = new
            if e.get("type") == "assistant" and isinstance(c, list):
                for b in c:
                    if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") == "Bash":
                        cmd = str((b.get("input") or {}).get("command", ""))
                        for s in dict.fromkeys(guard.subcommands(cmd)):
                            if s in grants:
                                own = skill.split(":", 1)[1] if skill and skill.startswith("sdlc:") else None
                                if own in grants[s]:
                                    steps["passes"] += 1
                                else:
                                    steps[f"deny: {s} under {skill}"] += 1
    print("typed sdlc commands:", dict(typed))
    print("guarded steps in real sessions:", dict(steps.most_common()))
    EOF
Exit: 1
Output:
    Traceback (most recent call last):
      File "<stdin>", line 9, in <module>
      File "<stdin>", line 7, in load
      File "<frozen importlib._bootstrap_external>", line 850, in exec_module
      File "<frozen importlib._bootstrap>", line 228, in _call_with_frames_removed
      File "<path-to-clone>/.claude/worktrees/377-user-only-writes-ask/scripts/metrics.py", line 260, in <module>
        TOKEN_KEYS = <redacted>, ("in", "cache_create", "cache_read", "out"), strict=True))
    TypeError: zip() takes no keyword arguments

### Call 7

Command:
    echo '{"tool_name":"Bash","tool_input":{"command":"ls"}}' | uv run --quiet --script scripts/guard.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 8

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --quiet --no-project --python 3.12 python -I - "$PWD" <<'EOF'
    import collections, importlib.util, re, sys
    from pathlib import Path

    root = Path(sys.argv[1])
    def load(n):
        s = importlib.util.spec_from_file_location(n, root / "scripts" / f"{n}.py")
        m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
    guard, metrics = load("guard"), load("metrics")
    grants = guard.guarded()
    typed, steps = collections.Counter(), collections.Counter()
    for f in (Path.home() / ".claude" / "projects").glob("*/*.jsonl"):
        skill = None
        for e in metrics._lines(f) or []:
            m = e.get("message") if isinstance(e.get("message"), dict) else {}
            c = m.get("content")
            if e.get("type") == "user" and not e.get("isMeta") and not metrics._harness(e) and not metrics._only_tool_results(c):
                text = metrics._entry_text(c)
                found = re.match(r"\s*(?:<command-message>[^<]*</command-message>\s*)?<command-name>/(sdlc:[a-z-]+)</command-name>", text)
                if found:
                    typed["recognised" if guard.active_skill([e], metrics) == found[1] else "MISSED"] += 1
                t = guard.MESSAGE_RE.sub("", text, count=1)
                if metrics.COMMAND_RE.match(t) or guard.TEXT_COMMAND_RE.match(t):
                    skill = guard.active_skill([e], metrics)
            if e.get("type") == "assistant" and isinstance(c, list):
                for b in c:
                    if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") == "Bash":
                        cmd = str((b.get("input") or {}).get("command", ""))
                        for s in dict.fromkeys(guard.subcommands(cmd)):
                            if s in grants:
                                own = skill.split(":", 1)[1] if skill and skill.startswith("sdlc:") else None
                                steps["passes" if own in grants[s] else f"deny: {s} under {skill}"] += 1
    print("typed sdlc commands:", dict(typed))
    print("guarded-step matches in past sessions:", dict(steps.most_common()))
    EOF
Exit: 0
Output:
    typed sdlc commands: {'recognised': 30}
    guarded-step matches in past sessions: {'deny: retro under None': 36, 'passes': 28, 'deny: new under None': 11, 'deny: record under None': 5, 'deny: board under None': 4, 'deny: board under sdlc-factory:build': 3, 'deny: update under None':

### Call 9

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --quiet --no-project --python 3.12 python -I - "$PWD" <<'EOF'
    import collections, importlib.util, re, sys
    from pathlib import Path

    root = Path(sys.argv[1])
    def load(n):
        s = importlib.util.spec_from_file_location(n, root / "scripts" / f"{n}.py")
        m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
    guard, metrics = load("guard"), load("metrics")
    seen = collections.Counter()
    for f in (Path.home() / ".claude" / "projects").glob("*/*.jsonl"):
        entries = metrics._lines(f) or []
        for i, e in enumerate(entries):
            c = (e.get("message") or {}).get("content") if isinstance(e.get("message"), dict) else None
            if e.get("type") != "assistant" or not isinstance(c, list):
                continue
            for b in c:
                if not (isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") == "Bash"):
                    continue
                cmd = str((b.get("input") or {}).get("command", ""))
                for s in set(guard.subcommands(cmd)) & {"retro", "new", "sync"}:
                    if guard.active_skill(entries[:i], metrics) == "sdlc:" + ("intent" if s == "new" else s):
                        continue
                    how = "runs the script" if re.search(r"(uv run|python3?)[^\n;&|]*sdlc\.py['\"]?\s+" + s + r"\b", cmd) else "only mentions it"
                    first = next((metrics._entry_text(x["message"].get("content"))[:60] for x in entries[:i]
                                  if x.get("type") == "user" and isinstance(x.get("message"), dict)), "")
                    seen[(s, how, "person's first entry is a command" if first.lstrip().startswith(("<command", "/")) else "no command first", str(e.get("isSidechain")))] += 1
    for k, v in seen.most_common():
        print(v, k)
    EOF
Exit: 0
Output:
    34 ('retro', 'runs the script', 'no command first', 'False')
    11 ('new', 'runs the script', 'no command first', 'False')
    2 ('retro', 'only mentions it', 'no command first', 'False')
    1 ('sync', 'runs the script', 'no command first', 'False')

### Call 10

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --quiet --no-project --python 3.12 python -I - "$PWD" <<'EOF'
    import collections, importlib.util, re, sys
    from pathlib import Path

    root = Path(sys.argv[1])
    def load(n):
        s = importlib.util.spec_from_file_location(n, root / "scripts" / f"{n}.py")
        m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
    guard, metrics = load("guard"), load("metrics")
    seen = collections.Counter()
    for f in (Path.home() / ".claude" / "projects").glob("*/*.jsonl"):
        entries = metrics._lines(f) or []
        for i, e in enumerate(entries):
            c = (e.get("message") or {}).get("content") if isinstance(e.get("message"), dict) else None
            if e.get("type") != "assistant" or not isinstance(c, list):
                continue
            cmds = [str((b.get("input") or {}).get("command", "")) for b in c if isinstance(b, dict) and b.get("name") == "Bash"]
            if not any(re.search(r"sdlc\.py['\"]?\s+(retro|new)\b", x) for x in cmds) or guard.active_skill(entries[:i], metrics):
                continue
            users = [x for x in entries[:i] if x.get("type") == "user" and not x.get("isMeta")
                     and not metrics._only_tool_results((x.get("message") or {}).get("content"))]
            text = metrics._entry_text(users[0]["message"].get("content")) if users else ""
            skills = tuple(sorted({(b.get("input") or {}).get("skill") for x in entries[:i] if x.get("type") == "assistant"
                            for b in (x.get("message") or {}).get("content") or [] if isinstance(b, dict) and b.get("name") == "Skill"}))
            scratch = "scratch or tmp cwd" if re.search(r"/(tmp|T|var)/", str(e.get("cwd"))) else "a real checkout"
            seen[(e.get("entrypoint"), scratch, text.lstrip()[:12] if text.lstrip().startswith(("<", "/")) else "plain words", skills)] += 1
    for k, v in seen.most_common():
        print(v, k)
    EOF
Exit: 0
Output:
    47 ('sdk-cli', 'a real checkout', 'plain words', ())

### Call 11

Command:
    mkdir -p /tmp/g377r2 && cat > /tmp/g377r2/e2e.py <<'EOF'
    import json, subprocess, sys, tempfile
    from pathlib import Path

    root = Path(sys.argv[1])

    def u(text, **kw):
        return {"type": "user", "message": {"role": "user", "content": text}, **kw}

    def typed(name):
        return u(f"<command-message>{name}</command-message>\n<command-name>/{name}</command-name>\n<command-args></command-args>")

    cases = {
        "typed /sdlc:intent (as recorded)": [typed("sdlc:intent")],
        "... then a reply opening with /tmp": [typed("sdlc:intent"), u("/tmp is where drafts live")],
        "... then /sdlc-factory:land (as recorded)": [typed("sdlc:intent"), typed("sdlc-factory:land")],
        "... then /other:thing (as recorded)": [typed("sdlc:intent"), typed("other:thing")],
        "text form ' /sdlc:intent'": [u(" /sdlc:intent reopen drafts")],
        "typed /sdlc:status": [typed("sdlc:status")],
        "task notification quoting the tag": [u("<command-name>/sdlc:intent</command-name>", origin={"kind": "task-notification"})],
    }
    with tempfile.TemporaryDirectory() as tmp:
        for label, entries in cases.items():
            t = Path(tmp) / "s.jsonl"
            t.write_text("".join(json.dumps(e) + "\n" for e in entries))
            hook = {"tool_name": "Bash", "transcript_path": str(t), "tool_input": {
                "command": f'uv run --quiet --script "{root}"/scripts/sdlc.py new reopen-drafts'}}
            r = subprocess.run(["uv", "run", "--quiet", "--script", str(root / "scripts/guard.py")],
                               input=json.dumps(hook), capture_output=True, encoding="utf-8")
            got = json.loads(r.stdout)["hookSpecificOutput"]["permissionDecision"] if r.stdout.strip() else "(nothing printed)"
            print(f"{label}: exit {r.returncode}: {got}{' STDERR ' + r.stderr if r.stderr else ''}")
    EOF
    cat > /tmp/g377r2/replay.py <<'EOF'
    import collections, importlib.util, re, sys
    from pathlib import Path

    root = Path(sys.argv[1])
    def load(n):
        s = importlib.util.spec_from_file_location(n, root / "scripts" / f"{n}.py")
        m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
    guard, metrics = load("guard"), load("metrics")
    typed = collections.Counter()
    for f in (Path.home() / ".claude" / "projects").glob("*/*.jsonl"):
        for e in metrics._lines(f) or []:
            m = e.get("message") if isinstance(e.get("message"), dict) else {}
            c = m.get("content")
            if e.get("type") == "user" and not e.get("isMeta") and not metrics._harness(e) and not metrics._only_tool_results(c):
                found = re.match(r"\s*(?:<command-message>[^<]*</command-message>\s*)?<command-name>/(sdlc:[a-z-]+)</command-name>", metrics._entry_text(c))
                if found:
                    typed["recognised" if guard.active_skill([e], metrics) == found[1] else "MISSED"] += 1
    print("typed sdlc commands in real transcripts:", dict(typed))
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 12

Command:
    python3 -I /tmp/g377r2/e2e.py "$PWD"
Exit: 0
Output:
    typed /sdlc:intent (as recorded): exit 0: (nothing printed)
    ... then a reply opening with /tmp: exit 0: (nothing printed)
    ... then /sdlc-factory:land (as recorded): exit 0: deny
    ... then /other:thing (as recorded): exit 0: deny
    text form ' /sdlc:intent': exit 0: (nothing printed)
    typed /sdlc:status: exit 0: deny
    task notification quoting the tag: exit 0: deny

### Call 13

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --quiet --no-project --python 3.12 python -I /tmp/g377r2/replay.py "$PWD"
Exit: 0
Output:
    typed sdlc commands in real transcripts: {'recognised': 30}

### Call 14

Command:
    uv run --group dev pytest -q -n 1 tests/test_guard.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..........................................................               [100%]
    58 passed in 0.61s

### Call 15

Command:
    echo '{"tool_name":"Bash","tool_input":{"command":"ls"}}' | uv run --quiet --script scripts/guard.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 16

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/377-user-only-writes-ask/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets"
            ]
          }
        }
      }
    }

