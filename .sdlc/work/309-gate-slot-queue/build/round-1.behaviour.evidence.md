# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a1420a4f-1aeb-4f13-9a57-d3ca0ff3e780
Task: review

### Call 1

Command:
    ls .sdlc/work/309-gate-slot-queue .sdlc/work/309-gate-slot-queue/build .sdlc/work/309-gate-slot-queue/reviews 2>/dev/null; git log --oneline | head -8; git status --short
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
    cd <path-to-clone>/.claude/worktrees/309-gate-slot-queue/.sdlc/work/309-gate-slot-queue; cat decisions.md; cat build/round-1.gate.md; cat build/round-1.md; ls checks.md 2>/dev/null; cat plan.md notes.md
Exit: 0
Output:
      `test_the_queue_copies_are_the_factorys` (portable); `test_every_shared_name_is_the_factorys`
      pins the names too.
    - R15 `test_status_shows_the_gate_queue`.
    - R16 `test_the_board_shows_the_gate_queue` (`tests/test_board.py`).
    - R17 the portable marks above, and `tests/test_windows.py`'s scans over the new code.

    ## Rollback

    `git revert` undoes the code. It does not remove files written to the git common dir:
    `sdlc-factory-gate-ticket-*.json`/`.lock` (removed by their own gate; a crashed one's are cleared by
    the next waiter, and harmless to an older script, which never reads them) and
    `sdlc-factory-gate-urgent.json` (read by nothing after a revert). To clear them by hand:
    `rm "$(git rev-parse --git-common-dir)"/sdlc-factory-gate-ticket-* "$(git rev-parse
    --git-common-dir)"/sdlc-factory-gate-urgent.json`.
    # Notes

    - [ ] `closing.py`'s `_flock_unlock()` and `board.py`'s `_release()` are no-ops on POSIX, leaving
      a flock to the descriptor's close. That is right for every caller today, since each closes at
      once, but it is the trap 309 hit in `factory.py`'s `_unlock()`. Make it a real `LOCK_UN` the next
      time `closing.py` is touched for a reason of its own.

### Call 3

Command:
    git diff -- plugins/factory/scripts/factory.py scripts/sdlc.py scripts/factory_records.py scripts/board.py scripts/board.html
Exit: 0
Output:
         if os.name == "nt":
             import msvcrt

             os.lseek(fd, 0, os.SEEK_SET)
             msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
    -    # Elsewhere, closing the descriptor releases a flock.
    +        return
    +    import fcntl
    +
    +    fcntl.flock(fd, fcntl.LOCK_UN)
    +
    +
    +# The queue for the slots (309). A gate that waits leaves a ticket beside the slot locks: its
    +# content in `TICKET_NAME` (change, level, dependents, pid, since) and its liveness in
    +# `TICKET_LOCK`, a lock held on an open descriptor as a slot is, taken before the content is
    +# written, so a ticket whose lock no process holds is a gate gone. A freed slot goes to the best
    +# live ticket by `queue_order()`: level (`QUEUE_LEVELS`), then dependents, then the longest wait.
    +# `urgent` is the person's alone, in `URGENT_FILE`, which only `factory.py urgent` writes; a
    ...
    </persisted-output>

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/309-gate-slot-queue && cat tests/test_gate_queue.py | head -150; grep -n "def cmd_gate\|def cmd_check\|def find_change\|def take_markers\|def autopilot_running\|def _change_trees" plugins/factory/scripts/factory.py; grep -n "def cmd_gate\|def _hand_slot\|SLOT_WAIT\b\|\"gate\"" scripts/sdlc.py | head -30
Exit: 0
Output:
    5067:def cmd_check(root: Path, ident: str) -> int:
    5123:def cmd_gate(root: Path, ident: str, land: bool = False, build: bool = False) -> int:
    137:    "findings", "accept", "gate", "cases", "run-cases", "drop", "upgrade", "base", "resolve",
    2989:SHIP_STEPS = ("rebase", "gate", "review", "asking")
    3086:        _mark_shipping(root, args.id, "gate")
    3177:SLOT_WAIT = GATE_TIMEOUT
    3604:def _hand_slot(
    3727:def cmd_gate(root: Path, ident: str) -> int:
    3767:    slot = _hand_slot(home, jobs, folder.name, SLOT_WAIT) if jobs else nullcontext((None, 0.0))
    3794:            f"the machine stayed short of memory for {_wait_text(SLOT_WAIT)}: nothing was "
    3799:            f"no gate slot came free in {_wait_text(SLOT_WAIT)} ({jobs} of {jobs} in use): "
    3842:    "gate",
    6073:        gate = rec.get("gate") or {}
    6075:        if any(r["kind"] == "gate" for r in reasons) and not green:
    6180:    gate = entry.get("gate") or {}
    6299:    "ship", "drop", "base", "resolve", "sync", "preflight", "findings", "run-cases", "gate",
    9631:        step = "review" if args.fixes else "gate"
    9938:    "check": ("check", "ci", "verify", "test", "tests", "pytest", "lint", "gate"),
    12093:    gate = rec.get("gate")
    12363:        rec["gate"] = hand_gate(folder, home, a["trunk"]) if hand else None

### Call 5

Command:
    cat .sdlc/factory.toml; grep -n "check" .sdlc/config.toml | head; grep -n "def _change\b\|def _gate_config\|def _build_report" -A28 tests/factory_helpers.py; sed -n 5067,5200p plugins/factory/scripts/factory.py; sed -n 1747,1790p plugins/factory/scripts/factory.py; sed -n 923,950p plugins/factory/scripts/factory.py
Exit: 0
Output:
                "has that change's NNN-slug branch"
            )
        rel = work_rel(root)
        folder = root / rel / branch
        if not (folder / "intent.md").is_file():
            return None, f"{rel}/{branch}/intent.md doesn't exist on this branch"
        return folder, None


    def work_rel(root: Path) -> str:
        """The change folder, relative to the checkout: `.sdlc/work`, as `sdlc.py`'s `work_rel()` says,
        kept here because this script never imports that one."""
        return ".sdlc/work"


    def max_runs(cfg: dict) -> int:
        """The most agent runs one build can take, at the full depth: the builder, the approver, and
        each round's reviewers, arbiter, builder resume and the builder's fixes of a red gate. An
        upper bound to show before a person approves the cost, whatever depth the diff turns out to
        need. The docs reviewer is counted in every round, and with `[ui]` complete the UI reviewers

### Call 6

Command:
    mktemp -d /tmp/behaviour309.XXXXXX; cd <path-to-clone>/.claude/worktrees/309-gate-slot-queue; sed -n 3727,3775p scripts/sdlc.py; grep -n '"board"' -A8 scripts/sdlc.py | grep -n "arg\|port" 
Exit: 0
Output:
        path = folder / factory_records.HAND_GATE
        if path.is_file() and not _hand_vouched(checkout, folder, path):
            return _refused(
                f"{factory_records.HAND_GATE.as_posix()} isn't a record the script wrote: remove it, "
                "then run this again; nothing was run"
            )
        # With the factory, the hand gate takes one of its slots; without it, none, as before 113.
        jobs = _gate_jobs_at(home, trunk) if factory_enabled(home)[0] else None
        slot = _hand_slot(home, jobs, folder.name, SLOT_WAIT) if jobs else nullcontext((None, 0.0))
        try:
            with slot as (held, waited):
                fork, paths = _hand_paths(checkout, trunk)
                before = _hand_digests(checkout, paths)
                build = _hand_hash(fork, before)
                start = time.monotonic()
                try:
                    done = subprocess.run(
    13:7803-    arg("--port", type=int, default=5170),
    15:7805-def cli_board(root: Path, home: Path, args) -> int:
    16:7806-    return _load_board().cmd_board(root, args.port)

### Call 7

Command:
    cat > /tmp/behaviour309.wvdwIF/e2e.sh <<'EOF'
    #!/bin/sh
    # Scratch repo, gate_jobs=1: a holder, three waiting checks, a hand gate; urgent, status, board.
    W=<path-to-clone>/.claude/worktrees/309-gate-slot-queue
    S=/tmp/behaviour309.wvdwIF
    R=$S/repo
    F="uv run --quiet --script $W/plugins/factory/scripts/factory.py"
    C="uv run --quiet --script $W/scripts/sdlc.py"
    mkdir -p $R/.sdlc $R/.claude
    cd $R || exit 1
    git init -q -b main
    git config user.name t; git config user.email t@example.com
    printf '[commands]\ncheck = "basename \\"$PWD\\" >> %s/order.log; test -f %s/go || [ \\"$(basename \\"$PWD\\")\\" != 001-holder ] || for i in $(seq 200); do test -f %s/go && break; sleep 0.2; done; sleep 1"\n' $S $S $S > .sdlc/config.toml
    printf 'gate_jobs = 1\n' > .sdlc/factory.toml
    printf '{"enabledPlugins": {"sdlc-factory@sdlc": true}}\n' > .claude/settings.json
    printf '.claude/worktrees/\n' > .gitignore
    git add -A; git commit -qm init
    for n in 001-holder 002-plain 003-blocker 004-waits 005-marked 006-hand; do
      git worktree add -q -b $n .claude/worktrees/$n
      d=.claude/worktrees/$n/.sdlc/work/$n; mkdir -p $d
      dep=""; [ $n = 004-waits ] && dep="[003]"
      printf -- '---\nid: %s\nslug: %s\ntier: 1\nstage: build\ncreated: 2026-12-07\nupdated: 2026-12-07\ndepends_on: %s\n---\n\n# %s\n\n## Problem\n\nx\n' ${n%%-*} ${n#*-} "$dep" $n > $d/intent.md
    done
    run() { (cd $R/.claude/worktrees/$1 && $F check ${1%%-*} >$S/$1.out 2>$S/$1.err; echo "exit $?" >>$S/$1.err) & }
    tickets() { ls $R/.git/sdlc-factory-gate-ticket-*.json 2>/dev/null | wc -l | tr -d ' '; }
    until_n() { for i in $(seq 150); do [ "$(tickets)" = "$1" ] && return; sleep 0.2; done; echo "never saw $1 tickets"; }
    run 001-holder
    for i in $(seq 100); do test -s $S/order.log && break; sleep 0.2; done
    echo "tickets while holder runs: $(tickets)"
    run 002-plain; until_n 1
    run 005-marked; until_n 2
    run 003-blocker; until_n 3
    (cd $R && $C gate 006 >$S/hand.out 2>$S/hand.err; echo "exit $?" >>$S/hand.err) &
    until_n 4
    echo "=== status before urgent"; $C status | sed -n '/Gate queue/,/^$/p'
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
    EOF
    sh /tmp/behaviour309.wvdwIF/e2e.sh
Exit: 0
Output:
    exit 0
    --- hand.err
    006-hand: waiting for a gate slot (1 of 1 in use), up to 30 minutes
    006-hand: place 4 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    006-hand: place 3 in line for a gate slot (normal; 0 open changes wait on it; waited 7s)
    006-hand: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 8s)
    006-hand: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 10s)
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

### Call 8

Command:
    grep -n -A8 "^function dur\|^const dur\|^function plural\|^const plural\|^function h(\|^const h " scripts/board.html
Exit: 0
Output:
    --
    473:function dur(seconds) {
    474-  if (seconds < 60) return `${seconds}s`;
    475-  const m = Math.round(seconds / 60);
    476-  return m < 60 ? `${m}m` : `${Math.floor(m / 60)}h ${m % 60}m`;
    477-}
    478-
    479-// How far a factory run has got: the round's six steps, the current one's time against what it
    480-// typically takes (an estimate, never drawn past the server's cap), and the plan's files touched.
    481-// A landing's track is the same row, labelled with its landing round and the base branch's moves
    --
    555:const plural = (n, word) => `${n} ${word}${n === 1 ? "" : "s"}`;
    556-
    557-function card(c) {
    558-  const have = c.artifacts.map((a) => a.replace(/\.md$/, "") + (c.unfilled.includes(a) ? "~" : ""));
    559-  const meta = [
    560-    c.tier ? `T${c.tier}` : "T?",
    561-    have.join(" ") || "(empty)",
    562-    c.open_questions ? `${c.open_questions} open question(s)` : null,
    563-    c.undone.length ? `${c.undone.length} undone` : null,

### Call 9

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py::test_each_gate_asks_its_level tests/test_gate_queue.py::test_a_freed_slot_goes_to_the_landing_first tests/test_gate_queue.py::test_memory_pressure_holds_the_head_of_the_queue tests/test_gate_queue.py::test_a_dead_ticket_is_ignored_and_cleared tests/test_gate_queue.py::test_urgent_is_the_persons_alone tests/test_gate_queue.py::test_nothing_preempts_a_running_gate tests/test_gate_queue.py::test_urgent_is_set_in_the_common_dir_alone
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..........                                                               [100%]
    10 passed in 8.99s

### Call 10

Command:
    grep -n "\[hidden\]\|\.autopilot-band {" scripts/board.html; git status --short
Exit: 0
Output:
    81:.autopilot-band {
    216:[hidden] { display: none !important; }
    941:  const nodes = [...$("drawer").querySelectorAll(FOCUSABLE)].filter((n) => !n.closest("[hidden]"));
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

### Call 11

Command:
    cd /tmp/behaviour309.wvdwIF && rm -rf repo order.log go state.json board.log *.err *.out
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/309-gate-slot-queue

### Call 12

Command:
    sh /tmp/behaviour309.wvdwIF/e2e.sh
Exit: 0
Output:
    exit 0
    --- hand.err
    006-hand: waiting for a gate slot (1 of 1 in use), up to 30 minutes
    006-hand: place 4 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    006-hand: place 3 in line for a gate slot (normal; 0 open changes wait on it; waited 5s)
    006-hand: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 7s)
    006-hand: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 8s)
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

## Run 2

Session: fdb97571-d16f-4337-a89f-d58485f84222
Task: mend

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/309-gate-slot-queue/.sdlc/work/309-gate-slot-queue; ls -R . ; cat intent.md
Exit: 0
Output:
    others wait on (named on their `depends_on:`, or held on it) has no advantage over one that blocks
    nothing: on 2026-12-07 seven builds queued for one slot while 303 waited on 302, and the supervisor
    could only order the gates by hand by delaying when it started them.

    ## Outcome

    - A waiting gate leaves a ticket beside the slot locks in the git common dir (its change, level,
      process and since when), and a freed slot goes to the best ticket: by level first, landing (every
      train-tip gate and its build) above urgent above normal (build rounds); within a level, a change
      more open changes wait on goes first; then whoever has waited longest.
    - `urgent` is set only by the person, through a `factory.py` command writing the git common dir,
      never a file in a tree an agent could edit; a normal ticket that has waited past a set time counts
      as urgent, so landings can't starve builds for ever.
    - A ticket whose process is gone is ignored and cleared; nothing pre-empts a gate already running;
      memory pressure still holds every gate as today.
    - A waiting gate says its place in line and why (its level, its dependents, its wait), and `status`
      and the board show the queue.
    - With one gate waiting, or with `gate_jobs` slots to spare, a gate starts as it does today.
    - **Moves O3:** the gate that unblocks the most work runs first, and a landing never waits behind
      build rounds.

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/309-gate-slot-queue/.sdlc/work/309-gate-slot-queue; cat spec.md; cat decisions.md
Exit: 0
Output:
    ## Verification

    Run without a person:
    - `./check.sh`: ruff, the format check, pytest and `claude plugin validate --strict`, all green.
    - `uv run --group dev pytest -q tests/test_gate_queue.py tests/test_factory_gate.py tests/test_factory_park.py tests/test_hand_gate.py tests/test_modules.py`: all pass, and no existing test's expected stderr line had to change (R12).
    - `uv run --group dev pytest -q -m portable`: passes, the new portable tests included (CI's Windows job runs these).

    The person's check: on the next day with several builds and a train, at `gate_jobs = 1`:
    - `sdlc.py status` shows a `Gate queue` with the train's tip gate first.
    - A waiting build gate's stderr says its place.
    - `factory.py urgent <id>` moves a build ahead of other builds but not ahead of the landing.
    - The board's strip matches `status`.
    - At the next retrospective, landing gates' `Waited:` figures should be lower than the 2026-11-22 run's 28 minutes behind builds.

    # Decisions

    - [ ] D1 (builder round 1, default): I edited `AGENTS.md` to say the hand gate writes a gate ticket in the git common dir, next to the records-ledger line, as the spec's design says. Going ahead with it unless told otherwise.
      - OPTION: edit AGENTS.md — the map matches the code; core writes two files for the factory to read, not one
      - OPTION: no ticket for the hand gate — the policy sentence stays as it was; the hand gate jumps the queue or starves behind a busy train
      - WHY: the spec's Contracts section named this edit and R14 needs the ticket

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/309-gate-slot-queue/.sdlc/work/309-gate-slot-queue; cat build/round-1.gate.md; cat build/round-1.md; cat plan.md notes.md; cat reviews/round-1/behaviour.md; ls checks.md
Exit: 1
Output:
    - **Uncontested gate:** the first gate printed no waiting or place line.
    - **`status` and the board:** both listed the same queue in the same order. With nothing waiting, `status` had no `Gate queue` section and `/state.json` gave `[]`.
    - **`urgent`:** it wrote its mark in the git common dir, refused an id with no change, and `--clear` removed the mark.
    - **Cleanup:** no ticket files were left afterwards.

    ## Notes

    - There is no `checks.md` in this change folder, so there are no acceptance checks to predict.
    - The gate record `build/round-1.gate.md` is green (`./check.sh`, exit 0), and I did not rerun the suite.
    - I did not run a real landing gate (`gate --land`) end to end, because it needs a landing round. The named tests for the level each gate asks for and for a freed slot going to the landing first both passed.
    - Memory pressure, dead tickets, no pre-emption and the autopilot refusal also rest on the named tests, not the scratch run.
    - I did not render the board's strip in a browser. I checked `/state.json`, and read that the page's `[hidden]` rule hides the strip when the queue is empty.
    - The one `?? .sdlc/work/` line in the scratch run is my fixture's uncommitted `intent.md`, not something `urgent` wrote.
    - The scratch script and repo are in `/tmp/behaviour309.wvdwIF`.

    ## Evidence

    $ sh /tmp/behaviour309.wvdwIF/e2e.sh
    $ cd <path-to-clone>/.claude/worktrees/309-gate-slot-queue && uv run --group dev pytest -q tests/test_gate_queue.py::test_each_gate_asks_its_level tests/test_gate_queue.py::test_a_freed_slot_goes_to_the_landing_first tests/test_gate_queue.p
    ls: checks.md: No such file or directory

### Call 4

Command:
    ls -la /tmp/behaviour309.wvdwIF; cat /tmp/behaviour309.wvdwIF/e2e.sh; git -C <path-to-clone>/.claude/worktrees/309-gate-slot-queue status --short
Exit: 0
Output:
    echo "=== run order"; cat $S/order.log
    for f in $S/*.err; do echo "--- ${f##*/}"; cat $f; done
    echo "=== tickets left: $(ls $R/.git | grep -c gate-ticket)"
    echo "=== status with none"; $C status | grep -c 'Gate queue'
    curl -s 127.0.0.1:5391/state.json | python3 -I -c 'import json,sys; print(json.load(sys.stdin)["gate_queue"])'
    echo "=== clear"; $F urgent 005 --clear; cat $R/.git/sdlc-factory-gate-urgent.json
    pkill -f "board --port 5391"; kill $BP 2>/dev/null
    true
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

### Call 5

Command:
    cd /tmp/behaviour309.wvdwIF && rm -rf repo order.log go state.json board.log *.err *.out
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/309-gate-slot-queue

### Call 6

Command:
    sh /tmp/behaviour309.wvdwIF/e2e.sh
Exit: 0
Output:
    exit 0
    --- hand.err
    006-hand: waiting for a gate slot (1 of 1 in use), up to 30 minutes
    006-hand: place 4 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    006-hand: place 3 in line for a gate slot (normal; 0 open changes wait on it; waited 6s)
    006-hand: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 7s)
    006-hand: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 9s)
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
    uv run --group dev pytest -q tests/test_gate_queue.py::test_each_gate_asks_its_level tests/test_gate_queue.py::test_a_freed_slot_goes_to_the_landing_first tests/test_gate_queue.py::test_memory_pressure_holds_the_head_of_the_queue tests/test_gate_queue.py::test_a_dead_ticket_is_ignored_and_cleared tests/test_gate_queue.py::test_urgent_is_the_persons_alone tests/test_gate_queue.py::test_nothing_preempts_a_running_gate tests/test_gate_queue.py::test_urgent_is_set_in_the_common_dir_alone
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..........                                                               [100%]
    10 passed in 9.26s

### Call 8

Command:
    grep -n "hidden\|gate_queue\|gatequeue\|gate-queue" <path-to-clone>/.claude/worktrees/309-gate-slot-queue/scripts/board.html
Exit: 0
Output:
    230:<div class="scrim" id="scrim" hidden></div>
    231:<aside class="drawer" id="drawer" role="dialog" aria-modal="true" aria-labelledby="d-title" hidden>
    235:    <button class="d-raw" id="d-raw" type="button" aria-pressed="false" hidden>Raw</button>
    396:      // A comment the file's author left: hidden, as any renderer hides it; the raw view shows it.
    504:    parts.push(h("div", { class: "bar", "aria-hidden": "true" },
    729:// The gate queue's strip (309), from `st.gate_queue` alone: each waiting gate in the order a freed
    756:    $("autopilot").hidden = !band;
    758:  const strip = gateQueue(st.gate_queue);
    762:    $("gate-queue").replaceChildren(...(strip ? strip.childNodes : []));
    763:    $("gate-queue").hidden = !strip;
    769:  $("seeds").hidden = !reg;
    850:  $("d-raw").hidden = !md;
    880:  $("d-files").hidden = false;
    885:  $("scrim").hidden = $("drawer").hidden = false;
    899:  $("d-files").hidden = true;
    900:  $("d-raw").hidden = true;
    902:  $("scrim").hidden = $("drawer").hidden = false;
    911:  $("scrim").hidden = $("drawer").hidden = true;
    940:  // A hidden node (the Raw toggle, for a file that isn't markdown) can't take focus.
    941:  const nodes = [...$("drawer").querySelectorAll(FOCUSABLE)].filter((n) => !n.closest("[hidden]"));

## Run 3

Session: 737636a7-20b2-4cab-a5d0-3d855a84b316
Task: reask

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/309-gate-slot-queue/.sdlc/work/309-gate-slot-queue; ls -R .; cat intent.md
Exit: 0
Output:
    others wait on (named on their `depends_on:`, or held on it) has no advantage over one that blocks
    nothing: on 2026-12-07 seven builds queued for one slot while 303 waited on 302, and the supervisor
    could only order the gates by hand by delaying when it started them.

    ## Outcome

    - A waiting gate leaves a ticket beside the slot locks in the git common dir (its change, level,
      process and since when), and a freed slot goes to the best ticket: by level first, landing (every
      train-tip gate and its build) above urgent above normal (build rounds); within a level, a change
      more open changes wait on goes first; then whoever has waited longest.
    - `urgent` is set only by the person, through a `factory.py` command writing the git common dir,
      never a file in a tree an agent could edit; a normal ticket that has waited past a set time counts
      as urgent, so landings can't starve builds for ever.
    - A ticket whose process is gone is ignored and cleared; nothing pre-empts a gate already running;
      memory pressure still holds every gate as today.
    - A waiting gate says its place in line and why (its level, its dependents, its wait), and `status`
      and the board show the queue.
    - With one gate waiting, or with `gate_jobs` slots to spare, a gate starts as it does today.
    - **Moves O3:** the gate that unblocks the most work runs first, and a landing never waits behind
      build rounds.

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/309-gate-slot-queue/.sdlc/work/309-gate-slot-queue; cat spec.md; cat decisions.md
Exit: 0
Output:
    ## Verification

    Run without a person:
    - `./check.sh`: ruff, the format check, pytest and `claude plugin validate --strict`, all green.
    - `uv run --group dev pytest -q tests/test_gate_queue.py tests/test_factory_gate.py tests/test_factory_park.py tests/test_hand_gate.py tests/test_modules.py`: all pass, and no existing test's expected stderr line had to change (R12).
    - `uv run --group dev pytest -q -m portable`: passes, the new portable tests included (CI's Windows job runs these).

    The person's check: on the next day with several builds and a train, at `gate_jobs = 1`:
    - `sdlc.py status` shows a `Gate queue` with the train's tip gate first.
    - A waiting build gate's stderr says its place.
    - `factory.py urgent <id>` moves a build ahead of other builds but not ahead of the landing.
    - The board's strip matches `status`.
    - At the next retrospective, landing gates' `Waited:` figures should be lower than the 2026-11-22 run's 28 minutes behind builds.

    # Decisions

    - [ ] D1 (builder round 1, default): I edited `AGENTS.md` to say the hand gate writes a gate ticket in the git common dir, next to the records-ledger line, as the spec's design says. Going ahead with it unless told otherwise.
      - OPTION: edit AGENTS.md — the map matches the code; core writes two files for the factory to read, not one
      - OPTION: no ticket for the hand gate — the policy sentence stays as it was; the hand gate jumps the queue or starves behind a busy train
      - WHY: the spec's Contracts section named this edit and R14 needs the ticket

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/309-gate-slot-queue/.sdlc/work/309-gate-slot-queue; cat build/round-1.gate.md; cat build/round-1.md; cat plan.md notes.md; cat reviews/round-1/behaviour.md; ls checks.md
Exit: 1
Output:
    - **`status` and the board:** both listed the same queue in the same order. With nothing waiting, `status` had no `Gate queue` section and `/state.json` gave `[]`.
    - **`urgent`:** it wrote its mark in the git common dir, refused an id with no change, and `--clear` removed the mark.
    - **Cleanup:** no ticket files were left afterwards.

    ## Notes

    - This change folder has no `checks.md`, so there are no acceptance checks to predict.
    - The gate record `build/round-1.gate.md` is green (`./check.sh`, exit 0). I did not rerun the suite.
    - I did not run a real landing gate (`gate --land`) end to end, because it needs a landing round. The named tests for the level each gate asks for, and for a freed slot going to the landing first, passed.
    - Memory pressure, dead tickets, no pre-emption and the autopilot refusal also rest on the named tests, not the scratch run.
    - I did not render the board's strip in a browser. I checked `/state.json`, and the page's source hides the strip when the queue is empty.
    - The one `?? .sdlc/work/` line in the scratch run is my fixture's uncommitted `intent.md`, not something `urgent` wrote.
    - The scratch script and repo are in `/tmp/behaviour309.wvdwIF`.

    ## Evidence

    $ sh /tmp/behaviour309.wvdwIF/e2e.sh
    $ cd <path-to-clone>/.claude/worktrees/309-gate-slot-queue && uv run --group dev pytest -q tests/test_gate_queue.py::test_each_gate_asks_its_level tests/test_gate_queue.py::test_a_freed_slot_goes_to_the_landing_first tests/test_gate_queue.p
    $ grep -n "hidden\|gate_queue\|gatequeue\|gate-queue" <path-to-clone>/.claude/worktrees/309-gate-slot-queue/scripts/board.html
    ls: checks.md: No such file or directory

### Call 4

Command:
    ls -la /tmp/behaviour309.wvdwIF; cat /tmp/behaviour309.wvdwIF/e2e.sh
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

### Call 5

Command:
    N=$(mktemp -d /tmp/behaviour309.XXXXXX) && sed "s#^S=.*#S=$N#" /tmp/behaviour309.wvdwIF/e2e.sh > $N/e2e.sh && echo $N; lsof -nP -iTCP:5391 -sTCP:LISTEN || echo "port 5391 free"
Exit: 0
Output:
    /tmp/behaviour309.jaYtuu
    port 5391 free

### Call 6

Command:
    sh /tmp/behaviour309.jaYtuu/e2e.sh
Exit: 0
Output:
    exit 0
    --- hand.err
    006-hand: waiting for a gate slot (1 of 1 in use), up to 30 minutes
    006-hand: place 4 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    006-hand: place 3 in line for a gate slot (normal; 0 open changes wait on it; waited 3s)
    006-hand: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 4s)
    006-hand: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 5s)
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
    cd <path-to-clone>/.claude/worktrees/309-gate-slot-queue && uv run --group dev pytest -q tests/test_gate_queue.py::test_each_gate_asks_its_level tests/test_gate_queue.py::test_a_freed_slot_goes_to_the_landing_first tests/test_gate_queue.py::test_memory_pressure_holds_the_head_of_the_queue tests/test_gate_queue.py::test_a_dead_ticket_is_ignored_and_cleared tests/test_gate_queue.py::test_urgent_is_the_persons_alone tests/test_gate_queue.py::test_nothing_preempts_a_running_gate tests/test_gate_queue.py::test_urgent_is_set_in_the_common_dir_alone
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..........                                                               [100%]
    10 passed in 6.22s

### Call 8

Command:
    grep -n "hidden\|gate_queue\|gatequeue\|gate-queue" <path-to-clone>/.claude/worktrees/309-gate-slot-queue/scripts/board.html
Exit: 0
Output:
    230:<div class="scrim" id="scrim" hidden></div>
    231:<aside class="drawer" id="drawer" role="dialog" aria-modal="true" aria-labelledby="d-title" hidden>
    235:    <button class="d-raw" id="d-raw" type="button" aria-pressed="false" hidden>Raw</button>
    396:      // A comment the file's author left: hidden, as any renderer hides it; the raw view shows it.
    504:    parts.push(h("div", { class: "bar", "aria-hidden": "true" },
    729:// The gate queue's strip (309), from `st.gate_queue` alone: each waiting gate in the order a freed
    756:    $("autopilot").hidden = !band;
    758:  const strip = gateQueue(st.gate_queue);
    762:    $("gate-queue").replaceChildren(...(strip ? strip.childNodes : []));
    763:    $("gate-queue").hidden = !strip;
    769:  $("seeds").hidden = !reg;
    850:  $("d-raw").hidden = !md;
    880:  $("d-files").hidden = false;
    885:  $("scrim").hidden = $("drawer").hidden = false;
    899:  $("d-files").hidden = true;
    900:  $("d-raw").hidden = true;
    902:  $("scrim").hidden = $("drawer").hidden = false;
    911:  $("scrim").hidden = $("drawer").hidden = true;
    940:  // A hidden node (the Raw toggle, for a file that isn't markdown) can't take focus.
    941:  const nodes = [...$("drawer").querySelectorAll(FOCUSABLE)].filter((n) => !n.closest("[hidden]"));

### Call 9

Command:
    lsof -nP -iTCP:5391 -sTCP:LISTEN || echo "port 5391 free"; git -C <path-to-clone>/.claude/worktrees/309-gate-slot-queue status --short
Exit: 0
Output:
    port 5391 free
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

