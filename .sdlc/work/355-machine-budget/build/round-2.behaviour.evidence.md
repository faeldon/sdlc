# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 30b42486-2fa7-4a39-b26c-ff5b93210f72
Task: review

### Call 1

Command:
    ls .sdlc/work/355-machine-budget .sdlc/work/355-machine-budget/build .sdlc/work/355-machine-budget/reviews/*; git log --oneline -8; git status --short
Exit: 0
Output:
     M plugins/factory/skills/build/SKILL.md
     M scripts/board.html
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/conftest.py
     M tests/in_process.py
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_factory_agent.py
     M tests/test_factory_gate.py
     M tests/test_factory_loop.py
     M tests/test_factory_park.py
     M tests/test_gate_queue.py
     M tests/test_hand_gate.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_round_tests.py
     M tests/test_train.py
    ?? .sdlc/work/355-machine-budget/
    ?? tests/test_machine.py

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/355-machine-budget/.sdlc/work/355-machine-budget && cat checks.md decisions.md intent.md; cat build/round-2.gate.md; cat reviews/round-1/behaviour.md reviews/round-1/verified.md; cat build/round-2.md
Exit: 0
Output:
    **`plan.md`:** an "As built" entry for round 1 describes the slot rule and lists the new tests, and the earlier "How slots are taken" paragraph is corrected. `notes.md` is unchanged.

    - DECISION: [default] A gate holds one of the first `gate_jobs` slots as its turn, and takes the rest of its weight from any slot, non-turn slots first. Going ahead with that.
      - OPTION: a turn slot plus the rest from anywhere — keeps the `gate_jobs` cap with no new lock name, and a stray agent never holds a gate back; with `gate_jobs > 1` and a crowded pool, a gate may take another gate's turn slot as part of i
      - OPTION: open the whole pool to a gate only when a second gate couldn't fit anyway — a smaller change; still fragments with `gate_jobs = 2` on 10 slots
      - WHY: the verified change's first suggestion, and the spec's Design ("a gate or accept may lock any slot")
    - DECISION: [default] A gate waiting with no turn slot free claims no slots ahead of the steps behind it. Going ahead with that.
      - OPTION: claim nothing — agents keep starting while another gate runs; the waiting gate has to gather its slots once a turn frees
      - OPTION: claim its other slots anyway — the gate starts sooner after the turn frees; agents behind it stall for a whole gate run
      - WHY: R5's "one that couldn't start claims nothing"

    - UNTESTABLE: none
    - PERSON: run three builds and a landing in parallel on one machine, and check that the load average stays near the core count and that `status` and the board list agents and gates with their kinds; the maintainer

    ## Evidence

    $ uv run --group dev ruff check . && uv run --group dev ruff format --check .
    $ SDLC_MACHINE_HELD=1 uv run --group dev pytest -q -n auto tests/test_factory_park.py::test_a_memory_wait_past_its_bound_parks_on_memory tests/test_factory_park.py::test_a_gate_past_the_slot_wait_parks_and_a_check_exits_1 tests/test_factory
    $ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 355

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/355-machine-budget && grep -nE "def (slot_range|take_plan|_take_place|machine_slots|step_weight|cpu_share|_machine|_agent_wait_problem|agent_hold|cmd_check|_gate_step|gate_slot|_slot_line|queue_order|read_ticket|machine_config|child_env)\b|SDLC_MACHINE_HELD|slot_range|turn" plugins/factory/scripts/factory.py | head -80; cat .sdlc/factory.toml .sdlc/config.toml | head -80
Exit: 0
Output:
    # and its selector, and the workflows are the gates themselves, local and CI. Close, the push, the main lock and the factory's landing
    # are where a mistake costs a host's work or history.
    sensitive = [
      ".claude-plugin/",
      ".claude/settings.json",
      "scripts/trackers/",
      "check.sh",
      "round-check.sh",
      ".sdlc/round-tests.py",
      ".github/workflows/",
      "scripts/closing.py",
      "plugins/factory/scripts/landing.py",
      "plugins/factory/scripts/autopilot.py",
    ]
    # What setup copies into a host: a revert here never reaches a host that already ran setup.
    irreversible = ["defaults/", "templates/"]

    [release]
    # The plugins' version lives in their manifests and in pyproject.toml, bumped together: sdlc and
    # the optional sdlc-factory always release as one version.

### Call 4

Command:
    sed -n 4850,5300p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # The machine's share each step is given (237, 355 R11), by `child_env()`: `SDLC_CPUS`, the
    # usable cores times the step's weight over the pool (`machine_share()`), so the steps holding the
    # pool, each running one worker per core it is given, fill the machine once. A host's check may
    # read it (`pytest -n "${SDLC_CPUS:-auto}"`) or ignore it; an agent is asked to keep within it.
    # Set by the script over any value already in the environment. `sdlc.py`'s hand gate keeps
    # copies, pinned by `tests/test_hand_gate.py`.
    SDLC_CPUS = "SDLC_CPUS"
    # The weight an agent session holds (355 R7), in its environment alone: a `factory.py check` it
    # runs waits only for the gate's weight less this. A scheduling hint, not a boundary: an agent
    # that forged it would only jump its own check's wait. `child_env()` strips it from every host
    # command.
    MACHINE_HELD = "SDLC_MACHINE_HELD"


    def usable_cores() -> int:
        """The cores this process may use: `process_cpu_count()` where Python has it (affinity and
        limits), else the affinity's size where the platform has one, else `cpu_count()`, else 1."""
        count = getattr(os, "process_cpu_count", None)
        cores = count() if count else None

### Call 5

Command:
    sed -n 940,1003p plugins/factory/scripts/factory.py; grep -nE "SDLC_MACHINE_HELD|agent_hold\(|machine_slots\(|def cmd_check" -r plugins/factory/scripts; grep -n "SDLC_MACHINE_HELD\|no_machine_hold" -B3 -A4 tests/conftest.py; grep -n "gate queue\|Gate queue\|SLOT_WAIT\|agent slot" plugins/factory/README.md | head -30
Exit: 0
Output:
    plugins/factory/scripts/factory.py:9190:        hold.enter_context(agent_hold(main, cfg["machine"], f"seed-{seed}"))
    30-
    31-
    32-@pytest.fixture(autouse=True)
    33:def no_machine_hold(monkeypatch) -> None:
    34-    """A test never inherits the weight an agent session holds (355 R7): the factory tells every
    35:    agent it starts `SDLC_MACHINE_HELD`, and a `check` a test runs would count it. A test that
    36-    needs it sets it itself."""
    37:    monkeypatch.delenv("SDLC_MACHINE_HELD", raising=False)
    38-
    39-
    40-def _scripts_that_read_memory() -> list[ModuleType]:
    41-    """Every copy of `factory.py` and `sdlc.py` the test modules loaded by path (each a global of
    306:  `waiting for an agent slot (4 of the 4 slots agents may hold in use; 4 of 10 in the pool)`), and
    309:  once it holds its slots. A step waits at most `SLOT_WAIT` (an hour): past it, a build round's gate
    318:  the same `SLOT_WAIT` clock, which `Waited:` counts: past it, a build round's gate parks on
    321:- **The gate queue.** Freed slots go to the waiting step first in line, never to whichever poller
    336:  level changes: `NNN-slug: place 2 in line for an agent slot (normal; 1 open changes wait on it;
    337:  waited 40s)`. `sdlc.py status` lists the line under `Gate queue`, each step's kind and weight with
    495:| `gate` | `build` | the gate's attempt, green, red, or a busy answer that parks it | `GATE_TIMEOUT` (30 minutes) plus `SLOT_WAIT` (an hour) |

### Call 6

Command:
    mktemp -d
Exit: 0
Output:
    <tmp>/tmp.GilFHbYrEU

### Call 7

Command:
    S=<tmp>/tmp.GilFHbYrEU
    cat > "$S/hold.py" <<'EOF'
    import fcntl, os, sys, time
    where, secs = sys.argv[1], float(sys.argv[2])
    fds = []
    for k in sys.argv[3:]:
        fd = os.open(f"{where}/sdlc-factory-gate-{k}.lock", os.O_RDWR | os.O_CREAT, 0o644)
        fcntl.flock(fd, fcntl.LOCK_EX)
        fds.append(fd)
    open(f"{where}/held.flag", "w").close()
    time.sleep(secs)
    EOF
    cat > "$S/e2e.sh" <<'EOF'
    set -u
    W=$1
    S=$(dirname "$0")
    F="$W/plugins/factory/scripts/factory.py"
    R="$S/repo-$$"
    mkdir -p "$R/.sdlc/work/001-a" && cd "$R" && git init -q -b main . && git config user.email t@example.com && git config user.name t
    printf '[commands]\ncheck = "echo CPUS=$SDLC_CPUS HELD=${SDLC_MACHINE_HELD:-none} >> %s/check-$$.out; sleep 4"\n' "$S" > .sdlc/config.toml
    printf '[machine]\nslots = 10\n' > .sdlc/factory.toml
    printf -- '---\nid: 001\nslug: a\ntier: 1\nstage: build\n---\n\n# 001 — a\n' > .sdlc/work/001-a/intent.md
    git add -A && git commit -q -m init
    G="$R/.git"
    run() { uv run --quiet --script "$F" check 001; }
    echo "== one stray agent on slot 6 (the lowest agent slot), 9 of 10 free"
    python3 "$S/hold.py" "$G" 12 6 & H=$!
    for i in $(seq 50); do test -f "$G/held.flag" && break; sleep 0.1; done
    start=$(date +%s); env -u SDLC_MACHINE_HELD uv run --quiet --script "$F" check 001; echo "exit=$? took=$(( $(date +%s) - start ))s"
    wait $H; rm "$G/held.flag"
    echo "== two checks overlapping"
    ( env -u SDLC_MACHINE_HELD uv run --quiet --script "$F" check 001 > "$S/first-$$.out" 2>&1; echo "first exit=$?" >> "$S/first-$$.out" ) & A=$!
    for i in $(seq 50); do test "$(wc -l < "$S/check-$PPID.out" 2>/dev/null || echo 0)" -ge 2 && break; grep -c CPUS "$S"/check-*.out >/dev/null 2>&1; sleep 0.2; done
    sleep 1
    ( env -u SDLC_MACHINE_HELD uv run --quiet --script "$F" check 001 > "$S/second-$$.out" 2>&1; echo "second exit=$?" >> "$S/second-$$.out" ) & B=$!
    sleep 2.5
    echo "-- status while the second waits"
    uv run --quiet --script "$W/scripts/sdlc.py" status | grep -A3 "Gate queue"
    wait $A $B
    cat "$S/first-$$.out" "$S/second-$$.out"
    echo "== nested check (holds 1) while agents hold slots 7 8 9"
    rm -f "$G/held.flag"
    python3 "$S/hold.py" "$G" 12 7 8 9 & H=$!
    for i in $(seq 50); do test -f "$G/held.flag" && break; sleep 0.1; done
    start=$(date +%s); SDLC_MACHINE_HELD=1 uv run --quiet --script "$F" check 001; echo "exit=$? took=$(( $(date +%s) - start ))s"
    wait $H; rm "$G/held.flag"
    echo "== what each check command saw"
    cat "$S"/check-*.out
    EOF
    sh "$S/e2e.sh" "$PWD"
Exit: 1
Output:
      "refusals": [
        "run it from change 001's own worktree, or from the main checkout once /sdlc:intent has made one: this checkout is on 'main', and no worktree has that change's NNN-slug branch"
      ]
    }
    first exit=1
    {
      "refusals": [
        "run it from change 001's own worktree, or from the main checkout once /sdlc:intent has made one: this checkout is on 'main', and no worktree has that change's NNN-slug branch"
      ]
    }
    second exit=1
    == nested check (holds 1) while agents hold slots 7 8 9
    {
      "refusals": [
        "run it from change 001's own worktree, or from the main checkout once /sdlc:intent has made one: this checkout is on 'main', and no worktree has that change's NNN-slug branch"
      ]
    }
    exit=1 took=0s
    == what each check command saw
    cat: <tmp>/tmp.GilFHbYrEU/check-*.out: No such file or directory

### Call 8

Command:
    S=<tmp>/tmp.GilFHbYrEU
    sed -i '' -e 's|git add -A \&\& git commit -q -m init|git commit -q --allow-empty -m first; git add .sdlc/config.toml .sdlc/factory.toml \&\& git commit -q -m init; git worktree add -q -b 001-a .claude/worktrees/001-a; mkdir -p .claude/worktrees/001-a/.sdlc/work; mv .sdlc/work/001-a .claude/worktrees/001-a/.sdlc/work/; G="$R/.git"; cd .claude/worktrees/001-a; git add -A; git commit -q -m one|' -e 's|^G="\$R/.git"$||' -e 's|for i in \$(seq 50); do test "\$(wc -l.*$|for i in $(seq 100); do grep -q CPUS "$S"/check-*.out 2>/dev/null \&\& break; sleep 0.2; done|' "$S/e2e.sh"
    sh "$S/e2e.sh" "$PWD"
Exit: 0
Output:
    == one stray agent on slot 6 (the lowest agent slot), 9 of 10 free
    exit=0 took=4s
    == two checks overlapping
    -- status while the second waits
    ■ Gate queue: 1
        1. 001-a  gate (7)  normal  0 open changes wait on it  waited 2s

    ■ Setup: no record of the plugin version that set this repo up (now 1.14.1)  /sdlc:setup
    first exit=0
    001-a: waiting for 7 gate slots (7 of 10 in use)
    001-a: place 1 in line for 7 gate slots (normal; 0 open changes wait on it; waited 0s)
    second exit=0
    == nested check (holds 1) while agents hold slots 7 8 9
    exit=0 took=5s
    == what each check command saw
    CPUS=7 HELD=none
    CPUS=7 HELD=none
    CPUS=7 HELD=none
    CPUS=7 HELD=none

### Call 9

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py tests/test_hand_gate.py tests/test_machine.py -n auto
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 30%]
    ........................................................................ [ 61%]
    ........................................................................ [ 92%]
    ..................                                                       [100%]
    234 passed in 11.95s

### Call 10

Command:
    SDLC_MACHINE_HELD=1 uv run --group dev pytest -q -n auto tests/test_factory_park.py::test_a_memory_wait_past_its_bound_parks_on_memory tests/test_factory_park.py::test_a_gate_past_the_slot_wait_parks_and_a_check_exits_1 tests/test_factory_gate.py::test_two_checks_with_one_slot_run_one_after_the_other tests/test_factory_gate.py::test_a_check_waits_for_a_gates_slot
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....                                                                     [100%]
    4 passed in 3.54s

### Call 11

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

### Call 12

Command:
    uv run --quiet --script scripts/sdlc.py vet --strict
Exit: 0
Output:
    ■ Problems: 0
        none ✅

### Call 13

Command:
    grep -nE "def test_|parametrize" tests/test_machine.py; sed -n 296,345p plugins/factory/README.md
Exit: 0
Output:
      gate, a `check`, a `precheck`, an agent, a hand gate). Each step ahead claims the free slots it
      may take, up to its weight, so light steps never starve a heavy one, and one that could take none
      of them claims nothing, so no step waits behind one that couldn't start. Within a level, the
      change more open changes wait on (by `depends_on:` or a hold) goes first, then whoever has waited
      longest. A `normal` step that has waited 30 minutes counts as `urgent`, ahead of fresher `normal`
      steps however many changes wait on them, and still behind every landing's step. Nothing pre-empts
      a step already running, a step gone (its ticket's lock free) is skipped and cleared, and memory
      pressure holds the head of the line as it holds any step; a step behind the head that finds a slot
      of its own free reads memory too, and waits on memory, not on a slot, while the machine reports
      pressure. A waiting step prints its place after its waiting line, and again when the place or the
      level changes: `NNN-slug: place 2 in line for an agent slot (normal; 1 open changes wait on it;
      waited 40s)`. `sdlc.py status` lists the line under `Gate queue`, each step's kind and weight with
      it, and the board shows it as a strip.
      To put a change's waiting steps (its gates and agent sessions) ahead of other changes' `normal`
      ones, run this from a terminal in the repo (its main checkout or the change's worktree), and the
      same with `--clear` added to take the mark away:

      ```bash
      uv run --quiet --script <factory>/scripts/factory.py urgent <NNN>
      ```

### Call 14

Command:
    rm <tmp>/tmp.GilFHbYrEU/check-*.out
Exit: 0
Output:
    (Bash completed with no output)

### Call 15

Command:
    sh <tmp>/tmp.GilFHbYrEU/e2e.sh "$PWD"
Exit: 0
Output:
    == one stray agent on slot 6 (the lowest agent slot), 9 of 10 free
    exit=0 took=4s
    == two checks overlapping
    -- status while the second waits
    ■ Gate queue: 1
        1. 001-a  gate (7)  normal  0 open changes wait on it  waited 2s

    ■ Setup: no record of the plugin version that set this repo up (now 1.14.1)  /sdlc:setup
    first exit=0
    001-a: waiting for 7 gate slots (7 of 10 in use)
    001-a: place 1 in line for 7 gate slots (normal; 0 open changes wait on it; waited 0s)
    second exit=0
    == nested check (holds 1) while agents hold slots 7 8 9
    exit=0 took=4s
    == what each check command saw
    CPUS=7 HELD=none
    CPUS=7 HELD=none
    CPUS=7 HELD=none
    CPUS=7 HELD=none

