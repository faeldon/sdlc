# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 48a2cf90-4afb-4460-ae98-aec7c7d969d7
Task: build

### Call 1

Command:
    ls .sdlc/work/438-keep-the-memo-across-ref-reads && cat .sdlc/work/438-keep-the-memo-across-ref-reads/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
       write. Class `grep` as `keep` when it names a revision (an argument before `--` that
       `rev-parse --verify` would read, in practice the scripts' own calls, which pass one), else
       `pass`; with `--cached` or no revision, `pass`.
    2. Copy the same function into `scripts/sdlc.py`'s `_git_class()`, and extend the parametrised
       `test_core_s_git_class_is_the_factory_s` with each new argv, so the two stay equal.
    3. In `scripts/retro.py`, let `_lookback()` take the rows the window already read (passed in by
       its caller, keyed by the change's name) and read `_change_rows()` only for a change the window
       didn't size.
    4. Add a test, in `tests/test_git_reads.py`, that counts a retrospective's git calls over a
       fixture repo and asserts no `keep` read repeats within the run, failing on today's code with
       the eight repeats.
    5. Take in nit 2026-12-18-7: in `factory.py`, wrap each `words_path.unlink()` that follows a
       written row (`tell`'s and `instruct`'s) in `contextlib.suppress(OSError)`, so a failed removal
       can't crash the command after the line is recorded and make the person send it twice.

    Nits taken in: 2026-12-18-7.
    ?? .sdlc/work/438-keep-the-memo-across-ref-reads/
    61fb6173 Close 435-flag-a-factory-change-idle-at-a-supervisor-step
    5bccb1f4 Flag a factory change left idle at a supervisor step
    016f6b2c File 2026-12-18-9

### Call 2

Command:
    grep -n "_git_class\|_GIT_KEPT\|_GIT_PASS\|def git_memo\|words_path" plugins/factory/scripts/factory.py scripts/sdlc.py | head -50; grep -rn "_git_class\|git_class" tests | head -30
Exit: 0
Output:
    plugins/factory/scripts/factory.py:7460:    words_path.unlink()
    plugins/factory/scripts/factory.py:7689:    words_path = main_checkout(root) / INSTRUCTION_FILE
    plugins/factory/scripts/factory.py:7692:        words = words_path.read_text(encoding="utf-8").strip()
    plugins/factory/scripts/factory.py:7721:    words_path.unlink()
    scripts/sdlc.py:822:_GIT_KEPT = frozenset({"rev-parse", "show", "log", "merge-base", "rev-list", "cat-file", "ls-tree"})
    scripts/sdlc.py:823:_GIT_PASSED = frozenset({"status", "ls-files", "check-ignore"})
    scripts/sdlc.py:833:def git_memo():
    scripts/sdlc.py:850:def git_memo_off():
    scripts/sdlc.py:864:def _git_class(args: tuple[str, ...] | list[str]) -> str:
    scripts/sdlc.py:866:    (`_GIT_KEPT`, `diff` naming two revisions, `branch --show-current`, `worktree list
    scripts/sdlc.py:869:    empties the memo before it runs. A copy of `factory.py`'s `_git_class()`, pinned by
    scripts/sdlc.py:876:    if verb in _GIT_KEPT:
    scripts/sdlc.py:878:    if verb in _GIT_PASSED:
    scripts/sdlc.py:896:    cls = _git_class(args) if _GIT_MEMO is not None else "pass"
    tests/test_git_reads.py:200:# reads and writes each classed by `_git_class()` (326), and the landing probe's throwaway-index
    tests/test_git_reads.py:489:    kept = [c for c in calls if factory._git_class(c[2:]) == "keep"]
    tests/test_git_reads.py:539:    kept = [c for c in calls if factory._git_class(c[2:]) == "keep"]
    tests/test_factory_eval.py:195:def test_core_s_git_class_is_the_factory_s(args: tuple[str, ...]) -> None:
    tests/test_factory_eval.py:197:    assert sdlc._git_class(args) == factory._git_class(args)
    tests/test_train.py:575:    kept = [c for c in calls if factory._git_class(c[2:]) == "keep"]

### Call 3

Command:
    ls .sdlc/work/438-keep-the-memo-across-ref-reads/runs; cat .sdlc/work/438-keep-the-memo-across-ref-reads/runs/* 2>/dev/null | head -40
Exit: 0
Output:
    builder.sessions
    machine-use.jsonl
    48a2cf90-4afb-4460-ae98-aec7c7d969d7
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 10, "admitted": "fit", "since": "2026-12-18T04:41:57Z", "until": "2026-12-18T04:41:57Z", "wall": 0.088, "cpu": 0.053, "peak_kb": 6048}
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 10, "admitted": "fit", "since": "2026-12-18T04:42:01Z", "until": "2026-12-18T04:42:01Z", "wall": 0.085, "cpu": 0.07, "peak_kb": 9088}

### Call 4

Command:
    sed -n 540,700p plugins/factory/scripts/factory.py; echo ======; sed -n 815,920p scripts/sdlc.py; echo =====; sed -n 170,200p tests/test_factory_eval.py
Exit: 0
Output:
            ("diff", "a..b"),
            ("diff", "a"),
            ("diff", "--cached", "a", "b"),
            ("diff",),
            ("branch", "--show-current"),
            ("branch", "-D", "x"),
            ("worktree", "list", "--porcelain"),
            ("worktree", "add", "x"),
            ("tag", "--contains", "abc"),
            ("commit", "-m", "x"),
            ("for-each-ref",),
            ("config", "--get", "x"),
        ],
    )
    def test_core_s_git_class_is_the_factory_s(args: tuple[str, ...]) -> None:
        """429 R11: `sdlc.py`'s memo keeps and forgets by a copy of the factory's classifier."""
        assert sdlc._git_class(args) == factory._git_class(args)


    # ---------------------------------------------------------------- reports and scores

### Call 5

Command:
    grep -n '_git(\|sdlc\._git\|"tag"\|for-each-ref\|"grep"\|"-c"\|def _lookback\|_lookback(\|_change_rows' scripts/retro.py scripts/sdlc.py scripts/metrics.py scripts/closing.py scripts/indicators.py | grep -v "^scripts/sdlc.py.*def _git(" | head -80
Exit: 0
Output:
    scripts/retro.py:6795:    elif sdlc._git(home, "branch", "--show-current") != trunk:
    scripts/retro.py:6798:    tracked = sdlc._git(home, "-c", "core.quotePath=false", "diff", "--name-only", "HEAD") or ""
    scripts/retro.py:6800:        sdlc._git(home, "-c", "core.quotePath=false", "ls-files", "--others", "--exclude-standard")
    scripts/retro.py:6831:        committed = sdlc.doc_items(sdlc._git(home, "show", f"HEAD:{rel}") or "", kinds)
    scripts/retro.py:6845:    committed = sdlc._git(home, "show", f"HEAD:{register}")
    scripts/retro.py:6874:    report["sha"] = sdlc._git(home, "rev-parse", "--short", "HEAD")
    scripts/sdlc.py:309:        "tag": "v{version}",  # the release tag, and the next release's boundary
    scripts/sdlc.py:521:    if _git(home, "rev-parse", "--verify", "-q", ref) is None:
    scripts/sdlc.py:524:    text = _git(home, "show", f"{ref}:{HOST_DIR}/config.toml")
    scripts/sdlc.py:560:    if _git(root, "rev-parse", "--verify", "-q", f"refs/heads/{DEFAULT_TRUNK}") is not None:
    scripts/sdlc.py:563:    remote = _git(root, "symbolic-ref", "-q", "--short", "refs/remotes/origin/HEAD") or ""
    scripts/sdlc.py:566:    if named and _git(root, "rev-parse", "--verify", "-q", f"refs/heads/{name}") is not None:
    scripts/sdlc.py:587:    if _git(home, "rev-parse", "--verify", "-q", f"refs/heads/{trunk}") is None:
    scripts/sdlc.py:929:        return ["/bin/sh", "-c", command]
    scripts/sdlc.py:933:    return [found, "-c", command]
    scripts/sdlc.py:1011:    out = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    scripts/sdlc.py:2318:    sha = _git(home, "log", "-1", "--format=%H", trunk, "--", path)
    scripts/sdlc.py:2321:    log = _git(home, "log", "--first-parent", "--reverse", "--format=%H %s", f"{sha}..{trunk}")
    scripts/sdlc.py:2327:            inside = base and _git(home, "merge-base", "--is-ancestor", base, sha) is not None
    scripts/sdlc.py:2621:    log = _git(home, "log", "--all", "-p", "--format=", "-G", rf"\[{day}-", "--", *paths)

### Call 6

Command:
    grep -n "def _release_tags" -A30 scripts/sdlc.py; sed -n 205,225p scripts/retro.py; sed -n 535,550p scripts/retro.py; sed -n 3640,3680p scripts/retro.py
Exit: 0
Output:
        spec = spec_view(home, changes)
        previous = _previous_window(home, trunk, since)
        diffs = _diffs(home, changes, bases)
        rework, questions, unnamed = _rework(home, trunk, changes, bases, diffs)
        bugs = bugs_retro(home, cfg, since, changes, today)
        cost = _cost(home, changes, dropped)
        pipeline = _pipeline(home, changes, previous)
        # The passes above read each change's records, once under `retro()`'s memo (429); what
        # follows reads tags and the working tree, which `sdlc._git()` can't keep and which empties
        # the memo, so it comes after them, a change's `release` first.
        for rec in changes:
            rec["release"] = _release_of(home, cfg, rec["sha"])
        value = value_band(home, cfg, since, changes, bases, paths)
        workarounds, unknown = _workarounds(home, cfg, since, changes, dropped, bases)
        subtraction = _subtraction(home, cfg, since, changes, rows, rework)
        process = process_views(changes, dropped, rework, questions, bugs, since, today, previous)
        ways = by_way(changes, process["lead"], cost.pop("_landed"), bugs, since, today)
        shown = _surface(home, cfg, changes, since) if surface else None
        last = _last_rows(home, since)
        harness, harness_problems = harness_figures(home)

### Call 7

Command:
    sed -n 4855,4870p scripts/retro.py; sed -n 4930,4945p scripts/retro.py; sed -n 5070,5115p scripts/retro.py; grep -n "_subtraction(\|_lookback\|lookback" scripts/retro.py scripts/sdlc.py tests/*.py | grep -v "^scripts/retro.py:5" | head -30
Exit: 0
Output:
    tests/test_indicators.py:107:    rows = indicators.hotspots(lookback, {"a.py": 5, "b.py": 80}, lambda p: p.startswith(".sdlc/"))
    tests/test_indicators.py:116:    lookback = [[("logo.png", 0, 0), ("empty.py", 0, 0), ("gone.py", 0, 7)]]
    tests/test_indicators.py:117:    rows = indicators.hotspots(lookback, {}, _none, present={"logo.png", "empty.py", "keep.py"})
    tests/test_indicators.py:379:def _drifted(lookback, present, skip=_none, texts=TEXTS) -> list[dict]:
    tests/test_indicators.py:380:    return indicators.drifted_tests(lookback, indicators.classify, skip, present, _read(texts))
    tests/test_indicators.py:385:    lookback = [
    tests/test_indicators.py:391:    rows = _drifted(lookback, TESTED)
    tests/test_indicators.py:396:    assert _drifted(lookback[:3], TESTED) == []
    tests/test_indicators.py:400:    lookback = [
    tests/test_indicators.py:407:    assert _drifted(lookback, TESTED) == []
    tests/test_indicators.py:411:    lookback = [("001-a", _change("tests/test_gone.py", "src/drafts.py"))]
    tests/test_indicators.py:412:    lookback += [(f"00{n}-x", _change("src/drafts.py")) for n in range(2, 6)]
    tests/test_indicators.py:413:    assert _drifted(lookback, TESTED) == []
    tests/test_indicators.py:414:    rows = _drifted(lookback, TESTED | {"tests/test_gone.py"})
    tests/test_indicators.py:420:    lookback = [("001-reformat", _change("tests/test_drafts.py", *huge))]
    tests/test_indicators.py:421:    lookback += [(f"00{n}-x", _change(*huge)) for n in range(2, 6)]
    tests/test_indicators.py:423:    assert _drifted(lookback, TESTED | set(huge), texts=texts) == []
    tests/test_indicators.py:430:    lookback = [("001-a", _change("tests/test_drafts.py", "src/drafts.py"))]
    tests/test_indicators.py:431:    lookback += [(f"00{n}-x", _change("src/drafts.py")) for n in range(2, 6)]
    tests/test_indicators.py:432:    assert [r["file"] for r in _drifted(lookback, TESTED)] == ["tests/test_drafts.py"]

### Call 8

Command:
    awk 'NR>=4800 && NR<=4865 && /^def /{print NR": "$0}' scripts/retro.py; sed -n 4825,4855p scripts/retro.py; sed -n 4895,4930p scripts/retro.py; grep -n "def retro(\|_assessments(\|def _figures\|_figures(" scripts/retro.py | head
Exit: 0
Output:
    def _origins(changes: list[dict]) -> dict:
        """The window's closed changes by where their findings came from, each list their names:
        `unknown` for every change with no valid `origin:` line, never folded into `self`."""
        out: dict = {"host": [], "self": [], "unknown": []}
        for rec in changes:
            out[rec.get("origin") if rec.get("origin") in sdlc.ORIGINS else "unknown"].append(
                rec["name"]
            )
    11:the host repos the list names, by git reads alone (`hosts_figures()`). Every figure from them is a
    1604:def _use_figures(sums: dict) -> dict:
    1621:    `steps`, per step that ran, `_use_figures()` with `changes`, the changes it ran in, of `n`,
    1635:            return {**_use_figures(records.use_by_step(mine)[step]), "changes": ran}
    1643:            steps[step] = {**_use_figures(sums[step]), "changes": ran, "n": len(found)}
    1801:                    step: _use_figures(sums)
    3277:    `report_figures()`'s dict (189 R10): it must hold `process`, and any other key it lacks reads
    3287:    says no rating was given. `hosts` is `hosts_figures()`'s, rendered into `{{hosts}}`
    3636:def report_figures(home: Path, cfg: dict, today: date, *, surface: bool) -> dict:
    3680:    harness, harness_problems = harness_figures(home)

### Call 9

Command:
    grep -n "retro" tests/test_git_reads.py | head -30; grep -ln "git_memo\|_GIT_MEMO" tests/*.py
Exit: 0
Output:
    tests/in_process.py
    tests/test_autopilot.py
    tests/test_git_reads.py
    tests/test_land.py
    tests/test_retro.py
    tests/test_train.py

### Call 10

Command:
    grep -n "git_memo\|_GIT_MEMO\|429" tests/test_retro.py | head -30
Exit: 0
Output:
    7340:        with sdlc.git_memo():
    7343:    assert sdlc._GIT_MEMO is None
    7352:    """429 R11: each of retro's entries reads under the memo and leaves none open, whether it
    7360:        seen.append(sdlc._GIT_MEMO is not None)
    7366:    assert seen == [True] and sdlc._GIT_MEMO is None
    7374:    assert sdlc._GIT_MEMO is None
    7378:    """429 R12: a host command runs with the memo suspended, and finds it open again after."""
    7388:            states.append(sdlc._GIT_MEMO)
    7390:            states.append("git" if sdlc._GIT_MEMO is not None else "git without")
    7399:    with sdlc.git_memo():
    7401:        outer = sdlc._GIT_MEMO
    7402:        with sdlc.git_memo_off():
    7403:            assert sdlc._GIT_MEMO is None
    7404:        assert sdlc._GIT_MEMO is outer and outer == {}, "put back, emptied"
    7408:    """429 R12: retro-commit writes, so nothing it reads is kept."""
    7411:    assert "git_memo" not in inspect.getsource(sdlc.retro.cmd_retro_commit)
    7415:    """429 R13: the same window read with the memo and with a memo that opens nothing gives an
    7423:    monkeypatch.setattr(sdlc, "git_memo", contextlib.nullcontext)
    7431:# per-change count in the change's notes (429 R10, R14), below the before-profile's 53.
    7436:    """429 R14: each factory change adds no more than `GIT_PER_CHANGE` git processes to one

### Call 11

Command:
    sed -n 7271,7480p tests/test_retro.py
Exit: 0
Output:
            _close(root, name, closed=day, files=files)
        return names


    def test_a_file_three_changes_patch_within_a_week_is_a_repeat(tmp_path: Path) -> None:
        """430 R6: one path three closed changes touched within 7 days is a repeat, with the run's
        changes and its span."""
        root = _repo(tmp_path)
        names = _patches(root, ("2026-10-02", "2026-10-04", "2026-10-06"), ("src/drafts.py",))
        before = _state(root)
        repeats = _subtraction(root)["repeats"]
        assert _state(root) == before, "read-only"
        assert repeats["rows"] == [{"path": "src/drafts.py", "changes": names, "days": 4}]
        assert (repeats["count"], repeats["n"]) == (1, 3)


    def test_under_three_changes_the_repeats_are_not_counted(tmp_path: Path) -> None:
        """430 R6: under `REPEAT_LEAST` changes, `count` is null with its reason, never 0."""
        root = _repo(tmp_path)
        _patches(root, ("2026-10-02", "2026-10-04"), ("src/drafts.py",))

### Call 12

Command:
    grep -n "^def _retro\b\|^def _retro(\|^def _repo(" -A12 tests/test_retro.py | head -40; grep -n "^import\|^from" tests/test_retro.py
Exit: 0
Output:
    169-    return _git(root, "status", "--porcelain"), _git(root, "rev-parse", "HEAD")
    170-
    171-
    172-def _record(root: Path, day: str = "2026-10-10") -> None:
    173-    (root / ".sdlc").mkdir(exist_ok=True)
    174-    (root / ".sdlc" / "DIRECTION.md").write_text(f"# Direction\n\n{day}\n", encoding="utf-8")
    175-    _git(root, "add", "-A")
    176-    _git(root, "commit", "-q", "-m", f"Retrospective {day}")
    9:from __future__ import annotations
    11:import importlib.util
    12:import json
    13:import os
    14:import re
    15:import shutil
    16:import subprocess
    17:import sys
    18:from collections import Counter
    19:from datetime import date
    20:from pathlib import Path
    22:import pytest

### Call 13

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_a_retrospective_repeats_no_kept_read 2>&1 | tail -40
Exit: 0
Output:
            """438: over a window with a release, `retro()` asks git each read the memo keeps once: no
            read of refs between them (`-c k=v log`, `tag --contains`, `for-each-ref`, `grep <rev>`)
            empties it, and `_lookback()` takes the window's own rows."""
            root = _repo(tmp_path)
            _memo_window(root, 3)
            _git(root, "tag", "v1.0.0", "HEAD~1")
            ran = _git_runs(monkeypatch)
            _retro(root)
            kept = [argv[2:] for argv in ran if sdlc._git_class(argv[3:]) == "keep"]
            repeats = sorted(argv[1:] for argv, n in Counter(kept).items() if n > 1)
    >       assert repeats == []
    E       AssertionError: assert [('diff', '--...-', ...), ...] == []
    E
    E         Left contains 36 more items, first extra item: ('diff', '--numstat', '--no-renames', '15d5ac195a471700e8355d239948128c803fbc95', '3c8a814')
    E         Use -v to get more diff

    tests/test_retro.py:7461: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_a_retrospective_repeats_no_kept_read - Asser...
    1 failed in 3.92s

### Call 14

Command:
    mkdir -p /tmp/b438 && cat > /tmp/b438/diag.py <<'EOF'
    import sys
    from collections import Counter
    sys.path.insert(0, "tests")
    import pytest
    import test_retro as t
    from pathlib import Path
    import tempfile, subprocess
    mp = pytest.MonkeyPatch()
    tmp = Path(tempfile.mkdtemp())
    root = t._repo(tmp); t._memo_window(root, 3)
    t._git(root, "tag", "v1.0.0", "HEAD~1")
    ran = t._git_runs(mp)
    t._retro(root)
    cls = t.sdlc._git_class
    print("total", len(ran))
    print("writes", Counter(a[3] if a[3] != "-c" else " ".join(a[3:6]) for a in ran if cls(a[3:]) == "write"))
    kept = Counter(a[3:] for a in ran if cls(a[3:]) == "keep")
    print("repeats by verb", Counter(a[0] for a, n in kept.items() if n > 1))
    for a in ran:
        if cls(a[3:]) == "write": print("W", a[3:9])
    EOF
    cd <path-to-clone>/.claude/worktrees/438-keep-the-memo-across-ref-reads && uv run --group dev python /tmp/b438/diag.py
Exit: 0
Output:
    total 182
    writes Counter({'tag': 6, '-c core.quotePath=false log': 2, 'for-each-ref': 1, 'grep': 1})
    repeats by verb Counter({'show': 12, 'rev-parse': 10, 'log': 7, 'diff': 4, 'ls-tree': 3})
    W ('tag', '--contains', 'be0393e', '--list', 'v*', '--sort=creatordate')
    W ('tag', '--contains', 'c6892e9', '--list', 'v*', '--sort=creatordate')
    W ('tag', '--contains', '102d042', '--list', 'v*', '--sort=creatordate')
    W ('tag', '--contains', '5789d53', '--list', 'v*', '--sort=creatordate')
    W ('for-each-ref', 'refs/tags/v*', '--format=%(refname:short)%00%(creatordate:iso-strict)')
    W ('tag', '--merged', 'main', '--list', 'v*', '--sort=creatordate')
    W ('-c', 'core.quotePath=false', 'log', '--first-parent', '--reverse', '--no-renames')
    W ('-c', 'core.quotePath=false', 'log', '--first-parent', '--reverse', '--no-renames')
    W ('tag', '--merged', 'main', '--list', 'v*', '--sort=creatordate')
    W ('grep', '-I', '-c', '', 'main')

### Call 15

Command:
    grep -rn "_GIT_KEPT\|_GIT_PASSED\|for-each-ref\|\"tag\"" tests/test_git_reads.py tests/test_factory_eval.py tests/test_modules.py | head; sed -n 150,170p tests/test_factory_eval.py; grep -rn '"-c"\|"tag",\|"grep"' plugins/factory/scripts/*.py | grep -v "_sh\|bin/sh" | head
Exit: 0
Output:
    )
    def test_on_paths_is_sdlc_s_own(evidence: str, paths: list[str] | None) -> None:
        assert factory.on_paths(evidence, paths) is sdlc.retro._on_paths(evidence, paths)


    @pytest.mark.parametrize(
        "args",
        [
            (),
            ("show", "abc:docs/a.md"),
            ("show", ":docs/a.md"),
            ("show", ":1:docs/a.md"),
            ("rev-parse", "HEAD"),
            ("rev-parse", ":docs/a.md"),
            ("cat-file", "-p", ":a"),
    plugins/factory/scripts/factory.py:725:    return [found, "-c", command]
    plugins/factory/scripts/factory.py:9032:            return [given, "-c", command]
    plugins/factory/scripts/factory.py:9033:    return ["bash", "-c", command]
    plugins/factory/scripts/landing.py:1512:READ_ONLY_PROGRAMS = frozenset({"grep", "ugrep", "cat", "head", "tail", "wc", "test", "[", "true",
    plugins/factory/scripts/landing.py:1523:GREPS = frozenset({"grep", "ugrep"})

### Call 16

Command:
    uv run --group dev pytest -q tests/test_factory_eval.py -k "git_class" 2>&1 | tail -15
Exit: 0
Output:
    FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args44]
    FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args45]
    FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args46]
    FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args57]
    FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args58]
    FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args59]
    FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args60]
    FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args61]
    FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args62]
    FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args63]
    FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args64]
    FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args65]
    FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args66]
    FAILED tests/test_factory_eval.py::test_core_s_git_class_is_the_factory_s[args67]
    26 failed, 81 passed, 17 deselected in 0.67s

### Call 17

Command:
    uv run --group dev pytest -q tests/test_factory_eval.py -k "test_git_class_of_each_ref_read" 2>&1 | tail -3
Exit: 0
Output:
    .......................................                                  [100%]
    39 passed, 85 deselected in 0.34s

### Call 18

Command:
    sed -n 640,718p plugins/factory/scripts/factory.py
Exit: 0
Output:
        first other argument, unless `-e` gave it). A path given without `--` would read as one,
        which the scripts' own calls never give."""
        named = rest[: rest.index("--")] if "--" in rest else rest
        plain, given, i = [], False, 0
        while i < len(named):
            arg = named[i]
            if arg == "-e":
                if i + 1 >= len(named):
                    return False
                given, i = True, i + 2
                continue
            if arg.startswith("-") and arg not in _GREP_FLAGS:
                return False
            if not arg.startswith("-"):
                plain.append(arg)
            i += 1
        return len(plain) > (0 if given else 1)


    def _git_forget() -> None:

### Call 19

Command:
    uv run --group dev pytest -q tests/test_factory_eval.py -k "git_class" tests/test_retro.py::test_a_retrospective_repeats_no_kept_read 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 67%]
    ...................................                                      [100%]
    107 passed, 18 deselected in 0.62s

### Call 20

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_a_retrospective_repeats_no_kept_read 2>&1 | tail -8; uv run --group dev python /tmp/b438/diag.py | head -4
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 2.32s
    total 145
    writes Counter()
    repeats by verb Counter({'log': 1})

### Call 21

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_lookback_reads_only_the_changes_the_window_did_not_size 2>&1 | grep -E "Error|passed|failed" | head
Exit: 0
Output:
    E       TypeError: _lookback() takes 2 positional arguments but 3 were given
    tests/test_retro.py:7482: TypeError
    1 failed in 1.00s

### Call 22

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_lookback_reads_only_the_changes_the_window_did_not_size 2>&1 | tail -3
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 2.99s

### Call 23

Command:
    grep -n "words_path.unlink()" -B6 -A4 plugins/factory/scripts/factory.py; grep -n "^import contextlib\|^from contextlib\|suppress(" plugins/factory/scripts/factory.py | head -5; grep -rln "cmd_tell\|cmd_instruct\|TELL_FILE\|INSTRUCTION_FILE" tests | head
Exit: 0
Output:
    7780-    row = {"by": "person", "words": words, "names": named, "until": until, "points": points}
    7781-    try:
    7782-        row = append_instruction(root, {"kind": "line", **row})
    7783-    except OSError as e:
    7784-        return emit({"refusals": [f"the supervisor ledger couldn't take the line: {e}"]}, 1)
    7785:    words_path.unlink()
    7786-    return emit({"id": row["id"], "words": words, "names": named, "until": until,
    7787-                 "points": points, "refusals": []})  # fmt: skip
    7788-
    7789-
    130:from contextlib import ExitStack, contextmanager, nullcontext, redirect_stderr, suppress
    775:        with suppress(AttributeError, ValueError, OSError):
    2334:    with suppress(OSError, UnicodeDecodeError):
    2626:                with suppress(OSError):
    5901:    with suppress(OSError):
    tests/test_factory_agent.py
    tests/test_factory_edits.py
    tests/test_supervisor.py
    tests/test_factory_decisions.py
    tests/test_factory_loop.py

### Call 24

Command:
    grep -n "def test.*instruct\|def test.*tell\|^def _instruct\|^def _tell\|INSTRUCTION_FILE\|TELL_FILE" tests/test_supervisor.py tests/test_factory_edits.py | head -30
Exit: 0
Output:
    tests/test_supervisor.py:31:    path = factory.main_checkout(root) / factory.INSTRUCTION_FILE
    tests/test_supervisor.py:48:def _instruct(capsys, tree: Path, names: str = "288", until: str = "said", points=()) -> tuple:
    tests/test_supervisor.py:63:def test_instruct_writes_a_line_from_the_words_file(tmp_path, capsys) -> None:
    tests/test_supervisor.py:97:def test_instruct_refuses_and_writes_nothing(tmp_path, capsys, monkeypatch, case) -> None:
    tests/test_supervisor.py:129:def test_instruct_refuses_through_an_agents_child_env(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_edits.py:209:def _tell(root: Path, capsys, words: str) -> None:

### Call 25

Command:
    sed -n 1,95p tests/test_supervisor.py; sed -n 195,260p tests/test_factory_edits.py
Exit: 0
Output:
        """378 R3: a builder session during which the person's direction is told (`tell`, run where
        the stand-in session runs) changes `decisions.md` by a chain of person's-write rows alone: no
        stop, no `runs/edited.md`."""
        root = _change(tmp_path, stage="build")
        folder = _folder(root)
        (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
        _session(monkeypatch, lambda: _tell(root, capsys, "Keep the screen."))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0 and "problem" not in out, out
        assert not (folder / factory.EDITED).exists()
        ledger = (folder / "decisions.md").read_text(encoding="utf-8")
        assert "R1 (person, direction): Keep the screen." in ledger


    @pytest.mark.usefixtures("as_the_person")
    @pytest.mark.portable
    def test_an_agent_edit_before_a_told_direction_still_stops(tmp_path, capsys):
        """378 R3: the agent ticks D1 itself, then the person's direction is told: the told row's
        `from` is the agent's text, which the session's own `before` can't reach, so it stops."""
        root = _change(tmp_path, stage="build")

### Call 26

Command:
    grep -n "^from pathlib\|^import" tests/test_factory_edits.py | head -5; grep -n "TELL_FILE =" plugins/factory/scripts/factory.py; uv run --group dev pytest -q tests/test_factory_edits.py::test_tell_keeps_its_row_when_the_words_file_cannot_be_removed tests/test_supervisor.py::test_instruct_keeps_its_line_when_the_words_file_cannot_be_removed 2>&1 | grep -E "Error|passed|failed"
Exit: 0
Output:
    10:from pathlib import Path
    12:import pytest
    7454:TELL_FILE = Path("runs") / "tell.md"
                    raise PermissionError("held open")
    >           raise PermissionError("held open")
    E           PermissionError: held open
    tests/test_factory_edits.py:229: PermissionError
                    raise PermissionError("held open")
    >           raise PermissionError("held open")
    E           PermissionError: held open
    tests/test_supervisor.py:92: PermissionError
    2 failed in 1.05s

### Call 27

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_eval.py tests/test_git_reads.py tests/test_supervisor.py tests/test_factory_edits.py tests/test_modules.py tests/test_windows.py 2>&1 | tail -3 && uv run --group dev pytest -q -n 4 tests/test_retro.py -k "memo or kept or lookback or git_reads or architecture or tests or subtraction or release" 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 93%]
    .......................................                                  [100%]
    615 passed in 14.31s
    ........................................................................ [ 91%]
    .................................                                        [100%]
    393 passed in 63.81s (0:01:03)

### Call 28

Command:
    uv run --group dev ruff check scripts/sdlc.py scripts/retro.py plugins/factory/scripts/factory.py tests/test_factory_eval.py tests/test_retro.py tests/test_supervisor.py tests/test_factory_edits.py && uv run --group dev ruff format --check scripts/sdlc.py scripts/retro.py plugins/factory/scripts/factory.py tests/test_factory_eval.py tests/test_retro.py tests/test_supervisor.py tests/test_factory_edits.py
Exit: 75
Output:
    438-keep-the-memo-across-ref-reads: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 29

Command:
    uv run --group dev ruff check scripts/sdlc.py scripts/retro.py plugins/factory/scripts/factory.py tests/test_factory_eval.py tests/test_retro.py tests/test_supervisor.py tests/test_factory_edits.py && uv run --group dev ruff format --check scripts/sdlc.py scripts/retro.py plugins/factory/scripts/factory.py tests/test_factory_eval.py tests/test_retro.py tests/test_supervisor.py tests/test_factory_edits.py
Exit: 1
Output:
    E501 Line too long (103 > 100)
       --> tests/test_factory_eval.py:175:101
        |
    173 |     (("for-each-ref", "refs/tags/v*", "--format=%(refname:short)"), "keep"),
    174 |     (("tag", "--contains", "abc", "--list", "v*", "--sort=creatordate"), "keep"),
    175 |     (("tag", "--merged", "main", "--list", "v*", "--sort=creatordate", "--format=%(refname)"), "keep"),
        |                                                                                                     ^^^
    176 |     (("tag", "--no-merged", "main"), "keep"),
    177 |     (("tag", "--points-at", "HEAD"), "keep"),
        |

    Found 1 error.

### Call 30

Command:
    uv run --group dev ruff check scripts/sdlc.py scripts/retro.py plugins/factory/scripts/factory.py tests/test_factory_eval.py tests/test_retro.py tests/test_supervisor.py tests/test_factory_edits.py && uv run --group dev ruff format --check scripts/sdlc.py scripts/retro.py plugins/factory/scripts/factory.py tests/test_factory_eval.py tests/test_retro.py tests/test_supervisor.py tests/test_factory_edits.py
Exit: 0
Output:
    All checks passed!
    7 files already formatted

### Call 31

Command:
    uv run --group dev pytest -q tests/test_factory_eval.py -k git_class
Exit: 0
Output:
    ........................................................................ [ 67%]
    ...................................                                      [100%]
    107 passed, 17 deselected in 3.87s

### Call 32

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_a_retrospective_repeats_no_kept_read tests/test_retro.py::test_lookback_reads_only_the_changes_the_window_did_not_size tests/test_retro.py::test_the_memo_changes_no_figure tests/test_retro.py::test_git_reads_grow_by_at_most_the_bound_per_change tests/test_retro.py::test_a_read_outside_retro_is_never_kept tests/test_factory_edits.py::test_tell_keeps_its_row_when_the_words_file_cannot_be_removed tests/test_supervisor.py::test_instruct_keeps_its_line_when_the_words_file_cannot_be_removed
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed in 45.46s

### Call 33

Command:
    uv run --group dev pytest -q -n 4 tests/test_git_reads.py tests/test_supervisor.py tests/test_factory_edits.py tests/test_modules.py tests/test_windows.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 14%]
    ........................................................................ [ 29%]
    ........................................................................ [ 43%]
    ........................................................................ [ 58%]
    ........................................................................ [ 73%]
    ........................................................................ [ 87%]
    ...........................................................              [100%]
    491 passed in 14.46s

### Call 34

Command:
    git status --short && rm -rf /tmp/b438
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M scripts/retro.py
     M scripts/sdlc.py
     M tests/test_factory_edits.py
     M tests/test_factory_eval.py
     M tests/test_retro.py
     M tests/test_supervisor.py
    ?? .sdlc/work/438-keep-the-memo-across-ref-reads/

