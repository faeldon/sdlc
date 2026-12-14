# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 51623c94-4cb6-4f67-81af-8ae043b7c81c
Task: review

### Call 1

Command:
    ls .sdlc/work/377-user-only-writes-ask .sdlc/work/377-user-only-writes-ask/build; git log --oneline -5; git diff --stat main...HEAD; echo "CPUS=$SDLC_CPUS"
Exit: 0
Output:
    build
    checks.md
    decisions.md
    intent.md
    notes.md
    plan.md
    runs
    spec.md

    .sdlc/work/377-user-only-writes-ask/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    1fdd9f30 Close 375-checks-count-and-quiet-history
    56121435 Count a checks.md check as a requirement's proof in every factory role, and keep barely-run blocks out of the machine history
    c6a9a57e Retire 2026-12-12-13
    9a3dd56b Close 376-bash-rules-keep-holds
    0186b5bb Let per-command holds reach hosts whose Bash rules the wrapper can't change
    CPUS=1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/377-user-only-writes-ask/.sdlc/work/377-user-only-writes-ask && cat intent.md spec.md checks.md decisions.md notes.md
Exit: 0
Output:
    R13: each doc says, in a sentence of its own, that a user-only skill's steps are never run by hand
    and that the plugin's hook keeps it so; only a revert of that sentence could fail it.

    ```sh
    tr -s '[:space:]' ' ' < guide/process.md | grep -qF "steps are never run by hand" && tr -s '[:space:]' ' ' < guide/process.md | grep -qF "refuses them outside the skill the person started" && tr -s '[:space:]' ' ' < skills/setup/drafts.md |
    ```
    # Decisions

    - [ ] D1 (builder round 1, default): Raise the test-selection limits for `cmd_ready` (24→25) and `folder_ignores` (61→62) for `tests/test_guard.py`, the way 355 did for `_resolve_trunk`? Going ahead with the raise unless told otherwise.
      - OPTION: raise by one — keeps `test_guard.py`'s end-to-end process run and its command strings; a round that changes those functions runs 0.7s more of tests
      - OPTION: change `test_guard.py` so the selector skips it (drop the process test, build command strings indirectly) — limits stay; the end-to-end shape is no longer tested, and the test is shaped to dodge the selector
      - WHY: the selector is being conservative, it already has a precedent for this, and the cost is under a second
    # Notes

    - [ ] `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` (`host0`,
      `host2`) fails when run from a session that sets `BASH_DEFAULT_TIMEOUT_MS`/`BASH_MAX_TIMEOUT_MS`
      (a factory builder's session does): the test never clears the inherited values. It passes with
      them unset. Not this change's; a `monkeypatch.delenv` for both, before the case's own, fixes it.
    - [ ] Spec Verification 6 (the delay one `uv run` of `guard.py` adds to a plain `ls`) is the
      person's live check; write its figure here when it's measured.

### Call 3

Command:
    cat .sdlc/work/377-user-only-writes-ask/build/round-1.gate.md .sdlc/work/377-user-only-writes-ask/build/round-1.md .sdlc/work/377-user-only-writes-ask/build/round-1.files; git status --short
Exit: 0
Output:
    8774c6bbeeb493a2fe87902dd5a24da6c7841485a93dcc354dd0f6883ed788c2  scripts/guard.py
    5fa279b643c9a7fe876c061cb3c12b69db1b6b7a54d6044f4379f5a19750dfb9  skills/setup/drafts.md
    c2daf2dc6d13b853e87cc84a98690a5fc59ba41b234a7193493860423c0d64a4  tests/test_guard.py
    57192efb9df0287962055a16ac3886d9407a842a3206bd578f898a132a3d7d2a  tests/test_round_tests.py
    6334478a2ceb59d45f166430227a4d7e489cbf3d8b1b846df37e7d4849aa652f  tests/test_skills.py
    5ff84bbe584a5818157480bf67fcef368d841ff7e231ad6b2682b221e0ef8f71  tests/test_windows.py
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

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/377-user-only-writes-ask && git diff hooks docs guide skills AGENTS.md; sed -n 1,200p scripts/metrics.py | grep -n "^def \|^SKILL_RE\|^COMMAND_RE\|^HAND" ; grep -n "def _lines\|def _entry_text\|def _only_tool_results\|def _harness\|^SKILL_RE\|^COMMAND_RE\|SKILL_RE\b\|COMMAND_RE\b" scripts/metrics.py
Exit: 0
Output:
       `permissions.allow`, keeping everything already there. They cover only the script's read-only
    -  subcommands; everything that writes keeps asking. With attribution off, also the object
    +  subcommands; everything that writes keeps asking. A skill's own steps need no rule of setup's
    +  to stay the person's: the hook ships with the plugin and refuses them outside the skill the
    +  person started, so setup writes nothing for it. With attribution off, also the object
       `readiness` gives as `attribution.merge`, as the file's `attribution` key, exactly as given:
       never `"attribution": false`, which older Claude Code rejects along with the whole file. Say
       that the file is shared: it is committed and applies to everyone who works in the repo. A
    263:SKILL_RE = re.compile(rf"<command-name>/({PLUGIN_SKILL})</command-name>")
    292:COMMAND_RE = re.compile(r"^\s*<command-name>/")
    359:def _only_tool_results(content: object) -> bool:
    378:def _entry_text(content: object) -> str:
    388:def _lines(path: Path) -> list[dict] | None:
    437:def _harness(entry: dict) -> bool:
    499:            m = SKILL_RE.search(_entry_text((entries[i].get("message") or {}).get("content")))
    512:        m = SKILL_RE.search(text)
    529:                if typed and (approved or SKILL_RE.search(_entry_text(content))):
    556:            m, args = SKILL_RE.search(text), ARGS_RE.search(text)
    1064:                    m = SKILL_RE.search(text)
    1068:                        command = bool(m or COMMAND_RE.match(text))

### Call 5

Command:
    sed -n 250,520p scripts/metrics.py; sed -n 1040,1100p scripts/metrics.py
Exit: 0
Output:
                        if isinstance(msg.get("usage"), dict) and mid not in seen:
                            if isinstance(mid, str):
                                seen.add(mid)
                            events.append({"ts": ts, "kind": "tokens", **_usage(msg)})
                        for block in content if isinstance(content, list) else []:
                            if not isinstance(block, dict):
                                continue
                            said = block.get("text") if block.get("type") == "text" else None
                            if isinstance(said, str) and said.strip():
                                asked = _ends_with_question(said)
                            if block.get("type") != "tool_use":
                                continue
                            name = block.get("name")
                            inp = block.get("input") if isinstance(block.get("input"), dict) else {}
                            uses[str(block.get("id"))] = (str(name), inp)
                            calls[str(block.get("id"))] = _call(ts, str(name or ""), inp)
                            events.append(calls[str(block.get("id"))])
                            if name in EDIT_TOOLS:
                                target = str(inp.get("file_path") or inp.get("notebook_path") or "")
                                added, removed = _changed_lines(name, inp)

### Call 6

Command:
    cat tests/test_guard.py
Exit: 0
Output:
        assert got["permissionDecision"] == "deny"


    def test_the_script_runs_on_its_own(tmp_path: Path) -> None:
        """The hook as Claude Code runs it: a process reading stdin, nothing on a call it doesn't
        guard, a deny on one it does, exit 0 and no traceback either way."""

        def run(payload: dict) -> subprocess.CompletedProcess:
            return subprocess.run(
                [sys.executable, str(GUARD_PY)], input=json.dumps(payload), capture_output=True,
                encoding="utf-8", timeout=60,
            )  # fmt: skip

        quiet = run({"tool_name": "Bash", "tool_input": {"command": "ls"}})
        assert (quiet.returncode, quiet.stdout, quiet.stderr) == (0, "", "")
        path = _write(tmp_path / "t", "s", [cmd(0, "sdlc:status")])
        denied = run({"tool_name": "Bash", "tool_input": {"command": _run("new x")},
                      "transcript_path": str(path)})  # fmt: skip
        assert denied.returncode == 0 and denied.stderr == ""
        assert json.loads(denied.stdout)["hookSpecificOutput"]["permissionDecision"] == "deny"

### Call 7

Command:
    grep -n "def cmd\b\|def cmd(" -A8 tests/test_metrics.py; grep -rn "command-message" tests/ scripts/ plugins/factory/scripts | head -20
Exit: 0
Output:
    41:def cmd(t: float, name: str, args: str = "", branch: str = BRANCH) -> dict:
    42-    text = f"<command-name>/{name}</command-name>\n<command-args>{args}</command-args>"
    43-    return user(t, text, branch)
    44-
    45-
    46-def turn(t: float, minutes: float, branch: str = BRANCH) -> dict:
    47-    return {"type": "system", "subtype": "turn_duration", "timestamp": _at(t), "gitBranch": branch,
    48-            "durationMs": int(minutes * 60_000)}  # fmt: skip
    49-

### Call 8

Command:
    cd ~/.claude/projects && python3 -I - <<'EOF'
    import json,glob,re,collections
    c=collections.Counter()
    for f in glob.glob('*sdlc*/*.jsonl'):
        for line in open(f,errors='replace'):
            if 'command-name>/' not in line: continue
            try: e=json.loads(line)
            except: continue
            if e.get('type')!='user': continue
            x=(e.get('message') or {}).get('content')
            t=x if isinstance(x,str) else ' '.join(b.get('text','') for b in x if isinstance(b,dict) and b.get('type')=='text') if isinstance(x,list) else ''
            m=re.search(r'<command-name>/([^<]*)</command-name>',t)
            if not m: continue
            first=re.match(r'\s*<([a-z-]+)>',t)
            name=m[1]
            kind='sdlc' if name.startswith('sdlc') else 'other'
            c[(kind, first[1] if first else 'TEXT', bool(e.get('isMeta')))]+=1
    for k,v in sorted(c.items()): print(k,v)
    EOF
Exit: 0
Output:
    ('other', 'command-message', False) 1
    ('sdlc', 'command-message', False) 112
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/377-user-only-writes-ask

### Call 9

Command:
    cd ~/.claude/projects && python3 -I - <<'EOF'
    import json,glob,re,collections
    c=collections.Counter(); ex={}
    for f in glob.glob('*/*.jsonl'):
        for line in open(f,errors='replace'):
            if 'command-name>/' not in line: continue
            try: e=json.loads(line)
            except: continue
            if e.get('type')!='user' or e.get('isMeta'): continue
            x=(e.get('message') or {}).get('content')
            t=x if isinstance(x,str) else ' '.join(b.get('text','') for b in x if isinstance(b,dict) and b.get('type')=='text') if isinstance(x,list) else ''
            m=re.match(r'\s*<(command-[a-z]+)>',t)
            if not m: continue
            n=re.search(r'<command-name>/([^<]*)</command-name>',t)
            if not n: continue
            kind='sdlc' if n[1].startswith('sdlc') else 'other'
            c[(kind,m[1],e.get('version','?').rsplit('.',1)[0])]+=1
            if kind=='sdlc': ex[m[1]]=re.sub(r'<command-args>.*?</command-args>','<command-args>…</command-args>',t,flags=re.S)[:200]
    for k,v in sorted(c.items()): print(k,v)
    for v in ex.values(): print(repr(v))
    EOF
Exit: 0
Output:
    ('other', 'command-message', '2.1') 1
    ('other', 'command-name', '2.1') 19
    ('sdlc', 'command-message', '2.1') 112
    '<command-message>sdlc:bug</command-message>\n<command-name>/sdlc:bug</command-name>\n<command-args>…</command-args>'
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/377-user-only-writes-ask

### Call 10

Command:
    python3 -I - "$PWD" <<'EOF'
    import json, subprocess, sys, tempfile
    from pathlib import Path

    root = Path(sys.argv[1])
    name = "<command-name>/sdlc:intent</command-name>"
    args = "<command-args>reopen drafts</command-args>"
    shapes = {
        "typed, as real sessions record it (command-message first)":
            f"<command-message>sdlc:intent</command-message>\n{name}\n{args}",
        "typed, as the tests build it (command-name first)": f"{name}\n{args}",
    }
    with tempfile.TemporaryDirectory() as tmp:
        for label, text in shapes.items():
            t = Path(tmp) / "s.jsonl"
            t.write_text(json.dumps({"type": "user", "message": {"role": "user", "content": text}}) + "\n")
            hook = {"tool_name": "Bash", "transcript_path": str(t), "tool_input": {
                "command": f'uv run --quiet --script "{root}"/scripts/sdlc.py new reopen-drafts'}}
            r = subprocess.run(["uv", "run", "--quiet", "--script", str(root / "scripts/guard.py")],
                               input=json.dumps(hook), capture_output=True, encoding="utf-8")
            print(f"{label}: exit {r.returncode}: {r.stdout.strip() or '(nothing printed)'}")
    EOF
Exit: 0
Output:
    typed, as real sessions record it (command-message first): exit 0: {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": "`sdlc.py new` is a step of /sdlc:intent, a skill only the p
    typed, as the tests build it (command-name first): exit 0: (nothing printed)

### Call 11

Command:
    python3 -I - <<'EOF'
    import collections, json, re
    from pathlib import Path

    count = collections.Counter()
    for f in (Path.home() / ".claude" / "projects").glob("*/*.jsonl"):
        for line in f.open(errors="replace"):
            if "<command-name>/sdlc" not in line:
                continue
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
Exit: 0
Output:
    typed sdlc commands in real transcripts, by their first tag: {'command-message': 112}

### Call 12

Command:
    uv run --group dev pytest -q -n 1 tests/test_guard.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...............................................                          [100%]
    47 passed in 0.54s

### Call 13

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

### Call 14

Command:
    echo '{"tool_name":"Bash","tool_input":{"command":"ls"}}' | uv run --quiet --script scripts/guard.py; echo "exit $?"; git grep -n "one hook\|only hook" -- . ':!.sdlc/work'; git status --short
Exit: 0
Output:
    exit 0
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

### Call 15

Command:
    echo '{"tool_name":"Bash","tool_input":{"command":"ls"}}' | uv run --quiet --script scripts/guard.py
Exit: 0
Output:
    (Bash completed with no output)

