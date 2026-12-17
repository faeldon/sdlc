# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 030125e0-4ad6-43cd-be4f-5732a141248c
Task: rework

### Call 1

Command:
    grep -n "build reused from" plugins/factory/scripts/landing.py; awk 'NR>=4280 && NR<=4400 && /^def /{print NR": "$0}' plugins/factory/scripts/landing.py; grep -n "def work_rel" -A8 plugins/factory/scripts/factory.py
Exit: 0
Output:
    4474:            print(f"train: build reused from {reused['from']} on {reused['change']}",
    4344: def _clearance_now(main: Path, reading: dict) -> dict:
    4354: def _run_end(
    4391: def _met_lock(result: dict) -> bool:
    1349:def work_rel(root: Path) -> str:
    1350-    """The change folder, relative to the checkout: `.sdlc/work`, as `sdlc.py`'s `work_rel()` says,
    1351-    kept here because this script never imports that one."""
    1352-    return ".sdlc/work"
    1353-
    1354-
    1355-def max_runs(cfg: dict) -> int:
    1356-    """The most agent runs one build can take, at the full depth: the builder, the approver, and
    1357-    each round's reviewers, arbiter, builder resume and the builder's fixes of a red gate. An

### Call 2

Command:
    awk 'NR>=4400 && NR<=4480 && /^def /{print NR": "$0}' plugins/factory/scripts/landing.py; sed -n 4405,4472p plugins/factory/scripts/landing.py; grep -n "_run_steps(\|monkeypatch.setattr(factory.landing, \"_run_one\"" tests/test_train.py | head
Exit: 0
Output:
                })  # fmt: skip
            reading = found
            nxt, name = reading.get("next"), reading.get("change")
            if nxt == "done":
                return end()
            path = train_path(main)
            key = (nxt, name, path.read_bytes() if path and path.is_file() else None)
            if key == last:
                return end({
                    "next": nxt, "change": name, "cause": reading.get("cause"), "record": True,
                    "reason": f"train named {nxt} for {name} twice in a row with nothing changed: "
                              "the step didn't take",
                    "way_on": f"run train to see where it stands, then {RERUN} by hand",
                })  # fmt: skip
            last = key
    2536:    monkeypatch.setattr(factory.landing, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    2553:    monkeypatch.setattr(factory.landing, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    2580:    monkeypatch.setattr(factory.landing, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    2593:    monkeypatch.setattr(factory.landing, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    4408:    monkeypatch.setattr(factory.landing, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))

### Call 3

Command:
    sed -n 2520,2565p tests/test_train.py
Exit: 0
Output:
        tmp_path, capsys, monkeypatch
    ) -> None:
        """268: a step that meets git's lock on every try stops after `LOCK_TRIES`, naming the lock
        as the cause, and the way on is to rerun the landing, never to eject or put back."""
        locked = {"code": 1, "said": LOCKED}
        ran = _answers(monkeypatch, [locked])
        readings = iter([_step("stack", onto="main"), {"next": "done"}])
        monkeypatch.setattr(factory.landing, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
        capsys.readouterr()
        code = factory.landing._run_loop(tmp_path)
        out = json.loads(capsys.readouterr().out)
        assert code == 1 and len(ran) == factory.landing.LOCK_TRIES > 1, (out, ran)
        stopped = out["stopped"]
        assert "another git process" in stopped["reason"] and "index.lock" in stopped["reason"], out
        assert factory.landing.RERUN in stopped["way_on"], out
        assert "eject" not in stopped["way_on"] and factory.landing.PUT_BACK not in stopped["way_on"]


    @pytest.mark.portable
    def test_only_a_landing_commands_own_words_meet_gits_lock(tmp_path, capsys, monkeypatch) -> None:

### Call 4

Command:
    grep -n "^def _step\|^def _answers" -A10 tests/test_train.py | head -30
Exit: 0
Output:
    2477-
    2478-@pytest.mark.portable
    2479-def test_a_train_stops_at_a_reask_and_never_ejects_for_it(tmp_path, capsys, monkeypatch) -> None:
    2480-    """264 R9: a landing reading naming `reask` stops the loop, which runs nothing: no ejection
    2481-    and no agent. The stop names the change, each role and that a fresh session is a paid run,
    2482-    and its way on is `land-reask` for each role, then the landing again, or leaving it out."""
    2483-    verdict_ = {"round": 1, "reask": ["behaviour", "code"], "mend": [], "problems": ["x"]}
    2484-    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("reask", verdict=verdict_))
    --
    2514:def _answers(monkeypatch, results: list[dict]) -> list:
    2515-    """Each group the loop runs answers the next of `results` (the last once they run out), its
    2516-    waits between tries skipped: the groups run, as `_stubbed_loop()` returns them."""
    2517-    answers, ran = iter(results), []
    2518-    monkeypatch.setattr(factory.landing, "LOCK_WAIT", 0)
    2519-
    2520-    def group(main: Path, members: list) -> list[dict]:
    2521-        ran.append(members)
    2522-        answer = {"code": 0, "said": "", "out": None, **next(answers, results[-1])}
    2523-        return [{"argv": argv, **answer} for argv, _ in members]
    2524-

### Call 5

Command:
    grep -n "^def _plain_repo" -A12 tests/test_train.py
Exit: 0
Output:
    96:def _plain_repo(tmp_path: Path) -> Path:
    97-    """A repo with a register, its changes made by `sdlc.py new` in process: no `uv`."""
    98-    root = tmp_path / "repo"
    99-    root.mkdir()
    100-    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
    101-    (root / ".sdlc" / "work").mkdir(parents=True)
    102-    (root / INBOX).write_text(REGISTER, encoding="utf-8", newline="\n")
    103-    _git(root, "init", "-q", "-b", "main")
    104-    _git(root, "add", "-A")
    105-    _git(root, "commit", "-q", "-m", "init")
    106-    return root
    107-
    108-

### Call 6

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    s = p.read_text()
    reps = [
    ('''def _kept_then_fixed(
        tmp_path: Path, capsys, fixed: str, sensitive: list[str] | None = None, how: str = "same"
    ) -> tuple[Path, list[dict]]:
        """Change bb (002), editing `src/`, which `build_when = "^src/"` calls the build for, lands
        alone on a base that moved, so its landing round is reviewed: the build passes at the tip,
        the review keeps a change and the train ejects it. The person's rerun gives the kept line as
        the fix, which edits `fixed`. `how`: `same` reruns bb alone on the same base, `moved` after
        the base moves, `batch` with aa (001) stacked under it. Returns bb's worktree and the second
        train's readings."""
        root = _build_repo(tmp_path, build="true", when="^src/", sensitive=sensitive)''',
    '''def _kept_then_fixed(
        tmp_path: Path,
        capsys,
        fixed: str,
        sensitive: list[str] | None = None,
        how: str = "same",
        when: str | None = "^src/",
        before=None,
    ) -> tuple[Path, list[dict]]:
        """Change bb (002), editing `src/`, which `build_when` (`^src/` unless given) calls the build
        for, lands alone on a base that moved, so its landing round is reviewed: the build passes at
        the tip, the review keeps a change and the train ejects it. The person's rerun gives the kept
        line as the fix, which edits `fixed`. `how`: `same` reruns bb alone on the same base, `moved`
        after the base moves, `batch` with aa (001) stacked under it. `before(tree)` runs on bb's
        worktree before the rerun begins. Returns bb's worktree and the second train's readings."""
        root = _build_repo(tmp_path, build="true", when=when, sensitive=sensitive)'''),
    ('''    if how == "moved":
            _move(root, 2)
        names =''',
    '''    if how == "moved":
            _move(root, 2)
        if before is not None:
            before(bb)
        names ='''),
    ('''    record, text = _newest_build_record(bb)
        assert record != "build/land-1.build.md" and "Reused:" not in text, text


    ''',
    '''    record, text = _newest_build_record(bb)
        assert record != "build/land-1.build.md" and "Reused:" not in text, text


    def _ran_in_full(bb: Path, readings: list[dict]) -> None:
        """The second train named `build` for bb and reused nothing."""
        steps = [(r["next"], r.get("change")) for r in readings]
        assert ("build", bb.name) in steps, steps
        assert not [r for r in readings if r.get("reused")], "nothing reused"


    @needs_uv
    @pytest.mark.parametrize("when", [None, "("], ids=["when-unset", "bad-regex"])
    def test_no_reuse_without_a_valid_build_when(tmp_path, capsys, when) -> None:
        """427: with `build_when` unset or no valid regex, every change calls for the build
        (`build_due()`), and a docs-only fix still runs it in full: nothing says what it misses."""
        bb, readings = _kept_then_fixed(tmp_path, capsys, "docs/bb.md", when=when)
        _ran_in_full(bb, readings)


    def _rewrite_build(tree: Path, old: str, new: str, vouch: bool = True) -> None:
        """bb's `build/land-1.build.md` with `old` (once) as `new`, vouched unless told not to."""
        folder = _folder(tree)
        path = factory.land_build_path(folder, 1)
        text = path.read_text(encoding="utf-8")
        assert text.count(old) == 1, text
        text = text.replace(old, new)
        if vouch:
            factory._vouch(tree, folder, path, text)
        path.write_text(text, encoding="utf-8", newline="\\n")


    def _failed(tree: Path) -> None:
        _rewrite_build(tree, "BUILD: PASS", "BUILD: FAIL", vouch=False)
        _rewrite_build(tree, "Verdict: PASS", "Verdict: FAIL")


    @needs_uv
    @pytest.mark.parametrize(
        "before",
        [
            lambda t: _rewrite_build(t, "Exit: 0", "Exit: 0 ", vouch=False),
            _failed,
            lambda t: _rewrite_build(t, "Command: true", "Command: make slow"),
            lambda t: _rewrite_build(t, "Exit: 0\\n", "Exit: 0\\nReused: land-0 attempt 1, build 0\\n"),
        ],
        ids=["unvouched", "failed", "other-command", "itself-reused"],
    )
    def test_an_earlier_build_the_reuse_cant_take_runs_it_in_full(tmp_path, capsys, before) -> None:
        """427: the earlier green build is reused only from a record the script wrote (vouched), an
        attempt that passed, by the base branch's `[commands] build` as it stands, and that itself
        ran rather than reused another's; any other, and a docs-only fix runs the build in full."""
        bb, readings = _kept_then_fixed(tmp_path, capsys, "docs/bb.md", before=before)
        _ran_in_full(bb, readings)


    def test_a_stack_matches_only_the_same_changes_in_the_same_order(tmp_path) -> None:
        """427: `_stack_matches()` holds for a commit exactly as many commits above the base as the
        train's changes, each bringing in the change at its place; the same count in another order,
        another change in one's place, or another base, never."""
        root = _plain_repo(tmp_path)
        base = _git(root, "rev-parse", "HEAD")
        for name in ("001-aa", "002-bb"):
            folder = root / ".sdlc" / "work" / name
            folder.mkdir(parents=True)
            (folder / "intent.md").write_text("---\\nid: x\\n---\\n", encoding="utf-8")
            _git(root, "add", "-A")
            _git(root, "commit", "-q", "-m", name)
        tip = _git(root, "rev-parse", "HEAD")
        matches = factory.landing._stack_matches
        assert matches(root, tip, base, ["001-aa", "002-bb"])
        assert not matches(root, tip, base, ["002-bb", "001-aa"]), "reordered"
        assert not matches(root, tip, base, ["003-cc", "002-bb"]), "another change below the tip"
        assert not matches(root, tip, base, ["002-bb"]), "a change left out"
        assert not matches(root, tip, _git(root, "rev-parse", "HEAD^"), ["001-aa", "002-bb"])


    @pytest.mark.portable
    def test_train_run_says_a_build_was_reused(tmp_path, capsys, monkeypatch) -> None:
        """427: a reading that reused a green build has the loop say so on its output, naming the
        landing round it came from and the change."""
        _answers(monkeypatch, [{}])
        reused = {"change": "002-bb", "from": "land-1", "attempt": 1, "build": "0" * 16}
        readings = iter([_step("close", reused=reused), {"next": "done"}])
        monkeypatch.setattr(factory.landing, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
        capsys.readouterr()
        code = factory.landing._run_loop(tmp_path)
        err = capsys.readouterr().err
        assert code == 0 and "train: build reused from land-1 on 002-bb" in err, err


    '''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a[:80]
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev ruff format tests/test_train.py && uv run --group dev ruff check tests/test_train.py
Exit: 0
Output:
    1 file left unchanged
    All checks passed!
    [This command modified 1 file you've previously read: tests/test_train.py. Call Read before editing.]

### Call 7

Command:
    uv run --group dev pytest -q -n 1 tests/test_train.py -k "no_reuse_without or reuse_cant_take or stack_matches_only or says_a_build_was_reused" 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -30
Exit: 0
Output:
    8 passed in 28.84s

### Call 8

Command:
    cp plugins/factory/scripts/landing.py /tmp/landing427.bak && cat > /tmp/mut427.py <<'EOF'
    import sys
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = Path("/tmp/landing427.bak").read_text()
    muts = {
     "vouch": ("if not path.is_file() or not factory.vouched(tree, folder, path):", "if not path.is_file():"),
     "pass": ('if attempt["verdict"] != "PASS" or i in reused', 'if i in reused'),
     "command": (' or attempt["command"] != command:', ':'),
     "reused": ('or i in reused or', 'or'),
     "order": ("    return all(\n        has(", "    return True or all(\n        has("),
     "when": ('    when = factory._base_command(main, base, "build_when")\n    command', '    when = "^src/"\n    command'),
     "print": ('        if reused := reading.get("reused"):\n            print(', '        if False:\n            print('),
    }
    a, b = muts[sys.argv[1]]
    assert s.count(a) == 1, sys.argv[1]
    p.write_text(s.replace(a, b))
    EOF
    for m in vouch pass command reused order print; do python3 /tmp/mut427.py $m && echo "== $m" && uv run --group dev pytest -q -n 1 tests/test_train.py -k "reuse_cant_take or stack_matches_only or says_a_build_was_reused" 2>&1 | grep -E "^FAILED|passed|failed"; done; cp /tmp/landing427.bak plugins/factory/scripts/landing.py
Exit: 0
Output:
    FAILED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[failed]
    1 failed, 5 passed in 19.10s
    == command
                _failed,
            ids=["unvouched", "failed", "other-command", "itself-reused"],
            attempt that passed, by the base branch's `[commands] build` as it stands, and that itself
    FAILED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[other-command]
    1 failed, 5 passed in 19.21s
    == reused
                _failed,
            ids=["unvouched", "failed", "other-command", "itself-reused"],
            attempt that passed, by the base branch's `[commands] build` as it stands, and that itself
    FAILED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[itself-reused]
    1 failed, 5 passed in 19.19s
    == order
    FAILED tests/test_train.py::test_a_stack_matches_only_the_same_changes_in_the_same_order
    1 failed, 5 passed in 19.07s
    == print
    FAILED tests/test_train.py::test_train_run_says_a_build_was_reused - Assertio...
    1 failed, 5 passed in 20.12s

### Call 9

Command:
    python3 /tmp/mut427.py when && uv run --group dev pytest -q -n 1 tests/test_train.py -k "no_reuse_without" 2>&1 | grep -E "^FAILED|passed|failed"; cp /tmp/landing427.bak plugins/factory/scripts/landing.py && git diff --stat
Exit: 0
Output:
    FAILED tests/test_train.py::test_no_reuse_without_a_valid_build_when[when-unset]
    FAILED tests/test_train.py::test_no_reuse_without_a_valid_build_when[bad-regex]
    2 failed in 9.78s
     docs/REFERENCE.md                  |   4 +-
     plugins/factory/README.md          |   5 +-
     plugins/factory/scripts/landing.py | 139 ++++++++++++++++++++++++++-
     tests/test_train.py                | 191 +++++++++++++++++++++++++++++++++++++
     4 files changed, 333 insertions(+), 6 deletions(-)

### Call 10

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/427-green-slow-gate-reused-past-a-landing-fix/plan.md")
    s = p.read_text()
    a = "- Existing `test_a_red_build_stops_the_train`"
    b = """- Round 1 (each checked to fail with its rule taken out):
      `test_no_reuse_without_a_valid_build_when` (`build_when` unset, `(`);
      `test_an_earlier_build_the_reuse_cant_take_runs_it_in_full` (an unvouched record, a vouched
      FAIL, another `Command:`, an attempt that was itself a reuse);
      `test_a_stack_matches_only_the_same_changes_in_the_same_order` (`_stack_matches()` on a real
      two-commit stack: reordered, another change below the tip, one left out, another base);
      `test_train_run_says_a_build_was_reused` (the loop's line, through a stand-in reading).
    - Existing `test_a_red_build_stops_the_train`"""
    assert s.count(a) == 1
    p.write_text(s.replace(a, b))
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 11

Command:
    uv run --group dev pytest -q -n 1 tests/test_train.py -k "docs_only_fix_reuses or green_build_cant_cover or no_reuse_without or reuse_cant_take or stack_matches_only or says_a_build_was_reused"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .............                                                            [100%]
    13 passed in 53.54s

### Call 12

Command:
    uv run --group dev ruff check tests/test_train.py plugins/factory/scripts/landing.py && uv run --group dev ruff format --check tests/test_train.py plugins/factory/scripts/landing.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

## Run 2

Session: 030125e0-4ad6-43cd-be4f-5732a141248c
Task: fix

### Call 1

Command:
    cat .sdlc/work/427-green-slow-gate-reused-past-a-landing-fix/build/round-2.gate.md | grep -v "^    \.\.\.\.\.*" | tail -60
Exit: 0
Output:
            @needs_uv
            def test_a_refusal_with_nothing_changed_stays_an_eject_naming_it(tmp_path, capsys) -> None:
                """400 R8: a rerun after a refusal with nothing in the worktree changed reads `eject`, cause
                `refusal`, its reason the refusal's words and that nothing changed since."""
                root = _repo(tmp_path, "true")
                tree = _ready(root, "lone", {"lone.txt": "lone\n"})
                _begin(root, capsys, "person")
                (tree / "stray.txt").write_text("not the change's\n", encoding="utf-8")
                assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[0] == 1
        >       failed = _failed(root, tree.name)
                         ^^^^^^^^^^^^^^^^^^^^^^^^
        E       TypeError: _failed() takes 1 positional argument but 2 were given

        tests/test_train.py:2749: TypeError
        =========================== short test summary info ============================
        FAILED tests/test_train.py::test_a_sed_backup_is_named_and_a_resolution_that_then_finishes_goes_on
        FAILED tests/test_train.py::test_a_rerun_commit_that_lands_clears_the_trains_refusal
        FAILED tests/test_train.py::test_a_refused_commit_whose_stray_is_removed_commits
        FAILED tests/test_train.py::test_a_refusal_with_nothing_changed_stays_an_eject_naming_it
        4 failed, 6512 passed, 76 skipped in 429.07s (0:07:09)

### Call 2

Command:
    grep -n "^def _failed\|^def _build_failed\|        _failed,$" tests/test_train.py
Exit: 0
Output:
    1485:def _failed(root: Path, name: str) -> str | None:
    4322:def _failed(tree: Path) -> None:
    4332:        _failed,

### Call 3

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    s = p.read_text()
    for a, b in [("def _failed(tree: Path) -> None:", "def _build_failed(tree: Path) -> None:"),
                 ("        _failed,\n", "        _build_failed,\n")]:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    grep -n "_build_failed\|^def _failed" tests/test_train.py
Exit: 0
Output:
    1485:def _failed(root: Path, name: str) -> str | None:
    4322:def _build_failed(tree: Path) -> None:
    4332:        _build_failed,

### Call 4

Command:
    uv run --group dev pytest -q -n 1 tests/test_train.py -k "sed_backup_is_named or rerun_commit_that_lands_clears or refused_commit_whose_stray or refusal_with_nothing_changed or docs_only_fix_reuses or green_build_cant_cover or no_reuse_without or reuse_cant_take or stack_matches_only or says_a_build_was_reused"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .................                                                        [100%]
    17 passed in 61.82s (0:01:01)

### Call 5

Command:
    uv run --group dev ruff check tests/test_train.py && uv run --group dev ruff format --check tests/test_train.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted

