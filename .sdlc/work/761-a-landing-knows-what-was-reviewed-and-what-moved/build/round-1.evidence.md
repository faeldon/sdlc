# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9ac34a1b-3a10-4a87-aa12-f3ad6cc80e74
Task: build

### Call 1

Command:
    ls .sdlc/work/761-*/ && cat .sdlc/work/761-*/intent.md && cat .sdlc/work/761-*/spec.md 2>/dev/null; cat .sdlc/work/761-*/decisions.md 2>/dev/null; git status --short; git log --oneline -3
Exit: 0
Output:
    2. **Use the same rule in `patch_unreviewed()`**, in place of skipping every round older than the newest reviewed
       one. `test_a_put_back_changes_unreviewed_patch_is_a_signal` pins today's rule in its last case, a reviewed
       round on a file that an unreviewed round had just changed. That case becomes a signal, on purpose.
    3. **Find where a split file's lines went.** Beside `deleted_sides()`, read each file both sides changed. When a
       commit on one side took lines out of it and added the same lines to another file, that file is one the
       resolver may edit. Read both sides, so it doesn't matter which change made the split.
    4. **Tell the resolver and widen the fence by those files only.** Add a part to `train-resolve.md` and a line to
       `resolver.md` like the deleted file's, and pass the files through the same path in `resolve --continue`:
       allowed, staged, and recorded as carried.
    5. **Read the limit first.** In `patch_verdicts()` and `_train_verdicts()`, check the failed attempts in the gate
       record against `PATCH_FIXES` before the count in `build/patch-<k>.fixes`.
    6. **Tests first**, one for each bug's own *How to see it*, then: a round that opened on an unreviewed edit; an
       unreadable opening tree; a split made by either side; a file the splitting commit changed but moved nothing
       to; and the limit in a person's round and in a train's.
    (eval):1: no matches found: .sdlc/work/761-*/spec.md
    (eval):1: no matches found: .sdlc/work/761-*/decisions.md
    ?? .sdlc/work/
    363ac61e Close 752-a-stopped-patch-round-says-what-it-wrote
    708f21b6 A stopped patch round says what it wrote, so a private file added later is refused
    b4a7b8c8 Close 747-a-review-leaves-the-change-and-its-records-whole

### Call 2

Command:
    cd plugins/factory/scripts && wc -l *.py && grep -n "def land_unreviewed\|def patch_unreviewed\|def patch_snapshot\|def deleted_sides\|def patch_verdicts\|def _train_verdicts\|PATCH_FIXES\|patch-.*fixes\|def _resolve_continue\|edited outside" *.py
Exit: 0
Output:
       35855 total
    factory.py:9871:# for the person. A round's gate fixes (`PATCH_FIXES`) aren't counted.
    factory.py:9876:PATCH_FIXES = 2
    factory.py:14227:def deleted_sides(root: Path) -> list[dict]:
    landing.py:1239:def patch_snapshot(root: Path, folder: Path, reviewed: bool = False) -> dict[str, str] | None:
    landing.py:1251:def patch_unreviewed(root: Path, folder: Path) -> list[str] | None:
    landing.py:1270:def land_unreviewed(root: Path, folder: Path, cfg: dict) -> list[str] | None:
    patch_round.py:14:round check on the round's own paths, a red gate back to the builder up to `PATCH_FIXES` times, a
    patch_round.py:25:and record path the round reads (`PATCH_FIXES`, `PATCH_STEPS`, `NO_PATCH_AUTOPILOT` …) and the
    patch_round.py:200:    """How many times patch round `k`'s builder was sent its red gate (`build/patch-<k>.fixes`)."""
    patch_round.py:359:        f"{gate} gates it (up to {factory.PATCH_FIXES} fixes), {review}, the decision and the "
    patch_round.py:381:        f"Gate: {check or 'none'}, on the round's own paths, up to {factory.PATCH_FIXES} fixes",
    patch_round.py:384:        "Writes: code by the builder; build/patch-<k>.ask.md, .md, .gate.md, .fixes, "
    patch_round.py:450:def patch_verdicts(root: Path, folder: Path, cfg: dict) -> dict:
    patch_round.py:455:    build as it stands; `fix` after a red attempt, at most `PATCH_FIXES` times; `review` while a
    patch_round.py:518:        if len(attempts) > factory.PATCH_FIXES:
    patch_round.py:564:def _train_verdicts(
    patch_round.py:574:    most `PATCH_FIXES` times; `check` while the gate hasn't passed on the build as it stands or a
    patch_round.py:605:        if len(attempts) > factory.PATCH_FIXES:
    train.py:4594:            whys.append(f"edited outside its conflicted files: {listed}")

### Call 3

Command:
    cd plugins/factory/scripts 2>/dev/null; sed -n 1150,1340p landing.py
Exit: 0
Output:
    )


    # Each signal's kind (216 R25), in the order `land_signals()` can give them: what autopilot's
    # change-risk budget weighs (`[autopilot.risk]`), counted by the script, never judged by a model.
    # `unread` is a preflight that couldn't be read, so nothing else is known.
    SIGNAL_KINDS = (
        "sensitive", "irreversible", "issue", "ci", "behind", "impact", "escalated", "open", "finding",
        "assumed", "settled", "resolved", "unbuilt", "unreviewed", "auto_off", "undone", "checks",
        "person", "shown", "cases", "probe", "deploy", "commands", "nits", "held", "unread",
    )  # fmt: skip


    def base_deploy(root: Path) -> str | None:
        """The base branch's `[commands] land_deploy` (448 R12), its leading `!` dropped, `{id}` left
        in; None when unset or there is no base branch. Run by `sdlc.py close`, never by the factory:
        the landing only names it."""
        base = factory._base(root)
        command = factory._base_command(root, base, "land_deploy") if base else None
        return re.sub(r"^!\s*", "", command) if command else None

### Call 4

Command:
    cd plugins/factory/scripts; grep -n "BASE-TREE\|BASE_TREE" *.py | head -40; grep -n "def patch_unamended\|def _patch_item\|def patch_asks\|def done_patches\|def read_snapshot_file\|def read_snapshot\b\|def _tree_hashes\|def patch_path\|def vouched" *.py
Exit: 0
Output:
    landing.py:3761:    the ask record's `BASE-TREE` outside the change folders (`_patch_diff()`), kept to the ones the
    patch_round.py:395:    worktree's tree as the round opens (`BASE-TREE:`, `worktree_tree()`) and each untracked path
    patch_round.py:432:    lines.append(f"BASE-TREE: {tree}")
    patch_round.py:879:    (`BASE-TREE:`) and each untracked path outside the folder; one of a pair (614 R3) names the
    patch_round.py:911:    lines.append(f"BASE-TREE: {tree}")
    patch_round.py:1015:    against its `BASE-TREE` (`patch-review`), and one mend of a reply (`patch-mend`)."""
    train.py:674:    its diff from its ask's `BASE-TREE` to its done record's `DONE-TREE`, outside the change
    train.py:676:    581's D1, in place of R15's diff from the first train round's `BASE-TREE` to the stacked tip:
    train.py:1732:    """The paths both rounds of a pair changed, each its diff from its `BASE-TREE` to its
    train.py:1819:    folder put back as its `BASE-TREE` holds it, each it added removed, every path read as itself
    factory.py:1889:def read_snapshot(folder: Path, n: int) -> dict[str, str] | None:
    factory.py:1894:def read_snapshot_file(path: Path) -> dict[str, str] | None:
    factory.py:4525:def patch_path(folder: Path, k: int, record: str) -> Path:
    factory.py:4591:def patch_asks(root: Path, folder: Path) -> dict[int, dict]:
    factory.py:4624:def done_patches(root: Path, folder: Path) -> set[int]:
    factory.py:5782:def _tree_hashes(root: Path, base: str, paths: list[str] | None = None) -> dict[str, str]:
    factory.py:6169:def vouched(root: Path, folder: Path, path: Path) -> bool:
    factory.py:6180:def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
    landing.py:3758:def _patch_item(root: Path, folder: Path, k: int, ask: dict | None) -> tuple[dict, str | None]:
    patch_round.py:1119:def patch_unamended(root: Path, folder: Path) -> list[int]:

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved/plugins/factory/scripts; sed -n 1880,1910p factory.py; sed -n 4520,4650p factory.py; sed -n 5775,5830p factory.py; sed -n 3750,3820p landing.py; sed -n 1110,1153p patch_round.py
Exit: 0
Output:
    def _amended_in_head(root: Path, folder: Path, record: Path) -> bool:
        """Whether the `.amended` record at `record` is vouched and the change's commit holds it as
        it stands (`patch_unamended()`)."""
        if not factory.vouched(root, folder, record):
            return False
        commit = "REBASE_HEAD" if factory._rebasing(root) else "HEAD"
        code, held = factory._git_call(
            root, ("cat-file", "blob", f"{commit}:{record.relative_to(root).as_posix()}"), "text"
        )
        return code == 0 and held == record.read_text(encoding="utf-8")


    def patch_amended(root: Path, folder: Path) -> list[int]:
        """The done patch rounds of change `folder` whose vouched `build/patch-<k>.amended` says they
        are in its landing commit, oldest first: the rounds `land_message()` names (480)."""
        return sorted(
            k
            for k in factory.done_patches(root, folder)
            if factory.vouched(root, folder, factory.patch_path(folder, k, "amended"))
        )

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved/plugins/factory/scripts; grep -n '"snapshot"' *.py | head; grep -n "def _patch_diff\|def worktree_tree" *.py; grep -n "PATCH_RECORDS" -A25 ../../../scripts/run_records.py | head -40
Exit: 0
Stages: 0 0
Output:
    1285-            ):
    1286-                fence = None
    1287-        elif m and not (m.group(1)[0] == "`" and "`" in m.group(2)):
    1288-            fence = m.group(1)
    1289-        else:
    1290-            yield line
    --
    1524:        ask = _vouched_record(folder, PATCH_RECORDS["ask"].format(k=k), ledger)
    1525-        builds = patch_ask_builds(ask) if ask is not None else None
    1526-        to_patch.update((builds or {}).get("answers") or [])
    1527-    lines = text.splitlines()
    1528-    for i, line in enumerate(lines):
    1529-        m = LEDGER_RE.match(line)
    1530-        if not m or m.group(1) != "x":
    1531-            continue
    1532-        if m.group(4) == "blocking" and approver_line(m.group(3), m.group(4), m.group(5)):
    1533-            continue  # the reconsider line: a restart or nothing, never built (R9)
    1534-        look = m.group(4) == "look"
    1535-        if look:
    1536-            words, _, answer = m.group(5).partition(DECIDED)

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved/plugins/factory/scripts; sed -n 55,110p patch_round.py; sed -n 930,975p patch_round.py; sed -n 9878,9910p factory.py; sed -n 3555,3580p landing.py
Exit: 0
Output:
        names it, which a done or stopped round writes, or the tree its vouched aside record names
        (`ASIDE-TREE:`) holds it. With neither, or one git can't read, it didn't. The snapshot of a
        round that stopped is read here alone: every other reader starts from `done_patches()`."""
        if path in ask["untracked"]:
            return False
        snap = factory.patch_path(folder, k, "snapshot")
        if factory.vouched(root, folder, snap) and path in (factory.read_snapshot_file(snap) or {}):
            return True
        aside = factory.patch_path(folder, k, "aside")
        if not factory.vouched(root, folder, aside):
            return False
        lines = aside.read_text(encoding="utf-8", errors="replace").splitlines()
        said = factory.run_records.PATCH_ASIDE_TREE_RE
        tree = next((m.group(1) for x in lines if (m := said.match(x))), None)
        if tree is None:
            return False
        held = factory._git_z(
            root, "--literal-pathspecs", "ls-tree", "-r", "-z", "--name-only", tree, "--", path
        )
        return path in (held or [])

### Call 8

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved/plugins/factory/scripts; grep -n "\-\-batch\|def _git_call\|def _git_z\|def _git(\|def _git_bytes\|def _blob" factory.py | head; grep -n "def deleted_sides" -A60 factory.py
Exit: 0
Output:
    14268-            root, "diff-tree", "--no-commit-id", "-r", "--name-only", "-z", "--diff-filter=AM",
    14269-            commit,
    14270-        )  # fmt: skip
    14271-        moved = [
    14272-            p for p in (listed or "").split("\0")
    14273-            if p and not p.startswith(work) and p != COUNTER and (root / p).is_file()
    14274-        ]  # fmt: skip
    14275-        found.append({"path": path, "side": side, "stage": stage, "base": base, "kept": kept,
    14276-                      "commit": commit or None, "moved": moved})  # fmt: skip
    14277-    return found
    14278-
    14279-
    14280-# The change's own records a resolve run writes mid-rebase, the builder's or the resolver's (its
    14281-# cost line, its step and the time of the step it left, `_record_land()`'s `LAND_TIMES`, a fresh
    14282-# session's id, its session's wait for the machine, 359, and what it used, 360): staged by
    14283-# `--continue`, so they go into the rebased commit and the rebase never refuses on them.
    14284-RESOLVE_RECORDS = (
    14285-    run_records.COSTS, run_records.LAND_STEP, run_records.LAND_TIMES,
    14286-    Path("runs") / "builder.sessions", Path("runs") / "resolver.sessions",
    14287-    Path("runs") / "marshal.sessions", run_records.MACHINE_WAITS, run_records.MACHINE_USE,

### Call 9

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved/plugins/factory/scripts; grep -n "deleted_sides\|\"moved\"\|\['moved'\]\|carried" *.py | head -40; sed -n 4520,4663p train.py
Exit: 0
Output:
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

### Call 10

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved/plugins/factory/scripts; sed -n 4470,4522p train.py; grep -n "def _neither_side" -A20 train.py; grep -rn "deleted_sides\|moved" factory.py | grep -v "^.*#" | grep -n "sides\|moved" | head -30
Exit: 0
Stages: 0 0 0 0
Output:
    11:factory.py:3766:                      "text": body, "moved": body.startswith(MOVED),
    12:factory.py:3773:    """`text` with `requirement` moved to Verification by `decision` (241 R11): its item replaced
    13:factory.py:3774:    in place by its prefix and the moved line, and the item's text added as one line at the end
    14:factory.py:3776:    exactly one unmoved item for it."""
    15:factory.py:3778:    if len(found) != 1 or found[0]["moved"]:
    16:factory.py:3781:    moved = f"{item['prefix']} {MOVED}{decision[1:]}: the person checks it, not the factory.\n"
    17:factory.py:3782:    lines[item["start"] : item["end"]] = [moved]
    18:factory.py:3791:    line = f"- {requirement} (moved by {decision}), the person's to check: {item['text']}\n"
    19:factory.py:3805:    top-level `<n>.` item instead (539). None when the spec holds not exactly one unmoved item for
    20:factory.py:3808:    if len(found) != 1 or found[0]["moved"]:
    21:factory.py:5405:    - `stop`: a problem, or `HEAD` moved: an agent committed, which none may. An agent's edit of
    22:factory.py:5416:    A stop names its `way` on (`WAYS`): `ship` when `HEAD` moved, `mend` when every problem is a
    23:factory.py:5431:    (another round's, or one whose gate has run since) is removed. Nothing in the loop reads
    24:factory.py:5447:        why = "--record needs --head: without it a stop for HEAD moving would be removed"
    25:factory.py:6038:    "runs/moved.*.md",
    26:factory.py:6203:    record the script never removes that is now gone was removed by someone else (421). False
    27:factory.py:6235:MOVED_RECORD = "moved.{}.md"
    28:factory.py:6357:    it: the agent removed them (412). That section's `WAS:` is the newest row's digest, its
    29:factory.py:6401:    stops += [f"removed {ids} from decisions.md, the person's words told meanwhile"] if told else []
    30:factory.py:6414:    stop each moved record is (`moved_problems()`, 747 R3), for `verdicts`, `land-verdicts` and a

### Call 11

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved/plugins/factory; grep -rn "deleted_sides\|train-resolve" scripts/*.py | head; cat prompts/train-resolve.md; grep -n -i "delet\|moved\|carr" agents/resolver.md
Exit: 0
Output:
    A landing train stacks ${count} changes on ${base} in this order, and stacking ${change} onto the change before it conflicts in: ${files}. Resolve each so every change in the train keeps what it was built to do: read each change's spec and

    ## deleted

    ${path} is deleted by ${side} (${commit}), and the other side changed it: `git diff ${base} ${kept} -- ${path}`, a read you may run, shows that change, and `git show :${stage}:${path}` the text it kept. Carry that change to where the conten

    ## change

    - ${name}${this}: ${title}. Its spec: `git show ${pre}:${rel}/${spec}`; its diff: `git show ${pre}`.

    ## this

    (this change)
    38:- **A file one side deleted** (a modify/delete conflict): the prompt says which side deleted it,
    39:  how to see what the other side changed and the text it kept, and the files the deleting commit
    40:  added or changed. Those are the files you may edit beyond the conflict's: carry the other side's
    41:  change into the one its content went to, then delete the file to keep the deletion, or keep it
    46:- **A side that deletes lines is a deletion to keep, never "keep both".** Where one side removed
    49:  lines of its own; a line one side deleted and the other only kept is never one of those.

### Call 12

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved/plugins/factory; grep -n '"deleted"' scripts/*.py | head; sed -n 30,50p agents/resolver.md
Exit: 0
Output:
    ## Resolving

    - **Edit only the files the prompt names.** `factory.py resolve --continue` refuses a resolution
      that changed any other file, tracked or new, and names it: the train stops for the person. Leave
      no file behind from a command you ran, either. Edit with the Edit tool, never `sed -i`: BSD `sed`
      reads the flag after `-i` as a backup suffix and leaves `<file>-E` beside the file.
    - **A file one side deleted** (a modify/delete conflict): the prompt says which side deleted it,
      how to see what the other side changed and the text it kept, and the files the deleting commit
      added or changed. Those are the files you may edit beyond the conflict's: carry the other side's
      change into the one its content went to, then delete the file to keep the deletion, or keep it
      only if its content still belongs there. Say which, and where the change went.
    - **Keep every change's intent.** Each side's change stays as it was built: where both changed
      the same code, combine them so each still does what its spec says. Where they truly can't both
      hold, keep what each spec requires and say what you couldn't keep.
    - **A side that deletes lines is a deletion to keep, never "keep both".** Where one side removed
      lines (a test, a rule, a block) and the other left them as they were, the removal is that side's
      change: the merged file goes without them. Keep both only where each side added or changed
      lines of its own; a line one side deleted and the other only kept is never one of those.
    - **Never re-implement either side.** No new behaviour, no refactor, no rename, no fix to anything

### Call 13

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved/plugins/factory; sed -n 10135,10155p scripts/factory.py; sed -n 12470,12530p scripts/factory.py
Exit: 0
Output:
        if task == "land-checks":
            # Only the step the train names (185 R6): a live train's change whose `checks.md` changed
            # since the yes, every changed command on the read-only list, and no current judgement.
            named = train.train_names(root, folder)
            if named is None:
                return f"no train under way names {folder.name}: land-checks judges a train's change"
            cleared = landing.checks_clearance(root, folder, named[1])
            if cleared["step"] != "checks":
                return f"the train names no judgement of {folder.name}'s checks: {cleared['why']}"

            def listed(checks: list[dict]) -> str:
                return "; ".join(
                    f"{c['name']}: {json.dumps(c['command'])}{landing.limit_said(c)}" for c in checks
                ) or "none"  # fmt: skip

            main = prompt_part(
                "land-checks", "main", approved=listed(cleared["approved"]),
                current=listed(cleared["current"]), changed=listed(cleared["changed"]),
                removed=listed(cleared["removed"]),
            )  # fmt: skip

### Call 14

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved/plugins/factory; sed -n 195,215p scripts/patch_round.py; sed -n 450,660p scripts/patch_round.py
Exit: 0
Output:
            if wrong:
                return stop(f"{rel} doesn't read after its mend: {wrong[0]}", wrong)
            kept = verified["kept"]
        out["kept"] = [f"{c['role']}: {c['change']}" for c in kept]
        if why := loop_stop(root, folder, k, ask, out["kept"], now):
            return stop(why)
        if why := terms_stop(root, folder, k, ask):
            return stop(why)
        return {**out, "next": "done"}


    def _reply_current(root: Path, folder: Path, where: Path, name: str, built: str) -> bool:
        """Whether a patch round's reply `<name>.md` (a reviewer's, or the arbiter's `verified`) is
        the one the script wrote for the build as it stands (581 R6): its vouched `<name>.build` names
        `built` and the reply's own hash as `cmd_agent` wrote it, so a reply the round's builder
        rewrote after it counts for nothing and is asked for again."""
        reply, mark = where / f"{name}.md", where / f"{name}.build"
        if not factory.vouched(root, folder, mark):
            return False
        try:

### Call 15

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; grep -rln "def test_a_put_back_changes_unreviewed_patch_is_a_signal\|gate was red\|deleted_sides\|land_unreviewed\|moved, outside\|edited outside" tests/ | head; grep -rn "def test_a_put_back_changes_unreviewed_patch_is_a_signal\|gate was red\|def test.*deleted\|land_unreviewed(" tests/ | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_land_base.py:1976:def test_a_put_back_changes_unreviewed_patch_is_a_signal(tmp_path, capsys) -> None:
    tests/test_land_base.py:2076:    assert factory.landing.land_unreviewed(tree, folder, cfg) == [], "as its reviewers read it"
    tests/test_land_base.py:2080:    assert factory.landing.land_unreviewed(tree, folder, cfg) == [], (
    tests/test_land_base.py:2087:    assert factory.landing.land_unreviewed(tree, folder, cfg) == ["README.md", "added.txt"]
    tests/test_land_base.py:2102:    assert factory.landing.land_unreviewed(tree, folder, cfg) is None
    tests/test_land_base.py:2123:    assert factory.landing.land_unreviewed(tree, folder, cfg) == [], "gate output never counts"
    tests/test_land_base.py:2125:    assert factory.landing.land_unreviewed(tree, folder, cfg) == ["other.txt"]
    tests/test_land_base.py:2131:    unreviewed = factory.landing.land_unreviewed(tree, folder, cfg)
    tests/test_land_base.py:2313:        "- ESCALATED: gate: the gate was red on round 1\n"
    tests/test_land_base.py:2410:        "- ESCALATED: gate: the gate was red on round 1\n"
    tests/test_holding.py:873:def test_an_unread_path_holds_and_a_deleted_one_is_measured(tmp_path, capsys) -> None:
    tests/test_board.py:8144:    _vouch(repo, ready, "build/patch-1.stop.md", "STOP\nWHY: the gate was red three times\n")
    tests/test_board.py:8147:        "patch round 1 stopped: the gate was red three times",
    tests/test_board.py:8197:             "problems": ["the gate was red: `uv run --group dev pytest -q`"]}  # fmt: skip
    tests/test_board.py:8315:                     patch={"state": "stopped", "round": 1, "why": "the gate was red"})  # fmt: skip
    tests/test_board.py:8622:        stop = "STOP\nWHY: the gate was red three times\n"
    tests/test_board.py:8653:        _patch_row(3, True, "FAIL", "stopped", why="the gate was red three times"),
    tests/test_board.py:8742:    folder = _landing_at(repo, "stop", "test", after="gate", problems=("the gate was red",))
    tests/test_board.py:8798:    stopped = _patch_row(3, True, "FAIL", "stopped", why="the gate was red three times")
    tests/test_board.py:8812:    assert end["attrs"]["title"] == "the gate was red three times", end

### Call 16

Command:
    sed -n 1900,2140p tests/test_land_base.py
Exit: 0
Output:
        (tree / "out" / "gate.log").write_text("passed\n", encoding="utf-8")
        cfg = factory.load_config(tree)[0]
        assert factory.landing.land_unreviewed(tree, folder, cfg) == [], "gate output never counts"
        (tree / "other.txt").write_text("by hand\n", encoding="utf-8")
        assert factory.landing.land_unreviewed(tree, folder, cfg) == ["other.txt"]
        code, out = _run(capsys, factory.cmd_snapshot, tree, "001", 2)
        listed = factory.read_snapshot(folder, 2)
        assert code == 0 and "out/gate.log" not in listed, (out, listed)
        assert {"README.md", "other.txt"} <= set(listed), listed
        _git(tree, "add", "-f", "--", "out/gate.log")
        unreviewed = factory.landing.land_unreviewed(tree, folder, cfg)
        assert unreviewed == ["other.txt", "out/gate.log"], "tracked, it lands, so it counts"


    @needs_uv
    def test_a_landing_rerun_after_a_failed_commit_keeps_what_no_review_read(tmp_path, capsys) -> None:
        """277: a landing whose commit failed after `sdlc.py ship` stamped the change `shipped` is
        rerun at `stage: shipped`; its commit still says what changed since the last review, as the
        first attempt would have: the paths in its body and `unreviewed=<n>` on `Sdlc-Landed`. A
        change already landed, its commit made, still reads nothing."""

### Call 17

Command:
    cd plugins/factory/scripts; grep -n "patch_unreviewed\|land_unreviewed(" *.py
Exit: 0
Output:
    landing.py:1251:def patch_unreviewed(root: Path, folder: Path) -> list[str] | None:
    landing.py:1270:def land_unreviewed(root: Path, folder: Path, cfg: dict) -> list[str] | None:
    landing.py:1833:    `land_unreviewed()` as the caller read it at `stage: test`: paths, or None for no snapshot.
    landing.py:2910:    """`land_unreviewed()` for a change at `stage: test`, before any landing rebase can move a
    landing.py:2914:    (`patch_unreviewed()`, 519), never the snapshot, which a rebase may have left behind."""
    landing.py:2919:        return land_unreviewed(root, folder, cfg)
    landing.py:2920:    return patch_unreviewed(root, folder)
    landing.py:3508:    counts as a tracked edit the landing's yes was shown (`land_unreviewed()`). With such files and
    landing.py:3767:    (`patch_unreviewed()`) take. Or why it can't."""

### Call 18

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved/plugins/factory/scripts; sed -n 2905,2925p landing.py; cat ../../../.sdlc/work/761-*/runs/* 2>/dev/null | head -30; ls ../../../.sdlc/work/761-*/runs
Exit: 0
Output:
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-30T23:43:32Z", "until": "2026-12-30T23:43:32Z", "wall": 0.077, "cpu": 0.065, "peak_kb": 9392}
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-30T23:43:36Z", "until": "2026-12-30T23:43:36Z", "wall": 0.023, "cpu": 0.017, "peak_kb": 14416}
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-30T23:43:38Z", "until": "2026-12-30T23:43:38Z", "wall": 0.012, "cpu": 0.008, "peak_kb": null}
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-30T23:43:42Z", "until": "2026-12-30T23:43:42Z", "wall": 0.025, "cpu": 0.02, "peak_kb": 14368}
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-30T23:43:45Z", "until": "2026-12-30T23:43:45Z", "wall": 0.025, "cpu": 0.018, "peak_kb": null}
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-30T23:43:50Z", "until": "2026-12-30T23:43:50Z", "wall": 0.034, "cpu": 0.031, "peak_kb": 14176}
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-30T23:43:53Z", "until": "2026-12-30T23:43:53Z", "wall": 0.02, "cpu": 0.014, "peak_kb": null}
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-30T23:44:25Z", "until": "2026-12-30T23:44:25Z", "wall": 0.025, "cpu": 0.021, "peak_kb": 14192}
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-30T23:44:31Z", "until": "2026-12-30T23:44:31Z", "wall": 0.021, "cpu": 0.016, "peak_kb": 14224}
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-30T23:44:35Z", "until": "2026-12-30T23:44:35Z", "wall": 0.031, "cpu": 0.037, "peak_kb": 14560}
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-30T23:44:39Z", "until": "2026-12-30T23:44:39Z", "wall": 0.031, "cpu": 0.027, "peak_kb": 15184}
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-30T23:44:42Z", "until": "2026-12-30T23:44:42Z", "wall": 0.02, "cpu": 0.016, "peak_kb": 14144}
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-30T23:44:45Z", "until": "2026-12-30T23:44:45Z", "wall": 0.016, "cpu": 0.011, "peak_kb": null}
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-30T23:44:48Z", "until": "2026-12-30T23:44:48Z", "wall": 0.013, "cpu": 0.009, "peak_kb": null}
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-30T23:44:57Z", "until": "2026-12-30T23:44:57Z", "wall": 0.033, "cpu": 0.05, "peak_kb": 15648}
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-30T23:45:03Z", "until": "2026-12-30T23:45:03Z", "wall": 0.018, "cpu": 0.013, "peak_kb": 14176}
    {"session": "9ac34a1b-3a10-4a87-aa12-f3ad6cc80e74", "role": "builder", "model": "opus", "effort": "medium", "model_from": "config"}
    builder.sessions
    machine-use.jsonl
    session-start.jsonl

### Call 19

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved/plugins/factory/scripts; grep -n "def _changed_paths" -A30 factory.py; sed -n 820,875p factory.py
Exit: 0
Output:
    def _git(root: Path, *args: str) -> str | None:
        """stdout of a git command run in `root`, or None if git is absent or the command fails."""
        code, out = _git_call(root, args, "text")
        return out.strip() if code == 0 else None


    def _git_z(root: Path, *args: str) -> list[str] | None:
        """The `\\0`-separated fields a git listing run with `-z` prints in `root`, read as git printed
        them: never through `_git()`, whose strip takes a first path's leading space (246). None if git
        is absent or the command fails."""
        code, out = _git_call(root, args, "z")
        return [f for f in out.split("\0") if f] if code == 0 else None


    def _utf8_streams() -> None:
        """Write UTF-8 to stdout and stderr whatever the console's code page, which on Windows has no
        `■` or `→`. A stream that can't be reconfigured (a test's capture) is left as it is."""
        for stream in (sys.stdout, sys.stderr):
            with suppress(AttributeError, ValueError, OSError):
                stream.reconfigure(encoding="utf-8")

### Call 20

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; sed -n 1,60p tests/test_git_reads.py | head -80; grep -n "subprocess.run(\s*$\|\[\"git\"" plugins/factory/scripts/landing.py | head
Exit: 0
Stages: 0 0
Output:
        return out.stdout.strip()


    def _repo(tmp_path: Path) -> Path:
        root = tmp_path / "repo"
        (root / ".sdlc" / "work").mkdir(parents=True)
        (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
        (root / "a.txt").write_text("a\n", encoding="utf-8", newline="\n")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        return root

    1597:        out = subprocess.run(
    1598:            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True,
    1651:            subprocess.run(
    3606:        return subprocess.run(
    3607:            ["git", "-C", str(root), *args], capture_output=True, env=factory.git_env(env)
    3609:    return subprocess.run(
    3610:        ["git", "-C", str(root), *args], input=input, capture_output=True, encoding="utf-8",

### Call 21

Command:
    cd plugins/factory/scripts; sed -n 3595,3615p landing.py
Exit: 0
Output:
    ) -> subprocess.CompletedProcess:
        """The one way `landing.py` starts git (326): `git -C <root> <args>`, its output captured,
        UTF-8 text unless `binary` (bytes, for a blob written back as it is), never `check`, never a
        shell, in `factory.git_env()`'s environment with `env`'s values over it (333). A command
        `factory._git_class()` calls a `write` (the commit, an amend, a rebase, a reset) empties an
        open memo first, so a read after it is git's; nothing it runs is kept. Raises what
        `subprocess.run` raises."""
        if factory._git_class(args) == "write":
            factory._git_forget()
        if binary:
            return subprocess.run(
                ["git", "-C", str(root), *args], capture_output=True, env=factory.git_env(env)
            )
        return subprocess.run(
            ["git", "-C", str(root), *args], input=input, capture_output=True, encoding="utf-8",
            env=factory.git_env(env),
        )  # fmt: skip


    def _land_commit(

### Call 22

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; uv run --quiet --script scripts/sdlc.py entries 2>/dev/null | python3 -c "import json,sys; d=json.load(sys.stdin); [print(json.dumps(e,indent=1)) for e in (d.get('entries') or d) if e.get('id') in ('2026-12-31-16','2026-12-31-17','2026-12-31-18')]" 2>&1 | head -80
Exit: 0
Stages: 0 1 0
Output:
    Traceback (most recent call last):
      File "<string>", line 1, in <module>
        import json,sys; d=json.load(sys.stdin); [print(json.dumps(e,indent=1)) for e in (d.get('entries') or d) if e.get('id') in ('2026-12-31-16','2026-12-31-17','2026-12-31-18')]
                           ~~~~~~~~~^^^^^^^^^^^
      File "<home>/.local/share/mise/installs/python/3.14.7/lib/python3.14/json/__init__.py", line 298, in load
        return loads(fp.read(),
            cls=cls, object_hook=object_hook,
            parse_float=parse_float, parse_int=parse_int,
            parse_constant=parse_constant, object_pairs_hook=object_pairs_hook, **kw)
      File "<home>/.local/share/mise/installs/python/3.14.7/lib/python3.14/json/__init__.py", line 352, in loads
        return _default_decoder.decode(s)
               ~~~~~~~~~~~~~~~~~~~~~~~^^^
      File "<home>/.local/share/mise/installs/python/3.14.7/lib/python3.14/json/decoder.py", line 345, in decode
        obj, end = self.raw_decode(s, idx=_w(s, 0).end())
                   ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
      File "<home>/.local/share/mise/installs/python/3.14.7/lib/python3.14/json/decoder.py", line 363, in raw_decode
        raise JSONDecodeError("Expecting value", s, err.value) from None
    json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)

### Call 23

Command:
    grep -n "2026-12-31-1[678]" -A22 <path-to-clone>/.sdlc/work/inbox.md | grep -i -A8 "how to see"
Exit: 0
Output:
    ugrep: warning: <path-to-clone>/.sdlc/work/inbox.md: No such file or directory

### Call 24

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; grep -n "^def _ready\|^def _repo\|^def _folder\|^def _run\b\|^def _run(" -A25 tests/test_land_base.py | head -90
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 25

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; sed -n 1,60p tests/test_land_base.py; grep -rn "def _ready" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
        _run,
        _stack,
        _train,
        _verdict,
        factory,
        sdlc,
    )

    # A train begun by the person or a batch is refused in an agent's session (688), and a builder
    # may run this suite in one: each test here runs as the person unless it sets the marker.
    pytestmark = pytest.mark.usefixtures("as_the_person")


    @pytest.fixture(autouse=True)
    tests/land_helpers.py:52:def _ready(
    tests/test_autopilot.py:4799:def _ready_state(tmp_path: Path, names: list[str]) -> dict:
    tests/test_land_pr.py:122:def _ready(root: Path, slug: str, edit: dict[str, str] | None = None) -> Path:
    tests/test_patch_round.py:39:def _ready(tmp_path: Path, ledger: str = LEDGER, check: str = "true", extra: str = "") -> Path:
    tests/test_register_github.py:695:def _ready(tmp_path, monkeypatch, land: str, holders: list[dict], held: str = HELD):
    tests/train_helpers.py:105:def _ready(

### Call 26

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; sed -n 52,120p tests/land_helpers.py; wc -l tests/test_land_base.py
Exit: 0
Output:
        held = tree.parent / f"{tree.name}-held"
        (held / ".sdlc" / "work").mkdir(parents=True, exist_ok=True)
        source = _folder(tree) / factory.landing.ENTRIES
        text = source.read_text(encoding="utf-8") if source.is_file() else ""
        (held / ".sdlc" / "work" / "inbox.md").write_text(text, encoding="utf-8")
        return held


    def _config(root: Path, text: str) -> None:
        """The base branch's `.sdlc/config.toml`, committed on main before any change is made."""
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "config")


    def _with_cases(monkeypatch, scope: list[str]) -> None:
        """`sdlc.py` as it is, but for `preflight`, which says the diff reaches skills' cases: a
        scratch repo has none (`_cases_report()` is `available: false` outside this plugin's repo)."""
        2509 tests/test_land_base.py

### Call 27

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; uv run --group dev pytest -q -p no:randomly tests/test_land_base.py -k "clears_only_what or keeps_an_edit_a_reviewed or put_back_changes_unreviewed" 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
            assert unreviewed() == [], "amended in"

            patched(2, "said again\n", reviewed=False)
            assert unreviewed() == ["changed since its last review: patched.txt"]
            patched(3, "said it better\n", reviewed=True)
    >       assert unreviewed() == ["changed since its last review: patched.txt"], (
                "a reviewed round that opened on round 2's unread edit"
            )
    E       AssertionError: a reviewed round that opened on round 2's unread edit
    E       assert [] == ['changed sin... patched.txt']
    E
    E         Right contains one more item: 'changed since its last review: patched.txt'
    E         Use -v to get more diff

    tests/test_land_base.py:2097: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land_base.py::test_a_reviewed_patch_round_clears_only_what_it_changed_on_reviewed_content
    FAILED tests/test_land_base.py::test_a_put_back_change_keeps_an_edit_a_reviewed_round_opened_on
    FAILED tests/test_land_base.py::test_a_put_back_changes_unreviewed_patch_is_a_signal
    3 failed, 79 deselected in 3.83s

### Call 28

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; uv run --group dev pytest -q -p no:randomly tests/test_land_base.py -k "clears_only_what or keeps_an_edit_a_reviewed" 2>&1 | grep -E "^E  |Error" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: another file
    E       assert [] == ['README.md']
    E
    E         Right contains one more item: 'README.md'
    E         Use -v to get more diff
    tests/test_land_base.py:2003: AssertionError
    E       AssertionError: opened on the edit
    E       assert [] == ['README.md']
    E
    E         Right contains one more item: 'README.md'

### Call 29

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved/plugins/factory/scripts; sed -n 1,80p landing.py | grep -n "^import\|^from"; grep -n "def _rebasing" factory.py
Exit: 0
Output:
    65:from __future__ import annotations
    67:import hashlib
    68:import json
    69:import os
    70:import re
    71:import shlex
    72:import shutil
    73:import subprocess
    74:import tempfile
    75:import tomllib
    76:import unicodedata
    77:from collections import Counter
    78:from collections.abc import Iterator
    79:from contextlib import contextmanager, suppress
    80:from pathlib import Path
    1001:def _rebasing(root: Path) -> bool:

### Call 30

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; git grep -n "patch_snapshot" -- . | grep -v "^tests/test_land_base"
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:1239:def patch_snapshot(root: Path, folder: Path, reviewed: bool = False) -> dict[str, str] | None:
    plugins/factory/scripts/landing.py:1254:    newer than the newest reviewed one, the precedence `patch_snapshot()` gives at `stage: test`,
    plugins/factory/scripts/landing.py:1282:    snap = patch_snapshot(root, folder, reviewed=True) or snap
    plugins/factory/scripts/landing.py:3526:    if (patched := patch_snapshot(root, folder)) is not None:
    tests/test_land.py:2084:    in neither `done_patches()` nor `patch_snapshot()`."""
    tests/test_land.py:2094:    assert factory.landing.patch_snapshot(tree, folder) is None

### Call 31

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; git grep -n "reviewed=True)" tests | grep -i snapshot; git grep -n "456 R17" -- plugins docs README.md | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:1241:    `reviewed` the newest whose done record says `REVIEWED: yes` (456 R17); None with none."""
    plugins/factory/scripts/landing.py:1272:    snapshot, or a reviewed done patch round's, newer (456 R17), whose reviewers read exactly that
    plugins/factory/scripts/landing.py:1281:    # newer (456 R17). One not reviewed leaves its paths unreviewed.

### Call 32

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved/plugins/factory/scripts; python3 - <<'EOF'
    from pathlib import Path
    p = Path("landing.py")
    s = p.read_text()
    start = s.index("def patch_snapshot(root: Path, folder: Path, reviewed: bool = False)")
    end = s.index("def _unlanded(root: Path, base: str, paths: list[str]) -> set[str]:")
    new = '''def patch_snapshot(root: Path, folder: Path) -> dict[str, str] | None:
        """The newest done patch round's snapshot (`build/patch-<k>.snapshot`, vouched); None with
        none."""
        for k in sorted(factory.done_patches(root, folder), reverse=True):
            path = factory.patch_path(folder, k, "snapshot")
            if factory.vouched(root, folder, path):
                return factory.read_snapshot_file(path)
        return None


    def _hashes_at(root: Path, rev: str, paths: list[str]) -> dict[str, str] | None:
        """Each of `paths` as tree-ish `rev` holds it, hashed as a snapshot hashes a file
        (`_tree_hashes()`): its content's sha256, or `deleted` where `rev` holds no file there. None
        when git can't read `rev`."""
        if factory._git(root, "cat-file", "-t", rev) is None:
            return None
        found = {}
        for p in paths:
            done = _git_run(root, ["cat-file", "blob", f"{rev}:{p}"], binary=True)
            found[p] = hashlib.sha256(done.stdout).hexdigest() if done.returncode == 0 else "deleted"
        return found


    def _review_reach(
        root: Path, folder: Path, rounds: list[int], reviewed: dict[str, str], held: str, fork: str
    ) -> dict[str, str]:
        """`reviewed`, path → the content a review read, a path it doesn't name read as `held` holds
        it, carried through done patch rounds `rounds`, oldest first (761): a round whose done record
        says `REVIEWED: yes` makes its snapshot's content of a path it changed from its `BASE-TREE` the
        reviewed one, but only where that path's content in its `BASE-TREE` was itself reviewed, since
        its reviewers read only what it changed. A path its snapshot doesn't name is as `fork` holds
        it. A round not reviewed, or whose ask record, snapshot or opening tree won't read, adds
        nothing."""
        reviewed = dict(reviewed)
        asks = factory.patch_asks(root, folder)
        for k in rounds:
            record = factory.patch_path(folder, k, "snapshot")
            ask = asks.get(k)
            if not _patch_reviewed(folder, k) or ask is None or not factory.vouched(root, folder, record):
                continue
            snap = factory.read_snapshot_file(record) or {}
            paths = sorted(set(snap) | set(reviewed))
            opened, at_fork = _hashes_at(root, ask["base"], paths), _hashes_at(root, fork, paths)
            was = _hashes_at(root, held, [p for p in paths if p not in reviewed])
            if opened is None or at_fork is None or was is None:
                continue
            for p in paths:
                result = snap.get(p, at_fork[p])
                if opened[p] != result and opened[p] == reviewed.get(p, was.get(p)):
                    reviewed[p] = result
        return reviewed


    def _review_fork(root: Path, base: str) -> str | None:
        """Where the change left `base` (`git merge-base`), which a path a snapshot doesn't name
        holds; None when git can't say."""
        return factory._git(root, "merge-base", base, "HEAD")


    def patch_unreviewed(root: Path, folder: Path) -> list[str] | None:
        """The paths of a landed change's done patch rounds that its landing commit doesn't hold yet
        (519 R5), each round in `patch_unamended()`, whose content no review read: the commit's content
        carried through those rounds (`_review_reach()`, 761), so a reviewed round clears only a path
        it changed from the commit's own content. Its paths are the very list the amend stages
        (`_patch_item()`), so nothing lands unnamed. None when a round won't read, or git can't read
        the commit or where it left the base, so the landing asks."""
        asks, paths = factory.patch_asks(root, folder), set()
        rounds = factory.patch_round.patch_unamended(root, folder)
        for k in rounds:
            item, why = _patch_item(root, folder, k, asks.get(k))
            if why:
                return None
            paths.update(item["paths"])
        if not paths:
            return []
        commit = "REBASE_HEAD" if factory._rebasing(root) else "HEAD"
        base = factory._base(root)
        fork = _review_fork(root, base) if base else None
        held = _hashes_at(root, commit, sorted(paths))
        if fork is None or held is None:
            return None
        reviewed = {**held, **_review_reach(root, folder, rounds, held, commit, fork)}
        now = factory._tree_hashes(root, base, sorted(paths))
        return sorted(p for p in paths if now[p] != reviewed[p])


    def land_unreviewed(root: Path, folder: Path, cfg: dict) -> list[str] | None:
        """The paths the change touches whose content no review read: those that hash otherwise than
        in the newest complete build round's snapshot carried through its reviewed done patch rounds
        (`_review_reach()`, 456 R17, 761), so a path changed by hand or by `sdlc.py resolve` after its
        last review stays one until a review reads that edit. A path absent from both is unchanged, and
        the change folders never count (`_changed_paths()`), nor does a path that can never land
        (`_unlanded()`, 415), a gate's output the base ignores. None with no complete round, no
        snapshot of it, or no base branch."""
        rounds, _, _ = factory._rounds_at_depth(root, folder, cfg)
        done = [r["round"] for r in rounds if r["complete"]]
        snap = factory.read_snapshot(folder, done[-1]) if done else None
        base = factory._base(root)
        if snap is None or base is None:
            return None
        # A done patch round comes after every build round; without a fork none can be read.
        if fork := _review_fork(root, base):
            patches = sorted(factory.done_patches(root, folder))
            snap = _review_reach(root, folder, patches, snap, fork, fork)
        now = factory._tree_hashes(root, base)
        differ = [p for p in set(now) | set(snap) if now.get(p) != snap.get(p)]
        never = _unlanded(root, base, differ)
        return sorted(p for p in differ if p not in never)


    '''
    s = s[:start] + new + s[end:]
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 33

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; uv run --group dev pytest -q -p no:randomly tests/test_land_base.py -k "clears_only_what or keeps_an_edit_a_reviewed or put_back_changes_unreviewed or unreviewed_patch_is_unreviewed or amends_in_a_tracked or hand_edit_after or base_ignores_is_never" 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    ........                                                                 [100%]
    8 passed, 74 deselected in 8.15s

### Call 34

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; sed -n 380,430p tests/test_patch_round.py; grep -n "fixes" tests/test_train_patch*.py tests/test_patch*.py | head -20; ls tests | grep -i patch
Exit: 0
Stages: 0 0
Output:
            elif out["next"] == "fix":
                with factory.patch_path(_folder(red), 1, "fixes").open("a") as f:
                    f.write("fix\n")
            else:
                break
        assert steps == ["gate", "fix", "gate", "fix", "gate", "stop"], steps
        assert out["why"] == "the gate was red 3 times"
        assert _verdicts(red, capsys, record=True)["recorded"]
        assert factory.patch_state(red, _folder(red))["why"] == "the gate was red 3 times"

        # A review due and asking for a change; one reply unread after its mend.
        for name, reply, why in (
            ("asks", "VERDICT: CHANGES\n- CHANGE: a.py:1: say more\n", "the review asked for 1"),
            ("unread", "I looked.\n", "the code reply still won't read after its mend"),
    tests/test_patch_round.py:418:            with factory.patch_path(_folder(red), 1, "fixes").open("a") as f:
    tests/test_patch_round.py:535:            with factory.patch_path(_folder(root), k, "fixes").open("a") as f:
    tests/test_patch_round.py:747:                with factory.patch_path(folder, 1, "fixes").open("a") as f:
    test_patch_lifecycle.py
    test_patch_round.py
    test_train_patch.py

### Call 35

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; sed -n 700,790p tests/test_patch_round.py
Exit: 0
Output:
        assert not out["patch"]["words_required"] and "the carried fix R1" in out["details"]
        signals = factory.landing.unbuilt_signals(root, folder)
        assert any("a fix asked at an earlier landing is carried, R1" in s for s in signals), signals
        assert _patch(root, capsys)[0] == 0
        assert factory.read_patch_ask(folder, 1)["directions"] == ["R1"]
        prompt = factory._task(root, folder, {"round": None}, "patch", "builder", None)[0]
        assert "R1: say it louder" in prompt, prompt
        _report(root, 1)
        _run(capsys, factory.cmd_gate, root, "008", False, False, True)
        assert _verdicts(root, capsys, record=True)["next"] == "done"
        assert not any("carried" in s for s in factory.landing.unbuilt_signals(root, folder))
        code, out = _start(root, capsys)
        assert out["patch"]["carried"] is None, "done with"


    # ---------------------------------------------------------------- 581: a round a train opens

    TRAIN_ASK = (
        "OPENED-BY: train 2026-12-26T01:00:00Z\nCAUSE: gate\n"
        "GATE: 008-reopen-drafts/build/land-1.gate.md attempt 2\n"

### Call 36

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; grep -n "gate was red\|\"fix\"\|fixes" tests/test_patch_round.py | sed -n 1,40p; sed -n 500,560p tests/test_patch_round.py
Exit: 0
Output:
    def _to_done(root: Path, capsys, k: int) -> None:
        """Patch round `k`, just opened, through its report and a green gate to its done record."""
        _report(root, k)
        assert _run(capsys, factory.cmd_gate, root, "008", False, False, True)[0] == 0
        assert _verdicts(root, capsys, record=True)["next"] == "done"


    def test_a_patch_rounds_done_prints_what_landing_now_weighs(
        tmp_path, capsys, monkeypatch, terms, no_evidence_check
    ) -> None:
        """614 R14: `patch-verdicts --record` prints `landing` (`landing_facts()`) as it records `done`
        on a person's round; a reading that records nothing, and a train round's done record, print
        none."""
        facts = {"others": [], "gate_seconds": None, "machine": {"load": None, "stalled": None,
                                                                  "queue": 0}}  # fmt: skip
        monkeypatch.setattr(factory, "landing_facts", lambda root, folder: facts)
        root = _ready(tmp_path)
        assert _patch(root, capsys)[0] == 0

### Call 37

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; grep -n "TRAIN_ASK\|def _train_round\|def test.*train.*red\|def test.*red.*train\|\"fix\"" tests/test_patch_round.py tests/test_train_patch.py | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_patch_round.py:417:        elif out["next"] == "fix":
    tests/test_patch_round.py:422:    assert steps == ["gate", "fix", "gate", "fix", "gate", "stop"], steps
    tests/test_patch_round.py:534:        elif out["next"] == "fix":
    tests/test_patch_round.py:746:            elif out["next"] == "fix":
    tests/test_patch_round.py:788:TRAIN_ASK = (
    tests/test_patch_round.py:801:    assert rr.patch_opener(TRAIN_ASK) == {"by": "train", "train": "2026-12-26T01:00:00Z"}
    tests/test_patch_round.py:804:    assert rr.patch_ask_builds(TRAIN_ASK) == {"answers": [], "directions": [], "kept": []}
    tests/test_patch_round.py:807:    (folder / "build" / "patch-1.ask.md").write_text(TRAIN_ASK, encoding="utf-8")
    tests/test_patch_round.py:834:def _train_round(root: Path, capsys, cause: str = "review", kept: tuple[str, ...] = ()) -> Path:

### Call 38

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; sed -n 834,960p tests/test_patch_round.py; grep -n "red_only\|'fix'\|== \"fix\"\|next.*fix" tests/test_patch_round.py | sed -n 1,30p
Exit: 0
Stages: 0 0
Output:
    ) -> None:
        """614 R6: the upper round of a pair (`PAIRED-BELOW:`) never names a gate or a fix, even with
        a red check on the base branch and a red attempt on its build; its reviewers are those of an
        unpaired round on the same red and kept line, `code` among them; done, its record says `GATE:
        tip`; its builder is told the change below has its own round beside it, gated at the tip."""
        red = {"file": f"{NAME}/build/land-1.gate.md", "attempt": 1}
        plain = _ready(tmp_path / "plain", check="false")
        out, why = factory.patch_round.open_train_round(
            plain, _folder(plain), BEGAN, {"cause": "gate", "kept": KEPT_FLAG, "gate": red}
        )
        assert out is not None, why
        (plain / "src").mkdir(exist_ok=True)
        (plain / "src" / "a.py").write_text("NAME = 'keep_drafts'\n", encoding="utf-8")
        _report(plain, 1)
        unpaired = _verdicts(plain, capsys)["missing"]
        assert "code" in unpaired, unpaired
    417:        elif out["next"] == "fix":
    534:        elif out["next"] == "fix":
    746:            elif out["next"] == "fix":
    977:    assert (v["next"], v["gate"]) == ("check", False), "a red attempt names no fix"

### Call 39

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; sed -n 960,1000p tests/test_patch_round.py; grep -n "^BEGAN\|^NAME\|^KEPT_FLAG" tests/test_patch_round.py
Exit: 0
Output:
    def test_a_reply_rewritten_after_its_record_counts_for_nothing(
        tmp_path, capsys, terms, no_evidence_check
    ) -> None:
        """581 R6, R8: a train round's reply counts only as the script wrote it. A reviewer's reply
        rewritten after its record (a builder turning `CHANGES` into `PASS`) reads as missing, so the
        reviewer is asked again; an arbiter's `verified.md` the script didn't record, or one rewritten
        after it did, is weighed by the arbiter again."""
        root = _ready(tmp_path)
        folder = _train_round(root, capsys, kept=("land-1: code: name the flag",))
        v = _verdicts(root, capsys)
        _reviewed(root, capsys, v["missing"], {"code": "src/a.py:1: say why"})
        assert _verdicts(root, capsys)["next"] == "arbitrate"
        where = factory.patch_path(folder, 1, "reviews")
        (where / "code.md").write_text("VERDICT: PASS\n", encoding="utf-8")
        v = _verdicts(root, capsys)
        assert (v["next"], v["missing"]) == ("check", ["code"]), v
    819:BEGAN = "2026-12-26T01:00:00Z"
    820:KEPT_FLAG = ["land-1: code: name the flag"]

### Call 40

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; uv run --group dev pytest -q -p no:randomly tests/test_patch_round.py -k "third_red_gate_whatever" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'next': 'gate', 'why': None, ...}
    E       assert ('gate', None) == ('stop', 'the... red 3 times')
    E
    E         At index 0 diff: 'gate' != 'stop'
    E         Use -v to get more diff
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'next': 'check', 'why': None, ...}
    E       assert ('check', None) == ('stop', 'the... red 3 times')
    E
    E         At index 0 diff: 'check' != 'stop'
    E         Use -v to get more diff

### Call 41

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved/plugins/factory/scripts; python3 - <<'EOF'
    from pathlib import Path
    p = Path("patch_round.py"); s = p.read_text()
    old1 = '''    if last["verdict"] != "PASS":
            if patch_fixes(folder, k) >= len(attempts):
                return {**out, "next": "gate"}
            if len(attempts) > factory.PATCH_FIXES:
                return stop(f"the gate was red {len(attempts)} times")
            return {**out, "next": "fix"}'''
    new1 = '''    if last["verdict"] != "PASS":
            # The gate's own record bounds the round before the fixes file, which nothing vouches for.
            if len(attempts) > factory.PATCH_FIXES:
                return stop(f"the gate was red {len(attempts)} times")
            if patch_fixes(folder, k) >= len(attempts):
                return {**out, "next": "gate"}
            return {**out, "next": "fix"}'''
    old2 = '''    if not tip and last and last["verdict"] != "PASS" and patch_fixes(folder, k) < len(attempts):
            if len(attempts) > factory.PATCH_FIXES:
                return stop(f"the gate was red {len(attempts)} times")
            return {**out, "next": "fix"}'''
    new2 = '''    if not tip and last and last["verdict"] != "PASS":
            if len(attempts) > factory.PATCH_FIXES:
                return stop(f"the gate was red {len(attempts)} times")
            if patch_fixes(folder, k) < len(attempts):
                return {**out, "next": "fix"}'''
    assert s.count(old1)==1 and s.count(old2)==1
    s = s.replace(old1,new1).replace(old2,new2)
    p.write_text(s)
    EOF
    cd ../../..; uv run --group dev pytest -q -p no:randomly tests/test_patch_round.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ..........................................................               [100%]
    58 passed in 27.82s

### Call 42

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved/plugins/factory/scripts; grep -n "^def _stray\|^def _replayed\|^def _staged\|^def _sed_backups" -A28 train.py | head -120; grep -n "^def _changed_since\|^DELETED\|^def _conflicted" -A14 factory.py | head -60
Exit: 0
Stages: 0 0
Output:
    14213-    frozenset("12"): ("this change", 2, "HEAD", "REBASE_HEAD"),
    14214-    frozenset("13"): ("the change it is stacked on", 3, "REBASE_HEAD", "HEAD"),
    14215-}
    14216-
    14217-
    14218:def _changed_since(root: Path, base: str, tip: str, kind: str) -> set[str]:
    14219-    """The paths `tip` deleted (`D`) or changed (`M`) since `base`, renames never paired, so a
    14220-    split stays a deletion and its additions. Empty when git fails."""
    14221-    listed = _git(
    14222-        root, "diff", "--no-renames", "--name-only", "-z", f"--diff-filter={kind}", base, tip
    14223-    )
    14224-    return set(filter(None, (listed or "").split("\0")))
    14225-
    14226-
    14227-def deleted_sides(root: Path) -> list[dict]:
    14228-    """Each modify/delete conflict a rebase left in `root` (`DELETED`), as the resolver is told it
    14229-    (bug 2026-11-20-14): its `path`, the `side` that deleted it, the index `stage` holding the text
    14230-    the other side kept, the merge `base` and the side that `kept` it (`git diff <base> <kept> --
    14231-    <path>` is what that side changed), the `commit` that deleted it, and `moved`: the files that
    14232-    commit added or changed, outside the change folders and the counter, still in the tree, which

### Call 43

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; grep -n "^def \|carried" tests/test_train_resolve.py | sed -n 1,80p
Exit: 0
Stages: 0 0
Output:
    655:def _refusing_commits(root: Path, refuse: bool) -> None:
    669:def test_a_rerun_commit_that_lands_clears_the_trains_refusal(tmp_path, capsys) -> None:
    690:def _moving(tmp_path: Path, deletes_second: bool) -> tuple[Path, list[Path]]:
    712:def _carrying(tree: Path, files: list[str]) -> None:
    722:def test_a_modify_delete_conflict_reaches_the_resolver_and_lands(
    757:@pytest.mark.parametrize("stage_carried", [False, True], ids=["edited", "staged"])
    758:def test_a_staged_modify_delete_resolution_lands(
    759:    tmp_path, capsys, deletes_second, stage_carried
    764:    names both, and the train lands. Staged by the resolver too, the carried file is still named
    774:    if stage_carried:
    779:    assert out["carried"] == ["new.txt"], out
    785:    if deletes_second and stage_carried:
    791:def test_a_path_staged_as_kept_is_no_deletion(tmp_path, capsys) -> None:
    806:def test_a_moved_file_the_resolution_deleted_is_not_carried(tmp_path, capsys) -> None:
    809:    tree, so the deletion is refused as an edit outside the conflicted files, never carried."""
    828:def test_a_deleted_both_modified_file_is_refused(tmp_path, capsys, staged) -> None:
    849:def test_a_modify_delete_resolution_outside_the_moved_files_is_refused(tmp_path, capsys) -> None:
    864:def test_a_staged_path_the_replayed_commit_doesnt_own_is_refused(tmp_path, capsys) -> None:
    922:def test_resolve_continue_with_no_rebase_under_way_is_refused(tmp_path, capsys) -> None:
    946:def test_resolve_continue_reads_rebase_head_once(tmp_path, capsys, monkeypatch) -> None:

### Call 44

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; sed -n 1,54p tests/test_train_resolve.py; sed -n 690,865p tests/test_train_resolve.py
Exit: 0
Output:
    @needs_uv
    def test_a_modify_delete_resolution_outside_the_moved_files_is_refused(tmp_path, capsys) -> None:
        """196: the files the deleting commit added or changed are the only ones beyond the conflict a
        modify/delete resolution may edit: another tracked file is still refused."""
        root, trees = _moving(tmp_path, deletes_second=True)
        _begin(root, capsys)
        drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
        tree = trees[1]
        _carrying(tree, ["old.txt"])
        (tree / "README.md").write_text("not the conflict's\n", encoding="utf-8")
        code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
        assert code == 1 and "README.md" in out["refusals"][0], out
        assert "new.txt" not in out["refusals"][0], out


    @needs_uv
    def test_a_staged_path_the_replayed_commit_doesnt_own_is_refused(tmp_path, capsys) -> None:
        """198 R1-R5 (bug 2026-11-20-27): a resolution that stages a path outside the replayed

### Call 45

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; sed -n 105,175p tests/train_helpers.py
Exit: 0
Output:
    # A sensitive path no change here touches: a run on a base branch listing it reviews at the light
    # depth, where the landing's own behaviour review still runs (651 R1).
    LIGHT_PATH = "vault/**"
    LIGHT_LISTED = f"\n[review]\nsensitive = {json.dumps([LIGHT_PATH])}\n"


    def _reviewed(folder: Path, light: bool = False) -> None:
        """Round 1's reviews, every reviewer passing it, each vouched as a factory run leaves it; with
        `light`, the light depth's panel and those beside it, no security reviewer."""
        (folder / "reviews" / "round-1").mkdir(parents=True)
        for role in [r for r in REVIEWED if not (light and r == "security")]:
            (folder / "reviews" / "round-1" / f"{role}.md").write_text(
                verdict(factory, role), "utf-8", newline="\n"
            )
            _recorded(folder / "reviews" / "round-1" / f"{role}.md")


    def _move(root: Path, n: int) -> None:
        """The base branch moves on, touching nothing a change does."""
        (root / f"elsewhere-{n}.txt").write_text("moved on\n", encoding="utf-8")

### Call 46

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; uv run --group dev pytest -q -p no:randomly tests/test_train_resolve.py -k "split_files_conflict" 2>&1 | grep -E "^E  |passed|failed|Error" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AttributeError: module 'factory_train' has no attribute 'split_sides'
    tests/test_train_resolve.py:834: AttributeError
    E       AttributeError: module 'factory_train' has no attribute 'split_sides'
    tests/test_train_resolve.py:834: AttributeError
    2 failed, 38 deselected in 3.47s

### Call 47

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved/plugins/factory; grep -n "^COUNTER\|^import landing\|landing = \|^landing\b" scripts/factory.py | head; sed -n 10125,10130p scripts/factory.py
Exit: 0
Output:
    14359:COUNTER = ".sdlc/last-id"
    17186:landing = _load_landing()
                       "answered": "round before answers delta settled",
                       "versions": "mismatches"},
            "arbitrate": {"main": "round", "counts": "untouched repeats settled",
                          "directed": "directions"},
            "rework": {"main": "round rel verified", "handed": "", "docs": "paths",
                       "defaults": "defaults"},

### Call 48

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved/plugins/factory; python3 - <<'EOF'
    from pathlib import Path
    p = Path("prompts/train-resolve.md"); s = p.read_text()
    old = "## change\n"
    new = ("## split\n\nLines moved out of ${path} by a commit on one side went to ${moved}, and the other side edited some of them where ${path} still held them: carry that edit to the lines where they now are, in those files, which you may edit too, and leave ${path} without the lines that moved, and say where the edit went.\n\n## change\n")
    assert s.count(old)==1; p.write_text(s.replace(old,new))
    p = Path("scripts/factory.py"); s = p.read_text()
    old = '"deleted": "path side commit base kept stage moved"},'
    new = '"deleted": "path side commit base kept stage moved",\n                          "split": "path moved"},'
    assert s.count(old)==1; s = s.replace(old,new)
    old = '''                kept=each["kept"], stage=each["stage"], moved=", ".join(each["moved"]) or "none",
                )  # fmt: skip
    '''
    new = old + '''        # A file both sides kept whose lines one side moved elsewhere: where they went (761).
            for each in split_sides(root):
                main += " " + prompt_part(
                    "train-resolve", "split", path=each["path"], moved=", ".join(each["moved"])
                )
    '''
    assert s.count(old)==1; s = s.replace(old,new); p.write_text(s)
    p = Path("scripts/train.py"); s = p.read_text()
    old = '''    # Where a deleted file's content went (`factory.deleted_sides()`): the resolver may carry the
        # other side's edit into those files, so they pass the fence and are staged with the conflict's.
        sides = factory.deleted_sides(root)
        moved = list(dict.fromkeys(p for d in sides for p in d["moved"]))'''
    new = '''    # Where a deleted file's content went (`factory.deleted_sides()`), or a split file's lines
        # (`factory.split_sides()`, 761): the resolver may carry the other side's edit into those
        # files, so they pass the fence and are staged with the conflict's.
        sides = factory.deleted_sides(root)
        split = factory.split_sides(root)
        moved = list(dict.fromkeys(p for d in [*sides, *split] for p in d["moved"]))'''
    assert s.count(old)==1; s = s.replace(old,new); p.write_text(s)
    p = Path("agents/resolver.md"); s = p.read_text()
    old = "  only if its content still belongs there. Say which, and where the change went.\n"
    new = old + ("- **A file whose lines one side moved out** (a split): the prompt names the files the lines\n"
                 "  went to. Those are the files you may edit beyond the conflict's: carry the other side's edit\n"
                 "  of the moved lines to where they now are, and leave the split file without them. Say where\n"
                 "  the edit went.\n")
    assert s.count(old)==1; p.write_text(s.replace(old,new))
    EOF
    cd ../..; uv run --group dev pytest -q -p no:randomly tests/test_train_resolve.py -k "split_files_conflict" 2>&1 | grep -E "^E  |passed|failed|Error" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: Change folder: .sdlc/work/002-second. Worktree: <tmp>/pytest-of-<user>/pytest-6757/test_a_split_files_conflict_ca0/host/.claude/worktrees/002-second. A landing tr
    E         - 001-first: 001 — first. Its spec: `git show 9a8160ddf762312c46d3ce6b3e937e83fa950fcc:.sdlc/work/001-first/intent.md`; its diff: `git show 9a8160ddf762312c46d3ce6b3e937e83fa950fcc`.
    E         - 002-second (this change): 002 — second. Its spec: `git show b0d8ec50f5d3c9167230d5fcc853d5ab248b88a0:.sdlc/work/002-second/intent.md`; its diff: `git show b0d8ec50f5d3c9167230d5fcc853d5ab248b88a0`.
    E
    E         A full run of the suite, when you want one, is `uv run --quiet --script <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved/plugins/factory/scripts/factory.py check 002`:
    E       assert ('lines moved out of old.txt' in 'Change folder: .sdlc/work/002-second. Worktree: <tmp>/pytest-of-ja...anding-knows-what-was-reviewed-and-what-moved/plugins/factory/scripts/f
    tests/test_train_resolve.py:838: AssertionError
    E       AssertionError: Change folder: .sdlc/work/002-second. Worktree: <tmp>/pytest-of-<user>/pytest-6757/test_a_split_files_conflict_ca1/host/.claude/worktrees/002-second. A landing tr
    E         - 001-first: 001 — first. Its spec: `git show 1366efa324598eb041aad0133aac2d9aca0f78ba:.sdlc/work/001-first/intent.md`; its diff: `git show 1366efa324598eb041aad0133aac2d9aca0f78ba`.
    E         - 002-second (this change): 002 — second. Its spec: `git show 1c05995abaa3e2c9b005cd15c327dca67f967e8a:.sdlc/work/002-second/intent.md`; its diff: `git show 1c05995abaa3e2c9b005cd15c327dca67f967e8a`.

### Call 49

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_train_resolve.py"); s=p.read_text()
    s=s.replace('assert "lines moved out of old.txt" in prompt and "new.txt" in prompt, prompt','assert "Lines moved out of old.txt by a commit on one side went to new.txt" in prompt, prompt')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_train_resolve.py -k "split_files_conflict" 2>&1 | grep -E "^E  |passed|failed|Error" | head
Exit: 0
Stages: 0 0 0
Output:
    2 passed, 38 deselected in 4.06s

### Call 50

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; uv run --group dev pytest -q -p no:randomly tests/test_land_base.py -k "clears_only_what or keeps_an_edit_a_reviewed or put_back_changes_unreviewed" 2>&1 | grep -E "^E  .*Error|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: it opened on an edit no review read
    E       AssertionError: opened on the edit
    E       AssertionError: a reviewed round that opened on round 2's unread edit
    3 failed, 79 deselected in 3.91s

### Call 51

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; uv run --group dev pytest -q -p no:randomly tests/test_land_base.py -k "clears_only_what or keeps_an_edit_a_reviewed" 2>&1 | grep -E "^E  .*Error|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: another file
    E       AssertionError: opened on the edit
    2 failed, 80 deselected in 1.12s

### Call 52

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; uv run --group dev pytest -q -p no:randomly tests/test_land_base.py -k "clears_only_what" 2>&1 | grep -E "^E  .*Error|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: a round whose opening tree won't read clears nothing
    1 failed, 81 deselected in 0.81s

### Call 53

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; uv run --group dev pytest -q -p no:randomly tests/test_patch_round.py -k "third_red_gate_whatever" 2>&1 | grep -E "^E  .*Error|^E  .*assert|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'next': 'gate', 'why': None, ...}
    E       assert ('gate', None) == ('stop', 'the... red 3 times')
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'next': 'check', 'why': None, ...}
    E       assert ('check', None) == ('stop', 'the... red 3 times')
    2 failed, 56 deselected in 2.64s

### Call 54

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; sed -n 512,522p plugins/factory/scripts/patch_round.py; sed -n 602,612p plugins/factory/scripts/patch_round.py
Exit: 0
Output:
            return {**out, "next": "gate"}
        if last["verdict"] != "PASS":
            # The gate's own record bounds the round before the fixes file, which nothing vouches for.
            if len(attempts) > factory.PATCH_FIXES:
                return stop(f"the gate was red {len(attempts)} times")
            if patch_fixes(folder, k) >= len(attempts):
                return {**out, "next": "gate"}
            return {**out, "next": "fix"}
        if last["build"] != built:
        last = attempts[-1] if attempts else None
        # The upper round of a pair is gated at the tip, never by a round gate of its own (614 R6).
        tip = ask["paired_below"] is not None
        if not tip and last and last["verdict"] != "PASS":
            if len(attempts) > factory.PATCH_FIXES:
                return stop(f"the gate was red {len(attempts)} times")
            if patch_fixes(folder, k) < len(attempts):
                return {**out, "next": "fix"}
        gate_due = not tip and (last is None or last["verdict"] != "PASS" or last["build"] != built)
        if gate_due or missing:
            return {**out, "next": "check", "gate": gate_due}

### Call 55

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; uv run --group dev pytest -q -p no:randomly tests/test_train_resolve.py -k "split_files_conflict" 2>&1 | grep -E "^E  .*Error|^E   *assert|passed|failed" | cut -c1-200
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [] == [('old.txt', ['new.txt'])]
    E       AssertionError: assert [] == [('old.txt', ['new.txt'])]
    2 failed, 38 deselected in 3.27s

### Call 56

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; uv run --group dev pytest -q -p no:randomly tests/test_train_resolve.py -k "split_files_conflict" 2>&1 | grep -E "^E  .*Error|^E   *assert|passed|failed" | cut -c1-220
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: {'state': 'refused', 'refusals': ['edited outside its conflicted files: README.md, new.txt']}
    E           assert ('README.md' in 'edited outside its conflicted files: README.md, new.txt' and 'new.txt' not in 'edited outs....md, new.txt'
    E           AssertionError: {'state': 'refused', 'refusals': ['edited outside its conflicted files: README.md, new.txt']}
    E           assert ('README.md' in 'edited outside its conflicted files: README.md, new.txt' and 'new.txt' not in 'edited outs....md, new.txt'
    2 failed, 38 deselected in 3.74s

### Call 57

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; grep -n 'SPLIT_LINE_RE = \|SPLIT_LINES_MIN = ' plugins/factory/scripts/factory.py
Exit: 0
Output:
    14288:SPLIT_LINE_RE = re.compile(r"\w\w")
    14289:SPLIT_LINES_MIN = 3

### Call 58

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; uv run --group dev pytest -q -p no:randomly tests/test_train_resolve.py -k "split_files_conflict" 2>&1 | grep -E "^E  .*Error|^E   *assert|passed|failed" | cut -c1-200
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [('old.txt', ..., 'new.txt'])] == [('old.txt', ['new.txt'])]
    E       AssertionError: assert [('old.txt', ..., 'new.txt'])] == [('old.txt', ['new.txt'])]
    2 failed, 38 deselected in 3.23s

### Call 59

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; uv run --group dev pytest -q -p no:randomly tests/test_train_resolve.py -k "split_files_conflict" 2>&1 | grep -E "^E  .*Error|^E   *assert|passed|failed" | cut -c1-200
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [('old.txt', ..., 'new.txt'])] == [('old.txt', ['new.txt'])]
    E       AssertionError: assert [('old.txt', ..., 'new.txt'])] == [('old.txt', ['new.txt'])]
    2 failed, 38 deselected in 3.40s

### Call 60

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; uv run --group dev pytest -q -n 8 tests/test_train_resolve.py tests/test_land_base.py tests/test_patch_round.py tests/test_prompts.py tests/test_land.py tests/test_train_patch.py tests/test_resolve.py tests/test_modules.py tests/test_git_reads.py 2>&1 | tail -15; git diff --stat
Exit: 0
Output:
    tests/test_modules.py:1526: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[train-resolve]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[train-resolve-deleted]
    FAILED tests/test_prompts.py::test_every_prompt_part_is_rendered - AssertionE...
    FAILED tests/test_prompts.py::test_a_crlf_prompt_file_gives_the_same_prompt
    FAILED tests/test_prompts.py::test_every_shell_role_s_prompt_says_how_to_run_the_old_code
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]
    6 failed, 690 passed in 105.32s (0:01:45)
     plugins/factory/agents/resolver.md       |   4 ++
     plugins/factory/prompts/train-resolve.md |   4 ++
     plugins/factory/scripts/factory.py       |  75 ++++++++++++++++++++-
     plugins/factory/scripts/landing.py       | 111 ++++++++++++++++++++++++-------
     plugins/factory/scripts/patch_round.py   |  10 +--
     plugins/factory/scripts/train.py         |   8 ++-
     tests/test_land_base.py                  |  71 +++++++++++++++++++-
     tests/test_patch_round.py                |  30 +++++++++
     tests/test_train_resolve.py              |  71 ++++++++++++++++++++
     9 files changed, 348 insertions(+), 36 deletions(-)

### Call 61

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; uv run --group dev pytest -q -p no:randomly tests/test_prompts.py -k "recorded_copy and train-resolve or every_prompt_part_is_rendered or crlf or old_code" 2>&1 | grep -E "^E  " | cut -c1-300 | head -30; grep -n "recorded\|RECORDED\|regen\|--update" tests/test_prompts.py | head -20
Exit: 0
Stages: 0 0
Output:
    1:"""The factory's agent prompts: every task's prompt, on fixtures, is the text in its recorded copy,
    3:change since has re-recorded it, and a prompt file that doesn't match what the script fills is
    6:The recorded copies in `tests/prompts/` are snapshots: re-recorded (`SDLC_RECORD_PROMPTS=1`)
    7:whenever a prompt is meant to change, and reviewed in the diff, since a recorded run fails after
    10:copy recorded from changed code that differs from the base's output fails there. Each case calls
    31:RECORDED = Path(__file__).resolve().parent / "prompts"
    110:        mp.setattr(factory, "recorded_closes", lambda folder: [])
    533:               "recorded": False, "train": False, **said}  # fmt: skip
    779:def _check_recorded(told: str, path: Path, record: bool) -> None:
    780:    """`told` against its recorded copy at `path`; with `record`, the copy written from `told`
    781:    first and the test failed, so a recorded run never reads as a passing one: the new copy is
    786:        pytest.fail(f"recorded {path.name}: review it in the diff, then run again unrecorded")
    791:def test_every_prompt_matches_its_recorded_copy(name, tmp_path, monkeypatch) -> None:
    792:    """164 R2, R3: each task's prompt, and each branch of it, byte for byte the recorded copy."""
    795:    _check_recorded(told, RECORDED / f"{name}.txt", record)
    798:def test_a_recorded_copy_fails_the_run_that_wrote_it(tmp_path) -> None:
    799:    """502 R14: record mode writes the copy and then fails, saying so; unrecorded, a copy that
    802:    with pytest.raises(pytest.fail.Exception, match="recorded case.txt: review it in the diff"):
    803:        _check_recorded("the prompt\n", path, True)
    805:    _check_recorded("the prompt\n", path, False)

### Call 62

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; grep -n "rebase-merge\|deleted_sides\|train-resolve" tests/test_prompts.py | head -20
Exit: 0
Stages: 0 0
Output:
    113:        mp.setattr(factory, "deleted_sides", lambda root: [])
    401:    c.mp.setattr(factory, "deleted_sides", lambda root: [deleted])
    402:    return c.land("train-resolve", "resolver")
    714:    "train-resolve": lambda c: c.land("train-resolve", "resolver"),
    715:    "train-resolve-deleted": _train_resolve_deleted,
    1023:    for name in ("build-restart-reconsider-words", "arbitrate", "train-resolve"):

### Call 63

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; sed -n 100,120p tests/test_prompts.py; sed -n 385,405p tests/test_prompts.py; grep -n "def test_every_prompt_part_is_rendered" -A30 tests/test_prompts.py | head -40
Exit: 0
Stages: 0 0
Output:
    879-    monkeypatch.setattr(factory, "prompt_part", spy)
    880-    for name in CASES:
    881-        _render(name, tmp_path, monkeypatch)
    882-    declared = {(f, p) for f, parts in factory.PROMPT_PARTS.items() for p in parts}
    883-    assert declared - seen == set()
    884-    stems = sorted([*factory.PROMPT_PARTS, *factory.SESSION_PROMPTS])
    885-    assert sorted(p.stem for p in PROMPTS.glob("*.md")) == stems
    886-    assert "orienting" in factory.SESSION_PROMPTS
    887-    assert not set(factory.SESSION_PROMPTS) & set(factory.PROMPT_PARTS)
    888-    for name in factory.PROMPT_PARTS:
    889-        assert not isinstance(factory._prompt_file(name), str), name
    890-
    891-
    892-def _doctored(tmp_path: Path, monkeypatch, name: str, old: str, new: str) -> None:
    893-    """A copy of the prompts folder with `old` in `name`'s file replaced by `new`, read in place
    894-    of the plugin's own."""
    895-    copy = tmp_path / "prompts"
    896-    shutil.copytree(PROMPTS, copy)
    897-    path = copy / f"{name}.md"
    898-    text = path.read_text(encoding="utf-8")

### Call 64

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_prompts.py"); s=p.read_text()
    old='        mp.setattr(factory, "deleted_sides", lambda root: [])\n'
    assert s.count(old)==1
    s=s.replace(old, old+'        mp.setattr(factory, "split_sides", lambda root: [])\n')
    old='''def _resolve(c: Case, gone: bool) -> str:'''
    new='''def _train_resolve_split(c: Case) -> str:
        """761: a conflict in src/a.py, whose lines one side moved into src/a_moved.py."""
        split = {"path": "src/a.py", "moved": ["src/a_moved.py"]}
        c.mp.setattr(factory, "split_sides", lambda root: [split])
        return c.land("train-resolve", "resolver")


    def _resolve(c: Case, gone: bool) -> str:'''
    assert s.count(old)==1; s=s.replace(old,new)
    old='    "train-resolve-deleted": _train_resolve_deleted,\n'
    assert s.count(old)==1; s=s.replace(old, old+'    "train-resolve-split": _train_resolve_split,\n')
    p.write_text(s)
    EOF
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q -p no:randomly tests/test_prompts.py -k "recorded_copy and train-resolve" 2>&1 | tail -4; git status --short tests/prompts; git diff tests/prompts | head -30; cat tests/prompts/train-resolve-split.txt | head -20
Exit: 0
Stages: 0 0
Output:
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[train-resolve]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[train-resolve-deleted]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[train-resolve-split]
    3 failed, 118 deselected in 0.14s
    ?? tests/prompts/train-resolve-split.txt
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. A landing train stacks 3 changes on main in this order, and stacking 008-reopen-drafts onto the change before it conflicts in: src/a.py, src/b.py. Resolve each so every change i
    - 007-keep-tabs: 007 — Keep tabs. Its spec: `git show 7777777:.sdlc/work/007-keep-tabs/spec.md`; its diff: `git show 7777777`.
    - 008-reopen-drafts (this change): 008 — Reopen saved drafts. Its spec: `git show 8888888:.sdlc/work/008-reopen-drafts/spec.md`; its diff: `git show 8888888`.
    - 009-trim-logs: 009 — Trim. Its spec: `git show 9999999:.sdlc/work/009-trim-logs/intent.md`; its diff: `git show 9999999`.

    A full run of the suite, when you want one, is `uv run --quiet --script <factory-script> check 008`: it waits for a gate slot.

### Call 65

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; uv run --group dev pytest -q -n 8 tests/test_prompts.py tests/test_modules.py tests/test_windows.py tests/test_git_reads.py 2>&1 | tail -5; uv run --group dev pytest -q -p no:randomly tests/test_train_resolve.py -k split 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    tests/test_git_reads.py:317: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_git_reads.py::test_every_child_process_empties_the_memo - A...
    1 failed, 846 passed in 8.13s
    2 passed, 38 deselected in 4.31s

### Call 66

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; uv run --group dev pytest -q -p no:randomly tests/test_git_reads.py -k every_child_process_empties 2>&1 | grep -E "^E  " | head; sed -n 280,320p tests/test_git_reads.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_every_child_process_empties_the_memo() -> None:
        """385 R2: every function in the factory's scripts that starts a process empties the memo,
        but the memo's runners and those `NO_REF_MOVES` names with the reason its process can't move
        a ref; each of those still starts one."""
        functions = _functions()
        starts = {"subprocess.run", "subprocess.Popen"}
        wrong = [
            f"{file}:{name}"
            for (file, name), calls in functions.items()
            if calls & starts
            and not _forgets(calls)
            and (file, name) not in RUNNERS | set(NO_REF_MOVES)
        ]
        assert wrong == [], f"a child process the memo isn't emptied for: {wrong}"
        stale = [k for k in RUNNERS | set(NO_REF_MOVES) if not functions.get(k, set()) & starts]
        assert stale == [], f"named, but starts no process: {stale}"
        # A child that runs beside this process (`Popen`) empties it again once it has ended: a forget

### Call 67

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; grep -n "NO_REF_MOVES = " -A12 tests/test_git_reads.py; grep -n "deleted_sides\|_conflicted" tests/test_git_reads.py
Exit: 0
Output:
    205:NO_REF_MOVES = {
    206-    ("factory.py", "_claude_version"): "`claude --version` prints a number",
    207-    ("factory.py", "live_sessions"): "`claude agents --json` lists the machine's sessions, no git",
    208-    ("factory.py", "_shell_parses"): "`<shell> -n` reads an agent's command and runs nothing",
    209-    ("machine_pool.py", "memory_pressure"): "the platform's memory-pressure reader, no git",
    210-    ("machine_pool.py", "memory_figures"): "the platform's memory figures (464), no git",
    211-    ("machine_pool.py", "process_list"): "`ps`, the process list under pressure (468), no git",
    212-    ("factory.py", "_stop"): "`taskkill`, ending the dev server `shots` started",
    213-    ("landing.py", "_kill_group"): "`taskkill`, ending a timed-out probe",
    214-    ("factory.py", "_kill_group"): "`taskkill`, ending a timed-out check or setup (458)",
    215-    ("factory.py", "_hand_digests"): "`hash-object --stdin-paths`, no `-w`: writes no object",
    216-    ("factory.py", "_conflicted"): "`diff --diff-filter=U`, a read of the index",
    217-    ("factory.py", "deleted_sides"): "`ls-files --stage`, a read of the index",
    216:    ("factory.py", "_conflicted"): "`diff --diff-filter=U`, a read of the index",
    217:    ("factory.py", "deleted_sides"): "`ls-files --stage`, a read of the index",

### Call 68

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; uv run --group dev pytest -q -n 8 tests/test_git_reads.py tests/test_windows.py 2>&1 | tail -2; uv run --group dev ruff check plugins tests && uv run --group dev ruff format --check plugins tests
Exit: 1
Output:
    ...........................................................              [100%]
    491 passed in 5.53s
    E501 Line too long (102 > 100)
        --> plugins/factory/scripts/landing.py:1277:101
         |
    1275 |         record = factory.patch_path(folder, k, "snapshot")
    1276 |         ask = asks.get(k)
    1277 |         if not _patch_reviewed(folder, k) or ask is None or not factory.vouched(root, folder, record):
         |                                                                                                     ^^
    1278 |             continue
    1279 |         snap = factory.read_snapshot_file(record) or {}
         |

    Found 1 error.

### Call 69

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; uv run --group dev ruff check plugins tests && uv run --group dev ruff format --check plugins tests 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    307 files already formatted

### Call 70

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; git grep -n -i "modify/delete\|deleted_sides\|changed since its last review\|REVIEWED: yes\|reviewed patch round\|patch-<k>.fixes\|third red gate\|PATCH_FIXES" -- README.md docs plugins/factory/README.md plugins/factory/scripts/*.py | grep -v "^plugins/factory/scripts/.*:[0-9]*:\s*#" | cut -c1-220 | head -40
Exit: 0
Stages: 0 0 0 0
Output:
    plugins/factory/scripts/landing.py:3003:    writes them, the paths changed since its last review (`unreviewed`, None when there is no
    plugins/factory/scripts/landing.py:3053:        paragraphs.append(f"Changed since its last review: {', '.join(unreviewed)}")
    plugins/factory/scripts/patch_round.py:14:round check on the round's own paths, a red gate back to the builder up to `PATCH_FIXES` times, a
    plugins/factory/scripts/patch_round.py:25:and record path the round reads (`PATCH_FIXES`, `PATCH_STEPS`, `NO_PATCH_AUTOPILOT` …) and the
    plugins/factory/scripts/patch_round.py:199:def patch_fixes(folder: Path, k: int) -> int:
    plugins/factory/scripts/patch_round.py:200:    """How many times patch round `k`'s builder was sent its red gate (`build/patch-<k>.fixes`)."""
    plugins/factory/scripts/patch_round.py:359:        f"{gate} gates it (up to {factory.PATCH_FIXES} fixes), {review}, the decision and the "
    plugins/factory/scripts/patch_round.py:381:        f"Gate: {check or 'none'}, on the round's own paths, up to {factory.PATCH_FIXES} fixes",
    plugins/factory/scripts/patch_round.py:455:    build as it stands; `fix` after a red attempt, at most `PATCH_FIXES` times; `review` while a
    plugins/factory/scripts/patch_round.py:463:    unvouched record, a reply still unread after its mend, a third red gate, or a review that asked
    plugins/factory/scripts/patch_round.py:517:        if len(attempts) > factory.PATCH_FIXES:
    plugins/factory/scripts/patch_round.py:519:        if patch_fixes(folder, k) >= len(attempts):
    plugins/factory/scripts/patch_round.py:575:    most `PATCH_FIXES` times; `check` while the gate hasn't passed on the build as it stands or a
    plugins/factory/scripts/patch_round.py:606:        if len(attempts) > factory.PATCH_FIXES:
    plugins/factory/scripts/patch_round.py:608:        if patch_fixes(folder, k) < len(attempts):
    plugins/factory/scripts/train.py:4351:    stage-3 ids, every path has both sides (no modify/delete), and every result blob is still in
    plugins/factory/scripts/train.py:4402:    or not) is one side of a modify/delete (`factory.deleted_sides()`, which reads one whose
    plugins/factory/scripts/train.py:4404:    them, the files a modify/delete's deleting commit added or changed (`carried` when their text
    plugins/factory/scripts/train.py:4516:    sides = factory.deleted_sides(root)
    plugins/factory/scripts/train.py:4547:        why = f"deleted {listed}, which no modify/delete conflict lets go"

### Call 71

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; sed -n 4390,4415p plugins/factory/scripts/train.py; git grep -n -i "deleted file\|content went\|where the content\|was reviewed\|reviewed round\|unreviewed\b" -- plugins/factory/README.md docs | cut -c1-240 | head -20
Exit: 0
Stages: 0 0 0
Output:
        clean; on a second conflict it aborts, which takes the staged marker with it.
        Every git step is this script's: the resolver, or the builder, only edits the files it is
        given. A conflicted register loses, before it is staged, every entry the landing deleted from
        it, whatever the agent kept: the change's `idea:` and `fixes:` entries and the nits it retired,
        each by id (`dropped`). The marker reads `land-<n>`, the round under way, then the files. It is
    docs/REFERENCE.md:525:refused, and asked about again, never pushed unreviewed. It refuses a local base branch ahead of the
    docs/REFERENCE.md:3307:before the line is in `missing_because` as `depth not recorded`, never light. `unreviewed`: over
    docs/REFERENCE.md:3309:`unreviewed=` is a count above 0 (`with_paths`, and `paths`, their sum), `unknown`, or 0
    docs/REFERENCE.md:3310:(`none`); a landing from before the field is missing, `unreviewed not recorded`. Mends aren't
    docs/REFERENCE.md:3313:gates, the landing and the waits for the machine, and its *Quality* section the red gates, depth and unreviewed landings, with
    docs/REFERENCE.md:3377:gates, depth and unreviewed landings), the host's *Indicators*, *Autonomy*, *Cost*, *Spend* and
    docs/REFERENCE.md:3628:`Sdlc-Landed: by=person unreviewed=<n>`, or `unreviewed=unknown` when the run left no snapshot to
    docs/REFERENCE.md:3632:before any `unreviewed=`; a landing without them shipped the approver's impact. A change the
    docs/REFERENCE.md:3646:the unreviewed count to `Sdlc-Totals` as `unreviewed=`, beside `auto=`, on a landed change whose
    docs/RETRO-SCORECARD.md:202:  paths no review read (`Sdlc-Landed … unreviewed=n`), and changes to irreversible paths.
    docs/RETRO-SCORECARD.md:208:  (`pipeline.unreviewed`) and security findings (`bugs.review_sources.security`) are.
    plugins/factory/README.md:408:  the last review round any other way is a signal, and the commit says so (`unreviewed=<n>`).
    plugins/factory/README.md:1115:steps a patch round. A done round's `BUILT` lines count; a round that reads as unreviewed leaves
    plugins/factory/README.md:1116:its paths in the landing's `unreviewed` signal, on a change a train put back too, until its landing
    plugins/factory/README.md:1882:unreviewed = 2

### Call 72

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; sed -n 400,412p plugins/factory/README.md; sed -n 1108,1122p plugins/factory/README.md; git grep -n -i "modify/delete\|deleted by\|delete conflict" -- plugins/factory/README.md docs | cut -c1-240
Exit: 0
Stages: 0 0
Output:
      One approval covers the batch, and it **passes itself when no change in it carries a risk
      signal** (a sensitive or irreversible path, `impact: breaking`, an ESCALATE, an open or assumed
      decision, a finding no person has read, a default the approver settled, an issue someone filed, a resolved conflict no reviewer
      has seen, a path no review read, what the build doesn't follow yet (an answer, changes the last
    none did (your words alone, a carried fix, a builder's or an approver's question); a round that
    changes nothing outside the change folders is never reviewed (651). Then
    `patch-verdicts --record` ends it, `done` or `stop`. No arbiter runs: changes a reviewer asks for
    stop the round, and the next one offers them as kept. A kept line is offered to every round until
    one that names it is done, so the round after one that stopped may find some already built, and
    its report says so. No approver runs either: `decision.md`,
    `spec.md`, the stage and every archived decision stay as they were, and autopilot never opens or
    steps a patch round. A done round's `BUILT` lines count; a round that reads as unreviewed leaves
    its paths in the landing's `unreviewed` signal, on a change a train put back too, until its landing
    commit takes them in. The landing then commits the patch with the rest
    of the change, or, for a change a train put back, amends it into the landing commit. A round
    done before its first landing goes into that landing's own commit, with its `Patched
    (patch-<k>): …` paragraph and its `build/patch-<k>.amended` record, so one `land` takes it and
    the train stacks it next. A round is in the commit only once that commit holds its record, so an
    amend git refused, or one cut short, is made by the next `land`. A file untracked outside the change
    docs/REFERENCE.md:713:merged branches deleted by GitHub, and `commands.land_deploy` unset where your CI deploys on a merge.

### Call 73

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; grep -n -i "resolver\b.*edit\|one side deleted\|deleting commit\|content went\|its conflicted files" plugins/factory/README.md docs/*.md | cut -c1-260
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:1358:Only the builder and the resolver edit, the resolver only the files a conflict names:

### Call 74

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; sed -n 1355,1364p plugins/factory/README.md
Exit: 0
Output:
    | `marshal` | rules on a landing train's order, its repeated failures and a red tip's fault, for the script to check and act on | no |
    | `approver` | READY or ESCALATE, for the person at ship | no |

    Only the builder and the resolver edit, the resolver only the files a conflict names:
    `factory.py resolve --continue` refuses a resolution that changed any other file. The others
    return text, and the skill writes it to the change's folder.

    A session that fails (it exits non-zero, ends without its result line, or gives no reply) files
    no reply, since a reply cut off mid-way could read as finished, and is reported, never retried.
    A failed build is the one way on that keeps its work (643): the next `agent <NNN> --task build`

### Call 75

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/README.md"); s=p.read_text()
    old="""Only the builder and the resolver edit, the resolver only the files a conflict names:
    `factory.py resolve --continue` refuses a resolution that changed any other file."""
    new="""Only the builder and the resolver edit, the resolver only the files a conflict names, and the
    files the content of a deleted file or the lines moved out of a split one went to, which the
    prompt names too: `factory.py resolve --continue` refuses a resolution that changed any other
    file."""
    assert s.count(old)==1; s=s.replace(old,new)
    old="""steps a patch round. A done round's `BUILT` lines count; a round that reads as unreviewed leaves
    its paths in the landing's `unreviewed` signal, on a change a train put back too, until its landing
    commit takes them in."""
    new="""steps a patch round. A done round's `BUILT` lines count; a round that reads as unreviewed leaves
    its paths in the landing's `unreviewed` signal, on a change a train put back too, until its landing
    commit takes them in. A reviewed round clears only the paths it changed, and only where it opened
    on content a review had read: a path edited by hand, or by an unreviewed round, before it stays
    in the signal, since its reviewers read only what it changed."""
    assert s.count(old)==1; s=s.replace(old,new)
    p.write_text(s)
    EOF
    git diff --stat
Exit: 0
Output:
     plugins/factory/README.md                |  10 ++-
     plugins/factory/agents/resolver.md       |   4 ++
     plugins/factory/prompts/train-resolve.md |   4 ++
     plugins/factory/scripts/factory.py       |  78 ++++++++++++++++++++-
     plugins/factory/scripts/landing.py       | 113 ++++++++++++++++++++++++-------
     plugins/factory/scripts/patch_round.py   |  10 +--
     plugins/factory/scripts/train.py         |   8 ++-
     tests/test_git_reads.py                  |   1 +
     tests/test_land_base.py                  |  71 ++++++++++++++++++-
     tests/test_patch_round.py                |  30 ++++++++
     tests/test_prompts.py                    |   9 +++
     tests/test_train_resolve.py              |  71 +++++++++++++++++++
     12 files changed, 370 insertions(+), 39 deletions(-)

### Call 76

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 761 2>&1 | tail -30
Exit: 0
Stages: 0 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 77

Command:
    cd <path-to-clone>/.claude/worktrees/761-a-landing-knows-what-was-reviewed-and-what-moved; uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 761 2>&1 | grep -E "passed|failed|error|exit|already" | head
Exit: 0
Stages: 0 0 0
Output:
    761-a-landing-knows-what-was-reviewed-and-what-moved: this code already passed an earlier check (2026-12-31T00:04:59Z), which the round's snapshot takes as its gate; nothing ran

