# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7101f339-f962-4d4e-a712-247b59811985
Task: review

### Call 1

Command:
    git status --short | head; ls .sdlc/work/814-one-reading-of-who-made-each-edit; cat .sdlc/work/814-one-reading-of-who-made-each-edit/build/round-*.gate.md | tail -30; grep -n "round_owners" plugins/factory/scripts/landing.py
Exit: 0
Output:
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 527.9s, ended 2027-01-01T06:08:31Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    1303:    `round_owners()` reading, when it has one (`put_back_owners()`)."""
    1306:    owners = owners or (factory.round_edits.round_owners(root, folder) if rounds else None)
    3549:        if (owners := factory.round_edits.round_owners(root, folder)) is None:
    3604:        if (owners := factory.round_edits.round_owners(root, folder)) is None:
    3665:    `round_owners()` reading, puts in `owned` or `after`, made by a done patch round (814 R8). Any
    3820:    that changed after it ended (`round_owners()`'s `after`; `owners` that reading, when the
    3824:    after = (owners or factory.round_edits.round_owners(root, folder) or {"after": {}})["after"]
    3841:    worded by `unmade_said()` (789), or None; `owners` the caller's `round_owners()`."""
    3931:    `owners`, the caller's one `round_owners()` reading (789, None when it won't read), kept to the
    3960:    `_patch_item()` reads it from `owners`, the caller's one `round_owners()` reading (814 R8): for
    3996:    480); here every round's paths come from one `round_owners()` reading made before anything is
    4002:    if (owners := factory.round_edits.round_owners(root, folder)) is None:

### Call 2

Command:
    sed -n 3535,3565p plugins/factory/scripts/landing.py; sed -n 3596,3620p plugins/factory/scripts/landing.py; grep -n "def test_a_round_tree_git_cant_read_is_never_clean" -A60 tests/test_land_base.py | head -110
Exit: 0
Stages: 0 0
Output:
    2733-    not: an edit after a round to a file it never changed (R3), one to a path it changed (R4),
    2734-    or a stopped round's edit a later round took in (R6)."""
    2735-    _open_round(tree, 1)
    2736-    if case == "taken":
    2737-        (tree / "kept.txt").write_text("half-made\n", encoding="utf-8", newline="\n")
    2738-        _end_round(tree, 1, "stop")
    2739-        _open_round(tree, 2)
    2740-        (tree / "patched.txt").write_text("said more\n", encoding="utf-8", newline="\n")
    2741-        _end_round(tree, 2)
    2742-        return
    2743-    (tree / "patched.txt").write_text("said more\n", encoding="utf-8", newline="\n")
    2744-    _end_round(tree, 1)
    2745-    path = "kept.txt" if case == "unmade" else "patched.txt"
    2746-    (tree / path).write_text("by hand, after\n", encoding="utf-8", newline="\n")
    2747-
    2748-
    2749-@needs_uv
    2750-@pytest.mark.parametrize("case", ["unmade", "after", "taken"])
    2751-def test_no_batch_clears_itself_over_an_edit_its_rounds_dont_own(tmp_path, capsys, case) -> None:
    2752-    """789 R9: each signal R3, R4 and R6 add is `unreviewed`: the batch, clear with the round's

### Call 3

Command:
    uv run --group dev pytest tests/test_land_base.py -q -k "round_tree_git_cant_read" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    ....                                                                     [100%]
    4 passed, 131 deselected in 3.50s

### Call 4

Command:
    grep -n "^## " .sdlc/work/814-*/checks.md; grep -n "ROUNDS_UNREAD =" -A3 plugins/factory/scripts/landing.py
Exit: 0
Output:
    13:## The module is reviewed in depth and named
    23:## Retired readers
    3802:ROUNDS_UNREAD = "git couldn't read its worktree's status or a patch round's records"
    3803-# What names an edit on a put-back change that none of its patch rounds made (780).
    3804-UNMADE_SAID = "uncommitted outside its folder, made by none of its patch rounds"
    3805-# What names a path a done patch round changed that changed again after it ended (789 R4).

### Call 5

Command:
    sed -n 1,40p .sdlc/work/814-*/checks.md
Exit: 0
Output:
    Only a revert of the config line or the Layout row could fail it: the README's *Mechanism* naming
    the module is already held by `test_the_docs_name_every_factory_module`.

    ```sh
    grep -qF '"plugins/factory/scripts/round_edits.py",' .sdlc/config.toml
    grep -qF '`plugins/factory/scripts/round_edits.py`' docs/CONTRIBUTING.md
    ```

    ## Retired readers

    Only a revert that brought a retired reader back, or left a moved one in `landing.py`, could fail
    it.

    ```sh
    grep -rcE 'def (_patch_strays|_patch_wrote|patch_snapshot)\(' plugins/factory/scripts/ | grep -v ':0$' | grep -c . | grep -qx 0
    grep -rcE '^PATCH_STRAYS\b' plugins/factory/scripts/ | grep -v ':0$' | grep -c . | grep -qx 0
    grep -cE '^def (round_owners|unmade_edits|put_back_owners)\(' plugins/factory/scripts/landing.py | grep -qx 0
    grep -cE '^def (round_owners|unmade_edits|put_back_owners)\(' plugins/factory/scripts/round_edits.py | grep -qx 3
    ```

### Call 6

Command:
    grep -n 'round_edits.py' .sdlc/config.toml docs/CONTRIBUTING.md | head -4; grep -nE '^def (round_owners|unmade_edits|put_back_owners)\(' plugins/factory/scripts/landing.py plugins/factory/scripts/round_edits.py; grep -rnE 'def (_patch_strays|_patch_wrote|patch_snapshot)\(|^PATCH_STRAYS\b' plugins/factory/scripts/ | head
Exit: 0
Stages: 1 0
Output:
    .sdlc/config.toml:87:  "plugins/factory/scripts/round_edits.py",
    docs/CONTRIBUTING.md:598:| `plugins/factory/scripts/round_edits.py` | the one reading of which patch round made each edit, which the landing, the train and the patch round all ask; it only reads, loaded and bound as `landing.py` is and list
    plugins/factory/scripts/round_edits.py:157:def round_owners(root: Path, folder: Path) -> dict | None:
    plugins/factory/scripts/round_edits.py:214:def put_back_owners(root: Path, folder: Path) -> dict | None:
    plugins/factory/scripts/round_edits.py:222:def unmade_edits(root: Path, folder: Path, owners: dict | None = None) -> list[str] | None:

