# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 44475064-5800-4f5b-9f1e-a00d56101cd8
Task: build

### Call 1

Command:
    cd .sdlc/work/538-train-print-reads-untracked-files && ls -R . && cat intent.md spec.md plan.md; cat decisions.md notes.md 2>/dev/null; git status --short; git log --oneline -3
Exit: 0
Output:
    - Should an untracked file outside the change's folder (a stray) be hashed by contents too, or
      only by its path as today? The Approach hashes every untracked file's contents, since a stray a
      refusal names (an untracked file `ship` refuses) is fixed the same way.

    ## Approach

    In `_worktree_print()`, after the status entries and the diff, read each entry whose code is `??`
    and whose path isn't under the change's `runs/`, in the sorted order the entries already use, and
    add its path and its bytes to the digest (`f"{path}\0"`, then the bytes, then `\0`). An entry that
    is a directory or a link is hashed by what `os.readlink` or its path gives, never followed. An
    `OSError` reading one returns None. Extend its docstring to say untracked files are read by
    contents. Add a test beside `test_a_refusal_records_its_worktree_print`: refuse a change, edit its
    folder's `intent.md`, and check the stored print differs and the next reading is not `eject`; and
    one that rewrites `runs/land-step.md` alone still prints the same.
    cat: spec.md: No such file or directory
    cat: plan.md: No such file or directory
    ?? ./
    5620207e File 2026-12-23-15
    3458f14b File 2026-12-23-14
    3e73b7b4 Update 2026-12-23-9

### Call 2

Command:
    grep -n "untracked\|ls-files\|status.*porcelain\|_print\b\|fingerprint\|hash-object\|write-tree" -r plugins/factory/scripts/*.py scripts/run_records.py | head -120
Exit: 0
Output:
    (eval):1: no matches found: plugins/factory/scripts/*.py

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/538-train-print-reads-untracked-files && grep -rn "_worktree_print\|failed_print\|def _status_entries\|_status_entries(" plugins scripts tests docs AGENTS.md; grep -n "def _worktree_print" -B3 -A45 plugins/factory/scripts/train.py; grep -n "def _status_entries" -A35 plugins/factory/scripts/landing.py; git grep -n -i "changed since it refused\|worktree changed\|worktree.s print\|print of its worktree" -- . ':!.sdlc/work'
Exit: 0
Output:
    3022-
    3023-
    3024-def _amend_record(
    3025-    root: Path, folder: Path, also: list[str] = (), message: str | None = None
    3026-) -> str | None:
    3027-    """The landing's own record (its gate, its review, a resolved conflict's marker, the run's
    3028-    costs), written after the change's commit, amended into that commit, so the change lands as
    3029-    one commit, and `sdlc.py base` and `close` find the worktree clean. Why not, or None: anything
    3030-    dirty outside the change's folder is not the landing's, and is refused, but the paths `also`
    3031-    names: a done patch round's paths on a change a train put back (456 R18), staged with the
    plugins/factory/README.md:273:  ejection and no new question, and a rerun with nothing in its worktree changed reads it as an
    plugins/factory/scripts/train.py:411:    once its worktree's print has changed, 400 R8), `accept`, `review`, `arbitrate` and
    plugins/factory/scripts/train.py:699:            # A refusal whose worktree changed since is retried at its step (400 R8): the step's
    plugins/factory/scripts/train.py:704:                said = ": nothing in its worktree changed since it refused" if now else ""
    plugins/factory/scripts/train.py:2087:    deletion is already staged from the commits), that nothing in the worktree changed outside
    plugins/factory/skills/land/resume.md:38:  in the change's worktree changed since it refused, its reason saying so: once the person fixed
    scripts/sdlc.py:7464:    """The tracked files `tree`'s worktree changed against its index (modified or deleted), as
    tests/test_train.py:3383:    """400 R8: a rerun after a refusal with nothing in the worktree changed reads `eject`, cause
    tests/test_train.py:3394:        said = f"{failed}: nothing in its worktree changed since it refused"
    tests/test_train.py:3400:    """400 R7: a refusal stores its worktree's print beside `failed`, whether a rebase was under

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/538-train-print-reads-untracked-files && grep -n "def test_a_refusal_records_its_worktree_print" -B45 -A95 tests/test_train.py; sed -n 1,60p plugins/factory/scripts/train.py; grep -n "^import\|^from" plugins/factory/scripts/train.py
Exit: 0
Output:
    import tempfile
    import time
    from collections.abc import Iterator
    from contextlib import ExitStack, contextmanager
    from pathlib import Path

    factory = None  # factory.py's own names, bound by factory.py right after it loads this file
    45:from __future__ import annotations
    47:import hashlib
    48:import json
    49:import os
    50:import re
    51:import shlex
    52:import subprocess
    53:import sys
    54:import tempfile
    55:import time
    56:from collections.abc import Iterator
    57:from contextlib import ExitStack, contextmanager
    58:from pathlib import Path

### Call 5

Command:
    grep -n "^def _ready\b" -A45 tests/test_train.py tests/*.py | head -90; grep -n "def _git_call" -A40 plugins/factory/scripts/factory.py; grep -n "^def _train_entry\|^def _failed\|^def _folder" -A8 tests/test_train.py; grep -n "origin:" tests/test_train.py tests/test_land.py tests/conftest.py | head
Exit: 0
Output:
    --
    2121:def _failed(root: Path, name: str) -> str | None:
    2122-    return json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"][name]["failed"]
    2123-
    2124-
    2125-def _outside_folder(tree: Path) -> list[str]:
    2126-    """`git status --porcelain` in a change's worktree, less its own folder's lines: what a
    2127-    refused `--continue`'s own records (`runs/land-step.md`) leave aside, the index and tree a
    2128-    resolution is judged on."""
    2129-    rel = f".sdlc/work/{tree.name}/"
    --
    2255:def _train_entry(root: Path, name: str) -> dict:
    2256-    return json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"][name]
    2257-
    2258-
    2259-@needs_uv
    2260-def test_an_ejected_change_stays_ejected_after_resolve_continue(tmp_path, capsys) -> None:
    2261-    """279 (nit 2026-12-05-4): the person's `train --eject` puts the change back, its rebase
    2262-    with it, so a `resolve --continue` after it has nothing to finish and the change stays out."""
    2263-    root, tree, backup = _refused_resolution(tmp_path, capsys)

### Call 6

Command:
    python3 - <<'E'
    p='tests/test_train.py'
    s=open(p,encoding='utf-8').read()
    new='''@needs_uv
    def test_a_refusal_fixed_in_the_uncommitted_folder_is_retried(tmp_path, capsys) -> None:
        """538 (#530): a `commit` refused on the change's own `intent.md`, untracked until that step,
        reads `eject` until the file is edited, then names `commit` again, and the landing commits."""
        root = _repo(tmp_path, "true")
        tree = _ready(root, "lone", {"lone.txt": "lone\\n"})
        intent = _folder(tree) / "intent.md"
        whole = intent.read_text(encoding="utf-8")
        broken = "".join(ln for ln in whole.splitlines(True) if not ln.startswith("origin:"))
        assert broken != whole
        _begin(root, capsys, "person")
        intent.write_text(broken, encoding="utf-8", newline="\\n")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert code == 1 and "origin" in " ".join(out["refusals"]), out
        refused = _train_entry(root, tree.name)["failed_print"]
        code, reading = _run(capsys, factory.train.cmd_train, root)
        assert (reading["next"], reading["cause"]) == ("eject", "refusal"), reading
        intent.write_text(whole, encoding="utf-8", newline="\\n")
        assert factory.train._worktree_print(tree, _folder(tree)) != refused
        code, reading = _run(capsys, factory.train.cmd_train, root)
        assert (reading["next"], reading["change"]) == ("commit", tree.name), reading
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out


    @needs_uv
    def test_the_worktree_print_reads_untracked_files_and_never_runs(tmp_path) -> None:
        """538: an edit to any untracked file, a stray's included, changes the print; one under the
        change's `runs/` doesn't, nor does what a link points at, only where it points."""
        root = _repo(tmp_path, "true")
        tree = _ready(root, "lone", {"lone.txt": "lone\\n"})
        folder = _folder(tree)
        away = tmp_path / "away.txt"
        away.write_text("outside\\n", encoding="utf-8")
        (tree / "link").symlink_to(away)
        (tree / "dangling").symlink_to(tmp_path / "nowhere")
        factory._record_land(tree, folder, "stop", ["one line"])

        def now() -> str:
            said = factory.train._worktree_print(tree, folder)
            assert said
            return said

        first = now()
        factory._record_land(tree, folder, "stop", ["another line"])
        away.write_text("edited outside\\n", encoding="utf-8")
        assert now() == first
        (tree / "lone.txt").write_text("edited\\n", encoding="utf-8")
        second = now()
        assert second != first
        (tree / "link").unlink()
        (tree / "link").symlink_to(tmp_path / "nowhere")
        assert now() != second


    @needs_uv
    def test_the_worktree_print_is_none_when_a_listed_file_is_gone(tmp_path, monkeypatch) -> None:
        """538: an untracked file git listed that can't be read leaves nothing to compare (400 R11)."""
        root = _repo(tmp_path, "true")
        tree = _ready(root, "lone", {"lone.txt": "lone\\n"})
        entries = [*factory.landing._status_entries(tree), ("??", "gone.txt")]
        monkeypatch.setattr(factory.landing, "_status_entries", lambda root: entries)
        assert factory.train._worktree_print(tree, _folder(tree)) is None


    '''
    a='@needs_uv\n@pytest.mark.parametrize("how", ["no-print", "unreadable"])\n'
    assert s.count(a)==1
    open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,new+a))
    E
    uv run --group dev pytest -q tests/test_train.py -k "uncommitted_folder or worktree_print" 2>&1 | grep -v "^  " | tail -40
Exit: 0
Output:
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-4953/test_the_worktree_print_is_non0')
    monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x10e858450>

    >       assert factory.train._worktree_print(tree, _folder(tree)) is None
    E       AssertionError: assert 'ba6b0dd7f51dddad921142facb63df4a958c21cccc982d54e2a342242d301114' is None
    E        +  where 'ba6b0dd7f51dddad921142facb63df4a958c21cccc982d54e2a342242d301114' = <function _worktree_print at 0x10de66140>(PosixPath('<tmp>/pytest-of-<user>/pytest-4953/test_the_wo
    E        +    where <function _worktree_print at 0x10de66140> = <module 'factory_train' from '<path-to-clone>/.claude/worktrees/538-train-print-reads-untracked-files/plugins/factory/scripts/train.py'>._worktree_print
    E        +      where <module 'factory_train' from '<path-to-clone>/.claude/worktrees/538-train-print-reads-untracked-files/plugins/factory/scripts/train.py'> = factory.train
    E        +    and   PosixPath('<tmp>/pytest-of-<user>/pytest-4953/test_the_worktree_print_is_non0/host/.claude/worktrees/001-lone/.sdlc/work/001-lone') = _folder(PosixPath('/private/var/

    tests/test_train.py:3481: AssertionError
    ----------------------------- Captured stdout call -----------------------------

    ■ 001-lone — tier 1, stage: plan
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_refusal_fixed_in_the_uncommitted_folder_is_retried
    FAILED tests/test_train.py::test_the_worktree_print_reads_untracked_files_and_never_runs
    FAILED tests/test_train.py::test_the_worktree_print_is_none_when_a_listed_file_is_gone
    3 failed, 1 passed, 338 deselected in 5.34s

### Call 7

Command:
    python3 - <<'E'
    p='plugins/factory/scripts/train.py'
    s=open(p,encoding='utf-8').read()
    def r(a,b):
        global s
        assert s.count(a)==1,a
        s=s.replace(a,b)
    r('''    its `HEAD`, its `_status_entries()` and `git diff --binary HEAD`, the change's `runs/` left out
        of both, since every refusal rewrites `runs/land-step.md` and a reading writes into other
        changes' copies. None when git can't read one of them."""
    ''','''    its `HEAD`, its `_status_entries()`, `git diff --binary HEAD` and the contents of each
        untracked file, which that diff leaves out: the change's own folder is untracked until the
        train's `commit` (538). A link is read as where it points, a directory (a nested repo) as its
        path alone. The change's `runs/` is left out of all of them, since every refusal rewrites
        `runs/land-step.md` and a reading writes into other changes' copies. None when git, or an
        untracked file, can't be read."""
    ''')
    r('''    for xy, path in sorted(entries):
            if not path.startswith(runs + "/"):
                digest.update(f"{xy} {path}\\0".encode())
        digest.update(b"\\0" + diff.stdout)
        return digest.hexdigest()
    ''','''    kept = [(xy, path) for xy, path in sorted(entries) if not path.startswith(runs + "/")]
        for xy, path in kept:
            digest.update(f"{xy} {path}\\0".encode())
        digest.update(b"\\0" + diff.stdout)
        try:
            for path in (path for xy, path in kept if xy == "??"):
                at = tree / path
                if at.is_symlink():
                    held = os.fsencode(os.readlink(at))
                else:
                    held = b"" if at.is_dir() else at.read_bytes()
                digest.update(f"{path}\\0".encode() + held + b"\\0")
        except OSError:
            return None
        return digest.hexdigest()
    ''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    E
    uv run --group dev pytest -q tests/test_train.py -k "uncommitted_folder or worktree_print or nothing_changed or no_print or stray" 2>&1 | tail -5; sed -n 268,278p plugins/factory/README.md; sed -n 30,45p plugins/factory/skills/land/resume.md
Exit: 0
Output:
      `yes, with a change` and name a change and one of `major`, `minor`, `patch` or `none`, and it
      ships with that impact in place of its approver's (`train --begin --impact <NNN>=<part>`), its
      commit saying whose it is (`Sdlc-Landed: by=person impact=<yours> proposed=<theirs>`); an
      approver's `impact: major` is still a signal, whatever you give. A path changed after
    - `eject`, any `cause` but `gate`: the person chose to leave the change out and go on:

      ```bash
      uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --eject <NNN>
      ```

      Its branch goes back to its pre-train commit with the reason amended in, as for a gate's
      ejection. A `cause` `refusal` reads `eject` only while nothing
      in the change's worktree changed since it refused, its reason saying so: once the person fixed
      the cause there, the rerun's reading goes on at the step that refused, with no ejection and no
      new question, and the loop takes it. A change ejected for
      changes its landing review kept goes back to `/sdlc-factory:build <NNN>`, whose patch round
      builds them, then lands; otherwise the person lands it later with
      `/sdlc-factory:land <NNN>` once fixed, and `/sdlc:ship` from its worktree only where the reason
      says `ship it by hand`.
      One whose acceptance checks only ran out of time (`timed_out`, each with its limit) had a rerun

### Call 8

Command:
    uv run --group dev pytest -q tests/test_train.py -k "uncommitted_folder or worktree_print" 2>&1 | grep "^E  *Asser\|^FAILED\|passed"
Exit: 0
Output:
    E       AssertionError: assert '66cf871976f4afd82c64dd96833e2034a367be08e8266f02bf868a377748cc11' != '66cf871976f4afd82c64dd96833e2034a367be08e8266f02bf868a377748cc11'
    E       AssertionError: assert '3834871f15c99aff6293b01703629c5f4f569deb1d346edc3800bfa3be40cda5' != '3834871f15c99aff6293b01703629c5f4f569deb1d346edc3800bfa3be40cda5'
    FAILED tests/test_train.py::test_a_refusal_fixed_in_the_uncommitted_folder_is_retried
    FAILED tests/test_train.py::test_the_worktree_print_reads_untracked_files_and_never_runs
    2 failed, 2 passed, 338 deselected in 1.98s

### Call 9

Command:
    uv run --group dev pytest -q tests/test_train.py -k "uncommitted_folder or worktree_print or nothing_changed" 2>&1 | grep "^E  *Asser\|^FAILED\|passed"
Exit: 0
Output:
    E       AssertionError: assert '85bc3c3cb09f...1129cbc1509e9' == 'a467f12a8169...6a360d00435a8'
    E       AssertionError: assert '56cf7199c43c...5c6f088552a5e' == '2fcfbaa1a41b...e082ba8baa7cf'
    FAILED tests/test_train.py::test_a_refusal_records_its_worktree_print - Asser...
    FAILED tests/test_train.py::test_the_worktree_print_reads_untracked_files_and_never_runs
    2 failed, 3 passed, 337 deselected in 3.52s

### Call 10

Command:
    uv run --group dev pytest -q tests/test_train.py -k "worktree_print" 2>&1 | grep "^E  *Asser\|^FAILED\|passed"
Exit: 0
Output:
    E       AssertionError: assert 'da70b55a2e5d...160486dfd02e9' == 'ae8d9db7b7c2...1c884dcfe8656'
    FAILED tests/test_train.py::test_the_worktree_print_reads_untracked_files_and_never_runs
    1 failed, 2 passed, 339 deselected in 1.16s

### Call 11

Command:
    uv run --group dev pytest -q tests/test_train.py -k "worktree_print" 2>&1 | grep "^E  *Asser\|^FAILED\|passed"
Exit: 0
Output:
    E       AssertionError: assert '4121bbd5802576389c22f357ba3d640cfb430eb2266f375b05681f08f191257c' is None
    FAILED tests/test_train.py::test_the_worktree_print_is_none_when_a_listed_file_is_gone
    1 failed, 2 passed, 339 deselected in 1.16s

### Call 12

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" --dist worksteal tests/test_train.py tests/test_modules.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 13%]
    ............................................................s........... [ 27%]
    ........................................................................ [ 40%]
    ........................................................................ [ 54%]
    ........................................................................ [ 68%]
    ........................................................................ [ 81%]
    ........................................................................ [ 95%]
    ........................                                                 [100%]
    527 passed, 1 skipped in 616.47s (0:10:16)

### Call 13

Command:
    uv run --group dev ruff check plugins/factory/scripts/train.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/train.py tests/test_train.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 14

Command:
    git diff plugins; git status --short
Exit: 0
Output:
    +    kept = [(xy, path) for xy, path in sorted(entries) if not path.startswith(runs + "/")]
    +    for xy, path in kept:
    +        digest.update(f"{xy} {path}\0".encode())
         digest.update(b"\0" + diff.stdout)
    +    try:
    +        for path in (path for xy, path in kept if xy == "??"):
    +            at = tree / path
    +            if at.is_symlink():
    +                held = os.fsencode(os.readlink(at))
    +            else:
    +                held = b"" if at.is_dir() else at.read_bytes()
    +            digest.update(f"{path}\0".encode() + held + b"\0")
    +    except OSError:
    +        return None
         return digest.hexdigest()


     M plugins/factory/scripts/train.py
     M tests/test_train.py
    ?? .sdlc/work/538-train-print-reads-untracked-files/

