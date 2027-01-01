# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f5910e2a-9584-4577-beb7-a41bb9e5538a
Task: rework

### Call 1

Command:
    cat .sdlc/work/814-one-reading-of-who-made-each-edit/reviews/round-1/verified.md | head -40; grep -n "D[0-9]" .sdlc/work/814-one-reading-of-who-made-each-edit/decisions.md | head -20
Exit: 0
Stages: 0 0
Output:
    I weighed the five code changes in round 1. I kept one (C2) and dropped four.

    - DROPPED: code: C1: spec: plugins/factory/scripts/landing.py:3680: at `stage: test`, `_ship_args()` adds an `after` path, which a put-back refuses — R8 tells `_ship_args()` to add what the reading puts in `owned` or `after`. The old code d
    - KEPT: code: C2: important: plugins/factory/scripts/landing.py:3548: at `stage: test`, an unread `round_owners()` (None) makes a done round's untracked file a stray. The refusal then carries `UNSNAPPED`'s "remove each" and gives the wrong
    - DROPPED: code: C3: spec: plugins/factory/scripts/round_edits.py:148: on a put-back, a file untracked before round k opened that k then changed is worded "remove each" — R6 asks for exactly this. Its put-back case is refused "in `UNMADE_SA
    - DROPPED: code: C4: minor: plugins/factory/scripts/round_edits.py:200: an earlier unamended round that won't read leaves `round_paths()` None, so a pair is set aside with `shared: []` — this is the designed doubt path (`_pair_step()`: "non
    - DROPPED: code: C5: false: plugins/factory/scripts/train.py:1810: `trees[name]` raises KeyError for a missing worktree — the only caller already has both entries. It reaches `_pair_step()` only after `trees.get(name)` is non-None (line 140

    ## Notes

    I ran nothing but reads: the spec, `round_edits.py`, and the diffs and the old code of `_ship_args()`, `_patch_strays()` and `_patch_wrote()` at HEAD. I also read `_land_step()`, `_patch_item()`, `_patch_plan()`, `_amend_patch()`, `unmade_s

    Two things I'm unsure of:
    - **C1:** R4's line "takes the path in or refuses it, on both paths" reads against R8's explicit `after`. I followed R8, the narrower requirement, since it names this very reader and the edit is named unreviewed before the yes. If the perso
    - **C2:** I didn't run a test to confirm the wrong wording. The code shows it directly: owners None gives an empty `made` set, so the round's untracked file is a stray refused with `UNSNAPPED`.
    3:- [ ] D1 (builder round 1, default): Cut the heat indicator's per-file rows (`TOP` in `.sdlc/function-heat.py`) from 7 to 6 so the new file fits the retrospective's evidence limit. Going ahead with 6 unless told otherwise.
    9:- [ ] D2 (builder round 1, default): Apply R6's rule to a stopped or set-aside round's handed-on edits too: a file there before that round opened, which no earlier round made, isn't handed on. Going ahead unless told otherwise.
    14:- [ ] D3 (code round 1, default): D2 applies R6's "there before it opened" rule to rounds that ended unfinished as well. The spec's words cover done rounds only. I'd keep D2's reading.

### Call 2

Command:
    grep -n "def test_a_round_tree_git_cant_read_is_never_clean" -B3 -A30 tests/test_land_base.py
Exit: 0
Output:
    2678-        text = f"STOP\nWHY: red\nSTOP-TREE: {'e' * 40}\n"
    2679-        factory._vouch(tree, folder, stop, text)
    2680-        stop.write_text(text, encoding="utf-8", newline="\n")
    2681-        _open_round(tree, 2)
    2682-        _end_round(tree, 2)
    2683-    else:
    2684-        _treeless(tree, 1, "e" * 40)
    2685-    assert factory.round_edits.round_owners(tree, folder) is None
    2686-    signals, out = _signals(root, capsys)
    2687-    assert out["clear"] is False and any("unread" in s for s in signals), signals
    2688-    head = _git(tree, "rev-parse", "HEAD")
    2689-    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    2690-    assert code == 1 and out["refusals"], out
    2691-    assert _git(tree, "rev-parse", "HEAD") == head
    2692-
    2693-
    2694-def _owned_apart(root: Path, tree: Path, case: str) -> None:
    2695-    """Change `tree` (landed, `_landed()`) left with the edit `case` names, its rounds owning it
    2696-    not: an edit after a round to a file it never changed (R3), one to a path it changed (R4),
    2697-    or a stopped round's edit a later round took in (R6)."""

### Call 3

Command:
    grep -n "def _land_refused" -A16 plugins/factory/scripts/landing.py
Exit: 0
Output:
    151:def _land_refused(root: Path, folder: Path, out: dict, why: str, plain: str | None = None) -> int:
    152-    """A refusal that stops a landing under way: recorded as its `stop`, then emitted. `plain`
    153-    is what the board shows first when `why` is a tool's raw output: what failed and what to do;
    154-    the raw words are recorded under it, and are the refusal in the output. A train that names
    155-    the change is told (`_train_fail()`), and ejects it; unless git's lock was the cause
    156-    (`GIT_LOCK_RE`), which is no fault of the change's: then `plain` names the lock, and the way
    157-    on is a rerun (268)."""
    158-    locked = bool(GIT_LOCK_RE.search(why))
    159-    plain = LOCK_PLAIN if locked else plain
    160-    factory._record_land(root, folder, "stop", [plain, why] if plain and plain != why else [why])
    161-    if not locked:
    162-        factory.train._train_fail(root, folder, plain or why)
    163-    return factory.emit({**out, "state": "refused", "refusals": [why]}, 1)
    164-
    165-
    166-def forged_records(root: Path, folder: Path) -> list[str]:
    167-    """The records in change `folder` (`factory.RECORD_GLOBS`) the script didn't write

### Call 4

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land_base.py::test_a_round_tree_git_cant_read_is_never_clean 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: []
    E       assert (True is False)
    E       AssertionError: ['changed since its last review: kept.txt']
    E       assert (False is False and False)
    E        +  where False = any(<generator object test_a_round_tree_git_cant_read_is_never_clean.<locals>.<genexpr> at 0x108882f60>)
    2 failed, 2 passed in 4.54s

### Call 5

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land_base.py::test_a_round_tree_git_cant_read_is_never_clean 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: {'change': '001-pruned', 'state': 'refused', 'refusals': ["untracked outside the change's folder, not in the build's snapshot: kept.txt"], 'filed_nits': []}
    E           assert ['untracked o...ot: kept.txt'] == ["git couldn'...nd's records"]
    E
    E             At index 0 diff: "untracked outside the change's folder, not in the build's snapshot: kept.txt" != "git couldn't read its worktree's status or a patch round's records"
    E             Use -v to get more diff
    E           AssertionError: {'change': '001-pruned', 'state': 'refused', 'refusals': ["untracked outside the change's folder, not in the build's snapshot: kept.txt"], 'filed_nits': []}
    E           assert ['untracked o...ot: kept.txt'] == ["git couldn'...nd's records"]
    E

### Call 6

Command:
    grep -n "git couldn't read its worktree's status or a patch round's records" plugins/factory/scripts/*.py; sed -n 3540,3552p plugins/factory/scripts/landing.py; sed -n 3596,3606p plugins/factory/scripts/landing.py
Exit: 0
Output:
                why = f"its skills' cases haven't run: run factory.py cases {num}"
                return factory.emit({**out, "refusals": [why]}, 1)
            # Which patch round made each edit, read once, before the first write, for the untracked
            # files ship adds and each round's paths (814 R8).
            owners = factory.round_edits.round_owners(root, folder)
            flags, why, plain = _ship_args(root, folder, owners)
            if why:
                return _land_refused(root, folder, out, why, plain)
            # A patch round done before this first commit goes into it, its record and paragraph with
            # Shipped, but its commit never made: ship again (a rerun is harmless) and commit what
            # the first run would have. Its disposals and impact ran before ship stamped it; its
            # checks must have passed on it as it stands, an edit since included (316).
            if "accept" in ready_["before"]:
                refusal = ACCEPT_FIRST.format(id=folder.name.split("-")[0])
                return factory.emit({**out, "refusals": [refusal]}, 1)
            flags, why, plain = _ship_args(root, folder, factory.round_edits.round_owners(root, folder))
            if why:
                return _land_refused(root, folder, out, why, plain)
            factory._record_land(root, folder, "ship")
            code, _, said = factory._sdlc(["ship", folder.name, *flags], root, pinned=True)

### Call 7

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old[:120], s.count(old))
        s = s.replace(old, new)
    rep('''# What names an edit on a put-back change that none of its patch rounds made (780).''',
        '''# Why the landing refuses while which patch round made each edit won't read (789 R8, 814): never
    # a stray's words, which would have the person remove a round's own file.
    ROUNDS_UNREAD = "git couldn't read its worktree's status or a patch round's records"
    # What names an edit on a put-back change that none of its patch rounds made (780).''')
    rep('''        return "git couldn't read its worktree's status or a patch round's records"''',
        '''        return ROUNDS_UNREAD''', 2)
    rep('''        # Which patch round made each edit, read once, before the first write, for the untracked
            # files ship adds and each round's paths (814 R8).
            owners = factory.round_edits.round_owners(root, folder)
            flags, why, plain = _ship_args(root, folder, owners)''',
    '''        # Which patch round made each edit, read once, before the first write, for the untracked
            # files ship adds and each round's paths (814 R8); unread, refused as unread before a
            # round's own file could read as a stray.
            if (owners := factory.round_edits.round_owners(root, folder)) is None:
                return _land_refused(root, folder, out, ROUNDS_UNREAD, None)
            flags, why, plain = _ship_args(root, folder, owners)''')
    rep('''        flags, why, plain = _ship_args(root, folder, factory.round_edits.round_owners(root, folder))
            if why:''', '''        if (owners := factory.round_edits.round_owners(root, folder)) is None:
                return _land_refused(root, folder, out, ROUNDS_UNREAD, None)
            flags, why, plain = _ship_args(root, folder, owners)
            if why:''')
    p.write_text(s)
    EOF
    grep -n "ROUNDS_UNREAD\|^UNMADE_SAID" plugins/factory/scripts/landing.py
Exit: 0
Output:
    3550:            return _land_refused(root, folder, out, ROUNDS_UNREAD, None)
    3605:            return _land_refused(root, folder, out, ROUNDS_UNREAD, None)
    3802:ROUNDS_UNREAD = "git couldn't read its worktree's status or a patch round's records"
    3804:UNMADE_SAID = "uncommitted outside its folder, made by none of its patch rounds"
    3844:        return ROUNDS_UNREAD
    4003:        return ROUNDS_UNREAD

### Call 8

Command:
    uv run --group dev ruff format plugins/factory/scripts/landing.py tests/test_land_base.py && uv run --group dev ruff check plugins/ tests/test_land_base.py && uv run --group dev pytest -q -p no:randomly tests/test_land_base.py::test_a_round_tree_git_cant_read_is_never_clean 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    2 files left unchanged
    All checks passed!
    ....                                                                     [100%]
    4 passed in 3.77s

### Call 9

Command:
    grep -n "_commit_failed" tests/test_land*.py | head -8; grep -n "def _commit_failed" -A12 plugins/factory/scripts/factory.py
Exit: 0
Output:
    tests/test_land_base.py:194:def test_a_patched_landing_whose_commit_failed_keeps_its_paragraph_on_rerun(
    tests/test_land_question.py:1232:def test_a_landing_whose_commit_failed_commits_on_rerun(tmp_path, capsys) -> None:
    tests/test_land_question.py:1269:    """275 R4, R5: the rerun after a failed commit (`_commit_failed()`) writes the trailer the
    13940:def _commit_failed(root: Path, folder: Path) -> bool:
    13941-    """Whether a landing stopped after `sdlc.py ship` and before its commit: `HEAD`'s message has
    13942-    no `Sdlc-Landed:` line and `HEAD`'s `intent.md` isn't shipped. One a person shipped and
    13943-    committed by hand says `stage: shipped` in `HEAD`, and is never committed again."""
    13944-    if f"\n{run_records.LANDED}: " in "\n" + (_git(root, "log", "-1", "--format=%B") or ""):
    13945-        return False
    13946-    rel = (folder / "intent.md").relative_to(root).as_posix()
    13947-    return (
    13948-        run_records.frontmatter(_git(root, "show", f"HEAD:{rel}") or "").get("stage") != "shipped"
    13949-    )
    13950-
    13951-
    13952-def accept_build(root: Path, folder: Path) -> str:

### Call 10

Command:
    sed -n 190,240p tests/test_land_base.py
Exit: 0
Output:
        again = [ln for ln in _ledger_lines(tree, tree.name) if json.loads(ln)["record"] == record]
        assert again == mine, "its one ledger line, from the first run"
        assert _git(tree, "status", "--porcelain") == ""


    def test_a_landing_that_met_gits_lock_names_it_and_isnt_ejected(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """268: a landing whose git step meets another git process's `index.lock` refuses naming the
        lock, its record says to rerun the landing, and the train is never told to eject it; with the
        lock gone, the rerun commits. The lock file is never removed by the landing."""
        root = _repo(tmp_path)
        tree = _ready(root, "locked", "locked's one")
        before = _git(tree, "rev-parse", "HEAD")
        told: list[str] = []
        monkeypatch.setattr(factory.train, "_train_fail", lambda r, f, why: told.append(why))
        lock = tree / _git(tree, "rev-parse", "--git-path", "index.lock")
        lock.write_text("", encoding="utf-8")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert code == 1 and "index.lock" in out["refusals"][0], out

### Call 11

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land_base.py::test_a_rerun_after_a_failed_commit_refuses_rounds_it_cant_read 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 1.89s

### Call 12

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land_base.py::test_a_rerun_after_a_failed_commit_refuses_rounds_it_cant_read 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    ________ test_a_rerun_after_a_failed_commit_refuses_rounds_it_cant_read ________
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-8483/test_a_rerun_after_a_failed_co0')
        def test_a_rerun_after_a_failed_commit_refuses_rounds_it_cant_read(

### Call 13

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land_base.py::test_a_rerun_after_a_failed_commit_refuses_rounds_it_cant_read 2>&1 | grep -E "^E |Error" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-patched', 'state': 'committed', 'refusals': [], 'filed_nits': [], ...}
    E       assert (0, []) == (1, ["git cou...d's records"])
    E
    E         At index 0 diff: 0 != 1

### Call 14

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_base.py::test_a_round_tree_git_cant_read_is_never_clean[done-test]" 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: {'change': '001-pruned', 'state': 'refused', 'refusals': ["untracked outside the change's folder, not in the build's snapshot: kept.txt"], 'filed_nits': []}
    E           assert ['untracked o...ot: kept.txt'] == ["git couldn'...nd's records"]
    E

### Call 15

Command:
    uv run --group dev ruff format plugins/ tests/ >/dev/null && uv run --group dev ruff check . | tail -1 && uv run --group dev pytest -q -p no:randomly tests/test_land_base.py tests/test_land.py -k "patch or round or stray or unmade or stopped or earlier or added or amend or put_back or deletion or train_s or failed or either or otherwise or there_before or treeless or once or tree_alone or ship_args" 2>&1 | grep -E "passed|failed|^FAILED" | tail -5
Exit: 0
Stages: 0 0 0
Output:
    All checks passed!
    98 passed, 122 deselected in 95.90s (0:01:35)

### Call 16

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 814 2>&1 | grep -E "FAILED|Remote gate|passed|failed|already passed|Validation passed|error" | tail -12
Exit: 0
Stages: 0 0 0
Output:
    8 passed, 785 deselected in 1.54s
    Remote gate run 53097682239 dispatched
    Remote gate passed: run 53097682239
    ✔ Validation passed
    ✔ Validation passed

### Call 17

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 814 2>&1 | head -3; git log --oneline -1; git diff --cached --stat | tail -1
Exit: 0
Stages: 0 0
Output:
    814-one-reading-of-who-made-each-edit: this code already passed an earlier check (2027-01-01T06:08:31Z), which the round's snapshot takes as its gate; nothing ran
    29c46cf3 Retrospective 2027-01-01

