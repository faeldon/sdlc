# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 51ffc30a-fe0c-4097-a8a7-44845f472f3f
Task: land-review

### Call 1

Command:
    ls .sdlc/work/363-agent-command-slots .sdlc/work/363-agent-command-slots/build .sdlc/work/363-agent-command-slots/reviews/* && git diff --stat f7e0d12cf6ef13f77a411fb422f2a41b57001837...HEAD && git log --oneline f7e0d12cf6ef13f77a411fb422f2a41b57001837..HEAD && echo SDLC_CPUS=$SDLC_CPUS
Exit: 0
Output:
     .../runs/reviewer-test.sessions                    |    2 +
     .../363-agent-command-slots/runs/spec-draft.md     |  180 ++
     .../363-agent-command-slots/runs/spec-questions.md |   18 +
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/363-agent-command-slots/runs/step.md    |    6 +
     .sdlc/work/363-agent-command-slots/spec.md         |  180 ++
     AGENTS.md                                          |    8 +-
     docs/CONTRIBUTING.md                               |    4 +-
     docs/FEATURES.md                                   |    1 +
     docs/REFERENCE.md                                  |   24 +-
     plugins/factory/README.md                          |   80 +-
     plugins/factory/scripts/factory.py                 |  447 +++-
     plugins/factory/skills/build/SKILL.md              |    3 +-
     tests/conftest.py                                  |   10 +
     tests/test_gate_queue.py                           |   42 +
     tests/test_machine.py                              |  747 ++++++
     tests/test_modules.py                              |    5 +-
     60 files changed, 9392 insertions(+), 56 deletions(-)
    89da0181 Charge machine slots for an agent's commands, not its whole session
    SDLC_CPUS=1

### Call 2

Command:
    cat .sdlc/work/363-agent-command-slots/build/round-2.gate.md | head -50; ls .sdlc/work/363-agent-command-slots/reviews/land-1
Exit: 0
Output:
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
          ❯ agents: sdlc:reviewer
          ❯ agents: sdlc:security
          ❯ agents: sdlc:ui
          ❯ agents: sdlc:ux

        Hosts not read for: hooks (1), skills (17)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/363-agent-command-slots. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        About these checks:

          ❯ This folder also holds a marketplace manifest. The plugin directory treats such a folder as a plugin, so these checks cover only the plugin in this folder. To check another plugin that the marketplace lists, run validate on that plu

### Call 3

Command:
    git diff f7e0d12cf6ef13f77a411fb422f2a41b57001837...HEAD -- plugins/factory/scripts/factory.py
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
    @@ -5400,6 +5401,7 @@ def _take_place(
     def machine_slots(
         root: Path, machine: dict, change: str, kind: str = "gate", level: str = "normal",
         held: int = 0, *, step: str | None = None, record: Path | None = None,
    +    wait: float | None = None,
     ) -> Iterator[tuple[int | None, float]]:  # fmt: skip
         """Hold a step's weight in the machine's pool for the `with` block (355 R4), waiting its turn
         in the queue (309) and until the machine reports no memory pressure, and yield the first slot
    @@ -5412,7 +5414,8 @@ def machine_slots(
         under pressure are let go at once and memory read again every `MEMORY_POLL` (237 R8, R10), by
    ...
    </persisted-output>

### Call 4

Command:
    cat .sdlc/work/363-agent-command-slots/build/round-2.md .sdlc/work/363-agent-command-slots/notes.md .sdlc/work/363-agent-command-slots/reviews/round-2/verified.md
Exit: 0
Output:
      The same concern lives on in the item above.

    - [x] code: [correctness] plugins/factory/scripts/factory.py:6988: `BASH_TOOL_RE` requires `< /dev/null && pwd -P >|`, but Claude Code 2.1.346 leaves out `< /dev/null` for a command with a heredoc or its own `<` redirect. It sends `eval '…'
    - [x] code: [correctness] plugins/factory/scripts/factory.py:7036: `settings_sources()` reads `.claude/settings.json` and `settings.local.json` under the session's worktree only. The harness changelog says worktrees share the main checkout'
    - [x] test: tests/test_machine.py:1780: D6's "every settings source the session reads" is only partly tested: dropping the project's `.claude/settings.json` (where a repo commits its `deny` rules), the user's `settings.local.json` or the ma
    - [x] behaviour: plugins/factory/scripts/factory.py:6988: a Bash call with a heredoc (`cat <<X … X`) or a stdin redirect (`cat < /etc/shells`) runs with no slot, so the audit writes the off-marker and per-command holds end for that `claude`
    - [x] behaviour: plugins/factory/scripts/factory.py:7078: a host that sets `CLAUDE_CODE_SHELL_PREFIX` in a settings file's `env` doesn't get the fallback (D11, R1), because only `os.environ` is checked. The session takes per-command holds,
    - KEPT: code: C1: plugins/factory/scripts/factory.py:6988: `BASH_TOOL_RE` requires `< /dev/null`, which Claude Code leaves off heredoc and `< file` calls, so they run without a slot, aren't logged and end per-command holds. Make the redirec
    - KEPT: code: C2: plugins/factory/scripts/factory.py:7036: `settings_sources()` misses the main checkout's `.claude/settings.local.json` (and `settings.json`) when the session runs in a linked worktree, so a Bash rule there doesn't trigger
    - KEPT: test: C3: tests/test_machine.py:1780: no test would fail if the project's `settings.json`, the user's `settings.local.json`, `managed-settings.json` or the `~/.claude` default were dropped from the sources D6 reads. Add a case for e
    - KEPT: behaviour: C4: plugins/factory/scripts/factory.py:6988: heredoc and stdin-redirect Bash calls run with no slot and switch per-command holds off, against R5 and Verification 1. This is the same defect as C1, so one fix covers both.
    - KEPT: behaviour: C5: plugins/factory/scripts/factory.py:7078: a `CLAUDE_CODE_SHELL_PREFIX` set in a settings file's `env` doesn't trigger the D11 fallback, because only `os.environ` is checked.

    ## Notes

    - **C1 and C4, confirmed on my own shell:** this is Claude Code 2.1.346. A plain command was wrapped as `eval '…' < /dev/null && pwd -P >| …`. A heredoc command was wrapped as `eval '…' && pwd -P >| …`, which the regex at line 6988 can't ma
    - **C2, not confirmed in a live session:** I relied on the harness changelog. It says project configs are shared across worktrees of a repository, and that "always allow" rules are saved at the repository root so they persist across worktre
    - **C3:** the only Bash-rule cases in `tests/test_machine.py` use the user's `settings.json`, the project's `settings.local.json` and a `managed-settings.d` file. The `slots_on` cases set `CLAUDE_CONFIG_DIR`.
    - **C5:** I confirmed from the code that only `os.environ` is checked. That a settings `env` prefix replaces the factory's comes from the behaviour reviewer's run, which I didn't repeat.
    - **What I ran:** read-only `git`, `grep`, `sed` and `ps` commands, and `claude --version`. I ran no tests and not the gate. `build/round-2.gate.md` records PASS with `Scope: round`, and its saved tail shows no test count.

### Call 5

Command:
    git diff f7e0d12cf6ef13f77a411fb422f2a41b57001837...HEAD -- plugins/factory/README.md docs/REFERENCE.md tests/conftest.py; grep -n "command-run\|command-hook" -r plugins docs tests/test_machine.py | head -60; claude --version
Exit: 0
Output:
    plugins/factory/scripts/factory.py:6985:# Each session's held calls, one line each, in the git common dir: written by `command-run`, read
    plugins/factory/scripts/factory.py:6989:COMMAND_PREFIX = "sdlc-factory-command-run-{}.sh"
    plugins/factory/scripts/factory.py:6990:COMMAND_PREFIX_RE = re.compile(r"^sdlc-factory-command-run-[0-9a-f]+\.sh$")
    plugins/factory/scripts/factory.py:7104:    that hands the script Claude Code gives it to this very file's `command-run`, for the plan's
    plugins/factory/scripts/factory.py:7105:    change, its level, its folder and the session's `log`, so the wrapper, `command-run` and the
    plugins/factory/scripts/factory.py:7109:             "command-run", "--root", str(plan["root"]), "--change", plan["change"],
    plugins/factory/scripts/factory.py:7163:    stream shows ran (`ran_shell_calls()`) against the lines `command-run` wrote in its `log`.
    plugins/factory/scripts/factory.py:7222:    """The argv that runs a script Claude Code handed `command-run` (R5): in the shell the Bash
    plugins/factory/scripts/factory.py:7307:    "command-run",
    docs/FEATURES.md:74:- **`command-run`**: in the factory's per-command trial, the wrapper each session's `CLAUDE_CODE_SHELL_PREFIX` hands every shell command to: a Bash call holds an agent's slot of the machine's pool for as long as it runs,
    tests/test_machine.py:1474:# to `command-run`, which holds one agent slot for a Bash call's life; where that can't be relied
    tests/test_machine.py:1515:# ---------------------------------------------------------------- R5: command-run holds a slot
    tests/test_machine.py:1535:    """R5: `command-run` exits with the command's own exit code."""
    tests/test_machine.py:1559:    """R5: the script runs in `command-run`'s own working directory, the one Claude Code's shell
    tests/test_machine.py:1648:    """R7: with the agents' room full past `COMMAND_WAIT`, the command never runs: `command-run`
    tests/test_machine.py:1906:    `command-run` for the change, its level, its folder and a log of its own; the session holds
    tests/test_machine.py:1929:    assert words[3:7] == ["--quiet", "--script", str(factory.FACTORY_SCRIPT), "command-run"]
    tests/test_machine.py:1941:    Bash tool's script its one argument), runs the real `factory.py command-run`: the command's
    tests/test_machine.py:2134:    """The log the session's wrapper, named in `env`, has `command-run` write."""
    2.1.346 (Claude Code)

### Call 6

Command:
    cat .sdlc/work/363-agent-command-slots/decision.md; cat .sdlc/work/363-agent-command-slots/entries.md; cat .sdlc/work/363-agent-command-slots/runs/held.md .sdlc/work/363-agent-command-slots/runs/land-step.md .sdlc/work/363-agent-command-slots/build/land-accept.md; grep -n "behaviour" .sdlc/work/363-agent-command-slots/findings.md
Exit: 0
Output:
        (no output)

    ## Attempt 2

    Verdict: PASS
    Build: 89da0181b8bcfae4
    By: train

    - The feature map lists command-run: exit 0, passed
        (no output)
    16:> their findings' `By:` is `ship-security`, `ship-behaviour`, `ship-ui` or `ship-ux`, counted as
    17:> ship's own (`passes=` says how many). A behaviour check that ran ends the file with an
    91:Class: behaviour review, round 1
    93:By: behaviour
    100:Class: behaviour review, round 1
    102:By: behaviour
    292:Class: behaviour review, round 2
    294:By: behaviour
    301:Class: behaviour review, round 2
    303:By: behaviour

### Call 7

Command:
    sed -n 6960,7320p plugins/factory/scripts/factory.py
Exit: 0
Output:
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

### Call 8

Command:
    cat .sdlc/work/363-agent-command-slots/build/round-2.gate.md | head -20 | grep Build; git log --oneline -8 f7e0d12cf6ef13f77a411fb422f2a41b57001837; git diff f7e0d12cf6ef13f77a411fb422f2a41b57001837...HEAD -- plugins/factory/scripts/factory.py | sed -n '/^@@/p'; grep -n "_claude(\|agent_hold(\|command_audit(\|machine_slots(" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:6965:# audit of its stream found (R11). What `_claude()` tells the session, and how it starts it.
    plugins/factory/scripts/factory.py:6982:# Written only by the audit (`command_audit()`, R11) when a session's command ran unheld: the
    plugins/factory/scripts/factory.py:7018:    when it won't run or read (R1). Run beside `_claude()` alone, on `agent`'s path."""
    plugins/factory/scripts/factory.py:7161:def command_audit(plan: dict, log: Path, done: object) -> str | None:
    plugins/factory/scripts/factory.py:7190:def agent_hold(
    plugins/factory/scripts/factory.py:7194:    """`machine_slots()` for an agent session (355 R4), its wait recorded in `record`, the change
    plugins/factory/scripts/factory.py:7198:    for `_claude()`. Under the fallback it holds `kind`'s weight for the whole session, as
    plugins/factory/scripts/factory.py:7204:    with machine_slots(
    plugins/factory/scripts/factory.py:7239:    """`machine_slots()` for one of an agent's commands (R5): an agent's weight, kind `agent`,
    plugins/factory/scripts/factory.py:7242:    with machine_slots(
    plugins/factory/scripts/factory.py:8241:            agent_hold(
    plugins/factory/scripts/factory.py:8262:                    machine_slots(
    plugins/factory/scripts/factory.py:8330:        # A stand-in for `_claude()` may give four values: no stream, so no record (R6).
    plugins/factory/scripts/factory.py:8331:        code, replies, problem, figures, *streamed = _claude(argv, root)
    plugins/factory/scripts/factory.py:8348:    # answered after the verdict never replaces it (`holds()`). `replies[-1]` is safe: `_claude()`
    plugins/factory/scripts/factory.py:8493:        with agent_hold(main, cfg["machine"], f"autopilot-{task}"):
    plugins/factory/scripts/factory.py:8503:            code, replies, problem, figures, *_ = _claude(argv, main)
    plugins/factory/scripts/factory.py:8941:        with machine_slots(
    plugins/factory/scripts/factory.py:9883:        hold.enter_context(agent_hold(main, cfg["machine"], f"seed-{seed}"))
    plugins/factory/scripts/factory.py:9905:        code, replies, problem, figures, *_ = _claude(argv, main)

### Call 9

Command:
    sed -n 1470,1520p tests/test_machine.py; sed -n 1895,2000p tests/test_machine.py; grep -n "^def test_\|^def slots_on\|^def _tool\|^def _" tests/test_machine.py | awk -F: '$1>1470'
Exit: 0
Output:
    1882:def _real_session(monkeypatch, stdout: str = "", during=None) -> list[dict]:
    1901:def test_a_session_is_given_its_command_wrapper_as_its_shell_prefix(
    1937:def test_a_sessions_wrapper_runs_a_bash_call_through_the_real_script(
    1967:def test_a_fallback_session_has_no_prefix(tmp_path, monkeypatch) -> None:
    1987:def test_a_sessions_bash_timeouts_make_room_for_the_wait(
    2002:def test_only_a_sessions_own_prefix_is_kept_from_what_it_runs(monkeypatch, tmp_path) -> None:
    2015:def test_a_gate_never_waits_behind_a_thinking_session(
    2048:def _ui_change(tmp_path: Path, monkeypatch) -> Path:
    2057:def test_a_ui_reviews_hold_covers_only_its_screenshots(
    2080:def test_a_ui_reviews_screenshots_wait_for_their_two_slots(
    2098:def _event(kind: str, block: dict, parent: str | None = None) -> str:
    2104:def _call(ident: str, name: str = "Bash", parent: str | None = None) -> str:
    2109:def _result(ident: str, text: str, error: bool, parent: str | None = None) -> str:
    2114:def test_the_audit_counts_the_shell_calls_that_ran() -> None:
    2133:def _wrapper_log(env: dict) -> Path:
    2140:def _audited(root: Path, capsys, monkeypatch, short: int) -> dict:
    2158:def test_an_unheld_command_turns_command_slots_off(tmp_path, capsys, monkeypatch, slots_on) -> None:
    2170:def test_a_session_whose_commands_were_all_held_leaves_no_marker(
    2180:def test_a_failed_session_still_removes_its_log_and_wrapper(
    2202:def test_sessions_outside_a_change_report_the_audits_note(tmp_path, capsys, monkeypatch, which):

### Call 10

Command:
    d=$(mktemp -d /tmp/b363l1.XXXXXX) && cat > $d/e2e.py <<'EOF'
    import importlib.util, os, shlex, subprocess, sys, json
    from pathlib import Path
    repo, tmp = Path(sys.argv[1]), Path(sys.argv[2])
    spec = importlib.util.spec_from_file_location("factory", repo / "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); sys.modules["factory"] = f; spec.loader.exec_module(f)
    os.environ["CLAUDE_CONFIG_DIR"] = str(tmp / "cfg")
    os.environ.pop("CLAUDE_CODE_SHELL_PREFIX", None)
    root = tmp / "host"; (root / ".sdlc/work/001-x/runs").mkdir(parents=True)
    (root / ".sdlc/config.toml").write_text("[machine]\nslots = 4\n")
    (root / ".sdlc/factory.toml").write_text('mode = "bypassPermissions"\n') if False else None
    (root / ".sdlc/config.toml").write_text('[machine]\nslots = 4\n')
    g = lambda *a: subprocess.run(["git", "-C", str(root), *a], check=True, capture_output=True)
    g("init", "-b", "main"); g("add", "."); g("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-m", "i")
    cfg = f.load_config(root)[0]
    print("mode", cfg["mode"], "slots", cfg["machine"]["slots"])
    for trial in ("", "1"):
        os.environ[f.COMMAND_SLOTS_TRIAL] = trial
        plan = f.command_slots(root, "001-x", "normal", root / ".sdlc/work/001-x")
        print("trial=%r plan=%s" % (trial, "per-command" if plan else "fallback"))
    common = root / ".git"
    def fake(argv, *a, **kw):
        env = kw.get("env") or {}
        prefix = env.get("CLAUDE_CODE_SHELL_PREFIX")
        print(" session prefix:", bool(prefix), "MACHINE_HELD:", env.get("SDLC_MACHINE_HELD"))
        if prefix:
            e = {k: v for k, v in os.environ.items() if k not in ("VIRTUAL_ENV",)}
            for name, script in [("plain", "eval 'echo held=$SDLC_MACHINE_HELD cpus=$SDLC_CPUS; exit 3' < /dev/null && pwd -P >| /dev/null"),
                                 ("hook", "echo held=${SDLC_MACHINE_HELD:-none}")]:
                r = real([prefix, script], cwd=root, capture_output=True, encoding="utf-8", env=e, timeout=90)
                print(" ", name, "exit", r.returncode, "out", r.stdout.strip(), "err", r.stderr.strip())
            for p in common.glob("sdlc-factory-command-log-*"):
                print("  log lines", len(p.read_text().splitlines()))
        return real(["true"], capture_output=True, encoding="utf-8")
    real = subprocess.run
    m = cfg["machine"]
    with f.agent_hold(root, m, "001-x", record=root / ".sdlc/work/001-x"):
        def run(argv, *a, **kw):
            if argv[0] == "claude" and "-p" in argv:
                return fake(argv, *a, **kw)
            return real(argv, *a, **kw)
        f.subprocess.run = run
        try: f._claude(["claude", "-p", "x"], root)
        finally: f.subprocess.run = real
    print("note", f.AGENT_HOLD.get("note"))
    print("left", sorted(p.name for p in common.glob("sdlc-factory-command*")))
    EOF
    echo $d; uv run --group dev python $d/e2e.py "$PWD" $d
Exit: 0
Output:
    /tmp/b363l1.r3KTfX
    mode auto slots 10
    trial='' plan=fallback
    trial='1' plan=per-command
     session prefix: True MACHINE_HELD: None
      plain exit 3 out held=1 cpus=1 err
      hook exit 0 out held=none err
      log lines 1
    note None
    left []

### Call 11

Command:
    uv run --group dev pytest -q -n 1 tests/test_machine.py -k "command or slots or session or wrapper or prefix or audit or ui_review" 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .............................................................            [100%]
    61 passed in 17.29s

### Call 12

Command:
    uv run --group dev pytest -q -n 1 tests/test_machine.py -k "command or slots or session or wrapper or prefix or audit or ui_review"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .............................................................            [100%]
    61 passed in 16.71s

### Call 13

Command:
    uv run --group dev pytest -q -n 1 tests/test_gate_queue.py::test_the_board_counts_a_commands_hold tests/test_modules.py tests/test_windows.py tests/test_feature_map.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 17%]
    ........................................................................ [ 35%]
    ........................................................................ [ 52%]
    ........................................................................ [ 70%]
    ........................................................................ [ 87%]
    ..................................................                       [100%]
    410 passed in 51.73s

### Call 14

Command:
    d=/tmp/b363l1.r3KTfX; rm -rf $d/host; uv run --group dev python $d/e2e.py "$PWD" $d
Exit: 0
Output:
    mode auto slots 10
    trial='' plan=fallback
    trial='1' plan=per-command
     session prefix: True MACHINE_HELD: None
      plain exit 3 out held=1 cpus=1 err
      hook exit 0 out held=none err
      log lines 1
    note None
    left []

