# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 613b622c-7ec0-4629-93ca-c465d374f872
Task: review

### Call 1

Command:
    echo $SDLC_CPUS && ls .sdlc/work/359-board-machine-waits .sdlc/work/359-board-machine-waits/build .sdlc/work/359-board-machine-waits/reviews/* .sdlc/work/359-board-machine-waits/runs; git log --oneline -8; git status --short
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M scripts/board.html
     M scripts/board.py
     M scripts/closing.py
     M scripts/factory_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M scripts/sdlc.py
     M tests/in_process.py
     M tests/test_archive.py
     M tests/test_board.py
     M tests/test_board_browser.py
     M tests/test_gate_queue.py
     M tests/test_machine.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_retro.py
    ?? .sdlc/work/359-board-machine-waits/

### Call 2

Command:
    git diff plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py; cat .sdlc/work/359-board-machine-waits/build/round-2.files
Exit: 0
Output:
    16df06d44280516b4674f66a5bc5e35aab1417499503dfea9974ebe785c0c26b  docs/REFERENCE.md
    47473272e31c4b3ed469aa6495cfdb49524f8d55ccd553fac3bc3950b9a531ff  plugins/factory/README.md
    dd2e687fd85c5a5c31326a1bfbcb8df399961527981a111354bc4734e4d4a0ad  plugins/factory/scripts/factory.py
    f125ee1314938fbc5591a4a4ca49afbbaa8e670a55b7fbfdde7d70beda150ede  plugins/factory/scripts/landing.py
    4429e6fcbbe6a4c031a943f7c45329fbd7f57e66ee7276f9320598458d6af18b  scripts/board.html
    be5c61198af8b1f41936fc3ab12127678d555f59394c81a17527ce532e345f71  scripts/board.py
    67aee8cc617540010fe42087eb2c5a6b4f17380b7b99f55470cab3999d0d578e  scripts/closing.py
    02e81a8e0b0cd32848e65b8b39dd934a087ad1e339085d257b825681deb09d2b  scripts/factory_records.py
    0966453237678858f1f1896e8d3cdd66a2a05f43ced891d034301d76dbc7144f  scripts/metrics.py
    191572f322faa5e59d66e71b1dcc4bc18cf6c2c82a609783cdc2615bd0ec659a  scripts/retro.py
    80bae2a1efb88f216203afee8232cd298b053743d1b0a01aa9d7ad5b7660b98d  scripts/sdlc.py
    1e6ce5a1b07c920cf401ee01157464506531a341f0d4d9152ff5537e930ec3b4  tests/in_process.py
    28757eebefa1ab5351059bf2130b5cd2c3a78155b17a953137eaa73277133a13  tests/test_archive.py
    4454307077fe4c44400d52213efb58aa4c7d67e71d636cc1e3ace32073de1127  tests/test_board.py
    57b4089f86f81dc01f108796e01bdf173c78a2c46d3145566169b9dc103b5fa5  tests/test_board_browser.py
    ce1566dc4b1d9e802767051c0428f35ed1d07c778a100b7d8cdcd5476874b5c0  tests/test_gate_queue.py
    e4f3253de17fc1698dad1c57eb48fbb6fd8b4e0e4b67b1bab69b7c139ec3762a  tests/test_machine.py
    1267b6d7ea76a1a74192db1cd486c5f417e59985655cdb5256f191647c156aed  tests/test_metrics.py
    79ddece92ea05a24bba44897b7315401e0ec0b79c91c73781a79c74c4a46df0a  tests/test_modules.py
    997fdca2f19750eabe6917162e2e25504d8ad1bd9e5b734666b29e379422aae0  tests/test_retro.py

### Call 3

Command:
    git diff tests/test_archive.py tests/test_gate_queue.py; git diff tests/test_machine.py | head -250; git diff docs/REFERENCE.md; ls -d /tmp/b359b.* 2>/dev/null
Exit: 0
Output:
         }  # fmt: skip


    @@ -2613,12 +2616,13 @@ def test_close_splits_a_factory_changes_idle(tmp_path, gh, monkeypatch) -> None:
         lead = _lead([line])
         assert _idle_fields(lead) == {
             "idle_decide": 5, "idle_asked": 3, "idle_gate": 2, "idle_slot": 1, "idle_rest": 4,
    +        "idle_pool": 0, "idle_memory": 0,
         }  # fmt: skip
         assert sum(_idle_fields(lead).values()) == lead["idle"]
         assert {k: v for k, v in lead.items() if not k.startswith("idle_")} == {
             "lead": 240, "queued": 60, "agents": 85, "idle": 15, "ready_wait": 20, "landing": 60,
             "wait_checks": 0, "wait_asked": 2, "wait_train": 0, "wait_gate": 0, "wait_slot": 0,
    -        "wait_rest": 18, "source": "runs",
    +        "wait_rest": 18, "wait_pool": 0, "wait_memory": 0, "source": "runs",
         }  # fmt: skip
         assert line.index("idle=") < line.index("idle_decide=") < line.index("ready_wait=")

    ...
    </persisted-output>

### Call 4

Command:
    ls -la /tmp/b359b.YSd59b 2>/dev/null; grep -n "def test_close_splits_the_machines\|def test_a_second_wait\|def test_a_wait_that_switches\|def test_reading_the_machine_opens\|def test_memory_dominates\|def test_an_expired\|no attempt was recorded" <path-to-clone>/.claude/worktrees/359-board-machine-waits/tests/test_*.py
Exit: 0
Output:
    total 168
    drwx------@   6 jafaeldon  wheel    192 Dec 13 19:59 .
    drwxrwxrwt  117 root       wheel   3744 Dec 13 20:18 ..
    -rw-r--r--@   1 jafaeldon  wheel  73860 Dec 13 19:59 board.png
    -rw-r--r--@   1 jafaeldon  wheel   3126 Dec 13 19:58 e2e.py
    drwxr-xr-x@   6 jafaeldon  wheel    192 Dec 13 19:58 host
    -rw-r--r--@   1 jafaeldon  wheel    541 Dec 13 19:58 shot.py
    <path-to-clone>/.claude/worktrees/359-board-machine-waits/tests/test_archive.py:2651:def test_close_splits_the_machines_waits_from_the_branch(tmp_path, gh, monkeypatch) -> None:
    <path-to-clone>/.claude/worktrees/359-board-machine-waits/tests/test_board.py:4569:def test_reading_the_machine_opens_no_slot_lock(repo, monkeypatch) -> None:
    <path-to-clone>/.claude/worktrees/359-board-machine-waits/tests/test_gate_queue.py:812:def test_a_wait_that_switches_cause_says_so_and_splits_its_seconds(tmp_path, monkeypatch) -> None:
    <path-to-clone>/.claude/worktrees/359-board-machine-waits/tests/test_machine.py:909:        assert "no attempt was recorded" in out["refusals"][0], out
    <path-to-clone>/.claude/worktrees/359-board-machine-waits/tests/test_machine.py:1091:def test_an_expired_wait_is_recorded(tmp_path, monkeypatch) -> None:
    <path-to-clone>/.claude/worktrees/359-board-machine-waits/tests/test_machine.py:1143:def test_a_second_wait_adds_a_row_and_keeps_the_first(tmp_path, monkeypatch) -> None:
    <path-to-clone>/.claude/worktrees/359-board-machine-waits/tests/test_retro.py:6912:def test_memory_dominates_when_it_held_the_more() -> None:

### Call 5

Command:
    cat /tmp/b359b.YSd59b/e2e.py /tmp/b359b.YSd59b/shot.py
Exit: 0
Output:
            o, e = p.communicate(timeout=120); print("check exit", p.returncode, "stderr:", e.strip())
        print("=== after"); dump()
        common = repo / ".git"
        print("left in git dir:", sorted(x.name for x in common.glob("sdlc-factory*")))
        for n, t in zip(names, trees):
            f = t / ".sdlc/work" / n / "runs/machine-waits.jsonl"
            print(n, "rows:", f.read_text().strip() if f.exists() else None)
    finally:
        for p in procs:
            if p.poll() is None: p.kill()
        board.terminate(); board.wait(timeout=10)
    import sys
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome"); pg = b.new_page(); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(sys.argv[1]); pg.wait_for_selector(".queue-strip", timeout=15000)
        print("strip:", pg.inner_text(".queue-strip"))
        print("card lines:", pg.locator(".machine-wait").all_inner_texts())
        pg.screenshot(path=sys.argv[0].replace("shot.py", "board.png"), full_page=True); print("page errors:", errs); b.close()

### Call 6

Command:
    S2=$(mktemp -d /tmp/b359r2.XXXXXX) && cp /tmp/b359b.YSd59b/e2e.py /tmp/b359b.YSd59b/shot.py "$S2"/ && echo "$S2"
Exit: 0
Output:
    /tmp/b359r2.PoQXmZ

### Call 7

Command:
    python3 /tmp/b359r2.PoQXmZ/e2e.py "$PWD" /tmp/b359r2.PoQXmZ
Exit: 0
Output:
    strip: 1 of 1 slots in use (gate 1) · memory: no pressure at 2026-12-13T12:19:02Z
    gate queue: 1
    1. 002-list-drafts · gate (1 slot) · normal · 0 changes waiting on it · waited 7s · slots full
    card lines: ['waiting for the machine: place 1 · gate · 7s · slots full']
    page errors: []

    check exit 0 stderr:
    check exit 0 stderr: 002-list-drafts: waiting for a gate slot (1 of 1 in use)
    002-list-drafts: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    === after
    --- status (exit 0)


    --- state.machine {'slots': 1, 'used': 0, 'by_kind': {}, 'reading': {'pressure': False, 'at': '2026-12-13T12:19:27Z'}}
    --- state.gate_queue []
    card 001-reopen-drafts None
    card 002-list-drafts None
    left in git dir: ['sdlc-factory-gate-0.lock', 'sdlc-factory-machine-reading.json']
    001-reopen-drafts rows: None
    002-list-drafts rows: {"step": "check", "kind": "gate", "since": "2026-12-13T12:19:07Z", "until": "2026-12-13T12:19:27Z", "pool": 20.1, "memory": 0.0, "took": true}

### Call 8

Command:
    uv run --group dev pytest -q -n 1 tests/test_archive.py::test_close_splits_the_machines_waits_from_the_branch tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait tests/test_archive.py::test_close_splits_a_factory_changes_idle tests/test_machine.py::test_a_second_wait_adds_a_row_and_keeps_the_first tests/test_machine.py::test_an_expired_wait_is_recorded tests/test_gate_queue.py::test_a_wait_that_switches_cause_says_so_and_splits_its_seconds tests/test_board.py::test_reading_the_machine_opens_no_slot_lock tests/test_retro.py::test_memory_dominates_when_it_held_the_more tests/test_retro.py::test_the_retro_counts_machine_waits_by_step_and_cause
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .........                                                                [100%]
    9 passed in 38.35s

### Call 9

Command:
    sed -n 2645,2760p tests/test_archive.py; sed -n 812,875p tests/test_gate_queue.py; sed -n 4565,4610p tests/test_board.py; grep -n "as six fields\|as five fields\|as fields\|machine-waits\|waits for the machine" docs/REFERENCE.md
Exit: 0
Output:
        ]
        try:
            factory._note_cause(common, tickets[0][0], "memory")
            cards = _cards(repo)
        finally:
            for token, fd in tickets:
                factory._drop_ticket(common, token, fd)
        wait = cards["003-draft-export"]["machine_wait"]
        assert (wait["place"], wait["kind"], wait["cause"]) == (1, "gate", "memory"), wait
        assert isinstance(wait["waited"], int) and wait["waited"] >= 0
        other = cards["001-reopen-drafts"]["machine_wait"]
    1754:`runs/land-times.jsonl`, `runs/ejections.jsonl`, `runs/machine-waits.jsonl`,
    1763:waits for the machine, by step and by cause, from `runs/machine-waits.jsonl` (*Metrics*). `round_check`, over the landed
    1789:gates, the landing and the waits for the machine, and its *Quality* section the red gates, depth and unreviewed landings, with
    2112:`ready_wait` by what it waited on, as fields right after it: `wait_checks` (its acceptance
    2117:machine's slots, or for memory, from its `runs/machine-waits.jsonl`), `wait_gate` (the hand gate
    2128:splits `idle` the same way, as fields right after `idle=`: `idle_decide` (a run that starts
    2133:`runs/machine-waits.jsonl`), `idle_gate` (the round gates running, the `Seconds:` lines of
    2135:`Waited:` lines, for a change whose branch has no `runs/machine-waits.jsonl`: with it, those waits
    2144:the ready wait's. A row of `runs/machine-waits.jsonl` holds the seconds its step waited under each

