# Evidence: reviews/round-3/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 88f0b257-5bb9-4703-9001-9ab2f3cda59b
Task: review

### Call 1

Command:
    ls .sdlc/work/355-machine-budget .sdlc/work/355-machine-budget/build .sdlc/work/355-machine-budget/reviews/* && git log --oneline | head -8 && git status --short | head
Exit: 0
Output:
    ux.md
    verified.md
    d9f37a6a Close 354-evidence-redact-host-patterns
    cc6ad9c5 A host can name what evidence records redact, so its own content check never ejects a change for a command the builder ran
    c02ef28b Close 352-evidence-heredoc-parts
    095c6763 A cited command from a call that holds a heredoc counts as run
    c6d53b20 Close 353-tests-ignore-global-git-config
    3017dae7 Tests read no global or system git config, so commit signing can't fail the suite
    f5f949c7 Retire 2026-12-13-5
    f28a4cd1 File 2026-12-13-8
     M .sdlc/deprecations.toml
     M .sdlc/factory.toml
     M AGENTS.md
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/arbiter.md
     M plugins/factory/agents/builder.md
     M plugins/factory/agents/resolver.md
     M plugins/factory/agents/reviewer-behaviour.md

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/355-machine-budget/.sdlc/work/355-machine-budget && cat spec.md checks.md decisions.md
Exit: 0
Output:
    - [ ] D5 (builder round 1, default): A `check` run from inside an agent's session counts only the tickets ahead that could start in full right now. Going ahead with that; without it, a gate waiting at the head of the queue can deadlock agen
      - OPTION: whole-fit only for nested checks — no deadlock; a waiting gate is delayed by at most the checks the running agents start
      - OPTION: the same rule for every step — simpler; deadlocks until the one-hour wait expires
      - WHY: R6's promise that an agent's own check can always start
    - [ ] D6 (builder round 1, default): Raise `test_the_selection_on_this_repo_is_bounded`'s `_resolve_trunk` cap from 38 to 39. Going ahead with that.
      - OPTION: 39 — the measured count with the new test file, picked only by a name collision
      - OPTION: keep 38 — would mean renaming or moving the new tests to dodge the selector
      - WHY: the cap is a measured count, and the new file legitimately joins it
    - [ ] D7 (behaviour round 1, default): R5 asks both that light steps never starve a heavy one and that a ticket which "could not start on what is free" is not counted. The build lets a waiting step ahead claim part of its weight, and leaves
      - OPTION: keep partial claims — a waiting gate is never starved; a few slots can sit idle while it collects its weight
      - OPTION: count only tickets whose whole weight fits now — no idle slots; a stream of agents could hold a gate off until `SLOT_WAIT`
      - WHY: the spec's Design says a step needing more than is free is left out, which read literally breaks R5's no-starvation promise; `plan.md` and the README describe what was built
    - [ ] D8 (builder round 2, default): A gate holds one of the first `gate_jobs` slots as its turn, and takes the rest of its weight from any slot, non-turn slots first. Going ahead with that.
      - OPTION: a turn slot plus the rest from anywhere — keeps the `gate_jobs` cap with no new lock name, and a stray agent never holds a gate back; with `gate_jobs > 1` and a crowded pool, a gate may take another gate's turn slot as part of i
      - OPTION: open the whole pool to a gate only when a second gate couldn't fit anyway — a smaller change; still fragments with `gate_jobs = 2` on 10 slots
      - WHY: the verified change's first suggestion, and the spec's Design ("a gate or accept may lock any slot")
    - [ ] D9 (builder round 2, default): A gate waiting with no turn slot free claims no slots ahead of the steps behind it. Going ahead with that.
      - OPTION: claim nothing — agents keep starting while another gate runs; the waiting gate has to gather its slots once a turn frees
      - OPTION: claim its other slots anyway — the gate starts sooner after the turn frees; agents behind it stall for a whole gate run
      - WHY: R5's "one that couldn't start claims nothing"

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/355-machine-budget/.sdlc/work/355-machine-budget && cat intent.md build/round-3.gate.md build/round-3.md build/round-3.files reviews/round-2/behaviour.md reviews/round-2/verified.md
Exit: 0
Output:
    - **Not run:** I started no real agent session (it is a paid model call), and did not run the hand gate or the board end to end. The parallel builds-and-landing load check is the person's, as the spec says.
    - **Suite:** the result for this round is the gate record `build/round-2.gate.md`, which passed with `Scope: round`.

    ## Evidence

    $ sh <tmp>/tmp.GilFHbYrEU/e2e.sh "$PWD"
    $ uv run --group dev pytest -q tests/test_gate_queue.py tests/test_hand_gate.py tests/test_machine.py -n auto
    $ SDLC_MACHINE_HELD=1 uv run --group dev pytest -q -n auto tests/test_factory_park.py::test_a_memory_wait_past_its_bound_parks_on_memory tests/test_factory_park.py::test_a_gate_past_the_slot_wait_parks_and_a_check_exits_1 tests/test_factory
    $ uv run --quiet --script plugins/factory/scripts/factory.py config
    $ uv run --quiet --script scripts/sdlc.py vet --strict
    - KEPT: code: C1: plugins/factory/scripts/factory.py:5241: a second gate reads memory while another gate holds the only turn, so under pressure it expires as a memory wait instead of a slot wait; read memory only when `slot_pick()` would gi

    ## Notes

    - **C1:** confirmed by reading `slot_range()`, `slot_pick()`, `machine_slots()` and `_hand_slot()`; I didn't rerun the reviewer's reproduction.
      - With 10 slots and `gate_jobs = 1`, the first gate holds slots 0–6, leaving 7–9 free.
      - A second gate's `slot_pick()` returns `[]` because the turn is taken. `mine & set(free)` is still non-empty, since a gate's range is now the whole pool, so memory is read and `MemoryWaitExpired` can be raised.
      - This goes against 317's "with none of its slots free, memory is not read", which both docstrings still state.
    - **The fix:** an `accept` behind a running gate would still read memory, because it has no turn and can take slots 7–9, though fewer than it needs. The requested change doesn't cover that case, and I wouldn't widen it.
    - **Gate:** I didn't run it. `build/round-2.gate.md` records PASS with `./round-check.sh` (scope: round).

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/355-machine-budget && grep -n "slot_pick\|def slot_range\|def machine_slots\|def _hand_slot\|MEMORY_POLL\|memory_pressure\|def take_plan" plugins/factory/scripts/factory.py scripts/sdlc.py | head -60; ls <path-to-clone>/.claude/worktrees/355-machine-budget/.sdlc/work/355-machine-budget/reviews/round-2/
Exit: 0
Output:
    plugins/factory/scripts/factory.py:5321:# `MEMORY_POLL` seconds while a slot is free and the machine reports pressure. Pressure is macOS's
    plugins/factory/scripts/factory.py:5326:MEMORY_POLL = 5.0
    plugins/factory/scripts/factory.py:5368:def memory_pressure() -> bool | None:
    scripts/sdlc.py:3487:# does (237 R10): copies of `factory.py`'s (`MEMORY_POLL`, `MEMORY_PSI`, `MEMORY_FREE`,
    scripts/sdlc.py:3488:# `MEMORY_LOAD`, `MACOS_PRESSURE`, `pressure_of()`, `memory_pressure()`, `_short_of_memory()`),
    scripts/sdlc.py:3491:MEMORY_POLL = 5.0
    scripts/sdlc.py:3533:def memory_pressure() -> bool | None:
    scripts/sdlc.py:3578:        return memory_pressure() is True
    scripts/sdlc.py:3905:def _hand_slot(
    scripts/sdlc.py:3914:    reports memory pressure are let go and memory read again every `MEMORY_POLL`, behind the head
    scripts/sdlc.py:3942:            mine = factory_records.slot_pick("gate", need, set(free), slots, machine["gate_jobs"])
    scripts/sdlc.py:3953:                time.sleep(MEMORY_POLL)
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    ui.md
    ux.md
    verified.md

### Call 5

Command:
    sed -n 4880,5320p plugins/factory/scripts/factory.py; sed -n 3900,3990p scripts/sdlc.py
Exit: 0
Output:
            token = <redacted>
            waited = round(time.monotonic() - start, 1) if said or short_said else 0.0
            try:
                yield taken[0], waited
            finally:
                for k in taken:
                    _slot_unlock(fds[k])
        finally:
            if token is not None:
                _drop_ticket(where, token, ticket_fd)
            for fd in fds:
                os.close(fd)


    def _refused(why: str) -> int:
        print(json.dumps({"refusals": [why]}, indent=2, ensure_ascii=False))
        return 1


    def _ledger_dir(root: Path) -> Path | None:

### Call 6

Command:
    grep -n "def cmd_check" -A60 plugins/factory/scripts/factory.py; grep -n "def _slot_dir" -A12 plugins/factory/scripts/factory.py; grep -n "def test_a_gate_with_no_turn_free_never_reads_memory" -B3 -A30 tests/test_machine.py; grep -n "def test_a_hand_gate_with_no_turn_free" -A30 tests/test_hand_gate.py
Exit: 0
Output:
    1437-            pass
    1438-    finally:
    1439-        os.close(taken)
    1440-    assert not isinstance(raised.value, sdlc.MemoryTimeout) and not reads
    1441-    assert "memory" not in capsys.readouterr().err
    1442-    assert _ticket_count(repo) == 0
    1443-
    1444-
    1445-def test_a_hand_gate_behind_the_head_waits_on_memory(repo, capsys, monkeypatch) -> None:
    1446-    """317: `_hand_slot()` as `machine_slots()`: under pressure, behind the head with a slot free,
    1447-    it says, and gives up on, memory (`MemoryTimeout`), never a busy slot; with every slot held it
    1448-    still waits on the slot."""
    1449-    monkeypatch.setattr(sdlc, "MEMORY_POLL", 0.05)
    1450-    monkeypatch.setattr(sdlc, "memory_pressure", lambda: True)
    1451-    where = _common(repo)
    1452-    slot_line = f"{NAME}: waiting for a gate slot (1 of 1 in use), up to 0.5 seconds"
    1453-    token, fd = factory._take_ticket(where, "009-ahead", "land", 0)
    1454-    try:
    1455-        with pytest.raises(sdlc.MemoryTimeout), sdlc._hand_slot(repo, HAND_ONE, NAME, 0.5):
    1456-            pass

### Call 7

Command:
    S=$(mktemp -d) && echo $S && cat > "$S/e2e.sh" <<'EOF'
    # usage: sh e2e.sh <clone>
    C=$1
    R=$(mktemp -d)/repo
    export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null
    export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@example.com GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@example.com
    git init -q -b main "$R" && cd "$R" || exit 9
    mkdir -p .sdlc
    printf '[commands]\ncheck = "echo cpus=$SDLC_CPUS held=${SDLC_MACHINE_HELD:-none}; sleep ${NAP:-0}"\n' > .sdlc/config.toml
    printf '[machine]\nslots = 10\n' > .sdlc/factory.toml
    printf '.claude/\n' > .gitignore
    git add -A && git commit -qm init
    git worktree add -q -b 001-demo .claude/worktrees/001-demo
    mkdir -p .claude/worktrees/001-demo/.sdlc/work/001-demo
    printf -- '---\nid: 001\nslug: demo\ntier: 1\nstage: build\n---\n\n# 001 demo\n' > .claude/worktrees/001-demo/.sdlc/work/001-demo/intent.md
    F="uv run --quiet --script $C/plugins/factory/scripts/factory.py"
    echo "--- one check"; $F check 001; echo "exit $?"
    echo "--- two overlapping checks"
    NAP=8 $F check 001 > a.out 2>&1 & A=$!
    for i in $(seq 100); do grep -q cpus a.out && break; sleep 0.2; done
    $F check 001 > b.out 2>&1 & B=$!
    for i in $(seq 100); do grep -q 'in line' b.out && break; sleep 0.2; done
    echo "status:"; uv run --quiet --script $C/scripts/sdlc.py status 2>&1 | grep -A3 'Gate queue'
    wait $A; echo "a exit $?"; cat a.out; wait $B; echo "b exit $?"; cat b.out
    echo "--- nested check while slot held by another check"
    NAP=8 $F check 001 > a.out 2>&1 & A=$!
    for i in $(seq 100); do grep -q cpus a.out && break; sleep 0.2; done
    SDLC_MACHINE_HELD=7 $F check 001; echo "held=7 exit $?"
    wait $A
    cat > mem.py <<'PY'
    import importlib.util, sys, os
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("factory", sys.argv[1] + "/plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); sys.modules["factory"] = f; spec.loader.exec_module(f)
    f.SLOT_WAIT, f.MEMORY_POLL = 2.0, 0.2
    root, m = Path.cwd(), f.machine_of(10)
    with f.machine_slots(root, m, "001-demo", "gate"):
        reads = []
        f.memory_pressure = lambda: reads.append(1) or True
        for kind in ("gate", "accept", "agent"):
            del reads[:]
            try:
                with f.machine_slots(root, m, "001-demo", kind):
                    print(kind, "started")
            except f.SlotWaitExpired as e:
                print(kind, type(e).__name__, e, "reads:", bool(reads))
    PY
    echo "--- memory short behind a held gate"; uv run --quiet --with python-frontmatter python mem.py "$C"; echo "exit $?"
    EOF
    echo ok
Exit: 0
Output:
    <tmp>/tmp.QwAdJAZkh6
    ok

### Call 8

Command:
    sh <tmp>/tmp.QwAdJAZkh6/e2e.sh "$PWD"
Exit: 0
Output:
    ■ Setup: no record of the plugin version that set this repo up (now 1.14.1)  /sdlc:setup
    a exit 0
    cpus=7 held=none
    b exit 0
    001-demo: waiting for 7 gate slots (7 of 10 in use)
    001-demo: place 1 in line for 7 gate slots (normal; 0 open changes wait on it; waited 0s)
    cpus=7 held=none
    --- nested check while slot held by another check
    cpus=7 held=none
    held=7 exit 0
    --- memory short behind a held gate
    Traceback (most recent call last):
      File "<tmp>/tmp.jd77gdChV3/repo/mem.py", line 4, in <module>
        f = importlib.util.module_from_spec(spec); sys.modules["factory"] = f; spec.loader.exec_module(f)
      File "<frozen importlib._bootstrap_external>", line 850, in exec_module
      File "<frozen importlib._bootstrap>", line 228, in _call_with_frames_removed
      File "<path-to-clone>/.claude/worktrees/355-machine-budget/plugins/factory/scripts/factory.py", line 125, in <module>
        import tomllib
    ModuleNotFoundError: No module named 'tomllib'
    exit 1

### Call 9

Command:
    sed -i '' 's/uv run --quiet --with python-frontmatter python mem.py/uv run --quiet --no-project --python 3.12 --with python-frontmatter python mem.py/' <tmp>/tmp.QwAdJAZkh6/e2e.sh
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

Command:
    sh <tmp>/tmp.QwAdJAZkh6/e2e.sh "$PWD"
Exit: 0
Output:
    ■ Setup: no record of the plugin version that set this repo up (now 1.14.1)  /sdlc:setup
    a exit 0
    cpus=7 held=none
    b exit 0
    001-demo: waiting for 7 gate slots (7 of 10 in use)
    001-demo: place 1 in line for 7 gate slots (normal; 0 open changes wait on it; waited 0s)
    cpus=7 held=none
    --- nested check while slot held by another check
    cpus=7 held=none
    held=7 exit 0
    --- memory short behind a held gate
    001-demo: waiting for 7 gate slots (7 of 10 in use)
    001-demo: place 1 in line for 7 gate slots (normal; 0 open changes wait on it; waited 0s)
    001-demo: waiting for memory (the machine reports memory pressure)
    001-demo: waiting for memory (the machine reports memory pressure)
    gate SlotWaitExpired no 7 gate slots came free in 2.1s reads: False
    accept MemoryWaitExpired no memory came free in 2.1s reads: True
    agent MemoryWaitExpired no memory came free in 2.1s reads: True
    exit 0

### Call 11

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py tests/test_hand_gate.py tests/test_machine.py -n auto
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 30%]
    ........................................................................ [ 61%]
    ........................................................................ [ 91%]
    ....................                                                     [100%]
    236 passed in 36.64s

### Call 12

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py config
Exit: 0
Output:
        "fixture": "tests/fixtures/board/changes"
      },
      "gate_jobs": 1,
      "machine": {
        "slots": 10,
        "gate_jobs": 1,
        "gate_weight": 7
      },
      "park": {
        "exit": null,
        "deadline": 60,
        "retry": 5
      },
      "evidence": {
        "redact": []
      },
      "warnings": [
        "gate_jobs is deprecated: [machine] slots sets the machine's budget, and a gate's weight in it is the plugin's; gate_jobs still bounds the gates at once"
      ]
    }

### Call 13

Command:
    uv run --quiet --script scripts/sdlc.py vet --strict
Exit: 0
Output:
    ■ Problems: 0
        none ✅

