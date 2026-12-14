# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ec644378-90cb-4112-8329-70444ca4d6e2
Task: review

### Call 1

Command:
    ls .sdlc/work/374-machine-holds-by-default .sdlc/work/374-machine-holds-by-default/build .sdlc/work/374-machine-holds-by-default/reviews; git log --oneline main..HEAD; git diff --stat main...HEAD; echo "$SDLC_CPUS"
Exit: 0
Output:
    ls: .sdlc/work/374-machine-holds-by-default/reviews: No such file or directory
    .sdlc/work/374-machine-holds-by-default:
    build
    checks.md
    intent.md
    notes.md
    plan.md
    runs
    spec.md

    .sdlc/work/374-machine-holds-by-default/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    1

### Call 2

Command:
    cat .sdlc/work/374-machine-holds-by-default/build/round-1.gate.md .sdlc/work/374-machine-holds-by-default/build/round-1.md .sdlc/work/374-machine-holds-by-default/notes.md; ls .sdlc/decisions.md .sdlc/work/374-machine-holds-by-default/decisions.md; git diff --stat HEAD~5 HEAD | tail -5
Exit: 0
Output:
      its one argument (`"$1"`) to a numbered file, then ran it with `exec bash -c "$1"`.
    - `CLAUDE_CODE_SHELL_PREFIX=<scratch>/prefix.sh claude -p --model haiku --allowedTools Bash
      --max-turns 6 "<run three Bash calls verbatim: echo captured; cat <<'EOF' … EOF; cat <
      input.txt>"`, from the scratch folder, which held an `input.txt`.
    - It handed the prefix eight scripts: the person's own hooks (no Bash call, so unheld, as
      `_run_unheld()` expects) and the three Bash calls. The three were kept as `plain.txt`,
      `heredoc.txt` and `redirect.txt`, with the shell snapshot's path swapped for `@SNAPSHOT@` and
      the cwd file's for `@CWD_FILE@`, nothing else changed.
    - What they show: a plain call carries ` < /dev/null`; the heredoc and the `< input.txt` calls
      don't, as 2026-12-14-10 said, and the old `BASH_TOOL_RE` matched only the plain one.

    The same capture also showed the harness runs a user's own `PreToolUse`/`SessionStart` hooks
    through the prefix, unheld, so a host's hooks run as they did.
    ls: .sdlc/decisions.md: No such file or directory
    ls: .sdlc/work/374-machine-holds-by-default/decisions.md: No such file or directory
     tests/test_metrics.py                              |   58 +
     tests/test_prompts.py                              |   18 +
     tests/test_retro.py                                |  196 +++
     tests/test_sdlc.py                                 |   53 +
     91 files changed, 1595 insertions(+), 4409 deletions(-)

### Call 3

Command:
    git status --short; git diff HEAD --stat; git log --oneline -3
Exit: 0
Output:
     M tests/test_hand_gate.py
     M tests/test_machine.py
    ?? .sdlc/work/374-machine-holds-by-default/
    ?? tests/fixtures/shell-prefix/
     AGENTS.md                             |  21 +-
     docs/CONTRIBUTING.md                  |   7 +-
     docs/FEATURES.md                      |   3 +-
     docs/REFERENCE.md                     |  22 ++-
     plugins/factory/README.md             |  34 ++--
     plugins/factory/scripts/factory.py    | 192 ++++++++++++++----
     plugins/factory/skills/build/SKILL.md |   4 +-
     scripts/sdlc.py                       | 101 ++++++++--
     tests/conftest.py                     |  18 +-
     tests/test_gate_queue.py              |   4 +-
     tests/test_hand_gate.py               | 115 +++++++++++
     tests/test_machine.py                 | 354 +++++++++++++++++++++++++++++++---
     12 files changed, 758 insertions(+), 117 deletions(-)
    4b8ad63d Close 372-record-the-machine
    c3b5c6e2 Record the machine each change ran on, so the retrospective compares durations like with like
    1358bf70 Close 371-undone-notes-as-nits

### Call 4

Command:
    git diff HEAD -- plugins scripts tests/conftest.py
Exit: 0
Output:
    @@ -307,11 +307,10 @@ spec.
       from one pool of machine slots, the base branch's `[machine] slots` (unset, the usable cores),
       before it starts: a gate (a build round's, a landing's, with or without `--build`) and a `check`
       three quarters of the pool, divided by `gate_jobs` when the base branch still sets it (one gate on
    -  its fixed weight at a time by default); a `precheck` or `accept` the same; an agent session one
    -  slot, held for its whole session (a UI reviewer two, its screenshots included). As a trial, which the person turns
    -  on by starting the factory with `SDLC_FACTORY_COMMAND_SLOTS=1` until a real run confirms it, an
    -  agent's slot is taken by each Bash call its session runs, not by the session (*Per-command
    -  slots*, below). The weights are the plugin's; no key sets one. A gate on its fixed weight holds
    +  its fixed weight at a time by default); a `precheck` or `accept` the same; an agent one slot
    +  (a UI reviewer two). Agents hold per command by default: an agent's slot is taken by each Bash
    +  call its session runs, for as long as it runs, not by the session while it thinks (*Per-command
    +  slots*, below); only where that can't be relied on does the session hold its slot whole. The weights are the plugin's; no key sets one. A gate on its fixed weight holds
       one of the pool's first `gate_jobs` slots, its turn, and takes the rest of its weight from any
       slot, so one such gate more than `gate_jobs` waits, and an agent left anywhere in the pool never
       holds a gate back from the rest of it. Agents together never hold more than the pool less a gate's weight plus one, so a
    @@ -327,7 +326,9 @@ spec.
       the machine's slots, and a `precheck` or `accept` refuses, these three recording nothing. An
    ...
    </persisted-output>

### Call 5

Command:
    git diff HEAD -- plugins/factory/scripts/factory.py
Exit: 0
Output:
    +    return 0
    +
    +
    +@command(
    +    "command-timeout",
    +    "raise a per-command session's Bash call's own timeout by its wait for a slot (a hook)",
    +    arg("--max", type=int, help="the session's raised BASH_MAX_TIMEOUT_MS, the cap"),
    +)
    +def cli_command_timeout(root: Path, args) -> int:
    +    try:
    +        text = sys.stdin.read()
    +    except (OSError, ValueError):
    +        return 0
    +    cap = args.max if args.max else int(bash_timeouts()["BASH_MAX_TIMEOUT_MS"])
    +    return cmd_command_timeout(text, cap)
    +
    +
     def bash_timeouts() -> dict[str, str]:
         """The Bash tool's timeouts a per-command session is given (R7): the host's own (from this
         process's environment) or the tool's defaults, each raised by `COMMAND_WAIT`, so a command

### Call 6

Command:
    git diff HEAD -- scripts/sdlc.py tests/conftest.py
Exit: 0
Output:
    +
    +
     @pytest.fixture(autouse=True)
     def no_command_slots(monkeypatch) -> None:
    -    """A test never takes per-command holds unasked (363): they are a trial the person turns on
    -    with `SDLC_FACTORY_COMMAND_SLOTS=1` (the script's `COMMAND_SLOTS_TRIAL`), so a developer's own
    -    trial never reaches a test, nor a session's `CLAUDE_CODE_SHELL_PREFIX`; a test of
    -    per-command holds sets the switch itself."""
    -    monkeypatch.delenv("SDLC_FACTORY_COMMAND_SLOTS", raising=False)
    +    """A test never takes per-command holds unasked, nor runs `claude --version` (374 R3): per
    +    command is the default (363), so each loaded `factory.py`'s `_claude_version()` gives no
    +    version, and every session falls back to its whole-session hold; nor does a session's
    +    `CLAUDE_CODE_SHELL_PREFIX` reach a test. A test of per-command holds stands in its own
    +    version (`slots_on`)."""
         monkeypatch.delenv("CLAUDE_CODE_SHELL_PREFIX", raising=False)
    +    for script in _factory_scripts():
    +        monkeypatch.setattr(script, "_claude_version", lambda: None)


     def _scripts_that_read_memory() -> list[ModuleType]:

### Call 7

Command:
    grep -n -- '--settings\|hook_settings\|def command_slots\|def agent_argv\|argv = \[' plugins/factory/scripts/factory.py | head -30; grep -n 'def test_a_per_command_session_raises_its_calls_timeouts' -A50 tests/test_machine.py; grep -n 'def slots_on\|def _pool\b\|def _pool(' -A25 tests/test_machine.py | head -60
Exit: 0
Output:
    1873-    user.mkdir()
    1874-    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(user))
    1875-    managed = tmp_path / "managed"
    1876-    managed.mkdir()
    1877-    monkeypatch.setattr(factory, "MANAGED_SETTINGS", {"darwin": managed, "linux": managed})
    1878-    monkeypatch.setattr(factory, "_claude_version", lambda: NEW)
    1879-    monkeypatch.setattr(factory, "_windows", lambda: False)
    1880-    return {"user": user, "managed": managed}
    1881-
    1882-
    1883-def _seen_in_session(root: Path, monkeypatch) -> list[dict]:
    1884-    """Stand in for `_claude()`, noting what the session would see: its hold, and the holds."""
    1885-    seen: list[dict] = []
    1886-
    1887-    def session(argv, cwd):
    1888-        seen.append(
    1889-            {
    1890-                "weight": factory.AGENT_HOLD["weight"],
    1891-                "commands": factory.AGENT_HOLD.get("commands"),
    1892-                "holds": _holds(root),

### Call 8

Command:
    sed -n 8800,8840p plugins/factory/scripts/factory.py; sed -n 8995,9010p plugins/factory/scripts/factory.py; sed -n 10464,10480p plugins/factory/scripts/factory.py; grep -n 'quoteShellPrefix\|shlex.quote' plugins/factory/scripts/factory.py | head; command -v claude; claude --version
Exit: 0
Output:
                    f.write(session + "\n")
            model = model_for(role, cfg, 2, "full")
            argv = ["claude", "-p", seed_spec_prompt(main, folder, words, recheck)]
            argv += ["--agent", f"sdlc-factory:{role}", "--model", model]
            argv += ["--permission-mode", cfg["mode"], "--output-format", "stream-json", "--verbose"]
            argv += [how, session]
            tagged = {"purpose": purpose_of("spec", role, None, 1, None, cost_rows(folder)),
                      "task": "spec", "round": None}  # fmt: skip
            started = _utc_now()
            code, replies, problem, figures, *_ = _claude(argv, main)
            note = AGENT_HOLD.get("note")
        if figures:
            record_cost(folder, session, role, model, figures, started, _utc_now(), tagged)
        out = {"seed": seed, "task": "spec", "role": role, "model": model, "session": session,
               "to": (folder / SPEC_DRAFT).relative_to(main).as_posix(), "exit": code}  # fmt: skip
        if note:
            out["note"] = note
    7935:    script = shlex.quote(FACTORY_SCRIPT.as_posix())
    <home>/.nvm/versions/node/v20.0.0/bin/claude
    2.1.346 (Claude Code)

### Call 9

Command:
    printf '%s' '{"tool_name":"Bash","tool_input":{"command":"make","timeout":1000}}' | uv run --quiet --script plugins/factory/scripts/factory.py command-timeout --max 900000
Exit: 0
Output:
    {"hookSpecificOutput": {"hookEventName": "PreToolUse", "updatedInput": {"command": "make", "timeout": 301000}}}

### Call 10

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, json, subprocess, tempfile
    from pathlib import Path

    spec = importlib.util.spec_from_file_location("factory", "plugins/factory/scripts/factory.py")
    factory = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(factory)

    with tempfile.TemporaryDirectory() as tmp:
        common = Path(tmp) / "my projects" / "repo" / ".git"
        common.mkdir(parents=True)
        hook = common / factory.COMMAND_TIMEOUT_HOOK.format("abc123")
        hook.write_text(factory.command_timeout_hook(900000), encoding="utf-8", newline="\n")
        hook.chmod(0o700)
        command = json.loads(factory.hook_settings(hook))["hooks"]["PreToolUse"][0]["hooks"][0]["command"]
        call = json.dumps({"tool_name": "Bash", "tool_input": {"command": "make", "timeout": 1000}})
        done = subprocess.run(["sh", "-c", command], input=call, capture_output=True, encoding="utf-8")
        print("command:", command)
        print("exit:", done.returncode)
        print("stdout:", done.stdout)
        print("stderr:", done.stderr)
    EOF
Exit: 0
Output:
    command: <tmp>/tmpq10bpq99/my projects/repo/.git/sdlc-factory-command-timeout-abc123.sh
    exit: 127
    stdout:
    stderr: sh: <tmp>/tmpq10bpq99/my: No such file or directory

### Call 11

Command:
    uv run --group dev pytest -q tests/test_machine.py tests/test_hand_gate.py -k 'heredoc_command_holds or redirected_command_holds or captured_prefix_scripts or per_command_session_raises or fallback_session_has_no_timeout or test_command_timeout or command_slots_fall_back or command_slots_are_on or suite_never_reads or main_checkouts_settings or every_settings_source or settings_env_prefix or settings_file_is_read or hand_built_change_that_waits or hand_gates_slots_count or hand_gates_wait_shows or hold_copies_are'
Exit: 0
Output:
    ..................................................................       [100%]
    66 passed, 355 deselected in 10.62s

### Call 12

Command:
    git diff HEAD -- AGENTS.md docs plugins/factory/README.md plugins/factory/skills
Exit: 0
Output:
    +  project's, from a linked worktree the main checkout's, or a managed one) holds a Bash permission
    +  rule; with a `claude` older than 2.1.346; or once a session's audit found a Bash call
       that ran without its slot. That audit writes `sdlc-factory-command-slots-off.json` in the git
       common dir, naming the `claude` version, and `agent` says so in a `note`. A newer `claude` tries
       again; deleting the file does too. With no pool, neither way holds anything.
    diff --git a/plugins/factory/skills/build/SKILL.md b/plugins/factory/skills/build/SKILL.md
    index b49090b5..11377d41 100644
    --- a/plugins/factory/skills/build/SKILL.md
    +++ b/plugins/factory/skills/build/SKILL.md
    @@ -124,8 +124,8 @@ the full depth, runs full, and a run never lightens. `verdicts` reports it each
     runs the base branch's `[commands] check` (never the change's own copy of the config) in the
     change's worktree, or its `commands.round_check` when it names one, a check of what the round
     changed (the landing's gate still runs `check`), and a red one sends the builder back, at most twice a round; a third red gate
    -stops the change. Every heavy step from every worktree, gates and agent sessions (or, in the
    -per-command trial, agents' commands) alike, takes its
    +stops the change. Every heavy step from every worktree, gates and agent sessions (agents'
    +commands, per command) alike, takes its
     weight from the base branch's pool of machine slots (`config` and `start` show it as `machine`,
     by default the usable cores), so a step may print that it is waiting for slots; its wait is not
     in its time. `verdicts` reports it (`gate`: its command, this round's fails, and the verdict on

### Call 13

Command:
    git grep -n -i -w trial -- plugins docs AGENTS.md scripts tests
Exit: 0
Output:
    docs/REFERENCE.md:2133:`Sdlc-Rework` counts the trial and error inside the change (the spec or plan
    scripts/metrics.py:1510:# Not retro's `rework` (a later change fixing this one): the trial and error inside one change, the
    scripts/metrics.py:1511:# happy path it measures against, and spikes, deliberate trial and error reported apart.
    scripts/metrics.py:1535:    coming back from it, is the spike's own trial and error."""
    scripts/metrics.py:1559:    """Trial and error inside the change, outside its spikes. Without events (no transcripts)

### Call 14

Command:
    printf '%s' '{"tool_name":"Bash","tool_input":{"command":"make","timeout":1000}}' | uv run --quiet --script plugins/factory/scripts/factory.py command-timeout --max 900000
Exit: 0
Output:
    {"hookSpecificOutput": {"hookEventName": "PreToolUse", "updatedInput": {"command": "make", "timeout": 301000}}}

