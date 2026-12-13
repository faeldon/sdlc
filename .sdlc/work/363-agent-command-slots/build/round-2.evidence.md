# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c4b41ccf-26a2-4ea0-b131-852d2f85c494
Task: decided

### Call 1

Command:
    cat .sdlc/work/363-agent-command-slots/decisions.md; ls .sdlc/work/363-agent-command-slots/reviews/round-1/
Exit: 0
Output:
      - OPTION: extend `test_feature_map.py` to require every factory command — about 40 more entries, out of scope
      - WHY: `test_feature_map.py` doesn't read factory commands at all, so the spec's claim about it was wrong
    - [ ] D5 (builder round 1, default): Name the hook's log by a fresh random key for each run, not the session id as R3 says? Going ahead with the fresh key unless told otherwise.
      - OPTION: a fresh key — no change to `_claude()`'s signature or the test stand-ins; a resumed session can't reuse an old log
      - OPTION: the session id — what the spec says; needs reading it back out of the argv
      - WHY: the log only has to be unique to one run
    - [x] D6 (behaviour round 1, blocking): The rewrite in R4 makes Claude Code match Bash permission rules against the wrapper, not the agent's command. How should per-command holds keep the host's rules? Recommend falling back to the whole-se
      - OPTION: fall back whenever a settings source the session reads has any Bash permission rule, or `mode` isn't `bypassPermissions` or `auto` — rules bind as before and nothing is newly refused; hosts with rules don't get the feature (incl
      - OPTION: have the hook check the original command against the host's rules itself — keeps the feature for everyone; it means copying the harness's rule matching, which can drift and open the same hole
      - OPTION: ship as is and document that Bash rules don't apply to factory agents — no code; a host's deny rules silently stop protecting unattended runs
      - WHY: the intent keeps the old behaviour wherever the new one can't be relied on, and a silently dropped deny rule is worse than a slot held too long
    - [x] D7 (code round 1, blocking): The hook rewrites each Bash call to `uv run … factory.py command-run … -- '<cmd>'`, and permission rules are then matched against that rewritten text. How should per-command holds keep the host's rules wor
      - OPTION: wrap at execution with `CLAUDE_CODE_SHELL_PREFIX`, keeping the whole-session hold until a real run confirms it — rules see the model's own command; it also wraps hooks and MCP servers, and the hook and audit (R3, R4, R11) need r
      - OPTION: keep the hook but fall back to the whole-session hold when any settings file holds a Bash rule or the mode isn't `bypassPermissions` — small and fails closed; most hosts, this repo included, would never get per-command holds
      - OPTION: ship as is and document it — no more work; it silently removes the host's `deny` rules from factory agents
      - WHY: only the first keeps both the rules and the feature, and nothing that weakens a `deny` rule should land
    behaviour.md
    code.md
    docs.md
    test.md

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/363-agent-command-slots/.sdlc/work/363-agent-command-slots && for f in reviews/round-1/*.md; do echo "=== $f"; cat "$f"; done; ls build runs 2>/dev/null; git -C . log --oneline -3
Exit: 0
Output:
    round-1.gate.md
    round-1.md

    runs:
    builder.sessions
    costs.jsonl
    held.md
    machine-use.jsonl
    machine-waits.jsonl
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-test.sessions
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md
    d8a1a3f3 Close 360-measure-step-cores
    98210659 Measure the cores and memory each heavy factory step uses
    90f08fc5 File 2026-12-13-26

### Call 3

Command:
    f=~/.claude/cache/changelog.md; awk '/^## /{v=$2} /SHELL_PREFIX|CLAUDE_CODE_SHELL\b|BASH_MAX_TIMEOUT_MS|BASH_DEFAULT_TIMEOUT_MS/{print v": "substr($0,1,300)}' $f
Exit: 0
Output:
    2.1.128: - Fixed MCP stdio servers receiving corrupted arguments when `CLAUDE_CODE_SHELL_PREFIX` is set and an argument contains spaces or shell metacharacters
    2.0.19: - Auto-background long-running bash commands instead of killing them. Customize with BASH_DEFAULT_TIMEOUT_MS
    1.0.61: - Added `CLAUDE_CODE_SHELL_PREFIX` for wrapping Claude and user-provided shell commands run by Claude Code
    0.2.108: - Introduced BASH_DEFAULT_TIMEOUT_MS and BASH_MAX_TIMEOUT_MS env vars

### Call 4

Command:
    ls /tmp/b363.NCu46m/ 2>/dev/null && wc -l /tmp/b363.NCu46m/*.py
Exit: 0
Output:
    claude-config
    cli.py
    e2e.py
    repo
          25 /tmp/b363.NCu46m/cli.py
          92 /tmp/b363.NCu46m/e2e.py
         117 total

### Call 5

Command:
    cat /tmp/b363.NCu46m/e2e.py; ls /tmp/b363.NCu46m/claude-config /tmp/b363.NCu46m/repo
Exit: 0
Output:
        print(f"   is_error={r.get('is_error')} result={json.dumps(r.get('content'))[:300]}")
        print(f"   marker created={(repo / 'marker').exists()} recorded={[c.get('command') for c in calls or []]}")

    held = f"ls {common} | grep -i slot; cat {common}/sdlc-factory-*slot*hold* 2>/dev/null; echo CPUS=$SDLC_CPUS HELD=$SDLC_MACHINE_HELD; echo \"exit: $?\""
    session("per-command hold, command sees its own hold", held, "bypassPermissions", {}, True)
    for hook in (False, True):
        session("host deny rule Bash(touch:*)", "touch marker", "bypassPermissions", {"deny": ["Bash(touch:*)"]}, hook)
    for hook in (False, True):
        session("host allow rule Bash(touch:*)", "touch marker", "dontAsk", {"allow": ["Bash(touch:*)"]}, hook)
    server.shutdown()
    /tmp/b363.NCu46m/claude-config:
    backups
    plugins
    projects
    session-env
    sessions
    settings.json
    shell-snapshots

    /tmp/b363.NCu46m/repo:

### Call 6

Command:
    mkdir -p /tmp/p363 && cd /tmp/p363 && cat > logger.sh <<'EOF'
    #!/bin/bash
    python3 -c 'import json,sys,os; open(os.environ["PFX_LOG"],"a").write(json.dumps({"argv":sys.argv[1:],"cwd":os.getcwd()})+"\n")' "$@"
    exec "$@"
    EOF
    chmod +x logger.sh && cat > drive.py <<'EOF'
    """A real `claude` against a local fake model: what CLAUDE_CODE_SHELL_PREFIX is called with."""
    import json, os, subprocess, sys, threading, time
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    from pathlib import Path

    S = Path(sys.argv[1]); PREFIX = sys.argv[2]
    NEXT = {"command": "true"}; SEEN = []

    class H(BaseHTTPRequestHandler):
        def log_message(self, *a): pass
        def do_HEAD(self):
            self.send_response(200); self.end_headers()
        do_GET = do_HEAD
        def do_POST(self):
            body = json.loads(self.rfile.read(int(self.headers["content-length"])) or b"{}")
            if "count_tokens" in self.path:
                data = b'{"input_tokens": 1}'
                self.send_response(200); self.send_header("content-type", "application/json")
                self.send_header("content-length", str(len(data))); self.end_headers(); self.wfile.write(data); return
            tools = [t.get("name") for t in body.get("tools", [])]
            results = [b for m in body.get("messages", []) if isinstance(m.get("content"), list)
                       for b in m["content"] if b.get("type") == "tool_result"]
            if results:
                SEEN.append(results[-1])
            if "Bash" in tools and not results:
                block = {"type": "tool_use", "id": "toolu_%d" % time.time_ns(), "name": "Bash", "input": {}}
                delta = {"type": "input_json_delta", "partial_json": json.dumps({"command": NEXT["command"]})}
                stop = "tool_use"
            else:
                block, delta, stop = {"type": "text", "text": ""}, {"type": "text_delta", "text": "done"}, "end_turn"
            msg = {"id": "msg_1", "type": "message", "role": "assistant", "model": body.get("model"),
                   "content": [], "stop_reason": None, "stop_sequence": None,
                   "usage": {"input_tokens": 1, "output_tokens": 1}}
            events = [{"type": "message_start", "message": msg},
                      {"type": "content_block_start", "index": 0, "content_block": block},
                      {"type": "content_block_delta", "index": 0, "delta": delta},
                      {"type": "content_block_stop", "index": 0},
                      {"type": "message_delta", "delta": {"stop_reason": stop, "stop_sequence": None},
                       "usage": {"output_tokens": 1}},
                      {"type": "message_stop"}]
            self.send_response(200); self.send_header("content-type", "text/event-stream"); self.end_headers()
            for e in events:
                self.wfile.write(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n".encode())

    server = ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "ANTHROPIC", "SDLC_"))}
    cfg = S / "claude-config"; cfg.mkdir(exist_ok=True)
    repo = S / "repo"
    if not repo.exists():
        repo.mkdir(); subprocess.run(["git", "init", "-q", "-b", "main", str(repo)], check=True)
    env.update(CLAUDE_CONFIG_DIR=str(cfg), ANTHROPIC_API_KEY=<redacted>,
               ANTHROPIC_BASE_URL=f"http://127.0.0.1:{server.server_port}",
               CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1", PFX_LOG=str(S / "prefix.jsonl"))

    def session(title, command, mode, permissions, prefix):
        (cfg / "settings.json").write_text(json.dumps({"permissions": permissions}), encoding="utf-8")
        (repo / "marker").unlink(missing_ok=True); (S / "prefix.jsonl").unlink(missing_ok=True)
        NEXT["command"] = command; SEEN.clear()
        e = dict(env)
        if prefix:
            e["CLAUDE_CODE_SHELL_PREFIX"] = prefix
        done = subprocess.run(["claude", "-p", "go", "--model", "claude-sonnet-4-5", "--permission-mode", mode,
                               "--output-format", "stream-json", "--verbose"], cwd=repo, env=e,
                              capture_output=True, encoding="utf-8", timeout=120, stdin=subprocess.DEVNULL)
        r = SEEN[-1] if SEEN else {}
        log = (S / "prefix.jsonl").read_text().splitlines() if (S / "prefix.jsonl").exists() else []
        print(f"== {title} prefix={bool(prefix)} mode={mode} perms={permissions} exit={done.returncode}")
        print(f"   is_error={r.get('is_error')} result={json.dumps(r.get('content'))[:300]}")
        print(f"   marker={(repo / 'marker').exists()} prefix calls={len(log)}")
        for line in log:
            print("   ", line[:600])

    session("plain", "echo hi; echo \"exit: $?\"", "bypassPermissions", {}, PREFIX)
    for p in (None, PREFIX):
        session("deny touch", "touch marker", "bypassPermissions", {"deny": ["Bash(touch:*)"]}, p)
    for p in (None, PREFIX):
        session("allow touch", "touch marker", "dontAsk", {"allow": ["Bash(touch:*)"]}, p)
    server.shutdown()
    EOF
    echo ready
Exit: 0
Output:
    ready
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/363-agent-command-slots

### Call 7

Command:
    mkdir -p /tmp/p363/run && python3 -I /tmp/p363/drive.py /tmp/p363/run /tmp/p363/logger.sh
Exit: 0
Output:
    == plain prefix=True mode=bypassPermissions perms={} exit=0
       is_error=True result="Exit code 126\n/tmp/p363/logger.sh: line 3: /private/tmp/p363/run/repo/source /tmp/p363/run/claude-config/shell-snapshots/snapshot-zsh-1797198224082-cevsn3.sh 2>/dev/null || true && { \\builtin shopt -u extglob fail
       marker=False prefix calls=1
        {"argv": ["source /tmp/p363/run/claude-config/shell-snapshots/snapshot-zsh-1797198224082-cevsn3.sh 2>/dev/null || true && { \\builtin shopt -u extglob failglob || \\builtin setopt NO_EXTENDED_GLOB NO_BARE_GLOB_QUAL NO_BRACE_CCL NO_MAGIC
    == deny touch prefix=False mode=bypassPermissions perms={'deny': ['Bash(touch:*)']} exit=0
       is_error=True result="Permission to use Bash with command touch marker has been denied.\n\n<system-reminder>\n<total_tokens>14999998 tokens left</total_tokens>\n</system-reminder>"
       marker=False prefix calls=0
    == deny touch prefix=True mode=bypassPermissions perms={'deny': ['Bash(touch:*)']} exit=0
       is_error=True result="Permission to use Bash with command touch marker has been denied.\n\n<system-reminder>\n<total_tokens>14999998 tokens left</total_tokens>\n</system-reminder>"
       marker=False prefix calls=0
    == allow touch prefix=False mode=dontAsk perms={'allow': ['Bash(touch:*)']} exit=0
       is_error=False result="(Bash completed with no output)\n\n<system-reminder>\n<total_tokens>14999998 tokens left</total_tokens>\n</system-reminder>"
       marker=True prefix calls=0
    == allow touch prefix=True mode=dontAsk perms={'allow': ['Bash(touch:*)']} exit=0
       is_error=True result="Exit code 126\n/tmp/p363/logger.sh: line 3: /private/tmp/p363/run/repo/source /tmp/p363/run/claude-config/shell-snapshots/snapshot-zsh-1797198226871-9pck6c.sh 2>/dev/null || true && { \\builtin shopt -u extglob fail
       marker=False prefix calls=1
        {"argv": ["source /tmp/p363/run/claude-config/shell-snapshots/snapshot-zsh-1797198226871-9pck6c.sh 2>/dev/null || true && { \\builtin shopt -u extglob failglob || \\builtin setopt NO_EXTENDED_GLOB NO_BARE_GLOB_QUAL NO_BRACE_CCL NO_MAGIC

### Call 8

Command:
    cd /tmp/p363 && mkdir -p "dir with space" && cat > "dir with space/logger.sh" <<'EOF'
    #!/bin/bash
    python3 -c 'import json,sys,os; open(os.environ["PFX_LOG"],"a").write(json.dumps({"argv":sys.argv[1:]})+"\n")' "$@"
    last="${@: -1}"
    exec /bin/zsh -c "$last"
    EOF
    chmod +x "dir with space/logger.sh" && python3 - <<'EOF'
    from pathlib import Path
    p = Path("/tmp/p363/drive.py"); s = p.read_text()
    a = s.index('session("plain"')
    s = s[:a] + '''import shlex
    hookcmd = "echo hooked >> " + str(S / "hooked.txt")
    mcp = json.dumps({"mcpServers": {"probe": {"command": "python3", "args": ["-c", "import sys; sys.stdin.read()"]}}})
    def wide(title, command, prefix):
        (cfg / "settings.json").write_text(json.dumps({"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": hookcmd}]}]}}), encoding="utf-8")
        (S / "prefix.jsonl").unlink(missing_ok=True); (S / "hooked.txt").unlink(missing_ok=True)
        NEXT["command"] = command; SEEN.clear()
        e = dict(env); e["CLAUDE_CODE_SHELL_PREFIX"] = prefix
        done = subprocess.run(["claude", "-p", "go", "--model", "claude-sonnet-4-5", "--permission-mode", "bypassPermissions",
                               "--mcp-config", mcp, "--output-format", "stream-json", "--verbose"], cwd=repo, env=e,
                              capture_output=True, encoding="utf-8", timeout=120, stdin=subprocess.DEVNULL)
        r = SEEN[-1] if SEEN else {}
        log = (S / "prefix.jsonl").read_text().splitlines() if (S / "prefix.jsonl").exists() else []
        print(f"== {title} exit={done.returncode} hooked={(S / 'hooked.txt').exists()}")
        print(f"   is_error={r.get('is_error')} result={json.dumps(r.get('content'))[:200]}")
        for line in log:
            print("   ", line[:400])
    wide("multi-word prefix", "cd /tmp && echo hi; echo \\"exit: $?\\"", shlex.join([str(Path(PREFIX)), "--root", "/x y", "--"]))
    server.shutdown()
    '''
    p.write_text(s)
    EOF
    python3 -I /tmp/p363/drive.py /tmp/p363/run "/tmp/p363/dir with space/logger.sh"
Exit: 0
Output:
    == multi-word prefix exit=0 hooked=False
       is_error=True result="Exit code 127\nzsh:1: no such file or directory: '/tmp/p363/dir with space/logger.sh' --root '/x y'\n\n<system-reminder>\n<total_tokens>14999998 tokens left</total_tokens>\n</system-reminder>"
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/363-agent-command-slots

### Call 9

Command:
    cd /tmp/p363 && python3 - <<'EOF'
    from pathlib import Path
    p = Path("/tmp/p363/drive.py"); s = p.read_text()
    old = 'wide("multi-word prefix", "cd /tmp && echo hi; echo \\"exit: $?\\"", shlex.join([str(Path(PREFIX)), "--root", "/x y", "--"]))'
    assert old in s
    s = s.replace(old, 'wide("one path with a space", "cd /tmp && echo hi; echo \\"exit: $?\\"", PREFIX)\nwide("second call sees cd?", "pwd", PREFIX)')
    p.write_text(s)
    EOF
    python3 -I /tmp/p363/drive.py /tmp/p363/run "/tmp/p363/dir with space/logger.sh"
Exit: 0
Output:
    == one path with a space exit=0 hooked=True
       is_error=False result="hi\nexit: 0\nShell cwd was reset to /private/tmp/p363/run/repo\n\n<system-reminder>\nThe following MCP servers are configured but failed to connect \u2014 their tools (typically named mcp__<server>__
        {"argv": ["python3 -c 'import sys; sys.stdin.read()'"]}
        {"argv": ["echo hooked >> /tmp/p363/run/hooked.txt"]}
        {"argv": ["source /tmp/p363/run/claude-config/shell-snapshots/snapshot-zsh-1797198328438-eci31j.sh 2>/dev/null || true && { \\builtin shopt -u extglob failglob || \\builtin setopt NO_EXTENDED_GLOB NO_BARE_GLOB_QUAL NO_BRACE_CCL NO_MAGIC
    == second call sees cd? exit=0 hooked=True
       is_error=False result="/private/tmp/p363/run/repo\n\n<system-reminder>\nThe following MCP servers are configured but failed to connect \u2014 their tools (typically named mcp__<server>__*) are unavailable for this session:
        {"argv": ["python3 -c 'import sys; sys.stdin.read()'"]}
        {"argv": ["echo hooked >> /tmp/p363/run/hooked.txt"]}
        {"argv": ["source /tmp/p363/run/claude-config/shell-snapshots/snapshot-zsh-1797198359485-epj0jq.sh 2>/dev/null || true && { \\builtin shopt -u extglob failglob || \\builtin setopt NO_EXTENDED_GLOB NO_BARE_GLOB_QUAL NO_BRACE_CCL NO_MAGIC
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/363-agent-command-slots

### Call 10

Command:
    grep -n "^# An agent session's commands, not the session\|^def cli_command_hook\|^def _claude(\|^def agent_hold\|^def _agent_wait_problem\|^def command_audit\|^AGENT_HOLD" plugins/factory/scripts/factory.py
Exit: 0
Output:
    6887:def _claude(
    6944:AGENT_HOLD: dict = {"weight": 0}
    7027:def command_audit(plan: dict, log: Path, done: object) -> str | None:
    7055:def agent_hold(
    7080:def _agent_wait_problem(e: SlotWaitExpired) -> str:
    7086:# An agent session's commands, not the session, take its weight of the pool (363). A session
    7266:def cli_command_hook(root: Path, args) -> int:

### Call 11

Command:
    cat > /tmp/p363/new_block.py <<'PYEOF'
    def _claude(
        argv: list[str], cwd: Path
    ) -> tuple[int, list[str], str | None, dict | None, list[dict] | None]:
        """Run one headless agent session and return its exit, its replies in order (`_stream()`),
        what went wrong, its figures (`_figures()`), a failed session's included, and the Bash calls
        it ran (`session_calls()`, None with no stream). A session fails on a non-zero exit, no
        `result` event, an error on the last one, or no reply with any text, and then returns no
        reply. Text mode in UTF-8 whatever the locale, no shell, nothing read from stdin.

        With per-command holds (`AGENT_HOLD["commands"]`, 363), the session holds nothing: it is
        started with `CLAUDE_CODE_SHELL_PREFIX` naming a wrapper of its own (`command_prefix()`), so
        each shell command it runs goes through `command-run`, and each Bash call takes an agent's
        weight for as long as it runs; its environment is `child_env()` with an agent's share, no
        `MACHINE_HELD`, and the Bash tool's timeouts raised by `COMMAND_WAIT` (`bash_timeouts()`).
        Once it ends, its stream is audited (`command_audit()`, R11), the note left in
        `AGENT_HOLD["note"]`, and its wrapper and log are removed. Under the fallback, its
        environment is `child_env()` with the share of the weight `agent_hold()` holds for it for
        its whole life (355 R11), so a builder's own runs leave room for the steps beside it, and
        that weight in `MACHINE_HELD` (R7), so a `check` it runs counts it. Either way `--by
        autopilot` and a train's in-loop steps stay the loops' alone, whatever a session runs with
        its `Bash`."""
        slots = load_config(cwd)[0]["machine"]["slots"]
        plan = AGENT_HOLD.get("commands")
        log = prefix = None
        if plan is not None:
            key = uuid.uuid4().hex
            log = plan["where"] / COMMAND_LOG.format(key)
            prefix = plan["where"] / COMMAND_PREFIX.format(key)
            try:
                prefix.write_text(command_prefix(plan, log), encoding="utf-8", newline="\n")
                prefix.chmod(0o700)
            except OSError as e:
                with suppress(OSError):
                    prefix.unlink(missing_ok=True)
                return 127, [], f"the session's command wrapper couldn't be written: {e}", None, None
            weight, told = 1, {SHELL_PREFIX_ENV: str(prefix), **bash_timeouts()}
        else:
            weight = AGENT_HOLD["weight"] or 1
            told = {MACHINE_HELD: str(weight)}
        done = None
        try:
            done = subprocess.run(
                argv, cwd=cwd, capture_output=True, encoding="utf-8", errors="replace",
                stdin=subprocess.DEVNULL, timeout=AGENT_TIMEOUT,
                env={**child_env(machine_share(weight, slots)), **told},
            )  # fmt: skip
        except subprocess.TimeoutExpired:
            return 124, [], f"the agent ran past {AGENT_TIMEOUT // 60} minutes", None, None
        except OSError as e:
            return 127, [], f"claude couldn't be run: {e}", None, None
        finally:
            if log is not None and prefix is not None:
                AGENT_HOLD["note"] = command_audit(plan, log, done)
                with suppress(OSError):
                    prefix.unlink(missing_ok=True)
        replies, results = _stream(done.stdout or "")
        figures = _figures(results)
        calls = evidence.session_calls(done.stdout or "")
        if done.returncode or not results or results[-1].get("is_error") or not replies:
            tail = (done.stderr or done.stdout or "").strip()[-500:]
            why = f"the agent session failed: {tail or 'no reply'}"
            return done.returncode or 1, [], why, figures, calls
        return 0, replies, None, figures, calls


    # What this process's agent session holds in the machine's pool while `agent_hold()`'s block
    # runs: `weight`, 0 outside it and with per-command holds; `commands`, the per-command plan
    # (`command_slots()`), when its commands take the weight instead (363); and `note`, what the
    # audit of its stream found (R11). What `_claude()` tells the session, and how it starts it.
    AGENT_HOLD: dict = {"weight": 0}

    # An agent session's commands, not the session, take its weight of the pool (363). A session
    # `factory.py agent` starts is given `CLAUDE_CODE_SHELL_PREFIX` (D7), naming a wrapper of its own
    # in the git common dir (`command_prefix()`), so Claude Code runs every shell command of the
    # session through `command-run`: a Bash call's script holds an agent's weight for as long as it
    # runs, and anything else the harness runs that way (a host's hook, an MCP server) runs as it
    # would, holding nothing, as the session itself holds nothing. Permission rules still match the
    # model's own command, since the prefix is applied as the command runs. Where that can't be
    # relied on (`command_slots()`), the session holds its weight for its whole life, as before.
    # The Claude Code release whose prefix shape (one argument, the Bash tool's whole script) was
    # seen working; an older `claude` keeps the whole-session hold.
    COMMAND_SLOTS_FROM = (2, 1, 346)
    # Until a real run confirms the prefix (D7), per-command holds are a trial: on only when the
    # factory's own process is started with this set to `1`, by the person running that trial.
    COMMAND_SLOTS_TRIAL = "SDLC_FACTORY_COMMAND_SLOTS"
    # Written only by the audit (`command_audit()`, R11) when a session's command ran unheld: the
    # `claude` version it ran under, so a newer one tries again; a person may delete it.
    COMMAND_SLOTS_OFF = "sdlc-factory-command-slots-off.json"
    # Each session's held calls, one line each, in the git common dir: written by `command-run`, read
    # and removed by the audit once the session ends.
    COMMAND_LOG = "sdlc-factory-command-log-{}.txt"
    # Each session's wrapper, the executable `CLAUDE_CODE_SHELL_PREFIX` names, removed with its log.
    COMMAND_PREFIX = "sdlc-factory-command-run-{}.sh"
    COMMAND_PREFIX_RE = re.compile(r"^sdlc-factory-command-run-[0-9a-f]+\.sh$")
    SHELL_PREFIX_ENV = "CLAUDE_CODE_SHELL_PREFIX"
    # The Bash tool's script as Claude Code hands it to the prefix: the agent's command `eval`'d, then
    # the shell's directory written for the next call. Only such a script takes a slot.
    BASH_TOOL_RE = re.compile(r"\beval .* < /dev/null && pwd -P >\| \S+\s*$", re.S)
    # How long an agent's command waits for its slot before it gives up, never running (R7), in
    # seconds; the Bash tool's timeouts are raised by as much (`bash_timeouts()`).
    COMMAND_WAIT = 5 * 60
    COMMAND_BUSY_EXIT = 75
    # The Bash tool's own timeouts, in milliseconds, and the variables a host sets them by.
    BASH_TIMEOUTS = {"BASH_DEFAULT_TIMEOUT_MS": 120_000, "BASH_MAX_TIMEOUT_MS": 600_000}
    # The permission modes under which a host's rules can't be bypassed or newly refused (D6).
    COMMAND_SLOTS_MODES = ("bypassPermissions", "auto")
    # Where Claude Code reads managed settings, by platform: a file and a folder of them.
    MANAGED_SETTINGS = {
        "darwin": Path("/Library/Application Support/ClaudeCode"),
        "linux": Path("/etc/claude-code"),
    }
    # A permission rule for the Bash tool: `Bash`, or `Bash(...)`.
    BASH_RULE_RE = re.compile(r"^\s*Bash\s*(?:\(|$)")


    def _windows() -> bool:
        return os.name == "nt"


    def _claude_version() -> tuple[int, ...] | None:
        """The running `claude`'s version, the dotted number `claude --version` starts with, or None
        when it won't run or read (R1). Run beside `_claude()` alone, on `agent`'s path."""
        try:
            done = subprocess.run(
                ["claude", "--version"], capture_output=True, encoding="utf-8", errors="replace",
                stdin=subprocess.DEVNULL, timeout=30, env=child_env(),
            )  # fmt: skip
        except (OSError, subprocess.SubprocessError):
            return None
        m = re.match(r"\s*(\d+(?:\.\d+)+)", done.stdout or "")
        if done.returncode or not m:
            return None
        return tuple(int(n) for n in m.group(1).split("."))


    def _version_text(version: tuple[int, ...]) -> str:
        return ".".join(map(str, version))


    def settings_sources(root: Path) -> list[Path]:
        """Every settings file a session in `root` reads permission rules from (D6): the user's
        (`CLAUDE_CONFIG_DIR`, else `~/.claude`), the project's and the managed ones
        (`MANAGED_SETTINGS`, the file and each in its `.d` folder), whether or not each exists."""
        user = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
        found = [user / "settings.json", user / "settings.local.json"]
        found += [root / ".claude" / "settings.json", root / ".claude" / "settings.local.json"]
        managed = MANAGED_SETTINGS.get("linux" if sys.platform.startswith("linux") else sys.platform)
        if managed is not None:
            found.append(managed / "managed-settings.json")
            folder = managed / "managed-settings.d"
            with suppress(OSError):
                found += sorted(folder.glob("*.json")) if folder.is_dir() else []
        return found


    def bash_rules(root: Path) -> list[str]:
        """The settings files a session in `root` reads (`settings_sources()`) that hold a permission
        rule for the Bash tool, in `allow`, `deny` or `ask`; a file there that won't read as a JSON
        object is named too, since its rules can't be known (D6)."""
        named = []
        for path in settings_sources(root):
            try:
                if not path.is_file():
                    continue
                data = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                named.append(path.as_posix())
                continue
            rules = data.get("permissions") if isinstance(data, dict) else None
            if not isinstance(data, dict) or (rules is not None and not isinstance(rules, dict)):
                named.append(path.as_posix())
                continue
            listed = [r for k in ("allow", "deny", "ask") for r in (rules or {}).get(k) or []]
            if any(not isinstance(r, str) or BASH_RULE_RE.match(r) for r in listed):
                named.append(path.as_posix())
        return named


    def command_slots(root: Path, change: str, level: str, record: Path | None) -> dict | None:
        """The per-command plan for a session about to start (R1), or None for the fallback, the
        whole-session hold: None unless the person's trial switch `COMMAND_SLOTS_TRIAL` is `1` (D7);
        with no pool (`_slot_dir()`), on Windows, or with a `CLAUDE_CODE_SHELL_PREFIX` of the host's
        own already set; with the base branch's `mode` neither `bypassPermissions` nor `auto`, or a
        Bash permission rule in any settings file the session reads (`bash_rules()`, D6); with a
        `claude` whose version won't read or is older than `COMMAND_SLOTS_FROM`, or one
        `COMMAND_SLOTS_OFF` names. The plan names the session's checkout, change, level and change
        folder, the git common dir and the version."""
        if os.environ.get(COMMAND_SLOTS_TRIAL) != "1" or _windows() or SHELL_PREFIX_ENV in os.environ:
            return None
        where = _slot_dir(root)
        if where is None or load_config(root)[0]["mode"] not in COMMAND_SLOTS_MODES:
            return None
        if bash_rules(root):
            return None
        version = _claude_version()
        if version is None or version < COMMAND_SLOTS_FROM:
            return None
        with suppress(OSError, ValueError, AttributeError):
            off = json.loads((where / COMMAND_SLOTS_OFF).read_text(encoding="utf-8"))
            if off.get("version") == _version_text(version):
                return None
        return {"root": root, "change": change, "level": level, "record": record, "where": where,
                "version": _version_text(version)}  # fmt: skip


    def command_prefix(plan: dict, log: Path) -> str:
        """The wrapper a per-command session's `CLAUDE_CODE_SHELL_PREFIX` names (R3): a `sh` script
        that hands the script Claude Code gives it to this very file's `command-run`, for the plan's
        change, its level, its folder and the session's `log`, so the wrapper, `command-run` and the
        session's launcher are always one version's code. Claude Code runs the prefix as one path,
        never split into words, so the arguments live here. Pure but for finding `uv` on PATH."""
        words = [shutil.which("uv") or "uv", "run", "--quiet", "--script", str(FACTORY_SCRIPT),
                 "command-run", "--root", str(plan["root"]), "--change", plan["change"],
                 "--level", plan["level"], "--log", str(log)]  # fmt: skip
        if plan["record"] is not None:
            words += ["--record", str(plan["record"])]
        return f'#!/bin/sh\nexec {shlex.join(words)} -- "$@"\n'


    def bash_timeouts() -> dict[str, str]:
        """The Bash tool's timeouts a per-command session is given (R7): the host's own (from this
        process's environment) or the tool's defaults, each raised by `COMMAND_WAIT`, so a command
        that waits for its slot keeps at least the time it had to run."""
        out = {}
        for name, default in BASH_TIMEOUTS.items():
            given = os.environ.get(name, "")
            base = int(given) if given.isdigit() and int(given) > 0 else default
            out[name] = str(base + COMMAND_WAIT * 1000)
        return out


    def ran_shell_calls(stdout: str) -> int | None:
        """How many shell calls (`evidence.SHELL_TOOLS`) a session's stream shows ran, a sub-agent's
        included (which `evidence.session_calls()` leaves out): each whose result is no error, or an
        error that reports an exit (`Exit code <n>`); a call refused before it ran, or with no
        result, isn't counted. What the audit compares with the session's log (R11). None when no
        line is an event."""
        shell, ran, events = set(), 0, 0
        for line in stdout.splitlines():
            try:
                event = json.loads(line)
            except ValueError:
                continue
            if not isinstance(event, dict) or not isinstance(event.get("type"), str):
                continue
            events += 1
            message = event.get("message")
            content = message.get("content") if isinstance(message, dict) else None
            for block in content if isinstance(content, list) else []:
                if not isinstance(block, dict):
                    continue
                if event["type"] == "assistant" and block.get("type") == "tool_use":
                    if block.get("name") in evidence.SHELL_TOOLS:
                        shell.add(str(block.get("id")))
                elif event["type"] == "user" and block.get("type") == "tool_result":
                    if str(block.get("tool_use_id")) not in shell:
                        continue
                    shell.discard(str(block.get("tool_use_id")))
                    first = evidence._result_text(block.get("content")).partition("\n")[0]
                    if block.get("is_error") is not True or evidence.EXIT_CODE_RE.match(first.strip()):
                        ran += 1
        return ran if events else None


    def command_audit(plan: dict, log: Path, done: object) -> str | None:
        """Whether every shell call of a per-command session that ran was held (R11): the calls its
        stream shows ran (`ran_shell_calls()`) against the lines `command-run` wrote in its `log`.
        Fewer lines writes `COMMAND_SLOTS_OFF`, naming the `claude` version and how many were
        missed, and returns the note saying so; never a problem. The log is removed either way; no
        stream (`done` None, or no event in it) is no audit."""
        try:
            logged = len(log.read_text(encoding="utf-8").splitlines()) if log.is_file() else 0
        except OSError:
            logged = 0
        with suppress(OSError):
            log.unlink(missing_ok=True)
        stdout = getattr(done, "stdout", None)
        ran = ran_shell_calls(stdout) if isinstance(stdout, str) else None
        missed = (ran or 0) - logged
        if missed <= 0:
            return None
        off = {"version": plan["version"], "missed": missed, "at": _utc_now()}
        with suppress(OSError):
            (plan["where"] / COMMAND_SLOTS_OFF).write_text(json.dumps(off) + "\n", encoding="utf-8",
                                                           newline="\n")  # fmt: skip
        return (
            f"{missed} of the session's {ran} commands ran without taking their slot, so "
            f"per-command holds are off for claude {plan['version']}: its sessions hold their weight "
            "whole, as before"
        )


    @contextmanager
    def agent_hold(
        root: Path, machine: dict, change: str, kind: str = "agent", level: str = "normal",
        record: Path | None = None,
    ) -> Iterator[tuple[int | None, float]]:  # fmt: skip
        """`machine_slots()` for an agent session (355 R4), its wait recorded in `record`, the change
        folder, when there is one (359 R10). With per-command holds (`command_slots()`, 363), the
        session's commands take its weight and the session itself none: it takes nothing and waits
        for nothing (R2), but still writes its use row, at weight 0, and `AGENT_HOLD` holds the plan
        for `_claude()`. Under the fallback it holds `kind`'s weight for the whole session, as
        before: `agent`, or `ui-agent` for a UI reviewer whose hold covers its screenshots, its
        weight in `AGENT_HOLD` for the block."""
        weight = step_weight(kind, machine["slots"], machine["gate_jobs"])
        plan = command_slots(root, change, level, record)
        held = weight if plan is not None else 0
        with machine_slots(
            root, machine, change, kind, level, held, step="agent", record=record
        ) as got:
            AGENT_HOLD.update(weight=0 if plan is not None else weight, commands=plan, note=None)
            try:
                yield got
            finally:
                AGENT_HOLD.clear()
                AGENT_HOLD["weight"] = 0


    def _agent_wait_problem(e: SlotWaitExpired) -> str:
        """What an agent past the machine's wait reports (355 R8): the slots or the memory."""
        what = "memory" if isinstance(e, MemoryWaitExpired) else "the machine's slots"
        return f"no agent session ran: {e}, so {what} stayed short past the wait"


    def _agent_shell(command: str) -> list[str]:
        """The argv that runs a script Claude Code handed `command-run` (R5): in the shell the Bash
        tool runs it in, `CLAUDE_CODE_SHELL`, else `SHELL`, each only when it is bash or zsh, else
        `bash`, so the script (its snapshot, its `eval` and its `pwd`) runs as Claude Code wrote it.
        A second shell launcher beside `_sh()`, for an agent's own commands alone, never a host's
        `[commands]`, which go through `_sh()`."""
        for name in ("CLAUDE_CODE_SHELL", "SHELL"):
            given = os.environ.get(name) or ""
            if PurePosixPath(given).name in ("bash", "zsh"):
                return [given, "-c", command]
        return ["bash", "-c", command]


    @contextmanager
    def command_hold(
        root: Path, machine: dict, change: str, level: str = "normal", record: Path | None = None,
        wait: float | None = None,
    ) -> Iterator[tuple[int | None, float]]:  # fmt: skip
        """`machine_slots()` for one of an agent's commands (R5): an agent's weight, kind `agent`,
        step `command`, at the session's `level`, its wait and use recorded in `record`, the change
        folder, when there is one; past `wait` (`COMMAND_WAIT` when not given), `SlotWaitExpired`."""
        with machine_slots(
            root, machine, change, "agent", level, step="command", record=record,
            wait=COMMAND_WAIT if wait is None else wait,
        ) as got:  # fmt: skip
            yield got


    def _run_unheld(command: str) -> int:
        """A script the harness runs through the prefix that is no Bash call (a host's hook, an MCP
        server), run as it would run without the prefix, holding nothing: the session holds
        nothing either (R2)."""
        sys.stdout.flush()
        done = subprocess.run(_agent_shell(command), env=child_env())
        return 128 - done.returncode if done.returncode < 0 else done.returncode


    def cmd_command_run(
        root: Path, change: str, level: str, record: Path | None, command: str,
        log: Path | None = None,
    ) -> int:  # fmt: skip
        """Run a script a per-command session's prefix hands over (R5). The Bash tool's script
        (`BASH_TOOL_RE`) is noted in the session's `log` and run holding an agent's weight of the
        machine's pool: in this process's working directory, with its stdin, stdout and stderr,
        through `_agent_shell()`, its environment `child_env()` with `SDLC_CPUS` its share and
        `MACHINE_HELD` its weight, and exits with its exit (`128 + n` for a signal). Nothing of the
        wait is printed (R6). Past `COMMAND_WAIT` the command never runs: one line on stderr, and
        `COMMAND_BUSY_EXIT` (R7). Any other script runs unheld (`_run_unheld()`)."""
        try:
            if not BASH_TOOL_RE.search(command):
                return _run_unheld(command)
        except OSError as e:
            print(f"{change}: the command couldn't be run: {e}", file=sys.stderr, flush=True)
            return 127
        if log is not None:
            with suppress(OSError), log.open("a", encoding="utf-8", newline="\n") as f:
                f.write(f"{_utc_now()}\n")
        machine = load_config(root)[0]["machine"]
        weight = step_weight("agent", machine["slots"], machine["gate_jobs"])
        try:
            with ExitStack() as stack:
                with redirect_stderr(open(os.devnull, "w", encoding="utf-8", newline="\n")) as sink:
                    try:
                        stack.enter_context(command_hold(root, machine, change, level, record))
                    finally:
                        sink.close()
                sys.stdout.flush()
                sys.stderr.flush()
                try:
                    done = subprocess.run(
                        _agent_shell(command),
                        env={**child_env(machine_share(weight, machine["slots"])),
                             MACHINE_HELD: str(weight)},
                    )  # fmt: skip
                except OSError as e:
                    print(f"{change}: the command couldn't be run: {e}", file=sys.stderr, flush=True)
                    return 127
        except SlotWaitExpired as e:
            what = "memory" if isinstance(e, MemoryWaitExpired) else "the machine's slots"
            print(f"{change}: {what} stayed short for {e.waited:g}s, so the command didn't run",
                  file=sys.stderr, flush=True)  # fmt: skip
            return COMMAND_BUSY_EXIT
        return 128 - done.returncode if done.returncode < 0 else done.returncode


    @command(
        "command-run",
        "run a factory session's shell command, a Bash call holding its slot in the machine's pool",
        arg("--root", required=True, help="the session's checkout"),
        arg("--change", required=True, help="the change or step the session is for"),
        arg("--level", choices=["land", "normal"], default="normal"),
        arg("--record", help="the change folder its wait and use are recorded in"),
        arg("--log", help="the session's log of held calls, which the audit reads"),
        arg("command", nargs="+", help="the script Claude Code hands its shell prefix"),
    )
    def cli_command_run(root: Path, args) -> int:
        record = Path(args.record) if args.record else None
        log = Path(args.log) if args.log else None
        script = args.command[0] if len(args.command) == 1 else shlex.join(args.command)
        return cmd_command_run(Path(args.root), args.change, args.level, record, script, log)


    PYEOF
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    a = s.index("def _claude(\n    argv: list[str], cwd: Path\n)")
    b = s.index("def holds(role: str, reply: str, task: str | None = None) -> bool:")
    s = s[:a] + Path("/tmp/p363/new_block.py").read_text() + s[b:]
    p.write_text(s)
    EOF
    grep -n "command-hook\|hook_answer\|command_call\|NO_COMMAND_SLOTS\|SESSION_RE\|HOOK_INPUT_MAX\|BASH_DEFAULT_TIMEOUT\b\|shell_call_ids\|command_settings" plugins/factory/scripts/factory.py
Exit: 1
Output:

### Call 12

Command:
    grep -n "^def child_env" -A12 plugins/factory/scripts/factory.py | head -14
Exit: 0
Output:
    5670:def child_env(cpus: int | None = None) -> dict[str, str]:
    5671-    """The environment for every host command and agent session the factory starts (293): the
    5672-    check and the build, the worktree setup, the UI server, the screenshot command and `claude`.
    5673-    This one without the loops' markers (`AUTOPILOT_RUN_ENV`, `landing.TRAIN_RUN_ENV`), even when
    5674-    they are set here, so no host command or agent, nor anything it runs, is ever one of a loop's
    5675-    own children (216 R2), nor `MACHINE_HELD`, an agent's own hint (355 R7); with `cpus`,
    5676-    `SDLC_CPUS` set to it over any value already set (237 R3, 355 R11), and without, `SDLC_CPUS`
    5677-    as this process has it. `take_markers()` still guards what
    5678-    this doesn't reach: git and its hooks, which get `git_env()` (333), and `sdlc.py`. Never
    5679-    `ROUND_ENV` either, which only `_run_check()` sets, for a round check (321 R5). It starts
    5680-    from `host_env()`, so none of them finds the plugin's own virtual environment on `PATH`
    5681-    (332)."""
    5682-    markers = (AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV, *ROUND_ENV, MACHINE_HELD)

### Call 13

Command:
    n=$(grep -n "^# -------.*363: an agent's commands take" tests/test_machine.py | cut -d: -f1); echo $n; wc -l tests/test_machine.py
Exit: 0
Output:
    1471
        2118 tests/test_machine.py

### Call 14

Command:
    head -n 1470 tests/test_machine.py > /tmp/p363/tm_head.py && cat > /tmp/p363/tm_tail.py <<'PYEOF'
    # ---------------------------------------------------------------- 363: an agent's commands take
    # its weight, not its session. A session `factory.py agent` starts is given
    # `CLAUDE_CODE_SHELL_PREFIX`, naming a wrapper of its own that hands each script Claude Code runs
    # to `command-run`, which holds one agent slot for a Bash call's life; where that can't be relied
    # on, the session holds its weight for its whole life, as before.

    STREAM = ROOT / "tests" / "fixtures" / "stream-bash-calls.jsonl"


    def _pool(tmp_path: Path, monkeypatch, slots: int = 4, mode: str | None = None) -> Path:
        """A change on a host whose base branch sets `[machine] slots` (and `mode`, when given), with
        a `runs/` folder."""
        root = _change(tmp_path)
        top = f'mode = "{mode}"\n\n' if mode else ""
        _on_main(root, f"{top}[machine]\nslots = {slots}\n")
        (root / ".sdlc" / "work" / NAME / "runs").mkdir()
        monkeypatch.setattr(factory, "policy_doc", lambda root: ".sdlc/SDLC.md")
        return root


    def _hold_slots(stack: ExitStack, root: Path, ks) -> list[int]:
        """Lock slots `ks` from this process, as steps elsewhere would; their descriptors."""
        fds = []
        for k in ks:
            fd = os.open(_common(root) / factory.SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT)
            stack.callback(os.close, fd)
            assert factory._try_lock(fd)
            fds.append(fd)
        return fds


    def _tool(command: str, cwd_file: str = "/dev/null") -> str:
        """`command` as Claude Code's Bash tool hands it to the shell prefix: `eval`'d, the shell's
        directory written after it."""
        return f"eval {shlex.quote(command)} < /dev/null && pwd -P >| {cwd_file}"


    def _command_run(root: Path, command: str, record: bool = True, log: Path | None = None) -> int:
        folder = root / ".sdlc" / "work" / NAME
        return factory.cmd_command_run(
            root, NAME, "normal", folder if record else None, _tool(command), log
        )


    # ---------------------------------------------------------------- R5: command-run holds a slot


    def test_a_command_holds_its_slot_while_it_runs(tmp_path, monkeypatch) -> None:
        """R5: while a Bash call's script runs, a hold for the change with step `command`, kind
        `agent`, weight 1 is in the pool, and the call is noted in the session's log; once it ends,
        no hold."""
        root = _pool(tmp_path, monkeypatch)
        seen, log = tmp_path / "seen.json", tmp_path / "log.txt"
        glob = shlex.quote(str(_common(root))) + "/" + factory.HOLD_GLOB
        assert _command_run(root, f"cat {glob} > {shlex.quote(str(seen))}", log=log) == 0
        held = json.loads(seen.read_text(encoding="utf-8"))
        assert (held["change"], held["kind"], held["step"], held["weight"]) == (
            NAME, "agent", "command", 1
        ), held  # fmt: skip
        assert _holds(root) == [] and len(log.read_text(encoding="utf-8").splitlines()) == 1


    @pytest.mark.parametrize("code", [0, 3])
    def test_a_command_run_passes_its_exit_through(tmp_path, monkeypatch, code) -> None:
        """R5: `command-run` exits with the command's own exit code."""
        root = _pool(tmp_path, monkeypatch)
        assert _command_run(root, f"exit {code}") == code


    def test_a_signalled_command_exits_128_and_the_signal(tmp_path, monkeypatch) -> None:
        """R5: a command killed by a signal exits `128 + n`, as a shell reports it."""
        root = _pool(tmp_path, monkeypatch)
        assert _command_run(root, "kill -TERM $$") == 128 + 15


    def test_a_command_is_told_its_share(tmp_path, monkeypatch) -> None:
        """R5: the command's `SDLC_CPUS` is an agent's share, over any value set, and
        `SDLC_MACHINE_HELD` its weight, so a `check` it runs counts it."""
        root = _pool(tmp_path, monkeypatch, 6)
        monkeypatch.setattr(factory, "usable_cores", lambda: 18)
        monkeypatch.setenv("SDLC_CPUS", "77")
        out = tmp_path / "env.txt"
        told = f'printf "%s %s" "$SDLC_CPUS" "$SDLC_MACHINE_HELD" > {shlex.quote(str(out))}'
        assert _command_run(root, told) == 0
        assert out.read_text(encoding="utf-8") == "3 1"


    def test_a_command_runs_where_it_is_started(tmp_path, monkeypatch) -> None:
        """R5: the script runs in `command-run`'s own working directory, the one Claude Code's shell
        is in, not the change's root."""
        root = _pool(tmp_path, monkeypatch)
        elsewhere = tmp_path / "elsewhere"
        elsewhere.mkdir()
        monkeypatch.chdir(elsewhere)
        assert _command_run(root, "pwd > where.txt") == 0
        assert (elsewhere / "where.txt").read_text(encoding="utf-8").strip() == str(
            elsewhere.resolve()
        )


    def test_a_commands_use_is_recorded_as_a_command(tmp_path, monkeypatch) -> None:
        """R5: a command with a change folder adds its use row, step `command`, kind `agent`."""
        root = _pool(tmp_path, monkeypatch)
        assert _command_run(root, "true") == 0
        use = root / ".sdlc" / "work" / NAME / factory.MACHINE_USE
        rows = [json.loads(line) for line in use.read_text(encoding="utf-8").splitlines()]
        assert [(r["step"], r["kind"], r["weight"]) for r in rows] == [("command", "agent", 1)]


    SHELLS = [
        ({"CLAUDE_CODE_SHELL": "/bin/zsh", "SHELL": "/bin/bash"}, "/bin/zsh"),
        ({"SHELL": "/usr/local/bin/zsh"}, "/usr/local/bin/zsh"),
        ({"SHELL": "/bin/bash"}, "/bin/bash"),
        ({"SHELL": "/usr/bin/fish"}, "bash"),
        ({"CLAUDE_CODE_SHELL": "/bin/tcsh", "SHELL": "/bin/sh"}, "bash"),
        ({}, "bash"),
    ]


    @pytest.mark.parametrize(("env", "shell"), SHELLS)
    def test_a_script_runs_in_the_bash_tools_shell(monkeypatch, env, shell) -> None:
        """R5: the script runs in the shell the Bash tool would use: `CLAUDE_CODE_SHELL`, else
        `SHELL`, each only when it is bash or zsh, else bash."""
        for name in ("CLAUDE_CODE_SHELL", "SHELL"):
            monkeypatch.delenv(name, raising=False)
        for name, value in env.items():
            monkeypatch.setenv(name, value)
        assert factory._agent_shell("x") == [shell, "-c", "x"]


    def test_a_fish_users_command_still_runs_in_bash(tmp_path, monkeypatch) -> None:
        """R5: with `SHELL` a fish, a command written for bash, with its `exit:` line, runs in bash."""
        root = _pool(tmp_path, monkeypatch)
        monkeypatch.delenv("CLAUDE_CODE_SHELL", raising=False)
        monkeypatch.setenv("SHELL", "/usr/bin/fish")
        out = tmp_path / "out.txt"
        command = f'test -n "$BASH_VERSION"; echo "exit: $?" > {shlex.quote(str(out))}'
        assert _command_run(root, command) == 0
        assert out.read_text(encoding="utf-8") == "exit: 0\n"


    def test_a_script_that_is_no_bash_call_runs_unheld(tmp_path, monkeypatch) -> None:
        """R5: a script the prefix hands over that isn't the Bash tool's (a host's hook, an MCP
        server) runs as it would, holding nothing and noting nothing, its exit passed through."""
        root = _pool(tmp_path, monkeypatch)
        folder = root / ".sdlc" / "work" / NAME
        seen, log = tmp_path / "seen.txt", tmp_path / "log.txt"
        glob = shlex.quote(str(_common(root))) + "/" + factory.HOLD_GLOB
        hook = f"ls {glob} > {shlex.quote(str(seen))} 2>/dev/null; exit 4"
        assert factory.cmd_command_run(root, NAME, "normal", folder, hook, log) == 4
        assert seen.read_text(encoding="utf-8") == "" and not log.exists()
        assert not (folder / factory.MACHINE_USE).exists()


    # ---------------------------------------------------------------- R6, R7: its output, its wait


    def test_a_held_command_prints_what_the_bare_command_prints(tmp_path, capfd, monkeypatch) -> None:
        """R6: a command that waited for its slot prints exactly what it prints run bare: nothing of
        the wait on stdout or stderr."""
        root = _pool(tmp_path, monkeypatch)
        command = "echo out; echo err >&2; printf 'no newline'"
        subprocess.run(["bash", "-c", _tool(command)], check=True)
        bare = capfd.readouterr()
        with ExitStack() as stack:
            # A pool of 4: the gate weighs 3, the agents' room is slots 2 and 3; both held, then let
            # go while the command waits.
            fds = _hold_slots(stack, root, [2, 3])
            timer = threading.Timer(0.6, lambda: [factory._unlock(fd) for fd in fds])
            timer.start()
            stack.callback(timer.cancel)
            assert _command_run(root, command) == 0
        held = capfd.readouterr()
        assert (held.out, held.err) == (bare.out, bare.err)
        rows = (root / ".sdlc" / "work" / NAME / factory.MACHINE_WAITS).read_text(encoding="utf-8")
        assert json.loads(rows.splitlines()[-1])["step"] == "command", "it waited"


    def test_a_command_past_its_wait_never_runs(tmp_path, capfd, monkeypatch) -> None:
        """R7: with the agents' room full past `COMMAND_WAIT`, the command never runs: `command-run`
        exits `COMMAND_BUSY_EXIT` with one line on stderr naming the machine's slots; the call is
        still noted, since it went through the prefix."""
        root = _pool(tmp_path, monkeypatch)
        monkeypatch.setattr(factory, "COMMAND_WAIT", 0.3)
        made, log = tmp_path / "made", tmp_path / "log.txt"
        with ExitStack() as stack:
            _hold_slots(stack, root, [2, 3])
            code = _command_run(root, f"touch {shlex.quote(str(made))}", log=log)
        assert code == factory.COMMAND_BUSY_EXIT and not made.exists()
        err = capfd.readouterr().err.strip().splitlines()
        assert len(err) == 1 and "the machine's slots" in err[0], err
        assert len(log.read_text(encoding="utf-8").splitlines()) == 1


    def test_a_command_past_a_memory_wait_says_memory(tmp_path, capfd, monkeypatch) -> None:
        """R7: a command whose slot was free but the machine short of memory names the memory."""
        root = _pool(tmp_path, monkeypatch)
        monkeypatch.setattr(factory, "COMMAND_WAIT", 0.3)
        monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
        monkeypatch.setattr(factory, "_short_of_memory", lambda: True)
        assert _command_run(root, "true") == factory.COMMAND_BUSY_EXIT
        err = capfd.readouterr().err.strip().splitlines()
        assert len(err) == 1 and "memory" in err[0], err


    def test_a_command_with_no_pool_runs_unlimited(tmp_path, monkeypatch) -> None:
        """R5: outside a git repo there is no pool, and the command runs as it would bare."""
        root = _pool(tmp_path, monkeypatch)
        monkeypatch.setattr(factory, "_slot_dir", lambda root: None)
        assert _command_run(root, "exit 4") == 4


    # ---------------------------------------------------------------- R9: a check inside a command


    def test_a_check_inside_a_held_command_counts_its_hold(tmp_path, capfd, monkeypatch) -> None:
        """R9: a `factory.py check` run as a held command waits only for the gate's weight less the
        command's 1, with the strict plan: with the agents' room full (the command's own slot and
        another agent's), it starts at once."""
        root = _pool(tmp_path, monkeypatch)
        _gate_config(root, "echo checked")
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        real = factory.subprocess.run
        ran = []

        def run(argv, *a, **k):
            if list(argv[:2]) != list(factory._agent_shell("x")[:2]) or "CHECK" not in argv[-1]:
                return real(argv, *a, **k)
            # The agent's command, `factory.py check 008`, run here with the env it was given.
            env = k["env"]
            with pytest.MonkeyPatch.context() as m:
                m.setenv(factory.MACHINE_HELD, env[factory.MACHINE_HELD])
                ran.append(factory.cmd_check(root, "008"))
            return subprocess.CompletedProcess(argv, ran[-1])

        monkeypatch.setattr(factory.subprocess, "run", run)
        machine = factory.machine_of(4)
        with factory.machine_slots(root, machine, "001-agent", "agent"):
            assert _command_run(root, "CHECK") == 0
        assert ran == [0] and "checked" in capfd.readouterr().out


    # ---------------------------------------------------------------- R1, R2, R3: the switch

    NEW = factory.COMMAND_SLOTS_FROM


    @pytest.fixture
    def slots_on(tmp_path, monkeypatch):
        """Per-command holds as the person's trial gets them: the trial switch on, no prefix of the
        host's, no settings file with a Bash rule (a user's of its own, no managed one), and a
        supported `claude`'s version a stand-in, so no test runs `claude --version`."""
        monkeypatch.setenv(factory.COMMAND_SLOTS_TRIAL, "1")
        monkeypatch.delenv(factory.SHELL_PREFIX_ENV, raising=False)
        user = tmp_path / "claude-config"
        user.mkdir()
        monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(user))
        managed = tmp_path / "managed"
        managed.mkdir()
        monkeypatch.setattr(factory, "MANAGED_SETTINGS", {"darwin": managed, "linux": managed})
        monkeypatch.setattr(factory, "_claude_version", lambda: NEW)
        monkeypatch.setattr(factory, "_windows", lambda: False)
        return {"user": user, "managed": managed}


    def _seen_in_session(root: Path, monkeypatch) -> list[dict]:
        """Stand in for `_claude()`, noting what the session would see: its hold, and the holds."""
        seen: list[dict] = []

        def session(argv, cwd):
            seen.append({"weight": factory.AGENT_HOLD["weight"],
                         "commands": factory.AGENT_HOLD.get("commands"), "holds": _holds(root)})
            return 0, [BUILT], None, None  # fmt: skip

        monkeypatch.setattr(factory, "_claude", session)
        return seen


    def _settings(path: Path, permissions: dict) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"permissions": permissions}), encoding="utf-8")


    FALLBACKS = [
        "no trial", "no pool", "windows", "a host's prefix", "mode acceptEdits", "a user's Bash rule",
        "a project's Bash rule", "a managed Bash rule", "no version", "an old version", "turned off",
    ]  # fmt: skip


    @pytest.mark.parametrize("why", FALLBACKS)
    def test_command_slots_fall_back_to_the_whole_session_hold(
        tmp_path, capsys, monkeypatch, slots_on, why
    ) -> None:
        """R1, D6, D7: without the person's trial switch; with no pool, on Windows, or with a
        `CLAUDE_CODE_SHELL_PREFIX` of the host's; with a `mode` neither `bypassPermissions` nor
        `auto`, or a Bash rule in any settings file the session reads; with a `claude` whose version
        won't read or is older than `COMMAND_SLOTS_FROM`, or one `COMMAND_SLOTS_OFF` names: the
        session holds its weight for its whole life, as before."""
        root = _pool(tmp_path, monkeypatch, mode="acceptEdits" if why.startswith("mode") else None)
        if why == "no trial":
            monkeypatch.delenv(factory.COMMAND_SLOTS_TRIAL)
        elif why == "no pool":
            monkeypatch.setattr(factory, "_slot_dir", lambda root: None)
        elif why == "windows":
            monkeypatch.setattr(factory, "_windows", lambda: True)
        elif why == "a host's prefix":
            monkeypatch.setenv(factory.SHELL_PREFIX_ENV, "/usr/local/bin/audit-log")
        elif why == "a user's Bash rule":
            _settings(slots_on["user"] / "settings.json", {"allow": ["Bash(ls:*)"]})
        elif why == "a project's Bash rule":
            _settings(root / ".claude" / "settings.local.json", {"deny": ["Bash(git push:*)"]})
        elif why == "a managed Bash rule":
            _settings(slots_on["managed"] / "managed-settings.d" / "10-x.json", {"ask": ["Bash"]})
        elif why == "no version":
            monkeypatch.setattr(factory, "_claude_version", lambda: None)
        elif why == "an old version":
            monkeypatch.setattr(factory, "_claude_version", lambda: (*NEW[:-1], NEW[-1] - 1))
        elif why == "turned off":
            off = {"version": factory._version_text(NEW), "missed": 1, "at": "2026-12-13T00:00:00Z"}
            (_common(root) / factory.COMMAND_SLOTS_OFF).write_text(json.dumps(off), encoding="utf-8")
        seen = _seen_in_session(root, monkeypatch)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0, out
        [s] = seen
        assert s["weight"] == factory.step_weight("agent", 4, 1) and s["commands"] is None
        if why != "no pool":
            assert [(h["change"], h["step"], h["weight"]) for h in s["holds"]] == [(NAME, "agent", 1)]


    @pytest.mark.parametrize("mode", ["auto", "bypassPermissions"])
    def test_command_slots_are_on_at_their_version_and_modes(
        tmp_path, capsys, monkeypatch, slots_on, mode
    ) -> None:
        """R1, D6: at exactly `COMMAND_SLOTS_FROM`, in either mode that can't bypass or newly refuse a
        rule, with settings holding rules for other tools alone, per-command holds are on."""
        root = _pool(tmp_path, monkeypatch, mode=mode)
        _settings(slots_on["user"] / "settings.json", {"allow": ["Read(*)", "WebFetch"]})
        seen = _seen_in_session(root, monkeypatch)
        _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert seen[0]["commands"] is not None and seen[0]["weight"] == 0


    @pytest.mark.parametrize(
        ("text", "named"),
        [('{"permissions": {"allow": ["Bash(npm test)"]}}', True),
         ('{"permissions": {"deny": [" Bash "]}}', True),
         ('{"permissions": {"allow": ["Read", "Bashful(x)"]}}', False),
         ('{"permissions": {"allow": [7]}}', True), ('{"permissions": []}', True),
         ('{"model": "x"}', False), ("[]", True), ("{not json", True)],
    )  # fmt: skip
    def test_a_settings_file_is_read_for_bash_rules(tmp_path, monkeypatch, slots_on, text, named):
        """D6: a settings file holding a Bash rule in `allow`, `deny` or `ask` is named; one whose
        rules can't be known (not a JSON object, rules of another shape) is named too."""
        _settings(slots_on["user"] / "settings.json", {})
        (slots_on["user"] / "settings.json").write_text(text, encoding="utf-8")
        assert bool(factory.bash_rules(tmp_path)) is named


    def test_a_marker_for_another_version_leaves_command_slots_on(
        tmp_path, capsys, monkeypatch, slots_on
    ) -> None:
        """R1: `COMMAND_SLOTS_OFF` naming another `claude` version turns nothing off."""
        root = _pool(tmp_path, monkeypatch)
        off = {"version": "2.1.330", "missed": 2, "at": "2026-12-13T00:00:00Z"}
        (_common(root) / factory.COMMAND_SLOTS_OFF).write_text(json.dumps(off), encoding="utf-8")
        seen = _seen_in_session(root, monkeypatch)
        _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert seen[0]["commands"] is not None and seen[0]["weight"] == 0


    @pytest.mark.parametrize(
        ("text", "version"),
        [("2.1.346 (Claude Code)\n", (2, 1, 346)), ("10.0\n", (10, 0)), ("", None),
         ("Claude Code\n", None), ("v2.1\n", None)],
    )  # fmt: skip
    def test_the_claude_version_is_read_as_dotted_numbers(monkeypatch, text, version) -> None:
        """R1: `claude --version`'s first dotted number, None for anything else or a failed run."""

        def ran(argv, **k):
            return subprocess.CompletedProcess(argv, 0, text, "")

        monkeypatch.setattr(factory.subprocess, "run", ran)
        assert factory._claude_version() == version

        def fails(argv, **k):
            raise OSError("no claude")

        monkeypatch.setattr(factory.subprocess, "run", fails)
        assert factory._claude_version() is None


    def test_a_session_with_command_slots_waits_for_nothing(
        tmp_path, capsys, monkeypatch, slots_on
    ) -> None:
        """R2: with per-command holds on and every slot held, the session starts at once, holding
        nothing: no hold file while it runs, and no wait or problem."""
        root = _pool(tmp_path, monkeypatch)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        seen = _seen_in_session(root, monkeypatch)
        with ExitStack() as stack:
            _hold_slots(stack, root, range(4))
            code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0 and "problem" not in out, out
        [s] = seen
        assert s["weight"] == 0 and s["holds"] == [] and s["commands"]["change"] == NAME
        assert not (root / ".sdlc" / "work" / NAME / factory.MACHINE_WAITS).exists()


    def _real_session(monkeypatch, stdout: str = "", during=None) -> list[dict]:
        """Stand in for the `claude` the real `_claude()` runs: each call's argv and env noted, and
        `during(env)` run while it runs."""
        calls: list[dict] = []
        real = factory.subprocess.run

        def run(argv, *a, **k):
            if argv[0] != "claude":
                return real(argv, *a, **k)
            calls.append({"argv": list(argv), "env": k.get("env")})
            if during:
                calls[-1]["during"] = during(k.get("env"))
            return subprocess.CompletedProcess(argv, 0, stdout, "")

        monkeypatch.setattr(factory.subprocess, "run", run)
        return calls


    @pytest.mark.parametrize("level", ["normal", "land"])
    def test_a_session_is_given_its_command_wrapper_as_its_shell_prefix(
        tmp_path, monkeypatch, slots_on, level
    ) -> None:
        """R3, D7: the session's argv is left as it was; its env names a wrapper of its own in the git
        common dir as `CLAUDE_CODE_SHELL_PREFIX`, an executable that runs this very script's
        `command-run` for the change, its level, its folder and a log of its own; the session holds
        nothing, so its env has no `SDLC_MACHINE_HELD`. Wrapper and log are gone once it ends."""
        root = _pool(tmp_path, monkeypatch)
        folder = root / ".sdlc" / "work" / NAME

        def during(env):
            prefix = Path(env[factory.SHELL_PREFIX_ENV])
            return prefix, prefix.read_text(encoding="utf-8"), os.access(prefix, os.X_OK)

        calls = _real_session(monkeypatch, during=during)
        machine = factory.load_config(root)[0]["machine"]
        argv = ["claude", "-p", "x", "--session-id", "s-9"]
        with factory.agent_hold(root, machine, NAME, "agent", level, record=folder):
            factory._claude(list(argv), root)
        [call] = calls
        assert call["argv"] == argv and factory.MACHINE_HELD not in call["env"]
        prefix, text, executable = call["during"]
        assert prefix.parent == _common(root) and executable
        assert factory.COMMAND_PREFIX_RE.match(prefix.name)
        first, line = text.splitlines()
        assert first == "#!/bin/sh"
        words = shlex.split(line)
        assert words[0] == "exec" and words[-2:] == ["--", "$@"]
        assert words[3:7] == ["--quiet", "--script", str(factory.FACTORY_SCRIPT), "command-run"]
        named = dict(zip(words[7:-2:2], words[8:-2:2], strict=True))
        assert named["--root"] == str(root) and named["--change"] == NAME
        assert named["--level"] == level and named["--record"] == str(folder)
        assert Path(named["--log"]).parent == _common(root)
        assert not prefix.exists() and not Path(named["--log"]).exists()


    def test_a_sessions_wrapper_runs_a_bash_call_through_the_real_script(
        tmp_path, monkeypatch, slots_on
    ) -> None:
        """R3, R5: the wrapper a session is given, run as Claude Code runs a prefix (one path, the
        Bash tool's script its one argument), runs the real `factory.py command-run`: the command's
        output and exit come through, it held its slot while it ran, and its log has the call."""
        root = _pool(tmp_path, monkeypatch)
        glob = shlex.quote(str(_common(root))) + "/" + factory.HOLD_GLOB
        script = _tool(f"cat {glob}; echo done; exit 5")
        env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}

        def during(session_env):
            prefix = Path(session_env[factory.SHELL_PREFIX_ENV])
            done = subprocess.run(
                ["bash", "-c", f"{shlex.quote(str(prefix))} {shlex.quote(script)}"],
                cwd=root, capture_output=True, encoding="utf-8", timeout=120, env=env,
            )  # fmt: skip
            logs = list(_common(root).glob("sdlc-factory-command-log-*"))
            return done, [p.read_text(encoding="utf-8") for p in logs]

        calls = _real_session(monkeypatch, during=during)
        with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
            factory._claude(["claude", "-p", "x"], root)
        done, logs = calls[0]["during"]
        assert done.returncode == 5, done.stderr
        hold, _, rest = done.stdout.partition("}")
        assert json.loads(hold + "}")["step"] == "command" and rest.strip() == "done"
        assert [len(t.splitlines()) for t in logs] == [1]


    def test_a_fallback_session_has_no_prefix(tmp_path, monkeypatch) -> None:
        """R3: under the fallback (here, no trial) the env names no prefix, and the session is told
        the weight it holds."""
        root = _pool(tmp_path, monkeypatch)
        calls = _real_session(monkeypatch)
        machine = factory.load_config(root)[0]["machine"]
        with factory.agent_hold(root, machine, NAME):
            factory._claude(["claude", "-p", "x", "--session-id", "s-9"], root)
        [call] = calls
        assert factory.SHELL_PREFIX_ENV not in call["env"]
        assert call["env"][factory.MACHINE_HELD] == "1"


    @pytest.mark.parametrize(
        ("host", "told"),
        [({}, ("420000", "900000")),
         ({"BASH_DEFAULT_TIMEOUT_MS": "60000", "BASH_MAX_TIMEOUT_MS": "3600000"},
          ("360000", "3900000")),
         ({"BASH_DEFAULT_TIMEOUT_MS": "x"}, ("420000", "900000"))],
    )  # fmt: skip
    def test_a_sessions_bash_timeouts_make_room_for_the_wait(
        tmp_path, monkeypatch, slots_on, host, told
    ) -> None:
        """R7: a per-command session's Bash timeouts are the host's own (or the tool's defaults) plus
        `COMMAND_WAIT`, so a command that waits for its slot never has less time to run than it had."""
        root = _pool(tmp_path, monkeypatch)
        for name, value in host.items():
            monkeypatch.setenv(name, value)
        calls = _real_session(monkeypatch)
        with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
            factory._claude(["claude", "-p", "x"], root)
        env = calls[0]["env"]
        assert (env["BASH_DEFAULT_TIMEOUT_MS"], env["BASH_MAX_TIMEOUT_MS"]) == told


    def test_only_a_sessions_own_prefix_is_kept_from_what_it_runs(monkeypatch, tmp_path) -> None:
        """R3: `child_env()` takes a session's own wrapper out of every child's environment, so a
        command's own `claude` isn't charged to the session; a host's own prefix stays."""
        own = tmp_path / factory.COMMAND_PREFIX.format("ab12")
        monkeypatch.setenv(factory.SHELL_PREFIX_ENV, str(own))
        assert factory.SHELL_PREFIX_ENV not in factory.child_env()
        monkeypatch.setenv(factory.SHELL_PREFIX_ENV, "/usr/local/bin/audit-log")
        assert factory.child_env()[factory.SHELL_PREFIX_ENV] == "/usr/local/bin/audit-log"


    # ---------------------------------------------------------------- R8: a gate and a session


    def test_a_gate_never_waits_behind_a_thinking_session(
        tmp_path, capsys, monkeypatch, slots_on
    ) -> None:
        """R8: a pool of 4, the gate weighing 3 and the agents' room slots 2 and 3, slot 3 held by
        another agent. A gate started while a per-command session thinks takes its slots at once,
        where under the whole-session hold it would wait behind the session's slot 2."""
        root = _pool(tmp_path, monkeypatch)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        machine = factory.machine_of(4)
        gates = []

        def session(argv, cwd):
            try:
                with factory.machine_slots(root, machine, "009-other", "gate") as (_, waited):
                    gates.append(waited)
            except factory.SlotWaitExpired:
                gates.append("waited past its wait")
            return 0, [BUILT], None, None

        monkeypatch.setattr(factory, "_claude", session)
        with ExitStack() as stack:
            _hold_slots(stack, root, [3])
            _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
            assert gates == [0.0]
            monkeypatch.delenv(factory.COMMAND_SLOTS_TRIAL)
            with factory.agent_hold(root, machine, NAME):
                session(["claude"], root)
            assert gates == [0.0, "waited past its wait"], "the fallback's session held slot 2"


    # ---------------------------------------------------------------- R10: a UI reviewer's shots


    def _ui_change(tmp_path: Path, monkeypatch) -> Path:
        root = _change(tmp_path)
        _on_main(root, f"[machine]\nslots = 4\n\n{UI}")
        monkeypatch.setattr(factory, "policy_doc", lambda root: ".sdlc/SDLC.md")
        _touch(root, "web/page.html")
        _build_report(root, 1)
        return root


    def test_a_ui_reviews_hold_covers_only_its_screenshots(
        tmp_path, capsys, monkeypatch, slots_on
    ) -> None:
        """R10: with per-command holds, a UI reviewer holds 2 slots, step `shots`, around its
        screenshots alone, and none once `claude` starts."""
        root = _ui_change(tmp_path, monkeypatch)
        shot, ran = [], []

        def shots(root_, folder, label, ui, role):
            shot.append([(h["step"], h["weight"]) for h in _holds(root)])
            return [], {"problem": None}

        def session(argv, cwd):
            ran.append((factory.AGENT_HOLD["weight"], _holds(root)))
            return 0, ["VERDICT: PASS\n"], None, None

        monkeypatch.setattr(factory, "shots", shots)
        monkeypatch.setattr(factory, "_claude", session)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "ui", None)
        assert code == 0, out
        assert shot == [[("shots", 2)]] and ran == [(0, [])]


    def test_a_ui_reviews_screenshots_wait_for_their_two_slots(
        tmp_path, capsys, monkeypatch, slots_on
    ) -> None:
        """R10: with one slot of the agents' room held, the screenshots' 2 slots never come free:
        past the wait, the review reports the machine's slots and shoots nothing."""
        root = _ui_change(tmp_path, monkeypatch)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        shot = []
        monkeypatch.setattr(factory, "shots", lambda *a: shot.append(1) or ([], {"problem": None}))
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["VERDICT: PASS\n"], None, None))
        with factory.machine_slots(root, factory.machine_of(4), "001-agent", "agent"):
            code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "ui", None)
        assert code == 1 and "the machine's slots" in out["problem"] and not shot, out


    # ---------------------------------------------------------------- R11: the audit


    def _event(kind: str, block: dict, parent: str | None = None) -> str:
        role = "assistant" if kind == "assistant" else "user"
        return json.dumps({"type": kind, "parent_tool_use_id": parent,
                           "message": {"role": role, "content": [block]}})  # fmt: skip


    def _call(ident: str, name: str = "Bash", parent: str | None = None) -> str:
        use = {"type": "tool_use", "id": ident, "name": name, "input": {"command": "x"}}
        return _event("assistant", use, parent)


    def _result(ident: str, text: str, error: bool, parent: str | None = None) -> str:
        block = {"type": "tool_result", "tool_use_id": ident, "content": text, "is_error": error}
        return _event("user", block, parent)


    def test_the_audit_counts_the_shell_calls_that_ran() -> None:
        """R11: a call with no error, or an error reporting an exit, ran; one refused before it ran,
        with no result, or of another tool, didn't; a sub-agent's counts. No stream is None."""
        stream = "\n".join([
            _call("a"), _result("a", "ok", False),
            _call("b"), _result("b", "Exit code 2\nfailed", True),
            _call("c"), _result("c", "Permission to use Bash with command x has been denied.", True),
            _call("d"),
            _call("e", "Read"), _result("e", "text", False),
            _call("f", parent="t"), _result("f", "ok", False, parent="t"),
        ])  # fmt: skip
        assert factory.ran_shell_calls(stream) == 3
        assert factory.ran_shell_calls("not a stream\n") is None
        fixture = STREAM.read_text(encoding="utf-8")
        assert factory.ran_shell_calls(fixture) > len(
            [c for c in factory.evidence.session_calls(fixture) if c["exit"] is not None]
        ), "the fixture's sub-agent calls count"


    def _audited(root: Path, capsys, monkeypatch, short: int) -> dict:
        """Run a build whose session streams the fixture, its wrapper having noted every call that ran
        but `short` of them; `cmd_agent`'s output."""
        stream = STREAM.read_text(encoding="utf-8")
        ran = factory.ran_shell_calls(stream)

        def during(env):
            text = Path(env[factory.SHELL_PREFIX_ENV]).read_text(encoding="utf-8")
            log = Path(dict(zip(*[iter(shlex.split(text.splitlines()[1]))] * 2))["--log"])
            log.write_text("x\n" * (ran - short), encoding="utf-8")

        _real_session(monkeypatch, stream, during)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0 and "problem" not in out, out
        left = [p.name for p in _common(root).glob("sdlc-factory-command-*")]
        assert left == [], f"the log or wrapper stays: {left}"
        return out


    def test_an_unheld_command_turns_command_slots_off(
        tmp_path, capsys, monkeypatch, slots_on
    ) -> None:
        """R11: a session one of whose calls that ran never went through its wrapper writes
        `COMMAND_SLOTS_OFF` with the version and how many were missed, and says so in a `note`,
        never a problem; the reply is filed as usual, and the next session falls back (R1)."""
        root = _pool(tmp_path, monkeypatch)
        out = _audited(root, capsys, monkeypatch, 1)
        assert "per-command holds are off" in out["note"] and out["to"], out
        off = json.loads((_common(root) / factory.COMMAND_SLOTS_OFF).read_text(encoding="utf-8"))
        assert (off["version"], off["missed"]) == (factory._version_text(NEW), 1)
        assert factory.command_slots(root, NAME, "normal", None) is None


    def test_a_session_whose_commands_were_all_held_leaves_no_marker(
        tmp_path, capsys, monkeypatch, slots_on
    ) -> None:
        """R11: every call that ran noted: no marker, no note, the log and wrapper removed."""
        root = _pool(tmp_path, monkeypatch)
        out = _audited(root, capsys, monkeypatch, 0)
        assert "note" not in out
        assert not (_common(root) / factory.COMMAND_SLOTS_OFF).exists()


    def test_a_failed_session_still_removes_its_log_and_wrapper(
        tmp_path, monkeypatch, slots_on
    ) -> None:
        """R11: a session that couldn't run leaves neither its log nor its wrapper behind."""
        root = _pool(tmp_path, monkeypatch)
        real = factory.subprocess.run

        def run(argv, *a, **k):
            if argv[0] != "claude":
                return real(argv, *a, **k)
            text = Path(k["env"][factory.SHELL_PREFIX_ENV]).read_text(encoding="utf-8")
            Path(dict(zip(*[iter(shlex.split(text.splitlines()[1]))] * 2))["--log"]).write_text(
                "x\n", encoding="utf-8"
            )
            raise OSError("no claude")

        monkeypatch.setattr(factory.subprocess, "run", run)
        machine = factory.load_config(root)[0]["machine"]
        with factory.agent_hold(root, machine, NAME):
            code, *_ = factory._claude(["claude", "-p", "x"], root)
        assert code == 127
        assert list(_common(root).glob("sdlc-factory-command-*")) == []


    @pytest.mark.parametrize("which", list(ENTRIES))
    def test_sessions_outside_a_change_report_the_audits_note(tmp_path, capsys, monkeypatch, which):
        """R11: autopilot's planner and a seed's spec-writer carry the audit's note in their output,
        as `agent` does for a change."""
        root, _, _ = _entry(tmp_path, monkeypatch, which)

        def session(argv, cwd):
            factory.AGENT_HOLD["note"] = "3 of the session's 4 commands ran without taking their slot"
            return 0, [BUILT], None, None

        monkeypatch.setattr(factory, "_claude", session)
        _, out = _run(capsys, ENTRIES[which], root)
        assert out["note"].startswith("3 of the session's 4"), out
    PYEOF
    cat /tmp/p363/tm_head.py /tmp/p363/tm_tail.py > tests/test_machine.py && grep -n "^from factory_helpers" -A14 tests/test_machine.py | head -16
Exit: 0
Output:
    20:from factory_helpers import (
    21-    NAME,
    22-    ROOT,
    23-    _build_report,
    24-    _change,
    25-    _gate_config,
    26-    _on_main,
    27-    _round,
    28-    _run,
    29-    _touch,
    30-    factory,
    31-)
    32-
    33-
    34-def _load(name: str, path: Path):

### Call 15

Command:
    python3 - <<'EOF'
    from pathlib import Path
    c = Path("tests/conftest.py")
    t = c.read_text()
    a = t.index("@pytest.fixture(autouse=True)\ndef no_command_slots(")
    b = t.index("def _scripts_that_read_memory()")
    new = '''@pytest.fixture(autouse=True)
    def no_command_slots(monkeypatch) -> None:
        """A test never takes per-command holds unasked (363): they are a trial the person turns on
        with `SDLC_FACTORY_COMMAND_SLOTS=1` (the script's `COMMAND_SLOTS_TRIAL`), so a developer's own
        trial never reaches a test, nor a session's `CLAUDE_CODE_SHELL_PREFIX`; a test of
        per-command holds sets the switch itself."""
        monkeypatch.delenv("SDLC_FACTORY_COMMAND_SLOTS", raising=False)
        monkeypatch.delenv("CLAUDE_CODE_SHELL_PREFIX", raising=False)


    '''
    c.write_text(t[:a] + new + t[b:])
    EOF
    uv run --group dev ruff format tests/test_machine.py plugins/factory/scripts/factory.py tests/conftest.py && uv run --group dev ruff check tests/test_machine.py plugins/factory/scripts/factory.py tests/conftest.py && uv run --group dev pytest -q tests/test_machine.py -k "not (gate_jobs or memory_pressure)" -x 2>&1 | tail -15
Exit: 1
Output:
        --> tests/test_machine.py:2185:19
         |
    2183 |             return real(argv, *a, **k)
    2184 |         text = Path(k["env"][factory.SHELL_PREFIX_ENV]).read_text(encoding="utf-8")
    2185 |         Path(dict(zip(*[iter(shlex.split(text.splitlines()[1]))] * 2))["--log"]).write_text(
         |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    2186 |             "x\n", encoding="utf-8"
    2187 |         )
         |
    help: Add explicit value for parameter `strict=`
         |
    2184 |         text = Path(k["env"][factory.SHELL_PREFIX_ENV]).read_text(encoding="utf-8")
         -         Path(dict(zip(*[iter(shlex.split(text.splitlines()[1]))] * 2))["--log"]).write_text(
    2185 +         Path(dict(zip(*[iter(shlex.split(text.splitlines()[1]))] * 2, strict=False))["--log"]).write_text(
    2186 |             "x\n", encoding="utf-8"
         |
    note: This is an unsafe fix and may change runtime behavior

    Found 2 errors.
    2 unsafe fixes available with `--fix --unsafe-fixes`.

### Call 16

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text()
    old1 = '''        text = Path(env[factory.SHELL_PREFIX_ENV]).read_text(encoding="utf-8")
            log = Path(dict(zip(*[iter(shlex.split(text.splitlines()[1]))] * 2))["--log"])
            log.write_text("x\\n" * (ran - short), encoding="utf-8")'''
    new1 = '''        _wrapper_log(env).write_text("x\\n" * (ran - short), encoding="utf-8")'''
    assert s.count(old1) == 1
    s = s.replace(old1, new1)
    old2 = '''        text = Path(k["env"][factory.SHELL_PREFIX_ENV]).read_text(encoding="utf-8")
            Path(dict(zip(*[iter(shlex.split(text.splitlines()[1]))] * 2))["--log"]).write_text(
                "x\\n", encoding="utf-8"
            )'''
    new2 = '''        _wrapper_log(k["env"]).write_text("x\\n", encoding="utf-8")'''
    assert s.count(old2) == 1, s.count(old2)
    s = s.replace(old2, new2)
    old3 = '''def _audited(root: Path, capsys, monkeypatch, short: int) -> dict:'''
    new3 = '''def _wrapper_log(env: dict) -> Path:
        """The log the session's wrapper, named in `env`, has `command-run` write."""
        text = Path(env[factory.SHELL_PREFIX_ENV]).read_text(encoding="utf-8")
        words = shlex.split(text.splitlines()[1])
        return Path(words[words.index("--log") + 1])


    def _audited(root: Path, capsys, monkeypatch, short: int) -> dict:'''
    s = s.replace(old3, new3)
    p.write_text(s)
    EOF
    uv run --group dev ruff format tests/test_machine.py && uv run --group dev ruff check tests/test_machine.py plugins/factory/scripts/factory.py tests/conftest.py && uv run --group dev pytest -q tests/test_machine.py -x 2>&1 | tail -15
Exit: 0
Output:
    1 file left unchanged
    All checks passed!
            the built-in open() function does.
            """
            if "b" not in mode:
                encoding = io.text_encoding(encoding)
    >       return io.open(self, mode, buffering, encoding, errors, newline)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-599/test_a_script_that_is_no_bash_0/seen.txt'

    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
    ----------------------------- Captured stderr call -----------------------------
    zsh:1: no matches found: <tmp>/pytest-of-<user>/pytest-599/test_a_script_that_is_no_bash_0/repo/.git/sdlc-factory-gate-hold-*.json
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_script_that_is_no_bash_call_runs_unheld
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed, 175 passed in 105.80s (0:01:45)

### Call 17

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text()
    old = '''    glob = shlex.quote(str(_common(root))) + "/" + factory.HOLD_GLOB
        hook = f"ls {glob} > {shlex.quote(str(seen))} 2>/dev/null; exit 4"
        assert factory.cmd_command_run(root, NAME, "normal", folder, hook, log) == 4
        assert seen.read_text(encoding="utf-8") == "" and not log.exists()'''
    new = '''    hook = f"ls {shlex.quote(str(_common(root)))} > {shlex.quote(str(seen))}; exit 4"
        assert factory.cmd_command_run(root, NAME, "normal", folder, hook, log) == 4
        assert "sdlc-factory-gate-hold-" not in seen.read_text(encoding="utf-8")
        assert not log.exists()'''
    assert s.count(old) == 1
    p.write_text(s.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_machine.py 2>&1 | tail -15
Exit: 0
Output:
            _real_session(monkeypatch, stream, during)
            code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
            assert code == 0 and "problem" not in out, out
            left = [p.name for p in _common(root).glob("sdlc-factory-command-*")]
    >       assert left == [], f"the log or wrapper stays: {left}"
    E       AssertionError: the log or wrapper stays: ['sdlc-factory-command-slots-off.json']
    E       assert ['sdlc-factor...ots-off.json'] == []
    E
    E         Left contains one more item: 'sdlc-factory-command-slots-off.json'
    E         Use -v to get more diff

    tests/test_machine.py:2153: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_an_unheld_command_turns_command_slots_off
    1 failed, 225 passed in 79.75s (0:01:19)

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text()
    old = '''    left = [p.name for p in _common(root).glob("sdlc-factory-command-*")]'''
    new = '''    left = [p.name for p in _common(root).glob("sdlc-factory-command-*")
                if p.name != factory.COMMAND_SLOTS_OFF]  # fmt: skip'''
    assert s.count(old) == 1
    p.write_text(s.replace(old, new))
    EOF
    uv run --group dev ruff check tests/test_machine.py && uv run --group dev pytest -q tests/test_machine.py -k "unheld or audit or held_leaves or failed_session or outside_a_change" 2>&1 | tail -3
Exit: 0
Output:
    All checks passed!
    ...........                                                              [100%]
    11 passed, 215 deselected in 4.09s

### Call 19

Command:
    sed -n 294,345p plugins/factory/README.md; grep -n "agent session" plugins/factory/README.md | sed -n 1,40p
Exit: 0
Output:
      and the line is ordered by level first: `land` (every `gate --land`, with or without `--build`, a
      landing's `accept`, and an agent's landing task), then `urgent`, then `normal` (a build round's
      gate, a `check`, a `precheck`, an agent, a hand gate). Each step ahead claims the free slots it
      may take, up to its weight, so light steps never starve a heavy one, and one that could take none
      of them claims nothing, so no step waits behind one that couldn't start. Within a level, the
      change more open changes wait on (by `depends_on:` or a hold) goes first, then whoever has waited
      longest. A `normal` step that has waited 30 minutes counts as `urgent`, ahead of fresher `normal`
      steps however many changes wait on them, and still behind every landing's step. Nothing pre-empts
      a step already running, a step gone (its ticket's lock free) is skipped and cleared, and memory
      pressure holds the head of the line as it holds any step; a step behind the head that finds a slot
      of its own free reads memory too, and waits on memory, not on a slot, while the machine reports
    333:  wins them. A waiting step (a gate, a `check`, a `precheck` or `accept`, an agent session) leaves a
    357:  `precheck`, an `accept`, an agent session) adds a row to the change's
    369:  the largest single process's, never a sum across workers, and an agent session's row covers the
    375:  To put a change's waiting steps (its gates and agent sessions) ahead of other changes' `normal`
    718:  runs/<agent>.sessions         each agent session's id, one a line, which close's measuring reads
    795:mode = "auto"                              # the permission mode agent sessions run in, read from
    898:An agent session can't answer a tool prompt, so a command its mode doesn't allow is refused, and
    990:spent, no agent session starts at all. `--begin` keeps a digest of every file of the code the
    1094:Every host command and agent session the factory starts (the check and the build, the worktree

### Call 20

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    a = s.index("  a time by default); a `precheck` or `accept` the same; an agent one slot, taken by each command")
    b = s.index("  `docs/REFERENCE.md`, *The machine's share*.\n- **The gate queue.**")
    new = """  a time by default); a `precheck` or `accept` the same; an agent session one slot, held for its
      whole session (a UI reviewer two, its screenshots included). As a trial, which the person turns
      on by starting the factory with `SDLC_FACTORY_COMMAND_SLOTS=1` until a real run confirms it, an
      agent's slot is taken by each Bash call its session runs, not by the session (*Per-command
      slots*, below). The weights are the plugin's; no key sets one. A gate holds one of the pool's
      first `gate_jobs` slots, its turn, and takes the rest of its weight from any slot, so one gate
      more than `gate_jobs` waits, and an agent left anywhere in the pool never holds a gate back from
      the rest of it. Agents together never hold more than the pool less a gate's weight plus one, so a
      `check` an agent runs, which counts the slot its session (or, per command, the command that runs
      it) holds, always finds room. A full pool never fails a step: it waits its turn, printing
      `NNN-slug: waiting for 7 gate slots (9 of 10 in use)` (an agent names its own room first:
      `waiting for an agent slot (4 of the 4 slots agents may hold in use; 4 of 10 in the pool)`), and
      its wait is not in its time: a gate's `Seconds:` leaves it out and records it apart as `Waited:`,
      for the retrospective's gate figures, and an agent's cost row and a precheck's ready wait start
      once it holds its slots. A step waits at most `SLOT_WAIT` (an hour): past it, a build round's gate
      records no attempt and parks the change on `gate slot` (below), and a landing's gate stops the
      train; a `check` exits 1, an agent session (or a UI review's screenshots) reports a problem naming
      the machine's slots, and a `precheck` or `accept` refuses, these three recording nothing. An
      agent's command, per command, is the one exception: it prints nothing of its wait and gives up
      after 5 minutes (below). A gate run by hand (`sdlc.py gate`) takes a gate's weight from the same
      pool, waiting at most 30 minutes. Each step runs with `SDLC_CPUS`, its share of the machine: the
      usable cores times its weight over the pool, at least 1, which a check may read
      (`pytest -n "${SDLC_CPUS:-auto}"`, `make -j`, `--jobs`) or ignore, and which the agents that run
      commands are asked to keep within. A step also waits out memory pressure before it takes its
      slots, printing `NNN-slug: waiting for memory (the machine reports memory pressure)` once, on the
      same `SLOT_WAIT` clock, which `Waited:` counts: past it, a build round's gate parks on `memory`
      and a landing's stops the train naming memory. A machine with no reading never waits.
    - **Per-command slots.** With the trial on, `factory.py agent` starts each session with
      `CLAUDE_CODE_SHELL_PREFIX` naming a wrapper of its own in the git common dir
      (`sdlc-factory-command-run-<key>.sh`), so Claude Code hands every shell command the session runs
      to `factory.py command-run`. A Bash call takes the agent's slot for as long as it runs: it prints
      nothing of its wait, its output and exit pass through unchanged, and it runs in the shell the
      Bash tool uses, so a `cd` still carries to the next call. Anything else the harness runs that way
      (a host's hook, an MCP server) runs as it would, holding nothing, as the session itself holds
      nothing while it thinks. So a gate waits only behind commands that are running, never behind a
      session thinking. The prefix is applied as the command runs, so the host's permission rules still
      match the agent's own command. A command whose slot doesn't come free in 5 minutes never runs: it
      exits 75, with one line on stderr naming the machine's slots or memory, and the session's Bash
      timeouts (`BASH_DEFAULT_TIMEOUT_MS`, `BASH_MAX_TIMEOUT_MS`, the host's own or the tool's
      defaults) are raised by those 5 minutes, so a command never has less time to run. A UI reviewer
      takes its two slots around its screenshots alone. The session holds its slot whole, as before,
      wherever this can't be relied on: on Windows; where the host set a `CLAUDE_CODE_SHELL_PREFIX` of
      its own; where the base branch's `mode` is neither `bypassPermissions` nor `auto`, or any
      settings file the session reads (the user's, the project's or a managed one) holds a Bash
      permission rule; with a `claude` older than 2.1.346; or once a session's audit found a Bash call
      that ran without its slot. That audit writes `sdlc-factory-command-slots-off.json` in the git
      common dir, naming the `claude` version, and `agent` says so in a `note`. A newer `claude` tries
      again; deleting the file does too. With no pool, neither way holds anything.
    """
    s = s[:a] + new + s[b:]
    # the gate queue and the other mentions
    reps = [
     ("  wins them. A waiting step (a gate, a `check`, a `precheck` or `accept`, an agent session) leaves a\n",
      "  wins them. A waiting step (a gate, a `check`, a `precheck` or `accept`, an agent session or, per\n  command, an agent's command, a UI review's screenshots) leaves a\n"),
    ]
    for old, new2 in reps:
        assert s.count(old) == 1, old
        s = s.replace(old, new2)
    p.write_text(s)
    EOF
    grep -n "agent session" plugins/factory/README.md | sed -n 1,12p; sed -n 375,410p plugins/factory/README.md
Exit: 0
Output:
      To put a change's waiting steps (its gates and agent sessions) ahead of other changes' `normal`
      ones, run this from a terminal in the repo (its main checkout or the change's worktree), and the
      same with `--clear` added to take the mark away:

      ```bash
      uv run --quiet --script <factory>/scripts/factory.py urgent <NNN>
      ```

      `<factory>` is this plugin's folder. With the marketplace registered from a clone, it is the
      `Read from:` path on the `sdlc-factory` row of `claude plugin list` (`plugins/factory` in the
      clone). Installed from GitHub, it is `~/.claude/plugins/cache/sdlc/sdlc-factory/<version>/`. The
      mark is kept in the git common dir, never in a tree. It is the
      person's alone, and it is refused under autopilot.
    - **Parked on a host resource, with a deadline.** A host whose check needs something one change
      at a time may use (a shared deployment, a database object) can say so: set `[park] exit` on the
      base branch, and have the check exit with that code, printing any of `SDLC-BUSY-RESOURCE:`,
      `SDLC-BUSY-HOLDER:` and `SDLC-BUSY-UNTIL:` (a UTC time, `YYYY-MM-DDTHH:MM:SSZ`, or whole
      minutes). The gate then records no attempt and **parks** the change in `runs/parked.md` until
      a retry, with a deadline `[park] deadline` minutes after the first busy answer. `verdicts` names
      `parked` until the retry, `gate` from it, and a `stop` whose way is `parked` from the deadline,

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    reps = [
     ("  `precheck`, an `accept`, an agent session) adds a row to the change's\n",
      "  `precheck`, an `accept`, an agent session or, per command, an agent's command, a UI review's\n  screenshots) adds a row to the change's\n"),
     ("  the largest single process's, never a sum across workers, and an agent session's row covers the\n  commands it ran.",
      "  the largest single process's, never a sum across workers, and an agent session's row covers the\n  commands it ran. Per command, each Bash call adds a `command` row and a UI review's screenshots a\n  `shots` row, and the session's own `agent` row records weight 0, with the weight its commands\n  take as the weight its caller held; its CPU still includes its commands', which their rows count\n  again."),
     ("  To put a change's waiting steps (its gates and agent sessions) ahead of other changes' `normal`\n",
      "  To put a change's waiting steps (its gates and agent sessions, or per command its agents'\n  commands) ahead of other changes' `normal`\n"),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "less what the agent\|for the check, the build and .claude. alone\|SDLC_MACHINE_HELD" plugins/factory/README.md
Exit: 0
Output:
    1117:`child_env()`: this one without the loops' markers or an agent's `SDLC_MACHINE_HELD`, and with
    1118:`SDLC_CPUS` for the check, the build and `claude` alone. It starts from `host_env()`, which leaves out the plugin's own virtual

### Call 22

Command:
    sed -n 1110,1122p plugins/factory/README.md; grep -n "gate's weight in the machine's pool" plugins/factory/README.md; n=$(grep -n "gate's weight in the machine's pool" plugins/factory/README.md | head -1 | cut -d: -f1); sed -n "$((n-2)),$((n+3))p" plugins/factory/README.md
Exit: 0
Output:
    What a build waits on (`depends_on:` and the open changes that touch what it names, with each
    overlap's measure) and the hold (`runs/held.md`, `hold`, `hold --release` and `hold --wait`) live
    in `scripts/holding.py`, loaded and bound the same way. Its docstring is the hold's rules: change
    a rule there, not here.

    Every host command and agent session the factory starts (the check and the build, the worktree
    setup, the UI server, the screenshot command, and `claude`) gets its environment from one helper,
    `child_env()`: this one without the loops' markers or an agent's `SDLC_MACHINE_HELD`, and with
    `SDLC_CPUS` for the check, the build and `claude` alone. It starts from `host_env()`, which leaves out the plugin's own virtual
    environment (its `VIRTUAL_ENV` and its `PATH` entries), so a bare `python` in a host's command is
    the person's; each gate attempt's `Python:` line names the one its `PATH` finds first.

    The landing's own code (`land`, `land-check`, `train`, `resolve` and `land-verdicts`, the one place
    425:  check` in the change's worktree, holding a gate's weight in the machine's pool less what the
      the reviewers read the gate's record rather than run the suite again. A full run an agent still
      wants goes through `factory.py check NNN`, which its prompt names: the base branch's `[commands]
      check` in the change's worktree, holding a gate's weight in the machine's pool less what the
      agent's own session holds, its output and exit the command's. It records nothing, so it never
      stands in for the gate.
    - **Weighed before reworked.** After each round with a `CHANGES` verdict, the `arbiter` weighs

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    reps = [
     ("  check` in the change's worktree, holding a gate's weight in the machine's pool less what the\n  agent's own session holds, its output",
      "  check` in the change's worktree, holding a gate's weight in the machine's pool less what the\n  agent's own session (or, per command, the command that runs it) holds, its output"),
     ("`SDLC_CPUS` for the check, the build and `claude` alone. It starts",
      "`SDLC_CPUS` for the check, the build and `claude` alone, and for each Bash call `command-run`\nruns, which is also told the weight it holds in `SDLC_MACHINE_HELD`; a session's own\n`CLAUDE_CODE_SHELL_PREFIX` is left out of it too, a host's own kept. It starts"),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    sed -n 295,312p docs/REFERENCE.md; sed -n 2170,2195p docs/REFERENCE.md
Exit: 0
Output:
    `precheck`, `accept`, an agent session) adds one row there as it lets its slots go, failed or
    timed out included: its step, kind and level, when it ran, its `wall` seconds, the `cpu` seconds
    (user plus system) of the children that ended during it, from the operating system's own
    accounting (`getrusage(RUSAGE_CHILDREN)`), their `peak_kb` (the largest single process's peak,
    null when the step didn't raise it), its `share` (`SDLC_CPUS`), the `weight` it took, the weight
    its caller already held (`nested`, a check inside an agent's session) and the pool. `cpu` is a
    lower bound: a process orphaned or left in the background isn't counted. An agent session's row
    covers the session and the commands it ran. A step that never held its slots writes none, a
    change with no `runs/` folder gets none (a `check` on a change built by hand leaves it as it was,
    unless it had to wait for the machine, when its wait row has already made `runs/`), and where the
    platform has no such accounting (Windows) none is written. On the line, `wall` and `cpu`
    are the step's seconds summed, `share` the core-seconds it was given, `slots` the slot-seconds it
    held and `peak_mb` the largest peak, left out when unknown, never 0. Steps are never summed into
    one another: a check inside an agent's session is in both. When building them fails, they are
    left out and `Sdlc-Coverage` gains ` use=failed`. A `Close` commit without any was closed before
    use was recorded, or had none: unmeasured, never a use of 0. The retrospective's pipeline reads
    the rows as recorded (`pipeline.use`): per step its runs, the `cores` it used and the `share` it
    was given and `slots` it held (each over its wall time), `ratio` (cores over share), the largest
    `peak_mb`, and the changes it ran in, of `n`, so a host can see which kinds use more or less than
    they hold.

### Call 24

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    reps = [
     ("""deprecated), an agent one slot, a UI reviewer two. An agent's slot is taken by each command its
    session runs, for as long as that command runs, never by the session while it waits on the model.
    A UI reviewer's two slots cover only its screenshots. Where that can't be relied on (no pool,
    Windows, a `claude` older than 2.1.326, or one a session's audit found a command running without
    its slot under), the session holds its slot for its whole life, as before.""",
     """deprecated), an agent session one slot, a UI reviewer two, each held for the whole session. As a
    trial the person turns on with `SDLC_FACTORY_COMMAND_SLOTS=1`, an agent's slot is taken instead by
    each Bash call its session runs, for as long as that call runs, never by the session while it
    waits on the model, through `CLAUDE_CODE_SHELL_PREFIX`, so permission rules still match the
    agent's own command; a UI reviewer's two slots then cover only its screenshots. Wherever that
    can't be relied on (Windows, a `CLAUDE_CODE_SHELL_PREFIX` of the host's own, a `mode` neither
    `bypassPermissions` nor `auto`, a Bash permission rule in any settings file the session reads, a
    `claude` older than 2.1.346, or one a session's audit found a call running without its slot under),
    the session holds its slot whole, as before (`plugins/factory/README.md`, *Per-command slots*)."""),
     ("""`precheck`, `accept`, an agent session) adds one row there""",
      """`precheck`, `accept`, an agent session, and per command each Bash call an agent runs and a UI
    review's screenshots) adds one row there"""),
     ("""lower bound: a process orphaned or left in the background isn't counted. An agent session's row
    covers the session and the commands it ran.""",
      """lower bound: a process orphaned or left in the background isn't counted. An agent session's row
    covers the session and the commands it ran. Per command, each Bash call adds a `command` row
    (`Sdlc-Use: command`) and a UI review's screenshots a `shots` row, and the session's own `agent`
    row has `weight` 0, its `nested` the weight its commands take though no caller held it, and its
    `cpu` still includes its commands', which their `command` rows count again: size `[machine] slots`
    from the `command` line, not the `agent` one."""),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:60]
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    sed -n 120,132p plugins/factory/skills/build/SKILL.md; grep -n "SDLC_NO_MEMORY_READING" -A3 docs/CONTRIBUTING.md
Exit: 0
Output:
    the full depth, runs full, and a run never lightens. `verdicts` reports it each time (`depth`,
    `why`, `sensitive`), and the reviewers it calls for follow it.

    **The gate is the script's, at either depth.** Before any reviewer reads a build, `factory.py gate`
    runs the base branch's `[commands] check` (never the change's own copy of the config) in the
    change's worktree, or its `commands.round_check` when it names one, a check of what the round
    changed (the landing's gate still runs `check`), and a red one sends the builder back, at most twice a round; a third red gate
    stops the change. Every heavy step from every worktree, gates and agent sessions alike, takes its
    weight from the base branch's pool of machine slots (`config` and `start` show it as `machine`,
    by default the usable cores), so a step may print that it is waiting for slots; its wait is not
    in its time. `verdicts` reports it (`gate`: its command, this round's fails, and the verdict on
    the build as it stands; null, with `gate_why`, when the base branch names no check, and then no
    build is gated). `start` also gives `head`, the commit
    93:and sets `SDLC_NO_MEMORY_READING=1`, which turns the reading off in any gate a test starts as a
    94-child process, unless the test is marked `real_memory`. That variable is the suite's own switch,
    95-not a host's: a real gate never has it set. `pyproject.toml` only gives the tests an
    96-environment; the script declares its own dependencies inline, and the two lists are kept in step.

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/build/SKILL.md")
    s = p.read_text()
    old = "stops the change. Every heavy step from every worktree, gates and agent sessions alike, takes its\nweight"
    new = "stops the change. Every heavy step from every worktree, gates and agent sessions (or, in the\nper-command trial, agents' commands) alike, takes its\nweight"
    assert s.count(old) == 1
    p.write_text(s.replace(old, new))
    p = Path("docs/CONTRIBUTING.md")
    s = p.read_text()
    old = "not a host's: a real gate never has it set. `pyproject.toml` only gives"
    new = ("not a host's: a real gate never has it set. It also unsets `SDLC_FACTORY_COMMAND_SLOTS`, the\n"
           "factory's per-command trial switch (363), so a developer's own trial never reaches a test; a test\n"
           "of per-command slots sets it itself. `pyproject.toml` only gives")
    assert s.count(old) == 1
    p.write_text(s.replace(old, new))
    p = Path("docs/FEATURES.md")
    s = p.read_text()
    lines = s.splitlines(keepends=True)
    out = []
    for line in lines:
        if line.startswith("- **`command-hook`**"):
            continue
        if line.startswith("- **`command-run`**"):
            line = ("- **`command-run`**: in the factory's per-command trial, the wrapper each session's `CLAUDE_CODE_SHELL_PREFIX` hands every shell command to: a Bash call holds an agent's slot of the machine's pool for as long as it runs, its output and exit passed through unchanged, and past its wait never runs; anything else runs unheld. Where it can't be relied on, the session holds its slot whole, as before. Specified: `plugins/factory/README.md`. Depends on: `factory`.\n")
        out.append(line)
    p.write_text("".join(out))
    EOF
    grep -n "command-hook" -r docs plugins AGENTS.md tests scripts .sdlc/work/363-agent-command-slots/checks.md | head
Exit: 0
Output:
    AGENTS.md:365:`agent` puts on the session's argv, `command-hook` and `command-run`, or the session whole where
    .sdlc/work/363-agent-command-slots/checks.md:9:## The feature map lists command-hook and command-run
    .sdlc/work/363-agent-command-slots/checks.md:15:grep -q '^- \*\*`command-hook`\*\*: ' docs/FEATURES.md && grep -q '^- \*\*`command-run`\*\*: ' docs/FEATURES.md

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md")
    s = p.read_text()
    old = """(a gate, `check`, `precheck`, `accept`, each command an agent session runs, through the hook
    `agent` puts on the session's argv, `command-hook` and `command-run`, or the session whole where
    that can't be relied on, `command_slots()`, 363) holds its plugin-defined weight of the"""
    new = """(a gate, `check`, `precheck`, `accept`, an agent session, or in the per-command trial each Bash
    call it runs, through the `CLAUDE_CODE_SHELL_PREFIX` wrapper `agent` gives the session and
    `command-run`, the session whole wherever that can't be relied on, `command_slots()`, 363) holds
    its plugin-defined weight of the"""
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = """  commands, since the default is the locale's code page; never `shell=True`, but `_sh()`, which
      is `sh -c` everywhere"""
    new = """  commands, since the default is the locale's code page; never `shell=True`, but `_sh()`, which
      is `sh -c` everywhere, for a host's commands (`_agent_shell()` runs an agent's own command, in
      the Bash tool's bash or zsh)"""
    assert s.count(old) == 1, "sh"
    s = s.replace(old, new)
    p.write_text(s)
    c = Path(".sdlc/work/363-agent-command-slots/checks.md")
    t = c.read_text()
    t = t.replace("## The feature map lists command-hook and command-run", "## The feature map lists command-run")
    t = t.replace("R13: `tests/test_feature_map.py` reads no factory command, so only a revert of these two entries\ncould remove them.",
                  "R13: `tests/test_feature_map.py` reads no factory command, so only a revert of this entry could\nremove it.")
    t = t.replace("grep -q '^- \\*\\*`command-hook`\\*\\*: ' docs/FEATURES.md && grep -q '^- \\*\\*`command-run`\\*\\*: ' docs/FEATURES.md",
                  "grep -q '^- \\*\\*`command-run`\\*\\*: ' docs/FEATURES.md")
    c.write_text(t)
    EOF
    cat .sdlc/work/363-agent-command-slots/checks.md | tail -8; grep -n "es everywhere, for a host" AGENTS.md; awk 'length > 100 {print FILENAME": "FNR}' AGENTS.md
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 18, in <module>
    AssertionError: sh
    ## The feature map lists command-hook and command-run

    R13: `tests/test_feature_map.py` reads no factory command, so only a revert of these two entries
    could remove them.

    ```sh
    grep -q '^- \*\*`command-hook`\*\*: ' docs/FEATURES.md && grep -q '^- \*\*`command-run`\*\*: ' docs/FEATURES.md
    ```
    AGENTS.md: 12

### Call 27

Command:
    grep -n "never \`shell=True\`" -A2 AGENTS.md; sed -n 12p AGENTS.md | wc -c; git diff --stat AGENTS.md
Exit: 0
Output:
    514:  commands), since the default is the locale's code page; never `shell=True`, but `_sh()`, which
    515-  is `sh -c` everywhere (`trackers/command.py`'s copy is pinned to it, as `factory.py`'s
    516-  `_utf8_streams` is to `sdlc.py`'s); every `write_text`, and every `open()` that writes text,
         104
     AGENTS.md | 4 +++-
     1 file changed, 3 insertions(+), 1 deletion(-)

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md")
    s = p.read_text()
    old = """(a gate, `check`, `precheck`, `accept`, each command an agent session runs, through the hook
    `agent` puts on the session's argv, `command-hook` and `command-run`, or the session whole where
    that can't be relied on, `command_slots()`, 363) holds its plugin-defined weight of the"""
    new = """(a gate, `check`, `precheck`, `accept`, an agent session, or in the per-command trial each Bash
    call it runs, through the `CLAUDE_CODE_SHELL_PREFIX` wrapper `agent` gives the session and
    `command-run`, the session whole wherever that can't be relied on, `command_slots()`, 363) holds
    its plugin-defined weight of the"""
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = """  is `sh -c` everywhere (`trackers/command.py`'s copy"""
    new = """  is `sh -c` everywhere, for a host's commands (`_agent_shell()` runs an agent's own, in the Bash
      tool's bash or zsh; `trackers/command.py`'s copy"""
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    c = Path(".sdlc/work/363-agent-command-slots/checks.md")
    t = c.read_text()
    for a, b in [("## The feature map lists command-hook and command-run", "## The feature map lists command-run"),
                 ("R13: `tests/test_feature_map.py` reads no factory command, so only a revert of these two entries\ncould remove them.",
                  "R13: `tests/test_feature_map.py` reads no factory command, so only a revert of this entry could\nremove it."),
                 ("grep -q '^- \\*\\*`command-hook`\\*\\*: ' docs/FEATURES.md && grep -q '^- \\*\\*`command-run`\\*\\*: ' docs/FEATURES.md",
                  "grep -q '^- \\*\\*`command-run`\\*\\*: ' docs/FEATURES.md")]:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    c.write_text(t)
    EOF
    sed -n 362,368p AGENTS.md; tail -5 .sdlc/work/363-agent-command-slots/checks.md
Exit: 0
Output:
    fixed edit of `spec.md`, only on the person's blocking answer starting `move R<n> to Verification`,
    the spec itself its record (`move_spec()`), so no agent edits an approved spec; every heavy step
    (a gate, `check`, `precheck`, `accept`, an agent session, or in the per-command trial each Bash
    call it runs, through the `CLAUDE_CODE_SHELL_PREFIX` wrapper `agent` gives the session and
    `command-run`, the session whole wherever that can't be relied on, `command_slots()`, 363) holds
    its plugin-defined weight of the
    base branch's `[machine] slots` (`step_weight()`, `machine_slots()`), locks in the git common dir,
    remove it.

    ```sh
    grep -q '^- \*\*`command-run`\*\*: ' docs/FEATURES.md
    ```

### Call 29

Command:
    cat .sdlc/work/363-agent-command-slots/plan.md | sed -n 14,60p
Exit: 0
Output:
      `claude --version` or gets per-command holds unless it asks for them.
    - `tests/test_machine.py`: R1–R11 tests, in a section of their own at the end, as the spec's
      Verification names that file. Its earlier tests are unchanged and run under the fallback.
    - `tests/test_gate_queue.py`: `test_the_board_counts_a_commands_hold` (R12).
    - `tests/test_modules.py`: `cmd_command_run` joins `SHARED_CHILDREN`, the children that take
      `child_env()` with a share.
    - Docs (R13): `AGENTS.md`'s factory paragraph, `plugins/factory/README.md`'s machine section,
      `docs/REFERENCE.md`'s *The machine's share*, `docs/FEATURES.md` (entries `command-hook` and
      `command-run`), and the docstrings of `step_weight()`, `agent_hold()` and `_claude()`.
    - `.sdlc/work/363-agent-command-slots/checks.md` (new): the FEATURES entries, proved by an
      acceptance check (see the decision below).

    ## Work order

    1. **`machine_slots(wait=)` and `command-run`** (R5, R6, R7, R9). Test first: a hold with step
       `command` exists while the command runs, and is gone after. Exit codes pass through. The
       command is told its share. Its output is the bare command's. A command past its wait
       never runs. A check inside a held command counts the command's hold.
    2. **`command-hook`** (R4): `hook_answer()` is pure and parametrized over the inputs.
       `cmd_command_hook` appends the id to the log.

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/363-agent-command-slots/plan.md")
    s = p.read_text()
    a = s.index("## Files to change")
    b = s.index("## Work order")
    files = """## Files to change

    Round 2 rebuilt the mechanism on D6 and D7: `CLAUDE_CODE_SHELL_PREFIX` in place of a `PreToolUse`
    hook, so permission rules still match the agent's own command, behind a trial switch until a real
    run confirms it, and with D6's fallback on top.

    - `plugins/factory/scripts/factory.py`:
      - `machine_slots()` gains `wait` (default `SLOT_WAIT`), the clock its wait gives up on (R7).
      - Constants beside `AGENT_HOLD`: `COMMAND_SLOTS_FROM` (2.1.346, the version the prefix was seen
        working on), `COMMAND_SLOTS_TRIAL` (`SDLC_FACTORY_COMMAND_SLOTS`, the person's trial switch,
        D7), `COMMAND_SLOTS_OFF`, `COMMAND_LOG`, `COMMAND_PREFIX` (the per-session wrapper),
        `SHELL_PREFIX_ENV`, `BASH_TOOL_RE` (the Bash tool's script shape), `COMMAND_WAIT` (300 s),
        `COMMAND_BUSY_EXIT` (75), `BASH_TIMEOUTS`, `COMMAND_SLOTS_MODES` and `MANAGED_SETTINGS`
        (D6), `BASH_RULE_RE`.
      - New `_claude_version()`, `_windows()`, `settings_sources()` and `bash_rules()` (D6),
        `command_slots()` (R1), `command_prefix()` (R3, the wrapper's text), `bash_timeouts()`
        (R7), `ran_shell_calls()` and `command_audit()` (R11), `_agent_shell()` (the Bash tool's
        shell, bash or zsh), `command_hold()` (R5), `_run_unheld()` (a hook's or an MCP server's
        script through the prefix).
      - `agent_hold()`: with a plan, it enters `machine_slots(..., held=weight)`, so it takes nothing
        and waits for nothing, but still writes the session's use row, at weight 0.
      - `_claude()`: with a plan, it writes the session's wrapper in the git common dir and starts
        `claude` with `CLAUDE_CODE_SHELL_PREFIX` naming it and the Bash timeouts raised; the argv is
        unchanged. It audits the stream, keeps the note in `AGENT_HOLD["note"]`, and removes the
        wrapper and the log.
      - `child_env()` leaves a session's own wrapper out of every child's environment, a host's own
        prefix kept.
      - `cmd_agent()`: the UI path holds `ui-agent` around `shots()` alone when the plan is on
        (R10), and its output carries the audit's `note` (R11), as `cmd_autopilot_agent()`'s and
        `cmd_seed_spec()`'s do.
      - New `@command` `command-run`; `command-hook` is gone.
    - `scripts/sdlc.py`, `scripts/factory_records.py`: no change (R12).
    - `tests/conftest.py`: an autouse fixture unsets the trial switch and `CLAUDE_CODE_SHELL_PREFIX`.
    - `tests/test_machine.py`: R1–R11 tests, in a section of their own at the end.
    - `tests/test_gate_queue.py`: `test_the_board_counts_a_commands_hold` (R12).
    - `tests/test_modules.py`: `cmd_command_run` joins `SHARED_CHILDREN`.
    - Docs (R13): `AGENTS.md`, `plugins/factory/README.md` (*One machine budget*, a new
      *Per-command slots*, the queue, the use rows, `check`, `child_env()`), `docs/REFERENCE.md`,
      `docs/FEATURES.md` (`command-run`), `docs/CONTRIBUTING.md`, the build skill's `SKILL.md`, and
      the docstrings of `step_weight()`, `agent_hold()`, `_claude()` and `child_env()`.
    - `.sdlc/work/363-agent-command-slots/checks.md`: the FEATURES entry.

    """
    s = s[:a] + files + s[b:]
    old = """2. **`command-hook`** (R4): `hook_answer()` is pure and parametrized over the inputs.
       `cmd_command_hook` appends the id to the log."""
    new = """2. **The wrapper** (R3, R4 as D7 redesigns them): `command_prefix()`; `command-run` holds a
       slot for the Bash tool's script alone, and runs anything else unheld."""
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "command-hook\|hook_answer\|NO_COMMAND_SLOTS\|--settings" .sdlc/work/363-agent-command-slots/plan.md
Exit: 0
Output:
    45:  - New `@command` `command-run`; `command-hook` is gone.
    66:   plan, `_claude()`'s `--settings`. Tests: each fallback reason; a session that waits for
    121:  `command-hook` finds the git common dir from it.
    125:- **`NO_COMMAND_SLOTS` is a fifth condition, set only by the test suite** (`[default]`).

### Call 31

Command:
    sed -n 62,70p .sdlc/work/363-agent-command-slots/plan.md; sed -n 112,135p .sdlc/work/363-agent-command-slots/plan.md
Exit: 0
Output:
      as kind `agent` and need no undo.

    ## Departures from the spec

    - **The audit runs inside `_claude()`.** The spec put it in the three callers, but only
      `_claude()` holds the stream. It leaves its note in `AGENT_HOLD["note"]` for the caller to
      report.
    - **The hook passes `--root` as well**, the session's checkout. `command-run` then loads the
      config from there, whatever directory an earlier `cd` left the agent's shell in, and
      `command-hook` finds the git common dir from it.
    - **The session keeps a use row, at weight 0.** `agent_hold()` with a plan enters
      `machine_slots(held=weight)`, a need of 0, which takes and waits for nothing. 360's
      per-session `agent` row stays, and each command adds its own `command` row (`[default]` D1).
    - **`NO_COMMAND_SLOTS` is a fifth condition, set only by the test suite** (`[default]`).
    - **No new test file.** The tests first went into a new `tests/test_command_slots.py`. That file
      calls `queue_order()`, `evidence_problems()` and `_resolve_trunk()`'s neighbours, so it pushed
      three of `test_round_tests.py`'s measured selection caps (D1's) up by one each. In
      `tests/test_machine.py`, which each selection already picks, the caps stand unchanged.
    - **R13's FEATURES entries are proved by an acceptance check.** `test_feature_map.py` doesn't
      read the factory's commands (`[default]`).

### Call 32

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/363-agent-command-slots/plan.md")
    s = p.read_text()
    reps = [
    ("""3. **The switch** (R1, R2, R3): `_claude_version()`, `command_slots()`, `agent_hold()` with a
       plan, `_claude()`'s `--settings`. Tests: each fallback reason; a session that waits for
       nothing; the hook on the argv, and none on the fallback's argv.""",
    """3. **The switch** (R1, R2, R3, D6, D7): `_claude_version()`, `bash_rules()`, `command_slots()`,
       `agent_hold()` with a plan, `_claude()`'s wrapper and env. Tests: each fallback reason; a
       session that waits for nothing; the wrapper in the env, run through the real script; none on
       the fallback's env; the raised Bash timeouts."""),
    ("""5. **The audit** (R11): `shell_call_ids()`, `command_audit()`, the marker, the note.""",
     """5. **The audit** (R11): `ran_shell_calls()`, `command_audit()`, the marker, the note."""),
    ("""- **The hook passes `--root` as well**, the session's checkout. `command-run` then loads the
      config from there, whatever directory an earlier `cd` left the agent's shell in, and
      `command-hook` finds the git common dir from it.""",
    """- **D7's prefix in place of R3's hook and R4's rewrite.** Claude Code runs the prefix as one
      path, so the session's arguments live in a wrapper script of its own in the git common dir.
      The prefix also wraps a host's hooks and MCP servers, so `command-run` holds a slot only for
      the Bash tool's script (`BASH_TOOL_RE`) and runs the rest unheld. With no rewrite there's no
      per-call timeout to raise, so the session's `BASH_*_TIMEOUT_MS` are raised instead. The audit
      counts the calls that ran against the log's lines, since `command-run` never sees a call's id.
    - **The wrapper passes `--root`**, the session's checkout. `command-run` then loads the config
      from there, whatever directory an earlier `cd` left the agent's shell in."""),
    ("""- **`NO_COMMAND_SLOTS` is a fifth condition, set only by the test suite** (`[default]`).""",
     """- **The trial switch** (D7's "until a real run confirms it"): `SDLC_FACTORY_COMMAND_SLOTS=1` in
      the factory's own environment turns per-command holds on; unset, every session holds its slot
      whole. It supersedes the test-only `NO_COMMAND_SLOTS` (D3).
    - **D6's fallback on top of D7.** With the prefix, rules match the agent's own command, but D6
      holds as decided: a Bash rule in any settings file, or a mode neither `bypassPermissions` nor
      `auto`, keeps the whole-session hold. So does a host's own `CLAUDE_CODE_SHELL_PREFIX`, which
      the wrapper would otherwise replace."""),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:50]
        s = s.replace(old, new)
    p.write_text(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 33

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py tests/test_machine.py tests/conftest.py && uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_machine.py tests/test_gate_queue.py tests/conftest.py tests/test_modules.py
Exit: 0
Output:
    3 files left unchanged
    All checks passed!

### Call 34

Command:
    uv run --group dev pytest -q tests/test_machine.py tests/test_round_tests.py
Exit: 0
Output:
    ........................................................................ [ 24%]
    ........................................................................ [ 48%]
    ........................................................................ [ 73%]
    ........................................................................ [ 97%]
    .......                                                                  [100%]
    295 passed in 173.85s (0:02:53)

### Call 35

Command:
    uv run --group dev pytest -q -n 1 tests/test_gate_queue.py tests/test_modules.py tests/test_windows.py tests/test_registry.py tests/test_feature_map.py tests/test_surface.py tests/test_nothing_local.py tests/test_skills.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  6%]
    ........................................................................ [ 13%]
    ........................................................................ [ 20%]
    ........................................................................ [ 27%]
    ........................................................................ [ 34%]
    ........................................................................ [ 41%]
    ........................................................................ [ 48%]
    ........................................................................ [ 55%]
    ........................................................................ [ 62%]
    ........................................................................ [ 69%]
    ........................................................................ [ 76%]
    ........................................................................ [ 83%]
    ........................................................................ [ 90%]
    ........................................................................ [ 97%]
    ..........................                                               [100%]
    1034 passed in 71.27s (0:01:11)

### Call 36

Command:
    cd /tmp/p363 && cat > e2e.py <<'EOF'
    """Drive a real `claude` through factory.py's agent_hold()+_claude() with the trial on, against the
    fake model in drive.py's style: what a Bash call sees, and the audit."""
    import importlib.util, json, os, subprocess, sys, threading, time
    from http.server import ThreadingHTTPServer
    from pathlib import Path

    WT, S = Path(sys.argv[1]), Path(sys.argv[2])
    sys.argv = ["drive", str(S), "unused"]
    src = Path("/tmp/p363/drive.py").read_text()
    handler = src[src.index("class H("):src.index("server = ThreadingHTTPServer")]
    ns = {"json": json, "time": time, "NEXT": {"command": "true"}, "SEEN": []}
    exec("from http.server import BaseHTTPRequestHandler\n" + handler, ns)
    server = ThreadingHTTPServer(("127.0.0.1", 0), ns["H"])
    threading.Thread(target=server.serve_forever, daemon=True).start()
    for k in [k for k in os.environ if k.startswith(("CLAUDE", "ANTHROPIC", "SDLC_"))]:
        del os.environ[k]
    cfg = S / "claude-config"; cfg.mkdir(exist_ok=True)
    (cfg / "settings.json").write_text("{}", encoding="utf-8")
    os.environ.update(CLAUDE_CONFIG_DIR=str(cfg), ANTHROPIC_API_KEY=<redacted>,
                      ANTHROPIC_BASE_URL=f"http://127.0.0.1:{server.server_port}",
                      CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1", SDLC_FACTORY_COMMAND_SLOTS="1")
    os.environ.pop("VIRTUAL_ENV", None)
    spec = importlib.util.spec_from_file_location("factory", WT / "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); sys.modules["factory"] = f; spec.loader.exec_module(f)
    repo = S / "repo"
    if not repo.exists():
        repo.mkdir(); subprocess.run(["git", "init", "-q", "-b", "main", str(repo)], check=True)
    common = repo / ".git"
    for name, command in [("hold", f"cd /tmp && ls {common} | grep -c hold; cat {common}/sdlc-factory-gate-hold-*.json; echo; echo CPUS=$SDLC_CPUS HELD=$SDLC_MACHINE_HELD; echo \"exit: $?\""),
                          ("cd stays in the call's shell", "pwd")]:
        ns["NEXT"]["command"] = command; ns["SEEN"].clear()
        argv = ["claude", "-p", "go", "--model", "claude-sonnet-4-5", "--permission-mode", "bypassPermissions",
                "--output-format", "stream-json", "--verbose"]
        with f.agent_hold(repo, {"slots": 4, "gate_jobs": 1}, "001-x"):
            plan = f.AGENT_HOLD.get("commands")
            code, replies, problem, figures, calls = f._claude(argv, repo)
            note = f.AGENT_HOLD.get("note")
        r = ns["SEEN"][-1] if ns["SEEN"] else {}
        print(f"== {name}: per-command={plan is not None} exit={code} problem={problem} note={note}")
        print(f"   is_error={r.get('is_error')} result={json.dumps(r.get('content'))[:500]}")
        print(f"   recorded={[c.get('command')[:60] for c in calls or []]}")
        print(f"   left in common dir={[p.name for p in common.glob('sdlc-factory-command-*')]}")
    server.shutdown()
    EOF
    mkdir -p /tmp/p363/e2e && cd <path-to-clone>/.claude/worktrees/363-agent-command-slots && uv run --group dev python /tmp/p363/e2e.py "$PWD" /tmp/p363/e2e
Exit: 0
Output:
    == hold: per-command=True exit=0 problem=None note=None
       is_error=False result="2\n{\"change\": \"001-x\", \"kind\": \"agent\", \"step\": \"command\", \"weight\": 1, \"slots\": [9], \"since\": 1797199232.661713}\nCPUS=1 HELD=1\nexit: 0\nShell cwd was reset to /private/tmp/p363/e2e/repo\n\n<sys
       recorded=['cd /tmp && ls /tmp/p363/e2e/repo/.git | grep -c hold; cat /t']
       left in common dir=[]
    == cd stays in the call's shell: per-command=True exit=0 problem=None note=None
       is_error=False result="/private/tmp/p363/e2e/repo\n\n<system-reminder>\n<total_tokens>14999998 tokens left</total_tokens>\n</system-reminder>"
       recorded=['pwd']
       left in common dir=[]

### Call 37

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 363
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bwo99a71y. Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-363-agent-command-slots/c4b41ccf-26a2-4ea0-b131-852d2f85c494/tasks/bwo99a71y.out

### Call 38

Command:
    f=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-363-agent-command-slots/c4b41ccf-26a2-4ea0-b131-852d2f85c494/tasks/bwo99a71y.output; for i in $(seq 115); do grep -qE " in [0-9.]+s|exited with code" "$f" 2>/dev/null && break; sleep 5; done; grep -E "^FAILED|^ERROR| in [0-9.]+s" "$f" | tail -10
Exit: 0
Output:
    (Bash completed with no output)

### Call 39

Command:
    f=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-363-agent-command-slots/c4b41ccf-26a2-4ea0-b131-852d2f85c494/tasks/bwo99a71y.output; for i in $(seq 115); do grep -qE " in [0-9.]+s" "$f" 2>/dev/null && break; sleep 5; done; grep -E "^FAILED|^ERROR| in [0-9.]+s" "$f" | tail -10; tail -c 150 "$f"
Exit: 0
Output:
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
    1 failed, 5870 passed, 62 skipped in 773.87s (0:12:53)
    ED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
    1 failed, 5870 passed, 62 skipped in 773.87s (0:12:53)

    [exited with code 1]

### Call 40

Command:
    f=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-363-agent-command-slots/c4b41ccf-26a2-4ea0-b131-852d2f85c494/tasks/bwo99a71y.output; grep -E "^E " "$f" | head -8
Exit: 0
Output:
    E       AssertionError: drop the argument:
    E         test_machine.py: test_a_settings_file_is_read_for_bash_rules: monkeypatch
    E       assert ['test_machin... monkeypatch'] == []
    E
    E         Left contains one more item: 'test_machine.py: test_a_settings_file_is_read_for_bash_rules: monkeypatch'
    E         Use -v to get more diff

### Call 41

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text()
    old = "def test_a_settings_file_is_read_for_bash_rules(tmp_path, monkeypatch, slots_on, text, named):"
    assert s.count(old) == 1
    p.write_text(s.replace(old, "def test_a_settings_file_is_read_for_bash_rules(tmp_path, slots_on, text, named) -> None:"))
    EOF
    uv run --group dev ruff format tests/test_machine.py && uv run --group dev ruff check tests/test_machine.py
Exit: 0
Output:
    1 file left unchanged
    All checks passed!

### Call 42

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py tests/test_machine.py
Exit: 0
Output:
    ........................................................................ [ 31%]
    ........................................................................ [ 62%]
    ........................................................................ [ 93%]
    ..............                                                           [100%]
    230 passed in 89.09s (0:01:29)

### Call 43

Command:
    grep -q '^- \*\*`command-run`\*\*: ' docs/FEATURES.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 44

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M AGENTS.md
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M tests/conftest.py
     M tests/test_gate_queue.py
     M tests/test_machine.py
     M tests/test_modules.py
    ?? .sdlc/work/363-agent-command-slots/
    d8a1a3f3 Close 360-measure-step-cores

## Run 2

Session: c4b41ccf-26a2-4ea0-b131-852d2f85c494
Task: mend
Replaced: 66152db4b4c4c2c1

### Call 1

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py tests/test_machine.py
Exit: 0
Output:
    ........................................................................ [ 31%]
    ........................................................................ [ 62%]
    ........................................................................ [ 93%]
    ..............                                                           [100%]
    230 passed in 79.84s (0:01:19)

### Call 2

Command:
    uv run --group dev pytest -q tests/test_machine.py tests/test_round_tests.py
Exit: 0
Output:
    ........................................................................ [ 24%]
    ........................................................................ [ 48%]
    ........................................................................ [ 73%]
    ........................................................................ [ 97%]
    .......                                                                  [100%]
    295 passed in 186.66s (0:03:06)

### Call 3

Command:
    uv run --group dev pytest -q -n 1 tests/test_gate_queue.py tests/test_modules.py tests/test_windows.py tests/test_registry.py tests/test_feature_map.py tests/test_surface.py tests/test_nothing_local.py tests/test_skills.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  6%]
    ........................................................................ [ 13%]
    ........................................................................ [ 20%]
    ........................................................................ [ 27%]
    ........................................................................ [ 34%]
    ........................................................................ [ 41%]
    ........................................................................ [ 48%]
    ........................................................................ [ 55%]
    ........................................................................ [ 62%]
    ........................................................................ [ 69%]
    ........................................................................ [ 76%]
    ........................................................................ [ 83%]
    ........................................................................ [ 90%]
    ........................................................................ [ 97%]
    ..........................                                               [100%]
    1034 passed in 82.46s (0:01:22)

### Call 4

Command:
    uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_machine.py tests/test_gate_queue.py tests/conftest.py tests/test_modules.py && uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_machine.py tests/test_gate_queue.py tests/conftest.py tests/test_modules.py
Exit: 0
Output:
    5 files already formatted
    All checks passed!

### Call 5

Command:
    uv run --group dev python /tmp/p363/e2e.py "$PWD" /tmp/p363/e2e
Exit: 0
Output:
    == hold: per-command=True exit=0 problem=None note=None
       is_error=False result="2\n{\"change\": \"001-x\", \"kind\": \"agent\", \"step\": \"command\", \"weight\": 1, \"slots\": [9], \"since\": 1797200586.6034791}\nCPUS=1 HELD=1\nexit: 0\nShell cwd was reset to /private/tmp/p363/e2e/repo\n\n<sy
       recorded=['cd /tmp && ls /tmp/p363/e2e/repo/.git | grep -c hold; cat /t']
       left in common dir=[]
    == cd stays in the call's shell: per-command=True exit=0 problem=None note=None
       is_error=False result="/private/tmp/p363/e2e/repo\n\n<system-reminder>\n<total_tokens>14999998 tokens left</total_tokens>\n</system-reminder>"
       recorded=['pwd']
       left in common dir=[]

### Call 6

Command:
    grep -q '^- \*\*`command-run`\*\*: ' docs/FEATURES.md
Exit: 0
Output:
    (Bash completed with no output)

