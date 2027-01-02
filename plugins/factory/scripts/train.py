"""train — the factory's landing train and `resolve`, apart from `landing.py` (500).

What lives here is the code that moves a host's branches while a batch lands: `train`
(`cmd_train()`, its `--begin`, `--eject`, `--stop`, `--run` and `--cancel`) and `resolve`
(`cmd_resolve()`, the rebase that stacks a change and replays a resolution). This repo lists the
file in `[review] sensitive`, read from the base branch, so a change touching it is reviewed at
full depth, as `landing.py` is.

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
`--stop` leaves it as it is. A landed change whose worktree stands, its close stopped after its
`Close` reached the base (792), makes the reading name `finish` before any other step, the same
`land --close` running `sdlc.py close` again, and `--stop` leaves it as it is (`_unfinished()`);
one whose `Close` the base no longer holds stops the train instead (`landing.close_gone()`).

The tip's gate: the base branch's gate runs once, at the tip (`gate --land`, `train_gating()`), but
a change alone on the base whose round gate passed on the tree that lands reuses that gate, or runs
`[commands] land_rest`, what its round check left out (`reusable_gate()`, the one rule, 484), and
the base branch's `[commands] build` runs once at the tip when a change calls for it
(`build_due()`). A red tip is bisected by prefix, and the change at fault ejected (`--eject`) back
to its pre-train commit by `git reset --keep`, its landing records amended into its commit first
through `factory.landing._amend_record()`, and what is left uncommitted outside its folder kept
uncommitted on top or, where it won't apply there, nothing moved (`_put_back()`, 634). Where the
base branch names `[commands] bisect_check`, a bisected prefix runs it in `check`'s place, told
the tip's red record (`bisect_for()`, 564); its verdict counts only below the tip and for the red
it was told, and its pass never covers a change (`covers()`), so the tip, and whatever lands, is
gated by `check`.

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
runs `RUN_STEPS` and no other command, holds `TRAIN_RUN_LOCK` in the git common dir for its whole
life, tells its children by `TRAIN_RUN_ENV`, ejects only a gate's fault and the marshal's put-back
(`RUN_EJECTS`) and stops at
every step that is the person's (`RUN_STOPS`), and `--cancel` stops it between steps.

The line between here, `landing.py` and `factory.py` is a rule `tests/test_modules.py` holds: a
function lives here when it is the train's named entry or only code here calls it; one both halves
call stays in `landing.py` and is reached through the binding. `factory.py` loads this file by path
and binds `factory` here to a live view of its own names right after, so a test's stand-in on
`factory.train.<name>` reaches every caller; `factory` is unbound while this file loads, so
nothing evaluated at load may read it.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
import tempfile
import time
from collections.abc import Iterator
from contextlib import ExitStack, contextmanager, suppress
from datetime import datetime
from itertools import zip_longest
from pathlib import Path

factory = None  # factory.py's own names, bound by factory.py right after it loads this file


# How many times the loop runs a step that met git's lock, and the seconds it waits before each
# try after the first: a few seconds in all, the length of another process's `git status`.
LOCK_TRIES = 4


LOCK_WAIT = 2.0


# While a change waits on its pull request (555 R10): the seconds between the loop's reads of it,
# and how long one loop waits before it stops at `wait`, exit 0, for the person's next landing.
MERGE_EVERY = 60


MERGE_WAIT = 3600


def _pause(seconds: float) -> None:
    """The loop's one sleep, between two reads of a pull request: the tests stand in for it.
    Another process may move a ref meanwhile, so the memo is emptied after it (385 R3)."""
    time.sleep(max(0.0, seconds))
    factory._git_forget()


def frontmatter_ids(text: str, key: str) -> list[str]:
    """The register ids an intent's `key:` names (`idea: 2026-11-17-6`, `fixes: [a, b]`), read as
    text: a value naming its seed by title is skipped, never matched."""
    value = factory.run_records.frontmatter(text).get(key, "").strip()
    if value.startswith("[") and value.endswith("]"):
        value = value[1:-1]
    found = [v.strip().strip("'\"") for v in value.split(",")]
    return [v for v in found if factory.ENTRY_ID_RE.match(v)]


def drop_entries(root: Path, ids: list[str]) -> list[str]:
    """Delete each entry `ids` names, by id alone, from the checkout's register, its heading up to
    the next heading outside a fence, every other line left byte for byte. The ids it deleted, in
    the register's order."""
    register = root / factory.INBOX
    if not register.is_file():
        return []
    kept, gone, dropping, fenced = [], [], False, False
    for line in register.read_text(encoding="utf-8").splitlines(keepends=True):
        if factory.FENCE_RE.match(line):
            fenced = not fenced
        elif not fenced and factory.ENTRY_END_RE.match(line):
            m = factory.run_records.ENTRY_RE.match(line)
            dropping = bool(m and m.group(1) in ids)
            if dropping:
                gone.append(m.group(1))
        if not dropping:
            kept.append(line)
    if gone:
        register.write_text("".join(kept), encoding="utf-8", newline="\n")
    return gone


def _fresh_round(folder: Path, mine: dict) -> None:
    """Open a landing round for a train's change already in place, when its newest round is an
    earlier train's (`rounds_before`, from `train --begin`): a change brought up to date by hand
    after an ejection would otherwise be judged by that landing's replies. A stack that moves a
    change opens its round itself."""
    if (n := factory.land_round(folder)) and n == mine.get("rounds_before"):
        (folder / "reviews" / f"land-{n + 1}").mkdir(parents=True, exist_ok=True)


# `git status`'s codes for an unmerged path: the files a conflict left for its resolution.
UNMERGED = ("DD", "AU", "UD", "UA", "DU", "AA", "UU")


def _stray(records: list[str], entries: list[tuple[str, str]]) -> list[str]:
    """The paths a resolution changed in its worktree outside its conflicted files and the
    change's landing `records` (root-relative POSIX paths), from `entries`, the one
    `_status_entries()` listing `--continue` reads (298 R12):
    an entry that isn't unmerged whose worktree column isn't blank, or an untracked one (`??`). A
    staged path (worktree column blank) is never judged here: `--continue` holds each to
    `REBASE_HEAD`'s own paths (`_replayed()`, `_staged()`)."""
    allowed = {*records, *(path for xy, path in entries if xy in UNMERGED)}
    return [
        path for xy, path in entries
        if xy not in UNMERGED and (xy == "??" or xy[1] != " ") and path not in allowed
    ]  # fmt: skip


def _replayed(root: Path) -> dict[str, str] | None:
    """`REBASE_HEAD`'s own paths, each with its status letter (`A`, `M`, `D`, ...), from one
    listing of the commit a rebase is replaying: a rename is its deletion and its addition. Read
    only while a rebase is under way, since `REBASE_HEAD` outlives it. None when git fails."""
    fields = factory.landing._z_listing(
        root, "diff-tree", "-r", "--root", "--no-commit-id", "--no-renames", "--name-status", "-z",
        "REBASE_HEAD",
    )  # fmt: skip
    if fields is None or len(fields) % 2:
        return None
    return {fields[i + 1]: fields[i][:1] for i in range(0, len(fields), 2)}


def _staged(root: Path) -> list[str] | None:
    """Every path the index holds differently from `HEAD`, unmerged ones included: what the next
    commit would add. A rename is its old path and its new one (`--no-renames`), so a `git mv`
    can't hide the path it took away. None when git fails."""
    return factory.landing._z_listing(root, "diff", "--cached", "--name-only", "--no-renames", "-z")


# What an in-place `sed` leaves beside the file it edits: BSD `sed -i -E` reads `-E` as the
# backup's suffix, `sed -i -e` reads `-e`, and `.bak` is the suffix people give it (279).
SED_BACKUPS = ("-E", "-e", ".bak")


def _sed_backups(stray: list[str], files: list[str], entries: list[tuple[str, str]]) -> list[str]:
    """The `stray` paths that are an in-place sed's backup of one of `files`: untracked in
    `entries` (`_status_entries()`, read once by `--continue`), named as the file with a
    `SED_BACKUPS` suffix."""
    untracked = {p for xy, p in entries if xy == "??"}
    named = {f"{f}{suffix}" for f in files for suffix in SED_BACKUPS}
    return [p for p in stray if p in untracked and p in named]


def _neither_side(root: Path, path: str) -> bool:
    """Whether `path`'s text in `root` is neither `HEAD`'s nor `REBASE_HEAD`'s: a resolution
    changed it, whether it is staged or not. True when git can't hash it."""
    mine = factory._git(root, "hash-object", "--", path)
    sides = [factory._git(root, "rev-parse", "-q", "--verify", f"{rev}:{path}")
             for rev in ("HEAD", "REBASE_HEAD")]  # fmt: skip
    return mine is None or mine not in sides


def _fix_of(state: dict, name: str) -> dict | None:
    """The fix a train stores for change `name`: on its own entry (289 R8), or, in a state written
    before each change kept its own, the one top-level `fix` when it names `name` (R10)."""
    mine = state["changes"].get(name) or {}
    if mine.get("fix"):
        return mine["fix"]
    old = state.get("fix")
    return old if old and old.get("change") == name else None


# ---------------------------------------------------------------- the landing train
#
# `/sdlc-factory:land` lands its batch as a train: each change committed in its worktree (`land`),
# then stacked on the one before it in `land-check`'s order (`resolve --onto`), the base branch's
# gate run once at the tip (`gate --land`), a red tip bisected by prefix and the change at fault
# ejected (`train --eject`), each moved change's landing round reviewed as today (`land-verdicts`),
# and the changes closed in order (`land --close`, which rebases each onto the base past the
# `Close` commits before it and runs `sdlc.py close`). `train` is the one reader of the train's
# state, `TRAIN_STATE` in the git common dir, never in a tree: each reading names the next step and
# writes the state file alone, with what it derived (a change's pre-train commit, a gate's record,
# a stacked tree that changed). Branches move only by `resolve --onto`, `land --close`, `--eject`
# and `--stop`, each printing its undo.


def train_path(root: Path) -> Path | None:
    where = factory._slot_dir(root)
    return where / factory.run_records.TRAIN_STATE if where else None


def _log_train(root: Path, row: dict) -> None:
    """Append `row` to the train log (`run_records.TRAIN_LOG`, 308 R4) in the git common dir: a
    train's `began`, then its `began` and `ended`. A row it can't write is lost, never a refusal:
    the log only measures."""
    where = factory._slot_dir(root)
    if where is None:
        return
    try:
        with (where / factory.run_records.TRAIN_LOG).open("a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(row) + "\n")
    except OSError:
        pass


def write_train(root: Path, state: dict | None) -> None:
    """Write the train's state, or remove it (None): the train is over, and its end is logged
    (`_log_train()`) with the `began` of the state it removes."""
    path = train_path(root)
    if path is None:
        return
    if state is None:
        try:
            began = json.loads(path.read_text(encoding="utf-8")).get("began")
        except (OSError, ValueError, AttributeError):
            began = None
        path.unlink(missing_ok=True)
        if began:
            _log_train(root, {"began": began, "ended": factory._utc_now()})
        return
    path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8", newline="\n")


def train_live(state: dict) -> list[str]:
    """The changes still in the train, in its order: neither ejected nor landed."""
    member_state = factory.run_records.member_state
    return [n for n in state["order"] if member_state(state, n) == "live"]


def train_onto(state: dict, name: str) -> str | None:
    """What change `name` stacks on: the stacked commit of the live change before it, or, first
    in the train as it stands, `base_tip` (the base's tip at the start, the last landed change's
    stacked commit, or the base's tip after a move)."""
    live = train_live(state)
    before = live[: live.index(name)] if name in live else []
    return state["changes"][before[-1]]["stacked"] if before else state["base_tip"]


def _stacked(state: dict, name: str) -> bool:
    """Whether `name` sits where the train wants it: stacked, and on what it should stack on."""
    mine = state["changes"][name]
    onto = train_onto(state, name)
    return bool(mine.get("stacked")) and onto is not None and mine.get("on") == onto


def train_names(root: Path, folder: Path) -> tuple[dict, dict] | None:
    """The train under way and change `folder`'s entry in it, while it is live; else None."""
    state = factory.read_train(root)
    if state is None or folder.name not in train_live(state):
        return None
    return state, state["changes"][folder.name]


def _worktree_print(tree: Path, folder: Path) -> str | None:
    """A print of change `folder`'s worktree `tree` as a refusal leaves it (400 R7): sha256 over
    its `HEAD`, its `_status_entries()`, `git diff --binary HEAD` and the contents of each
    untracked file, which that diff leaves out: the change's own folder is untracked until the
    train's `commit` (538). A link is read as where it points, a directory (a nested repo) as its
    path alone. The change's `runs/` is left out of all of them, since every refusal rewrites
    `runs/land-step.md` and a reading writes into other changes' copies. None when git, or an
    untracked file, can't be read."""
    runs = folder.relative_to(tree).as_posix() + "/runs"
    head = factory._git(tree, "rev-parse", "HEAD")
    entries = factory.landing._status_entries(tree)
    if not head or entries is None:
        return None
    try:
        diff = factory.landing._git_run(
            tree, ["diff", "--binary", "HEAD", "--", ".", f":(exclude){runs}"], binary=True
        )
    except OSError:
        return None
    if diff.returncode:
        return None
    digest = hashlib.sha256(f"{head}\0".encode())
    kept = [(xy, path) for xy, path in sorted(entries) if not path.startswith(runs + "/")]
    for xy, path in kept:
        digest.update(f"{xy} {path}\0".encode())
    digest.update(b"\0" + diff.stdout)
    try:
        for path in (path for xy, path in kept if xy == "??"):
            at = tree / path
            if at.is_symlink():
                held = os.fsencode(os.readlink(at))
            else:
                held = b"" if at.is_dir() else at.read_bytes()
            digest.update(f"{path}\0".encode() + held + b"\0")
    except OSError:
        return None
    return digest.hexdigest()


def _train_fail(root: Path, folder: Path, why: str) -> None:
    """A landing command's refusal, told to the train that names the change, with its worktree's
    print (`failed_print`, `_worktree_print()`) and whether a rebase was under way
    (`failed_in_rebase`), any earlier retry forgotten (400 R7): its next reading ejects the change
    unless that print has changed since, and the rest of the train goes on (R8)."""
    named = train_names(root, folder)
    if named is None:
        return
    state, mine = named
    mine.update(failed=why, failed_print=_worktree_print(root, folder),
                failed_in_rebase=factory._rebasing(root), retried=None)  # fmt: skip
    write_train(root, state)


def _stacked_now(root: Path, folder: Path, state: dict, mine: dict) -> None:
    """A stack that finished: the change sits on what it was stacking onto."""
    mine["on"], mine["stacking"] = mine["stacking"], None
    mine["stacked"] = factory._git(root, "rev-parse", "HEAD")
    write_train(root, state)


def _tree_changed(root: Path, a: str, b: str, name: str | None = None) -> bool:
    """Whether commits `a` and `b` differ outside `.sdlc/work/`: a fix amended into a stacked
    change, which what is above it must re-stack on; never the records, nor the `Close` commits'
    removals, which a rebase past them brings. With change `name`, a difference in its own
    `checks.md`, `plan.md` or `intent.md` is one too, the landing's fix to them (418); asked in a
    call of its own, since an exclude pathspec wins over a path named beside it."""
    work = factory.work_rel(root)
    args = ("diff", "--quiet", a, b, "--", ".", f":(exclude){work}")
    if factory._git_call(root, args, "text")[0] == 1:
        return True
    if name is None:
        return False
    own = [f"{work}/{name}/{f}" for f in ("checks.md", "plan.md", "intent.md")]
    return factory._git_call(root, ("diff", "--quiet", a, b, "--", *own), "text")[0] == 1


def _train_took_part(root: Path, state: dict, name: str) -> list[dict]:
    """The train's gates change `name` took part in: those whose gated commit has its stacked
    commit as an ancestor, itself included."""
    stacked = state["changes"][name].get("stacked")
    return [
        g
        for g in state["gates"]
        if stacked and factory.landing._is_ancestor(root, stacked, g["commit"])
    ]


def train_record(state: dict, name: str, gates: list[dict], pr_gated: bool = False) -> str:
    """`runs/land-train.md`: the change's place in the train, what it stacked on, the tip's gate
    (verdict, commit, the change folder whose gate file holds it), never a bisect's pass
    (`covers()`, 564 R9), and each gate it took part in."""
    order = state["order"]
    k, n = order.index(name) + 1, len(order)
    before = [c for c in order[: k - 1] if not state["changes"][c].get("ejected")]
    lines = [f"# {name} — landing train", "", f"TRAIN: {k} of {n}"]
    lines.append(f"STACKED ON: {before[-1] if before else state['base']}")
    tip = next((g for g in reversed(gates) if covers(g, pr_gated)), None)
    if tip:
        lines.append(f"TIP GATE: PASS {tip['commit'][:12]} {tip['file']}")
    if tip and (said := _gate_reused(tip)):
        # The round attempt the tip's gate stood on (484 R6); never a `GATE:` line.
        ran = f" then {said['ran']}" if said["ran"] else ""
        lines.append(f"REUSED GATE: {said['from']} attempt {said['attempt']} tree "
                     f"{said['tree'][:12]}{ran}")  # fmt: skip
    lines += [f"GATE: {g['prefix']} {g['verdict']} {g['commit'][:12]} {g['file']}" for g in gates]
    return "\n".join(lines) + "\n"


def _landing_commit(tree: Path, name: str) -> str | None:
    """The branch's tip when it is the landing's commit (`Sdlc-Landed:` on it, its intent
    shipped), else None. The tip's message and its intent come from one `git show` (407), split
    at the `%x00` after the message; a tip with no intent fails it, which is None either way."""
    head = factory._git(tree, "rev-parse", f"refs/heads/{name}")
    if not head:
        return None
    path = f"{head}:{factory.work_rel(tree)}/{name}/intent.md"
    code, out = factory._git_call(tree, ("show", "-s", "--format=%B%x00", head, path), "text")
    if code != 0:
        return None
    body, _, intent = out.partition("\0")
    return head if factory.run_records.landed_tip(body, intent) else None


def _put_back(
    tree: Path, folder: Path, mine: dict, caller: str, began: str | None = None, save=None
) -> tuple[str | None, str | None, dict | None]:
    """A change's branch back at its pre-train commit (`_back_to()`: before `train --begin` moved
    it, 422), `git reset --keep`, its records from the
    train's attempt (the gate files, its landing round, its steps) checked out into its folder
    for the caller to record over and amend in: the undo, why it couldn't, and what became of the
    left edits (`{"tree", "paths"}` when carried, else None). The patch rounds
    the train begun at `began` ran on it keep their code (581 R15): a running one recorded
    stopped first; one done but not yet amended in refused, for
    `patch-end` to amend first; and each done one's diff carried onto the pre-train commit
    (`_round_diffs()`, `_carry_rounds()`), checked first, so where one won't apply nothing is
    reset. The left edits (634), what is uncommitted outside the folder (`_stray_paths()`: a
    running or stopped round's, or anyone's), are kept uncommitted on the pre-train commit: their
    diff checked to apply after the done rounds', the undo (`put_back_from`) written by `save`
    before anything moves, the paths cleared for the reset and the carry and applied again after,
    and written back from their tree where git refuses a step between (`_give_back()`). `caller`,
    `"eject"` or `"stop"`, picks the way on a carry that won't apply names (640)."""
    if factory._rebasing(tree):
        factory._git(tree, "rebase", "--abort")
    if began and (why := factory.patch_round.stop_train_round(tree, folder, PUT_BACK_WHY)):
        return None, why, None
    head = factory._git(tree, "rev-parse", "HEAD") or ""
    back = _back_to(mine)
    if not back or head == back:
        return None, None, None
    rounds = factory.patch_round.train_rounds(tree, folder, began)
    left = _stray_paths(tree, folder)
    if left is None:
        return None, "git status couldn't be read", None
    with tempfile.TemporaryDirectory() as tmp:
        edits = diff = None
        if left:
            edits = factory.worktree_tree(tree)
            if not edits:
                return None, "git couldn't keep the edits outside its folder as a tree", None
            diff, why = _left_diff(tree, head, edits, left, Path(tmp))
            if why:
                return None, why, None
        patches, why = _round_diffs(
            tree, folder, rounds, back, Path(tmp), (diff, left), caller=caller, head=head
        )
        if why:
            return None, why, None
        if open_ := sorted(set(rounds) & set(factory.patch_round.patch_unamended(tree, folder))):
            # Only between `patch-end`'s two commands: its `land --patched` amends it first.
            return None, (f"patch round {open_[0]} is done but not yet amended in: run train, "
                          "whose patch-end step amends it, then put the change back")  # fmt: skip
        if left:
            mine["put_back_from"] = {"commit": head, "tree": edits, "paths": left}
            if save:
                save()
        # Dirty records into the stacked commit, so the reset is clean.
        if why := factory.landing._amend_record(tree, folder, leave=left):
            return None, why, None
        kept = factory._git(tree, "rev-parse", "HEAD") or head
        index = _index_entries(tree, left) if left else []
        if left and (why := _clear(tree, kept, left)):
            return None, _give_back(tree, edits, left, index, why), None
        done = factory.landing._git_run(tree, ["reset", "-q", "--keep", back])
        if done.returncode:
            why = f"git reset --keep {back[:12]} refused: {done.stderr.strip()[-300:]}"
            return None, _give_back(tree, edits, left, index, why) if left else why, None
        undo = f"git reset --keep {kept}"
        rel = folder.relative_to(tree).as_posix()
        factory._git(tree, "checkout", "-q", kept, "--", rel)
        marker = folder / "runs" / "land-resolved"
        if marker.is_file():
            first = marker.read_text(encoding="utf-8").splitlines()[:1]
            if first == [f"land-{factory.land_round(folder)}"]:
                marker.unlink()  # the resolution it names went with the stacked commit
        if patches and (why := _carry_rounds(tree, kept, patches)):
            # Checked to apply, so only git itself refuses here: the stacked commit is the undo.
            why = f"{why}: git reset --keep {kept[:12]} restores it"
            return undo, _give_back(tree, edits, left, index, why) if left else why, None
        if left and (why := _reapply(tree, diff, left)):
            return undo, _give_back(tree, edits, left, index, why), None
    return undo, None, {"tree": edits, "paths": left} if left else None


def _stray_paths(tree: Path, folder: Path) -> list[str] | None:
    """Each path uncommitted outside change `folder` in worktree `tree`, sorted, counted as
    `landing._amend_record()` counts the ones it refuses (`_counted_dirty()`): what a put-back
    finds a train round, or anyone, left there (634), a rename's or copy's old path among them
    (D2). None when git status can't be read."""
    entries = factory.landing._status_entries(tree, olds=True)
    if entries is None:
        return None
    rel = folder.relative_to(tree).as_posix() + "/"
    counted = factory.landing._counted_dirty(tree, folder, entries)
    return sorted(p for p in counted if not p.startswith(rel))


def _left_diff(
    tree: Path, head: str, edits: str, left: list[str], tmp: Path
) -> tuple[Path | None, str | None]:
    """The left edits' diff (634): stacked commit `head` to the worktree's tree `edits` at the
    paths `left`, binary, written into `tmp`; None for one that changed nothing. Or why not."""
    diff = factory.landing._git_run(
        tree, ["--literal-pathspecs", "diff", "--binary", head, edits, "--", *left], binary=True
    )
    if diff.returncode:
        return None, "git couldn't read the diff of the edits outside its folder"
    if not diff.stdout.strip():
        return None, None
    path = tmp / "left.diff"
    path.write_bytes(diff.stdout)
    return path, None


def _index_entries(tree: Path, paths: list[str]) -> list[str]:
    """The index's entries at `paths`, as `git ls-files -s` prints them, for `_give_back()`."""
    return factory._git_z(tree, "--literal-pathspecs", "ls-files", "-s", "-z", "--", *paths) or []


def _clear(tree: Path, kept: str, left: list[str]) -> str | None:
    """Each left path back to its content in commit `kept`, removed where `kept` lacks it, in the
    index and the worktree, so `reset --keep` and a done round's `apply --index` find them clean
    (634). Each removal checked first, so one `_left_refusal()` refuses moves nothing (639). Why
    git refused, or why a path won't be removed, or None."""
    git = factory.landing._git_run
    held = factory._git_z(tree, "--literal-pathspecs", "ls-tree", "-z", "--name-only", kept, "--",
                          *left)  # fmt: skip
    if held is None:
        return f"git couldn't read {kept[:12]}'s copy of the edits outside its folder"
    present = [p for p in left if p in held]
    absent = [p for p in left if p not in held]
    for p in absent:
        if why := _left_refusal(tree, p):
            return f"couldn't clear the edits outside its folder: {why}"
    if present and git(tree, ["--literal-pathspecs", "checkout", "-q", kept, "--", *present]
                       ).returncode:  # fmt: skip
        return "git couldn't clear the edits outside its folder"
    if absent and git(tree, ["--literal-pathspecs", "rm", "-q", "--cached", "--ignore-unmatch",
                             "--", *absent]).returncode:  # fmt: skip
        return "git couldn't clear the edits outside its folder"
    for p in absent:
        if why := _remove_left(tree, p):
            return f"couldn't clear the edits outside its folder: {why}"
    return None


def _left_refusal(tree: Path, path: str) -> str | None:
    """Why the put-back won't remove left path `path` from worktree `tree` (639): a parent below
    `tree` that is a symlink or not a directory, a path outside `tree`, or a directory. None where
    it may, a missing path or parent included."""
    here = tree
    for part in Path(path).parts[:-1]:
        here = here / part
        if here.is_symlink():
            return f"won't remove {path}: {here.relative_to(tree).as_posix()} is a symlink"
        if not here.exists():
            return None
        if not here.is_dir():
            return f"won't remove {path}: {here.relative_to(tree).as_posix()} isn't a directory"
    target = tree / path
    if not target.parent.resolve().is_relative_to(tree.resolve()):
        return f"won't remove {path}: it is outside the worktree"
    if target.is_dir() and not target.is_symlink():
        return f"won't remove {path}: it is a directory"
    return None


def _remove_left(tree: Path, path: str) -> str | None:
    """Left path `path` removed from worktree `tree`, a symlink as a link, where
    `_left_refusal()` allows it. Why not, or None."""
    if why := _left_refusal(tree, path):
        return why
    try:
        (tree / path).unlink(missing_ok=True)
    except OSError as e:
        return f"couldn't remove {path}: {e.strerror or e}"
    return None


def _reapply(tree: Path, diff: Path | None, left: list[str]) -> str | None:
    """The left edits' diff applied three-way on the put-back commit, then unstaged, so they are
    worktree edits alone and the caller's amend leaves them out (634). Unstaged by `reset --
    <paths>`, which writes the index at those paths alone and, unlike `restore --staged`, passes
    over a path neither HEAD nor the index holds. Why git refused, or None."""
    git = factory.landing._git_run
    if diff is not None:
        done = git(tree, ["apply", "--3way", str(diff)])
        if done.returncode:
            return ("the edits outside its folder won't apply again: "
                    + (done.stderr or done.stdout).strip()[-300:])  # fmt: skip
    done = git(tree, ["--literal-pathspecs", "reset", "-q", "--", *left])
    return "git couldn't unstage the edits outside its folder" if done.returncode else None


def _give_back(tree: Path, edits: str, left: list[str], index: list[str], why: str) -> str:
    """After git refused a put-back step once the left paths were cleared: each written back from
    the worktree's tree `edits`, removed where it lacks one, and the index at those paths as it
    was (`index`, `_index_entries()`), so the edits stand as they began (634 R7), a path removed
    only by `_remove_left()` (639). `why`, naming the tree and the paths, and whether giving them
    back failed, naming each path it wouldn't or couldn't remove."""
    git = factory.landing._git_run
    named = f"{why}; the edits outside its folder ({', '.join(left)}) are kept in tree {edits}"
    held = factory._git_z(tree, "--literal-pathspecs", "ls-tree", "-z", "--name-only", edits, "--",
                          *left)  # fmt: skip
    if held is None:
        return f"{named}, and git couldn't read it to give them back"
    present = [p for p in left if p in held]
    failed = bool(present) and bool(
        git(tree, ["--literal-pathspecs", "checkout", "-q", edits, "--", *present]).returncode
    )
    unremoved = [said for p in left if p not in held and (said := _remove_left(tree, p))]
    indexed = {e.split("\t", 1)[1] for e in index}
    if unindexed := [p for p in left if p not in indexed]:
        failed |= bool(git(tree, ["--literal-pathspecs", "rm", "-q", "--cached", "--ignore-unmatch",
                                  "--", *unindexed]).returncode)  # fmt: skip
    if index:
        entries = "".join(f"{e}\0" for e in index)
        failed |= bool(git(tree, ["update-index", "-z", "--index-info"], input=entries).returncode)
    if unremoved:
        return f"{named}, and couldn't give them all back: {'; '.join(unremoved)}"
    return f"{named}, and git couldn't give them all back" if failed else named


def _carry_rounds(tree: Path, kept: str, patches: list[tuple[int, Path]]) -> str | None:
    """A change put back keeps its train rounds' code (581 R15): each round's diff, `patches` as
    `(round, file)` in order, applied three-way to the pre-train commit worktree `tree` was just
    reset to, and staged with the folder checked out beside it; then amended into that commit by
    `landing.py` (`_amend_message()`), its message the pre-train one with each `Patched
    (patch-<k>): …` paragraph of the stacked commit `kept` put just before its last paragraph,
    its trailers. Each was checked to apply first, in an index of its own. Why not, or None."""
    for k, path in patches:
        done = factory.landing._git_run(tree, ["apply", "--3way", "--index", str(path)])
        if done.returncode:
            return (f"patch round {k}'s diff won't apply: "
                    + (done.stderr or done.stdout).strip()[-300:])  # fmt: skip
    message = factory._git(tree, "log", "-1", "--format=%B") or ""
    if f"\n{factory.run_records.LANDED}: " not in "\n" + message:
        return "HEAD isn't the landing's commit, so the patch rounds have nothing to go into"
    parts = message.strip("\n").split("\n\n")
    said = factory._git(tree, "log", "-1", "--format=%B", kept) or ""
    for part in said.strip("\n").split("\n\n"):
        if part.startswith("Patched (patch-") and part not in parts:
            parts.insert(max(len(parts) - 1, 1), part)
    if why := factory.landing._amend_message(tree, "\n\n".join(parts) + "\n"):
        return f"the patch rounds couldn't be amended into the landing commit: {why}"
    return None


# What a train round still running as its change is put back is recorded stopped with (581 R15).
PUT_BACK_WHY = "the landing train put the change back"


def _round_diffs(
    tree: Path,
    folder: Path,
    rounds: dict[int, dict],
    back: str,
    tmp: Path,
    left: tuple[Path | None, list[str]] = (None, []),
    *,
    caller: str,
    head: str,
) -> tuple[list[tuple[int, Path]], str | None]:
    """Each done patch round of `rounds` (a train's), oldest first, as `(round, file)`:
    its diff from its ask's `BASE-TREE` to its done record's `DONE-TREE`, outside the change
    folders, written into `tmp`; one that changed nothing left out. Each round's own diff, by
    581's D1, in place of R15's diff from the first train round's `BASE-TREE` to the stacked tip:
    so a change below it, or a move of the base, isn't carried with it. All checked to apply
    three-way on `back` in an index of their own, and after them the left edits' diff, `left` as
    `(file, paths)` (`_left_diff()`, 634), so a put back that can't carry them resets nothing.
    Or why not, naming the rounds or the left paths, and the way on for `caller`, `"eject"` or
    `"stop"`, from the branch at `head` (R6, 640)."""
    left_diff, paths = left
    work = factory.work_rel(tree)
    out: list[tuple[int, Path]] = []
    for k in sorted(set(factory.done_patches(tree, folder)) & set(rounds)):
        done = factory.patch_round.done_record(tree, folder, k)
        if not done or not done["tree"]:
            return [], f"patch round {k}'s done record names no tree to carry its code from"
        diff = factory.landing._git_run(
            tree, ["diff", "--binary", rounds[k]["base"], done["tree"], "--", ".",
                   f":(exclude){work}"], binary=True,
        )  # fmt: skip
        if diff.returncode:
            return [], f"git couldn't read patch round {k}'s diff"
        if diff.stdout.strip():
            path = tmp / f"patch-{k}.diff"
            path.write_bytes(diff.stdout)
            out.append((k, path))
    if not out and left_diff is None:
        return [], None
    env = {"GIT_INDEX_FILE": str(tmp / "index")}
    git = factory.landing._git_run
    named = ", ".join(f"patch-{k}" for k, _ in out)
    if git(tree, ["read-tree", back], env=env).returncode:
        what = f"patch rounds {named}" if out else "the edits outside its folder"
        return [], f"git couldn't read {back[:12]} to carry {what} onto"
    num = folder.name.split("-")[0]
    for k, path in out:
        done = git(tree, ["apply", "--cached", "--3way", str(path)], env=env)
        if done.returncode:
            said = (done.stderr or done.stdout).strip()[-300:]
            return [], (f"the train's patch rounds ({named}) won't apply to its pre-train commit "
                        f"{back[:12]}: patch-{k}: {said}: "
                        + _rounds_way_on(caller, tree, num, back, head))  # fmt: skip
    if left_diff is not None:
        done = git(tree, ["apply", "--cached", "--3way", str(left_diff)], env=env)
        if done.returncode:
            said = (done.stderr or done.stdout).strip()[-300:]
            return [], (f"the edits left uncommitted outside its folder ({', '.join(paths)}) "
                        f"won't apply to its pre-train commit {back[:12]}: {said}: "
                        + _left_way_on(caller, tree, num, back))  # fmt: skip
    return out, None


def _left_way_on(caller: str, tree: Path, num: str, back: str) -> str:
    """What a person does next when change `num`'s left edits won't apply to `back` (634 R6,
    640): for `train --eject`, the eject again; for `train --stop`, whose train is gone, the
    put-back by hand."""
    if caller == "stop":
        return (f"set them aside or discard them in {tree}, then put the branch back with "
                f"git -C {shlex.quote(str(tree))} reset --keep {back[:12]}")  # fmt: skip
    return f"discard or change them in {tree}, then run train --eject {num} again"


def _rounds_way_on(caller: str, tree: Path, num: str, back: str, head: str) -> str:
    """What a person does next when change `num`'s train rounds won't apply to `back`, the
    branch left at `head`, the stacked commit that holds their code (581 R15, 640): the put-back
    by hand, then, for `train --eject`, the eject again and a patch round to build them anew."""
    by_hand = (f"its branch stays at {head[:12]}, which holds their code: put it back by hand "
               f"with git -C {shlex.quote(str(tree))} reset --keep {back[:12]}, carrying what "
               f"you keep of them from {head[:12]}")  # fmt: skip
    if caller == "stop":
        return by_hand
    return (f"{by_hand}, then run train --eject {num} again, and /sdlc-factory:build {num} for "
            "a patch round to build them again")  # fmt: skip


def cmd_train(
    root: Path,
    begin: list[str] | None = None,
    by: str | None = None,
    eject: str | None = None,
    stop: bool = False,
    run: bool = False,
    cancel: bool = False,
    impacts: list[str] | None = None,
    patch: str | None = None,
    aside: str | None = None,
    way: str | None = None,
    signals: list[str] | None = None,
) -> int:
    """The landing train. `--begin <NNN…> --by auto|person` starts one over the named ready
    changes in `ready`'s order, refused while one is under way (R19) and, by the person or a batch,
    in an agent's session (`agent_refusal()`, 688), by the person on a change its last question
    didn't ask about or on an answer a train already began on (`asked_refusal()`, 835, 843: the
    begin marks it used, `mark_shown()`), with the person's own
    impact for any change (`--impact <NNN>=<part>`, `--by person` only, 275 R3), each change's
    signal kinds recorded on its entry (`begin_signals()`, 817: `--signals <NNN>=<kind>,…|none`,
    `--by autopilot` only), on the person's
    `yes, land directly` with `--way direct`, each change then landed directly (`way_refusal()`,
    686), the base pulled
    first where it lands through pull requests (`_begin_pull()`, 683): a change whose
    skills' cases gave a result the question never showed left out before any branch moves
    (`landing.cases_unseen()`, 632 R6), and so is one whose acceptance checks the yes didn't
    cover (`checks_unshown()`, 764), each far-behind one brought up (`_bring_up_behind()`), and
    `accept` naming each live change whose checks are still to run on its tree as it then stands
    (`landing.accept_due()`, 632 R3). The plain
    reading names the step the skill takes next and the change it is for, writing the state file
    alone: `commit` (`land <NNN> --by`, after `before`'s `accept` or `cases`), `stack` (`resolve
    <NNN> --onto <onto>`), `resolve` (the stack conflicts in `files`: `agent --task
    train-resolve`, then `resolve --continue`, the agent skipped when `replayed` or `retried`),
    `gate` (`gate <NNN> --land`, at the tip or a bisected prefix), `eject` (`train --eject <NNN>`,
    with its `reason` and `cause`: `gate`, `review` or `refusal`, a refusal read again at its step
    once its worktree's print has changed, 400 R8), `accept`, `review`, `arbitrate` and
    `mend` (as `land-verdicts` names them, in `verdict`), `close` (`land <NNN> --close`), `wait`
    (`land <NNN> --close` again, for a change waiting on its pull request, with its `pr`, 555),
    `stop` (`train --stop`, with its `reason`) or `done`. A patch round's steps (581) are
    `patch` (`train --patch <NNN>`, with `with` the change above when a pair opens, 614 R3), each
    running round's, the upper's of a pair under `with`, and `patch-aside` (`train --aside <NNN>`,
    614 R8).
    `--eject` takes, where the train names no fault, a change's acceptance checks still due
    before its commit (`landing.accept_due()`) as its fault, cause `refusal`, recorded as begin
    records a change it leaves out (635 R5).
    It puts the change at fault back at its pre-train commit, its records and the reason
    amended in (its kept resolution with them on a gate's fault, removed on any other, and an
    unmade fix a state from before 456 stored carried, `runs/land-fix-carried`, 400 R2, 456 R21),
    and the rest re-stack; `--stop` puts every change not landed back, each such fix carried the
    same way, and ends the train (R11). Each says, as `edits`, what became of the edits left
    uncommitted outside a change's folder: carried uncommitted onto its pre-train commit (their
    tree and paths), or None for none (634 R8).
    `--run` takes the steps itself until `done` or a stop (`_run_loop()`), holding the run lock;
    `--cancel` asks a running loop to stop after the step in flight. While a loop runs, `--run`,
    `--begin`, `--eject` and `--stop` refuse and the plain reading says `running`, writing
    nothing, but in the loop's own children (`TRAIN_RUN_ENV`). Each call keeps git's answers for
    itself alone (`factory.memo_call`, 310, 388 R1): each fact asked once, nothing kept past its
    return, and `--run`'s loop none at all (`factory.git_memo_off()`)."""
    return _train_command(
        root, begin, by, eject, stop, run, cancel, impacts, patch, aside, way, signals
    )


def _train_command(
    root: Path,
    begin: list[str] | None = None,
    by: str | None = None,
    eject: str | None = None,
    stop: bool = False,
    run: bool = False,
    cancel: bool = False,
    impacts: list[str] | None = None,
    patch: str | None = None,
    aside: str | None = None,
    way: str | None = None,
    signals: list[str] | None = None,
) -> int:
    trees = factory.worktrees(root)
    main = trees[0][0] if trees else root
    cfg, _ = factory.load_config(main)
    if cancel:
        return _train_cancel(main)
    if (patch or aside) and factory.autopilot_running(main):
        return factory.emit({"refusals": [factory.NO_PATCH_AUTOPILOT]}, 1)
    if (run or not factory.loop_marker(TRAIN_RUN_ENV)) and train_running(main):
        if begin or eject or stop or run or patch or aside:
            return factory.emit({"refusals": [RUN_UNDER_WAY]}, 1)
        return factory.emit({"under_way": factory.read_train(main) is not None, "running": True})
    if run:
        return _train_run(main)
    if way and not begin:
        return factory.emit({"refusals": ["--way goes with --begin alone"]}, 1)
    if begin:
        return _train_begin(main, cfg, begin, by, impacts, way, signals)
    state = factory.read_train(main)
    if state is None:
        if eject or stop or patch or aside:
            return factory.emit({"refusals": ["no train is under way: run train --begin first"]}, 1)
        return factory.emit({"under_way": False, "next": None})
    if patch:
        return _train_patch(main, state, patch)
    if aside:
        return _train_aside(main, state, aside)
    if eject:
        return _train_eject(main, state, eject)
    if stop:
        return _train_stop(main, state)
    return _train_reading(main, cfg, state)


def _train_begin(
    main: Path,
    cfg: dict,
    idents: list[str],
    by: str | None,
    impacts: list[str] | None = None,
    way: str | None = None,
    signals: list[str] | None = None,
) -> int:
    if why := factory.by_refusal(main, by) or agent_refusal(by):
        return factory.emit({"refusals": [why]}, 1)
    state, records = factory.read_train(main), factory.run_records
    at = records.train_state(state, train_running(main))
    if at not in records.TRAIN_LIFECYCLE["begins"]:
        live = ", ".join(train_live(state)) or "nothing left"
        why = (f"a train is under way ({live}): run train to resume it, or train --stop to put "
               "its changes back")  # fmt: skip
        return factory.emit({"refusals": [why]}, 1)
    if by not in factory.BY_VALUES:
        return factory.emit({"refusals": ["train --begin needs --by auto|person|autopilot"]}, 1)
    if signals and by != "autopilot":
        why = ("train --begin --signals needs --by autopilot: the kinds are the loop's own "
               "reading, and a person's question records its own")  # fmt: skip
        return factory.emit({"refusals": [why]}, 1)
    if way and (why := way_refusal(main, idents, by)):
        return factory.emit({"refusals": [why]}, 1)
    if by == "person" and (why := asked_refusal(main, idents)):
        return factory.emit({"refusals": [why]}, 1)
    # Where the base branch lands through pull requests, the base pulled (683), then what it
    # needs first (555 R2); the tip below is read after the pull, so it is never a move.
    pull = _begin_pull(main) if factory.landing.through_pr(main) else None
    pulls = [pull] if pull and (pull.get("state") == "pulled" or pull.get("why")) else []
    refused, _, direct = factory.landing._pr_reading(main, pull=pull)
    if refused:
        return factory.emit({"refusals": refused, "pull": pulls}, 1)
    if way and not (direct or {}).get("offered"):
        why = (direct or {}).get("why") or f"[git] direct isn't set on {factory._base(main)}"
        said = (f"--way direct: a direct landing isn't offered now: {why}. Nothing moved: ask "
                "again (/sdlc-factory:land), whose plain yes proposes each change")  # fmt: skip
        return factory.emit({"refusals": [said], "pull": pulls}, 1)
    base = factory._base(main)
    if base is None:
        return factory.emit(
            {"refusals": ["no base branch: set [git] base in .sdlc/config.toml"]}, 1
        )
    # Begin reads no change's paths or overlaps (817 R11), so git is asked for none.
    ready = factory.parking.ready(main, paths=False)
    picked = [r for r in ready if any(factory.names_change(r["change"], i) for i in idents)]
    unmatched = [i for i in idents if not any(factory.names_change(r["change"], i) for r in picked)]
    if unmatched:
        return factory.emit({"refusals": [f"not ready to land: {', '.join(unmatched)}"]}, 1)
    given, why = _persons_impacts(picked, by, impacts or [])
    if why:
        return factory.emit({"refusals": [why]}, 1)
    tip = factory._git(main, "rev-parse", f"refs/heads/{base}") or ""
    shown = factory.landing.read_shown(main)[0]
    readings = begin_signals(picked, by, shown, signals or [])
    changes = {}
    for r in picked:
        tree = Path(r["worktree"])
        folder = tree / factory.work_rel(tree) / r["change"]
        # The findings its question listed (479 R7): only those does `land --by person` tick; and
        # the settled calls it showed (693 R16), which it marks shown.
        ledger = factory.read_ledger(folder)
        saw = [f["id"] for f in factory.landing.open_findings(ledger)]
        settled = [d["id"] for d in ledger if d["settled"]]
        changes[r["change"]] = _member_entry(r, saw, settled)
        if r["change"] in readings:
            kinds, unread = readings[r["change"]]
            changes[r["change"]].update(signals=kinds, signals_unread=unread)
        if r["change"] in given:
            changes[r["change"]]["impact"] = given[r["change"]]
    state = {
        "base": base, "by": by, "order": [r["change"] for r in picked], "changes": changes,
        # Every change ready now, those the person left out included: none of them is ever added
        # to this train (604 R2).
        "ready_at_begin": [r["change"] for r in ready],
        "base_tip": tip, "expected": tip, "moves": 0, "register_moves": 0, "gates": [],
        "ejections": [],
        # The marshal's calls and the failures it reads (596): its plan due once two or more
        # changes are live, set below once begin knows which are.
        "marshal": {"plan": None, "calls": []}, "failures": [],
        # What the question named for each close to run, `{id}` unfilled (555 R6): a close through
        # a pull request runs with the yes only while close names these.
        "close_plans": {"deploy": factory.landing.base_deploy(main),
                        "cleanup": factory.landing.base_cleanup(main)},
        "began": factory._utc_now(),
    }  # fmt: skip
    if way:
        # Each change it doesn't add then lands directly (686 R7, R8).
        state["way"] = way
    # A change whose cases gave a result the question never showed is left out before any branch
    # moves (632 R6): the yes approved running them, never a result nobody read.
    ways, unseen = {}, {}
    for r in picked:
        tree = Path(r["worktree"])
        folder = tree / factory.work_rel(tree) / r["change"]
        num = r["change"].split("-")[0]
        if why := factory.landing.cases_unseen(tree, folder, shown):
            unseen[r["change"]] = why
            ways[r["change"]] = factory.landing.CASES_WAY.format(id=num)
        elif why := checks_unshown(tree, folder, shown, by, changes[r["change"]]["checks_sha"]):
            # The yes covers the checks it showed, and a batch's own approval none unpassed (764).
            unseen[r["change"]] = why
            ways[r["change"]] = CHECKS_WAY.format(id=num)
    moving = [r for r in picked if r["change"] not in unseen]
    # The person's answer is used once a train begins on it (843 R5): after every refusal, and
    # before the state is first written, so nothing that can refuse comes between the two.
    marked, asked = by == "person" and bool(moving), (shown or {}).get("asked")
    if marked and (why := mark_shown(main, asked, state["began"])):
        said = (f"{why}: nothing moved, and the answer stays unused: begin again, or ask again "
                "(/sdlc-factory:land)")  # fmt: skip
        return factory.emit({"refusals": [said], **({"pull": pulls} if pulls else {})}, 1)
    # Each far-behind change's undo is in the state before its branch moves (422).
    brought, refused, kept, theirs = _bring_up_behind(main, cfg, state, moving, base)
    pulls += theirs
    # A bring-up's `base` may have pulled the base forward (681): the train begins on that tip.
    tip = factory._git(main, "rev-parse", f"refs/heads/{base}") or tip
    state["base_tip"] = state["expected"] = tip
    left = {r["change"]: unseen.get(r["change"]) or refused[r["change"]]
            for r in picked if r["change"] in unseen or r["change"] in refused}  # fmt: skip
    said = {n: f"{why}: {ways[n]}" if n in ways else why for n, why in left.items()}
    if len(left) == len(picked):
        # Nothing moved, and no train began: the provisional state goes, logged as no train.
        if path := train_path(main):
            path.unlink(missing_ok=True)
        refusals = [f"{n}: {why}: {ways.get(n) or _bring_up_way(n)}" for n, why in left.items()]
        if marked and (why := mark_shown(main, asked, None)):
            refusals.append(f"{why}: {UNMARK_FAILED}")
        return factory.emit({"refusals": refusals, **({"pull": pulls} if pulls else {})}, 1)
    # A far-behind change whose move `fresh` refused other than on a conflict is left out from
    # the start, as ejected on a refusal: nothing was stacked or committed, so there is nothing to
    # put back (415). One whose conflict git couldn't settle stays live, its conflict met at its
    # first stack (580).
    for name, reason in said.items():
        state["changes"][name]["ejected"] = reason
        state["ejections"].append({"change": name, "reason": reason, "cause": "refusal",
                                   "first": False})  # fmt: skip
    state["marshal"]["plan"] = "due" if len(train_live(state)) >= 2 else None
    write_train(main, state)
    _log_train(main, {"began": state["began"]})
    out = {"state": "begun", "order": state["order"], "by": by, "base": base, "tip": tip}
    if brought or left or kept:
        out["brought_up"] = brought
        out["left_out"] = [{"change": n, "reason": why} for n, why in said.items()]
        out["to_resolve"] = [{"change": n, "reason": why} for n, why in kept.items()]
    if pulls:
        out["pull"] = pulls
    # The checks still to run before each commit, read on the trees as brought up (632 R3).
    out["accept"] = []
    for name in train_live(state):
        tree = Path(state["changes"][name]["worktree"])
        folder = tree / factory.work_rel(tree) / name
        if factory.landing.accept_due(tree, folder, state["changes"][name]["checks"]):
            out["accept"].append(name)
    if problems := _record_left_out(state, left, ways):
        out["problems"] = problems
    return factory.emit(out)


# How a change whose acceptance checks the yes didn't cover is left out (764), and its way on.
CHECKS_UNSHOWN = (
    "its acceptance checks differ from what the landing's question showed (checks.md added, "
    "edited or removed since, or never recorded as shown)"
)
CHECKS_UNPASSED = (
    "its acceptance checks haven't passed as they now stand, and a batch that approves itself "
    "runs none unseen"
)
CHECKS_WAY = "/sdlc-factory:land {id} shows them and asks"


def checks_unshown(
    root: Path, folder: Path, record: dict | None, by: str, sha: str | None
) -> str | None:
    """Why change `folder` can't land with its acceptance checks on the yes `train --begin` has
    (764), or None. `sha` is the `checks_sha` its train entry recorded, never read again here, so
    what is compared is what the train later runs as approved (753). By `person`: `sha` isn't the
    one `record` (`landing.read_shown()`) holds for it, a missing record, entry or hash reading as
    none, so a change with checks and no hash shown is out, and one with none needs no record. By
    `auto`: its checks are still due (`landing.accept_due()`, a `checks.md` that can't be parsed
    counted as checks). Any other `by` keeps its own rules: None."""
    if by == "person":
        entry = ((record or {}).get("changes") or {}).get(folder.name) or {}
        return CHECKS_UNSHOWN if sha != entry.get("checks_sha") else None
    if by == "auto" and sha is not None:
        checks = factory.landing._checks_now(folder, root)[0] or [{"name": "checks.md"}]
        return CHECKS_UNPASSED if factory.landing.accept_due(root, folder, checks) else None
    return None


def agent_refusal(by: str | None) -> str | None:
    """Why `--begin --by person` or `--by auto` may not begin here (688), or None: each lands on
    the person's answer or a batch's own approval, never in an agent's session
    (`AGENT_SESSION_ENV`), whatever its `--way`, as `landing.asking_refusal()` refuses the question
    it follows. Read right after `by_refusal()`, before the base is pulled or the state written;
    `--by autopilot` is `by_refusal()`'s alone."""
    if by in ("person", "auto") and os.environ.get(factory.AGENT_SESSION_ENV):
        return (f"train --begin --by {by} lands on the person's answer or a batch's own "
                "approval, never in an agent's session: "
                f"{factory.AGENT_SESSION_ENV} is set")  # fmt: skip
    return None


def way_refusal(main: Path, idents: list[str], by: str) -> str | None:
    """Why `--begin --way direct` may not begin, read before the base is pulled or the state
    written (686 R6), or None: only on a person's `yes, land directly`, so never `--by auto` or
    `autopilot`, whatever `LAND_SHOWN` holds (an agent's session is `agent_refusal()`'s, read
    first), only where the base lands through pull requests, and only for changes the question
    `land-check --asking` recorded (`LAND_SHOWN`) offered it for, and only while no train has
    begun on it (`used_refusal()`, 843 R2). pr-check's offer is read again after the pull."""
    if by != "person":
        return (f"--way direct lands on a person's `{factory.landing.DIRECT_LAND_ANSWER}`: a "
                f"batch begun --by {by} is proposed")  # fmt: skip
    if not factory.landing.through_pr(main):
        return ("--way direct lands a batch directly where the base branch lands through pull "
                "requests, and it lands here: begin without --way")  # fmt: skip
    record = factory.landing.read_shown(main)[0] or {}
    if shown_used(record):
        return used_refusal(record, idents)
    if record.get("direct") is not True or uncovered(record, idents):
        return (f"--way direct follows a landing question that offered "
                f"`{factory.landing.DIRECT_LAND_ANSWER}` for each change named, and the one "
                "recorded didn't: ask again (/sdlc-factory:land)")  # fmt: skip
    return None


def uncovered(record: dict | None, idents: list[str]) -> list[str]:
    """Each of `idents` that the landing question `record` (`landing.read_shown()`) didn't ask
    about, its `batch` naming no change it names (835); every one with no record."""
    asked = (record or {}).get("batch") or []
    return [i for i in idents if not any(factory.names_change(n, i) for n in asked)]


def asked_refusal(main: Path, idents: list[str]) -> str | None:
    """Why `--begin --by person` may not begin with `idents` (835), or None: the person's yes
    covers only the changes its last landing question asked about, so each change named is in the
    batch `LAND_SHOWN` records, and a record that is missing or won't read covers none. Read
    before the base is pulled or the state written; a part of the batch begins (`leave one
    out`). A record a train already began on covers none (`used_refusal()`, 843 R1, R3)."""
    record = factory.landing.read_shown(main)[0]
    if shown_used(record):
        return used_refusal(record, idents)
    if not (missing := uncovered(record, idents)):
        return None
    which = ("no landing question is recorded that reads, so none asked" if record is None
             else "the last landing question didn't ask")  # fmt: skip
    named = ", ".join(missing)
    return (f"train --begin --by person lands only what its question asked about, and {which} "
            f"about {named}: nothing moved. Ask again (/sdlc-factory:land)")  # fmt: skip


def shown_used(record: dict | None) -> bool:
    """Whether the landing question `record` (`landing.read_shown()`) records has had its answer
    used: a person's train began on it (843 R8), `train_began` present and not `null`. Any other
    value reads as used, so a damaged mark fails closed; a record from before 843 has none,
    unused."""
    return record is not None and record.get("train_began") is not None


def mark_shown(root: Path, asked: str | None, began: str | None) -> str | None:
    """Mark the landing question's record (`landing.LAND_SHOWN`) used by the train begun at
    `began`, or unmark it with None (843 R5, R6): the record read again, and written whole with
    `train_began` set or dropped, atomically. None, or why it couldn't be: the record gone,
    unreadable, or no longer the question asked at `asked`, a newer one recorded meanwhile."""
    shown = factory.landing.LAND_SHOWN
    record, said = factory.landing.read_shown(root)
    if record is None:
        return said or f"the landing question's record ({shown}) is gone"
    if record["asked"] != asked:
        return (f"a newer landing question was recorded ({record['asked']}) since this begin read "
                f"the one asked at {asked}")  # fmt: skip
    marked = {k: v for k, v in record.items() if k != "train_began"}
    if began is not None:
        marked["train_began"] = began
    try:
        factory._write_atomic(
            factory._slot_dir(root) / shown, json.dumps(marked, indent=2, ensure_ascii=False)
        )
    except OSError as e:
        return f"the landing question's record ({shown}) couldn't be marked: {e}"
    return None


def used_refusal(record: dict, idents: list[str]) -> str:
    """Why a person's begin may not use the landing question `record` again (843 R1–R3): a train
    began on its answer (`shown_used()`), so it covers no change, every one of `idents`
    named, and the train that used it while its mark is text."""
    began = record.get("train_began")
    by = f"the train begun {began}" if isinstance(began, str) and began else "a train"
    return (f"train --begin --by person lands once on its question's answer, and the answer to "
            f"the last landing question was already used by {by}: nothing moved for "
            f"{', '.join(idents)}. Ask again (/sdlc-factory:land)")  # fmt: skip


# Why a begin that left every change out couldn't take its mark back (843 R6), after the why.
UNMARK_FAILED = (
    "the landing question's answer now reads as used, though no train began on it: ask again "
    "(/sdlc-factory:land)"
)


def _begin_pull(main: Path) -> dict:
    """Begin's own pull of the base (683): `sdlc.py pull-base`'s report as its `pull` entry,
    `change` null and its `line`. One that can't run or prints no report is a `left` entry
    saying so, never a refusal of its own: pr-check decides next (R8). `{"state": "current"}`
    where `[release] remote` isn't a remote here, as `pull-base` then pulls nothing."""
    _, out, said = factory._sdlc(["pull-base"], main)
    if isinstance(out, dict) and "pull" in out and not out.get("why"):
        return {"change": None, **(out["pull"] or {"state": "current"}), "line": out.get("line")}
    why = (out or {}).get("why") or f"sdlc.py pull-base couldn't be read: {said.strip()[-300:]}"
    why = " ".join(str(why).split())
    return {"change": None, "state": "left", "why": why, "line": f"  left     the base: {why}"}


def _member_entry(r: dict, findings: list[str], settled: list[str] | tuple = ()) -> dict:
    """Ready change `r`'s entry in a train, as `train --begin` writes it and as a change the
    marshal adds joins (604 R9), with the `findings` the person's yes saw and the defaults the
    approver `settled` that it showed (693 R16). `rounds_before` is the
    landing round it already has, from an earlier train: this train never judges it by that
    round's replies (`_fresh_round()` opens a new one). `checks_sha` and `checks` are what the
    yes covered of its acceptance checks (185 R1): the file's hash, and each check as the parser
    that runs them reads it; where preflight can't be read, `checks: []` beside the hash, which is
    safe: every check then counts as changed. `signals` and `signals_unread` are the kinds of the
    reading that decided its landing, or None and why (817), which `train --begin` sets
    (`begin_signals()`) and its commit's `Sdlc-Landed` line records."""
    tree = Path(r["worktree"])
    folder = tree / factory.work_rel(tree) / r["change"]
    sha = factory.landing.checks_sha(folder)
    return {
        "worktree": r["worktree"], "pre": None, "on": None, "stacked": None, "stacking": None,
        "landed": None, "ejected": None, "failed": None, "fault": None,
        "rounds_before": factory.land_round(folder),
        "relanded": _landing_commit(tree, r["change"]) is not None,
        "depends_on": r["depends_on"], "checks_sha": sha,
        "checks": factory.landing._checks_now(folder, tree)[0] if sha else [],
        "findings": findings, "settled": list(settled), "signals": None, "signals_unread": None,
    }  # fmt: skip


# The way on for a far-behind change `fresh` refused to bring up, `{num}` its number (415).
BRING_UP_WAY = (
    "bring it up to date with /sdlc:ship {num} from its worktree or sdlc.py resolve; "
    "then /sdlc-factory:land {num}"
)


def _bring_up_way(name: str) -> str:
    return BRING_UP_WAY.format(num=name.split("-")[0])


def _record_left_out(
    state: dict, left: dict[str, str], ways: dict[str, str] | None = None
) -> list[str]:
    """Each change left out of the train before its commit recorded as every other ejection is
    (583): one `train --begin` left out, or one `--eject` took out on its checks still due (635
    R6). An `eject` in its `runs/land-step.md` after `begin` (`run_records.BEGIN_AFTER`), so
    `needs_of()` reads it as a stop and puts it under Needs you, its problem the reason and the
    way on, its own in `ways` (632 R6), else the bring-up's (`BRING_UP_WAY`); and a row in its
    `runs/ejections.jsonl`, cause `refusal`, for the retrospective. Uncommitted, since nothing is
    committed for a change left out before its commit. The rows that couldn't be written, as
    problems."""
    problems = []
    for name, reason in left.items():
        tree = Path(state["changes"][name]["worktree"])
        folder = tree / factory.work_rel(tree) / name
        way = (ways or {}).get(name) or _bring_up_way(name)
        factory._record_land(
            tree, folder, "eject", [f"left out of the train: {reason}: {way}"],
            after=factory.run_records.BEGIN_AFTER,
        )  # fmt: skip
        if problem := _record_ejection(folder, "refusal", state.get("began")):
            problems.append(f"{name}: {problem}")
    return problems


def _bring_up_behind(
    main: Path, cfg: dict, state: dict, picked: list[dict], base: str
) -> tuple[dict[str, str], dict[str, str], dict[str, str], list[dict]]:
    """Each picked change at or past `[land] behind` commits behind `base` (`_behind_count()`),
    brought up to date in its worktree before the train's first stack, by `fresh`'s own move
    (`factory.fresh_branch()`), so what git can settle is settled once, before the stack (415).
    The landing's question names it (`BEHIND_SAID`). Before any branch moves, each one's entry in
    `state` records `moved`: the commit it was at (`from`) and the undo, `sdlc.py base`'s own, and
    the state is written, so a begin killed part way leaves the record `--stop` and the person can
    use; each move then records `fresh`'s own state and undo, written again (422). Three dicts:
    `fresh`'s state by change; why by change for one left out, every refusal but a conflict; and
    why by change for one kept (580), whose conflict git can't settle, aborted and left as it was,
    its move recorded as never made: its first stack meets the conflict, where the landing agent
    resolves it and the landing round reviews it again. Then each pull of the base its `base`
    made that moved it or carried a why (681), in order. No agent runs here."""
    bound = cfg["land"].get("behind", factory.DEFAULTS["land"]["behind"])
    due = [
        r for r in picked
        if (factory.landing._behind_count(Path(r["worktree"]), base) or 0) >= bound
    ]  # fmt: skip
    for r in due:
        tree = Path(r["worktree"])
        head = factory._git(tree, "rev-parse", "HEAD") or ""
        state["changes"][r["change"]]["moved"] = {
            "from": head, "undo": f"git -C {shlex.quote(str(tree))} reset --keep {head}",
            "state": None,
        }  # fmt: skip
    if due:
        write_train(main, state)
    brought, left, kept, pulls = {}, {}, {}, []
    for r in due:
        moved = state["changes"][r["change"]]["moved"]
        done, undo, why, pull = factory.fresh_branch(Path(r["worktree"]), r["change"], base)
        if pull and (pull["state"] == "pulled" or pull.get("why")):
            pulls.append({"change": r["change"], **pull})
        if why and done == "conflict":
            kept[r["change"]] = f"{why}{KEPT_FOR_THE_STACK}"
            moved.update(state="refused", undo=None)
        elif why:
            left[r["change"]] = f"couldn't be brought up to date on {base}: {why}"
            moved.update(state="refused", undo=None)
        else:
            brought[r["change"]] = done
            moved.update(state=done, undo=undo or moved["undo"])
        write_train(main, state)
    return brought, left, kept, pulls


# What begin says of a far-behind change it keeps (580), after `fresh_branch()`'s words.
KEPT_FOR_THE_STACK = (
    ": left as it was for its first stack, where the landing agent resolves it and every reviewer "
    "at the run's depth reviews it again"
)


def _back_to(mine: dict) -> str | None:
    """The commit a put-back returns change `mine` to: the one it had before `train --begin`
    moved it (`moved`, 422) when that was its own landing commit (`relanded`), so the move is
    undone with the rest; else its pre-train commit, `pre`. A change committed only after its
    move has no commit before the move to go back to that holds its work."""
    moved = mine.get("moved") or {}
    if moved.get("from") and moved.get("state") != "refused" and mine.get("relanded"):
        return moved["from"]
    return mine.get("pre")


def _persons_impacts(
    picked: list[dict], by: str | None, impacts: list[str]
) -> tuple[dict[str, str], str | None]:
    """The impacts the person gave at the landing (275 R3), each `<NNN>=<part>`, by change: only
    on `--by person`, each change in the batch, each part one of `IMPACTS`, one part a change.
    One equal to the approver's (`read_impact()`) is no change, and left out. Or why not."""
    if impacts and by != "person":
        return {}, ("train --begin --impact needs --by person: an impact is given in the person's "
                    "yes")  # fmt: skip
    given: dict[str, str] = {}
    for item in impacts:
        ident, _, part = item.partition("=")
        if part not in factory.IMPACTS:
            return {}, f"--impact {item}: {part!r} isn't one of {', '.join(factory.IMPACTS)}"
        at = next((r for r in picked if factory.names_change(r["change"], ident)), None)
        if at is None:
            return {}, f"--impact names {ident}, which isn't in the batch"
        if given.setdefault(at["change"], part) != part:
            return {}, f"--impact gives {at['change']} two impacts: {given[at['change']]}, {part}"
    out = {}
    for name, part in given.items():
        tree = Path(next(r["worktree"] for r in picked if r["change"] == name))
        if factory.landing.read_impact(tree / factory.work_rel(tree) / name) != part:
            out[name] = part
    return out, None


def begin_signals(
    picked: list[dict], by: str, shown: dict | None, items: list[str]
) -> dict[str, tuple[list[str] | None, str | None]]:
    """Each picked change's signal kinds as the reading that decided its landing gave them (817 R2,
    R3), by change: its kinds, or None and the fixed why (`landing.SIGNALS_WHYS`), never a
    refusal. By `person`, the `kinds` of its entry in `shown` (`landing.read_shown()`), a missing
    record, entry or `kinds` reading as `SIGNALS_NO_RECORD`; by `autopilot`, the loop's own
    `items`, each `<NNN>=<kind>[,<kind>…]` or `<NNN>=none`, a change named by none, or by a
    malformed one, reading as `SIGNALS_NOT_PASSED`. By `auto`, nothing: its field is `none` by
    rule (`landing.landed_signals_field()`)."""
    landing = factory.landing
    if by == "person":
        changes = (shown or {}).get("changes") or {}
        out = {}
        for r in picked:
            entry = changes.get(r["change"])
            has = isinstance(entry, dict) and "kinds" in entry
            out[r["change"]] = (
                landing.signal_kinds_read(entry["kinds"]) if has
                else (None, landing.SIGNALS_NO_RECORD)
            )  # fmt: skip
        return out
    if by != "autopilot":
        return {}
    out = {r["change"]: (None, landing.SIGNALS_NOT_PASSED) for r in picked}
    for item in items:
        ident, eq, value = item.partition("=")
        at = next((r["change"] for r in picked if factory.names_change(r["change"], ident)), None)
        if at is None:
            continue
        words = value.split(",")
        if not eq or "" in words:
            out[at] = (None, landing.SIGNALS_NOT_PASSED)
        else:
            out[at] = ([], None) if words == ["none"] else landing.signal_kinds_read(words)
    return out


def _change_checkouts(main: Path) -> dict[str, Path]:
    """Each change's checkout by its branch, one mid-rebase included (its HEAD detached, its
    branch read from the rebase's own state, `current_branch()`), which `worktrees()` leaves out.
    A checkout's branch is the one the same `worktree list` names (407, as `sdlc.py`'s
    `_change_trees()`), `current_branch()` asked only where it names none; a checkout whose folder
    is gone has none, as git run in it had."""
    found = {}
    listed = dict(factory.worktrees(main))
    for path in factory._all_checkouts(main):
        if not path.is_dir():
            continue
        branch = listed[path] if path in listed else factory.current_branch(path)
        if factory.DIR_RE.match(branch):
            found[branch] = path
    return found


def _unfinished(main: Path, state: dict, trees: dict[str, Path]) -> list[tuple[str, str | None]]:
    """The members at `landed` whose worktree still stands, in the train's order, each with why it
    can't be finished, None while the base still holds its `Close` (`close_gone()`, 792 R1): each
    landed on the base, its close stopped before it removed the worktree."""
    member_state, base = factory.run_records.member_state, state["base"]
    return [(n, factory.landing.close_gone(main, base, n)) for n in state["order"]
            if member_state(state, n) == "landed" and n in trees]  # fmt: skip


def _train_reading(main: Path, cfg: dict, state: dict) -> int:
    base = state["base"]
    trees = _change_checkouts(main)
    out: dict = {
        "under_way": True, "next": None, "change": None, "worktree": None, "by": state["by"],
        "base": base, "order": state["order"], "live": train_live(state),
        "landed": [n for n in state["order"] if state["changes"][n].get("landed")],
        "ejected": [{"change": e["change"], "reason": e["reason"],
                     "cause": e.get("cause") or "refusal"} for e in state["ejections"]],
        "moves": state["moves"], "register_moves": state.get("register_moves", 0),
        "limit": cfg["land"]["moves"], "gates": len(state["gates"]),
        "ungated": _ungated(main, base, state), "problems": [], "marshal": [],
    }  # fmt: skip

    def done(step: str, name: str | None = None, **more) -> int:
        tree = trees.get(name) if name else None
        if name and step not in ("eject", "stop"):
            _train_waits(state, trees, name)
        out.update(next=step, change=name, worktree=str(tree) if tree else None, **more)
        out["changes"] = {
            n: {k: c.get(k) for k in ("pre", "on", "stacked", "landed", "ejected", "failed")}
            for n, c in state["changes"].items()
        }
        # What the marshal added and proposed (604 R12), here too since `done` removes the state.
        out["joined"] = [n for n in state["order"] if state["changes"][n].get("joined")]
        out["next_landing"] = list(state.get("next") or [])
        # What no person's yes saw, for the loop's report (831 R8), as `done` removes the state.
        out["notes"] = unseen_notes(state)
        write_train(main, None if step == "done" else state)
        return factory.emit(out)

    def stopping(why: str) -> int:
        state["stop_reason"] = why
        out["problems"].append(why)
        return done("stop", reason=why)

    def ejecting(name: str, why: str, cause: str, **more) -> int:
        """The change at fault, and why (R16): `gate`, the first red prefix's last change;
        `review`, a landing round that stops; `refusal`, a landing command's own; `patch`, a
        change whose patch rounds halt the train for the person (581 R11–R13). A change whose
        pull request is open (`reproposes`, 708 R10) is never put back: the train stops instead."""
        if open_pr := state["changes"][name].get("reproposes"):
            return stopping(_open_pr_stop(name, open_pr, why))
        state["changes"][name].update(fault=why, fault_cause=cause)
        return done("eject", name, reason=why, cause=cause, **more)

    def asking(why: str, name: str, failure: str | None, red: dict | None = None) -> int:
        """The marshal called on change `name` (596): the step `marshal`, its reply read at the
        next reading."""
        call = _ask_marshal(state, trees, why, name, failure, red)
        reply = factory.run_records.marshal_path(call["k"]).as_posix()
        return done("marshal", name, why=why, call=call["k"], failure=failure, reply=reply)

    def patching(name: str, need: dict, failure: str | None = None, upper: str | None = None,
                 rerun: bool = False) -> int:  # fmt: skip
        """The round the train opens on change `name` for `need` (581 R1, R2), unless its cap or a
        loop halts the train for the person first (R11, R12); then, past those halts, the marshal
        asked first on a loop or a change that already had a round in this train (596 R8 (a),
        (b)), once for `failure`, but on a rerun after a pair (614 R9). With `upper`, the change
        above it the same `FAULT` proved, both rounds open at once (614 R3) unless `pair_open()`
        says otherwise, and then `name`'s alone, as ever."""
        tree = trees[name]
        folder = tree / factory.work_rel(tree) / name
        if why := _patch_halt(tree, folder, state, need, trees):
            return ejecting(name, why, "patch")
        if _marshal_due(state, failure) and not rerun:
            row = next((r for r in state.get("failures") or [] if r["key"] == failure), None)
            if _loops(state, row):
                return asking("loop", name, failure)
            if factory.patch_round.train_rounds(tree, folder, state.get("began")):
                return asking("round", name, failure)
        if upper and pair_open(state, trees, name, upper, need, failure):
            need = {**need, "with": upper}
        state["changes"][name]["patching"] = need
        return done("patch", name, cause=need["cause"],
                    **{k: v for k, v in need.items() if k != "cause"})  # fmt: skip

    # What the last reading named a round for, or set aside, is named again or not at all (581 R4,
    # 614 R8).
    for mine in state["changes"].values():
        mine.pop("patching", None)
        mine.pop("aside", None)

    # 00. A change landed on the base whose close stopped before its worktree went is finished
    # first, by close's own rerun (792 R1): its worktree is close's record that it isn't done. One
    # whose `Close` the base no longer holds stops the train, never merged or closed again.
    member_state = factory.run_records.member_state
    if unfinished := _unfinished(main, state, trees):
        name, gone = unfinished[0]
        if gone:
            return stopping(f"{gone}: {factory.landing.close_back(base, name)}")
        return done("finish", name)
    # 0. A change proposed through its pull request waits on it, before anything else moves (555
    # R10): one pull request at a time, and nothing written in its worktree.
    for name in [n for n in state["order"] if member_state(state, n) == "proposed"]:
        mine = state["changes"][name]
        if name in trees:
            return done("wait", name, pr=mine["proposed"])
        # Its worktree gone: close finished it before the train heard (R16), or the person did.
        if close := factory.landing.closed_on_base(main, state, name):
            factory.landing.finished(main, state, mine, close)
            continue
        return stopping(
            f"{name}'s worktree is gone while it waits on #{mine['proposed'].get('number')}, and "
            f"{base} has no Close {name} that close proposed: /sdlc:close {name.split('-')[0]} by "
            "hand"
        )
    # A change handed to a direct close whose worktree is gone: close finished it before the
    # train heard, or the person did (686 R11). Any other is `land --close`'s to settle.
    for name in [n for n in train_live(state) if state["changes"][n].get("direct")]:
        if name in trees:
            continue
        if close := factory.landing.closed_on_base(main, state, name):
            factory.landing.finished(main, state, state["changes"][name], close)
            continue
        return stopping(
            f"{name}'s worktree is gone while a direct close of it was under way, and {base} has "
            f"no Close {name} that close landed: /sdlc:close {name.split('-')[0]} by hand"
        )
    live = train_live(state)
    if not live:
        return done("done")
    # 0a. The marshal (596): a reply to the call the last reading named is read, checked and
    # acted on or fallen back from (R10–R14); a halt it left stops the train, a change it put back
    # is ejected by the loop (R15); and its plan is asked first, before anything stacks (R6).
    if marshal_on(state):
        for call in [c for c in _marshal_calls(state) if c["outcome"] is None]:
            out["marshal"].append(_settle_call(main, cfg, state, trees, call))
        live = train_live(state)
        out.update(order=state["order"], live=live)  # as an `ORDER` left them
        if halt := state["marshal"].get("halt"):
            return stopping(halt)
        for name in live:
            mine = state["changes"][name]
            if mine.get("fault_cause") == "marshal" and mine.get("fault"):
                return ejecting(name, mine["fault"], "marshal")
        if state["marshal"].get("plan") == "due":
            if len(live) < 2 or live[0] not in trees:
                state["marshal"]["plan"] = None
            else:
                state["marshal"]["plan"] = "asked"
                return asking("plan", live[0], None)
    # 0b. A round the train opened on a live change, running or done and not yet amended in, takes
    # its next step before anything else in the train moves (581 R9, R14); a stopped one halts the
    # train for the person; a done one's kept lines are the next round's (R8); an empty round on a
    # red gates its prefix once more (R10).
    if state["by"] in TRAIN_PATCHERS:
        for name in live:
            tree = trees.get(name)
            if tree is None:
                continue  # step 1 stops on it
            folder = tree / factory.work_rel(tree) / name
            step = _round_step(tree, folder, state, cfg)
            if upper := _paired_above(state, trees, name):
                # A pair's two rounds, read together (614 R5, R7, R8, R11).
                said = _pair_step(state, cfg, trees, name, upper, step)
                if said is None:
                    continue
                name, step = said["change"], said["step"]
                tree = trees[name]
                folder = tree / factory.work_rel(tree) / name
                if step["next"] == "patch-aside":
                    state["changes"][name]["aside"] = step["shared"]
                    return done("patch-aside", name, round=step["round"], shared=step["shared"])
            if step is None:
                continue
            nxt = step.pop("next")
            if nxt == "eject":
                return ejecting(name, step["reason"], "patch")
            if nxt == "patch" and step.get("aside"):
                return patching(name, step["need"], rerun=True)  # no marshal call (614 R8)
            if nxt == "patch":
                kept = f"kept {name} {step['need']['kept'][0].split(': ', 1)[0]}"
                if _settled(_call_for(state, kept), "ORDER"):
                    continue  # dropped: re-stacked by the new order, and reviewed again (596 R10)
                return patching(name, step["need"], kept)
            if nxt.startswith("patch-"):
                factory._record_land(tree, folder, "patch")
                if beside := step.get("with"):
                    other = Path(beside["worktree"])
                    factory._record_land(other, other / factory.work_rel(other) / beside["change"],
                                         "patch")  # fmt: skip
                return done(nxt, name, **step)
    if state["moves"] > cfg["land"]["moves"]:
        return stopping(
            f"{base} moved {state['moves']} times while the train landed, past [land] moves = "
            f"{cfg['land']['moves']}: run /sdlc-factory:land again"
        )
    # 1. Every change committed, in order, each in its worktree.
    for name in live:
        mine, tree = state["changes"][name], trees.get(name)
        if tree is None:
            return stopping(f"{name}'s worktree is gone: close or drop it by hand")
        mine["worktree"] = str(tree)
        folder = tree / factory.work_rel(tree) / name
        if mine.get("failed"):
            # A refusal whose worktree changed since is retried at its step (400 R8): the step's
            # own checks re-check its cause. With nothing changed, or no print to compare (R11),
            # it is the person's to leave out.
            now = _worktree_print(tree, folder) if mine.get("failed_print") else None
            if now is None or now == mine["failed_print"]:
                if mine.get("joined") and _landing_commit(tree, name) is None:
                    _unjoin(state, name, mine["failed"])  # nothing of it to put back (604 R10)
                    continue
                said = ": nothing in its worktree changed since it refused" if now else ""
                return ejecting(name, mine["failed"] + said, "refusal")
            mine.update(failed=None, failed_print=None, retried=bool(mine.get("failed_in_rebase")),
                        failed_in_rebase=None)  # fmt: skip
            if mine.get("fault_cause") == "refusal":
                mine.update(fault=None, fault_cause=None)
        head = _landing_commit(tree, name)
        if head is None:
            # A change the marshal added lands `by=auto` whoever began the train (604 R9).
            by = mine.get("by") or state["by"]
            ready_ = factory.landing._land_readiness(tree, folder, by)
            if ready_["refusal"] and mine.get("joined"):
                _unjoin(state, name, ready_["refusal"])  # nothing of it committed (604 R10)
                continue
            if ready_["refusal"]:
                return ejecting(name, ready_["refusal"], "refusal")
            return done("commit", name, before=ready_["before"], by=by)
        if mine.get("pre") is None and (
            factory.patch_round.patch_unamended(tree, folder)
            or factory.round_edits.unmade_edits(tree, folder) != []
        ):
            # A change put back with a done patch round: `land` amends it into the landing commit
            # before `pre` is set, so a later put-back keeps it (456 R18). With an edit no round
            # made, `land` refuses it by name before anything stacks (780).
            return done("commit", name, before=[], by=mine.get("by") or state["by"])
        if mine.get("pre") is None:
            mine["pre"] = head
            mine["on"] = factory._git(tree, "merge-base", f"refs/heads/{base}", head)
            # Its notes as its landing commit carries them, made in this train or before it, past
            # any amend (831 R8): what the loop's end reports of a landing no person saw.
            mine["notes"] = commit_notes(tree, head)
    live = train_live(state)  # less any change that left at its commit
    out.update(order=state["order"], live=live)
    if not live:
        return done("done")
    # 2. Each stacked on the one before it. A fix a state from before 456 stored is never made: the
    # reading stops on it once its change sits there, before any gate (R21).
    for name in live:
        mine, tree = state["changes"][name], trees[name]
        if factory._rebasing(tree):
            n = factory.land_round(tree / factory.work_rel(tree) / name)
            # A conflict the resolver must resolve is a failure (596 R9), never a replayed or a
            # retried one; on a loop, or a second resolution of this change, the marshal first.
            if marshal_on(state) and not (mine.get("replayed") or mine.get("retried")):
                key = f"conflict {name} land-{n}"
                row = _record_failure(state, key, "conflict", name)
                if _marshal_due(state, key):
                    if _loops(state, row):
                        return asking("loop", name, key)
                    if any(r["cause"] == "conflict" and r["hit"] == name and r["key"] != key
                           for r in state["failures"]):  # fmt: skip
                        return asking("resolution", name, key)
            # `retried`: a refused `--continue` whose cause was removed in this same rebase, whose
            # resolution is already written (400 R10).
            return done("resolve", name, files=factory._conflicted(tree), round=n,
                        replayed=bool(mine.get("replayed")),
                        retried=bool(mine.get("retried")))  # fmt: skip
        onto = train_onto(state, name)
        head = factory._git(tree, "rev-parse", f"refs/heads/{name}") or ""
        if not _stacked(state, name):
            if mine.get("on") == onto and not mine.get("stacked"):
                _fresh_round(tree / factory.work_rel(tree) / name, mine)
                mine["stacked"] = head  # already there: it never moved
            else:
                return done("stack", name, onto=onto)
        elif head != mine["stacked"] and _tree_changed(tree, mine["stacked"], head, name):
            mine["stacked"] = head  # a fix amended in: what is above re-stacks on it
        fix = _fix_of(state, name)
        if fix and not fix.get("done"):
            return stopping(UNMADE_FIX.format(name=name, ask=fix["ask"], id=name.split("-")[0]))
    # 3. The gate, once at the tip; a red tip bisected. Then the build, once at the tip, when a
    # change calls for it (185 R13).
    gate = _train_gate(main, cfg, state, trees) or _train_build(main, state, trees)
    if reused := state.pop("reused", None):
        out["reused"] = reused  # said once, in the reading that reused it (427)
    if reused := state.pop("gate_reused", None):
        out["gate_reused"] = reused  # and a gate's, once (484 R6)
    write_train(main, state)  # the gates read, for `_land_gate_state()` under `land_verdict()`
    if gate is not None:
        if gate["next"] == "stop":
            return stopping(gate["reason"])
        if gate["next"] == "marshal":
            # A red tip, before any bisect (596 R24).
            return asking("fault", gate["change"], gate["failure"], gate["red"])
        failure = None
        if gate["next"] == "eject":
            # Keyed by the tip's red, so the fault call made on it stands for the failure (R8).
            failure = f"gate {_red_said(_tip_red(state) or gate['red'])}"
            _record_failure(state, failure, "gate", gate["change"])
        if gate["next"] == "eject" and state["by"] in TRAIN_PATCHERS:
            # Patched in place, behind the landing's yes (581 R1): nothing is put back. Two proven
            # by one `FAULT` are patched together (614 R3), and a red after them reruns (R9).
            red = gate["red"]
            return patching(gate["change"], {
                "cause": "gate", "gate": {"file": red["file"], "attempt": red["attempt"]},
            }, failure, gate.get("with"), bool(gate.get("rerun")))  # fmt: skip
        if gate["next"] == "eject":
            return ejecting(gate["change"], gate["reason"], "gate")
        return done(gate["next"], gate.get("change"), **{
            k: v for k, v in gate.items() if k not in ("next", "change")
        })  # fmt: skip
    # 4. Each moved change's landing round, as `land-verdicts` reads it.
    for name in train_live(state):
        tree = trees[name]
        folder = tree / factory.work_rel(tree) / name
        n = factory.land_round(folder)
        if not n:
            continue
        verdict = factory.landing.land_verdict(tree, folder, cfg, n)
        if verdict["next"] == "pass":
            if verdict["left_out"]:
                # For the board alone (651 R3): the reviewers the round left out, and why.
                factory.landing.record_left_out(tree, folder, verdict["left_out"])
            continue
        failure = f"review {name} land-{n}"
        if verdict["next"] == "stop" and verdict["kept"]:
            _record_failure(state, failure, "review", name)  # 596 R9
        if verdict["next"] == "stop" and verdict["kept"] and state["by"] in TRAIN_PATCHERS:
            # Kept lines alone, patched in place (581 R2); every other stop still ejects.
            kept = [f"land-{n}: {line}" for line in verdict["kept"]]
            return patching(name, {"cause": "review", "kept": kept}, failure)
        if verdict["next"] == "stop":
            # Only checks out of time, alone in the round: running them again may land it (529 R12).
            only = verdict["timed_out"] if len(verdict["problems"]) == 1 else None
            late = {"timed_out": only} if only else {}
            return ejecting(name, "; ".join(verdict["problems"]), "review", **late)
        if verdict["next"] == "accept":
            # Run again as stacked: by the loop itself only while cleared (185 R2–R8).
            cleared = factory.landing.checks_clearance(tree, folder, state["changes"][name])
            shown = {"clear": cleared["clear"], "why": cleared["why"]}
            return done(cleared["step"], name, verdict=verdict, checks=shown)
        return done(verdict["next"], name, verdict=verdict)
    # 5. Closed in order.
    return done("close", train_live(state)[0])


def _open_pr_stop(name: str, open_pr: dict, why: str) -> str:
    """The stop in place of putting back a change whose pull request is open (708 R10): its red
    checks, the pull request's link, and the two ways on."""
    num = name.split("-")[0]
    red = [n for n, s in (open_pr.get("checks") or {}).items() if s == "failing"]
    checks = f"its named checks {', '.join(red)} red" if red else "its named checks not passing"
    link = open_pr.get("url") or f"#{open_pr.get('number')}"
    return (f"{name} has its pull request open ({link}), {checks}, so it is never put back: "
            f"{why}; /sdlc:close {num} finishes it by hand once it passes, or train --stop leaves "
            "it as it is")  # fmt: skip


# The trains whose yes covers patch rounds (581 R1–R3): a person's or an auto batch's. Autopilot's
# ejects a gate's fault and stops on a kept line, as before.
TRAIN_PATCHERS = ("person", "auto")


# The step a train round's `patch-verdicts` names, as the train's reading names it (581 R17).
ROUND_STEPS = {
    "build": "patch-build", "check": "patch-check", "fix": "patch-fix",
    "arbitrate": "patch-arbitrate", "mend": "patch-mend", "done": "patch-end", "stop": "patch-end",
}  # fmt: skip


def _round_step(tree: Path, folder: Path, state: dict, cfg: dict) -> dict | None:
    """What change `folder`'s newest patch round of this train owes the train (581), from its
    records alone (R14), or None: its next step while it runs (`ROUND_STEPS`, with the round,
    the `roles` it starts and whether its gate runs), `patch-end` while it is done and not yet
    amended in, `eject` with the reason once it stopped (R13's halt), `patch` with the next
    round's need while a done round's arbiter kept lines (R8), or, `aside`, for the red a round
    set aside was opened for once the lower change's round is amended in and every live change up
    to this one is stacked again (614 R8), and, once, `regate` set on
    the change for an empty round on a red (R10), whose second such round halts the train."""
    rounds = factory.patch_round.train_rounds(tree, folder, state.get("began"))
    if not rounds:
        return None
    k = max(rounds)
    ask, now = rounds[k], factory.patch_state(tree, folder)
    if not now or now["round"] != k:
        return None  # a newer round, the person's, isn't the train's
    num = folder.name.split("-")[0]
    if now["state"] == "stopped":
        why = f"{folder.name}'s patch round {k} stopped: {now['why']}; {_rounds_said(rounds)}"
        return {"next": "eject", "reason": f"{why}: /sdlc-factory:build {num}"}
    if now["state"] == "aside":
        # Set aside (614 R8): once the change sits on the lower round amended in, a new round for
        # the same red, never a stop.
        live = train_live(state)
        below = live[: live.index(folder.name) + 1] if folder.name in live else [folder.name]
        if not all(_stacked(state, n) for n in below):
            return None
        lower = ask["paired_below"]
        ltree = Path((state["changes"].get(lower) or {}).get("worktree") or "")
        if lower in live and ltree.is_dir():
            lfolder = ltree / factory.work_rel(ltree) / lower
            theirs = factory.patch_round.train_rounds(ltree, lfolder, state.get("began"))
            if theirs and max(theirs) not in factory.patch_round.patch_amended(ltree, lfolder):
                return None  # the lower round isn't amended in yet
        return {"next": "patch", "aside": True,
                "need": {"cause": "gate", "gate": dict(ask["gate"] or {})}}  # fmt: skip
    if now["state"] == "running":
        v = factory.patch_round.patch_verdicts(tree, folder, cfg)
        roles = v["missing"] if v["next"] == "check" else v["mend"]
        step = {"next": ROUND_STEPS[v["next"]], "round": k, "roles": roles,
                "gate": bool(v.get("gate"))}  # fmt: skip
        if v["next"] in ("done", "stop"):
            step["ending"] = v["next"]  # which end `patch-end` records, for a pair (614 R11)
        return step
    if k in factory.patch_round.patch_unamended(tree, folder):
        return {"next": "patch-end", "round": k, "roles": [], "gate": False}
    mine = state["changes"][folder.name]
    if mine.get("patched") != k:
        # The amended commit is the one that lands, though an empty round changed only its
        # records, which step 2 never re-reads: what is above re-stacks on it, the gates read it.
        mine["patched"] = k
        state["last_patch"] = folder.name  # who patched before the next failure (596 R9)
        head = factory._git(tree, "rev-parse", f"refs/heads/{folder.name}")
        mine["stacked"] = head or mine.get("stacked")
    done = factory.patch_round.done_record(tree, folder, k) or {"kept": []}
    if done["kept"]:
        return {"next": "patch", "need": {
            "cause": "review", "kept": [f"patch-{k}: {line}" for line in done["kept"]],
        }}  # fmt: skip
    amended = factory.patch_path(folder, k, "amended")
    empty = ask["cause"] == "gate" and amended.read_text(encoding="utf-8").split() == ["none"]
    regate = mine.get("regate")
    if empty and regate and regate["round"] != k:
        why = (
            f"{folder.name}'s patch round {k} changed nothing for a red, as patch round "
            f"{regate['round']} did, and its prefix was gated again: {_rounds_said(rounds)}"
        )
        return {"next": "eject", "reason": why}
    if empty and not regate:
        mine["regate"] = {"round": k, "after": len(state["gates"])}
    return None


def _rounds_said(rounds: dict[int, dict]) -> str:
    """The train's rounds on a change, as a halt names them (581 R11)."""
    named = ", ".join(f"patch-{k}" for k in rounds)
    return f"{len(rounds)} patch round{'s' if len(rounds) != 1 else ''} in this train ({named})"


def _patch_halt(
    tree: Path, folder: Path, state: dict, need: dict, trees: dict[str, Path] | None = None
) -> str | None:
    """Why the train halts for the person rather than open another round on change `folder` for
    `need` (581 R11, R12), or None: the cap, `TRAIN_PATCHES`, reached, a round set aside counted
    (614 R8); (a) a red laid on it again whose output names a failure an earlier round of this
    train said it fixed (`- FIXED:`), but a round no gate checked, a paired upper one's (`GATE:
    tip`) or one set aside (614 R9); (b) a kept line equal to one kept earlier in this train."""
    rounds = factory.patch_round.train_rounds(tree, folder, state.get("began"))
    name = folder.name
    if len(rounds) >= factory.TRAIN_PATCHES:
        return (f"{name} would open a fourth patch round: {_rounds_said(rounds)}, the most a "
                "change gets")  # fmt: skip
    if need["cause"] == "gate":
        red = need["gate"]
        # The red's record in the checkout of the change whose folder holds it: a fault the
        # marshal laid on a change below the tip is the tip's red (596 R24).
        at = _red_record(state, trees or {}, red) or folder.parent / red["file"]
        record = factory.read_gate_file(at) or {"attempts": []}
        attempts = record["attempts"]
        said = attempts[red["attempt"] - 1] if len(attempts) >= red["attempt"] else {}
        tail = "\n".join(said.get("tail") or [])
        for k, ask in rounds.items():
            report = factory.patch_path(folder, k, "report")
            if ask["cause"] != "gate" or not report.is_file() or _never_gated(tree, folder, k):
                continue
            text = report.read_text(encoding="utf-8", errors="replace")
            if hit := [f for f in factory.patch_round.fixed_lines(text) if f in tail]:
                where = f"{red['file']} attempt {red['attempt']}"
                return (f"loop: the same failure again in {where}: {hit[0]}, which patch round "
                        f"{k} fixed; {_rounds_said(rounds)}")  # fmt: skip
    # The done round whose kept lines this round builds is their source, never their repeat.
    sources = {line.split(": ", 1)[0] for line in need.get("kept") or []}
    skip = frozenset(int(r[6:]) for r in sources if r.startswith("patch-"))
    seen = factory.patch_round.kept_before(tree, folder, rounds, skip)
    same = factory.patch_round.same_line
    for line in need.get("kept") or []:
        said = line.split(": ", 1)[1]
        if same(said) in seen:
            return f"loop: a finding kept again: {said}; {_rounds_said(rounds)}"
    return None


def _never_gated(tree: Path, folder: Path, k: int) -> bool:
    """Whether round `k` of change `folder` ended with no gate of its own: a paired upper round,
    gated at the tip (`GATE: tip`, 614 R6), or one set aside (R8)."""
    if factory.vouched(tree, folder, factory.patch_path(folder, k, "aside")):
        return True
    return bool((factory.patch_round.done_record(tree, folder, k) or {}).get("tip"))


# The steps of a running round (`ROUND_STEPS`), which a pair takes side by side (614 R5).
RUNNING_ROUND = ("patch-build", "patch-check", "patch-fix", "patch-arbitrate", "patch-mend")


def pair_open(state: dict, trees: dict[str, Path], lower: str, upper: str, need: dict,
              failure: str | None) -> bool:  # fmt: skip
    """Whether change `lower`'s round opens with `upper`'s beside it (614 R3): the train patches,
    `upper` is live with its worktree, its own round would open past its cap and loops
    (`_patch_halt()`), and no marshal `round` or `loop` call (596 R8) would be due for either
    change opened alone: neither had a round in this train, and `failure` repeats no pair. Any
    doubt is the serial path."""
    if state["by"] not in TRAIN_PATCHERS or upper not in train_live(state) or upper not in trees:
        return False
    utree = trees[upper]
    if _patch_halt(utree, utree / factory.work_rel(utree) / upper, state, need, trees):
        return False
    row = next((r for r in state.get("failures") or [] if r["key"] == failure), None)
    if _loops(state, row):
        return False
    for name in (lower, upper):
        tree = trees[name]
        if factory.patch_round.train_rounds(tree, tree / factory.work_rel(tree) / name,
                                            state.get("began")):  # fmt: skip
            return False
    return True


def _newest_ask(state: dict, trees: dict[str, Path], name: str) -> tuple[int, dict] | None:
    """Change `name`'s newest round of this train and its ask, or None."""
    tree = trees.get(name)
    if tree is None:
        return None
    rounds = factory.patch_round.train_rounds(
        tree, tree / factory.work_rel(tree) / name, state.get("began")
    )
    return (max(rounds), rounds[max(rounds)]) if rounds else None


def _paired_above(state: dict, trees: dict[str, Path], name: str) -> str | None:
    """The live change whose newest train round runs beside live change `name`'s newest, above
    it (614 R3): each round's ask names the other (`PAIRED-ABOVE:`, `PAIRED-BELOW:`). Worked out
    from the records alone, so a pair ends when either change leaves the train or opens another
    round (R11). Else None."""
    mine = _newest_ask(state, trees, name)
    upper = mine and mine[1].get("paired_above")
    if not upper or upper not in train_live(state):
        return None
    theirs = _newest_ask(state, trees, upper)
    return upper if theirs and theirs[1].get("paired_below") == name else None


def _shared_paths(state: dict, trees: dict[str, Path], lower: str, upper: str) -> list[str] | None:
    """The paths both rounds of a pair made (614 R7), each round's as `round_edits.round_paths()`
    reads it (814 R11): a round recorded done, what it made by its end tree, though an edit since
    put a path back; one still running, its worktree as it stands. None when git, or a round's
    records, can't say for either."""
    found = []
    for name in (lower, upper):
        newest = _newest_ask(state, trees, name)
        tree = trees[name]
        folder = tree / factory.work_rel(tree) / name
        paths = factory.round_edits.round_paths(tree, folder, newest[0]) if newest else None
        if paths is None:
            return None
        found.append(paths)
    return sorted(found[0] & found[1])


def _ends(step: dict | None, how: str) -> bool:
    """Whether a round's `step` is its `patch-end` recording `how` (`done` or `stop`): a round
    recorded done and not yet amended in names no `ending`, and is done."""
    return bool(step) and step["next"] == "patch-end" and step.get("ending", "done") == how


def _pair_step(state: dict, cfg: dict, trees: dict[str, Path], lower: str, upper: str,
               step: dict | None) -> dict | None:  # fmt: skip
    """What a pair owes the train (614 R5, R7, R8, R11), as `{change, step}`, from the lower
    round's `step` (`_round_step()`) and the upper's: both running, the lower's step with the
    upper's under `with`; one done whose partner runs, the partner's alone; both done, the lower's
    `patch-end` when they share no path, else `patch-aside` on the upper, with the `shared` paths
    (none when git couldn't compare them, a doubt); a stopped or stopping round, each read alone,
    the lower's first but that a done one beside it is amended first; once the lower is amended,
    the upper's. None when neither owes a step."""
    utree = trees[upper]
    other = _round_step(utree, utree / factory.work_rel(utree) / upper, state, cfg)
    mine, theirs = (step or {}).get("next"), (other or {}).get("next")

    def stopping(s: dict | None) -> bool:
        return bool(s) and (s["next"] == "eject" or _ends(s, "stop"))

    if mine in RUNNING_ROUND and theirs in RUNNING_ROUND:
        beside = {"change": upper, "worktree": str(utree), **other}
        return {"change": lower, "step": {**step, "with": beside}}
    if stopping(step) and _ends(other, "done"):
        return {"change": upper, "step": other}
    if stopping(step) or stopping(other):
        return {"change": lower, "step": step} if step else {"change": upper, "step": other}
    if _ends(step, "done") and theirs in RUNNING_ROUND:
        return {"change": upper, "step": other}
    if _ends(step, "done") and _ends(other, "done"):
        shared = _shared_paths(state, trees, lower, upper)
        if shared is None or shared:
            return {"change": upper, "step": {"next": "patch-aside", "round": other["round"],
                                              "shared": shared or []}}  # fmt: skip
        return {"change": lower, "step": step}
    if mine in (None, "patch") and other is not None:
        return {"change": upper, "step": other}
    return {"change": lower, "step": step} if step is not None else None


def _train_aside(main: Path, state: dict, ident: str) -> int:
    """`train --aside <NNN>` (614 R8): set aside the paired upper round the train's last reading
    named (`patch-aside`), whose paths the lower round's share (`_set_aside()`). It commits
    nothing. Refused, writing nothing, for any other change and under autopilot."""
    if state["by"] not in TRAIN_PATCHERS or factory.autopilot_running(main):
        return factory.emit({"refusals": [factory.NO_PATCH_AUTOPILOT]}, 1)
    name = next((n for n in train_live(state) if factory.names_change(n, ident)), None)
    if name is None:
        return factory.emit({"refusals": [f"{ident} isn't a live change of the train"]}, 1)
    mine = state["changes"][name]
    shared = mine.get("aside")
    if shared is None:
        why = f"the train's reading sets no patch round of {name} aside: run train first"
        return factory.emit({"refusals": [why]}, 1)
    tree = Path(mine["worktree"])
    out, why = _set_aside(tree, tree / factory.work_rel(tree) / name, shared)
    if out is None:
        return factory.emit({"refusals": [why]}, 1)
    mine["aside"] = None
    write_train(main, state)
    return factory.emit(out, 1 if out["problems"] else 0)


# Each path a git call names read as itself, never as a pathspec, a glob or a `:(` magic (614 D2).
LITERAL = "--literal-pathspecs"


def _set_aside(tree: Path, folder: Path, shared: list[str]) -> tuple[dict | None, str]:
    """Set aside change `folder`'s running paired upper round (614 R8), in its worktree `tree`:
    the vouched record `build/patch-<k>.aside.md` first (its `WHY:`, each `SHARED:` path, and the
    worktree's tree as it was, `ASIDE-TREE:`), then each path the round changed outside the change
    folder put back as its `BASE-TREE` holds it, each it added removed, every path read as itself
    (`LITERAL`, D2), and the undo said. The tree object stays unreferenced, as `worktree_tree()`
    leaves it. What it did, or None and why."""
    now = factory.patch_state(tree, folder)
    ask = factory.patch_asks(tree, folder).get(now["round"]) if now else None
    if not now or now["state"] != "running" or not ask or not ask["paired_below"]:
        return None, f"{folder.name} has no paired round running to set aside"
    k = now["round"]
    held, paths = factory.patch_round._patch_diff(tree, ask["base"])
    if held is None or paths is None:
        return None, "git couldn't read the round's diff"
    said = ", ".join(shared) if shared else "paths git couldn't compare"
    why = f"set aside: it shares {said} with {ask['paired_below']}'s round, so it runs again on it"
    text = "".join([f"ASIDE\nWHY: {why}\n", *(f"SHARED: {s}\n" for s in shared),
                    f"ASIDE-TREE: {held}\n"])  # fmt: skip
    record = factory.patch_path(folder, k, "aside")
    try:
        factory._vouch(tree, folder, record, text)
    except OSError as e:
        return None, f"couldn't vouch for the aside record, so wrote nothing: {e}"
    record.write_text(text, encoding="utf-8", newline="\n")

    def listed(at: str) -> set[str]:
        if not paths:
            return set()
        said = factory._git_z(tree, LITERAL, "ls-tree", "-r", "-z", "--name-only", at, "--", *paths)
        return set(said or [])

    had, kept = listed(ask["base"]), listed(held)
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
        "shared": shared,
        "aside_tree": held,
        "undo": " && ".join(undo) or None,
        "problems": problems,
    }, ""


def _train_patch(main: Path, state: dict, ident: str) -> int:
    """`train --patch <NNN>` (581 R4): open the round the train's last reading named on a live
    change (`patching`), through `patch_round.open_train_round()`, which refuses while one of its
    rounds is open; refused, writing nothing, for any other change and under autopilot. A pair's
    (`with`, 614 R3) opens both rounds, or neither when either is refused: each checked first
    (`check_only`), then each ask written with its `PAIRED-ABOVE:` or `PAIRED-BELOW:` line."""
    if state["by"] not in TRAIN_PATCHERS:
        return factory.emit({"refusals": [factory.NO_PATCH_AUTOPILOT]}, 1)
    name = next((n for n in train_live(state) if factory.names_change(n, ident)), None)
    if name is None:
        return factory.emit({"refusals": [f"{ident} isn't a live change of the train"]}, 1)
    mine = state["changes"][name]
    need = mine.get("patching")
    if not need:
        why = f"the train's reading names no patch round on {name}: run train first"
        return factory.emit({"refusals": [why]}, 1)
    tree = Path(mine["worktree"])
    folder = tree / factory.work_rel(tree) / name
    upper = need.get("with")
    if upper is None:
        out, why = factory.patch_round.open_train_round(tree, folder, state["began"], need)
        if out is None:
            return factory.emit({"refusals": [why]}, 1)
        mine["patching"] = None
        write_train(main, state)
        return factory.emit(out)
    # A pair (614 R3): both rounds checked before either ask is written, then both written.
    utree = Path(state["changes"][upper]["worktree"])
    plain = {k: v for k, v in need.items() if k != "with"}
    opens = [
        (tree, folder, {**plain, "paired_above": upper}),
        (utree, utree / factory.work_rel(utree) / upper, {**plain, "paired_below": name}),
    ]
    for where, at, asked in opens:
        found, why = factory.patch_round.open_train_round(
            where, at, state["began"], asked, check_only=True
        )
        if found is None:
            return factory.emit({"refusals": [f"{at.name}: {why}"]}, 1)
    said = []
    for where, at, asked in opens:
        found, why = factory.patch_round.open_train_round(where, at, state["began"], asked)
        if found is None:
            return factory.emit({"refusals": [f"{at.name}: {why}"], "opened": said}, 1)
        said.append(found)
    mine["patching"] = None
    write_train(main, state)
    return factory.emit({**said[0], "with": said[1]})


def _train_waits(state: dict, trees: dict[str, Path], name: str) -> None:
    """As the train turns to change `name`, each committed live change after it records the step
    `wait` (`_record_land()`), naming the live change before it: `stack on` it while it isn't
    stacked, `close after` it once it is. A change mid-rebase, or whose record is a stop, is left
    as it is. For the board alone: the train never reads the record."""
    live = train_live(state)
    if name not in live:
        return
    for i in range(live.index(name) + 1, len(live)):
        other, tree = live[i], trees.get(live[i])
        if tree is None or not state["changes"][other].get("pre") or factory._rebasing(tree):
            continue
        folder = tree / factory.work_rel(tree) / other
        try:
            old = factory.run_records.read_land_step(
                (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
            )
        except OSError:
            old = None
        if old and old["step"] in ("stop", "eject"):
            continue
        verb = "close after" if _stacked(state, other) else "stack on"
        factory._record_land(tree, folder, "wait", waits=f"{verb} {live[i - 1]}")


def train_gating(root: Path, folder: Path, step: str) -> None:
    """As change `folder` is gated (`step` `gate`) or built (`build`) at a landing, in its checkout
    `root`, each live change before it in the train records the same step (`_record_land()`,
    470), with its own `TRAIN: k of n`: the gate runs on the stack up to it, the tip's or a
    bisected prefix's (`_train_gate()`, `_train_build()`), so every change in that prefix is at
    that step. Each checkout is the one the train began with (its state's `worktree`), and none is
    mid-rebase: the reading stops on a rebase before any gate. A change not stacked where the
    train wants it, whose checkout is gone, or whose record is a stop, is left as it is, as are
    those after it. Each is written from `root`: what `_record_land()` reads there, the train's
    state in the git common dir and the base branch's `[land]`, is the same from any checkout, and
    git is asked nothing more per change. For the board alone: the train never reads the
    record."""
    named = train_names(root, folder)
    if named is None:
        return
    state = named[0]
    live = train_live(state)
    for other in live[: live.index(folder.name)]:
        where = state["changes"][other].get("worktree")
        if not where or not _stacked(state, other):
            continue
        mine = Path(where) / factory.work_rel(Path(where)) / other
        try:
            old = factory.run_records.read_land_step(
                (mine / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
            )
        except OSError:
            old = None
        if not mine.is_dir() or (old and old["step"] in ("stop", "eject")):
            continue
        factory._record_land(root, mine, step)


def _ungated(main: Path, base: str, state: dict | None = None) -> str | None:
    """Why the train gates nothing, or None while the base branch names a `[commands] check`
    (217 R6), or its pull requests' named checks are the gate (`landing.pr_gated()`, 708), whose
    leak scan runs at the tip all the same: read from the base branch each time, never stored in
    the train's state."""
    if factory._base_check(main, base) is not None or factory.landing.pr_gated(main, state):
        return None
    return f"{base}'s .sdlc/config.toml names no [commands] check"


def _train_gate(main: Path, cfg: dict, state: dict, trees: dict[str, Path]) -> dict | None:
    """`_named_gate()`'s step, but that a `gate` it names on a change whose round gate passed on
    the tree that lands (`reusable_gate()`, 484) is settled: a full-scope one by a reused PASS
    (`_reuse_gate()`), read back as the prefix's verdict, and the step named again; a round-scope
    one, when `land_rest_for()` gives one, names it in the step's `rest`, which `gate --land` runs
    in `check`'s place. Each reuse settles a prefix, so the loop ends. A folder or pushed file the
    leak scan refuses (`leak_lines()`, 484 D6, 594) is never reused: its `gate` is named, and is
    red. A prefix
    the reuse rules leave to run, below a red tip, names in `bisect` the `bisect_check` that
    `gate --land` runs there in `check`'s place, when `bisect_for()` gives one (564 R3). Where the
    pull requests' named checks are the gate (`landing.pr_gated()`, 708 R4), nothing is reused:
    `gate --land` runs the leak scan and `[commands] pr_rest` at each prefix it names."""
    if factory.landing.pr_gated(main, state):
        return _named_gate(main, cfg, state, trees)

    def bisecting(step: dict) -> dict:
        if cut := bisect_for(trees[step["change"]], state, step["change"]):
            step["bisect"] = cut[0]
        return step

    for _ in range(len(train_live(state)) + 1):
        step = _named_gate(main, cfg, state, trees)
        if step is None or step["next"] != "gate":
            return step
        name = step["change"]
        found = reusable_gate(state, name)
        if found is None:
            return bisecting(step)
        tree = trees[name]
        if found["scope"] == "full" and leak_lines(tree, tree / factory.work_rel(tree) / name):
            return step
        if found["scope"] != "full":
            if rest := land_rest_for(trees[name], state["base"], found):
                step["rest"] = rest[0]
                return step
            return bisecting(step)
        if why := _reuse_gate(trees[name], name, state["changes"][name]["stacked"], found):
            return {"next": "stop", "reason": why}
    return step


def _named_gate(main: Path, cfg: dict, state: dict, trees: dict[str, Path]) -> dict | None:
    """The gate's step, or None when the tip is green or no gate is due: `gate` at the tip (no
    attempt on the stack as it stands), `gate` at a bisected prefix, `eject` of the change at
    fault (the last of the first red prefix), or `stop` when the first change is ejected twice
    in a row, the base's own check being the likelier fault. The green prefix `g` and red prefix
    `r` come from the recorded gates still valid for the stack: each prefix's gated commit is its
    change's stacked commit. A bisect's verdict (564 R7) counts only below the tip, and only while
    its `bisects` names the tip's red as it is now (`_tip_red()`): it never settles a tip, and a
    pass told of one red never settles another after an ejection. A bisect's red next to a green
    ejects as any red does, its reason naming `bisect_check` (R8). A settled `FAULT` that proved two
    changes names the lower, `with` the upper (614 R3); a red after a pair that still holds its
    evidence names the upper again, `rerun` (614 R9, `_pair_rerun()`). Where the pull requests'
    named checks are the gate (`landing.pr_gated()`, 708 R4), a gate is due whatever `check` says,
    and a `pr_rest` PASS covers (`covers()`, R5)."""
    base = state["base"]
    gated = factory.landing.pr_gated(main, state)
    if factory._base_check(main, base) is None and not gated:
        return None
    live = _gating(state)  # a change added above a red waits for it (604)
    m = len(live)
    # A train of one is gated too, even one that never moved (217): its build's gate ran on the
    # uncommitted tree, perhaps on an older base, never on the commit that lands.
    if forged := _read_gates(main, state, trees):
        return {"next": "stop", "reason": _forged_reason(forged)}
    tip_red = _tip_red(state)
    bound = _red_said(tip_red) if tip_red else None
    verdicts: dict[int, dict] = {}
    for i, name in enumerate(live):
        stacked = state["changes"][name].get("stacked")
        for g in state["gates"]:
            if g["change"] != name or g["commit"] != stacked:
                continue
            if g.get("scope") == "bisect" and (i + 1 == m or g.get("bisects") != bound):
                continue  # a bisect's verdict below this tip's red alone (564 R7)
            verdicts[i + 1] = g  # newest last
    # An empty round on a red (581 R10): its prefix gated once more, on the same commit, before
    # another round is named; the newest verdict then decides, as ever.
    for i, name in enumerate(live):
        mine = state["changes"][name]
        regate = mine.get("regate")
        if regate and not any(g["change"] == name and g["commit"] == mine.get("stacked")
                              for g in state["gates"][regate["after"] :]):  # fmt: skip
            return {"next": "gate", "change": name, "prefix": i + 1, "of": m}
    green = max([0, *(p for p, g in verdicts.items() if g["verdict"] == "PASS")])
    reds = [p for p, g in verdicts.items() if g["verdict"] != "PASS" and p > green]
    red = min(reds) if reds else None
    if red is None:
        if green == m and covers(verdicts[m], gated):
            return None
        return {"next": "gate", "change": live[m - 1], "prefix": m, "of": m}
    if red == green + 1:
        fault = live[red - 1]
        g = verdicts[red]
        by = " by bisect_check" if g.get("scope") == "bisect" else ""
        reason = (f"the gate failed on the stack up to {fault}{by} (exit {g['exit']}), in "
                  f"{g['file']}")  # fmt: skip
        last = state["ejections"][-1:]
        if red == 1 and last and last[0].get("first") and last[0]["change"] != fault:
            return {
                "next": "stop",
                "reason": (
                    f"the first change is at fault twice in a row ({last[0]['change']}, then "
                    f"{fault}): {base}'s own check is the likelier fault; {reason}"
                ),
            }
        return {"next": "eject", "change": fault, "reason": reason, "prefix": red, "red": g}
    if tip_red is not None and (upper := _pair_rerun(state, trees, tip_red, live)):
        # 614 R9: a red tip after a pair still holding its evidence is the upper side's: its
        # round runs again on it, with no marshal call and no bisect.
        reason = (
            f"the gate failed at the tip (exit {tip_red['exit']}), in {tip_red['file']}, "
            f"still holding a line of the fault {upper}'s paired round was opened for"
        )
        return {"next": "eject", "change": upper, "reason": reason,
                "prefix": live.index(upper) + 1, "red": tip_red, "rerun": True}  # fmt: skip
    if marshal_on(state) and m >= 2 and tip_red is not None:
        # 596 R24: before any bisect, the marshal may lay the red on a change, on quoted
        # evidence; once, and never again on a red still holding a line an accepted fault quoted.
        key = f"gate {_red_said(tip_red)}"
        call = _call_for(state, key)
        faults = [n for n in (call or {}).get("faults") or [(call or {}).get("fault")] if n in live]
        if _settled(call, "FAULT") and faults:
            fault = faults[0]
            reason = (f"the gate failed at the tip (exit {tip_red['exit']}), in {tip_red['file']}, "
                      f"and the marshal laid it on {' and '.join(faults)}: "
                      f"{call.get('reason')}")  # fmt: skip
            # With two proven, the lower's round opens with the upper's beside it (614 R3).
            return {"next": "eject", "change": fault, "reason": reason,
                    "prefix": live.index(fault) + 1, "red": tip_red,
                    "with": faults[1] if len(faults) == 2 else None}  # fmt: skip
        if call is None and not _fault_said(state, trees, tip_red):
            red_at = {"file": tip_red["file"], "attempt": tip_red["attempt"]}
            return {"next": "marshal", "change": live[-1], "failure": key, "red": red_at}
    p = (green + red) // 2
    return {"next": "gate", "change": live[p - 1], "prefix": p, "of": m, "green": green, "red": red}


def build_due(tree: Path, base: str) -> bool:
    """Whether the change in `tree` calls for the base branch's `[commands] build` (185 R12), as
    `/sdlc:ship` would run it on the same change built by hand: the base branch sets it, and its
    `build_when` is unset, matches a path the change touches (`_changed_paths()`, by `re.search`),
    or isn't a valid regex, which errs towards running; or a path it touches is on the base
    branch's `[review] sensitive`. All of it read from the base branch, never the checkout."""
    if factory._base_command(tree, base, "build") is None:
        return False
    when = factory._base_command(tree, base, "build_when")
    if when is None:
        return True
    paths = factory._changed_paths(tree, base)
    try:
        pattern = re.compile(when)
    except re.error:
        return True
    return any(pattern.search(p) for p in paths) or bool(
        factory.risk_paths(paths, factory._sensitive(tree, base))
    )


def _train_build(main: Path, state: dict, trees: dict[str, Path]) -> dict | None:
    """The build's step, after the tip's gate is green or none is due (185 R13, R14): None when
    the base branch names no `[commands] build`, no live change calls for it (`build_due()`), or a
    PASS sits on a commit that has the tip's stacked commit as an ancestor, which covers every
    change stacked under it, as a gate's PASS does, or an earlier landing's green build is reused
    for it (`_reusable_build()`, 427), noted in the state's `reused` for the reading; `build` at
    the tip when no attempt sits on its stacked commit; `stop` when the last one there is red.
    Never bisected: a slow build that needs what no change caused is the person's to read."""
    base = state["base"]
    live = train_live(state)
    if factory._base_command(main, base, "build") is None:
        return None
    if not any(build_due(trees[name], base) for name in live):
        return None
    if forged := _read_builds(main, state, trees):
        return {"next": "stop", "reason": _forged_reason(forged)}
    tip = live[-1]
    stacked = state["changes"][tip].get("stacked")
    builds = state["builds"]
    if any(
        b["verdict"] == "PASS" and factory.landing._is_ancestor(main, stacked, b["commit"])
        for b in builds
    ):
        return None
    mine = [b for b in builds if b["commit"] == stacked]
    if not mine:
        found = _reusable_build(main, state, trees)
        if found is None:
            return {"next": "build", "change": tip}
        if why := _reuse_build(trees[tip], tip, stacked, found):
            return {"next": "stop", "reason": why}
        _read_builds(main, state, trees)
        state["reused"] = {"change": tip, "from": f"land-{found['round']}",
                           "attempt": found["attempt"], "build": found["commit"][:16]}  # fmt: skip
        return None
    last = mine[-1]
    return {"next": "stop", "reason": (
        f"the build failed on the train's tip, {tip} (exit {last['exit']}), in {last['file']}: "
        "it isn't bisected; read it, then rerun /sdlc-factory:land"
    )}  # fmt: skip


# A reused build's attempt says where it came from on this line (427).
REUSED_RE = re.compile(r"^Reused: ")


def _stack_matches(tree: Path, commit: str, base_tip: str, live: list[str]) -> bool:
    """Whether `commit` is the train's stack as it stands (427): exactly `len(live)` commits above
    `base_tip`, the same base commit, the one `k` from the top bringing change `live[-1 - k]`'s
    folder in (its `intent.md` there and not in the commit below): the same changes in the same
    order. False whenever git can't say, which runs the build."""
    m, work = len(live), factory.work_rel(tree)
    if factory._git(tree, "rev-list", "--count", f"{base_tip}..{commit}") != str(m):
        return False
    if factory._git(tree, "rev-parse", "--verify", "--quiet", f"{commit}~{m}") != base_tip:
        return False

    def has(at: str, name: str) -> bool:
        spec = f"{at}:{work}/{name}/intent.md"
        return factory._git_call(tree, ("cat-file", "-e", spec), "text")[0] == 0

    return all(
        has(f"{commit}~{k}", name) and not has(f"{commit}~{k + 1}", name)
        for k, name in enumerate(reversed(live))
    )


def _reusable_build(main: Path, state: dict, trees: dict[str, Path]) -> dict | None:
    """An earlier landing's green build the train's tip may reuse (427), or None, which runs it:
    a PASS that ran (never itself a reuse) in the tip change's vouched `build/land-<k>.build.md`,
    newest first, by the base branch's `[commands] build` as it stands, on a commit git still
    holds whose stack matches the tip's (`_stack_matches()`: the same base commit, the same
    changes in the same order), every path it differs from the tip's stacked commit in outside
    the change folders (as `build_due()` reads a change) missed by the base branch's `build_when`
    and `[review] sensitive`. None when `build_when` is unset or no valid regex, as `build_due()`
    errs. `{round, attempt, commit, command}`."""
    base, live = state["base"], train_live(state)
    tip = live[-1]
    tree, stacked, base_tip = trees[tip], state["changes"][tip].get("stacked"), state["base_tip"]
    when = factory._base_command(main, base, "build_when")
    command = factory._base_command(main, base, "build")
    if not (when and command and stacked and base_tip):
        return None
    try:
        pattern = re.compile(when)
    except re.error:
        return None
    if not _stack_matches(tree, stacked, base_tip, live):
        return None
    sensitive = factory._sensitive(main, base)
    work = factory.work_rel(tree) + "/"
    folder = tree / factory.work_rel(tree) / tip
    for k in range(factory.land_round(folder) or 1, 0, -1):
        path = factory.land_build_path(folder, k)
        if not path.is_file() or not factory.vouched(tree, folder, path):
            continue
        reused = _reused_attempts(path)
        attempts = (factory.read_gate_file(path) or {"attempts": []})["attempts"]
        for i in range(len(attempts), 0, -1):
            attempt = attempts[i - 1]
            if attempt["verdict"] != "PASS" or i in reused or attempt["command"] != command:
                continue
            if not attempt["build"]:
                continue
            spec = f"{attempt['build']}^{{commit}}"
            commit = factory._git(tree, "rev-parse", "--verify", "--quiet", spec)
            if not commit or not _stack_matches(tree, commit, base_tip, live):
                continue
            paths = factory._git_z(tree, "diff", "--name-only", "-z", "--no-renames", commit,
                                   stacked)  # fmt: skip
            if paths is None:
                continue
            paths = [p for p in paths if p and not p.startswith(work)]
            if any(pattern.search(p) for p in paths) or factory.risk_paths(paths, sensitive):
                return None  # the newest green build is what the fix is judged against
            return {"round": k, "attempt": i, "commit": commit, "command": command}
    return None


def _reused_attempts(path: Path) -> set[int]:
    """The attempts of build record `path`, by number from 1, that reused another's (427)."""
    found, n = set(), 0
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## Attempt "):
            n += 1
        elif n and REUSED_RE.match(line):
            found.add(n)
    return found


def _reuse_build(tree: Path, name: str, stacked: str, found: dict) -> str | None:
    """Append a reused PASS to the tip change's build record for the landing round under way, on
    its stacked commit, naming the attempt it came from (427), vouched before it is written, as
    `gate --land --build` writes one; no `Seconds:`, since nothing ran. Why it couldn't, or None."""
    folder = tree / factory.work_rel(tree) / name
    path = factory.land_build_path(folder, factory.land_round(folder) or 1)
    attempt = len((factory.read_gate_file(path) or {"attempts": []})["attempts"]) + 1
    origin = f"land-{found['round']}"
    section = (
        f"## Attempt {attempt}\n\nVerdict: PASS\nCommand: {found['command']}\n"
        f"Build: {stacked[:16]}\n"
        f"Exit: reused\nReused: {origin} attempt {found['attempt']}, build {found['commit'][:16]}\n"
        f"Tree: unchanged\n\nLast {factory.GATE_TAIL} lines of its output:\n\n"
        f"    build: reused from {origin}: since that green build, nothing changed that "
        "build_when or [review] sensitive names\n"
    )
    earlier = path.read_text(encoding="utf-8").partition("\n")[2] if path.is_file() else ""
    earlier = earlier.rstrip("\n") + "\n" if earlier.strip() else ""
    text = f"BUILD: PASS\n{earlier}\n{section}"
    try:
        factory._vouch(tree, folder, path, text)
    except OSError as e:
        return (f"couldn't vouch for {path.relative_to(folder).as_posix()}, so reused no build: "
                f"{e}")  # fmt: skip
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return None


# A round or patch gate's record, by its name in `build/`, and what a reused gate's `Reused:` line
# names (484 R3): `<round-N|patch-k> attempt <i>, tree <id16>`.
ROUND_GATE_RE = re.compile(r"^(round|patch)-(\d+)\.gate\.md$")


REUSED_GATE_RE = re.compile(r"^((?:round|patch)-\d+) attempt (\d+), tree ([0-9a-f]+)$")


def _round_sources(folder: Path) -> list[tuple[str, Path]]:
    """Change `folder`'s round and patch gate records, as `(round-N|patch-k, path)`, newest first:
    the patch rounds by `k` descending, then the build rounds by `N` descending (484 R2 d)."""
    found = []
    for path in (folder / "build").glob("*.gate.md"):
        if m := ROUND_GATE_RE.match(path.name):
            found.append(
                (m.group(1) == "patch", int(m.group(2)), f"{m.group(1)}-{m.group(2)}", path)
            )
    found.sort(reverse=True)
    return [(name, path) for _, _, name, path in found]


def reusable_gate(state: dict, name: str) -> dict | None:
    """The round attempt a landing gate on change `name`, at its stacked commit `S`, may stand on
    (484 R2), or None, which gates as before. The one place this is decided. None unless:
    no live change calls for `[commands] build` (`build_due()`); `name` resolved no conflict while
    stacking (no `runs/land-resolved`, no `conflict` or `replayed` in its entry); and the newest
    attempt, of its vouched round and patch gate records (`_round_sources()`, attempts newest
    first), whose `Worktree:` tree git still holds and differs from `S`'s only in the register
    and the change's own folder, is a PASS (whose tree the check left as it found it) by the base
    branch's current `check` (scope `full`) or `round_check` or `round_remote` (scope `round`,
    567), that ran with no
    untracked path outside the change folders (`Untracked:`: a check reading git's index never
    saw it, 217 R2). An unvouched record
    is passed over, and an attempt with no `Worktree:` line never matches. The tree comparison
    lets only a change alone on the base match: in a stack, the changes under it differ.
    `{from, attempt, tree, scope, command, changed}`."""
    mine = state["changes"][name]
    stacked, where, base = mine.get("stacked"), mine.get("worktree"), state["base"]
    if not stacked or not where:
        return None
    tree = Path(where)
    folder = tree / factory.work_rel(tree) / name
    if mine.get("conflict") or mine.get("replayed") or (folder / "runs" / "land-resolved").exists():
        return None
    # The cheap tests first, git asked nothing for a change with no round gate on its tree (326).
    found = _matching_attempt(tree, folder, name, stacked)
    if found is None or found["verdict"] != "PASS" or found["exit"] == "reused":
        return None
    if found["untracked"]:
        return None  # a path the check's `git ls-files` never saw, committed since (217 R2)
    # 567 R11: a round attempt may have run the round check off this machine, `round_remote`.
    keys = ("check",) if found["scope"] == "full" else ("round_check", "round_remote")
    commands = {factory._base_command(tree, base, key) for key in keys} - {None}
    if found["command"] is None or found["command"] not in commands:
        return None
    for other in train_live(state):
        there = state["changes"][other].get("worktree")
        if not there or build_due(Path(there), base):
            return None
    return {k: found[k] for k in ("from", "attempt", "tree", "scope", "command", "changed")}


def _matching_attempt(tree: Path, folder: Path, name: str, stacked: str) -> dict | None:
    """The newest attempt of change `name`'s vouched round and patch gate records whose
    `Worktree:` tree git still holds and differs from commit `stacked` only in the register and the
    change's own folder, with its `from` and `attempt` and its tree as `tree`; None with none.
    The newest on the tree that lands decides: an older PASS never overrules it (484 R2 d)."""
    register, own = factory.INBOX.as_posix(), f"{factory.work_rel(tree)}/{name}/"
    for origin, path in _round_sources(folder):
        attempts = (factory.read_gate_file(path) or {"attempts": []})["attempts"]
        if not any(a["worktree"] for a in attempts) or not factory.vouched(tree, folder, path):
            continue
        for i in range(len(attempts), 0, -1):
            attempt = attempts[i - 1]
            if not attempt["worktree"]:
                continue
            paths = factory._git_z(tree, "diff-tree", "-r", "--name-only", "-z", "--no-renames",
                                   attempt["worktree"], stacked)  # fmt: skip
            if paths is None or any(p != register and not p.startswith(own) for p in paths):
                continue
            return {**attempt, "from": origin, "attempt": i, "tree": attempt["worktree"]}
    return None


def land_rest_for(tree: Path, base: str, found: dict | None) -> tuple[str, dict] | None:
    """What a landing gate on the change in `tree` runs in `check`'s place when `found`, its
    `reusable_gate()`, is a round-scope attempt (484 R4): the base branch's `[commands] land_rest`
    and the `ROUND_ENV` it is told, the landing's own changed paths and fork
    (`_changed_with_fork()`), only when those paths' digest is the attempt's `Changed:`, so it is
    told what the round check was. None otherwise, which runs `check`."""
    if not found or found["scope"] != "round" or not found.get("changed"):
        return None
    command = factory._base_command(tree, base, "land_rest")
    if command is None:
        return None
    fork, paths = factory._changed_with_fork(tree, base)
    joined = "\n".join(paths)
    if fork is None or factory.changed_digest(joined) != found["changed"]:
        return None
    return command, dict(zip(factory.ROUND_ENV, (joined, fork), strict=True))


def covers(gate: dict, pr_gated: bool = False) -> bool:
    """Whether a train's gate entry is a PASS that covers what it gated (564 R9): any PASS but a
    bisect's, which only settles the bisect, never a tip or a landing, and but a `pr_rest` one
    unless the pull requests' named checks are the gate now, `pr_gated` (`landing.pr_gated()`,
    708 R5): a base that stopped naming them gates the tip again with `check`. The one rule every
    reader that takes a train's PASS as a change's gate asks."""
    scope = gate.get("scope")
    return gate["verdict"] == "PASS" and scope != "bisect" and (scope != "pr_rest" or pr_gated)


def _red_on(state: dict, name: str) -> dict | None:
    """The newest gate entry on change `name`'s stacked commit that isn't a bisect, when it is a
    FAIL; else None."""
    stacked = state["changes"][name].get("stacked")
    mine = [
        g
        for g in state["gates"]
        if g["change"] == name and g["commit"] == stacked and g.get("scope") != "bisect"
    ]
    return mine[-1] if stacked and mine and mine[-1]["verdict"] != "PASS" else None


def _gating(state: dict) -> list[str]:
    """The live changes the gate reads: every one, but the changes the marshal added on top of a
    red tip (604), never yet gated, wait above it, out of the gate's reading, until that red is
    settled (a patch or an ejection re-stacks what is below them); the tip is then gated with
    them."""
    live = train_live(state)
    cut = len(live)
    while (
        cut > 1
        and state["changes"][live[cut - 1]].get("joined")
        and not any(g["change"] == live[cut - 1] for g in state["gates"])
    ):
        cut -= 1
    return live[:cut] if cut < len(live) and _red_on(state, live[cut - 1]) else live


def _tip_red(state: dict) -> dict | None:
    """The train tip's red (564 R7), the tip as the gate reads it (`_gating()`): the newest gate
    entry on the tip change's stacked commit that isn't a bisect, when it is a FAIL; else None."""
    live = _gating(state)
    return _red_on(state, live[-1]) if live else None


def _red_said(red: dict) -> str:
    """A red gate entry as a bisect attempt's `Bisects:` line names it, from the change folders."""
    return f"{red['file']} attempt {red['attempt']}"


def bisect_for(tree: Path, state: dict, name: str) -> tuple[str, dict, str] | None:
    """What a landing gate on change `name`, in `tree`, runs in `check`'s place at a bisected
    prefix (564 R3), once the reuse rules settled nothing there: the base branch's
    `[commands] bisect_check`, the `BISECT_ENV` it is told (the absolute path of the tip's red
    record, from the tip change's worktree, and the red attempt's number), and the `Bisects:` line
    its attempt records. Only while `name` is live and not the train's last change, the tip has a
    red (`_tip_red()`), and its record is still there; None otherwise, which runs `check`, or,
    where the pull requests' named checks are the gate (`landing.pr_gated()`, 708 R4), `pr_rest`."""
    if factory.landing.pr_gated(tree, state):
        return None
    live = _gating(state)
    if name not in live or name == live[-1]:
        return None
    red = _tip_red(state)
    where = state["changes"][live[-1]].get("worktree")
    if red is None or not where:
        return None
    tip = Path(where)
    record = (tip / factory.work_rel(tip) / red["file"]).absolute()
    if not record.is_file():
        return None
    command = factory._base_command(tree, state["base"], "bisect_check")
    if command is None:
        return None
    told = (str(record), str(red["attempt"]))
    return command, dict(zip(factory.BISECT_ENV, told, strict=True)), _red_said(red)


def leak_lines(root: Path, folder: Path) -> list[str]:
    """Every line `leak_scan()` refuses, the change folders' first. A landing gate is red while
    one is left, a reused or `land_rest` one too: either may never run the scan `check` does, and
    a remote one runs where the main checkout's terms aren't (594)."""
    in_folders, pushed = leak_scan(root, folder)
    return in_folders + pushed


def leak_scan(root: Path, folder: Path) -> tuple[list[str], list[str]]:
    """The lines the repo's leak scan refuses at a landing gate in checkout `root`, apart, the
    text never quoted (484 D6): in change `folder`'s folder and, in a train, in each live
    change's stacked under it, read from its own worktree, each `<change>/<path>:<line>`
    (`factory.forbidden_lines()`: a home path, a change cited by its bare number, a term of the
    main checkout's `.sdlc/terms.local`, or, in a record of what a command printed, a credential
    or a match of `[evidence] redact`, 839), which close pushes; and in the files the landing pushes
    outside them (`pushed_leaks()`)."""
    folders = [folder]
    if named := train_names(root, folder):
        state, live = named[0], train_live(named[0])
        folders = []
        for name in live[: live.index(folder.name) + 1]:
            where = state["changes"][name].get("worktree")
            tree = Path(where) if where and name != folder.name else None
            folders.append(tree / factory.work_rel(tree) / name if tree else folder.parent / name)
    in_folders = [f"{f.name}/{line}" for f in folders for line in factory.forbidden_lines(f, root)]
    return in_folders, pushed_leaks(root)


# `pushed_leaks()`'s hit when git can't list what the landing pushes: refused, never read as clean.
UNLISTED = "(git couldn't list the files the landing pushes, so none could be read)"


def pushed_leaks(root: Path) -> list[str]:
    """Each line a term of the main checkout's `.sdlc/terms.local` (`factory._main_terms()`)
    matches in a tracked file checkout `root` adds or changes against its merge base with the
    base branch, outside every change folder, as `<path>:<line>`, the text never quoted (594):
    at a train's tip, every change under it too, since each is stacked below. Only the terms: the
    shapes a remote runner reads already, in the repo's own scan. Never an untracked file, and
    nothing read when the main checkout names no term. Each file is read as `HEAD` commits it,
    the text git pushes (a symlink's target as git stores it, never what it points at), and as
    the working tree holds it, so reading the commit only adds hits (610). A text that is gone,
    or isn't UTF-8, is skipped, as `factory.forbidden_lines()` skips one. When git can't list the
    files, `UNLISTED` alone, a hit: the scan never fails open."""
    base, terms = factory._base(root), factory._main_terms(root)
    if not base or not terms:
        return []
    fork = factory._git(root, "merge-base", base, "HEAD")
    listing = ("diff", "--name-only", "-z", "--no-renames", "--diff-filter=d", fork)
    listed = factory._git_z(root, *listing) if fork else None
    committed = factory._git_z(root, *listing, "HEAD") if fork else None
    if listed is None or committed is None:
        return [UNLISTED]
    folders = Path(factory.work_rel(root)).parts
    paths = {
        p for p in [*listed, *committed]
        if not (Path(p).parts[: len(folders)] == folders and len(Path(p).parts) > len(folders) + 1)
    }  # fmt: skip
    pattern = re.compile("|".join(terms), re.IGNORECASE)
    found = []
    for rel in sorted(paths):
        hits: set[int] = set()
        for text in _pushed_texts(root, rel):
            hits |= {n for n, line in enumerate(text.splitlines(), 1) if pattern.search(line)}
        found += [f"{rel}:{n}" for n in sorted(hits)]
    return found


def _pushed_texts(root: Path, rel: str) -> list[str]:
    """Path `rel`'s text in checkout `root` as `HEAD` commits it and as the working tree holds
    it, each that is there and UTF-8 (610)."""
    texts = []
    with suppress(UnicodeDecodeError):
        code, out = factory._git_call(root, ("cat-file", "blob", f"HEAD:{rel}"), "text")
        if code == 0:
            texts.append(out)
    with suppress(OSError, UnicodeDecodeError):
        texts.append((root / rel).read_text(encoding="utf-8"))
    return texts


def _reuse_gate(tree: Path, name: str, stacked: str, found: dict) -> str | None:
    """Append a reused PASS to change `name`'s landing gate record, on its stacked commit, naming
    the round attempt it stands on (484 R3), vouched before it is written, as `_reuse_build()`
    writes one; `Exit: reused` and no `Seconds:`, since nothing ran. Why it couldn't, or None."""
    folder = tree / factory.work_rel(tree) / name
    path = factory.land_gate_path(folder, factory.land_round(folder) or 1)
    attempt = len((factory.read_gate_file(path) or {"attempts": []})["attempts"]) + 1
    section = (
        f"## Attempt {attempt}\n\nVerdict: PASS\nCommand: {found['command']}\n"
        f"Reused: {found['from']} attempt {found['attempt']}, tree {found['tree'][:16]}\n"
        f"Build: {stacked[:16]}\nExit: reused\nTree: unchanged\n\n"
        f"Last {factory.GATE_TAIL} lines of its output:\n\n"
        f"    gate: reused from {found['from']}: the tree that lands is the tree it passed, but "
        "for the register and the change's own folder\n"
    )
    earlier = path.read_text(encoding="utf-8").partition("\n")[2] if path.is_file() else ""
    earlier = earlier.rstrip("\n") + "\n" if earlier.strip() else ""
    text = f"GATE: PASS\n{earlier}\n{section}"
    try:
        factory._vouch(tree, folder, path, text)
    except OSError as e:
        return (f"couldn't vouch for {path.relative_to(folder).as_posix()}, so reused no gate: "
                f"{e}")  # fmt: skip
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return None


def _forged_reason(forged: list[str]) -> str:
    """The train's stop for records the script didn't write (199)."""
    return (f"{', '.join(forged)} isn't a record the script wrote: remove it, run its gate "
            "again, then rerun /sdlc-factory:land")  # fmt: skip


def _read_builds(main: Path, state: dict, trees: dict[str, Path]) -> list[str]:
    """Every attempt in the live changes' current build files that ran on a stacked commit of the
    train, recorded once each in the state (`builds`), oldest first, as `_read_gates()` does; and
    each file the script didn't write (`factory.vouched()`), as `<change>/<record>`, copied from
    never."""
    builds = state.setdefault("builds", [])
    seen = {(b["change"], b["commit"], b["attempt"]) for b in builds}
    forged = []
    for name in train_live(state):
        tree = trees[name]
        folder = tree / factory.work_rel(tree) / name
        path = factory.land_build_path(folder, factory.land_round(folder) or 1)
        if path.is_file() and not factory.vouched(tree, folder, path):
            forged.append(f"{name}/{path.relative_to(folder).as_posix()}")
            continue
        stacked = state["changes"][name].get("stacked") or ""
        for i, attempt in enumerate((factory.read_gate_file(path) or {"attempts": []})["attempts"],
                                    1):  # fmt: skip
            if not attempt["build"] or not stacked.startswith(attempt["build"]):
                continue
            if (name, stacked, i) in seen:
                continue
            seen.add((name, stacked, i))
            builds.append({
                "change": name, "commit": stacked, "attempt": i, "verdict": attempt["verdict"],
                "exit": attempt["exit"], "file": f"{name}/{path.relative_to(folder).as_posix()}",
            })  # fmt: skip
    return forged


def _read_gates(main: Path, state: dict, trees: dict[str, Path]) -> list[str]:
    """Every attempt in the live changes' current gate files that gated a stacked commit of the
    train, recorded once each in the state (`gates`), oldest first; and each file the script
    didn't write (`factory.vouched()`), as `<change>/<record>`, copied from never."""
    seen = {(g["change"], g["commit"], g["attempt"]) for g in state["gates"]}
    forged = []
    for name in train_live(state):
        tree = trees[name]
        folder = tree / factory.work_rel(tree) / name
        path = factory.land_gate_path(folder, factory.land_round(folder) or 1)
        if path.is_file() and not factory.vouched(tree, folder, path):
            forged.append(f"{name}/{path.relative_to(folder).as_posix()}")
            continue
        record = factory.read_gate_file(path)
        if record is None:
            continue
        stacked = state["changes"][name].get("stacked") or ""
        for i, attempt in enumerate(record["attempts"], 1):
            if not attempt["build"] or not stacked.startswith(attempt["build"]):
                continue
            if (name, stacked, i) in seen:
                continue
            seen.add((name, stacked, i))
            state["gates"].append({
                "change": name, "commit": stacked, "attempt": i, "verdict": attempt["verdict"],
                "exit": attempt["exit"], "prefix": train_live(state).index(name) + 1,
                "file": f"{name}/{path.relative_to(folder).as_posix()}",
                "scope": attempt["scope"], "command": attempt["command"],
                "reused": attempt["reused"], "bisects": attempt.get("bisects"),
            })  # fmt: skip
            if said := _gate_reused(state["gates"][-1]):
                state["gate_reused"] = said  # said once, in the reading that first reads it
    return forged


def _gate_reused(gate: dict) -> dict | None:
    """What a train's gate entry says of a reuse (484 R6): for a PASS that stands on a round
    attempt (its `Reused:` line), `{change, from, attempt, tree, ran}`, `ran` the `land_rest`
    command it ran or None for a reused PASS that ran nothing; else None."""
    m = REUSED_GATE_RE.match(gate.get("reused") or "")
    if gate["verdict"] != "PASS" or not m:
        return None
    ran = gate.get("command") if gate.get("scope") == "land_rest" else None
    return {"change": gate["change"], "from": m.group(1), "attempt": int(m.group(2)),
            "tree": m.group(3), "ran": ran}  # fmt: skip


# The fix a put-back took off the change's branch, by the id of the person's ticked `(person,
# fix)` line (`R<n>`), in its folder: the next landing shows it and makes it again (400 R2–R5).
LAND_FIX_CARRIED = "runs/land-fix-carried"


# A train state written before 456 holding a fix the landing no longer makes (R21): the reading
# stops on it, and `--stop` or `--eject` carries it (`_carry_fix()`) for a patch round to build.
UNMADE_FIX = (
    "{name} holds the fix {ask} the landing no longer makes: train --stop, then "
    "/sdlc-factory:build {id}"
)


def _carry_fix(tree: Path, folder: Path, fix: dict | None) -> str | None:
    """`LAND_FIX_CARRIED` written in change `folder` for the train's stored `fix`, as a put-back
    takes it off the branch (400 R2), its ledger line first (`factory._vouch()`): the caller
    amends it in with the rest of the records. A file it can't vouch for is never written, and
    comes back as a problem for the caller's output, never a refusal; None once written, or with
    no fix."""
    if not fix or not fix.get("ask"):
        return None
    path = folder / LAND_FIX_CARRIED
    text = f"{fix['ask']}\n"
    try:
        factory._vouch(tree, folder, path, text)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    except OSError as e:
        return f"couldn't carry the fix {fix['ask']} in {LAND_FIX_CARRIED}: {e.strerror or e}"
    return None


def _record_ejection(folder: Path, cause: str, train: str | None) -> str | None:
    """One row appended to the change's `runs/ejections.jsonl` (`run_records.EJECTIONS`) as a train
    puts it back: when, its landing round, why (`gate`, `review`, `refusal`, `stop`, `patch` or
    `marshal`),
    and which train, by its `began` (180 R4), the new key last. The retrospective reads it to count
    the landing's runs before it as `ejected` (174 R4), and its ejections and stops as overrides
    (180 R6); the caller amends it into the change's commit with the rest of the landing's record.
    Recording never blocks the ejection: a row that can't be written comes back as a problem for
    the caller's output (180 R5), and None once it is written."""
    path = folder / factory.run_records.EJECTIONS
    row = {"at": factory._utc_now(), "land": factory.land_round(folder), "cause": cause,
           "train": train}  # fmt: skip
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(row) + "\n")
    except OSError as e:
        ejections = factory.run_records.EJECTIONS.as_posix()
        return f"couldn't record the {cause} in {ejections}: {e.strerror or e}"
    return None


def _train_eject(main: Path, state: dict, ident: str) -> int:
    name = next((n for n in state["order"] if factory.names_change(n, ident)), None)
    if name is not None and factory.run_records.member_state(state, name) == "proposed":
        # Its pull request is open, its commit on the remote: nothing here puts that back (555 R15).
        num, pr = name.split("-")[0], state["changes"][name]["proposed"]
        why = (f"{name} is proposed as #{pr.get('number', '?')}, which no ejection can take "
               f"back: train --stop leaves it as it is, and /sdlc:close {num} finishes it once "
               "GitHub merges it")  # fmt: skip
        return factory.emit({"refusals": [why]}, 1)
    if name is not None and (open_pr := state["changes"][name].get("reproposes")):
        # Back in line on a red check, its pull request still open (708 R10).
        num = name.split("-")[0]
        why = (f"{name}'s pull request {open_pr.get('url') or '#' + str(open_pr.get('number'))} "
               f"is open, which no ejection can take back: train --stop leaves it as it is, and "
               f"/sdlc:close {num} finishes it once it passes")  # fmt: skip
        return factory.emit({"refusals": [why]}, 1)
    if name is not None and name in train_live(state) and state["changes"][name].get("direct"):
        # Handed to a direct close (686 R13): its `Close` may be on the remote already.
        num = name.split("-")[0]
        why = (f"{name} was handed to a direct close, which no ejection can take back: train "
               f"--stop leaves it as it is, and /sdlc:close {num} settles it")  # fmt: skip
        return factory.emit({"refusals": [why]}, 1)
    if name is None or name not in train_live(state):
        return factory.emit({"refusals": [f"{ident} isn't a live change of the train"]}, 1)
    mine = state["changes"][name]
    tree = Path(mine["worktree"])
    folder = tree / factory.work_rel(tree) / name
    reason = mine.get("fault") or mine.get("failed")
    due = None if reason else _accept_fault(tree, folder, mine)
    reason = reason or due
    if not reason:
        return factory.emit(
            {"refusals": [f"the train names no fault in {name}: run train first"]}, 1
        )
    # A fault from a state written before the cause was kept reads as a refusal, which pauses.
    cause = (mine.get("fault_cause") if mine.get("fault") else None) or "refusal"
    out = {"change": name, "state": "ejected", "reason": reason, "cause": cause, "undo": None,
           "edits": None, "problems": []}  # fmt: skip
    undo, why, edits = _put_back(
        tree, folder, mine, "eject", state.get("began"), lambda: write_train(main, state)
    )
    if why:
        return factory.emit(
            {**out, "state": "refused", "refusals": [f"couldn't put {name} back: {why}"]}, 1
        )
    if problem := _carry_fix(tree, folder, _fix_of(state, name)):
        out["problems"].append(problem)
    if mine.get("pre"):
        if cause != "gate":
            # A resolution a review or a refusal stopped on is never replayed (289 R5).
            (folder / LAND_RESOLUTION).unlink(missing_ok=True)
        factory._record_land(tree, folder, "eject", [f"ejected from the train: {reason}"])
        if problem := _record_ejection(folder, cause, state.get("began")):
            out["problems"].append(problem)
        factory.landing._write_train_record(tree, folder, state, name)
        if problem := _amend_left(tree, folder, edits):
            out["problems"].append(problem)
    elif due:
        num = name.split("-")[0]
        way = (f"fix what they say, then /sdlc-factory:land {num}, which runs them again after "
               "its yes")  # fmt: skip
        out["problems"] += _record_left_out(state, {name: reason}, {name: way})
    if moved_undo := _moved_undo(tree, name, mine):
        out["moved_undo"] = moved_undo
    first = train_live(state)[0] == name
    mine.update(ejected=reason, stacked=None, stacking=None, fault=None, fault_cause=None,
                failed=None, failed_print=None, failed_in_rebase=None, retried=None,
                conflict=None, replayed=None)  # fmt: skip
    state["ejections"].append({"change": name, "reason": reason, "cause": cause, "first": first})
    write_train(main, state)
    out.update(undo=undo, edits=edits, head=(factory._git(tree, "rev-parse", "HEAD") or "")[:12])
    return factory.emit(out)


def _accept_fault(tree: Path, folder: Path, mine: dict) -> str | None:
    """Change `folder`'s fault when its acceptance checks are still due before its commit
    (`landing.accept_due()`, with the checks `--begin` recorded, the rule its `accept` and the
    commit step's `before` follow, 632 R5), worded from its newest attempt on its build
    (`landing._accept_last()`); None when they aren't due (635 R5)."""
    if not factory.landing.accept_due(tree, folder, mine.get("checks") or []):
        return None
    last = factory.landing._accept_last(tree, folder)
    said = "haven't passed" if last is None else "timed out" if last.get("timed_out") else "failed"
    return f"its acceptance checks {said} on its tree as it stands"


def _moved_undo(tree: Path, name: str, mine: dict) -> str | None:
    """The undo of `train --begin`'s move of change `mine` (422), offered once it is put back
    only while the put-back didn't undo the move and the work is still uncommitted: once a
    landing commit holds it, a reset to before the move would take the work off the branch."""
    moved = mine.get("moved") or {}
    if not moved.get("undo") or moved.get("state") == "refused":
        return None
    if _back_to(mine) == moved.get("from") or _landing_commit(tree, name) is not None:
        return None
    return moved["undo"]


def _amend_left(tree: Path, folder: Path, edits: dict | None) -> str | None:
    """An eject's or a stop's amend of its own records after the put-back (634 R1), leaving the
    edits the put-back carried (`edits`, R8) where they are (R9): what git said, or None."""
    return factory.landing._amend_record(tree, folder, leave=(edits or {}).get("paths") or [])


def _train_stop(main: Path, state: dict) -> int:
    reason = state.get("stop_reason") or "the train was stopped"
    put_back, problems = [], []
    # A change handed to a direct close is left as it is, out of the train, for close's own record
    # to settle (686 R13).
    handed = [n for n in train_live(state) if state["changes"][n].get("direct")]
    # A change back in line on a red check is left as a proposed one is (708 R10).
    reopened = [n for n in train_live(state) if state["changes"][n].get("reproposes")]
    for name in [n for n in train_live(state) if n not in handed and n not in reopened]:
        mine = state["changes"][name]
        tree = Path(mine["worktree"] or "")
        if not tree.is_dir():
            problems.append(f"{name}'s worktree is gone")
            continue
        folder = tree / factory.work_rel(tree) / name
        undo, why, edits = _put_back(
            tree, folder, mine, "stop", state.get("began"), lambda: write_train(main, state)
        )
        if why:
            problems.append(f"couldn't put {name} back: {why}")
            continue
        if problem := _carry_fix(tree, folder, _fix_of(state, name)):
            problems.append(f"{name}: {problem}")
        if mine.get("pre"):
            factory._record_land(tree, folder, "stop", [f"the train stopped: {reason}"])
            if problem := _record_ejection(folder, "stop", state.get("began")):
                problems.append(f"{name}: {problem}")
            if problem := _amend_left(tree, folder, edits):
                problems.append(f"{name}: {problem}")
        entry = {"change": name, "undo": undo, "edits": edits,
                 "head": (factory._git(tree, "rev-parse", "HEAD") or "")[:12]}  # fmt: skip
        if moved_undo := _moved_undo(tree, name, mine):
            entry["moved_undo"] = moved_undo
        put_back.append(entry)
    # A proposed change is left as it is, out of the train: its branch on the remote, close's
    # record and its worktree untouched, its pull request finished by close by hand (555 R15).
    left = [
        {"change": n, "number": state["changes"][n]["proposed"].get("number"),
         "way_on": f"/sdlc:close {n.split('-')[0]}"}
        for n in state["order"] if factory.run_records.member_state(state, n) == "proposed"
    ] + [
        {"change": n, "number": state["changes"][n]["reproposes"].get("number"),
         "way_on": f"/sdlc:close {n.split('-')[0]}"}
        for n in reopened
    ]  # fmt: skip
    # A landed change whose close is unfinished is left as it is, for close to finish (792 R6).
    unfinished = _unfinished(main, state, _change_checkouts(main))
    write_train(main, None)
    out = {"state": "stopped", "reason": reason, "put_back": put_back, "left_proposed": left,
           "problems": problems}  # fmt: skip
    if handed:
        out["left_direct"] = [{"change": n, "way_on": f"/sdlc:close {n.split('-')[0]}"}
                              for n in handed]  # fmt: skip
    if unfinished:
        out["left_unfinished"] = [
            {"change": n, "way_on": factory.landing.close_back(state["base"], n)} if gone
            else {"change": n, "way_on": f"/sdlc:close {n.split('-')[0]}"}
            for n, gone in unfinished
        ]  # fmt: skip
    return factory.emit(out)


# ---------------------------------------------------------------- the marshal (596)
#
# A read-only agent that rules on the steps a fixed rule can't see across changes: the train's
# order before anything is stacked (`plan`), another patch round on a change (`round`), a failure
# whose pair (the change whose train round was amended last, the change it hit) repeats (`loop`),
# a second resolution of a change's conflicts (`resolution`), and the change a red tip is at fault
# for, before any bisect (`fault`). Only while two or more changes are live, and only in a state
# `train --begin` wrote since (`marshal_on()`, R19). Each call is named once as the step
# `marshal`, run by `agent <NNN> --task marshal` in that change's worktree, and its reply read at
# the next reading (`_settle_call()`): checked (`marshal_check()`), recorded beside it
# (`run_records.MARSHAL_CHECKED`), then acted on or fallen back from. A reply the ledger doesn't
# vouch for stops the train. The script takes every step.


# Why the train calls the marshal (R6, R8, R24), and the answers each call takes (R11).
MARSHAL_WHYS = ("plan", "round", "loop", "resolution", "fault")
MARSHAL_ANSWERS = {
    "plan": ("ORDER", "CONTINUE"),
    "fault": ("FAULT", "CONTINUE"),
}
RULING_ANSWERS = ("CONTINUE", "PUT BACK", "STOP", "ORDER")
# The most changes one `FAULT` may lay a red tip on (614 R1): two, whose rounds run at once.
PAIRED_FAULTS = 2


def marshal_on(state: dict) -> bool:
    """Whether the train calls the marshal: a state `train --begin` wrote since 596 (R19)."""
    return isinstance(state.get("marshal"), dict)


def _marshal_calls(state: dict) -> list[dict]:
    return state["marshal"].setdefault("calls", [])


def _call_for(state: dict, failure: str | None) -> dict | None:
    """The call made for `failure`, a failure gets one at most (R8)."""
    if not failure or not marshal_on(state):
        return None
    return next((c for c in _marshal_calls(state) if c.get("failure") == failure), None)


def _next_call(folder: Path, state: dict) -> int:
    """The next free call number in change `folder` (R3): past every reply and checked record
    there, and every call the train made on it."""
    found = [
        int(m.group(1)) for p in (folder / "runs").glob("marshal-*.md")
        if (m := re.fullmatch(r"marshal-(\d+)(?:\.checked)?\.md", p.name))
    ]  # fmt: skip
    found += [c["k"] for c in _marshal_calls(state) if c["change"] == folder.name]
    return max(found, default=0) + 1


def _record_failure(state: dict, key: str, cause: str, hit: str) -> dict | None:
    """R9's row for a failure, recorded once by its `key` (the gate file and attempt, or the change
    and its landing round): its `cause` (`gate`, `review` or `conflict`), the change it `hit`, and
    the change whose train patch round was amended most recently before it (`after`, None before
    any). None in a state from before the marshal."""
    if not marshal_on(state):
        return None
    rows = state.setdefault("failures", [])
    if found := next((r for r in rows if r["key"] == key), None):
        return found
    rows.append({"key": key, "cause": cause, "hit": hit, "after": state.get("last_patch")})
    return rows[-1]


def _loops(state: dict, row: dict | None) -> bool:
    """Whether failure `row`'s pair (`after`, `hit`), two different changes, was recorded before
    it in this train (R8 (b))."""
    if not row or not row["after"] or row["after"] == row["hit"]:
        return False
    rows = state.get("failures") or []
    before = rows[: rows.index(row)] if row in rows else rows
    return any((r["after"], r["hit"]) == (row["after"], row["hit"]) for r in before)


def _marshal_due(state: dict, failure: str | None) -> bool:
    """Whether a call may be made for `failure`: the marshal is on, two or more changes are live
    (R5), and no call was made for it yet."""
    return marshal_on(state) and len(train_live(state)) >= 2 and _call_for(state, failure) is None


def _ask_marshal(state: dict, trees: dict[str, Path], why: str, name: str,
                 failure: str | None, red: dict | None = None) -> dict:  # fmt: skip
    """A new call on change `name`, unanswered, its reply's number the next free in its folder."""
    tree = trees[name]
    k = _next_call(tree / factory.work_rel(tree) / name, state)
    call = {"k": k, "why": why, "change": name, "failure": failure, "ruling": None,
            "outcome": None}  # fmt: skip
    if red:
        call["red"] = red
    _marshal_calls(state).append(call)
    return call


def _settled(call: dict | None, kind: str | None = None) -> bool:
    """Whether `call` was read and acted on, as `kind` when given."""
    return bool(call and call.get("outcome") == "acted" and (kind is None or call["kind"] == kind))


def marshal_check(main: Path, cfg: dict, state: dict, trees: dict[str, Path], call: dict,
                  ruling: dict) -> str | None:  # fmt: skip
    """Why a `ruling` read from `call`'s reply is never acted on (R7, R11, R24), or None: an answer
    the call doesn't take (the plan `ORDER` or `CONTINUE`, a red tip `FAULT` or `CONTINUE`, any
    other call any but `FAULT`), a `PUT BACK` or `FAULT` naming no live change, a `FAULT` naming
    more than `PAIRED_FAULTS` changes or one twice (614 R1), a `PUT BACK`, `STOP` or `FAULT` with
    no `WHY:`, an `ORDER` that fails `order_refusal()`, a `FAULT` whose evidence `_fault_proof()`
    refuses. A `FAULT` it passes holds what that proved, `proofs` (614 R2), for `_act()`."""
    kind, why = ruling["kind"], call["why"]
    allowed = MARSHAL_ANSWERS.get(why, RULING_ANSWERS)
    if kind not in allowed:
        return f"{kind} isn't an answer at a {why} call, which takes {' or '.join(allowed)}"
    live = train_live(state)
    named: list[str] = []
    if kind == "FAULT" and len(ruling["changes"]) > PAIRED_FAULTS:
        return (f"FAULT names {len(ruling['changes'])} changes, past the {PAIRED_FAULTS} one "
                "ruling may lay a red on")  # fmt: skip
    if kind in ("PUT BACK", "FAULT"):
        for ident in ruling["changes"]:
            found = next((n for n in live if factory.names_change(n, ident)), None)
            if found is None:
                return f"{kind} names {ident}, which isn't a live change of the train"
            if found in named:
                return f"{kind} names {found} twice"
            named.append(found)
    if kind in ("PUT BACK", "STOP", "FAULT") and not ruling["why"]:
        return f"{kind} gives no WHY:"
    if kind == "ORDER":
        return order_refusal(cfg, state, ruling["changes"])
    if kind == "FAULT":
        proofs, refused = _fault_proof(state, trees, call, named, ruling["evidence"])
        ruling["proofs"] = proofs
        return refused
    return None


def _order_names(state: dict, idents: list[str]) -> tuple[list[str], str | None]:
    """Each of `idents` as the change of the batch it names, in order, or why one names none."""
    names = []
    for ident in idents:
        found = next((n for n in state["order"] if factory.names_change(n, ident)), None)
        if found is None:
            return [], f"ORDER names {ident}, which isn't a change the yes covered"
        names.append(found)
    return names, None


def order_refusal(cfg: dict, state: dict, idents: list[str]) -> str | None:
    """Why an `ORDER` is refused (R7), or None: it must name exactly the live changes, each once;
    each after every live change its `depends_on:` names; no more than `[land] batch`; and no live
    change may have a train patch round running, or done but not yet amended in."""
    names, why = _order_names(state, idents)
    if why:
        return why
    live = train_live(state)
    if twice := sorted({n for n in names if names.count(n) > 1}):
        return f"ORDER names {', '.join(twice)} twice"
    if out := [n for n in names if n not in live]:
        return f"ORDER names {', '.join(out)}, which isn't live"
    if left := [n for n in live if n not in names]:
        return f"ORDER leaves out {', '.join(left)}, which is live"
    for i, name in enumerate(names):
        for dep in state["changes"][name].get("depends_on") or []:
            if later := next((n for n in names[i + 1 :] if factory.names_change(n, dep)), None):
                return f"ORDER puts {name} before {later}, which it depends on"
    limit = cfg["land"].get("batch", factory.DEFAULTS["land"]["batch"])
    if len(names) > limit:
        return f"ORDER holds {len(names)} changes, past [land] batch = {limit}"
    for name in live:
        tree = Path(state["changes"][name]["worktree"])
        folder = tree / factory.work_rel(tree) / name
        rounds = factory.patch_round.train_rounds(tree, folder, state.get("began"))
        now = factory.patch_state(tree, folder) if rounds else None
        if (
            now
            and now["round"] in rounds
            and (
                now["state"] == "running"
                or now["round"] in factory.patch_round.patch_unamended(tree, folder)
            )
        ):
            return f"{name}'s patch round {now['round']} is open: no order changes under it"
    return None


def _red_record(state: dict, trees: dict[str, Path], red: dict) -> Path | None:
    """The gate record a red names (`<change>/build/…`), in that change's checkout."""
    owner = red["file"].split("/", 1)[0]
    tree = trees.get(owner) or (
        Path(state["changes"][owner]["worktree"]) if owner in state["changes"] else None
    )
    return tree / factory.work_rel(tree) / red["file"] if tree else None


def _red_tail(state: dict, trees: dict[str, Path], red: dict) -> list[str]:
    """The output tail of the red attempt `red` names, from its record; none when it can't be
    read."""
    path = _red_record(state, trees, red)
    record = factory.read_gate_file(path) if path else None
    attempts = (record or {}).get("attempts") or []
    if not 0 < red["attempt"] <= len(attempts):
        return []
    return list(attempts[red["attempt"] - 1].get("tail") or [])


def _own_reds(trees: dict[str, Path], name: str, red: dict) -> list[str]:
    """Every line of a red attempt in change `name`'s own vouched gate records, this train's or an
    earlier one's, but the red the call is about (R24)."""
    tree = trees[name]
    folder = tree / factory.work_rel(tree) / name
    lines = []
    for path in sorted((folder / "build").glob("*.gate.md")):
        if not factory.vouched(tree, folder, path):
            continue
        record = factory.read_gate_file(path) or {"attempts": []}
        file = f"{name}/{path.relative_to(folder).as_posix()}"
        for i, attempt in enumerate(record["attempts"], 1):
            if attempt["verdict"] != "PASS" and (file, i) != (red["file"], red["attempt"]):
                lines += attempt.get("tail") or []
    return lines


def _own_from(state: dict, trees: dict[str, Path], name: str) -> str | None:
    """Where change `name`'s own work begins: the commit it stacked on, once stacked, so what is
    below it is never counted as its own; else its merge base with the base branch."""
    mine = state["changes"][name]
    if mine.get("stacked") and mine.get("on"):
        return mine["on"]
    return factory._git(trees[name], "merge-base", state["base"], "HEAD")


def _own_paths(state: dict, trees: dict[str, Path], name: str) -> set[str]:
    """The paths change `name` edits itself since `_own_from()`, its uncommitted and untracked
    work included, leaving out the change folders and the counter (`.sdlc/last-id`), which every
    locally numbered change edits and the stack settles itself."""
    tree, fork = trees[name], _own_from(state, trees, name)
    work = factory.work_rel(tree) + "/"
    tracked = (
        factory._git_z(tree, "diff", "--name-only", "-z", "--no-renames", fork) if fork else None
    )
    untracked = factory._git_z(tree, "ls-files", "-z", "--others", "--exclude-standard")
    return {
        p for p in (tracked or []) + (untracked or [])
        if p and not p.startswith(work) and p != factory.COUNTER
    }  # fmt: skip


def _names_path(line: str, paths: set[str]) -> bool:
    """Whether evidence `line` names one of `paths` as a whole path, not a part of a longer one."""
    return any(re.search(rf"(?<![\w./-]){re.escape(p)}(?![\w/-]|\.\w)", line) for p in paths if p)


# The fewest characters an `EVIDENCE:` line holds, stripped (D3): a line as short as `FAIL` or
# `Error` is in nearly every red output, and would lay any red on any change.
EVIDENCE_MIN = 12


def _whole_lines(lines: list[str]) -> set[str]:
    """`lines` stripped, each a line an `EVIDENCE:` line may be, whole (D3)."""
    return {line.strip() for line in lines}


def _fault_refusal(state: dict, trees: dict[str, Path], call: dict, name: str,
                   evidence: list[str]) -> str | None:  # fmt: skip
    """Why a `FAULT` on live change `name` is refused (R24), or None: it quotes no `EVIDENCE:`; a
    line, stripped, is shorter than `EVIDENCE_MIN` or isn't a whole line of the red attempt's
    output, stripped, never a part of one (D3); or a line is a whole line of no red attempt of
    `name`'s own vouched gate records and names no path `name` edits that no other live change
    edits."""
    if not evidence:
        return "FAULT quotes no EVIDENCE: line from the red output"
    red = call.get("red") or {}
    tail = _whole_lines(_red_tail(state, trees, red)) if red else set()
    edits = {n: _own_paths(state, trees, n) for n in train_live(state)}
    only = edits[name] - set().union(*(p for n, p in edits.items() if n != name))
    own = _whole_lines(_own_reds(trees, name, red)) if red else set()
    for said in evidence:
        line = said.strip()
        if len(line) < EVIDENCE_MIN:
            return (f"EVIDENCE {line!r} is shorter than {EVIDENCE_MIN} characters: quote a whole "
                    "line")  # fmt: skip
        if line not in tail:
            where = _red_said(red) if red else "?"
            return f"EVIDENCE {line!r} isn't a whole line of the red output of {where}"
        if line in own or _names_path(line, only):
            continue
        return (f"EVIDENCE {line!r} is in no red gate of {name}'s own and names no path only "
                f"{name} edits")  # fmt: skip
    return None


def _fault_proof(state: dict, trees: dict[str, Path], call: dict, names: list[str],
                 evidence: list[str]) -> tuple[dict[str, list[str]], str | None]:  # fmt: skip
    """What a `FAULT` on live changes `names` proves (614 R2), each proven change with the
    `EVIDENCE:` lines that prove it, in `names`' order, or why the ruling is refused. One change is
    `_fault_refusal()`'s, as 596 R24 checks it. Of two, each line must pass the same whole-line
    checks (`_whole_lines()`, `EVIDENCE_MIN`, R19), and proves the one change whose own vouched
    reds hold it whole (`_own_reds()`), or that alone edits a path it names (`_names_path()`); a
    line that would prove both proves neither, and a line that proves neither refuses the ruling.
    A change no line proves is left out, `unproven`, by `_act()`."""
    if len(names) == 1:
        why = _fault_refusal(state, trees, call, names[0], evidence)
        return ({} if why else {names[0]: list(evidence)}), why
    if not evidence:
        return {}, "FAULT quotes no EVIDENCE: line from the red output"
    red = call.get("red") or {}
    tail = _whole_lines(_red_tail(state, trees, red)) if red else set()
    edits = {n: _own_paths(state, trees, n) for n in train_live(state)}
    only = {n: edits[n] - set().union(*(p for o, p in edits.items() if o != n)) for n in names}
    own = {n: _whole_lines(_own_reds(trees, n, red)) if red else set() for n in names}
    proofs: dict[str, list[str]] = {}
    for said in evidence:
        line = said.strip()
        if len(line) < EVIDENCE_MIN:
            return {}, (f"EVIDENCE {line!r} is shorter than {EVIDENCE_MIN} characters: quote a "
                        "whole line")  # fmt: skip
        if line not in tail:
            where = _red_said(red) if red else "?"
            return {}, f"EVIDENCE {line!r} isn't a whole line of the red output of {where}"
        hits = [n for n in names if line in own[n] or _names_path(line, only[n])]
        if len(hits) == 2:
            return {}, (f"EVIDENCE {line!r} would prove both {names[0]} and {names[1]}, so it "
                        "proves neither: quote a line only one of them holds")  # fmt: skip
        if not hits:
            return {}, (f"EVIDENCE {line!r} is in no red gate of {names[0]}'s or {names[1]}'s "
                        "own and names no path only one of them edits")  # fmt: skip
        proofs.setdefault(hits[0], []).append(said)
    return {n: proofs[n] for n in names if n in proofs}, None


def _order_live(state: dict, names: list[str]) -> None:
    """The live part of the train's order replaced by `names`, every other change where it was."""
    slots = iter(names)
    live = set(train_live(state))
    state["order"] = [next(slots) if n in live else n for n in state["order"]]


# What a change the marshal puts back says, for its builder and the next landing (R15).
MARSHAL_PUT_BACK = (
    "put back by the marshal: {why}: /sdlc-factory:build {num}, then /sdlc-factory:land {num}"
)


def _act(state: dict, call: dict, ruling: dict) -> None:
    """A checked ruling acted on (R10, R24): `ORDER` re-orders the live changes (the same order is
    `CONTINUE`); `PUT BACK` lays the fault on its change, cause `marshal`, for the reading to eject;
    `STOP` halts the train for the person; `FAULT` names the change the red is laid on, `fault`,
    and with a pair (614 R2) both, `faults`, in the train's order, each one's proving lines in
    `proofs` and a change no line proved in `unproven`."""
    kind = ruling["kind"]
    call["kind"] = kind
    if kind == "ORDER":
        names, _ = _order_names(state, ruling["changes"])
        if names != train_live(state):
            _order_live(state, names)
        else:
            call["kind"] = "CONTINUE"
    elif kind == "PUT BACK":
        name = next(n for n in train_live(state) if factory.names_change(n, ruling["changes"][0]))
        why = MARSHAL_PUT_BACK.format(why=ruling["why"], num=name.split("-")[0])
        state["changes"][name].update(fault=why, fault_cause="marshal")
    elif kind == "STOP":
        state["marshal"]["halt"] = f"the marshal stopped the train: {ruling['why']}"
    elif kind == "FAULT":
        proofs = ruling.get("proofs") or {}
        named = [
            n for i in ruling["changes"] for n in train_live(state) if factory.names_change(n, i)
        ]
        call["faults"] = [n for n in train_live(state) if n in proofs]
        call["fault"] = call["faults"][0]
        call["proofs"] = {n: proofs[n] for n in call["faults"]}
        call["unproven"] = [n for n in named if n not in proofs]
        call["evidence"], call["reason"] = ruling["evidence"], ruling["why"]


def _settle_call(main: Path, cfg: dict, state: dict, trees: dict[str, Path], call: dict) -> dict:
    """Read the reply to `call`, named by the reading before (R10–R14): no reply, or none that
    reads, or a ruling `marshal_check()` refuses, falls back to the rule's step; a reply the ledger
    doesn't vouch for stops the train, naming it (R13); a checked one is acted on (`_act()`). The
    outcome is settled in the state and in the vouched checked record beside the reply. What this
    reading says of it, for its `marshal` field."""
    name, k = call["change"], call["k"]
    tree = trees.get(name)
    folder = tree / factory.work_rel(tree) / name if tree else None
    reply = folder / factory.run_records.marshal_path(k) if folder else None
    ruling, why, halt = None, None, None
    if reply is None or not reply.is_file():
        why = "no reply"
    elif not factory.vouched(tree, folder, reply):
        halt = f"{name}/{factory.run_records.marshal_path(k).as_posix()}"
        state["marshal"]["halt"] = _forged_reason([halt])
    elif (ruling := factory.run_records.read_ruling(reply.read_text(encoding="utf-8"))) is None:
        why = "its reply holds no RULING: line that reads"
    else:
        why = marshal_check(main, cfg, state, trees, call, ruling)
    if halt:
        outcome = f"stopped: {halt} isn't a record the script wrote"
    elif why:
        outcome = f"fell back: {why}"
    else:
        outcome = "acted"
        _act(state, call, ruling)
    call.update(ruling=ruling["said"] if ruling and not halt else None, outcome=outcome)
    if call["why"] == "plan":
        state["marshal"]["plan"] = "settled"
    # Its additions, once its ruling is acted on or fallen back from, never on a stop (604 R8).
    taken = ruling and not halt and ruling["kind"] != "STOP"
    call["adds"] = _take_adds(main, cfg, state, call, ruling["adds"]) if taken else []
    said = {"call": k, "why": call["why"], "change": name, "failure": call["failure"],
            "ruling": call["ruling"], "outcome": outcome, "adds": call["adds"]}  # fmt: skip
    if folder is not None and (problem := _write_checked(tree, folder, call, ruling)):
        said["problem"] = problem
    return said


def _write_checked(tree: Path, folder: Path, call: dict, ruling: dict | None) -> str | None:
    """`run_records.MARSHAL_CHECKED` for `call` (R14): the call (why, on what failure), the
    ruling as read and its outcome, an accepted `FAULT`'s with `bisect skipped` (R24) and each
    change it named that no line proved (`UNPROVEN:`, 614 R2), vouched before it is written; why
    not, or None."""
    skipped = ", bisect skipped" if _settled(call, "FAULT") else ""
    lines = [
        f"CALL: {call['k']} {call['why']} {call['change']}",
        f"FAILURE: {call['failure'] or 'none'}",
        f"RULING: {call['ruling'] or 'none'}",
        f"WHY: {(ruling or {}).get('why') or 'none'}",
        *(f"EVIDENCE: {e}" for e in (ruling or {}).get("evidence") or []),
        *(f"UNPROVEN: {n}" for n in call.get("unproven") or []),
        *(f"ADD: {a['change']}: {a['outcome']}" for a in call.get("adds") or []),
        f"OUTCOME: {call['outcome']}{skipped}",
    ]
    text = "\n".join(lines) + "\n"
    path = folder / factory.run_records.marshal_path(call["k"], checked=True)
    try:
        factory._vouch(tree, folder, path, text)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    except OSError as e:
        return f"couldn't write {path.relative_to(folder).as_posix()}: {e.strerror or e}"
    return None


def _paired_call(state: dict) -> dict | None:
    """The newest settled `FAULT` that laid a red on two changes (614 R2), or None."""
    calls = [c for c in _marshal_calls(state) if _settled(c, "FAULT")] if marshal_on(state) else []
    return next((c for c in reversed(calls) if len(c.get("faults") or []) == 2), None)


def paired_evidence(state: dict, lower: str) -> list[str]:
    """The `EVIDENCE:` lines that proved change `lower`'s fault, for the prompt of the round beside
    its own (614 R6): from the newest `FAULT` that laid the red on it and one above it."""
    call = _paired_call(state)
    return list((call or {}).get("proofs", {}).get(lower) or []) if call else []


def _pair_rerun(state: dict, trees: dict[str, Path], tip_red: dict, live: list[str]) -> str | None:
    """The upper change of the newest pair (`_paired_call()`) when the tip's red `tip_red` holds any
    `EVIDENCE:` line of that `FAULT`, whole and no shorter than `EVIDENCE_MIN` (R19), and the upper
    change's newest train round is its paired one, amended in (614 R9); else None. Once that
    round's rerun opens it is the newest, so the rerun happens once."""
    call = _paired_call(state)
    if call is None or state.get("by") not in TRAIN_PATCHERS:
        return None
    lower, upper = call["faults"]
    if upper not in live or upper not in trees:
        return None
    tail = _whole_lines(_red_tail(state, trees, tip_red))
    lines = {e.strip() for e in call.get("evidence") or [] if len(e.strip()) >= EVIDENCE_MIN}
    if not lines & tail:
        return None
    tree = trees[upper]
    folder = tree / factory.work_rel(tree) / upper
    rounds = factory.patch_round.train_rounds(tree, folder, state.get("began"))
    k = max(rounds, default=None)
    if k is None or rounds[k].get("paired_below") != lower:
        return None
    return upper if k in factory.patch_round.patch_amended(tree, folder) else None


def _fault_said(state: dict, trees: dict[str, Path], tip_red: dict) -> bool:
    """Whether the tip's red `tip_red` still holds a line already given as evidence for a fault
    accepted in this train (R24): it bisects, with no second `fault` call. A line counts only as a
    whole line of the output, stripped, and no shorter than `EVIDENCE_MIN` (D3)."""
    tail = _whole_lines(_red_tail(state, trees, tip_red))
    return any(
        len(line.strip()) >= EVIDENCE_MIN and line.strip() in tail
        for c in _marshal_calls(state) if _settled(c, "FAULT")
        for line in c.get("evidence") or []
    )  # fmt: skip


# ---------------------------------------------------------------- the marshal's additions
#
# An `ADD:` line beside a ruling names a change that became ready while the train ran (604): the
# script checks it (`addition_refusal()`) and adds it on top, where it lands `by=auto` (`_join()`),
# or proposes it for the next landing, or refuses it, each outcome recorded beside the call.


# Why a train takes no addition at all (604 R7).
NO_ADDITION_AUTOPILOT = "autopilot's train takes no addition"
NO_ADDITION_BEFORE = "a train begun before 604 takes no addition"


def _no_additions(state: dict) -> str | None:
    """Why the train takes no addition (R7): one autopilot began, or one begun before 604, whose
    state has no `ready_at_begin`; else None."""
    if state.get("by") == "autopilot":
        return NO_ADDITION_AUTOPILOT
    if not isinstance(state.get("ready_at_begin"), list):
        return NO_ADDITION_BEFORE
    return None


def _join_refusal(state: dict, ready: list[dict], lines: list[dict],
                  ident: str) -> tuple[dict | None, str | None]:  # fmt: skip
    """The ready change `ident` names, from `ready` (`parking.ready()`), when it may be checked
    for joining (R2), or why not, the first that fails: it is in the train already, in any state;
    it isn't ready now; it was ready at `train --begin`, so the person's yes left it out; its
    branch's tip is a landing commit, or its intent isn't at `stage: test`; or an open
    instruction line of `lines` names it."""
    member = next((n for n in state["order"] if factory.names_change(n, ident)), None)
    if member is not None:
        said = factory.run_records.member_state(state, member)
        return None, f"{member} is in this train already ({said})"
    r = next((r for r in ready if factory.names_change(r["change"], ident)), None)
    if r is None:
        return None, f"{ident} isn't ready to land"
    name, tree = r["change"], Path(r["worktree"])
    if name in (state.get("ready_at_begin") or []):
        return None, f"{name} was ready when the train began, and the person's yes left it out"
    if _landing_commit(tree, name) is not None:
        return None, f"{name} was committed to land outside this train"
    intent = tree / factory.work_rel(tree) / name / "intent.md"
    if factory.run_records.frontmatter(intent.read_text(encoding="utf-8")).get("stage") != "test":
        return None, f"{name}'s intent isn't at stage: test"
    if named := factory.instructions_naming(lines, name):
        return None, f"an open instruction names {name} ({named[0]['id']})"
    return r, None


def addition_refusal(main: Path, cfg: dict, state: dict, ready: list[dict], lines: list[dict],
                     ident: str | dict) -> tuple[dict | None, tuple[str, str] | None]:  # fmt: skip
    """Whether change `ident`, an `ADD:` of the marshal's, joins the train: its ready entry, and
    None when it does; else `("refused", why)` or `("next", its signals)`, proposed for the next
    landing. In order: a train that takes none (`_no_additions()`, R7); a line that names no
    change; `_join_refusal()` (R2); each change its `depends_on:` names in this train and not
    ejected, or closed on the base branch (R5); the train's live, proposed and landed changes past
    `[land] batch` with it (R6); then any exclusion or signal of `land-check`'s own per-change
    reading, its probe left to `land --by auto` (R3)."""
    if why := _no_additions(state):
        return None, ("refused", why)
    if isinstance(ident, dict):
        return None, ("refused", f"ADD: {ident['unread']} names no change")
    r, why = _join_refusal(state, ready, lines, ident)
    if why:
        return None, ("refused", why)
    name, base = r["change"], state["base"]
    member_state = factory.run_records.member_state
    kept = [n for n in state["order"] if member_state(state, n) != "ejected"]
    closed = list(factory.closes(main, base)[0]) if r["depends_on"] else []
    for dep in r["depends_on"]:
        if not any(factory.names_change(n, dep) for n in kept + closed):
            why = f"{name} depends on {dep}, which is neither in this train nor closed on {base}"
            return r, ("refused", why)
    limit = cfg["land"].get("batch", factory.DEFAULTS["land"]["batch"])
    if len(kept) >= limit:
        return r, ("refused", f"past [land] batch = {limit}")
    entry = factory.landing.change_entry(r, cfg, probe=False)
    if said := [*entry["excluded"], *entry["signals"]]:
        return r, ("next", "; ".join(said))
    return r, None


def _take_adds(main: Path, cfg: dict, state: dict, call: dict, adds: list) -> list[dict]:
    """Each change of `adds`, a reply's `ADD:` lines, checked in their order against the state
    the ones before left (R8) and joined, proposed for the next landing or refused: its
    `{change, outcome}`, each change once."""
    if not adds:
        return []
    ready = factory.parking.ready(main)
    lines, _ = factory.open_instructions(main, state["base"])
    said: list[dict] = []
    for ident in adds:
        known = [*state["order"], *(r["change"] for r in ready)]
        name = (
            ident["unread"] if isinstance(ident, dict)
            else next((n for n in known if factory.names_change(n, ident)), ident)
        )  # fmt: skip
        if any(s["change"] == name for s in said):
            continue
        r, refused = addition_refusal(main, cfg, state, ready, lines, ident)
        if refused is None:
            _join(state, r, call)
            outcome = "joined"
        elif refused[0] == "next":
            _propose_next(state, name, refused[1])
            outcome = f"proposed for the next landing: {refused[1]}"
        else:
            outcome = f"refused: {refused[1]}"
        said.append({"change": name, "outcome": outcome})
    return said


def _join(state: dict, r: dict, call: dict) -> None:
    """Ready change `r` added on top of the train (R9): `train --begin`'s entry, with no findings
    the person saw, `by: auto` and the call that added it (`joined`), at the end of the order."""
    name = r["change"]
    entry = _member_entry(r, [])
    state["changes"][name] = {**entry, "by": "auto", "joined": {"call": call["k"],
                                                                 "on": call["change"]}}  # fmt: skip
    state["order"].append(name)
    state["next"] = [n for n in state.get("next") or [] if n["change"] != name]


def _propose_next(state: dict, name: str, why: str) -> None:
    """Change `name` proposed for the next landing, `why` its reason (R12): the newest wins."""
    state["next"] = [*(n for n in state.get("next") or [] if n["change"] != name),
                     {"change": name, "why": why}]  # fmt: skip


def _unjoin(state: dict, name: str, why: str) -> None:
    """A joined change refused before its commit leaves the train (R10): out of the order and the
    changes, nothing of it committed or moved, and proposed for the next landing with `why`."""
    state["order"].remove(name)
    del state["changes"][name]
    _propose_next(state, name, why)


# ---------------------------------------------------------------- the marshal's prompt


def _size_said(state: dict, trees: dict[str, Path], name: str) -> str:
    """Change `name`'s lines added and removed since `_own_from()`, outside the change folders and
    the counter, its uncommitted and untracked work included: `+<added> -<removed>`, `binary`
    beside them when a binary file is among them, or `unknown` when git can't say."""
    tree, fork = trees[name], _own_from(state, trees, name)
    work = factory.work_rel(tree)
    excluded = (f":(exclude){work}", f":(exclude){factory.COUNTER}")
    out = factory._git(tree, "diff", "--numstat", "--no-renames", fork, "--", ".",
                       *excluded) if fork else None  # fmt: skip
    if out is None:
        return "unknown"
    added = removed = 0
    binary = False
    for line in out.splitlines():
        a, _, rest = line.partition("\t")
        r = rest.partition("\t")[0]
        if a.isdigit() and r.isdigit():
            added, removed = added + int(a), removed + int(r)
        else:
            binary = True
    for path in factory._git_z(tree, "ls-files", "-z", "--others", "--exclude-standard") or []:
        if path.startswith(work + "/") or path == factory.COUNTER:
            continue
        try:
            added += len((tree / path).read_bytes().splitlines())
        except OSError:
            continue
    return f"+{added} -{removed}" + (", binary" if binary else "")


def _change_said(state: dict, trees: dict[str, Path], name: str, paths: dict[str, set[str]],
                 sensitive: list[str]) -> str:  # fmt: skip
    """One live change's line in the marshal's prompt (R4)."""
    tree = trees[name]
    folder = tree / factory.work_rel(tree) / name
    try:
        intent = (folder / "intent.md").read_text(encoding="utf-8")
    except OSError:
        intent = ""
    title = next((ln[2:].strip() for ln in intent.splitlines() if ln.startswith("# ")), name)
    mine = paths[name]
    overlaps = [n for n in paths if n != name and paths[n] & mine]
    deps = [
        n for n in train_live(state)
        for d in state["changes"][name].get("depends_on") or [] if factory.names_change(n, d)
    ]  # fmt: skip
    risky = factory.risk_paths(sorted(mine), sensitive) if sensitive else []
    return (
        f"- {name}: {title}. Size: {_size_said(state, trees, name)}. Paths: "
        f"{', '.join(sorted(mine)) or 'none'}. Overlaps: {', '.join(overlaps) or 'none'}. "
        f"Depends on: {', '.join(deps) or 'none'}. Sensitive: {', '.join(risky) or 'none'}."
    )


def _candidates_said(root: Path, state: dict, paths: dict[str, set[str]],
                     sensitive: list[str]) -> str:  # fmt: skip
    """The changes that may join (604 R15), for the marshal's prompt: each change that passes
    `_join_refusal()` now, on a line like a live change's (`_change_said()`), its paths since its
    merge base outside the change folders and the counter, its overlaps with the live changes'
    `paths`, the changes its `depends_on:` names and its sensitive paths; else `none` and why."""
    if why := _no_additions(state):
        return f" none: {why}."
    lines, _ = factory.open_instructions(root, state["base"])
    ready = factory.parking.ready(root)
    said = []
    for r in ready:
        if _join_refusal(state, ready, lines, r["change"])[1]:
            continue
        tree = Path(r["worktree"])
        folder = tree / factory.work_rel(tree) / r["change"]
        try:
            intent = (folder / "intent.md").read_text(encoding="utf-8")
        except OSError:
            intent = ""
        title = next((ln[2:].strip() for ln in intent.splitlines() if ln.startswith("# ")),
                     r["change"])  # fmt: skip
        work = factory.work_rel(tree) + "/"
        mine = {p for p in r["paths"] if not p.startswith(work) and p != factory.COUNTER}
        overlaps = [n for n in paths if paths[n] & mine]
        risky = factory.risk_paths(sorted(mine), sensitive) if sensitive else []
        said.append(
            f"- {r['change']}: {title}. Paths: {', '.join(sorted(mine)) or 'none'}. Overlaps: "
            f"{', '.join(overlaps) or 'none'}. Depends on: {', '.join(r['depends_on']) or 'none'}. "
            f"Sensitive: {', '.join(risky) or 'none'}."
        )
    if not said:
        return " none: no change has become ready since the train began."
    return "\n" + "\n".join(said)


def _calls_said(state: dict, now: dict) -> str:
    said = [
        f"call {c['k']} ({c['why']} on {c['change']}, failure {c['failure'] or 'none'}): ruling "
        f"{c['ruling'] or 'none'}, {c['outcome']}"
        for c in _marshal_calls(state) if c is not now
    ]  # fmt: skip
    return "; ".join(said) or "none"


def _failures_said(state: dict) -> str:
    said = [
        f"{r['key']}: {r['cause']} hit {r['hit']}, after {r['after'] or 'no patch round'}"
        for r in state.get("failures") or []
    ]  # fmt: skip
    return "; ".join(said) or "none"


def _reds_said(state: dict, trees: dict[str, Path], call: dict) -> str:
    """For a `fault` call: the red attempt's output tail, then each live change's earlier red gate
    records (vouched alone), with their tails; else nothing."""
    red = call.get("red")
    if call["why"] != "fault" or not red:
        return ""
    tail = "\n".join(_red_tail(state, trees, red)) or "(no output recorded)"
    parts = [f"The red attempt, {_red_said(red)}, ends:\n{tail}"]
    for name in train_live(state):
        lines = _own_reds(trees, name, red)
        if lines:
            parts.append(f"{name}'s earlier red gates end:\n" + "\n".join(lines))
    return "\n\n".join(parts)


def marshal_prompt(root: Path, folder: Path) -> tuple[str, Path] | str:
    """`agent --task marshal`'s prompt and where its reply goes (R3, R4), or why it can't run: no
    train under way, no call on change `folder` waiting for a reply, or one already filed. The
    prompt says why it is called and on what, the train's order and each change's place in it,
    each live change's title, size, paths, overlaps, dependencies and sensitive paths, every
    earlier call with its ruling and outcome, every failure with who broke whom, and the open
    instruction lines (`open_instructions()`); a `fault` call the red's output and each live
    change's earlier reds too."""
    state = factory.read_train(root)
    if state is None:
        return "no train is under way: the marshal rules on a train's step"
    call = next(
        (c for c in (_marshal_calls(state) if marshal_on(state) else [])
         if c["change"] == folder.name and c["outcome"] is None),
        None,
    )  # fmt: skip
    if call is None:
        return f"the train names no call on {folder.name} waiting for a reply: run train first"
    target = folder / factory.run_records.marshal_path(call["k"])
    if target.exists():
        return f"call {call['k']} on {folder.name} already has its reply: run train to read it"
    trees = {n: Path(state["changes"][n]["worktree"]) for n in train_live(state)}
    base = state["base"]
    paths = {n: _own_paths(state, trees, n) for n in trees}
    sensitive = factory._sensitive(root, base)
    member_state = factory.run_records.member_state
    order = ", ".join(f"{n} ({member_state(state, n)})" for n in state["order"])
    changes = "\n".join(_change_said(state, trees, n, paths, sensitive) for n in trees)
    lines, _ = factory.open_instructions(root, base)
    instructions = "; ".join(f"{i['id']}: {i['words']}" for i in lines) or "none"
    rel = folder.relative_to(root).as_posix()
    head = factory.prompt_part("common", "head", rel=rel, root=root)
    if call["why"] == "plan":
        why = factory.prompt_part("marshal", "plan", count=len(trees), call=call["k"],
                                  change=folder.name)  # fmt: skip
    else:
        why = factory.prompt_part(
            "marshal", "ruling", why=call["why"], change=folder.name,
            failure=call["failure"] or "none", call=call["k"], red=_reds_said(state, trees, call),
        )  # fmt: skip
    records = factory.prompt_part(
        "marshal", "records", order=order, changes=changes, calls=_calls_said(state, call),
        failures=_failures_said(state), instructions=instructions,
        candidates=_candidates_said(root, state, paths, sensitive),
    )  # fmt: skip
    return f"{head} {why}\n\n{records}", target


# ---------------------------------------------------------------- the loop: train --run
#
# `train --run` takes the steps `train` names, each through the command the land skill ran, until
# `done` or the first stop that is the person's (147). The loop is this script, never an agent:
# it commits nothing itself, and each step is a subprocess of this script, so the step is the
# command the tests pin, several agents run at once without sharing stdout, and the next reading
# alone decides. It holds `TRAIN_RUN_LOCK` for its whole life, on an open descriptor, so the OS
# frees it however the loop ends; its children are told by `TRAIN_RUN_ENV`, as `sdlc.py`'s
# `LOCK_HELD_ENV` tells a handed-off close. `--cancel` writes `TRAIN_CANCEL`, read between steps.


TRAIN_CANCEL = "sdlc-factory-train.cancel"


TRAIN_RUN_ENV = "SDLC_FACTORY_TRAIN_RUN"


RUN_UNDER_WAY = "a train --run is under way: wait for it to end, or train --cancel"


# Every `next` a train's reading can name.
TRAIN_STEPS = (
    "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
    "arbitrate", "mend", "reask", "patch", "patch-build", "patch-check", "patch-fix",
    "patch-arbitrate", "patch-mend", "patch-end", "patch-aside", "close", "wait", "finish",
    "marshal", "stop", "done",
)  # fmt: skip


# The commands the loop runs for each step, and no others (R3): `{role}` is each role the round
# names, started together (R10).
RUN_STEPS = {
    "commit": (("land", "{change}", "--by", "{by}"),),
    "stack": (("resolve", "{change}", "--onto", "{onto}"),),
    "resolve": (
        ("agent", "{change}", "--task", "train-resolve"), ("resolve", "{change}", "--continue"),
    ),
    "gate": (("gate", "{change}", "--land"),),
    "build": (("gate", "{change}", "--land", "--build"),),
    "eject": (("train", "--eject", "{change}"),),
    "accept": (("accept", "{change}"),),
    "checks": (("agent", "{change}", "--task", "land-checks"),),
    "review": (("agent", "{change}", "--task", "land-review", "--role", "{role}"),),
    "arbitrate": (("agent", "{change}", "--task", "land-arbitrate"),),
    "mend": (("agent", "{change}", "--task", "land-mend", "--role", "{role}"),),
    "close": (("land", "{change}", "--close"),),
    "wait": (("land", "{change}", "--close"),),
    # A landed change's close, stopped before its worktree went, run again (792 R2).
    "finish": (("land", "{change}", "--close"),),
    # A patch round the train opens on a change behind the landing's yes (581 R17): opened, built,
    # its gate and its reviewers started together in one group (R6), fixed, arbitrated, mended,
    # then ended and amended into the change's landing commit (R9).
    "patch": (("train", "--patch", "{change}"),),
    "patch-build": (("agent", "{change}", "--task", "patch"),),
    "patch-check": (
        ("gate", "{change}", "--patch"),
        ("agent", "{change}", "--task", "patch-review", "--role", "{role}"),
    ),
    "patch-fix": (("agent", "{change}", "--task", "patch-fix"),),
    "patch-arbitrate": (("agent", "{change}", "--task", "patch-arbitrate"),),
    "patch-mend": (("agent", "{change}", "--task", "patch-mend", "--role", "{role}"),),
    "patch-end": (("patch-verdicts", "{change}", "--record"), ("land", "{change}", "--patched")),
    # A paired upper round whose paths the lower round's share, set aside to run again (614 R8).
    "patch-aside": (("train", "--aside", "{change}"),),
    # The marshal's ruling (596 R18), read and acted on at the next reading.
    "marshal": (("agent", "{change}", "--task", "marshal"),),
}  # fmt: skip


# The ejections the loop makes itself: a gate's fault, in a train of autopilot's alone, whose
# run approved leaving it out; a person's or an auto batch's patches it in place (581 R1); and a
# change the marshal put back (596 R10), which the landing's yes covers. Every other cause pauses,
# `patch` (a fourth round, a loop, changed terms) included (R11).
RUN_EJECTS = ("gate", "marshal")


# The steps that are the person's: a train that stops, `accept` when the reading doesn't clear
# its checks (`checks_clearance()`): a `checks.md` changed since the yes that the read-only list and
# the approver haven't both cleared; and `reask` (264), a fresh paid session of an agent whose
# landing reply won't read after its mend. A cleared `accept` the loop runs itself, from
# `RUN_STEPS`; a `reask` never.
RUN_STOPS = ("accept", "stop", "reask")


RERUN = "rerun /sdlc-factory:land"


PUT_BACK = "train --stop to put every change not landed back"


@contextmanager
def run_lock(root: Path, probe: bool = False) -> Iterator[bool]:
    """Try the run lock for the `with` block without waiting: True when this process holds it,
    False when another does. Outside a git repo there is none to take: True. Taken, it empties
    the memo (385 R3), but for a `probe`, which reads nothing while it holds it."""
    where = factory._slot_dir(root)
    if where is None:
        yield True
        return
    fd = os.open(where / factory.run_records.TRAIN_RUN_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
    try:
        held = factory._try_lock(fd, forget=not probe)
        try:
            yield held
        finally:
            if held:
                factory._unlock(fd)
    finally:
        os.close(fd)


def train_running(root: Path) -> bool:
    """Whether a `train --run` holds the run lock now: a probe, lets it go at once."""
    with run_lock(root, probe=True) as held:
        return not held


def _train_cancel(main: Path) -> int:
    """Ask the running loop to stop after the step in flight (R7): it reads the file between
    steps, removes it and exits `cancel`, the train still under way."""
    where = factory._slot_dir(main)
    if where is None or not train_running(main):
        return factory.emit({"refusals": ["no train --run is under way: nothing to cancel"]}, 1)
    (where / TRAIN_CANCEL).write_text("cancel\n", encoding="utf-8", newline="\n")
    return factory.emit({"state": "cancelling", "after": "the step in flight"})


def _train_run(main: Path) -> int:
    if factory.read_train(main) is None:
        return factory.emit({"refusals": ["no train is under way: run train --begin first"]}, 1)
    with run_lock(main) as held:
        if not held:
            return factory.emit({"refusals": [RUN_UNDER_WAY]}, 1)
        return _run_loop(main)


def _run_env(main: Path) -> dict[str, str]:
    where = factory._slot_dir(main)
    # `factory.loop_env()`, so a train autopilot started passes its marker on to `land --by
    # autopilot`; the host's commands those children run never see either (216 R2).
    lock = str(where / factory.run_records.TRAIN_RUN_LOCK) if where else "held"
    return {**factory.loop_env(), TRAIN_RUN_ENV: lock}


def _run_one(main: Path, argv: list[str], cwd: Path) -> tuple[int, dict | None, str]:
    """One command of this script, as a subprocess: its exit, its JSON, its stderr. The memo is
    emptied before it starts (385 R2): the step may move any ref."""
    factory._git_forget()
    done = subprocess.run(
        [sys.executable, str(factory.FACTORY_SCRIPT), *argv], cwd=cwd, env=_run_env(main),
        capture_output=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
    )  # fmt: skip
    try:
        data = json.loads(done.stdout)
    except ValueError:
        data = None
    return done.returncode, data if isinstance(data, dict) else None, done.stderr or done.stdout


def _run_group(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    """Commands of this script started together and waited for, each a subprocess writing to a
    file of its own (R10): each one's `argv`, exit (`code`), JSON (`out`) and stderr (`said`).
    The memo is emptied before they start and again once every one has ended (385 R2): they run
    beside this process, and each may move any ref."""
    results = []
    factory._git_forget()
    with ExitStack() as files:
        started = []
        for argv, cwd in group:
            out_f = files.enter_context(tempfile.TemporaryFile())
            err_f = files.enter_context(tempfile.TemporaryFile())
            proc = subprocess.Popen(
                [sys.executable, str(factory.FACTORY_SCRIPT), *argv], cwd=cwd,
                env=_run_env(main), stdin=subprocess.DEVNULL, stdout=out_f, stderr=err_f,
            )  # fmt: skip
            started.append((argv, proc, out_f, err_f))
        for argv, proc, out_f, err_f in started:
            code = proc.wait()
            texts = []
            for f in (out_f, err_f):
                f.seek(0)
                texts.append(f.read().decode("utf-8", "replace"))
            try:
                data = json.loads(texts[0])
            except ValueError:
                data = None
            results.append({"argv": argv, "code": code, "said": texts[1],
                            "out": data if isinstance(data, dict) else None})  # fmt: skip
    factory._git_forget()
    return results


def _run_plan(main: Path, reading: dict) -> tuple[list | None, dict | None]:
    """The groups of commands the reading's step takes, each group started together; or, for a
    step that is the person's (R4), the stop: `next`, `change`, `cause`, `reason`, `way_on`. A
    pair's two steps (`with`, 614 R5) are planned each on its own, in its own worktree, then
    joined group by group, so both changes' commands start together."""
    beside = reading.get("with")
    if isinstance(beside, dict):
        mine, stopped = _run_plan(main, {**reading, "with": None})
        if stopped is not None:
            return None, stopped
        theirs, stopped = _run_plan(main, {**reading, **beside, "with": None})
        if stopped is not None:
            return None, stopped
        joined = [a + b for a, b in zip_longest(mine, theirs, fillvalue=[])]
        return joined, None
    nxt, name = reading.get("next"), reading.get("change")
    num = name.split("-")[0] if name else ""

    def stop(reason: str, way_on: str) -> tuple[None, dict]:
        return None, {"next": nxt, "change": name, "cause": reading.get("cause"),
                      "reason": reason, "way_on": way_on, "record": True}  # fmt: skip

    if nxt == "stop":
        return stop(reading.get("reason") or "the train stopped", f"{PUT_BACK}, then {RERUN}")
    if nxt == "reask":
        roles = (reading.get("verdict") or {}).get("reask") or []
        asks = ", ".join(f"factory.py agent {num} --task land-reask --role {r}" for r in roles)
        return stop(
            f"{name}'s landing reply from {', '.join(roles)} still won't read after its mend: "
            "asking afresh is a fresh session of each, a paid run, behind your prompt",
            f"{asks}, then {RERUN}; or {RERUN} to leave {num} out",
        )
    if nxt == "accept":
        # Read again from `checks.md` as it is now, just before the run (R9): a file edited since
        # the reading is never run on the reading's word.
        said, now = reading.get("checks") or {}, _clearance_now(main, reading)
        if not (said.get("clear") and now["clear"]):
            why = now["why"] if said.get("clear") else said.get("why") or now["why"]
            return stop(
                f"{why}: {name}'s acceptance checks run again on it as stacked, behind your prompt",
                f"factory.py accept {num}, then {RERUN}",
            )
    if nxt == "commit" and reading.get("before"):
        firsts = reading["before"]
        return stop(
            f"{name} needs {' and '.join(firsts)} run before its commit, behind your prompt",
            ", ".join(f"factory.py {b} {num}" for b in firsts) + f", then {RERUN}",
        )
    if nxt == "resolve" and not reading.get("files"):
        return stop(
            f"a rebase is under way in {name}'s worktree with no conflicted file",
            f"run git status in its worktree, then {RERUN}",
        )
    if nxt == "eject" and reading.get("cause") not in RUN_EJECTS:
        # Checks that only ran out of time may pass a second run, which is the person's to choose:
        # one can be a paid build (529 R12). A passing one is read as any other, and lands it.
        again = f"factory.py accept {num}, then {RERUN}; or " if reading.get("timed_out") else ""
        return stop(
            reading.get("reason") or f"the train names a fault in {name}",
            f"{again}{RERUN} to leave {num} out and go on, or {PUT_BACK}",
        )
    if nxt not in RUN_STEPS or not name or not reading.get("worktree"):
        return stop(f"the loop can't take the step {nxt!r}", f"run train, then {RERUN} by hand")
    templates = list(RUN_STEPS[nxt])
    if nxt == "fix" and reading.get("asked"):
        templates = templates[1:]
    if nxt == "resolve" and (reading.get("replayed") or reading.get("retried")):
        # The kept resolution is written (289 R6), or the refused one, its cause removed by hand
        # in the same rebase (400 R10): no resolver.
        templates = templates[1:]
    verdict = reading.get("verdict") or {}
    roles = verdict.get("missing") if nxt == "review" else verdict.get("mend")
    if nxt.startswith("patch-"):
        roles = reading.get("roles") or []
    fill = {"change": name, "by": reading.get("by"), "onto": reading.get("onto"),
            "ask": reading.get("ask")}  # fmt: skip
    groups = []
    for template in templates:
        cwd = main if template[0] == "train" or "--close" in template else Path(reading["worktree"])
        each = roles or [] if "{role}" in template else [None]
        groups.append([
            ([part.format(**fill, role=role) for part in template], cwd) for role in each
        ])  # fmt: skip
    if nxt == "patch-check":
        # The round's gate and its reviewers in one group (581 R6), the gate only while due.
        gate, reviews = groups
        groups = [(gate if reading.get("gate") else []) + reviews]
    return groups, None


def _clearance_now(main: Path, reading: dict) -> dict:
    """`checks_clearance()` for the change a reading names, from the train's state and its
    `checks.md` as they are now; not clear when no live train names it."""
    state, name = factory.read_train(main), reading.get("change")
    if state is None or name not in train_live(state) or not reading.get("worktree"):
        return {"clear": False, "why": f"no train under way names {name}"}
    tree = Path(reading["worktree"])
    return factory.landing.checks_clearance(
        tree, tree / factory.work_rel(tree) / name, state["changes"][name]
    )


def deploy_said(deploy: dict) -> str:
    """How a close's deploy that isn't done ended, from its own fields, as `sdlc.py`'s
    `deploy_line()` says it (488 R13, R14): `stopped (exit <n>)`, or with no exit its `why`
    (`never ran: ` before it unless a close had `started` it), `timed out` for its timeout's line,
    else `no exit`; then `: <line>` when it printed one. Reads nothing into either. One that
    handed the rest to the person (`waiting`, 516 R9) `is waiting on you (exit <n>)`, then the
    person's command it printed, else its line, shown and never run."""
    if deploy.get("state") == "waiting":
        step = deploy.get("person_command") or deploy.get("line")
        return f"is waiting on you (exit {deploy.get('exit')})" + (f": {step}" if step else "")
    if deploy.get("exit") is not None:
        ended = f"exit {deploy['exit']}"
    elif why := deploy.get("why"):
        ended = str(why) if deploy.get("started") else f"never ran: {why}"
    elif str(deploy.get("line") or "").startswith("timed out"):
        ended = "timed out"
    else:
        ended = "no exit"
    return f"stopped ({ended})" + (f": {deploy['line']}" if deploy.get("line") else "")


def _deploy_stop(name: str, nxt: str, out: dict) -> dict | None:
    """The loop's stop after `land --close` of `name` (448 R13, 488 R13): its deploy in any state
    but `done` (a report from an older close included; a close that ran none, `ran: false`, has
    no state), its push refused, or both, with the change landed; None when neither. `sdlc.py
    close` ran the deploy and never runs it again, so the way on is the person's: what its output
    says, then `deployed`."""
    deploy, push = out.get("deploy") or {}, out.get("push_failed")
    stopped = deploy.get("state") not in (None, "done")
    if not stopped and not push:
        return None
    number = name.split("-")[0]
    reasons, ways = [], []
    if push:
        reasons.append("its push was refused")
        ways.append(push)
    if stopped:
        reasons.append(f"its deploy {deploy_said(deploy)}")
        ways += [
            "do what its output says (sdlc.py status shows its last lines)",
            f"then sdlc.py deployed {number}",
            f"then {RERUN}",
        ]
    return {
        "next": nxt, "change": name, "cause": None,
        "reason": f"{name} landed, but {' and '.join(reasons)}", "way_on": "; ".join(ways),
    }  # fmt: skip


def _wait_stop(name: str, out: dict) -> dict:
    """The loop's stop at `wait` (555 R10, R11): change `name` waits on its pull request, which
    GitHub hasn't merged, and the person's next landing reads it again. Nothing is recorded in its
    worktree (R9), and the loop exits 0: nothing failed. A `stale` one is never pushed again here:
    `/sdlc:close` brings it up to date behind its own question."""
    pr, num = out.get("pr") or {}, name.split("-")[0]
    where = f"#{pr.get('number', '?')}" + (f" ({pr['url']})" if pr.get("url") else "")
    reason = f"{name} waits on its pull request {where}, which GitHub hasn't merged yet"
    way_on = f"once GitHub merges it, {RERUN} finishes it"
    if out.get("stale"):
        reason += ", and the base has moved since it was proposed, which a rebase merge may take"
        way_on += f"; /sdlc:close {num} brings it up to date behind its own question"
    return {"next": "wait", "change": name, "cause": None, "pr": pr, "reason": reason,
            "way_on": way_on, "waiting": True}  # fmt: skip


def commit_notes(tree: Path, commit: str) -> dict:
    """The approver's notes landing commit `commit` carries, as `landing.land_message()` wrote them
    (831 R8): `{shown, unchecked}`, each its paragraph's items in order, [] for a paragraph it
    hasn't. Read from the message, so a `decision.md` changed since, or an amend, never differs
    from what the commit says; a message git won't give reads as none."""
    message = factory._git(tree, "log", "-1", "--format=%B", commit) or ""
    found: dict[str, list[str]] = {"shown": [], "unchecked": []}
    for paragraph in message.split("\n\n"):
        head, *items = paragraph.strip().splitlines() or [""]
        if key := factory.landing.NOTES_HEADS.get(head):
            found[key] = [i.removeprefix("- ") for i in items]
    return found


def unseen_notes(state: dict) -> list[dict]:
    """The approver's notes of each landed change no person's yes covered (831 R8): its entry's
    `by`, else the train's, `auto` or `autopilot`, a change the marshal joined included, each as
    `{change, shown, unchecked}` as its landing commit carries them, read when the reading first
    met that commit (`commit_notes()`), in the train's order; a change with no notes is
    left out."""
    found = []
    for name in state["order"]:
        mine = state["changes"][name]
        notes = mine.get("notes") or {}
        if not mine.get("landed") or (mine.get("by") or state["by"]) == "person":
            continue
        if notes.get("shown") or notes.get("unchecked"):
            found.append({"change": name, "shown": notes.get("shown") or [],
                          "unchecked": notes.get("unchecked") or []})  # fmt: skip
    return found


def _run_end(
    main: Path, reading: dict, undos: list[dict], stopped: dict | None = None,
    released: list[dict] | None = None, deploys: list[dict] | None = None,
    gates_reused: list[dict] | None = None, marshal: list[dict] | None = None,
    released_problems: list[str] | None = None, fixes_unknown: list[dict] | None = None,
) -> int:  # fmt: skip
    """The loop's exit JSON: the train as it now stands (`landed`, `live`, `moves`,
    `register_moves`, `gates`,
    `ungated`, `ejected` with each one's `reason` and `cause`), the undo of each ejection it
    made, `released`, each hold its closes released (303 R8), as `land --close` gave them, with
    `released_problem`, each close's reason it couldn't read them, `<change>: <why>` joined by
    `; `, only when one gave one (764), `fixes_unknown`, each change whose close, or its
    proposal's, recorded a fixed bug as `unknown`, with the bug's `ids` and `why` (780),
    `deploys`, each close's deploy as it reported it (448 R13), `notes`, the approver's notes of
    each landing no person's yes covered (`unseen_notes()`, 831 R8), `gates_reused`, each round
    gate a reading said a landing gate stood on (484 R6), `proposed`, each change waiting on its
    pull request with its `number` and `url` (555), `joined`, each change the marshal added, in
    order, and `next`, each it proposed for the next landing with why (604 R12), `marshal`, each
    call to the marshal a reading of
    this loop read, with its why, change, ruling and outcome (596), and `done` or `stopped`. A stop
    that names a change is recorded in its
    `runs/land-step.md` (R2), with its reason and the way on, unless the command that failed
    recorded its own. A stop while a pull request waits (`waiting`, `_wait_stop()`) exits 0:
    nothing failed, and GitHub's merge is the next step (555 R10)."""
    state = factory.read_train(main)
    if state is not None:
        member_state = factory.run_records.member_state
        summary = {
            "landed": [n for n in state["order"] if state["changes"][n].get("landed")],
            "proposed": [
                {"change": n, **{k: v for k, v in state["changes"][n]["proposed"].items()
                                 if k != "commits"}}
                for n in state["order"] if member_state(state, n) == "proposed"
            ],  # fmt: skip
            "live": train_live(state), "moves": state["moves"],
            "register_moves": state.get("register_moves", 0), "gates": len(state["gates"]),
            "ungated": _ungated(main, state["base"]),
            "ejected": [{"change": e["change"], "reason": e["reason"],
                         "cause": e.get("cause") or "refusal"} for e in state["ejections"]],
            "notes": unseen_notes(state),
        }  # fmt: skip
    else:
        keys = ("landed", "live", "moves", "register_moves", "gates", "ungated", "ejected")
        summary = {k: reading.get(k) for k in keys} | {"proposed": []}
        summary["notes"] = reading.get("notes") or []
    # From the last reading, which alone adds or takes out a change (604 R12), even once `done`.
    summary |= {"joined": reading.get("joined") or [], "next": reading.get("next_landing") or []}
    out = {**summary, "undos": undos, "released": released or [], "deploys": deploys or [],
           "gates_reused": gates_reused or [], "marshal": marshal or [],
           "fixes_unknown": fixes_unknown or []}  # fmt: skip
    if released_problems:
        out["released_problem"] = "; ".join(released_problems)
    if stopped is None:
        return factory.emit({**out, "done": True})
    record = stopped.pop("record", False)
    tree = Path(reading["worktree"]) if reading.get("worktree") else None
    if record and stopped.get("change") and tree is not None:
        folder = tree / factory.work_rel(tree) / stopped["change"]
        if folder.is_dir():
            factory._record_land(tree, folder, "stop", [stopped["reason"], stopped["way_on"]])
    print(f"train: stopped at {stopped['next']}: {stopped['reason']}", file=sys.stderr, flush=True)
    return factory.emit({**out, "stopped": stopped}, 0 if stopped.get("waiting") else 1)


def _met_lock(result: dict) -> bool:
    """Whether a step's command failed on git's lock (`GIT_LOCK_RE`), in its refusals, its
    problem or its stderr: a red gate or a failed check is never one, as the loop reads them."""
    out = result["out"] or {}
    words = [out.get("problem") or "", *(out.get("refusals") or [])]
    if result["code"] and result["argv"][0] not in ("gate", "accept"):
        words.append(result["said"])  # never a gate's or a check's: a host's output says anything
    return bool(factory.landing.GIT_LOCK_RE.search("\n".join(words)))


def _run_retried(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    """`_run_group()`, then each command that failed on git's lock run again on its own, after
    `LOCK_WAIT` seconds, until it doesn't or it has had `LOCK_TRIES` tries (268). The same
    command each time: a retry never forces, never removes the lock, never changes the step."""
    results = _run_group(main, group)
    for i, (argv, cwd) in enumerate(group):
        tries = 1
        while tries < LOCK_TRIES and _met_lock(results[i]):
            print(f"train: {' '.join(argv)} met git's lock: trying again", file=sys.stderr,
                  flush=True)  # fmt: skip
            time.sleep(LOCK_WAIT)
            factory._git_forget()
            results[i] = _run_group(main, [(argv, cwd)])[0]
            tries += 1
    return results


# A SIGKILL of the loop alone, not its process group, leaves the step it started running (nit
# 2026-11-18-69): an agent, a gate or a close lives on as an orphan. The run lock is held on the
# loop's own descriptor, which no child inherits, so it goes with the loop, and a second `--run`
# can start while the orphan still writes. The one guard is the loop's own: the same step named
# twice with nothing changed stops it. The way out is to kill the group, as the kill tests do.
def _run_loop(main: Path) -> int:
    """Read the train, take the step it names, read again: until `done`, or the first stop
    (R4), a cancel between steps (R7), or the same step named twice with nothing changed. With
    no memo open (`factory.git_memo_off()`, 385 R4): each step opens its own."""
    with factory.git_memo_off():
        return _run_steps(main)


def _run_steps(main: Path) -> int:
    where = factory._slot_dir(main)
    cancel = where / TRAIN_CANCEL if where else None
    if cancel is not None:
        cancel.unlink(missing_ok=True)  # one no loop read: the loop it was for is gone
    undos: list[dict] = []
    released: dict[str, dict] = {}
    unreleased: list[str] = []
    unknown: dict[str, dict] = {}
    deploys: list[dict] = []
    reused_gates: list[dict] = []
    ruled: list[dict] = []
    reading: dict = {}
    last = None
    waits: dict[str, datetime] = {}  # when this loop began waiting on each change's pull request

    def end(stopped: dict | None = None) -> int:
        return _run_end(main, reading, undos, stopped, list(released.values()), deploys,
                        reused_gates, ruled, unreleased, list(unknown.values()))  # fmt: skip

    while True:
        if cancel is not None and cancel.is_file():
            cancel.unlink(missing_ok=True)
            return end({
                "next": "cancel", "change": None, "cause": None,
                "reason": "cancelled by train --cancel, after the step in flight",
                "way_on": f"{RERUN} to go on, or {PUT_BACK}",
            })  # fmt: skip
        code, found, said = _run_one(main, ["train"], main)
        if found is None or code or found.get("refusals"):
            why = "; ".join((found or {}).get("refusals") or []) or said.strip()[-300:]
            return end({
                "next": "train", "change": None, "cause": None,
                "reason": why or f"train exited {code}", "way_on": f"run train, then {RERUN}",
            })  # fmt: skip
        reading = found
        nxt, name = reading.get("next"), reading.get("change")
        for said in reading.get("marshal") or []:
            ruled.append(said)
            print(f"train: marshal call {said['call']} ({said['why']}) on {said['change']}: "
                  f"{said['ruling'] or 'no ruling'}, {said['outcome']}", file=sys.stderr,
                  flush=True)  # fmt: skip
            for added in said.get("adds") or []:
                print(f"train: ADD {added['change']}: {added['outcome']}", file=sys.stderr,
                      flush=True)  # fmt: skip
        if nxt == "done":
            return end()
        path = train_path(main)
        key = (nxt, name, path.read_bytes() if path and path.is_file() else None)
        if key == last:
            return end({
                "next": nxt, "change": name, "cause": reading.get("cause"), "record": True,
                "reason": f"train named {nxt} for {name} twice in a row with nothing changed: "
                          "the step didn't take",
                "way_on": f"run train to see where it stands, then {RERUN} by hand",
            })  # fmt: skip
        last = key
        if reused := reading.get("reused"):
            print(f"train: build reused from {reused['from']} on {reused['change']}",
                  file=sys.stderr, flush=True)  # fmt: skip
        if reused := reading.get("gate_reused"):
            reused_gates.append(reused)
            print(f"train: gate reused from {reused['from']} on {reused['change']}",
                  file=sys.stderr, flush=True)  # fmt: skip
        print(f"train: {nxt} {name or ''}".rstrip(), file=sys.stderr, flush=True)
        groups, stopped = _run_plan(main, reading)
        if stopped is not None:
            return end(stopped)
        for group in groups:
            for result in _run_retried(main, group):
                out = result["out"] or {}
                if result["argv"][-1] == "--close":
                    released |= {r["change"]: r for r in out.get("released") or []}
                    if out.get("released_problem"):
                        unreleased.append(f"{name}: {out['released_problem']}")
                    if isinstance(noted := out.get("fixes_unknown"), dict):
                        unknown[name] = {"change": name, **noted}
                if result["argv"][-1] == "--close" and out.get("deploy"):
                    deploys.append({"change": name, **out["deploy"]})
                # Landed, but its push was refused or its deploy stopped: a stop, never an
                # ejection or an undo; the next close would refuse anyway (448 R13, 488 R13).
                if result["argv"][-1] == "--close" and (held := _deploy_stop(name, nxt, out)):
                    return end(held)
                # A red gate or a failed check is the next reading's to read (R3); a refusal
                # still stops the loop.
                failed = result["code"] and result["argv"][0] not in ("gate", "accept")
                if failed or out.get("problem") or out.get("refusals"):
                    why = out.get("problem") or "; ".join(out.get("refusals") or [])
                    why = why or result["said"].strip()[-300:] or f"exit {result['code']}"
                    if _met_lock(result):
                        return end({
                            "next": nxt, "change": name, "cause": None,
                            "reason": f"another git process held git's lock (index.lock) through "
                                      f"{LOCK_TRIES} tries: {why}",
                            "way_on": f"{RERUN} once the other git process is done",
                        })  # fmt: skip
                    if nxt == "marshal":
                        # No reply is no ruling (596 R12): the next reading falls back.
                        print(f"train: the marshal on {name} gave no reply: {why}",
                              file=sys.stderr, flush=True)  # fmt: skip
                        continue
                    # A proposed change's stop names close's own way on (555 R14): nothing of it
                    # is put back.
                    return end({
                        "next": nxt, "change": name, "cause": None, "reason": why,
                        "way_on": out.get("way_on") or f"fix what it says in {name}'s worktree, "
                                  f"then {RERUN}; or {PUT_BACK}",
                    })  # fmt: skip
                if nxt == "wait" and out.get("state") == "waiting":
                    since = waits.setdefault(name, factory._clock())
                    spent = (factory._clock() - since).total_seconds()
                    if reading.get("by") == "autopilot" or spent >= MERGE_WAIT:
                        return end(_wait_stop(name, out))
                    _pause(MERGE_EVERY)
                    last = None  # the same read again, on purpose: GitHub's to change
                if result["argv"][:2] == ["train", "--eject"]:
                    undo = {"change": name, "undo": out.get("undo")}
                    if out.get("problems"):  # a row the ejection couldn't record (180 R5)
                        undo["problems"] = out["problems"]
                    undos.append(undo)
                    print(f"train: ejected {name} ({reading.get('cause')}): undo with "
                          f"{out.get('undo')}", file=sys.stderr, flush=True)  # fmt: skip


def _settle_counter(root: Path) -> None:
    """`.sdlc/last-id` conflicted, as it is whenever two locally numbered changes land one after
    the other: never the builder's, it keeps the higher of the two numbers, as `sdlc.py base` does
    on a fast-forward, so no number is handed out twice."""
    if factory.COUNTER not in factory._conflicted(root):
        return
    sides = [factory._git(root, "show", f":{n}:{factory.COUNTER}") or "" for n in (2, 3)]
    numbers = [int(s) for s in sides if s.strip().isdigit()]
    if not numbers:
        return
    (root / factory.COUNTER).write_text(f"{max(numbers):03d}\n", encoding="utf-8", newline="\n")
    factory.landing._stage(root, factory.COUNTER)


def _rebase_settling(
    root: Path, onto: str, upstream: str, env: dict
) -> tuple[subprocess.CompletedProcess, list[str]]:
    """`git rebase --onto <onto> <upstream>`, the one rebase `resolve` runs: when only
    `.sdlc/last-id` conflicts, it settles itself (`_settle_counter()`) and the rebase goes on, a
    commit at a time, up to `RESOLVE_STEPS`. Returns git's last result and the files left
    conflicted for the builder."""
    done = factory.landing._git_run(root, ["rebase", "-q", "--onto", onto, upstream], env=env)
    _settle_counter(root)
    files = factory._conflicted(root)
    for _ in range(factory.RESOLVE_STEPS):
        if not (done.returncode and not files and factory._rebasing(root)):
            break
        done = factory.landing._git_run(root, ["rebase", "--continue"], env=env)
        _settle_counter(root)
        files = factory._conflicted(root)
    return done, files


# A train's resolution of a stack conflict (289 R4): `land-<n>`, then one line for each conflicted
# path, `<stage-2 id> <stage-3 id> <resolved blob id> <path>` (`-` for a side or a result that
# isn't there), the ids first so a path with a space reads. Vouched by the records ledger, kept in
# the change's pre-train commit by a gate's ejection, and replayed on its next stack while each
# path's sides are the same (`_replay()`).
LAND_RESOLUTION = Path("runs") / "land-resolution"


# The third line of `runs/land-resolved` when its round's resolution was replayed, for the
# landing review's prompt: no resolver wrote a report that round.
REPLAYED = "replayed"


# A symlink's mode in git's index: a replay never writes over a path that is one (298 R11).
SYMLINK_MODE = "120000"


def _conflict_stages(root: Path) -> dict[str, list[str]]:
    """Each conflicted path's `[ours, theirs, ours_mode, theirs_mode]`: its stage-2 and stage-3
    blob ids, then their modes (`-` for a side that isn't there), from `git ls-files -u -z`, read
    once as the rebase stops (298 R11)."""
    found: dict[str, list[str]] = {}
    for row in (factory._git(root, "ls-files", "-u", "-z") or "").split("\0"):
        meta, tab, path = row.partition("\t")
        parts = meta.split()
        if tab and len(parts) == 3 and parts[2] in ("2", "3"):
            entry = found.setdefault(path, ["-", "-", "-", "-"])
            entry[int(parts[2]) - 2], entry[int(parts[2])] = parts[1], parts[0]
    return found


def _write_resolution(root: Path, folder: Path, n: int, kept: dict[str, list[str]]) -> None:
    """`LAND_RESOLUTION` for round `n`: each path's kept stage ids and its resolved file's blob,
    written into the object store (`hash-object -w`) so a later stack can replay it. Its ledger
    line goes first; a record the ledger can't vouch for is never written."""
    lines = [f"land-{n}"]
    for path, ids in kept.items():
        ours, theirs = ids[:2]
        there = (root / path).is_file()
        blob = factory._git(root, "hash-object", "-w", "--", path) if there else None
        lines.append(f"{ours} {theirs} {blob or '-'} {path}")
    text = "\n".join(lines) + "\n"
    target = folder / LAND_RESOLUTION
    try:
        factory._vouch(root, folder, target, text)
    except OSError:
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8", newline="\n")


def _replay(root: Path, folder: Path, mine: dict) -> bool:
    """A resolution an earlier stack of this change kept (`LAND_RESOLUTION` in its pre-train
    commit, which only a gate's ejection or a stop leaves there) written again over the conflict
    the rebase just stopped on, as bytes, nothing staged, only when every condition holds: the
    record is vouched, names exactly the paths `mine["conflict"]` holds with the same stage-2 and
    stage-3 ids, every path has both sides (no modify/delete), and every result blob is still in
    the object store; and no path is a symlink, on either side (`SYMLINK_MODE`) or in the
    worktree, nor kept with no modes, as a train state from before 298 is (R11). Else nothing is
    written: True when it was replayed (289 R6)."""
    kept, pre = mine.get("conflict") or {}, mine.get("pre")
    if not kept or not pre:
        return False
    rel = folder.relative_to(root).as_posix() + "/" + LAND_RESOLUTION.as_posix()
    shown = factory.landing._git_run(root, ["show", f"{pre}:{rel}"], binary=True)
    try:
        text = shown.stdout.decode("utf-8") if shown.returncode == 0 else ""
    except UnicodeDecodeError:
        return False
    if not text or not factory.vouched_text(root, folder, LAND_RESOLUTION.as_posix(), text):
        return False
    results: dict[str, str] = {}
    for line in text.splitlines()[1:]:
        parts = line.split(" ", 3)
        if len(parts) != 4 or (kept.get(parts[3]) or [])[:2] != parts[:2] or "-" in parts[:3]:
            return False
        results[parts[3]] = parts[2]
    if set(results) != set(kept):
        return False
    for path, ids in kept.items():
        if len(ids) != 4 or SYMLINK_MODE in ids[2:] or (root / path).is_symlink():
            return False
    blobs = {}
    for path, sha in results.items():
        got = factory.landing._git_run(root, ["cat-file", "blob", sha], binary=True)
        if got.returncode:
            return False
        blobs[path] = got.stdout
    for path, data in blobs.items():
        (root / path).write_bytes(data)
    return True


def cmd_resolve(root: Path, ident: str, cont: bool, onto: str | None = None) -> int:
    """A rebase that conflicts, left for an agent: exactly one of `--onto` and `--continue`.
    `--onto <commit>` in a train is the train's stack: the change's own commits (from `on`, where
    the train found them) rebased onto `onto`, the commit of the change before it or the base's
    tip, its dirty records amended in first, a landing round opened when it moves: `current`
    (already there), `stacked`, or `conflict`, for `agent --task train-resolve`. On a conflict it
    keeps each path's stage ids in the train's state (`_conflict_stages()`) before any agent runs,
    and replays the resolution the change's pre-train commit kept for the same sides
    (`_replay()`), when it can, so the train skips the resolver (289 R3, R6). Outside a train
    `--onto` takes only the base branch, by name or by its tip: the change's own commits, from
    their merge base with it, rebased onto it, with no train state and no landing round: `current`,
    `stacked` or `conflict`. Either way `.sdlc/last-id` settles itself (`_rebase_settling()`).
    `--continue` refuses when no rebase is under way, since `REBASE_HEAD` outlives one. It checks
    no conflict marker is left in the conflicted files, that a file the resolution deleted (staged
    or not) is one side of a modify/delete (`factory.deleted_sides()`, which reads one whose
    deletion is already staged from the commits), that nothing in the worktree changed outside
    them, the files a modify/delete's deleting commit added or changed or a split file's lines
    went to (`factory.split_sides()`, 761), each `carried` when its text is neither side's, staged
    or not, and the change's landing records (`_stray()`), and that
    every staged path is one of those or `REBASE_HEAD`'s own (`_replayed()`, `_staged()` and the
    worktree's `_status_entries()`, each read once, before anything is staged), then, in a train
    that kept the stages, writes the vouched `LAND_RESOLUTION` (`_write_resolution()`), then
    `runs/land-resolved`, stages the files, the marker, the agent's reply and the other records
    (`RESOLVE_RECORDS`), and continues, so the rebased commit holds them and the worktree is
    clean; on a second conflict it aborts, which takes the staged marker with it.
    Every git step is this script's: the resolver, or the builder, only edits the files it is
    given. A conflicted register loses, before it is staged, every entry the landing deleted from
    it, whatever the agent kept: the change's `idea:` and `fixes:` entries and the nits it retired,
    each by id (`dropped`). The marker reads `land-<n>`, the round under way, then the files. It is
    a resolved conflict no reviewer has seen until round `n`'s review passes
    (`resolution_signals()`)."""
    if cont == (onto is not None):
        return factory.emit(
            {"refusals": ["resolve takes exactly one of --onto <commit> and --continue"]}, 1
        )
    folder, refusal = factory.find_change(root, ident)
    if refusal:
        return factory.emit({"refusals": [refusal]}, 1)
    base = factory._base(root)
    if base is None:
        why = "no base branch: set [git] base in .sdlc/config.toml"
        return factory.landing._land_refused(root, folder, {}, why)
    env = {"GIT_EDITOR": "true"}
    named = train_names(root, folder)
    if onto is not None and named is None:
        tip = factory._git(root, "rev-parse", f"refs/heads/{base}") or ""
        if not tip or (
            onto != base and factory._git(root, "rev-parse", "--verify", "-q", onto) != tip
        ):
            why = (f"outside a train, resolve --onto takes only the base branch ({base}), by name "
                   "or by its tip")  # fmt: skip
            return factory.emit({"refusals": [why]}, 1)
        if factory._rebasing(root):
            return factory.emit({"refusals": ["a rebase is under way: resolve --continue"]}, 1)
        head = factory._git(root, "rev-parse", "HEAD") or ""
        upstream = factory._git(root, "merge-base", "HEAD", tip) or ""
        if upstream == tip:
            return factory.emit({"change": folder.name, "state": "current", "head": head[:12]})
        done, files = _rebase_settling(root, tip, upstream, env)
        if done.returncode and not files:
            why = f"git rebase failed: {done.stderr.strip()[-300:]}"
            plain = f"the rebase onto {base} failed: run git status in its worktree to see why"
            return factory.landing._land_refused(root, folder, {}, why, plain)
        if files:
            return factory.emit({"change": folder.name, "state": "conflict", "conflicted": files,
                         "onto": base})  # fmt: skip
        return factory.emit({"change": folder.name, "state": "stacked", "onto": base,
                     "head": (factory._git(root, "rev-parse", "HEAD") or "")[:12]})  # fmt: skip
    if onto is not None:
        state, mine = named
        if not mine.get("on"):
            return factory.emit(
                {"refusals": [f"{folder.name} isn't committed yet: run land first"]}, 1
            )
        if factory._rebasing(root):
            return factory.emit({"refusals": ["a rebase is under way: resolve --continue"]}, 1)
        num = folder.name.split("-")[0]
        if why := factory.landing._amend_record(root, folder):
            return factory.landing._land_refused(
                root, folder, {}, why, factory.landing._amend_plain(why, num)
            )
        head = factory._git(root, "rev-parse", "HEAD") or ""
        if mine["on"] == onto:
            _fresh_round(folder, mine)
            mine["stacked"], mine["stacking"] = head, None
            write_train(root, state)
            return factory.emit({"change": folder.name, "state": "current", "head": head[:12]})
        (folder / "reviews" / f"land-{factory.land_round(folder) + 1}").mkdir(
            parents=True, exist_ok=True
        )
        mine["stacking"], mine["retried"] = onto, None  # a fresh rebase resolves afresh (400 R10)
        write_train(root, state)
        done, files = _rebase_settling(root, onto, mine["on"], env)
        if done.returncode and not files:
            factory._git(root, "rebase", "--abort")
            mine["stacking"] = None
            write_train(root, state)
            why = f"git rebase --onto {onto[:12]} failed: {done.stderr.strip()[-300:]}"
            plain = (
                f"stacking it onto {onto[:12]} failed: run git status in its worktree to see why, "
                f"then rerun /sdlc-factory:land {num}"
            )
            return factory.landing._land_refused(root, folder, {}, why, plain)
        if files:
            # What each side held, read as the rebase stops, before any agent can stage (289 R3).
            mine["conflict"] = _conflict_stages(root)
            mine["replayed"] = _replay(root, folder, mine)
            write_train(root, state)
            factory._record_land(root, folder, "stack")
            return factory.emit({"change": folder.name, "state": "conflict", "conflicted": files,
                         "onto": onto, "round": factory.land_round(folder)})  # fmt: skip
        _stacked_now(root, folder, state, mine)
        factory._record_land(root, folder, "stack")
        return factory.emit({"change": folder.name, "state": "stacked", "onto": onto,
                     "head": (factory._git(root, "rev-parse", "HEAD") or "")[:12],
                     "round": factory.land_round(folder)})  # fmt: skip
    num = folder.name.split("-")[0]
    # `REBASE_HEAD` outlives its rebase: with none under way, nothing is read or staged (198 R8).
    if not factory._rebasing(root):
        why = "no rebase under way: nothing to continue"
        plain = (
            f"resolve {num} --continue found no rebase under way: run git status in its worktree "
            f"to see where it stands"
        )
        return factory.landing._land_refused(root, folder, {}, why, plain)
    files = factory._conflicted(root)
    # Where a deleted file's content went (`factory.deleted_sides()`), or a split file's lines
    # (`factory.split_sides()`, 761): the resolver may carry the other side's edit into those
    # files, so they pass the fence and are staged with the conflict's.
    sides = factory.deleted_sides(root)
    split = factory.split_sides(root)
    moved = list(dict.fromkeys(p for d in [*sides, *split] for p in d["moved"]))
    # The replayed commit's own paths and the index as the resolution left it, each read once,
    # before this script stages anything (198 R8, R9).
    replayed, staged = _replayed(root), _staged(root)
    if replayed is None or staged is None:
        why = "git couldn't read the index or REBASE_HEAD in the change's worktree"
        return factory.landing._land_refused(root, folder, {}, why)
    # The worktree's status, read once, before anything is staged: the deletions, the strays and
    # the sed backups below all read this one listing (298 R12, nit 2026-11-20-44).
    entries = factory.landing._status_entries(root)
    if entries is None:
        return factory.landing._land_refused(
            root, folder, {}, "git status failed in the change's worktree"
        )
    # Only one side of a modify/delete may go (nit 2026-11-20-20): a conflicted file that is gone,
    # or a deletion staged of a file the replayed commit keeps, is the resolution's, so it must be
    # one `deleted_sides()` names, never a file both sides changed. A staged deletion of a path the
    # replayed commit doesn't own is the fence's, below.
    deletable = {d["path"] for d in sides}
    staged_gone = [
        p for xy, p in entries
        if xy == "D " and replayed.get(p, "D") != "D"
    ]  # fmt: skip
    gone = [
        f for f in dict.fromkeys([*files, *staged_gone])
        if not (root / f).exists() and f not in deletable
    ]  # fmt: skip
    if gone:
        listed = ", ".join(gone)
        why = f"deleted {listed}, which no modify/delete conflict lets go"
        plain = (
            f"the resolution deleted {listed}, which both sides kept: restore it in its worktree "
            f"(git checkout --merge -- <path>), then factory.py resolve {num} --continue, or "
            f"eject {num} from the train"
        )
        return factory.landing._land_refused(root, folder, {}, why, plain)
    # A conflicted file the resolution deleted is a staged deletion, with nothing to read.
    marked = [
        f for f in files
        if (root / f).is_file() and factory.CONFLICT_MARKER_RE.search(
            (root / f).read_text(encoding="utf-8", errors="replace"))
    ]  # fmt: skip
    if marked:
        plain = f"the resolution left conflict markers in {', '.join(marked)}: remove them in its "
        # In a train, the way on is the factory's own, as its sibling refusals say (298 R8).
        plain += (
            f"worktree, then factory.py resolve {num} --continue, or eject {num} from the train"
            if named is not None
            else f"worktree, then sdlc.py resolve {num} --continue finishes the rebase (or "
            f"--abort undoes it, for /sdlc:ship {num} by hand)"
        )
        why = f"conflict markers left in: {', '.join(marked)}"
        return factory.landing._land_refused(root, folder, {}, why, plain)
    # Only the conflicted files, the moved files and the change's landing records may have changed
    # in the worktree, and a staged path must be one of those or `REBASE_HEAD`'s own (198 R1-R4):
    # the script, not the prompt, holds a resolution to the files it was given (149 R8, R9),
    # whoever resolved it, whether it staged its change or not. The report's evidence record is
    # the script's own (244 R4), as is the note of a record it couldn't write (280).
    n = factory.land_round(folder)
    marker = folder / "runs" / "land-resolved"
    report = Path("build") / f"land-{n}.md"
    record = factory.evidence.evidence_record(folder, folder / report).relative_to(folder)
    # The marshal's replies and checked records, filed mid-rebase by a `resolution` call (596).
    ruled = sorted(p.relative_to(folder) for p in (folder / "runs").glob("marshal-*.md"))
    own = (*factory.RESOLVE_RECORDS, marker.relative_to(folder), report, record,
           factory.evidence.UNRECORDED, LAND_RESOLUTION, *ruled)  # fmt: skip
    records = [(folder / r).relative_to(root).as_posix() for r in own]
    stray = _stray([*records, *moved], entries)
    allowed = {*replayed, *files, *moved, *records}
    stray = list(dict.fromkeys([*stray, *(p for p in staged if p not in allowed)]))
    # A moved file the resolution changed, staged or not: its text is neither side's.
    carried = [p for p in moved if _neither_side(root, p)]
    if stray:
        backups = _sed_backups(stray, [*files, *moved], entries)
        edited = [p for p in stray if p not in backups]
        whys, plains = [], []
        if edited:
            listed = ", ".join(edited)
            whys.append(f"edited outside its conflicted files: {listed}")
            plains.append(
                f"the resolution changed {listed}, outside the conflicted files: undo those edits "
                f"in its worktree (git checkout HEAD -- <path>, or git rm --cached and delete a "
                f"new file)"
            )
        if backups:
            listed = ", ".join(backups)
            whys.append(f"left a sed backup of its conflicted files: {listed}")
            plains.append(
                f"the resolution left {listed}, the backup an in-place sed writes beside the "
                f"file it edits: delete it in its worktree (rm -- {shlex.join(backups)})"
            )
        why = "; ".join(whys)
        plain = "; ".join(plains) + (
            f", then factory.py resolve {num} --continue, or eject {num} from the train"
        )
        return factory.landing._land_refused(root, folder, {}, why, plain)
    # What the landing deleted from the register stays deleted, whatever the agent kept: the
    # change's own seeds and the bugs it fixes, by id, and the nits it retired (`named_nits()`).
    dropped: list[str] = []
    if factory.INBOX.as_posix() in files:
        text = (folder / "intent.md").read_text(encoding="utf-8")
        ids = [*frontmatter_ids(text, "idea"), *frontmatter_ids(text, "fixes")]
        dropped = drop_entries(root, [*ids, *factory.named_nits(root, folder)])
    kept = named[1].get("conflict") if named is not None else None
    if kept:
        _write_resolution(root, folder, n, kept)
    for f in [*files, *carried]:
        factory.landing._stage(root, f)
    # The resolution's marker, written before the rebase goes on, so it goes into the rebased
    # commit with the resolver's reply and the worktree is left clean (R14); an abort below
    # takes the staged marker with it. It names the files a deleted one's content was carried
    # into too, for the review.
    marker.parent.mkdir(parents=True, exist_ok=True)
    resolved = list(dict.fromkeys([*files, *(d["path"] for d in sides)]))
    replayed = [REPLAYED] if named is not None and named[1].get("replayed") else []
    marker.write_text(
        "\n".join([f"land-{n}", ", ".join([*resolved, *carried]), *replayed]) + "\n",
        encoding="utf-8", newline="\n",
    )  # fmt: skip
    # The agent's resolve run added its cost line to this tracked file mid-rebase: the change's
    # own record, so it goes into the rebased commit, or `--continue` refuses on it.
    # So did the agent's step, `resolve`, in the landing's step record.
    for record in own:
        if (folder / record).is_file():
            factory.landing._stage(root, (folder / record).relative_to(root).as_posix())
    done = factory.landing._git_run(root, ["rebase", "--continue"], env=env)
    if named is not None:
        named[1].pop("conflict", None)
        named[1].pop("replayed", None)
    if done.returncode:
        factory._git(root, "rebase", "--abort")
        if named is not None:
            named[1]["stacking"] = None
            write_train(root, named[0])
        why = "a second conflict: the rebase was aborted, ship it by hand"
        plain = (
            f"its rebase conflicted a second time and was undone: /sdlc:ship {num} by hand brings "
            f"it up to date with {base}"
        )
        return factory.landing._land_refused(root, folder, {}, why, plain)
    if named is not None and named[1].get("stacking"):
        _stacked_now(root, folder, named[0], named[1])
    elif named is not None:
        write_train(root, named[0])
    factory.landing._train_cleared(root, folder)
    head = factory._git(root, "rev-parse", "--short", "HEAD")
    return factory.emit({"change": folder.name, "resolved": resolved, "carried": carried,
                 "state": "resolved", "dropped": dropped, "head": head})  # fmt: skip
