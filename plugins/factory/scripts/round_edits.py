"""round_edits — which patch round made each edit, apart from `landing.py` (814).

A patch round reworks a change at `stage: test`, or one a landing train put back, and the landing
takes in what its done rounds made. This module is the one reading of which round made each path
outside the change folders, for every reader: the landing's first commit (`_ship_args()`,
`_patch_plan()`), its amend on a put-back (`_amend_patch()`), its signals and question, the patch
round's opening (`_unmade_named()`), and the train's reading and its pairs (`_shared_paths()`).
None of them compares a round's trees, snapshots or lists of untracked files for itself, which
`tests/test_modules.py` holds.

`round_owners()` gives each path one of three answers, for the done rounds not yet in the landing
commit (`patch_unamended()`): `owned`, the round that made it (the later of two); `after`, a path a
round made that changed after that round ended, with that round and its end tree; or made by none,
any other uncommitted path, which the landing refuses, one a round changed that was there as it
opened named in `before` with that round, for the landing's words alone (828). A round makes what
it changed from its `BASE-TREE:` to its `DONE-TREE:`, and what a round before it that ended
unfinished (a vouched `STOP-TREE:` or `ASIDE-TREE:`) changed where the done round opened on it
unchanged; a file its ask lists as untracked as it opened (`UNTRACKED:`) is none of its unless an
earlier round made it or, before the landing commit is made, the build's snapshot names it. A done
round recorded before 789, with no end tree, is read as 780 read it, from its opening tree to the
worktree now, less a later deletion and an untracked file its snapshot doesn't name.
`round_paths()` is one round's paths before those splits, which a train's pair compares; a round
still running is the one exception, its build the worktree as it stands (`_patch_diff()`).

When git, or a round's vouched record, can't be read, the answer is None, never clean: every
caller treats it as unread and refuses or asks. The module only reads: it stages, commits, amends
and writes nothing, every record and the commit staying in `landing.py`, and it words nothing,
the landing's words (`unmade_said()`) staying the landing's. Every record is read through
`vouched()`, or a reader that checks it.

The line between here and `factory.py` is a rule `tests/test_modules.py` holds: a function lives
here when it is the reading's named entry or only code here calls it. `factory.py` loads this file
by path and binds `factory` here to a live view of its own names right after, so a test's stand-in
on `factory.round_edits.<name>` reaches every caller; `factory` is unbound while this file loads,
so nothing evaluated at load may read it.
"""

from __future__ import annotations

import os
from pathlib import Path

factory = None  # factory.py's own names, bound by factory.py right after it loads this file


def _tree_paths(root: Path, old: str, new: str) -> set[str] | None:
    """The paths that differ between trees `old` and `new` outside the change folders, as
    `_patch_diff()` reads a round's build; None when git can't read either tree."""
    names = factory._git_z(root, "diff-tree", "-r", "--name-only", "-z", "--no-renames", old, new)
    if names is None:
        return None
    work = factory.work_rel(root) + "/"
    return {p for p in names if not p.startswith(work)}


def _end_tree(root: Path, folder: Path, k: int) -> str | None:
    """Round `k`'s tree as it ended unfinished: its vouched stop record's `STOP-TREE:` (789 R2), or
    its vouched aside record's `ASIDE-TREE:` (614 R8); None with neither record or line."""
    for record, said in (
        ("stop", factory.PATCH_STOP_TREE_RE),
        ("aside", factory.run_records.PATCH_ASIDE_TREE_RE),
    ):
        path = factory.patch_path(folder, k, record)
        if factory.vouched(root, folder, path):
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
            return next((m.group(1) for x in lines if (m := said.match(x))), None)
    return None


def _own_paths(root: Path, folder: Path, k: int, ask: dict, untracked: set[str]) -> dict | None:
    """Done round `k`'s own diff, its ask record `ask`: `{paths, end}`, the paths it changed from
    its `BASE-TREE:` to its `DONE-TREE:` and that tree; or, recorded before 789 with no end tree
    (`end` None), 780's reading, its diff to the worktree now less a later deletion
    (`_gone_unmade()`) and a file `untracked` now that its vouched snapshot doesn't name (R7).
    None when git, or the snapshot such a file needs, can't be read."""
    done = factory.patch_round.done_record(root, folder, k)
    end = done["tree"] if done else None
    if end:
        paths = _tree_paths(root, ask["base"], end)
        return None if paths is None else {"paths": paths, "end": end}
    listed = factory.patch_round._patch_diff(root, ask["base"])[1]
    if listed is None:
        return None
    gone = [p for p in listed if not os.path.lexists(root / p)]
    later = _gone_unmade(root, folder, k, gone) if gone else set()
    if later is None:
        return None
    paths = {p for p in listed if p not in later}
    if fresh := paths & untracked:
        record = factory.patch_path(folder, k, "snapshot")
        snap = factory.read_snapshot_file(record) if factory.vouched(root, folder, record) else None
        if snap is None:
            return None
        paths -= {p for p in fresh if p not in snap}
    return {"paths": paths, "end": None}


def _rounds_made(root: Path, folder: Path, rounds: list[int]) -> dict | None:
    """What each of done rounds `rounds` made, oldest first, before `round_owners()` splits it:
    `{made, before, ends, now}`, `made` round → its paths, `before` round → the paths it changed
    that it makes none of, as they were there as it opened (828), `ends` round → its end tree
    (None for one recorded before 789) and `now` the worktree's tree (`worktree_tree()`). A round
    makes its own diff (`_own_paths()`) and takes in what an unfinished round before it changed
    from its opening to its end tree (`_end_tree()`, 789 R6), where that is still uncommitted,
    differing between the change's commit (`HEAD`, or the commit a stopped rebase replays) and
    now, and the round's own `BASE-TREE:` holds it as the end tree does. It makes none of the
    paths its ask lists as untracked as it opened that no earlier round made and, before the
    landing commit is made, the newest build round's snapshot doesn't name (733): an unfinished
    round hands on none of its own either. None when git, or a round's records, can't be read."""
    now = factory.worktree_tree(root)
    if now is None:
        return None
    commit = "REBASE_HEAD" if factory._rebasing(root) else "HEAD"
    uncommitted = _tree_paths(root, commit, now)
    listed = factory._git_z(root, "ls-files", "-z", "--others", "--exclude-standard")
    if uncommitted is None or listed is None:
        return None
    untracked = set(listed)
    built: set[str] = set()
    if not _landed_put_back(root, folder):
        built = set(factory.read_snapshot(folder, factory.build_round(folder)) or {})
    asks = factory.patch_asks(root, folder)
    made: dict[int, set[str]] = {}
    before: dict[int, set[str]] = {}
    ends: dict[int, str | None] = {}
    handed: dict[int, tuple[set[str], str]] = {}
    earlier: set[str] = set()
    for k in [j for j in factory.patch_rounds(folder) if j <= max(rounds, default=0)]:
        ask = asks.get(k)
        if ask is None:
            if k in rounds:
                return None
            continue
        took: set[str] = set()
        if k in rounds:
            own = _own_paths(root, folder, k, ask, untracked)
            if own is None:
                return None
            for paths, tree in handed.values():
                if (moved := _tree_paths(root, tree, ask["base"])) is None:
                    return None
                took |= paths - moved
            paths, ends[k] = own["paths"], own["end"]
        elif tree := _end_tree(root, folder, k):
            if (paths := _tree_paths(root, ask["base"], tree)) is None:
                return None
            paths &= uncommitted
        else:
            continue
        there = set(ask["untracked"]) - earlier - built - took
        mine = (paths | took) - there
        if k in rounds:
            made[k], before[k] = mine, (paths | took) & there
        else:
            handed[k] = (mine, tree)
        earlier |= mine
    return {"made": made, "before": before, "ends": ends, "now": now}


def round_owners(root: Path, folder: Path) -> dict | None:
    """Which done patch round of change `folder` not yet in its landing commit
    (`patch_unamended()`) made each path outside the folder (789, 814), read from the rounds' own
    vouched records (`_rounds_made()`): `{owned, after, before}`. `owned` is round → its paths, a
    path two rounds made the later one's (789 R5). A path a round with an end tree made that differs
    between that tree and the worktree's tree now (both written the same way, R10) is in `after`
    instead, path → `(round, end tree)`, the newest such round, unless another round owns it
    (R4). Any other uncommitted path is made by none; of those, one a round changed that was
    untracked as it opened, no earlier round made it and, before the landing commit, the build's
    snapshot doesn't name it is in `before` too, path → the newest such round (828), for the
    landing's words alone, never counted as made. None when git can't read a tree, or a round's
    records can't be read."""
    rounds = factory.patch_round.patch_unamended(root, folder)
    if not rounds:
        return {"owned": {}, "after": {}, "before": {}}
    read = _rounds_made(root, folder, rounds)
    if read is None:
        return None
    owned: dict[int, set[str]] = {}
    after: dict[str, tuple[int, str]] = {}
    for k in rounds:
        end, mine = read["ends"][k], read["made"][k]
        since = _tree_paths(root, end, read["now"]) if end else set()
        if since is None:
            return None
        owned[k] = mine - since
        after.update({p: (k, end) for p in mine & since})
    newest = {p: k for k in rounds for p in owned[k]}
    owned = {k: {p for p in owned[k] if newest[p] == k} for k in rounds}
    made = set().union(*owned.values())
    after = {p: said for p, said in after.items() if p not in made}
    before = {p: k for k in rounds for p in read["before"][k] if p not in made and p not in after}
    return {"owned": owned, "after": after, "before": before}


def round_paths(root: Path, folder: Path, k: int) -> set[str] | None:
    """The paths patch round `k` of change `folder` made, as a train's pair compares two rounds
    (`train._shared_paths()`, 814 R11): for a round recorded done, what `_rounds_made()` reads it
    made, its end tree's diff and what it took in, before `round_owners()` splits off a later
    edit; for one with no end record yet, still running, its build, the worktree as it stands
    (`_patch_diff()`). None when git, or a round's records, can't be read."""
    ask = factory.patch_asks(root, folder).get(k)
    if ask is None:
        return None
    if k not in factory.done_patches(root, folder):
        paths = factory.patch_round._patch_diff(root, ask["base"])[1]
        return None if paths is None else set(paths)
    earlier = [j for j in factory.patch_round.patch_unamended(root, folder) if j < k]
    read = _rounds_made(root, folder, [*earlier, k])
    return None if read is None else read["made"][k]


def _landed_put_back(root: Path, folder: Path) -> bool:
    """Whether change `folder` is shipped with its landing commit at worktree `root`'s HEAD, as a
    train that put it back leaves it (780), its commit not one that failed."""
    meta = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    if meta.get("stage") != "shipped" or factory._commit_failed(root, folder):
        return False
    message = factory._git(root, "log", "-1", "--format=%B") or ""
    return f"\n{factory.run_records.LANDED}: " in "\n" + message


def put_back_owners(root: Path, folder: Path) -> dict | None:
    """`round_owners()` for a change put back (`_landed_put_back()`), read once by a caller that
    hands it to each of its readers (`unmade_edits()`, `landing.unmade_said()`,
    `landing.patch_unreviewed()`); None for any other change, whose readers read none, or read it
    themselves."""
    return round_owners(root, folder) if _landed_put_back(root, folder) else None


def unmade_edits(root: Path, folder: Path, owners: dict | None = None) -> list[str] | None:
    """On change `folder`, its landing commit made, as a train that put it back leaves it (780):
    each path uncommitted in worktree `root` outside the folder, staged or not, a rename's old path
    among them, counted as `landing._counted_dirty()` counts, that none of its done patch rounds
    not yet in that commit owns (`round_owners()`, 789; `owners` that reading, when the caller has
    it): an edit made before a round opened, after it ended, or by a stopped round no later round
    took in. An amend commits what is staged, so the landing refuses each, and its signals name
    each before the yes (`landing.unmade_said()`): an edit after a round ended too, which a first
    landing takes in once its question has named it (`landing._ship_args()`, 828). [] for a build
    still uncommitted (`stage: test`, or a commit that failed), whose edits `_ship_args()` reads,
    or a HEAD that isn't the landing's commit. None when git, or a round's records, can't be
    read."""
    if not _landed_put_back(root, folder):
        return []
    entries = factory.landing._status_entries(root, olds=True)
    owners = owners or round_owners(root, folder)
    if entries is None or owners is None:
        return None
    made = set().union(*owners["owned"].values())
    rel = folder.relative_to(root).as_posix() + "/"
    counted = factory.landing._counted_dirty(root, folder, entries)
    return sorted({p for p in counted if not p.startswith(rel) and p not in made})


def _gone_unmade(root: Path, folder: Path, k: int, gone: list[str]) -> set[str] | None:
    """Which of `gone`, paths done patch round `k`'s diff names that are gone from the worktree
    now, the round didn't delete (780), read for a round recorded with no end tree
    (`_own_paths()`, 789 R8): its vouched snapshot, taken as it ended, holds each with content,
    or, where it names none, where the change left the base (`landing._review_fork()`) does.
    Deleted after the round, no review read the deletion. None when the snapshot, or git, can't be
    read."""
    base = factory._base(root)
    fork = factory.landing._review_fork(root, base) if base else None
    record = factory.patch_path(folder, k, "snapshot")
    snap = factory.read_snapshot_file(record) if factory.vouched(root, folder, record) else None
    at_fork = factory.landing._hashes_at(root, fork, gone) if fork else None
    if snap is None or at_fork is None:
        return None
    return {p for p in gone if snap.get(p, at_fork[p]) != "deleted"}
