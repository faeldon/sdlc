# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0b9940a0-da9f-4552-9bee-1c2383ba43bb
Task: review

### Call 1

Command:
    git diff 66b679bc --stat | tail -5; grep -n "_add_section\|def _restore_release" scripts/sdlc.py | head; cat .sdlc/work/799-*/build/round-2.gate.md | head -20
Exit: 0
Stages: 0 0
Output:
    11597:def _add_section(rel: _Release, rel_path: str, mine: list[dict]) -> str | None:
    11627:def _restore_release(rel: _Release, built: bool = False) -> None:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 9f542cf49b75d1847499254e11e7992477bde94d
    Changed: 090735dbdfefed843f5e1a9b26460edf8f7f6d00759d5d573f0c463e02e7a2b7
    Build: 70b40c430c893625
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 342.5s, ended 2027-01-01T00:43:31Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    git diff 66b679bc -- tests/test_release_units.py | head -120
Exit: 0
Stages: 0 0
Output:
    +
    +
    +@pytest.mark.portable
    +def test_a_changelog_that_is_a_folder_is_refused(tmp_path: Path, capsys) -> None:
    +    """799: `changelog = "{name}"` names each unit's own folder: the release is refused saying
    +    so, and the folder and every file are left as they were."""
    +    config = UNITS.replace('changelog = "CHANGELOG.md"', 'changelog = "{name}"')
    +    root = _repo(tmp_path, config=config)
    +    _close(root, "002-both", ["reader/a.txt", "writer/a.txt"], "minor")
    +    head = _git(root, "rev-parse", "HEAD")
    +    code, out = _run(capsys, sdlc.cmd_release, root)
    +    assert code == 1, out
    +    said = out["refusals"]
    +    assert any(r.startswith("changelog failed: reader is a folder") for r in said), said
    +    assert _git(root, "status", "--porcelain") == ""
    +    assert _git(root, "rev-parse", "HEAD") == head
    +    assert (root / "reader" / "pkg.json").is_file()
    +
    +
     # ---------------------------------------------------------------- R11: publish

### Call 3

Command:
    uv run --group dev pytest tests/test_release_units.py -q -k "folder or written or own_changelog" -p no:xdist 2>&1 | tail -5; cat .sdlc/work/799-*/checks.md
Exit: 1
Output:
    ...                                                                      [100%]
    3 passed, 34 deselected in 0.82s
    (eval):1: no matches found: .sdlc/work/799-*/checks.md

### Call 4

Command:
    ls .sdlc/work/ | head; ls .sdlc/work/799-unit-changelogs-and-newer-register-reading
Exit: 0
Output:
    799-unit-changelogs-and-newer-register-reading
    build
    intent.md
    reviews
    runs

