# Evidence: reviews/round-4/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 560ee10e-120f-42c8-849f-451d9eb37a49
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/307-retro-figure-gaps; ls .sdlc/work/307-retro-figure-gaps .sdlc/work/307-retro-figure-gaps/build .sdlc/work/307-retro-figure-gaps/reviews/*; git log --oneline -8; git status --short
Exit: 0
Output:
    de576a95 The landing reads a wrapped recovery line, vouches the records it trusts, and closes five small gaps
    4e8fa754 Close 306-status-seed-groups
    3ea01c94 Status names build only for a seed no draft holds, and a theme's group takes its bugs and nits
    e9ff2b25 Close 299-module-tidy-up
    01bdb9bd The factory's modules are all under the Windows rules and the heat indicator, and the park's copies read their source
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/factory_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M scripts/sdlc.py
     M skills/spec/SKILL.md
     M tests/test_archive.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_sdlc.py
     M tests/test_skills.py
     M tests/test_surface.py
    ?? .sdlc/work/307-retro-figure-gaps/

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/307-retro-figure-gaps; cat .sdlc/work/307-retro-figure-gaps/build/round-4.files; cat .sdlc/work/307-retro-figure-gaps/decisions.md; ls .sdlc/work/307-retro-figure-gaps/runs; grep -n "def with_hand_spec" -A25 scripts/*.py; git diff tests/test_archive.py
Exit: 0
Output:
    +
    +
    +@pytest.mark.parametrize("hashed", [None, "f" * 40])
    +def test_a_hand_spec_without_its_approved_text_has_no_drift(
    +    tmp_path, gh, capsys, monkeypatch, hashed
    +) -> None:
    +    """307 R9: no `spec_hash:`, or one whose blob the object store no longer holds, writes the
    +    hand line alone, never a drift of 0, and close still lands."""
    +    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    +    root = _repo(tmp_path)
    +    _tier2_shipped(root, HAND_FILES, spec_hash=hashed)
    +    code, out = _close(root, capsys, "001")
    +    assert code == 0, out
    +    assert _spec_line(root) == "Sdlc-Spec: requirements=2 model=hand"
    +    assert "spec=failed" not in _git(root, "log", "-1", "--format=%B", "main")
    +
    +
     def test_a_spec_line_that_fails_never_stops_close(tmp_path, gh, capsys, monkeypatch) -> None:
         """240 R5: a raise costs the line alone, and the coverage says `spec=failed`."""
         monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))

### Call 3

Command:
    uv run --group dev pytest -q tests/test_archive.py::test_a_spec_writers_drift_ignores_a_hand_mark tests/test_archive.py::test_a_hand_spec_with_a_recorded_hash_gets_drift tests/test_archive.py::test_a_hand_spec_the_factory_built_gets_drift tests/test_archive.py::test_a_hand_spec_without_its_approved_text_has_no_drift tests/test_archive.py::test_close_writes_the_spec_line
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .......                                                                  [100%]
    7 passed in 21.78s

### Call 4

Command:
    diff .sdlc/work/307-retro-figure-gaps/build/round-3.files .sdlc/work/307-retro-figure-gaps/build/round-4.files
Exit: 0
Output:
    9c9
    < 90d1ed0deeea8c44558cd3c33f1ce922acc4b9e37c1489b0ff2df6f650f40a9e  tests/test_archive.py
    ---
    > 3201cddd833c890483b8026a8ddcfd26f252ce3bf14fe34f6cc89e444eff919d  tests/test_archive.py

### Call 5

Command:
    S=$(mktemp -d) && mkdir "$S/copy" && cp -R scripts tests templates defaults guide .claude-plugin pyproject.toml uv.lock "$S/copy/" && python3 -c "import pathlib,sys; p=pathlib.Path(sys.argv[1]); t=p.read_text(); g='    if counts and counts.get(\"writer\"):\n        return counts\n'; assert t.count(g)==1; p.write_text(t.replace(g,''))" "$S/copy/scripts/sdlc.py" && cd "$S/copy" && uv run --group dev pytest -q -p no:cacheprovider tests/test_archive.py::test_a_spec_writers_drift_ignores_a_hand_mark
Exit: 1
Output:
            _tier2_shipped(root, files, approved=marked)
            code, out = _close(root, capsys, "001")
            assert code == 0, out
    >       assert _spec_line(root) == (
                "Sdlc-Spec: requirements=2 model=model-s revisions=0 drift=2 drift_reqs=1 drift_ids=R2 "
                "untestable=0 escalations=0 escalations_cited=0 restarts=0 restarts_cited=0"
            )
    E       AssertionError: assert 'Sdlc-Spec: r...tarts_cited=0' == 'Sdlc-Spec: r...tarts_cited=0'
    E
    E         Skipping 74 identical leading characters in diff, use -v to show
    E         Skipping 66 identical trailing characters in diff, use -v to show
    E         - rift_ids=R2 untestab
    E         ?           ^
    E         + rift_ids=R1 untestab
    E         ?           ^

    tests/test_archive.py:2974: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_archive.py::test_a_spec_writers_drift_ignores_a_hand_mark
    1 failed in 1.72s

