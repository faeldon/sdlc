# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0ef97b61-5a66-4f97-a5fd-a2660b28c5c2
Task: review

### Call 1

Command:
    cd .sdlc/work/401-board-cards-tell-the-truth && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -120
Exit: 0
Output:
    ## Open questions

    - Should `status` try the run lock too, so its section matches the board's, or should the board
      alone mark it and `status` keep its current section? The Approach proposes sharing it.

    ## Approach

    In `scripts/sdlc.py`, give `column()` (or the entry it reads) a `loop_idle` fact: a train card
    (`progress` of kind `land` with a `train` place) whose landing is in flight while the train's run
    lock is free goes under Needs you, with a next step saying the landing loop isn't running and
    `/sdlc-factory:land` resumes it. Move the read-only lock try `board.py`'s `train_run_held()` makes
    to where `status` can share it, tried once a reading and only when such a card exists, and keep
    `_mark_unattended()` for the held case. In `next_action()`, return the factory run's step for an
    upgraded run (`factory_records.upgraded_build()`'s marker, or the `round-<P>.upgraded.md` file)
    before the plain `/sdlc:spec`. In `factory_records.cost()` and `factory.py`'s `run_cost()`, read
    with `errors="replace"` so an undecodable line is an unknown line, and keep the test that pins the
    two. Add the one sentence to `_spec_progress()`'s docstring that a recheck reads
    `waiting on you: spec draft` while it runs.

    Nits taken in: 2026-12-08-34.

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/401-board-cards-tell-the-truth && cat .sdlc/work/401-*/build/round-1.gate.md | head -20; git diff --stat main...HEAD 2>/dev/null | tail -15; git status --short | head
Exit: 0
Output:
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 482.6
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/scripts/factory.py
     M scripts/board.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
    ?? .sdlc/work/401-board-cards-tell-the-truth/

### Call 3

Command:
    git diff -- scripts plugins | head -400
Exit: 0
Output:
             rec["shipping"] = reading["shipping"] = shipping_of(
                 home, reading["change"], rec["stage"], now
    @@ -12681,13 +12713,15 @@ def cli_status(root: Path, home: Path, args) -> int:
             rec["column"] = column(reading)
         for rec in a["ready"]:
             # A shipped change whose landing stopped waits on the person, as on the board. At
    -        # `shipped`, `needs_of()` reads only `problems` and `land_stop`: a field it comes to read
    -        # there must be added to this `reading` too.
    +        # `shipped`, `needs_of()` reads only `problems`, `land_stop` and `loop_idle` (with `id`): a
    +        # field it comes to read there must be added to this `reading` too.
             folder = work_dir(Path(rec["worktree"])) / rec["branch"]
             reading = {
                 "stage": rec["kind"],
    +            "id": rec["id"],
                 "problems": [],
                 "land_stop": factory_records.read_land_stop(folder),
    +            "loop_idle": loop_idle(folder, rec["kind"]),
             }
             rec["needs"] = needs_of(reading)
             rec["column"] = column(reading | {"needs": rec["needs"], "mode": None})

### Call 4

Command:
    git diff --stat; git diff tests | grep -E '^\+def test|^\+.*def test' | head -30; cat .sdlc/work/401-*/build/round-1.md | head -60
Exit: 0
Output:
    - Existing test `test_a_train_of_three_shows_its_step_place_and_wait` now holds the run lock, since it pictures a running loop. Without the lock its cards now rightly show under Needs you.
    - The lock-name pin test now checks the copy in `factory_records`, where it moved.

    **Test runs**
    - The new tests plus the next-step pairs: 238 passed, 68 skipped.
    - The full gate's 3 failures:
      - `test_agents_md_fits_100_columns`: two AGENTS.md lines I'd made too long. Rewrapped; `test_feature_map.py` now passes 11/11.
      - Two cases of `test_a_sessions_bash_timeouts_make_room_for_the_wait`: they read the `BASH_DEFAULT_TIMEOUT_MS` / `BASH_MAX_TIMEOUT_MS` set in my session. With those unset they pass 3/3.
    - Ruff check and format are clean.

    **plan.md** was written first, then updated where the build moved from it: the lock name now lives in `factory_records`, the REFERENCE.md edit was added, and the train-of-three test changed. Nothing left in `notes.md`.

    - UNTESTABLE: none

    ## Evidence

    $ uv run --group dev pytest -q tests/test_board.py::test_a_train_of_three_shows_its_step_place_and_wait tests/test_board.py::test_a_train_with_no_loop_running_needs_you tests/test_board.py::test_an_upgraded_run_at_plan_names_the_factory_bui
    $ uv run --group dev pytest -q tests/test_feature_map.py
    $ env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q tests/test_machine.py -k test_a_sessions_bash_timeouts_make_room_for_the_wait
    $ uv run --group dev ruff check . && uv run --group dev ruff format --check .

### Call 5

Command:
    uv run --group dev pytest -q tests/test_board.py -k "no_loop_running or upgraded_run_at_plan or byte_that_wont_decode or train_of_three" -p no:cacheprovider 2>&1 | tail -8
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed, 527 deselected in 4.17s

### Call 6

Command:
    D=$(mktemp -d) && mkdir -p $D/runs && printf '{"session":"a","cost_usd":1}\n\xff\xfe bad\n' > $D/runs/costs.jsonl && python3 -I - "$D" <<'EOF'
    import sys,importlib.util
    from pathlib import Path
    s=importlib.util.spec_from_file_location("fr","scripts/factory_records.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    print(m.cost(Path(sys.argv[1])))
    EOF
Exit: 1
Output:
    Traceback (most recent call last):
      File "<stdin>", line 3, in <module>
      File "<frozen importlib._bootstrap_external>", line 850, in exec_module
      File "<frozen importlib._bootstrap>", line 228, in _call_with_frames_removed
      File "scripts/factory_records.py", line 50, in <module>
        from datetime import UTC, datetime, timedelta
    ImportError: cannot import name 'UTC' from 'datetime' (/opt/homebrew/anaconda3/lib/python3.9/datetime.py)

### Call 7

Command:
    D=$(mktemp -d) && mkdir -p $D && printf '{"session":"a","cost_usd":1}\n\xff\xfe bad\n' > $D/costs.jsonl && mkdir -p $D/runs && mv $D/costs.jsonl $D/runs/costs.jsonl && uv run --group dev python -I -c "
    import sys,importlib.util
    from pathlib import Path
    s=importlib.util.spec_from_file_location('fr','scripts/factory_records.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    print(m.cost(Path(sys.argv[1])))
    " $D
Exit: 0
Output:
    {'usd': 1.0, 'by_role': {'unknown': 1.0}, 'by_model': {'unknown': 1.0}, 'runs': 1, 'unknown': 1, 'duration_ms': 0}

