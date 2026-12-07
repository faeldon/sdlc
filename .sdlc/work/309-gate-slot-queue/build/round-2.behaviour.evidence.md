# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e6188b0b-4830-421c-9af0-267f06774fcd
Task: review

### Call 1

Command:
    ls -R .sdlc/work/309-gate-slot-queue && git log --oneline -6 && git status --short
Exit: 0
Output:
    spec-writer.sessions
    step.md
    57d2a31f Update 2026-11-22-26
    cc1d17bc Retire 2026-11-21-7, 2026-12-04-61
    6b28d3ba Close 301-missing-verdict-mends
    c029e2f6 A reply with no verdict or decision line first is mended, not left to a rerun
    15c749d6 File 2026-12-07-32
    7deadbbe File 2026-12-07-31
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/board.html
     M scripts/board.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_hand_gate.py
    ?? .sdlc/work/309-gate-slot-queue/
    ?? tests/test_gate_queue.py

### Call 2

Command:
    ls /tmp/behaviour309.jaYtuu/ ; cat /tmp/behaviour309.jaYtuu/e2e.sh
Exit: 0
Output:
    echo "=== urgent 005"; $F urgent 005; echo "exit $?"
    echo "=== urgent 999"; $F urgent 999; echo "exit $?"
    cat $R/.git/sdlc-factory-gate-urgent.json
    echo "=== trees (status --porcelain, main then 005)"; git status --porcelain; git -C .claude/worktrees/005-marked status --porcelain
    echo "=== status after urgent"; $C status | sed -n '/Gate queue/,/^$/p'
    $C board --port 5391 >$S/board.log 2>&1 &
    BP=$!
    for i in $(seq 100); do curl -s 127.0.0.1:5391/state.json >$S/state.json 2>/dev/null && break; sleep 0.2; done
    echo "=== board gate_queue"; python3 -I -c 'import json,sys; print(json.dumps(json.load(open(sys.argv[1]))["gate_queue"]))' $S/state.json
    touch $S/go
    wait_all() { for i in $(seq 200); do [ $(grep -l '^exit ' $S/*.err 2>/dev/null | wc -l) -ge 5 ] && return; sleep 0.3; done; echo timeout; }
    wait_all
    echo "=== run order"; cat $S/order.log
    for f in $S/*.err; do echo "--- ${f##*/}"; cat $f; done
    echo "=== tickets left: $(ls $R/.git | grep -c gate-ticket)"
    echo "=== status with none"; $C status | grep -c 'Gate queue'
    curl -s 127.0.0.1:5391/state.json | python3 -I -c 'import json,sys; print(json.load(sys.stdin)["gate_queue"])'
    echo "=== clear"; $F urgent 005 --clear; cat $R/.git/sdlc-factory-gate-urgent.json
    pkill -f "board --port 5391"; kill $BP 2>/dev/null
    true

### Call 3

Command:
    git diff plugins/factory/README.md; grep -n -A110 "^def gate_slot\|^def gate_dependents\|^SLOT_GRACE" plugins/factory/scripts/factory.py
Exit: 0
Output:
    4922-# `MEMORY_POLL` seconds while a slot is free and the machine reports pressure. Pressure is macOS's
    4923-# kernel level of 2 (warn) or more, Linux's PSI `some avg10` of `MEMORY_PSI` or more (else, with no
    4924-# PSI, `MemAvailable` under `MEMORY_FREE` of `MemTotal`), Windows' memory load of `MEMORY_LOAD` or
    4925-# more. A reading that is missing or fails is None, which never waits. `sdlc.py`'s hand gate keeps
    4926-# copies, pinned by `tests/test_hand_gate.py`.
    4927-MEMORY_POLL = 5.0
    4928-MEMORY_PSI = 10.0
    4929-MEMORY_FREE = 0.10
    4930-MEMORY_LOAD = 90
    4931-MACOS_PRESSURE = ("sysctl", "-n", "kern.memorystatus_vm_pressure_level")
    4932-# This repo's test suite's own switch (239), never a host's: `tests/conftest.py` sets it to `1` for
    4933-# every test not marked `real_memory`, so a gate a test starts, in its process or a child, never
    4934-# reads the machine's memory. A real gate never has it set.
    4935-NO_MEMORY_READING = "SDLC_NO_MEMORY_READING"
    4936-
    4937-
    4938-def pressure_of(system: str, text: str) -> bool | None:
    4939-    """Whether `text`, a platform's raw reading, says the machine is short of memory: `system` is
    4940-    `darwin` (the `sysctl` level), `linux-psi` (`/proc/pressure/memory`), `linux-meminfo`
    4941-    (`/proc/meminfo`) or `win32` (the memory load, as text). None for anything that won't parse,

### Call 4

Command:
    grep -n -B3 -A90 "^def _hand_slot" scripts/sdlc.py; grep -n -A60 "def test_the_hand_gate_waits_its_turn\|def test_the_hand_gate_honours_the_urgent\|def test_the_hand_gate_takes_its_ticket" tests/test_hand_gate.py; grep -n -A60 "def test_a_waiting_gate_says_its_place\|def test_an_unreadable_intent" tests/test_gate_queue.py
Exit: 0
Output:
    489-# ---------------------------------------------------------------- the person's urgent (R7, R8)
    490-
    491-
    492-def _urgent_file(root: Path) -> Path:
    493-    return _common(root) / factory.URGENT_FILE
    494-
    495-
    496-def _main_and_tree(tmp_path: Path) -> tuple[Path, Path]:
    497-    """The main checkout on `main` and the change's worktree, both committed clean."""
    498-    root = _change(tmp_path)
    499-    _git(root, "add", "-A")
    500-    _git(root, "commit", "-q", "-m", "the change")
    501-    _git(root, "checkout", "-q", "main")
    502-    tree = root / ".claude" / "worktrees" / NAME
    503-    _git(root, "worktree", "add", "-q", str(tree), NAME)
    504-    (root / ".gitignore").write_text(".claude/\n", encoding="utf-8")
    505-    _git(root, "add", ".gitignore")
    506-    _git(root, "commit", "-q", "-m", "ignore worktrees")
    507-    return root, tree
    508-

### Call 5

Command:
    mktemp -d /tmp/behaviour309r2.XXXXXX; lsof -nP -iTCP:5391 -sTCP:LISTEN; true
Exit: 0
Output:
    /tmp/behaviour309r2.6NkxAP

### Call 6

Command:
    sed 's/behaviour309\.jaYtuu/behaviour309r2.6NkxAP/g' /tmp/behaviour309.jaYtuu/e2e.sh > /tmp/behaviour309r2.6NkxAP/e2e.sh
    cat > /tmp/behaviour309r2.6NkxAP/extra.sh <<'EOF'
    #!/bin/sh
    # After e2e.sh: an unreadable intent elsewhere (C1), urgent from a worktree, two slots uncontested (R12).
    W=<path-to-clone>/.claude/worktrees/309-gate-slot-queue
    S=/tmp/behaviour309r2.6NkxAP
    R=$S/repo
    F="uv run --quiet --script $W/plugins/factory/scripts/factory.py"
    C="uv run --quiet --script $W/scripts/sdlc.py"
    cd $R/.claude/worktrees/002-plain || exit 1
    echo "=== urgent from a worktree"; $F urgent 003; echo "exit $?"; $F urgent 003 --clear; echo "exit $?"
    cd $R || exit 1
    printf -- '---\nstage: build\ndepends_on: [002]\n---\n\377\376\n' > .claude/worktrees/006-hand/.sdlc/work/006-hand/intent.md
    echo "=== factory check with a non-UTF-8 intent.md elsewhere"
    (cd .claude/worktrees/002-plain && $F check 002 >$S/c1.out 2>$S/c1.err; echo "exit $?"); cat $S/c1.err
    echo "=== hand gate with the same"
    $C gate 005 >$S/c1h.out 2>$S/c1h.err; echo "exit $?"; cat $S/c1h.err
    git -C .claude/worktrees/006-hand checkout -q -- . 2>/dev/null; rm .claude/worktrees/006-hand/.sdlc/work/006-hand/intent.md
    printf 'gate_jobs = 2\n' > .sdlc/factory.toml; git commit -qam two
    for i in 1 2 3 4 5; do
      (cd .claude/worktrees/002-plain && $F check 002 >$S/a.out 2>$S/a$i.err; echo "exit $?" >>$S/a$i.err) &
      (cd .claude/worktrees/003-blocker && $F check 003 >$S/b.out 2>$S/b$i.err; echo "exit $?" >>$S/b$i.err) &
      wait
    done
    echo "=== two slots, five pairs started together"; cat $S/a[1-5].err $S/b[1-5].err | sort | uniq -c
    echo "=== tickets left: $(ls $R/.git | grep -c gate-ticket)"
    EOF
    sh /tmp/behaviour309r2.6NkxAP/e2e.sh
Exit: 0
Output:
    exit 0
    --- hand.err
    006-hand: waiting for a gate slot (1 of 1 in use), up to 30 minutes
    006-hand: place 4 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    006-hand: place 3 in line for a gate slot (normal; 0 open changes wait on it; waited 10s)
    006-hand: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 12s)
    006-hand: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 13s)
    exit 0
    === tickets left: 0
    === status with none
    0
    []
    === clear
    {
      "change": "005-marked",
      "urgent": false
    }
    {
      "changes": {}
    }

### Call 7

Command:
    sh /tmp/behaviour309r2.6NkxAP/extra.sh
Exit: 0
Output:
    === urgent from a worktree
    {
      "change": "003-blocker",
      "urgent": true
    }
    exit 0
    {
      "change": "003-blocker",
      "urgent": false
    }
    exit 0
    === factory check with a non-UTF-8 intent.md elsewhere
    exit 0
    === hand gate with the same
    exit 0
    === two slots, five pairs started together
      10 exit 0
    === tickets left: 0

### Call 8

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py tests/test_hand_gate.py::test_the_hand_gate_waits_its_turn tests/test_hand_gate.py::test_the_hand_gate_honours_the_urgent_file tests/test_hand_gate.py::test_the_hand_gate_takes_its_ticket_away_on_every_way_out tests/test_factory_gate.py::test_two_gates_with_a_limit_of_one_run_one_after_the_other
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .....................................                                    [100%]
    37 passed in 41.86s

## Run 2

Session: 83703722-c780-4a4f-a83e-791c182ed9c7
Task: mend

### Call 1

Command:
    ls -la /tmp/behaviour309r2.6NkxAP/ ; ls .sdlc/work/309-gate-slot-queue .sdlc/work/309-gate-slot-queue/reviews/* .sdlc/work/309-gate-slot-queue/build; git status --short; git log --oneline -8
Exit: 0
Output:
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/board.html
     M scripts/board.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_hand_gate.py
    ?? .sdlc/work/309-gate-slot-queue/
    ?? tests/test_gate_queue.py
    57d2a31f Update 2026-11-22-26
    cc1d17bc Retire 2026-11-21-7, 2026-12-04-61
    6b28d3ba Close 301-missing-verdict-mends
    c029e2f6 A reply with no verdict or decision line first is mended, not left to a rerun
    15c749d6 File 2026-12-07-32
    7deadbbe File 2026-12-07-31
    a85a773a File 2026-12-07-30
    9d94d805 Close 300-evidence-path-placeholder

### Call 2

Command:
    mv /tmp/behaviour309r2.6NkxAP /tmp/behaviour309r2.6NkxAP.old.$$ && mkdir -m 700 /tmp/behaviour309r2.6NkxAP && cp /tmp/behaviour309r2.6NkxAP.old.$$/e2e.sh /tmp/behaviour309r2.6NkxAP.old.$$/extra.sh /tmp/behaviour309r2.6NkxAP/ && ls /tmp/behaviour309r2.6NkxAP; lsof -nP -iTCP:5391 -sTCP:LISTEN || echo "port 5391 free"
Exit: 0
Output:
    e2e.sh
    extra.sh
    port 5391 free

### Call 3

Command:
    sh /tmp/behaviour309r2.6NkxAP/e2e.sh
Exit: 0
Output:
    --- hand.err
    006-hand: waiting for a gate slot (1 of 1 in use), up to 30 minutes
    006-hand: place 5 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    006-hand: place 4 in line for a gate slot (normal; 0 open changes wait on it; waited 27s)
    006-hand: place 3 in line for a gate slot (normal; 0 open changes wait on it; waited 28s)
    006-hand: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 29s)
    006-hand: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 31s)
    exit 0
    === tickets left: 0
    === status with none
    0
    []
    === clear
    {
      "change": "005-marked",
      "urgent": false
    }
    {
      "changes": {}
    }

### Call 4

Command:
    sh /tmp/behaviour309r2.6NkxAP/extra.sh
Exit: 0
Output:
    === urgent from a worktree
    {
      "change": "003-blocker",
      "urgent": true
    }
    exit 0
    {
      "change": "003-blocker",
      "urgent": false
    }
    exit 0
    === factory check with a non-UTF-8 intent.md elsewhere
    exit 0
    === hand gate with the same
    exit 0
    === two slots, five pairs started together
      10 exit 0
    === tickets left: 0

### Call 5

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py tests/test_hand_gate.py::test_the_hand_gate_waits_its_turn tests/test_hand_gate.py::test_the_hand_gate_honours_the_urgent_file tests/test_hand_gate.py::test_the_hand_gate_takes_its_ticket_away_on_every_way_out tests/test_factory_gate.py::test_two_gates_with_a_limit_of_one_run_one_after_the_other
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .....................................                                    [100%]
    37 passed in 29.44s

### Call 6

Command:
    git status --short; grep -n "waiting for a gate slot\|of {jobs} in use\|in use)" plugins/factory/scripts/factory.py; grep -n "urgent" plugins/factory/README.md; grep -n "starve" plugins/factory/README.md; grep -n "def test_a_waiting_gate_says_its_place\|def test_.*unreadable\|def test_.*utf\|def test_.*level" tests/test_gate_queue.py; grep -n "dependents\|dead" tests/test_hand_gate.py
Exit: 0
Output:
    631:    for text in [None, "[park]\ndeadline = 10\n", "[park]\ndeadline = 0\n",
    632:                 "[park]\ndeadline = 1441\n", '[park]\ndeadline = "5"\n',
    633:                 "[park]\ndeadline = true\n", "[park]\nexit = 75\n", "park = 3\n",
    637:        _write(repo / ".sdlc" / "factory.toml", "[park]\ndeadline = 900\n")
    638:        ours = sdlc._park_deadline_at(repo, "main")
    639:        assert ours == factory.parking._park(repo)[0]["deadline"], text
    1094:    """309 R14: a hand gate waiting first keeps a ticket at `normal` with its change's dependents
    1109:        assert (ticket["change"], ticket["level"], ticket["dependents"]) == (NAME, "normal", 1)
    1138:def test_the_hand_gate_counts_its_dependents(repo) -> None:
    1152:    assert sdlc._hand_dependents(repo, NAME) == 3
    1161:    `status` and the board read, ahead of an older `normal` ticket with more dependents."""
    1179:def _dead_ahead(repo: Path) -> None:
    1183:    (common / records.TICKET_NAME.format("1-dead")).write_text(
    1184:        json.dumps({"change": "009-gone", "level": "land", "dependents": 0, "pid": 1,
    1187:    (common / records.TICKET_LOCK.format("1-dead")).write_text("", encoding="utf-8")
    1192:    dead ticket ahead of it is removed while it waits."""
    1193:    _dead_ahead(repo)
    1201:    assert _ticket_count(repo) == 0, "a slot timeout, or the dead ticket, left a file"
    1202:    _dead_ahead(repo)
    1207:    assert _ticket_count(repo) == 0, "a memory timeout, or the dead ticket, left a file"

## Run 3

Session: 6cd7e9a1-8d0d-4522-bcbb-ba81733bf0dc
Task: reask

### Call 1

Command:
    ls -R .sdlc/work/309-gate-slot-queue && git log --oneline -8 && git status --short
Exit: 0
Output:
    57d2a31f Update 2026-11-22-26
    cc1d17bc Retire 2026-11-21-7, 2026-12-04-61
    6b28d3ba Close 301-missing-verdict-mends
    c029e2f6 A reply with no verdict or decision line first is mended, not left to a rerun
    15c749d6 File 2026-12-07-32
    7deadbbe File 2026-12-07-31
    a85a773a File 2026-12-07-30
    9d94d805 Close 300-evidence-path-placeholder
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/board.html
     M scripts/board.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_hand_gate.py
    ?? .sdlc/work/309-gate-slot-queue/
    ?? tests/test_gate_queue.py

### Call 2

Command:
    ls -la /tmp/behaviour309r2.6NkxAP/ 2>&1
Exit: 0
Output:
    -rw-r--r--@   1 <term>  wheel      7  8 Dec 05:35 a5.err
    -rw-r--r--@   1 <term>  wheel      0  8 Dec 05:35 b.out
    -rw-r--r--@   1 <term>  wheel      7  8 Dec 05:34 b1.err
    -rw-r--r--@   1 <term>  wheel      7  8 Dec 05:34 b2.err
    -rw-r--r--@   1 <term>  wheel      7  8 Dec 05:34 b3.err
    -rw-r--r--@   1 <term>  wheel      7  8 Dec 05:35 b4.err
    -rw-r--r--@   1 <term>  wheel      7  8 Dec 05:35 b5.err
    -rw-r--r--@   1 <term>  wheel     57  8 Dec 05:34 board.log
    -rw-r--r--@   1 <term>  wheel      0  8 Dec 05:34 c1.err
    -rw-r--r--@   1 <term>  wheel      0  8 Dec 05:34 c1.out
    -rw-r--r--@   1 <term>  wheel      0  8 Dec 05:34 c1h.err
    -rw-r--r--@   1 <term>  wheel    199  8 Dec 05:34 c1h.out
    -rw-r--r--@   1 <term>  wheel   3301  8 Dec 05:33 e2e.sh
    -rw-r--r--@   1 <term>  wheel   1505  8 Dec 05:33 extra.sh
    -rw-r--r--@   1 <term>  wheel      0  8 Dec 05:34 go
    -rw-r--r--@   1 <term>  wheel    524  8 Dec 05:34 hand.err
    -rw-r--r--@   1 <term>  wheel    196  8 Dec 05:34 hand.out
    -rw-r--r--@   1 <term>  wheel    184  8 Dec 05:35 order.log
    drwxr-xr-x@   6 <term>  wheel    192  8 Dec 05:33 repo
    -rw-r--r--@   1 <term>  wheel   4334  8 Dec 05:34 state.json

### Call 3

Command:
    S=$(mktemp -d /tmp/behaviour309r2b.XXXXXX) && sed "s#/tmp/behaviour309r2.6NkxAP#$S#g" /tmp/behaviour309r2.6NkxAP/e2e.sh > $S/e2e.sh && sed "s#/tmp/behaviour309r2.6NkxAP#$S#g" /tmp/behaviour309r2.6NkxAP/extra.sh > $S/extra.sh && echo $S; lsof -nP -iTCP:5391 -sTCP:LISTEN; true
Exit: 0
Output:
    /tmp/behaviour309r2b.LqgBuO

### Call 4

Command:
    sh /tmp/behaviour309r2b.LqgBuO/e2e.sh
Exit: 0
Output:
    exit 0
    --- hand.err
    006-hand: waiting for a gate slot (1 of 1 in use), up to 30 minutes
    006-hand: place 4 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    006-hand: place 3 in line for a gate slot (normal; 0 open changes wait on it; waited 5s)
    006-hand: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 6s)
    006-hand: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 7s)
    exit 0
    === tickets left: 0
    === status with none
    0
    []
    === clear
    {
      "change": "005-marked",
      "urgent": false
    }
    {
      "changes": {}
    }

### Call 5

Command:
    sh /tmp/behaviour309r2b.LqgBuO/extra.sh
Exit: 0
Output:
    === urgent from a worktree
    {
      "change": "003-blocker",
      "urgent": true
    }
    exit 0
    {
      "change": "003-blocker",
      "urgent": false
    }
    exit 0
    === factory check with a non-UTF-8 intent.md elsewhere
    exit 0
    === hand gate with the same
    exit 0
    === two slots, five pairs started together
      10 exit 0
    === tickets left: 0

### Call 6

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py tests/test_hand_gate.py::test_the_hand_gate_waits_its_turn tests/test_hand_gate.py::test_the_hand_gate_honours_the_urgent_file tests/test_hand_gate.py::test_the_hand_gate_takes_its_ticket_away_on_every_way_out tests/test_factory_gate.py::test_two_gates_with_a_limit_of_one_run_one_after_the_other
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .....................................                                    [100%]
    37 passed in 25.51s

### Call 7

Command:
    git status --short; grep -n "waiting for a gate slot\|of {jobs} in use\|in use)" plugins/factory/scripts/factory.py; grep -n "urgent" plugins/factory/README.md; grep -n "starve" plugins/factory/README.md; grep -n "def test_a_waiting_gate_says_its_place\|def test_.*unreadable\|def test_.*utf\|def test_.*level" tests/test_gate_queue.py; grep -n "dependents\|dead" tests/test_hand_gate.py
Exit: 0
Output:
    631:    for text in [None, "[park]\ndeadline = 10\n", "[park]\ndeadline = 0\n",
    632:                 "[park]\ndeadline = 1441\n", '[park]\ndeadline = "5"\n',
    633:                 "[park]\ndeadline = true\n", "[park]\nexit = 75\n", "park = 3\n",
    637:        _write(repo / ".sdlc" / "factory.toml", "[park]\ndeadline = 900\n")
    638:        ours = sdlc._park_deadline_at(repo, "main")
    639:        assert ours == factory.parking._park(repo)[0]["deadline"], text
    1094:    """309 R14: a hand gate waiting first keeps a ticket at `normal` with its change's dependents
    1109:        assert (ticket["change"], ticket["level"], ticket["dependents"]) == (NAME, "normal", 1)
    1138:def test_the_hand_gate_counts_its_dependents(repo) -> None:
    1152:    assert sdlc._hand_dependents(repo, NAME) == 3
    1161:    `status` and the board read, ahead of an older `normal` ticket with more dependents."""
    1179:def _dead_ahead(repo: Path) -> None:
    1183:    (common / records.TICKET_NAME.format("1-dead")).write_text(
    1184:        json.dumps({"change": "009-gone", "level": "land", "dependents": 0, "pid": 1,
    1187:    (common / records.TICKET_LOCK.format("1-dead")).write_text("", encoding="utf-8")
    1192:    dead ticket ahead of it is removed while it waits."""
    1193:    _dead_ahead(repo)
    1201:    assert _ticket_count(repo) == 0, "a slot timeout, or the dead ticket, left a file"
    1202:    _dead_ahead(repo)
    1207:    assert _ticket_count(repo) == 0, "a memory timeout, or the dead ticket, left a file"

