# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0ee0198c-cc03-4675-857d-2431b39706ff
Task: build

### Call 1

Command:
    ls .sdlc/work/664-remote-check-takes-no-slot/ && cat .sdlc/work/664-remote-check-takes-no-slot/*.md && git status --short && git log --oneline -3
Exit: 75
Output:
    664-remote-check-takes-no-slot: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/664-remote-check-takes-no-slot/
Exit: 0
Output:
    intent.md
    runs

### Call 3

Command:
    grep -n "def command_kind\|def _run_unheld\|def cmd_command_run\|command_run\|_round_remote\|\"remote\"\|'remote'\|REMOTE_FALLBACK_EXIT\|def cmd_check\|MACHINE_HELD" plugins/factory/scripts/factory.py | head -80
Exit: 0
Stages: 0 0
Output:
    8042:                _keep_remote_warning(root, row["remote"], warning, exit_text == "timeout")
    8179:                taught = {"scope": scope, "remote": remote_key}
    8184:                if runs[0]["code"] == REMOTE_FALLBACK_EXIT and not runs[0]["changed"]:
    8189:                        f"[commands] {remote_key} couldn't run (exit {REMOTE_FALLBACK_EXIT}), so "
    8290:        out["remote"] = decided
    8310:    decides the attempt on any exit but `REMOTE_FALLBACK_EXIT`; on that, with the tree as it found
    10235:    with an agent's share, no `MACHINE_HELD`, and the Bash tool's timeouts raised by
    10246:    that weight in `MACHINE_HELD` (R7), so a `check` it runs counts it. Either way `--by
    10277:        told = {MACHINE_HELD: str(weight)}
    11104:def command_kind(script: str, remote: bool = False) -> str:
    11122:            found = "remote"
    11126:            found = "remote"
    11132:def _run_unheld(command: str) -> int:
    11144:def cmd_command_run(
    11154:    `MACHINE_HELD` its weight, and exits with its exit (`128 + n` for a signal). Nothing of the
    11183:            size = command_kind(command, remote=_round_remote(root))
    11200:                             MACHINE_HELD: str(weight), **session_marker()},
    11231:def cli_command_run(root: Path, args) -> int:
    11236:    return cmd_command_run(Path(args.root), args.change, args.level, record, script, log, stages)
    12922:UNSET_FOR_SDLC = ("SDLC_CLOSE_RAN", OWN_SCRIPT_ENV, "VIRTUAL_ENV", MACHINE_HELD)

### Call 4

Command:
    grep -n "remote" plugins/factory/scripts/machine_pool.py | head -60; grep -n "def command_hold\|def _held_run\|size=" plugins/factory/scripts/factory.py | head -30
Exit: 0
Stages: 0 0
Output:
    17:exception is an agent's `small` command where the base branch's round gates run remotely first
    85:    open where its round gates run remotely first (598 R7). A change can't give its own steps more
    104:    return machine_of(slots or usable_cores(), factory._round_remote(root)), warnings
    110:    the base branch's round gates run remotely first (`factory._round_remote()`), never from the
    340:    `seconds` and `scope`, a remote's `remote` and `overhead`)."""
    558:    With `wide`, an agent's `small` command on a remote-first base branch (`command_hold()`), its
    870:    size's rows enter a `suite`'s: a `remote` one's (577), a check run off this machine, never
    7990:def _held_run(
    10854:def command_hold(
    10866:        wait=COMMAND_WAIT if wait is None else wait, size=size,
    11189:                            root, machine, change, level, record, size=size

### Call 5

Command:
    sed -n 1,40p plugins/factory/scripts/machine_pool.py; sed -n 540,600p plugins/factory/scripts/machine_pool.py; sed -n 840,920p plugins/factory/scripts/machine_pool.py; sed -n 10840,10880p plugins/factory/scripts/factory.py
Exit: 0
Output:
        Measured by its `size`, `command_kind()`'s, when given (566). A `small` one takes the wide
        room where `machine` says `wide`, the base branch's round gates running remotely first: it
        never waits on a check inside its session, so the agents' room needn't bound it (598 R2)."""
        with machine_pool.machine_slots(
            root, machine, change, "agent", level, step="command", record=record,
            wait=COMMAND_WAIT if wait is None else wait, size=size,
            wide=bool(machine.get("wide")) and size == "small",
        ) as got:  # fmt: skip
            yield got


    # `sed -n`'s script when all it does is print lines by number (560 R3): `5p`, `1,40p`, `10,$p`, or
    # several joined by `;`.
    SED_LINES_RE = re.compile(r"[0-9]+(?:,(?:[0-9]+|\$))?p(?:;[0-9]+(?:,(?:[0-9]+|\$))?p)*")


    def _tool_parts(script: str) -> tuple[str, str, bool, str] | None:
        """A Bash tool's `script` (`BASH_TOOL_RE`) as `(before, command, stdin, cwd_file)`: the text
        before its first `eval`, the agent's own command, whether a ` < /dev/null` follows it, and
        the file `pwd -P` is written to; None unless what follows that `eval` is exactly one word, an

### Call 6

Command:
    grep -rn "command_kind\|size == \"remote\"\|\"size\"\|'remote'\|577" plugins/factory/scripts/*.py scripts/*.py | grep -v "^.*#.*fmt" | head -40; grep -rln "command_kind\|remote.*size\|size.*remote" tests plugins/factory/tests 2>/dev/null
Exit: 2
Output:
    scripts/closing.py:4408:            report["branch_left"] = f"{left['branch']} {where} on {left['remote']}: {why}"
    plugins/factory/scripts/factory.py:1726:    the round gate off this machine first (`cmd_check()`, 571): what `command_kind()` is told for
    plugins/factory/scripts/factory.py:1727:    a `factory.py check` (577), and what opens the wide room to an agent's `small` command
    plugins/factory/scripts/factory.py:7412:# its size too, `command_kind()`, 566), from the history every
    plugins/factory/scripts/factory.py:10861:    Measured by its `size`, `command_kind()`'s, when given (566). A `small` one takes the wide
    plugins/factory/scripts/factory.py:11049:# An agent's command sized by its kind (566): what a `suite`, a `small` one and a `remote` one (577)
    plugins/factory/scripts/factory.py:11104:def command_kind(script: str, remote: bool = False) -> str:
    plugins/factory/scripts/factory.py:11108:    gate off this machine (577), a `check.sh` given `--remote`, or `factory.py check` where
    plugins/factory/scripts/factory.py:11151:    machine's pool, measured by its kind (`command_kind()`, 566): in this process's working
    plugins/factory/scripts/factory.py:11181:        size = command_kind(command)
    plugins/factory/scripts/factory.py:11183:            size = command_kind(command, remote=_round_remote(root))
    scripts/retro.py:6082:        "size": indicators.size_by_tier(changes),
    scripts/retro.py:7134:    where = (f" {r['at']['remote']} read at their remote-tracking base, {r['at']['local']} at "
    scripts/sdlc.py:3609:    refs = (f"refs/heads/{trunk}", f"refs/remotes/{cfg['release']['remote']}/{trunk}")
    scripts/sdlc.py:3625:    prefix = f"refs/remotes/{cfg['release']['remote']}/"
    scripts/sdlc.py:5391:           "agents": {"used": 0, "size": len(room)},
    scripts/sdlc.py:11298:    line = f"{n} closed change{'s' if n != 1 else ''} not on {up['remote']}/{up['branch']}"
    scripts/sdlc.py:17426:            print(f"    ⚠  [commands] {warned['remote']} warns: {warned['text']} · {_ago(age)} ago")
    tests/test_gate_queue.py
    tests/test_machine.py

### Call 7

Command:
    sed -n 1720,1735p plugins/factory/scripts/factory.py; sed -n 7405,7420p plugins/factory/scripts/factory.py; sed -n 11045,11058p plugins/factory/scripts/factory.py; grep -n "remote" tests/test_machine.py | grep -in "kind\|size\|command_run\|command-run" | head -40
Exit: 0
Stages: 0 0 0
Output:
    # have used are measured apart, so a quick command never reserves what a full run used. The words
    # that end one command in a script, and `pytest`'s short options that take the next word as their
    # value.
    COMMAND_ENDS = frozenset({"&&", "||", ";", "|", "&", "(", ")", ";;", "|&"})
    PYTEST_VALUED = frozenset({"-k", "-m", "-p", "-o", "-c", "-W", "--dist", "--maxfail", "--tb",
                               "--rootdir", "--deselect", "--ignore", "--basetemp", "--durations",
                               "-r"})  # fmt: skip


    4:557:        for size in ("suite", "remote"):
    12:5288:@pytest.mark.parametrize(("command", "remote", "kind"), [
    18:5299:def test_command_kind_reads_a_remote_check(command, remote, kind) -> None:
    21:5303:    assert factory.command_kind(command, remote=remote) == kind
    22:5304:    assert factory.command_kind(_tool(command), remote=remote) == kind
    25:5312:    rows = _sized("normal", "suite", [6.0] * 6) + _sized("normal", "remote", [0.1] * 20)
    27:5316:    few += _sized("normal", "remote", [0.1] * (factory.HISTORY_MIN - 1))
    29:5320:@pytest.mark.parametrize(("command", "remote", "kind", "admitted"), [
    33:5326:    tmp_path, monkeypatch, command, remote, kind, admitted
    53:5751:    def kind(script: str, remote: bool = False) -> str:
    54:5752:        sized.append((script, real(script, remote)))

### Call 8

Command:
    sed -n 5260,5380p tests/test_machine.py; sed -n 5735,5790p tests/test_machine.py; sed -n 545,575p tests/test_machine.py
Exit: 0
Output:
        pool = factory.machine_pool
        with ExitStack() as stack:
            _room_full(stack, root, machine)
            for size in ("suite", "remote"):
                _gives_up(factory.command_hold(root, machine, "030-cmd", wait=0.3, size=size))
            _gives_up(pool.machine_slots(root, machine, "031-gate", "agent", step="remote-gate"))
            _gives_up(pool.machine_slots(root, machine, "032-ui", "ui-agent", step="shots"))
            _gives_up(pool.machine_slots(root, machine, "033-agent", "agent"))
            assert _below(root) == [], "a hold other than a small command went below the room"
            taken = []
            for n in range(11):
                slot, waited = stack.enter_context(
                    factory.command_hold(root, machine, f"04{n:02}-cmd", wait=0.3, size="small")
                )
                assert waited == 0.0, f"small command {n} waited"
                taken.append(slot)
            assert sorted(taken) == list(range(1, 12)), taken
            assert {h["change"] for h in _below(root)} == {f"04{n:02}-cmd" for n in range(11)}
            # Every slot but the gates' turn is held: a twelfth small command finds no room.
            _gives_up(factory.command_hold(root, machine, "050-cmd", wait=0.3, size="small"))

### Call 9

Command:
    grep -n "REMOTE_FALLBACK_EXIT\|def test.*remote.*check\|def test_check.*remote\|def _command_run\|def _pool\b\|def _pool(\|def _gate_config\|def _change(\|REMOTE_FIRST =" tests/test_machine.py tests/test_gate_queue.py tests/conftest.py tests/*.py | head -40
Exit: 0
Stages: 0 0
Output:
    tests/test_intake.py:64:def _change(root: Path, name: str, closes: str) -> Path:
    tests/test_machine.py:509:REMOTE_FIRST = 'round_check = "pytest -q tests"\nround_remote = "gh workflow run gate"\n'
    tests/test_machine.py:1931:def _pool(tmp_path: Path, monkeypatch, slots: int = 4, mode: str | None = None) -> Path:
    tests/test_machine.py:1961:def _command_run(root: Path, command: str, record: bool = True, log: Path | None = None) -> int:
    tests/test_machine.py:5299:def test_command_kind_reads_a_remote_check(command, remote, kind) -> None:
    tests/test_output_checks.py:94:def _change(tmp_path: Path, tier: int = 1, stage: str = "build", product: bool = True) -> Path:
    tests/test_record_pull_request.py:460:def test_check_writes_and_fetches_nothing(tmp_path, fake, remote, capsys, kind, state) -> None:
    tests/test_release_pull_request.py:1396:def test_check_of_a_closed_one_writes_nothing(tmp_path, fake, remote, capsys, theirs) -> None:
    tests/test_release_pull_request.py:1657:def test_check_writes_nothing_and_words_each_question(tmp_path, fake, remote, capsys) -> None:
    tests/test_round_gate.py:305:def test_check_remote_passes_with_the_validates_alone(tmp_path: Path) -> None:
    tests/test_round_gate.py:314:def test_check_remote_red_runs_nothing_else(tmp_path: Path, code: str) -> None:
    tests/test_round_gate.py:322:def test_check_remote_hands_75_back(tmp_path: Path) -> None:
    tests/test_round_gate.py:335:def test_check_full_remote_passes_with_the_validates_alone(tmp_path: Path) -> None:
    tests/test_round_gate.py:344:def test_check_full_remote_red_runs_nothing_else(tmp_path: Path, code: str) -> None:
    tests/test_round_gate.py:352:def test_check_full_remote_hands_75_back(tmp_path: Path) -> None:
    tests/test_round_gate.py:361:def test_check_failed_remote_with_ids_runs_the_helper_alone(tmp_path: Path, code: str) -> None:
    tests/test_round_gate.py:373:def test_check_failed_remote_without_ids_runs_the_full_remote(tmp_path: Path, code: str) -> None:
    tests/test_round_gate.py:444:def test_check_remote_hands_a_red_static_step_back(
    tests/test_sdlc.py:230:def _change(root: Path, name: str, frontmatter_body: str, extra: dict[str, str] | None = None):
    tests/test_setup_lifecycle.py:776:def _change(root: Path, ident: str, slug: str, stage: str, worktree: bool) -> None:

### Call 10

Command:
    sed -n 2575,2640p tests/test_factory_gate.py; sed -n 1925,1980p tests/test_machine.py; sed -n 1,40p tests/test_factory_gate.py | grep -n "import\|from"
Exit: 0
Stages: 0 0
Output:
        glob = shlex.quote(str(_common(root))) + "/" + factory.run_records.HOLD_GLOB
        assert _command_run(root, f"cat {glob} > {shlex.quote(str(seen))}", log=log) == 0
        held = json.loads(seen.read_text(encoding="utf-8"))
        assert (held["change"], held["kind"], held["step"], held["weight"]) == (
    8:from __future__ import annotations
    10:import hashlib
    11:import json
    12:import os
    13:import re
    14:import shlex
    15:import subprocess
    16:import sys
    17:import tempfile
    18:import time
    19:from contextlib import contextmanager
    20:from pathlib import Path
    22:import orphans
    23:import pytest
    24:from factory_helpers import (
    38:    _from_main,

### Call 11

Command:
    grep -n "^[A-Z_]*GLOB\|^TICKET\|^HOLD_NAME\|^MACHINE_USE\b\|^MACHINE_USE =" plugins/factory/scripts/run_records.py; grep -n "def _seen_holds\|def _read_holds\|def _remote_config\|def _cores" -A14 tests/test_factory_gate.py tests/factory_helpers.py | head -70
Exit: 0
Stages: 0 0
Output:
    tests/test_factory_gate.py-449-    """567 R2: where a round gate would run `round_check` and the base branch names
    tests/test_factory_gate.py-450-    `round_remote`, the remote runs first, holding one agent slot (`step: remote-gate`, weight 1)
    tests/test_factory_gate.py-451-    and no gate's, told an agent's share in `SDLC_CPUS`."""
    tests/test_factory_gate.py-452-    root = _change(tmp_path)
    --
    tests/test_factory_gate.py:2716:def _cores(monkeypatch, count: int | None) -> None:
    tests/test_factory_gate.py-2717-    """Stand in `count` usable cores, whichever way the running Python would count them."""
    tests/test_factory_gate.py-2718-    monkeypatch.setattr(os, "process_cpu_count", lambda: count, raising=False)
    tests/test_factory_gate.py-2719-    monkeypatch.delattr(os, "sched_getaffinity", raising=False)
    tests/test_factory_gate.py-2720-    monkeypatch.setattr(os, "cpu_count", lambda: count)
    tests/test_factory_gate.py-2721-
    tests/test_factory_gate.py-2722-
    tests/test_factory_gate.py-2723-@pytest.mark.portable
    tests/test_factory_gate.py-2724-@pytest.mark.parametrize(
    tests/test_factory_gate.py-2725-    ("cores", "weight", "slots", "share"),
    tests/test_factory_gate.py-2726-    [(18, 9, 18, 9), (18, 1, 1, 18), (18, 4, 6, 12), (3, 1, 4, 1), (None, 1, 1, 1),
    tests/test_factory_gate.py-2727-     (None, 3, 4, 1)],
    tests/test_factory_gate.py-2728-)  # fmt: skip
    tests/test_factory_gate.py-2729-def test_the_share_divides_the_cores(monkeypatch, cores, weight, slots, share) -> None:
    tests/test_factory_gate.py-2730-    """237 R1, 355 R11: the usable cores times the step's weight over the pool, rounded down,

### Call 12

Command:
    grep -n "GLOB\s*=\|TICKET.*=\|^HOLD_NAME" scripts/run_records.py | head
Exit: 0
Stages: 0 0
Output:
    327:BUSY_GLOB = "sdlc-factory-busy-{}.*.lock"
    333:SESSION_GLOB = "sdlc-factory-session-{}.*.json"
    3651:TICKET_NAME = "sdlc-factory-gate-ticket-{}.json"
    3652:TICKET_LOCK = "sdlc-factory-gate-ticket-{}.lock"
    3653:TICKET_GLOB = "sdlc-factory-gate-ticket-*.json"
    3658:TICKET_KINDS = ("gate", "accept", "agent")
    3661:TICKET_CAUSES = ("slots", "memory", "cpu")
    3846:HOLD_NAME = "sdlc-factory-gate-hold-{}.json"
    3848:HOLD_GLOB = "sdlc-factory-gate-hold-*.json"

### Call 13

Command:
    uv run --group dev pytest -q tests/test_machine.py -k test_a_remote_command_runs_unheld -p no:randomly 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
                assert _history(root)[-1]["size"] == "suite"
                assert told == "1" and use.exists()
            else:
    >           assert seen == [], "a remote command held or queued for the pool"
    E           AssertionError: a remote command held or queued for the pool
    E           assert [{'change': '...ght': 1, ...}] == []
    E
    E             Left contains one more item: {'change': '008-reopen-drafts', 'kind': 'agent', 'step': 'command', 'weight': 1, ...}
    E             Use -v to get more diff

    <path-to-clone>/.claude/worktrees/664-remote-check-takes-no-slot/tests/test_machine.py:5365: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_remote_command_runs_unheld[./check.sh --round --remote-False-False]
    FAILED tests/test_machine.py::test_a_remote_command_runs_unheld[./factory.py check 008-True-False]
    2 failed, 1 passed, 617 deselected in 2.23s

### Call 14

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_machine.py -k "remote or command_run or command_kind or slot_free or staged or wide or command" tests/test_factory_gate.py::test_a_checks_fallback_holds_the_gates_cores -n 4 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 37%]
    ........................................................................ [ 74%]
    .................................................                        [100%]
    193 passed in 7.73s

### Call 15

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_machine.py -k test_a_remote_command_runs_unheld 2>&1 | grep -E "^E  .*Assertion|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E           AssertionError: a remote command held or queued for the pool
    E           AssertionError: a remote command held or queued for the pool
    2 failed, 1 passed, 617 deselected in 1.53s

### Call 16

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py::test_a_checks_fallback_holds_the_gates_cores 2>&1 | grep -E "^E  .*Assertion|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: []
    E       AssertionError: [{'change': '008-reopen-drafts', 'kind': 'agent', 'step': 'check', 'weight': 1, ...}]
    2 failed in 1.15s

### Call 17

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py::test_a_checks_fallback_holds_the_gates_cores tests/test_machine.py::test_a_remote_command_runs_unheld 2>&1 | tail -1; git diff --stat
Exit: 0
Output:
    5 passed in 2.80s
     plugins/factory/scripts/factory.py | 10 +++++----
     tests/test_factory_gate.py         | 15 ++++++++-----
     tests/test_machine.py              | 46 ++++++++++++++++++++++++--------------
     3 files changed, 45 insertions(+), 26 deletions(-)

### Call 18

Command:
    git grep -n "577\|\`remote\` command\|remote\` one\|a \`remote\`\|kind.*remote\|remote.*booked\|booked.*remote" -- plugins/factory scripts docs README.md AGENTS.md .sdlc/*.md tests | grep -v "^tests/.*REMOTE_FIRST" | head -40
Exit: 0
Stages: 0 0 0
Output:
    scripts/sdlc.py:11874:    of kind `register` whose `prepare()` reads the remote's base branch's register, whose
    tests/test_factory_gate.py:960:    assert [(h["kind"], h["step"], h["weight"]) for h in holds] == [("agent", "remote-gate", 1)]
    tests/test_factory_gate.py:2567:    assert [(h["kind"], h["step"], h["weight"]) for h in holds] == [("agent", "remote-gate", 1)]
    tests/test_factory_gate.py:2606:    """577: a builder's `check` whose remote says a clean 75 runs here under a gate's hold of its
    tests/test_factory_gate.py:2607:    own, less any agent slot the session holds (none for a `remote` command, which `command-run`
    tests/test_factory_gate.py:3138:    command here at once, on a gate's share (`kind: gate`, `step: gate`), the remote never
    tests/test_factory_gate.py:3206:    ones of each kind), or a history that won't read, the remote runs first as today and the
    tests/test_machine.py:551:    `suite` or `remote` command, a remote gate and a UI reviewer's screenshots each give up."""
    tests/test_machine.py:5284:# ------------------------------------------------- 577: a check run off this machine is `remote`
    tests/test_machine.py:5293:    ("uv run --quiet --script /p/plugins/factory/scripts/factory.py check 577", True, "remote"),
    tests/test_machine.py:5294:    ("uv run --quiet --script /p/plugins/factory/scripts/factory.py check 577", False, "suite"),
    tests/test_machine.py:5299:def test_command_kind_reads_a_remote_check(command, remote, kind) -> None:
    tests/test_machine.py:5300:    """577: a `check.sh` given `--remote`, and a `factory.py check` where the base branch names
    tests/test_machine.py:5303:    assert factory.command_kind(command, remote=remote) == kind
    tests/test_machine.py:5304:    assert factory.command_kind(_tool(command), remote=remote) == kind
    tests/test_machine.py:5309:    """577: a `suite` reads no `remote` row, a `remote` reads only its own, and with fewer than
    tests/test_machine.py:5326:    """664: under the prefix, a remote check (577) runs as a slot-free read does: no hold, no
    tests/test_machine.py:5763:    def kind(script: str, remote: bool = False) -> str:
    tests/test_record_pull_request.py:567:def test_each_kind_waits_apart(tmp_path, fake, remote, capsys, kind) -> None:
    tests/test_retro.py:6497:    one a `remote` decided (572), or, with `seconds` None, a reused PASS that ran nothing (484

### Call 19

Command:
    sed -n 596,604p plugins/factory/README.md; echo ---; sed -n 622,634p plugins/factory/README.md; echo ---; sed -n 676,690p plugins/factory/README.md; echo ---; grep -n "slot-free\|slot_free" plugins/factory/README.md docs/REFERENCE.md | head
Exit: 0
Stages: 0 0
Output:
      or `-n` above 1) what full runs used, a `remote` (a `check.sh` given `--remote`, or `factory.py
      check` where the base branch names `round_check` and `round_remote`) what remote runs used, and
      never the suite's, any other command what small ones used, about a core. A `remote` check that
      falls back runs here under a gate's hold of its own, which declares the cores it uses. Where
      the base branch's round gates run remotely first, a `small` command, and no other, may take the
      wide room (*One machine budget*, above). Bash permission rules match the agent's own command, not the wrapper, as seen on
      Claude Code 2.1.346: a recorded capture (`tests/fixtures/shell-prefix/permissions.json`) shows
      an `allow`, `deny` and `ask` rule each binding as it would with no prefix, so a host's Bash
      `allow` rules leave holds per command, and nothing is newly allowed or refused in what that
    ---
    plugins/factory/README.md:590:  call its session runs, but for a slot-free read, for as long as it runs, not by the session while
    plugins/factory/README.md:669:  said*). A **slot-free read** is the exception: it
    plugins/factory/README.md:670:  runs at once, taking no slot and waiting on neither slots nor memory (`slot_free()`). It is a
    plugins/factory/README.md:735:  that ran outside the wrapper (a slot-free read goes through it, and is counted). That audit writes `sdlc-factory-command-slots-off.json` in the git common dir, naming the
    plugins/factory/README.md:796:  commands it ran. Per command, each Bash call but a slot-free read adds a `command` row
    plugins/factory/README.md:2159:holds a slot for, which is also told the weight it holds in `SDLC_MACHINE_HELD` (a slot-free read
    docs/REFERENCE.md:662:the session while it waits on the model, through `CLAUDE_CODE_SHELL_PREFIX`. A slot-free read, a
    docs/REFERENCE.md:3642:a slot-free read and a UI review's screenshots) adds one row there as it lets its slots go, failed or
    docs/REFERENCE.md:3651:slot-free read adds a `command` row (`Sdlc-Use: command`) and a UI review's screenshots a `shots` row, a round gate's
    docs/REFERENCE.md:3657:from the `command` line, not the `agent` one. A `Close` commit made before slot-free reads were

### Call 20

Command:
    sed -n 585,594p plugins/factory/README.md; sed -n 664,676p plugins/factory/README.md; sed -n 792,800p plugins/factory/README.md; sed -n 2155,2163p plugins/factory/README.md; sed -n 658,666p docs/REFERENCE.md; sed -n 3640,3655p docs/REFERENCE.md
Exit: 0
Output:
    call that only reads inside the checkout with the commands a landing may run unattended, `sed -n`
    by line number or `ls`, takes no slot and never waits. Bash permission
    rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346, so a host's
    Bash `allow` rules leave holds per command; a UI reviewer's two slots cover only its screenshots. A
    Each heavy step with a change folder (a round's or a landing's gate, a landing's build, `check`,
    `precheck`, `accept`, an agent session, and per command each Bash call an agent runs but
    a slot-free read and a UI review's screenshots) adds one row there as it lets its slots go, failed or
    timed out included: its step, kind and level, when it ran, its `wall` seconds, the `cpu` seconds
    (user plus system) of the children that ended during it, from the operating system's own
    accounting (`getrusage(RUSAGE_CHILDREN)`), their `peak_kb` (the largest single process's peak,
    null when the step didn't raise it), its `share` (`SDLC_CPUS`), the `weight` it took, the weight
    its caller already held (`nested`, a check inside an agent's session), the pool, and how it was
    admitted (`admitted`, `fit` or `weight`). `cpu` is a
    lower bound: a process orphaned or left in the background isn't counted. An agent session's row
    covers the session and the commands it ran. Per command, each Bash call but a
    slot-free read adds a `command` row (`Sdlc-Use: command`) and a UI review's screenshots a `shots` row, a round gate's
    `[commands] round_remote`, a landing's `land_remote` and a bisect's `bisect_remote` a
    `remote-gate` row, never a `gate` one, so no gate's fit reads its
    long wait, and the session's own `agent`
    row has `weight` 0, its `nested` the weight its commands take though no caller held it, and its

### Call 21

Command:
    cd plugins/factory && python3 - <<'EOF'
    import re,pathlib
    p=pathlib.Path("README.md"); t=p.read_text()
    reps=[
    ("""  call its session runs, but for a slot-free read, for as long as it runs, not by the session while""",
     """  call its session runs, but for a slot-free read or a remote check, for as long as it runs, not by the session while"""),
    ("""  waits on one while holding its slot; every other agent hold (a whole session, a `suite` or
      `remote` command, a remote gate, a UI reviewer's screenshots) keeps the agents' room, and the""",
     """  waits on one while holding its slot; every other agent hold (a whole session, a `suite`
      command, a remote gate, a UI reviewer's screenshots) keeps the agents' room, and the"""),
    ("""  and a landing's apart, and an agent's commands by size, a `suite` that runs the whole suite apart
      from a `small` one and from a `remote` one that runs the round gate off this machine,
      `command_kind()`), whether or not""",
     """  and a landing's apart, and an agent's commands by size, a `suite` that runs the whole suite apart
      from a `small` one, `command_kind()`), whether or not"""),
    ("""  or `-n` above 1) what full runs used, a `remote` (a `check.sh` given `--remote`, or `factory.py
      check` where the base branch names `round_check` and `round_remote`) what remote runs used, and
      never the suite's, any other command what small ones used, about a core. A `remote` check that
      falls back runs here under a gate's hold of its own, which declares the cores it uses. Where""",
     """  or `-n` above 1) what full runs used, any other command what small ones used, about a core. A
      **remote check** (a `check.sh` given `--remote`, or `factory.py check` where the base branch
      names `round_check` and `round_remote`) runs as a slot-free read does, holding nothing and told
      of no weight (664): `factory.py check` holds its own slot for the remote leg, as a gate's remote
      does, and runs here only under a gate's hold of its own, which declares the cores it uses, and
      `check.sh --remote` runs nothing heavy here, a fallback being the agent's next call. Where"""),
    ("""  commands it ran. Per command, each Bash call but a slot-free read adds a `command` row""",
     """  commands it ran. Per command, each Bash call but a slot-free read or a remote check adds a `command` row"""),
    ("""holds a slot for, which is also told the weight it holds in `SDLC_MACHINE_HELD` (a slot-free read
    keeps the session's `SDLC_CPUS` and is told of no weight)""",
     """holds a slot for, which is also told the weight it holds in `SDLC_MACHINE_HELD` (a slot-free read
    or a remote check keeps the session's `SDLC_CPUS` and is told of no weight)"""),
    ]
    for a,b in reps:
        assert t.count(a)==1, a[:60]
        t=t.replace(a,b)
    p.write_text(t)
    EOF
    git diff --stat
Exit: 0
Output:
     plugins/factory/README.md          | 23 ++++++++++---------
     plugins/factory/scripts/factory.py | 10 +++++----
     tests/test_factory_gate.py         | 15 ++++++++-----
     tests/test_machine.py              | 46 ++++++++++++++++++++++++--------------
     4 files changed, 57 insertions(+), 37 deletions(-)

### Call 22

Command:
    cd <path-to-clone>/.claude/worktrees/664-remote-check-takes-no-slot && python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("docs/REFERENCE.md"); t=p.read_text()
    reps=[
    ("""by line number or `ls`, takes no slot and never waits. Bash permission""",
     """by line number or `ls`, takes no slot and never waits, nor does a remote check (`check.sh --remote`, or
    `factory.py check` where the base branch names `round_remote`), whose run here holds a gate's slot of
    its own. Bash permission"""),
    ("""`precheck`, `accept`, an agent session, and per command each Bash call an agent runs but
    a slot-free read and a UI review's screenshots)""",
     """`precheck`, `accept`, an agent session, and per command each Bash call an agent runs but
    a slot-free read or a remote check, and a UI review's screenshots)"""),
    ("""covers the session and the commands it ran. Per command, each Bash call but a
    slot-free read adds a `command` row""",
     """covers the session and the commands it ran. Per command, each Bash call but a
    slot-free read or a remote check adds a `command` row"""),
    ]
    for a,b in reps:
        assert t.count(a)==1, a[:60]
        t=t.replace(a,b)
    p.write_text(t)
    EOF
    sed -n 1,25p plugins/factory/scripts/machine_pool.py | grep -n "slot-free"
Exit: 0
Stages: 0 0
Output:
    4:each command it runs but a slot-free read, `slot_free()`) holds a share of one pool, the base

### Call 23

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("plugins/factory/scripts/machine_pool.py"); t=p.read_text()
    reps=[
    ("""each command it runs but a slot-free read, `slot_free()`) holds""",
     """each command it runs but a slot-free read, `slot_free()`, or a remote check, 664) holds"""),
    ("""    ones written before commands had sizes, so it keeps their conservative measure. No other
        size's rows enter a `suite`'s: a `remote` one's (577), a check run off this machine, never
        pull the local suite's measure down.\"\"\"""",
     """    ones written before commands had sizes, so it keeps their conservative measure. No other
        size's rows enter a `suite`'s: the `remote` rows held commands wrote before they ran unheld
        (577, 664), checks run off this machine, never pull the local suite's measure down.\"\"\""""),
    ]
    for a,b in reps:
        assert t.count(a)==1, a[:60]
        t=t.replace(a,b)
    p.write_text(t)
    p=pathlib.Path("plugins/factory/scripts/factory.py"); t=p.read_text()
    reps=[
    ("""# An agent's command sized by its kind (566): what a `suite`, a `small` one and a `remote` one (577)
    # have used are measured apart, so a quick command never reserves what a full run used. The words""",
     """# An agent's command sized by its kind (566): what a `suite` and a `small` one have used are
    # measured apart, so a quick command never reserves what a full run used, and a `remote` one (577)
    # runs unheld (664). The words"""),
    ("""    gate off this machine (577), a `check.sh` given `--remote`, or `factory.py check` where
        `remote`, the base branch naming `round_remote`, is set; else `small`. Pure.\"\"\"""",
     """    gate off this machine (577), a `check.sh` given `--remote`, or `factory.py check` where
        `remote`, the base branch naming `round_remote`, is set, which `command-run` runs unheld
        (664); else `small`. Pure.\"\"\""""),
    ("""    nothing either (R2): one the harness runs through the prefix that is no Bash call (a host's
        hook, an MCP server), or a Bash call that is a slot-free read (`slot_free()`, 560).\"\"\"""",
     """    nothing either (R2): one the harness runs through the prefix that is no Bash call (a host's
        hook, an MCP server), or a Bash call that is a slot-free read (`slot_free()`, 560) or a
        `remote` command (`command_kind()`, 664).\"\"\""""),
    ("""    (`BASH_TOOL_RE`) is noted in the session's `log`. A slot-free read (`slot_free()`, 560) then
        runs at once, outside the pool; any other runs holding an agent's weight of the
        machine's pool, measured by its kind (`command_kind()`, 566): in this process's working""",
     """    (`BASH_TOOL_RE`) is noted in the session's `log`. A slot-free read (`slot_free()`, 560) then
        runs at once, outside the pool, as does a `remote` command (`command_kind()`, 664), whose
        `factory.py check` holds its own slots for the gate it runs, here or remote; any other runs
        holding an agent's weight of the machine's pool, measured by its kind (566): in this process's working"""),
    ]
    for a,b in reps:
        assert t.count(a)==1, a[:60]
        t=t.replace(a,b)
    p.write_text(t)
    EOF
    uv run --group dev ruff format plugins/factory/scripts tests/test_machine.py tests/test_factory_gate.py && uv run --group dev ruff check plugins/factory/scripts tests/test_machine.py tests/test_factory_gate.py
Exit: 1
Output:
          |
    11153 |     runs at once, outside the pool, as does a `remote` command (`command_kind()`, 664), whose
    11154 |     `factory.py check` holds its own slots for the gate it runs, here or remote; any other runs
    11155 |     holding an agent's weight of the machine's pool, measured by its kind (566): in this process's working
          |                                                                                                     ^^^^^^
    11156 |     directory, with its stdin, stdout and stderr,
    11157 |     through `_agent_shell()`, its environment `child_env()` with `SDLC_CPUS` its share and
          |

    E501 Line too long (117 > 100)
     --> plugins/factory/scripts/machine_pool.py:4:101
      |
    3 | Every heavy step the factory starts (a gate, `check`, `precheck`, `accept`, an agent's session or
    4 | each command it runs but a slot-free read, `slot_free()`, or a remote check, 664) holds a share of one pool, the base
      |                                                                                                     ^^^^^^^^^^^^^^^^^
    5 | branch's `[machine] slots` (else the usable cores), each slot a lock on a file of its own in the
    6 | git common dir (never the core's `sdlc.lock`), held on an open descriptor the OS frees however
      |

    Found 2 errors.

### Call 24

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("plugins/factory/scripts/factory.py"); t=p.read_text()
    a="""    holding an agent's weight of the machine's pool, measured by its kind (566): in this process's working
        directory, with its stdin, stdout and stderr,
    """
    b="""    holding an agent's weight of the machine's pool, measured by its kind (566): in this
        process's working directory, with its stdin, stdout and stderr,
    """
    assert t.count(a)==1; p.write_text(t.replace(a,b))
    p=pathlib.Path("plugins/factory/scripts/machine_pool.py"); t=p.read_text()
    a="""each command it runs but a slot-free read, `slot_free()`, or a remote check, 664) holds a share of one pool, the base
    branch's `[machine] slots` (else the usable cores), each slot a lock on a file of its own in the
    """
    b="""each command it runs but a slot-free read, `slot_free()`, or a remote check, 664) holds a share
    of one pool, the base branch's `[machine] slots` (else the usable cores), each slot a lock on a
    file of its own in the
    """
    assert t.count(a)==1; p.write_text(t.replace(a,b))
    EOF
    sed -n 1,10p plugins/factory/scripts/machine_pool.py; uv run --group dev ruff check plugins/factory/scripts tests/test_machine.py tests/test_factory_gate.py
Exit: 0
Output:
    """machine_pool — the machine's slots and admission, apart from `factory.py` (491).

    Every heavy step the factory starts (a gate, `check`, `precheck`, `accept`, an agent's session or
    each command it runs but a slot-free read, `slot_free()`, or a remote check, 664) holds a share
    of one pool, the base branch's `[machine] slots` (else the usable cores), each slot a lock on a
    file of its own in the
    git common dir (never the core's `sdlc.lock`), held on an open descriptor the OS frees however
    the step ends (`_machine()`, `machine_slots()`).

    **Weights.** A step's fixed weight is the plugin's alone, a pure function of the pool
    All checks passed!

### Call 25

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_machine.py"); t=p.read_text()
    reps=[
    ('''    """577: a `suite` reads no `remote` row, a `remote` reads only its own, and with fewer than
        `HISTORY_MIN` of them measures nothing, so it books by its fixed weight."""
        pool = factory.machine_pool
        rows = _sized("normal", "suite", [6.0] * 6) + _sized("normal", "remote", [0.1] * 20)
        assert pool.measured_cores(rows, "command", "normal", "suite") == 6.0
        assert pool.measured_cores(rows, "command", "normal", "remote") == 0.1
        few = _sized("normal", "suite", [6.0] * 6) + _sized("normal", None, [6.0] * 6)
        few += _sized("normal", "remote", [0.1] * (factory.HISTORY_MIN - 1))
        assert pool.measured_cores(few, "command", "normal", "remote") is None
    ''',
    '''    """577: a `suite` reads no `remote` row, the ones held remote checks wrote before they ran
        unheld (664), so they never pull the local suite's measure down."""
        pool = factory.machine_pool
        rows = _sized("normal", "suite", [6.0] * 6) + _sized("normal", "remote", [0.1] * 20)
        assert pool.measured_cores(rows, "command", "normal", "suite") == 6.0
    '''),
    ('''    `suite` or `remote` command, a remote gate and a UI reviewer's screenshots each give up."""''',
     '''    `suite` command, a remote gate and a UI reviewer's screenshots each give up."""'''),
    ('''        for size in ("suite", "remote"):
                _gives_up(factory.command_hold(root, machine, "030-cmd", wait=0.3, size=size))''',
     '''        _gives_up(factory.command_hold(root, machine, "030-cmd", wait=0.3, size="suite"))'''),
    ]
    for a,b in reps:
        assert t.count(a)==1, a[:60]
        t=t.replace(a,b)
    p.write_text(t)
    EOF
    uv run --group dev ruff format tests/test_machine.py plugins/factory/scripts && uv run --group dev pytest -q -p no:randomly -n 4 tests/test_machine.py tests/test_factory_gate.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    12 files left unchanged
    ........................................................................ [ 99%]
    .......                                                                  [100%]
    871 passed in 40.89s
    [This command modified 1 file you've previously read: tests/test_machine.py. Call Read before editing.]

### Call 26

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 664 2>&1 | tail -15
Exit: 75
Output:
    664-remote-check-takes-no-slot: the machine's slots stayed short for 300.9s, so the command didn't run

### Call 27

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 664 2>&1 | tail -15
Exit: 75
Output:
    664-remote-check-takes-no-slot: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 28

Command:
    uv run --group dev pytest -q -n 4 tests/test_feature_map.py tests/test_nothing_local.py tests/test_modules.py tests/test_windows.py 2>&1 | tail -3; uv run --group dev pytest -q --static 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 91%]
    ....................................................                     [100%]
    628 passed in 15.89s
    ........                                                                 [100%]
    8 passed, 724 deselected in 1.59s

### Call 29

Command:
    git grep -n "remote\` command\|remote\` one" -- plugins/factory/README.md docs scripts plugins/factory/scripts | head; git status --short
Exit: 0
Output:
    plugins/factory/scripts/factory.py:11050:# measured apart, so a quick command never reserves what a full run used, and a `remote` one (577)
    plugins/factory/scripts/factory.py:11139:    `remote` command (`command_kind()`, 664)."""
    plugins/factory/scripts/factory.py:11153:    runs at once, outside the pool, as does a `remote` command (`command_kind()`, 664), whose
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/machine_pool.py
     M tests/test_factory_gate.py
     M tests/test_machine.py
    ?? .sdlc/work/664-remote-check-takes-no-slot/

