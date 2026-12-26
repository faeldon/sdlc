# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5530b6bb-52ee-45d3-a648-e65056eb0803
Task: train-resolve

### Call 1

Command:
    git diff --name-only --diff-filter=U; grep -n '^<<<<<<<\|^=======\|^>>>>>>>' plugins/factory/README.md plugins/factory/scripts/train.py
Exit: 0
Output:
    plugins/factory/README.md
    plugins/factory/scripts/train.py
    plugins/factory/README.md:196:<<<<<<< HEAD
    plugins/factory/README.md:200:=======
    plugins/factory/README.md:204:>>>>>>> 14af2d06 (A change the train leaves out at begin shows under Needs you)
    plugins/factory/scripts/train.py:597:<<<<<<< HEAD
    plugins/factory/scripts/train.py:599:=======
    plugins/factory/scripts/train.py:602:>>>>>>> 14af2d06 (A change the train leaves out at begin shows under Needs you)

### Call 2

Command:
    grep -n 'left_out\|to_resolve\|begin' tests/test_factory*.py | grep -i 'needs\|problems\|to_resolve' | head; 
Exit: 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    grep -rln '_record_left_out\|to_resolve' tests plugins | head; 
Exit: 0
Output:
    tests/test_land.py
    plugins/factory/scripts/train.py
    plugins/factory/skills/land/SKILL.md

### Call 4

Command:
    grep -n 'left_out\|to_resolve' tests/test_land.py | head -20; grep -n '^def test.*\(begin\|left_out\)' tests/test_land.py | head -20
Exit: 0
Output:
    2560:    left_out = "Nits taken in: 2026-11-17-11\n  - 2026-11-17-1 is left out"
    2561:    assert named(left_out) == ["2026-11-17-11"], "a sub-bullet naming an id retires nothing"
    5266:    assert code == 0 and out["state"] == "begun" and out["left_out"] == [], out
    5286:def _kept_to_resolve(root: Path, stale: Path, capsys, monkeypatch, by: str = "person") -> dict:
    5312:    and lists it under `to_resolve`, never `left_out`, a batch of it alone beginning. No agent
    5323:    assert out["brought_up"] == {} and out["left_out"] == [], out
    5324:    assert [o["change"] for o in out["to_resolve"]] == [stale.name], out
    5325:    reason = out["to_resolve"][0]["reason"]
    5358:    stacked = _kept_to_resolve(root, stale, capsys, monkeypatch, by="auto")
    5384:def test_a_begin_move_refused_otherwise_is_left_out(tmp_path, capsys, monkeypatch) -> None:
    5414:    assert code == 0 and out["to_resolve"] == [], out
    5415:    assert [o["change"] for o in out["left_out"]] == [stale.name], out
    5432:    assert code == 0 and [o["change"] for o in out["to_resolve"]] == [stale.name], out
    5439:    _kept_to_resolve(root, stale, capsys, monkeypatch)
    5453:def test_a_change_left_out_at_begin_records_its_stop(tmp_path, capsys, monkeypatch) -> None:
    5477:    assert code == 0 and [o["change"] for o in out["left_out"]] == [stale.name], out
    5384:def test_a_begin_move_refused_otherwise_is_left_out(tmp_path, capsys, monkeypatch) -> None:
    5453:def test_a_change_left_out_at_begin_records_its_stop(tmp_path, capsys, monkeypatch) -> None:
    5495:def test_a_begin_killed_after_a_move_leaves_its_undo(tmp_path, capsys, monkeypatch) -> None:

### Call 5

Command:
    uv run --group dev pytest -q tests/test_land.py -k "begin or kept_to_resolve or left_out or far_behind" -p no:cacheprovider -n 0 2>&1 | tail -8
Exit: 0
Output:
    ........                                                                 [100%]
    8 passed, 330 deselected in 10.49s

### Call 6

Command:
    uv run --group dev pytest -q tests/test_land.py -k "begin or kept_to_resolve or left_out or far_behind" -p no:cacheprovider -n 0; ! grep -n '^<<<<<<<\|^>>>>>>>' plugins/factory/README.md plugins/factory/scripts/train.py
Exit: 0
Output:
    ........                                                                 [100%]
    8 passed, 330 deselected in 11.05s

