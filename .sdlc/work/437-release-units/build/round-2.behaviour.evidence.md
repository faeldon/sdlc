# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2d5ad90b-610c-47e9-b1e9-accb82630f0f
Task: review

### Call 1

Command:
    cat .sdlc/work/437-release-units/build/round-2.gate.md | head -20; git status --short | head; grep -n "portable\|^def test\|git.push\|push" tests/test_release_units.py | head -80; sed -n 55,95p docs/REFERENCE.md
Exit: 75
Output:
    437-release-units: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 2

Command:
    grep -n "portable\|^def test\|git.push\|push" tests/test_release_units.py | head -80; sed -n 55,95p docs/REFERENCE.md
Exit: 0
Output:
    [retro]
    after_releases = 2                          # the default: releases before status says Retro due; 0 = only a major one
    evidence = ["./scripts/usage-summary.sh"]   # optional: what users did, printed for the product pass; only with a product doc
    indicators = ["./scripts/complexity.sh"]    # optional: measures only a language can tell, as JSON rows; a table in the report
    test_times = ["cat build/junit.xml"]        # optional: each prints a JUnit XML report on stdout, read for the pruning pass
    test_paths = ["checks/"]                    # optional: the paths that are tests, replacing the conventions; `dir/` prefixes or globs
    doc_paths = ["handbook/"]                   # optional: the paths that are docs, replacing the conventions

    [metrics]
    transcripts = true                          # the default: close reads this repo's transcripts, numbers only
    idle_minutes = 30                           # the default: a longer wait is the person away, not answering
    stop_allowance = 1                          # the default: stops beyond a change's approvals its person should expect

    [review]
    sensitive = [".github/workflows/", "scripts/release*"]  # optional: paths whose changes get ship's deep review
    irreversible = ["migrations/"]              # optional: paths a revert doesn't undo; ship's commit says how to recover

    [git]
    base = "master"                             # optional: the branch changes start from and land on; unset = detected
    attribution = false                         # unset until setup asks: false hides the agent's lines, true keeps them

### Call 3

Command:
    uv run --group dev pytest tests/test_release_units.py -q -k "pushes_the_base or makes_every_unit or release_one_unit or publish_pushes" -p no:cacheprovider 2>&1 | tail -8
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 25 deselected in 39.08s

### Call 4

Command:
    cat .sdlc/work/437-release-units/checks.md | head -60; sed -n 505,533p tests/test_release_units.py
Exit: 0
Output:
    @pytest.mark.parametrize("push", [True, False])
    def test_release_pushes_the_base_branch_then_each_tag(tmp_path: Path, capsys, push: bool) -> None:
        """R11: with `git.push` naming `release`, the release pushes the base branch and then each
        unit's new tag, through `closing._push()`; without it, nothing leaves the machine."""
        config = UNITS + ('\n[git]\npush = ["release"]\n' if push else "")
        root = _repo(tmp_path, config=config)
        remote = _remote(tmp_path, root)
        _close(root, "002-both", ["reader/a.txt", "writer/a.txt"], "patch")
        before = _git(remote, "rev-parse", "main"), _git(remote, "tag")
        code, out = _run(capsys, sdlc.cmd_release, root)
        assert code == 0, out["refusals"]
        if push:
            assert "push" in out["done"] and "push_failed" not in out
            assert _git(remote, "rev-parse", "main") == _git(root, "rev-parse", "main")
            assert _git(remote, "tag").split() == [
                "reader/v1.0.0", "reader/v1.0.1", "writer/v2.3.0", "writer/v2.3.1",
            ]  # fmt: skip
        else:
            assert "push" not in out["done"]
            assert (_git(remote, "rev-parse", "main"), _git(remote, "tag")) == before

