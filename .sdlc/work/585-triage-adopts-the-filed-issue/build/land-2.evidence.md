# Evidence: build/land-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cfe95ac9-c288-4651-bfb0-e57bc2cf7868
Task: train-resolve

### Call 1

Command:
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' tests/test_land.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 2

Command:
    git diff --stat | tail -5; git diff -- tests/test_land.py | head -80; grep -c '' tests/test_land.py
Exit: 0
Output:
     +        _git(root, "add", "-A")
     +        _git(root, "commit", "-q", "-m", "sensitive")
     +        tree = _light_ready(root, "first", skip)
     +        # The run's last reading, recorded as the loop records each (`runs/step.md`).
     +        head = _git(tree, "rev-parse", "--short", "HEAD")
     +        _run(capsys, factory.cmd_verdicts, tree, tree.name[:3], head, True)
     +        step = (tree / ".sdlc" / "work" / tree.name / factory.run_records.STEP).read_text()
     +        assert ("SKIPPED: behaviour:" in step) is skip, step
     +        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
     +        assert code == 0, batch
     +        [entry] = batch["batch"]
     +        clears[skip] = (batch["clear"], entry["signals"])
     +        said = "  Review: the builder skipped behaviour (only README prose changed)"
     +        assert (said in factory.landing.land_shown(batch["batch"])) is skip, tree.name
     +    assert clears[True] == clears[False] == (True, []), clears
    ++
    ++
    ++# ------------------------------------------------------- the filed issue (585)
    ++
    8620

### Call 3

Command:
    grep -n 'the filed issue (585)\|^<<<<<<<\|^>>>>>>>\|^=======$' tests/test_land.py; sed -n 8600,8620p tests/test_land.py; git show 7b17b449 -- tests/test_land.py | head -60
Exit: 0
Output:
    +    "closes", [{"closes": [], "filed": [12]}, {"closes": [], "filed_unread": "GitHub couldn't"}]
    +)
    +def test_a_filed_own_issue_is_an_issue_signal(tmp_path, closes) -> None:
    +    """585 R11: a change whose own issue someone filed, or whose register on issues can't be read
    +    to say, carries the `issue` signal, so it never lands `Sdlc-Landed: by=auto`; with neither,
    +    and no `closes:`, it doesn't."""
    +    root = _repo(tmp_path)
    +    tree = _ready(root, "keep-pins", "kept")
    +    folder = _folder(tree)
    +    cfg = factory.load_config(tree)[0]
    +    kinds: list[str] = []
    +    signals, _ = factory.landing.land_signals(
    +        folder, tree, "READY", cfg, pre={"closes": closes}, kinds=kinds
    +    )
    +    assert "issue" in kinds, signals
    +    kinds = []
    +    signals, _ = factory.landing.land_signals(
    +        folder, tree, "READY", cfg, pre={"closes": {"closes": []}}, kinds=kinds
    +    )
    +    assert "issue" not in kinds, signals

### Call 4

Command:
    sed -n 8588,8600p tests/test_land.py; uv run --quiet --group dev pytest -q tests/test_land.py -k "filed_own_issue or skipped_panel or shown_text_names" 2>&1 | tail -5
Exit: 0
Output:
            code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
            assert code == 0, batch
            [entry] = batch["batch"]
            clears[skip] = (batch["clear"], entry["signals"])
            said = "  Review: the builder skipped behaviour (only README prose changed)"
            assert (said in factory.landing.land_shown(batch["batch"])) is skip, tree.name
        assert clears[True] == clears[False] == (True, []), clears


    # ------------------------------------------------------- the filed issue (585)


    @pytest.mark.parametrize(
    ....                                                                     [100%]
    4 passed, 336 deselected in 2.30s

