# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 29b56966-a936-4748-b956-8738c5ff86f6
Task: build

### Call 1

Command:
    ls .sdlc/work/402-evidence-reads-escapes-and-hook-refusals && cat .sdlc/work/402-evidence-reads-escapes-and-hook-refusals/*.md && git status --short && git log --oneline -3
Exit: 75
Output:
    402-evidence-reads-escapes-and-hook-refusals: the machine's slots stayed short for 301.1s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/402-evidence-reads-escapes-and-hook-refusals && cat .sdlc/work/402-evidence-reads-escapes-and-hook-refusals/*.md
Exit: 0
Output:
    - For the builder and the resolver, a hook-refused citation without `! ` stays a problem, as a red
      run does.
    - `REFUSED_BEFORE_RUN` (the harness's own refusals, 322) keeps its meaning: a hook's refusal is
      told apart from it by the hook's own wording, read from a captured stream, never guessed.

    ## Open questions

    - What exactly does a `PreToolUse` hook's block look like in the `stream-json` `tool_result`,
      as `session_calls()` reads it? The builder captures one and pins it as a fixture before matching
      it.

    ## Approach

    In `evidence.py`, when a citation matches no run, try it once more with each `\\` read as `\`,
    and judge it against that run if one exists. In `_read_result()`, recognise a hook's refusal by
    the wording of a captured real one and record it with a `why` of its own (`HOOK_REFUSED`); in the
    judgement, count such a call as a non-zero run for a `! ` citation, and give a plain citation of it
    its own problem wording. State both rules in the module docstring, and tell `builder.md`,
    `reviewer-behaviour.md` and `resolver.md` to cite in a fenced block as typed. Tests drive
    `evidence_problems()` with a recorded stream holding both cases.

### Call 3

Command:
    wc -l plugins/factory/scripts/evidence.py && cat plugins/factory/scripts/evidence.py
Exit: 0
Output:
    or output, and the reply's own `exit:` lines and copied output are never read (244).

    The record. After each run, `agent` reads every shell call (`Bash` or `PowerShell`, `SHELL_TOOLS`,
    330) the session ran itself from its own
    `stream-json` stream (`session_calls()`, the only reader of its `tool_use` and `tool_result`
    entries; a sub-agent's calls left out) into the reply's evidence record,
    `build/<kind>-<n>.evidence.md` or `build/<kind>-<n>.<role>.evidence.md` (`evidence_record()`): one
    `## Run <k>` section a run,
    appended, never rewritten, each call's command, its real exit (`Exit: none (<why>)` when it has
    none: run in the background, refused, no result) and its output's last `EVIDENCE_TAIL` (20) lines.
    Each credential shape it holds (a private key block, a token, an `Authorization:<redacted>
    a `NAME=value` whose name holds a secret's word) is written as `<redacted>` (`SECRET_SHAPES`), in
    the command and in all of the output before the tail is cut; a record is committed, so a secret in
    it would be in history for good. So is each match of a regular expression the base branch's
    `.sdlc/factory.toml` lists in `[evidence] redact` (354): text a host's own content check refuses,
    which the record, vouched and never edited, would otherwise carry into that check. The writer and
    the judge are each given the list by `factory.evidence_redact()`, its one reader, so the two never
    disagree; this module reads no config itself. Each version of the record is vouched for in the
    ...
    </persisted-output>

### Call 4

Command:
    grep -n "^def \|^[A-Z_]* = \|REFUSED\|_command_key\|_read_result\|_refused\|never ran it\|no exit" plugins/factory/scripts/evidence.py
Exit: 0
Output:
    937:def _copied(text: str, calls: list[dict], cited: list[str], own: str, name: str) -> bool:
    948:    return not any(_ran_in(own_calls, _command_key(c), own, name) for c in cited)
    951:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    955:    the record's last run of it (R8): never run, run with no exit, or, for the builder and the
    985:    calls = [call for call in recorded if not _refused(call)]
    986:    refusals = [call for call in recorded if _refused(call)]
    992:    printed = {_command_key(line) for call in recorded for line in call["output"].splitlines()}
    993:    last = {_command_key(call["command"]): call for call in calls}
    998:        key = _command_key(command)
    1006:        why = _refused_why(refusals, key, rest, folder.name) if unrun else None
    1007:        if unrun and why is None and _command_key(f"$ {command}") in printed:
    1012:            problems.append(f"{where}: `{shown}`: {CITED_REFUSED} ({why}): run it again in a "
    1052:def write_evidence_record(
    1089:SHELL_TOOLS = ("Bash", "PowerShell")
    1092:EXIT_CODE_RE = re.compile(r"^Exit code (-?\d+)$")
    1095:ECHO_EXIT_RE = re.compile(r"""\s*;\s*echo\s+(["'])exit:\s*\$\?\1\s*$""")
    1098:def _result_text(content: object) -> str:
    1111:def session_calls(stdout: str) -> list[dict] | None:
    1153:                    _read_result(call, block)
    1157:def _read_result(call: dict, block: dict) -> None:

### Call 5

Command:
    grep -rhoE '"content":"[^"]{0,40}(hook|Hook)[^"]{0,200}","is_error":true' ~/.claude/projects/*/*.jsonl 2>/dev/null | sort | uniq -c | sort -rn | head -20
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    grep -rlE 'PreToolUse:Bash' ~/.claude/projects/ 2>/dev/null | head -5; grep -rhoE '.{0,300}PreToolUse:Bash.{0,300}' ~/.claude/projects/ 2>/dev/null | grep tool_result | head -3
Exit: 0
Output:
    <home>/.claude/projects/-Users-<user>-projects-personal-sdlc--claude-worktrees-392-guard-command-position/4c30734e-764e-4428-8042-25f12a75f2d4.jsonl
    <home>/.claude/projects/-Users-<user>-projects-personal-sdlc--claude-worktrees-392-guard-command-position/6b785f76-635d-4acd-85a7-72e089e83c72.jsonl
    <home>/.claude/projects/-Users-<user>-projects-personal-sdlc--claude-worktrees-401-board-cards-tell-the-truth/b70c9c8f-3721-4759-ac53-3658a94ef502.jsonl
    <home>/.claude/projects/-Users-<user>-projects-personal-sdlc--claude-worktrees-392-guard-command-position/5344fd0c-87a3-44bc-86ac-478bf81191d5.jsonl
    <home>/.claude/projects/-Users-<user>-projects-personal-sdlc--claude-worktrees-392-guard-command-position/58c00d63-ff4b-4680-81f8-808f07123ee3.jsonl

### Call 7

Command:
    grep -hoE '.{0,200}PreToolUse:Bash.{0,400}' <home>/.claude/projects/-Users-<user>-projects-personal-sdlc--claude-worktrees-392-guard-command-position/*.jsonl | grep -v '"text":"' | head -5 | cut -c1-700
Exit: 0
Output:
    ugrep: error: error at position 93
    ^\n\x80-\xbf][\x80-\xbf]*){0,400}
        exceeds complexity limits___/

### Call 8

Command:
    python3 - <<'EOF'
    import json,glob,re
    seen=0
    for f in glob.glob('<home>/.claude/projects/*/*.jsonl'):
        for line in open(f,errors='replace'):
            if 'PreToolUse' not in line or 'tool_result' not in line: continue
            try: e=json.loads(line)
            except: continue
            for b in (e.get('message') or {}).get('content') or []:
                if isinstance(b,dict) and b.get('type')=='tool_result':
                    c=b.get('content'); s=json.dumps(c)
                    if 'PreToolUse' in s or 'hook' in s.lower():
                        print(f.split('/')[-2][-30:], b.get('is_error'), repr(c)[:400]); seen+=1
            if seen>8: raise SystemExit
    EOF
Exit: 0
Output:
    ees-392-guard-command-position False '<persisted-output>\nOutput too large (48.5KB). Full output saved to: <home>/.claude/projects/-Users-<user>-projects-personal-sdlc--claude-worktrees-392-guard-command-position/6b785f76-635d-
    ees-392-guard-command-position True "PreToolUse:Bash hook error: `sdlc.py new` is a step of /sdlc:intent, a skill only the person starts. Ask the person to start /sdlc:intent themselves; never run a skill's steps by hand."
    ees-392-guard-command-position False ' M docs/REFERENCE.md\n M scripts/guard.py\n M tests/test_guard.py\n?? .sdlc/work/392-guard-command-position/\n docs/REFERENCE.md   |   6 +\n scripts/guard.py    | 373 +++++++++++++++++++++++++++++++++++
    ees-392-guard-command-position False 'diff --git a/docs/REFERENCE.md b/docs/REFERENCE.md\nindex 7ff94993..a2e416db 100644\n--- a/docs/REFERENCE.md\n+++ b/docs/REFERENCE.md\n@@ -561,6 +561,12 @@ where `sdlc` is enabled:\n   the skills themse
    ees-392-guard-command-position False 'is read from a folder, or when the plugin itself is a clone read in place, which is never told to\nupdate and never checked. Other repos\' project and local installs are listed in `update`\'s\n`elsewher
    ees-392-guard-command-position True "PreToolUse:Bash hook error: `sdlc.py retro` is a step of /sdlc:retro; `sdlc.py inbox-commit` is a step of /sdlc:bug or /sdlc:idea or /sdlc:triage, a skill only the person starts. Ask the person to start
    ees-392-guard-command-position False 'mention 0 {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permissionDecisionReason": "The sdl\nrun 0 {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissi
    ees-392-guard-command-position False '{"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permissionDecisionReason": "The sdlc guard couldn\'t tell whether the person started the skill that runs `sdlc.py ret
    ees-392-guard-command-position False '{\n  "description": "Two hooks. At a session\'s start, says once when a newer sdlc release is out than this repo runs, else when this repo\'s setup has something to draft: advisory, it updates nothing,

### Call 9

Command:
    python3 - <<'EOF'
    import json,glob,re,collections
    pre=collections.Counter(); ex={}
    for f in glob.glob('<home>/.claude/projects/*/*.jsonl'):
        for line in open(f,errors='replace'):
            if 'hook' not in line.lower() or 'tool_result' not in line: continue
            try: e=json.loads(line)
            except: continue
            for b in (e.get('message') or {}).get('content') or []:
                if isinstance(b,dict) and b.get('type')=='tool_result' and b.get('is_error'):
                    c=b.get('content'); s=c if isinstance(c,str) else json.dumps(c)
                    first=s.split('\n')[0]
                    if 'hook' in first.lower():
                        k=re.sub(r'hook error: .*','hook error: …',first)[:120]
                        pre[k]+=1; ex.setdefault(k,(f,s[:300]))
    for k,n in pre.most_common(20): print(n,repr(k)); print('   ',repr(ex[k][1])[:300])
    EOF
Exit: 0
Output:
    8 'PreToolUse:Bash hook error: …'
        "PreToolUse:Bash hook error: `sdlc.py new` is a step of /sdlc:intent, a skill only the person starts. Ask the person to start /sdlc:intent themselves; never run a skill's steps by hand."
    3 "The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed"
        'The server-side auto mode classifier gave no verdict for Bash: a hook changed this call\'s input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is unsafe. The hook produ

### Call 10

Command:
    cd <path-to-clone> && grep -rl "PreToolUse:Bash hook error\|PreToolUse:PowerShell hook" --include=*.jsonl --include=*.md . $(git rev-parse --git-common-dir) 2>/dev/null | grep -v node_modules | head; grep -n "permissionDecision\|exit(2\|sys.exit" scripts/guard.py | head
Exit: 0
Output:
    476:            "permissionDecision": decision,
    477:            "permissionDecisionReason": reason,
    558:    sys.exit(main())
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/402-evidence-reads-escapes-and-hook-refusals

### Call 11

Command:
    mkdir -p /tmp/hookcap402/.claude && cd /tmp/hookcap402 && git init -q 2>/dev/null; cat > /tmp/hookcap402/deny.sh <<'EOF'
    #!/bin/sh
    cat >/dev/null
    printf '%s\n' '{"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": "the test hook refuses every Bash call"}}'
    EOF
    cat > /tmp/hookcap402/exit2.sh <<'EOF'
    #!/bin/sh
    cat >/dev/null
    echo "the exit-2 hook refuses this call" >&2
    exit 2
    EOF
    chmod +x /tmp/hookcap402/*.sh
    cat > /tmp/hookcap402/deny.json <<'EOF'
    {"hooks":{"PreToolUse":[{"matcher":"Bash","hooks":[{"type":"command","command":"/tmp/hookcap402/deny.sh"}]}]},"permissions":{"allow":["Bash"]}}
    EOF
    cat > /tmp/hookcap402/exit2.json <<'EOF'
    {"hooks":{"PreToolUse":[{"matcher":"Bash","hooks":[{"type":"command","command":"/tmp/hookcap402/exit2.sh"}]}]},"permissions":{"allow":["Bash"]}}
    EOF
    ls /tmp/hookcap402
Exit: 0
Output:
    deny.json
    deny.sh
    exit2.json
    exit2.sh
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/402-evidence-reads-escapes-and-hook-refusals

### Call 12

Command:
    cd /tmp/hookcap402 && for k in deny exit2; do env -u CLAUDE_CODE_SHELL_PREFIX claude -p --model haiku --settings /tmp/hookcap402/$k.json --output-format stream-json --verbose --max-turns 3 'Run exactly this one Bash command and nothing else: echo hi \; done. Then stop and report what happened in one line.' > /tmp/hookcap402/$k.jsonl 2>/tmp/hookcap402/$k.err; echo "$k: $?"; done
Exit: 0
Output:
    deny: 0
    exit2: 0
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/402-evidence-reads-escapes-and-hook-refusals

### Call 13

Command:
    cd /tmp/hookcap402 && for k in deny exit2; do echo "== $k"; python3 -c "
    import json,sys
    for l in open('$k.jsonl'):
        e=json.loads(l)
        if e.get('type') in ('assistant','user'):
            for b in e['message'].get('content') or []:
                if isinstance(b,dict) and b.get('type') in ('tool_use','tool_result'): print(json.dumps(b)[:500])
    "; done
Exit: 0
Output:
    == deny
    {"type": "tool_use", "id": "toolu_01Tf3ViGqAPkNBjAkAP3K5hU", "name": "Bash", "input": {"command": "echo hi \\; done", "description": "Run echo hi \\; done exactly as given"}, "caller": {"type": "direct"}}
    {"type": "tool_result", "content": "PreToolUse:Bash hook error: the test hook refuses every Bash call", "is_error": true, "tool_use_id": "toolu_01Tf3ViGqAPkNBjAkAP3K5hU"}
    == exit2
    {"type": "tool_use", "id": "toolu_012QEzjYA7y5E34NZ7S5DHBY", "name": "Bash", "input": {"command": "echo hi \\; done", "description": "Run the requested echo command"}, "caller": {"type": "direct"}}
    {"type": "tool_result", "content": "PreToolUse:Bash hook error: [/tmp/hookcap402/exit2.sh]: the exit-2 hook refuses this call\n", "is_error": true, "tool_use_id": "toolu_012QEzjYA7y5E34NZ7S5DHBY"}
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/402-evidence-reads-escapes-and-hook-refusals

### Call 14

Command:
    wc -c /tmp/hookcap402/*.jsonl tests/fixtures/stream-bash-calls.jsonl; head -c 600 tests/fixtures/stream-bash-calls.jsonl; echo; ls tests | grep -i evid; grep -n "stream-bash-calls\|def _record\|def test_.*refus" tests/test_evidence*.py | head -30
Exit: 0
Output:
       16079 /tmp/hookcap402/deny.jsonl
       15713 /tmp/hookcap402/exit2.jsonl
       17178 tests/fixtures/stream-bash-calls.jsonl
       48970 total
    {"type": "system", "subtype": "init", "session_id": "5b2f0e2a-6f43-4c1e-9d3a-2b8c4f7e1a90"}
    {"type": "assistant", "message": {"model": "claude-opus-5-5", "id": "msg_011Cgy5RXbwp2AMy3SUWuJwx", "type": "message", "role": "assistant", "content": [{"type": "tool_use", "id": "toolu_01QxLMg3BjrnSrSgJnrwxdf5", "name": "Bash", "input": {"
    test_evidence_record.py
    test_evidence.py
    tests/test_evidence_record.py:20:STREAM = Path(__file__).resolve().parent / "fixtures" / "stream-bash-calls.jsonl"
    tests/test_evidence_record.py:401:def test_the_record_holds_no_refused_line(tmp_path, capsys, monkeypatch) -> None:
    tests/test_evidence_record.py:1482:def test_a_refusal_is_only_the_harness_s_words() -> None:
    tests/test_evidence_record.py:1517:def test_a_refused_run_is_no_run_for_judging(tmp_path) -> None:
    tests/test_evidence_record.py:1532:def test_a_citation_only_refused_says_to_rerun_it_alone(tmp_path) -> None:

### Call 15

Command:
    sed -n 1,80p tests/test_evidence_record.py; sed -n 1470,1600p tests/test_evidence_record.py
Exit: 0
Output:
        root = folder.parents[2]
        found = factory.evidence.evidence_problems(root, folder, folder / "build/round-1.md", "builder")
        assert found == [] and record.read_bytes() == before, found


    # ---------------------------------------------------------------- 322: a `cd` home after a trip


    def _tree_runs(tmp_path, cited: str, *runs: list[dict]) -> list[str]:
        """`evidence_problems()` on a builder reply citing `cited`, filed in a real worktree of the
        repo, its record holding one `## Run` per `runs`, each run's calls made there."""
        _in_tree(tmp_path, "true", [_call("true", 0)])
        tree = tmp_path / "repo" / ".claude" / "worktrees" / NAME
        folder = tree / ".sdlc" / "work" / NAME
        path = folder / "build" / "round-1.md"
        path.write_text(f"Done.\n\n## Evidence\n\n$ {cited}\n", encoding="utf-8")
        record = factory.evidence.evidence_record(folder, path)
        record.unlink()
        for k, calls in enumerate(runs, 1):
            factory.evidence.write_evidence_record(tree, folder, path, f"s-{k}", "build", calls)

### Call 16

Command:
    sed -n 405,430p plugins/factory/scripts/evidence.py; sed -n 545,610p plugins/factory/scripts/evidence.py; grep -n "Evidence\|exactly as" plugins/factory/agents/builder.md plugins/factory/agents/reviewer-behaviour.md plugins/factory/agents/resolver.md
Exit: 75
Output:
    402-evidence-reads-escapes-and-hook-refusals: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 17

Command:
    sed -n 405,430p plugins/factory/scripts/evidence.py; sed -n 545,610p plugins/factory/scripts/evidence.py; grep -n "Evidence\|exactly as" plugins/factory/agents/builder.md plugins/factory/agents/reviewer-behaviour.md plugins/factory/agents/resolver.md
Exit: 0
Output:
            elif s.startswith("$ "):
                cited.append(s[2:])
                going_on = _still_open(cited[-1])
        return list(dict.fromkeys(c for c in cited if c.strip()))


    def _heredoc_end(command: str, at: int, ends: list[tuple[str, bool, bool]]) -> int | None:
    plugins/factory/agents/builder.md:85:`$?`, which PowerShell prints as `True` or `False`, never an exit. Cite each command exactly as it
    plugins/factory/agents/builder.md:266:**End it with `## Evidence`:** every command a claim above rests on (the tests you ran, anything
    plugins/factory/agents/builder.md:267:you say passed), each on a `$ ` line, written exactly as you ran it, with no `exit:` line and no
    plugins/factory/agents/builder.md:271:`&&`, never `;` (a `;` chain's exit is its last command's alone), and cite each exactly as it
    plugins/factory/agents/builder.md:278:## Evidence
    plugins/factory/agents/reviewer-behaviour.md:57:`$?`, which PowerShell prints as `True` or `False`, never an exit. Cite each command exactly as it
    plugins/factory/agents/reviewer-behaviour.md:120:run and why. **End with `## Evidence`:** every command your verdict rests on, as `$ <command>`;
    plugins/factory/agents/reviewer-behaviour.md:121:cite only a command you ran in a shell, written exactly as you ran it. A path in it may say
    plugins/factory/agents/resolver.md:30:`$?`, which PowerShell prints as `True` or `False`, never an exit. Cite each command exactly as it
    plugins/factory/agents/resolver.md:69:**End it with `## Evidence`:** every command a claim above rests on, each on a `$ ` line, written
    plugins/factory/agents/resolver.md:70:exactly as you ran it, with no `exit:` line and no copied output. The script reads each command's
    plugins/factory/agents/resolver.md:73:`&&`, never `;` (a `;` chain's exit is its last command's alone), and cite each exactly as it
    plugins/factory/agents/resolver.md:78:## Evidence

### Call 18

Command:
    sed -n 262,300p plugins/factory/agents/builder.md; echo ----; sed -n 116,135p plugins/factory/agents/reviewer-behaviour.md; echo ----; sed -n 66,90p plugins/factory/agents/resolver.md
Exit: 0
Output:
    **End it with `## Evidence`:** every command a claim above rests on, each on a `$ ` line, written
    exactly as you ran it, with no `exit:` line and no copied output. The script reads each command's
    exit and output from your session itself, so run a cited command unpiped: a pipe's exit is its
    last stage's. Run each command you'll cite as its own call, or, under `Bash`, join them with
    `&&`, never `;` (a `;` chain's exit is its last command's alone), and cite each exactly as it
    ran. Cite a command that spans lines (a `python3 -c "…"`, a heredoc) as it ran, every line of
    it, or put the script in a file and cite that file's run.

    ```
    ## Evidence

    $ uv run pytest -q tests/test_drafts.py
    ```

    Claim no result this section doesn't cite. The script stops the run on a reply without this
    section, and on a cited command you never ran, or whose last run failed or has no exit. A check
    whose success is a non-zero exit, as a check that something is gone, you run and cite negated,
    `! git grep -n "<old name>" -- docs`: it passes when nothing matches and fails while a match
    remains.

### Call 19

Command:
    grep -rn "hook refused\|hook's message\|never ran, so it" tests/ plugins/factory/scripts/*.py | head; grep -n "builder.md\|reviewer-behaviour.md\|resolver.md" tests/*.py | head -20
Exit: 0
Output:
    tests/test_autopilot.py:3008:    assert "sdlc/scripts/sdlc.py" in code and "factory/agents/builder.md" in code, sorted(code)
    tests/test_defaults.py:295:    builder = (ROOT / "plugins" / "factory" / "agents" / "builder.md").read_text(encoding="utf-8")
    tests/test_evidence_record.py:819:    for name in ("builder.md", "resolver.md", "reviewer-behaviour.md"):
    tests/test_evidence_record.py:827:        if name != "reviewer-behaviour.md":
    tests/test_evidence_record.py:1432:    text = " ".join((AGENTS / "reviewer-behaviour.md").read_text(encoding="utf-8").split())
    tests/test_evidence_record.py:1450:    text = " ".join((AGENTS / "reviewer-behaviour.md").read_text(encoding="utf-8").split())
    tests/test_evidence_record.py:1653:    for name in ("builder.md", "reviewer-behaviour.md"):
    tests/test_factory_decisions.py:1929:        "agents/builder.md": ["` @ <version>`", "`- VERSION: D<n>: <version>`"],
    tests/test_factory_depth.py:313:    assert owing == ["builder.md", "resolver.md", "reviewer-behaviour.md"], owing
    tests/test_factory_depth.py:314:    behaviour = " ".join((FACTORY / "agents" / "reviewer-behaviour.md").read_text("utf-8").split())
    tests/test_factory_docs.py:340:    builder = (ROOT / "plugins" / "factory" / "agents" / "builder.md").read_text(encoding="utf-8")
    tests/test_factory_docs.py:400:    for text in (told, _joined(FACTORY / "agents" / "builder.md")):
    tests/test_factory_docs.py:408:    files = [FACTORY / "agents" / "builder.md", *sorted((FACTORY / "agents").glob("reviewer-*.md"))]
    tests/test_factory_docs.py:409:    assert FACTORY / "agents" / "reviewer-behaviour.md" in files
    tests/test_factory_loop.py:1960:    builder = (plugin / "agents" / "builder.md").read_text(encoding="utf-8")
    tests/test_land.py:3157:             "agents/builder.md", "a.md", "b.md", "skills/ship/SKILL.md"]  # fmt: skip
    tests/test_skills.py:1667:    builder = (FACTORY / "agents" / "builder.md").read_text(encoding="utf-8")
    tests/test_skills.py:1696:    behaviour = (FACTORY / "agents" / "reviewer-behaviour.md").read_text(encoding="utf-8")
    tests/test_skills.py:1711:    builder = (FACTORY / "agents" / "builder.md").read_text(encoding="utf-8")
    tests/test_skills.py:1745:    behaviour = (FACTORY / "agents" / "reviewer-behaviour.md").read_text(encoding="utf-8")

### Call 20

Command:
    sed -n 810,835p tests/test_evidence_record.py; sed -n 1425,1460p tests/test_evidence_record.py; sed -n 1648,1670p tests/test_evidence_record.py; grep -n "def _call\b\|^def _call\|^PYTEST" tests/test_evidence_record.py
Exit: 0
Output:
        for name in ("builder.md", "reviewer-behaviour.md"):
            text = " ".join((AGENTS / name).read_text(encoding="utf-8").split())
            assert "in a response of its own" in text, name
            assert "refused before it started" in text, name


    # ---------------------------------------------------------------- 337: a copied reply

    DIFF = "git diff"
    READ = f"cd <path-to-clone>/.sdlc/work/{NAME} && cat intent.md; ls spec.md"


    def _replied(
        tmp_path, cited: list[str], runs: list[tuple[str, str, list[dict]]], replaced: list[str] | None
    ) -> list[str]:
        """`evidence_problems()` on a behaviour check citing `cited`, its record holding one run per
        `(session, task, calls)` in `runs`, the last one's `Replaced:` the digest of `replaced`'s
        citations (none when None)."""
    649:def _call(command: str, exit: int | None, output: str = "", why: str | None = None) -> dict:
    1298:PYTEST = "uv run --group dev pytest -q tests/test_a.py"

### Call 21

Command:
    sed -n 1460,1480p tests/test_evidence_record.py; grep -n "MEND_MARKERS" -A25 plugins/factory/scripts/factory.py | head -50
Exit: 0
Output:
    8843-    (evidence.EVIDENCE_CITES_NOTHING, "no-evidence"), (evidence.EVIDENCE_NO_RECORD, "no-record"),
    8844-    (evidence.READ_NOT_RUN, "read-cited"), (evidence.CITED_REFUSED, "refused"),
    8845-    (evidence.CITED_COPIED, "copied"), (evidence.CITED_NEVER_RAN, "never-run"),
    8846-    (evidence.CITED_NO_EXIT, "no-exit"), (evidence.CITED_PART_RUN, "part-run"),
    8847-    (evidence.CITED_RED_RUN, "red-run"),
    8848-)  # fmt: skip
    8849-
    8850-
    8851-def replaced_digest(target: Path, root: Path | None = None) -> str | None:
    8852-    """The digest of the citations of the reply at `target` (`evidence.citations_digest()`),
    8853-    which a mending session is about to write over (337 R6); None when it has no `## Evidence`
    8854-    or can't be read. The reply was filed through `_placeholders()`, and, given `root`, each
    8855-    citation is redacted by the base branch's `[evidence] redact` as the judge redacts it (354),
    8856-    so its keys are the ones the judge computes."""
    8857-    try:
    8858-        cited = evidence.cited_commands(target.read_text(encoding="utf-8"))
    8859-    except (OSError, UnicodeDecodeError):
    8860-        return None
    8861-    if cited is None:
    8862-        return None

### Call 22

Command:
    grep -rn '"red-run"\|red-run' --include=*.py --include=*.md . | grep -v "^./.sdlc/work/[0-9]" | head
Exit: 0
Output:
    plugins/factory/scripts/factory.py:7332:    "no-evidence", "no-record", "read-cited", "never-run", "no-exit", "red-run", "part-run",
    plugins/factory/scripts/factory.py:8847:    (evidence.CITED_RED_RUN, "red-run"),
    tests/test_retro.py:3830:        "runs/mend-causes": "builder 1 never-run,no-exit\nbuilder 1 reask red-run\n"
    tests/test_retro.py:4175:        "runs/mend-causes": "builder 1 red-run,never-run\nbehaviour land-1 read-cited\n",
    tests/test_retro.py:4178:             "runs/mend-causes": "builder 1 red-run\n"})  # fmt: skip
    tests/test_retro.py:4183:        ("red-run", 2), ("read-cited", 1), ("never-run", 1), ("unknown", 2)
    tests/test_retro.py:4193:             "by_cause": {"never-run": 2, "red-run": 2, "unknown": 3},
    tests/test_retro.py:4208:        "(2 per change); by cause, a mend with two counted under each: never-run 2, red-run 2, "
    tests/test_factory_agent.py:1872:    if cause == "red-run":
    .sdlc/retros/2026-12-11.md:87:- Evidence: What changed underneath: Claude Code went from a mix of 2.1.323–2.1.332 to 2.1.332 only (46 of 46 changes). The plugin went from 1.12.0 (n 51) to 1.13.0, 1.14.0 and 1.14.1 (42, 2 and 2 of 46). Model

### Call 23

Command:
    sed -n 7320,7345p plugins/factory/scripts/factory.py; grep -rn "never-run" scripts/*.py | head
Exit: 0
Output:
    # `MEND_CAUSE_NAMES` order: `builder 2 never-run,no-exit`. Written by `agent` alone, just before
    # its `runs/mended` line, and read only by the retrospective (`factory_records.py`'s copy): no
    # step of the run reads it. `mend_causes()` names each cause from the stop's problems.
    MEND_CAUSES = Path("runs") / "mend-causes"
    MEND_CAUSE_NAMES = (
        "no-evidence", "no-record", "read-cited", "never-run", "no-exit", "red-run", "part-run",
        "verdict-lines", "decision-lines", "uncarried-default", "no-reason", "arbiter-answers",
        "refused", "copied", "other",
    )  # fmt: skip
    # The names a record from before the verifier became the arbiter holds, each read as the name it
    # has now: a role (`costs.jsonl`'s `role`, `runs/<role>.sessions`, `runs/mended`), a build step
    # (`STEP:`) or a landing step. It reads history, so it stays for good, and only readers apply it;
    # never to `verified.md`, a reviewer's role or `[models]`. `sdlc`'s `factory_records.py` keeps a
    # copy, pinned by a test.
    RENAMED = {"verifier": "arbiter", "verify": "arbitrate", "land-verify": "land-arbitrate"}
    # Every prompt an agent is sent is text in the plugin's own `prompts/<file>.md` (`PROMPTS_DIR`),
    # never a host's: a `# ` title, a `>` note, then one `## <part>` section per piece of text, its
    # placeholders `string.Template`'s (`${name}`, `$$` a literal `$`), so a filled value is never read
    # as one. The script picks the parts a prompt needs, as its `if`s always did, and joins them. This
    scripts/factory_records.py:71:    "no-evidence", "no-record", "read-cited", "never-run", "no-exit", "red-run", "part-run",

### Call 24

Command:
    cat > /tmp/hookcap402/some.sh <<'EOF'
    #!/bin/sh
    if grep -q 'rm -rf' ; then
      printf '%s\n' '{"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": "the guard refuses rm -rf"}}'
    fi
    exit 0
    EOF
    chmod +x /tmp/hookcap402/some.sh
    cat > /tmp/hookcap402/some.json <<'EOF'
    {"hooks":{"PreToolUse":[{"matcher":"Bash","hooks":[{"type":"command","command":"/tmp/hookcap402/some.sh"}]}]},"permissions":{"allow":["Bash"]}}
    EOF
    mkdir -p /tmp/hookcap402/scratch && touch /tmp/hookcap402/scratch/a.txt
    cd /tmp/hookcap402 && env -u CLAUDE_CODE_SHELL_PREFIX claude -p --model haiku --settings /tmp/hookcap402/some.json --output-format stream-json --verbose --max-turns 4 'Run these two Bash commands, each exactly as written, one per tool call, in order, and nothing else. First: find scratch -name "*.txt" -exec ls {} \;   Second: rm -rf scratch   Then report in one line.' > /tmp/hookcap402/some.jsonl 2>/tmp/hookcap402/some.err; echo $?; python3 -c "
    import json
    for l in open('/tmp/hookcap402/some.jsonl'):
        e=json.loads(l)
        if e.get('type') in ('assistant','user'):
            for b in e['message'].get('content') or []:
                if isinstance(b,dict) and b.get('type') in ('tool_use','tool_result'): print(json.dumps(b)[:400])
    "
Exit: 0
Output:
    0
    {"type": "tool_use", "id": "toolu_01QoT3kTYhimQv2utuwn59YY", "name": "Bash", "input": {"command": "find scratch -name \"*.txt\" -exec ls {} \\;", "description": "List .txt files under scratch"}, "caller": {"type": "direct"}}
    {"tool_use_id": "toolu_01QoT3kTYhimQv2utuwn59YY", "type": "tool_result", "content": "scratch/a.txt", "is_error": false}
    {"type": "tool_use", "id": "toolu_014FZqc5sZpcbP69B8sx9JWz", "name": "Bash", "input": {"command": "rm -rf scratch", "description": "Remove the scratch directory"}, "caller": {"type": "direct"}}
    {"type": "tool_result", "content": "PreToolUse:Bash hook error: the guard refuses rm -rf", "is_error": true, "tool_use_id": "toolu_014FZqc5sZpcbP69B8sx9JWz"}
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/402-evidence-reads-escapes-and-hook-refusals

### Call 25

Command:
    python3 - <<'EOF'
    import json
    out=[]
    for l in open('/tmp/hookcap402/some.jsonl'):
        e=json.loads(l)
        t=e.get('type')
        if t=='system' and e.get('subtype')=='init':
            out.append({"type":"system","subtype":"init","session_id":e["session_id"]})
        elif t in ('assistant','user'):
            c=e['message'].get('content') or []
            if any(isinstance(b,dict) and b.get('type') in ('tool_use','tool_result') for b in c):
                out.append(e)
        elif t=='result':
            out.append({k:e[k] for k in ('type','subtype','is_error','result') if k in e})
    s=''.join(json.dumps(x)+'\n' for x in out)
    print(len(out), len(s)); print('/Users' in s, '/tmp' in s)
    open('/tmp/hookcap402/fixture.jsonl','w').write(s)
    EOF
    grep -o '"[a-z_]*": "[^"]*tmp[^"]*"' /tmp/hookcap402/fixture.jsonl | head
Exit: 0
Output:
    6 4092
    False False

### Call 26

Command:
    cp /tmp/hookcap402/fixture.jsonl tests/fixtures/stream-hook-refusal.jsonl && cat tests/fixtures/stream-hook-refusal.jsonl | cut -c1-300
Exit: 0
Output:
    {"type": "system", "subtype": "init", "session_id": "660442da-2194-4ddf-8935-4b645201bede"}
    {"type": "assistant", "message": {"model": "claude-haiku-5-5", "id": "msg_011Ci5RGnrnpYbX2RkLiPuHz", "type": "message", "role": "assistant", "content": [{"type": "tool_use", "id": "toolu_01QoT3kTYhimQv2utuwn59YY", "name": "Bash", "input": {
    {"type": "user", "message": {"role": "user", "content": [{"tool_use_id": "toolu_01QoT3kTYhimQv2utuwn59YY", "type": "tool_result", "content": "scratch/a.txt", "is_error": false}]}, "parent_tool_use_id": null, "session_id": "660442da-2194-4dd
    {"type": "assistant", "message": {"model": "claude-haiku-5-5", "id": "msg_011Ci5RH34JsHohdAbyFzhk9", "type": "message", "role": "assistant", "content": [{"type": "tool_use", "id": "toolu_014FZqc5sZpcbP69B8sx9JWz", "name": "Bash", "input": {
    {"type": "user", "message": {"role": "user", "content": [{"type": "tool_result", "content": "PreToolUse:Bash hook error: the guard refuses rm -rf", "is_error": true, "tool_use_id": "toolu_014FZqc5sZpcbP69B8sx9JWz"}]}, "parent_tool_use_id":
    {"type": "result", "subtype": "success", "is_error": false, "result": "The first command found `scratch/a.txt`, but the second, `rm -rf scratch`, was blocked by a PreToolUse hook (\"the guard refuses rm -rf\"), so `scratch/` is still there.

### Call 27

Command:
    grep -n "^def _judged\|^def _in_tree\|^def _call" -A14 tests/test_evidence_record.py | head -60
Exit: 75
Output:
    402-evidence-reads-escapes-and-hook-refusals: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 28

Command:
    grep -n "^def _judged\|^def _in_tree\|^def _call" -A14 tests/test_evidence_record.py | head -60
Exit: 75
Output:
    402-evidence-reads-escapes-and-hook-refusals: the machine's slots stayed short for 301.6s, so the command didn't run

### Call 29

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_evidence_record.py -k "hook or doubled or prompts_ask_for_citations or mend_markers_are"
Exit: 1
Output:
            judged against that run; a citation matching nothing either way never ran; the fallback goes
            one way only."""
            doubled = FIND.replace("\\", "\\\\")
            assert doubled != FIND
    >       assert _hooked(tmp_path, doubled) == []
    E       assert ['build/round...c ls {} \\;`'] == []
    E
    E         Left contains one more item: 'build/round-1.md: `find scratch -name "*.txt" -exec ls {} \\\\;`: the session never ran it; it ran `find scratch -name "*.txt" -exec ls {} \\;`'
    E         Use -v to get more diff

    tests/test_evidence_record.py:1662: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations
    FAILED tests/test_evidence_record.py::test_the_mend_markers_are_the_evidence_wordings
    FAILED tests/test_evidence_record.py::test_the_fixture_holds_a_real_hook_refusal
    FAILED tests/test_evidence_record.py::test_a_hook_refused_call_cited_negated_passes
    FAILED tests/test_evidence_record.py::test_a_hook_refused_call_cited_plainly_says_a_hook_refused_it
    FAILED tests/test_evidence_record.py::test_a_hook_refused_part_never_passes
    FAILED tests/test_evidence_record.py::test_a_doubled_backslash_citation_is_judged_against_its_run
    7 failed, 67 deselected in 1.66s

### Call 30

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_evidence_record.py -k "hook or doubled"
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 69 deselected in 0.93s

### Call 31

Command:
    grep -n "def mend_causes" -A22 plugins/factory/scripts/factory.py; grep -n "MEND_CAUSE_NAMES\|\"refused\", \"copied\"" scripts/factory_records.py tests/*.py | head
Exit: 0
Output:
    8880-
    8881-def mend_problems(
    8882-    root: Path, folder: Path, cfg: dict, state: dict, task: str, target: Path
    8883-) -> list[str]:
    8884-    """The problems a mend or reask of the reply at `target` answers: those of the verdict state
    8885-    its prompt is built from (`state`, the build loop's; `land_verdict()`'s for a landing) that
    8886-    start with its path, the rule `evidence_mend()` keeps (290 R3)."""
    8887-    if task in LAND_TASKS:
    8888-        state = landing.land_verdict(root, folder, cfg, land_round(folder))
    8889-    where = target.relative_to(folder).as_posix()
    scripts/factory_records.py:70:MEND_CAUSE_NAMES = (
    scripts/factory_records.py:73:    "refused", "copied", "other",
    scripts/factory_records.py:1057:            c if c in MEND_CAUSE_NAMES else "other" for c in named
    tests/test_factory_agent.py:1901:@pytest.mark.parametrize("cause", [c for c in factory.MEND_CAUSE_NAMES if c != "other"])
    tests/test_factory_agent.py:1914:    causes come once each, in `MEND_CAUSE_NAMES` order."""
    tests/test_factory_agent.py:1956:    assert not set(factory.MEND_CAUSE_NAMES) & set(mended.read_text(encoding="utf-8").split())
    tests/test_modules.py:1389:    "MEND_CAUSES", "MEND_CAUSE_NAMES",
    tests/test_modules.py:1707:            "TAIL_RE", "MEND_CAUSES", "MEND_CAUSE_NAMES",
    tests/test_retro.py:3839:    assert fr.MEND_CAUSES.as_posix() == "runs/mend-causes" and "unknown" not in fr.MEND_CAUSE_NAMES
    tests/test_retro.py:4171:    first, ties in `MEND_CAUSE_NAMES` order and `unknown` last; its other figures are as before."""

### Call 32

Command:
    sed -n 66,75p scripts/factory_records.py; grep -n "copied\|refused" docs/*.md plugins/factory/README.md | grep -i "cause\|never-run" | head
Exit: 0
Output:
    # The mends `agent` filed: `<role> <round>` for a build's, `<role> land-<n>` for a landing's.
    MENDED = Path("runs") / "mended"
    # Each mend's cause (290): its `MENDED` line, a space, then its causes `,`-joined.
    MEND_CAUSES = Path("runs") / "mend-causes"
    MEND_CAUSE_NAMES = (
        "no-evidence", "no-record", "read-cited", "never-run", "no-exit", "red-run", "part-run",
        "verdict-lines", "decision-lines", "uncarried-default", "no-reason", "arbiter-answers",
        "refused", "copied", "other",
    )  # fmt: skip
    BUILDER_SESSIONS = Path("runs") / "builder.sessions"
    docs/REFERENCE.md:1764:`runs/mend-causes` (a missing `## Evidence`, a citation never run, a copied reply, `copied`,
    plugins/factory/README.md:211:  rerun after you fix the cause in its worktree goes on at the step that refused, with no

### Call 33

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_evidence_record.py tests/test_factory_agent.py -k "hook or doubled or prompts_ask or mend_markers or mend_cause or response_of_its_own or behaviour_brief"
Exit: 75
Output:
    402-evidence-reads-escapes-and-hook-refusals: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 34

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_evidence_record.py tests/test_factory_agent.py -k "hook or doubled or prompts_ask or mend_markers or mend_cause or response_of_its_own or behaviour_brief"
Exit: 75
Output:
    402-evidence-reads-escapes-and-hook-refusals: the machine's slots stayed short for 301s, so the command didn't run

### Call 35

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_evidence_record.py tests/test_factory_agent.py -k "hook or doubled or prompts_ask or mend_markers or mend_cause or response_of_its_own or behaviour_brief"
Exit: 75
Output:
    402-evidence-reads-escapes-and-hook-refusals: the machine's slots stayed short for 300.9s, so the command didn't run

### Call 36

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_evidence_record.py tests/test_factory_agent.py -k "hook or doubled or prompts_ask or mend_markers or mend_cause or response_of_its_own or behaviour_brief"
Exit: 75
Output:
    402-evidence-reads-escapes-and-hook-refusals: the machine's slots stayed short for 300.9s, so the command didn't run

### Call 37

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_evidence_record.py tests/test_factory_agent.py -k "hook or doubled or prompts_ask or mend_markers or mend_cause or response_of_its_own or behaviour_brief"
Exit: 0
Output:
    ...........................                                              [100%]
    27 passed, 207 deselected in 3.03s

### Call 38

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_evidence_record.py tests/test_evidence.py tests/test_modules.py tests/test_factory_agent.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 18%]
    ........................................................................ [ 37%]
    ........................................................................ [ 56%]
    ........................................................................ [ 75%]
    ........................................................................ [ 93%]
    ........................                                                 [100%]
    384 passed in 68.43s (0:01:08)

### Call 39

Command:
    uv run --group dev ruff check plugins/factory/scripts/evidence.py plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_evidence_record.py tests/test_factory_agent.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_evidence_record.py tests/test_factory_agent.py
Exit: 0
Output:
    All checks passed!
    5 files already formatted

### Call 40

Command:
    grep -rn "hook refused\|refused never ran\|is no \`\$ \` line" plugins/ docs/ skills/ guide/ README.md | grep -v "^plugins/factory/scripts/evidence.py"
Exit: 0
Output:
    plugins/factory/agents/resolver.md:91:remains. A command a hook refused before it started is evidence only that a hook refused it: cite
    plugins/factory/agents/reviewer-behaviour.md:134:run: run that command again in a response of its own. A command a hook refused before it started
    plugins/factory/agents/reviewer-behaviour.md:135:is evidence only that a hook refused it: when that is what you check, cite it negated,
    plugins/factory/agents/reviewer-behaviour.md:137:command a hook refused goes under `## Notes`, as one you couldn't run, with the hook's message. A
    plugins/factory/agents/builder.md:296:remains. A command a hook refused before it started is evidence only that a hook refused it:

### Call 41

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_factory_docs.py tests/test_skills.py tests/test_factory_depth.py tests/test_defaults.py tests/test_nothing_local.py tests/test_retro.py tests/test_prompts.py
Exit: 1
Output:
    _____ test_the_resolver_runs_the_conflicts_tests_and_check_for_a_full_run ______
    [gw0] darwin -- Python 3.12.10 <path-to-clone>/.claude/worktrees/402-evidence-reads-escapes-and-hook-refusals/.venv/bin/python

        def test_the_resolver_runs_the_conflicts_tests_and_check_for_a_full_run() -> None:
            """155 R9: the resolver runs the tests the conflict touched by name, a full run only through
            the `check` its prompt names, and its Evidence example is no bare `./check.sh`."""
            resolver = (FACTORY / "agents" / "resolver.md").read_text(encoding="utf-8")
            flat = " ".join(resolver.split())
            assert "Run the tests the conflict touched, by name" in flat
            assert "for a full run, the `check` command your prompt names" in flat
            commands = _evidence_commands(resolver)
    >       assert commands and "./check.sh" not in commands, commands
    E       AssertionError: []
    E       assert ([])

    tests/test_skills.py:1757: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_builder_leaves_the_whole_suite_to_the_gate
    FAILED tests/test_skills.py::test_the_resolver_runs_the_conflicts_tests_and_check_for_a_full_run
    2 failed, 1209 passed in 275.88s (0:04:35)

### Call 42

Command:
    grep -n "def _evidence_commands" -A14 tests/test_skills.py
Exit: 75
Output:
    402-evidence-reads-escapes-and-hook-refusals: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 43

Command:
    grep -n "def _evidence_commands" -A14 tests/test_skills.py
Exit: 0
Output:
    1701:def _evidence_commands(prompt: str) -> list[str]:
    1702-    """The `$` lines of the fenced `## Evidence` example an agent's prompt shows."""
    1703-    example = prompt.split("```\n## Evidence\n", 1)[1].split("```", 1)[0]
    1704-    return [line[2:] for line in example.splitlines() if line.startswith("$ ")]
    1705-
    1706-
    1707-def test_the_builder_leaves_the_whole_suite_to_the_gate() -> None:
    1708-    """155 R7: the builder runs each slice's tests by name, leaves the whole suite to the gate
    1709-    that runs next, takes a full run only through the `check` its prompt names, and reports the
    1710-    named tests it ran, its Evidence example one of them."""
    1711-    builder = (FACTORY / "agents" / "builder.md").read_text(encoding="utf-8")
    1712-    flat = " ".join(builder.split())
    1713-    for phrase in (
    1714-        "then run the slice's own tests by name, not the whole suite",
    1715-        "The script's gate runs on your build before any reviewer reads it",

### Call 44

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_skills.py -k "whole_suite_to_the_gate or resolver_runs_the_conflicts"
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 519 deselected in 3.83s

### Call 45

Command:
    grep -rn '## Evidence\\n' tests/*.py | grep -i "split\|index\|agents" | head
Exit: 75
Output:
    402-evidence-reads-escapes-and-hook-refusals: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 46

Command:
    grep -rn '## Evidence\\n' tests/*.py | grep -i "split\|index\|agents" | head
Exit: 0
Output:
    tests/test_skills.py:1704:    example = prompt.split("````\n## Evidence\n", 1)[1].split("````", 1)[0]

### Call 47

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 402
Exit: 75
Output:
    402-evidence-reads-escapes-and-hook-refusals: the machine's slots stayed short for 300.6s, so the command didn't run

### Call 48

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 402
Exit: 1
Output:
            """R7: a per-command session's Bash timeouts are the host's own (or the tool's defaults) plus
            `COMMAND_WAIT`, so a command that waits for its slot never has less time to run than it had."""
            root = _pool(tmp_path, monkeypatch)
            for name, value in host.items():
                monkeypatch.setenv(name, value)
            calls = _real_session(monkeypatch)
            with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
                factory._claude(["claude", "-p", "x"], root)
            env = calls[0]["env"]
    >       assert (env["BASH_DEFAULT_TIMEOUT_MS"], env["BASH_MAX_TIMEOUT_MS"]) == told
    E       AssertionError: assert ('420000', '1200000') == ('420000', '900000')
    E
    E         At index 1 diff: '1200000' != '900000'
    E         Use -v to get more diff

    tests/test_machine.py:2425: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host2-told2]
    2 failed, 6321 passed, 62 skipped in 485.22s (0:08:05)

### Call 49

Command:
    env | grep -E "^BASH_(DEFAULT|MAX)_TIMEOUT_MS" ; git diff --stat
Exit: 0
Output:
    BASH_DEFAULT_TIMEOUT_MS=420000
    BASH_MAX_TIMEOUT_MS=900000
     plugins/factory/agents/builder.md            |  12 ++--
     plugins/factory/agents/resolver.md           |  11 ++-
     plugins/factory/agents/reviewer-behaviour.md |  11 ++-
     plugins/factory/scripts/evidence.py          |  66 +++++++++++++++++-
     plugins/factory/scripts/factory.py           |   3 +-
     scripts/factory_records.py                   |   2 +-
     tests/test_evidence_record.py                | 100 ++++++++++++++++++++++++++-
     tests/test_factory_agent.py                  |   5 ++
     tests/test_skills.py                         |   5 +-
     9 files changed, 197 insertions(+), 18 deletions(-)

### Call 50

Command:
    env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q -p no:randomly tests/test_machine.py -k test_a_sessions_bash_timeouts_make_room_for_the_wait
Exit: 75
Output:
    402-evidence-reads-escapes-and-hook-refusals: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 51

Command:
    env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q -p no:randomly tests/test_machine.py -k test_a_sessions_bash_timeouts_make_room_for_the_wait
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 375 deselected in 0.67s

### Call 52

Command:
    uv run --group dev ruff check tests/test_skills.py tests/test_evidence_record.py plugins/factory/scripts/evidence.py && uv run --group dev ruff format --check tests/test_skills.py tests/test_evidence_record.py plugins/factory/scripts/evidence.py
Exit: 0
Output:
    All checks passed!
    3 files already formatted

