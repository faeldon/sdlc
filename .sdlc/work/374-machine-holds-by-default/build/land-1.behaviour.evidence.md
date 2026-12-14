# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e48aa7d3-489d-4fcd-9337-72e8a295e53d
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/374-machine-holds-by-default; ls .sdlc/work/374-machine-holds-by-default .sdlc/work/374-machine-holds-by-default/*/ ; git diff --stat f74603be334524e078e93414e3c2ea7b636e8193...HEAD; echo $SDLC_CPUS
Exit: 0
Output:
     .../work/374-machine-holds-by-default/runs/step.md |    6 +
     .sdlc/work/374-machine-holds-by-default/spec.md    |  129 +
     AGENTS.md                                          |   21 +-
     docs/CONTRIBUTING.md                               |    7 +-
     docs/FEATURES.md                                   |    3 +-
     docs/REFERENCE.md                                  |   34 +-
     plugins/factory/README.md                          |   47 +-
     plugins/factory/scripts/factory.py                 |  193 +-
     plugins/factory/skills/build/SKILL.md              |    4 +-
     scripts/sdlc.py                                    |  101 +-
     tests/conftest.py                                  |   18 +-
     tests/fixtures/shell-prefix/captured.json          |   10 +
     tests/fixtures/shell-prefix/heredoc.txt            |    3 +
     tests/fixtures/shell-prefix/plain.txt              |    1 +
     tests/fixtures/shell-prefix/redirect.txt           |    1 +
     tests/test_gate_queue.py                           |    4 +-
     tests/test_hand_gate.py                            |  149 +
     tests/test_machine.py                              |  365 ++-
     62 files changed, 6279 insertions(+), 131 deletions(-)
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/374-machine-holds-by-default/.sdlc/work/374-machine-holds-by-default; cat intent.md spec.md checks.md
Exit: 0
Output:
    ## Problem

    363-agent-command-slots made an agent session's shell commands, not the whole session, hold its
    weight of the machine's pool: `factory.py agent` gives the session `CLAUDE_CODE_SHELL_PREFIX`
    naming a wrapper (`command_prefix()`), so each Bash call runs through `command-run` and holds the
    weight only while it runs. It left that behind a trial switch: `command_slots()` returns None, and
    the session holds its weight for its whole life as before, unless the factory's own process is
    started with `SDLC_FACTORY_COMMAND_SLOTS=1` (`COMMAND_SLOTS_TRIAL`, D7). No run has set it, so
    every factory session still holds its slots while it only thinks, and a gate or a second change
    waits on slots nobody is using. The person has decided to turn per-command holds on by default in
    this change, without the trial first (2026-12-14-7), so the gaps 363's reviews found, which the
    trial would have shown, have to be closed in the same change:

    - **Heredoc and stdin-redirect calls run unheld** (2026-12-14-10). `BASH_TOOL_RE`
      (`plugins/factory/scripts/factory.py`, ~6988) requires `< /dev/null && pwd -P >|`, but Claude
      Code 2.1.346 leaves out `< /dev/null` for a command with a heredoc or its own `<` redirect, so
      such a command goes to `_run_unheld()`, holds no slot and isn't logged, and the audit then turns
    ...
    </persisted-output>

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/374-machine-holds-by-default/.sdlc/work/374-machine-holds-by-default; cat decision.md findings.md notes.md build/land-1.gate.md | head -250; cat reviews/round-2/behaviour.md; cat build/land-accept.md
Exit: 0
Output:
    - The trial switch is gone: exit 0, passed
        (no output)
    - The docs say per command by default: exit 0, passed
        (no output)
    - command-timeout has its map entry: exit 0, passed
        (no output)

    ## Attempt 3

    Verdict: PASS
    Build: 59e4174091163fcc
    By: train

    - The trial switch is gone: exit 0, passed
        (no output)
    - The docs say per command by default: exit 0, passed
        (no output)
    - command-timeout has its map entry: exit 0, passed
        (no output)

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/374-machine-holds-by-default; git log --oneline f74603be334524e078e93414e3c2ea7b636e8193..HEAD | head -30; git log --oneline -15 f74603be334524e078e93414e3c2ea7b636e8193; git status --short
Exit: 0
Output:
    4b8ad63d Close 372-record-the-machine
    c3b5c6e2 Record the machine each change ran on, so the retrospective compares durations like with like
    1358bf70 Close 371-undone-notes-as-nits
    f8de5461 The approver files nit-sized undone notes as nits, and the factory offers them to the next change on their paths
    46f743f3 Close 370-gates-share-the-turn
    e0c17982 Let gates admitted by measured fit share or skip the gate turn
    f870aba5 File 2026-12-14-21
    a2c0b9a4 File 2026-12-14-20
    1f01bc76 Retire 2026-12-10-7
    149c7b8d Close 368-undone-wrapped-lines
    78d04383 Read a wrapped `- UNDONE:` line's disposition, as a wrapped `- RECOVER:` is read
    735c44c0 Close 366-admit-by-measured-fit
    3cdc5f90 Admit heavy factory steps by measured fit instead of fixed weights
     M .sdlc/work/374-machine-holds-by-default/build/land-accept.md
     M .sdlc/work/374-machine-holds-by-default/runs/land-step.md
     M .sdlc/work/374-machine-holds-by-default/runs/land-times.jsonl
     M .sdlc/work/374-machine-holds-by-default/runs/machine-use.jsonl
     M .sdlc/work/374-machine-holds-by-default/runs/machine-waits.jsonl
     M .sdlc/work/374-machine-holds-by-default/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/374-machine-holds-by-default/build/land-1.gate.md

### Call 5

Command:
    git diff f74603be334524e078e93414e3c2ea7b636e8193...HEAD -- plugins/factory/scripts/factory.py scripts/sdlc.py plugins/factory/skills tests/conftest.py tests/test_gate_queue.py
Exit: 0
Output:
    +    its `runs/` before its first held step."""
    +    if not (record / MACHINE_WAITS).parent.is_dir():
    +        return
         with suppress(OSError):
             _record_write(record / MACHINE_WAITS, json.dumps(row) + "\n", append=True)

    @@ -7282,9 +7287,11 @@ def _claude(
         started with `CLAUDE_CODE_SHELL_PREFIX` naming a wrapper of its own (`command_prefix()`), so
         each shell command it runs goes through `command-run`, and each Bash call takes an agent's
         weight for as long as it runs; its environment is `child_env()` with an agent's share, no
    -    `MACHINE_HELD`, and the Bash tool's timeouts raised by `COMMAND_WAIT` (`bash_timeouts()`).
    -    Once it ends, its stream is audited (`command_audit()`, R11), the note left in
    -    `AGENT_HOLD["note"]`, and its wrapper and log are removed. Under the fallback, its
    +    `MACHINE_HELD`, and the Bash tool's timeouts raised by `COMMAND_WAIT` (`bash_timeouts()`); a
    +    call's own `timeout` is raised as much by a `PreToolUse` hook of its own, given in
    +    `--settings` (`command_timeout_hook()`, 374 R7). Once it ends, its stream is audited
    +    (`command_audit()`, R11), the note left in `AGENT_HOLD["note"]`, and its wrappers and log are
    +    removed. Under the fallback, its
    ...
    </persisted-output>

### Call 6

Command:
    git diff f74603be334524e078e93414e3c2ea7b636e8193...HEAD -- docs AGENTS.md plugins/factory/README.md
Exit: 0
Output:
    -  factory removes a dead hold. A step with a change folder that waited (a gate, a `check`, a
    -  `precheck`, an `accept`, an agent session or, per command, an agent's command, a UI review's
    -  screenshots) adds a row to the change's
    -  `runs/machine-waits.jsonl`: its step and kind, when it began and ended, its seconds waiting for
    +  factory removes a dead hold. A step that waited (a gate, a `check`, a `precheck`, an `accept`,
    +  an agent session or, per command, an agent's command, a UI review's screenshots), in a change
    +  whose folder has `runs/`, adds a row to the change's `runs/machine-waits.jsonl`: its step and kind, when it began and ended, its seconds waiting for
       slots or, admitted by measured fit, for cores (`pool`, the two together) and for memory
       (`memory`), and whether it took its slots (`took`, `false` for a
       wait that ran out). Close reads the rows into `Sdlc-Lead`'s `wait_pool`, `wait_memory`,
    @@ -428,8 +436,7 @@ spec.
       `shots` row, and the session's own `agent` row records weight 0, with the weight its commands
       take as the weight its caller held; its CPU still includes its commands', which their rows count
       again. Where the platform has no such accounting (Windows) no row is written, nor in
    -  a change with no `runs/` folder: a `check` on a change built by hand leaves it as it was, unless
    -  it had to wait for the machine, when its wait row has already made `runs/`. Close
    +  a change with no `runs/` folder: a `check` on a change built by hand leaves it as it was. Close
       sums the rows by step into `Sdlc-Use` lines, and the retrospective reports, by step, the cores
       used against the share given and the slots held: the evidence for sizing `[machine] slots`.
       To put a change's waiting steps (its gates and agent sessions, or per command its agents'

### Call 7

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, json, subprocess, tempfile
    from pathlib import Path

    spec = importlib.util.spec_from_file_location("factory", "plugins/factory/scripts/factory.py")
    factory = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(factory)

    with tempfile.TemporaryDirectory() as tmp:
        common = Path(tmp) / "my repo (x)" / ".git"
        common.mkdir(parents=True)
        hook = common / factory.COMMAND_TIMEOUT_HOOK.format("abc123")
        hook.write_text(factory.command_timeout_hook(900000), encoding="utf-8", newline="\n")
        hook.chmod(0o700)
        command = json.loads(factory.hook_settings(hook))["hooks"]["PreToolUse"][0]["hooks"][0]["command"]
        for tool_input in [{"command": "make", "timeout": 1000}, {"command": "make", "timeout": 800000}, {"command": "make"}]:
            call = json.dumps({"tool_name": "Bash", "tool_input": tool_input})
            done = subprocess.run(["sh", "-c", command], input=call, capture_output=True, encoding="utf-8")
            print(tool_input, "| exit", done.returncode, "|", done.stdout.strip(), "|", done.stderr.strip())
    EOF
Exit: 0
Output:
    {'command': 'make', 'timeout': 1000} | exit 0 | {"hookSpecificOutput": {"hookEventName": "PreToolUse", "updatedInput": {"command": "make", "timeout": 301000}}} |
    {'command': 'make', 'timeout': 800000} | exit 0 | {"hookSpecificOutput": {"hookEventName": "PreToolUse", "updatedInput": {"command": "make", "timeout": 900000}}} |
    {'command': 'make'} | exit 0 |  |

### Call 8

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_machine.py tests/test_hand_gate.py tests/test_gate_queue.py -k 'heredoc_command_holds or redirected_command_holds or captured_prefix_scripts or per_command_session_raises or fallback_session_has_no_timeout or test_command_timeout or command_slots_fall_back or command_slots_are_on or suite_never_reads or main_checkouts_settings or every_settings_source or settings_env_prefix or settings_file_is_read or hand_built_change_that_waits or hand_gates_slots_count or hand_gates_wait_shows or hold_copies_are or hold_that_cant_be_kept or cause_for_a_ticket or cant_be_recorded or switches_cause'
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .......................................................................  [100%]
    71 passed in 40.61s

### Call 9

Command:
    git grep -inw trial -- plugins tests scripts AGENTS.md docs
Exit: 0
Output:
    docs/REFERENCE.md:2132:`Sdlc-Rework` counts the trial and error inside the change (the spec or plan
    scripts/metrics.py:1510:# Not retro's `rework` (a later change fixing this one): the trial and error inside one change, the
    scripts/metrics.py:1511:# happy path it measures against, and spikes, deliberate trial and error reported apart.
    scripts/metrics.py:1535:    coming back from it, is the spike's own trial and error."""
    scripts/metrics.py:1559:    """Trial and error inside the change, outside its spikes. Without events (no transcripts)

