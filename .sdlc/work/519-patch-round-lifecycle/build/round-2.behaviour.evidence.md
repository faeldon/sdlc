# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3e1ac710-7392-4cdb-9390-1ef60edb3aca
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/519-patch-round-lifecycle; ls .sdlc/work/519-patch-round-lifecycle .sdlc/work/519-patch-round-lifecycle/build .sdlc/work/519-patch-round-lifecycle/reviews/*; git log --oneline main..HEAD; git status --short
Exit: 0
Output:
    docs.md
    security.md
    test.md
    ui.md
    ux.md
    verified.md
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/skills/land/SKILL.md
     M scripts/board.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_land.py
     M tests/test_patch_round.py
    ?? .sdlc/work/519-patch-round-lifecycle/
    ?? tests/test_patch_lifecycle.py

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/519-patch-round-lifecycle; git diff main -- plugins/factory/scripts/landing.py; grep -n "_unlanded\|def _patch_item\|patch_unreviewed\|def _amend_patch" -n plugins/factory/scripts/*.py
Exit: 0
Output:
    +        there = sorted(set(ask["untracked"]) & set(untracked_outside(entries, root, folder)))
    +        if strays := sorted(set(there) - _base_ignored(root, there)):
                 return ("untracked outside the change's folder, there before patch round "
                         f"{k} opened: {', '.join(strays)}")  # fmt: skip
             message = factory._git(root, "log", "-1", "--format=%B") or ""
    plugins/factory/scripts/factory.py:5185:    """`_tree_hashes()` less every path that can never land (`landing._unlanded()`, 415), a
    plugins/factory/scripts/factory.py:5190:    never = landing._unlanded(root, base, list(hashes))
    plugins/factory/scripts/factory.py:5198:    land (`landing._unlanded()`, 415), a gate's output the base ignores. A file in the change's
    plugins/factory/scripts/landing.py:1130:def patch_unreviewed(root: Path, folder: Path) -> list[str] | None:
    plugins/factory/scripts/landing.py:1154:    (`_changed_paths()`), nor does a path that can never land (`_unlanded()`, 415), a gate's
    plugins/factory/scripts/landing.py:1167:    never = _unlanded(root, base, differ)
    plugins/factory/scripts/landing.py:1171:def _unlanded(root: Path, base: str, paths: list[str]) -> set[str]:
    plugins/factory/scripts/landing.py:2378:    (`patch_unreviewed()`, 519), never the snapshot, which a rebase may have left behind."""
    plugins/factory/scripts/landing.py:2384:    return patch_unreviewed(root, folder)
    plugins/factory/scripts/landing.py:3013:def _patch_item(root: Path, folder: Path, k: int, ask: dict | None) -> tuple[dict, str | None]:
    plugins/factory/scripts/landing.py:3022:    (`patch_unreviewed()`) take. Or why it can't."""
    plugins/factory/scripts/landing.py:3069:def _amend_patch(root: Path, folder: Path) -> str | None:
    plugins/factory/scripts/patch_round.py:182:def _unlanded_shipped(root: Path, folder: Path) -> bool:
    plugins/factory/scripts/patch_round.py:199:    at `stage: shipped` for a change a train put back (`_unlanded_shipped()`). `words_required`
    plugins/factory/scripts/patch_round.py:203:        if not _unlanded_shipped(root, folder):

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/519-patch-round-lifecycle; grep -n "def _base_ignored" -A32 plugins/factory/scripts/landing.py; grep -n "def test_a_put_back\|def test_a_first_landing_names\|def test_a_patch_amends_in_a_tracked\|def test_a_stopped_rounds_changes\|def test_a_running_patch\|def test_.*running.*patch" tests/test_land.py tests/test_patch_round.py; ls /tmp/bc519*/ 2>/dev/null
Exit: 0
Output:
    3453-            for rel in rules:
    3454-                code, text = factory._git_call(root, ("show", f"{ref}:{rel}"), "text")
    3455-                if code:
    3456-                    return set()
    3457-                (where / rel).parent.mkdir(parents=True, exist_ok=True)
    3458-                (where / rel).write_text(text, encoding="utf-8", newline="\n")
    3459-            # The repository's own git dir, read and never written, with the scratch directory as
    3460-            # its working tree: its ignore files are the base's alone, and `--no-index` reads no
    3461-            # index. Its `info/exclude` and `core.excludesFile` already hide what they match from
    3462-            # `git status`, so nothing they add is ever asked about.
    3463-            done = _git_run(
    tests/test_land.py:2101:def test_a_first_landing_names_no_patched_path_the_base_ignores(
    tests/test_land.py:5167:def test_a_put_back_returns_a_moved_change_to_before_its_move(tmp_path, capsys) -> None:
    tests/test_land.py:5523:def test_a_put_back_changes_unreviewed_patch_is_a_signal(tmp_path, capsys) -> None:
    tests/test_land.py:5587:def test_a_patch_amends_in_a_tracked_file_the_base_ignores(tmp_path, capsys) -> None:
    tests/test_land.py:6690:def test_a_running_patch_round_is_a_wait_at_the_landing(tmp_path, capsys, monkeypatch) -> None:
    tests/test_patch_round.py:476:def test_a_stopped_rounds_changes_outlive_the_round_sent_to_build_them(
    again
    e2e.py
    repo

### Call 4

Command:
    ls -ld /tmp/bc519*; cat /tmp/bc519*/e2e.py; cd <path-to-clone>/.claude/worktrees/519-patch-round-lifecycle; sed -n 3463,3485p plugins/factory/scripts/landing.py; sed -n 5523,5640p tests/test_land.py; sed -n 2095,2135p tests/test_land.py; echo "cpus=$SDLC_CPUS"
Exit: 0
Output:
    @needs_uv
    def test_a_patched_landing_whose_commit_failed_keeps_its_paragraph_on_rerun(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """480 R4: a patched change's landing whose commit git refuses leaves HEAD where it was; the
        rerun, the refusal gone, makes one commit whose message holds the `Patched (patch-1):`
        paragraph once, and the `.amended` record keeps its text and its one ledger line."""
        root = _repo(tmp_path)
        tree = _patched_at_test(root, capsys, monkeypatch, "patched")
        folder = _folder(tree)
        amended = factory.patch_path(folder, 1, "amended")
        before = _git(tree, "rev-parse", "HEAD")
        _hook(root, "hook says no")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert code == 1 and "hook says no" in out["refusals"][0], out
        assert _git(tree, "rev-parse", "HEAD") == before
        text = amended.read_text(encoding="utf-8")
    cpus=1

### Call 5

Command:
    mkdir /tmp/bc519.ul3XOH/round2
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    uv run --group dev python /tmp/bc519.ul3XOH/e2e.py /tmp/bc519.ul3XOH/round2
Exit: 0
Output:
    ■ Designing: 0
    ■ Building: 0
    ■ Ready: 0
    ■ Landing: 1
        001  patching                     → the factory is patching it, in patch round 3: wait for it, or /sdlc-factory:build 001 if its session ended
    ■ Problems: 0
    ■ Needs you: 0
    ===== put back, round 3 done unreviewed
    --- factory.py land-check -> exit 0
    clear False excluded []
    001-patching ['changed since its last review: patched.txt'] ['unreviewed']
    --- sdlc.py status -> exit 0
    ■ Planned: 0
    ■ Designing: 0
    ■ Building: 0
    ■ Ready: 0
    ■ Landing: 1
        001  patching                     → /sdlc-factory:land 001
    ■ Problems: 0
    ■ Needs you: 0

### Call 7

Command:
    uv run --group dev pytest -q tests/test_patch_lifecycle.py tests/test_patch_round.py
Exit: 0
Output:
    ............................                                             [100%]
    28 passed in 32.76s

### Call 8

Command:
    uv run --group dev pytest -q tests/test_land.py -k "kept or patch or unbuilt or unreviewed or put_back"
Exit: 0
Output:
    ................                                                         [100%]
    16 passed, 299 deselected in 13.83s

