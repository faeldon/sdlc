# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2c412626-c39a-49a8-b96b-78284d9d1631
Task: build

### Call 1

Command:
    ls .sdlc/work/640-stop-names-its-own-way-on && cat .sdlc/work/640-stop-names-its-own-way-on/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Area:** a landing train's eject and stop, when a change's carried edits won't apply.
    - **Files & components:** `plugins/factory/scripts/train.py` (`_put_back()`, the carry's refusals,
      `_train_eject()`, `_train_stop()`), `plugins/factory/tests/test_train.py`, the factory README and
      `plugins/factory/skills/land/resume.md` where they quote it.
    - **Downstream:** a person reading why a train couldn't put a change back.
    - **Contracts:** `train.py` is sensitive (`[review] sensitive`); a put-back that refuses moves
      nothing (634 R7); no git call names the base branch; the undo printed is the one the train
      already records.

    ## Constraints

    - No wording a put-back prints may name a command that can't run in that state.
    - Nothing a put-back does, as against what it says, changes.

    ## Open questions
    ?? .sdlc/work/640-stop-names-its-own-way-on/
    ea91d63a Close 635-autopilot-checks-after-begin
    6272e16d Autopilot runs a change's acceptance checks once, after the train begins
    17ec5b51 Close 639-put-back-removes-inside-its-worktree

### Call 2

Command:
    grep -n "_put_back\|won't apply\|train --eject\|def _carry_rounds\|def _train_stop\|def _train_eject\|def _back_to\|reset --keep" plugins/factory/scripts/train.py | head -80
Exit: 0
Stages: 0 0
Output:
    414:def _put_back(
    418:    it, 422), `git reset --keep`, its records from the
    425:    (`_round_diffs()`, `_carry_rounds()`), checked first, so where one won't apply nothing is
    472:            why = f"git reset --keep {back[:12]} refused: {done.stderr.strip()[-300:]}"
    474:        undo = f"git reset --keep {kept}"
    484:            why = f"{why}: git reset --keep {kept[:12]} restores it"
    528:    index and the worktree, so `reset --keep` and a done round's `apply --index` find them clean
    595:            return ("the edits outside its folder won't apply again: "
    630:def _carry_rounds(tree: Path, kept: str, patches: list[tuple[int, Path]]) -> str | None:
    640:            return (f"patch round {k}'s diff won't apply: "
    704:            return [], (f"the train's patch rounds ({named}) won't apply to its pre-train commit "
    712:                        f"won't apply to its pre-train commit {back[:12]}: {said}: discard or "
    713:                        f"change them in {tree}, then run train --eject {num} again")  # fmt: skip
    740:    `gate` (`gate <NNN> --land`, at the tip or a bisected prefix), `eject` (`train --eject <NNN>`,
    999:            "from": head, "undo": f"git -C {tree} reset --keep {head}", "state": None,
    1027:def _back_to(mine: dict) -> str | None:
    2568:def _train_eject(main: Path, state: dict, ident: str) -> int:
    2593:    undo, why, edits = _put_back(
    2659:def _train_stop(main: Path, state: dict) -> int:
    2669:        undo, why, edits = _put_back(

### Call 3

Command:
    sed -n 1,40p plugins/factory/scripts/train.py && sed -n 405,730p plugins/factory/scripts/train.py && sed -n 1020,1045p plugins/factory/scripts/train.py && sed -n 2560,2720p plugins/factory/scripts/train.py
Exit: 0
Output:
    The state: `TRAIN_STATE`, in the git common dir, never in a tree, written by `write_train()`
    alone, each write a row of the train log (`run_records.TRAIN_LOG`) beside it. `train` is its one
    reader: each reading (`_train_reading()`) names the next step, one of `TRAIN_STEPS`, and writes the
    state file alone, with what it derived (a change's pre-train commit, a gate's record, a stacked
    tree that changed). Each change is committed in its worktree by `land`, then stacked on the one
    before it in `land-check`'s order by `resolve --onto`, and the changes are closed in order by
    `land --close`. Where the base branch lands through pull requests (555), that same step proposes
    each change in turn through `sdlc.py close` and finishes it once GitHub has merged it: a proposed
    change (`proposed`, `MEMBER_LIFECYCLE`) makes the reading name `wait`, which the loop reads every
    `MERGE_EVERY` seconds for up to `MERGE_WAIT`, then stops at, exit 0; `--eject` refuses it and
    `--stop` leaves it as it is.

    The tip's gate: the base branch's gate runs once, at the tip (`gate --land`, `train_gating()`), but
    a change alone on the base whose round gate passed on the tree that lands reuses that gate, or runs
    `[commands] land_rest`, what its round check left out (`reusable_gate()`, the one rule, 484), and
    the base branch's `[commands] build` runs once at the tip when a change calls for it
    (`build_due()`). A red tip is bisected by prefix, and the change at fault ejected (`--eject`) back
    ...
    </persisted-output>

### Call 4

Command:
    grep -rn "won't apply\|train --eject .* again\|pre-train commit" plugins/factory/README.md plugins/factory/skills/ docs/ README.md | head -30; grep -n "won't apply\|eject .* again" plugins/factory/tests/test_train.py | head -30
Exit: 0
Stages: 2 0
Output:
    plugins/factory/README.md:362:  folder and the code of each round the train patched carried onto it (where that won't apply,
    plugins/factory/README.md:366:  and in the output's `edits`; where they won't apply there, nothing moves, and the refusal names
    plugins/factory/README.md:369:  the next train names `commit` for it, before the train records its pre-train commit, so a later
    plugins/factory/skills/land/resume.md:70:  Its branch goes back to its pre-train commit with the reason amended in, as for a gate's
    plugins/factory/skills/land/resume.md:72:  apply to the pre-train commit, `--eject` refuses, naming the rounds, and the branch stays where
    plugins/factory/skills/land/resume.md:74:  folder, come back uncommitted on the pre-train commit, never committed (the output's `edits`
    plugins/factory/skills/land/resume.md:75:  names their tree and paths); where they won't apply there, `--eject` refuses naming each path,
    plugins/factory/skills/land/resume.md:95:- `stop`: every change not landed goes back to its pre-train commit, and the train ends; then
    plugins/factory/skills/land/steps.md:75:  train (`train --eject <NNN>`): its branch goes back to its pre-train commit (`git reset --keep`;
    ugrep: warning: plugins/factory/tests/test_train.py: No such file or directory

### Call 5

Command:
    sed -n 355,375p plugins/factory/README.md; sed -n 64,100p plugins/factory/skills/land/resume.md; grep -rln "won't apply to its pre-train" plugins/factory/tests tests | head
Exit: 0
Stages: 2 0
Output:
      new question, and the loop takes it. A change ejected for
      changes its landing review kept goes back to `/sdlc-factory:build <NNN>`, whose patch round
      builds them, then lands; otherwise the person lands it later with
      `/sdlc-factory:land <NNN>` once fixed, and `/sdlc:ship` from its worktree only where the reason
      says `ship it by hand`.
      One whose acceptance checks only ran out of time (`timed_out`, each with its limit) had a rerun
      of them first in the stop's way on, since nothing was found wrong with it. When the person asks
      for that, run `factory.py accept <NNN>` instead of the `--eject`, as `SKILL.md`'s Step 3 says,
      behind the harness's prompt, and never unasked: a check can be a paid build. Once it passes, the
      loop goes on with the change and lands it with no ejection. Timed out again, say so, and that the
      limit can be raised: `[checks] timeout` on the base branch, or a `Timeout: <seconds>` line in the
      check's section, which makes it a changed check.
    - `stop`: every change not landed goes back to its pre-train commit, and the train ends; then
      Step 4, without the loop:

      ```bash
      uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --stop
      ```
    ugrep: warning: plugins/factory/tests: No such file or directory
    tests/test_train.py

### Call 6

Command:
    grep -n "won't apply\|eject .* again\|def test.*put_back\|def test.*left\|def test.*carr\|def test.*stop" tests/test_train.py | head -60
Exit: 0
Stages: 0 0
Output:
    7477:def test_a_put_back_keeps_the_train_s_patches(tmp_path, capsys) -> None:
    7531:def test_a_put_back_that_cannot_carry_them_refuses(tmp_path, capsys) -> None:
    7532:    """581 R15: a train round whose diff won't apply to its change's pre-train commit (it rewrote
    7547:    assert "won't apply to its pre-train commit" in out["refusals"][0], out
    7551:    assert any("won't apply" in p for p in out["problems"]), out
    7563:def test_a_put_back_reads_the_record_s_refusal(tmp_path, capsys, monkeypatch, ejecting) -> None:
    7616:def test_an_eject_carries_a_stopped_round_s_edits(tmp_path, capsys) -> None:
    7683:def test_a_put_back_carries_done_and_left_rounds_together(tmp_path, capsys) -> None:
    7719:def test_left_edits_that_cannot_apply_refuse_naming_them(tmp_path, capsys) -> None:
    7720:    """634 R6: a stopped round's uncommitted edit that won't apply three-way to its change's
    7782:def test_a_put_back_never_removes_through_a_symlinked_parent(tmp_path) -> None:
    7808:def test_a_left_path_turned_directory_gives_a_why_not_a_traceback(tmp_path) -> None:
    8208:def test_the_marshal_prompt_carries_the_trains_records(tmp_path, capsys, monkeypatch) -> None:
    8339:def test_a_put_back_lands_the_rest_without_it(tmp_path, capsys, monkeypatch) -> None:
    8387:def test_a_stop_ruling_stops_for_the_person(tmp_path, capsys) -> None:
    8466:def test_an_unvouched_ruling_stops_the_train(tmp_path, capsys) -> None:
    9086:def test_a_stop_takes_no_addition(tmp_path, capsys) -> None:
    9612:def test_a_set_aside_round_counts_and_is_never_amended_carried_or_a_stop(
    10004:def test_begin_lists_no_check_for_a_change_kept_to_resolve_or_left_out(
    10127:def test_a_train_whose_every_change_left_on_its_checks_ends_done(tmp_path, capsys) -> None:

### Call 7

Command:
    grep -rn "_put_back(\|_round_diffs(" plugins scripts tests | grep -v "def _"
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/patch_round.py:833:    uncommitted (`train._put_back()`, 634). Why it couldn't, or None."""
    plugins/factory/scripts/train.py:28:uncommitted on top or, where it won't apply there, nothing moved (`_put_back()`, 634). Where the
    plugins/factory/scripts/train.py:425:    (`_round_diffs()`, `_carry_rounds()`), checked first, so where one won't apply nothing is
    plugins/factory/scripts/train.py:452:        patches, why = _round_diffs(tree, folder, rounds, back, Path(tmp), (diff, left))
    plugins/factory/scripts/train.py:2593:    undo, why, edits = _put_back(
    plugins/factory/scripts/train.py:2669:        undo, why, edits = _put_back(
    scripts/sdlc.py:10985:    _put_back(home, report["files"])
    scripts/sdlc.py:11064:        _put_back(home, sorted(others))
    tests/test_release.py:1004:def test_a_prepare_that_changes_a_tracked_file_is_refused_and_put_back(tmp_path, capsys):
    tests/test_release.py:1252:def test_a_prepare_touching_a_name_that_isn_t_utf_8_is_put_back(tmp_path, capsys, where) -> None:
    tests/test_release.py:1331:    """617: `_put_back()` resets and checks out the file named `*` alone, never every file the
    tests/test_release.py:1337:    sdlc._put_back(root, ["*"])
    tests/test_train.py:9617:    (`_round_diffs()`), and is never read as a stop: no `eject`, and `--stop` leaves it aside."""
    tests/test_train.py:9630:    assert factory.train._round_diffs(tree, folder, rounds, back, tmp_path) == ([], None)
    tests/test_record_pull_request.py:245:def test_an_edit_file_is_proposed_and_its_register_put_back(tmp_path, fake, remote, capsys) -> None:

### Call 8

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    s = p.read_text()
    old = '''    head = _git(trees[1], "rev-parse", "HEAD")
        code, out = _run(capsys, factory.train.cmd_train, root, eject=name)
        assert code == 1, out
        assert "won't apply to its pre-train commit" in out["refusals"][0], out
        assert "(patch-1)" in out["refusals"][0], out
        assert _git(trees[1], "rev-parse", "HEAD") == head, "nothing reset"
        code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
        assert any("won't apply" in p for p in out["problems"]), out
        assert _git(trees[1], "rev-parse", "HEAD") == head, "nothing reset"
    '''
    new = '''    head = _git(trees[1], "rev-parse", "HEAD")
        back = _back_of(root, name)
        by_hand = f"git -C {trees[1]} reset --keep {back[:12]}"
        num = name[:3]
        code, out = _run(capsys, factory.train.cmd_train, root, eject=name)
        assert code == 1, out
        said = out["refusals"][0]
        assert "won't apply to its pre-train commit" in said and "(patch-1)" in said, out
        # 640: the eject's way on, the stacked commit named as what holds the rounds' code.
        assert by_hand in said and head[:12] in said, said
        assert f"train --eject {num} again" in said and f"/sdlc-factory:build {num}" in said, said
        assert _git(trees[1], "rev-parse", "HEAD") == head, "nothing reset"
        code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
        problem = next(p for p in out["problems"] if "won't apply" in p)
        # 640: the stop's way on, never an eject a stopped train can't run.
        assert by_hand in problem and head[:12] in problem, problem
        assert "train --eject" not in problem, problem
        assert _git(trees[1], "rev-parse", "HEAD") == head, "nothing reset"
    '''
    assert old in s
    s = s.replace(old, new)
    old2 = '''def _pre_of(root: Path, name: str) -> str:
        return json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"][name]["pre"]
    '''
    new2 = old2 + '''

    def _back_of(root: Path, name: str) -> str:
        """The commit a put-back of change `name` returns it to, as the train's state has it."""
        state = json.loads(_state_file(root).read_text(encoding="utf-8"))
        return factory.train._back_to(state["changes"][name])
    '''
    s = s.replace(old2, new2)
    old3 = '''    head = _git(bb, "rev-parse", "HEAD")
        code, out = _run(capsys, factory.train.cmd_train, root, eject=bb.name)
        assert code == 1, out
        said = out["refusals"][0]
        assert "README.md" in said and f"train --eject {bb.name[:3]}" in said, said
        assert str(bb) in said, said
        assert _git(bb, "rev-parse", "HEAD") == head, "nothing reset"
        assert (bb / "README.md").read_text(encoding="utf-8") == "bb's one\\ntwo\\nthree\\n"
        code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
        assert any(bb.name in p and "README.md" in p for p in out["problems"]), out
    '''
    new3 = '''    head = _git(bb, "rev-parse", "HEAD")
        by_hand = f"git -C {bb} reset --keep {_back_of(root, bb.name)[:12]}"
        code, out = _run(capsys, factory.train.cmd_train, root, eject=bb.name)
        assert code == 1, out
        said = out["refusals"][0]
        assert "README.md" in said and f"train --eject {bb.name[:3]} again" in said, said
        assert str(bb) in said and by_hand not in said, said
        assert _git(bb, "rev-parse", "HEAD") == head, "nothing reset"
        assert (bb / "README.md").read_text(encoding="utf-8") == "bb's one\\ntwo\\nthree\\n"
        code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
        problem = next(p for p in out["problems"] if bb.name in p and "README.md" in p)
        # 640: the stop's way on, the branch put back by hand, never an eject.
        assert by_hand in problem and "train --eject" not in problem, problem
    '''
    assert old3 in s
    s = s.replace(old3, new3)
    p.write_text(s)
    EOF
    grep -n "634 R6: a stopped round" tests/test_train.py
Exit: 0
Output:
    7735:    """634 R6: a stopped round's uncommitted edit that won't apply three-way to its change's

### Call 9

Command:
    sed -n 7531,7536p tests/test_train.py; sed -n 7734,7740p tests/test_train.py
Exit: 0
Output:
    def test_a_put_back_that_cannot_carry_them_refuses(tmp_path, capsys) -> None:
        """581 R15: a train round whose diff won't apply to its change's pre-train commit (it rewrote
        a line the change below it changed) leaves the branch at its stacked commit: `--eject`
        refuses naming the rounds, and `--stop` reports it as a problem, nothing reset."""
        root = _narrow(tmp_path, SAYS_FAIL)
        trees = [_ready(root, "aa", {"README.md": "aa's one\ntwo\nthree\n"}),
    def test_left_edits_that_cannot_apply_refuse_naming_them(tmp_path, capsys) -> None:
        """634 R6: a stopped round's uncommitted edit that won't apply three-way to its change's
        pre-train commit (it rewrote a line the change below it changed) moves nothing: `--eject`
        exits 1 naming the path and the way on, `--stop` reports it as a problem, HEAD and the edit
        as they were."""
        root = _narrow(tmp_path, SAYS_FAIL)
        trees = [_ready(root, "aa", {"README.md": "aa's one\ntwo\nthree\n"}),

### Call 10

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_put_back_that_cannot_carry_them_refuses tests/test_train.py::test_left_edits_that_cannot_apply_refuse_naming_them -p no:randomly 2>&1 | grep -E "Error|assert|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
            assert (readings[-1]["change"], readings[-1]["cause"]) == (name, "patch"), readings[-1]
            assert code == 1, out
            assert "won't apply to its pre-train commit" in said and "(patch-1)" in said, out
    >       assert by_hand in said and head[:12] in said, said
    E       AssertionError: couldn't put 002-bb back: the train's patch rounds (patch-1) won't apply to its pre-train commit f1a35d3426b1: patch-1: Applied patch to 'README.md' with conflicts.
    E       assert ('git -C <tmp>/pytest-of-<user>/pytest-2512/test_a_put_back_that_cannot_ca0/host/.claude/worktrees/002-bb reset --keep f1a35d3426b1' in "couldn't put 002-bb back: the trai
    tests/test_train.py:7554: AssertionError
            assert readings[-1]["change"] == bb.name, readings[-1]
            assert code == 1, out
            assert "README.md" in said and f"train --eject {bb.name[:3]} again" in said, said
            assert str(bb) in said and by_hand not in said, said
            assert _git(bb, "rev-parse", "HEAD") == head, "nothing reset"
            assert (bb / "README.md").read_text(encoding="utf-8") == "bb's one\ntwo\nthree\n"
    >       assert by_hand in problem and "train --eject" not in problem, problem
    E       AssertionError: couldn't put 002-bb back: the edits left uncommitted outside its folder (README.md) won't apply to its pre-train commit c7dc7f73d1a3: Applied patch to 'README.md' with conflicts.
    E       assert ('git -C <tmp>/pytest-of-<user>/pytest-2512/test_left_edits_that_cannot_ap0/host/.claude/worktrees/002-bb reset --keep c7dc7f73d1a3' in "couldn't put 002-bb back: the edit
    tests/test_train.py:7761: AssertionError
    2 failed in 9.17s

### Call 11

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_put_back_that_cannot_carry_them_refuses tests/test_train.py::test_left_edits_that_cannot_apply_refuse_naming_them 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ..                                                                       [100%]
    2 passed in 7.65s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_put_back_that_cannot_carry_them_refuses tests/test_train.py::test_left_edits_that_cannot_apply_refuse_naming_them 2>&1 | grep -E "^>|^E  +Assert|passed|failed"
Exit: 0
Stages: 1 0
Output:
    >       assert "train --eject" not in problem, problem
    E       AssertionError: couldn't put 002-bb back: the train's patch rounds (patch-1) won't apply to its pre-train commit f10dc193282e: patch-1: Applied patch to 'README.md' with conflicts.
    >       assert by_hand in problem and "train --eject" not in problem, problem
    E       AssertionError: couldn't put 002-bb back: the edits left uncommitted outside its folder (README.md) won't apply to its pre-train commit ed94397cdea0: Applied patch to 'README.md' with conflicts.
    2 failed in 8.22s

### Call 13

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_put_back_that_cannot_carry_them_refuses 2>&1 | grep -E "^>|passed|failed"
Exit: 0
Stages: 1 0
Output:
    >       assert f"train --eject {num} again" in said and f"/sdlc-factory:build {num}" in said, said
    1 failed in 4.00s

### Call 14

Command:
    git grep -n "keep or discard\|eject.* again\|won't apply" -- README.md docs plugins/factory/README.md plugins/factory/skills plugins/factory/scripts/train.py | grep -v "^plugins/factory/scripts/train.py:7[0-4][0-9]"; sed -n 24,32p plugins/factory/scripts/train.py
Exit: 0
Output:
    plugins/factory/README.md:362:  folder and the code of each round the train patched carried onto it (where that won't apply,
    plugins/factory/README.md:368:  and in the output's `edits`; where they won't apply there, nothing moves, and the refusal names
    plugins/factory/README.md:369:  each path for you to change or discard before running `--eject` again, or, after `--stop`, to
    plugins/factory/scripts/train.py:28:uncommitted on top or, where it won't apply there, nothing moved (`_put_back()`, 634). Where the
    plugins/factory/scripts/train.py:425:    (`_round_diffs()`, `_carry_rounds()`), checked first, so where one won't apply nothing is
    plugins/factory/scripts/train.py:431:    `"eject"` or `"stop"`, picks the way on a carry that won't apply names (640)."""
    plugins/factory/scripts/train.py:598:            return ("the edits outside its folder won't apply again: "
    plugins/factory/scripts/train.py:643:            return (f"patch round {k}'s diff won't apply: "
    plugins/factory/scripts/train.py:4186:    commit, which only a gate's ejection or a stop leaves there) written again over the conflict
    plugins/factory/skills/land/resume.md:76:  output's `edits` names their tree and paths); where they won't apply there, `--eject` refuses
    plugins/factory/skills/land/resume.md:94:  loop goes on with the change and lands it with no ejection. Timed out again, say so, and that the
    the base branch's `[commands] build` runs once at the tip when a change calls for it
    (`build_due()`). A red tip is bisected by prefix, and the change at fault ejected (`--eject`) back
    to its pre-train commit by `git reset --keep`, its landing records amended into its commit first
    through `factory.landing._amend_record()`, and what is left uncommitted outside its folder kept
    uncommitted on top or, where it won't apply there, nothing moved (`_put_back()`, 634). Where the
    base branch names `[commands] bisect_check`, a bisected prefix runs it in `check`'s place, told
    the tip's red record (`bisect_for()`, 564); its verdict counts only below the tip and for the red
    it was told, and its pass never covers a change (`covers()`), so the tip, and whatever lands, is
    gated by `check`.

### Call 15

Command:
    uv run --group dev ruff check plugins/factory/scripts/train.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/train.py tests/test_train.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 16

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" tests/test_train.py -k "put_back or left_edits or eject or stop or set_aside or symlinked or turned_directory or refused_reset" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 90%]
    ........                                                                 [100%]
    80 passed in 222.88s (0:03:42)

### Call 17

Command:
    git status --short && git diff --stat
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/land/resume.md
     M tests/test_train.py
    ?? .sdlc/work/640-stop-names-its-own-way-on/
     plugins/factory/README.md             |  7 +++--
     plugins/factory/scripts/train.py      | 50 ++++++++++++++++++++++++++++-------
     plugins/factory/skills/land/resume.md | 12 +++++----
     tests/test_train.py                   | 37 +++++++++++++++++++-------
     4 files changed, 80 insertions(+), 26 deletions(-)

## Run 2

Session: 2c412626-c39a-49a8-b96b-78284d9d1631
Task: mend
Replaced: eed3c514ccb8d5ce

### Call 1

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_put_back_that_cannot_carry_them_refuses tests/test_train.py::test_left_edits_that_cannot_apply_refuse_naming_them
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 8.80s

### Call 2

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_put_back_that_cannot_carry_them_refuses
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 3.72s

## Run 3

Session: 2c412626-c39a-49a8-b96b-78284d9d1631
Task: fix

### Call 1

Command:
    tail -60 .sdlc/work/640-stop-names-its-own-way-on/build/round-1.gate.md
Exit: 0
Output:
        remote-gate-time 4.591 tests/test_factory_ui.py
        remote-gate-time 3.501 tests/test_feature_map.py
        remote-gate-time 2.273 tests/test_findings.py
        remote-gate-time 0.863 tests/test_folder_ignores.py
        remote-gate-time 14.441 tests/test_host_cases.py
        remote-gate-time 0.603 tests/test_indicators.py
        remote-gate-time 9.637 tests/test_release.py
        remote-gate-time 7.799 tests/test_resolve.py
        remote-gate-time 0.234 tests/test_session_temp.py
        remote-gate-time 4.981 tests/test_setup_lifecycle.py
        remote-gate-time 1.122 tests/test_ship_ledger.py
        remote-gate-time 2.676 tests/test_stalled.py
        remote-gate-time 3.101 tests/test_status.py
        remote-gate-time 667.615 tests/test_train.py
        remote-gate-time 1.486 tests/test_upstream.py
        remote-gate-time 2.532 tests/test_work_folder.py
        ##[error]Process completed with exit code 1.
        The remote gate's failures:
        FAILED tests/test_train.py::test_a_killed_round_resumes_from_its_records - AssertionError: {'landed': [], 'proposed': [], 'live': ['001-aa', '002-bb'], 'moves': 0, ...}
        Remote gate red (red at gate (1): pytest): run 52134578310

### Call 2

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_killed_round_resumes_from_its_records
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 14.18s

### Call 3

Command:
    grep -n "Gate\|^#\|From\|Scope\|exit" .sdlc/work/640-stop-names-its-own-way-on/build/round-1.gate.md | head -20; grep -n "def test_a_killed_round_resumes_from_its_records" -A 12 tests/test_train.py | head -20; git log --oneline -1 -- tests/test_train.py; git diff origin/main --stat 2>/dev/null | tail -1
Exit: 0
Stages: 0 0
Output:
    3:## Attempt 1
    7:Scope: round
    96:    ##[error]Process completed with exit code 1.
    7418:def test_a_killed_round_resumes_from_its_records(tmp_path, capsys, monkeypatch) -> None:
    7419-    """581 R14: a `train --run` killed with its process group while a train round's reviewer
    7420-    blocks, after the round's builder reported, resumes from the round's records: the second run
    7421-    takes the round's next step, opens no second round and calls the builder no second time, and
    7422-    the batch lands whole."""
    7423-    root = _repo(tmp_path, "test ! -f bad.txt")
    7424-    trees = [_ready(root, "aa", {"aa.txt": "aa\n"}),
    7425-             _ready(root, "bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"})]  # fmt: skip
    7426-    name = trees[1].name
    7427-    # The build's builder session, which a patch round resumes, as a factory run leaves it.
    7428-    (_folder(trees[1]) / "runs").mkdir(exist_ok=True)
    7429-    (_folder(trees[1]) / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    7430-    flag = tmp_path / "blocked"
    6272e16d Autopilot runs a change's acceptance checks once, after the train begins
     4 files changed, 80 insertions(+), 26 deletions(-)

### Call 4

Command:
    sed -n 1,40p .sdlc/work/640-stop-names-its-own-way-on/build/round-1.gate.md
Exit: 0
Output:
                said = tmp_path / "loop.out"
                loop = subprocess.Popen(
                    [sys.executable, str(SCRIPT), "train", "--run"],
                    cwd=root,
                    start_new_session=True,
                    stdout=said.open("w", encoding="utf-8"),
                    stderr=subprocess.STDOUT,
                )
                started = Path(str(flag) + ".started")
                try:
                    deadline = time.monotonic() + STARTED_WITHIN
                    while not started.exists() and loop.poll() is None and time.monotonic() < deadline:
                        time.sleep(0.05)
                    assert started.exists(), said.read_text(encoding="utf-8")[-2000:]
                finally:
                    with contextlib.suppress(OSError):
                        os.killpg(loop.pid, signal.SIGKILL)
                    loop.wait(30)
                folder = _folder(trees[1])
                assert factory.patch_state(trees[1], folder)["state"] == "running"

### Call 5

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" tests/test_train.py::test_a_killed_round_resumes_from_its_records tests/test_train.py::test_a_killed_round_resumes_from_its_records tests/test_train.py::test_a_killed_round_resumes_from_its_records tests/test_train.py::test_a_killed_round_resumes_from_its_records tests/test_train.py::test_a_killed_round_resumes_from_its_records tests/test_train.py::test_a_killed_round_resumes_from_its_records tests/test_train.py::test_a_killed_round_resumes_from_its_records tests/test_train.py::test_a_killed_round_resumes_from_its_records
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .                                                                        [100%]
    1 passed in 14.05s

### Call 6

Command:
    for i in 1 2 3 4; do uv run --group dev pytest -q tests/test_train.py::test_a_killed_round_resumes_from_its_records & done; wait
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 15.75s
    .                                                                        [100%]
    1 passed in 15.90s
    .                                                                        [100%]
    1 passed in 15.93s
    .                                                                        [100%]
    1 passed in 15.98s

### Call 7

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 640
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/640-stop-names-its-own-way-on/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    640-stop-names-its-own-way-on: the remote gate warns: the gate mirror's Actions budget runs out in about 0.0 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $163 would carry it there

