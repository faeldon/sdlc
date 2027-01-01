# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f5910e2a-9584-4577-beb7-a41bb9e5538a
Task: build

### Call 1

Command:
    ls .sdlc/work/814-one-reading-of-who-made-each-edit && cat .sdlc/work/814-one-reading-of-who-made-each-edit/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Derive "there before" from the trees instead of the ask's `UNTRACKED:` list.** A path in the opening tree but not in the commit would do on a put-back. At a first landing the build's own new files match too, so it needs the build's snap
    - **Record what each round owns as it ends.** That would add a record line, and records from earlier versions lack it, so the reading from trees would have to stay alongside.
    - **Move `_patch_item()` into the module**, as the seed proposed. It builds the commit's `.amended` record and `Patched (patch-<k>)` paragraph. Its filter of paths is what git can stage, not who made them. 500 R5 keeps it beside the commit
    - **Move `_patch_diff()`.** Its callers all read a round still running, whose build is the worktree. That is the intent's one exception, and the guard's list names it.
    - **Move `_round_diffs()`.** It carries a round's content onto the pre-train commit and decides no owner. Moving it would put a write-side helper into a module that only reads.
    - **Move `_asks_read()`.** It decides how `land_signals()` words an unread reading, which is the landing's choice of words. It stays beside the words.
    - **The subtraction.** The change removes `_patch_strays()`, `_patch_wrote()`, `patch_snapshot()`, `_amend_patch()`'s untracked check and `PATCH_STRAYS`, and the first landing's second reading of the same files. It adds back only the one ch

    ## Verification

    - `./check.sh` exits 0. It runs ruff, the format check, `pytest --static`, the suite, and `claude plugin validate --strict`.
    - `uv run --group dev pytest -q -n auto --dist worksteal tests/test_land.py tests/test_land_base.py tests/test_train_patch.py tests/test_patch_round.py tests/test_train_loop.py tests/test_modules.py` passes, the new tests of R4 to R13 among
    - `uv run --quiet --script plugins/factory/scripts/factory.py accept NNN`, or the landing's own run of it, shows both `checks.md` sections of R14 passing.
    - `git diff --stat` against the base should show fewer lines in `landing.py`, `train.py` and `round_edits.py` together than `landing.py` and `train.py` held before. That is the intent's "less code", read by the person; no check enforces it.
    - None of the *Checks only a person runs* is due. No skill changes, so the skills' cases aren't in scope, and a remote gate run is the person's to make or skip.

    ?? .sdlc/work/
    29c46cf3 Retrospective 2027-01-01
    ce538709 Close 811-query-change-records
    c7471277 Query a repo's change records, and see when a test last failed

### Call 2

Command:
    wc -l plugins/factory/scripts/*.py && ls .sdlc/work/814-one-reading-of-who-made-each-edit/runs && grep -n "round_owners\|put_back_owners\|unmade_edits\|_landed_put_back\|_tree_paths\|_gone_unmade\|_stop_tree\|_patch_strays\|_patch_wrote\|patch_snapshot\|PATCH_STRAYS\|round_paths" -r plugins/ tests/ scripts/ docs/ AGENTS.md | grep -v "^Binary" | awk -F: '{print $1}' | sort | uniq -c
Exit: 0
Stages: 0 0 0 0 0
Output:
        4760 plugins/factory/scripts/train.py
        1141 plugins/factory/scripts/trial.py
         463 plugins/factory/scripts/tuning.py
       38068 total
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
       1 plugins/factory/scripts/factory.py
      49 plugins/factory/scripts/landing.py
       4 plugins/factory/scripts/patch_round.py
       1 plugins/factory/scripts/train.py
       3 scripts/sdlc.py
      14 tests/test_land_base.py
       2 tests/test_land.py
       1 tests/test_modules.py
       1 tests/test_stage_lifecycle.py

### Call 3

Command:
    grep -n "round_owners\|put_back_owners\|unmade_edits\|_landed_put_back\|_tree_paths\|_gone_unmade\|_stop_tree\|_patch_strays\|_patch_wrote\|patch_snapshot\|PATCH_STRAYS\|round_paths\|_shared_paths\|_round_diffs\|_unmade_named" plugins/ scripts/ tests/ -r
Exit: 0
Output:
    tests/test_train_marshal.py:1787:    got = factory.train._round_diffs(tree, folder, rounds, back, tmp_path, caller="stop", head="")
    tests/test_land_base.py:2216:    assert factory.landing.unmade_edits(tree, folder) == []
    tests/test_land_base.py:2395:        factory.landing.round_owners(tree, folder),
    tests/test_land_base.py:2454:    assert factory.landing.unmade_edits(tree, folder) == []
    tests/test_land_base.py:2511:    assert factory.landing.unmade_edits(tree, folder) == []
    tests/test_land_base.py:2543:def test_land_check_reads_a_changes_round_owners_once(tmp_path, capsys, monkeypatch) -> None:
    tests/test_land_base.py:2549:    real, calls = factory.landing.round_owners, []
    tests/test_land_base.py:2555:    monkeypatch.setattr(factory.landing, "round_owners", counted)
    tests/test_land_base.py:2583:    assert factory.landing.unmade_edits(tree, folder) == []
    tests/test_land_base.py:2601:@pytest.mark.parametrize("case", ["changed_between", "no_done_round", "no_stop_tree"])
    tests/test_land_base.py:2611:    if case == "no_stop_tree":
    tests/test_land_base.py:2656:    assert factory.landing.unmade_edits(tree, folder) == ["guard.txt"]
    tests/test_land_base.py:2659:        factory.landing.round_owners(tree, folder),
    tests/test_land_base.py:2684:    assert factory.landing.round_owners(tree, folder) is None
    tests/test_land_base.py:2760:    assert factory.landing.unmade_edits(tree, folder) == []
    tests/test_stage_lifecycle.py:822:        "board.state closing._close_here factory._commit_failed landing._landed_put_back "
    tests/test_land.py:2066:    in neither `done_patches()` nor `patch_snapshot()`."""
    tests/test_land.py:2076:    assert factory.landing.patch_snapshot(tree, folder) is None
    tests/test_modules.py:349:    "_amend_patch", "_write_amended", "_patch_plan", "_patch_item", "_patched_line", "PATCH_STRAYS",
    tests/test_modules.py:2081:    ("train.py", "_round_diffs"): ["{'GIT_INDEX_FILE': str(tmp / 'index')}"],

### Call 4

Command:
    sed -n 95,120p plugins/factory/scripts/landing.py && echo ---- && sed -n 1225,1345p plugins/factory/scripts/landing.py
Exit: 0
Output:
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

### Call 5

Command:
    sed -n 1905,1935p plugins/factory/scripts/landing.py; echo ----; sed -n 2005,2030p plugins/factory/scripts/landing.py; echo ----; sed -n 2495,2520p plugins/factory/scripts/landing.py; echo -----; sed -n 3470,3500p plugins/factory/scripts/landing.py; echo ----; sed -n 3520,3560p plugins/factory/scripts/landing.py
Exit: 0
Output:
        nits: list[str] = []
        ready_ = _land_readiness(root, folder, by)
        if ready_["refusal"]:
            return factory.emit({**out, "refusals": [ready_["refusal"]]}, 1)
        meta, impact, pre, unreviewed = (ready_[k] for k in ("meta", "impact", "pre", "unreviewed"))
        whose = {"persons": ready_["persons"], "proposed": ready_["proposed"]}
        # Before anything is committed, every gate, build and accept record in the folder is one the
        # script wrote (199); the train then gates the commit made here, a train of one included.
        landing_ = meta.get("stage") == "test" or factory._commit_failed(root, folder)
        if landing_ and (forged := forged_records(root, folder)):
            why = (f"{', '.join(forged)} isn't a record the script wrote: remove it and run its gate "
                   "or checks again")  # fmt: skip
            return factory.emit({**out, "refusals": [why]}, 1)
        if meta.get("stage") == "test":
            # Every refusal before the first write: what the person's yes approved running has run,
            # on the change as it stands.
            num = folder.name.split("-")[0]
            if "accept" in ready_["before"]:
                return factory.emit({**out, "refusals": [ACCEPT_FIRST.format(id=num)]}, 1)
            if "cases" in ready_["before"]:

### Call 6

Command:
    grep -n "patch_round\b\|patch_round =\|_bind\|def _load_module\|\"patch_round\"\|'patch_round'" plugins/factory/scripts/factory.py | head -30; sed -n 4540,4575p plugins/factory/scripts/factory.py; grep -n "def patch_asks\|def done_patches\|def patch_path\|PATCH_STOP_TREE_RE\|PATCH_ASIDE_TREE_RE\|def read_snapshot_file\|def worktree_tree\|def _rebasing\|def patch_rounds\|def read_snapshot\b" plugins/factory/scripts/*.py scripts/run_records.py
Exit: 0
Output:
    RED_ONLY_WHY = "it answers a red gate and builds no kept line, which the gate itself judges"
    # The terms the landing showed, by kind, as `land_signals()` words each (581 R13).
    TERMS_SAID = {
        "sensitive": "touches sensitive paths: {}",
        "irreversible": "touches irreversible paths: {}",
        "close": "sets what a close runs: {}",
        "cases": "skills' cases in scope: {}",
        "decision": "decisions still open or assumed in decisions.md: {}",
    plugins/factory/scripts/factory.py:1025:def _rebasing(root: Path) -> bool:
    plugins/factory/scripts/factory.py:1917:def read_snapshot(folder: Path, n: int) -> dict[str, str] | None:
    plugins/factory/scripts/factory.py:1922:def read_snapshot_file(path: Path) -> dict[str, str] | None:
    plugins/factory/scripts/factory.py:4560:PATCH_STOP_TREE_RE = re.compile(r"^STOP-TREE: ([0-9a-f]{40,64})\s*$")
    plugins/factory/scripts/factory.py:4579:def patch_path(folder: Path, k: int, record: str) -> Path:
    plugins/factory/scripts/factory.py:4584:def patch_rounds(folder: Path) -> list[int]:
    plugins/factory/scripts/factory.py:4645:def patch_asks(root: Path, folder: Path) -> dict[int, dict]:
    plugins/factory/scripts/factory.py:4688:def done_patches(root: Path, folder: Path) -> set[int]:
    plugins/factory/scripts/factory.py:9997:def worktree_tree(root: Path) -> str | None:
    plugins/factory/scripts/landing.py:3744:    said = factory.run_records.PATCH_ASIDE_TREE_RE
    plugins/factory/scripts/landing.py:3877:    return next((m.group(1) for x in lines if (m := factory.PATCH_STOP_TREE_RE.match(x))), None)
    scripts/run_records.py:1264:PATCH_ASIDE_TREE_RE = re.compile(r"^ASIDE-TREE: ([0-9a-f]{40,64})\s*$")

### Call 7

Command:
    sed -n 150,200p plugins/factory/scripts/factory.py; sed -n 17300,17420p plugins/factory/scripts/factory.py; sed -n 4575,4720p plugins/factory/scripts/factory.py
Exit: 0
Output:
        """Every unfenced `- BUILT: D<n>` line the builder wrote (`unfenced_lines()`): by id, the newest
        loop round whose report (`build/round-<R>.md`) holds one, and the ids the report of a patch
        round in `done` (`build/patch-<k>.md`) holds (R15): a running or stopped round's builds
        nothing yet."""
        rounds: dict[str, int] = {}
        patched: set[str] = set()
        for path in (folder / "build").glob("*.md"):
            m, p = (
                re.fullmatch(r"round-(\d+)\.md", path.name),
                run_records.PATCH_REPORT_RE.match(path.name),
            )
            if not (m or (p and int(p.group(1)) in done)):
                continue
            for line in run_records.unfenced_lines(path.read_text(encoding="utf-8", errors="replace")):
                if b := run_records.BUILT_RE.match(line):
                    if p:
                        patched.add(b.group(1))
                    else:
                        rounds[b.group(1)] = max(rounds.get(b.group(1), 0), int(m.group(1)))
        return rounds, patched

### Call 8

Command:
    grep -n "FACTORY_BOUND\|FACTORY_NAMES\|def test_patch_round_defines_no_constant\|def test_the_train_and_the_patch_round_commit_nothing\|PATCH_LANDING_STAYS\|def test_the_docs_name_every_factory_module\|patch_round.py\|def test_the_patch_round_docstring" tests/test_modules.py | head -60
Exit: 0
Stages: 0 0
Output:
    47:PATCH_PY = ROOT / "plugins" / "factory" / "scripts" / "patch_round.py"
    348:PATCH_LANDING_STAYS = {
    480:FACTORY_BOUND = {
    493:FACTORY_NAMES = {
    510:    return [path for other, path in FACTORY_BOUND.items() if other != name]
    609:            FACTORY_NAMES[modvar],
    613:        for modvar, path in FACTORY_BOUND.items()
    1067:    """500 R4: every patch-round name is `patch_round.py`'s, and neither `factory.py` nor
    1077:    of them in `patch_round.py`; and `patch` and `patch-verdicts` stay in the registry with their
    1081:    gone = PATCH_LANDING_STAYS - _defined(_tree(LANDING_PY))
    1083:    taken = (PATCH_STAYS | PATCH_LANDING_STAYS) & _defined(_tree(PATCH_PY))
    1084:    assert not taken, f"patch_round.py took {sorted(taken)}"
    1094:def test_patch_round_defines_no_constant() -> None:
    1158:    others = [p for p in (*FACTORY_BOUND.values(), RECORDS_PY) if p != TUNING_PY]
    1163:    others = [p for p in (*FACTORY_BOUND.values(), RECORDS_PY) if p != TRIAL_PY]
    1209:def test_the_train_and_the_patch_round_commit_nothing(module: Path) -> None:
    1268:def test_the_patch_round_docstring_holds_the_rules() -> None:
    1269:    """500 R14: `patch_round.py`'s docstring is the patch round's contract."""
    1275:    assert not missing, f"patch_round.py's docstring lacks {missing}"
    1538:def test_the_docs_name_every_factory_module() -> None:

### Call 9

Command:
    sed -n 30,70p tests/test_modules.py; sed -n 330,360p tests/test_modules.py; sed -n 470,640p tests/test_modules.py
Exit: 0
Output:
        """The parsed source of the file at `path`, parsed once per process and the same object on
        every call (670 R10): read-only, so a test that would edit a node edits a copy."""
        return _parsed(Path(path).resolve())


    @functools.cache
    def _parsed(path: Path) -> ast.Module:
        return ast.parse(path.read_text(encoding="utf-8"))


    @functools.cache
    def _lines(path: Path) -> list[str]:
        """The file at `path`, split into its lines once."""
        return Path(path).read_text(encoding="utf-8").splitlines(keepends=True)


    @functools.cache
    def _reach(path: Path, via: str) -> frozenset[str]:
        """`_reached()` of the file at `path`, once per `(path, via)`."""
        return frozenset(_reached(_tree(path), via))

### Call 10

Command:
    grep -n "^LANDING_NAMES\|^PATCH_NAMES\|^TRAIN_NAMES" tests/test_modules.py; sed -n 1060,1290p tests/test_modules.py; sed -n 1530,1570p tests/test_modules.py
Exit: 0
Output:
    def test_run_state_defines_no_constant() -> None:
        """171 R4: every constant, regex and path the run's reading uses stays in `factory.py`, or, a
        record's, in `run_records.py` (495); the module's one top-level assignment is its binding."""
        assigned = [
            ast.unparse(node)
            for node in _tree(RUN_STATE_PY).body
            if isinstance(node, ast.Assign | ast.AnnAssign | ast.AugAssign)
        ]
        assert assigned == ["factory = None"], assigned


    @pytest.mark.parametrize("script, module, modvar, binding, names, siblings", PAIRS)
    def test_the_line_between_script_and_module_holds(
        script: Path, module: Path, modvar: str, binding: str, names: set[str], siblings: list[Path]
    ) -> None:
        """R3: a function moves when it is a named entry or only moved code calls it. One the script
        reaches in the module that isn't named should have stayed; one in the script that only the
        module calls should have moved."""
        script_tree, module_tree = _tree(script), _tree(module)

### Call 11

Command:
    sed -n 1570,1640p tests/test_modules.py; grep -n "def test_the_named_code_lives_in_its_module\|def test_the_modules_are_loaded_by_path\|def test_the_modules_are_bound_live\|def test_the_modules_read_nothing_while_loading\|def _binding_said\|def _module_doc" tests/test_modules.py; sed -n 200,330p tests/test_modules.py
Exit: 0
Output:
        # 500 R2: what the spec adds by name: the state's write, the tip's build, the loop's body and
        # its stop after a deploy, and resolve's replay; the put-back's tip rule is `run_records.py`'s
        # alone (495).
        "write_train",
        "build_due",
        "_train_build",
        "_run_steps",
        "_deploy_stop",
        "deploy_said",
        "_replay",
        "_conflict_stages",
        "REPLAYED",
        "LAND_RESOLUTION",
    }

    # 500 R4: the patch round's commands and their own readers, from `factory.py`, and the two readers
    # of which done rounds a landing commit holds, from `landing.py`.
    PATCH_NAMES = {
        "cmd_patch", "patch_offer", "patch_question", "patch_preview", "patch_kept", "patch_reviews",
        "patch_fixes", "patch_mended", "patch_review_due", "patch_lines", "patch_build_id",

### Call 12

Command:
    sed -n 715,800p tests/test_modules.py; sed -n 1640,1730p tests/test_modules.py
Exit: 0
Output:
        assert "__file__" not in _named(tree)
        assert "__name__" not in _named(tree)
        early = sorted(
            f"line {node.lineno}: {binding}.{node.attr}"
            for node in _at_load(tree)
            if isinstance(node, ast.Attribute)
            and isinstance(node.value, ast.Name)
            and node.value.id == binding
        )
        assert not early, f"{module.name} reads {binding} while loading: {early}"


    def test_close_keys_are_config_keys() -> None:
        """452 R5: each close key `landing.py` compares is a key `sdlc.py` reads, under the same
        section, so a rename or a typo fails here rather than naming nothing. D2: `release.remote`,
        where close's push goes, is one, last."""
        sdlc = _load("sdlc_close_keys", SDLC_PY)
        factory = _load("factory_close_keys", FACTORY_PY)
        keys = factory.landing.CLOSE_KEYS
        assert len(keys) == 10 and len(set(keys)) == 10 and ("git", "land") in keys, keys

### Call 13

Command:
    grep -n "def test_a_file_an_earlier_patch_round_wrote_lands\|def test_a_stopped_rounds_edit_not_taken_in_is_refused\|def test_a_stray_there_as_a_patch_round_opened_is_refused\|def test_a_file_added_after_a_round_ended_unfinished_is_refused\|def test_a_stopped_round_with_no_snapshot_wrote_nothing\|def test_a_round_recorded_before_its_tree_reads_as_before\|def test_a_stopped_rounds_snapshot_makes_it_no_done_round\|def test_a_rounds_path_changed_after_it_ended_is_named_with_its_tree\|def test_land_check_reads_a_changes_round_owners_once" tests/*.py
Exit: 0
Output:
    tests/test_land_base.py:2403:def test_a_rounds_path_changed_after_it_ended_is_named_with_its_tree(tmp_path, capsys, how) -> None:
    tests/test_land_base.py:2543:def test_land_check_reads_a_changes_round_owners_once(tmp_path, capsys, monkeypatch) -> None:
    tests/test_land_base.py:2602:def test_a_stopped_rounds_edit_not_taken_in_is_refused(tmp_path, capsys, case) -> None:
    tests/test_land_base.py:2641:def test_a_round_recorded_before_its_tree_reads_as_before(tmp_path, capsys) -> None:
    tests/test_land.py:1990:def test_a_stray_there_as_a_patch_round_opened_is_refused(tmp_path, capsys, when) -> None:
    tests/test_land.py:2012:def test_a_file_an_earlier_patch_round_wrote_lands(tmp_path, capsys, first) -> None:
    tests/test_land.py:2032:def test_a_file_added_after_a_round_ended_unfinished_is_refused(tmp_path, capsys, first) -> None:
    tests/test_land.py:2049:def test_a_stopped_round_with_no_snapshot_wrote_nothing(tmp_path, capsys) -> None:
    tests/test_land.py:2064:def test_a_stopped_rounds_snapshot_makes_it_no_done_round(tmp_path, first) -> None:

### Call 14

Command:
    sed -n 1860,2085p tests/test_land.py
Exit: 0
Output:
        in neither `done_patches()` nor `patch_snapshot()`."""
        root = _repo(tmp_path)
        tree = _ready(root, "stopped", "stopped's one")
        folder = _folder(tree)
        _round(tree, 1, {"made.txt": "made\n"}, end=first)
        snap = factory.patch_path(folder, 1, "snapshot")
        assert factory.vouched(tree, folder, snap), snap
        assert "made.txt" in (factory.read_snapshot_file(snap) or {})
        assert factory.patch_state(tree, folder)["state"] == "stopped"
        assert factory.done_patches(tree, folder) == set()
        assert factory.landing.patch_snapshot(tree, folder) is None


    def test_a_stop_with_no_base_branch_is_recorded_alone(tmp_path, monkeypatch) -> None:
        """752: with no base branch to snapshot against, a stop is still recorded, with no snapshot,
        so the landing refuses what the round wrote rather than guesses."""
        root = _repo(tmp_path)
        tree = _ready(root, "baseless", "baseless' one")
        folder = _folder(tree)
        monkeypatch.setattr(factory, "_base", lambda root: None)

### Call 15

Command:
    sed -n 2100,2420p tests/test_land_base.py
Exit: 0
Output:
    @needs_uv
    @pytest.mark.parametrize("how", ["edit", "staged", "rm", "mv"])
    def test_a_rounds_path_changed_after_it_ended_is_named_with_its_tree(tmp_path, capsys, how) -> None:
        """789 R4: a path a done round changed that changed again after it ended (an edit, staged or
        not, a deletion, a move's old path) is named before the yes with the round and the tree it
        left, told to be put back as that round left it and never to be removed, and refused by
        `land`, moving nothing; a move's new path is none of its rounds' (R3)."""
        root = _repo(tmp_path)
        tree, folder = _landed(root, "again", capsys)
        _open_round(tree, 1)
        (tree / "kept.txt").write_text("kept, by the round\n", encoding="utf-8", newline="\n")
        _end_round(tree, 1)
        end = factory.patch_round.done_record(tree, folder, 1)["tree"]
        if how in ("edit", "staged"):
            (tree / "kept.txt").write_text("kept, after\n", encoding="utf-8", newline="\n")
            if how == "staged":
                _git(tree, "add", "--", "kept.txt")
        elif how == "rm":
            _git(tree, "rm", "-q", "-f", "--", "kept.txt")
        else:

### Call 16

Command:
    sed -n 2420,2800p tests/test_land_base.py
Exit: 0
Output:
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
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        body = _git(tree, "log", "-1", "--format=%B")
        assert "Changed since its last review: README.md, added.txt\n" in body, body
        # 246: the file added by hand, staged, is committed, as its body says.
        assert "added.txt" in _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()

### Call 17

Command:
    sed -n 1780,1870p plugins/factory/scripts/train.py; sed -n 1470,1495p plugins/factory/scripts/train.py; grep -n "def _set_aside" -A60 plugins/factory/scripts/train.py | head -80
Exit: 0
Stages: 0 0
Output:
    1927-        unstage = [LITERAL, "rm", "-q", "-f", "--cached", "--ignore-unmatch", "--", *added]
    1928-        factory._git_call(tree, unstage, "text")
    1929-        for p in added:
    1930-            (tree / p).unlink(missing_ok=True)
    1931-    undo = [f"git checkout {held} -- {' '.join(shlex.quote(p) for p in sorted(kept))}"] * bool(kept)
    1932-    if gone := sorted(set(back) - kept):
    1933-        undo.append(f"rm -f -- {' '.join(shlex.quote(p) for p in gone)}")
    1934-    return {
    1935-        "change": folder.name,
    1936-        "round": k,
    1937-        "state": "aside",
    1938-        "shared": shared,
    1939-        "aside_tree": held,
    1940-        "undo": " && ".join(undo) or None,
    1941-        "problems": problems,
    1942-    }, ""
    1943-
    1944-
    1945-def _train_patch(main: Path, state: dict, ident: str) -> int:
    1946-    """`train --patch <NNN>` (581 R4): open the round the train's last reading named on a live

### Call 18

Command:
    grep -n "^def \|diff-tree\|\"tree\"\|PATCH_STOP_TREE_RE\|PATCH_ASIDE_TREE_RE\|\"snapshot\"" plugins/factory/scripts/patch_round.py | head -100
Exit: 0
Stages: 0 0
Output:
    790:def kept_before(
    804:def fixed_lines(text: str) -> list[str]:
    821:def round_lines(root: Path, base: str, now: str) -> dict[str, tuple[set, set]] | None:
    826:        root, "diff-tree", "-r", "-p", "-U0", "--no-renames", "--no-color", base, now, "--", ".",
    849:def loop_stop(
    865:        if not mine or not done or not done["tree"]:
    867:        theirs = round_lines(root, earlier[j]["base"], done["tree"])
    877:def terms_reading(root: Path, folder: Path) -> tuple[dict[str, set[str]] | None, str | None]:
    898:def terms_stop(root: Path, folder: Path, k: int, ask: dict) -> str | None:
    917:def open_train_round(
    978:def stop_train_round(root: Path, folder: Path, why: str) -> str | None:
    991:def _record_patch_end(root: Path, folder: Path, out: dict) -> str | None:
    1020:            (factory.patch_path(folder, k, "snapshot"), snap),
    1031:            writes.insert(0, (factory.patch_path(folder, k, "snapshot"), snap))
    1042:def _stop_hashes(root: Path, base: str) -> dict[str, str] | None:
    1052:def cmd_patch_verdicts(root: Path, ident: str, record: bool) -> int:
    1072:def _patch_task(root: Path, folder: Path, task: str, role: str) -> tuple[str, Path, bool] | str:
    1180:def patch_unamended(root: Path, folder: Path) -> list[int]:
    1195:def _amended_in_head(root: Path, folder: Path, record: Path) -> bool:
    1207:def patch_amended(root: Path, folder: Path) -> list[int]:

### Call 19

Command:
    sed -n 1,100p plugins/factory/scripts/patch_round.py; sed -n 405,490p plugins/factory/scripts/patch_round.py; sed -n 758,880p plugins/factory/scripts/patch_round.py; sed -n 975,1052p plugins/factory/scripts/patch_round.py; sed -n 1175,1214p plugins/factory/scripts/patch_round.py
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

### Call 20

Command:
    sed -n 675,760p plugins/factory/scripts/train.py; sed -n 1,80p plugins/factory/scripts/train.py | head -5; grep -n "def untracked_outside" -A20 plugins/factory/scripts/landing.py; grep -n "def _landing_hashes" -A25 plugins/factory/scripts/factory.py
Exit: 0
Output:
    5901-    paths = _changed_paths(root, base)
    5902-    never = landing._unlanded(root, base, paths)
    5903-    return _tree_hashes(root, base, [p for p in paths if p not in never])
    5904-
    5905-
    5906-@memo_call
    5907-def cmd_snapshot(root: Path, ident: str, n: int) -> int:
    5908-    """Write `build/round-<N>.files`: a hash of every path the change touches as round `n`'s build
    5909-    left it, so the next round's reviewers read what the rework changed, but a path that can never
    5910-    land (`landing._unlanded()`, 415), a gate's output the base ignores. A file in the change's
    5911-    folder, never a commit, a stash or anything under `.git/`. The build is whole once this is
    5912-    written, so a green `check` that ran on it is then taken as the round's gate attempt, `gate`
    5913-    in what it prints saying so, or why not (`take_check()`, 559); and the round's checks off the
    5914-    read-only list are recorded then, named in `off_list` (`record_off_list()`, 652 R4)."""
    5915-    folder, refusal = find_change(root, ident)
    5916-    if refusal:
    5917-        return emit({"refusals": [refusal]}, 1)
    5918-    if n < 1:
    5919-        return emit({"refusals": ["a round is 1 or more"]}, 1)
    5920-    base = _base(root)

### Call 21

Command:
    sed -n 1,80p tests/test_land_base.py; grep -n "^def _ready\|^def _repo\|^def _patch_round\|^def _folder\|^def _run\b\|^def _run(" tests/test_land.py tests/test_land_base.py tests/conftest.py 2>/dev/null
Exit: 0
Output:
        """349: every `sdlc.py` call and loop step runs in this process, but in the boundary set."""
        if not request.node.get_closest_marker("real_processes"):
            in_process.in_process(monkeypatch, factory, sdlc)


    @pytest.mark.portable
    def test_this_files_steps_run_in_process() -> None:
        """349 R6: outside the boundary set this file's fixture puts the stand-ins in place, so a
        loop step and an `sdlc.py` call run in this process, and a script process is refused."""
        assert factory._sdlc.__module__ == "in_process" and hasattr(factory._sdlc, "__wrapped__")
        assert factory.train._run_one.__module__ == "in_process"
        assert factory.train._run_group.__module__ == "in_process"
        with pytest.raises(in_process.InProcessRefused, match="sdlc.py"):
            subprocess.run([sys.executable, str(ROOT / "scripts" / "sdlc.py"), "config"])


    # ---------------------------------------------- a patch round done before its first landing (480)

    PATCH_WORDS = "- [x] R1 (person, patch): say more\n"
    tests/test_land_base.py:1978:def _patch_round(tree: Path, k: int, edits: dict[str, str], reviewed: bool, base: str = "") -> None:

### Call 22

Command:
    echo "SDLC_CPUS=$SDLC_CPUS" && time uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_land.py -k "patch_round or stopped or stray or earlier or added_after" 2>&1 | tail -5
Exit: 0
Stages: 0
Output:
    SDLC_CPUS=1
    bringing up nodes...
    bringing up nodes...

    ................                                                         [100%]
    16 passed in 9.07s
    uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_land.py -k  2>&1  4.95s user 3.63s system 88% cpu 9.700 total
    tail -5  0.00s user 0.00s system 0% cpu 9.699 total

### Call 23

Command:
    grep -n "def _unreviewed_at_test" -A25 plugins/factory/scripts/landing.py; grep -n "patch_unreviewed(" plugins/factory/scripts/*.py
Exit: 0
Output:
    3083-    )
    3084-    if stage == "test" or (stage == "shipped" and factory._commit_failed(root, folder)):
    3085-        return land_unreviewed(root, folder, cfg)
    3086-    return patch_unreviewed(root, folder, owners)
    3087-
    3088-
    3089-def land_message(
    3090-    root: Path,
    3091-    folder: Path,
    3092-    by: str,
    3093-    refs: bool,
    3094-    nits: list[str] = (),
    3095-    unreviewed: list[str] | None = (),
    3096-    persons: str | None = None,
    3097-    proposed: str | None = None,
    plugins/factory/scripts/landing.py:1313:def patch_unreviewed(root: Path, folder: Path, owners: dict | None = None) -> list[str] | None:
    plugins/factory/scripts/landing.py:3079:    (`patch_unreviewed()`, 519, given the caller's `owners`), never the snapshot, which a rebase
    plugins/factory/scripts/landing.py:3086:    return patch_unreviewed(root, folder, owners)
    plugins/factory/scripts/landing.py:3970:    hands it to each of its readers (`unmade_edits()`, `unmade_said()`, `patch_unreviewed()`);
    plugins/factory/scripts/landing.py:4135:    (`patch_unreviewed()`) take. Or why it can't."""

### Call 24

Command:
    grep -n "shared\|patch-aside\|^def \|^@" tests/test_train_patch.py | grep -n "shared\|aside\|pair" | head -40
Exit: 0
Stages: 0 0 0
Output:
    50:748:    """A builder that adds a line under the one change 1 changed in `shared.txt`, then raises a
    51:750:    (tree / "shared.txt").write_text("aa's one\ntwo\nthree\nbb's line\n", encoding="utf-8")
    55:765:    (root / "shared.txt").write_text("one\ntwo\nthree\n", encoding="utf-8", newline="\n")
    56:766:    _git(root, "add", "--", "shared.txt")
    57:768:    aa = {"aa.txt": "aa\n", "shared.txt": "aa's one\ntwo\nthree\n"} if below else {"aa.txt": "aa\n"}
    58:777:    path = "shared.txt" if below else "bb.txt"
    59:790:        said = f"{factory.landing.UNMADE_SAID}: shared.txt: remove each, then rerun the landing"

### Call 25

Command:
    grep -rn "patch-aside\|_shared_paths\|PAIRED-BELOW" tests/*.py | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_land.py:1969:        text += "PAIRED-BELOW: 009-low\n"
    tests/test_land_question.py:777:    round, 596's `marshal`, 614's `patch-aside` and 792's `finish` beside them."""
    tests/test_land_question.py:790:        "patch-arbitrate", "patch-mend", "patch-end", "marshal", "patch-aside", "finish",
    tests/test_patch_round.py:996:    """614 R6: the upper round of a pair (`PAIRED-BELOW:`) never names a gate or a fix, even with
    tests/test_patch_lifecycle.py:136:            _trained(root, folder, "PAIRED-BELOW: 007-low\n")
    tests/test_patch_lifecycle.py:245:    _trained(root, folder, "PAIRED-BELOW: 007-low\n")
    tests/test_train_marshal.py:1501:    assert f"PAIRED-ABOVE: {names[2]}" in low and f"PAIRED-BELOW: {names[0]}" in up
    tests/test_train_marshal.py:1637:    `patch-aside` on it, `train --aside` writing the vouched aside record and putting its code back
    tests/test_train_marshal.py:1656:    asides = [i for i, r in enumerate(readings) if r["next"] == "patch-aside"]
    tests/test_train_marshal.py:1707:    assert [r for r in readings if r["next"] == "patch-aside"], readings
    tests/test_train_marshal.py:1716:    `patch-aside` reading, is refused, writing no aside record and leaving the worktree as it was;
    tests/test_train_marshal.py:1732:    state["changes"][names[2]]["aside"] = ["bad-a.txt"]  # as a `patch-aside` reading leaves it
    tests/test_train_marshal.py:1889:    assert ("patch-aside", names[2]) not in steps, "the rounds shared no path"
    tests/train_driver.py:109:    its step, under the reading's `with`, right after the lower's, and `patch-aside` runs `train
    tests/train_driver.py:243:        elif nxt == "patch-aside":

### Call 26

Command:
    sed -n 1440,1520p tests/test_train_marshal.py; sed -n 1620,1720p tests/test_train_marshal.py; sed -n 1860,1895p tests/test_train_marshal.py
Exit: 0
Output:
        root, trees = _two_faults(tmp_path, cc={"cc.txt": "cc\n", "bad-b.txt": "bad\n", **readme})
        names = [t.name for t in trees]

        def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
            if tree.name == names[0]:
                (tree / "README.md").write_text("aa's one\ntwo\nthree\n", encoding="utf-8")
            return _own_fix(tree, folder, k, reading)

        def resolve(tree: Path, files: list[str]) -> None:
            (tree / "README.md").write_text("aa's and cc's one\ntwo\nthree\n", encoding="utf-8")

        readings = _paired_at(root, capsys)
        readings += drive_train(factory, root, capsys, builder=builder, resolve=resolve,
                                marshal=_ruling())  # fmt: skip
        steps = [(r["next"], r.get("change")) for r in readings]
        assert ("patch-aside", names[2]) not in steps, "the rounds shared no path"
        resolving = [r for r in readings if r["next"] == "resolve"]
        assert [(r["change"], r["files"]) for r in resolving] == [(names[2], ["README.md"])]
        assert readings[-1]["next"] == "done" and readings[-1]["landed"] == names, readings[-1]
        assert (root / "README.md").read_text(encoding="utf-8").startswith("aa's and cc's one")

### Call 27

Command:
    sed -n 1,60p tests/test_train_patch.py; grep -n "^def _\|^def test" tests/test_train_patch.py | head -40; grep -n "def _newest_ask" -B2 -A12 plugins/factory/scripts/train.py
Exit: 0
Output:
    876:def test_left_edits_that_cannot_apply_refuse_naming_them(tmp_path, capsys) -> None:
    908:def test_a_refused_reset_gives_the_edits_back(tmp_path, capsys, monkeypatch) -> None:
    942:def test_a_put_back_never_removes_through_a_symlinked_parent(tmp_path) -> None:
    968:def test_a_left_path_turned_directory_gives_a_why_not_a_traceback(tmp_path) -> None:
    984:def test_amend_record_leaves_what_it_is_told_to(tmp_path, capsys) -> None:
    1776-
    1777-
    1778:def _newest_ask(state: dict, trees: dict[str, Path], name: str) -> tuple[int, dict] | None:
    1779-    """Change `name`'s newest round of this train and its ask, or None."""
    1780-    tree = trees.get(name)
    1781-    if tree is None:
    1782-        return None
    1783-    rounds = factory.patch_round.train_rounds(
    1784-        tree, tree / factory.work_rel(tree) / name, state.get("began")
    1785-    )
    1786-    return (max(rounds), rounds[max(rounds)]) if rounds else None
    1787-
    1788-
    1789-def _paired_above(state: dict, trees: dict[str, Path], name: str) -> str | None:
    1790-    """The live change whose newest train round runs beside live change `name`'s newest, above

### Call 28

Command:
    sed -n 800,850p tests/test_stage_lifecycle.py
Exit: 0
Output:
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
    PASSES_ON = {
        "sdlc._stage": "reads the `stage:` line, for the rest to ask of",
        "sdlc._by_state": "gives a record with no column yet to `column()`",
        "sdlc._change_lines": "prints it on the change's line in `status`",
        "sdlc._stalled_changes": "puts it in `status --json` beside `stalled_of()`'s answer",
        "sdlc.cmd_preflight": "puts it in the report ship reads",
        "sdlc.print_status": "prints a change under the column `cli_status()` read for it",
        "sdlc.render_issue": "gives it to the issue's template",
        "closing._close_target": "sets the close's `kind`, which `_close_refusals()` asks of",
        "factory._land_task": "git's index stage in a conflict, never a change's",

### Call 29

Command:
    grep -n "landing.py\|patch_round.py\|SCRIPTS\b\|MODULES\s*=" tests/test_stage_lifecycle.py | head -20
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 30

Command:
    grep -n "glob\|scripts\"\|plugins" tests/test_stage_lifecycle.py | head -20
Exit: 0
Stages: 0 0
Output:
    137:    skill = ROOT / "plugins" / "factory" / "skills" / "build"
    138:    text = "".join(p.read_text(encoding="utf-8") for p in sorted(skill.glob("*.md")))

### Call 31

Command:
    grep -n "NAMES\b" tests/test_stage_lifecycle.py | head; grep -n "^def _stage_functions\|^def _functions\|factory_scripts\|FACTORY\b\|_SCRIPTS" tests/test_stage_lifecycle.py | head
Exit: 0
Stages: 1 0
Output:
    807:NAMES = {
    948:    named = [name for group in NAMES.values() for name in group.split()]
    970:    for (says, leaves), group in NAMES.items():

### Call 32

Command:
    sed -n 900,990p tests/test_stage_lifecycle.py
Exit: 0
Output:
        )
        shared = {"CLOSED": ast.parse("('shipped', 'dropped')").body[0].value}
        found = {n: _named("board", fn, shared) for n, fn in
                 lifecycles.functions("board", sample).items()}  # fmt: skip
        assert found == {"board.direct": ("test", "ship"), "board.through": (
            "plan", "shipped", "dropped")}  # fmt: skip
        functions, scripts, wrong = lifecycles.all_functions(), _scripts(), []
        for (says, leaves), group in NAMES.items():
            if gone := set(STAGES["states"]) - {*says.split(), *leaves.split()}:
                wrong.append(f"{', '.join(gone)}: say what {group} makes of it")
            entries = dict.fromkeys(group.split(), tuple(says.split()))
            for name, named in entries.items():
                module = name.split(".")[0]
                got = _named(module, functions[name], scripts[module])
                wrong += [f"{name} names {got}, its entry {named}"] if set(got) != set(named) else []
        for name in PASSES_ON:
            module = name.split(".")[0]
            if got := _named(module, functions[name], scripts[module]):
                wrong.append(f"{name} names {got}: it decides by the stage")
        assert not wrong, "\n".join(wrong)

### Call 33

Command:
    sed -n 700,716p tests/test_modules.py; grep -n "pytest.param(PATCH_PY" tests/test_modules.py; grep -n "def _functions\|def _defined\|def _top_named\|def _load\b\|^def _load" tests/test_modules.py
Exit: 0
Output:
            pytest.param(SDLC_PY, REGISTER_FILE_PY, REGISTER_FILE_NAMES, id="register_file"),
            pytest.param(SDLC_PY, REGISTER_GITHUB_PY, REGISTER_GITHUB_NAMES, id="register_github"),
            pytest.param(FACTORY_PY, LANDING_PY, LANDING_NAMES, id="landing"),
            pytest.param(FACTORY_PY, RUN_STATE_PY, RUN_STATE_NAMES, id="run_state"),
            pytest.param(FACTORY_PY, AUTOPILOT_PY, AUTOPILOT_NAMES, id="autopilot"),
            pytest.param(FACTORY_PY, EVIDENCE_PY, EVIDENCE_NAMES, id="evidence"),
            pytest.param(FACTORY_PY, PARKING_PY, PARKING_NAMES, id="parking"),
            pytest.param(FACTORY_PY, HOLDING_PY, HOLDING_NAMES, id="holding"),
            pytest.param(FACTORY_PY, MACHINE_PY, MACHINE_NAMES, id="machine_pool"),
            pytest.param(FACTORY_PY, TRAIN_PY, TRAIN_NAMES, id="train"),
    1123:        pytest.param(PATCH_PY, "patch_round", PATCH_NAMES, id="patch_round"),
    1699:        pytest.param(PATCH_PY, "factory", id="patch_round"),
    642:def _top_named(path: Path) -> tuple[tuple[ast.AST, frozenset[str]], ...]:
    647:def _defined(tree: ast.Module) -> set[str]:
    662:def _functions(tree: ast.Module) -> dict[str, ast.AST]:
    687:def _load(name: str, path: Path):
    1001:def _defined_again(trees: dict[str, ast.Module]) -> set[tuple[str, str]]:
    1599:def _loading(path: Path) -> tuple[frozenset[str], list[int], list[frozenset]]:
    2434:def _loads_of(tree: ast.AST, name: str) -> list[int]:
    2699:def _defined_twice(records: ast.Module, scripts: dict[str, ast.Module]) -> set[tuple[str, str]]:

### Call 34

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old, s.count(old))
        s = s.replace(old, new)
    rep('PATCH_PY = ROOT / "plugins" / "factory" / "scripts" / "patch_round.py"\n',
        'PATCH_PY = ROOT / "plugins" / "factory" / "scripts" / "patch_round.py"\n'
        'ROUND_EDITS_PY = ROOT / "plugins" / "factory" / "scripts" / "round_edits.py"\n')
    rep('''    "_amend_patch", "_write_amended", "_patch_plan", "_patch_item", "_patched_line", "PATCH_STRAYS",
    }  # fmt: skip
    ''', '''    "_amend_patch", "_write_amended", "_patch_plan", "_patch_item", "_patched_line",
    }  # fmt: skip

    # 814 R1: the one reading of which patch round made each edit, moved from `landing.py`, with the
    # end-tree reader and a round's own paths for the train's pair, and the helpers only they call.
    ROUND_EDITS_NAMES = {
        "round_owners", "put_back_owners", "unmade_edits", "_landed_put_back", "_tree_paths",
        "_gone_unmade", "_end_tree", "round_paths", "_rounds_made", "_own_paths",
    }  # fmt: skip
    ''')
    rep('''    "patch_round": PATCH_PY,
        "tuning": TUNING_PY,
    ''', '''    "patch_round": PATCH_PY,
        "round_edits": ROUND_EDITS_PY,
        "tuning": TUNING_PY,
    ''')
    rep('''    "patch_round": PATCH_NAMES,
        "tuning": TUNING_NAMES,
    ''', '''    "patch_round": PATCH_NAMES,
        "round_edits": ROUND_EDITS_NAMES,
        "tuning": TUNING_NAMES,
    ''')
    rep('''        pytest.param(FACTORY_PY, PATCH_PY, PATCH_NAMES, id="patch_round"),
            pytest.param(FACTORY_PY, TUNING_PY, TUNING_NAMES, id="tuning"),
    ''', '''        pytest.param(FACTORY_PY, PATCH_PY, PATCH_NAMES, id="patch_round"),
            pytest.param(FACTORY_PY, ROUND_EDITS_PY, ROUND_EDITS_NAMES, id="round_edits"),
            pytest.param(FACTORY_PY, TUNING_PY, TUNING_NAMES, id="tuning"),
    ''')
    rep('''        pytest.param(PATCH_PY, "patch_round", PATCH_NAMES, id="patch_round"),
        ],
    )
    def test_the_line_between_landing_and_its_modules_holds(''', '''        pytest.param(PATCH_PY, "patch_round", PATCH_NAMES, id="patch_round"),
            pytest.param(ROUND_EDITS_PY, "round_edits", ROUND_EDITS_NAMES, id="round_edits"),
        ],
    )
    def test_the_line_between_landing_and_its_modules_holds(''')
    rep('''    assert factory.patch_round.factory.__dict__ is vars(factory)
    ''', '''    assert factory.patch_round.factory.__dict__ is vars(factory)
        assert factory.round_edits.factory.__dict__ is vars(factory)
    ''')
    rep('''        pytest.param(PATCH_PY, "factory", id="patch_round"),
    ''', '''        pytest.param(PATCH_PY, "factory", id="patch_round"),
            pytest.param(ROUND_EDITS_PY, "factory", id="round_edits"),
    ''')
    rep('''@pytest.mark.parametrize("module", [TRAIN_PY, PATCH_PY], ids=lambda p: p.name)
    def test_the_train_and_the_patch_round_commit_nothing(module: Path) -> None:
        """500 R8: the commit stays in `landing.py`: neither module runs `git commit` through
        `_git_run`, `_git` or `subprocess` under any owner, asks `sdlc.py` to `ship` or `close`, or
        calls `_land_commit` or `_amend_patch`."""''', '''@pytest.mark.parametrize("module", [TRAIN_PY, PATCH_PY, ROUND_EDITS_PY], ids=lambda p: p.name)
    def test_the_train_and_the_patch_round_commit_nothing(module: Path) -> None:
        """500 R8: the commit stays in `landing.py`: neither module runs `git commit` through
        `_git_run`, `_git` or `subprocess` under any owner, asks `sdlc.py` to `ship` or `close`, or
        calls `_land_commit` or `_amend_patch`. 814 R2: nor does `round_edits.py`, which only reads:
        it stages, amends and writes nothing either."""''')
    p.write_text(s)
    EOF
    grep -n "found.append(f\"line {node.lineno}: {name}()\")" tests/test_modules.py
Exit: 0
Output:
    1244:            found.append(f"line {node.lineno}: {name}()")

### Call 35

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_modules.py -k "one_module_says or round_edits or guard_finds" 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
            the built-in open() function does.
            """
            if "b" not in mode:
                encoding = io.text_encoding(encoding)
    >       return io.open(self, mode, buffering, encoding, errors, newline)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       FileNotFoundError: [Errno 2] No such file or directory: '<path-to-clone>/.claude/worktrees/814-one-reading-of-who-made-each-edit/plugins/factory/scripts/round_edits.py'

    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_named_code_lives_in_its_module[round_edits]
    FAILED tests/test_modules.py::test_round_edits_defines_no_constant - FileNotF...
    FAILED tests/test_modules.py::test_the_round_edits_docstring_holds_the_rules
    FAILED tests/test_modules.py::test_one_module_says_which_round_made_each_edit
    FAILED tests/test_modules.py::test_the_line_between_landing_and_its_modules_holds[round_edits]
    FAILED tests/test_modules.py::test_the_train_and_the_patch_round_commit_nothing[round_edits.py]
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[round_edits]
    FAILED tests/test_modules.py::test_the_modules_are_loaded_by_path[round_edits]
    FAILED tests/test_modules.py::test_the_modules_read_nothing_while_loading[round_edits]
    9 failed, 1 passed, 246 deselected in 1.17s

### Call 36

Command:
    grep -n "^def _ready" -A30 tests/land_helpers.py | head -45; grep -n "^def _repo" -A12 tests/land_helpers.py
Exit: 0
Output:
    69-            "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8"
    70-        )
    71-        (folder / "reviews" / "round-1").mkdir(parents=True)
    72-        for role in REVIEWED:
    73-            (folder / "reviews" / "round-1" / f"{role}.md").write_text(
    74-                _verdict(role), encoding="utf-8"
    75-            )
    34:def _repo(tmp_path: Path) -> Path:
    35-    root = tmp_path / "host"
    36-    root.mkdir()
    37-    (root / "README.md").write_text("one\ntwo\nthree\n", encoding="utf-8", newline="\n")
    38-    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
    39-    _git(root, "init", "-q", "-b", "main")
    40-    _git(root, "add", "-A")
    41-    _git(root, "commit", "-q", "-m", "init")
    42-    return root
    43-
    44-
    45-def _ready(
    46-    root: Path, slug: str, first_line: str, impact: str = "minor", reviewed: bool = True

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land_base.py")
    s = p.read_text()
    for name in ("round_owners", "unmade_edits"):
        s = s.replace(f"factory.landing.{name}", f"factory.round_edits.{name}")
    s = s.replace('monkeypatch.setattr(factory.landing, "round_owners", counted)',
                  'monkeypatch.setattr(factory.round_edits, "round_owners", counted)')
    p.write_text(s)
    p = Path("tests/test_land.py")
    s = p.read_text()
    old = '''    """752: a round that stopped with no snapshot of its own, as one before this change did,
        counts as having written nothing the landing can prove: its file is refused by name."""
        root = _repo(tmp_path)
        tree = _ready(root, "unsnapped", "unsnapped's one")
        _round(tree, 1, {"made.txt": "made\\n"}, end="stop")
        factory.patch_path(_folder(tree), 1, "snapshot").unlink()
    '''
    new = '''    """752: a round that stopped with no snapshot of its own, as one before this change did,
        counts as having written nothing the landing can prove: its file is refused by name. 814 R9:
        its stop record names no tree either, as a round stopped before 752 left it."""
        root = _repo(tmp_path)
        tree = _ready(root, "unsnapped", "unsnapped's one")
        _round(tree, 1, {"made.txt": "made\\n"}, end="stop")
        folder = _folder(tree)
        factory.patch_path(folder, 1, "snapshot").unlink()
        stop = factory.patch_path(folder, 1, "stop")
        text = "".join(f"{x}\\n" for x in stop.read_text(encoding="utf-8").splitlines()
                       if not x.startswith("STOP-TREE: "))  # fmt: skip
        factory._vouch(tree, folder, stop, text)
        stop.write_text(text, encoding="utf-8", newline="\\n")
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''    """752: a stopped round's snapshot is written and vouched, yet the round reads as stopped,
        in neither `done_patches()` nor `patch_snapshot()`."""'''
    new = '''    """752: a stopped round's snapshot is written and vouched, yet the round reads as stopped,
        never in `done_patches()`."""'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''    assert factory.done_patches(tree, folder) == set()
        assert factory.landing.patch_snapshot(tree, folder) is None
    '''
    assert s.count(old) == 1
    s = s.replace(old, '''    assert factory.done_patches(tree, folder) == set()
    ''')
    p.write_text(s)
    p = Path("tests/test_stage_lifecycle.py")
    s = p.read_text()
    old = "factory._commit_failed landing._landed_put_back "
    assert s.count(old) == 1
    s = s.replace(old, "factory._commit_failed round_edits._landed_put_back ")
    p.write_text(s)
    EOF
    git diff --stat
Exit: 0
Output:
     tests/test_land.py            |  14 ++-
     tests/test_land_base.py       | 214 +++++++++++++++++++++++++++++++++++++++---
     tests/test_modules.py         | 139 ++++++++++++++++++++++++++-
     tests/test_stage_lifecycle.py |   2 +-
     4 files changed, 347 insertions(+), 22 deletions(-)

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''patch_round = _load_patch_round()
    ''', '''patch_round = _load_patch_round()


    def _load_round_edits():
        """`round_edits.py`, beside this file: the one reading of which patch round made each edit
        (814), which the landing, the train and the patch round all ask, its docstring its rules, kept
        apart so `[review] sensitive` can name it. Loaded by path, never imported, and bound to a live
        view of this module's globals as `factory`."""
        spec = importlib.util.spec_from_file_location(
            "factory_round_edits", Path(__file__).resolve().parent / "round_edits.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.factory = _Names(globals())
        _memo_commands(mod)
        return mod


    round_edits = _load_round_edits()
    ''')
    rep('''# for a later done round to take in the edits it left (`landing.round_owners()`).''',
        '''# for a later done round to take in the edits it left (`round_edits.round_owners()`).''')
    rep('''    """This module's own names, read when evidence.py, landing.py, train.py, patch_round.py,
        run_state.py, autopilot.py, parking.py, holding.py or machine_pool.py uses them, so a test's''',
        '''    """This module's own names, read when evidence.py, landing.py, train.py, patch_round.py,
        round_edits.py, run_state.py, autopilot.py, parking.py, holding.py or machine_pool.py uses
        them, so a test's''')
    p.write_text(s)
    EOF
    sed -n 155,162p plugins/factory/scripts/factory.py; grep -n "def _memo_commands" -A15 plugins/factory/scripts/factory.py
Exit: 0
Output:
        them, so a test's
        stand-in reaches it. The factory's own, as `sdlc.py`'s is its: the factory never imports
        `sdlc.py`."""

    706:def _memo_commands(mod) -> None:
    707-    """Every `cmd_*` of a module loaded by path wrapped with `memo_call` in place, as it is bound:
    708-    it can't name `factory` while it is defined. Its own calls by bare name reach the wrapped one,
    709-    and nest into the same memo."""
    710-    for name, fn in list(vars(mod).items()):
    711-        if name.startswith("cmd_") and callable(fn) and not getattr(fn, "_memo_call", False):
    712-            setattr(mod, name, memo_call(fn))
    713-
    714-
    715-def _load_trial():
    716-    """`trial.py`, beside this file: the trial of `/code-review` beside the code reviewer (769),
    717-    its docstring the rules, kept apart so it can be taken out whole. Loaded by path, never
    718-    imported, and bound to a live view of this module's globals as `factory`."""
    719-    spec = importlib.util.spec_from_file_location(
    720-        "factory_trial", Path(__file__).resolve().parent / "trial.py"
    721-    )

### Call 39

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import re
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old[:200], s.count(old))
        s = s.replace(old, new)
    def cut(start, end):
        """Remove from the line starting `start` up to (not incl.) the line starting `end`."""
        global s
        i = s.index(start); j = s.index(end, i)
        s = s[:i] + s[j:]

    rep('''# The plain line for a done patch round amended into a put-back's landing commit that finds an
    # untracked file its builder didn't write: there before the round opened, or with no ask record
    # to tell (252, 456 R18).
    PATCH_STRAYS = (
        "untracked files the patch round didn't write: remove each, then rerun the landing; one meant "
        "to land goes in through a patch round"
    )
    ''', '')
    cut("def patch_snapshot(root: Path, folder: Path)", "def _hashes_at(")
    rep('''    `round_owners()` reading, when it has one (`put_back_owners()`)."""
        asks, paths = factory.patch_asks(root, folder), set()
        rounds = factory.patch_round.patch_unamended(root, folder)
        owners = owners or (round_owners(root, folder) if rounds else None)''',
    '''    `round_owners()` reading, when it has one (`put_back_owners()`)."""
        asks, paths = factory.patch_asks(root, folder), set()
        rounds = factory.patch_round.patch_unamended(root, folder)
        owners = owners or (factory.round_edits.round_owners(root, folder) if rounds else None)''')
    rep('''    unmade = unmade_edits(worktree, folder, owners)''', '''    unmade = factory.round_edits.unmade_edits(worktree, folder, owners)''')
    rep('''    owners = put_back_owners(worktree, folder)''', '''    owners = factory.round_edits.put_back_owners(worktree, folder)''')
    rep('''    owners = put_back_owners(root, folder)''', '''    owners = factory.round_edits.put_back_owners(root, folder)''')
    rep('''        flags, why, plain = _ship_args(root, folder)
            if why:
                return _land_refused(root, folder, out, why, plain)
            # A patch round done before this first commit goes into it, its record and paragraph with
            # it (480): read here, before the first write, so a round that won't read refuses first.
            patches, why = _patch_plan(root, folder)''',
    '''        # Which patch round made each edit, read once, before the first write, for the untracked
            # files ship adds and each round's paths (814 R8).
            owners = factory.round_edits.round_owners(root, folder)
            flags, why, plain = _ship_args(root, folder, owners)
            if why:
                return _land_refused(root, folder, out, why, plain)
            # A patch round done before this first commit goes into it, its record and paragraph with
            # it (480): read here, before the first write, so a round that won't read refuses first.
            patches, why = _patch_plan(root, folder, owners)''')
    rep('''        flags, why, plain = _ship_args(root, folder)
            if why:
                return _land_refused(root, folder, out, why, plain)
            factory._record_land(root, folder, "ship")''',
    '''        flags, why, plain = _ship_args(root, folder, factory.round_edits.round_owners(root, folder))
            if why:
                return _land_refused(root, folder, out, why, plain)
            factory._record_land(root, folder, "ship")''')
    rep('''        if why := _amend_patch(root, folder):
                plain = PATCH_STRAYS if why.startswith("untracked") else None
                return _land_refused(root, folder, out, why, plain)
        # Else landed before''', '''        if why := _amend_patch(root, folder):
                return _land_refused(root, folder, out, why, None)
        # Else landed before''')
    rep('''    if why := _amend_patch(root, folder):
            plain = PATCH_STRAYS if why.startswith("untracked") else None
            return _land_refused(root, folder, out, why, plain)
        out.update(state="patched"''', '''    if why := _amend_patch(root, folder):
            return _land_refused(root, folder, out, why, None)
        out.update(state="patched"''')

    # _ship_args
    i = s.index("def _ship_args(root: Path, folder: Path)")
    j = s.index("def _stage(root: Path, *paths: str)")
    s = s[:i] + '''def _ship_args(
        root: Path, folder: Path, owners: dict | None
    ) -> tuple[list[str], str | None, str | None]:
        """What the landing passes `sdlc.py ship` for the untracked files in worktree `root` outside
        change `folder` and `STATE_FILES` (246 R7, R8): `--add` for each the newest build round's
        snapshot names, which the reviewers and the gate saw, or that `owners`, the caller's one
        `round_owners()` reading, puts in `owned` or `after`, made by a done patch round (814 R8). Any
        other, a stray, is why the landing refuses, naming each, as a ship by hand does: left in the
        worktree it would stop the train at its next step and at close anyway, and a file a person
        added by hand is staged first, when it counts as a tracked edit the landing's yes was shown
        (`land_unreviewed()`). With the reading unread (None), no round's path counts as made. With
        such files, no snapshot and no round's path, why too. Each why comes with its plain line for
        the board. A path the base branch ignores (`_base_ignored()`) is neither: `--leave` keeps it
        out and in the worktree, since it can never land (405). Read from `git status`, so a rerun
        after a failed commit finds the build's files already staged."""
        entries = _status_entries(root)
        if entries is None:
            return [], "git status failed in the change's worktree", STATUS_FAILED
        every = untracked_outside(entries, root, folder)
        ignored = _base_ignored(root, every)
        found = [p for p in every if p not in ignored]
        leave = [f"--leave={p}" for p in every if p in ignored]
        if not found:
            return leave, None, None
        built = factory.read_snapshot(folder, factory.build_round(folder))
        made = set().union(*owners["owned"].values(), owners["after"]) if owners else set()
        if built is None and not made:
            why = (
                f"untracked outside the change's folder, with no snapshot of build round "
                f"{factory.build_round(folder)} to say whether the build wrote them: "
                + ", ".join(found)
            )
            return [], why, UNSNAPPED
        if strays := [p for p in found if p not in (built or {}) and p not in made]:
            why = "untracked outside the change's folder, not in the build's snapshot: " + ", ".join(
                strays
            )
            return [], why, UNSNAPPED
        # Each path joined to its flag, so a name that starts with `-` is never read as an option.
        return [*leave, *(f"--add={p}" for p in found)], None, None


    ''' + s[j:]

    # moved readers
    i = s.index("def _tree_paths(root: Path, old: str, new: str)")
    j = s.index("def _asks_read(root: Path, folder: Path)")
    s = s[:i] + s[j:]
    cut("def _landed_put_back(root: Path, folder: Path)", "def unmade_said(")
    rep('''    after = (owners or round_owners(root, folder) or {"after": {}})["after"]''',
        '''    after = (owners or factory.round_edits.round_owners(root, folder) or {"after": {}})["after"]''')
    cut("def _gone_unmade(root: Path, folder: Path, k: int, gone: list[str])", "def unmade_refusal(")
    rep('''    paths = unmade_edits(root, folder, owners)''', '''    paths = factory.round_edits.unmade_edits(root, folder, owners)''')
    p.write_text(s)
    EOF
    grep -n "def _patch_plan" -A16 plugins/factory/scripts/landing.py
Exit: 0
Output:
    3951:def _patch_plan(root: Path, folder: Path) -> tuple[list[dict], str | None]:
    3952-    """Each done patch round not yet in a landing commit (`patch_unamended()`), oldest first, as
    3953-    `_patch_item()` reads it: for a change's first landing commit, read before anything is
    3954-    written, nothing staged between one round's reading and the next (480). Or why it can't."""
    3955-    asks = factory.patch_asks(root, folder)
    3956-    rounds = factory.patch_round.patch_unamended(root, folder)
    3957-    owners = round_owners(root, folder) if rounds else None
    3958-    plan = []
    3959-    for k in rounds:
    3960-        item, why = _patch_item(root, folder, k, asks.get(k), owners)
    3961-        if why:
    3962-            return [], why
    3963-        plan.append(item)
    3964-    return plan, None
    3965-
    3966-
    3967-def _write_amended(root: Path, folder: Path, item: dict) -> str | None:

### Call 40

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old[:200], s.count(old))
        s = s.replace(old, new)
    rep('''def _patch_plan(root: Path, folder: Path) -> tuple[list[dict], str | None]:
        """Each done patch round not yet in a landing commit (`patch_unamended()`), oldest first, as
        `_patch_item()` reads it: for a change's first landing commit, read before anything is
        written, nothing staged between one round's reading and the next (480). Or why it can't."""
        asks = factory.patch_asks(root, folder)
        rounds = factory.patch_round.patch_unamended(root, folder)
        owners = round_owners(root, folder) if rounds else None
        plan = []''', '''def _patch_plan(root: Path, folder: Path, owners: dict | None) -> tuple[list[dict], str | None]:
        """Each done patch round not yet in a landing commit (`patch_unamended()`), oldest first, as
        `_patch_item()` reads it from `owners`, the caller's one `round_owners()` reading (814 R8): for
        a change's first landing commit, read before anything is written, nothing staged between one
        round's reading and the next (480). Or why it can't."""
        asks = factory.patch_asks(root, folder)
        rounds = factory.patch_round.patch_unamended(root, folder)
        plan = []''')
    rep('''    paragraph, its trailers, once. With a round to amend, refused, naming them, before anything is
        staged, while an edit outside the folder, staged or not, is one no done round owns
        (`unmade_refusal()`, 780, 789), since the amend commits whatever is staged; and while an
        untracked path outside the folder that the ask record listed as there before the round is
        still there, but for one the base ignores (`_base_ignored()`), which an earlier amend may have
        left, and one a round owns (789 R5, R6), added by an earlier round or a stopped one.
        `build/patch-<k>.amended`, vouched, names the paths, so a rerun amends nothing twice. A round
        done before the first landing commit is taken in by that commit itself, from the same reading
        (`_patch_item()`, 480); here every round's paths come from one `round_owners()` reading made
        before anything is staged. Why not, or None."""
        rounds = factory.patch_round.patch_unamended(root, folder)
        if not rounds:
            return None
        # Read once, before anything is staged: a round amended in leaves the later rounds' reading.
        if (owners := round_owners(root, folder)) is None:
            return "git couldn't read its worktree's status or a patch round's records"
        # A stopped round's edits no done round took in stay where they are (634), refused here.
        if why := unmade_refusal(root, folder, owners):
            return why
        made = set().union(*owners["owned"].values())
        asks = factory.patch_asks(root, folder)
        rel = folder.relative_to(root).as_posix()
        for k in rounds:
            item, why = _patch_item(root, folder, k, asks.get(k), owners)
            if why:
                return why
            ask, paths = item["ask"], item["paths"]
            entries = _status_entries(root)
            if entries is None:
                return f"git couldn't read patch round {k}'s diff or the worktree's status"
            there = sorted(set(ask["untracked"]) & set(untracked_outside(entries, root, folder)))
            # A file a round owns is that round's, though untracked as this one opened (789 R5, R6).
            there = [p for p in there if p not in made]
            if strays := sorted(set(there) - _base_ignored(root, there)):
                return ("untracked outside the change's folder, there before patch round "
                        f"{k} opened: {', '.join(strays)}")  # fmt: skip
            message''', '''    paragraph, its trailers, once. With a round to amend, refused, naming them, before anything is
        staged, while an edit outside the folder, staged or not, is one no done round owns
        (`unmade_refusal()`, 780, 789), since the amend commits whatever is staged: a file there
        before a round opened that no round made among them (814 R6, R10). `build/patch-<k>.amended`,
        vouched, names the paths, so a rerun amends nothing twice. A round done before the first
        landing commit is taken in by that commit itself, from the same reading (`_patch_item()`,
        480); here every round's paths come from one `round_owners()` reading made before anything is
        staged. Why not, or None."""
        rounds = factory.patch_round.patch_unamended(root, folder)
        if not rounds:
            return None
        # Read once, before anything is staged: a round amended in leaves the later rounds' reading.
        if (owners := factory.round_edits.round_owners(root, folder)) is None:
            return "git couldn't read its worktree's status or a patch round's records"
        # A stopped round's edits no done round took in stay where they are (634), refused here.
        if why := unmade_refusal(root, folder, owners):
            return why
        asks = factory.patch_asks(root, folder)
        rel = folder.relative_to(root).as_posix()
        for k in rounds:
            item, why = _patch_item(root, folder, k, asks.get(k), owners)
            if why:
                return why
            paths = item["paths"]
            message''')
    p.write_text(s)
    EOF
    grep -n "round_owners\|put_back_owners\|unmade_edits\|_landed_put_back\|_tree_paths\|_gone_unmade\|_stop_tree\|_patch_strays\|_patch_wrote\|patch_snapshot\|PATCH_STRAYS" plugins/factory/scripts/landing.py plugins/factory/scripts/train.py plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:2489:    owners = factory.round_edits.put_back_owners(worktree, folder)
    plugins/factory/scripts/landing.py:3470:    owners = factory.round_edits.put_back_owners(root, folder)
    plugins/factory/scripts/landing.py:3548:        owners = factory.round_edits.round_owners(root, folder)
    plugins/factory/scripts/landing.py:3602:        flags, why, plain = _ship_args(root, folder, factory.round_edits.round_owners(root, folder))
    plugins/factory/scripts/landing.py:3661:    `round_owners()` reading, puts in `owned` or `after`, made by a done patch round (814 R8). Any
    plugins/factory/scripts/landing.py:3812:    """The words naming `paths`, `unmade_edits()`'s, each ending `then`: a path a round changed
    plugins/factory/scripts/landing.py:3813:    that changed after it ended (`round_owners()`'s `after`; `owners` that reading, when the
    plugins/factory/scripts/landing.py:3817:    after = (owners or factory.round_edits.round_owners(root, folder) or {"after": {}})["after"]
    plugins/factory/scripts/landing.py:3833:    """Why the landing can't take change `folder` while `unmade_edits()` names a path (780), each
    plugins/factory/scripts/landing.py:3834:    worded by `unmade_said()` (789), or None; `owners` the caller's `round_owners()`."""
    plugins/factory/scripts/landing.py:3835:    paths = factory.round_edits.unmade_edits(root, folder, owners)
    plugins/factory/scripts/landing.py:3924:    `owners`, the caller's one `round_owners()` reading (789, None when it won't read), kept to the
    plugins/factory/scripts/landing.py:3953:    `_patch_item()` reads it from `owners`, the caller's one `round_owners()` reading (814 R8): for
    plugins/factory/scripts/landing.py:3989:    480); here every round's paths come from one `round_owners()` reading made before anything is
    plugins/factory/scripts/landing.py:3995:    if (owners := factory.round_edits.round_owners(root, folder)) is None:
    plugins/factory/scripts/train.py:1483:            or factory.landing.unmade_edits(tree, folder) != []
    plugins/factory/scripts/patch_round.py:479:    (780, 789 R4): `unmade`, each path (`landing.unmade_edits()`), and `unmade_said`, the
    plugins/factory/scripts/patch_round.py:483:    owners = factory.landing.put_back_owners(root, folder)
    plugins/factory/scripts/patch_round.py:484:    if not (unmade := factory.landing.unmade_edits(root, folder, owners)):
    plugins/factory/scripts/patch_round.py:998:    (`_patch_wrote()`, 752), and `build/patch-<k>.stop.md` with its `WHY:` and its tree as it

### Call 41

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/patch_round.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''    (780, 789 R4): `unmade`, each path (`landing.unmade_edits()`), and `unmade_said`, the''',
        '''    (780, 789 R4): `unmade`, each path (`round_edits.unmade_edits()`), and `unmade_said`, the''')
    rep('''    owners = factory.landing.put_back_owners(root, folder)
        if not (unmade := factory.landing.unmade_edits(root, folder, owners)):''',
        '''    owners = factory.round_edits.put_back_owners(root, folder)
        if not (unmade := factory.round_edits.unmade_edits(root, folder, owners)):''')
    rep('''    R6); on `stop`, the same snapshot, for the landing to read what the round wrote
        (`_patch_wrote()`, 752), and `build/patch-<k>.stop.md` with its `WHY:` and its tree as it
        stopped (`STOP-TREE:`, R2), each left out''', '''    R6); on `stop`, the same snapshot (752), and `build/patch-<k>.stop.md` with its `WHY:` and its
        tree as it stopped (`STOP-TREE:`, R2), for a later done round to take in what it left
        (`round_edits.round_owners()`, 814 R5), each left out''')
    p.write_text(s)
    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()
    rep('''            or factory.landing.unmade_edits(tree, folder) != []''',
        '''            or factory.round_edits.unmade_edits(tree, folder) != []''')
    rep('''def _shared_paths(state: dict, trees: dict[str, Path], lower: str, upper: str) -> list[str] | None:
        """The paths both rounds of a pair changed, each its diff from its `BASE-TREE` to its
        worktree's tree outside the change folders (`_patch_diff()`, 614 R7); None when git can't say
        for either."""
        found = []
        for name in (lower, upper):
            newest = _newest_ask(state, trees, name)
            _, paths = factory.patch_round._patch_diff(trees[name], newest[1]["base"]) if newest else (
                None, None)  # fmt: skip
            if paths is None:
                return None
            found.append(set(paths))
        return sorted(found[0] & found[1])''', '''def _shared_paths(state: dict, trees: dict[str, Path], lower: str, upper: str) -> list[str] | None:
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
        return sorted(found[0] & found[1])''')
    p.write_text(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/ tests/ && uv run --group dev ruff check plugins/factory/scripts/ tests/test_modules.py tests/test_land_base.py tests/test_land.py 2>&1 | tail -20
Exit: 0
Stages: 1 0
Output:
        --> tests/test_modules.py:1134:101
         |
    1132 |     doc = _module_doc(ROUND_EDITS_PY)
    1133 |     rules = ("owned", "after", "made by none", "still running", "_patch_diff()", "None",
    1134 |              "never clean", "only reads", "landing.py", "round_owners()", "round_paths()")  # fmt: skip
         |                                                                                                     ^^^
    1135 |     missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
    1136 |     assert not missing, f"round_edits.py's docstring lacks {missing}"
         |

    E501 Line too long (101 > 100)
        --> tests/test_modules.py:1300:101
         |
    1298 |                "stash", "apply", "read-tree"}  # fmt: skip
    1299 | WRITING_CALLS = {"_stage", "_write_amended", "_amend_record", "_amend_message", "_vouch",
    1300 |                  "_record_land", "write_text", "write_bytes", "open", "unlink", "mkdir"}  # fmt: skip
         |                                                                                                     ^

    Found 4 errors.
    [This command modified 2 files you've previously read: tests/test_modules.py, plugins/factory/scripts/patch_round.py. Call Read before editing.]

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''    rules = ("owned", "after", "made by none", "still running", "_patch_diff()", "None",
                 "never clean", "only reads", "landing.py", "round_owners()", "round_paths()")  # fmt: skip''',
    '''    rules = ("owned", "after", "made by none", "still running", "_patch_diff()", "None",
                 "never clean", "only reads", "landing.py", "round_owners()",
                 "round_paths()")  # fmt: skip''')
    rep('''WRITING_CALLS = {"_stage", "_write_amended", "_amend_record", "_amend_message", "_vouch",
                     "_record_land", "write_text", "write_bytes", "open", "unlink", "mkdir"}  # fmt: skip''',
    '''WRITING_CALLS = {"_stage", "_write_amended", "_amend_record", "_amend_message", "_vouch",
                     "_record_land", "write_text", "write_bytes", "open", "unlink",
                     "mkdir"}  # fmt: skip''')
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/ tests/ 2>&1 | tail -20
Exit: 0
Stages: 1 0
Output:
         |
     997 |     R6); on `stop`, the same snapshot (752), and `build/patch-<k>.stop.md` with its `WHY:` and its
     998 |     tree as it stopped (`STOP-TREE:`, R2), for a later done round to take in what it left
     999 |     (`round_edits.round_owners()`, 814 R5), each left out when there is no base branch or git can't read the
         |                                                                                                     ^^^^^^^^
    1000 |     tree, since a stop is always recorded. Why not, or None."""
    1001 |     k = out["round"]
         |

    E501 Line too long (107 > 100)
        --> tests/test_land_base.py:2856:101
         |
    2854 |     made = {"done": {1: ["made.txt"], 2: ["patched.txt"]},
    2855 |             "done-treeless": {1: ["made.txt"], 2: ["patched.txt"]},
    2856 |             "stop-treeless": {2: ["patched.txt"]}}.get(kind, {2: ["made.txt", "patched.txt"]})  # fmt: skip
         |                                                                                                     ^^^^^^^
    2857 |     assert seen["test"][0] == made, seen
         |

    Found 2 errors.

### Call 43

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/patch_round.py")
    s = p.read_text()
    old = '''    (`round_edits.round_owners()`, 814 R5), each left out when there is no base branch or git can't read the
        tree, since a stop is always recorded. Why not, or None."""'''
    assert s.count(old) == 1
    s = s.replace(old, '''    (`round_edits.round_owners()`, 814 R5), each left out when there is no base branch or git
        can't read the tree, since a stop is always recorded. Why not, or None."""''')
    p.write_text(s)
    p = Path("tests/test_land_base.py")
    s = p.read_text()
    old = '''    made = {"done": {1: ["made.txt"], 2: ["patched.txt"]},
                "done-treeless": {1: ["made.txt"], 2: ["patched.txt"]},
                "stop-treeless": {2: ["patched.txt"]}}.get(kind, {2: ["made.txt", "patched.txt"]})  # fmt: skip'''
    assert s.count(old) == 1
    s = s.replace(old, '''    made = {"done": {1: ["made.txt"], 2: ["patched.txt"]},
                "done-treeless": {1: ["made.txt"], 2: ["patched.txt"]},
                "stop-treeless": {2: ["patched.txt"]}}  # fmt: skip
        made = made.get(kind, {2: ["made.txt", "patched.txt"]})''')
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/ tests/ && uv run --group dev ruff format --check plugins/factory/scripts/ tests/ | tail -3
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    258 files already formatted
    [This command modified 2 files you've previously read: tests/test_land_base.py, plugins/factory/scripts/patch_round.py. Call Read before editing.]

### Call 44

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_modules.py tests/test_stage_lifecycle.py 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
        def test_the_docs_name_every_factory_module() -> None:
            """507 R2: the factory README's `## Mechanism` names every module in `plugins/factory/scripts/`,
            with its docstring as its rules, so a new module is in the README before it lands (695: and
            AGENTS.md, which points there, no longer lists them)."""
            readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
            mechanism = readme.split("\n## Mechanism\n", 1)[1].split("\n## ", 1)[0]
            flat = " ".join(mechanism.split())
            modules = sorted((ROOT / "plugins" / "factory" / "scripts").glob("*.py"))
            assert len(modules) > 1, modules
            for path in modules:
    >           assert path.name in mechanism, f"the README's Mechanism doesn't name {path.name}"
    E           AssertionError: the README's Mechanism doesn't name round_edits.py
    E           assert 'round_edits.py' in "\n`scripts/factory.py` does what isn't left to a model: which change a session is in and whether its\nstage allows th... folders' names and `factory.py`'s `@command` names**, as text, for the\n  retro
    E            +  where 'round_edits.py' = PosixPath('<path-to-clone>/.claude/worktrees/814-one-reading-of-who-made-each-edit/plugins/factory/scripts/round_edits.py').name

    tests/test_modules.py:1683: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_one_module_says_which_round_made_each_edit
    FAILED tests/test_modules.py::test_the_docs_name_every_factory_module - Asser...
    2 failed, 306 passed in 74.21s (0:01:14)

### Call 45

Command:
    for f in _check_stale deleted_sides; do grep -n "def $f" -A30 plugins/factory/scripts/factory.py | grep -n "diff-tree\|name-only\|snapshot\|TREE\|\"tree\"\|def " | head; done; grep -n "def _matching_attempt" -A30 plugins/factory/scripts/train.py | grep -n "diff-tree\|name-only\|snapshot\|TREE\|\"tree\"\|def "
Exit: 0
Output:
    1:6915:def _check_stale(root: Path, folder: Path, n: int, base: str, row: dict, gated: bool) -> str | None:
    8:6922-    what the script and the person write between a check and the snapshot (the change's own
    27:6941-        then, now = row.get("tree"), worktree_tree(root)
    30:6944-            moved = _git_z(root, "diff-tree", "-r", "--name-only", "-z", "--no-renames", then, now)
    1:14334:def deleted_sides(root: Path) -> list[dict]:
    1:2445:def _matching_attempt(tree: Path, folder: Path, name: str, stacked: str) -> dict | None:
    15:2459-            paths = factory._git_z(tree, "diff-tree", "-r", "--name-only", "-z", "--no-renames",
    19:2463-            return {**attempt, "from": origin, "attempt": i, "tree": attempt["worktree"]}
    23:2467-def land_rest_for(tree: Path, base: str, found: dict | None) -> tuple[str, dict] | None:

### Call 46

Command:
    sed -n 6915,6950p plugins/factory/scripts/factory.py; sed -n 14334,14370p plugins/factory/scripts/factory.py | grep -n "diff\|name-only" ; sed -n 2445,2465p plugins/factory/scripts/train.py
Exit: 75
Output:
    814-one-reading-of-who-made-each-edit: memory stayed short for 302.8s, so the command didn't run

### Call 47

Command:
    sed -n 6915,6950p plugins/factory/scripts/factory.py; sed -n 14334,14375p plugins/factory/scripts/factory.py | grep -n "diff\|name-only\|\"\"\"" ; sed -n 2445,2465p plugins/factory/scripts/train.py
Exit: 0
Output:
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

### Call 48

Command:
    grep -n "patch_round.py" plugins/factory/README.md docs/CONTRIBUTING.md .sdlc/config.toml AGENTS.md README.md docs/*.md | head -20
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:2413:`scripts/patch_round.py`, loaded and bound the same way, its constants and record readers left in
    docs/CONTRIBUTING.md:597:| `plugins/factory/scripts/patch_round.py` | the patch round's commands and their own readers, loaded and bound as `landing.py` is; its constants and record readers stay in `factory.py` |
    docs/CONTRIBUTING.md:597:| `plugins/factory/scripts/patch_round.py` | the patch round's commands and their own readers, loaded and bound as `landing.py` is; its constants and record readers stay in `factory.py` |

### Call 49

Command:
    sed -n 2405,2420p plugins/factory/README.md; grep -n "sensitive" -A14 .sdlc/config.toml | head -30
Exit: 0
Stages: 0 0
Output:
    `MEMBER_LIFECYCLE`) and a change's stages (`STAGE_LIFECYCLE`) are declared there too, and
    `docs/PROCESS.md`'s *Lifecycles* draws them. Each docstring is its module's rules: change a rule
    there, not here.

    The build loop's one reading, `loop_state()`, which `verdicts` prints and `agent` builds its
    70:sensitive = [
    71-  ".claude-plugin/",
    72-  ".claude/settings.json",
    73-  "scripts/trackers/",
    74-  "check.sh",
    75-  ".github/workflows/",
    76-  "tests/remote_gate.py",
    77-  "tests/ci_skip.py",
    78-  "scripts/closing.py",
    79-  "scripts/land_change.py",
    80-  "scripts/land_release.py",
    81-  "scripts/land_record.py",
    82-  "scripts/register_file.py",
    83-  "scripts/register_github.py",
    84-  "plugins/factory/scripts/landing.py",

### Call 50

Command:
    sed -n 84,95p .sdlc/config.toml; sed -n 590,600p docs/CONTRIBUTING.md
Exit: 0
Output:
    ]
    # What setup copies into a host: a revert here never reaches a host that already ran setup.
    irreversible = ["defaults/", "templates/"]

    [release]
    # The plugins' version lives in their manifests and in pyproject.toml, bumped together: sdlc and
    # the optional sdlc-factory always release as one version.
    version_files = [
      ".claude-plugin/plugin.json",
    | `docs/RETRO-SCORECARD.md` | the framework `/sdlc:retro` reports against: its pillars, what each metric means and where it comes from; a reference, read by nothing |
    | `templates/` | the shape of a file the plugin writes itself, each time it creates or rewrites one (the change artifacts, direction doc, issue, `inbox.md`, `notes.md`); a host overrides one in `.sdlc/templates/`; one shape, see `AGENTS.md`
    | `guide/` | the process and review guides, read in place from the plugin and never copied; a host's `.sdlc/SDLC.md` and `REVIEW.md` hold only its answers to them; one shape, see `AGENTS.md` |
    | `defaults/` | a doc `/sdlc:setup` copies into a host once, after which the host owns it: the plugin reads it, and a rerun of setup only proposes what a newer default changed (`drift`, against `.sdlc/setup.json`) (the process, review, proj
    | `plugins/factory/` | `sdlc-factory`, a second plugin with its own skills, agents and `factory.py`; its [README](../plugins/factory/README.md) describes it |
    | `plugins/factory/scripts/landing.py` | the factory's landing, its one place that commits, loaded by `factory.py` and reading its names as `factory.<name>`; apart, and listed in `[review] sensitive`, as `closing.py` is |
    | `plugins/factory/scripts/train.py` | the landing train and `resolve`, the code that moves a host's branches, loaded and bound as `landing.py` is and listed in `[review] sensitive` too; it commits nothing |
    | `plugins/factory/scripts/patch_round.py` | the patch round's commands and their own readers, loaded and bound as `landing.py` is; its constants and record readers stay in `factory.py` |
    | `plugins/factory/scripts/autopilot.py` | autopilot, its state, its loop, its holds and its budgets, loaded and bound as `landing.py` is and listed in `[review] sensitive` too |
    | `plugins/factory/scripts/run_state.py` | the build loop's one reading, `loop_state()`, which `verdicts` prints, loaded and bound as `landing.py` is |
    | `plugins/factory/scripts/evidence.py` | the evidence record of each session's own calls, written for the reviewers, and the one judgement of it (a session that ran nothing), loaded and bound as `landing.py` is |

### Call 51

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, old, new):
        p = Path(path); s = p.read_text()
        assert s.count(old) == 1, (path, old)
        p.write_text(s.replace(old, new))
    rep(".sdlc/config.toml", '''  "plugins/factory/scripts/train.py",
    ]''', '''  "plugins/factory/scripts/train.py",
      "plugins/factory/scripts/round_edits.py",
    ]''')
    rep("docs/CONTRIBUTING.md", '''| `plugins/factory/scripts/patch_round.py` | the patch round's commands and their own readers, loaded and bound as `landing.py` is; its constants and record readers stay in `factory.py` |
    ''', '''| `plugins/factory/scripts/patch_round.py` | the patch round's commands and their own readers, loaded and bound as `landing.py` is; its constants and record readers stay in `factory.py` |
    | `plugins/factory/scripts/round_edits.py` | the one reading of which patch round made each edit, which the landing, the train and the patch round all ask; it only reads, loaded and bound as `landing.py` is and listed in `[review] sensitive` too |
    ''')
    rep("plugins/factory/README.md", '''`run_records.py`. The train's states and each change's in it''', '''`run_records.py`. Which patch round made each edit outside the change folders, the question a
    landing, the train's pairs and a round's opening all ask, has one reading, in
    `scripts/round_edits.py`, loaded and bound the same way and listed in this repo's `[review]
    sensitive`; it only reads, the commit and every record staying in `landing.py`. The train's
    states and each change's in it''')
    EOF
    git diff plugins/factory/README.md | head -20
Exit: 0
Stages: 0 0
Output:
    diff --git a/plugins/factory/README.md b/plugins/factory/README.md
    index 294a8025..b3369ea0 100644
    --- a/plugins/factory/README.md
    +++ b/plugins/factory/README.md
    @@ -2412,7 +2412,11 @@ listed in this repo's `[review] sensitive` too; it commits nothing, leaving ever
     and their own readers live in
     `scripts/patch_round.py`, loaded and bound the same way, its constants and record readers left in
     `factory.py`, but for its records' names and its lifecycle (`PATCH_LIFECYCLE`), read in
    -`run_records.py`. The train's states and each change's in it (`TRAIN_LIFECYCLE`,
    +`run_records.py`. Which patch round made each edit outside the change folders, the question a
    +landing, the train's pairs and a round's opening all ask, has one reading, in
    +`scripts/round_edits.py`, loaded and bound the same way and listed in this repo's `[review]
    +sensitive`; it only reads, the commit and every record staying in `landing.py`. The train's
    +states and each change's in it (`TRAIN_LIFECYCLE`,
     `MEMBER_LIFECYCLE`) and a change's stages (`STAGE_LIFECYCLE`) are declared there too, and
     `docs/PROCESS.md`'s *Lifecycles* draws them. Each docstring is its module's rules: change a rule
     there, not here.

### Call 52

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land_base.py -k "either_landing or otherwise or there_before_a_round or treeless_round or reads_the_rounds_once or tree_alone" 2>&1 | grep -E "passed|failed|Error|assert" | head -40
Exit: 0
Stages: 0 0 0
Output:
    13 passed, 119 deselected in 86.12s (0:01:26)

### Call 53

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land_base.py tests/test_land.py -k "patch or round or stray or unmade or stopped or earlier or added or amend or put_back or deletion or train_s" 2>&1 | grep -E "passed|failed|^FAILED|Error" | head -40
Exit: 0
Stages: 0 0 0
Output:
    92 passed, 125 deselected in 164.03s (0:02:44)

### Call 54

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_modules.py -k "one_module_says or round_edits or guard_finds or docs_name_every" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ...........                                                              [100%]
    11 passed, 245 deselected in 1.99s

### Call 55

Command:
    grep -n "^def _ready\|^def _repo" -A14 tests/train_helpers.py | head -40; grep -n "def _round_step" -A3 plugins/factory/scripts/train.py
Exit: 0
Output:
    --
    97:def _ready(
    98-    root: Path,
    99-    slug: str,
    100-    edit: dict[str, str],
    101-    tier: int = 1,
    102-    gone: tuple[str, ...] = (),
    103-    reported: bool = True,
    104-) -> Path:
    105-    """A change made by `sdlc.py new`, in process (`uv`'s path is `test_adoption.py`'s and the
    106-    `train --run` tests'), built (each path in `edit` written, each in `gone` deleted), at `stage:
    107-    test` with the approver's READY and a minor impact, one build round every reviewer passed, as a
    108-    factory run leaves one. Returns its worktree. With `reported` false the round is built but
    109-    holds no report, snapshot or review yet, as when the builder's `check` runs (587)."""
    110-    assert sdlc.cmd_new(root, slug, tier, None, worktree=True) == 0
    111-    tree = next(p for p in (root / ".claude" / "worktrees").iterdir() if p.name.endswith(slug))
    1621:def _round_step(tree: Path, folder: Path, state: dict, cfg: dict) -> dict | None:
    1622-    """What change `folder`'s newest patch round of this train owes the train (581), from its
    1623-    records alone (R14), or None: its next step while it runs (`ROUND_STEPS`, with the round,
    1624-    the `roles` it starts and whether its gate runs), `patch-end` while it is done and not yet

### Call 56

Command:
    sed -n 984,1010p tests/test_train_patch.py; wc -l tests/test_train_patch.py
Exit: 0
Output:
        amend = factory.landing._amend_record
        head = _git(tree, "rev-parse", "HEAD")
        (tree / "lone.txt").write_text("lone\nleft\n", encoding="utf-8")
        assert amend(tree, folder, leave=["lone.txt"]) is None
        assert _git(tree, "rev-parse", "HEAD") == head, "a left path alone makes no amend"
        (tree / "stray.txt").write_text("stray\n", encoding="utf-8")
        said = amend(tree, folder, leave=["lone.txt"])
        assert said and "stray.txt" in said and "lone.txt" not in said, said
        (tree / "stray.txt").unlink()
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "record.md").write_text("a record\n", encoding="utf-8")
        _git(tree, "add", "lone.txt")
        assert amend(tree, folder, leave=["lone.txt"]) is None
        assert _git(tree, "rev-parse", "HEAD") != head, "the record amended in"
        assert _git(tree, "show", "HEAD:lone.txt") == "lone", "the left path never committed"
        assert (tree / "lone.txt").read_text(encoding="utf-8") == "lone\nleft\n"
        assert _git(tree, "status", "--porcelain") == "M lone.txt", "left in the worktree, unstaged"
        assert "lone.txt" in amend(tree, folder), "unnamed, it is refused as before"

        1028 tests/test_train_patch.py

### Call 57

Command:
    cat >> tests/test_train_patch.py <<'EOF'


    def _paired_round(tree: Path, name: str, other: str, side: str, began: str) -> None:
        """Change `name`'s first train round, begun at `began`, opened beside `other`'s as `side`
        (`ABOVE` for the lower's, `BELOW` for the upper's), its ask vouched as `open_train_round()`
        writes one."""
        folder = _folder(tree)
        text = (f"DIRECTION: R1\nBASE-TREE: {factory.worktree_tree(tree)}\n"
                f"OPENED-BY: train {began}\nPAIRED-{side}: {other}\n")  # fmt: skip
        ask = factory.patch_path(folder, 1, "ask")
        ask.parent.mkdir(parents=True, exist_ok=True)
        factory._vouch(tree, folder, ask, text)
        ask.write_text(text, encoding="utf-8", newline="\n")


    def test_a_pair_compares_a_done_round_by_what_it_made(tmp_path, monkeypatch) -> None:
        """814 R11: a train compares two paired rounds by what each made: the lower round, recorded
        done, whose path was put back by hand in its worktree since, still made that path, so the
        upper round that changed it too is set aside (`patch-aside`, the path `shared`)."""
        root = _repo(tmp_path)
        low = _ready(root, "low", {"low.txt": "low\n"})
        up = _ready(root, "up", {"up.txt": "up\n"})
        began = "2026-12-31T00:00Z"
        _paired_round(low, low.name, up.name, "ABOVE", began)
        _paired_round(up, up.name, low.name, "BELOW", began)
        (low / "shared.txt").write_text("the lower's\n", encoding="utf-8", newline="\n")
        ended = {"round": 1, "next": "done", "review": {"due": False}}
        assert factory.patch_round._record_patch_end(low, _folder(low), ended) is None
        (low / "shared.txt").unlink()  # put back by hand, as the round's opening tree held it
        (up / "shared.txt").write_text("the upper's\n", encoding="utf-8", newline="\n")
        done = {"next": "patch-end", "round": 1}
        monkeypatch.setattr(factory.train, "_round_step", lambda tree, folder, state, cfg: done)
        state = {"began": began, "changes": {low.name: {}, up.name: {}}}
        trees = {low.name: low, up.name: up}
        cfg = factory.load_config(root)[0]
        step = factory.train._pair_step(state, cfg, trees, low.name, up.name, done)
        assert step == {"change": up.name, "step": {"next": "patch-aside", "round": 1,
                                                     "shared": ["shared.txt"]}}, step  # fmt: skip
    EOF
    uv run --group dev ruff format tests/test_train_patch.py && uv run --group dev pytest -q -p no:randomly tests/test_train_patch.py -k pair_compares 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    1 file left unchanged
    .                                                                        [100%]
    1 passed, 26 deselected in 0.57s

### Call 58

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_train_patch.py tests/test_patch_round.py tests/test_patch_lifecycle.py 2>&1 | grep -E "passed|failed|^FAILED" | head; uv run --group dev pytest -q -p no:randomly tests/test_train_marshal.py -k "pair or aside or shar or restack" 2>&1 | grep -E "passed|failed|^FAILED" | head
Exit: 0
Stages: 0 0 0
Output:
    105 passed in 211.67s (0:03:31)
    20 passed, 42 deselected in 143.19s (0:02:23)

### Call 59

Command:
    uv run --quiet --script scripts/sdlc.py accept 814 2>&1 | tail -20
Exit: 0
Stages: 0 0
Output:
          "name": "Retired readers",
          "command": "grep -rcE 'def (_patch_strays|_patch_wrote|patch_snapshot)\\(' plugins/factory/scripts/ | grep -v ':0$' | grep -c . | grep -qx 0\ngrep -rcE '^PATCH_STRAYS\\b' plugins/factory/scripts/ | grep -v ':0$' | grep -c . | grep -qx
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "29c46cf3ffe9c1925ed0d0e441f947f257e7f86f",
      "problems": [],
      "warnings": [
        "checks.md: ## The module is reviewed in depth and named: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"
      ]
    }

### Call 60

Command:
    uv run --quiet --script scripts/sdlc.py accept 814 2>&1 | grep -E '"passed"|warnings' -A2 | tail -8
Exit: 0
Stages: 0 0 0
Output:
          "timeout": 300,
    --
      "passed": true,
      "timed_out": false,
      "base": "29c46cf3ffe9c1925ed0d0e441f947f257e7f86f",
    --
      "warnings": []
    }

### Call 61

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_modules.py::test_round_edits_defines_no_constant" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['factory = None', 'BROKEN = 1']
    E       assert ['factory = N... 'BROKEN = 1'] == ['factory = None']
    E
    E         Left contains one more item: 'BROKEN = 1'

### Call 62

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_modules.py::test_the_train_and_the_patch_round_commit_nothing" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: round_edits.py commits: ['line 64: _stage()']
    E       assert not ['line 64: _stage()']
    1 failed, 2 passed in 0.59s

### Call 63

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_base.py::test_a_path_a_later_round_changed_lands_with_that_round" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 1.94s

### Call 64

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_base.py::test_an_amend_cut_short_takes_in_the_same_edits_on_its_rerun" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'kept.txt' in 'round-3.txt\n'
    E        +  where 'round-3.txt\n' = read_text(encoding='utf-8')
    E        +    where read_text = PosixPath('<tmp>/pytest-of-<user>/pytest-8434/test_an_amend_cut_short_takes_0/host/.claude/worktrees/001-rerun/.sdlc/work/001-rerun/build/patch-3.amended'
    E        +      where PosixPath('<tmp>/pytest-of-<user>/pytest-8434/test_an_amend_cut_short_takes_0/host/.claude/worktrees/001-rerun/.sdlc/work/001-rerun/build/patch-3.amended') = <funct

### Call 65

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_base.py::test_a_rounds_file_is_read_the_same_at_either_landing[aside]" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E               AssertionError: ('test', {'change': '001-either', 'state': 'refused', 'refusals': ["untracked outside the change's folder, not in the build's snapshot: made.txt"], 'filed_nits': []})
    E               assert (1, 'refused') == (0, 'committed')
    E
    E                 At index 0 diff: 1 != 0

### Call 66

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_base.py::test_a_set_aside_rounds_file_put_back_otherwise_is_refused" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ('test', {'change': '001-otherwise', 'state': 'committed', 'refusals': [], 'filed_nits': [], ...})
    E           assert (0, []) == (1, ['untrack...t: made.txt'])
    E
    E             At index 0 diff: 0 != 1

### Call 67

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_base.py::test_a_file_there_before_a_round_opened_is_none_of_its" 2>&1 | grep -E "^E |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ('test', {'owned': {1: {'patched.txt', 'scratch.txt'}}, 'after': {}})
    E           assert ({1: {'patched...scratch.txt'}} == {1: {'patched.txt'}}
    E
    E             Differing items:
    E             {1: {'patched.txt', 'scratch.txt'}} != {1: {'patched.txt'}}
    E             Use -v to get more diff)

### Call 68

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_base.py::test_an_untracked_file_after_a_treeless_round_is_refused" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ('test', {'owned': {1: {'new.txt', 'patched.txt'}}, 'after': {}})
    E           assert {1: {'new.txt...patched.txt'}} == {1: {'patched.txt'}}
    E
    E             Differing items:

### Call 69

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_base.py::test_a_first_landing_reads_the_rounds_once" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['001-once', '001-once']
    E       assert ['001-once', '001-once'] == ['001-once']
    E
    E         Left contains one more item: '001-once'

### Call 70

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_base.py::test_a_stopped_rounds_tree_alone_hands_its_file_on" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-handed', 'state': 'refused', 'refusals': ["untracked outside the change's folder, not in the build's snapshot: made.txt"], 'filed_nits': []}
    E       assert (1, 'refused') == (0, 'committed')
    E
    E         At index 0 diff: 1 != 0

### Call 71

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_train_patch.py::test_a_pair_compares_a_done_round_by_what_it_made" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-low', 'step': {'next': 'patch-end', 'round': 1}}
    E       assert {'change': '0..., 'round': 1}} == {'change': '0...shared.txt']}}
    E
    E         Differing items:

### Call 72

Command:
    grep -n '    paths = sorted(owners\["owned"\]\[k\])' plugins/factory/scripts/landing.py
Exit: 0
Output:
    3935:    paths = sorted(owners["owned"][k])

### Call 73

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_modules.py::test_one_module_says_which_round_made_each_edit" 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: these work out a round's edits; ask round_edits.py: ['landing._patch_item']
    E       assert not ['landing._patch_item']
    1 failed in 0.59s

### Call 74

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_base.py::test_a_rounds_path_changed_after_it_ended_is_named_with_its_tree[edit]" 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AttributeError: module 'factory_landing' has no attribute 'put_back_owners'
    1 failed in 1.77s

### Call 75

Command:
    git diff --stat && uv run --group dev pytest -q -p no:randomly "tests/test_modules.py::test_round_edits_defines_no_constant" "tests/test_modules.py::test_the_train_and_the_patch_round_commit_nothing" "tests/test_modules.py::test_one_module_says_which_round_made_each_edit" "tests/test_land_base.py::test_an_amend_cut_short_takes_in_the_same_edits_on_its_rerun" "tests/test_land_base.py::test_a_rounds_file_is_read_the_same_at_either_landing" "tests/test_land_base.py::test_a_set_aside_rounds_file_put_back_otherwise_is_refused" "tests/test_land_base.py::test_a_file_there_before_a_round_opened_is_none_of_its" "tests/test_land_base.py::test_an_untracked_file_after_a_treeless_round_is_refused" "tests/test_land_base.py::test_a_first_landing_reads_the_rounds_once" "tests/test_land_base.py::test_a_stopped_rounds_tree_alone_hands_its_file_on" "tests/test_train_patch.py::test_a_pair_compares_a_done_round_by_what_it_made" "tests/test_land_base.py::test_a_rounds_path_changed_after_it_ended_is_named_with_its_tree" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
     .sdlc/config.toml                      |   1 +
     docs/CONTRIBUTING.md                   |   1 +
     plugins/factory/README.md              |   8 +-
     plugins/factory/scripts/factory.py     |  26 ++-
     plugins/factory/scripts/landing.py     | 301 +++++----------------------------
     plugins/factory/scripts/patch_round.py |  14 +-
     plugins/factory/scripts/train.py       |  16 +-
     tests/test_land.py                     |  14 +-
     tests/test_land_base.py                | 215 +++++++++++++++++++++--
     tests/test_modules.py                  | 146 +++++++++++++++-
     tests/test_stage_lifecycle.py          |   2 +-
     tests/test_train_patch.py              |  38 +++++
     12 files changed, 481 insertions(+), 301 deletions(-)
    .......................                                                  [100%]
    23 passed in 25.74s

### Call 76

Command:
    wc -l plugins/factory/scripts/landing.py plugins/factory/scripts/train.py plugins/factory/scripts/round_edits.py; git show HEAD:plugins/factory/scripts/landing.py | wc -l; git show HEAD:plugins/factory/scripts/train.py | wc -l; git grep -n "patch_round.py" -- README.md docs/ AGENTS.md plugins/factory/README.md | grep -v "round_edits" | head; git grep -n "_patch_strays\|_patch_wrote\|patch_snapshot\|PATCH_STRAYS\|landing.round_owners\|landing.unmade_edits\|landing.put_back_owners\|landing._landed_put_back\|landing._gone_unmade" -- . ':!.sdlc/work' | head
Exit: 0
Stages: 1 0
Output:
        5392 plugins/factory/scripts/landing.py
        4762 plugins/factory/scripts/train.py
         258 plugins/factory/scripts/round_edits.py
       10412 total
        5609
        4760
    docs/CONTRIBUTING.md:597:| `plugins/factory/scripts/patch_round.py` | the patch round's commands and their own readers, loaded and bound as `landing.py` is; its constants and record readers stay in `factory.py` |
    plugins/factory/README.md:2413:`scripts/patch_round.py`, loaded and bound the same way, its constants and record readers left in

### Call 77

Command:
    git grep -ln "patch_round\|train\.py" -- docs/ README.md AGENTS.md scripts/*.py | head; git grep -n "machine_pool.py" -- scripts/ tests/*.py | grep -v test_modules | head
Exit: 0
Stages: 0 0 0
Output:
    AGENTS.md
    docs/CONTRIBUTING.md
    scripts/board.py
    scripts/retro.py
    scripts/run_records.py
    scripts/run_records.py:4588:# The parts of memory wanted a reading may name (464 R4), as `machine_pool.py`'s `figures_of()`
    scripts/sdlc.py:5177:    """`machine_pool.py`'s `usable_cores()`: `process_cpu_count()` where Python has it, else the
    scripts/sdlc.py:5187:    """`machine_pool.py`'s `machine_share()`: the usable cores times `weight` over `slots`, never
    scripts/sdlc.py:5305:    `machine_pool.py`'s `_machine()` reads it (355 R14): `slots`, `[machine] slots` else the usable
    scripts/sdlc.py:5607:    """`machine_pool.py`'s `_drop_pair()`: a ticket's or a hold's `content` first, then its
    scripts/sdlc.py:5623:    """`machine_pool.py`'s `_drop_ticket()`: the ticket's content first, then its lock let go
    scripts/sdlc.py:5802:    """`machine_pool.py`'s `_live_holds()`: every live hold in the git common dir, read through
    scripts/sdlc.py:5852:    """`machine_pool.py`'s `_take_ticket()` at `normal`, a gate's of `weight`: the lock taken first,
    scripts/sdlc.py:5875:    """`machine_pool.py`'s `_note_cause()`: rewrite ticket `token` with why it waits (`slots` or
    scripts/sdlc.py:5883:    """Rewrite ticket `token` with `fields` over it, everything else as written: `machine_pool.py`'s

### Call 78

Command:
    git grep -n "patch_round\.py\|\"patch_round\"\|'patch_round'" -- scripts/board.py scripts/retro.py scripts/run_records.py AGENTS.md | head
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 79

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 814 2>&1 | tail -40
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 71.775 tests/test_release_pull_request.py
    remote-gate-time 3.663 tests/test_release_units.py
    remote-gate-time 6.260 tests/test_resolve.py
    remote-gate-time 16.673 tests/test_round_gate.py
    remote-gate-time 0.077 tests/test_run_records.py
    remote-gate-time 19.932 tests/test_sdlc.py
    remote-gate-time 2.244 tests/test_stalled.py
    remote-gate-time 5.365 tests/test_supervisor.py
    remote-gate-time 16.088 tests/test_train_lifecycle.py
    remote-gate-time 9.425 tests/test_trial.py
    remote-gate-time 15.109 tests/test_windows.py
    remote-gate-time 2.689 tests/test_worktree_lock.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_function_heat.py::test_heat_reads_every_factory_module - AssertionError: ['plugins/factory/scripts/round_edits.py']
    FAILED tests/test_round_gate.py::test_every_load_of_a_left_out_file_is_named - AssertionError: assert {'tests/test_....py': [], ...} == {'tests/test_....py': [], ...}
    FAILED tests/test_windows.py::test_every_script_is_a_windows_script - AssertionError: ['round_edits.py']
    FAILED tests/test_windows.py::test_every_factory_script_is_checked_for_windows - AssertionError: SCRIPTS lacks ['round_edits.py']
    FAILED tests/test_land_base.py::test_ship_args_and_the_fix_share_one_untracked_list - TypeError: _ship_args() missing 1 required positional argument: 'owners'
    Remote gate red (red at gate (4): pytest, gate (1): pytest): run 53094096371

### Call 80

Command:
    grep -n "def test_heat_reads_every_factory_module" -A15 tests/test_function_heat.py; grep -n "patch_round" tests/test_function_heat.py scripts/*.py | head; grep -n "patch_round.py" tests/test_windows.py; grep -n "def test_ship_args_and_the_fix_share_one_untracked_list" -A25 tests/test_land_base.py | grep -n "_ship_args"
Exit: 0
Stages: 0 0
Output:
    179:def test_heat_reads_every_factory_module() -> None:
    180-    """299: every module split out of `factory.py` stays in the retrospective's heat indicator."""
    181-    found = {
    182-        p.relative_to(ROOT).as_posix()
    183-        for p in (ROOT / "plugins" / "factory" / "scripts").glob("*.py")
    184-    }
    185-    assert not found - set(heat.FILES), sorted(found - set(heat.FILES))
    scripts/board.py:1474:    `patch_rounds` while it runs, at `test` or on a change a train put back at `shipped`, its live
    scripts/board.py:1478:    rows = entry.get("patch_rounds") or []
    scripts/run_records.py:2090:def patch_round_rows(
    scripts/run_records.py:2264:    (`patch_round_rows()`, 516), the approver's decision, the ledger, the cost, the last
    scripts/run_records.py:2329:        "patch_rounds": patch_round_rows(folder, ledger, unrun),
    scripts/run_records.py:2340:        "land_rounds": [], "unbuilt": [], "patch": None, "patch_rounds": [],
    55:    REPO / "plugins" / "factory" / "scripts" / "patch_round.py",
    1:3147:def test_ship_args_and_the_fix_share_one_untracked_list(tmp_path) -> None:
    2:3148-    """298 R7 (2026-12-04-37), 515 R3: `_ship_args()` adds exactly the untracked files
    15:3161-    args, why, _ = factory.landing._ship_args(tree, folder)

### Call 81

Command:
    grep -rn "heat.FILES\|^FILES\b" tests/test_function_heat.py | head -3; grep -rln "patch_round.py" scripts/ .sdlc/*.toml tests/*.py | head; sed -n 45,62p tests/test_windows.py
Exit: 0
Output:
    tests/test_train.py
    tests/test_windows.py
        *sorted((REPO / "scripts" / "trackers").glob("*.py")),
        REPO / "plugins" / "factory" / "scripts" / "factory.py",
        REPO / "plugins" / "factory" / "scripts" / "landing.py",
        REPO / "plugins" / "factory" / "scripts" / "evidence.py",
        REPO / "plugins" / "factory" / "scripts" / "parking.py",
        REPO / "plugins" / "factory" / "scripts" / "holding.py",
        REPO / "plugins" / "factory" / "scripts" / "machine_pool.py",
        REPO / "plugins" / "factory" / "scripts" / "run_state.py",
        REPO / "plugins" / "factory" / "scripts" / "autopilot.py",
        REPO / "plugins" / "factory" / "scripts" / "train.py",
        REPO / "plugins" / "factory" / "scripts" / "patch_round.py",
        REPO / "plugins" / "factory" / "scripts" / "tuning.py",
        REPO / "plugins" / "factory" / "scripts" / "trial.py",
        # This repo's own retro indicators and evidence, which the retrospective runs on Windows as
        # anywhere.
        REPO / ".sdlc" / "function-heat.py",
        REPO / ".sdlc" / "comment-health.py",
        REPO / ".sdlc" / "evidence.py",

### Call 82

Command:
    grep -n "patch_round.py" .sdlc/function-heat.py tests/round_gate.py tests/test_board.py tests/test_train.py; grep -n "def test_every_load_of_a_left_out_file_is_named" -B3 -A30 tests/test_round_gate.py | head -50
Exit: 0
Stages: 0 0
Output:
    614-    }
    615-    assert unnamed == {path: [] for path in round_gate.TRIGGERS}
    616-    assert "scripts/retro.py" in loads(ROOT / "tests/test_retro.py")
    617-    assert "plugins/factory/scripts/landing.py" in loads(ROOT / "tests/test_train.py")
    618-    assert "tests/train_driver.py" in loads(ROOT / "tests/test_land.py")
    619-
    620-
    621-def test_the_load_scan_can_fail(tmp_path) -> None:
    622-    """The scan (`impact_map.loads()`, which the impact map's builder runs too, 657) finds each
    623-    kind of load: a helper imported from `tests/` (and what a followed one imports, never an
    624-    unfollowed one's), a script named by its path, and a script's module reached by attribute."""
    625-    (tmp_path / "helper_a.py").write_text("from helper_b import x\nfactory.parking\n", "utf-8")
    626-    (tmp_path / "helper_b.py").write_text("sdlc.metrics\n", encoding="utf-8")
    627-    sample = tmp_path / "test_sample.py"
    628-    sample.write_text(
    629-        "import helper_a\n"
    630-        'mod = _load("x", ROOT / "plugins" / "factory" / "scripts" / "factory.py")\n'
    631-        "def test_x():\n"
    632-        "    sdlc.closing.cmd_close\n",
    633-        encoding="utf-8",

### Call 83

Command:
    sed -n 1,140p tests/round_gate.py | grep -n "patch_round\|train.py\|landing.py\|UNTRIGGERED\|TRIGGERS\|test_land_base\|test_train_patch\|test_modules" | head -40; uv run --group dev pytest -q -p no:randomly tests/test_round_gate.py::test_every_load_of_a_left_out_file_is_named 2>&1 | grep -E "^E " | head -10
Exit: 0
Stages: 1 0 0
Output:
    5:passing pytest `--round` (`conftest.py`). Under it the `tmp_path` tests of each file in `TRIGGERS`
    26:    "plugins/factory/scripts/landing.py",
    27:    "plugins/factory/scripts/train.py",
    33:TRIGGERS: dict[str, tuple[str, ...]] = {
    48:            "test_train_patch",
    54:        for name in ("test_land", "test_land_question", "test_land_checks", "test_land_base")
    67:UNTRIGGERED: dict[str, str] = {
    81:    "plugins/factory/scripts/patch_round.py": (
    82:        "tested by test_patch_round.py; the landing's full gate runs the rest"
    84:    "tests/test_nothing_local.py": "test_land_base.py borrows its scan; it runs every round itself",
    89:    """The files in `TRIGGERS` none of whose triggers is a line of `changed`, sorted: every one
    94:    return sorted(path for path, triggers in TRIGGERS.items() if paths.isdisjoint(triggers))
    E       AssertionError: assert {'tests/test_....py': [], ...} == {'tests/test_....py': [], ...}
    E
    E         Omitting 11 identical items, use -vv to show
    E         Differing items:
    E         {'tests/test_land_base.py': ['plugins/factory/scripts/round_edits.py']} != {'tests/test_land_base.py': []}
    E         Use -v to get more diff

### Call 84

Command:
    sed -n 1,90p tests/round_gate.py
Exit: 0
Output:
        "tests/intents.py": "intent text shared by the factory tests",
        "tests/uv_run.py": "the `uv run --script` helper shared by the suite",
        "scripts/closing.py": "close's own: test_close_lock.py's trigger, tested by the close tests",
        "scripts/run_records.py": "the one reader of a run's records, loaded by both scripts",
        "scripts/metrics.py": "tested by test_metrics.py",
        "scripts/retro.py": "test_retro.py's trigger; test_land.py only empties a cache of it",
        "plugins/factory/scripts/evidence.py": "tested by test_evidence.py",
        "plugins/factory/scripts/holding.py": "tested by test_holding.py",
        "plugins/factory/scripts/parking.py": "tested by test_factory_park.py",
        "plugins/factory/scripts/machine_pool.py": "tested by test_machine.py and test_gate_queue.py",
        "plugins/factory/scripts/patch_round.py": (
            "tested by test_patch_round.py; the landing's full gate runs the rest"
        ),
        "tests/test_nothing_local.py": "test_land_base.py borrows its scan; it runs every round itself",
    }


    def left_out(changed: str | None) -> list[str]:
        """The files in `TRIGGERS` none of whose triggers is a line of `changed`, sorted: every one
        when nothing changed, and none when `changed` is None, no `SDLC_CHANGED` at all."""

### Call 85

Command:
    sed -n 40,50p .sdlc/function-heat.py; sed -n 3147,3170p tests/test_land_base.py
Exit: 0
Output:
        change folder's own (502 R12)."""
        tree, folder = _ignoring_base(tmp_path)
        (folder / "build").mkdir(parents=True)
        (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8")
        for name in ("new.txt", "debug.log"):
            (tree / name).write_text("x\n", encoding="utf-8")
        factory.snapshot_path(folder, 1).write_text("abc  new.txt\n", encoding="utf-8")
        every = factory.landing.untracked_outside(factory.landing._status_entries(tree), tree, folder)
        ignored = factory.landing._base_ignored(tree, every)
        assert sorted(every) == ["debug.log", "new.txt"] and ignored == {"debug.log"}, every
        args, why, _ = factory.landing._ship_args(tree, folder)
        assert why is None, why
        adds = [a for a in args if a.startswith("--add=")]
        assert adds == [f"--add={p}" for p in every if p not in ignored], args
        assert [a for a in args if a.startswith("--leave=")] == [f"--leave={p}" for p in ignored], args


    def test_a_conflict_marker_is_matched_only_as_a_whole_line() -> None:
        """108: both resolves refuse a file only for a marker git writes, a whole line. Each script's
        own source and a register quoting the run mid-line (bug 51's wording, and the check the

### Call 86

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, old, new):
        p = Path(path); s = p.read_text()
        assert s.count(old) == 1, (path, old)
        p.write_text(s.replace(old, new))
    rep(".sdlc/function-heat.py", '''    "plugins/factory/scripts/patch_round.py",
    ''', '''    "plugins/factory/scripts/patch_round.py",
        "plugins/factory/scripts/round_edits.py",
    ''')
    rep("tests/test_windows.py", '''    REPO / "plugins" / "factory" / "scripts" / "patch_round.py",
    ''', '''    REPO / "plugins" / "factory" / "scripts" / "patch_round.py",
        REPO / "plugins" / "factory" / "scripts" / "round_edits.py",
    ''')
    rep("tests/round_gate.py", '''    "plugins/factory/scripts/train.py",
        "tests/in_process.py",''', '''    "plugins/factory/scripts/train.py",
        "plugins/factory/scripts/round_edits.py",
        "tests/in_process.py",''')
    rep("tests/test_land_base.py", '''    args, why, _ = factory.landing._ship_args(tree, folder)
        assert why is None, why''', '''    args, why, _ = factory.landing._ship_args(tree, folder, {"owned": {}, "after": {}})
        assert why is None, why''')
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_function_heat.py tests/test_round_gate.py tests/test_windows.py "tests/test_land_base.py::test_ship_args_and_the_fix_share_one_untracked_list" 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_function_heat.py::test_this_repos_rows_stay_under_the_evidence_limit
    1 failed, 543 passed in 18.67s

### Call 87

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_function_heat.py::test_this_repos_rows_stay_under_the_evidence_limit 2>&1 | grep -E "^E " | head; sed -n 1,39p .sdlc/function-heat.py | grep -n "TOP\|LIMIT\|limit" ; sed -n 50,60p .sdlc/function-heat.py
Exit: 0
Output:
    E       assert (20961 + 1) < 20000
    E        +  where 20961 = len('{"name": "scripts/sdlc.py::_grep_names_a_revision", "value": 1000000, "unit": "commits"}\n{"name": "scripts/sdlc.py::...0, "unit": "commits"}\n{"name": "plugins/factory/scripts/trial.py::vouched_record", "valu
    E        +  and   20000 = retro.EVIDENCE_LIMIT
    ]
    # Each file's top, cut so every file's rows at their widest stay under the retrospective's
    # `EVIDENCE_LIMIT` (pinned by `tests/test_function_heat.py`).
    TOP = 7
    DEFAULT_BASE = "main"
    RETRO_RE = re.compile(r"^Retrospective (\d{4}-\d{2}-\d{2})$")
    # A `--line-porcelain` header: the commit, its line in that commit, and the line in the file.
    HEADER_RE = re.compile(r"^([0-9a-f]{40}) \d+ (\d+)")


    def _git(root: Path, *args: str) -> str | None:

### Call 88

Command:
    git grep -n "TOP\b\|top 7\|seven" -- .sdlc/function-heat.py tests/test_function_heat.py docs/ .sdlc/*.md | head; git log --oneline -S"TOP = " -- .sdlc/function-heat.py | head -5
Exit: 0
Stages: 0 0
Output:
    .sdlc/function-heat.py:53:TOP = 7
    .sdlc/function-heat.py:173:def rank(rows: list[dict], top: int = TOP) -> list[dict]:
    docs/CONTRIBUTING.md:350:macOS every file event goes through `fseventsd`, which can grow to gigabytes and stall the
    docs/CONTRIBUTING.md:363:  Spotlight off: an empty `.fseventsd/no_log` at its root (`mkdir /Volumes/Scratch/.fseventsd &&
    docs/CONTRIBUTING.md:364:  touch /Volumes/Scratch/.fseventsd/no_log`, then unmount and mount it again) and
    docs/REFERENCE.md:2979:when the window spans fewer than seven days, where a day's changes would read as a week's), `cost`
    tests/test_function_heat.py:152:    by_file = {path: sorted(rows, key=lambda r: -len(r["name"]))[: heat.TOP]
    tests/test_function_heat.py:155:    assert len(text.splitlines()) == 2 * heat.TOP * len(heat.FILES)
    bc7122a0 Retro sees which functions are hotspots

### Call 89

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_function_heat.py 2>&1 | tail -2; git grep -n "function-heat\|_ship_args(" -- tests/ scripts/ plugins/ | grep -v "def _ship_args" | grep "_ship_args(" 
Exit: 0
Stages: 0 0 0
Output:
    ...........                                                              [100%]
    11 passed in 0.86s
    plugins/factory/scripts/landing.py:3549:        flags, why, plain = _ship_args(root, folder, owners)
    plugins/factory/scripts/landing.py:3602:        flags, why, plain = _ship_args(root, folder, factory.round_edits.round_owners(root, folder))
    plugins/factory/scripts/landing.py:4931:    (`_ship_args()`, `_amend_record()`, `_amend_patch()`) passes the change's own folder, since it
    tests/test_land_base.py:3148:    """298 R7 (2026-12-04-37), 515 R3: `_ship_args()` adds exactly the untracked files
    tests/test_land_base.py:3161:    args, why, _ = factory.landing._ship_args(tree, folder, {"owned": {}, "after": {}})
    tests/test_train_loop.py:485:    (`_ship_args()`) reads `eject` while the file is there; removed, the reading names `commit`

### Call 90

Command:
    sed -n 4928,4934p plugins/factory/scripts/landing.py
Exit: 0
Output:
        `own` and `STATE_FILES`, those the base branch ignores included (515 R1): the one reader of
        both. The folder is named by its resolved path, so a worktree reached through a symlink still
        leaves it out. Each caller names its exemption, and the two differ on purpose. The landing
        (`_ship_args()`, `_amend_record()`, `_amend_patch()`) passes the change's own folder, since it
        decides what this change's commit may take: a file in another change's folder is a stray,
        refused by name. The build gate passes `.sdlc/work` whole, since its `Untracked:` count says
        whether a check reading git's index ran blind to a code path, and leaves out every change

### Call 91

Command:
    sed -n 4926,4940p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def untracked_outside(entries: list[tuple[str, str]], root: Path, own: Path) -> list[str]:
        """Every untracked path in `_status_entries()`'s `entries` for checkout `root` outside folder
        `own` and `STATE_FILES`, those the base branch ignores included (515 R1): the one reader of
        both. The folder is named by its resolved path, so a worktree reached through a symlink still
        leaves it out. Each caller names its exemption, and the two differ on purpose. The landing
        (`_ship_args()`, `_amend_record()`, `round_edits.unmade_edits()`) passes the change's own
        folder, since it
        decides what this change's commit may take: a file in another change's folder is a stray,
        refused by name. The build gate passes `.sdlc/work` whole, since its `Untracked:` count says
        whether a check reading git's index ran blind to a code path, and leaves out every change
        folder as `SDLC_CHANGED` does (`_changed_with_fork()`)."""
        rel = own.resolve().relative_to(root.resolve()).as_posix() + "/"
        state = {f".sdlc/{name}" for name in STATE_FILES}
        return [p for xy, p in entries if xy == "??" and not p.startswith(rel) and p not in state]

### Call 92

Command:
    uv run --group dev ruff format plugins/ tests/ .sdlc/function-heat.py && uv run --group dev ruff check . | tail -2 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 814 2>&1 | tail -12
Exit: 0
Stages: 0 0
Output:
    317 files left unchanged
    All checks passed!
    Plugin directory checks for <path-to-clone>/.claude/worktrees/814-one-reading-of-who-made-each-edit/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 93

Command:
    ls .sdlc/work/814-one-reading-of-who-made-each-edit/build/ 2>/dev/null; ls -t .sdlc/work/814-one-reading-of-who-made-each-edit/runs/ | head
Exit: 0
Stages: 0 0
Output:
    owed.md
    machine-use.jsonl
    machine-waits.jsonl
    builder.sessions
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    costs.jsonl
    spec-writer.sessions

### Call 94

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 814 2>&1 | head -20
Exit: 0
Stages: 0 0
Output:
    814-one-reading-of-who-made-each-edit: this code already passed an earlier check (2027-01-01T05:43:23Z), which the round's snapshot takes as its gate; nothing ran

### Call 95

Command:
    git log --oneline -1 && git status --short && git diff --cached --stat | tail -1
Exit: 0
Stages: 0 0
Output:
    29c46cf3 Retrospective 2027-01-01
     M .sdlc/config.toml
     M .sdlc/function-heat.py
     M docs/CONTRIBUTING.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/scripts/train.py
     M tests/round_gate.py
     M tests/test_land.py
     M tests/test_land_base.py
     M tests/test_modules.py
     M tests/test_stage_lifecycle.py
     M tests/test_train_patch.py
     M tests/test_windows.py
    ?? .sdlc/work/
    ?? plugins/factory/scripts/round_edits.py

