# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 878e0e92-d988-4eb5-a172-2e73a5184a83
Task: build

### Call 1

Command:
    ls .sdlc/work/277-landing-rerun-keeps-changed-since && cat .sdlc/work/277-landing-rerun-keeps-changed-since/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      count.

    ## Approach

    - Read the unreviewed paths before `ship` stamps the change, and keep them in the change's landing
      record, so a rerun reads them back; or compute them at `shipped` against the same snapshot.
    - Tests in `tests/test_landing*.py`.

    ## Constraints

    - `landing.py` is `[review] sensitive`.
    - The count is computed against the newest review round's snapshot, as today.

    ## Open questions

    - Should it wait for 268 (`landing.py`'s lock retry), so the two edits don't conflict?
    ?? .sdlc/work/277-landing-rerun-keeps-changed-since/
    3a0763a File 2026-12-04-59, 2026-12-04-60
    485df65 Close 268-train-retries-index-lock
    15be73a A landing train waits out git's lock instead of calling it a refusal

### Call 2

Command:
    grep -n "_unreviewed_at_test\|unreviewed" plugins/factory/scripts/*.py | head -50; ls tests | grep -i land
Exit: 0
Output:
    plugins/factory/scripts/landing.py:1272:    `unreviewed=<n|unknown>` when anything is. No `Sdlc-Findings`: the factory's rounds stood in
    plugins/factory/scripts/landing.py:1295:    if unreviewed is None:
    plugins/factory/scripts/landing.py:1297:        landed += " unreviewed=unknown"
    plugins/factory/scripts/landing.py:1298:    elif unreviewed:
    plugins/factory/scripts/landing.py:1299:        paragraphs.append(f"Changed since its last review: {', '.join(unreviewed)}")
    plugins/factory/scripts/landing.py:1300:        landed += f" unreviewed={len(unreviewed)}"
    plugins/factory/scripts/landing.py:1425:    `unreviewed`). The gate's rule is the script's, never only the skill's: a change only a
    plugins/factory/scripts/landing.py:1428:    out: dict = {"refusal": None, "before": [], "pre": None, "unreviewed": (), "impact": None}
    plugins/factory/scripts/landing.py:1452:    out["unreviewed"] = unreviewed = _unreviewed_at_test(root, folder, cfg)
    plugins/factory/scripts/landing.py:1453:    signals, excluded = land_signals(folder, root, decision, cfg, pre, unreviewed=unreviewed)
    plugins/factory/scripts/landing.py:1486:    meta, impact, pre, unreviewed = (ready_[k] for k in ("meta", "impact", "pre", "unreviewed"))
    plugins/factory/scripts/landing.py:1533:        if why := _land_commit(root, folder, by, nits, unreviewed):
    plugins/factory/scripts/landing.py:1553:        if why := _land_commit(root, folder, by, nits, unreviewed):
    plugins/factory/scripts/landing.py:1568:    counts as a tracked edit the landing's yes was shown (`land_unreviewed()`). With such files and
    plugins/factory/scripts/landing.py:1597:    root: Path, folder: Path, by: str, nits: list[str], unreviewed: list[str] | None
    plugins/factory/scripts/landing.py:1603:    message = land_message(root, folder, by, refs, nits, unreviewed)
    plugins/factory/scripts/factory.py:3761:    an answer the person gave, so no build reaches the approver unreviewed.
    plugins/factory/scripts/autopilot.py:67:                "unreviewed": 2, "issue": 2}  # fmt: skip
    test_land.py
    test_register_lands.py

### Call 3

Command:
    sed -n 600,690p plugins/factory/scripts/landing.py && sed -n 880,910p plugins/factory/scripts/landing.py && sed -n 1240,1320p plugins/factory/scripts/landing.py && sed -n 1410,1640p plugins/factory/scripts/landing.py
Exit: 0
Output:
        if f"\n{factory.LANDED}: " in "\n" + (factory._git(root, "log", "-1", "--format=%B") or ""):
            return False
        rel = (folder / "intent.md").relative_to(root).as_posix()
        return (
            factory.frontmatter(factory._git(root, "show", f"HEAD:{rel}") or "").get("stage")
            != "shipped"
        )


    def _status_entries(root: Path) -> list[tuple[str, str]] | None:
        """Each entry `git status --porcelain -z --untracked-files=all` prints for `root`, as its
        two-letter `XY` code and its path, read as git printed it: never through `_git()`, whose strip
        takes the first entry's leading space (` M path`) and so a character of its path. A rename's
        old path is skipped. None when git fails."""
        try:
            done = subprocess.run(
                ["git", "-C", str(root), "status", "--porcelain", "-z", "--untracked-files=all"],
                capture_output=True, encoding="utf-8", check=True,
            )  # fmt: skip
        except (subprocess.CalledProcessError, FileNotFoundError):

### Call 4

Command:
    grep -n "def _tree_hashes\|def _changed_paths" -A30 plugins/factory/scripts/factory.py | head -80; grep -n "_unreviewed_at_test\|land_unreviewed\|unreviewed" tests/*.py | head -40
Exit: 0
Output:
    tests/test_metrics.py:1046:@pytest.mark.parametrize("unreviewed", [2, "unknown"])
    tests/test_metrics.py:1047:def test_a_landing_with_unreviewed_paths_carries_them_to_totals(unreviewed) -> None:
    tests/test_metrics.py:1048:    """104 R15: `unreviewed=` on a landed change's `Sdlc-Landed` is carried to `Sdlc-Totals`,
    tests/test_metrics.py:1050:    tip = metrics.parse_trailers(f"Sdlc-Landed: by=person unreviewed={unreviewed}")
    tests/test_metrics.py:1052:    metrics.landed_unreviewed(s, tip)
    tests/test_metrics.py:1054:    assert back["totals"]["unreviewed"] == unreviewed and back["totals"]["auto"] == 0
    tests/test_metrics.py:1056:    metrics.landed_unreviewed(bare, metrics.parse_trailers("Sdlc-Landed: by=auto"))
    tests/test_metrics.py:1057:    assert "unreviewed" not in bare["totals"], "a landing with nothing unreviewed"
    tests/test_metrics.py:1059:    metrics.landed_unreviewed(unlanded, None)
    tests/test_metrics.py:1060:    assert "unreviewed" not in unlanded["totals"], "never on a change no landing made"
    tests/test_metrics.py:1062:    metrics.landed_unreviewed(odd, metrics.parse_trailers("Sdlc-Landed: by=person unreviewed=x"))
    tests/test_metrics.py:1063:    assert "unreviewed" not in odd["totals"], "an unreadable value is left out"
    tests/test_retro.py:3518:             own=("Sdlc-Landed: by=person unreviewed=0",))  # fmt: skip
    tests/test_retro.py:4238:    for key in ("gates", "red_gate", "landing", "depth", "unreviewed"):
    tests/test_retro.py:4350:def test_pipeline_unreviewed_landings(tmp_path: Path) -> None:
    tests/test_retro.py:4351:    """175 R8: the landings `Sdlc-Landed` says left paths no review read, by its `unreviewed=`:
    tests/test_retro.py:4354:    for i, landed in enumerate(("by=auto unreviewed=3", "by=person unreviewed=unknown",
    tests/test_retro.py:4355:                                "by=auto unreviewed=0", "by=person"), 1):  # fmt: skip
    tests/test_retro.py:4358:    out = _pipeline(root)["unreviewed"]
    tests/test_retro.py:4362:    assert out["missing_because"] == {"unreviewed not recorded": 1}

### Call 5

Command:
    grep -n "commit_failed\|commit fail\|failed commit\|rerun" tests/test_land.py | head -30; sed -n 3020,3080p tests/test_land.py
Exit: 0
Output:
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
        assert code == 1 and said in out["refusals"][0], out
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        body = _git(tree, "log", "-1", "--format=%B")
        assert "Changed since its last review: README.md, added.txt\n" in body, body
        # 246: the file added by hand, staged, is committed, as its body says.
        assert "added.txt" in _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()
        assert metrics.parse_trailers(body)["landed"] == {"by": "person", "unreviewed": 2}

        factory.snapshot_path(folder, 1).unlink()
        assert factory.landing.land_unreviewed(tree, folder, cfg) is None
        message = factory.landing.land_message(tree, folder, "person", False, unreviewed=None)
        assert message.rstrip().endswith("Sdlc-Landed: by=person unreviewed=unknown"), message
        assert "No snapshot of its last review." in message
        signals = factory.landing.land_signals(folder, tree, "READY", cfg, unreviewed=None)[0]
        assert "no snapshot of its last review" in signals


    # ---------------------------------------------------------------- a fix asked at landing (104)

### Call 6

Command:
    sed -n 1030,1100p tests/test_land.py
Exit: 0
Output:
        assert code == 1 and "hook says no" in out["refusals"][0], out
        assert _git(tree, "rev-parse", "HEAD") == before
        assert "stage: shipped" in intent.read_text(encoding="utf-8"), "ship ran before the commit"
        _hook(root, None)
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"], out["retired_nits"]) == (0, "committed", ["2026-11-17-11"]), out
        assert _git(tree, "rev-parse", "HEAD~1") == before, "one new commit"
        message = _git(tree, "log", "-1", "--format=%B")
        assert message.splitlines()[-1] == "Sdlc-Landed: by=person", message
        assert f"Retired nits:\n- 2026-11-17-11: taken in by {tree.name}" in message, message
        assert _git(tree, "status", "--porcelain") == "", "nothing left uncommitted"
        shipped = _git(tree, "show", f"HEAD:{intent.relative_to(tree).as_posix()}")
        assert "stage: shipped" in shipped
        assert _git(tree, "show", "HEAD:.sdlc/work/inbox.md") == REGISTER.rstrip("\n"), "134 R1"
        held = _git(tree, "show", f"HEAD:.sdlc/work/{tree.name}/entries.md")
        assert f"Retire 2026-11-17-11: taken in by {tree.name}" in held


    def test_a_landing_that_met_gits_lock_names_it_and_isnt_ejected(
        tmp_path, capsys, monkeypatch

### Call 7

Command:
    uv run --group dev pytest tests/test_land.py::test_a_landing_rerun_after_a_failed_commit_keeps_what_no_review_read -q 2>&1 | tail -15
Exit: 0
Output:
            (tree / "README.md").write_text("edited's one, by hand\ntwo\nthree\n", encoding="utf-8")
            _hook(root, "hook says no")
            code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
            assert code == 1 and "hook says no" in out["refusals"][0], out
            assert "stage: shipped" in (folder / "intent.md").read_text(encoding="utf-8")
            code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
            said = "changed since its last review: README.md"
    >       assert said in batch["batch"][0]["signals"], batch
    E       AssertionError: {'batch': [{'change': '001-edited', 'worktree': '<tmp>/pytest-of-ja...trees/001-edited', 'decision': 'READY', 'impact': 'minor', ...}], 'excluded': [], 'over_limit':
    E       assert 'changed since its last review: README.md' in []

    tests/test_land.py:3097: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_landing_rerun_after_a_failed_commit_keeps_what_no_review_read
    1 failed in 5.67s

### Call 8

Command:
    uv run --group dev pytest tests/test_land.py::test_a_landing_rerun_after_a_failed_commit_keeps_what_no_review_read -q 2>&1 | tail -15
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 2.95s

### Call 9

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_autopilot.py tests/test_register_lands.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 62%]
    ........................................................................ [ 93%]
    ...............                                                          [100%]
    231 passed in 96.39s (0:01:36)

### Call 10

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted

## Run 2

Session: 878e0e92-d988-4eb5-a172-2e73a5184a83
Task: mend

### Call 1

Command:
    uv run --group dev pytest tests/test_land.py::test_a_landing_rerun_after_a_failed_commit_keeps_what_no_review_read -q
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 8.04s

### Call 2

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_autopilot.py tests/test_register_lands.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 31%]
    ........................................................................ [ 62%]
    ........................................................................ [ 93%]
    ...............                                                          [100%]
    231 passed in 158.55s (0:02:38)

