# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6f45a758-36b6-4a6a-9322-fd671e265d44
Task: review

### Call 1

Command:
    cd .sdlc/work/431-harness-snapshot-and-built-ins-evaluated-before-adopted && ls . build; cat intent.md | head -80; ls spec.md checks.md 2>&1
Exit: 0
Output:
    ## Affected

    - **Area:** a new read-only command, the retrospective, the process guide.
    - **Files & components:** `scripts/sdlc.py` (`harness`, `COMMANDS`, `READ_ONLY` only if it reaches
      no network and runs no paid probe by default), `scripts/retro.py`, `skills/retro/SKILL.md`,
      `guide/process.md`, `docs/REFERENCE.md`, `docs/FEATURES.md`, `.sdlc/setup.json`, tests.
    - **Downstream:** every host that runs a retrospective; future evaluate changes.
    - **Contracts:** nothing local names a host or a machine; the retrospective is read-only but for
      its report and marks what no record shows `unmeasured`; no paid run in `check.sh` or CI; a command
      that reaches the network or costs money is never in `READ_ONLY` or `ALLOW_RULES`; a change that
      edits `guide/` reruns `sdlc.py record`.

    ## Constraints

    - The paid probe runs only on the person's ask, never from the retrospective on its own.
    - No snapshot is committed: each holds what one install offers.

    ## Open questions
    checks.md
    spec.md

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/431-harness-snapshot-and-built-ins-evaluated-before-adopted && cat .sdlc/work/431-harness-snapshot-and-built-ins-evaluated-before-adopted/spec.md; cat .sdlc/work/431-harness-snapshot-and-built-ins-evaluated-before-adopted/checks.md; cat .sdlc/work/431-harness-snapshot-and-built-ins-evaluated-before-adopted/build/round-1.directed.md; cat .sdlc/work/431-harness-snapshot-and-built-ins-evaluated-before-adopted/build/round-1.gate.md | head -20
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: 859f5bc0cb9973c3
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 422.1
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish

### Call 3

Command:
    S=$(mktemp -d) && git init -q $S && cd $S && git commit -q --allow-empty -m i && W=<path-to-clone>/.claude/worktrees/431-harness-snapshot-and-built-ins-evaluated-before-adopted && uv run --quiet --script $W/scripts/sdlc.py harness; echo exit $?; ls .sdlc/reports; git status --porcelain; python3 -c "
    import json,glob;d=json.load(open(glob.glob('.sdlc/reports/harness-*.json')[0]));print({k:(v if not isinstance(v,list) else len(v)) for k,v in d.items()})"; echo $S
Exit: 0
Output:
    Recorded .sdlc/reports/harness-2026-12-18.json: Claude Code 2.1.352.
    exit 0
    harness-2026-12-18.json
    {'schema': 1, 'taken': '2026-12-18', 'claude': '2.1.352', 'cli': 19, 'flags': 70, 'plugins': 14, 'session': None, 'why': {}}
    <tmp>/tmp.E3e3k6N0As
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/431-harness-snapshot-and-built-ins-evaluated-before-adopted

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py retro > /tmp/r431.json 2>/tmp/r431.err; echo $?; python3 -c "
    import json;d=json.load(open('/tmp/r431.json'));h=d['harness'];print(json.dumps(h,indent=1)[:1800])"
Exit: none (PreToolUse:Bash hook error: `sdlc.py retro` is a step of /sdlc:retro, a skill only the person starts. Ask the person to start /sdlc:retro themselves; never run a skill's steps by hand. If the call only mentions the step (a message, a search)
Output:
    PreToolUse:Bash hook error: `sdlc.py retro` is a step of /sdlc:retro, a skill only the person starts. Ask the person to start /sdlc:retro themselves; never run a skill's steps by hand. If the call only mentions the step (a message, a search

### Call 5

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_harness.py 2>&1 | tail -5; git status --porcelain | head
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ............                                                             [100%]
    12 passed in 2.81s
     M .sdlc/setup.json
     M AGENTS.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M guide/process.md
     M scripts/retro.py
     M scripts/sdlc.py
     M skills/retro/SKILL.md
     M tests/test_feature_map.py
     M tests/test_retro.py

### Call 6

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_retro.py tests/test_feature_map.py -k "harness or snapshot or overlap or wrap or evaluat or unmeasured or marker" 2>&1 | tail -5; grep -n "BODY_KEYS" -r scripts | head -4; grep -n "Evaluates" scripts/*.py | head; ls tests/fixtures | grep -i harness
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..................                                                       [100%]
    18 passed in 7.73s
    scripts/sdlc.py:204:BODY_KEYS = (
    scripts/sdlc.py:208:BODY_RE = re.compile(rf"^({'|'.join(BODY_KEYS)}):\s*(.+)$")
    scripts/retro.py:5919:    """Every register entry's `Evaluates:` line, backticks stripped and spaces collapsed: a key
    scripts/retro.py:5923:        said = entry["fields"].get("Evaluates")
    scripts/sdlc.py:202:# intent taking it proposes as its `origin:`. `Evaluates: <kind>:<name> against <feature>` marks
    scripts/sdlc.py:206:    "Priority", "Origin", "Evaluates",
    harness-help.txt
    harness-init.jsonl

### Call 7

Command:
    head -c 600 tests/fixtures/harness-init.jsonl; echo; grep -n "init-2.1.351\|captures" tests/*.py | head -5; grep -rn "jafaeldon\|/Users/" tests/fixtures/harness-init.jsonl | head -2
Exit: 0
Output:
    {"type": "system", "subtype": "init", "cwd": "/tmp/harness-probe-scratch", "session_id": "00000000-0000-4000-8000-000000000431", "tools": ["Task", "Bash", "CronCreate", "CronDelete", "CronList", "Edit", "EnterWorktree", "ExitWorktree", "Lis
    tests/test_machine.py:1824:def test_the_finding_is_the_captures() -> None:
    tests/test_machine.py:2178:def test_the_confirmed_version_is_the_captures() -> None:
    tests/test_playbook.py:1:"""The process guide still captures the core of Anthropic's AI-native SDLC playbook.
    tests/test_playbook.py:213:def test_the_doc_captures_the_prescription(play: str, prescription: str, phrases: list[str]):
    tests/test_playbook.py:220:    """Each play has a prescription the doc captures, so none can fall out of it entirely."""

### Call 8

Command:
    M=<path-to-clone>; python3 -c "
    import json
    a=json.loads(open('$M/.sdlc/reports/captures/claude-init-2.1.351.jsonl').readline())
    b=json.loads(open('tests/fixtures/harness-init.jsonl').readline())
    for k in ('tools','slash_commands','skills','agents'): print(k, a.get(k)==b.get(k), len(a.get(k,[])), len(b.get(k,[])))
    print(b.get('claude_code_version'),a.get('claude_code_version'))"
Exit: 0
Output:
    tools False 189 28
    slash_commands False 91 58
    skills False 55 23
    agents True 6 6
    2.1.351 2.1.351

### Call 9

Command:
    python3 -c "
    import json
    a=json.loads(open('<path-to-clone>/.sdlc/reports/captures/claude-init-2.1.351.jsonl').readline())
    c=set(a['slash_commands'])|set(a['skills']);t=set(a['tools'])
    for n in ['code-review','ship','steward','security-review','simplify','schedule']: print(n,n in c)
    print('Workflow' in t)"; grep -c . tests/fixtures/harness-init.jsonl
Exit: 0
Output:
    code-review True
    ship False
    steward False
    security-review True
    simplify True
    schedule True
    True
    1

