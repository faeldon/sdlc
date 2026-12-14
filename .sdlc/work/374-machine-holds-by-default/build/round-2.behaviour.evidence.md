# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c65c2140-a189-486a-bf75-25587bca7bfd
Task: review

### Call 1

Command:
    ls .sdlc/work/374-machine-holds-by-default .sdlc/work/374-machine-holds-by-default/build .sdlc/work/374-machine-holds-by-default/reviews/*; git log --oneline main..HEAD; echo $SDLC_CPUS
Exit: 0
Output:
    spec.md

    .sdlc/work/374-machine-holds-by-default/build:
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

    .sdlc/work/374-machine-holds-by-default/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    test.md
    verified.md
    1

### Call 2

Command:
    cat .sdlc/work/374-machine-holds-by-default/{intent.md,spec.md,checks.md}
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
      per-command holds off for that version.
    ...
    </persisted-output>

### Call 3

Command:
    cat .sdlc/work/374-machine-holds-by-default/build/round-2.gate.md; cat .sdlc/work/374-machine-holds-by-default/reviews/round-1/behaviour.md; cat .sdlc/work/374-machine-holds-by-default/decisions.md; cat .sdlc/work/374-machine-holds-by-default/build/round-2.files
Exit: 0
Output:
        print("stdout:", done.stdout)
        print("stderr:", done.stderr)
    EOF
    cat: .sdlc/work/374-machine-holds-by-default/decisions.md: No such file or directory
    5ab7cb37ffe3a381ff50afd7dc7c058f7391d31992dfcdea38697de6e2fc6f5e  AGENTS.md
    dbc3a5463e33bb03ae7520caa79c2772650fb3a4effbb27ee8afca884cd2c8f4  docs/CONTRIBUTING.md
    917755be935d37ea9a2e3eb2cd7a94bc914795b80da5afbf9a862a250ccb13c9  docs/FEATURES.md
    244a239036480394a0147d873aa92773964bcbcf669b0d905bfa5d32a82d9637  docs/REFERENCE.md
    e30eabdd09c21d5a916322fc0e723b50c3326dc8558867791622ff8fa0dfd523  plugins/factory/README.md
    acc63eb1a2bf81d23b878dfc758e794e0572f9b3b274814ea3d5ac4acf823549  plugins/factory/scripts/factory.py
    ec8f9ca600fa879840045230e3f66d50da78b28d7977fd34059f1dc0bc6f81e6  plugins/factory/skills/build/SKILL.md
    b27bc49b87d24bbb6a7c1b626476fed62fa1d6d9e47d7aeb45ed23c7fd1e9f82  scripts/sdlc.py
    78985906e96ad0599f70db162a6feb994947059bd89b721d7f499dc0107a4e48  tests/conftest.py
    3cc82f168bc089bde5d9ac644a1d1caa72b0b01e459e4052391544960b216a3b  tests/fixtures/shell-prefix/captured.json
    6eea132d5dcd77ae151642d4ea8c7d93564df8d52be866331a5e5a3d1f825ba8  tests/fixtures/shell-prefix/heredoc.txt
    7e2abb4dbc153449a62e3ff25e8dced2cb889788f4bce4e93feb6c578de21f5a  tests/fixtures/shell-prefix/plain.txt
    8a360a0134793ef8a61bf4bf4dd4c6289fc1c81ac2df3f5e95497950c917b0f5  tests/fixtures/shell-prefix/redirect.txt
    0a4e25b48a98fa48e6dd38bcee7c595f21334e537d1bad60e385c64b207cb88b  tests/test_gate_queue.py
    3b02aab776779901d90ae8faa21a05da34317b2f3919774a1823942ac1e25ca5  tests/test_hand_gate.py
    b95894347bb8f813f4d7b444e0a69032b92551be470765e4f75c68f2296c746b  tests/test_machine.py

### Call 4

Command:
    sed -n 1,30p .sdlc/work/374-machine-holds-by-default/build/round-2.gate.md; cat .sdlc/work/374-machine-holds-by-default/build/round-2.md; git status --short
Exit: 0
Output:
    ## Evidence

    $ uv run --group dev ruff check . && uv run --group dev ruff format --check .
    $ uv run --group dev pytest -q tests/test_machine.py tests/test_hand_gate.py tests/test_feature_map.py tests/test_suite_shape.py tests/test_round_tests.py tests/test_nothing_local.py
    $ for f in plugins/factory/README.md docs/REFERENCE.md AGENTS.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF 'per command by default' || exit 1; done && for f in plugins/factory/README.md docs/REFERENCE.md; do tr -s '[:space:]' ' ' < "$f" |
     M AGENTS.md
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/sdlc.py
     M tests/conftest.py
     M tests/test_gate_queue.py
     M tests/test_hand_gate.py
     M tests/test_machine.py
    ?? .sdlc/work/374-machine-holds-by-default/
    ?? tests/fixtures/shell-prefix/

### Call 5

Command:
    cat .sdlc/work/374-machine-holds-by-default/intent.md | sed -n 25,200p
Exit: 0
Output:
      the board in core; the gate queue other worktrees share.
    - **Contracts:** "Every heavy step holds its measured fit weight … in the per-command trial each
      Bash call it runs" (AGENTS.md, *The factory*) changes from a trial to the default; core reads the
      factory's lock and queue files with copies of its parsing, pinned by tests; the two files core
      writes for the factory (the ledger line, the gate ticket) are unchanged in shape.

    ## Constraints

    - The person chose to turn holds on by default without the trial (decided 2026-12-14). Every
      fallback `command_slots()` has must still hold the whole session, so no session ever runs with
      no hold at all.
    - A permission rule still matches the model's own command, never the wrapper.
    - No new copy of a factory function in core goes unpinned (`tests/test_modules.py`).
    - The scripts run on Windows (`tests/test_windows.py`), where per-command holds stay off.

    ## Open questions

    - ~~How is a real `CLAUDE_CODE_SHELL_PREFIX` script captured for 2026-12-14-8's fixture, with no trial run: from a session this change's own build starts with holds on, or from the behaviour check's run? Whatever captures it must record the
    - ~~How does a held command keep a model-set timeout whole: does `command-run` hold the slot before the harness's clock starts (it can't), or does the wrapper subtract its wait, or is the per-call timeout raised in the prefix?~~ Resolved: a
    - ~~Does the board's strip need the hand gate's hold in the same file shape as the factory's, or is a cause on its ticket enough for `used`?~~ Resolved: it needs the hold in the factory's shape, since `machine_use()` sums `used` from live h

### Call 6

Command:
    cat .sdlc/work/374-machine-holds-by-default/spec.md
Exit: 0
Output:
    - **Give `_append_wait()` its own folder outside `runs/`.** That would be a new record for the board to learn. Skipping it, as `_use_end()` already does, loses only a hand check's wait, which no reader shows.
    - **Edit `board.py`.** The strip already reads holds and ticket causes through `sdlc.py`.

    ## Verification

    Run with no person present:

    - `./check.sh`: ruff, the formatter, `pytest -n auto` and `claude plugin validate --strict` all green, with no test collected as zero.
    - `uv run --group dev pytest -q tests/test_machine.py tests/test_hand_gate.py tests/test_modules.py tests/test_board.py tests/test_feature_map.py`: green, with R1–R17's tests by name in the run.
    - `uv run --group dev pytest -q -m portable`: green (the Windows set).
    - `checks.md`, *The trial switch is gone*: `! git grep -nE 'COMMAND_SLOTS_TRIAL|SDLC_FACTORY_COMMAND_SLOTS|per-command trial' -- . ':!.sdlc/work' ':!.sdlc/retros'` exits 0.
    - `checks.md`, *The docs say per command by default*: a `git grep` that `plugins/factory/README.md`, `docs/REFERENCE.md` and `AGENTS.md` each say holds are per command by default, and that `AGENTS.md` names the hand gate's hold among what c

    The person's, after the change lands:

    - Run one real factory build on a supported `claude`. The `agent` steps print no audit `note`, and no `sdlc-factory-command-slots-off.json` appears in the git common dir. While the builder thinks, `/sdlc:board`'s machine strip shows its slo
    - In that build, a builder Bash call with a heredoc holds its slot: its change's `runs/machine-use.jsonl` gets a `command` row for it.
    - With the pool's agent room held from another shell, a builder call with a short model-set `timeout` that waits for its slot still runs to the end. This confirms that Claude Code applies the hook's `updatedInput`. If it doesn't, the call i
    - From a linked worktree, add a `Bash` rule to the main checkout's `.claude/settings.local.json`, start an `agent` step and see it take the whole-session hold. Then remove the rule.
    - Run `sdlc.py gate` on a change built by hand while a factory gate is running. On the board, its card's wait says `waiting for slots`, and once it runs, its slots count in the strip's `used`.

### Call 7

Command:
    git diff plugins/factory docs/REFERENCE.md docs/FEATURES.md AGENTS.md
Exit: 0
Output:
     `_hand_slot()`), the base branch's `factory.toml` for setup's drift of the keys the factory is
     dropping (`FACTORY_KEYS`, `_factory_drift()`, its copy of `DEPRECATED_KEYS` and `key_line()`
     pinned), and appends the hand gate's line to the factory's records ledger in the git common
    -dir (`_vouch()`, its line `factory_records.py`'s copy, pinned), and writes the hand gate's ticket in
    -the gate queue there while it waits (`_hand_slot()`, 309), the two files core writes for the factory
    -to read, and reads the queue's tickets and the person's urgent marks, for the hand gate, `status`
    -and the board (`gate_queue()`), and the holds of the steps holding slots and the last memory
    -reading (`HOLD_NAME`, `MACHINE_READING`), for the board's strip and `status`'s `Machine` line
    -(`machine_use()`, 359, 366), never removing one, and, at ship's yes alone, ticks a run's open
    +dir (`_vouch()`, its line `factory_records.py`'s copy, pinned), writes the hand gate's ticket in
    +the gate queue there while it waits, its cause noted (`_note_cause()`), and the hand gate's hold
    +there while it holds its slots (`_take_hold()`, `_hand_slot()`, 309, 374), the three files core
    +writes for the factory to read, its copies pinned, and reads the queue's tickets and the person's
    +urgent marks, for the hand gate, `status` and the board (`gate_queue()`), and the holds of the
    +steps holding slots and the last memory reading (`HOLD_NAME`, `MACHINE_READING`), for the board's
    +strip and `status`'s `Machine` line (`machine_use()`, 359, 366), never removing one but the hand
    +gate's own, and, at ship's yes alone, ticks a run's open
     defaults in `decisions.md` in the landing's own form (`cmd_ship()`'s `--confirmed`, 254), and reads
    ...
    </persisted-output>

### Call 8

Command:
    cat .sdlc/work/374-machine-holds-by-default/reviews/round-1/{code,test,docs}.md | head -80; cat .sdlc/work/374-machine-holds-by-default/reviews/round-1/verified.md
Exit: 0
Output:
    - `intent.md` and `spec.md` (the output was truncated in the middle), plus `plan.md` and `notes.md`.
    - `git status`, `git diff --stat`, and the diffs of the docs, the build skill, `factory.py`, `sdlc.py` and `tests/conftest.py`.
    - I searched `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`, the factory README and the skills with `grep`, and read the passages around the hits. I did not read the named docs end to end.
    - I ran no tests and no gate.
    - KEPT: code: C1: `plugins/factory/scripts/factory.py`, `hook_settings()`: the hook's `command` is the wrapper path unquoted, so a repo path with a space or shell character breaks the hook and the call's timeout isn't raised; quote it with
    - KEPT: test: C2: `tests/test_machine.py`: nothing tests the cap `_claude()` gives the timeout hook; set `BASH_MAX_TIMEOUT_MS`, send a timeout above the cap less the wait, and assert the capped value
    - KEPT: behaviour: C3: `plugins/factory/scripts/factory.py`, `hook_settings()`: the same unquoted hook path as C1, which breaks R7/R8 for a repo path with a space; one fix and one test cover both
    - KEPT: docs: C4: `docs/REFERENCE.md`, the board's machine strip: it still says a hand gate holds slots without a hold and isn't counted; drop that and say the holds come from running steps, a hand gate's among them
    - KEPT: docs: C5: `docs/REFERENCE.md`, the gate queue: it still gives a hand gate as an example of `cause unknown`, though its ticket now says `slots` or `memory`
    - KEPT: docs: C6: `docs/REFERENCE.md`, `Sdlc-Use` rows: the "unless it had to wait for the machine" clause is false now that a wait row is written only into an existing `runs/`
    - KEPT: docs: C7: `plugins/factory/README.md`: the same false clause, and the wait-row sentence needs to say it covers only a change whose folder has `runs/`
    - KEPT: docs: C8: `plugins/factory/README.md`, waiting on cores: "its session holds slots for it" is wrong by default, since per command the command running the check holds the slot

    ## Notes

    - **What I read:** the intent, spec, plan, notes, the uncommitted diff of `factory.py`, `sdlc.py`, `REFERENCE.md` and the factory README, and the tests around the timeout hook.
    - **Gate:** `build/round-1.gate.md` records PASS from `./round-check.sh` (round scope). I didn't run the gate.
    - **Test run:** I ran `uv run --group dev pytest tests/test_machine.py -q -k per_command_session_raises_its_calls_timeouts`, which passed (1 test). It runs the hook file directly with `timeout: 1000`, so it catches neither the quoting defec
    - **C1 and C3:** I confirmed the defect by reading the code and didn't reproduce it with a path containing a space. A command hook is run by a shell, and the behaviour reviewer reports exit 127 for such a path.
    - **C1's side claim:** C1 also says the hook goes through the session's prefix and splits there. Quoting the command covers that too, and I didn't check it against a live session.

### Call 9

Command:
    grep -n "shlex\|def hook_settings\|def command_timeout_hook\|def cmd_command_timeout\|COMMAND_TIMEOUT_HOOK\|def command_prefix\|def _claude(" plugins/factory/scripts/factory.py
Exit: 0
Output:
    117:import shlex
    7277:def _claude(
    7307:        hook = plan["where"] / COMMAND_TIMEOUT_HOOK.format(key)
    7382:COMMAND_TIMEOUT_HOOK = "sdlc-factory-command-timeout-{}.sh"
    7383:COMMAND_TIMEOUT_HOOK_RE = re.compile(r"^sdlc-factory-command-timeout-[0-9a-f]+\.sh$")
    7538:def command_prefix(plan: dict, log: Path) -> str:
    7549:    return f'#!/bin/sh\nexec {shlex.join(words)} -- "$@"\n'
    7552:def command_timeout_hook(cap: int) -> str:
    7558:    return f"#!/bin/sh\nexec {shlex.join(words)}\n"
    7561:def hook_settings(hook: Path) -> str:
    7565:    entry = {"matcher": "Bash", "hooks": [{"type": "command", "command": shlex.quote(str(hook))}]}
    7589:def cmd_command_timeout(text: str, cap: int) -> int:
    7815:    script = args.command[0] if len(args.command) == 1 else shlex.join(args.command)
    7936:    script = shlex.quote(FACTORY_SCRIPT.as_posix())

### Call 10

Command:
    grep -n "unless it had to wait\|a hand gate's\|without a hold\|holds slots for it\|running steps keep\|whose folder has\|per command the command\|cause unknown" docs/REFERENCE.md plugins/factory/README.md
Exit: 0
Output:
    plugins/factory/README.md:349:  for them, nor does a check inside an agent's session (its session, or per command the command that runs
    plugins/factory/README.md:422:  whose folder has `runs/`, adds a row to the change's `runs/machine-waits.jsonl`: its step and kind, when it began and ended, its seconds waiting for
    docs/REFERENCE.md:1083:full`, `memory pressure`, `cores busy`, or `cause unknown` for a step that doesn't say), while
    docs/REFERENCE.md:1088:by measured fit 0, by fixed weight 8 · memory: no pressure at <time>`, from the holds the running steps keep, a hand gate's among them, and the memory

### Call 11

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, json, subprocess, tempfile
    from pathlib import Path

    spec = importlib.util.spec_from_file_location("factory", "plugins/factory/scripts/factory.py")
    factory = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(factory)

    call = json.dumps({"tool_name": "Bash", "tool_input": {"command": "make", "timeout": 1000}})
    for name in ["plain", "my projects", "a repo (x)", "a&b $HOME 'q'"]:
        with tempfile.TemporaryDirectory() as tmp:
            common = Path(tmp) / name / ".git"
            common.mkdir(parents=True)
            hook = common / factory.COMMAND_TIMEOUT_HOOK.format("abc123")
            hook.write_text(factory.command_timeout_hook(900000), encoding="utf-8", newline="\n")
            hook.chmod(0o700)
            command = json.loads(factory.hook_settings(hook))["hooks"]["PreToolUse"][0]["hooks"][0]["command"]
            for how, argv in (("sh", ["sh", "-c", command]), ("bash-through-prefix", ["bash", "-c", command])):
                done = subprocess.run(argv, input=call, capture_output=True, encoding="utf-8")
                print(name, "|", how, "| exit", done.returncode, "|", done.stdout.strip(), "|", done.stderr.strip())
    EOF
Exit: 0
Output:
    plain | sh | exit 0 | {"hookSpecificOutput": {"hookEventName": "PreToolUse", "updatedInput": {"command": "make", "timeout": 301000}}} |
    plain | bash-through-prefix | exit 0 | {"hookSpecificOutput": {"hookEventName": "PreToolUse", "updatedInput": {"command": "make", "timeout": 301000}}} |
    my projects | sh | exit 0 | {"hookSpecificOutput": {"hookEventName": "PreToolUse", "updatedInput": {"command": "make", "timeout": 301000}}} |
    my projects | bash-through-prefix | exit 0 | {"hookSpecificOutput": {"hookEventName": "PreToolUse", "updatedInput": {"command": "make", "timeout": 301000}}} |
    a repo (x) | sh | exit 0 | {"hookSpecificOutput": {"hookEventName": "PreToolUse", "updatedInput": {"command": "make", "timeout": 301000}}} |
    a repo (x) | bash-through-prefix | exit 0 | {"hookSpecificOutput": {"hookEventName": "PreToolUse", "updatedInput": {"command": "make", "timeout": 301000}}} |
    a&b $HOME 'q' | sh | exit 0 | {"hookSpecificOutput": {"hookEventName": "PreToolUse", "updatedInput": {"command": "make", "timeout": 301000}}} |
    a&b $HOME 'q' | bash-through-prefix | exit 0 | {"hookSpecificOutput": {"hookEventName": "PreToolUse", "updatedInput": {"command": "make", "timeout": 301000}}} |

### Call 12

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_machine.py tests/test_hand_gate.py -k 'heredoc_command_holds or redirected_command_holds or captured_prefix_scripts or per_command_session_raises or fallback_session_has_no_timeout or test_command_timeout or command_slots_fall_back or command_slots_are_on or suite_never_reads or main_checkouts_settings or every_settings_source or settings_env_prefix or settings_file_is_read or hand_built_change_that_waits or hand_gates_slots_count or hand_gates_wait_shows or hold_copies_are or hold_that_cant_be_kept or cause_for_a_ticket'
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .....................................................................    [100%]
    69 passed in 12.01s

### Call 13

Command:
    git diff -U1 docs/REFERENCE.md plugins/factory/README.md docs/FEATURES.md AGENTS.md
Exit: 0
Output:
    +  neither `bypassPermissions` nor `auto`, or any settings file the session reads (the user's, the
    +  project's, from a linked worktree the main checkout's, or a managed one) holds a Bash permission
    +  rule; with a `claude` older than 2.1.346; or once a session's audit found a Bash call
       that ran without its slot. That audit writes `sdlc-factory-command-slots-off.json` in the git
    @@ -410,6 +419,5 @@ spec.
       the same as its `Machine` line while any step holds slots), and the last reading. Only the
    -  factory removes a dead hold. A step with a change folder that waited (a gate, a `check`, a
    -  `precheck`, an `accept`, an agent session or, per command, an agent's command, a UI review's
    -  screenshots) adds a row to the change's
    -  `runs/machine-waits.jsonl`: its step and kind, when it began and ended, its seconds waiting for
    +  factory removes a dead hold. A step that waited (a gate, a `check`, a `precheck`, an `accept`,
    +  an agent session or, per command, an agent's command, a UI review's screenshots), in a change
    +  whose folder has `runs/`, adds a row to the change's `runs/machine-waits.jsonl`: its step and kind, when it began and ended, its seconds waiting for
       slots or, admitted by measured fit, for cores (`pool`, the two together) and for memory
    @@ -430,4 +438,3 @@ spec.
       again. Where the platform has no such accounting (Windows) no row is written, nor in
    -  a change with no `runs/` folder: a `check` on a change built by hand leaves it as it was, unless
    -  it had to wait for the machine, when its wait row has already made `runs/`. Close
    +  a change with no `runs/` folder: a `check` on a change built by hand leaves it as it was. Close
       sums the rows by step into `Sdlc-Use` lines, and the retrospective reports, by step, the cores

### Call 14

Command:
    git grep -inw trial -- plugins tests scripts AGENTS.md docs
Exit: 0
Output:
    docs/REFERENCE.md:2132:`Sdlc-Rework` counts the trial and error inside the change (the spec or plan
    scripts/metrics.py:1510:# Not retro's `rework` (a later change fixing this one): the trial and error inside one change, the
    scripts/metrics.py:1511:# happy path it measures against, and spikes, deliberate trial and error reported apart.
    scripts/metrics.py:1535:    coming back from it, is the spike's own trial and error."""
    scripts/metrics.py:1559:    """Trial and error inside the change, outside its spikes. Without events (no transcripts)

