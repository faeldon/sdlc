# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 136a3d65-b94d-48ac-a338-5e3c01cef1b4
Task: train-resolve

### Call 1

Command:
    grep -n -E '^(<<<<<<<|=======|>>>>>>>)' tests/test_stage_lifecycle.py
Exit: 0
Output:
    822:<<<<<<< HEAD
    825:=======
    828:>>>>>>> c06f9782 (A landing finishes every close it started, and the issue says the change landed)

### Call 2

Command:
    git show b2119bde -- tests/test_stage_lifecycle.py | grep -n -E 'unmade_edits|put_back'; git show e0e9086b -- tests/test_stage_lifecycle.py | grep -n -E 'unmade_edits|put_back'; grep -rn 'unmade_edits\|_landed_put_back' plugins scripts 2>/dev/null | head
Exit: 0
Stages: 0 0
Output:
    32:-        "board.state factory._commit_failed landing.unmade_edits run_records.landed_tip "
    33:+        "board.state factory._commit_failed landing._landed_put_back run_records.landed_tip "
    31:-        "board.state factory._commit_failed landing.unmade_edits run_records.landed_tip "
    33:+        "board.state closing._close_here factory._commit_failed landing.unmade_edits "
    plugins/factory/scripts/patch_round.py:479:    (780, 789 R4): `unmade`, each path (`landing.unmade_edits()`), and `unmade_said`, the
    plugins/factory/scripts/patch_round.py:484:    if not (unmade := factory.landing.unmade_edits(root, folder, owners)):
    plugins/factory/scripts/landing.py:2018:    unmade = unmade_edits(worktree, folder, owners)
    plugins/factory/scripts/landing.py:3958:def _landed_put_back(root: Path, folder: Path) -> bool:
    plugins/factory/scripts/landing.py:3969:    """`round_owners()` for a change put back (`_landed_put_back()`), read once by a caller that
    plugins/factory/scripts/landing.py:3970:    hands it to each of its readers (`unmade_edits()`, `unmade_said()`, `patch_unreviewed()`);
    plugins/factory/scripts/landing.py:3972:    return round_owners(root, folder) if _landed_put_back(root, folder) else None
    plugins/factory/scripts/landing.py:3975:def unmade_edits(root: Path, folder: Path, owners: dict | None = None) -> list[str] | None:
    plugins/factory/scripts/landing.py:3985:    if not _landed_put_back(root, folder):
    plugins/factory/scripts/landing.py:4000:    """The words naming `paths`, `unmade_edits()`'s, each ending `then`: a path a round changed

### Call 3

Command:
    uv run --quiet --group dev pytest -q tests/test_stage_lifecycle.py 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    ....................................................                     [100%]
    52 passed in 45.75s

