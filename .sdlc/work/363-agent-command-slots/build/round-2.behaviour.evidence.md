# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 944282b2-3006-4122-9b12-dba895bd056f
Task: review

### Call 1

Command:
    ls .sdlc/work/363-agent-command-slots .sdlc/work/363-agent-command-slots/build .sdlc/work/363-agent-command-slots/reviews .sdlc/work/363-agent-command-slots/reviews/round-*; echo "SDLC_CPUS=$SDLC_CPUS"; git log --oneline main..HEAD; git status --short; git diff --stat main...HEAD
Exit: 0
Output:
    round-1

    .sdlc/work/363-agent-command-slots/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    test.md
    SDLC_CPUS=1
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

### Call 2

Command:
    git diff main -- plugins/factory/scripts/factory.py
Exit: 0
Output:
    @@ -257,9 +257,7 @@ DEFAULTS: dict = {
         "light": {"reviewers": ["code"], "rounds": 2},
         "models": {},
         "mode": "auto",
    -    # `probe`: the host's command `land-check` runs for each change from the base branch's tree
    -    # (365), unset by default.
    -    "land": {"auto": True, "batch": 5, "moves": 3, "behind": 20, "probe": None},
    +    "land": {"auto": True, "batch": 5, "moves": 3, "behind": 20},
         # A repo's front end: the dev server to start (`{port}`), where it answers, the pages to shoot,
         # the paths that count as UI, the screenshot command (`{url}`, `{width}`, `{height}`, `{out}`),
         # the window sizes, how long the server gets to answer, and the data it serves: a path in the
    @@ -922,13 +920,12 @@ def _land(root: Path) -> tuple[dict, list[str]]:
         """`[land]` as the base branch holds it: `auto`, whether a batch with no risk signal lands
         without asking, `batch`, the most changes one landing takes, `moves`, the most times a
         landing follows the base branch moving under a change before it closes, and `behind`, how
    -    many commits behind the base branch a change is before `land-check` signals it (289 R1), and
    -    `probe`, the host's command `land-check` runs for each change (`landing.run_probe()`, 365 R1),
    -    a non-blank string. A change can't turn any of them for itself."""
    ...
    </persisted-output>

### Call 3

Command:
    git diff HEAD -- plugins/factory/scripts/factory.py
Exit: 0
Output:
     def step_weight(kind: str, slots: int, gate_jobs: int) -> int:
         """The slots a step of `kind` takes from a pool of `slots` (355 R3): a gate and an accept the
    -    pool's `GATE_SHARE` divided by `gate_jobs`, an agent session 1, a UI reviewer's (whose hold
    +    pool's `GATE_SHARE` divided by `gate_jobs`, an agent 1, taken by each command its session runs
    +    (`command-run`, 363) or, under the fallback, by the whole session, a UI reviewer's (whose hold
         covers its screenshots) 2; each between 1 and `slots`. The plugin's alone: no host key sets
         one. Pure; `factory_records.py` keeps a copy, pinned."""
         if kind in ("gate", "accept"):
    @@ -5394,6 +5395,7 @@ def _take_place(
     def machine_slots(
         root: Path, machine: dict, change: str, kind: str = "gate", level: str = "normal",
         held: int = 0, *, step: str | None = None, record: Path | None = None,
    +    wait: float | None = None,
     ) -> Iterator[tuple[int | None, float]]:  # fmt: skip
         """Hold a step's weight in the machine's pool for the `with` block (355 R4), waiting its turn
         in the queue (309) and until the machine reports no memory pressure, and yield the first slot
    @@ -5406,7 +5408,8 @@ def machine_slots(
         under pressure are let go at once and memory read again every `MEMORY_POLL` (237 R8, R10), by
    ...
    </persisted-output>

### Call 4

Command:
    git diff HEAD -- tests/test_machine.py tests/conftest.py
Exit: 0
Output:
     import importlib.util
     import json
     import os
    +import shlex
     import subprocess
     import sys
    +import threading
     import tomllib
     from contextlib import ExitStack, contextmanager
     from datetime import datetime, timedelta
    @@ -1464,3 +1466,748 @@ def test_a_landing_build_is_its_own_step(tmp_path, capfd, monkeypatch) -> None:
     def test_resolve_records_hold_machine_use() -> None:
         """360 R8: a use row written mid-rebase is staged by `resolve --continue`."""
         assert factory.MACHINE_USE in factory.RESOLVE_RECORDS
    +
    +
    +# ---------------------------------------------------------------- 363: an agent's commands take
    +# its weight, not its session. A session `factory.py agent` starts is given
    ...
    </persisted-output>

### Call 5

Command:
    ls -la /tmp/p363 2>/dev/null; which claude; claude --version; echo "$SHELL"; env | grep -E '^(CLAUDE_CODE_SHELL|SDLC_)' 
Exit: 0
Output:
    total 288
    drwxr-xr-x@  11 jafaeldon  wheel    352 Dec 14 06:00 .
    drwxrwxrwt  142 root       wheel   4544 Dec 14 06:40 ..
    drwxr-xr-x@   3 jafaeldon  wheel     96 Dec 14 05:44 dir with space
    -rw-r--r--@   1 jafaeldon  wheel   5716 Dec 14 05:44 drive.py
    drwxr-xr-x@   4 jafaeldon  wheel    128 Dec 14 06:00 e2e
    -rw-r--r--@   1 jafaeldon  wheel   2764 Dec 14 06:00 e2e.py
    -rwxr-xr-x@   1 jafaeldon  wheel    156 Dec 14 05:43 logger.sh
    -rw-r--r--@   1 jafaeldon  wheel  22783 Dec 14 05:48 new_block.py
    drwxr-xr-x@   6 jafaeldon  wheel    192 Dec 14 05:45 run
    -rw-r--r--@   1 jafaeldon  wheel  67556 Dec 14 05:50 tm_head.py
    -rw-r--r--@   1 jafaeldon  wheel  34710 Dec 14 05:50 tm_tail.py
    <home>/.nvm/versions/node/v20.0.0/bin/claude
    2.1.346 (Claude Code)
    /bin/zsh
    SDLC_CPUS=1
    SDLC_MACHINE_HELD=1

### Call 6

Command:
    S=$(mktemp -d /tmp/b363r2.XXXXXX); echo "$S"; cat > "$S/shapes.py" <<'EOF'
    """A real `claude` driven through factory.py's agent_hold()+_claude(), trial on, against a local
    fake model: per Bash call shape, whether it took a slot and what the audit said."""
    import importlib.util, json, os, subprocess, sys, threading, time
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    from pathlib import Path

    WT, S = Path(sys.argv[1]), Path(sys.argv[2])
    ONLY = sys.argv[3:]
    src = Path("/tmp/p363/drive.py").read_text()
    handler = src[src.index("class H("):src.index("server = ThreadingHTTPServer")]
    handler = handler.replace('{"command": NEXT["command"]}', 'NEXT["input"]')
    ns = {"json": json, "time": time, "NEXT": {}, "SEEN": [], "BaseHTTPRequestHandler": BaseHTTPRequestHandler}
    exec(handler, ns)
    server = ThreadingHTTPServer(("127.0.0.1", 0), ns["H"])
    threading.Thread(target=server.serve_forever, daemon=True).start()
    for k in [k for k in os.environ if k.startswith(("CLAUDE", "ANTHROPIC", "SDLC_"))]:
        del os.environ[k]
    os.environ.pop("VIRTUAL_ENV", None)
    cfg = S / "claude-config"; cfg.mkdir(exist_ok=True)
    os.environ.update(CLAUDE_CONFIG_DIR=str(cfg), ANTHROPIC_API_KEY=<redacted>,
                      ANTHROPIC_BASE_URL=f"http://127.0.0.1:{server.server_port}",
                      CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1", SDLC_FACTORY_COMMAND_SLOTS="1")
    spec = importlib.util.spec_from_file_location("factory", WT / "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); sys.modules["factory"] = f; spec.loader.exec_module(f)
    repo = S / "repo"
    if not repo.exists():
        repo.mkdir(); subprocess.run(["git", "init", "-q", "-b", "main", str(repo)], check=True)
    common = repo / ".git"
    held = "echo HELD=$SDLC_MACHINE_HELD"
    CASES = {
        "plain": ({"command": held}, {}),
        "pipe": ({"command": held + " | cat"}, {}),
        "heredoc": ({"command": "cat <<X\nheredoc HELD=$SDLC_MACHINE_HELD\nX"}, {}),
        "stdin-redirect": ({"command": "cat < /etc/shells; " + held}, {}),
        "background": ({"command": held, "run_in_background": True}, {}),
        "settings-env-prefix": ({"command": held}, {"env": {"CLAUDE_CODE_SHELL_PREFIX": str(S / "hostprefix.sh")}}),
        "settings-env-timeout": ({"command": "echo MAX=$BASH_MAX_TIMEOUT_MS; " + held}, {"env": {"BASH_MAX_TIMEOUT_MS": "600000"}}),
    }
    (S / "hostprefix.sh").write_text('#!/bin/sh\necho ran >> "%s"\nexec bash -c "$1"\n' % (S / "host.log"))
    (S / "hostprefix.sh").chmod(0o755)
    for name, (inp, settings) in CASES.items():
        if ONLY and name not in ONLY:
            continue
        (cfg / "settings.json").write_text(json.dumps(settings), encoding="utf-8")
        for p in common.glob("sdlc-factory-command-slots-off.json"):
            p.unlink()
        ns["NEXT"]["input"] = inp; ns["SEEN"].clear()
        argv = ["claude", "-p", "go", "--model", "claude-sonnet-4-5", "--permission-mode", "bypassPermissions",
                "--output-format", "stream-json", "--verbose"]
        with f.agent_hold(repo, {"slots": 4, "gate_jobs": 1}, "001-x"):
            plan = f.AGENT_HOLD.get("commands")
            code, replies, problem, figures, calls = f._claude(argv, repo)
            note = f.AGENT_HOLD.get("note")
        r = ns["SEEN"][-1] if ns["SEEN"] else {}
        print(f"== {name}: per-command={plan is not None} exit={code} problem={problem}")
        print(f"   is_error={r.get('is_error')} result={json.dumps(r.get('content'))[:200]}")
        print(f"   audit note={note}")
    server.shutdown()
    EOF
    echo ok
Exit: 0
Output:
    /tmp/b363r2.mYUvFR
    ok

### Call 7

Command:
    uv run --group dev python /tmp/b363r2.mYUvFR/shapes.py "$PWD" /tmp/b363r2.mYUvFR
Exit: 0
Output:
       is_error=False result="HELD=1\n\n<system-reminder>\n<total_tokens>14999998 tokens left</total_tokens>\n</system-reminder>"
       audit note=None
    == pipe: per-command=True exit=0 problem=None
       is_error=False result="HELD=1\n\n<system-reminder>\n<total_tokens>14999998 tokens left</total_tokens>\n</system-reminder>"
       audit note=None
    == heredoc: per-command=True exit=0 problem=None
       is_error=False result="heredoc HELD=\n\n<system-reminder>\n<total_tokens>14999998 tokens left</total_tokens>\n</system-reminder>"
       audit note=1 of the session's 1 commands ran without taking their slot, so per-command holds are off for claude 2.1.346: its sessions hold their weight whole, as before
    == stdin-redirect: per-command=True exit=0 problem=None
       is_error=False result="# List of acceptable shells for chpass(1).\n# Ftpd will not allow users to connect who are not using\n# one of these shells.\n\n/bin/bash\n/bin/csh\n/bin/dash\n/bin/ksh\n/bin/sh\n/bin/tcsh\n/bin/zsh\
       audit note=1 of the session's 1 commands ran without taking their slot, so per-command holds are off for claude 2.1.346: its sessions hold their weight whole, as before
    == background: per-command=True exit=0 problem=None
       is_error=False result="Command running in background with ID: b8x0if1o0. Output is being written to: /private/tmp/claude-501/-private-tmp-b363r2-mYUvFR-repo/7ccfcaa0-0689-4dc0-aade-b45f7360b2f5/tasks/b8x0if1o0.output. You
       audit note=None
    == settings-env-prefix: per-command=True exit=0 problem=None
       is_error=False result="HELD=\n\n<system-reminder>\n<total_tokens>14999998 tokens left</total_tokens>\n</system-reminder>"
       audit note=1 of the session's 1 commands ran without taking their slot, so per-command holds are off for claude 2.1.346: its sessions hold their weight whole, as before
    == settings-env-timeout: per-command=True exit=0 problem=None
       is_error=False result="MAX=600000\nHELD=1\n\n<system-reminder>\n<total_tokens>14999998 tokens left</total_tokens>\n</system-reminder>"
       audit note=None

### Call 8

Command:
    cat > /tmp/b363r2.mYUvFR/dump.py <<'EOF'
    """The script a real `claude` hands its shell prefix for three call shapes, and whether
    factory.py's BASH_TOOL_RE takes it for a Bash call."""
    import json, sys, runpy
    from pathlib import Path

    WT, S = Path(sys.argv[1]), Path(sys.argv[2])
    logger = S / "logger.sh"
    logger.write_text('#!/bin/sh\nprintf "%%s" "$1" > "%s"\nexec bash -c "$1"\n' % (S / "script.txt"))
    logger.chmod(0o755)
    src = (S / "shapes.py").read_text()
    head = src[: src.index("held = ")]
    tail = '''
    for name, command in [("plain", "echo hi"), ("heredoc", "cat <<X\\nhi\\nX"), ("stdin-redirect", "cat < /etc/shells")]:
        (cfg / "settings.json").write_text(json.dumps({"env": {"CLAUDE_CODE_SHELL_PREFIX": str(S / "logger.sh")}}), encoding="utf-8")
        ns["NEXT"]["input"] = {"command": command}; ns["SEEN"].clear()
        subprocess.run(["claude", "-p", "go", "--model", "claude-sonnet-4-5", "--permission-mode", "bypassPermissions",
                        "--output-format", "stream-json", "--verbose"], cwd=repo, stdin=subprocess.DEVNULL,
                       capture_output=True, timeout=120)
        script = (S / "script.txt").read_text()
        print(f"== {name}: matches BASH_TOOL_RE={bool(f.BASH_TOOL_RE.search(script))}")
        print("   ", script[script.index("eval "):])
    server.shutdown()
    '''
    exec(compile(head + tail, "dump", "exec"))
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 9

Command:
    uv run --group dev python /tmp/b363r2.mYUvFR/dump.py "$PWD" /tmp/b363r2.mYUvFR
Exit: 0
Output:
    == plain: matches BASH_TOOL_RE=True
        eval 'echo hi' < /dev/null && pwd -P >| /tmp/claude-6446-cwd
    == heredoc: matches BASH_TOOL_RE=False
        eval 'cat <<X
    hi
    X' && pwd -P >| /tmp/claude-36c7-cwd
    == stdin-redirect: matches BASH_TOOL_RE=False
        eval 'cat < /etc/shells' && pwd -P >| /tmp/claude-2618-cwd

### Call 10

Command:
    git diff HEAD -- docs/FEATURES.md; cat .sdlc/work/363-agent-command-slots/notes.md
Exit: 0
Output:
    @@ -71,6 +71,7 @@ graph LR
     - **`worktree`**: the checkout a change is worked in, at `.claude/worktrees/NNN-slug`, so the main checkout stays clean. Specified: `guide/process.md`. Depends on: `change`.
     - **`factory`**: the optional `sdlc-factory` plugin, which builds and reviews a change with agents in rounds and lands a batch as a train. Specified: `plugins/factory/README.md`. Depends on: `change`, `gate`.
     - **`parked`**: a factory change waiting on a host resource its check said is held (the base branch's `[park] exit`), with what is held, by whom, its next retry and a deadline the host can't move; past the deadline it stops for the person.
    +- **`command-run`**: in the factory's per-command trial, the wrapper each session's `CLAUDE_CODE_SHELL_PREFIX` hands every shell command to: a Bash call holds an agent's slot of the machine's pool for as long as it runs, its output and exi

     ## Skills

    # Notes

    - [ ] Once the person's trial run (Verification 1) is green, flip per-command holds on by default
      in a change of its own: drop `COMMAND_SLOTS_TRIAL` and its fallback, and say so in the docs.
    - [ ] Save one real script Claude Code hands `CLAUDE_CODE_SHELL_PREFIX` from that run as a test
      fixture (Verification 2), so `BASH_TOOL_RE` and `_tool()` in `tests/test_machine.py` read the
      harness's real shape, not the one seen on 2.1.346 in a scratch session.
    - [ ] A Bash call whose own `timeout` the model sets still counts a slot's wait against it. The
      session's `BASH_*_TIMEOUT_MS` are raised by `COMMAND_WAIT`, but an explicit per-call timeout
      can't be. Watch the trial for a held command cut short this way.
    - [ ] The code review's timeout CHANGE was about the hook's per-call rewrite, which D7 removed.
      The same concern lives on in the item above.

### Call 11

Command:
    grep -nE '^BASH_TOOL_RE =|SHELL_PREFIX_ENV in os.environ|^def bash_timeouts' plugins/factory/scripts/factory.py; ls /tmp/b363r2.mYUvFR/host.log && wc -l /tmp/b363r2.mYUvFR/host.log; git status --short
Exit: 0
Output:
    6988:BASH_TOOL_RE = re.compile(r"\beval .* < /dev/null && pwd -P >\| \S+\s*$", re.S)
    7078:    if os.environ.get(COMMAND_SLOTS_TRIAL) != "1" or _windows() or SHELL_PREFIX_ENV in os.environ:
    7110:def bash_timeouts() -> dict[str, str]:
    /tmp/b363r2.mYUvFR/host.log
           1 /tmp/b363r2.mYUvFR/host.log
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

### Call 12

Command:
    grep -n -A30 'Per-command slots' plugins/factory/README.md | head -60
Exit: 0
Output:
    336-  timeouts (`BASH_DEFAULT_TIMEOUT_MS`, `BASH_MAX_TIMEOUT_MS`, the host's own or the tool's
    337-  defaults) are raised by those 5 minutes, so a command never has less time to run. A UI reviewer
    338-  takes its two slots around its screenshots alone. The session holds its slot whole, as before,
    339-  wherever this can't be relied on: on Windows; where the host set a `CLAUDE_CODE_SHELL_PREFIX` of
    340-  its own; where the base branch's `mode` is neither `bypassPermissions` nor `auto`, or any
    341-  settings file the session reads (the user's, the project's or a managed one) holds a Bash
    342-  permission rule; with a `claude` older than 2.1.346; or once a session's audit found a Bash call
    343-  that ran without its slot. That audit writes `sdlc-factory-command-slots-off.json` in the git
    344-  common dir, naming the `claude` version, and `agent` says so in a `note`. A newer `claude` tries
    345-  again; deleting the file does too. With no pool, neither way holds anything.
    346-  `docs/REFERENCE.md`, *The machine's share*.
    347-- **The gate queue.** Freed slots go to the waiting step first in line, never to whichever poller
    348-  wins them. A waiting step (a gate, a `check`, a `precheck` or `accept`, an agent session or, per
    349-  command, an agent's command, a UI review's screenshots) leaves a
    350-  ticket beside the slot locks in the git common dir, naming its kind and the slots it waits for,
    351-  and the line is ordered by level first: `land` (every `gate --land`, with or without `--build`, a
    352-  landing's `accept`, and an agent's landing task), then `urgent`, then `normal` (a build round's
    353-  gate, a `check`, a `precheck`, an agent, a hand gate). Each step ahead claims the free slots it
    354-  may take, up to its weight, so light steps never starve a heavy one, and one that could take none
    355-  of them claims nothing, so no step waits behind one that couldn't start. Within a level, the

### Call 13

Command:
    git diff HEAD -- docs/FEATURES.md
Exit: 0
Output:
    diff --git a/docs/FEATURES.md b/docs/FEATURES.md
    index e4a9d528..5cb0cce8 100644
    --- a/docs/FEATURES.md
    +++ b/docs/FEATURES.md
    @@ -71,6 +71,7 @@ graph LR
     - **`worktree`**: the checkout a change is worked in, at `.claude/worktrees/NNN-slug`, so the main checkout stays clean. Specified: `guide/process.md`. Depends on: `change`.
     - **`factory`**: the optional `sdlc-factory` plugin, which builds and reviews a change with agents in rounds and lands a batch as a train. Specified: `plugins/factory/README.md`. Depends on: `change`, `gate`.
     - **`parked`**: a factory change waiting on a host resource its check said is held (the base branch's `[park] exit`), with what is held, by whom, its next retry and a deadline the host can't move; past the deadline it stops for the person.
    +- **`command-run`**: in the factory's per-command trial, the wrapper each session's `CLAUDE_CODE_SHELL_PREFIX` hands every shell command to: a Bash call holds an agent's slot of the machine's pool for as long as it runs, its output and exi

     ## Skills

