# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8ab14cea-8d71-4bd3-94a5-14f9dd8f0499
Task: land-review

### Call 1

Command:
    ls .sdlc/work/309-gate-slot-queue .sdlc/work/309-gate-slot-queue/build .sdlc/work/309-gate-slot-queue/reviews .sdlc/work/309-gate-slot-queue/reviews/*; git log --oneline 0e4fbb3e34be5a410f35f7dbb21016b5207711e2..HEAD; git diff --stat 0e4fbb3e34be5a410f35f7dbb21016b5207711e2...HEAD; git status --short
Exit: 0
Output:
     AGENTS.md                                          |   13 +-
     docs/REFERENCE.md                                  |    6 +-
     plugins/factory/README.md                          |   24 +
     plugins/factory/scripts/factory.py                 |  304 ++-
     scripts/board.html                                 |   21 +
     scripts/board.py                                   |    5 +-
     scripts/factory_records.py                         |   64 +
     scripts/sdlc.py                                    |  214 +-
     tests/test_board.py                                |   32 +
     tests/test_gate_queue.py                           |  602 +++++
     tests/test_hand_gate.py                            |  147 ++
     66 files changed, 7791 insertions(+), 30 deletions(-)
     M .sdlc/work/309-gate-slot-queue/runs/land-step.md
     M .sdlc/work/309-gate-slot-queue/runs/land-times.jsonl
     M .sdlc/work/309-gate-slot-queue/runs/reviewer-behaviour.sessions
     M .sdlc/work/309-gate-slot-queue/runs/reviewer-code.sessions
     M .sdlc/work/309-gate-slot-queue/runs/reviewer-docs.sessions
     M .sdlc/work/309-gate-slot-queue/runs/reviewer-test.sessions
    ?? .sdlc/work/309-gate-slot-queue/build/land-1.gate.md
    ?? .sdlc/work/309-gate-slot-queue/runs/reviewer-security.sessions

### Call 2

Command:
    ls .sdlc/work/309-gate-slot-queue/checks.md; cat .sdlc/work/309-gate-slot-queue/reviews/round-2/behaviour.md
Exit: 0
Output:
    - **Unreadable `intent.md` elsewhere:** a factory `check` and a hand gate both exited 0 with a non-UTF-8 file in another worktree.
    - **Two free slots:** five pairs of gates started together printed no waiting or place line.
    - **Cleanup:** no ticket files were left.

    ## Notes

    - **Round 1 changes:** the README gives the command to type and says how `--clear` removes the mark. It no longer says landings never starve builds. The R13 test covers a change of level alone. The tests for the hand gate and the unreadable
    - **Memory hold (not reproduced here):** my earlier reply saw a gate held for memory at the head of the line print only `waiting for memory`, with no new place line. This run met no memory pressure, so none of the evidence below shows it. I
    - **Acceptance checks:** the change folder has no `checks.md`, so there are none to predict.
    - **Suite:** the gate record `build/round-2.gate.md` is green. I did not rerun the whole suite, only the queue tests and the named tests below (37 passed).
    - **Not run end to end:** a real landing gate (`gate --land`) needs a landing round. Its level and place in line rest on the named tests, as do no pre-emption, dead tickets and the autopilot refusal.
    - **Board page:** I did not render the strip in a browser; I checked `/state.json`.
    - **Scratch tree:** the `?? .sdlc/work/` line in the first script's output comes from the fixture's uncommitted `intent.md` files, not from `urgent`.

    ## Evidence

    $ sh /tmp/behaviour309r2b.LqgBuO/e2e.sh
    $ sh /tmp/behaviour309r2b.LqgBuO/extra.sh
    $ uv run --group dev pytest -q tests/test_gate_queue.py tests/test_hand_gate.py::test_the_hand_gate_waits_its_turn tests/test_hand_gate.py::test_the_hand_gate_honours_the_urgent_file tests/test_hand_gate.py::test_the_hand_gate_takes_its_tic
    $ git status --short; grep -n "waiting for a gate slot\|of {jobs} in use\|in use)" plugins/factory/scripts/factory.py; grep -n "urgent" plugins/factory/README.md; grep -n "starve" plugins/factory/README.md; grep -n "def test_a_waiting_gate_

### Call 3

Command:
    git diff 0e4fbb3e34be5a410f35f7dbb21016b5207711e2...HEAD -- plugins/factory/scripts/factory.py scripts/sdlc.py scripts/factory_records.py scripts/board.py scripts/board.html
Exit: 0
Output:
     def _unlock(fd: int) -> None:
    +    """Let go of `_try_lock()`'s lock on `fd`, which stays open: a gate waiting its turn lets a
    +    slot go and tries it again on the same descriptor (309), so a flock is unlocked here too, not
    +    left to the descriptor's close."""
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
    ...
    </persisted-output>

### Call 4

Command:
    git log --oneline -6 0e4fbb3e34be5a410f35f7dbb21016b5207711e2; grep -n "def held\b\|def held(\|def cmd_hold\|HELD_LINE\|^HELD\|def read_hold\|def spend_hold" -A12 plugins/factory/scripts/factory.py | head -80
Exit: 0
Output:
    5862-    text = (text if text.endswith("\n") else text + "\n") + f"RELEASED: {stamp}\n"
    5863-    path = folder / HELD
    5864-    _vouch(root, folder, path, text)
    5865-    path.write_text(text, encoding="utf-8", newline="\n")
    5866-    return stamp
    5867-
    --
    5933:def cmd_hold(
    5934-    root: Path, ident: str, on: str | None, approves: str | None = None, run: str | None = None,
    5935-    release: bool = False, wait: bool = False,
    5936-) -> int:  # fmt: skip
    5937-    """Hold change `ident` until the changes `on` names land (291 R6), after the person's yes:
    5938-    its `depends_on:` set to the union of its ids and `on`'s, ascending, by `set_depends()`, and
    5939-    `runs/held.md` written with them and a UTC stamp, unless it already says them. No agent, no
    5940-    host command, no git write, no stage moved. Refused, writing nothing (R7), under a live
    5941-    autopilot run, for no such change, outside a fresh start (`HOLDS`), for no id, an id naming
    5942-    the change itself, or one `start` wouldn't wait on now (`dep_states()`).
    5943-
    5944-    With `approves` (303 R3), the hold's answer approved the run `start` showed: the record adds
    5945-    `APPROVES:` (`build`, or `spec` for a Tier 2 at `stage: plan`, whose spec-writer alone it

### Call 5

Command:
    sed -n 1,140p tests/test_gate_queue.py; grep -n "def cmd_check\b" -A60 plugins/factory/scripts/factory.py | head -90; grep -n "gate_jobs\|e2e\|sdlc.py\|factory.py" .sdlc/work/309-gate-slot-queue/build/round-2.behaviour.evidence.md | head -60
Exit: 0
Output:
    73:    4925-# more. A reading that is missing or fails is None, which never waits. `sdlc.py`'s hand gate keeps
    94:    grep -n -B3 -A90 "^def _hand_slot" scripts/sdlc.py; grep -n -A60 "def test_the_hand_gate_waits_its_turn\|def test_the_hand_gate_honours_the_urgent\|def test_the_hand_gate_takes_its_ticket" tests/test_hand_gate.py; grep -n -A60 "def t
    129:    sed 's/behaviour309\.jaYtuu/behaviour309r2.6NkxAP/g' /tmp/behaviour309.jaYtuu/e2e.sh > /tmp/behaviour309r2.6NkxAP/e2e.sh
    132:    # After e2e.sh: an unreadable intent elsewhere (C1), urgent from a worktree, two slots uncontested (R12).
    136:    F="uv run --quiet --script $W/plugins/factory/scripts/factory.py"
    137:    C="uv run --quiet --script $W/scripts/sdlc.py"
    147:    printf 'gate_jobs = 2\n' > .sdlc/factory.toml; git commit -qam two
    156:    sh /tmp/behaviour309r2.6NkxAP/e2e.sh
    229:     M plugins/factory/scripts/factory.py
    233:     M scripts/sdlc.py
    250:    mv /tmp/behaviour309r2.6NkxAP /tmp/behaviour309r2.6NkxAP.old.$$ && mkdir -m 700 /tmp/behaviour309r2.6NkxAP && cp /tmp/behaviour309r2.6NkxAP.old.$$/e2e.sh /tmp/behaviour309r2.6NkxAP.old.$$/extra.sh /tmp/behaviour309r2.6NkxAP/ && ls /
    253:    e2e.sh
    260:    sh /tmp/behaviour309r2.6NkxAP/e2e.sh
    322:    git status --short; grep -n "waiting for a gate slot\|of {jobs} in use\|in use)" plugins/factory/scripts/factory.py; grep -n "urgent" plugins/factory/README.md; grep -n "starve" plugins/factory/README.md; grep -n "def test_a_waiting
    368:     M plugins/factory/scripts/factory.py
    372:     M scripts/sdlc.py
    396:    -rw-r--r--@   1 <term>  wheel   3301  8 Dec 05:33 e2e.sh
    408:    S=$(mktemp -d /tmp/behaviour309r2b.XXXXXX) && sed "s#/tmp/behaviour309r2.6NkxAP#$S#g" /tmp/behaviour309r2.6NkxAP/e2e.sh > $S/e2e.sh && sed "s#/tmp/behaviour309r2.6NkxAP#$S#g" /tmp/behaviour309r2.6NkxAP/extra.sh > $S/extra.sh && echo
    416:    sh /tmp/behaviour309r2b.LqgBuO/e2e.sh
    478:    git status --short; grep -n "waiting for a gate slot\|of {jobs} in use\|in use)" plugins/factory/scripts/factory.py; grep -n "urgent" plugins/factory/README.md; grep -n "starve" plugins/factory/README.md; grep -n "def test_a_waiting

### Call 6

Command:
    sed -n 38,66p .sdlc/work/309-gate-slot-queue/build/round-2.behaviour.evidence.md; sed -n 128,160p .sdlc/work/309-gate-slot-queue/build/round-2.behaviour.evidence.md; ls /tmp/behaviour309r2b.LqgBuO/ 2>/dev/null; grep -n "def _change\b\|def _gate_config" -A30 tests/factory_helpers.py
Exit: 0
Output:
    254-
    255-def _gate(root, capsys) -> tuple[int, dict]:
    256-    return _run(capsys, factory.cmd_gate, root, "008")
    257-
    258-
    259-def _fixed(root: Path, n: int = 1) -> None:
    260-    """What a fix does to the round's report and snapshot: added to, so the build is a new one."""
    261-    report = root / ".sdlc" / "work" / NAME / "build" / f"round-{n}.md"
    262-    report.write_text(report.read_text(encoding="utf-8") + "\nFixed it.\n", encoding="utf-8")
    263-
    264-
    265-# ---------------------------------------------------------------- the step record (088)
    266-
    267-
    268-def _step(root: Path) -> Path:
    269-    return root / ".sdlc" / "work" / NAME / factory.STEP
    270-
    271-
    272-def _fields(root: Path) -> dict:
    273-    return factory.read_step(_step(root).read_text(encoding="utf-8"))

### Call 7

Command:
    S=$(mktemp -d /tmp/behaviour309land.XXXXXX) && echo $S && cat > $S/e2e.sh <<'EOF'
    #!/bin/sh
    W=$1
    S=$2
    R=$S/repo
    F="uv run --quiet --script $W/plugins/factory/scripts/factory.py"
    C="uv run --quiet --script $W/scripts/sdlc.py"
    mkdir $R && cd $R || exit 1
    git init -q -b main
    mkdir .sdlc
    cat > .sdlc/config.toml <<CFG
    [commands]
    check = "echo \$(basename \$PWD) >> $S/order.log; case \$PWD in *001-holder) for i in \$(seq 600); do test -f $S/go && break; sleep 0.2; done;; esac"
    CFG
    echo '.claude/' > .gitignore
    git add -A; git commit -qm init
    for n in 001-holder 002-plain 003-blocker 004-waits 005-marked 006-hand 007-held; do
      git worktree add -q .claude/worktrees/$n -b $n
      d=.claude/worktrees/$n/.sdlc/work/$n; mkdir -p $d/runs
      dep=''
      [ $n = 004-waits ] && dep='depends_on: [003]'
      printf -- '---\nid: %s\nslug: %s\nkind: intent\ntier: 1\nstage: build\n%s\n---\n\n# %s\n' ${n%%-*} ${n#*-} "$dep" $n > $d/intent.md
      # an approving, already released hold (303's record shape) on 003
      [ $n = 007-held ] && printf 'HELD: 003\nSINCE: 2026-12-08T00:00:00Z\nAPPROVES: build\n' > $d/runs/held.md
      git -C .claude/worktrees/$n add -A; git -C .claude/worktrees/$n commit -qm $n
    done
    run() { (cd .claude/worktrees/$1 && $F check ${1%%-*} >$S/$1.out 2>$S/$1.err; echo "exit $?" >>$S/$1.err) & }
    tickets() { ls $R/.git | grep -c 'gate-ticket.*json'; }
    upto() { for i in $(seq 150); do [ $(tickets) -ge $1 ] && return; sleep 0.2; done; echo "timeout waiting for $1 tickets"; }
    run 001-holder
    for i in $(seq 150); do grep -q 001 $S/order.log 2>/dev/null && break; sleep 0.2; done
    run 002-plain; upto 1
    run 003-blocker; upto 2
    run 005-marked; upto 3
    ($C gate 006 >$S/hand.out 2>$S/hand.err; echo "exit $?" >>$S/hand.err) &
    upto 4
    echo "=== status before urgent"; $C status | sed -n '/Gate queue/,/^$/p'
    echo "=== urgent 005"; $F urgent 005; echo "exit $?"
    echo "=== urgent 999"; $F urgent 999; echo "exit $?"
    echo "=== porcelain main / 005"; git status --porcelain; git -C .claude/worktrees/005-marked status --porcelain
    echo "=== status after urgent"; $C status | sed -n '/Gate queue/,/^$/p'
    $C board --port 5393 >$S/board.log 2>&1 &
    BP=$!
    for i in $(seq 100); do curl -s 127.0.0.1:5393/state.json >$S/state.json 2>/dev/null && break; sleep 0.2; done
    echo "=== board gate_queue"; python3 -I -c 'import json,sys; print(json.dumps(json.load(open(sys.argv[1]))["gate_queue"]))' $S/state.json
    touch $S/go
    for i in $(seq 200); do [ $(cat $S/*.err | grep -c '^exit ') -ge 5 ] && break; sleep 0.3; done
    echo "=== run order"; cat $S/order.log
    for f in $S/*.err; do echo "--- ${f##*/}"; cat $f; done
    echo "=== hand.out"; tail -n 8 $S/hand.out
    echo "=== ticket files left: $(ls $R/.git | grep -c gate-ticket)"
    echo "=== status sections with none: $($C status | grep -c 'Gate queue')"
    curl -s 127.0.0.1:5393/state.json | python3 -I -c 'import json,sys; print(json.load(sys.stdin)["gate_queue"])'
    echo "=== clear"; $F urgent 005 --clear; echo "exit $?"; cat $R/.git/sdlc-factory-gate-urgent.json
    pkill -f "board --port 5393"; kill $BP 2>/dev/null
    true
    EOF
    lsof -nP -iTCP:5393 -sTCP:LISTEN; sh $S/e2e.sh "$PWD" $S
Exit: 0
Output:
    --- hand.err
    exit 1
    === hand.out
    {
      "refusals": [
        "006-hand is a factory run: its gate is `factory.py gate`"
      ]
    }
    === ticket files left: 0
    === status sections with none: 0
    []
    === clear
    {
      "change": "005-marked",
      "urgent": false
    }
    exit 0
    {
      "changes": {}
    }

### Call 8

Command:
    S=$(mktemp -d /tmp/behaviour309land.XXXXXX) && echo $S && sed -e 's#mkdir -p $d/runs$#mkdir -p $d; [ $n = 007-held ] \&\& mkdir $d/runs#' /tmp/behaviour309land.4CpfWP/e2e.sh > $S/e2e.sh && sh $S/e2e.sh "$PWD" $S
Exit: 0
Output:
      "verdict": "PASS",
      "exit": "0",
      "seconds": 0.0,
      "waited": 0.0,
      "slot": null,
      "tree": "unchanged",
      "to": ".sdlc/work/006-hand/build/gate.md"
    }
    === ticket files left: 0
    === status sections with none: 0
    []
    === clear
    {
      "change": "005-marked",
      "urgent": false
    }
    exit 0
    {
      "changes": {}
    }

### Call 9

Command:
    grep -n "def _hand_slot\|def _gate_jobs\|def _hand_jobs\|_hand_slot(\|def factory_enabled" scripts/sdlc.py; grep -n -A45 "^def _hand_slot" scripts/sdlc.py | head -60; grep -n -B3 -A20 "def _gate_jobs\|def _factory_jobs\|gate_jobs" scripts/sdlc.py | head -70; git show 0e4fbb3e:scripts/sdlc.py | grep -n -A20 "^def _hand_slot"
Exit: 0
Output:
    3554-    home: Path, jobs: int, change: str, wait: float
    3555-) -> Iterator[tuple[int | None, float]]:
    3556-    """Hold one of `jobs` gate slots for the `with` block, as `factory.py`'s `gate_slot()` does,
    3557-    and yield which (`k`) and the seconds waited (0.0 for none). A slot found free while the
    3558-    machine reports memory pressure is let go and memory read again every `MEMORY_POLL`. Each
    3559-    wait says so once on stderr, naming its limit; the two share one clock: past `wait` with no
    3560-    slot, `SlotTimeout`, or `MemoryTimeout` when a slot was free but memory short, every
    3561-    descriptor closed. Outside a git repo there are no slots: `(None, 0.0)`."""
    3562-    common = _git(home, "rev-parse", "--path-format=absolute", "--git-common-dir")
    3563-    if not common:
    3564-        yield None, 0.0
    3565-        return
    3566-    start, fds, held = time.monotonic(), [], None
    3567-    try:
    3568-        for k in range(jobs):
    3569-            fds.append(os.open(Path(common) / SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT, 0o644))
    3570-        said = short_said = False
    3571-        while held is None:
    3572-            held = next((k for k, fd in enumerate(fds) if _try_lock(fd)), None)
    3573-            if held is not None and _short_of_memory():

### Call 10

Command:
    sed -n 640,700p scripts/sdlc.py
Exit: 0
Output:
        for key in DOC_FILES:
            rel = cfg["docs"][key]
            docs[key] = doc_path(root, key, rel) if rel else None
        docs["read_before_design"] = [
            doc_path(root, "read_before_design", rel) for rel in cfg["docs"]["read_before_design"]
        ]
        # Not warned about: the defaults name two places a CLAUDE.md can be, and a repo has one.
        docs["context"] = [doc_path(root, "context", rel) for rel in cfg["docs"]["context"]]
        # Folders and globs, given as written: none is a file to say is missing.
        docs["reviewed"] = list(cfg["docs"]["reviewed"])
        # Not the direction doc, which the first retrospective writes, nor the project, product,
        # health and insights docs, which are off while they don't exist.
        optional = ("direction", "project", "product", "health", "insights")
        for key in (*(k for k in DOC_FILES if k not in optional), "read_before_design"):
            entries = docs[key] if isinstance(docs[key], list) else [docs[key]]
            warnings += [
                f"docs.{key}: {d['path']} doesn't exist" for d in entries if d and not d["exists"]
            ]
        fields, problems = project_doc(root, cfg)
        if docs["project"]:

### Call 11

Command:
    S=$(mktemp -d /tmp/behaviour309land.XXXXXX) && echo $S && sed -e 's#^git add -A; git commit -qm init$#mkdir .claude; echo "{\\"enabledPlugins\\": {\\"sdlc-factory@sdlc\\": true}}" > .claude/settings.json; git add -A; git commit -qm init#' /tmp/behaviour309land.AWjHbu/e2e.sh > $S/e2e.sh && sh $S/e2e.sh "$PWD" $S
Exit: 0
Output:
      "verdict": "PASS",
      "exit": "0",
      "seconds": 0.0,
      "waited": 3.8,
      "slot": 0,
      "tree": "unchanged",
      "to": ".sdlc/work/006-hand/build/gate.md"
    }
    === ticket files left: 0
    === status sections with none: 0
    []
    === clear
    {
      "change": "005-marked",
      "urgent": false
    }
    exit 0
    {
      "changes": {}
    }

### Call 12

Command:
    sed -n 3749,3790p scripts/sdlc.py; uv run --group dev pytest -q tests/test_gate_queue.py tests/test_hand_gate.py tests/test_board.py::test_the_board_shows_the_gate_queue tests/test_board.py::test_an_approving_hold_names_its_run_on_status_and_the_board tests/test_factory_gate.py::test_two_gates_with_a_limit_of_one_run_one_after_the_other
Exit: 0
Output:
            if token is not None:
                _drop_ticket(where, token, ticket_fd)
            for fd in fds:
                os.close(fd)


    def _refused(why: str) -> int:
        print(json.dumps({"refusals": [why]}, indent=2, ensure_ascii=False))
        return 1


    def _ledger_dir(root: Path) -> Path | None:
        """The git common dir, where the factory's records ledger lives; None outside a repo."""
        common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
        return Path(common) if common else None

    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 64%]
    .......................................                                  [100%]
    111 passed in 50.86s

### Call 13

Command:
    S=$(mktemp -d /tmp/behaviour309land.XXXXXX) && echo $S && sed -e 's#order.log; case#order.log; sleep 1; case#' /tmp/behaviour309land.9xLD3f/e2e.sh > $S/e2e.sh && sh $S/e2e.sh "$PWD" $S; git status --short
Exit: 0
Output:
    {
      "change": "005-marked",
      "urgent": false
    }
    exit 0
    {
      "changes": {}
    }
     M .sdlc/work/309-gate-slot-queue/runs/costs.jsonl
     M .sdlc/work/309-gate-slot-queue/runs/land-step.md
     M .sdlc/work/309-gate-slot-queue/runs/land-times.jsonl
     M .sdlc/work/309-gate-slot-queue/runs/reviewer-behaviour.sessions
     M .sdlc/work/309-gate-slot-queue/runs/reviewer-code.sessions
     M .sdlc/work/309-gate-slot-queue/runs/reviewer-docs.sessions
     M .sdlc/work/309-gate-slot-queue/runs/reviewer-test.sessions
     M .sdlc/work/309-gate-slot-queue/runs/reviewer-ui.sessions
     M .sdlc/work/309-gate-slot-queue/runs/reviewer-ux.sessions
    ?? .sdlc/work/309-gate-slot-queue/build/land-1.gate.md
    ?? .sdlc/work/309-gate-slot-queue/reviews/land-1/
    ?? .sdlc/work/309-gate-slot-queue/runs/reviewer-security.sessions

### Call 14

Command:
    mkdir -m 700 /tmp/behaviour309land.de3VmB/final
Exit: 0
Output:
    (Bash completed with no output)

### Call 15

Command:
    sh /tmp/behaviour309land.de3VmB/e2e.sh "$PWD" /tmp/behaviour309land.de3VmB/final
Exit: 0
Output:
      "verdict": "PASS",
      "exit": "0",
      "seconds": 1.0,
      "waited": 5.4,
      "slot": 0,
      "tree": "unchanged",
      "to": ".sdlc/work/006-hand/build/gate.md"
    }
    === ticket files left: 0
    === status sections with none: 0
    []
    === clear
    {
      "change": "005-marked",
      "urgent": false
    }
    exit 0
    {
      "changes": {}
    }

### Call 16

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py tests/test_hand_gate.py tests/test_board.py::test_the_board_shows_the_gate_queue tests/test_board.py::test_an_approving_hold_names_its_run_on_status_and_the_board tests/test_factory_gate.py::test_two_gates_with_a_limit_of_one_run_one_after_the_other
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 64%]
    .......................................                                  [100%]
    111 passed in 45.75s

