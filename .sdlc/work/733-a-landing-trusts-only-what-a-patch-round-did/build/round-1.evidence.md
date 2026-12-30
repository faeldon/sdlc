# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b9639f9d-ded6-4ad6-a522-7b23fb564094
Task: build

### Call 1

Command:
    ls .sdlc/work/733-*/ && cat .sdlc/work/733-*/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    **The ask record decides what was there before.** `_ship_args()` leaves a path out of what the
    patch rounds vouch for when a round's ask record lists it under `UNTRACKED:`, the newest build round's
    snapshot doesn't name it, and no earlier patch round wrote it. An earlier round wrote it when that
    round's own ask record doesn't list it and, for a done round, its snapshot names it; for a round that
    stopped or was set aside, which leaves no snapshot, when its ask record doesn't list it. So a file
    dropped in between two finished rounds is refused too. It is then a stray, refused in the words used
    today. `_amend_patch()`'s own refusal stays as it is.

    **A reply counts for the build it read.** `review_build()` gives a person's running round its build
    as it gives a train's, so `cmd_agent()` writes the `.build` mark beside each reply and each mend of
    one. `patch_verdicts()` reads a due reviewer as missing unless `_reply_current()` holds, in place of
    the file merely being there.

    Tests drive the real commands: a refusing commit hook and an `index.lock` held for the first amend
    only, for `land` and `land --patched`; a stray before the first round, one between two rounds, a file
    the first round wrote, and one a stopped round wrote; an edit after a passing review, and none.
    ?? .sdlc/work/
    75dc1e74 Close 726-change-pr-and-direct-landing-in-their-own-module
    2fed9a82 A change's pull request and direct landing have a module of their own
    4f682e4c Close 693-defaults-confirmed-not-asked

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/733-a-landing-trusts-only-what-a-patch-round-did/plugins/factory/scripts && wc -l patch_round.py landing.py factory.py && grep -n "def patch_unamended\|def patch_amended\|def review_build\|def patch_verdicts\|def _reply_current\|def _amend_patch\|def _ship_args\|def patch_offer\|UNTRACKED\|\.amended\|def patch_snapshot\|snapshot" patch_round.py landing.py | head -80
Exit: 0
Stages: 0 0
Output:
    landing.py:1288:UNREVIEWED_UNKNOWN = "no snapshot of its last review"
    landing.py:1814:    `land_unreviewed()` as the caller read it at `stage: test`: paths, or None for no snapshot.
    landing.py:2895:    (`patch_unreviewed()`, 519), never the snapshot, which a rebase may have left behind."""
    landing.py:2922:    snapshot to compare), a `Patched (patch-<k>): …` paragraph (`_patched_line()`) for each done
    landing.py:2923:    patch round whose `.amended` record is vouched, oldest first (`patch_amended()`, 480), so a
    landing.py:2968:        paragraphs.append("No snapshot of its last review.")
    landing.py:2973:    # Each done patch round this commit takes in (480), from its vouched `.amended` record, just
    landing.py:3399:        # Each patch round's `.amended` record, in the folder ship stages whole, so the commit
    landing.py:3481:def _ship_args(root: Path, folder: Path) -> tuple[list[str], str | None, str | None]:
    landing.py:3484:    snapshot names, which the reviewers and the gate saw. Any other, a stray, is why the landing
    landing.py:3488:    no snapshot, why too. Each why comes with its plain line for the board. A path the base
    landing.py:3501:    snap = factory.read_snapshot(folder, factory.build_round(folder))
    landing.py:3502:    # A done patch round's builder wrote the files its snapshot names, as a build round's did (456).
    landing.py:3503:    if (patched := patch_snapshot(root, folder)) is not None:
    landing.py:3507:            f"untracked outside the change's folder, with no snapshot of build round "
    landing.py:3513:        why = "untracked outside the change's folder, not in the build's snapshot: " + ", ".join(
    landing.py:3703:    (`_patched_line()`), and its `build/patch-<k>.amended` record's path and text. The one reading
    landing.py:3741:    """Patch round `item`'s `build/patch-<k>.amended` record (`_patch_plan()`), vouched before it
    landing.py:3752:def _amend_patch(root: Path, folder: Path) -> str | None:
    landing.py:3758:    ignores (`_base_ignored()`), which an earlier amend may have left. `build/patch-<k>.amended`,

### Call 3

Command:
    sed -n 1,60p patch_round.py && sed -n 370,720p patch_round.py
Exit: 0
Output:
        """The reviewers of a round a landing train opened (581 R7, 651 R6), in `REVIEWERS` order:
        the roles that raised the kept lines it builds (`raised_roles()`), and `docs` where the docs
        reviewer joins on its paths (`docs_joins`, `docs_review()` with no rounds behind). Never the
        full panel because a review is due, nor a role for its paths or its red alone, but for
        security on a sensitive path, which its caller adds (`with_security()`, D1). Pure."""
        roles = {*raised, *(["docs"] if docs_joins else [])}
        return [r for r in factory.run_records.REVIEWERS if r in roles]


    def train_rounds(root: Path, folder: Path, began: str | None) -> dict[int, dict]:
        """The patch rounds the landing train begun at `began` opened on change `folder` (581 R11),
        their ask records by round, oldest first: counted across the train's moves of the base."""
        if not began:
            return {}
        asks = factory.patch_asks(root, folder)
        return {k: asks[k] for k in sorted(asks) if asks[k]["opened"] == began}


    def done_record(root: Path, folder: Path, k: int) -> dict | None:
        """A done round's record (581 R8, R12): `{kept, tree, tip}`, its `KEPT:` lines as `<role>:

### Call 4

Command:
    sed -n 880,1120p patch_round.py
Exit: 0
Output:
    def patch_unamended(root: Path, folder: Path) -> list[int]:
        """The done patch rounds (`done_patches()`) of change `folder` whose paths no vouched
        `build/patch-<k>.amended` says are in its landing commit yet (R18), oldest first: at `stage:
        test`, those its first landing commit takes in (480), and on a change a train put back, those
        `_amend_patch()` amends into the commit it kept."""
        return sorted(
            k
            for k in factory.done_patches(root, folder)
            if not factory.vouched(root, folder, factory.patch_path(folder, k, "amended"))
        )


    def patch_amended(root: Path, folder: Path) -> list[int]:
        """The done patch rounds of change `folder` whose vouched `build/patch-<k>.amended` says they
        are in its landing commit, oldest first: the rounds `land_message()` names (480)."""
        return sorted(
            k
            for k in factory.done_patches(root, folder)
            if factory.vouched(root, folder, factory.patch_path(folder, k, "amended"))
        )

### Call 5

Command:
    sed -n 1215,1235p landing.py; sed -n 3380,3420p landing.py; sed -n 3478,3530p landing.py; sed -n 3695,3860p landing.py
Exit: 0
Output:
        re-stacked or gated again; in the race after a refused close, `state: moved` with
        `register_only`, and the next reading closes the same change),
        its `runs/land-train.md` and record amended in, and after the close the train records it
        landed and the new tip it expects. Outside a train a base that moved is a stop: the train is
        what brings a change up to date. A change an earlier train committed, taken again by a train
        the person began, is recorded as theirs first (`_relanded_by_person()`, 311 D2). git's
        answers are kept for this call alone (`factory.memo_call`, 326, 388 R1)."""
        return _land_close_step(root, ident)


    def _land_close_step(root: Path, ident: str) -> int:
        """`cmd_land_close()`'s body, under the memo it opens."""
        folder, refusal = factory.find_change(root, ident)
        if refusal:
            return factory.emit({"refusals": [refusal]}, 1)
        state = factory.read_train(root)
        member = factory.run_records.member_state(state, folder.name)
        if member == "proposed":
            return _pr_waiting(root, folder, state)
        pr = through_pr(root)

### Call 6

Command:
    sed -n 3290,3380p landing.py; sed -n 3420,3478p landing.py; grep -n "patch_unamended\|patch_amended\|_amend_patch\|_patch_plan" *.py ../../../scripts/*.py | grep -v "def "
Exit: 75
Output:
    733-a-landing-trusts-only-what-a-patch-round-did: the machine's slots stayed short for 301.8s, so the command didn't run

### Call 7

Command:
    sed -n 3290,3380p landing.py; sed -n 3420,3478p landing.py; grep -n "patch_unamended\|patch_amended\|_amend_patch\|_patch_plan" *.py ../../../scripts/*.py | grep -v "def "
Exit: 0
Stages: 0 0
Output:
    landing.py:3459:    change of it, amended into the change's landing commit as stacked (`_amend_patch()`), its
    landing.py:3473:    rounds = factory.patch_round.patch_unamended(root, folder)
    landing.py:3474:    if why := _amend_patch(root, folder):
    landing.py:3704:    the first landing commit (`_patch_plan()`), `_amend_patch()` and the landing's signal
    landing.py:3727:    """Each done patch round not yet in a landing commit (`patch_unamended()`), oldest first, as
    landing.py:3732:    for k in factory.patch_round.patch_unamended(root, folder):
    landing.py:3741:    """Patch round `item`'s `build/patch-<k>.amended` record (`_patch_plan()`), vouched before it
    landing.py:3754:    built since (`patch_unamended()`) into it (R18): its paths staged with the folder, and a
    landing.py:3764:    for k in factory.patch_round.patch_unamended(root, folder):
    landing.py:4605:    (`_ship_args()`, `_amend_record()`, `_amend_patch()`) passes the change's own folder, since it
    patch_round.py:20:A done round is landed by the landing commit, never here: `patch_unamended()` names the done
    patch_round.py:22:`patch_amended()` those it does, while `_amend_patch()`, which runs the amend, and the reading of
    patch_round.py:885:    if now and (now["state"] == "running" or now["round"] in patch_unamended(root, folder)):
    patch_round.py:1105:    `_amend_patch()` amends into the commit it kept."""
    train.py:458:        if open_ := sorted(set(rounds) & set(factory.patch_round.patch_unamended(tree, folder))):
    train.py:1414:        if mine.get("pre") is None and factory.patch_round.patch_unamended(tree, folder):
    train.py:1582:            if theirs and max(theirs) not in factory.patch_round.patch_amended(ltree, lfolder):
    train.py:1594:    if k in factory.patch_round.patch_unamended(tree, folder):
    train.py:3070:                or now["round"] in factory.patch_round.patch_unamended(tree, folder)
    train.py:3368:    return upper if k in factory.patch_round.patch_amended(tree, folder) else None

### Call 8

Command:
    grep -n "^def _git\b\|^def _git(\|^def _git_z\|^def memo_call\|^def _memo\|MEMO\|^def done_patches\|^def vouched\|^def patch_path\|def _blob_at\|cat-file" factory.py | head -40
Exit: 0
Stages: 0 0
Output:
    750:    if verb in ("show", "rev-parse", "cat-file") and any(a.startswith(":") for a in rest):
    820:    if _GIT_MEMO is not None:
    821:        _GIT_MEMO.clear()
    834:    memo = _GIT_MEMO if _main_thread() else None
    835:    cls = _git_class(args) if _GIT_MEMO is not None else "pass"
    854:def _git(root: Path, *args: str) -> str | None:
    860:def _git_z(root: Path, *args: str) -> list[str] | None:
    4470:def patch_path(folder: Path, k: int, record: str) -> Path:
    4569:def done_patches(root: Path, folder: Path) -> set[int]:
    6064:def vouched(root: Path, folder: Path, path: Path) -> bool:
    6075:def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
    7576:# `MEMORY_POLL` seconds while a slot is free and the machine reports pressure. Pressure is macOS's
    7577:# kernel level of 2 (warn) or more, Linux's PSI `some avg10` of `MEMORY_PSI` or more (else, with no
    7578:# PSI, `MemAvailable` under `MEMORY_FREE` of `MemTotal`), Windows' memory load of `MEMORY_LOAD` or
    7581:MEMORY_POLL = 5.0
    7582:MEMORY_PSI = 10.0
    7583:MEMORY_FREE = 0.10
    7584:MEMORY_LOAD = 90
    7589:NO_MEMORY_READING = "SDLC_NO_MEMORY_READING"
    8362:                run_records.MEMORY_BUSY

### Call 9

Command:
    sed -n 640,870p factory.py; sed -n 4565,4580p factory.py; sed -n 6060,6085p factory.py
Exit: 0
Output:
        names this change, this record's path and the hash of the file as it stands. A missing or
        unreadable file or ledger vouches nothing, and a line that won't parse is skipped."""
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            return False
        return vouched_text(root, folder, path.relative_to(folder).as_posix(), text)


    def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
        """`vouched()` for a record's `text` read from anywhere, a commit included: a ledger line
        names change `folder`, `record` (its POSIX path from the folder) and `text`'s hash."""
        where = _slot_dir(root)
        if where is None:
            return False
        try:
            want = json.loads(_ledger_line(folder.name, record, text))
            lines = (where / run_records.RECORDS_LEDGER).read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError, ValueError):
            return False

### Call 10

Command:
    cd <path-to-clone>/.claude/worktrees/733-a-landing-trusts-only-what-a-patch-round-did && ls tests plugins/factory/tests 2>/dev/null | head -80; grep -rln "_amend_patch\|patch_unamended\|land_patched\|--patched" tests plugins/factory/tests 2>/dev/null
Exit: 2
Output:
    test_git_harness.py
    test_git_reads.py
    test_git_template.py
    test_groom.py
    test_groups.py
    test_hand_gate.py
    test_harness.py
    test_holding.py
    test_host_cases.py
    test_impact_gate.py
    test_inbox.py
    test_indicators.py
    test_intake.py
    test_land_direct_train.py
    test_land_pr.py
    tests/test_train_lifecycle.py
    tests/test_train.py
    tests/train_driver.py
    tests/test_land.py
    tests/test_modules.py

### Call 11

Command:
    cd <path-to-clone>/.claude/worktrees/733-a-landing-trusts-only-what-a-patch-round-did && ls tests | grep -i patch; grep -n "_amend_patch\|patch_unamended\|def test.*amend\|def test.*patch" tests/test_land.py | head -40
Exit: 0
Stages: 0 0
Output:
    4106:def test_accept_and_cases_record_their_landing_step(tmp_path, capsys, monkeypatch) -> None:
    4960:def test_a_landing_rerun_files_an_undone_nit_once(tmp_path, monkeypatch) -> None:
    5325:def test_a_landing_review_with_no_fork_point_is_refused(tmp_path, capsys, monkeypatch) -> None:
    5418:def test_a_landing_bare_changes_is_mended_never_arbitrated(tmp_path, capsys, monkeypatch) -> None:
    5446:def test_a_landing_unrun_pass_is_mended_not_counted(tmp_path, capsys, monkeypatch) -> None:
    5497:def test_a_landing_mend_writes_into_its_landing_round(tmp_path, capsys, monkeypatch) -> None:
    5520:def test_a_landing_mend_records_its_cause_beside_its_line(tmp_path, capsys, monkeypatch) -> None:
    5546:def test_a_landing_mend_is_once_a_role_a_round(tmp_path, capsys, monkeypatch) -> None:
    5592:def test_a_landing_round_reasks_once_then_stops(tmp_path, capsys, monkeypatch) -> None:
    5703:def test_the_bring_up_reads_only_how_far_behind(tmp_path, monkeypatch) -> None:
    5850:def test_a_begin_move_refused_otherwise_is_left_out(tmp_path, capsys, monkeypatch) -> None:
    5889:def test_a_kept_far_behind_change_stops_where_it_was(tmp_path, capsys, monkeypatch) -> None:
    5919:def test_a_change_left_out_at_begin_records_its_stop(tmp_path, capsys, monkeypatch) -> None:
    5961:def test_a_begin_killed_after_a_move_leaves_its_undo(tmp_path, capsys, monkeypatch) -> None:
    6214:def test_a_move_racing_close_reads_as_moved(tmp_path, capsys, monkeypatch) -> None:
    6295:def test_a_register_only_move_racing_close_closes_next(tmp_path, capsys, monkeypatch) -> None:
    6364:def test_an_unreviewed_patch_is_unreviewed_at_the_landing(tmp_path, reviewed) -> None:
    6384:def test_a_put_back_changes_unreviewed_patch_is_a_signal(tmp_path, capsys) -> None:
    6448:def test_a_patch_amends_in_a_tracked_file_the_base_ignores(tmp_path, capsys) -> None:
    6768:def test_a_landing_records_each_step_it_takes(tmp_path, capsys, monkeypatch) -> None:

### Call 12

Command:
    sed -n 2400,2620p tests/test_land.py; sed -n 6440,6500p tests/test_land.py
Exit: 0
Output:
        tree = _ready(root, "edited", "edited's one")
        folder = tree / ".sdlc" / "work" / tree.name
        cfg = factory.load_config(tree)[0]
        assert factory.landing.land_unreviewed(tree, folder, cfg) == [], "as its reviewers read it"
        (folder / "decision.md").write_text(
            (folder / "decision.md").read_text(encoding="utf-8") + "\nA note.\n", encoding="utf-8"
        )
        assert factory.landing.land_unreviewed(tree, folder, cfg) == [], (
            "the change's own folder never counts"
        )
        (tree / "README.md").write_text("edited's one, by hand\ntwo\nthree\n", encoding="utf-8")
        (tree / "added.txt").write_text("by hand\n", encoding="utf-8")
        # 246: a file added by hand is staged first; an untracked one the landing refuses as a stray.
        _git(tree, "add", "--", "added.txt")
        assert factory.landing.land_unreviewed(tree, folder, cfg) == ["README.md", "added.txt"]
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        said = "changed since its last review: README.md, added.txt"
        assert said in batch["batch"][0]["signals"] and batch["clear"] is False, batch
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
        assert code == 1 and said in out["refusals"][0], out

### Call 13

Command:
    grep -n "^def _hook" -A22 tests/test_land.py; grep -n "cmd_land_patched" tests/*.py | head; grep -n "^def _ready\|^def _repo\|^def _folder\|^def _run\b\|^def _run(" tests/test_land.py
Exit: 0
Output:
    2385-
    2386-
    2387-@needs_uv
    2388-def test_a_failed_landing_commit_carries_git_s_error(tmp_path, capsys) -> None:
    2389-    """109 R7: a commit git refuses is reported with git's own words, never only its exit."""
    2390-    root = _repo(tmp_path)
    2391-    tree = _ready(root, "hooked", "hooked's one")
    2392-    _hook(root, "hook says no")
    2393-    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    2394-    assert code == 1 and "the commit failed" in out["refusals"][0], out
    2395-    assert "hook says no" in out["refusals"][0], out
    2396-
    tests/test_modules.py:237:    "cmd_land_patched",
    tests/test_train_lifecycle.py:677:    "landing.cmd_land_patched": (
    tests/test_train_lifecycle.py:678:        lambda root, run: _refused(run, factory.landing.cmd_land_patched, root, "008"),
    tests/train_driver.py:322:        code, done = _run(capsys, factory.landing.cmd_land_patched, tree, num)
    68:def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    498:def _repo(tmp_path: Path) -> Path:
    509:def _ready(
    898:def _folder(tree: Path) -> Path:

### Call 14

Command:
    sed -n 60,80p tests/test_land.py; sed -n 495,560p tests/test_land.py; sed -n 6355,6440p tests/test_land.py
Exit: 0
Output:
        ask.write_text(garbled, encoding="utf-8", newline="\n")
        assert unreviewed() == ["no snapshot of its last review"], "a round that won't read asks"
        factory._vouch(tree, folder, ask, kept)
        ask.write_text(kept, encoding="utf-8", newline="\n")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
        assert code == 1 and "changed since its last review: patched.txt" in out["refusals"][0], out

        def amended(k: int, text: str) -> None:
            code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
            assert (code, out["state"]) == (0, "committed"), out
            assert _git(tree, "show", "HEAD:patched.txt") == text
            assert "out/gate.log" not in _git(tree, "ls-tree", "-r", "--name-only", "HEAD").splitlines()
            assert (tree / "out" / "gate.log").is_file(), "left where it is"
            record = factory.patch_path(folder, k, "amended")
            assert record.read_text(encoding="utf-8") == "patched.txt\n"

        amended(1, "said more")
        assert unreviewed() == [], "amended in"

        patched(2, "said again\n", reviewed=False)

### Call 15

Command:
    echo "SDLC_CPUS=$SDLC_CPUS"; timeout 600 uv run --group dev pytest -q tests/test_land.py -k test_a_refused_amend_is_made 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
        def _train_fail(root: Path, folder: Path, why: str) -> None:
            """A landing command's refusal, told to the train that names the change, with its worktree's
            print (`failed_print`, `_worktree_print()`) and whether a rebase was under way
            (`failed_in_rebase`), any earlier retry forgotten (400 R7): its next reading ejects the change
            unless that print has changed since, and the rest of the train goes on (R8)."""
            named = train_names(root, folder)
            if named is None:
                return
    >       state, mine = named
            ^^^^^^^^^^^
    E       ValueError: not enough values to unpack (expected 2, got 1)

    plugins/factory/scripts/train.py:338: ValueError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_refused_amend_is_made_by_the_next_landing[hook-land]
    FAILED tests/test_land.py::test_a_refused_amend_is_made_by_the_next_landing[hook-patched]
    FAILED tests/test_land.py::test_a_refused_amend_is_made_by_the_next_landing[lock-land]
    FAILED tests/test_land.py::test_a_refused_amend_is_made_by_the_next_landing[lock-patched]
    4 failed, 377 deselected in 6.69s

### Call 16

Command:
    timeout 600 uv run --group dev pytest -q tests/test_land.py -k test_a_refused_amend_is_made 2>&1 | grep -E "^E |assert|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: not in the commit
    E       assert [] == [1]
    E
    E         Right contains one more item: 1
    E         Use -v to get more diff
            assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[1]["state"] == "committed"
            assert factory.patch_round._record_patch_end(tree, folder, ended) is None
    E       AttributeError: 'str' object has no attribute 'get'
            assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[1]["state"] == "committed"
            assert factory.patch_round._record_patch_end(tree, folder, ended) is None
            assert code == 1, out
            assert _git(tree, "rev-parse", "HEAD") == head, "nothing amended"
            assert factory.patch_path(folder, 1, "amended").is_file(), "the record the first try wrote"
    >       assert factory.patch_round.patch_unamended(tree, folder) == [1], "not in the commit"
    E       AssertionError: not in the commit
    E       assert [] == [1]
    E
    E         Right contains one more item: 1
    E         Use -v to get more diff
    4 failed, 377 deselected in 5.34s

### Call 17

Command:
    grep -n "def train_names" -A12 plugins/factory/scripts/train.py; timeout 600 uv run --group dev pytest -q tests/test_land.py -k "test_a_refused_amend_is_made and hook-patched" 2>&1 | grep -B5 "has no attribute" | head -30
Exit: 0
Stages: 1 1 0
Output:
    283:def train_names(root: Path, folder: Path) -> tuple[dict, dict] | None:
    284-    """The train under way and change `folder`'s entry in it, while it is live; else None."""
    285-    state = factory.read_train(root)
    286-    if state is None or folder.name not in train_live(state):
    287-        return None
    288-    return state, state["changes"][folder.name]
    289-
    290-
    291-def _worktree_print(tree: Path, folder: Path) -> str | None:
    292-    """A print of change `folder`'s worktree `tree` as a refusal leaves it (400 R7): sha256 over
    293-    its `HEAD`, its `_status_entries()`, `git diff --binary HEAD` and the contents of each
    294-    untracked file, which that diff leaves out: the change's own folder is untracked until the
    295-    train's `commit` (538). A link is read as where it points, a directory (a nested repo) as its

### Call 18

Command:
    sed -i '' 's/lambda \*a, \*\*k: ({}, tree.name))/lambda *a, **k: ({}, {}))/' tests/test_land.py && grep -n 'train_names", lambda' tests/test_land.py; timeout 600 uv run --group dev pytest -q tests/test_land.py -k "test_a_refused_amend_is_made" 2>&1 | grep -E "^E  |^>|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    >       assert factory.patch_round.patch_unamended(tree, folder) == [1], "not in the commit"
    E       AssertionError: not in the commit
    E       assert [] == [1]
    E
    E         Right contains one more item: 1
    E         Use -v to get more diff
    >       assert factory.patch_round.patch_unamended(tree, folder) == [1], "not in the commit"
    E       AssertionError: not in the commit
    E       assert [] == [1]
    E
    E         Right contains one more item: 1
    E         Use -v to get more diff
    >       assert factory.patch_round.patch_unamended(tree, folder) == [1], "not in the commit"
    E       AssertionError: not in the commit
    E       assert [] == [1]
    E
    E         Right contains one more item: 1
    E         Use -v to get more diff
    4 failed, 377 deselected in 5.04s
    [This command modified 1 file you've previously read: tests/test_land.py. Call Read before editing.]

### Call 19

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/patch_round.py'
    s=open(p).read()
    old='''def patch_unamended(root: Path, folder: Path) -> list[int]:
        """The done patch rounds (`done_patches()`) of change `folder` whose paths no vouched
        `build/patch-<k>.amended` says are in its landing commit yet (R18), oldest first: at `stage:
        test`, those its first landing commit takes in (480), and on a change a train put back, those
        `_amend_patch()` amends into the commit it kept."""
        return sorted(
            k
            for k in factory.done_patches(root, folder)
            if not factory.vouched(root, folder, factory.patch_path(folder, k, "amended"))
        )
    '''
    new='''def patch_unamended(root: Path, folder: Path) -> list[int]:
        """The done patch rounds (`done_patches()`) of change `folder` not in its landing commit yet
        (R18), oldest first: at `stage: test`, those its first landing commit takes in (480), and on a
        change a train put back, those `_amend_patch()` amends into the commit it kept. A round is in
        it only when its vouched `build/patch-<k>.amended` is in `HEAD`'s tree too, at the same path
        with the same text (733), so an amend git refused, or a process killed after the record was
        written, reads as unfinished; a `HEAD` git can't read holds none."""
        return sorted(
            k
            for k in factory.done_patches(root, folder)
            if not _amended_in_head(root, folder, factory.patch_path(folder, k, "amended"))
        )


    def _amended_in_head(root: Path, folder: Path, record: Path) -> bool:
        """Whether the `.amended` record at `record` is vouched and `HEAD` holds it as it stands."""
        if not factory.vouched(root, folder, record):
            return False
        code, held = factory._git_call(
            root, ("cat-file", "blob", f"HEAD:{record.relative_to(root).as_posix()}"), "text"
        )
        return code == 0 and held == record.read_text(encoding="utf-8")
    '''
    assert old in s
    open(p,'w').write(s.replace(old,new))
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_land.py -k "test_a_refused_amend_is_made" 2>&1 | grep -E "^E  |^>|passed|failed" | head -30
Exit: 0
Stages: 0 0 0
Output:
    4 passed, 377 deselected in 4.96s

### Call 20

Command:
    timeout 600 uv run --group dev pytest -q tests/test_land.py -k "test_a_refused_amend_is_made" 2>&1 | grep -E "^E  |^>|passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    >       assert factory.patch_round.patch_unamended(tree, folder) == [1], "not in the commit"
    E       AssertionError: not in the commit
    E       assert [] == [1]
    E
    E         Right contains one more item: 1
    E         Use -v to get more diff
    >       assert factory.patch_round.patch_unamended(tree, folder) == [1], "not in the commit"
    E       AssertionError: not in the commit

### Call 21

Command:
    timeout 800 uv run --group dev pytest -q -n 1 tests/test_land.py -k "patch or amend or patched" tests/test_patch_round.py tests/test_patch_lifecycle.py 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    tests/test_patch_lifecycle.py:141: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_patch_lifecycle.py::test_each_command_makes_its_declared_transitions_and_no_other
    1 failed, 86 passed in 71.66s (0:01:11)

### Call 22

Command:
    timeout 600 uv run --group dev pytest -q tests/test_patch_lifecycle.py -k test_each_command_makes 2>&1 | grep -E "^E |^>" | head -20; sed -n 1,160p tests/test_patch_lifecycle.py | grep -n "amended\|def _\|landed" | head -40
Exit: 0
Stages: 0 0 0
Output:
    >       assert lifecycles.wrong_moves(LIFECYCLE, trail, WAYS) == []
    E       AssertionError: assert ['never seen:...rain --patch'] == []
    E
    E         Left contains one more item: 'never seen: done to running by train --patch'
    E         Use -v to get more diff
    34:def _at(where: Path, state: str | None) -> tuple[Path, Path]:
    57:def _ledger(root: Path) -> Path:
    61:def _state(root: Path, folder: Path) -> str | None:
    82:def _green(root: Path, folder: Path, capsys) -> None:
    87:def _forged(root: Path, folder: Path, capsys) -> None:
    92:def _amended(root: Path, folder: Path, capsys) -> None:
    93:    """Round 1 amended into the landing commit, as a train's step `patch-end` leaves a done one
    95:    path = factory.patch_path(folder, 1, "amended")
    101:# record the script never wrote. A train opens a round after a done one only once it is amended
    105:    ("done", "train --patch"): (_amended,),
    147:def _reading(root: Path, folder: Path) -> dict:
    153:def _signals(root: Path, folder: Path, run) -> list[str]:
    158:def _offer(root: Path, folder: Path, run) -> tuple:

### Call 23

Command:
    sed -n 30,110p tests/test_patch_lifecycle.py
Exit: 0
Output:
    def _amended(root: Path, folder: Path, capsys) -> None:
        """Round 1 amended into the landing commit, as a train's step `patch-end` leaves a done one
        before the train opens the next (581 R9)."""
        path = factory.patch_path(folder, 1, "amended")
        factory._vouch(root, folder, path, "none\n")
        path.write_text("none\n", encoding="utf-8", newline="\n")


    # A running round ends one way or the other by what its records hold: a gate that passed, or a gate
    # record the script never wrote. A train opens a round after a done one only once it is amended
    # in (581 R9). Every other pair runs on the state's own records.
    WAYS = {
        ("running", "patch-verdicts --record"): (_green, _forged),
        ("done", "train --patch"): (_amended,),
    }
    BEGAN = "2026-12-26T00:00:00+00:00"
    # What a train's reading hands `train --patch` (581 R4): a landing round's kept line.
    NEED = {"cause": "review", "kept": ["land-1: behaviour: drafts.py:1: say more"]}

### Call 24

Command:
    sed -n 1,29p tests/test_patch_lifecycle.py; grep -n "def _change" -A25 tests/*.py | grep -n "git\|def _change" | head
Exit: 0
Stages: 0 0 0
Output:
    STATES = lifecycles.states(LIFECYCLE)

    # Why a paired upper round was set aside (614 R8), as its aside record says.
    ASIDE_WHY = "set aside: it shares a.txt with 007-low's round, so it runs again on it"
    # The records that put patch round 1 in each state, each one the ledger vouches for.
    RECORDS = {
        None: {},
        "running": {"ask": "ANSWER: D1\nBASE-TREE: {tree}\n"},
        "done": {"ask": "ANSWER: D1\nBASE-TREE: {tree}\n", "done": "DONE\nREVIEWED: no\n"},
        "stopped": {"ask": "ANSWER: D1\nBASE-TREE: {tree}\n", "stop": "STOP\nWHY: red\n"},
    1:tests/factory_helpers.py:123:def _change(
    14:tests/factory_helpers.py-136-    _git(root, "init", "-q", "-b", "main")
    15:tests/factory_helpers.py-137-    _git(root, "add", "-A")
    16:tests/factory_helpers.py-138-    _git(root, "commit", "-q", "-m", "init")
    17:tests/factory_helpers.py-139-    _git(root, "checkout", "-q", "-b", branch)
    27:tests/remote_gate.py:358:def _changed_of(env: dict[str, str]) -> str | None:
    53:tests/test_board.py:84:def _change(root: Path, name: str, tier: int, stage: str, title: str, depends: str = "") -> Path:
    70:tests/test_board.py-101-    _git(root, "init", "-q", "-b", "main")
    71:tests/test_board.py-102-    _git(root, "add", "-A")
    72:tests/test_board.py-103-    _git(root, "commit", "-q", "-m", "init")

### Call 25

Command:
    python3 - <<'EOF'
    p='tests/test_patch_lifecycle.py'
    s=open(p).read()
    old='''    before the train opens the next (581 R9)."""
        path = factory.patch_path(folder, 1, "amended")
        factory._vouch(root, folder, path, "none\\n")
        path.write_text("none\\n", encoding="utf-8", newline="\\n")
    '''
    new='''    before the train opens the next (581 R9): its record vouched and in `HEAD` (733)."""
        path = factory.patch_path(folder, 1, "amended")
        factory._vouch(root, folder, path, "none\\n")
        path.write_text("none\\n", encoding="utf-8", newline="\\n")
        _git(root, "add", "--", path.relative_to(root).as_posix())
        _git(root, "commit", "-q", "-m", "amended")
    '''
    assert old in s
    s=s.replace(old,new)
    s=s.replace("from factory_helpers import NAME, _change, _gate_config, _run, factory, sdlc","from factory_helpers import NAME, _change, _gate_config, _git, _run, factory, sdlc")
    open(p,'w').write(s)
    EOF
    grep -n "^def _git" tests/factory_helpers.py; timeout 600 uv run --group dev pytest -q tests/test_patch_lifecycle.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    61:def _git(root: Path, *args: str) -> str:
    ..............                                                           [100%]
    14 passed in 15.85s

### Call 26

Command:
    grep -n "def patch_asks\|def read_patch_ask\|def patch_rounds\|def read_snapshot_file\|def read_snapshot\b\|def read_snapshot(" -A14 plugins/factory/scripts/factory.py | grep -v '^\s*$' | head -80
Exit: 0
Stages: 0 0 0
Output:
    4494-        return None
    4495-    out: dict = {"answers": [], "kept": [], "directions": [], "base": None, "untracked": [],
    4496-                 "opened": None, "cause": None, "gate": None, "terms": {},
    4497-                 "paired_above": None, "paired_below": None}  # fmt: skip
    --
    4536:def patch_asks(root: Path, folder: Path) -> dict[int, dict]:
    4537-    """Every patch round's ask record the records ledger vouches for, by round."""
    4538-    found = {}
    4539-    for k in patch_rounds(folder):
    4540-        if vouched(root, folder, patch_path(folder, k, "ask")) and (
    4541-            ask := read_patch_ask(folder, k)
    4542-        ):
    4543-            found[k] = ask
    4544-    return found
    4545-
    4546-
    4547-def patch_state(root: Path, folder: Path) -> dict | None:
    4548-    """The newest patch round whose ask record the records ledger vouches for, as `{round, state,
    4549-    why}`: `done` with a vouched done record, `stopped` with a vouched stop record (its `WHY:`),
    4550-    `aside` with a vouched aside record (its `WHY:`, 614 R8), else `running`; None with none. An

### Call 27

Command:
    grep -n "test_land_commits_the_builds_new_file_and_refuses_a_stray" -A40 tests/test_land.py | head -50
Exit: 0
Stages: 0 0
Output:
    2762-    assert code == 1 and "hook says no" in out["refusals"][0], out
    2763-    _hook(root, None)
    2764-    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    2765-    assert (code, out["state"]) == (0, "committed"), out
    2766-    first, rerun = calls
    2767-    assert (_flags(first, "--add"), _flags(first, "--leave")) == (["drafts.py"], [])
    2768-    # The first run staged drafts.py, so the rerun's ship stages it as a tracked edit.
    2769-    assert _flags(rerun, "--add") == [] and _flags(rerun, "--leave") == [], rerun
    2770-    committed = _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()
    2771-    assert "drafts.py" in committed, committed
    2772-    assert _git(tree, "status", "--porcelain") == ""
    2773-
    2774-
    2775-@needs_uv
    2776-def test_land_adds_a_build_file_whose_name_needs_quoting(tmp_path, capsys) -> None:
    2777-    """246, F9 at ship: the snapshot is read with `-z`, so a new file whose name git would quote
    2778-    (non-ASCII, or starting with `-`) matches `git status -z`'s raw name and is added, joined to
    2779-    its flag (`--add=PATH`), never refused as a stray nor read as an option."""
    2780-    root = _repo(tmp_path)
    2781-    tree = _ready(root, "quoted", "quoted's one")

### Call 28

Command:
    timeout 600 uv run --group dev pytest -q tests/test_land.py -k "stray_there_as_a_patch or earlier_patch_round_wrote" 2>&1 | grep -E "^E  |^>|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    >       assert (code, out["state"]) == (1, "refused"), out
    E       AssertionError: {'change': '001-strays', 'state': 'committed', 'refusals': [], 'filed_nits': [], ...}
    E       assert (0, 'committed') == (1, 'refused')
    E
    E         At index 0 diff: 0 != 1
    E         Use -v to get more diff
    >       assert (code, out["state"]) == (1, "refused"), out
    E       AssertionError: {'change': '001-strays', 'state': 'committed', 'refusals': [], 'filed_nits': [], ...}
    E       assert (0, 'committed') == (1, 'refused')
    E
    E         At index 0 diff: 0 != 1
    E         Use -v to get more diff
    2 failed, 2 passed, 381 deselected in 5.54s

### Call 29

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''    snap = factory.read_snapshot(folder, factory.build_round(folder))
        # A done patch round's builder wrote the files its snapshot names, as a build round's did (456).
        if (patched := patch_snapshot(root, folder)) is not None:
            snap = {**(snap or {}), **patched}
    '''
    new='''    built = factory.read_snapshot(folder, factory.build_round(folder))
        snap = built
        # A done patch round's builder wrote the files its snapshot names, as a build round's did (456),
        # but for one there before a round opened that no round wrote (733).
        if (patched := patch_snapshot(root, folder)) is not None:
            before = _patch_strays(root, folder, built or {})
            snap = {**(built or {}), **{p: d for p, d in patched.items() if p not in before}}
    '''
    assert old in s
    s=s.replace(old,new)
    old2='''def _stage(root: Path, *paths: str) -> str | None:'''
    new2='''def _patch_strays(root: Path, folder: Path, built: dict[str, str]) -> set[str]:
        """The paths a patch round's ask record lists as untracked as it opened (`UNTRACKED:`) that the
        newest build round's snapshot `built` doesn't name and no earlier round wrote (733): a round
        wrote one when its own ask record doesn't list it and, for a done round, its vouched snapshot
        names it; a round that stopped or was set aside leaves no snapshot, so its ask alone says."""
        asks, done = factory.patch_asks(root, folder), factory.done_patches(root, folder)
        strays: set[str] = set()
        for k in sorted(asks):
            for p in set(asks[k]["untracked"]) - set(built):
                if not any(_patch_wrote(root, folder, j, asks[j], p, j in done) for j in asks if j < k):
                    strays.add(p)
        return strays


    def _patch_wrote(root: Path, folder: Path, k: int, ask: dict, path: str, done: bool) -> bool:
        """Whether patch round `k`, its ask record `ask`, wrote `path` (`_patch_strays()`)."""
        if path in ask["untracked"]:
            return False
        if not done:
            return True
        snap = factory.patch_path(folder, k, "snapshot")
        return factory.vouched(root, folder, snap) and path in (factory.read_snapshot_file(snap) or {})


    def _stage(root: Path, *paths: str) -> str | None:'''
    assert s.count(old2)==1
    s=s.replace(old2,new2)
    open(p,'w').write(s)
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_land.py -k "stray_there_as_a_patch or earlier_patch_round_wrote" 2>&1 | grep -E "^E  |^>|passed|failed" | head -30
Exit: 0
Stages: 0 0 0
Output:
    4 passed, 381 deselected in 7.54s

### Call 30

Command:
    timeout 600 uv run --group dev pytest -q tests/test_land.py -k "stray_there_as_a_patch" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-strays', 'state': 'committed', 'refusals': [], 'filed_nits': [], ...}
    E       assert (0, 'committed') == (1, 'refused')
    E
    E         At index 0 diff: 0 != 1

### Call 31

Command:
    timeout 600 uv run --group dev pytest -q tests/test_land.py -k "earlier_patch_round_wrote" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-rounds', 'state': 'refused', 'refusals': ["untracked outside the change's folder, not in the build's snapshot: made.txt"], 'filed_nits': []}
    E       assert (1, 'refused') == (0, 'committed')
    E
    E         At index 0 diff: 1 != 0
    E         Use -v to get more diff
    E       AssertionError: {'change': '001-rounds', 'state': 'refused', 'refusals': ["untracked outside the change's folder, not in the build's snapshot: made.txt"], 'filed_nits': []}
    E       assert (1, 'refused') == (0, 'committed')
    E

### Call 32

Command:
    timeout 600 uv run --group dev pytest -q tests/test_land.py -k "stray_there_as_a_patch" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-strays', 'state': 'committed', 'refusals': [], 'filed_nits': [], ...}
    E       assert (0, 'committed') == (1, 'refused')
    E
    E         At index 0 diff: 0 != 1
    E         Use -v to get more diff
    FAILED tests/test_land.py::test_a_stray_there_as_a_patch_round_opened_is_refused[between]
    1 failed, 1 passed, 383 deselected in 1.90s

### Call 33

Command:
    sed -n 3520,3546p plugins/factory/scripts/landing.py && timeout 600 uv run --group dev pytest -q tests/test_land.py -k "stray_there_as_a_patch or earlier_patch_round_wrote" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
        names it; a round that stopped or was set aside leaves no snapshot, so its ask alone says."""
        asks, done = factory.patch_asks(root, folder), factory.done_patches(root, folder)
        strays: set[str] = set()
        for k in sorted(asks):
            for p in set(asks[k]["untracked"]) - set(built):
                if not any(_patch_wrote(root, folder, j, asks[j], p, j in done) for j in asks if j < k):
                    strays.add(p)
        return strays


    def _patch_wrote(root: Path, folder: Path, k: int, ask: dict, path: str, done: bool) -> bool:
        """Whether patch round `k`, its ask record `ask`, wrote `path` (`_patch_strays()`)."""
        if path in ask["untracked"]:
            return False
        if not done:
            return True
        snap = factory.patch_path(folder, k, "snapshot")
        return factory.vouched(root, folder, snap) and path in (factory.read_snapshot_file(snap) or {})

    4 passed, 381 deselected in 3.44s

### Call 34

Command:
    grep -n "def cmd_agent" plugins/factory/scripts/factory.py; grep -n "review_build\|record_review_build" plugins/factory/scripts/*.py
Exit: 0
Output:
    12380:def cmd_agent(
    plugins/factory/scripts/factory.py:12709:        reading = patch_round.review_build(root, folder) if judging else None
    plugins/factory/scripts/factory.py:12804:    if reading and (why := patch_round.record_review_build(root, folder, target, reading)):
    plugins/factory/scripts/patch_round.py:665:def review_build(root: Path, folder: Path) -> tuple[int, str] | None:
    plugins/factory/scripts/patch_round.py:678:def record_review_build(root: Path, folder: Path, reply: Path, read: tuple[int, str]) -> str | None:
    plugins/factory/scripts/patch_round.py:681:    (`review_build()`, 581 R6) and the reply's hash as written, in `<name>.build` beside it,

### Call 35

Command:
    sed -n 12695,12720p plugins/factory/scripts/factory.py; sed -n 12795,12810p plugins/factory/scripts/factory.py; grep -n "patch-review\|patch_review\|reviews/patch\|\"reviews\")" tests/test_patch_round.py | head -30
Exit: 0
Stages: 0 0
Output:
        if reading and (why := patch_round.record_review_build(root, folder, target, reading)):
            return emit({**out, "problem": why}, 1)
        # A round only answers wrote is recorded, so its review reads what they changed (257).
        if task == "decided":
            out["answered"] = record_answer(root, folder, target, decided, before)
        # The directions and answers the prompt carried, recorded for the round the reply went to,
        # so the session is never sent them again (273 R3); words written mid-session wait.
    261:    for task, role in (("patch-fix", "builder"), ("patch-review", "code"),
    266:    assert purposes == {"patch": "rework", "patch-fix": "gate-fix", "patch-review": "rework",
    365:    due = factory.patch_round.patch_review_due
    439:        where = factory.patch_path(_folder(one), 1, "reviews")
    478:    where = factory.patch_path(_folder(root), 1, "reviews")
    582:        where = factory.patch_path(folder, k, "reviews")
    824:    where = factory.patch_path(folder, 1, "reviews")
    839:    target = factory.patch_path(folder, 1, "reviews") / factory.run_records.VERIFIED
    861:    assert target == factory.patch_path(folder, 1, "reviews") / "verified.md"
    893:        rel = f"reviews/patch-1/{factory.run_records.VERIFIED}"
    896:        assert target == factory.patch_path(folder, 1, "reviews") / factory.run_records.VERIFIED
    964:    where = factory.patch_path(folder, 1, "reviews")
    989:    where = factory.patch_path(folder, 1, "reviews")

### Call 36

Command:
    sed -n 1,80p tests/test_patch_round.py; sed -n 400,520p tests/test_patch_round.py
Exit: 0
Output:
            elif out["next"] == "fix":
                with factory.patch_path(_folder(root), k, "fixes").open("a") as f:
                    f.write("fix\n")
            else:
                break
        assert (out["next"], out["recorded"]) == ("stop", True), out
        _gate_config(root, "true")


    def _to_done(root: Path, capsys, k: int) -> None:
        """Patch round `k`, just opened, through its report and a green gate to its done record."""
        _report(root, k)
        assert _run(capsys, factory.cmd_gate, root, "008", False, False, True)[0] == 0
        assert _verdicts(root, capsys, record=True)["next"] == "done"


    def test_a_patch_rounds_done_prints_what_landing_now_weighs(
        tmp_path, capsys, monkeypatch, terms, no_evidence_check
    ) -> None:
        """614 R14: `patch-verdicts --record` prints `landing` (`landing_facts()`) as it records `done`

### Call 37

Command:
    grep -n "record_review_build\|\.build\"\|patch_build_id\|def _reply\|def _replied" tests/*.py | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_autopilot.py:3414:def _reply(tmp_path: Path, text: str) -> dict:
    tests/test_evals.py:96:    assert out["unset"] == ["commands.build", "commands.scan"]
    tests/test_modules.py:318:    "patch_fixes", "patch_mended", "patch_review_due", "patch_lines", "patch_build_id",
    tests/test_modules.py:324:    "review_build", "record_review_build", "done_record",
    tests/test_patch_round.py:831:            factory.patch_round.record_review_build(root, folder, where / f"{role}.md", read)
    tests/test_patch_round.py:842:    assert factory.patch_round.record_review_build(root, folder, target, read) is None
    tests/test_patch_round.py:992:    assert factory.patch_round.record_review_build(root, folder, where / "code.md", read) is None
    tests/test_readiness.py:349:    assert out["unset"] == ["commands.build", "commands.scan"]
    tests/test_skills.py:147:        "commands.build",
    tests/test_skills.py:215:        "commands.build",
    tests/test_surface.py:408:    assert ("skill", "sdlc:ship") in readers["commands.build"]
    tests/test_surface.py:430:    for key in ("git.base", "git.push", "commands.build"):
    tests/test_tune.py:97:    "commands.check", "commands.round_check", "commands.land_rest", "commands.build",
    tests/test_tune.py:324:    assert under["commands.build"] == under["commands.build_when"] == slow
    tests/test_tune.py:343:        "commands.check", "commands.round_check", "commands.land_rest", "commands.build",
    tests/test_tune.py:403:            **_figures(_key(out, "commands.build")["figures"]),
    tests/train_driver.py:276:            assert factory.patch_round.record_review_build(tree, folder, reply, read) is None
    tests/train_driver.py:292:        assert factory.patch_round.record_review_build(tree, folder, verified, read) is None
    tests/train_driver.py:316:                assert factory.patch_round.record_review_build(tree, folder, reply, read) is None

### Call 38

Command:
    sed -n 810,845p tests/test_patch_round.py; sed -n 975,1000p tests/test_patch_round.py
Exit: 0
Output:
    ) -> None:
        """581 R6, R8: `agent` records what it writes in a train round for the build it read: a
        reviewer's mended reply, so the round goes on to its arbiter rather than asking the reviewer
        again, and the arbiter's `verified.md`, so the round ends `done` on it."""
        root = _ready(tmp_path)
        folder = _train_round(root, capsys, kept=("land-1: code: name the flag",))
        v = _verdicts(root, capsys)
        _reviewed(root, capsys, v["missing"])
        where = factory.patch_path(folder, 1, "reviews")
        (where / "code.md").write_text("It looks fine to me.\n", encoding="utf-8")
        read = factory.patch_round.review_build(root, folder)
        assert factory.patch_round.record_review_build(root, folder, where / "code.md", read) is None
        v = _verdicts(root, capsys)
        assert (v["next"], v["mend"]) == ("mend", ["code"]), v
        said = iter(["VERDICT: CHANGES\n- CHANGE: src/a.py:1: say why\n",
                     "- DROPPED: code: src/a.py:1: say why\n"])  # fmt: skip
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [next(said)], None, None, None))
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "reviewer-code.sessions").write_text(f"{uuid.uuid4()}\n", encoding="utf-8")
        code, out = _run(capsys, factory.cmd_agent, root, "008", "patch-mend", "code", None)

### Call 39

Command:
    grep -n "^def test_a_stopped_reviews_changes" tests/test_patch_round.py
Exit: 0
Output:
    467:def test_a_stopped_reviews_changes_are_offered_as_the_next_rounds_kept(

### Call 40

Command:
    timeout 600 uv run --group dev pytest -q tests/test_patch_round.py -k "reviews_again_only_after" 2>&1 | grep -E "^E  |^>|passed|failed" | head -10
Exit: 0
Stages: 1 0 0
Output:
    >       _replied(root, ["code"])
    >       assert read is not None, "a running round reads its build"
    E       AssertionError: a running round reads its build
    E       assert None is not None
    1 failed, 55 deselected in 1.24s

### Call 41

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/patch_round.py'
    s=open(p).read()
    old='''    """The running train round and the build its reviewer reads as its session starts (581 R6),
        `patch_build_id()`; None for a person's round, or none running."""
        state = factory.patch_state(root, folder)
        if not state or state["state"] != "running":
            return None
        ask = factory.patch_asks(root, folder).get(state["round"])
        if not ask or ask["opened"] is None:
            return None
    '''
    new='''    """The running patch round and the build its reviewer reads as its session starts (581 R6),
        `patch_build_id()`, a person's round as a train's (733); None with none running."""
        state = factory.patch_state(root, folder)
        if not state or state["state"] != "running":
            return None
        ask = factory.patch_asks(root, folder).get(state["round"])
        if not ask:
            return None
    '''
    assert old in s; s=s.replace(old,new)
    old='''        missing = [r for r in roles if not (where / f"{r}.md").is_file()]
    '''
    new='''        # A reply counts only for the build it read, as in a train's round (733).
            missing = [r for r in roles if not _reply_current(root, folder, where, r, built)]
    '''
    assert old in s; s=s.replace(old,new)
    old='''    """A train round's `reply` (a reviewer's `<role>.md`, a mend of it, or the arbiter's'''
    new='''    """A patch round's `reply` (a reviewer's `<role>.md`, a mend of it, or a train round's arbiter's'''
    assert old in s; s=s.replace(old,new)
    old='''    """Whether a train round's reply `<name>.md` (a reviewer's, or the arbiter's `verified`) is'''
    new='''    """Whether a patch round's reply `<name>.md` (a reviewer's, or the arbiter's `verified`) is'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    sed -n 676,690p plugins/factory/scripts/patch_round.py; timeout 600 uv run --group dev pytest -q tests/test_patch_round.py -k "reviews_again_only_after" 2>&1 | grep -E "^E  |^>|passed|failed" | head -10
Exit: 0
Stages: 0 0 0
Output:
        return (state["round"], built) if built else None


    def record_review_build(root: Path, folder: Path, reply: Path, read: tuple[int, str]) -> str | None:
        """A patch round's `reply` (a reviewer's `<role>.md`, a mend of it, or a train round's arbiter's
        `verified.md`), just written by `cmd_agent`: the build its session read as it started
        (`review_build()`, 581 R6) and the reply's hash as written, in `<name>.build` beside it,
        vouched before it is written, so the reply counts only for that build and only as the script
        wrote it (`_reply_current()`). Why it couldn't, or None."""
        _, built = read
        path = reply.with_suffix(".build")
        try:
            said = reply.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as e:
            return f"couldn't read {reply.relative_to(folder).as_posix()}: {e}"
    1 passed, 55 deselected in 6.05s

### Call 42

Command:
    grep -n "_reply_current(root, folder, where, r, built)\]" plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    535:        missing = [r for r in roles if not _reply_current(root, folder, where, r, built)]
    597:    missing = [r for r in roles if not _reply_current(root, folder, where, r, built)]

### Call 43

Command:
    timeout 600 uv run --group dev pytest -q tests/test_patch_round.py -k "reviews_again_only_after" 2>&1 | grep -E "^E  |^>|passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    >       assert (out["next"], out["missing"]) == ("review", ["code"]), out
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'next': 'done', 'why': None, ...}
    E       assert ('done', []) == ('review', ['code'])
    E
    E         At index 0 diff: 'done' != 'review'
    E         Use -v to get more diff

### Call 44

Command:
    timeout 800 uv run --group dev pytest -q -n 1 tests/test_patch_round.py tests/test_land.py tests/test_patch_lifecycle.py tests/test_modules.py 2>&1 | tail -12
Exit: 0
Stages: 1 0
Output:
            (where / "code.md").write_text("VERDICT: CHANGES\n- CHANGE: a.py:1: say more\n", "utf-8")
    >       assert _verdicts(root, capsys, record=True)["next"] == "stop"
    E       AssertionError: assert 'review' == 'stop'
    E
    E         - stop
    E         + review

    tests/test_patch_round.py:522: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_patch_round.py::test_patch_verdicts_walks_a_round_to_done_and_to_each_stop
    FAILED tests/test_patch_round.py::test_a_stopped_reviews_changes_are_offered_as_the_next_rounds_kept
    2 failed, 687 passed in 333.18s (0:05:33)

### Call 45

Command:
    python3 - <<'EOF'
    p='tests/test_patch_round.py'
    s=open(p).read()
    old='''        where = factory.patch_path(_folder(one), 1, "reviews")
            where.mkdir(parents=True)
            for role in out["missing"]:
                (where / f"{role}.md").write_text("VERDICT: PASS\\n", encoding="utf-8")
            (where / "code.md").write_text(reply, encoding="utf-8")
            out = _verdicts(one, capsys)
    '''
    new='''        _replied(one, out["missing"])
            _replied(one, ["code"], reply)
            out = _verdicts(one, capsys)
    '''
    assert old in s; s=s.replace(old,new)
    old='''    where = factory.patch_path(_folder(root), 1, "reviews")
        where.mkdir(parents=True)
        for role in ("code",):
            (where / f"{role}.md").write_text("VERDICT: PASS\\n", encoding="utf-8")
        (where / "code.md").write_text("VERDICT: CHANGES\\n- CHANGE: a.py:1: say more\\n", "utf-8")
        assert _verdicts(root, capsys, record=True)["next"] == "stop"
    '''
    new='''    _replied(root, ["code"], "VERDICT: CHANGES\\n- CHANGE: a.py:1: say more\\n")
        assert _verdicts(root, capsys, record=True)["next"] == "stop"
    '''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_patch_round.py -k "walks_a_round_to_done or stopped_reviews_changes or reviews_again" 2>&1 | grep -E "^E  |^>|passed|failed" | head -10
Exit: 0
Stages: 0 0 0
Output:
    3 passed, 53 deselected in 8.24s

### Call 46

Command:
    grep -ln '"reviews")\|reviews/patch-\|"patch-review"' tests/*.py
Exit: 0
Output:
    tests/test_factory_agent.py
    tests/test_folder_ignores.py
    tests/test_land.py
    tests/test_patch_round.py
    tests/test_prompts.py
    tests/test_ship_rounds.py
    tests/test_train.py
    tests/train_driver.py

### Call 47

Command:
    grep -n '"reviews")\|reviews/patch-\|"patch-review"' tests/test_factory_agent.py tests/test_folder_ignores.py tests/test_prompts.py tests/test_ship_rounds.py tests/test_train.py | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_prompts.py:561:    c.write("reviews/patch-1/code.md", "VERDICT: CHANGES\n- CHANGE: src/a.py:1: rename a\n")
    tests/test_prompts.py:728:    "patch-review": lambda c: _patch(c, "patch-review", "code"),
    tests/test_prompts.py:732:        c, "patch-review", "code", ask=TRAIN_KEPT_ASK, train=True, next="check"
    tests/test_prompts.py:749:        c.write("reviews/patch-1/code.md", "It looks fine to me.\n"),
    tests/test_prompts.py:750:        _patch(c, "patch-mend", "code", ("reviews/patch-1/code.md: no verdict reads",)),
    tests/test_ship_rounds.py:128:    return json.loads(marker.read_text(encoding="utf-8")).get("reviews") if marker.exists() else []
    tests/test_train.py:971:    assert not list((_folder(tree) / "reviews").glob("land-*")), "no landing round opened"
    tests/test_train.py:4027:        for land in (_folder(tree) / "reviews").glob("land-*"):
    tests/test_train.py:4961:            where = factory.patch_path(_folder(tree), 1, "reviews")
    tests/test_train.py:5412:    reviews.rename(tmp_path / "reviews")
    tests/test_train.py:5417:    (tmp_path / "reviews").rename(reviews)
    tests/test_train.py:7203:        ["agent", "002-bb", "--task", "patch-review", "--role", "code"],
    tests/test_train.py:7204:        ["agent", "002-bb", "--task", "patch-review", "--role", "test"],
    tests/test_train.py:7393:    reply = factory.patch_path(folder, k, "reviews") / f"{role}.md"
    tests/test_train.py:7401:    where = factory.patch_path(folder, k, "reviews") / factory.run_records.VERIFIED
    tests/test_train.py:8382:    reply = factory.patch_path(folder, k, "reviews") / f"{role}.md"
    tests/test_train.py:9511:        (["agent", "001-aa", "--task", "patch-review", "--role", "test"], low),
    tests/test_train.py:9512:        (["agent", "003-cc", "--task", "patch-review", "--role", "code"], up),
    tests/test_train.py:9513:        (["agent", "003-cc", "--task", "patch-review", "--role", "test"], up),
    tests/test_train.py:9568:    reviewed = [s for s in steps if s[0] in ("patch-review", "patch-arbitrate")]

### Call 48

Command:
    grep -n "amended\|for the build it read\|\.build\b\|UNTRACKED\|snapshot names\|untracked" plugins/factory/README.md | head -30
Exit: 0
Stages: 0 0
Output:
    318:  only by paths (a patch round's, amended in) that `build_when` and `[review] sensitive` both miss, on the same
    368:  lower's; they take their steps side by side, neither amended until both are done, the lower's
    372:  runs again on the lower amended in. A `FAULT` naming three changes or one twice is refused and
    396:  amended into that commit (`Patched (patch-<k>): …`) when
    536:  `[commands] build` due, and no path outside the change folders untracked as the round ran,
    586:  (`build/round-<N>.gate.md`, `build/land-<n>.gate.md`, `build/land-<n>.build.md`,
    1120:(patch-<k>): …` paragraph and its `build/patch-<k>.amended` record, so one `land` takes it and
    1129:| `check` | a train's round alone: `gate --patch` and each of its reviewers, the roles whose kept lines it builds and security on a sensitive path (`agent --task patch-review`), started together, each reply counted for the build its se
    1132:| `arbitrate` | a train's round alone: the arbiter's `reviews/patch-<k>/verified.md` (`agent --task patch-arbitrate`), when a reviewer asks for changes, weighed only for the build it read and as `agent` wrote it (`verified.build`) | `A
    1524:  build/land-<n>.untracked      the untracked paths outside the folder as a fix at landing
    1642:                                opened on> and UNTRACKED: <path>, a line each; one of a pair,
    1653:  build/patch-<k>.amended       the paths a landing took into the change's commit: its first
    2109:`build/land-<n>.build.md`), and an agent's full run of the check, one row in the records ledger,

### Call 49

Command:
    sed -n 1095,1140p plugins/factory/README.md; sed -n 1636,1662p plugins/factory/README.md
Exit: 0
Output:
                                    PAIRED-ABOVE: or PAIRED-BELOW: <the change beside it>
      build/patch-<k>.md            its builder's report, with a BUILT: line for each answer built
                                    and its ## Evidence; build/patch-<k>.evidence.md its record
      build/patch-<k>.gate.md       its gate's attempts, in a build round's shape; .fixes, one line
                                    for each time its red gate went back to the builder
      build/patch-<k>.done.md       DONE and REVIEWED: yes or no, with build/patch-<k>.snapshot, the
                                    round's hashes, and GATE: tip for a pair's upper round; or
                                    build/patch-<k>.stop.md, STOP and WHY:
      build/patch-<k>.aside.md      a pair's upper round set aside, vouched: ASIDE, WHY:, SHARED:
                                    <path> a line each and ASIDE-TREE: <its tree as set aside>
      build/patch-<k>.amended       the paths a landing took into the change's commit: its first
                                    commit, or an amend of a put-back change's
      reviews/patch-<k>/<role>.md   each reviewer's reply, when the round's review was due
      runs/stopped.md               while the run is stopped: STOPPED: ship, mend, reask, hand,
                                    parked or rerun, the NEXT: step in a few words, a longer
                                    sentence saying why, each
                                    - PROBLEM: as verdicts worded it, and, for a run that had
                                    stopped early, its - STUCK: and - UNTESTABLE: lines; removed by
                                    the first reading that finds the cause gone
      runs/step.md                  the step the supervisor's last reading named, for the board's

### Call 50

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    reps=[
    ('''(patch-<k>): …` paragraph and its `build/patch-<k>.amended` record, so one `land` takes it and
    the train stacks it next.
    ''','''(patch-<k>): …` paragraph and its `build/patch-<k>.amended` record, so one `land` takes it and
    the train stacks it next. A round is in the commit only once that commit holds its record, so an
    amend git refused, or one cut short, is made by the next `land`. A file untracked outside the change
    folders as a round opened, which neither the build nor an earlier round wrote, is refused by name
    at the landing, as it is with no patch round; each reviewer's reply counts only for the build it
    read, so an edit after it asks for that review again.
    '''),
    ('''| `review` | every full-depth reviewer's reply (`agent --task patch-review`), when the review is due | `AGENT_TIMEOUT`, the reviewers together |''',
    '''| `review` | every full-depth reviewer's reply (`agent --task patch-review`), when the review is due, each counted only for the build its session read and as `agent` wrote it (`<role>.build`) | `AGENT_TIMEOUT`, the reviewers together |'''),
    ('''  reviews/patch-<k>/<role>.md   each reviewer's reply, when the round's review was due
    ''','''  reviews/patch-<k>/<role>.md   each reviewer's reply, when the round's review was due, with
                                    <role>.build, the build it read and the reply's hash
    '''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a[:40]
        s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    grep -rn "\.build\b.*train\|for a person's round\|a train's round alone: .*build" plugins/factory/README.md docs/*.md | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:1133:| `check` | a train's round alone: `gate --patch` and each of its reviewers, the roles whose kept lines it builds and security on a sensitive path (`agent --task patch-review`), started together, each reply co
    plugins/factory/README.md:1136:| `arbitrate` | a train's round alone: the arbiter's `reviews/patch-<k>/verified.md` (`agent --task patch-arbitrate`), when a reviewer asks for changes, weighed only for the build it read and as `agent` wrote
    docs/REFERENCE.md:3206:`build/land-<n>.gate.md`, `build/patch-<k>.gate.md` and `build/land-<n>.build.md`, `runs/step.md`, `runs/land-step.md`, `runs/land-train.md`,

### Call 51

Command:
    python3 - <<'EOF'
    import re
    p='plugins/factory/scripts/patch_round.py'
    s=open(p).read()
    a='''A done round is landed by the landing commit, never here: `patch_unamended()` names the done
    rounds no vouched `build/patch-<k>.amended` record says are in a change's landing commit yet, and
    `patch_amended()` those it does,'''
    b='''A done round is landed by the landing commit, never here: `patch_unamended()` names the done
    rounds whose vouched `build/patch-<k>.amended` record `HEAD` doesn't hold as it stands (733), and
    `patch_amended()` those whose record says they are in it,'''
    assert a in s; s=s.replace(a,b)
    a='''    (`no_review_why()`, R7); `done` once the report reads,
        the gate's newest attempt is a vouched PASS on this build and every due reviewer passed; else'''
    b='''    (`no_review_why()`, R7), each reply counted only for the build it read (`_reply_current()`,
        733); `done` once the report reads,
        the gate's newest attempt is a vouched PASS on this build and every due reviewer passed; else'''
    assert a in s; s=s.replace(a,b)
    open(p,'w').write(s)
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    a='''        # A train round's reviewer, mend of one or arbiter reads the build as it stands now (581
            # R6, R8): its reply is recorded for that build, as written.'''
    b='''        # A patch round's reviewer, mend of one or arbiter reads the build as it stands now (581
            # R6, R8, 733): its reply is recorded for that build, as written.'''
    assert a in s; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts tests/test_land.py tests/test_patch_round.py tests/test_patch_lifecycle.py && uv run --group dev ruff format --check plugins/factory/scripts tests
Exit: 1
Output:
    E501 Line too long (122 > 100)
      --> plugins/factory/scripts/patch_round.py:22:101
       |
    20 | A done round is landed by the landing commit, never here: `patch_unamended()` names the done
    21 | rounds whose vouched `build/patch-<k>.amended` record `HEAD` doesn't hold as it stands (733), and
    22 | `patch_amended()` those whose record says they are in it, while `_amend_patch()`, which runs the amend, and the reading of
       |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^
    23 | what it stages stay in `landing.py`, the factory's one place that commits. Every constant, regex
    24 | and record path the round reads (`PATCH_FIXES`, `PATCH_STEPS`, `NO_PATCH_AUTOPILOT` …) and the
       |

    Found 1 error.

### Call 52

Command:
    uv run --group dev ruff check plugins/factory/scripts tests && uv run --group dev ruff format --check plugins/factory/scripts tests; git status --short
Exit: 0
Output:
    All checks passed!
    237 files already formatted
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/patch_round.py
     M tests/test_land.py
     M tests/test_patch_lifecycle.py
     M tests/test_patch_round.py
    ?? .sdlc/work/

### Call 53

Command:
    git grep -n "reviews/patch-\|patch-<k>.amended\|<role>.build" -- README.md docs plugins/factory/README.md scripts/run_records.py | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:1120:(patch-<k>): …` paragraph and its `build/patch-<k>.amended` record, so one `land` takes it and
    plugins/factory/README.md:1133:| `check` | a train's round alone: `gate --patch` and each of its reviewers, the roles whose kept lines it builds and security on a sensitive path (`agent --task patch-review`), started together, each reply co
    plugins/factory/README.md:1135:| `review` | every full-depth reviewer's reply (`agent --task patch-review`), when the review is due, each counted only for the build its session read and as `agent` wrote it (`<role>.build`) | `AGENT_TIMEOUT`
    plugins/factory/README.md:1136:| `arbitrate` | a train's round alone: the arbiter's `reviews/patch-<k>/verified.md` (`agent --task patch-arbitrate`), when a reviewer asks for changes, weighed only for the build it read and as `agent` wrote
    plugins/factory/README.md:1657:  build/patch-<k>.amended       the paths a landing took into the change's commit: its first
    plugins/factory/README.md:1659:  reviews/patch-<k>/<role>.md   each reviewer's reply, when the round's review was due, with
    plugins/factory/README.md:1660:                                <role>.build, the build it read and the reply's hash
    scripts/run_records.py:1235:# (`build/patch-<k>.*`, `reviews/patch-<k>/`), so `verdicts`, `newest_round()` and the round counts
    scripts/run_records.py:1270:    "aside": "build/patch-{k}.aside.md", "reviews": "reviews/patch-{k}",
    scripts/run_records.py:2070:    its vouched gate, `reviews/patch-<k>/`), its `state` and `why` by `patch_reading()`'s rule

### Call 54

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 733 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 6.904 tests/test_factory_sweep.py
    remote-gate-time 1.915 tests/test_fake_gh.py
    remote-gate-time 0.088 tests/test_git_template.py
    remote-gate-time 0.277 tests/test_playbook.py
    remote-gate-time 6.975 tests/test_prompt_paths.py
    remote-gate-time 6.574 tests/test_push.py
    remote-gate-time 1.646 tests/test_records_ledger.py
    remote-gate-time 11.682 tests/test_register_move.py
    remote-gate-time 7.964 tests/test_resolve.py
    remote-gate-time 2.853 tests/test_ship_marker.py
    remote-gate-time 7.102 tests/test_skills.py
    remote-gate-time 0.368 tests/test_spawn_git.py
    remote-gate-time 2.580 tests/test_stalled.py
    remote-gate-time 1.115 tests/test_suite_cost.py
    remote-gate-time 684.216 tests/test_train.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[sensitive] - AssertionError: {'change': '002-bb', 'round': 1, 'next': 'review', 'why': None, ...}
    FAILED tests/test_train.py::test_a_restack_conflict_after_a_pair_resolves_as_serial - AssertionError: {'state': 'refused', 'refusals': ['edited outside its conflicted files: README.md']}
    Remote gate red (red at gate (2): pytest): run 52791370346

### Call 55

Command:
    grep -n "def test_a_fix_the_green_build_cant_cover_runs_it_in_full\|def test_a_restack_conflict_after_a_pair_resolves_as_serial" tests/test_train.py
Exit: 0
Output:
    5156:def test_a_fix_the_green_build_cant_cover_runs_it_in_full(
    9813:def test_a_restack_conflict_after_a_pair_resolves_as_serial(tmp_path, capsys) -> None:

### Call 56

Command:
    sed -n 5140,5240p tests/test_train.py
Exit: 0
Output:
        _ran_in_full(bb, readings)


    def test_a_stack_matches_only_the_same_changes_in_the_same_order(tmp_path) -> None:
        """427: `_stack_matches()` holds for a commit exactly as many commits above the base as the
        train's changes, each bringing in the change at its place; the same count in another order,
        another change in one's place, or another base, never."""
        root = _plain_repo(tmp_path)
        base = _git(root, "rev-parse", "HEAD")
        for name in ("001-aa", "002-bb"):
            folder = root / ".sdlc" / "work" / name
            folder.mkdir(parents=True)
            (folder / "intent.md").write_text("---\nid: x\n---\n", encoding="utf-8")
            _git(root, "add", "-A")
            _git(root, "commit", "-q", "-m", name)
        tip = _git(root, "rev-parse", "HEAD")
        matches = factory.train._stack_matches
        assert matches(root, tip, base, ["001-aa", "002-bb"])
        assert not matches(root, tip, base, ["002-bb", "001-aa"]), "reordered"
        assert not matches(root, tip, base, ["003-cc", "002-bb"]), "another change below the tip"

### Call 57

Command:
    timeout 800 uv run --group dev pytest -q -p no:randomly tests/test_train.py -k "test_a_fix_the_green_build_cant_cover_runs_it_in_full or test_a_restack_conflict_after_a_pair_resolves_as_serial" 2>&1 | grep -E "^E  |^>|passed|failed|FAILED" | head -20
Exit: 0
Stages: 1 0 0
Output:
    >       bb, readings = _kept_then_fixed(tmp_path, capsys, fixed, sensitive, how)
    >           assert out["next"] == "done" and out["recorded"], out
    E           AssertionError: {'change': '002-bb', 'round': 1, 'next': 'review', 'why': None, ...}
    E           assert ('review' == 'done'
    E
    E             - done
    E             + review)
    >       readings += drive_train(factory, root, capsys, builder=builder, resolve=resolve,
            that failed). A `commit` runs what the reading
    >               assert code == 0, done
    E               AssertionError: {'state': 'refused', 'refusals': ['edited outside its conflicted files: README.md']}
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[sensitive]
    FAILED tests/test_train.py::test_a_restack_conflict_after_a_pair_resolves_as_serial
    2 failed, 3 passed, 498 deselected in 24.81s

### Call 58

Command:
    grep -n "def _kept_then_fixed" tests/test_train.py; sed -n 4930,4990p tests/test_train.py
Exit: 0
Output:
    def _kept_then_fixed(
        tmp_path: Path,
        capsys,
        fixed: str,
        sensitive: list[str] | None = None,
        how: str = "same",
        when: str | None = "^src/",
        before=None,
    ) -> tuple[Path, list[dict]]:
        """Change bb (002), editing `src/`, which `build_when` (`^src/` unless given) calls the build
        for, lands alone on a base that moved, so its landing round is reviewed: the build passes at
        the tip, the review keeps a change and the train puts it back. The person's patch round builds
        the kept line by editing `fixed` (456). `how`: `same` reruns bb alone on the same base,
        `moved` after the base moves, `batch` with aa (001) stacked under it. `before(tree)` runs on
        bb's worktree before the rerun begins. Returns bb's worktree and the second train's
        readings."""
        root = _build_repo(
            tmp_path, build="true", when=when, sensitive=[*(sensitive or []), LIGHT_PATH]
        )
        aa = _ready(root, "aa", {"aa.txt": "aa\n"})

### Call 59

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    a='''            where = factory.patch_path(_folder(tree), 1, "reviews")
                where.mkdir(parents=True, exist_ok=True)
                for role in out["missing"]:
                    (where / f"{role}.md").write_text(verdict(factory, role), encoding="utf-8")
                code, out = _run(capsys, factory.patch_round.cmd_patch_verdicts, tree, num, True)'''
    b='''            # Each reply as `agent` writes it, for the build it read (733).
                folder = _folder(tree)
                read = factory.patch_round.review_build(tree, folder)
                where = factory.patch_path(folder, 1, "reviews")
                where.mkdir(parents=True, exist_ok=True)
                for role in out["missing"]:
                    (where / f"{role}.md").write_text(verdict(factory, role), encoding="utf-8")
                    reply = where / f"{role}.md"
                    assert factory.patch_round.record_review_build(tree, folder, reply, read) is None
                code, out = _run(capsys, factory.patch_round.cmd_patch_verdicts, tree, num, True)'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    sed -n 9813,9900p tests/test_train.py
Exit: 0
Output:
        elif way == "--stop":
            code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
            assert code == 0, out
            for tree in (trees[0], trees[2]):
                now = factory.patch_state(tree, _folder(tree))
                assert (now["state"], now["why"]) == ("stopped", factory.train.PUT_BACK_WHY), now
            return
        else:
            gone = names[2] if way == "eject" else names[0]
            state = json.loads(_state_file(root).read_text(encoding="utf-8"))
            cause = "refusal" if way == "eject" else "marshal"
            state["changes"][gone].update(fault=f"{way} in a test", fault_cause=cause)
            _state_file(root).write_text(json.dumps(state), encoding="utf-8")
            code, out = _run(capsys, factory.train.cmd_train, root, eject=gone)
            assert code == 0, out["refusals"]
            after = []
            if gone == names[0]:
                after = drive_train(factory, root, capsys, builder=_own_fix, marshal=_ruling(),
                                    until=lambda r: r["next"] == "patch-end")  # fmt: skip
                assert after[-1]["change"] == names[2], after[-1]

### Call 60

Command:
    grep -rn "edited outside its conflicted files" scripts plugins/factory/scripts | head; sed -n 440,475p plugins/factory/scripts/train.py; sed -n 1405,1420p plugins/factory/scripts/train.py; sed -n 1575,1600p plugins/factory/scripts/train.py; sed -n 3060,3075p plugins/factory/scripts/train.py
Exit: 0
Output:
        mine = state["changes"][folder.name]
        if mine.get("patched") != k:
            # The amended commit is the one that lands, though an empty round changed only its
            # records, which step 2 never re-reads: what is above re-stacks on it, the gates read it.
            mine["patched"] = k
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

### Call 61

Command:
    sed -n 4540,4600p plugins/factory/scripts/train.py
Exit: 0
Output:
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

### Call 62

Command:
    timeout 800 uv run --group dev pytest -q -p no:randomly tests/test_train.py -k "test_a_fix_the_green_build_cant_cover_runs_it_in_full or test_a_restack_conflict_after_a_pair_resolves_as_serial" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .....                                                                    [100%]
    5 passed, 498 deselected in 30.10s

### Call 63

Command:
    sed -n 250,340p tests/train_driver.py
Exit: 0
Output:
            assert code == 0, done
            code, done = _run(capsys, factory.landing.cmd_land_patched, tree, num)
            assert code == 0, done
            out["did"] = done
        else:
            raise AssertionError(f"the driver can't take the step {nxt!r}: {out}")


    # ---------------------------------------------------------------- a stand-in `claude` on PATH

    FAKE_CLAUDE = """\
    #!/usr/bin/env python3
    import json, os, re, subprocess, sys, time
    from pathlib import Path

    # As a real session streams them (244): a Bash call for each command the reply cites with an
    # `exit:` line, its result an error with `Exit code <n>` when that exit isn't 0.
    def bash_calls(reply, tag):
        cmd, n = None, 0
        for line in reply.splitlines():

### Call 64

Command:
    timeout 800 uv run --group dev pytest -q -p no:randomly tests/test_train.py -k "test_a_restack_conflict_after_a_pair_resolves_as_serial" -l 2>&1 | grep -E "^(out|readings|nxt|name|tree|files|steps) +=" | cut -c1-1500 | head
Exit: 0
Stages: 1 0 0 0
Output:
    readings   = [{'under_way': True, 'next': 'marshal', 'change': '001-aa', 'worktree': '/private/var/folders/77/7hp7dyv131s3j_278136t...t8cr0000gn/T/pytest-of-<term>/pytest-6200/test_a_restack_conflict_after_0/host/.claude/worktrees/003-cc
    nxt        = 'resolve'
    out        = {'under_way': True, 'next': 'resolve', 'change': '003-cc', 'worktree': '<tmp>/pytest-of-<user>/pytest-6200/test_a_restack_conflict_after_0/host/.claude/worktrees/003-cc', ..
    readings   = [{'under_way': True, 'next': 'patch', 'change': '001-aa', 'worktree': '/private/var/folders/77/7hp7dyv131s3j_278136t8c...t8cr0000gn/T/pytest-of-<term>/pytest-6200/test_a_restack_conflict_after_0/host/.claude/worktrees/002-bb
    tree       = PosixPath('<tmp>/pytest-of-<user>/pytest-6200/test_a_restack_conflict_after_0/host/.claude/worktrees/003-cc')

### Call 65

Command:
    timeout 800 uv run --group dev pytest -q -p no:randomly tests/test_train.py -k "test_a_restack_conflict_after_a_pair_resolves_as_serial" -l -vv 2>&1 | grep -E "^readings +=" | head -1 | python3 -c "
    import sys,re
    s=sys.stdin.read()
    for m in re.finditer(r\"'next': '([^']+)', 'change': '([^']+)'\", s): print(m.groups())
    " ; timeout 800 uv run --group dev pytest -q -p no:randomly tests/test_train.py -k "test_a_restack_conflict_after_a_pair_resolves_as_serial" -l -vv 2>&1 | grep -E "^out +=" | head -1 | cut -c1-3000
Exit: 0
Stages: 1 0 0 0
Output:
    ('marshal', '001-aa')
    out        = {'under_way': True, 'next': 'resolve', 'change': '003-cc', 'worktree': '<tmp>/pytest-of-<user>/pytest-6202/test_a_restack_conflict_after_0/host/.claude/worktrees/003-cc', ..

### Call 66

Command:
    grep -n "def drive_train" -A60 tests/train_driver.py | grep -n "readings.append\|out = \|code, out" | head
Exit: 0
Stages: 0 0 0
Output:
    48:105-        code, out = _run(
    54:111-        code, out = _run(capsys, factory.train.cmd_train, root)
    55:112-        readings.append(out)

### Call 67

Command:
    sed -n 108,116p tests/train_driver.py
Exit: 0
Output:
            assert code == 0 and out["state"] == "begun", out
        readings: list[dict] = []
        for _ in range(limit):
            code, out = _run(capsys, factory.train.cmd_train, root)
            readings.append(out)
            nxt = out.get("next")
            if until is not None and until(out):
                return readings
            if nxt in (None, "done"):

### Call 68

Command:
    timeout 800 uv run --group dev pytest -q -s -p no:randomly tests/test_train.py -k "test_a_restack_conflict_after_a_pair_resolves_as_serial" 2>&1 | grep DBG > /tmp/733-new.txt; cat /tmp/733-new.txt
Exit: 0
Output:
                import sys; print("DBG", out.get("next"), out.get("change"), out.get("round"), out.get("files"), file=sys.stderr)  # noqa

### Call 69

Command:
    rm -f /tmp/733-dbg.txt; timeout 800 uv run --group dev pytest -q -p no:randomly tests/test_train.py -k "test_a_restack_conflict_after_a_pair_resolves_as_serial" 2>&1 | tail -1; cat /tmp/733-dbg.txt
Exit: 0
Output:
    1 failed, 502 deselected in 7.43s
    DBG marshal 001-aa None None
    DBG commit 001-aa None None
    DBG commit 002-bb None None
    DBG commit 003-cc None None
    DBG stack 002-bb None None
    DBG stack 003-cc None None
    DBG gate 003-cc None None
    DBG marshal 003-cc None None
    DBG patch 001-aa None None
    DBG patch 001-aa None None
    DBG patch-build 001-aa 1 None
    DBG patch-check 001-aa 1 None
    DBG patch-end 001-aa 1 None
    DBG patch-end 003-cc 1 None
    DBG stack 002-bb None None
    DBG stack 003-cc None None
    DBG patch-end 003-cc 1 None
    DBG resolve 003-cc 2 []

### Call 70

Command:
    grep -n "REBASE_HEAD\|def _rebasing\|def rebasing\|rebase-merge" plugins/factory/scripts/factory.py plugins/factory/scripts/train.py plugins/factory/scripts/landing.py | head -20
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:987:    `rebase-merge/head-name` while HEAD is detached: a landing's conflict is still its change's."""
    plugins/factory/scripts/factory.py:991:    for name in ("rebase-merge", "rebase-apply"):
    plugins/factory/scripts/factory.py:1001:def _rebasing(root: Path) -> bool:
    plugins/factory/scripts/factory.py:1003:    `rebase-merge/` (or `rebase-apply/`) until it ends. Never `REBASE_HEAD`, which outlives it.
    plugins/factory/scripts/factory.py:1005:    out = _git(root, "rev-parse", "--git-path", "rebase-merge", "--git-path", "rebase-apply")
    plugins/factory/scripts/factory.py:13889:    frozenset("12"): ("this change", 2, "HEAD", "REBASE_HEAD"),
    plugins/factory/scripts/factory.py:13890:    frozenset("13"): ("the change it is stacked on", 3, "REBASE_HEAD", "HEAD"),
    plugins/factory/scripts/factory.py:13926:    base = _git(root, "merge-base", "HEAD", "REBASE_HEAD") or ""
    plugins/factory/scripts/factory.py:13927:    # `REBASE_HEAD` outlives its rebase: the commits are read only while one is under way.
    plugins/factory/scripts/train.py:149:    `REBASE_HEAD`'s own paths (`_replayed()`, `_staged()`)."""
    plugins/factory/scripts/train.py:158:    """`REBASE_HEAD`'s own paths, each with its status letter (`A`, `M`, `D`, ...), from one
    plugins/factory/scripts/train.py:160:    only while a rebase is under way, since `REBASE_HEAD` outlives it. None when git fails."""
    plugins/factory/scripts/train.py:163:        "REBASE_HEAD",
    plugins/factory/scripts/train.py:192:    """Whether `path`'s text in `root` is neither `HEAD`'s nor `REBASE_HEAD`'s: a resolution
    plugins/factory/scripts/train.py:196:             for rev in ("HEAD", "REBASE_HEAD")]  # fmt: skip
    plugins/factory/scripts/train.py:4400:    `--continue` refuses when no rebase is under way, since `REBASE_HEAD` outlives one. It checks
    plugins/factory/scripts/train.py:4406:    every staged path is one of those or `REBASE_HEAD`'s own (`_replayed()`, `_staged()` and the
    plugins/factory/scripts/train.py:4504:    # `REBASE_HEAD` outlives its rebase: with none under way, nothing is read or staged (198 R8).
    plugins/factory/scripts/train.py:4521:        why = "git couldn't read the index or REBASE_HEAD in the change's worktree"
    plugins/factory/scripts/train.py:4570:    # in the worktree, and a staged path must be one of those or `REBASE_HEAD`'s own (198 R1-R4):

### Call 71

Command:
    sed -n 1001,1012p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def _rebasing(root: Path) -> bool:
        """Whether a rebase is under way in `root`, stopped at a conflict: git keeps its state in
        `rebase-merge/` (or `rebase-apply/`) until it ends. Never `REBASE_HEAD`, which outlives it.
        Both paths from one `rev-parse`, a line each (407)."""
        out = _git(root, "rev-parse", "--git-path", "rebase-merge", "--git-path", "rebase-apply")
        for where in (out or "").splitlines():
            path = Path(where) if where else None
            if path is not None and not path.is_absolute():
                path = root / path
            if path is not None and path.is_dir():
                return True
        return False

### Call 72

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/patch_round.py'
    s=open(p).read()
    a='''    with the same text (733), so an amend git refused, or a process killed after the record was
        written, reads as unfinished; a `HEAD` git can't read holds none."""'''
    b='''    with the same text (733), so an amend git refused, or a process killed after the record was
        written, reads as unfinished; a `HEAD` git can't read holds none. While a rebase is stopped on
        a conflict, the commit it replays (`REBASE_HEAD`) is the change's own, and is read instead."""'''
    assert a in s; s=s.replace(a,b)
    a='''    """Whether the `.amended` record at `record` is vouched and `HEAD` holds it as it stands."""
        if not factory.vouched(root, folder, record):
            return False
        code, held = factory._git_call(
            root, ("cat-file", "blob", f"HEAD:{record.relative_to(root).as_posix()}"), "text"
        )'''
    b='''    """Whether the `.amended` record at `record` is vouched and the change's commit holds it as
        it stands (`patch_unamended()`)."""
        if not factory.vouched(root, folder, record):
            return False
        commit = "REBASE_HEAD" if factory._rebasing(root) else "HEAD"
        code, held = factory._git_call(
            root, ("cat-file", "blob", f"{commit}:{record.relative_to(root).as_posix()}"), "text"
        )'''
    assert a in s; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    rm -f /tmp/733-dbg.txt; timeout 800 uv run --group dev pytest -q -p no:randomly tests/test_train.py -k "test_a_restack_conflict_after_a_pair_resolves_as_serial" 2>&1 | tail -1; cat /tmp/733-dbg.txt
Exit: 0
Output:
    DBG stack 002-bb None None
    DBG stack 003-cc None None
    DBG gate 003-cc None None
    DBG marshal 003-cc None None
    DBG patch 001-aa None None
    DBG patch 001-aa None None
    DBG patch-build 001-aa 1 None
    DBG patch-check 001-aa 1 None
    DBG patch-end 001-aa 1 None
    DBG patch-end 003-cc 1 None
    DBG stack 002-bb None None
    DBG stack 003-cc None None
    DBG resolve 003-cc 2 ['README.md']
    DBG gate 003-cc None None
    DBG review 002-bb None None
    DBG review 003-cc None None
    DBG close 001-aa None None
    DBG close 002-bb None None
    DBG close 003-cc None None
    DBG done None None None

### Call 73

Command:
    git diff --stat tests/train_driver.py; timeout 800 uv run --group dev pytest -q -p no:randomly tests/test_train.py -k "test_a_restack_conflict_after_a_pair_resolves_as_serial" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
            that failed). A `commit` runs what the reading
    E               AssertionError: {'state': 'refused', 'refusals': ['edited outside its conflicted files: README.md']}
    1 failed, 502 deselected in 6.78s

### Call 74

Command:
    uv run --group dev ruff check plugins/factory/scripts tests && uv run --group dev ruff format --check plugins/factory/scripts tests && git status --short && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 733 2>&1 | tail -6
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    237 files already formatted
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/patch_round.py
     M tests/test_land.py
     M tests/test_patch_lifecycle.py
     M tests/test_patch_round.py
     M tests/test_train.py
    ?? .sdlc/work/

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 75

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 733 2>&1 | tail -3; echo "exit=$?"
Exit: 0
Output:
    733-a-landing-trusts-only-what-a-patch-round-did: this code already passed an earlier check (2026-12-30T16:52:17Z), which the round's snapshot takes as its gate; nothing ran
    exit=0

