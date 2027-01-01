# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5869ab94-6bdc-46c4-a365-fd83f4a95c28
Task: build

### Call 1

Command:
    ls .sdlc/work/835-landing-takes-only-what-was-asked && cat .sdlc/work/835-landing-takes-only-what-was-asked/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    1. **One reading of the batch.** Take the comparison `way_refusal()` makes between the changes named
       and the record's `batch` into one helper, and use it for both. In `_train_begin()`, for
       `--by person`, refuse after `way_refusal()` and before the pull when a change isn't covered, or
       there is no record. A missing record refuses, as it does for `--way direct` today. The landing
       skill always records its question first, so this stops only a landing started by hand or after
       the record failed to write, and asking again fixes both.
    2. **Rewrite a person's earlier signals too.** `_relanded_by_person()` also matches `by=person`. It
       amends only when the text would change, since close runs it again on a rerun. This replaces the
       last sentence of 817's R6, that `signals=` is never rewritten where `by=` isn't. A change retaken
       by an `auto` or `autopilot` train keeps its earlier line, as now.
    3. **Tests.** Begin with a change outside the batch, with a subset of it, with no record, and with an
       unreadable one. The cases in `test_begin_by_person_records_the_kinds_its_question_showed` that
       expect a begin with no covering record become refusals. A person, put back, person landing ends
       with the second landing's signals, and a second run makes no new commit.
    4. **Docs.** One sentence each in the factory README and the land skill on the refusal, and in
       REFERENCE.md on a relanded change's `signals=`.
    ?? .sdlc/work/
    3dcb5903b Close 817-a-landing-records-what-made-it-ask
    700b96ee4 A landing records what made it ask, and drops the git reads it never uses
    1c8807811 Close 818-retro-skill-says-only-what-misleads

### Call 2

Command:
    grep -n "def way_refusal\|def _train_begin\|read_shown\|def _relanded_by_person" -r plugins/factory/scripts/*.py | head -40
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:1058:def read_shown(root: Path) -> tuple[dict | None, str | None]:
    plugins/factory/scripts/landing.py:2636:    record, said = read_shown(root)
    plugins/factory/scripts/landing.py:3470:    `record` (`read_shown()`, the landing's last question) never showed as an item under the
    plugins/factory/scripts/landing.py:3560:    if at_test and (why := cases_unseen(root, folder, read_shown(root)[0], pre)):
    plugins/factory/scripts/landing.py:4920:def _relanded_by_person(root: Path, folder: Path) -> str | None:
    plugins/factory/scripts/train.py:870:def _train_begin(
    plugins/factory/scripts/train.py:923:    shown = factory.landing.read_shown(main)[0]
    plugins/factory/scripts/train.py:1037:    one `record` (`landing.read_shown()`) holds for it, a missing record, entry or hash reading as
    plugins/factory/scripts/train.py:1063:def way_refusal(main: Path, idents: list[str], by: str) -> str | None:
    plugins/factory/scripts/train.py:1076:    record = factory.landing.read_shown(main)[0] or {}
    plugins/factory/scripts/train.py:1259:    refusal. By `person`, the `kinds` of its entry in `shown` (`landing.read_shown()`), a missing

### Call 3

Command:
    sed -n 860,1110p plugins/factory/scripts/train.py && sed -n 1040,1100p plugins/factory/scripts/landing.py && sed -n 4900,4990p plugins/factory/scripts/landing.py
Exit: 0
Output:
    # How a landed change was gated (484 R11), the last field of its `Sdlc-Landed` line.
    GATE_KINDS = ("full", "reused", "rest", "train", "pr", "none")
    GATE_FIELD_RE = re.compile(r" gate=\S*")


    def _attempt_kind(exit_: str | None, scope: str | None) -> str:
        """A change's own covering attempt as a `gate=` kind: `reused` for a reused PASS, `rest` for
        a `land_rest` run, else `full` (484 R11)."""
        return "reused" if exit_ == "reused" else "rest" if scope == "land_rest" else "full"


    def gate_kind(root: Path, folder: Path) -> str | None:
        """How change `folder`'s landing was gated (484 R11), from the passing attempt that covers it:
        in a train, the newest PASS among the gates it took part in (`_train_took_part()`), `train`
        when that one is on a later change's commit; outside one, the newest PASS in its own
        `build/land-<n>.gate.md`. With none, `none` when the base branch names no `[commands] check`
        (asked only then, 326), else None: no covering attempt to read. Where the pull requests' named
        checks are the gate (`pr_gated()`), `pr`, whatever covered it at the tip (708 R11)."""

### Call 4

Command:
    grep -n "begin_by_person_records_the_kinds\|def _shown\|LAND_SHOWN\|def _record_shown\|def _asked" tests/*.py | head -40; grep -ln '"person"' tests/*.py | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_land_base.py
    tests/test_land_checks.py
    tests/test_land_direct_train.py
    tests/test_land_pr.py
    tests/test_land_question.py
    tests/test_land.py
    tests/test_metrics.py
    tests/test_modules.py
    tests/test_patch_round.py
    tests/test_prompts.py
    tests/test_pull_request.py
    tests/test_release.py
    tests/test_retro.py
    tests/test_stage_lifecycle.py
    tests/test_stalled.py
    tests/test_status.py
    tests/test_supervisor.py
    tests/test_train_gate.py
    tests/test_train_lifecycle.py
    tests/test_train_loop.py

### Call 5

Command:
    sed -n 1,140p tests/test_train.py; sed -n 400,560p tests/test_train.py
Exit: 0
Output:
        )  # fmt: skip
        assert code == 1 and "--by autopilot" in out["refusals"][0], out
        assert not _state_file(root).exists()


    @needs_uv
    def test_train_begin_and_end_are_logged(tmp_path, capsys) -> None:
        """308 R4: `train --begin` appends its `began` to the train log in the git common dir, and
        the train's end, `--stop` or `done` (each removes the state through `write_train(.., None)`),
        appends `began` and `ended`; core reads the log with `run_records.train_spans()`, a begin
        with no end open until the close."""
        root, trees = _three(tmp_path)
        log = _state_file(root).parent / factory.run_records.TRAIN_LOG
        _begin(root, capsys, "auto", trees[0].name)
        [begun] = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]
        assert set(begun) == {"began"}, begun
        code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
        assert code == 0 and out["state"] == "stopped", out
        rows = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]
        assert rows[1]["began"] == begun["began"] and set(rows[1]) == {"began", "ended"}, rows

### Call 6

Command:
    grep -n "def \|person\|LAND_SHOWN\|shown" tests/land_helpers.py | head -80
Exit: 0
Stages: 0 0
Output:
    116:    def fake(args: list[str], cwd: Path, **kw):
    134:def _entry(name: str, **parts) -> dict:
    142:def _hook(root: Path, says: str | None) -> None:
    175:def _gated(tmp_path: Path) -> Path:
    185:def _verdict(role: str, verdict: str = "PASS", changes: tuple[str, ...] = ()) -> str:
    193:def _named(name: str, command: str, why: str = "") -> str:
    198:def _forge(path: Path, head: str, build: str) -> None:
    217:def _nit(folder: Path, role: str, *nits: str) -> None:
    223:def _train(root: Path, capsys, trees: list[Path], by: str = "auto") -> None:
    224:    """Begin a train over `trees`' changes, unless one is under way, by the person once the
    228:    if by == "person":
    234:def _stack(root: Path, tree: Path, capsys, by: str = "auto") -> dict:
    272:def _resolving(tmp_path: Path, capsys, edit: tuple[str, str]) -> tuple[Path, Path]:
    307:def _landing(tmp_path: Path, capsys, config: str | None = None) -> tuple[Path, Path]:
    323:def _replies(
    331:    def fake(argv: list[str], cwd: Path):
    339:def _move(root: Path, n: int) -> None:
    346:def _pass_behaviour(folder: Path, n: int) -> None:
    353:def _land_step(folder: Path) -> dict | None:
    362:def _sets(tree: Path, text: str) -> None:

### Call 7

Command:
    sed -n 220,240p tests/land_helpers.py; grep -n "def _begin" -A25 tests/train_helpers.py
Exit: 0
Output:
    178-    code, out = _run(capsys, factory.train.cmd_train, root, begin=names, by=by)
    179-    assert code == 0 and out["state"] == "begun", out
    180-    return out
    181-
    182-
    183-def _keeping(name: str):
    184-    """Stand-ins for a landing round in which change `name`'s behaviour check asks for a change
    185-    and the arbiter keeps it; every other reply passes."""
    186-
    187-    def review(folder: Path, n: int, role: str) -> None:
    188-        asks = folder.name == name and role == "behaviour"
    189-        text = verdict(factory, role, "CHANGES", ("bb.txt:1: say more",)) if asks else None
    190-        text = text or verdict(factory, role)
    191-        (folder / "reviews" / f"land-{n}" / f"{role}.md").write_text(text, encoding="utf-8")
    192-        _recorded(folder / "reviews" / f"land-{n}" / f"{role}.md")
    193-
    194-    def arbitrate(folder: Path, found: dict) -> None:
    195-        verified(factory, folder, found["round"], kept=asked(found))
    196-
    197-    return review, arbitrate

### Call 8

Command:
    grep -n "def ask_first" -A30 tests/train_driver.py
Exit: 0
Output:
    39-
    40-
    41-def folder_of(tree: Path) -> Path:
    42-    return tree / ".sdlc" / "work" / tree.name
    43-
    44-
    45-def verdict(factory, role: str, says: str = "PASS", changes: tuple[str, ...] = ()) -> str:
    46-    """A reviewer's reply: its verdict, its changes, and `## Evidence` for a role that runs the
    47-    change."""
    48-    lines = [f"VERDICT: {says}", *(f"- CHANGE: {c}" for c in changes)]
    49-    evidence = (
    50-        "\n## Evidence\n$ true\nexit: 0\n" if role in factory.evidence.RUNS_THE_CHANGE else ""
    51-    )
    52-    return "\n".join(lines) + "\n" + evidence
    53-
    54-
    55-def verified(factory, folder: Path, n: int, kept=(), dropped=()) -> None:
    56-    """The arbiter's answers, each `<role>: <change>` as the reviewer asked it."""
    57-    lines = [f"- KEPT: {c}" for c in kept] + [f"- DROPPED: {c}" for c in dropped]
    58-    (folder / "reviews" / f"land-{n}" / factory.run_records.VERIFIED).write_text(

### Call 9

Command:
    grep -rn "relanded" tests/*.py | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_train.py:1478:    root: Path, folder: Path, by: str, relanded: bool, signals: list[str] | None = None
    tests/test_train.py:1480:    mine = {"worktree": str(root), "relanded": relanded, "signals": signals}
    tests/test_train.py:1485:def test_only_the_persons_train_records_a_relanded_landing_as_theirs(tmp_path) -> None:
    tests/test_train.py:1486:    """311 D2: `_relanded_by_person()` rewrites `by=` and, 817 R6, `signals=` from this train's
    tests/test_train.py:1491:    for n, (by, relanded) in enumerate((("auto", True), ("autopilot", True), ("person", False))):
    tests/test_train.py:1493:        _train_of(root, folder, by, relanded)
    tests/test_train.py:1495:        assert L._relanded_by_person(root, folder) is None
    tests/test_train.py:1496:        assert _git(root, "log", "-1", "--format=%B") == before, (by, relanded)
    tests/test_train.py:1501:    assert L._relanded_by_person(root, folder) is None
    tests/test_train.py:1506:    assert L._relanded_by_person(root, folder) is None
    tests/test_train.py:1511:    assert L._relanded_by_person(root, folder) is None
    tests/test_train.py:1520:def test_a_relanded_close_never_commits_a_staged_stray(tmp_path, capsys) -> None:
    tests/test_train.py:1521:    """311 D2: a file staged outside the change's folder before `land --close` of a relanded
    tests/test_train.py:1529:    assert factory.read_train(root)["changes"][tree.name]["relanded"] is True
    tests/test_train_lifecycle.py:481:# ---------------------------------------------------------------- a relanded change's kinds (817)
    tests/test_train_lifecycle.py:484:def test_a_relanded_change_records_the_kinds_the_persons_question_showed(tmp_path, capsys) -> None:
    tests/test_train_lifecycle.py:503:    assert factory.read_train(root)["changes"][name]["relanded"] is True
    tests/test_train_lifecycle.py:549:        "impact": "major", "findings": ["D1"], "settled": ["D2"], "relanded": True,
    tests/test_train_lifecycle.py:686:    "landing._relanded_by_person": (
    tests/test_train_lifecycle.py:688:            factory.landing._relanded_by_person(root, _folder(root)),

### Call 10

Command:
    sed -n 1460,1520p tests/test_train.py; sed -n 481,530p tests/test_train_lifecycle.py; sed -n 1945,1975p tests/test_land.py
Exit: 0
Output:
        `signals=` written before it (817 R6)."""
        root, folder = _landing_commit(tmp_path)
        mine = {"relanded": True, "signals": ["checks"]}
        state = {"base": "main", "by": "person", "changes": {"001-aa": mine}}
        gates = [{"change": "002-bb", "verdict": "PASS", "exit": "0", "scope": "full"}]
        monkeypatch.setattr(factory.train, "train_names",
                            lambda root, folder: (state, state["changes"]["001-aa"]))  # fmt: skip
        monkeypatch.setattr(factory.train, "_train_took_part", lambda root, state, name: gates)
        assert factory.landing._landed_gate(root, folder) is None
        assert _landed_line(root) == "Sdlc-Landed: by=auto impact=minor gate=train"
        gates.append({"change": "001-aa", "verdict": "PASS", "exit": "reused", "scope": "full"})
        gates.append({"change": "002-bb", "verdict": "FAIL", "exit": "1", "scope": "full"})
        assert factory.landing._landed_gate(root, folder) is None
        assert _landed_line(root) == "Sdlc-Landed: by=auto impact=minor gate=reused", "replaced"
        assert factory.landing._relanded_by_person(root, folder) is None
        kept = "Sdlc-Landed: by=person impact=minor signals=checks gate=reused"
        assert _landed_line(root) == kept, "kept"


    # A bisected prefix's PASS on the change's own stacked commit (564): it settles the bisect alone.

### Call 11

Command:
    sed -n 1520,1560p tests/test_train.py; grep -n "def _three" -A25 tests/train_helpers.py
Exit: 0
Output:
    213-    slugs = ("aa", "bb", "cc")[:n]
    214-    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in slugs]
    215-    return root, trees
    216-
    217-
    218-def _first_parent(root: Path) -> list[str]:
    219-    return _git(root, "log", "--first-parent", "--format=%s", "main").splitlines()
    220-
    221-
    222-def _state_file(root: Path) -> Path:
    223-    common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    224-    return Path(common) / factory.run_records.TRAIN_STATE
    225-
    226-
    227-def _gate_attempts(root: Path, rev: str, name: str) -> list[dict]:
    228-    """Every gate attempt in change `name`'s `build/land-*.gate.md` files as commit `rev` holds
    229-    them, oldest file first."""
    230-    rel = f".sdlc/work/{name}/build"
    231-    listed = _git(root, "ls-tree", "--name-only", rev, "--", rel + "/") or ""
    232-    found: list[dict] = []

### Call 12

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_train.py"); s=p.read_text()
    old='''        ("nothing", [], None),
            (None, None, "SIGNALS_NO_RECORD"),
            ("{not json", None, "SIGNALS_NO_RECORD"),
            ("other", None, "SIGNALS_NO_RECORD"),
            ("bare", None, "SIGNALS_NO_RECORD"),'''
    new='''        ("nothing", [], None),
            ("bare", None, "SIGNALS_NO_RECORD"),'''
    assert old in s; s=s.replace(old,new)
    old='''    `kinds`, and `signals: null` with one fixed why where the record is missing, won't read, has
        no entry for the change, has no `kinds`, or names a word outside `SIGNAL_KINDS`: never a
        refusal."""
        root, trees = _three(tmp_path, n=1)
        name = trees[0].name
        texts = {
            "kinds": _shown_of(name, kinds=["finding", "checks"]),
            "nothing": _shown_of(name, kinds=[]),
            "other": _shown_of("009-other", kinds=["finding"]),
            "bare": _shown_of(name),'''
    new='''    `kinds`, and `signals: null` with one fixed why where its entry has no `kinds` or names a
        word outside `SIGNAL_KINDS`: never a refusal. A record that is missing, won't read or doesn't
        cover the change is `test_begin_by_person_refuses_a_change_its_question_didnt_cover`'s (835)."""
        root, trees = _three(tmp_path, n=1)
        name = trees[0].name
        texts = {
            "kinds": _shown_of(name, kinds=["finding", "checks"]),
            "nothing": _shown_of(name, kinds=[]),
            "bare": _shown_of(name),'''
    assert old in s; s=s.replace(old,new)
    anchor='''@needs_uv
    def test_begin_by_autopilot_records_the_kinds_the_loop_passed('''
    add='''def _batch_of(*names: str) -> str:
        """A record whose last question asked `names` together, each with a plain entry."""
        changes = {n: {"asked": ASKED_AT, "lines": [n]} for n in names}
        return json.dumps({"asked": ASKED_AT, "batch": list(names), "changes": changes})


    @needs_uv
    @pytest.mark.parametrize(
        "record, named",
        [
            ("second", ["001"]),
            (None, ["001", "002"]),
            ("{not json", ["001", "002"]),
            ("shapeless", ["001", "002"]),
        ],
    )
    def test_begin_by_person_refuses_a_change_its_question_didnt_cover(
        tmp_path, capsys, monkeypatch, record, named
    ) -> None:
        """835: `--begin --by person` refuses when a change named isn't in the last landing
        question's `batch`, naming each such change and `/sdlc-factory:land`, or when no record of a
        question reads: before the base is pulled, and with no state written."""
        root, trees = _three(tmp_path, n=2)
        texts = {"second": _batch_of(trees[1].name), "shapeless": json.dumps({"batch": "all"})}
        _shown_record(root, texts.get(record, record))
        pulled: list[Path] = []
        monkeypatch.setattr(factory.train, "_begin_pull", lambda main: pulled.append(main) or {})
        monkeypatch.setattr(factory.landing, "through_pr", lambda main: True)
        code, out = _run(capsys, factory.train.cmd_train, root, begin=["001", "002"], by="person")
        assert code == 1, out
        [why] = out["refusals"]
        assert "/sdlc-factory:land" in why, why
        assert [n for n in ("001", "002") if n in why] == named, why
        assert not _state_file(root).exists() and not pulled


    @needs_uv
    def test_begin_by_person_takes_part_of_its_questions_batch(tmp_path, capsys) -> None:
        """835: a person's train may begin with part of the batch its question asked about (`leave
        one out`), and `--by auto` begins with no record of a question at all."""
        root, trees = _three(tmp_path, n=2)
        _shown_record(root, _batch_of(trees[0].name, trees[1].name))
        code, out = _run(capsys, factory.train.cmd_train, root, begin=["002"], by="person")
        assert (code, out["state"], out["order"]) == (0, "begun", [trees[1].name]), out
        factory.train.write_train(root, None)
        _shown_record(root, None)
        code, out = _run(capsys, factory.train.cmd_train, root, begin=["001"], by="auto")
        assert (code, out["state"]) == (0, "begun"), out


    '''
    assert anchor in s; s=s.replace(anchor, add+anchor)
    old='''    assert _git(root, "log", "-1", "--format=%B") == after, "once"
        line = "Sdlc-Landed: by=autopilot signals=sensitive gate=full"'''
    new='''    assert _git(root, "log", "-1", "--format=%B") == after, "once"
        line = "Sdlc-Landed: by=person impact=minor signals=open gate=full"
        root, folder = _landed_alone(tmp_path / "again", line)
        _train_of(root, folder, "person", True, ["checks"])
        assert L._relanded_by_person(root, folder) is None
        after = _git(root, "log", "-1", "--format=%B")
        assert after.endswith("Sdlc-Landed: by=person impact=minor signals=checks gate=full"), after
        head = _git(root, "rev-parse", "HEAD")
        assert L._relanded_by_person(root, folder) is None
        assert _git(root, "rev-parse", "HEAD") == head, "835: a rerun makes no new commit"
        line = "Sdlc-Landed: by=autopilot signals=sensitive gate=full"'''
    assert old in s; s=s.replace(old,new)
    old='''    entry (an earlier one replaced, before any `gate=`; `unknown` and its why with no reading),
        nothing else, and only for a change already committed when a train the person began took it:
        never under an `auto` or `autopilot` train, nor for a change that train committed itself."""'''
    new='''    entry (an earlier one replaced, before any `gate=`; `unknown` and its why with no reading),
        nothing else, and only for a change already committed when a train the person began took it:
        never under an `auto` or `autopilot` train, nor for a change that train committed itself. An
        earlier person's `signals=` is rewritten too (835), amended only when the text changes."""'''
    assert old in s; s=s.replace(old,new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "didnt_cover or part_of_its_questions or relanded_landing_as_theirs or records_the_kinds_its_question" 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    E
    E         Refs #1
    E         Sdlc-Landed: by=person impact=minor signals=open gate=full
    E       assert False
    E        +  where False = <built-in method endswith of str object at 0x10a84e8b0>('Sdlc-Landed: by=person impact=minor signals=checks gate=full')
    E        +    where <built-in method endswith of str object at 0x10a84e8b0> = 'Alone\n\nIt does.\n\nRefs #1\nSdlc-Landed: by=person impact=minor signals=open gate=full'.endswith

    tests/test_train.py:1560: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_begin_by_person_refuses_a_change_its_question_didnt_cover[second-named0]
    FAILED tests/test_train.py::test_begin_by_person_refuses_a_change_its_question_didnt_cover[None-named1]
    FAILED tests/test_train.py::test_begin_by_person_refuses_a_change_its_question_didnt_cover[{not json-named2]
    FAILED tests/test_train.py::test_begin_by_person_refuses_a_change_its_question_didnt_cover[shapeless-named3]
    FAILED tests/test_train.py::test_only_the_persons_train_records_a_relanded_landing_as_theirs
    5 failed, 5 passed, 71 deselected in 2.97s

### Call 13

Command:
    uv run --group dev pytest -q tests/test_train.py -k "didnt_cover" 2>&1 | grep -E "^E " | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb'], 'by': 'person', 'base': 'main', ...}
    E       assert 0 == 1
    E       AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb'], 'by': 'person', 'base': 'main', ...}
    E       assert 0 == 1
    E       AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb'], 'by': 'person', 'base': 'main', ...}
    E       assert 0 == 1
    E       AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb'], 'by': 'person', 'base': 'main', ...}
    E       assert 0 == 1

### Call 14

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/train.py"); s=p.read_text()
    old='''    if way and (why := way_refusal(main, idents, by)):
            return factory.emit({"refusals": [why]}, 1)
    '''
    new='''    if way and (why := way_refusal(main, idents, by)):
            return factory.emit({"refusals": [why]}, 1)
        if by == "person" and (why := asked_refusal(main, idents)):
            return factory.emit({"refusals": [why]}, 1)
    '''
    assert old in s; s=s.replace(old,new)
    old='''    record = factory.landing.read_shown(main)[0] or {}
        asked = record.get("batch") or []
        if record.get("direct") is not True or not all(
            any(factory.names_change(n, i) for n in asked) for i in idents
        ):
            return'''
    new='''    record = factory.landing.read_shown(main)[0] or {}
        if record.get("direct") is not True or uncovered(record, idents):
            return'''
    assert old in s; s=s.replace(old,new)
    anchor='''def _begin_pull(main: Path) -> dict:'''
    add='''def uncovered(record: dict | None, idents: list[str]) -> list[str]:
        """Each of `idents` that the landing question `record` (`landing.read_shown()`) didn't ask
        about, its `batch` naming no change it names (835); every one with no record."""
        asked = (record or {}).get("batch") or []
        return [i for i in idents if not any(factory.names_change(n, i) for n in asked)]


    def asked_refusal(main: Path, idents: list[str]) -> str | None:
        """Why `--begin --by person` may not begin with `idents` (835), or None: the person's yes
        covers only the changes its last landing question asked about, so each change named is in the
        batch `LAND_SHOWN` records, and a record that is missing or won't read covers none. Read
        before the base is pulled or the state written; a part of the batch begins (`leave one
        out`)."""
        record = factory.landing.read_shown(main)[0]
        if record is None:
            return ("train --begin --by person follows a landing question, and none is recorded that "
                    "reads: nothing moved. Ask again (/sdlc-factory:land)")  # fmt: skip
        if missing := uncovered(record, idents):
            return (f"the last landing question didn't ask about {', '.join(missing)}: nothing "
                    "moved. Ask again (/sdlc-factory:land)")  # fmt: skip
        return None


    '''
    s=s.replace(anchor, add+anchor,1)
    p.write_text(s)

    p=Path("plugins/factory/scripts/landing.py"); s=p.read_text()
    old='''        rf"^({re.escape(factory.run_records.LANDED)}: by=)(auto|autopilot)\\b", re.M
        )
        message = factory._git(root, "log", "-1", "--format=%B")
        if message is None or not landed_by.search(message):
            return None
        text = landed_by.sub(r"\\1person", message.strip())
        text = _signals_set(text, *landed_signals_field("person", named[1])) + "\\n"
    '''
    new='''        rf"^({re.escape(factory.run_records.LANDED)}: by=)(auto|autopilot|person)\\b", re.M
        )
        message = factory._git(root, "log", "-1", "--format=%B")
        if message is None or not landed_by.search(message):
            return None
        text = landed_by.sub(r"\\1person", message.strip())
        text = _signals_set(text, *landed_signals_field("person", named[1])) + "\\n"
        if text == message.strip() + "\\n":
            return None
    '''
    assert old in s, "landing"; s=s.replace(old,new)
    old='''    `Sdlc-Landed: by=auto` (or `autopilot`) is rewritten `by=person`, the line's other keys as
        they were, since this train's yes is the one that passed it (311 D2), but for its `signals=`,
        rewritten in the same amend from this train's entry (`_signals_set()`, 817 R6). Nothing else
        in the message moves; once rewritten, a rerun finds nothing to do.'''
    new='''    `Sdlc-Landed: by=auto` (or `autopilot`) is rewritten `by=person`, the line's other keys as
        they were, since this train's yes is the one that passed it (311 D2), but for its `signals=`,
        rewritten in the same amend from this train's entry (`_signals_set()`, 817 R6), and so is an
        earlier person's train's `signals=` (835). Nothing else in the message moves; it is amended
        only when the text changes, so a rerun finds nothing to do.'''
    assert old in s, "doc"; s=s.replace(old,new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "didnt_cover or part_of_its_questions or relanded_landing_as_theirs or records_the_kinds_its_question" 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_train.py::test_begin_by_person_refuses_a_change_its_question_didnt_cover[{not json-named2]
    FAILED tests/test_train.py::test_begin_by_person_refuses_a_change_its_question_didnt_cover[shapeless-named3]
    3 failed, 7 passed, 71 deselected in 2.25s

### Call 15

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/train.py"); s=p.read_text()
    old='''    record = factory.landing.read_shown(main)[0]
        if record is None:
            return ("train --begin --by person follows a landing question, and none is recorded that "
                    "reads: nothing moved. Ask again (/sdlc-factory:land)")  # fmt: skip
        if missing := uncovered(record, idents):
            return (f"the last landing question didn't ask about {', '.join(missing)}: nothing "
                    "moved. Ask again (/sdlc-factory:land)")  # fmt: skip
        return None
    '''
    new='''    record = factory.landing.read_shown(main)[0]
        if not (missing := uncovered(record, idents)):
            return None
        which = ("no landing question is recorded that reads, so none asked" if record is None
                 else "the last landing question didn't ask")  # fmt: skip
        return (f"train --begin --by person lands only what its question asked about, and {which} "
                f"about {', '.join(missing)}: nothing moved. Ask again (/sdlc-factory:land)")
    '''
    assert old in s; s=s.replace(old,new); p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "didnt_cover or part_of_its_questions or relanded_landing_as_theirs or records_the_kinds_its_question or direct" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ..........                                                               [100%]
    10 passed, 71 deselected in 2.27s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_train.py -k "didnt_cover" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       assert 0 == 1
    E       assert 0 == 1
    E       assert 0 == 1
    E       assert 0 == 1
    4 failed, 77 deselected in 1.25s

### Call 17

Command:
    uv run --group dev pytest -q tests/test_train.py -k "didnt_cover or part_of_its_questions" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    1 failed, 4 passed, 76 deselected in 1.27s

### Call 18

Command:
    uv run --group dev pytest -q tests/test_train.py -k "part_of_its_questions" 2>&1 | grep -E "^E " | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'state'

### Call 19

Command:
    uv run --group dev pytest -q tests/test_train.py -k "part_of_its_questions" 2>&1 | grep -E "^E " | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'refusals': ["train --begin --by person lands only what its question asked about, and the last landing question didn't ask about 002: nothing moved. Ask again (/sdlc-factory:land)"]}
    E       assert (1, None, None) == (0, 'begun', ['002-bb'])
    E

### Call 20

Command:
    uv run --group dev pytest -q tests/test_train.py -k "relanded_landing_as_theirs" 2>&1 | grep -E "^E  .*(assert|where False)|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       assert False
    E        +  where False = <built-in method endswith of str object at 0x106be7eb0>('Sdlc-Landed: by=person impact=minor signals=checks gate=full')
    1 failed, 80 deselected in 0.43s

### Call 21

Command:
    uv run --group dev pytest -q tests/test_train.py -k "relanded_landing_as_theirs" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 80 deselected in 0.45s

### Call 22

Command:
    uv run --group dev pytest -q tests/test_train.py -k "relanded_landing_as_theirs" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: 835: a rerun commits nothing
    E       assert 'commit (amen...nitial): init' == 'commit (amen...nitial): init'
    E
    E         + commit (amend): Alone

### Call 23

Command:
    uv run --group dev pytest -q tests/test_train.py -k "didnt_cover or part_of_its_questions or relanded or records_the_kinds or direct" tests/test_land.py::test_a_train_landing_records_the_gate_that_covered_it 2>&1 | tail -2; grep -rn "by=\"person\"\|by='person'\|\"person\")" tests/*.py | grep -v "ask_first\|_begin(\|_train(" | grep -n "begin" | head -40
Exit: 0
Stages: 0 0 0 0
Output:
    39:tests/test_land_base.py:1678:    code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
    41:tests/test_land_base.py:1700:    code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
    86:tests/test_land_question.py:295:    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person")
    87:tests/test_land_question.py:307:    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person")
    89:tests/test_land_question.py:333:    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person")
    92:tests/test_land_question.py:1087:    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person",
    94:tests/test_land_question.py:1118:        code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person",
    98:tests/test_land_question.py:1182:    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person",
    100:tests/test_land_question.py:1206:    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person",
    107:tests/test_land_question.py:1397:    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person",
    137:tests/test_land.py:570:    code, out = _run(capsys, factory.train.cmd_train, root, begin=names[:2], by="person")
    161:tests/test_train_gate.py:770:    code, out = _run(capsys, factory.train.cmd_train, root, begin=names, by="person")
    165:tests/test_train_gate.py:998:    code, out = _run(capsys, factory.train.cmd_train, root, begin=["1", "2"], by="person")
    166:tests/test_train_lifecycle.py:501:    code, out = _run(capsys, factory.train.cmd_train, root, begin=[name], by="person")
    167:tests/test_train_lifecycle.py:822:        lambda root, run: _said(root, run, begin=["008"], by="person").split(" (")[0],
    169:tests/test_train.py:304:    code, again = _run(capsys, factory.train.cmd_train, root, begin=["1", "2"], by="person")
    173:tests/test_train.py:459:    code, out = _run(capsys, factory.train.cmd_train, root, begin=[name], by="person")
    174:tests/test_train.py:494:    code, out = _run(capsys, factory.train.cmd_train, root, begin=["001", "002"], by="person")
    175:tests/test_train.py:508:    code, out = _run(capsys, factory.train.cmd_train, root, begin=["002"], by="person")
    183:tests/test_train_loop.py:1753:    return _run(capsys, factory.train.cmd_train, root, begin=[t.name for t in trees], by="person")

### Call 24

Command:
    uv run --group dev pytest -q tests/test_train.py -k "staged_stray" 2>&1 | grep -E "^E  " | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'refusals': ['train --begin --by person lands only what its question asked about, and no landing question is recorded that reads, so none asked about 001: nothing moved. Ask again (/sdlc-factory:land)']}

### Call 25

Command:
    grep -n "LAND_SHOWN" plugins/factory/scripts/landing.py | head -20
Exit: 0
Stages: 0 0
Output:
    1023:LAND_SHOWN = "sdlc-factory-land-shown.json"
    1024:LAND_SHOWN_TEXT = "sdlc-factory-land-shown.md"
    1059:    """The landing's record of what it last showed (`LAND_SHOWN`), or None with none; one that
    1065:    path = where / LAND_SHOWN if where else None
    1071:        return None, f"{LAND_SHOWN} couldn't be read, so nothing is named as changed: {e}"
    1090:            f"{LAND_SHOWN} isn't a record of what the landing showed: nothing is named as changed"
    1144:    `LAND_SHOWN_TEXT`, then `LAND_SHOWN`, each written atomically in the git common dir, each
    1173:        factory._write_atomic(where / LAND_SHOWN_TEXT, text)
    1174:        factory._write_atomic(where / LAND_SHOWN, json.dumps(new, indent=2, ensure_ascii=False))
    1176:        return None, f"what the landing showed couldn't be recorded ({LAND_SHOWN}): {e}"
    1177:    return shown_path(root, where / LAND_SHOWN_TEXT), None
    2570:    files in the git common dir, `LAND_SHOWN` and `LAND_SHOWN_TEXT` (`write_shown()`), for a
    3106:    """A reading's signal kinds (a `LAND_SHOWN` entry's `kinds`, or `--signals`' words), distinct

### Call 26

Command:
    sed -n 1140,1178p plugins/factory/scripts/landing.py; sed -n 2560,2660p plugins/factory/scripts/landing.py
Exit: 0
Output:
            kinds = {c["change"]: c["signal_kinds"] for c in batch}
            path, wrote = write_shown(root, names, blocks, text, record, offer is not None, shas, kinds)
            warnings += [wrote] if wrote else []
        return factory.emit({
            "batch": batch, "excluded": left_out, "over_limit": over, "clear": clear,
            **asked, "shown": shown, "changed": changed,
            # Only as pr-check gave it (686 R3), so a repo with none prints today's keys.
            **({"direct": direct} if direct is not None else {}),
            "preview": factory._preview_cut(text, path) if text else None,
            "auto": cfg["land"]["auto"], "limit": cfg["land"]["batch"],
            "warnings": warnings + ([said] if said else []),
        })  # fmt: skip


    # What a landing files and retires, held in the change's folder until `sdlc.py close` lands it
    # in the `Close` commit: copies of `sdlc.py`'s `ENTRIES` and `RETIRE_LINE_RE`, pinned by tests.
    ENTRIES = "entries.md"


    RETIRE_RE = re.compile(r"^Retire (\d{4}-\d{2}-\d{2}-\d+):\s*(.*)$")

### Call 27

Command:
    grep -n "clear\|by person\|--by auto\|leave one out\|record" plugins/factory/skills/land/SKILL.md | head -40
Exit: 0
Stages: 0 0
Output:
    107:`text`, which the yes records as seen (`→ decided: seen at landing`) and the commit carries under
    113:Step 2, records what that question shows and names the file holding it whole); and
    114:`clear`, true when no change in the batch has a signal (a change with `- SHOWN:` notes has the
    123:which the person runs or confirms before answering (a step they couldn't do is `leave one out`);
    147:**With `clear` true, the WAIT approves itself.** Say so, `the batch is clear: landing without
    148:asking`, and go to Step 3 with `--by auto`. A signal is anything the plugin's rules don't let it
    172:passed its landing round; one `sdlc.py resolve` recorded in `conflicts.md`, once the newest
    178:Only when the batch isn't clear. Run `land-check` once more with `--asking`, recording what this
    185:Ask from that run's output alone (`clear` true approves itself, as Step 1 says; a refusal stops).
    193:> `Approve, on the full terms show the details prints? (yes / yes, with a change / show the details / leave one out)`
    215:**Do nothing until the person says yes.** Approval is for this batch only. `leave one out`: run
    220:`patch` or `none`) from what they typed, asking as plain text when either is unclear: no second
    221:approval, and nothing is written until Step 3. Then Step 3, with `--by person`.
    237:impacts, with `--by person` only):
    243:On `yes, land directly`, add `--way direct` (`pr.md`). A clear batch, which approves itself, never
    258:`sdlc.py accept`, the attempt recorded in `.sdlc/work/NNN-slug/build/land-accept.md`:
    265:(`train --begin` records its hash and each check); a `checks.md` changed since runs unattended only
    289:whose record couldn't be written with its `problems`: say each), and either
    318:Then each of the loop's `fixes_unknown`, a landed or proposed change whose close recorded a bug
    326:  checks the yes covered or both the list and the approver cleared.

### Call 28

Command:
    sed -n 1,27p tests/train_driver.py; grep -n "def checks_sha" -A12 plugins/factory/scripts/landing.py
Exit: 0
Output:
    def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
        capsys.readouterr()
        code = fn(*args, **kwargs)
        return code, json.loads(capsys.readouterr().out)


    2860:def checks_sha(folder: Path) -> str | None:
    2861-    """The sha256 of change `folder`'s `checks.md` bytes, or None when it has none: what the
    2862-    person's yes covered, as `train --begin` records it, and what the approver judged."""
    2863-    path = folder / "checks.md"
    2864-    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
    2865-
    2866-
    2867-def own_limit(check: dict) -> dict:
    2868-    """`{"timeout": <seconds>}` for a check, as `sdlc.py` gives it, whose own `Timeout:` line set
    2869-    its limit, else empty (529 R15): the repo's default is no part of a check, so moving it never
    2870-    makes an unchanged one read as edited."""
    2871-    return {"timeout": check["timeout"]} if check.get("timeout_set") else {}
    2872-

### Call 29

Command:
    uv run --group dev pytest -q tests/test_train.py -n 4 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_train.py::test_train_begin_refuses_an_impact_outside_the_batch_or_the_values[impacts2-isn't one of breaking, minor, patch, none]
    FAILED tests/test_train.py::test_train_begin_refuses_an_impact_outside_the_batch_or_the_values[impacts3-isn't one of breaking, minor, patch, none]
    FAILED tests/test_train.py::test_train_begin_refuses_an_impact_outside_the_batch_or_the_values[impacts4-two impacts]
    FAILED tests/test_train.py::test_train_begin_stores_the_persons_impact - KeyE...
    6 failed, 75 passed in 23.63s

### Call 30

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 835 > /tmp/835-check.log 2>&1; echo exit $?; grep -E "^FAILED|^ERROR|passed|failed" /tmp/835-check.log | sed 's/ - .*//' | sort -u | head -80
Exit: 0
Stages: 0 0 0 0
Output:
    FAILED tests/test_land_pr.py::test_another_deploy_than_the_yes_stops_before_the_proposal
    FAILED tests/test_land_pr.py::test_begin_pulls_nothing_while_a_train_is_live_or_by_is_refused[person]
    FAILED tests/test_land_pr.py::test_land_check_lets_a_base_only_behind_through
    FAILED tests/test_land_pr.py::test_land_check_refuses_until_github_requires_each_named_check
    FAILED tests/test_land_pr.py::test_nothing_is_proposed_before_the_gate
    FAILED tests/test_land_pr.py::test_status_and_the_board_show_a_change_waiting_on_its_pull_request
    FAILED tests/test_land_pr.py::test_stop_leaves_a_proposed_change_proposed
    FAILED tests/test_land_pr.py::test_the_loop_waits_then_stops_at_wait
    FAILED tests/test_land_pr.py::test_with_no_pr_rest_the_leak_scan_alone_decides
    FAILED tests/test_train_loop.py::test_a_bring_up_that_pulled_begins_on_the_pulled_tip
    FAILED tests/test_train_loop.py::test_a_stale_cases_note_of_a_change_with_no_cases_due_leaves_nothing_out
    FAILED tests/test_train_loop.py::test_begin_leaves_out_a_change_whose_cases_result_the_question_never_showed[unrecorded]
    FAILED tests/test_train_loop.py::test_begin_leaves_out_a_change_whose_checks_differ_from_what_was_shown[unasked]
    FAILED tests/test_train_loop.py::test_begin_refuses_a_batch_whose_every_change_couldnt_be_brought_up
    FAILED tests/test_train.py::test_train_begin_refuses_an_impact_outside_the_batch_or_the_values[impacts0-isn't in the batch]
    FAILED tests/test_train.py::test_train_begin_refuses_an_impact_outside_the_batch_or_the_values[impacts1-isn't one of breaking, minor, patch, none]
    FAILED tests/test_train.py::test_train_begin_refuses_an_impact_outside_the_batch_or_the_values[impacts2-isn't one of breaking, minor, patch, none]
    FAILED tests/test_train.py::test_train_begin_refuses_an_impact_outside_the_batch_or_the_values[impacts3-isn't one of breaking, minor, patch, none]
    FAILED tests/test_train.py::test_train_begin_refuses_an_impact_outside_the_batch_or_the_values[impacts4-two impacts]
    FAILED tests/test_train.py::test_train_begin_stores_the_persons_impact

### Call 31

Command:
    grep -E "^FAILED" /tmp/835-check.log | sed 's/ - .*//;s/::.*//' | sort | uniq -c; grep -n "^=\+ .* =\+$\|^\+ \|^\$ " /tmp/835-check.log | head -20
Exit: 0
Stages: 1 0
Output:
     103 FAILED tests/test_land_pr.py
      10 FAILED tests/test_train_loop.py
      12 FAILED tests/test_train.py

### Call 32

Command:
    grep -n 'by="person"\|"person"' tests/test_land_pr.py | head -30; sed -n 1460,1485p tests/test_land_pr.py
Exit: 0
Output:
        `Scope: pr_rest`, never `check`, and the change lands `gate=pr`; 817 R7: its commit carries
        the `signals=` its question showed, as a local landing's does."""
        root = _gated_repo(tmp_path, fake)
        tree = _ready(root, "aa")
        common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
        asked = {"asked": "2027-01-01T10:00:00Z", "lines": [tree.name], "kinds": ["impact"]}
        (common / factory.landing.LAND_SHOWN).write_text(json.dumps(
            {"asked": asked["asked"], "batch": [tree.name], "changes": {tree.name: asked}}
        ), encoding="utf-8")  # fmt: skip
        assert _begin(root, capsys)[0] == 0
        reading = _to(root, capsys)
        assert reading["next"] == "close", reading
        assert _ran(tmp_path) == ["rest"], "pr_rest, never check"
        text = _gate_text(tree)
        assert text.startswith("GATE: PASS\n") and "Scope: pr_rest\n" in text, text
        assert factory.landing.gate_kind(tree, _folder(tree)) == "pr"
        code, out = _close(reading, capsys)
        assert code == 0 and out["state"] == "proposed", out
        pushed = _git(remote, "log", "-1", "--format=%B", f"{tree.name}~1")
        assert "Sdlc-Landed: by=person" in pushed and pushed.rstrip().endswith("gate=pr"), pushed

### Call 33

Command:
    sed -n 200,215p tests/test_land_pr.py; grep -n "def drive_train" -A40 tests/train_driver.py | grep -n "by\b\|begin\|person" ; grep -n "begin=" tests/train_driver.py
Exit: 0
Output:
    # ---------------------------------------------------------------- R1, R2: pr-check before anything


    def _rebase_off(root: Path, fake) -> None:
        fake.set(allows={"rebaseMergeAllowed": False})

    5:98-    begin: list[Path] | None = None,
    6:99-    by: str = "auto",
    21:114-    """Run the train as the land skill did, step by step, in process. With `begin`, first begin
    22:115-    one over those worktrees' changes `by` auto or person, unless one is under way, by the person
    26:119-    `review(folder, n, role)` a verdict (PASS by default); `arbitrate(folder, verdict)` the
    27:120-    arbiter's answer (every change dropped by default);
    28:121-    `mend(folder, n, role)` the role's reply again (a passing one by default), recorded in
    30:123-    fresh session gives when the person chose to ask it afresh (`mend`'s by default), recorded as
    33:126-    HARMLESS` by default). A patch round the train opens (581) runs as the loop runs it:
    36:129-    returns None), `patch_review(folder, k, role)` for a reviewer at `patch-check` (PASS by
    38:131-    verdict)` for its arbiter (every change dropped by default). A pair's upper round (614) takes
    145:            capsys, factory.train.cmd_train, root, begin=[t.name for t in begin], by=by

### Call 34

Command:
    sed -n 136,150p tests/train_driver.py; grep -E "^FAILED tests/test_train_loop|^FAILED tests/test_train.py" /tmp/835-check.log | sed 's/ - .*//' | sort -u
Exit: 0
Stages: 0 0 0
Output:
            if by == "person":
                ask_first(factory, root, capsys, [t.name for t in begin])
            code, out = _run(
                capsys, factory.train.cmd_train, root, begin=[t.name for t in begin], by=by
            )
            assert code == 0 and out["state"] == "begun", out
        readings: list[dict] = []
        for _ in range(limit):
            code, out = _run(capsys, factory.train.cmd_train, root)
    FAILED tests/test_train_loop.py::test_a_bring_up_that_pulled_begins_on_the_pulled_tip
    FAILED tests/test_train_loop.py::test_a_stale_cases_note_of_a_change_with_no_cases_due_leaves_nothing_out
    FAILED tests/test_train_loop.py::test_begin_leaves_out_a_change_whose_cases_result_the_question_never_showed[unrecorded]
    FAILED tests/test_train_loop.py::test_begin_leaves_out_a_change_whose_checks_differ_from_what_was_shown[unasked]
    FAILED tests/test_train_loop.py::test_begin_refuses_a_batch_whose_every_change_couldnt_be_brought_up
    FAILED tests/test_train.py::test_train_begin_refuses_an_impact_outside_the_batch_or_the_values[impacts0-isn't in the batch]
    FAILED tests/test_train.py::test_train_begin_refuses_an_impact_outside_the_batch_or_the_values[impacts1-isn't one of breaking, minor, patch, none]
    FAILED tests/test_train.py::test_train_begin_refuses_an_impact_outside_the_batch_or_the_values[impacts2-isn't one of breaking, minor, patch, none]
    FAILED tests/test_train.py::test_train_begin_refuses_an_impact_outside_the_batch_or_the_values[impacts3-isn't one of breaking, minor, patch, none]
    FAILED tests/test_train.py::test_train_begin_refuses_an_impact_outside_the_batch_or_the_values[impacts4-two impacts]
    FAILED tests/test_train.py::test_train_begin_stores_the_persons_impact

### Call 35

Command:
    grep -n "^from train_driver\|^import train_driver\|^from train_driver import" -A3 tests/test_land_pr.py | head
Exit: 0
Stages: 0 0
Output:
    22:from train_driver import _run, drive_train, verdict
    23-
    24-# A train begun by the person or a batch is refused in an agent's session (688), and a builder
    25-# may run this suite in one: each test here runs as the person unless it sets the marker.

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_land_pr.py"); s=p.read_text()
    s=s.replace("from train_driver import _run, drive_train, verdict","from train_driver import _run, asked_about, drive_train, verdict",1)
    old='''    names = list(idents) or [r["change"] for r in factory.parking.ready(root)]
        return _run(capsys, factory.train.cmd_train, root, begin=names, by=by)'''
    new='''    names = list(idents) or [r["change"] for r in factory.parking.ready(root)]
        if by == "person":
            asked_about(factory, root, names)
        return _run(capsys, factory.train.cmd_train, root, begin=names, by=by)'''
    assert old in s; s=s.replace(old,new); p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_land_pr.py -n 6 2>&1 | grep -E "^FAILED|passed|failed" | sed 's/ - .*//'
Exit: 0
Stages: 0 0 0
Output:
    79 passed in 31.55s

### Call 37

Command:
    grep -n "def test_train_begin_refuses_an_impact_outside\|def test_train_begin_stores_the_persons_impact" tests/test_train.py; sed -n 330,400p tests/test_train.py
Exit: 0
Output:
            (["001"], "isn't one of breaking, minor, patch, none"),
            (["001=breaking", "1=patch"], "two impacts"),
        ],
    )
    def test_train_begin_refuses_an_impact_outside_the_batch_or_the_values(
        tmp_path, capsys, impacts, said
    ) -> None:
        """275 R3: a change not in the batch, a value not among the four, or one change named with two
        values: refused before any state is written."""
        root, trees = _three(tmp_path)
        code, out = _run(
            capsys,
            factory.train.cmd_train,
            root,
            begin=[t.name for t in trees[:2]],
            by="person",
            impacts=impacts,
        )
        assert code == 1 and said in out["refusals"][0], out
        assert not _state_file(root).exists()

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_train.py"); s=p.read_text()
    s=s.replace("from train_driver import drive_train, fake_claude","from train_driver import asked_about, drive_train, fake_claude",1)
    old='''    root, trees = _three(tmp_path)
        names = [t.name for t in trees]
        code, out = _run(
            capsys,
            factory.train.cmd_train,
            root,
            begin=names,
            by="person",
            impacts=["001=breaking", "2=minor"],'''
    new='''    root, trees = _three(tmp_path)
        names = [t.name for t in trees]
        asked_about(factory, root, names)
        code, out = _run(
            capsys,
            factory.train.cmd_train,
            root,
            begin=names,
            by="person",
            impacts=["001=breaking", "2=minor"],'''
    assert old in s; s=s.replace(old,new)
    old='''    values: refused before any state is written."""
        root, trees = _three(tmp_path)
        code, out'''
    new='''    values: refused before any state is written."""
        root, trees = _three(tmp_path)
        asked_about(factory, root, [t.name for t in trees[:2]])
        code, out'''
    assert old in s; s=s.replace(old,new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -n 6 2>&1 | grep -E "^FAILED|passed|failed" | sed 's/ - .*//'
Exit: 0
Stages: 0 0 0
Output:
    81 passed in 17.94s

### Call 39

Command:
    for t in test_a_bring_up_that_pulled_begins_on_the_pulled_tip test_a_stale_cases_note_of_a_change_with_no_cases_due_leaves_nothing_out test_begin_leaves_out_a_change_whose_cases_result_the_question_never_showed test_begin_leaves_out_a_change_whose_checks_differ_from_what_was_shown test_begin_refuses_a_batch_whose_every_change_couldnt_be_brought_up; do grep -n "def $t" tests/test_train_loop.py; done; sed -n 1735,1770p tests/test_train_loop.py
Exit: 0
Output:
    def _begun(root: Path, capsys, *trees: Path) -> tuple[int, dict]:
        return _run(capsys, factory.train.cmd_train, root, begin=[t.name for t in trees], by="person")


    def _shown_record(root: Path) -> Path:
        common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
        return Path(common) / factory.landing.LAND_SHOWN


    @needs_uv
    @pytest.mark.parametrize("when", ["after", "before", "passing", "skipped", "unrecorded"])
    def test_begin_leaves_out_a_change_whose_cases_result_the_question_never_showed(
        tmp_path, capsys, monkeypatch, when
    ) -> None:
        """632 R6: a far-behind change whose skills' cases failed after `land-check --asking` (or
        were skipped by `cases --skip`, or failed with no record of the question at all) is left out
        by `--begin` before anything moves, its HEAD where it was, with the result and its way on,
        `/sdlc-factory:land <NNN>`, recorded as a refusal; one whose failure the question showed, or
        whose run passed, stays live and is brought up to date."""

### Call 40

Command:
    sed -n 1770,1960p tests/test_train_loop.py
Exit: 0
Output:
        tmp_path, capsys, monkeypatch
    ) -> None:
        """632 R7: cases the skill ran only after `--begin`, failing, are a refusal at the commit
        step: the reading ejects the change with the result and `/sdlc-factory:land <NNN>`, never
        naming `commit`, and `land` itself refuses it."""
        root = _repo(tmp_path)
        tree = _ready(root, "aa", {"aa.txt": "aa\n"})
        _cases_for(monkeypatch, "-aa")
        _asked(root, capsys)
        code, out = _begun(root, capsys, tree)
        assert code == 0 and out["state"] == "begun", out
        factory._note_line(_folder(tree), factory.CASES_RE, FAILED_NOTE)
        code, reading = _run(capsys, factory.train.cmd_train, root)
        assert reading["next"] != "commit", reading
        assert (reading["next"], reading["cause"]) == ("eject", "refusal"), reading
        assert "failed: reopen-drafts" in reading["reason"], reading
        assert "/sdlc-factory:land 001" in reading["reason"], reading
        head = _git(tree, "rev-parse", "HEAD")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert code == 1 and "failed: reopen-drafts" in out["refusals"][0], out

### Call 41

Command:
    sed -n 2110,2200p tests/test_train_loop.py; grep -n "^from train_driver" -A3 tests/test_train_loop.py
Exit: 0
Output:
        monkeypatch.setattr(
            factory, "fresh_branch", lambda tree, name, base: ("refused", None, "it is dirty", None)
        )
        code, out = _begun(root, capsys, *trees)
        assert code == 1 and factory.read_train(root) is None, out
        for tree, said in zip(trees, out["refusals"], strict=True):
            way = factory.train.BRING_UP_WAY.format(num=tree.name.split("-")[0])
            assert said.startswith(f"{tree.name}: couldn't be brought up to date"), said
            assert said.endswith(f": {way}"), said


    @needs_uv
    @pytest.mark.parametrize("due", [True, False])
    def test_one_rule_says_whether_a_changes_checks_are_due(tmp_path, capsys, monkeypatch, due) -> None:
        """632 R5: `landing.accept_due()` is the one rule: `--begin`'s `accept` and the commit step's
        `before` both follow it, a change with no checks listed when it says so, and one whose checks
    30:from train_driver import drive_train, fake_claude, meet, verdict
    31-from train_helpers import (
    32-    REVIEWED,
    33-    SCRIPT,

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_train_loop.py"); s=p.read_text()
    s=s.replace("from train_driver import drive_train, fake_claude, meet, verdict","from train_driver import asked_about, drive_train, fake_claude, meet, verdict",1)
    old='''def _begun(root: Path, capsys, *trees: Path) -> tuple[int, dict]:
        return _run('''
    new='''def _begun(root: Path, capsys, *trees: Path) -> tuple[int, dict]:
        """A person's begin over `trees`, after a question that asked about them: `_asked()`'s
        record where a test ran it, else one written directly (`asked_about()`, 835)."""
        asked_about(factory, root, [t.name for t in trees])
        return _run('''
    assert old in s; s=s.replace(old,new)
    old='''@pytest.mark.parametrize("when", ["after", "before", "passing", "skipped", "unrecorded"])'''
    new='''@pytest.mark.parametrize("when", ["after", "before", "passing", "skipped"])'''
    assert old in s; s=s.replace(old,new)
    old='''    were skipped by `cases --skip`, or failed with no record of the question at all) is left out'''
    new='''    were skipped by `cases --skip`) is left out'''
    assert old in s; s=s.replace(old,new)
    old='''    if when != "unrecorded":
            _asked(root, capsys)
        _move(root, 1)
        if when in ("after", "unrecorded"):'''
    new='''    _asked(root, capsys)
        _move(root, 1)
        if when == "after":'''
    assert old in s; s=s.replace(old,new)
    old='''    assert not _shown_record(root).exists() or when != "unrecorded"
    '''
    assert old in s; s=s.replace(old,"")
    old='''@pytest.mark.parametrize("when", ["added", "removed", "unhashed", "unasked", "unchanged"])'''
    new='''@pytest.mark.parametrize("when", ["added", "removed", "unhashed", "unchanged"])'''
    assert old in s; s=s.replace(old,new)
    old='''    with no `checks_sha`, or no record at all) is left out by `--begin` before anything moves,
        with why and `/sdlc-factory:land <NNN>` as its way on; the rest begins. One unchanged stays
        live, and a change with no checks needs no record."""'''
    new='''    with no `checks_sha`) is left out by `--begin` before anything moves, with why and
        `/sdlc-factory:land <NNN>` as its way on; the rest begins. One unchanged stays live. No record
        at all refuses the begin whole (835)."""'''
    assert old in s; s=s.replace(old,new)
    old='''    if when != "unasked":
            _asked(root, capsys)
            record = json.loads(_shown_record(root).read_text(encoding="utf-8"))
            assert record["changes"][checked.name]["checks_sha"] == _sha(_folder(checked) / "checks.md")
            assert record["changes"][plain.name]["checks_sha"] is None, record'''
    new='''    _asked(root, capsys)
        record = json.loads(_shown_record(root).read_text(encoding="utf-8"))
        assert record["changes"][checked.name]["checks_sha"] == _sha(_folder(checked) / "checks.md")
        assert record["changes"][plain.name]["checks_sha"] is None, record'''
    assert old in s; s=s.replace(old,new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_train_loop.py -n 6 2>&1 | grep -E "^FAILED|passed|failed" | sed 's/ - .*//'
Exit: 0
Stages: 0 0 0
Output:
    225 passed, 1 skipped in 43.51s

### Call 43

Command:
    grep -n "signals=" docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/land/*.md | head -20; grep -n "LAND_SHOWN\|land-shown\|what it last showed\|--by person" plugins/factory/README.md plugins/factory/skills/land/*.md | head -30
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:3468:ask (817), from each `Sdlc-Landed` `signals=`: `raised`, each signal kind by how many changes
    docs/REFERENCE.md:3940:saw it. After every field the commit writes, `signals=` says what made the landing ask (817):
    docs/REFERENCE.md:3942:(`signals=finding,checks`), as the landing's question showed them to you, or as autopilot's own
    plugins/factory/README.md:590:  `signals=<kind>,…|none|unknown` (817): the signal kinds of the reading that decided it, the
    plugins/factory/README.md:595:  `gate=full|reused|rest|train|pr|none`, for the retrospective's `gated` figures, as `signals=`
    plugins/factory/README.md:44:`sdlc-factory-land-shown.json`, each change's terms as last shown, and
    plugins/factory/README.md:45:`sdlc-factory-land-shown.md`, the preview whole, which the preview's last line names when it is
    plugins/factory/README.md:47:autopilot, which asks no one. So is `train --begin --by person` or `--by auto` in an agent's
    plugins/factory/README.md:591:  question `land-check --asking` recorded for the person's yes (`LAND_SHOWN`'s `kinds`, which
    plugins/factory/skills/land/pr.md:40:that answer Step 3 begins the train with `--way direct` added: `train --begin <NNN…> --by person
    plugins/factory/skills/land/SKILL.md:221:approval, and nothing is written until Step 3. Then Step 3, with `--by person`.
    plugins/factory/skills/land/SKILL.md:237:impacts, with `--by person` only):

### Call 44

Command:
    sed -n 36,56p plugins/factory/README.md; sed -n 584,598p plugins/factory/README.md; sed -n 210,248p plugins/factory/skills/land/SKILL.md; sed -n 3935,3950p docs/REFERENCE.md
Exit: 0
Output:
    Its `brought_up` names each far-behind change it brought up to date, `to_resolve` each kept for
    its first stack's landing agent, and `left_out` each refused otherwise, ejected (a change whose
    skills' cases gave a result the question never showed, or whose acceptance checks differ from
    `Sdlc-Landed: by=person impact=<part> proposed=<part|unset>`, the person's and the approver's,
    before any `unreviewed=`; a landing without them shipped the approver's impact. A change the
    marshal added to a train under way, one that became ready after the yes and had no signal, says
    `Sdlc-Landed: by=auto joined=mid-train`, `joined=` right after `by=` and before the rest: an
    extension of the line, `by=` still one of its three values and never `person`, since you never
    saw it. After every field the commit writes, `signals=` says what made the landing ask (817):
    the signal kinds the reading that decided it raised, comma-joined in the factory's order
    (`signals=finding,checks`), as the landing's question showed them to you, or as autopilot's own
    `land-check` read them; `none` when nothing did, always for `by=auto`, whose landing a signal
    refuses; `unknown` when no reading was kept, for a landing outside a train or one whose
    question's record holds none, the commit's body then saying why in fixed words (`Landing signals
    unrecorded: <why>.`). Only those words go in it, never a path or a decision's text, and a
    relanded change taken again by your train has it rewritten with its `by=`; a line without it,
    every landing from before, is unrecorded, never none. Its last field
    says how the landing was gated, `gate=<kind>`, written by `land --close` from the passing gate
    that covered the change: `full` (`check` ran on its own stacked commit, or `commands.land_remote`

### Call 45

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/README.md"); s=p.read_text()
    old='''session, whatever its `--way`: a landing begins on your answer or a batch's own approval, never an
    agent's. The difference'''
    new='''session, whatever its `--way`: a landing begins on your answer or a batch's own approval, never an
    agent's. `train --begin --by person` also refuses a change the last recorded question didn't ask
    about, naming each, or any change when no record reads, and moves nothing: ask again with
    `/sdlc-factory:land`; a part of the batch, as `leave one out` leaves, still begins. The difference'''
    assert old in s; s=s.replace(old,new); p.write_text(s)
    p=Path("plugins/factory/skills/land/SKILL.md"); s=p.read_text()
    old='''On `yes, land directly`, add `--way direct` (`pr.md`). A clear batch, which approves itself, never
    passes `--way`.
    '''
    new='''On `yes, land directly`, add `--way direct` (`pr.md`). A clear batch, which approves itself, never
    passes `--way`. `--by person` refuses any change Step 2's recorded question didn't ask about, and
    moves nothing: ask again from Step 0.
    '''
    assert old in s; s=s.replace(old,new); p.write_text(s)
    p=Path("docs/REFERENCE.md"); s=p.read_text()
    old='''relanded change taken again by your train has it rewritten with its `by=`; a line without it,'''
    new='''relanded change taken again by your train has it rewritten with its `by=`, from your train's
    question, even when an earlier train of yours committed it; a line without it,'''
    assert old in s; s=s.replace(old,new); p.write_text(s)
    EOF
    git diff --stat
Exit: 0
Output:
     docs/REFERENCE.md                    |  3 +-
     plugins/factory/README.md            |  4 +-
     plugins/factory/scripts/landing.py   |  9 +++--
     plugins/factory/scripts/train.py     | 29 ++++++++++++--
     plugins/factory/skills/land/SKILL.md |  3 +-
     tests/test_land_pr.py                |  4 +-
     tests/test_train.py                  | 76 +++++++++++++++++++++++++++++++-----
     tests/test_train_loop.py             | 32 +++++++--------
     tests/train_driver.py                | 26 ++++++++++++
     9 files changed, 150 insertions(+), 36 deletions(-)

### Call 46

Command:
    git grep -n "auto\` or \`autopilot\`.*signals\|never rewritten\|by=auto\` (or \`autopilot\`)" -- docs README.md plugins | head; git grep -n "train --begin --by person" -- docs README.md plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:2089:`Escalated, answered · land it`, its `decision.md` never rewritten: the landing still asks, and shows how
    plugins/factory/scripts/evidence.py:14:(`evidence_record()`): one `## Run <k>` section a run, appended, never rewritten, each call's
    plugins/factory/scripts/evidence.py:105:# appended, never rewritten, each version vouched for in the records ledger before it is written.
    plugins/factory/scripts/factory.py:6808:# record. Appended by `record_closes()` before any agent runs and never rewritten, so a build
    plugins/factory/scripts/holding.py:827:    no kinds is never rewritten for them alone (650 R7). A hold on overlaps alone is offered on the
    plugins/factory/scripts/landing.py:4923:    `Sdlc-Landed: by=auto` (or `autopilot`) is rewritten `by=person`, the line's other keys as
    docs/REFERENCE.md:644:longer makes; in an agent's session `train --begin --by person` or `--by auto` is refused whatever
    plugins/factory/README.md:47:autopilot, which asks no one. So is `train --begin --by person` or `--by auto` in an agent's
    plugins/factory/README.md:49:agent's. `train --begin --by person` also refuses a change the last recorded question didn't ask

### Call 47

Command:
    uv run --group dev ruff check plugins tests && uv run --group dev ruff format --check plugins tests | tail -3
Exit: 0
Stages: 1 0
Output:
    All checks passed!
         |

    1 file would be reformatted, 316 files already formatted

### Call 48

Command:
    uv run --group dev ruff format --diff plugins tests 2>&1 | head -30
Exit: 0
Stages: 1 0
Output:
    --- plugins/factory/scripts/train.py
    +++ plugins/factory/scripts/train.py
    @@ -1101,8 +1101,10 @@
             return None
         which = ("no landing question is recorded that reads, so none asked" if record is None
                  else "the last landing question didn't ask")  # fmt: skip
    -    return (f"train --begin --by person lands only what its question asked about, and {which} "
    -            f"about {', '.join(missing)}: nothing moved. Ask again (/sdlc-factory:land)")
    +    return (
    +        f"train --begin --by person lands only what its question asked about, and {which} "
    +        f"about {', '.join(missing)}: nothing moved. Ask again (/sdlc-factory:land)"
    +    )


     def _begin_pull(main: Path) -> dict:

    1 file would be reformatted, 316 files already formatted

### Call 49

Command:
    uv run --group dev ruff format --check plugins tests | tail -1 && uv run --group dev ruff check plugins tests | tail -1 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 835 > /tmp/835-check.log 2>&1; echo exit $?; grep -E "^FAILED|^ERROR| passed| failed" /tmp/835-check.log | sed 's/ - .*//' | sort -u | head -30; tail -5 /tmp/835-check.log
Exit: 0
Output:
    FAILED tests/test_land_base.py::test_a_kept_far_behind_change_stops_where_it_was
    FAILED tests/test_land_base.py::test_a_stop_offers_no_undo_that_would_drop_a_landed_commit
    FAILED tests/test_land_base.py::test_a_stop_straight_after_land_offers_no_undo
    FAILED tests/test_land_question.py::test_a_batch_landed_with_a_changed_impact_stamps_it
    FAILED tests/test_land_question.py::test_a_batch_landed_without_a_change_keeps_the_approvers
    FAILED tests/test_land_question.py::test_a_changed_impact_is_recorded_on_sdlc_landed
    FAILED tests/test_land_question.py::test_a_changed_impact_never_clears_a_batch
    FAILED tests/test_land_question.py::test_a_persons_impact_lands_a_change_with_none_proposed
    FAILED tests/test_land_question.py::test_a_rerun_after_a_failed_commit_keeps_the_persons_impact
    FAILED tests/test_land_question.py::test_an_impact_major_left_in_flight_lands_as_breaking
    FAILED tests/test_land_question.py::test_autopilots_yes_marks_no_settled_call
    FAILED tests/test_land_question.py::test_begin_records_the_settled_calls_its_yes_showed
    FAILED tests/test_land_question.py::test_land_by_person_marks_each_settled_call_its_yes_showed
    FAILED tests/test_land_question.py::test_land_by_person_ticks_only_the_findings_its_yes_saw
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_the_trains_state_says_what_its_cell_does[None]
    FAILED tests/test_land_question.py::test_a_changed_impact_never_clears_a_batch - AssertionError: {'refusals': ['train --begin --by person lands only what its question asked about, and no landing question is recorded that reads, so none aske
    FAILED tests/test_land_question.py::test_a_rerun_after_a_failed_commit_keeps_the_persons_impact - AssertionError: {'refusals': ['train --begin --by person lands only what its question asked about, and no landing question is recorded that re
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_the_trains_state_says_what_its_cell_does[None] - AssertionError: ["train._train_begin in None says 'train --begin --by person lands only what its question asked about, and no landin
    plugins/factory/scripts/train.py:1105:101: E501 Line too long (102 > 100)
    Remote gate red (red at gate (3): pytest, gate (4): pytest, gate (2): pytest, gate (1): ruff check): run 53166041432

### Call 50

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/train.py"); s=p.read_text()
    old='''    return (f"train --begin --by person lands only what its question asked about, and {which} "
                f"about {', '.join(missing)}: nothing moved. Ask again (/sdlc-factory:land)")  # fmt: skip'''
    new='''    named = ", ".join(missing)
        return (f"train --begin --by person lands only what its question asked about, and {which} "
                f"about {named}: nothing moved. Ask again (/sdlc-factory:land)")  # fmt: skip'''
    assert old in s; s=s.replace(old,new); p.write_text(s)
    EOF
    grep -n "by=\"person\"\|def _begin\|^from train_driver\|asked_first\|ask_first" tests/test_land_base.py | head -20; sed -n 800,830p tests/test_train_lifecycle.py
Exit: 0
Output:
        "board._mark_loops": (_marked, {
            None: (False, False), "under way": (True, False), "running": (False, True),
        }),
        "sdlc.needs_of": (lambda root, run: LOOP in _card(root)["needs"], {
            None: False, "under way": True, "running": False,
        }),
        "board.next_action": (lambda root, run: _card(root)["next"] == RERUN, {
            None: False, "under way": True, "running": False,
        }),
        "train._train_command": (_said, {None: "False", "under way": "True", "running": "running"}),
        "train._train_begin": (
            lambda root, run: _said(root, run, begin=["008"], by="person").split(" (")[0],
            {None: "begun", "under way": "a train is under way", "running": WAY}),
        "train._train_run": (
            lambda root, run: _said(root, run, run=True),
            {None: NONE, "under way": "ran", "running": WAY}),
        "train._train_cancel": (
            lambda root, run: _said(root, run, cancel=True),
            {None: "no train --run is under way", "under way": "no train --run is under way",
             "running": "cancelling"}),

### Call 51

Command:
    grep -n "^L = \|^from train_driver\|^import\|^from" tests/test_land_base.py | head -20; sed -n 1620,1660p tests/test_land_base.py; grep -n "def _said" -A12 tests/test_train_lifecycle.py
Exit: 0
Output:
    753-    """Whether `status` says the landing's loop isn't running, its step recorded in the train."""
    754-    factory._record_land(root, _folder(root), "gate")
    755-    return sdlc._loop_reading(root)(_folder(root), "test")
    756-
    757-
    758-def _card(root: Path) -> dict:
    --
    770:def _said(root: Path, runs, **asked) -> str:
    771-    out = runs(factory.train.cmd_train, root, **asked)[1]
    772-    if out.get("refusals"):
    773-        return out["refusals"][0].split(":")[0]
    774-    return out.get("state") or ("running" if out.get("running") else str(out["under_way"]))
    775-
    776-
    777-NONE, WAY = "no train is under way", "a train --run is under way"
    778-LOOP = f"landing loop not running: rerun /sdlc-factory:land {NAME.split('-')[0]}"
    779-RERUN = "the landing loop isn't running: /sdlc-factory:land 008 takes it from its last step"
    780-
    781-
    782-# And by the train's own.

### Call 52

Command:
    sed -n 40,70p tests/train_driver.py; grep -n "def names_change" -A8 plugins/factory/scripts/factory.py
Exit: 0
Output:
            changes[r["change"]] = {"asked": "2027-01-01T10:00:00Z", "lines": [r["change"]],
                                    "checks_sha": sha}  # fmt: skip
            batch.append(r["change"])
        shown = {"asked": "2027-01-01T10:00:00Z", "batch": batch, "changes": changes}
        (where / factory.landing.LAND_SHOWN).write_text(json.dumps(shown), encoding="utf-8")


    def folder_of(tree: Path) -> Path:
        return tree / ".sdlc" / "work" / tree.name


    977:def names_change(name: str, ident: str) -> bool:
    978-    """Whether `ident`, as a person types it (`8`, `008`, `008-slug`), names `name`. Copied from
    979-    `sdlc.py`: never a string prefix, since ids run past three digits."""
    980-    m = DIR_RE.match(name)
    981-    if not m:
    982-        return False
    983-    if ident.isdigit():
    984-        return int(m.group(1)) == int(ident)
    985-    return name == ident or name.startswith(f"{ident}-")

### Call 53

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/train_driver.py"); s=p.read_text()
    old='''        batch.append(r["change"])
        shown = {'''
    new='''        batch.append(r["change"])
        batch += [n for n in names if not any(factory.names_change(c, n) for c in batch)]
        shown = {'''
    assert old in s; s=s.replace(old,new)
    old='''    plain entry with its checks' hash; the record's other entries stay. A record whose batch'''
    new='''    plain entry with its checks' hash, and a name no ready change answers to is in the batch as
        given; the record's other entries stay. A record whose batch'''
    assert old in s; s=s.replace(old,new)
    p.write_text(s)

    p=Path("tests/test_train_lifecycle.py"); s=p.read_text()
    old='''        lambda root, run: _said(root, run, begin=["008"], by="person").split(" (")[0],'''
    new='''        lambda root, run: (asked_about(factory, root, [NAME]),
                               _said(root, run, begin=["008"], by="person"))[1].split(" (")[0],'''
    assert old in s; s=s.replace(old,new)
    p.write_text(s)
    EOF
    grep -n "^from train_driver" tests/test_train_lifecycle.py tests/test_land_question.py tests/test_land_base.py; grep -n "^from land_helpers" -A30 tests/test_land_base.py | grep -n ")" | head -2
Exit: 0
Stages: 0 0 0
Output:
    tests/test_train_lifecycle.py:33:from train_driver import _run, drive_train, file_ruling
    tests/test_land_question.py:55:from train_driver import drive_train
    24:53-)
    26:55-# A train begun by the person or a batch is refused in an agent's session (688), and a builder

### Call 54

Command:
    grep -n "begin=.*person\|begin=" tests/test_land_question.py | head -30
Exit: 0
Stages: 0 0
Output:
    239:    code, out = _run(capsys, factory.train.cmd_train, root, begin=[seen.name, robot.name],
    295:    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person")
    307:    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person")
    333:    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person")
    1087:    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person",
    1118:        code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person",
    1182:    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person",
    1203:    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="auto",
    1206:    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person",
    1397:    code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person",

### Call 55

Command:
    sed -n 236,242p tests/test_land_question.py; python3 - <<'EOF'
    import re
    from pathlib import Path
    pat=re.compile(r'^(\s*)(?:code, \w+ = _run\(capsys, (?:factory\.train|L)\.cmd_train, root, |L\.cmd_train\(root, )begin=(\[[^\]]*\]), by="person"')
    for f in ["tests/test_land_base.py","tests/test_land_question.py"]:
        p=Path(f); lines=p.read_text().splitlines(keepends=True); out=[]; n=0
        for ln in lines:
            m=pat.match(ln)
            if m:
                out.append(f"{m.group(1)}asked_about(factory, root, {m.group(2)})\n"); n+=1
            out.append(ln)
        s="".join(out)
        print(f,n)
        p.write_text(s)
    p=Path("tests/test_land_question.py"); s=p.read_text()
    s=s.replace("from train_driver import drive_train\n","from train_driver import asked_about, drive_train\n",1); p.write_text(s)
    EOF
Exit: 0
Output:
        seen, seen_folder = _found(root, "seen", "seen's one")
        robot, robot_folder = _found(root, "robot", "robot's one")
        code, out = _run(capsys, factory.train.cmd_train, root, begin=[seen.name, robot.name],
                         by="person")  # fmt: skip
        assert code == 0 and out["state"] == "begun", out
        path = seen_folder / "decisions.md"
    tests/test_land_base.py 10
    tests/test_land_question.py 8

### Call 56

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_land_question.py"); s=p.read_text()
    old='''    code, out = _run(capsys, factory.train.cmd_train, root, begin=[seen.name, robot.name],
                         by="person")  # fmt: skip'''
    new='''    asked_about(factory, root, [seen.name, robot.name])
    '''+old
    assert old in s; s=s.replace(old,new,1); p.write_text(s)
    EOF
    grep -n 'by="person"' tests/test_land_base.py | grep -v asked; grep -n "asked_about" tests/test_land_base.py | head -3; sed -n 19,35p tests/test_land_base.py
Exit: 0
Output:
    1381:    asked_about(factory, root, ["001"])
    1438:        asked_about(factory, root, ["001"])
    1531:    asked_about(factory, root, ["001", "002"])
    import in_process
    import pytest
    from factory_helpers import (
        ROOT,
        _folder,
        _load,
        _recorded,
        git_calls,
        needs_uv,
        said_calls,
    )
    from land_helpers import (
        OWN,
        REGISTER,
        REVIEWED,
        _config,
        _gated,

### Call 57

Command:
    sed -n 36,56p tests/test_land_base.py
Exit: 0
Output:
        _hook,
        _landing,
        _move,
        _pass_behaviour,
        _plugin,
        _ready,
        _replies,
        _repo,
        _resnap,
        _resolving,
        _run,
        _stack,
        _train,
        _verdict,
        factory,
        sdlc,
    )

    # A train begun by the person or a batch is refused in an agent's session (688), and a builder
    # may run this suite in one: each test here runs as the person unless it sets the marker.

### Call 58

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_land_base.py"); s=p.read_text()
    old='''    factory,
        sdlc,
    )

    # A train begun'''
    new='''    factory,
        sdlc,
    )
    from train_driver import asked_about

    # A train begun'''
    assert old in s; s=s.replace(old,new,1); p.write_text(s)
    p=Path("tests/test_train_lifecycle.py"); s=p.read_text()
    s=s.replace("from train_driver import _run, drive_train, file_ruling","from train_driver import _run, asked_about, drive_train, file_ruling",1); p.write_text(s)
    EOF
    uv run --group dev ruff check tests plugins | tail -2; uv run --group dev ruff format --check tests plugins | tail -1; uv run --group dev pytest -q -n 6 tests/test_land_base.py tests/test_land_question.py tests/test_train_lifecycle.py 2>&1 | grep -E "^FAILED|passed|failed" | sed 's/ - .*//'
Exit: 0
Stages: 0 0 0
Output:
    All checks passed!
    317 files already formatted
    273 passed in 50.44s
    [This command modified 2 files you've previously read: tests/test_train_lifecycle.py, tests/test_land_base.py. Call Read before editing.]

### Call 59

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 835 > /tmp/835-check.log 2>&1; echo exit $?; grep -E "^FAILED|^ERROR| passed| failed" /tmp/835-check.log | sed 's/ - .*//' | sort -u | head -30; tail -4 /tmp/835-check.log
Exit: 0
Output:
    exit 1
            vouched, its attempt failed, ran another command than the base branch's `[commands] build`, or
    4 failed, 1652 passed, 1 skipped in 244.76s (0:04:04)
    9 passed, 786 deselected in 4.86s
    FAILED tests/test_train_gate.py::test_a_docs_only_fix_reuses_the_green_build
    FAILED tests/test_train_gate.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[build-when]
    FAILED tests/test_train_gate.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[moved-base]
    FAILED tests/test_train_gate.py::test_reusable_build_answers_each_earlier_build
    FAILED tests/test_train_gate.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[build-when] - AssertionError: {'refusals': ['train --begin --by person lands only what its question asked about, and no landing question is recorded that
    FAILED tests/test_train_gate.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[moved-base] - AssertionError: {'refusals': ['train --begin --by person lands only what its question asked about, and no landing question is recorded that
    FAILED tests/test_train_gate.py::test_reusable_build_answers_each_earlier_build - AssertionError: {'refusals': ['train --begin --by person lands only what its question asked about, and no landing question is recorded that reads, so none ask
    Remote gate red (red at gate (1): pytest): run 53167070051

### Call 60

Command:
    grep -n 'by="person"' tests/test_train_gate.py; grep -n "^from train_driver" tests/test_train_gate.py
Exit: 0
Output:
    770:    code, out = _run(capsys, factory.train.cmd_train, root, begin=names, by="person")
    998:    code, out = _run(capsys, factory.train.cmd_train, root, begin=["1", "2"], by="person")
    31:from train_driver import drive_train, fake_claude, verdict

### Call 61

Command:
    sed -n 985,1000p tests/test_train_gate.py; grep -n "by=by\|by: str" tests/test_train_gate.py | head
Exit: 0
Stages: 1 0
Output:
            "failed": [("BUILD: PASS", "BUILD: FAIL", False), ("Verdict: PASS", "Verdict: FAIL", True)],
            "other command": [("Command: true", "Command: make slow", True)],
            "itself reused": [("Exit: 0\n", "Exit: 0\nReused: land-0 attempt 1, build 0\n", True)],
        }.items():
            for old, new, vouch in rewrites:
                _rewrite_build(bb, old, new, vouch)
            assert answer(state) is None, why
            factory._vouch(bb, folder, path, text)
            path.write_text(text, encoding="utf-8", newline="\n")
            assert answer(state) == found, f"{why}, put back"

        code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
        assert code == 0, out
        code, out = _run(capsys, factory.train.cmd_train, root, begin=["1", "2"], by="person")
        assert code == 0 and out["order"][-1] == bb.name, out
        drive_train(factory, root, capsys, until=until)

### Call 62

Command:
    uv run --group dev pytest -q tests/test_train_gate.py -k "test_reusable_build_answers_each_earlier_build" 2>&1 | grep -E "^tests/.*:[0-9]+|^>" | head
Exit: 0
Stages: 1 0 0
Output:
    >       bb, _ = _kept_then_fixed(tmp_path, capsys, "docs/bb.md", until=until)
    tests/test_train_gate.py:954:
    >       assert code == 0 and out["order"][-1] == bb.name, out
    tests/test_train_gate.py:771: AssertionError

### Call 63

Command:
    sed -n 745,775p tests/test_train_gate.py
Exit: 0
Output:
            tmp_path, build="true", when=when, sensitive=[*(sensitive or []), LIGHT_PATH]
        )
        aa = _ready(root, "aa", {"aa.txt": "aa\n"})
        bb = _ready(root, "bb", {"src/bb.py": "bb = 1\n"})
        _move(root, 1)
        _begin(root, capsys, "auto", "2")
        review, arbitrate = _keeping(bb.name)
        first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)
        assert ("build", bb.name) in [(r["next"], r.get("change")) for r in first], "built once"
        assert [e["change"] for e in first[-1]["ejected"]] == [bb.name], first[-1]
        _patched(bb, capsys, fixed)
        if how == "moved":
            _move(root, 2)
        if before is not None:
            before(bb)
        names = ["1", "2"] if how == "batch" else ["2"]
        code, out = _run(capsys, factory.train.cmd_train, root, begin=names, by="person")
        assert code == 0 and out["order"][-1] == bb.name, out
        del aa
        return bb, drive_train(factory, root, capsys, until=until)

### Call 64

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_train_gate.py"); s=p.read_text()
    s=s.replace("from train_driver import drive_train, fake_claude, verdict","from train_driver import asked_about, drive_train, fake_claude, verdict",1)
    for old in ['''    code, out = _run(capsys, factory.train.cmd_train, root, begin=names, by="person")''',
                '''    code, out = _run(capsys, factory.train.cmd_train, root, begin=["1", "2"], by="person")''']:
        assert s.count(old)==1
        names=old.split("begin=")[1].split(", by")[0]
        s=s.replace(old, f"    asked_about(factory, root, {names})\n"+old)
    p.write_text(s)
    EOF
    uv run --group dev ruff check tests | tail -1; uv run --group dev pytest -q -n 6 tests/test_train_gate.py 2>&1 | grep -E "^FAILED|passed|failed" | sed 's/ - .*//'
Exit: 0
Stages: 0 0 0
Output:
    All checks passed!
    77 passed in 25.41s

### Call 65

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 835 > /tmp/835-check.log 2>&1; echo exit $?; grep -E "^FAILED|^ERROR| passed| failed" /tmp/835-check.log | sed 's/ - .*//' | sort -u | head -20; tail -4 /tmp/835-check.log
Exit: 0
Output:
    exit 0
    ✔ Validation passed
    9 passed, 786 deselected in 2.26s
    Remote gate passed: run 53167994683

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

