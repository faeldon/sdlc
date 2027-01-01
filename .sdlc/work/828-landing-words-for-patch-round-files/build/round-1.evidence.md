# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 40f72fcf-4a9b-4b9b-9884-4d468c87f660
Task: build

### Call 1

Command:
    ls .sdlc/work/828-landing-words-for-patch-round-files && cat .sdlc/work/828-landing-words-for-patch-round-files/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
       such a change is still put back at its first step.
    2. **Words that keep the work.** `round_owners()` also returns the paths a round changed that were
       untracked before it opened, each with its round, under a key of their own. `unmade_said()` words
       those apart: the file was there before that round and the round changed it, so keep a copy outside
       the worktree, remove it here, and have a patch round add it back, or leave it out. This was tried
       in a scratch repo: after the copy, the removal and a second round that added the file, the change
       landed with the round's content. Any other path keeps "remove each". This changes the wording
       814's R6 chose, and keeps its refusal.
    3. **Write the difference down.** The docstrings of `_ship_args()` and `unmade_edits()`, and the
       README, say it once each: a first landing takes in an edit made after the build or a round because
       the question names it first; a put-back refuses it, since an amend commits whatever is staged. One
       test covers a first landing with and without a patch round, and a put-back, for a tracked and an
       untracked file.
    4. **Tests.** `test_a_round_tree_git_cant_read_is_never_clean` also checks the signal and `clear` at a
       first landing. The `changed` case of `test_a_file_there_before_a_round_opened_is_none_of_its`
       expects the new words on a put-back.
    ?? .sdlc/work/
    3dcb5903b Close 817-a-landing-records-what-made-it-ask
    700b96ee4 A landing records what made it ask, and drops the git reads it never uses
    1c8807811 Close 818-retro-skill-says-only-what-misleads

### Call 2

Command:
    wc -l plugins/factory/scripts/round_edits.py plugins/factory/scripts/landing.py && cat plugins/factory/scripts/round_edits.py && grep -n "ROUNDS_UNREAD\|def land_signals\|def unmade_said\|def unmade_edits\|def _ship_args\|round_owners\|unreviewed" plugins/factory/scripts/landing.py
Exit: 0
Output:
    3674:            return _land_refused(root, folder, out, ROUNDS_UNREAD, None)
    3689:        if why := _land_commit(root, folder, by, nits, unreviewed, **whose):
    3728:def _ship_args(
    3734:    `round_owners()` reading, puts in `owned` or `after`, made by a done patch round (814 R8). Any
    3738:    (`land_unreviewed()`). With the reading unread (None), no round's path counts as made. With
    3807:    unreviewed: list[str] | None,
    3818:        root, folder, by, refs, nits, unreviewed, persons, proposed, joined,
    3874:ROUNDS_UNREAD = "git couldn't read its worktree's status or a patch round's records"
    3888:def unmade_said(
    3892:    that changed after it ended (`round_owners()`'s `after`; `owners` that reading, when the
    3896:    after = (owners or factory.round_edits.round_owners(root, folder) or {"after": {}})["after"]
    3913:    worded by `unmade_said()` (789), or None; `owners` the caller's `round_owners()`."""
    3916:        return ROUNDS_UNREAD
    4003:    `owners`, the caller's one `round_owners()` reading (789, None when it won't read), kept to the
    4009:    (`patch_unreviewed()`) take. Or why it can't."""
    4032:    `_patch_item()` reads it from `owners`, the caller's one `round_owners()` reading (814 R8): for
    4068:    480); here every round's paths come from one `round_owners()` reading made before anything is
    4074:    if (owners := factory.round_edits.round_owners(root, folder)) is None:
    4075:        return ROUNDS_UNREAD
    4942:    # `_amend_record()` to refuse as a stray, never landed unreviewed under `by=person`.

### Call 3

Command:
    sed -n 1295,1340p plugins/factory/scripts/landing.py; echo ----; sed -n 1871,2030p plugins/factory/scripts/landing.py; echo ----; sed -n 2480,2530p plugins/factory/scripts/landing.py; echo ---; sed -n 3070,3095p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def _unreviewed_at_test(
        root: Path, folder: Path, cfg: dict, owners: dict | None = None
    ) -> list[str] | None:
        """`land_unreviewed()` for a change at `stage: test`, before any landing rebase can move a
        file, or one `sdlc.py ship` stamped `shipped` before its commit failed (277): with no commit
        made, no rebase has moved anything either, so a rerun reads what the first attempt read.
        For one already landed, its commit made, only what its patch rounds since changed unreviewed
        (`patch_unreviewed()`, 519, given the caller's `owners`), never the snapshot, which a rebase
        may have left behind."""
        stage = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8")).get(
            "stage"
        )
        if stage == "test" or (stage == "shipped" and factory._commit_failed(root, folder)):
            return land_unreviewed(root, folder, cfg)
        return patch_unreviewed(root, folder, owners)


    # Why a landing's signal kinds went unrecorded (817 R5): `signals=unknown` on its `Sdlc-Landed`

### Call 4

Command:
    grep -n "UNREVIEWED_UNKNOWN =\|UNMADE_SAID =\|def _asks_read" -A6 plugins/factory/scripts/landing.py; sed -n 3600,3700p plugins/factory/scripts/landing.py; echo ----; sed -n 3728,3800p plugins/factory/scripts/landing.py; echo ---; sed -n 3870,3925p plugins/factory/scripts/landing.py
Exit: 0
Output:
        if rest := [p for p in paths if p not in after]:
            said.append(f"{UNMADE_SAID}: {', '.join(rest)}: remove each{then}")
        return said


    def unmade_refusal(root: Path, folder: Path, owners: dict | None = None) -> str | None:
        """Why the landing can't take change `folder` while `unmade_edits()` names a path (780), each
        worded by `unmade_said()` (789), or None; `owners` the caller's `round_owners()`."""
        paths = factory.round_edits.unmade_edits(root, folder, owners)
        if paths is None:
            return ROUNDS_UNREAD
        if paths:
            return "; ".join(unmade_said(root, folder, paths, ", then rerun the landing", owners))
        return None


    def _amend_record(
        root: Path,
        folder: Path,
        also: list[str] = (),

### Call 5

Command:
    grep -n "def test_a_round_tree_git_cant_read_is_never_clean\|def test_a_file_there_before_a_round_opened_is_none_of_its" tests/test_land_base.py
Exit: 0
Output:
    2716:def test_a_round_tree_git_cant_read_is_never_clean(tmp_path, capsys, which, where) -> None:
    2938:def test_a_file_there_before_a_round_opened_is_none_of_its(tmp_path, capsys, changes) -> None:

### Call 6

Command:
    sed -n 2680,3020p tests/test_land_base.py
Exit: 0
Output:
        _kind_round(tree, 2, "done", {"patched.txt": "said more\n"})
        signals, out = _signals(root, capsys)
        entry = out["batch"][0]
        kinds = dict(zip(entry["signals"], entry["signal_kinds"], strict=True))
        said = next(s for s in signals if s.startswith("changed since its last review: "))
        assert "made.txt" in said and kinds[said] == "unreviewed" and out["clear"] is False, signals
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
        assert code == 1 and "made.txt" in out["refusals"][0], out
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        assert _git(tree, "show", "HEAD:made.txt") == "made"
        record = factory.patch_path(folder, 2, "amended").read_text(encoding="utf-8")
        assert record == "made.txt\npatched.txt\n", record


    @needs_uv
    def test_a_hand_edit_after_the_approver_is_a_signal_and_recorded(tmp_path, capsys) -> None:
        """R13, R14: a path that hashes otherwise than in the newest complete build round's snapshot
        was changed after its review. It is a signal, so `auto` is refused. The person's landing says
        so on its commit: `unreviewed=<n>` on `Sdlc-Landed`, and the paths in its body."""

### Call 7

Command:
    grep -n "^def _ready\|^def _landed\|^def _open_round\|^def _end_round\|^def _signals\|^def _unmade\|^def _repo\|^def _run\b\|^def _folder" tests/test_land_base.py
Exit: 0
Output:
    2206:def _unmade(paths: str) -> tuple[str, str]:
    2362:def _open_round(tree: Path, k: int, extra: str = "") -> None:
    2377:def _end_round(tree: Path, k: int, how: str = "done", reviewed: bool = True) -> None:
    2384:def _landed(root: Path, slug: str, capsys) -> tuple[Path, Path]:
    2413:def _signals(root: Path, capsys) -> tuple[list[str], dict]:

### Call 8

Command:
    sed -n 2195,2225p tests/test_land_base.py; sed -n 2355,2425p tests/test_land_base.py; grep -n "^def _ready\|^def _repo\|^def _run\|^def _folder\|^from\|^import\|^_ready\|^_repo\|^_run\b\|_ready =" tests/test_land_base.py | head -30
Exit: 0
Stages: 0 0
Output:
    @needs_uv
    @pytest.mark.parametrize("how", ["unstaged", "staged", "untracked"])
    def test_an_edit_after_a_round_to_a_file_it_never_changed_is_none_of_its(
        tmp_path, capsys, how
    ) -> None:
        """789 R3 (2026-12-31-49): on a change a train put back, an edit made after a done patch
        round ended, to a file the round never changed, is none of the round's, staged or not, or a
    9:from __future__ import annotations
    11:import contextlib
    12:import io
    13:import json
    14:import re
    15:import subprocess
    16:import sys
    17:from pathlib import Path
    19:import in_process
    20:import pytest
    21:from factory_helpers import (
    30:from land_helpers import (

### Call 9

Command:
    grep -n "_both(\|_after(\|def test_.*after" tests/test_land_base.py | head -30; grep -rn "unmade_said\|round_owners\|\"after\"" --include=*.py plugins scripts tests | grep -v "^plugins/factory/scripts/round_edits.py" | grep -v "test_land_base" | head -30
Exit: 0
Output:
    plugins/factory/scripts/landing.py:3618:        if (owners := factory.round_edits.round_owners(root, folder)) is None:
    plugins/factory/scripts/landing.py:3673:        if (owners := factory.round_edits.round_owners(root, folder)) is None:
    plugins/factory/scripts/landing.py:3734:    `round_owners()` reading, puts in `owned` or `after`, made by a done patch round (814 R8). Any
    plugins/factory/scripts/landing.py:3753:    made = set().union(*owners["owned"].values(), owners["after"]) if owners else set()
    plugins/factory/scripts/landing.py:3888:def unmade_said(
    plugins/factory/scripts/landing.py:3892:    that changed after it ended (`round_owners()`'s `after`; `owners` that reading, when the
    plugins/factory/scripts/landing.py:3896:    after = (owners or factory.round_edits.round_owners(root, folder) or {"after": {}})["after"]
    plugins/factory/scripts/landing.py:3913:    worded by `unmade_said()` (789), or None; `owners` the caller's `round_owners()`."""
    plugins/factory/scripts/landing.py:3918:        return "; ".join(unmade_said(root, folder, paths, ", then rerun the landing", owners))
    plugins/factory/scripts/landing.py:4003:    `owners`, the caller's one `round_owners()` reading (789, None when it won't read), kept to the
    plugins/factory/scripts/landing.py:4032:    `_patch_item()` reads it from `owners`, the caller's one `round_owners()` reading (814 R8): for
    plugins/factory/scripts/landing.py:4068:    480); here every round's paths come from one `round_owners()` reading made before anything is
    plugins/factory/scripts/landing.py:4074:    if (owners := factory.round_edits.round_owners(root, folder)) is None:
    plugins/factory/scripts/train.py:1746:        mine["regate"] = {"round": k, "after": len(state["gates"])}
    plugins/factory/scripts/train.py:2203:                              for g in state["gates"][regate["after"] :]):  # fmt: skip
    plugins/factory/scripts/train.py:3091:    rows.append({"key": key, "cause": cause, "hit": hit, "after": state.get("last_patch")})
    plugins/factory/scripts/train.py:3098:    if not row or not row["after"] or row["after"] == row["hit"]:
    plugins/factory/scripts/train.py:3102:    return any((r["after"], r["hit"]) == (row["after"], row["hit"]) for r in before)
    plugins/factory/scripts/train.py:3954:    return factory.emit({"state": "cancelling", "after": "the step in flight"})
    plugins/factory/scripts/autopilot.py:1454:            "depends": depends, "after": after, "head": head, "results": [result],

### Call 10

Command:
    grep -rn "\"owned\":\|'owned':" tests plugins | head; sed -n 2440,2480p tests/test_land_base.py; sed -n 470,490p plugins/factory/scripts/patch_round.py; def=1; grep -n "def patch_unamended" -A25 plugins/factory/scripts/patch_round.py | head -40
Exit: 0
Stages: 0 0
Output:
    1186-    written, reads as unfinished; a `HEAD` git can't read holds none. While a rebase is stopped on
    1187-    a conflict, the commit it replays (`REBASE_HEAD`) is the change's own, and is read instead."""
    1188-    return sorted(
    1189-        k
    1190-        for k in factory.done_patches(root, folder)
    1191-        if not _amended_in_head(root, folder, factory.patch_path(folder, k, "amended"))
    1192-    )
    1193-
    1194-
    1195-def _amended_in_head(root: Path, folder: Path, record: Path) -> bool:
    1196-    """Whether the `.amended` record at `record` is vouched and the change's commit holds it as
    1197-    it stands (`patch_unamended()`)."""
    1198-    if not factory.vouched(root, folder, record):
    1199-        return False
    1200-    commit = "REBASE_HEAD" if factory._rebasing(root) else "HEAD"
    1201-    code, held = factory._git_call(
    1202-        root, ("cat-file", "blob", f"{commit}:{record.relative_to(root).as_posix()}"), "text"
    1203-    )
    1204-    return code == 0 and held == record.read_text(encoding="utf-8")
    1205-

### Call 11

Command:
    python3 - <<'EOF'
    p='tests/test_land_base.py'
    s=open(p).read()
    old='''    assert factory.round_edits.round_owners(tree, folder) is None
        if where == "back":
            signals, out = _signals(root, capsys)
            assert out["clear"] is False and any("unread" in s for s in signals), signals
    '''
    new='''    assert factory.round_edits.round_owners(tree, folder) is None
        signals, out = _signals(root, capsys)
        assert out["clear"] is False, signals
        if where == "back":
            assert any("unread" in s for s in signals), signals
        else:
            entry = out["batch"][0]
            kinds = dict(zip(entry["signals"], entry["signal_kinds"], strict=True))
            assert kinds.get(factory.landing.ROUNDS_UNREAD) == "unreviewed", kinds
    '''
    assert old in s; s=s.replace(old,new)
    old='''    landing, in 733's words at a first landing and 780's on a put-back, nothing staged."""
        for where, (tree, folder) in _both(tmp_path, capsys, "before").items():
            (tree / "scratch.txt").write_text("mine\\n", encoding="utf-8", newline="\\n")
            writes = {"patched.txt": "said more\\n"}
            if changes:
                writes["scratch.txt"] = "mine, by the round\\n"
            _kind_round(tree, 1, "done", writes)
            owners = factory.round_edits.round_owners(tree, folder)
            assert owners["owned"] == {1: {"patched.txt"}} and owners["after"] == {}, (where, owners)
            index = _git(tree, "ls-files", "-s")
            code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
            assert (code, out["refusals"]) == (1, [_refusal(where, "scratch.txt")]), (where, out)
            assert _git(tree, "ls-files", "-s") == index, f"{where}: nothing staged"
    '''
    new='''    landing, in 733's words at a first landing and 780's on a put-back, nothing staged. 828: one
        the round changed is refused on a put-back in words that keep the round's edit, never
        `remove each`."""
        for where, (tree, folder) in _both(tmp_path, capsys, "before").items():
            (tree / "scratch.txt").write_text("mine\\n", encoding="utf-8", newline="\\n")
            writes = {"patched.txt": "said more\\n"}
            if changes:
                writes["scratch.txt"] = "mine, by the round\\n"
            _kind_round(tree, 1, "done", writes)
            owners = factory.round_edits.round_owners(tree, folder)
            assert owners["owned"] == {1: {"patched.txt"}} and owners["after"] == {}, (where, owners)
            assert owners["before"] == ({"scratch.txt": 1} if changes else {}), (where, owners)
            refusal = _before(1, "scratch.txt")[1] if changes and where == "back" else None
            index = _git(tree, "ls-files", "-s")
            code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
            refusal = refusal or _refusal(where, "scratch.txt")
            assert (code, out["refusals"]) == (1, [refusal]), (where, out)
            assert _git(tree, "ls-files", "-s") == index, f"{where}: nothing staged"


    def _before(k: int, paths: str) -> tuple[str, str]:
        """The signal and the refusal naming `paths`, there before patch round `k` opened and changed
        by it (828)."""
        said = f"{factory.landing.BEFORE_SAID.format(k=k)}: {paths}: {factory.landing.BEFORE_WAY}"
        return f"{said} before the yes", f"{said}, then rerun the landing"


    @needs_uv
    def test_following_the_words_for_a_file_there_before_a_round_lands_it(tmp_path, capsys) -> None:
        """828: on a put-back, a file there before round 1 opened that the round changed is named
        before the yes in words that keep the work; followed (a copy kept outside the worktree, the
        file removed, a second round adding it back), the change lands with the file as round 1 left
        it."""
        root = _repo(tmp_path)
        tree, folder = _landed(root, "kept", capsys)
        (tree / "scratch.txt").write_text("mine\\n", encoding="utf-8", newline="\\n")
        _kind_round(tree, 1, "done", {"scratch.txt": "mine, by the round\\n"})
        signals, out = _signals(root, capsys)
        assert _before(1, "scratch.txt")[0] in signals and out["clear"] is False, signals
        assert not any("scratch.txt" in s and "remove each" in s for s in signals), signals
        copy = tmp_path / "scratch.copy"
        copy.write_bytes((tree / "scratch.txt").read_bytes())
        (tree / "scratch.txt").unlink()
        _kind_round(tree, 2, "done", {"scratch.txt": copy.read_text(encoding="utf-8")})
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        assert _git(tree, "show", "HEAD:scratch.txt") == "mine, by the round"
    '''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land_base.py -k "git_cant_read_is_never_clean or there_before_a_round or following_the_words" -p no:randomly 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
        def _before(k: int, paths: str) -> tuple[str, str]:
            """The signal and the refusal naming `paths`, there before patch round `k` opened and changed
            by it (828)."""
    >       said = f"{factory.landing.BEFORE_SAID.format(k=k)}: {paths}: {factory.landing.BEFORE_WAY}"
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'factory_landing' has no attribute 'BEFORE_SAID'. Did you mean: 'BEHIND_SAID'?

    tests/test_land_base.py:2969: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_land_base.py::test_a_round_tree_git_cant_read_is_never_clean[done-test]
    FAILED tests/test_land_base.py::test_a_round_tree_git_cant_read_is_never_clean[stop-test]
    FAILED tests/test_land_base.py::test_a_file_there_before_a_round_opened_is_none_of_its[untouched]
    FAILED tests/test_land_base.py::test_a_file_there_before_a_round_opened_is_none_of_its[changed]
    FAILED tests/test_land_base.py::test_following_the_words_for_a_file_there_before_a_round_lands_it
    5 failed, 2 passed, 130 deselected in 6.48s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_land_base.py -k "git_cant_read_is_never_clean and done-test" 2>&1 | grep -E "^E " | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: []
    E       assert True is False

### Call 13

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/round_edits.py'
    s=open(p).read()
    reps=[
    ('''    made: dict[int, set[str]] = {}
        ends: dict[int, str | None] = {}''','''    made: dict[int, set[str]] = {}
        before: dict[int, set[str]] = {}
        ends: dict[int, str | None] = {}'''),
    ('''        if k in rounds:
                made[k] = mine
            else:''','''        if k in rounds:
                made[k], before[k] = mine, (paths | took) & there
            else:'''),
    ('''    return {"made": made, "ends": ends, "now": now}''','''    return {"made": made, "before": before, "ends": ends, "now": now}'''),
    ('''    `{made, ends, now}`, `made` round → its paths, `ends` round → its end tree (None for one
        recorded before 789) and `now` the worktree's tree (`worktree_tree()`).''','''    `{made, before, ends, now}`, `made` round → its paths, `before` round → the paths it changed
        that it makes none of, as they were there as it opened (828), `ends` round → its end tree (None
        for one recorded before 789) and `now` the worktree's tree (`worktree_tree()`).'''),
    ('''        return {"owned": {}, "after": {}}''','''        return {"owned": {}, "after": {}, "before": {}}'''),
    ('''    made = set().union(*owned.values())
        return {"owned": owned, "after": {p: said for p, said in after.items() if p not in made}}''','''    made = set().union(*owned.values())
        after = {p: said for p, said in after.items() if p not in made}
        before = {p: k for k in rounds for p in read["before"][k] if p not in made and p not in after}
        return {"owned": owned, "after": after, "before": before}'''),
    ('''    vouched records (`_rounds_made()`): `{owned, after}`.''','''    vouched records (`_rounds_made()`): `{owned, after, before}`.'''),
    ('''    (R4). Any other uncommitted path is made by none. None when git can't read a tree, or a
        round's records can't be read."""''','''    (R4). Any other uncommitted path is made by none; of those, one a round changed that was
        untracked as it opened, no earlier round made it and, before the landing commit, the build's
        snapshot doesn't name it is in `before` too, path → the newest such round (828), for the
        landing's words alone, never counted as made. None when git can't read a tree, or a round's
        records can't be read."""'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w').write(s)

    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    reps=[
    ('''# What names a path a done patch round changed that changed again after it ended (789 R4).
    AFTER_SAID = "changed outside its folder after patch round {k} ended"
    ''','''# What names a path a done patch round changed that changed again after it ended (789 R4).
    AFTER_SAID = "changed outside its folder after patch round {k} ended"
    # What names a path untracked as a done patch round opened that the round changed (828), and the
    # way out that keeps the round's edit, never `remove each`, which would throw it away.
    BEFORE_SAID = "there before patch round {k} opened, and changed by it"
    BEFORE_WAY = (
        "keep a copy of each outside the worktree, remove it here and have a patch round add it back, "
        "or leave it out"
    )
    '''),
    ('''    never removed, which would throw the round's own edit away too (789 R4); every other path as
        780 names it, told to be removed."""
        after = (owners or factory.round_edits.round_owners(root, folder) or {"after": {}})["after"]
        by_round: dict[tuple[int, str], list[str]] = {}
        for p in paths:
            if p in after:
                by_round.setdefault(after[p], []).append(p)
        said = [
            f"{AFTER_SAID.format(k=k)}: {', '.join(named)}: put each back as that round left it, "
            f"in tree {tree}{then}"
            for (k, tree), named in sorted(by_round.items())
        ]
        if rest := [p for p in paths if p not in after]:''','''    never removed, which would throw the round's own edit away too (789 R4); a path there before a
        round opened that the round changed (`before`), by that round, told to be kept outside the
        worktree and added back by a patch round, or left out (828); every other path as 780 names it,
        told to be removed."""
        read = owners or factory.round_edits.round_owners(root, folder) or {}
        after, before = read.get("after", {}), read.get("before", {})
        by_round: dict[tuple[int, str], list[str]] = {}
        opened: dict[int, list[str]] = {}
        for p in paths:
            if p in after:
                by_round.setdefault(after[p], []).append(p)
            elif p in before:
                opened.setdefault(before[p], []).append(p)
        said = [
            f"{AFTER_SAID.format(k=k)}: {', '.join(named)}: put each back as that round left it, "
            f"in tree {tree}{then}"
            for (k, tree), named in sorted(by_round.items())
        ]
        said += [
            f"{BEFORE_SAID.format(k=k)}: {', '.join(named)}: {BEFORE_WAY}{then}"
            for k, named in sorted(opened.items())
        ]
        if rest := [p for p in paths if p not in after and p not in before]:'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land_base.py -k "there_before_a_round or following_the_words" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    ...                                                                      [100%]
    3 passed, 134 deselected in 3.71s

### Call 14

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    reps=[
    ('''    unmade = factory.round_edits.unmade_edits(worktree, folder, owners)
        if unmade is None and (unreviewed is not None or _asks_read(worktree, folder)):
            add("unreviewed", f"{UNMADE_SAID}: unread, as git or a patch round's records won't read")
        elif unmade:
            add("unreviewed", *unmade_said(worktree, folder, unmade, " before the yes", owners))
    ''','''    unmade = factory.round_edits.unmade_edits(worktree, folder, owners)
        if unmade is None and (unreviewed is not None or _asks_read(worktree, folder)):
            add("unreviewed", f"{UNMADE_SAID}: unread, as git or a patch round's records won't read")
        elif unmade:
            add("unreviewed", *unmade_said(worktree, folder, unmade, " before the yes", owners))
        # Before its landing commit, rounds that won't read are refused as `land` refuses them (828),
        # said once, as on a put-back.
        elif (
            _before_commit(worktree, folder)
            and factory.round_edits.round_owners(worktree, folder) is None
            and (unreviewed is not None or _asks_read(worktree, folder))
        ):
            add("unreviewed", ROUNDS_UNREAD)
    '''),
    ('''    stage = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8")).get(
            "stage"
        )
        if stage == "test" or (stage == "shipped" and factory._commit_failed(root, folder)):
            return land_unreviewed(root, folder, cfg)
        return patch_unreviewed(root, folder, owners)
    ''','''    if _before_commit(root, folder):
            return land_unreviewed(root, folder, cfg)
        return patch_unreviewed(root, folder, owners)


    def _before_commit(root: Path, folder: Path) -> bool:
        """Whether change `folder`'s landing commit is still to make: at `stage: test`, or shipped
        with its commit failed (277)."""
        stage = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8")).get(
            "stage"
        )
        return stage == "test" or (stage == "shipped" and factory._commit_failed(root, folder))
    '''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land_base.py -k "git_cant_read_is_never_clean or there_before_a_round or following_the_words" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .......                                                                  [100%]
    7 passed, 130 deselected in 7.50s

### Call 15

Command:
    grep -n "def _commit_failed\|def done_patches\|def patch_rounds" -A14 plugins/factory/scripts/*.py | head -60
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py-4702-    """Every unfenced `- BUILT: D<n>` line the builder wrote (`unfenced_lines()`): by id, the newest
    plugins/factory/scripts/factory.py-4703-    loop round whose report (`build/round-<R>.md`) holds one, and the ids the report of a patch
    plugins/factory/scripts/factory.py-4704-    round in `done` (`build/patch-<k>.md`) holds (R15): a running or stopped round's builds
    plugins/factory/scripts/factory.py-4705-    nothing yet."""
    --
    plugins/factory/scripts/factory.py:13968:def _commit_failed(root: Path, folder: Path) -> bool:
    plugins/factory/scripts/factory.py-13969-    """Whether a landing stopped after `sdlc.py ship` and before its commit: `HEAD`'s message has
    plugins/factory/scripts/factory.py-13970-    no `Sdlc-Landed:` line and `HEAD`'s `intent.md` isn't shipped. One a person shipped and
    plugins/factory/scripts/factory.py-13971-    committed by hand says `stage: shipped` in `HEAD`, and is never committed again."""
    plugins/factory/scripts/factory.py-13972-    if f"\n{run_records.LANDED}: " in "\n" + (_git(root, "log", "-1", "--format=%B") or ""):
    plugins/factory/scripts/factory.py-13973-        return False
    plugins/factory/scripts/factory.py-13974-    rel = (folder / "intent.md").relative_to(root).as_posix()
    plugins/factory/scripts/factory.py-13975-    return (
    plugins/factory/scripts/factory.py-13976-        run_records.frontmatter(_git(root, "show", f"HEAD:{rel}") or "").get("stage") != "shipped"
    plugins/factory/scripts/factory.py-13977-    )
    plugins/factory/scripts/factory.py-13978-
    plugins/factory/scripts/factory.py-13979-
    plugins/factory/scripts/factory.py-13980-def accept_build(root: Path, folder: Path) -> str:
    plugins/factory/scripts/factory.py-13981-    """The build an accept attempt ran on: before the landing commits the change (`stage: build`,
    plugins/factory/scripts/factory.py-13982-    where `precheck` runs, and `stage: test`, the same digest at both, 308 R6), a digest of every

### Call 16

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    a='''    # said once, as on a put-back.
        elif (
            _before_commit(worktree, folder)'''
    b='''    # said once, as on a put-back; a change with no patch round asks git nothing more.
        elif (
            factory.patch_rounds(folder)
            and _before_commit(worktree, folder)'''
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land_base.py -k "git_cant_read_is_never_clean" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ....                                                                     [100%]
    4 passed, 133 deselected in 3.94s

### Call 17

Command:
    grep -n "^def _ready" -A40 tests/land_helpers.py; grep -n "snapshot" tests/land_helpers.py | head -20
Exit: 0
Stages: 0 0
Output:
    71-        (folder / "reviews" / "round-1").mkdir(parents=True)
    72-        for role in REVIEWED:
    73-            (folder / "reviews" / "round-1" / f"{role}.md").write_text(
    74-                _verdict(role), encoding="utf-8"
    75-            )
    76-            _recorded(folder / "reviews" / "round-1" / f"{role}.md")
    77-    return tree
    78-
    79-
    80-CHECKS = "# Checks\n\n> Acceptance checks.\n\n## It runs\n\n```sh\ntrue\n```\n"
    81-
    82-
    83-def _resnap(tree: Path) -> None:
    84-    """Build round 1's snapshot taken again, as the build left the tree: the files it wrote are
    85-    the ones the landing adds (246)."""
    50:    build round, snapshotted, that every reviewer at the full depth passed."""
    68:        factory.snapshot_path(folder, 1).write_text(
    84:    """Build round 1's snapshot taken again, as the build left the tree: the files it wrote are
    87:    factory.snapshot_path(_folder(tree), 1).write_text(
    364:    round's snapshot taken again, so the edit is no `unreviewed` signal."""

### Call 18

Command:
    sed -n 21,45p tests/test_land_base.py; sed -n 83,92p tests/land_helpers.py
Exit: 0
Output:
        _git,
        _hook,
        _landing,
        _move,
        _pass_behaviour,
        _plugin,
        _ready,
        _replies,
        _repo,
        _resnap,
    def _resnap(tree: Path) -> None:
        """Build round 1's snapshot taken again, as the build left the tree: the files it wrote are
        the ones the landing adds (246)."""
        hashes = factory._tree_hashes(tree, "main")
        factory.snapshot_path(_folder(tree), 1).write_text(
            "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8"
        )


    def _held(tree: Path) -> Path:

### Call 19

Command:
    grep -n "^def test_an_untracked_file_after_a_treeless_round_is_refused" tests/test_land_base.py
Exit: 0
Output:
    2996:def test_an_untracked_file_after_a_treeless_round_is_refused(tmp_path, capsys) -> None:

### Call 20

Command:
    python3 - <<'EOF'
    p='tests/test_land_base.py'
    s=open(p).read()
    anchor='''@needs_uv
    def test_an_untracked_file_after_a_treeless_round_is_refused(tmp_path, capsys) -> None:'''
    new='''@needs_uv
    @pytest.mark.parametrize("path", ["README.md", "made.txt"], ids=["tracked", "untracked"])
    def test_an_edit_after_its_last_review_lands_first_and_is_refused_put_back(
        tmp_path, capsys, path
    ) -> None:
        """828 (814 R4, R8): a file the build, or a done patch round, made and that was edited after
        its last review, tracked or not, is named before the yes at either landing; a first landing,
        with a patch round or without one, commits the edit on the person's yes, and a put-back
        refuses it, since its amend would commit whatever is staged."""
        for where in ("build", "round", "back"):
            (tmp_path / where).mkdir()
            root = _repo(tmp_path / where)
            if where == "back":
                tree, folder = _landed(root, "later", capsys)
            else:
                tree = _ready(root, "later", "later's one")
                folder = _folder(tree)
            if where == "build":
                (tree / path).write_text("by the build\\n", encoding="utf-8", newline="\\n")
                _resnap(tree)
            else:
                _kind_round(tree, 1, "done", {path: "by the round\\n"})
            (tree / path).write_text("after\\n", encoding="utf-8", newline="\\n")
            signals, out = _signals(root, capsys)
            assert out["clear"] is False and any(path in s for s in signals), (where, signals)
            code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
            if where == "back":
                end = factory.patch_round.done_record(tree, folder, 1)["tree"]
                assert (code, out["refusals"]) == (1, [_after(1, end, path)[1]]), (where, out)
            else:
                assert (code, out["state"]) == (0, "committed"), (where, out)
                assert _git(tree, "show", f"HEAD:{path}") == "after", where


    '''
    assert s.count(anchor)==1; s=s.replace(anchor,new+anchor); open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land_base.py -k "lands_first_and_is_refused" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    ..                                                                       [100%]
    2 passed, 137 deselected in 5.00s

### Call 21

Command:
    uv run --group dev pytest -q tests/test_land_base.py -k "git_cant_read_is_never_clean" 2>&1 | grep -E "^E |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: []
    E       assert True is False
    E           AssertionError: {'changed since its last review: kept.txt': 'unreviewed'}
    E           assert None == 'unreviewed'
    E            +  where None = <built-in method get of dict object at 0x107d5b8c0>("git couldn't read its worktree's status or a patch round's records")
    E            +    where <built-in method get of dict object at 0x107d5b8c0> = {'changed since its last review: kept.txt': 'unreviewed'}.get

### Call 22

Command:
    uv run --group dev pytest -q tests/test_land_base.py -k "git_cant_read_is_never_clean or there_before_a_round or following_the_words" 2>&1 | grep -E "^E  .*(Assert|assert)|passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ('back', {'change': '001-before', 'state': 'committed', 'refusals': [], 'filed_nits': [], ...})
    E           assert (0, []) == (1, ['there b...the landing'])
    E       AssertionError: []
    E       assert ('there before patch round 1 opened, and changed by it: scratch.txt: keep a copy of each outside the worktree, remove it here and have a patch round add it back, or leave it out before the yes' in [])
    2 failed, 5 passed, 132 deselected in 8.24s

### Call 23

Command:
    uv run --group dev pytest -q tests/test_land_base.py -k "lands_first_and_is_refused" 2>&1 | grep -E "^E  .*(Assert|assert)|passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E               AssertionError: ('round', {'change': '001-later', 'state': 'refused', 'refusals': ["untracked outside the change's folder, not in the build's snapshot: made.txt"], 'filed_nits': []})
    E               assert (1, 'refused') == (0, 'committed')
    1 failed, 1 passed, 137 deselected in 4.65s

### Call 24

Command:
    uv run --group dev pytest -q tests/test_land_base.py -k "lands_first_and_is_refused" 2>&1 | grep -E "^E  .*(Assert|assert)|passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ('back', [])
    E           assert (True is False)
    E           AssertionError: ('back', [])
    E           assert (True is False)
    2 failed, 137 deselected in 4.82s

### Call 25

Command:
    grep -n "    rel = folder" plugins/factory/scripts/round_edits.py; uv run --group dev pytest -q tests/test_land_base.py -k "lands_first_and_is_refused or git_cant_read_is_never_clean or there_before_a_round or following_the_words" 2>&1 | tail -2
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_land_base.py::test_an_edit_after_its_last_review_lands_first_and_is_refused_put_back[untracked]
    2 failed, 7 passed, 130 deselected in 12.02s

### Call 26

Command:
    sed -n 240,250p plugins/factory/scripts/round_edits.py | cat -A | head -12
Exit: 0
Stages: 0 0 0
Output:
    ········return·[]␊
    ····entries·=·factory.landing._status_entries(root,·olds=True)␊
    ····owners·=·owners·or·round_owners(root,·folder)␊
    ····if·entries·is·None·or·owners·is·None:␊
    ········return·None␊
    ····made·=·set().union(*owners["owned"].values(),·owners["after"])␊
    ····rel·=folder.relative_to(root).as_posix()·+·"/"␊
    ····counted·=·factory.landing._counted_dirty(root,·folder,·entries)␊
    ····return·sorted({p·for·p·in·counted·if·not·p.startswith(rel)·and·p·not·in·made})␊
    ␊
    ␊

### Call 27

Command:
    git diff plugins/factory/scripts/round_edits.py | grep -n "rel =\|made = set().union" ; uv run --group dev pytest -q tests/test_land_base.py -k "lands_first_and_is_refused or git_cant_read_is_never_clean or there_before_a_round or following_the_words" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    63:     made = set().union(*owned.values())
    .........                                                                [100%]
    9 passed, 130 deselected in 12.09s

### Call 28

Command:
    grep -n "remove each\|never clear\|made by none\|changed after\|put back as\|patch round's records\|unmade" plugins/factory/README.md plugins/factory/skills/build/patch-round.md plugins/factory/skills/*/SKILL.md docs/*.md | head -30
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:397:  never clear until a done patch round names them (an `unbuilt` signal). The same holds
    plugins/factory/README.md:422:  approver's `impact: breaking` is still a signal, whatever you give. A path changed after
    plugins/factory/README.md:1183:changed after it ended is named with the round and its end tree, to be put back as that round
    plugins/factory/README.md:1191:the batch is never clear.
    plugins/factory/skills/build/patch-round.md:9:an answer that changed after its last build, a line a landing review kept, or a small change the
    plugins/factory/skills/build/patch-round.md:32:On a refusal, show it and stop. With `unmade`, show each line of `unmade_said` as it reads: edits
    plugins/factory/skills/build/patch-round.md:35:after it ended is to be put back as that round left it, never removed; the round opens all the
    docs/REFERENCE.md:3930:change landed with paths that changed after its

### Call 29

Command:
    sed -n 1165,1200p plugins/factory/README.md; echo ----; sed -n 28,40p plugins/factory/skills/build/patch-round.md
Exit: 0
Output:
    | Step | What moves it on | Bound |
    | --- | --- | --- |
    | `build` | the builder's report, `build/patch-<k>.md` (`agent --task patch`) | `AGENT_TIMEOUT` |
    | `gate` | `gate --patch`'s attempt on the round's build | `GATE_TIMEOUT` plus `SLOT_WAIT` |
    | `check` | a train's round alone: `gate --patch` and each of its reviewers, the roles whose kept lines it builds and security on a sensitive path (`agent --task patch-review`), started together, each reply counted for the build its session
    | `fix` | the builder's fix (`agent --task patch-fix`), gated again; a third red gate is a `stop` | `AGENT_TIMEOUT`, twice a round |
    ----
    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch <NNN> --words <R1>
    ```

    On a refusal, show it and stop. With `unmade`, show each line of `unmade_said` as it reads: edits
    outside the change's folder that no patch round owns, on a change a train put back, which the
    landing refuses until each is dealt with as its line says. A path a round changed and that changed
    after it ended is to be put back as that round left it, never removed; the round opens all the
    same. Then take the round's steps, each named by its reading's
    `next`:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch-verdicts <NNN>

### Call 30

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    reps=[
    ('''staged. Remove it and the same yes lands the change; an edit meant to land goes in through a patch
    round. What a round made is read''','''staged. Remove it and the same yes lands the change; an edit meant to land goes in through a patch
    round. A file there before a round opened that the round changed is named apart, to be copied
    outside the worktree, removed and added back by a patch round, or left out, since removing it
    alone would throw the round's edit away. A first landing answers an edit made after the build or
    a round ended otherwise: it takes it in, since its question names it changed since its last
    review before the yes, and no edit is staged before that yes. What a round made is read'''),
    ('''opening tree to the worktree now, and a tree git can no longer read leaves the reading unread, so
    the batch is never clear.''','''opening tree to the worktree now, and a tree git can no longer read leaves the reading unread, so
    the batch is never clear: `land-check` names it at a change's first landing as on a put-back.'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w').write(s)
    p='plugins/factory/skills/build/patch-round.md'
    s=open(p).read()
    a='''after it ended is to be put back as that round left it, never removed; the round opens all the
    same.'''
    b='''after it ended is to be put back as that round left it, never removed, and one there before a round
    opened that the round changed is to be copied outside the worktree and added back by a round, or
    left out; the round opens all the same.'''
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w').write(s)

    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    a='''    out and in the worktree, since it can never land (405). Read from `git status`, so a rerun
        after a failed commit finds the build's files already staged."""'''
    b='''    out and in the worktree, since it can never land (405). Read from `git status`, so a rerun
        after a failed commit finds the build's files already staged. A path in `after`, changed since
        the round that made it ended, or one the build made changed since its review, is taken in here,
        where the question names it changed since its last review before the yes; a put-back refuses
        the same edit (`unmade_edits()`), since its amend commits whatever is staged (828)."""'''
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w').write(s)
    p='plugins/factory/scripts/round_edits.py'
    s=open(p).read()
    a='''    took in. An amend commits what is staged, so the landing refuses each, and its signals name
        each before the yes (`landing.unmade_said()`).'''
    b='''    took in. An amend commits what is staged, so the landing refuses each, and its signals name
        each before the yes (`landing.unmade_said()`): an edit after a round ended too, which a first
        landing takes in once its question has named it (`landing._ship_args()`, 828).'''
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w').write(s)
    EOF
    git diff --stat
Exit: 0
Output:
     plugins/factory/README.md                   |  8 ++-
     plugins/factory/scripts/landing.py          | 51 +++++++++++++++---
     plugins/factory/scripts/round_edits.py      | 28 ++++++----
     plugins/factory/skills/build/patch-round.md |  5 +-
     tests/test_land_base.py                     | 81 +++++++++++++++++++++++++++--
     5 files changed, 147 insertions(+), 26 deletions(-)

### Call 31

Command:
    git diff plugins/factory/scripts/ plugins/factory/README.md | head -200; uv run --group dev ruff check plugins/factory/scripts tests/test_land_base.py && uv run --group dev ruff format --check plugins/factory/scripts tests/test_land_base.py
Exit: 1
Output:
    160 |     """Which done patch round of change `folder` not yet in its landing commit
    161 |     (`patch_unamended()`) made each path outside the folder (789, 814), read from the rounds' own
    162 |     vouched records (`_rounds_made()`): `{owned, after, before}`. `owned` is round → its paths, a path two
        |                                                                                                     ^^^^^^
    163 |     rounds made the later one's (789 R5). A path a round with an end tree made that differs
    164 |     between that tree and the worktree's tree now (both written the same way, R10) is in `after`
        |

    E501 Line too long (124 > 100)
       --> plugins/factory/scripts/round_edits.py:237:101
        |
    235 |     took in. An amend commits what is staged, so the landing refuses each, and its signals name
    236 |     each before the yes (`landing.unmade_said()`): an edit after a round ended too, which a first
    237 |     landing takes in once its question has named it (`landing._ship_args()`, 828). [] for a build still uncommitted (`stage:
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^
    238 |     test`, or a commit that failed), whose edits `_ship_args()` reads, or a HEAD that isn't the
    239 |     landing's commit. None when git, or a round's records, can't be read."""
        |

    Found 3 errors.

### Call 32

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/round_edits.py'
    s=open(p).read()
    reps=[
    ('''    `{made, before, ends, now}`, `made` round → its paths, `before` round → the paths it changed
        that it makes none of, as they were there as it opened (828), `ends` round → its end tree (None
        for one recorded before 789) and `now` the worktree's tree (`worktree_tree()`). A round makes its own
        diff (`_own_paths()`) and takes''','''    `{made, before, ends, now}`, `made` round → its paths, `before` round → the paths it changed
        that it makes none of, as they were there as it opened (828), `ends` round → its end tree
        (None for one recorded before 789) and `now` the worktree's tree (`worktree_tree()`). A round
        makes its own diff (`_own_paths()`) and takes'''),
    ('''    vouched records (`_rounds_made()`): `{owned, after, before}`. `owned` is round → its paths, a path two
        rounds made the later one's (789 R5).''','''    vouched records (`_rounds_made()`): `{owned, after, before}`. `owned` is round → its paths, a
        path two rounds made the later one's (789 R5).'''),
    ('''    landing takes in once its question has named it (`landing._ship_args()`, 828). [] for a build still uncommitted (`stage:
        test`, or a commit that failed), whose edits `_ship_args()` reads, or a HEAD that isn't the
        landing's commit.''','''    landing takes in once its question has named it (`landing._ship_args()`, 828). [] for a build
        still uncommitted (`stage: test`, or a commit that failed), whose edits `_ship_args()` reads,
        or a HEAD that isn't the landing's commit.'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    sed -n 96,112p plugins/factory/scripts/round_edits.py; uv run --group dev ruff check plugins/factory/scripts tests/test_land_base.py && uv run --group dev ruff format --check plugins/factory/scripts tests/test_land_base.py
Exit: 1
Output:
    100 |     that it makes none of, as they were there as it opened (828), `ends` round → its end tree
    101 |     (None for one recorded before 789) and `now` the worktree's tree (`worktree_tree()`). A round
    102 |     makes its own diff (`_own_paths()`) and takes in what an unfinished round before it changed from its opening
        |                                                                                                     ^^^^^^^^^^^^
    103 |     to its end tree (`_end_tree()`, 789 R6), where that is still uncommitted, differing between the
    104 |     change's commit (`HEAD`, or the commit a stopped rebase replays) and now, and the round's own
        |

    E501 Line too long (101 > 100)
       --> plugins/factory/scripts/round_edits.py:239:101
        |
    237 |     landing takes in once its question has named it (`landing._ship_args()`, 828). [] for a build
    238 |     still uncommitted (`stage: test`, or a commit that failed), whose edits `_ship_args()` reads,
    239 |     or a HEAD that isn't the landing's commit. None when git, or a round's records, can't be read."""
        |                                                                                                     ^
    240 |     if not _landed_put_back(root, folder):
    241 |         return []
        |

    Found 2 errors.

### Call 33

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/round_edits.py'
    s=open(p).read()
    reps=[
    ('''    makes its own diff (`_own_paths()`) and takes in what an unfinished round before it changed from its opening
        to its end tree (`_end_tree()`, 789 R6), where that is still uncommitted, differing between the
        change's commit''','''    makes its own diff (`_own_paths()`) and takes in what an unfinished round before it changed
        from its opening to its end tree (`_end_tree()`, 789 R6), where that is still uncommitted,
        differing between the change's commit'''),
    ('''    or a HEAD that isn't the landing's commit. None when git, or a round's records, can't be read."""''','''    or a HEAD that isn't the landing's commit. None when git, or a round's records, can't be
        read."""'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts tests/test_land_base.py && uv run --group dev ruff format --check plugins/factory/scripts tests/test_land_base.py
Exit: 1
Output:
    E501 Line too long (119 > 100)
       --> plugins/factory/scripts/round_edits.py:104:101
        |
    102 |     makes its own diff (`_own_paths()`) and takes in what an unfinished round before it changed
    103 |     from its opening to its end tree (`_end_tree()`, 789 R6), where that is still uncommitted,
    104 |     differing between the change's commit (`HEAD`, or the commit a stopped rebase replays) and now, and the round's own
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^
    105 |     `BASE-TREE:` holds it as the end tree does. It makes none of the paths its ask lists as
    106 |     untracked as it opened that no earlier round made and, before the landing commit is made, the
        |

    Found 1 error.

### Call 34

Command:
    uv run --group dev ruff check plugins/factory/scripts tests && uv run --group dev ruff format --check plugins/factory/scripts tests | tail -2; git grep -n "{owned, after}\|\"owned\": {}, \"after\": {}}" -- . ':!.sdlc'
Exit: 0
Output:
    E501 Line too long (116 > 100)
       --> plugins/factory/scripts/round_edits.py:105:101
        |
    103 |     from its opening to its end tree (`_end_tree()`, 789 R6), where that is still uncommitted,
    104 |     differing between the change's commit (`HEAD`, or the commit a stopped rebase replays) and
    105 |     now, and the round's own `BASE-TREE:` holds it as the end tree does. It makes none of the paths its ask lists as
        |                                                                                                     ^^^^^^^^^^^^^^^^
    106 |     untracked as it opened that no earlier round made and, before the landing commit is made, the
    107 |     newest build round's snapshot doesn't name (733): an unfinished round hands on none of its own
        |

    Found 1 error.
    tests/test_land_base.py:3298:    args, why, _ = factory.landing._ship_args(tree, folder, {"owned": {}, "after": {}})

### Call 35

Command:
    uv run --group dev ruff check plugins/factory/scripts tests && uv run --group dev ruff format --check plugins/factory/scripts tests | tail -2
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    259 files already formatted

### Call 36

Command:
    uv run --group dev ruff check plugins/factory/scripts/round_edits.py && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 828 2>&1 | tail -25
Exit: 1
Stages: 1
Output:
    E501 Line too long (117 > 100)
      --> plugins/factory/scripts/round_edits.py:15:101
       |
    13 | round made that changed after that round ended, with that round and its end tree; or made by none,
    14 | any other uncommitted path, which the landing refuses, one a round changed that was there as it
    15 | opened named in `before` with that round, for the landing's words alone (828). A round makes what it changed from its
       |                                                                                                     ^^^^^^^^^^^^^^^^^
    16 | `BASE-TREE:` to its `DONE-TREE:`, and what a round before it that ended unfinished (a vouched
    17 | `STOP-TREE:` or `ASIDE-TREE:`) changed where the done round opened on it unchanged; a file its ask
       |

    Found 1 error.

### Call 37

Command:
    sed -n 10,24p plugins/factory/scripts/round_edits.py && uv run --group dev ruff check plugins/factory/scripts/round_edits.py && uv run --group dev ruff format --check plugins/factory/scripts/round_edits.py
Exit: 1
Output:
    unfinished (a vouched `STOP-TREE:` or `ASIDE-TREE:`) changed where the done round opened on it
    unchanged; a file its ask lists as untracked as it opened (`UNTRACKED:`) is none of its unless an earlier round made it or,
    before the landing commit is made, the build's snapshot names it. A done round recorded before 789,
    with no end tree, is read as 780 read it, from its opening tree to the worktree now, less a later
    deletion and an untracked file its snapshot doesn't name. `round_paths()` is one round's paths
    before those splits, which a train's pair compares; a round still running is the one exception,
    its build the worktree as it stands (`_patch_diff()`).

    E501 Line too long (123 > 100)
      --> plugins/factory/scripts/round_edits.py:18:101
       |
    16 | it changed from its `BASE-TREE:` to its `DONE-TREE:`, and what a round before it that ended
    17 | unfinished (a vouched `STOP-TREE:` or `ASIDE-TREE:`) changed where the done round opened on it
    18 | unchanged; a file its ask lists as untracked as it opened (`UNTRACKED:`) is none of its unless an earlier round made it or,
       |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^
    19 | before the landing commit is made, the build's snapshot names it. A done round recorded before 789,
    20 | with no end tree, is read as 780 read it, from its opening tree to the worktree now, less a later
       |

    Found 1 error.

### Call 38

Command:
    uv run --group dev ruff check plugins tests && uv run --group dev ruff format --check plugins tests | tail -1 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 828 2>&1 | tail -25
Exit: 1
Stages: 1
Output:
    E501 Line too long (124 > 100)
      --> plugins/factory/scripts/round_edits.py:20:101
       |
    18 | unchanged; a file its ask lists as untracked as it opened (`UNTRACKED:`) is none of its unless an
    19 | earlier round made it or, before the landing commit is made, the build's snapshot names it. A done
    20 | round recorded before 789, with no end tree, is read as 780 read it, from its opening tree to the worktree now, less a later
       |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^
    21 | deletion and an untracked file its snapshot doesn't name. `round_paths()` is one round's paths
    22 | before those splits, which a train's pair compares; a round still running is the one exception,
       |

    Found 1 error.

### Call 39

Command:
    uv run --group dev ruff check plugins tests && uv run --group dev ruff format --check plugins tests | tail -1 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 828 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 7.130 tests/test_registry.py
    remote-gate-time 13.418 tests/test_release.py
    remote-gate-time 26.023 tests/test_remote_gate.py
    remote-gate-time 0.301 tests/test_session_temp.py
    remote-gate-time 3.083 tests/test_ship_marker.py
    remote-gate-time 21.462 tests/test_stage_lifecycle.py
    remote-gate-time 6.754 tests/test_suite_shape.py
    remote-gate-time 6.818 tests/test_supervisor.py
    remote-gate-time 92.320 tests/test_train_gate.py
    remote-gate-time 73.479 tests/test_train_resolve.py
    remote-gate-time 10.096 tests/test_trial.py
    remote-gate-time 1.292 tests/test_upstream.py
    remote-gate-time 25.176 tests/test_windows.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_land.py::test_land_check_signals_or_excludes_a_kept_change - AssertionError: {'batch': [{'change': '001-kept', 'worktree': '/tmp/pytest-of-runner/pytest-0/popen-gw0/test_land_check_signals_or_exc0/host', 'decision': 'READY
    FAILED tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out - AssertionError: landing._before_commit reads the state: list it
    FAILED tests/test_stage_lifecycle.py::test_a_function_names_the_stages_its_entry_says - AssertionError: landing._unreviewed_at_test names (), its entry ('test', 'shipped')
    FAILED tests/test_land_base.py::test_a_first_landing_reads_the_rounds_once - AssertionError: ['001-once', '001-once']
    Remote gate red (red at gate (4): pytest, gate (1): pytest): run 53165318699

### Call 40

Command:
    sed -n 3515,3575p plugins/factory/scripts/landing.py; grep -n "_unreviewed_at_test\|_landed_put_back\|put_back_owners" tests/test_stage_lifecycle.py plugins/factory/scripts/run_records.py | head
Exit: 0
Stages: 2 0
Output:
        if pre is None:
            return {**out, "refusal": f"preflight couldn't be read: {said.strip()[-300:]}"}
        out["pre"] = pre
        out["unreviewed"] = unreviewed = _unreviewed_at_test(root, folder, cfg, owners)
        # Only `auto` reads the signals, so only its recheck runs the host's probe (365 R7).
        signals, excluded = land_signals(
            folder, root, decision, cfg, pre, unreviewed=unreviewed, probe=by == "auto", owners=owners
        )
        if excluded:
            return {**out, "refusal": f"ship it by hand: {'; '.join(excluded)}"}
        if by == "auto" and signals:
            return {**out, "refusal": f"the gate is the person's: {'; '.join(signals)}"}
        at_test = meta.get("stage") == "test"
        if at_test and impact is None:
            return {**out, "refusal": "no impact to set: decision.md has no - IMPACT:"}
        # Cases run after the yes, a result it never showed included, never land on it (632 R7).
        if at_test and (why := cases_unseen(root, folder, read_shown(root)[0], pre)):
    ugrep: warning: plugins/factory/scripts/run_records.py: No such file or directory
    822:        "board.state closing._close_here factory._commit_failed round_edits._landed_put_back "
    831:        "landing._land_step landing._unreviewed_at_test"

### Call 41

Command:
    grep -n "def test_no_function_that_decides_by_a_stage_is_left_out" -B5 -A45 tests/test_stage_lifecycle.py | head -90; sed -n 800,840p tests/test_stage_lifecycle.py
Exit: 0
Output:
        ("shipped", "plan spike design build test ship dropped"): (
            "board.state closing._close_here factory._commit_failed round_edits._landed_put_back "
            "run_records.landed_tip sdlc._shipped"
        ),
        ("ship shipped dropped", "plan spike design build test"): "sdlc.cmd_intake",
        ("test", "plan spike design build ship shipped dropped"): (
            "factory._before_commit factory.cmd_ask landing.accept_due sdlc.cmd_gate "
            "train._join_refusal"
        ),
        ("test shipped", "plan spike design build ship dropped"): (
            "landing._land_step landing._unreviewed_at_test"
        ),
        ("build", "plan spike design test ship shipped dropped"): (
            "autopilot.hand_back factory._record_owed factory.cmd_sweep factory.cmd_tell "
            "factory.fable_refusals factory.landing_facts factory.person_stop run_state.loop_state"
        ),
        ("build test shipped", "plan spike design ship dropped"): "factory.accept_build",
        ("plan", "spike design build test ship shipped dropped"): "factory.cmd_write_spec",
    }
    # The functions that hand the stage on, or take the word for something else, each why.

### Call 42

Command:
    grep -n "def _before_commit" -A12 plugins/factory/scripts/factory.py; grep -n "def _land_step" -A15 plugins/factory/scripts/landing.py
Exit: 0
Output:
    14213-    `FINDINGS_HEAD`."""
    14214-    path = folder / "findings.md"
    14215-    text = path.read_text(encoding="utf-8") if path.is_file() else FINDINGS_HEAD
    14216-    lines = text.splitlines()
    3600:def _land_step(root: Path, ident: str, by: str) -> int:
    3601-    """`cmd_land()`'s body, under the memo it opens."""
    3602-    folder, refusal = factory.find_change(root, ident)
    3603-    out: dict = {"change": None, "state": "refused", "refusals": [], "filed_nits": []}
    3604-    refusal = factory.by_refusal(root, by) or refusal
    3605-    if refusal:
    3606-        return factory.emit({**out, "refusals": [refusal]}, 1)
    3607-    out["change"] = folder.name
    3608-    nits: list[str] = []
    3609-    ready_ = _land_readiness(root, folder, by)
    3610-    if ready_["refusal"]:
    3611-        return factory.emit({**out, "refusals": [ready_["refusal"]]}, 1)
    3612-    meta, impact, pre, unreviewed = (ready_[k] for k in ("meta", "impact", "pre", "unreviewed"))
    3613-    whose = {"persons": ready_["persons"], "proposed": ready_["proposed"]}
    3614-    # Before anything is committed, every gate, build and accept record in the folder is one the
    3615-    # script wrote (199); the train then gates the commit made here, a train of one included.

### Call 43

Command:
    grep -n "^def _reads" -A30 tests/test_stage_lifecycle.py
Exit: 0
Output:
    897-        or isinstance(n, ast.Call) and any(
    898-            isinstance(a, ast.Constant) and a.value == "stage" for a in n.args)
    899-        for n in loads if not isinstance(n, ast.Attribute)
    900-    ) or any(isinstance(n, ast.Attribute) and n.attr == "kind"
    901-             and module in ("closing", "land_change") for n in loads)  # fmt: skip
    902-    return module != "metrics" and (taken or asked)
    903-
    904-
    905-def _named(module: str, fn: ast.AST, shared: dict[str, ast.AST]) -> tuple[str, ...]:
    906-    """The stages a function's source names: in each comparison with the stage, itself or through
    907-    a name given it, those written there or in a collection the name compared with was given, in
    908-    the function or, from `shared`, at the top of its script."""
    909-    own = _assigned(fn)
    910-    stages = {name for name, value in own.items() if _is_stage(module, value)
    911-              and not any(isinstance(n, ast.Compare) for n in ast.walk(value))}  # fmt: skip
    912-    found: set[str] = set()
    913-    for n in ast.walk(fn):
    914-        if not isinstance(n, ast.Compare):
    915-            continue
    916-        names = {x.id for x in ast.walk(n) if isinstance(x, ast.Name)}

### Call 44

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    reps=[
    ('''    if _before_commit(root, folder):
            return land_unreviewed(root, folder, cfg)
        return patch_unreviewed(root, folder, owners)


    def _before_commit(root: Path, folder: Path) -> bool:
        """Whether change `folder`'s landing commit is still to make: at `stage: test`, or shipped
        with its commit failed (277)."""
        stage = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8")).get(
            "stage"
        )
        return stage == "test" or (stage == "shipped" and factory._commit_failed(root, folder))
    ''','''    stage = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8")).get(
            "stage"
        )
        if stage == "test" or (stage == "shipped" and factory._commit_failed(root, folder)):
            return land_unreviewed(root, folder, cfg)
        return patch_unreviewed(root, folder, owners)
    '''),
    ('''    # Before its landing commit, rounds that won't read are refused as `land` refuses them (828),
        # said once, as on a put-back; a change with no patch round asks git nothing more.
        elif (
            factory.patch_rounds(folder)
            and _before_commit(worktree, folder)
            and factory.round_edits.round_owners(worktree, folder) is None
            and (unreviewed is not None or _asks_read(worktree, folder))
        ):
            add("unreviewed", ROUNDS_UNREAD)
    ''','''    # Before its landing commit, where `unmade_edits()` reads none, rounds that won't read are
        # refused as `land` refuses them (828), said once, as on a put-back; a change with no patch
        # round asks git nothing more.
        elif (
            factory.patch_rounds(folder)
            and (owners or factory.round_edits.round_owners(worktree, folder)) is None
            and (unreviewed is not None or _asks_read(worktree, folder))
        ):
            add("unreviewed", ROUNDS_UNREAD)
    '''),
    ('''    # Before anything is committed, stacked or gated (780): an amend commits what is staged. One
        # reading of the rounds' owners serves each reader below (789).
        owners = factory.round_edits.put_back_owners(root, folder)
    ''','''    # Before anything is committed, stacked or gated (780): an amend commits what is staged. One
        # reading of the rounds' owners serves each reader below (789), and, before the landing commit,
        # the commit `cmd_land()` makes (814 R8, 828).
        if meta.get("stage") == "test" or factory._commit_failed(root, folder):
            owners = factory.round_edits.round_owners(root, folder)
        else:
            owners = factory.round_edits.put_back_owners(root, folder)
        out["owners"] = owners
    '''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a[:80]; s=s.replace(a,b)
    a='''        if (owners := factory.round_edits.round_owners(root, folder)) is None:
                return _land_refused(root, folder, out, ROUNDS_UNREAD, None)'''
    b='''        if (owners := ready_["owners"]) is None:
                return _land_refused(root, folder, out, ROUNDS_UNREAD, None)'''
    assert s.count(a)==2; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    grep -n 'out: dict = {"refusal": None' plugins/factory/scripts/landing.py
Exit: 0
Output:
    3522:    out: dict = {"refusal": None, "before": [], "pre": None, "unreviewed": (), "impact": None}

### Call 45

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    reps=[
    ('''    out: dict = {"refusal": None, "before": [], "pre": None, "unreviewed": (), "impact": None}''',
    '''    out: dict = {
            "refusal": None, "before": [], "pre": None, "unreviewed": (), "impact": None, "owners": None
        }'''),
    ('''    `accept_due()`, `cases`); and what the landing reads on the way (`meta`, `pre`, `unreviewed`,
        and `impact`:''','''    `accept_due()`, `cases`); and what the landing reads on the way (`meta`, `pre`, `unreviewed`,
        `owners`, the one `round_owners()` reading, before the landing commit or on a put-back, else
        None, and `impact`:'''),
    ('''    `owners` is the caller's `put_back_owners()`, read once for every reader here (789).''',
    '''    `owners` is the caller's `put_back_owners()`, or before the landing commit its
        `round_owners()`, read once for every reader here (789, 828).'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a[:80]; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/landing.py && uv run --group dev ruff check plugins tests && sed -n 3518,3530p plugins/factory/scripts/landing.py && uv run --group dev pytest -q -n 4 tests/test_land_base.py tests/test_stage_lifecycle.py tests/test_land.py 2>&1 | tail -6
Exit: 0
Stages: 1 0
Output:
        `accept_due()`, `cases`); and what the landing reads on the way (`meta`, `pre`, `unreviewed`,
        `owners`, the one `round_owners()` reading, before the landing commit or on a put-back, else
        None, and `impact`: the person's from the train (`persons`, 275 R4, R6), else the approver's
        (`proposed`)). The gate's rule is the script's, never only the skill's: a change only a person
        can ship is refused whoever passed the gate. The train's reading asks the same question before
        it names `commit`."""
        out: dict = {
            "refusal": None,
            "before": [],
            "pre": None,
            "unreviewed": (),
            "impact": None,
            "owners": None,
    E         Use -v to get more diff)

    tests/test_land.py:1692: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_land_check_signals_or_excludes_a_kept_change
    1 failed, 286 passed in 116.63s (0:01:56)
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 46

Command:
    uv run --group dev pytest -q tests/test_land.py -k test_land_check_signals_or_excludes_a_kept_change -vv 2>&1 | grep -E "^E " | head -20; grep -n "def test_land_check_signals_or_excludes_a_kept_change" -A40 tests/test_land.py | head -60
Exit: 0
Stages: 0 0
Output:
    1689-    assert said in signals, ("stopped", signals)
    1690-    vouch(2, ask=names, done="DONE\nREVIEWED: no\n")
    1691-    code, out = _run(capsys, L.cmd_land_check, root, [])
    1692-    assert out["batch"][0]["signals"] == [] and out["clear"] is True, out
    1693-
    1694-
    1695-def _patch_records(folder: Path, monkeypatch):
    1696-    """A writer of patch round `k`'s records in change `folder`, `write(k, ask=…, stop=…, done=…)`,
    1697-    each one the ledger vouches for; an ask record's `BASE-TREE:` line is added to it."""
    1698-    written, real = set(), factory.vouched
    1699-
    1700-    def write(k: int, **records: str) -> None:
    1701-        for kind, text in records.items():
    1702-            path = factory.patch_path(folder, k, kind)
    1703-            path.parent.mkdir(parents=True, exist_ok=True)
    1704-            text += f"BASE-TREE: {'b' * 40}\n" if kind == "ask" else ""
    1705-            path.write_text(text, encoding="utf-8", newline="\n")
    1706-            written.add(path)
    1707-
    1708-    monkeypatch.setattr(factory, "vouched", lambda r, f, p: p in written or real(r, f, p))

### Call 47

Command:
    grep -n "_patch_records(" tests/*.py | head; sed -n 1708,1715p tests/test_land.py
Exit: 0
Output:
    tests/test_land.py:1682:    vouch = _patch_records(folder, monkeypatch)
    tests/test_land.py:1695:def _patch_records(folder: Path, monkeypatch):
    tests/test_land.py:1718:    vouch = _patch_records(folder, monkeypatch)
        monkeypatch.setattr(factory, "vouched", lambda r, f, p: p in written or real(r, f, p))
        return write


    def test_a_running_patch_round_is_a_wait_at_the_landing(tmp_path, capsys, monkeypatch) -> None:
        """519 R1: while a change's newest patch round runs, `land-check` gives it an `unbuilt` signal
        that says to wait, ahead of its other `unbuilt` ones, so a batch with nothing else to signal is
        never clear; the change is in the batch, never excluded, and the question holds the words."""

### Call 48

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    a='''    each one the ledger vouches for; an ask record's `BASE-TREE:` line is added to it."""'''
    b='''    each one the ledger vouches for; an ask record's `BASE-TREE:` line, the worktree's tree as it
        is written, is added to it, so git reads the round (828)."""'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''            text += f"BASE-TREE: {'b' * 40}\\n" if kind == "ask" else ""'''
    b='''            base = factory.worktree_tree(folder.parents[2]) if kind == "ask" else None
                text += f"BASE-TREE: {base}\\n" if kind == "ask" else ""'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "kept_change or running_patch_round_is_a_wait" 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_land_check_signals_or_excludes_a_kept_change
    1 failed, 2 passed, 93 deselected in 9.01s

### Call 49

Command:
    uv run --group dev pytest -q tests/test_land.py -k "kept_change" 2>&1 | grep -E "^E |test_land.py:[0-9]+" | head -8; grep -n "def _checked_alone" -A15 tests/test_land.py | head -20
Exit: 0
Stages: 0 0
Output:
    E
    E         Left contains 2 more items, first extra item: 'the landing review kept 1 change(s) in land-1: /sdlc-factory:build 001 builds them'
    E         Use -v to get more diff)
    tests/test_land.py:1692: AssertionError
    1604:def _checked_alone(tmp_path: Path, monkeypatch) -> tuple[Path, Path]:
    1605-    """A ready change `001-kept` in a bare folder, which `land-check` reads with nothing else to
    1606-    signal: its preflight empty, its parts none, its conflicts none, its impact minor."""
    1607-    L, root = factory.landing, tmp_path / "host"
    1608-    folder = root / ".sdlc" / "work" / "001-kept"
    1609-    folder.mkdir(parents=True)
    1610-    (folder / "intent.md").write_text(
    1611-        "---\nid: 001\nstage: test\n---\n\n# 001 — Kept\n\n## Problem\n\nIt.\n\n## Outcome\n\n"
    1612-        "- Done.\n",
    1613-        encoding="utf-8",
    1614-    )
    1615-    (folder / "decision.md").write_text(
    1616-        "DECISION: READY\n\nIt does.\n\n- IMPACT: minor — a test\n", encoding="utf-8"
    1617-    )
    1618-    ready = [{"change": folder.name, "worktree": str(root), "decision": "READY", "overlaps": []}]
    1619-    monkeypatch.setattr(factory.parking, "ready", lambda root: ready)

### Call 50

Command:
    git checkout -p -- tests/test_land.py </dev/null >/dev/null 2>&1; git diff --stat tests/test_land.py; sed -n 1619,1635p tests/test_land.py; grep -c "_checked_alone(" tests/test_land.py
Exit: 0
Output:
     tests/test_land.py | 6 ++++--
     1 file changed, 4 insertions(+), 2 deletions(-)
        monkeypatch.setattr(factory.parking, "ready", lambda root: ready)
        monkeypatch.setattr(L, "_preflight", lambda folder, tree: ({}, ""))
        monkeypatch.setattr(L, "_unreviewed_at_test", lambda root, folder, cfg, owners=None: [])
        monkeypatch.setattr(L, "resolution_signals", lambda root, folder, cfg: [])
        parts = {"checks": [], "person": [], "cases": {}, "undone": [], "assumed": [], "recover": [],
                 "nits": []}  # fmt: skip
        monkeypatch.setattr(L, "land_parts", lambda folder, pre, root=None, cfg=None: parts)
        return root, folder


    # The words of the person's fix a change carries from an earlier landing (400 R3).
    CARRIED_WORDS = "add the fixed file"


    def _carrying(folder: Path, monkeypatch, vouch: bool = True, ticked: bool = True) -> None:
        """Change `folder` carries fix `R1` (`runs/land-fix-carried`), the ledger vouching for it
        as `vouch` says, its ticked `(person, fix)` line in `decisions.md`, or unticked."""
    6

### Call 51

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    reps=[
    ('''    each one the ledger vouches for; an ask record's `BASE-TREE:` line, the worktree's tree as it
        is written, is added to it, so git reads the round (828)."""''','''    each one the ledger vouches for; an ask record's `BASE-TREE:` line is added to it."""'''),
    ('''            base = factory.worktree_tree(folder.parents[2]) if kind == "ask" else None
                text += f"BASE-TREE: {base}\\n" if kind == "ask" else ""''','''            text += f"BASE-TREE: {'b' * 40}\\n" if kind == "ask" else ""'''),
    ('''    """A ready change `001-kept` in a bare folder, which `land-check` reads with nothing else to
        signal: its preflight empty, its parts none, its conflicts none, its impact minor."""''','''    """A ready change `001-kept` in a bare folder, which `land-check` reads with nothing else to
        signal: its preflight empty, its parts none, its conflicts none, its impact minor, and its
        patch rounds' owners read, none (828)."""'''),
    ('''    monkeypatch.setattr(L, "resolution_signals", lambda root, folder, cfg: [])
        parts = {''','''    monkeypatch.setattr(L, "resolution_signals", lambda root, folder, cfg: [])
        owners = {"owned": {}, "after": {}, "before": {}}
        monkeypatch.setattr(factory.round_edits, "round_owners", lambda root, folder: owners)
        parts = {'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a[:60]; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    git diff tests/test_land.py; uv run --group dev pytest -q -n 4 tests/test_land.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
     def _checked_alone(tmp_path: Path, monkeypatch) -> tuple[Path, Path]:
         """A ready change `001-kept` in a bare folder, which `land-check` reads with nothing else to
    -    signal: its preflight empty, its parts none, its conflicts none, its impact minor."""
    +    signal: its preflight empty, its parts none, its conflicts none, its impact minor, and its
    +    patch rounds' owners read, none (828)."""
         L, root = factory.landing, tmp_path / "host"
         folder = root / ".sdlc" / "work" / "001-kept"
         folder.mkdir(parents=True)
    @@ -1620,6 +1621,8 @@ def _checked_alone(tmp_path: Path, monkeypatch) -> tuple[Path, Path]:
         monkeypatch.setattr(L, "_preflight", lambda folder, tree: ({}, ""))
         monkeypatch.setattr(L, "_unreviewed_at_test", lambda root, folder, cfg, owners=None: [])
         monkeypatch.setattr(L, "resolution_signals", lambda root, folder, cfg: [])
    +    owners = {"owned": {}, "after": {}, "before": {}}
    +    monkeypatch.setattr(factory.round_edits, "round_owners", lambda root, folder: owners)
         parts = {"checks": [], "person": [], "cases": {}, "undone": [], "assumed": [], "recover": [],
                  "nits": []}  # fmt: skip
         monkeypatch.setattr(L, "land_parts", lambda folder, pre, root=None, cfg=None: parts)
    ........................                                                 [100%]
    96 passed in 16.80s

### Call 52

Command:
    grep -n "round_owners(worktree, folder)) is None" plugins/factory/scripts/landing.py
Exit: 0
Output:
    2024:        and (owners or factory.round_edits.round_owners(worktree, folder)) is None

### Call 53

Command:
    uv run --group dev pytest -q tests/test_land_base.py -k "git_cant_read_is_never_clean" 2>&1 | grep -E "^E       Assert|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: []
    2 failed, 2 passed, 135 deselected in 4.48s

### Call 54

Command:
    uv run --group dev pytest -q tests/test_land_base.py -k "git_cant_read_is_never_clean or reads_the_rounds_once" 2>&1 | tail -1 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 828 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    5 passed, 134 deselected in 6.37s
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 55

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 828 2>&1 | grep -iE "passed|failed|green|red|nothing" | tail -6; git status --short; git grep -n "remove each" -- README.md docs plugins/factory/README.md plugins/factory/skills | head
Exit: 0
Stages: 1 0
Output:
    828-landing-words-for-patch-round-files: this code already passed an earlier check (2027-01-01T16:44:57Z), which the round's snapshot takes as its gate; nothing ran
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/round_edits.py
     M plugins/factory/skills/build/patch-round.md
     M tests/test_land.py
     M tests/test_land_base.py
    ?? .sdlc/work/

