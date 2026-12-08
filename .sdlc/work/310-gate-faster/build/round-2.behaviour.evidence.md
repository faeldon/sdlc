# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 434ce890-9393-4c06-af5b-d4c8aa84fa0e
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/310-gate-faster/.sdlc/work/310-gate-faster && ls -R . && git -C ../../.. status --short && git -C ../../.. log --oneline -8
Exit: 0
Output:
     M plugins/factory/scripts/landing.py
     M tests/factory_helpers.py
     M tests/test_archive.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_readiness.py
     M tests/test_records_ledger.py
     M tests/test_retro.py
     M tests/test_setup_lifecycle.py
     M tests/test_train.py
     M tests/test_windows.py
    ?? .sdlc/work/310-gate-faster/
    b7b6a5cc Close 308-ready-wait-cleared
    3075c8cb A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready
    c4dd1542 Close 309-gate-slot-queue
    cce286b1 Gate slots go to a queue: landings first, then changes others wait on, then who waited longest
    c09c8c74 Close 303-held-build-continues
    6e3ac724 A held build starts on its own once what it waits on lands
    bddbcc16 Close 307-retro-figure-gaps
    9f147511 The retrospective reads fixed bugs, hand-written specs' drift, autopilot's overturns and call-only key reads

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/310-gate-faster && grep -n "_git_class\|def git_memo\|def _git_call\|_GIT_MEMO\|_MEMO_\|_GIT_READS" plugins/factory/scripts/factory.py | head -40; ls -la /tmp/310-behaviour; uptime; cat .sdlc/work/310-gate-faster/intent.md
Exit: 0
Output:
      load: `test_records_ledger.py`, `test_windows.py`, `test_retro_hosts.py`, `test_metrics.py`,
      `test_setup_lifecycle.py`, `test_update.py`, `test_archive.py`, `test_readiness.py`,
      `test_upstream.py` and `test_retro.py` (2026-11-22-48).

    ## Outcome

    - One train reading (`factory.py train`, and each step of `train --run` that reads it) asks git
      for each fact once, keeping what can't change within the reading (commits by id, a tree's file
      at a commit, a branch's tip read once), with nothing kept across readings; its JSON is the same
      as today's, and a test counts the git calls of a fixed train and fails if they rise past a set
      bound.
    - Each of the slow `test_train` tests is rewritten, merged or moved so the suite's slowest tests
      fall well under their present 28 to 35 seconds, keeping what each pins; nothing a test pins today
      stops being pinned.
    - Each drifted test file is read against the code it loads: a test that no longer pins what it
      names is corrected, merged into one that does, or removed with the reason, and none is removed
      that still pins a rule.
    - The gate's own time (the serial suite and a typical gate round) is measured before and after
      and written in the change's notes, so the next retrospective can read M24's figure.
    - **Moves O3:** every later change waits less on the gate.

### Call 3

Command:
    grep -n -A75 "def test_train_run_stops_at_a_kept_change_and_resumes\|def test_train_run_ejects_a_gate_fault_and_lands_the_rest\|def test_the_memo_never_keeps\|def test_a_run_of_sdlc_empties" tests/test_train.py; git merge-base main HEAD; git log -1 --format=%H main
Exit: 0
Output:
    4153-        after = [factory._git(root, *args) for args in reads]
    4154-    for args, old, new in zip(reads, before, after, strict=True):
    4155-        assert old != new, f"{' '.join(args)} was the memo's answer: {new!r}"
    4156-
    4157-
    4158-@needs_uv
    4159:def test_a_run_of_sdlc_empties_the_memo(tmp_path) -> None:
    4160-    """310: `_sdlc()` empties an open memo before it runs `sdlc.py`, which may move a ref: a tip
    4161-    moved outside `factory._git()` is read anew after it."""
    4162-    root = _plain_repo(tmp_path)
    4163-    with factory.git_memo():
    4164-        old = factory._git(root, "rev-parse", "refs/heads/main")
    4165-        _git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "--allow-empty", "-q",
    4166-             "-m", "moved")  # fmt: skip
    4167-        assert factory._git(root, "rev-parse", "refs/heads/main") == old, "the memo's, as yet"
    4168-        factory._sdlc(["config"], root)
    4169-        new = factory._git(root, "rev-parse", "refs/heads/main")
    4170-    assert new == _git(root, "rev-parse", "main") != old
    b7b6a5cc24af5b63a069587d893ac5983530b6ab
    431b017c21c723a9536f0c59d6ab63ec772b72e7

### Call 4

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py -k "memo or git_each or within_its_bound or run_of_sdlc_empties"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........                                                                 [100%]
    8 passed, 226 deselected in 74.96s (0:01:14)

### Call 5

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider -m portable -k memo
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........                                                              [100%]
    11 passed, 5105 deselected in 4.61s

### Call 6

Command:
    uptime; PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -n 0 -p no:cacheprovider --durations=0 tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes tests/test_train.py::test_train_run_ejects_a_gate_fault_and_lands_the_rest
Exit: 0
Output:
    11:28  up 15 days, 23:20, 2 users, load averages: 51.02 52.13 60.39
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    ============================== slowest durations ===============================
    22.71s call     tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes
    20.14s call     tests/test_train.py::test_train_run_ejects_a_gate_fault_and_lands_the_rest

    (4 durations < 0.005s hidden.  Use -vv to show these durations.)
    2 passed in 43.13s

### Call 7

Command:
    git show b7b6a5cc:plugins/factory/scripts/factory.py | diff -q - /tmp/310-behaviour/base/plugins/factory/scripts/factory.py && git show b7b6a5cc:plugins/factory/scripts/landing.py | diff -q - /tmp/310-behaviour/base/plugins/factory/scripts/landing.py && ls /tmp/310-behaviour/host
Exit: 0
Output:
    cited
    eject
    traced

### Call 8

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python /tmp/310-behaviour/e2e_trace.py "$PWD" 'test ! -f bb.txt' round2
Exit: 0
Output:
    next=commit exit base=0 new=0 same_json=True git base=89 new=56 git-path base=4 new=4
    next=commit exit base=0 new=0 same_json=True git base=93 new=60 git-path base=4 new=4
    next=commit exit base=0 new=0 same_json=True git base=96 new=63 git-path base=4 new=4
    next=stack exit base=0 new=0 same_json=True git base=54 new=29 git-path base=6 new=6
    next=stack exit base=0 new=0 same_json=True git base=41 new=25 git-path base=6 new=6
    next=gate exit base=0 new=0 same_json=True git base=43 new=25 git-path base=6 new=6
    next=gate exit base=0 new=0 same_json=True git base=74 new=31 git-path base=10 new=6
    next=gate exit base=0 new=0 same_json=True git base=60 new=29 git-path base=8 new=6
    next=eject exit base=0 new=0 same_json=True git base=46 new=28 git-path base=6 new=6
    next=stack exit base=0 new=0 same_json=True git base=35 new=20 git-path base=4 new=4
    next=gate exit base=0 new=0 same_json=True git base=38 new=21 git-path base=4 new=4
    next=review exit base=0 new=0 same_json=True git base=54 new=29 git-path base=4 new=4
    next=close exit base=0 new=0 same_json=True git base=74 new=31 git-path base=6 new=4
    next=close exit base=0 new=0 same_json=True git base=51 new=23 git-path base=2 new=2
    next=done exit base=0 new=0 same_json=True git base=22 new=8 git-path base=0 new=0
    final next: done landed: ['001-aa', '003-cc'] ejected: [('002-bb', 'gate')]
    totals {'base': 870, 'new': 478} mismatches 0

### Call 9

Command:
    grep -nE "^## |^(Suite|Round|Git calls) |test_[a-z_]+\.py" .sdlc/work/310-gate-faster/notes.md; git diff b7b6a5cc --stat -- tests check.sh pyproject.toml AGENTS.md docs; git diff b7b6a5cc -U0 -- tests | grep -nE "^[+-].*(skip|xfail)|^-def test_|needs_uv ="; git status --short
Exit: 0
Output:
    408:+         f"ship {tree.name}\n\n{factory.LANDED}: by=auto")  # fmt: skip
    412:+            "rounds_before": 0, "checks_sha": None, "checks": []}  # fmt: skip
    417:+    })  # fmt: skip
    432:+         "--no-edit")  # fmt: skip
    454:+                            "--allow-empty", "-q", "-m", "moved") is not None  # fmt: skip
    512:+             "-m", "moved")  # fmt: skip
     M .sdlc/evidence.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M tests/factory_helpers.py
     M tests/test_archive.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_readiness.py
     M tests/test_records_ledger.py
     M tests/test_retro.py
     M tests/test_setup_lifecycle.py
     M tests/test_train.py
     M tests/test_windows.py
    ?? .sdlc/work/310-gate-faster/

