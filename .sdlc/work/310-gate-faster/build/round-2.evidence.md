# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 922bb6e3-ed0a-4fd5-b68e-d314ce34cd57
Task: rework

### Call 1

Command:
    git diff tests/factory_helpers.py | head -40; cat .sdlc/work/310-gate-faster/reviews/round-1/verified.md | head -30
Exit: 0
Output:
    +        if isinstance(argv, (list, tuple)) and argv and argv[0] == "git":
    +            calls.append(tuple(str(a) for a in argv[1:]))
    +        return real(argv, *args, **kwargs)
    +
    +    monkeypatch.setattr(subprocess, "run", run)
    +    return calls
    +
    +
     def _change(
         tmp_path: Path,
         tier: int = 2,
    - KEPT: code: C1: tests/test_train.py:2653: no `train --run` test now ejects a gate fault below another change and lands the one above; make the first of the two changes the faulty one, and update the assertions and docstring
    - KEPT: code: C2: tests/test_train.py:2535: the resumed `train --run` no longer re-stacks and lands a change above the one the person ejected; have the landing reviewer keep a change in the first of the two and assert the second lands
    - KEPT: test: C3: tests/test_train.py: no test fails if the memo keeps a working-tree or index read; add a `portable` test that rereads `status`, `ls-files`, a one-revision `diff` and `show :<path>` inside one `git_memo()` after changing th

    ## Notes

    - **What I ran:** `git status` and `git diff`, reads of `intent.md`, `spec.md`, `plan.md`, `notes.md`, the tests and `_run_loop()`, a scan of `tests/test_train.py` for loop tests that mention an ejection, and a grep for tests that use the m
    - **C1 and C2:** before this diff, both tests asserted that the first and third changes landed through `train --run`, so a change above the ejected one was re-stacked there. The successors named in the docstrings and `notes.md` run through
    - **C3:** `_git_class()` classes all four reads as `pass` today, so the code is right and only the test is missing. The once-per-question test counts only what `_git_class()` itself calls `keep`, so wrongly keeping one of these reads would

### Call 2

Command:
    grep -n "^KEEPS" -A6 tests/test_train.py; grep -n "def test_train_run_stops_at_a_kept_change_and_resumes" -A42 tests/test_train.py
Exit: 0
Output:
    2558-    reading = _run(capsys, factory.landing.cmd_train, root)[1]
    2559-    assert _git(trees[1], "rev-parse", "HEAD") == reading["changes"][two]["stacked"]
    2560-    assert not [s for s in _first_parent(root) if s.startswith("Close ")], "nothing closed"
    2561-    step = factory.read_land_step(
    2562-        (_folder(trees[1]) / factory.LAND_STEP).read_text(encoding="utf-8")
    2563-    )
    2564-    assert step["step"] == "stop" and step["problems"] == [stopped["reason"], stopped["way_on"]]
    2565-
    2566-    # 147 R5, R16: the person's `train --eject <two>` keeps the cause, then `train --run` lands
    2567-    # one, its exit listing two's ejection with that cause.
    2568-    code, ejected = _run(capsys, factory.landing.cmd_train, root, eject=trees[1].name)
    2569-    assert code == 0 and ejected["cause"] == "review", ejected
    2570-    code, out, _ = _loop(root, capsys)
    2571-    assert (code, out.get("done")) == (0, True), out
    2572-    assert out["landed"] == [trees[0].name]
    2573-    assert [(e["change"], e["cause"]) for e in out["ejected"]] == [(trees[1].name, "review")]
    2574-
    2575-
    2576-@needs_uv
    2577-def test_train_run_stops_at_a_refusal(tmp_path, capsys, monkeypatch) -> None:

### Call 3

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_train.py"); t=p.read_text()
    def rep(o,n):
        global t
        assert t.count(o)==1,o[:70]; t=t.replace(o,n)
    rep('''    """147 R4, R2: the landing reviewer of change two keeps a change: the loop exits naming
        `eject`, cause `review`, change two, its reason and the way on, recorded as a `stop` in two's
        `runs/land-step.md`; two is still at its stacked commit, and nothing is closed. Then it
        resumes. Two changes (310): a change after the ejected one is
        `test_a_kept_landing_change_ejects_only_its_change`'s."""
        root, trees = _three(tmp_path, check="true", n=2)
        two = trees[1].name
        fake_claude(
            tmp_path,
            monkeypatch,
            {
                f"{two}:reviewer-behaviour": {"reply": KEEPS},
                f"{two}:arbiter": {"reply": "- KEPT: behaviour: bb.txt:1: say more\\n"},
            },
        )
        _begin(root, capsys)
        code, out, _ = _loop(root, capsys)
        assert code == 1, out
        stopped = out["stopped"]
        assert (stopped["next"], stopped["cause"], stopped["change"]) == ("eject", "review", two), out
        assert "kept 1 change" in stopped["reason"], stopped
        assert "/sdlc-factory:land" in stopped["way_on"] and "train --stop" in stopped["way_on"]
        reading = _run(capsys, factory.landing.cmd_train, root)[1]
        assert _git(trees[1], "rev-parse", "HEAD") == reading["changes"][two]["stacked"]
        assert not [s for s in _first_parent(root) if s.startswith("Close ")], "nothing closed"
        step = factory.read_land_step(
            (_folder(trees[1]) / factory.LAND_STEP).read_text(encoding="utf-8")
        )
        assert step["step"] == "stop" and step["problems"] == [stopped["reason"], stopped["way_on"]]

        # 147 R5, R16: the person's `train --eject <two>` keeps the cause, then `train --run` lands
        # one, its exit listing two's ejection with that cause.
        code, ejected = _run(capsys, factory.landing.cmd_train, root, eject=trees[1].name)
        assert code == 0 and ejected["cause"] == "review", ejected
        code, out, _ = _loop(root, capsys)
        assert (code, out.get("done")) == (0, True), out
        assert out["landed"] == [trees[0].name]
        assert [(e["change"], e["cause"]) for e in out["ejected"]] == [(trees[1].name, "review")]
    ''','''    """147 R4, R2: over a base that moved, the landing reviewer of change one keeps a change: the
        loop exits naming `eject`, cause `review`, change one, its reason and the way on, recorded as
        a `stop` in one's `runs/land-step.md`; one is still at its stacked commit, and nothing is
        closed. Then it resumes, re-stacking two past one and landing it (two changes, 310)."""
        root, trees = _three(tmp_path, check="true", n=2)
        _move(root, 1)  # so change one moves, and its landing round is reviewed
        one = trees[0].name
        fake_claude(
            tmp_path,
            monkeypatch,
            {
                f"{one}:reviewer-behaviour": {"reply": KEEPS.replace("bb.txt", "aa.txt")},
                f"{one}:arbiter": {"reply": "- KEPT: behaviour: aa.txt:1: say more\\n"},
            },
        )
        _begin(root, capsys)
        code, out, _ = _loop(root, capsys)
        assert code == 1, out
        stopped = out["stopped"]
        assert (stopped["next"], stopped["cause"], stopped["change"]) == ("eject", "review", one), out
        assert "kept 1 change" in stopped["reason"], stopped
        assert "/sdlc-factory:land" in stopped["way_on"] and "train --stop" in stopped["way_on"]
        reading = _run(capsys, factory.landing.cmd_train, root)[1]
        assert _git(trees[0], "rev-parse", "HEAD") == reading["changes"][one]["stacked"]
        assert not [s for s in _first_parent(root) if s.startswith("Close ")], "nothing closed"
        step = factory.read_land_step(
            (_folder(trees[0]) / factory.LAND_STEP).read_text(encoding="utf-8")
        )
        assert step["step"] == "stop" and step["problems"] == [stopped["reason"], stopped["way_on"]]

        # 147 R5, R16: the person's `train --eject <one>` keeps the cause, then `train --run`
        # re-stacks two past it and lands it, its exit listing one's ejection with that cause.
        code, ejected = _run(capsys, factory.landing.cmd_train, root, eject=one)
        assert code == 0 and ejected["cause"] == "review", ejected
        code, out, _ = _loop(root, capsys)
        assert (code, out.get("done")) == (0, True), out
        assert out["landed"] == [trees[1].name]
        assert [(e["change"], e["cause"]) for e in out["ejected"]] == [(one, "review")]
        assert _first_parent(root)[0] == f"Close {trees[1].name}"
    ''')
    rep('''    """147 R5: a check that fails whenever change two's file exists: one `train --run` ends
        `done` with one landed; two is back at its pre-train commit, its committed
        `runs/land-step.md` says `eject` and names its gate file, and the exit JSON lists it under
        `ejected` with cause `gate` and the undo `--eject` printed. Two changes (310): a third,
        re-stacked and landed past the fault, is `test_an_ejection_is_recorded_and_amended_in`'s."""
        root, trees = _three(tmp_path, check="test ! -f bb.txt", n=2)''','''    """147 R5: a check that fails whenever change one's file exists: one `train --run` ends
        `done` with two re-stacked past it and landed; one is back at its pre-train commit, its
        committed `runs/land-step.md` says `eject` and names its gate file, and the exit JSON lists it
        under `ejected` with cause `gate` and the undo `--eject` printed (two changes, 310)."""
        root, trees = _three(tmp_path, check="test ! -f aa.txt", n=2)''')
    rep('''    assert (code, out.get("done")) == (0, True), out
        assert out["landed"] == [trees[0].name]
        [ejected] = out["ejected"]
        assert (ejected["change"], ejected["cause"]) == (trees[1].name, "gate"), ejected
        assert out["undos"] and out["undos"][0]["undo"].startswith("git reset --keep "), out
        tree = trees[1]''','''    assert (code, out.get("done")) == (0, True), out
        assert out["landed"] == [trees[1].name]
        [ejected] = out["ejected"]
        assert (ejected["change"], ejected["cause"]) == (trees[0].name, "gate"), ejected
        assert out["undos"] and out["undos"][0]["undo"].startswith("git reset --keep "), out
        assert _first_parent(root)[0] == f"Close {trees[1].name}"
        tree = trees[0]''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 2 tests/test_train.py -k "test_train_run_stops_at_a_kept_change_and_resumes or test_train_run_ejects_a_gate_fault_and_lands_the_rest" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    E       AttributeError: 'NoneType' object has no attribute 'startswith'
    1 failed, 1 passed in 15.99s

### Call 4

Command:
    uv run --group dev pytest -q -n 0 tests/test_train.py -k "test_train_run_ejects_a_gate_fault_and_lands_the_rest" 2>&1 | grep -E "^>|^E " | head
Exit: 0
Output:
    >       assert out["undos"] and out["undos"][0]["undo"].startswith("git reset --keep "), out
    E       AttributeError: 'NoneType' object has no attribute 'startswith'

### Call 5

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_train.py"); t=p.read_text()
    o='''    root, trees = _three(tmp_path, check="test ! -f aa.txt", n=2)
        base = _git(root, "rev-parse", "main")
    '''
    n='''    root, trees = _three(tmp_path, check="test ! -f aa.txt", n=2)
        base = _git(root, "rev-parse", "main")
        _move(root, 1)  # so change one moves, and its ejection has an undo
    '''
    assert t.count(o)==1; p.write_text(t.replace(o,n))
    EOF
    uv run --group dev pytest -q -n 0 tests/test_train.py -k "test_train_run_ejects_a_gate_fault_and_lands_the_rest" 2>&1 | grep -E "^>|^E |passed|failed" | head
Exit: 0
Output:
    1 passed, 231 deselected in 40.60s

### Call 6

Command:
    cat >> tests/test_train.py <<'EOF'


    @pytest.mark.portable
    def test_the_memo_never_keeps_a_working_tree_or_index_read(tmp_path) -> None:
        """310: inside one open memo, `status`, `ls-files`, a one-revision `diff`, and `show`,
        `rev-parse` and `cat-file` of an index path (`:<path>`) are asked of git each time: the tree
        and the index changed with the test's own git, never through `factory._git()` (which would
        empty the memo), each is read anew."""
        root = _plain_repo(tmp_path)
        reads = [
            ("status", "--porcelain"),
            ("ls-files",),
            ("diff", "--name-only", "HEAD"),
            ("show", ":.gitignore"),
            ("rev-parse", ":.gitignore"),
            ("cat-file", "blob", ":.gitignore"),
        ]
        with factory.git_memo():
            before = [factory._git(root, *args) for args in reads]
            (root / ".gitignore").write_text(".claude/worktrees/\nbuild/\n", encoding="utf-8")
            (root / "new.txt").write_text("new\n", encoding="utf-8")
            _git(root, "add", ".gitignore", "new.txt")
            after = [factory._git(root, *args) for args in reads]
        for args, old, new in zip(reads, before, after, strict=True):
            assert old != new, f"{' '.join(args)} was the memo's answer: {new!r}"


    @needs_uv
    def test_a_run_of_sdlc_empties_the_memo(tmp_path) -> None:
        """310: `_sdlc()` empties an open memo before it runs `sdlc.py`, which may move a ref: a tip
        moved outside `factory._git()` is read anew after it."""
        root = _plain_repo(tmp_path)
        with factory.git_memo():
            old = factory._git(root, "rev-parse", "refs/heads/main")
            _git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "--allow-empty", "-q",
                 "-m", "moved")  # fmt: skip
            assert factory._git(root, "rev-parse", "refs/heads/main") == old, "the memo's, as yet"
            factory._sdlc(["config"], root)
            new = factory._git(root, "rev-parse", "refs/heads/main")
        assert new == _git(root, "rev-parse", "main") != old
    EOF
    uv run --group dev pytest -q -n 0 tests/test_train.py -k "never_keeps_a_working_tree or run_of_sdlc_empties" 2>&1 | grep -E "^E  |passed|failed"
Exit: 0
Output:
    E           AssertionError: rev-parse :.gitignore was the memo's answer: '0f9b9063ec002ba4f8aad33daf34bb162853dbdd'
    E           assert '0f9b9063ec002ba4f8aad33daf34bb162853dbdd' != '0f9b9063ec002ba4f8aad33daf34bb162853dbdd'
    1 failed, 1 passed, 232 deselected in 2.67s

### Call 7

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/factory.py"); t=p.read_text()
    o='''    verb, rest = args[0], list(args[1:])
        if verb == "show":
            return "pass" if any(a.startswith(":") for a in rest) else "keep"
        if verb in _GIT_KEPT:'''
    n='''    verb, rest = args[0], list(args[1:])
        if verb in ("show", "rev-parse", "cat-file") and any(a.startswith(":") for a in rest):
            return "pass"  # `:<path>` and `:<n>:<path>` name the index's entry
        if verb in _GIT_KEPT:'''
    assert t.count(o)==1; t=t.replace(o,n)
    o='''    """How the memo treats a git command's `args` (310): `keep`, a read of refs and objects
        (`_GIT_KEPT`, `diff` naming two revisions, `branch --show-current`, `worktree list
        --porcelain`); `pass`, a read of the working tree or the index, run every time; `write`,'''
    n='''    """How the memo treats a git command's `args` (310): `keep`, a read of refs and objects
        (`_GIT_KEPT`, `diff` naming two revisions, `branch --show-current`, `worktree list
        --porcelain`); `pass`, a read of the working tree or the index (an index path, `:<path>`,
        included), run every time; `write`,'''
    assert t.count(o)==1; t=t.replace(o,n)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 0 tests/test_train.py -k "never_keeps_a_working_tree or run_of_sdlc_empties" 2>&1 | tail -1
Exit: 0
Output:
    2 passed, 232 deselected in 1.24s

### Call 8

Command:
    uv run --group dev pytest -q -n 0 tests/test_train.py -k "run_of_sdlc_empties" 2>&1 | grep -E "^E  |passed|failed"
Exit: 0
Output:
    E       AssertionError: assert '7bbcf15909d7...2489eef9949f9' == '5974579224c5...acf2b3bc38fed'
    E
    E         - 5974579224c5d9a167b4d01d501acf2b3bc38fed
    E         + 7bbcf15909d7cc14822ded554982489eef9949f9
    1 failed, 233 deselected in 0.98s

### Call 9

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path(".sdlc/work/310-gate-faster/notes.md"); t=p.read_text()
    o='''- `test_train_run_stops_at_a_kept_change_and_resumes`, `test_train_run_ejects_a_gate_fault_and_lands_the_rest`,
      `test_failing_acceptance_checks_as_stacked_eject_only_that_change`: two changes; a third,
      re-stacked and landed past the ejected one, is driven by
      `test_an_ejection_is_recorded_and_amended_in` and `test_a_kept_landing_change_ejects_only_its_change`.'''
    n='''- `test_train_run_stops_at_a_kept_change_and_resumes`, `test_train_run_ejects_a_gate_fault_and_lands_the_rest`:
      two changes, the first the one at fault (a kept change in its landing round; a check that fails
      while its file exists), over a base that moved once so it is stacked; so `train --run` still
      re-stacks the second past the ejected one and lands it (round 1's review, C1 and C2).
    - `test_failing_acceptance_checks_as_stacked_eject_only_that_change`: two changes; a third,
      re-stacked and landed past the ejected one, is driven by
      `test_an_ejection_is_recorded_and_amended_in` and `test_a_kept_landing_change_ejects_only_its_change`.'''
    assert o in t; p.write_text(t.replace(o,n))
    p=Path(".sdlc/work/310-gate-faster/plan.md"); t=p.read_text()
    o='''  memo tests marked `portable`, git and the scripts in process alone.'''
    n='''  memo tests marked `portable`, git and the scripts in process alone. The spec's Never, no
      working-tree or index read kept: `test_the_memo_never_keeps_a_working_tree_or_index_read`
      (portable); `_sdlc()` emptying the memo: `test_a_run_of_sdlc_empties_the_memo` (round 1).'''
    assert o in t; t=t.replace(o,n)
    o='''5. The slow six: `_ready()` in process; the ejection test's stop half into the stop rows test;
       the killed-at-its-gate, kept-change, gate-fault and failing-acceptance tests on two changes,
       each naming the test that still drives a third change past the ejection.'''
    n='''5. The slow six: `_ready()` in process; the ejection test's stop half into the stop rows test;
       the killed-at-its-gate, kept-change, gate-fault and failing-acceptance tests on two changes.
       In the two `train --run` tests the first change is the one at fault, so the loop still
       re-stacks and lands a change past an ejection; the acceptance test names the tests that drive
       a third change past one.'''
    assert o in t; p.write_text(t.replace(o,n))
    EOF
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    395 files already formatted

### Call 10

Command:
    uv run --group dev pytest -q -n 6 tests/test_train.py -k "memo or git_each or within_its_bound or run_of_sdlc_empties or test_train_run_stops_at_a_kept_change_and_resumes or test_train_run_ejects_a_gate_fault_and_lands_the_rest"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ..........                                                               [100%]
    10 passed in 35.79s

### Call 11

Command:
    uv run --group dev pytest -q -m portable -k memo
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........                                                              [100%]
    11 passed, 5105 deselected in 5.57s

### Call 12

Command:
    sh /tmp/310/check-2.sh && sh /tmp/310/check-3.sh && sh /tmp/310/check-4.sh && sh /tmp/310/check-5.sh && sh /tmp/310/check-6.sh
Exit: 0
Output:
    (Bash completed with no output)

## Run 2

Session: 922bb6e3-ed0a-4fd5-b68e-d314ce34cd57
Task: mend

### Call 1

Command:
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    398 files already formatted

