# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4881f637-9079-4e45-9d93-c4533df19261
Task: build

### Call 1

Command:
    ls .sdlc/work/639-put-back-removes-inside-its-worktree && cat .sdlc/work/639-put-back-removes-inside-its-worktree/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Affected

    - **Area:** a landing train's put-back of a change (`train --eject`, `train --stop`, a marshal's or
      a gate's ejection).
    - **Files & components:** `plugins/factory/scripts/train.py` (`_clear()`, `_give_back()`), its
      tests.
    - **Downstream:** anyone whose landing train puts a change back.
    - **Contracts:** `train.py` is sensitive (`[review] sensitive`); a put-back's refusal leaves the
      change as it stood (634 R7); no git call names the base branch.

    ## Constraints

    - Never follow a symlink out of the worktree, and never remove a directory.
    - A put-back that refuses still leaves the edits where they were, as 634 does.

    ## Open questions
    ?? .sdlc/work/639-put-back-removes-inside-its-worktree/
    e2373f56 Retire 2026-12-27-28
    84e8a352 Retire 2026-12-27-27
    51ef2052 Close 634-put-back-keeps-a-stopped-rounds-edits

### Call 2

Command:
    grep -n "_clear\|_give_back\|unlink(missing_ok" plugins/factory/scripts/train.py | head -40
Exit: 0
Stages: 0 0
Output:
    473:            return None, _give_back(tree, edits, left, index, why) if left else why, None
    485:            return undo, _give_back(tree, edits, left, index, why) if left else why, None
    487:            return undo, _give_back(tree, edits, left, index, why), None
    522:    """The index's entries at `paths`, as `git ls-files -s` prints them, for `_give_back()`."""
    526:def _clear(tree: Path, kept: str, left: list[str]) -> str | None:
    544:        (tree / p).unlink(missing_ok=True)
    563:def _give_back(tree: Path, edits: str, left: list[str], index: list[str], why: str) -> str:
    580:            (tree / p).unlink(missing_ok=True)
    848:            path.unlink(missing_ok=True)
    1329:            cleared = factory.landing.checks_clearance(tree, folder, state["changes"][name])
    1658:            (tree / p).unlink(missing_ok=True)
    2553:            (folder / LAND_RESOLUTION).unlink(missing_ok=True)
    3499:# its checks (`checks_clearance()`): a `checks.md` changed since the yes that the read-only list and
    3649:        said, now = reading.get("checks") or {}, _clearance_now(main, reading)
    3704:def _clearance_now(main: Path, reading: dict) -> dict:
    3705:    """`checks_clearance()` for the change a reading names, from the train's state and its
    3711:    return factory.landing.checks_clearance(
    3879:        cancel.unlink(missing_ok=True)  # one no loop read: the loop it was for is gone
    3895:            cancel.unlink(missing_ok=True)
    4391:    factory.landing._train_cleared(root, folder)

### Call 3

Command:
    sed -n 1645,1665p plugins/factory/scripts/train.py; grep -rn "_clear\|_give_back\|put_back_from" plugins/factory/tests/*.py | head -30
Exit: 0
Stages: 1 0
Output:
        problems = []
        back = [p for p in paths if p in had]
        if back and factory._git_call(tree, [LITERAL, "checkout", ask["base"], "--", *back], "text")[0]:
            problems.append(f"git couldn't put {', '.join(back)} back")
        if untracked := [p for p in back if p in ask["untracked"]]:
            factory._git_call(tree, [LITERAL, "rm", "-q", "--cached", "--", *untracked], "text")
        added = [p for p in paths if p not in had]
        if added:
            unstage = [LITERAL, "rm", "-q", "-f", "--cached", "--ignore-unmatch", "--", *added]
            factory._git_call(tree, unstage, "text")
            for p in added:
                (tree / p).unlink(missing_ok=True)
        undo = [f"git checkout {held} -- {' '.join(shlex.quote(p) for p in sorted(kept))}"] * bool(kept)
        if gone := sorted(set(back) - kept):
            undo.append(f"rm -f -- {' '.join(shlex.quote(p) for p in gone)}")
        return {
            "change": folder.name,
            "round": k,
            "state": "aside",
    (eval):1: no matches found: plugins/factory/tests/*.py

### Call 4

Command:
    ls plugins/factory/; grep -rln "put_back_from" tests plugins | head
Exit: 0
Stages: 0 0
Output:
    agents
    hooks
    MACHINE.md
    NOTICE
    prompts
    README.md
    scripts
    skills
    tests/test_train.py
    plugins/factory/scripts/train.py

### Call 5

Command:
    grep -n "put_back_from\|^def test_.*put_back\|^def test_.*left\|^def test_.*give_back\|^def test_.*eject" tests/test_train.py | head -40
Exit: 0
Stages: 0 0
Output:
    4394:def test_checks_failing_as_stacked_pause_as_a_review_ejection(tmp_path, capsys, monkeypatch):
    4945:def test_a_put_back_change_takes_its_patch_into_its_landing_commit(
    5519:def test_a_red_land_rest_ejects_the_change(tmp_path, capsys) -> None:
    5575:def test_a_leak_under_the_tip_ejects_the_change_that_holds_it(tmp_path, capsys) -> None:
    5851:def test_a_remote_bisect_red_ejects_as_a_local_one(tmp_path, monkeypatch) -> None:
    5957:def test_a_bisect_red_next_to_a_green_ejects_the_change_at_fault(tmp_path, _commands) -> None:
    6096:def test_a_train_of_one_whose_commit_fails_the_check_is_ejected(
    7008:def test_kept_lines_alone_patch_and_other_stops_eject(tmp_path, capsys) -> None:
    7477:def test_a_put_back_keeps_the_train_s_patches(tmp_path, capsys) -> None:
    7531:def test_a_put_back_that_cannot_carry_them_refuses(tmp_path, capsys) -> None:
    7563:def test_a_put_back_reads_the_record_s_refusal(tmp_path, capsys, monkeypatch, ejecting) -> None:
    7616:def test_an_eject_carries_a_stopped_round_s_edits(tmp_path, capsys) -> None:
    7651:def test_an_eject_never_commits_a_renamed_path_s_deletion(tmp_path, capsys) -> None:
    7683:def test_a_put_back_carries_done_and_left_rounds_together(tmp_path, capsys) -> None:
    7719:def test_left_edits_that_cannot_apply_refuse_naming_them(tmp_path, capsys) -> None:
    7749:    """634 R7: the train state names the put-back's undo (`put_back_from`: the stacked commit, the
    7767:            seen.append(state["changes"][bb.name].get("put_back_from"))
    8298:def test_a_put_back_lands_the_rest_without_it(tmp_path, capsys, monkeypatch) -> None:
    9896:def test_a_cases_failure_after_begin_is_ejected_never_committed(
    9963:def test_begin_lists_no_check_for_a_change_kept_to_resolve_or_left_out(

### Call 6

Command:
    grep -rn "give them all back\|clear the edits" --include=*.py --include=*.md . | grep -v "^./.sdlc/work/639-put-back-removes-inside-its-worktree" | head; grep -n "^def _repo\|^def _git\b\|^def _git(\|^factory =\|^import\|^from" tests/test_train.py | head -20
Exit: 0
Output:
    11:from __future__ import annotations
    13:import contextlib
    14:import importlib.util
    15:import inspect
    16:import io
    17:import json
    18:import os
    19:import re
    20:import shlex
    21:import shutil
    22:import signal
    23:import subprocess
    24:import sys
    25:import threading
    26:import time
    27:from datetime import UTC, datetime
    28:from pathlib import Path
    30:import in_process
    31:import intents
    32:import pytest

### Call 7

Command:
    sed -n 33,80p tests/test_train.py; grep -n "^def _git\|^def _repo\|^needs_uv\|^def _git(" tests/test_train.py tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    @pytest.fixture(autouse=True)
    def _editor_fails(monkeypatch) -> None:
        """334: an editor that fails, so a rebase that lost its own `GIT_EDITOR=true` fails here
        rather than taking the shell's."""
        monkeypatch.setenv("GIT_EDITOR", "false")


    INBOX = ".sdlc/work/inbox.md"
    REGISTER = "# Inbox\n\n> The register.\n\n## [2026-10-01-1] [idea] Keep drafts\n\nThe first.\n"
    tests/test_train.py:83:def _git(root: Path, *args: str) -> str:
    tests/test_train.py:826:needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    tests/test_train.py:829:def _repo(tmp_path: Path, check: str | None = None) -> Path:
    tests/factory_helpers.py:61:def _git(root: Path, *args: str) -> str:
    tests/factory_helpers.py:277:def _report(root: Path, n: int, text: str) -> None:
    tests/factory_helpers.py:386:needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    tests/register_forms.py:17:def _git(root: Path, *args: str) -> str:
    tests/test_acceptance.py:71:def _git(root: Path, *args: str) -> str:
    tests/test_adoption.py:47:def _git(cwd: Path, *args: str) -> str:
    tests/test_archive.py:47:def _git(root: Path, *args: str, input: str | None = None) -> str:

### Call 8

Command:
    sed -n 83,95p tests/test_train.py; sed -n 826,850p tests/test_train.py
Exit: 0
Output:
        root = tmp_path / "host"
        root.mkdir()
        (root / "README.md").write_text("one\ntwo\nthree\n", encoding="utf-8", newline="\n")
        (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
        (root / ".sdlc" / "work").mkdir(parents=True)
        (root / INBOX).write_text(REGISTER, encoding="utf-8", newline="\n")
        if check is not None:
            (root / ".sdlc" / "config.toml").write_text(
                f"[commands]\ncheck = {json.dumps(check)}\n", encoding="utf-8", newline="\n"
            )
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        return root


    def _ready(
        root: Path,
        slug: str,
        edit: dict[str, str],

### Call 9

Command:
    uv run --group dev pytest -q tests/test_train.py -k "symlinked_parent or turned_directory" 2>&1 | tail -20
Exit: 0
Stages: 1 0
Output:
        (tree / p).unlink(missing_ok=True)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = PosixPath('<tmp>/pytest-of-<user>/pytest-2435/test_a_left_path_turned_direct0/host/d')
    missing_ok = True

        def unlink(self, missing_ok=False):
            """
            Remove this file or link.
            If the path is a directory, use rmdir() instead.
            """
            try:
    >           os.unlink(self)
    E           PermissionError: [Errno 1] Operation not permitted: '<tmp>/pytest-of-<user>/pytest-2435/test_a_left_path_turned_direct0/host/d'

    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/pathlib.py:1342: PermissionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_put_back_never_removes_through_a_symlinked_parent
    FAILED tests/test_train.py::test_a_left_path_turned_directory_gives_a_why_not_a_traceback
    2 failed, 487 deselected in 1.87s

### Call 10

Command:
    uv run --group dev pytest -q tests/test_train.py -k "symlinked_parent" 2>&1 | grep -E "^E " | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: None
    E       assert (None)

### Call 11

Command:
    uv run --group dev pytest -q tests/test_train.py -k "symlinked_parent or turned_directory" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ..                                                                       [100%]
    2 passed, 487 deselected in 0.24s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_train.py -k "symlinked_parent" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 488 deselected in 1.65s

### Call 13

Command:
    uv run --group dev pytest -q tests/test_train.py -k "symlinked_parent" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: None
    E       assert (None)
    1 failed, 488 deselected in 0.27s

### Call 14

Command:
    uv run --group dev pytest -q tests/test_train.py -k "turned_directory" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 488 deselected in 0.15s

### Call 15

Command:
    uv run --group dev pytest -q tests/test_train.py -k "turned_directory" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 488 deselected in 0.39s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_train.py -k "turned_directory" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           PermissionError: [Errno 1] Operation not permitted: '<tmp>/pytest-of-<user>/pytest-2443/test_a_left_path_turned_direct0/host/d'
    1 failed, 488 deselected in 0.30s

### Call 17

Command:
    grep -n 'z.txt' tests/test_train.py
Exit: 0
Output:
    7795:    (root / "z.txt").write_text("left\n", encoding="utf-8")
    7796:    why = factory.train._clear(root, kept, ["a/b", "z.txt"])
    7799:    assert (root / "z.txt").is_file(), "nothing removed before every path was checked"

### Call 18

Command:
    uv run --group dev pytest -q tests/test_train.py -k "symlinked_parent" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: nothing removed before every path was checked
    E       assert False
    E        +  where False = is_file()
    E        +    where is_file = (PosixPath('<tmp>/pytest-of-<user>/pytest-2444/test_a_put_back_never_removes_0/host') / '0.txt').is_file

### Call 19

Command:
    git diff plugins/factory/scripts/train.py && uv run --group dev pytest -q -n 4 tests/test_train.py -k "symlinked_parent or turned_directory or put_back or eject_carries or eject_never_commits or left_edits or refused_reset or amend_record_leaves" 2>&1 | tail -3 && uv run --group dev ruff check plugins/factory/scripts/train.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/train.py tests/test_train.py
Exit: 0
Output:
    -            (tree / p).unlink(missing_ok=True)
    +    unremoved = [why for p in left if p not in held and (why := _remove_left(tree, p))]
    +    failed |= bool(unremoved)
         indexed = {e.split("\t", 1)[1] for e in index}
         if unindexed := [p for p in left if p not in indexed]:
             failed |= bool(git(tree, ["--literal-pathspecs", "rm", "-q", "--cached", "--ignore-unmatch",
    @@ -585,6 +623,8 @@ def _give_back(tree: Path, edits: str, left: list[str], index: list[str], why: s
         if index:
             entries = "".join(f"{e}\0" for e in index)
             failed |= bool(git(tree, ["update-index", "-z", "--index-info"], input=entries).returncode)
    +    if unremoved:
    +        return f"{named}, and couldn't give them all back: {'; '.join(unremoved)}"
         return f"{named}, and git couldn't give them all back" if failed else named



    .............                                                            [100%]
    13 passed in 20.27s
    All checks passed!
    2 files already formatted

### Call 20

Command:
    uv run --group dev pytest -q -n 4 tests/test_train.py -k "symlinked_parent or turned_directory or put_back or eject_carries or eject_never_commits or left_edits or refused_reset or amend_record_leaves" 2>&1 | tail -2; uv run --group dev ruff check plugins/factory/scripts/train.py tests/test_train.py; uv run --group dev ruff format --check plugins/factory/scripts/train.py tests/test_train.py; git grep -n "_clear()\|_give_back()" -- docs README.md plugins/factory/README.md | head
Exit: 0
Stages: 1 0
Output:
    .............                                                            [100%]
    13 passed in 19.74s
    All checks passed!
    2 files already formatted

### Call 21

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 639 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/639-put-back-removes-inside-its-worktree/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it r

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    639-put-back-removes-inside-its-worktree: the remote gate warns: the gate mirror's Actions budget runs out in about 0.1 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $162 would carry it there

### Call 22

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 639; echo "exit $?"
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/639-put-back-removes-inside-its-worktree/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it r

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    639-put-back-removes-inside-its-worktree: the remote gate warns: the gate mirror's Actions budget runs out in about 0.1 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $163 would carry it there
    exit 0

## Run 2

Session: 4881f637-9079-4e45-9d93-c4533df19261
Task: mend
Replaced: 28f5ea832dbb3e4b

### Call 1

Command:
    uv run --group dev pytest -q -n 4 tests/test_train.py -k "symlinked_parent or turned_directory or put_back or eject_carries or eject_never_commits or left_edits or refused_reset or amend_record_leaves"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .............                                                            [100%]
    13 passed in 20.69s

### Call 2

Command:
    uv run --group dev ruff check plugins/factory/scripts/train.py tests/test_train.py
Exit: 0
Output:
    All checks passed!

### Call 3

Command:
    uv run --group dev ruff format --check plugins/factory/scripts/train.py tests/test_train.py
Exit: 0
Output:
    2 files already formatted

### Call 4

Command:
    ! git grep -n "_clear()\|_give_back()" -- docs README.md plugins/factory/README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 5

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 639
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/639-put-back-removes-inside-its-worktree/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it r

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    639-put-back-removes-inside-its-worktree: the remote gate warns: the gate mirror's Actions budget runs out in about 0.1 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $163 would carry it there

