# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 46f0ab59-b1f2-4db1-ac32-01601ad1e649
Task: build

### Call 1

Command:
    ls .sdlc/work/634-put-back-keeps-a-stopped-rounds-edits/ && cat .sdlc/work/634-put-back-keeps-a-stopped-rounds-edits/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ```bash
    uv run --group dev pytest tests/test_train.py -q -k "put_back or left_edits or amend_record_leaves or refused_reset or pair_ends_on_every_way_out"
    uv run --group dev pytest tests/test_land.py -q
    ./check.sh
    ```

    Healthy: every selected test passes, including the extended 581 running-round case and all four
    cases of `test_a_pair_ends_on_every_way_out`. `./check.sh` ends green, and its `checks.md` section
    *A put-back's account names a stopped round's edits* exits 0 under `factory.py accept`.

    For the person, optionally and not a requirement's check: in a scratch host with the factory, land
    a train of two where the upper change's round stops on a red gate after editing its own file, run
    `train --eject`, and confirm that `git status` in its worktree shows only that file and that `git log
    -1` has no `Patched` paragraph for the round.

    ?? .sdlc/work/634-put-back-keeps-a-stopped-rounds-edits/
    34e9f168 Close 632-landing-runs-once-on-the-yes
    c9573fba The landing's one yes runs its cases and checks once, on the tree that lands
    35ccf91d Close 631-tunes-point-to-each-other

### Call 2

Command:
    wc -l plugins/factory/scripts/train.py plugins/factory/scripts/landing.py plugins/factory/scripts/patch_round.py tests/test_train.py && grep -n "def _put_back\|def _carry_rounds\|def _round_diffs\|def _train_eject\|def _train_stop\|def _back_to\|_put_back(\|_amend_record(" plugins/factory/scripts/train.py && grep -n "def _amend_record\|def _status_entries\|def _base_ignored\|def _amend_message" plugins/factory/scripts/landing.py && grep -n "def worktree_tree" plugins/factory/scripts/*.py
Exit: 0
Output:
        9753 tests/test_train.py
       19440 total
    27:through `factory.landing._amend_record()`. Where the base branch names `[commands]
    412:def _put_back(
    441:        factory.landing._amend_record(
    461:def _carry_rounds(tree: Path, kept: str, patches: list[tuple[int, Path]]) -> str | None:
    490:def _round_diffs(
    829:def _back_to(mine: dict) -> str | None:
    2370:def _train_eject(main: Path, state: dict, ident: str) -> int:
    2393:    undo, why = _put_back(tree, folder, mine, state.get("began"))
    2408:        factory.landing._amend_record(tree, folder)
    2419:def _train_stop(main: Path, state: dict) -> int:
    2429:        undo, why = _put_back(tree, folder, mine, state.get("began"))
    2439:            factory.landing._amend_record(tree, folder)
    4035:        if why := factory.landing._amend_record(root, folder):
    3271:def _status_entries(root: Path) -> list[tuple[str, str]] | None:
    3299:def _amend_record(
    3336:def _amend_message(root: Path, message: str, staged: bool = True) -> str | None:
    4071:def _base_ignored(root: Path, paths: list[str]) -> set[str]:
    plugins/factory/scripts/factory.py:9208:def worktree_tree(root: Path) -> str | None:

### Call 3

Command:
    sed -n 380,560p plugins/factory/scripts/train.py && echo ------- && sed -n 820,845p plugins/factory/scripts/train.py && echo ----- && sed -n 2360,2470p plugins/factory/scripts/train.py
Exit: 0
Output:
        # A proposed change is left as it is, out of the train: its branch on the remote, close's
        # record and its worktree untouched, its pull request finished by close by hand (555 R15).
        left = [
            {"change": n, "number": state["changes"][n]["proposed"].get("number"),
             "way_on": f"/sdlc:close {n.split('-')[0]}"}
            for n in state["order"] if factory.run_records.member_state(state, n) == "proposed"
        ]  # fmt: skip
        write_train(main, None)
        return factory.emit({"state": "stopped", "reason": reason, "put_back": put_back,
                             "left_proposed": left, "problems": problems})  # fmt: skip


    # ---------------------------------------------------------------- the marshal (596)
    #
    # A read-only agent that rules on the steps a fixed rule can't see across changes: the train's
    # order before anything is stacked (`plan`), another patch round on a change (`round`), a failure
    # whose pair (the change whose train round was amended last, the change it hit) repeats (`loop`),
    # a second resolution of a change's conflicts (`resolution`), and the change a red tip is at fault
    # for, before any bisect (`fault`). Only while two or more changes are live, and only in a state
    # `train --begin` wrote since (`marshal_on()`, R19). Each call is named once as the step

### Call 4

Command:
    sed -n 3260,3380p plugins/factory/scripts/landing.py && echo ---- && sed -n 4060,4100p plugins/factory/scripts/landing.py && echo ---- && sed -n 9195,9240p plugins/factory/scripts/factory.py
Exit: 0
Output:
                shutil.copyfile(real, temp)
            else:
                steps.insert(0, ["read-tree", "HEAD"])
            done = None
            for step in steps:
                _git_forget()
                try:
                    done = subprocess.run(
                        ["git", "-C", str(root), *step], capture_output=True, encoding="utf-8",
                        env=git_env({"GIT_INDEX_FILE": str(temp)}),
                    )  # fmt: skip
                except OSError:
                    return None
                if done.returncode:
                    return None
        return done.stdout.strip() or None if done else None


    def _patch_cfg(root: Path) -> tuple[dict, list[str]]:
        """`[patch]`, the base branch's alone (R13): `review_lines`, a whole number, 0 for always."""

### Call 5

Command:
    grep -n "def test_a_put_back_keeps_the_train_s_patches\|def _clashing\|is never put back\|def test_a_pair_ends_on_every_way_out\|round left edits" tests/test_train.py
Exit: 0
Output:
    7476:def test_a_put_back_keeps_the_train_s_patches(tmp_path, capsys) -> None:
    7511:def _clashing(tree: Path, folder: Path, k: int, reading: dict) -> str:
    9440:def test_a_pair_ends_on_every_way_out(tmp_path, capsys, way) -> None:
    9445:    the builders run: a change whose round left edits is never put back (581 R15)."""

### Call 6

Command:
    sed -n 7300,7620p tests/test_train.py
Exit: 0
Output:
        assert fault["evidence"] == ["FAILED tests/a.py"], fault
        for text in (
            "RULING: MAYBE\n",
            "RULING: PUT BACK\n",
            "```\nRULING: CONTINUE\n```\n",
            "The ruling is to continue.\n",
        ):
            assert read(text) is None, text


    @pytest.mark.portable
    def test_read_ruling_reads_add_lines_in_every_shape() -> None:
        """604 R1: every `ADD:` line outside a fence is read into `adds`, in order and without repeats,
        in the shapes a ruling reads in; one naming something that is no change is kept as unread,
        with its text, and the ruling still reads; a reply with no ruling that reads takes none."""
        read = factory.run_records.read_ruling
        text = (
            "RULING: CONTINUE\nWHY: as planned\n"
            "ADD: 004\n"
            "`ADD: 005-ee`\n"

### Call 7

Command:
    sed -n 9420,9520p tests/test_train.py && grep -n "def _red_middle\|def _narrow\|def _ready\|def _begin\|def _named\|def _fixing\b\|def _fixing(\|def _state_file\|def _run(\|def _folder\|def _repo(\|def _three" tests/test_train.py
Exit: 0
Output:
            code, data, out = real(args, cwd, **kw)
            if args[0] == "preflight" and data is not None and args[1].endswith(slugs):
                data["cases"] = {"available": True, "scope": ["reopen-drafts"]}
            return code, data, out

        monkeypatch.setattr(factory, "_sdlc", fake)


    def _asked(root: Path, capsys) -> dict:
    90:def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    829:def _repo(tmp_path: Path, check: str | None = None) -> Path:
    847:def _ready(
    907:def _folder(tree: Path) -> Path:
    990:def _begin(root: Path, capsys, by: str = "auto", *idents: str) -> dict:
    1022:def _three(tmp_path: Path, check: str | None = None, n: int = 3) -> tuple[Path, list[Path]]:
    1034:def _state_file(root: Path) -> Path:
    6952:def _red_middle(tmp_path: Path) -> tuple[Path, list[Path]]:
    6964:def _fixing(tree: Path, folder: Path, k: int, reading: dict) -> str:
    6970:def _named(r: dict) -> bool:
    7214:def _narrow(tmp_path: Path, check: str) -> Path:

### Call 8

Command:
    sed -n 6950,6980p tests/test_train.py && sed -n 7210,7230p tests/test_train.py && sed -n 825,1040p tests/test_train.py
Exit: 0
Output:
    def _three(tmp_path: Path, check: str | None = None, n: int = 3) -> tuple[Path, list[Path]]:
        """A host with three ready changes (or the first `n`), each editing a file of its own."""
        root = _repo(tmp_path, check)
        slugs = ("aa", "bb", "cc")[:n]
        trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in slugs]
        return root, trees


    def _first_parent(root: Path) -> list[str]:
        return _git(root, "log", "--first-parent", "--format=%s", "main").splitlines()


    def _state_file(root: Path) -> Path:
        common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
        return Path(common) / factory.run_records.TRAIN_STATE


    # ---------------------------------------------------------- stacking and closing (R1, R9, R11, R19)

### Call 9

Command:
    grep -rn "def drive_train" tests/ | head; grep -n "def stop_train_round" -A40 plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    851-        if base is None:
    852-            return "no base branch: set [git] base in .sdlc/config.toml"
    853-        snap = "".join(f"{d}  {p}\n" for p, d in factory._landing_hashes(root, base).items())
    854-        reviewed = "yes" if (out["review"] or {}).get("due") else "no"
    855-        done = f"{factory.PATCH_DONE}\nREVIEWED: {reviewed}\n"
    856-        if out.get("train"):
    857-            # A train round's kept lines, the next round's direction, and its tree (581 R8, R12).
    858-            done += "".join(f"KEPT: patch-{k}: {line}\n" for line in out.get("kept") or [])
    859-            done += f"DONE-TREE: {factory.worktree_tree(root)}\n"
    860-            if (factory.patch_asks(root, folder).get(k) or {}).get("paired_below"):
    861-                done += f"{factory.run_records.PATCH_GATE_TIP}\n"  # never round-gated (614 R6)
    862-        writes = [
    863-            (factory.patch_path(folder, k, "snapshot"), snap),
    864-            (factory.patch_path(folder, k, "done"), done),
    865-        ]
    866-    else:
    867-        why = " ".join((out["why"] or "stopped").split())
    868-        writes = [(factory.patch_path(folder, k, "stop"), f"{factory.PATCH_STOP}\nWHY: {why}\n")]
    869-    for path, text in writes:
    870-        try:

### Call 10

Command:
    sed -n 1,200p tests/train_driver.py
Exit: 0
Output:
            elif nxt == "mend":
                n = out["verdict"]["round"]
                for role in out["verdict"]["mend"]:
                    if mend is not None:
                        mend(folder, n, role)
                    else:
                        reply = folder / "reviews" / f"land-{n}" / f"{role}.md"
                        reply.write_text(verdict(factory, role), encoding="utf-8")
                        _recorded(reply)
                    with (folder / factory.run_records.MENDED).open("a", encoding="utf-8") as f:
                        f.write(f"{role} land-{n}\n")
            elif nxt == "reask":
                n = out["verdict"]["round"]
                for role in out["verdict"]["reask"]:
                    again = reask or mend
                    if again is not None:
                        again(folder, n, role)
                    else:
                        reply = folder / "reviews" / f"land-{n}" / f"{role}.md"
                        reply.write_text(verdict(factory, role), encoding="utf-8")

### Call 11

Command:
    sed -n 200,330p tests/train_driver.py
Exit: 0
Output:
                else:
                    text = verdict(factory, role)
                reply.write_text(text, encoding="utf-8")
                _recorded(reply)
                if role != "builder":
                    read = factory.patch_round.review_build(tree, folder)
                    assert factory.patch_round.record_review_build(tree, folder, reply, read) is None
                with (folder / factory.run_records.MENDED).open("a", encoding="utf-8") as f:
                    f.write(f"{role} patch-{k}\n")
        elif nxt == "patch-end":
            code, done = _run(capsys, factory.patch_round.cmd_patch_verdicts, tree, num, True)
            assert code == 0, done
            code, done = _run(capsys, factory.landing.cmd_land_patched, tree, num)
            assert code == 0, done
            out["did"] = done
        else:
            raise AssertionError(f"the driver can't take the step {nxt!r}: {out}")


    # ---------------------------------------------------------------- a stand-in `claude` on PATH

### Call 12

Command:
    grep -n "def _stage" -A20 plugins/factory/scripts/landing.py; grep -n "def _git_run" -A25 plugins/factory/scripts/landing.py; git --version; grep -n "_amend_record(" plugins/factory/scripts/*.py
Exit: 0
Output:
    3243-
    git version 2.56.0
    plugins/factory/scripts/landing.py:6:list, every commit and amend (`_land_commit()`, `_amend_record()`, `_amend_patch()`) and the
    plugins/factory/scripts/landing.py:105:# The plain line for each why `_amend_record()` gives, by its opening words: what failed and what
    plugins/factory/scripts/landing.py:136:    """The plain line for a why `_amend_record()` gave (`AMEND_PLAIN`, else `AMEND_OTHER`)."""
    plugins/factory/scripts/landing.py:3299:def _amend_record(
    plugins/factory/scripts/landing.py:3338:    is staged, or, without `staged`, the message alone: the one amend `_amend_record()` and a put
    plugins/factory/scripts/landing.py:3469:    board) over the raw `why`, then amended in with the round it stopped on, as `_amend_record()`
    plugins/factory/scripts/landing.py:3474:    _amend_record(root, folder)
    plugins/factory/scripts/landing.py:3498:    if why := _amend_record(root, folder):
    plugins/factory/scripts/landing.py:3662:        _amend_record(root, folder)
    plugins/factory/scripts/landing.py:3994:    # `_amend_record()` to refuse as a stray, never landed unreviewed under `by=person`.
    plugins/factory/scripts/landing.py:4039:    """`land --close`'s amend of the landing's record into its commit (`_amend_record()`), its
    plugins/factory/scripts/landing.py:4053:    return _amend_record(root, folder, message=text)
    plugins/factory/scripts/landing.py:4061:    (`_ship_args()`, `_amend_record()`, `_amend_patch()`) passes the change's own folder, since it
    plugins/factory/scripts/train.py:27:through `factory.landing._amend_record()`. Where the base branch names `[commands]
    plugins/factory/scripts/train.py:441:        factory.landing._amend_record(
    plugins/factory/scripts/train.py:2408:        factory.landing._amend_record(tree, folder)
    plugins/factory/scripts/train.py:2439:            factory.landing._amend_record(tree, folder)
    plugins/factory/scripts/train.py:4035:        if why := factory.landing._amend_record(root, folder):

### Call 13

Command:
    grep -rn "_amend_record" tests/*.py | head -20; grep -n "^def _land\b\|^def _landed\|^def _committed" tests/test_train.py tests/test_land.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_land.py:2913:    assert factory.landing._amend_record(tree, folder) is None
    tests/test_land.py:6411:    `_amend_record()`'s whys has one, naming the way on and none of git's words; a stop at the
    tests/test_modules.py:1077:             "land --close", "--stop", "undo", "factory.FACTORY_SCRIPT", "_amend_record()",
    tests/test_train.py:3040:def _committed_step(root: Path, name: str) -> dict:
    tests/test_train.py:5393:def _landed_gate_text(root: Path, name: str) -> str:
    tests/test_train.py:6708:def _landed_alone(tmp_path: Path, line: str) -> tuple[Path, Path]:
    tests/test_train.py:8595:def _landed_line(root: Path, name: str) -> str:
    tests/test_land.py:1914:def _landed_impact(tree: Path) -> str:
    tests/test_land.py:6402:def _committed_step(tree: Path, folder: Path, rev: str = "HEAD") -> dict | None:
    tests/test_land.py:6593:def _landed_holding(tmp_path: Path, capsys) -> tuple[Path, Path]:
    tests/test_land.py:8282:def _landed_line(root: Path) -> str:

### Call 14

Command:
    sed -n 2880,2930p tests/test_land.py; sed -n 1,30p tests/test_train.py | head -40
Exit: 0
Stages: 0 0
Output:
    from __future__ import annotations

    import contextlib
    import importlib.util
    import inspect
    import io
    import json
    import os
    import re
    import shlex
    import shutil
    import signal
    import subprocess
    import sys
    import threading
    import time
    from datetime import UTC, datetime
    from pathlib import Path

    import in_process

### Call 15

Command:
    grep -n "ejections.jsonl\|EJECTIONS =\|land-train.md\|LAND_TRAIN\b\|LAND_STEP_FILE\|land-step.md" plugins/factory/scripts/run_records.py plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py | head; sed -n 86,100p tests/test_train.py; grep -n "^from\|^import\|^factory =\|^sdlc =" tests/test_train.py | head -30
Exit: 0
Stages: 0 0
Output:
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
    33:from factory_helpers import _recorded, git_calls, said_calls
    34:from train_driver import asked, drive_train, fake_claude, file_ruling, verdict, verified
    35:from uv_run import uv_script
    47:sdlc = _load("sdlc_for_train", ROOT / "scripts" / "sdlc.py")
    48:factory = _load("factory_train", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    3932:import pathlib, sys, time

### Call 16

Command:
    echo "SDLC_CPUS=$SDLC_CPUS" && uv run --group dev pytest -q tests/test_train.py::test_a_put_back_keeps_the_train_s_patches -x 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
            assert _git(bb, "rev-parse", "HEAD~1") == _git(bb, "rev-parse", f"{pre}~1"), "on its old base"
            assert _git(bb, "show", "HEAD:bb.txt") == _git(bb, "show", f"{pre}:bb.txt")
    >       assert _git(bb, "status", "--porcelain") == "M bb.txt", "the round's edit alone, uncommitted"
    E       AssertionError: the round's edit alone, uncommitted
    E       assert 'M .sdlc/work...ine-use.jsonl' == 'M bb.txt'
    E
    E         + M .sdlc/work/002-bb/runs/land-step.md
    E         - M bb.txt
    E         +  M bb.txt
    E         ? +        +
    E         + ?? .sdlc/work/002-bb/build/land-1.gate.md
    E         + ?? .sdlc/work/002-bb/build/patch-1.ask.md...
    E
    E         ...Full output truncated (6 lines hidden), use '-vv' to show

    tests/test_train.py:7515: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_put_back_keeps_the_train_s_patches - Asser...
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed in 12.12s

### Call 17

Command:
    uv run --group dev pytest -q tests/test_train.py -k "reads_the_record_s_refusal or carries_a_stopped or done_and_left or cannot_apply_refuse or refused_reset or leaves_what" 2>&1 | grep -E "^(E  |FAILED|PASSED|[0-9]+ (passed|failed))|Error" | head -40
Exit: 0
Stages: 1 0 0
Output:
    tests/test_train.py:7629: AssertionError
    E       AssertionError: {'state': 'stopped', 'reason': 'the train was stopped', 'put_back': [{'change': '001-aa', 'undo': None, 'head': 'a5fd1b50663b'}], 'left_proposed': [], ...}
    E       assert (0 == 0 and not ["couldn't put 002-bb back: git reset --keep 047135e0167b refused: error: Entry '.sdlc/work/002-bb/build/land-1.gate.m...ot uptodate. Cannot merge.\nfatal: Could not reset index file to revision '047135e0167ba
    tests/test_train.py:7665: AssertionError
    E       AssertionError: couldn't put 002-bb back: git reset --keep c5a24f64413e refused: error: Entry 'README.md' not uptodate. Cannot merge.
    E         fatal: Could not reset index file to revision 'c5a24f64413ec705aed7acca5da70a1d26413808'.
    E       assert ('README.md' in "couldn't put 002-bb back: git reset --keep c5a24f64413e refused: error: Entry 'README.md' not uptodate. Cannot merge.\nfatal: Could not reset index file to revision 'c5a24f64413ec705aed7acca5da70a1d26413808'.
    tests/test_train.py:7702: AssertionError
    E       AssertionError: [None, None]
    E       assert (None)
    tests/test_train.py:7739: AssertionError
    E       TypeError: _amend_record() got an unexpected keyword argument 'leave'
    tests/test_train.py:7758: TypeError
    FAILED tests/test_train.py::test_a_put_back_reads_the_record_s_refusal - Asse...
    FAILED tests/test_train.py::test_an_eject_carries_a_stopped_round_s_edits - A...
    FAILED tests/test_train.py::test_a_put_back_carries_done_and_left_rounds_together
    FAILED tests/test_train.py::test_left_edits_that_cannot_apply_refuse_naming_them
    FAILED tests/test_train.py::test_a_refused_reset_gives_the_edits_back - Asser...
    FAILED tests/test_train.py::test_amend_record_leaves_what_it_is_told_to - Typ...
    6 failed, 480 deselected in 19.37s

### Call 18

Command:
    uv run --group dev pytest -q tests/test_train.py -k "reads_the_record_s_refusal" 2>&1 | grep -E "^(E  |FAILED|PASSED|[0-9]+ (passed|failed))|Error|^>" | head -20
Exit: 0
Stages: 1 0 0
Output:
    >       assert code == 1 and refused in out["refusals"][0], out
    E       AssertionError: {'change': '002-bb', 'state': 'ejected', 'reason': 'the gate failed on the stack up to 002-bb (exit 1), in 002-bb/build/land-1.gate.md', 'cause': 'gate', ...}
    E       assert (0 == 1)
    tests/test_train.py:7579: AssertionError
    FAILED tests/test_train.py::test_a_put_back_reads_the_record_s_refusal - Asse...
    1 failed, 485 deselected in 7.52s

### Call 19

Command:
    uv run --group dev pytest -q tests/test_train.py -k "leaves_what" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed, 485 deselected in 1.41s

### Call 20

Command:
    grep -n "def _git_z" -A15 plugins/factory/scripts/factory.py
Exit: 0
Output:
    852:def _git_z(root: Path, *args: str) -> list[str] | None:
    853-    """The `\\0`-separated fields a git listing run with `-z` prints in `root`, read as git printed
    854-    them: never through `_git()`, whose strip takes a first path's leading space (246). None if git
    855-    is absent or the command fails."""
    856-    code, out = _git_call(root, args, "z")
    857-    return [f for f in out.split("\0") if f] if code == 0 else None
    858-
    859-
    860-def _utf8_streams() -> None:
    861-    """Write UTF-8 to stdout and stderr whatever the console's code page, which on Windows has no
    862-    `■` or `→`. A stream that can't be reconfigured (a test's capture) is left as it is."""
    863-    for stream in (sys.stdout, sys.stderr):
    864-        with suppress(AttributeError, ValueError, OSError):
    865-            stream.reconfigure(encoding="utf-8")
    866-
    867-

### Call 21

Command:
    grep -n "def _git_call" -A30 plugins/factory/scripts/factory.py | head -45; grep -n "def _git_class" -A25 plugins/factory/scripts/factory.py | head -35
Exit: 0
Stages: 0 0
Output:
    733-    leading `-c <key>=<value>` is read past (438), so the verb after it decides."""
    734-    args = list(args)
    735-    while args[:1] == ["-c"]:
    736-        if len(args) < 2 or "=" not in args[1]:
    737-            return "write"
    738-        args = args[2:]
    739-    if not args:
    740-        return "write"
    741-    verb, rest = args[0], args[1:]
    742-    if verb in ("show", "rev-parse", "cat-file") and any(a.startswith(":") for a in rest):
    743-        return "pass"  # `:<path>` and `:<n>:<path>` name the index's entry
    744-    if verb in _GIT_KEPT:
    745-        return "keep"
    746-    if verb in _GIT_PASSED:
    747-        return "pass"
    748-    if verb == "diff":
    749-        named = rest[: rest.index("--")] if "--" in rest else rest
    750-        revisions = [a for a in named if not a.startswith("-")]
    751-        two = len(revisions) == 2 and not any(".." in r for r in revisions)
    752-        return "keep" if two and "--cached" not in named else "pass"

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()
    old_e = '''    out = {"change": name, "state": "ejected", "reason": reason, "cause": cause, "undo": None,
               "problems": []}  # fmt: skip
        undo, why = _put_back(tree, folder, mine, state.get("began"))
        if why:'''
    new_e = '''    out = {"change": name, "state": "ejected", "reason": reason, "cause": cause, "undo": None,
               "edits": None, "problems": []}  # fmt: skip
        undo, why, edits = _put_back(
            tree, folder, mine, state.get("began"), lambda: write_train(main, state)
        )
        if why:'''
    assert s.count(old_e) == 1
    s = s.replace(old_e, new_e)
    old = '''        factory.landing._write_train_record(tree, folder, state, name)
            factory.landing._amend_record(tree, folder)
        first = train_live(state)[0] == name'''
    new = '''        factory.landing._write_train_record(tree, folder, state, name)
            if problem := _amend_left(tree, folder):
                out["problems"].append(problem)
        first = train_live(state)[0] == name'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''    out.update(undo=undo, head=(factory._git(tree, "rev-parse", "HEAD") or "")[:12])
        return factory.emit(out)'''
    new = '''    out.update(undo=undo, edits=edits, head=(factory._git(tree, "rev-parse", "HEAD") or "")[:12])
        return factory.emit(out)


    def _amend_left(tree: Path, folder: Path) -> str | None:
        """An eject's or a stop's amend of its own records after the put-back (634 R1), leaving what
        is uncommitted outside the folder where it is (R9): what git said, or None."""
        left = factory.landing._stray_paths(tree, folder) or []
        return factory.landing._amend_record(tree, folder, leave=left)'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''        undo, why = _put_back(tree, folder, mine, state.get("began"))
            if why:
                problems.append(f"couldn't put {name} back: {why}")'''
    new = '''        undo, why, edits = _put_back(
                tree, folder, mine, state.get("began"), lambda: write_train(main, state)
            )
            if why:
                problems.append(f"couldn't put {name} back: {why}")'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''            if problem := _record_ejection(folder, "stop", state.get("began")):
                    problems.append(f"{name}: {problem}")
                factory.landing._amend_record(tree, folder)
            entry = {"change": name, "undo": undo,'''
    new = '''            if problem := _record_ejection(folder, "stop", state.get("began")):
                    problems.append(f"{name}: {problem}")
                if problem := _amend_left(tree, folder):
                    problems.append(f"{name}: {problem}")
            entry = {"change": name, "undo": undo, "edits": edits,'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/train.py plugins/factory/scripts/landing.py tests/test_train.py && uv run --group dev ruff check plugins/factory/scripts/train.py plugins/factory/scripts/landing.py tests/test_train.py
Exit: 1
Output:
    3 files left unchanged
    SIM102 Use a single `if` statement instead of nested `if` statements
        --> plugins/factory/scripts/landing.py:3347:5
         |
    3345 |           return "HEAD isn't the landing's commit, so its record has nothing to be amended into"
    3346 |       staged = [p for xy, p in entries if p in leave and xy[0] not in " ?"]
    3347 | /     if dirty and staged:
    3348 | |         if _git_run(root, ["--literal-pathspecs", "restore", "--staged", "--", *staged]).returncode:
         | |____________________________________________________________________________________________________^
    3349 |               return f"git couldn't unstage {', '.join(staged)}, which the amend must leave out"
    3350 |       if message:
         |
    help: Combine `if` statements using `and`

    Found 1 error.

### Call 23

Command:
    uv run --group dev ruff check plugins/factory/scripts/train.py plugins/factory/scripts/landing.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/ tests/test_train.py && uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_train.py -k "put_back or left_edits or amend_record_leaves or refused_reset or reads_the_record or carries_a_stopped or done_and_left or cannot_carry" 2>&1 | grep -E "^(E  |FAILED|[0-9]+ (passed|failed))|^>" | head -40
Exit: 0
Stages: 1 0 0
Output:
    E           TypeError: _round_diffs() takes 5 positional arguments but 6 were given
    >       code, out = _run(capsys, factory.train.cmd_train, root, eject=bb.name)
    >           patches, why = _round_diffs(tree, folder, rounds, back, Path(tmp), (diff, left))
    E           TypeError: _round_diffs() takes 5 positional arguments but 6 were given
    >       code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    >           patches, why = _round_diffs(tree, folder, rounds, back, Path(tmp), (diff, left))
    E           TypeError: _round_diffs() takes 5 positional arguments but 6 were given
    >       root, trees, readings = _round_called(tmp_path, capsys, marshal)
    >           patches, why = _round_diffs(tree, folder, rounds, back, Path(tmp), (diff, left))
    E           TypeError: _round_diffs() takes 5 positional arguments but 6 were given
    FAILED tests/test_train.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit
    FAILED tests/test_train.py::test_a_put_back_keeps_the_train_s_patches - TypeE...
    FAILED tests/test_train.py::test_a_put_back_that_cannot_carry_them_refuses - ...
    FAILED tests/test_train.py::test_a_put_back_reads_the_record_s_refusal - Type...
    FAILED tests/test_train.py::test_an_eject_carries_a_stopped_round_s_edits - T...
    FAILED tests/test_train.py::test_a_put_back_carries_done_and_left_rounds_together
    FAILED tests/test_train.py::test_left_edits_that_cannot_apply_refuse_naming_them
    FAILED tests/test_train.py::test_a_refused_reset_gives_the_edits_back - TypeE...
    FAILED tests/test_train.py::test_a_put_back_lands_the_rest_without_it - TypeE...
    9 failed, 1 passed in 54.55s

### Call 24

Command:
    sed -n 606,660p plugins/factory/scripts/train.py
Exit: 0
Output:
        env = {"GIT_INDEX_FILE": str(tmp / "index")}
        git = factory.landing._git_run
        named = ", ".join(f"patch-{k}" for k, _ in out) or "none"
        if git(tree, ["read-tree", back], env=env).returncode:
            return [], f"git couldn't read {back[:12]} to carry patch rounds {named} onto"
        for k, path in out:
            done = git(tree, ["apply", "--cached", "--3way", str(path)], env=env)
            if done.returncode:
                said = (done.stderr or done.stdout).strip()[-300:]
                return [], (f"the train's patch rounds ({named}) won't apply to its pre-train commit "
                            f"{back[:12]}: patch-{k}: {said}")  # fmt: skip
        if diff is not None:
            done = git(tree, ["apply", "--cached", "--3way", str(diff)], env=env)
            if done.returncode:
                said = (done.stderr or done.stdout).strip()[-300:]
                return [], (f"the edits left uncommitted outside its folder ({', '.join(paths)}) "
                            f"won't apply to its pre-train commit {back[:12]}: {said}: discard or "
                            f"change them in {tree}, then run train --eject {folder.name[:3]} "
                            "again")  # fmt: skip
        return out, None

### Call 25

Command:
    uv run --group dev ruff check plugins/factory/scripts/train.py plugins/factory/scripts/landing.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/ tests/test_train.py && uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_train.py -k "put_back or left_edits or amend_record_leaves or refused_reset or reads_the_record or carries_a_stopped or done_and_left or cannot_carry" 2>&1 | grep -E "^(E  |FAILED|[0-9]+ (passed|failed))|^>" | head -40
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ["couldn't put 002-bb back: git couldn't unstage the edits outside its folder; the edits outside its folder (bb.txt) are kept in tree 27db9f1d062c65393a263397bbb4a91c90dfddbc"]
    E       assert not ["couldn't put 002-bb back: git couldn't unstage the edits outside its folder; the edits outside its folder (bb.txt) are kept in tree 27db9f1d062c65393a263397bbb4a91c90dfddbc"]
    >           assert any(refused in p for p in out["problems"]), (way, out)
    E           AssertionError: ('eject', {'change': '002-bb', 'state': 'ejected', 'reason': 'the gate failed on the stack up to 002-bb (exit 1), in 002-bb/build/land-1.gate.md', 'cause': 'gate', ...})
    E           assert False
    E            +  where False = any(<generator object test_a_put_back_reads_the_record_s_refusal.<locals>.<genexpr> at 0x105148040>)
    >       assert (code, out["state"]) == (0, "ejected"), out
    E       AssertionError: {'change': '002-bb', 'state': 'refused', 'reason': "002-bb's patch round 1 stopped: the gate was red 3 times; 1 patch round in this train (patch-1): /sdlc-factory:build 002", 'cause': 'patch', ...}
    E       assert (1, 'refused') == (0, 'ejected')
    E
    E         At index 0 diff: 1 != 0
    E         Use -v to get more diff
    >       assert code == 0 and not out["problems"], out
    E       AssertionError: {'state': 'stopped', 'reason': 'the train was stopped', 'put_back': [{'change': '001-aa', 'undo': None, 'edits': None, 'head': 'd6332400b80a'}], 'left_proposed': [], ...}
    E       assert (0 == 0 and not ["couldn't put 002-bb back: git couldn't unstage the edits outside its folder; the edits outside its folder (bb.txt) are kept in tree ac5cbad9d68b465c0956c69a95fc1685794cc6de"])
    FAILED tests/test_train.py::test_a_put_back_keeps_the_train_s_patches - Asser...
    FAILED tests/test_train.py::test_a_put_back_reads_the_record_s_refusal - Asse...
    FAILED tests/test_train.py::test_an_eject_carries_a_stopped_round_s_edits - A...
    FAILED tests/test_train.py::test_a_put_back_carries_done_and_left_rounds_together
    4 failed, 6 passed in 49.39s

### Call 26

Command:
    cd "$(mktemp -d)" && git init -q && echo a > a && git add a && git -c user.email=t@t -c user.name=t commit -qm a && echo b >> a && git add a && git --literal-pathspecs restore --staged --ignore-unmatch -- a; echo "exit $?"; git status --short
Exit: 0
Output:
        --[no-]progress       force progress reporting
        -m, --[no-]merge      perform a 3-way merge with the new branch
        --[no-]conflict <style>
                              conflict style (merge, diff3, or zdiff3)
        -2, --ours            checkout our version for unmerged files
        -3, --theirs          checkout their version for unmerged files
        -p, --[no-]patch      select hunks interactively
        -U, --unified <n>     generate diffs with <n> lines context
        --inter-hunk-context <n>
                              show context between diff hunks up to the specified number of lines
        --[no-]ignore-skip-worktree-bits
                              do not limit pathspecs to sparse entries only
        --[no-]pathspec-from-file <file>
                              read pathspec from file
        --[no-]pathspec-file-nul
                              with --pathspec-from-file, pathspec elements are separated with NUL character

    exit 129
    M  a
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/634-put-back-keeps-a-stopped-rounds-edits

### Call 27

Command:
    cd "$(mktemp -d)" && git init -q && echo a > a && git add a && git -c user.email=t@t -c user.name=t commit -qm a && echo b >> a && echo n > new && git add a new && git --literal-pathspecs reset -q -- a new gone; echo "exit $?"; git status --short; git --literal-pathspecs restore --staged -- a gone; echo "restore exit $?"
Exit: 0
Output:
    exit 0
     M a
    ?? new
    error: pathspec 'gone' did not match any file(s) known to git
    restore exit 1
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/634-put-back-keeps-a-stopped-rounds-edits

### Call 28

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_train.py -k "put_back or left_edits or amend_record_leaves or refused_reset or reads_the_record or carries_a_stopped or done_and_left or cannot_carry" 2>&1 | grep -E "^(E  |FAILED|[0-9]+ (passed|failed))|^>" | head -40
Exit: 0
Stages: 0 0 0
Output:
    10 passed in 50.92s

### Call 29

Command:
    grep -n "train patches in place" plugins/factory/README.md; grep -n "put back\|put-back\|puts it back\|running one\|left where" plugins/factory/README.md | head -30
Exit: 0
Stages: 0 0
Output:
    157:  at `stage: plan`): your own session, usually a long-running one in the main checkout, which you
    273:  ways on, nothing put back. A close that would ask about another deploy or cleanup than your yes
    346:  changed a path the lower's changed too is set aside (`train --aside`, its code put back) and
    361:  change puts it back at its commit as it was before the train, its landing records back in its
    363:  `--eject` refuses and `--stop` says so, the branch left where it was); a done patch round on it is
    366:  put-back keeps it. A train state written before this held a fix the landing no longer makes:
    1030:and at `stage: shipped` for a change a train put back. While a landing train still has the change
    1045:its paths in the landing's `unreviewed` signal, on a change a train put back too, until its landing
    1047:of the change, or, for a change a train put back, amends it into the landing commit. A round
    1526:                                commit, or an amend of a put-back change's
    2189:  `take-notes`, read by the spec-writer, and put back by core's `drop` for each seed the register
    2190:  still holds (on GitHub issues, its issue still holds them, so none is put back). The factory's

### Call 30

Command:
    sed -n 335,372p plugins/factory/README.md
Exit: 0
Output:
      landing showed (a sensitive or irreversible path, what a close runs, a skill's case, an open or
      raised decision). Autopilot's train never patches: it ejects a gate's fault and stops on kept
      lines. A change ejected because its landing review kept changes is built again by
      a patch round (below): `/sdlc-factory:build NNN` offers the kept lines, and its next landing is
      never clear until a done patch round names them (an `unbuilt` signal). The same holds
      for an answer the build doesn't follow, a fix an earlier landing carried
      (`runs/land-fix-carried`), a running patch round, whose signal says to wait for it, and one that
      stopped. A train that ejects or stops a
      change puts it back at its commit as it was before the train, its landing records back in its
      folder and the code of each round the train patched carried onto it (where that won't apply,
      `--eject` refuses and `--stop` says so, the branch left where it was); a done patch round on it is
      amended into that commit (`Patched (patch-<k>): …`) when
      the next train names `commit` for it, before the train records its pre-train commit, so a later
      put-back keeps it. A train state written before this held a fix the landing no longer makes:
      its reading stops, naming it, and `train --stop` carries it for a patch round. A
      landing command's refusal (a stray file, a refused commit) stops the train at that change; a
      rerun after you fix the cause in its worktree goes on at the step that refused, with no
      ejection and no new question, and a rerun with nothing in its worktree changed reads it as an
      ejection, saying so, and leaves the change out. Answer
      `yes, with a change` and name a change and one of `breaking`, `minor`, `patch` or `none`, and it

### Call 31

Command:
    uv run --quiet --script scripts/sdlc.py accept 634 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "34e9f168f018f6800fd50a45794a6826ebe3c533",
      "problems": [],
      "warnings": []
    }

### Call 32

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_put_back_reads_the_record_s_refusal 2>&1 | grep -E "^(E  |[0-9]+ (passed|failed))" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '002-bb', 'state': 'ejected', 'reason': 'the gate failed on the stack up to 002-bb (exit 1), in 002-bb/build/land-1.gate.md', 'cause': 'gate', ...}
    E       assert (0 == 1)
    1 failed in 4.32s

### Call 33

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_put_back_reads_the_record_s_refusal 2>&1 | grep -E "^(E  |[0-9]+ (passed|failed))" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ('eject', {'change': '002-bb', 'state': 'ejected', 'reason': 'the gate failed on the stack up to 002-bb (exit 1), in 002-bb/build/land-1.gate.md', 'cause': 'gate', ...})
    E           assert False
    E            +  where False = any(<generator object test_a_put_back_reads_the_record_s_refusal.<locals>.<genexpr> at 0x10c4e3c60>)
    1 failed in 7.16s

### Call 34

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_put_back_keeps_the_train_s_patches 2>&1 | grep -E "^(E  |[0-9]+ (passed|failed))" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: kept
    E       assert 'bb\n' == 'bb\nmid-round\n'
    E
    E           bb

### Call 35

Command:
    uv run --group dev pytest -q tests/test_train.py::test_an_eject_carries_a_stopped_round_s_edits 2>&1 | grep -E "^(E  |[0-9]+ (passed|failed))" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: the stopped round's edit alone
    E       assert 'A  .sdlc/wor...land-train.md' == 'M bb.txt'
    E
    E         + A  .sdlc/work/002-bb/build/land-1.gate.md

### Call 36

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_put_back_keeps_the_train_s_patches 2>&1 | grep -E "^(E  |[0-9]+ (passed|failed))" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'bb\nmid-round' == 'bb'
    E
    E         - bb
    E         + bb

### Call 37

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_put_back_carries_done_and_left_rounds_together 2>&1 | grep -E "^(E  |[0-9]+ (passed|failed))" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'state': 'stopped', 'reason': 'the train was stopped', 'put_back': [{'change': '001-aa', 'undo': None, 'edits': None, 'head': 'e48ea695198e'}], 'left_proposed': [], ...}
    E       assert (0 == 0 and not ["couldn't put 002-bb back: git reset --keep 5e5140579bac refused: error: Entry 'bb.txt' not uptodate. Cannot merge.\n...0fadd6a55a21896805'.; the edits outside its folder (bb.txt) are kept in tree 3b5da0b7d40
    1 failed in 4.08s

### Call 38

Command:
    uv run --group dev pytest -q tests/test_train.py::test_left_edits_that_cannot_apply_refuse_naming_them 2>&1 | grep -E "^(E  |[0-9]+ (passed|failed))" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: couldn't put 002-bb back: the edits outside its folder won't apply again: Applied patch to 'README.md' with conflicts.
    E         U README.md; the edits outside its folder (README.md) are kept in tree 0d76c9b2ef98f86d6b3f554270f8bb14106e5d54
    E       assert ('README.md' in "couldn't put 002-bb back: the edits outside its folder won't apply again: Applied patch to 'README.md' with conflicts.\nU README.md; the edits outside its folder (README.md) are kept in tree 0d76c9b2ef98f86d6
    1 failed in 3.61s

### Call 39

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_refused_reset_gives_the_edits_back 2>&1 | grep -E "^(E  |[0-9]+ (passed|failed))" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [None, None]
    E       assert (None)
    1 failed in 4.10s

### Call 40

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_refused_reset_gives_the_edits_back 2>&1 | grep -E "^(E  |[0-9]+ (passed|failed))" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-2322/test_a_refused_reset_gives_the0/host/.claude/worktrees/002-bb/new.txt'
    1 failed in 4.05s

### Call 41

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_refused_reset_gives_the_edits_back 2>&1 | grep -E "^(E  |[0-9]+ (passed|failed))" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: given back byte for byte
    E       assert {'bb.txt': b'...ew.txt': None} == {'bb.txt': b'...xt': b'new\n'}
    E
    E         Differing items:

### Call 42

Command:
    uv run --group dev pytest -q tests/test_train.py::test_an_eject_carries_a_stopped_round_s_edits 2>&1 | grep -E "^(E  |[0-9]+ (passed|failed))" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '002-bb', 'state': 'ejected', 'reason': "002-bb's patch round 1 stopped: the gate was red 3 times; 1 patch round in this train (patch-1): /sdlc-factory:build 002", 'cause': 'patch', ...}
    E       assert [] == ['bb.txt']
    E
    E         Right contains one more item: 'bb.txt'

### Call 43

Command:
    uv run --group dev pytest -q tests/test_train.py::test_amend_record_leaves_what_it_is_told_to 2>&1 | grep -E "^(E  |[0-9]+ (passed|failed))" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       assert "uncommitted outside the change's folder: lone.txt" is None
    E        +  where "uncommitted outside the change's folder: lone.txt" = <function _amend_record at 0x10bb54900>(PosixPath('<tmp>/pytest-of-<user>/pytest-2325/test_amend_record_leaves_wha
    1 failed in 0.79s

### Call 44

Command:
    git diff --stat && uv run --group dev ruff check plugins/factory/scripts/ tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/ tests/test_train.py && uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_train.py -k "put_back or left_edits or amend_record_leaves or refused_reset or reads_the_record or carries_a_stopped or done_and_left or cannot_carry or pair_ends_on_every_way_out" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
     plugins/factory/README.md          |   6 +-
     plugins/factory/scripts/landing.py |  42 +++++--
     plugins/factory/scripts/train.py   | 198 ++++++++++++++++++++++++++----
     tests/test_train.py                | 245 ++++++++++++++++++++++++++++++++++++-
     4 files changed, 450 insertions(+), 41 deletions(-)
    All checks passed!
    12 files already formatted
    ..............                                                           [100%]
    14 passed in 74.01s (0:01:14)

### Call 45

Command:
    git grep -n "moved_undo\|put_back\b\|\`undo\`" -- README.md docs plugins/factory/README.md plugins/factory/skills scripts plugins/factory/scripts | grep -v "^plugins/factory/scripts/train.py:.*def \|tests/" | head -30
Exit: 0
Stages: 0 0 0
Output:
    scripts/board.py:618:    entry["put_back"] = rec["stage"] == "shipped" and read(
    scripts/board.py:619:        "its branch", lambda: sdlc.put_back(home, name, trunk), False
    scripts/board.py:1370:    if not (stage == "test" or stage == "shipped" and entry.get("put_back")):
    scripts/board.py:1510:            if entry.get("put_back")
    scripts/closing.py:983:            staged, put_back = {}, None
    scripts/closing.py:985:            staged, put_back, why = _register_beside(main, branch, register, plan)
    scripts/closing.py:998:            if put_back is not None:
    scripts/closing.py:999:                put_back()
    scripts/closing.py:1026:    put_back, why the working copy was left as it was)`."""
    scripts/closing.py:1029:    put_back, why = None, "; ".join(beside["refusals"])
    scripts/closing.py:1031:        put_back, why = register.write(main, beside)
    scripts/closing.py:1032:    return staged, put_back, why
    scripts/register_file.py:19:- `write(home, plan)`: make the plan the current register: `(undo, None)`, `undo` putting back what
    scripts/register_github.py:50:  it renames nothing and stops at such an id, naming both comments. `undo` does nothing: a filed
    scripts/retro.py:8348:        put_back = None
    scripts/retro.py:8350:            put_back, why = register.write(home, plan)
    scripts/retro.py:8364:            if put_back is not None and "commit" not in report["done"]:
    scripts/retro.py:8365:                put_back()
    scripts/sdlc.py:8181:def put_back(home: Path, branch: str, trunk: str | None) -> bool:
    scripts/sdlc.py:9262:    (`put_back`): the factory's step, ahead of the landing it stopped; None with none running.

### Call 46

Command:
    sed -n 60,100p plugins/factory/skills/land/steps.md; git grep -n "train --stop\|--eject" -- plugins/factory/skills | head -20; grep -n "eject\|--stop" plugins/factory/scripts/train.py | sed -n 1,5p; sed -n 1,60p plugins/factory/scripts/train.py | grep -n "put back\|eject\|stop" 
Exit: 0
Stages: 0 0
Output:
    plugins/factory/skills/land/resume.md:86:  for that, run `factory.py accept <NNN>` instead of the `--eject`, as `SKILL.md`'s Step 3 says,
    plugins/factory/skills/land/resume.md:95:  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --stop
    plugins/factory/skills/land/resume.md:106:  `leave <NNN> out`, the `train --eject <NNN>` above; `stop the train`, the `train --stop` above,
    plugins/factory/skills/land/resume.md:115:  `train --stop` leaves a proposed change as it is, out of the train, naming `/sdlc:close <NNN>`
    plugins/factory/skills/land/resume.md:116:  (its `left_proposed`), and `train --eject` refuses one.
    plugins/factory/skills/land/steps.md:75:  train (`train --eject <NNN>`): its branch goes back to its pre-train commit (`git reset --keep`;
    4:(`cmd_train()`, its `--begin`, `--eject`, `--stop`, `--run` and `--cancel`) and `resolve`
    18:`MERGE_EVERY` seconds for up to `MERGE_WAIT`, then stops at, exit 0; `--eject` refuses it and
    19:`--stop` leaves it as it is.
    25:(`build_due()`). A red tip is bisected by prefix, and the change at fault ejected (`--eject`) back
    41:The branches move only by `resolve --onto`, `land --close`, `--eject` and `--stop`, each printing
    4:(`cmd_train()`, its `--begin`, `--eject`, `--stop`, `--run` and `--cancel`) and `resolve`
    18:`MERGE_EVERY` seconds for up to `MERGE_WAIT`, then stops at, exit 0; `--eject` refuses it and
    19:`--stop` leaves it as it is.
    25:(`build_due()`). A red tip is bisected by prefix, and the change at fault ejected (`--eject`) back
    41:The branches move only by `resolve --onto`, `land --close`, `--eject` and `--stop`, each printing
    42:its undo; `--stop` puts every change not landed back the same way. Nothing here commits: the
    50:life, tells its children by `TRAIN_RUN_ENV`, ejects only a gate's fault and the marshal's put-back
    51:(`RUN_EJECTS`) and stops at
    52:every step that is the person's (`RUN_STOPS`), and `--cancel` stops it between steps.

### Call 47

Command:
    sed -n 60,100p plugins/factory/skills/land/resume.md; sed -n 20,48p plugins/factory/scripts/train.py; grep -n '"--eject"\|"--stop"\|eject.*help\|stop.*help' plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
    The marshal (596): with two or more changes live, the reading names the step `marshal` where a
    fixed rule can't see across changes (the order before anything stacks, a second patch round, a
    failure pair seen before, a second resolution, a red tip before its bisect); the reply is read,
    checked (`marshal_check()`) and acted on or fallen back from at the next reading
    (`_settle_call()`), never by the agent, which only rules. Beside its ruling it may add a change
    that became ready since the train began (604): checked (`addition_refusal()`), joined on top, where
    it lands `by=auto` and waits above a red tip until that red is settled (`_gating()`), or proposed
    for the next landing, or refused; one refused before its commit leaves the train (`_unjoin()`).

    The branches move only by `resolve --onto`, `land --close`, `--eject` and `--stop`, each printing
    its undo; `--stop` puts every change not landed back the same way. Nothing here commits: the
    commit, and every amend, is `landing.py`'s, the factory's one place that commits, through
    `sdlc.py`'s own `ship` and `close`, reached as `factory.landing.<name>`; `resolve --continue`
    replays a change's own commits onto its new base, as `git rebase` does.

    The loop: `train --run` takes the steps `train` names, each through the command the land skill
    ran, a subprocess of `factory.FACTORY_SCRIPT`, never this file, which has no path of its own; it
    16389:    arg("--eject", metavar="NNN", help="put the change at fault back, and go on"),
    16390:    arg("--stop", action="store_true", help="put every unlanded change back"),

### Call 48

Command:
    grep -n "def cmd_train" plugins/factory/scripts/train.py; awk 'NR>=700 && NR<=820' plugins/factory/scripts/train.py | grep -n "eject\|stop" | head
Exit: 0
Stages: 0 0 0
Output:
    663:def cmd_train(
    1:    `--run` takes the steps itself until `done` or a stop (`_run_loop()`), holding the run lock;
    2:    `--cancel` asks a running loop to stop after the step in flight. While a loop runs, `--run`,
    3:    `--begin`, `--eject` and `--stop` refuse and the plain reading says `running`, writing
    7:    return _train_command(root, begin, by, eject, stop, run, cancel, impacts, patch, aside)
    14:    eject: str | None = None,
    15:    stop: bool = False,
    30:        if begin or eject or stop or run or patch or aside:
    39:        if eject or stop or patch or aside:
    46:    if eject:
    47:        return _train_eject(main, state, eject)

### Call 49

Command:
    sed -n 663,700p plugins/factory/scripts/train.py | grep -n "eject\|--stop\|undo"
Exit: 0
Stages: 0 0
Output:
    5:    eject: str | None = None,
    24:    `gate` (`gate <NNN> --land`, at the tip or a bisected prefix), `eject` (`train --eject <NNN>`,
    29:    `stop` (`train --stop`, with its `reason`) or `done`. A patch round's steps (581) are
    33:    `--eject` puts the change at fault back at its pre-train commit, its records and the reason
    36:    and the rest re-stack; `--stop` puts every change not landed back, each such fix carried the

### Call 50

Command:
    sed -n 693,704p plugins/factory/scripts/train.py
Exit: 0
Output:
        running round's, the upper's of a pair under `with`, and `patch-aside` (`train --aside <NNN>`,
        614 R8).
        `--eject` puts the change at fault back at its pre-train commit, its records and the reason
        amended in (its kept resolution with them on a gate's fault, removed on any other, and an
        unmade fix a state from before 456 stored carried, `runs/land-fix-carried`, 400 R2, 456 R21),
        and the rest re-stack; `--stop` puts every change not landed back, each such fix carried the
        same way, and ends the train (R11).
        `--run` takes the steps itself until `done` or a stop (`_run_loop()`), holding the run lock;
        `--cancel` asks a running loop to stop after the step in flight. While a loop runs, `--run`,
        `--begin`, `--eject` and `--stop` refuse and the plain reading says `running`, writing
        nothing, but in the loop's own children (`TRAIN_RUN_ENV`). Each call keeps git's answers for
        itself alone (`factory.memo_call`, 310, 388 R1): each fact asked once, nothing kept past its

### Call 51

Command:
    sed -n 18,32p plugins/factory/scripts/train.py; git grep -n "resume.md" -- tests | head -5
Exit: 0
Stages: 0 0
Output:
    `MERGE_EVERY` seconds for up to `MERGE_WAIT`, then stops at, exit 0; `--eject` refuses it and
    `--stop` leaves it as it is.

    The tip's gate: the base branch's gate runs once, at the tip (`gate --land`, `train_gating()`), but
    a change alone on the base whose round gate passed on the tree that lands reuses that gate, or runs
    `[commands] land_rest`, what its round check left out (`reusable_gate()`, the one rule, 484), and
    the base branch's `[commands] build` runs once at the tip when a change calls for it
    (`build_due()`). A red tip is bisected by prefix, and the change at fault ejected (`--eject`) back
    to its pre-train commit by `git reset --keep`, its landing records amended into its commit first
    through `factory.landing._amend_record()`, and what is left uncommitted outside its folder kept
    uncommitted on top or, where it won't apply there, nothing moved (`_put_back()`, 634). Where the
    base branch names `[commands]
    bisect_check`, a bisected prefix runs it in `check`'s place, told the tip's red record
    (`bisect_for()`, 564); its verdict counts only below the tip and for the red it was told, and its
    pass never covers a change (`covers()`), so the tip, and whatever lands, is gated by `check`.
    tests/test_retro.py:876:        "cases.md", "pr.md", "resume.md", "steps.md"
    tests/test_skills.py:60:    `train --begin` (632 R1); `resume.md`'s stops before *When the harness says the loop has
    tests/test_skills.py:62:    `steps.md`'s steps (615) before `resume.md`'s pointer."""
    tests/test_skills.py:71:    resume = (skill.parent / "resume.md").read_text(encoding="utf-8")

### Call 52

Command:
    git grep -n "put_back_from\|\"edits\"" -- docs README.md plugins/factory/README.md; git grep -n "TRAIN_STATE\b.*keys\|\`pre\`.*\`moved\`\|\"moved\"" -- plugins/factory/README.md docs | head
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 53

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1 && uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_land.py tests/test_modules.py tests/test_skills.py 2>&1 | tail -2
Exit: 0
Stages: 1 0
Output:
    All checks passed!
    524 files already formatted
    FAILED tests/test_modules.py::test_the_line_between_landing_and_its_modules_holds[train]
    1 failed, 1266 passed in 245.87s (0:04:05)

### Call 54

Command:
    uv run --group dev pytest -q "tests/test_modules.py::test_the_line_between_landing_and_its_modules_holds[train]" 2>&1 | grep -E "^E  " | head -10; grep -n "def test_the_line_between_landing_and_its_modules_holds" -A30 tests/test_modules.py | head -45
Exit: 0
Stages: 0 0
Output:
    958-    for name, node in _functions(landing).items():
    959-        if name not in _reached_in(module_tree, "landing") or name in by_factory:
    960-            continue
    961-        if not any(name in _named(n) for n in landing.body if n is not node):
    962-            should_move.append(name)
    963-    assert not should_move, f"only {module.name} calls these; they should move: {should_move}"
    964-    stayed = sorted((_reached_in(landing, modvar) & set(_functions(module_tree))) - names)
    965-    assert not stayed, f"landing.py calls these in {module.name}; they should stay: {stayed}"
    966-
    967-
    968-def test_no_name_is_defined_twice_across_the_split() -> None:
    969-    """500 R7: neither new module defines a top-level name `factory.py`, `landing.py` or the other
    970-    new module defines, the binding aside, so no alias keeps an old reach working while the code
    971-    calls another copy."""
    972-    for module, other in ((TRAIN_PY, PATCH_PY), (PATCH_PY, TRAIN_PY)):
    973-        elsewhere = set().union(*(_defined(_tree(p)) for p in (FACTORY_PY, LANDING_PY, other)))
    974-        both = (_defined(_tree(module)) & elsewhere) - {"factory"}
    975-        assert not both, f"{module.name} defines these again: {sorted(both)}"
    976-    # 616 R19: nor does `tuning.py` define one `factory.py`, a module bound beside it or the
    977-    # records' reader defines.

### Call 55

Command:
    grep -n "factory.landing._stray_paths" plugins/factory/scripts/train.py
Exit: 0
Output:
    440:    left = factory.landing._stray_paths(tree, folder)
    2572:    left = factory.landing._stray_paths(tree, folder) or []

### Call 56

Command:
    sed -n 3290,3305p plugins/factory/scripts/landing.py && sed -n 428,436p plugins/factory/scripts/train.py
Exit: 0
Output:
        through `_git()`, whose strip takes a leading space. None when git fails."""
        return factory._git_z(root, *args)


    def _counted_dirty(root: Path, folder: Path, entries: list[tuple[str, str]]) -> list[str]:
        """The paths `entries` (`_status_entries()`) name as uncommitted in worktree `root`, but an
        untracked one outside change `folder` that the base branch ignores (`_base_ignored()`, 405):
        it can never land, and stays where it is. A tracked one always counts."""
        ignored = _base_ignored(root, untracked_outside(entries, root, folder))
        return [p for xy, p in entries if not (xy == "??" and p in ignored)]

        diff checked to apply after the done rounds', the undo (`put_back_from`) written by `save`
        before anything moves, the paths cleared for the reset and the carry and applied again after,
        and written back from their tree where git refuses a step between (`_give_back()`)."""
        if factory._rebasing(tree):
            factory._git(tree, "rebase", "--abort")
        if began and (why := factory.patch_round.stop_train_round(tree, folder, PUT_BACK_WHY)):
            return None, why, None
        head = factory._git(tree, "rev-parse", "HEAD") or ""
        back = _back_to(mine)

### Call 57

Command:
    uv run --group dev ruff check plugins/factory/scripts/ && uv run --group dev ruff format --check plugins/factory/scripts/ | tail -1 && uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_modules.py 2>&1 | tail -1 && uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_train.py -k "put_back or left_edits or amend_record_leaves or refused_reset or reads_the_record or carries_a_stopped or done_and_left or cannot_carry or pair_ends_on_every_way_out" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    11 files already formatted
    210 passed in 32.72s
    14 passed in 73.55s (0:01:13)

### Call 58

Command:
    git grep -n "never put back\|left where they are" -- plugins/factory/README.md plugins/factory/skills docs README.md tests/test_train.py plugins/factory/scripts/train.py plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    plugins/factory/scripts/patch_round.py:832:    puts the change back (581 R15): its edits are left where they are. Why it couldn't, or None."""

### Call 59

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 634 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 5.403 tests/test_register_edits.py
    remote-gate-time 7.068 tests/test_registry.py
    remote-gate-time 42.939 tests/test_remote_gate.py
    remote-gate-time 0.066 tests/test_run_records.py
    remote-gate-time 23.881 tests/test_sdlc.py
    remote-gate-time 0.374 tests/test_session_temp.py
    remote-gate-time 1.117 tests/test_ship_ledger.py
    remote-gate-time 3.462 tests/test_ship_marker.py
    remote-gate-time 896.436 tests/test_train.py
    remote-gate-time 3.502 tests/test_work_folder.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_train.py::test_the_step_memos_change_no_step - AssertionError: 548 git processes
    Remote gate red (red at gate (1): pytest): run 52110231459
    634-put-back-keeps-a-stopped-rounds-edits: the remote gate warns: the gate mirror's Actions budget runs out in about 0.2 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $163 would carry it there

### Call 60

Command:
    grep -n "def test_the_step_memos_change_no_step" -A60 tests/test_train.py | grep -n "git processes\|548\|<=\|budget\|limit\|eject\|stop" | head -20
Exit: 0
Stages: 0 0 0
Output:
    2:6658-    """326 R5: a train that stacks, gates, bisects and ejects, driven to `done` once with
    5:6661-    those steps: the tip is red, `aa` alone is green, and `bb` is ejected (339).
    8:6664-    `TRAIN_GIT_BOUND` git processes, every in-process step's and `sdlc.py` call's counted."""
    31:6687-        assert any(r.get("next") == "eject" for r in readings), "the train ejects bb"
    33:6689-    assert len(calls) <= TRAIN_GIT_BOUND, f"{len(calls)} git processes"

### Call 61

Command:
    grep -n "TRAIN_GIT_BOUND =" -B8 -A2 tests/test_train.py; git log --oneline -5 -S"TRAIN_GIT_BOUND = " -- tests/test_train.py
Exit: 0
Output:
    6644-# Counted on `test_the_step_memos_change_no_step`'s memo-on run since 416. 515 on the base branch
    6645-# before 558, at the bound; 532 with its reading of the base branch's `[register] backend`, one
    6646-# `show` a command (`base_config()`) and the factory's own where no other reader asked, the bound
    6647-# that exactly (558's notes.md). 531 on the stack before 598; 539 with its reading of the base
    6648-# branch's `round_check` and `round_remote` in every `load_config()` (the wide room), 533 once that
    6649-# reading is kept a commit a process (`_base_file()`) and shown with the argv the base's other
    6650-# readers give, the bound that exactly. 546 with the marshal's plan and its call on the red tip
    6651-# (596), each reply read and its checked record vouched, the bound that exactly.
    6652:TRAIN_GIT_BOUND = 546
    6653-
    6654-
    71fa08fd Cache repeated git reads per command

### Call 62

Command:
    grep -n "_amend_left(tree, folder)" plugins/factory/scripts/train.py
Exit: 0
Output:
    2557:        if problem := _amend_left(tree, folder):
    2597:            if problem := _amend_left(tree, folder):

### Call 63

Command:
    uv run --group dev ruff check plugins/factory/scripts/ && uv run --group dev ruff format --check plugins/factory/scripts/ | tail -1 && uv run --group dev pytest -q tests/test_train.py::test_the_step_memos_change_no_step 2>&1 | grep -E "^E  .*git processes|passed|failed"
Exit: 0
Stages: 1 0
Output:
    All checks passed!
    11 files already formatted
    E       AssertionError: 547 git processes
    1 failed in 7.62s

### Call 64

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_train.py -k "step_memos_change_no_step or put_back or left_edits or amend_record_leaves or refused_reset or reads_the_record or carries_a_stopped or done_and_left or cannot_carry or pair_ends_on_every_way_out" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    15 passed in 95.93s (0:01:35)

### Call 65

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 634 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    634-put-back-keeps-a-stopped-rounds-edits: the remote gate warns: the gate mirror's Actions budget runs out in about 0.1 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $164 would carry it there

### Call 66

Command:
    uv run --group dev pytest -q -n 1 tests/test_train.py -k "step_memos_change_no_step or put_back or left_edits or amend_record_leaves or refused_reset or reads_the_record or carries_a_stopped or done_and_left or cannot_carry or pair_ends_on_every_way_out"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...............                                                          [100%]
    15 passed in 88.89s (0:01:28)

### Call 67

Command:
    git grep -n -e "put_back_from" -e "came back uncommitted" -e "come back uncommitted" -- README.md docs plugins/factory/README.md plugins/factory/skills plugins/factory/scripts/train.py
Exit: 0
Output:
    plugins/factory/README.md:364:  round's edits, and anything else uncommitted outside the change's folder, come back uncommitted
    plugins/factory/scripts/train.py:428:    diff checked to apply after the done rounds', the undo (`put_back_from`) written by `save`
    plugins/factory/scripts/train.py:460:            mine["put_back_from"] = {"commit": head, "tree": edits, "paths": left}
    plugins/factory/skills/land/resume.md:74:  folder, come back uncommitted on the pre-train commit, never committed (the output's `edits`

### Call 68

Command:
    ! git grep -n "a change whose round left edits is never put back" -- tests docs plugins README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 69

Command:
    uv run --quiet --script scripts/sdlc.py accept 634 && git status --short
Exit: 0
Output:
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "34e9f168f018f6800fd50a45794a6826ebe3c533",
      "problems": [],
      "warnings": []
    }
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/land/resume.md
     M tests/test_train.py
    ?? .sdlc/work/634-put-back-keeps-a-stopped-rounds-edits/

