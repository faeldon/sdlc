# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7fa33545-4d6b-4807-8379-3f96e0ed7b27
Task: build

### Call 1

Command:
    ls .sdlc/work/635-autopilot-checks-after-begin && cat .sdlc/work/635-autopilot-checks-after-begin/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **`train --begin --by autopilot` runs the due checks itself before writing the train state.** Begin would then run a host's commands without its own `accept` step, its machine-pool hold or its land-step record. Autopilot and the person's
    - **Run `accept` before `--begin` for changes `land-check` doesn't mark `behind`, and after it only for far-behind ones.** That keeps two rules for when checks run, decided outside `accept_due()`, and the far-behind changes would still need
    - **A failed `accept` record as a refusal in `_land_readiness()`, so the train's reading ejects it, as 632 R7 did for an unseen cases result.** This changes the person's landing: their loop would pause on an eject where today it stops at `c
    - **A new ejection cause, `accept`, as the notes lean.** It needs `EJECT_CAUSES` in core `sdlc`'s `retro.py` and a new kind for every reader of ejections. A change put out before its commit is already recorded as a `refusal` (`_record_left_
    - **The fault only for a failed or timed-out record.** A refused `accept` run records no attempt, so autopilot would have no way to take that change out except `train --stop` for the whole batch.
    - **The train's words (`ejected by the train: …`) for the hold.** These would replace the words 529 R13 pins, and the person would see two wordings for the same hold depending on when it happened.
    - **The subtraction: no bring-up in autopilot's trains, leaving far-behind changes out.** No far-behind change would then ever land under autopilot, and every one of them would become the person's.
    - **Another subtraction: autopilot following the land skill.** Autopilot is a script loop with no model to follow a `SKILL.md`. Its one yes approves a bounded run of `factory.py` commands. The shared rule is in the script (`accept_due()` th

    ## Verification

    - `./check.sh` is green: ruff, the format check, pytest, and `claude plugin validate --strict`.
    - To see the new tests on their own: `uv run --group dev pytest -q tests/test_autopilot.py tests/test_train.py -k "begin_names_after or far_behind_change_whose_checks or fail_after_begin or eject or every_change_left or out_of_time or curre
    - `factory.py accept <NNN>` from this change's worktree runs `checks.md`'s *Autopilot's checks are said to run after --begin* section green.
    - For the person: on a host with acceptance checks, watch one autopilot run land a batch that has a far-behind change. Its train should reach that change's commit, with `land-accept.md` showing one `By: autopilot` attempt on the brought-up

    ?? .sdlc/work/635-autopilot-checks-after-begin/
    51ef2052 Close 634-put-back-keeps-a-stopped-rounds-edits
    1023b308 A train puts a change back even when its round left code edits
    6f4275d3 Close 636-unseen-cases-under-their-head

### Call 2

Command:
    wc -l plugins/factory/scripts/{autopilot,train,landing}.py && grep -n "def land_batch\|def train_ran\|TRAIN_COMMANDS\|CHECKS_TIMED_OUT\|def _failed\|def commands\|_accept_state\|_accept_last\|_checks_now" plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        2387 plugins/factory/scripts/autopilot.py
        4394 plugins/factory/scripts/train.py
        4456 plugins/factory/scripts/landing.py
       11237 total
    98:# commands are `TRAIN_COMMANDS`.
    124:TRAIN_COMMANDS = {
    855:def commands(step: str, **fill: object) -> list[list[str]]:
    865:def _failed(result: dict) -> str | None:
    1082:    checks, why = factory.landing._checks_now(folder, tree)
    1511:CHECKS_TIMED_OUT = "its acceptance checks timed out"
    1514:def land_batch(main: Path, state: dict, names: list[str]) -> dict:
    1533:            factory.landing._checks_now(folder, tree)[0]
    1534:            and factory.landing._accept_state(tree, folder) != "PASS"
    1536:            if (factory.landing._accept_last(tree, folder) or {}).get("timed_out"):
    1537:                held[name] = CHECKS_TIMED_OUT
    1543:                held[name] = CHECKS_TIMED_OUT if late else "its acceptance checks didn't pass"
    1587:def train_ran(
    1597:    ran = run_step(main, list(TRAIN_COMMANDS["run"]), main)
    1613:        results.append(stop := run_step(main, list(TRAIN_COMMANDS["stop"]), main))
    1925:                    run_step(main, list(TRAIN_COMMANDS["cancel"]), main)

### Call 3

Command:
    grep -n "^def \|^[A-Z_]* = " plugins/factory/scripts/train.py | head -120
Exit: 0
Stages: 0 0
Output:
    2452:def _gate_reused(gate: dict) -> dict | None:
    2466:LAND_FIX_CARRIED = "runs/land-fix-carried"
    2471:UNMADE_FIX = (
    2477:def _carry_fix(tree: Path, folder: Path, fix: dict | None) -> str | None:
    2496:def _record_ejection(folder: Path, cause: str, train: str | None) -> str | None:
    2518:def _train_eject(main: Path, state: dict, ident: str) -> int:
    2570:def _amend_left(tree: Path, folder: Path, edits: dict | None) -> str | None:
    2576:def _train_stop(main: Path, state: dict) -> int:
    2638:MARSHAL_WHYS = ("plan", "round", "loop", "resolution", "fault")
    2639:MARSHAL_ANSWERS = {
    2643:RULING_ANSWERS = ("CONTINUE", "PUT BACK", "STOP", "ORDER")
    2645:PAIRED_FAULTS = 2
    2648:def marshal_on(state: dict) -> bool:
    2653:def _marshal_calls(state: dict) -> list[dict]:
    2657:def _call_for(state: dict, failure: str | None) -> dict | None:
    2664:def _next_call(folder: Path, state: dict) -> int:
    2675:def _record_failure(state: dict, key: str, cause: str, hit: str) -> dict | None:
    2689:def _loops(state: dict, row: dict | None) -> bool:
    2699:def _marshal_due(state: dict, failure: str | None) -> bool:
    2705:def _ask_marshal(state: dict, trees: dict[str, Path], why: str, name: str,

### Call 4

Command:
    sed -n 90,140p plugins/factory/scripts/autopilot.py && sed -n 850,880p plugins/factory/scripts/autopilot.py && sed -n 1490,1660p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        (`landing.deploy_said()`); None when there is none. A close that ran none has no state."""
        for d in deploys:
            if d.get("change") in landed and d.get("state") not in (None, "done"):
                return f"{d['change']}'s deploy {factory.train.deploy_said(d)}"
        return None


    def pushed(main: Path, name: str) -> bool:
        """Whether change `name`'s `Close` commit is on its base branch's upstream: its close pushed."""
        base = factory._base(main)
        if not base:
            return False
        upstream = factory._git(main, "for-each-ref", "--format=%(upstream)", f"refs/heads/{base}")
        rec = factory.closes(main, base)[0].get(name)
        if not upstream or not rec:
            return False
        close = factory._git(main, "log", "--first-parent", "--format=%H %s", base) or ""
        sha = next((ln.split()[0] for ln in close.splitlines()
                    if ln.split(" ", 1)[-1] == f"{factory.CLOSE_PREFIX}{name}"), None)  # fmt: skip
        if not sha:

### Call 5

Command:
    sed -n 769,1000p plugins/factory/scripts/train.py
Exit: 0
Output:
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

### Call 6

Command:
    sed -n 2490,2640p plugins/factory/scripts/train.py && sed -n 414,490p plugins/factory/scripts/train.py
Exit: 0
Output:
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

### Call 7

Command:
    grep -n "def accept_due\|def _accept_last\|def _accept_state\|def _checks_now\|CASES_WAY\|def cases_unseen" plugins/factory/scripts/landing.py
Exit: 0
Output:
    2426:def _checks_now(folder: Path, tree: Path) -> tuple[list[dict], str | None]:
    2520:def _accept_last(root: Path, folder: Path, settled: bool = False) -> dict | None:
    2531:def _accept_state(root: Path, folder: Path, settled: bool = False) -> str | None:
    2905:def accept_due(root: Path, folder: Path, checks: list) -> bool:
    2923:CASES_WAY = "/sdlc-factory:land {id} shows the result and asks"
    2944:def cases_unseen(
    3015:        way = CASES_WAY.format(id=folder.name.split("-")[0])

### Call 8

Command:
    sed -n 2426,2560p plugins/factory/scripts/landing.py && sed -n 2895,2925p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def accept_due(root: Path, folder: Path, checks: list) -> bool:
        """Whether change `folder`'s acceptance checks must run before its landing commit, the one
        rule `_land_readiness()` (its `before`) and `train --begin` (its `accept`) read (632 R5): it
        has `checks`, isn't committed yet (`stage: test`, or a change shipped whose commit failed,
        316), and has no `PASS` from `_accept_state()` on its build as it stands."""
        if not checks:
            return False
        meta = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
        uncommitted = meta.get("stage") == "test" or factory._commit_failed(root, folder)
        return uncommitted and _accept_state(root, folder) != "PASS"


    # The lines under a change's cases (`_cases_shown()`) that only the person accepts (632 R6): a
    # host's `scope unread` is shown before the question, and is no result.
    CASES_RESULTS = ("  - failed: ", "  - hit the environment: ", "  - inconclusive: ", "  - skipped: ")
    # How a change whose cases gave a result the landing's question never showed is left out (632 R6,
    # R7), and its way on.
    CASES_UNSEEN = "its skills' cases {results}, which the landing's question never showed"
    CASES_WAY = "/sdlc-factory:land {id} shows the result and asks"

### Call 9

Command:
    grep -n "land_batch\|def test_autopilot_runs_no_paid_or_unlisted_command\|def test_autopilot_holds_a_check_out_of_time\|def test_land_batch_skips_a_current_pass\|def _named\|CHECKS_TIMED_OUT" tests/test_autopilot.py | head -60
Exit: 0
Stages: 0 0
Output:
    376:    got = ap.land_batch(tmp_path, state, [stepped, plain])
    404:    got = ap.land_batch(tmp_path, state, [probed, plain])
    434:    got = ap.land_batch(tmp_path, state, [unbuilt, plain])
    445:def test_land_batch_skips_a_current_pass(tmp_path, monkeypatch) -> None:
    467:    got = ap.land_batch(tmp_path, state, [passed, plain])
    472:def test_autopilot_holds_a_check_out_of_time_and_never_reruns_it(tmp_path, monkeypatch) -> None:
    497:    got = ap.land_batch(tmp_path, state, names)
    1145:    assert state["config"]["land_batch"] == 5, "land.batch fixed at --begin"
    1801:def _named(argv: list[str]) -> bool:
    2358:def test_autopilot_runs_no_paid_or_unlisted_command(tmp_path, capsys, monkeypatch) -> None:
    4164:def test_land_batch_reads_a_deploy_stop(tmp_path, monkeypatch) -> None:
    4182:    got = ap.land_batch(tmp_path, state, [name])
    4191:    assert ap.land_batch(tmp_path, state, [name])["deploy_stop"] == (
    4196:    assert ap.land_batch(tmp_path, state, [name])["deploy_stop"] == (
    4200:    assert "deploy_stop" not in ap.land_batch(tmp_path, state, [name])
    4220:    got = ap.land_batch(tmp_path, state, [name])
    4316:def test_land_batch_holds_a_change_that_sets_a_close_key(tmp_path, monkeypatch) -> None:
    4337:    got = ap.land_batch(tmp_path, state, [sets, plain])

### Call 10

Command:
    sed -n 330,520p tests/test_autopilot.py && sed -n 1795,1815p tests/test_autopilot.py
Exit: 0
Output:
    ALLOWED = {tuple(t) for ts in ap.AUTOPILOT_STEPS.values() for t in ts}


    def _named(argv: list[str]) -> bool:
        """Whether `argv` is one of `AUTOPILOT_STEPS`' templates, filled, or a landing's step."""
        for template in ALLOWED | {tuple(t) for t in ap.TRAIN_COMMANDS.values()}:
            if template[0] == "land-check" and argv[0] == "land-check":
                return True
            if template[:2] == ("train", "--begin") and argv[:2] == ["train", "--begin"]:
                return argv[-2:] == ["--by", "autopilot"]
            if len(template) == len(argv) and all(
                t.startswith("{") or t == a for t, a in zip(template, argv, strict=True)
            ):
                return True
        return False


    def test_build_step_runs_only_the_named_commands(tmp_path, capsys, monkeypatch) -> None:

### Call 11

Command:
    sed -n 2358,2470p tests/test_autopilot.py
Exit: 0
Output:
        (root / ".sdlc" / "work" / NAME / "build" / "round-1.md").unlink()
        with _under_lock(root, monkeypatch) as held:
            assert held
            code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0, out
        assert "- CONTRACT: <invariant>: <why>" in sent[-1] and "- RELAX:" in sent[-1]
        assert ".sdlc/SDLC.md" in sent[-1]


    # ---------------------------------------------------------------- round 1: the env an agent gets


    def test_an_agent_session_never_carries_the_loops_markers(tmp_path, capsys, monkeypatch) -> None:
        """R2: an agent `factory.py agent` starts under autopilot's run runs without
        `AUTOPILOT_RUN_ENV` or the train's `TRAIN_RUN_ENV`, so nothing the builder runs with its Bash
        can pass `--by autopilot`; every other variable is passed on."""
        root = _change(tmp_path)
        real, seen = factory.subprocess.run, []

        def run(argv, *a, **k):

### Call 12

Command:
    grep -n "^class Steps\|^def _one_change\|^HAPPY" tests/test_autopilot.py
Exit: 0
Output:
    1302:HAPPY = ["build", "gate", "review", "approve", "done"]
    1341:class Steps:
    1923:def _one_change(tmp_path, capsys, monkeypatch, readings, toml: str = ENABLED, draft=None) -> tuple:

### Call 13

Command:
    sed -n 1341,1500p tests/test_autopilot.py
Exit: 0
Output:
        return _run(capsys, ap.cmd_autopilot, root, "run")


    def test_autopilot_end_to_end(tmp_path, capsys, monkeypatch) -> None:
        """The spec's dry run: two seeds, the second depending on the first, both opened; the second
        built only after the first's `Close` commit (R13); both landed by=autopilot; a summary naming
        both and every call."""
        root = _repo(tmp_path)
        steps = Steps(
            root,
            monkeypatch,
            {S1: _draft("keep-drafts"), S2: _draft("show-drafts", depends=f"[{S1}]")},
            [[S1, S2], []],
        )
        steps.items = SEEDS[:2]
        (root / ".sdlc" / "DIRECTION.md").write_text(DIRECTION, encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-qm", "direction")
        kept = {p: (root / p).read_bytes() for p in (".sdlc/work/inbox.md", ".sdlc/DIRECTION.md")}
        _begin(root, capsys)

### Call 14

Command:
    grep -n "def _checked_behind\|def test_a_far_behind_changes_checks_run_once\|def test_begin_refuses_a_batch_whose_every_change_has_an_unseen\|def test_.*eject\|moved_undo\|def _train_repo\|^def _" tests/test_train.py | head -80
Exit: 0
Stages: 0 0
Output:
    3189:def _step(nxt: str, **parts) -> dict:
    3194:def test_a_train_stops_at_a_reask_and_never_ejects_for_it(tmp_path, capsys, monkeypatch) -> None:
    3229:def _answers(monkeypatch, results: list[dict]) -> list:
    3457:def test_a_refusal_with_nothing_changed_stays_an_eject_naming_it(tmp_path, capsys) -> None:
    3566:def test_a_refusal_with_no_print_stays_an_eject(tmp_path, capsys, monkeypatch, how) -> None:
    3699:def test_train_run_ejects_a_gate_fault_and_lands_the_rest(tmp_path, capsys, monkeypatch) -> None:
    3941:def _killed_at_its_gate(tmp_path: Path, capsys, popen: dict, kill) -> None:
    4054:def test_an_ejection_that_cant_be_recorded_still_ejects(tmp_path, capsys) -> None:
    4295:def _checks(tree: Path, *checks: tuple[str, str]) -> Path:
    4303:def _sha(path: Path) -> str:
    4309:def _to_the_stack(root: Path, capsys, trees: list[Path], by: str = "person") -> None:
    4394:def test_checks_failing_as_stacked_pause_as_a_review_ejection(tmp_path, capsys, monkeypatch):
    4441:def _judging(tmp_path: Path, monkeypatch, current: list[dict]) -> tuple[Path, Path, dict]:
    4455:def _judged(folder: Path, reply: str, sha: str | None = None) -> None:
    4643:def _build_repo(
    4864:def _as_person():
    4875:def _patched(tree: Path, capsys, fixed: str, text: str = "said more\n") -> None:
    4907:def _kept_then_fixed(
    5046:def _newest_build_record(tree: Path) -> tuple[str, str]:
    5104:def _ran_in_full(bb: Path, readings: list[dict]) -> None:

### Call 15

Command:
    grep -rn "def _checked_behind\|def test_a_far_behind_changes_checks_run_once\|def test_begin_refuses_a_batch_whose_every_change\|moved_undo" tests/*.py | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_land.py:5622:    assert "moved_undo" not in out["put_back"][0], out
    tests/test_land.py:5629:    assert "moved_undo" not in out["put_back"][0], out
    tests/test_land.py:5705:    assert code == 0 and out["put_back"][0]["moved_undo"] == moved["undo"], out
    tests/test_land.py:5735:    assert "moved_undo" not in out["put_back"][0], "the move is undone: no undo to offer"
    tests/test_land.py:5754:    assert "moved_undo" not in out["put_back"][0], out
    tests/test_land.py:5777:    assert "moved_undo" not in out["put_back"][0], out
    tests/test_train.py:9863:def test_begin_refuses_a_batch_whose_every_change_has_an_unseen_cases_result(
    tests/test_train.py:9921:def _checked_behind(root: Path) -> Path:
    tests/test_train.py:9988:def test_a_far_behind_changes_checks_run_once_after_begin_and_the_commit_needs_nothing(

### Call 16

Command:
    sed -n 9780,10080p tests/test_train.py
Exit: 0
Output:
        assert (reading["next"], reading["change"]) == ("commit", tree.name), reading
        assert reading["before"] == [], reading


    @needs_uv
    @pytest.mark.parametrize("due", [True, False])
    def test_one_rule_says_whether_a_changes_checks_are_due(tmp_path, capsys, monkeypatch, due) -> None:
        """632 R5: `landing.accept_due()` is the one rule: `--begin`'s `accept` and the commit step's
        `before` both follow it, a change with no checks listed when it says so, and one whose checks
        never ran not listed when it says not."""
        root = _repo(tmp_path)
        plain = _ready(root, "aa", {"aa.txt": "aa\n"})
        checked = _ready(root, "bb", {"bb.txt": "bb\n"})
        _checks(checked, ("Its file", "test -f bb.txt"))
        monkeypatch.setattr(factory.landing, "accept_due", lambda *a, **k: due)
        code, out = _begun(root, capsys, plain, checked)
        assert out["accept"] == ([plain.name, checked.name] if due else []), out
        for tree in (plain, checked):
            before = factory.landing._land_readiness(tree, _folder(tree), "person")["before"]
            assert ("accept" in before) is due, before

### Call 17

Command:
    sed -n 678,770p plugins/factory/scripts/train.py && sed -n 4295,4310p tests/test_train.py && grep -n "def _behind_one" -A15 tests/test_train.py && grep -n "eject=" tests/test_train.py | head -5
Exit: 0
Stages: 0 0
Output:
    9769-    """The base branch's `[land] behind` at 1, so a change one commit behind is far behind."""
    9770-    (root / ".sdlc" / "factory.toml").write_text("[land]\nbehind = 1\n", "utf-8", newline="\n")
    9771-    _git(root, "add", "-A")
    9772-    _git(root, "commit", "-q", "-m", "land.behind = 1")
    9773-
    9774-
    9775-def _cases_for(monkeypatch, *slugs: str) -> None:
    9776-    """`sdlc.py` as it is, but for `preflight`'s cases part, which says the diff of each change
    9777-    named by its slug reaches a skill's case: a scratch repo has none."""
    9778-    real = factory._sdlc
    9779-
    9780-    def fake(args: list[str], cwd: Path, **kw):
    9781-        code, data, out = real(args, cwd, **kw)
    9782-        if args[0] == "preflight" and data is not None and args[1].endswith(slugs):
    9783-            data["cases"] = {"available": True, "scope": ["reopen-drafts"]}
    1580:    code, ejected = _run(capsys, factory.train.cmd_train, root, eject=two)
    2320:    code, ejected = _run(capsys, factory.train.cmd_train, root, eject=tree.name)
    3402:    code, ejected = _run(capsys, factory.train.cmd_train, root, eject=one)
    3807:        code, out = _run(capsys, factory.train.cmd_train, root, eject="2")
    6797:        code, out = _run(capsys, factory.train.cmd_train, root, eject=one)

### Call 18

Command:
    grep -n "def accept_build\|def accept_path\|def read_gate_file" -A14 plugins/factory/scripts/factory.py | head -70
Exit: 0
Stages: 0 0
Output:
    13005-    rel = (folder / "intent.md").relative_to(root).as_posix()
    13006-    return (
    13007-        run_records.frontmatter(_git(root, "show", f"HEAD:{rel}") or "").get("stage") != "shipped"
    13008-    )
    --
    13011:def accept_build(root: Path, folder: Path) -> str:
    13012-    """The build an accept attempt ran on: before the landing commits the change (`stage: build`,
    13013-    where `precheck` runs, and `stage: test`, the same digest at both, 308 R6), a digest of every
    13014-    path it touches outside its folder but what can never land (`_landing_hashes()`, 422) and of
    13015-    its `checks.md`, so the record, in the folder, never changes the identity it records; after,
    13016-    its commit (`landed_build()`). A change ship stamped whose commit failed (`_commit_failed()`)
    13017-    keeps the digest: ship writes only in its folder, so a rerun matches the `PASS` it shipped
    13018-    on, and an edit since doesn't (308 R12)."""
    13019-    meta = run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    13020-    stage = meta.get("stage")
    13021-    uncommitted = stage == "shipped" and _commit_failed(root, folder)
    13022-    if stage not in ("build", "test") and not uncommitted:
    13023-        return landed_build(root)
    13024-    base = _base(root)
    13025-    digest = hashlib.sha256()

### Call 19

Command:
    git grep -n "autopilot's, before its train\|and autopilot before its\|before its train" -- docs plugins README.md | head; git grep -n "\-\-eject" -- plugins/factory/README.md | head -20
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:3025:`By: train`; autopilot's, before its train, `By: autopilot`; a loop's attempt recorded before its
    plugins/factory/scripts/factory.py:13051:    changed ones both the read-only list and the approver cleared; and autopilot before its
    plugins/factory/skills/land/SKILL.md:76:of this skill ended before its train did. Then say so, with its `live`, `landed` and `ejected`
    plugins/factory/README.md:274:  named, or about a teammate's commits to fold, stops it for `/sdlc:close NNN`. `train --eject`
    plugins/factory/README.md:363:  `--eject` refuses and `--stop` says so, the branch left where it was). A running or stopped
    plugins/factory/README.md:367:  each path for you to keep or discard before running `--eject` again. A done patch round on it is
    plugins/factory/README.md:2000:`--eject`, `--stop`, `--patch`, opening a train's own patch round, and `--aside`, setting a
    plugins/factory/README.md:2129:train's run lock is refused to a second `--run`, `--begin`, `--eject`, `--stop`, `--patch` and

### Call 20

Command:
    sed -n 3015,3035p docs/REFERENCE.md; sed -n 13040,13065p plugins/factory/scripts/factory.py; sed -n 265,285p plugins/factory/README.md; sed -n 355,372p plugins/factory/README.md
Exit: 0
Output:
      change whose cases failed, hit the sandbox, were inconclusive or were skipped after your yes
      (its way on `/sdlc-factory:land <NNN>`, which shows the result and asks; the rest lands) and
      lines. A change ejected because its landing review kept changes is built again by
      a patch round (below): `/sdlc-factory:build NNN` offers the kept lines, and its next landing is
      never clear until a done patch round names them (an `unbuilt` signal). The same holds
      for an answer the build doesn't follow, a fix an earlier landing carried
      (`runs/land-fix-carried`), a running patch round, whose signal says to wait for it, and one that
      stopped. A train that ejects or stops a
      change puts it back at its commit as it was before the train, its landing records back in its
      folder and the code of each round the train patched carried onto it (where that won't apply,
      `--eject` refuses and `--stop` says so, the branch left where it was). A running or stopped
      round's edits, and anything else uncommitted outside the change's folder, come back uncommitted
      on that commit, never committed, their tree named in the train's state before the branch moves
      and in the output's `edits`; where they won't apply there, nothing moves, and the refusal names
      each path for you to keep or discard before running `--eject` again. A done patch round on it is
      amended into that commit (`Patched (patch-<k>): …`) when
      the next train names `commit` for it, before the train records its pre-train commit, so a later
      put-back keeps it. A train state written before this held a fix the landing no longer makes:
      its reading stops, naming it, and `train --stop` carries it for a patch round. A
      landing command's refusal (a stray file, a refused commit) stops the train at that change; a

### Call 21

Command:
    git grep -n "no fault\|eject <NNN>\|--eject <" -- plugins/factory/README.md docs/ | head; grep -n "accept" plugins/factory/README.md | grep -in "autopilot" | head
Exit: 0
Stages: 0 0 0
Output:
    27:912:  batch never passes itself over it, autopilot holds the change for you, and no agent, `accept` or
    28:1006:| `precheck` | `build` | `factory.py precheck <NNN>`, which the supervisor or autopilot runs once the decision is in, for a change with a `checks.md`: its acceptance checks run when every command is on the read-only list, else held,

### Call 22

Command:
    grep -n "eject" plugins/factory/README.md | head -40; grep -n "^#" plugins/factory/README.md | grep -in autopilot
Exit: 0
Stages: 0 0
Output:
    350:  3 rounds a change, a set-aside one counted. The train stops for you, `eject` with `cause` `patch`, on a fourth round; on a
    354:  raised decision). Autopilot's train never patches: it ejects a gate's fault and stops on kept
    355:  lines. A change ejected because its landing review kept changes is built again by
    360:  stopped. A train that ejects or stops a
    363:  `--eject` refuses and `--stop` says so, the branch left where it was). A running or stopped
    367:  each path for you to keep or discard before running `--eject` again. A done patch round on it is
    374:  ejection and no new question, and a rerun with nothing in its worktree changed reads it as an
    375:  ejection, saying so, and leaves the change out. Answer
    402:  it, is no failure: the loop stops, ejecting nothing, and its way on is `factory.py accept <NNN>`
    530:  `■ Machine`. It never changes a verdict, an exit or a record line. A bisect's red next to a green ejects
    1413:                                starts; a stop or an eject names the step it stopped after and
    1496:  runs/ejections.jsonl          each time a landing train put the change back, or its begin left
    1501:                                ejections and stops as overrides; a row that can't be written
    1502:                                is a problem in the eject's or stop's output, never a refusal
    1511:                                eject or stop took off the branch, its words read from
    2000:`--eject`, `--stop`, `--patch`, opening a train's own patch round, and `--aside`, setting a
    2129:train's run lock is refused to a second `--run`, `--begin`, `--eject`, `--stop`, `--patch` and
    15:1675:# builder = "high"                         # keys: every role, autopilot-planner, intent-writer,
    19:1690:# enabled = true                           # off until set: autopilot refuses to begin
    26:1790:## Autopilot

### Call 23

Command:
    sed -n 205,245p plugins/factory/README.md; sed -n 1790,1830p plugins/factory/README.md | grep -n "accept\|check\|land" ; sed -n 1490,1515p plugins/factory/README.md
Exit: 0
Output:
      runs/ejections.jsonl          each time a landing train put the change back, or its begin left
                                    it out (a refusal): when (at), its
                                    landing round (land), why (cause: gate, review, refusal,
                                    stop, patch or marshal) and which train (train, when it began), so the
                                    retrospective counts that landing's runs as waste, and its
                                    ejections and stops as overrides; a row that can't be written
                                    is a problem in the eject's or stop's output, never a refusal
      runs/marshal-<k>.md           the marshal's reply to a train's call k, filed vouched by agent
                                    --task marshal: its RULING:, WHY:, EVIDENCE: and ADD: lines
      runs/marshal-<k>.checked.md   the script's reading of that reply, vouched: CALL:, FAILURE:,
                                    RULING:, WHY:, EVIDENCE:, an ADD: <change>: <outcome> line
                                    for each change it added (joined, proposed for the next
                                    landing: <signals>, or refused: <why>, 604) and OUTCOME:
                                    acted, or fell back: <why>
      runs/land-fix-carried         R<n>: a fix a landing from before 456 stored, which a train's
                                    eject or stop took off the branch, its words read from
                                    decisions.md, written vouched; the next build offers it as a
                                    patch round's direction, and the landing's unbuilt signal
                                    names it until a done patch round does; read only while the
                                    ledger vouches for it

### Call 24

Command:
    sed -n 245,262p plugins/factory/README.md; sed -n 1805,1822p plugins/factory/README.md; git show --stat HEAD~5..HEAD | head -0; git log --oneline -12 | cat
Exit: 0
Stages: 0 0
Output:
    with its pull request, the run builds on, reads the train again at most once in `MERGE_EVERY` and
    begins no other train while it waits. At its end the train is left under way, and the summary
    names each proposed change with its pull request and `/sdlc-factory:land` as the way on.

    **No WAIT stops it, and none of its calls is yours.** An open default is answered as its default,
    a blocking call with its raiser's first option (`answer --by autopilot`), each
    ticked `→ decided by autopilot:`, each in the change's `runs/autopilot.md` and the run's
    head: illegal line count -- 0
    51ef2052 Close 634-put-back-keeps-a-stopped-rounds-edits
    1023b308 A train puts a change back even when its round left code edits
    6f4275d3 Close 636-unseen-cases-under-their-head
    a5e2ea9e Unseen cases read only their own head, and the docs name seed-spec's session
    8fa7f01d File 2026-12-27-26
    34e9f168 Close 632-landing-runs-once-on-the-yes
    c9573fba The landing's one yes runs its cases and checks once, on the tree that lands
    35ccf91d Close 631-tunes-point-to-each-other
    00e60de2 The factory's tune and the retrospective point to each other's tune
    12d11359 Close 633-idea-case-passes-its-own-endings
    9dc8b628 The idea case passes each ending the skill is allowed
    630a48cb Close 629-stop-one-agent-session

### Call 25

Command:
    sed -n 1994,2004p plugins/factory/README.md; grep -n "def _train_reading" -A60 plugins/factory/scripts/train.py | grep -n "done\|live" | head
Exit: 0
Stages: 0 0 0
Output:
    `runs/owed.md` and the busy locks, which the build skill reads after a context summary), and
    beside them each change's live agent session, its `runs/<agent>.sessions`
    newest id matched in one `claude agents --json` a sweep, and a `disagree` line where the lock and
    the session differ, shown and never a vote; the landing's batch, its
    signals and its question (`land-check`, whose `sdlc.py preflight` runs a host's `[cases] scope`, offline
    and free by the host's contract, inside `sdlc.py`, never `factory.py`), the train and its next step (`train`, with `--begin`, its
    `--eject`, `--stop`, `--patch`, opening a train's own patch round, and `--aside`, setting a
    pair's upper round aside; `train --run`, the
    loop that takes each step, under the run lock, and `--cancel`; the marshal's rulings on it,
    `agent --task marshal`, the loop's step `marshal`), each change's landing (`land`,
    `land --patched`, `resolve --onto`, `land-verdicts`), a patch round (`patch`, `gate --patch`,
    6:1037-        "base": base, "order": state["order"], "live": train_live(state),
    15:1046-    def done(step: str, name: str | None = None, **more) -> int:
    24:1055-        # What the marshal added and proposed (604 R12), here too since `done` removes the state.
    27:1058-        write_train(main, None if step == "done" else state)
    33:1064-        return done("stop", reason=why)
    40:1071-        return done("eject", name, reason=why, cause=cause, **more)
    47:1078-        return done("marshal", name, why=why, call=call["k"], failure=failure, reply=reply)

### Call 26

Command:
    sed -n 286,312p plugins/factory/README.md; sed -n 395,410p plugins/factory/README.md
Exit: 0
Output:
      its own last line, `sdlc.py status` shows its kept lines, and nothing is read into them. Do
      what its output says, then `sdlc.py deployed <NNN>`, then `/sdlc-factory:land` again. A
      deploy that exits with a code the base branch's `[commands] land_deploy_handover` lists is
      `waiting` on you instead: it stops the train the same way, the change landed, and the stop
      line by line (a signal too), each one not already passed (shown as passed otherwise) run then through
      `factory.py accept` behind the harness's own prompt (a failure stops that change and those after
      it, and a rebased change runs its acceptance checks again, by the loop itself: unattended only
      for the commands your yes showed, or, for one changed since, when every added or edited command
      passes the read-only list and the approver judges it harmless, its
      judgement filed in `build/land-<n>.checks.md`; the approver's word alone never runs one; a check
      stopped at its time limit, the repo's `[checks] timeout` or its own `Timeout:` line, shown beside
      it, is no failure: the loop stops, ejecting nothing, and its way on is `factory.py accept <NNN>`
      again, which lands the change if it passes, or leaving it out), and the
      skills' cases with their cost cap (a host's own, from its `[cases]` scope, or a scope that
      failed to read), shown `to run after your yes` and run after it through `factory.py cases`,
      behind the same prompt; a case that then fails, hits the sandbox, is inconclusive or is skipped
      (`cases --skip` when you decline the run) leaves its change out of the train, the rest landing,
      and its next landing's question shows each case that failed (with its failing graders and its
      traces), hit the sandbox, or was skipped, a host run that was inconclusive, and a scope that
      didn't read (its cap unknown, left out of the question's total), which that yes approves as

### Call 27

Command:
    grep -n "^def work_rel" -A12 plugins/factory/scripts/factory.py; sed -n 1,60p tests/test_autopilot.py | grep -n "import\|^ap\|^factory\|needs_uv"
Exit: 0
Stages: 0 0
Output:
    1568-def max_runs(cfg: dict) -> int:
    1569-    """The most agent runs one build can take, at the full depth: the builder, the approver, and
    1570-    each round's reviewers, arbiter, builder resume and the builder's fixes of a red gate. An
    1571-    upper bound to show before a person approves the cost, whatever depth the diff turns out to
    1572-    need. The docs reviewer is counted in every round, and with `[ui]` complete the UI reviewers
    1573-    too, since any round's diff can call them in."""
    1574-    ui = len(UI_REVIEWERS) if ui_complete(cfg.get("ui", {})) else 0
    10:from __future__ import annotations
    12:import hashlib
    13:import json
    14:import os
    15:import re
    16:import shlex
    17:import subprocess
    18:from pathlib import Path
    20:import pytest
    21:from factory_helpers import (
    30:    needs_uv,
    34:from train_driver import fake_claude
    44:ap = factory.autopilot

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_autopilot.py")
    s = p.read_text()
    start = s.index("def test_land_batch_skips_a_current_pass(")
    end = s.index("def test_autopilot_takes_precheck(")
    new = '''def _landing_steps(monkeypatch, replies: dict) -> list[tuple[list[str], Path]]:
        """`run_step`'s stand-in for a landing, logging each argv with where it ran: its reply, a
        `(code, out)`, looked up by the whole argv, then its first two words, then its first."""
        calls: list[tuple[list[str], Path]] = []

        def step(main, argv, cwd):
            calls.append((list(argv), Path(cwd)))
            code, out = replies.get(
                " ".join(argv), replies.get(" ".join(argv[:2]), replies.get(argv[0], (0, {})))
            )
            return {"argv": list(argv), "code": code, "out": out, "said": ""}

        monkeypatch.setattr(ap, "run_step", step)
        return calls


    def _with_checks(tmp_path: Path, monkeypatch, names: list[str]) -> dict:
        """Autopilot's state over `names`, each in its own worktree with one acceptance check and no
        accept record."""
        for n in names:
            (tmp_path / n).mkdir()
        check = [{"name": "It runs", "command": "true"}]
        monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: (check, None))
        return {"changes": {n: {"worktree": str(tmp_path / n)} for n in names}}


    def _batch_of(*names: str) -> tuple[int, dict]:
        return 0, {"batch": [{"change": n, "signal_kinds": [], "signals": []} for n in names]}


    def _at(calls: list[tuple[list[str], Path]], *head: str) -> list[int]:
        return [i for i, (argv, _) in enumerate(calls) if argv[: len(head)] == list(head)]


    def test_land_batch_runs_the_checks_begin_names_after_it(tmp_path, monkeypatch) -> None:
        """635 R1: no acceptance check runs before `train --begin`; after it, `accept` runs once for
        each change its `accept` names, in its worktree, and for no other, though that one has checks
        and no `PASS` either: `--begin`'s list is the one rule, never `_accept_state()`."""
        due, other = "008-due", "009-other"
        state = _with_checks(tmp_path, monkeypatch, [due, other])
        monkeypatch.setattr(
            factory.landing, "_accept_state", lambda *a, **k: pytest.fail("begin's list decides")
        )
        calls = _landing_steps(monkeypatch, {
            "land-check": _batch_of(due, other),
            "train --begin": (0, {"state": "begun", "accept": [due]}),
            "accept": (0, {"verdict": "PASS"}),
            "train --run": (0, {"landed": [due, other]}),
        })  # fmt: skip
        got = ap.land_batch(tmp_path, state, [due, other])
        accepts = _at(calls, "accept")
        assert [calls[i] for i in accepts] == [(["accept", "008"], tmp_path / due)], calls
        assert accepts[0] > _at(calls, "train", "--begin")[0], "no check before the train begins"
        assert got["held"] == {} and got["landed"] == [due, other], got


    def test_land_batch_lands_a_far_behind_change_whose_checks_pass_after_begin(
        tmp_path, monkeypatch
    ) -> None:
        """635 R2 (bug 2026-12-27-23): a far-behind change `--begin` brought up has its checks run
        once on that tree, passes, and lands with the rest: no eject, no `train --stop`, no hold."""
        far, plain = "008-far", "009-plain"
        state = _with_checks(tmp_path, monkeypatch, [far, plain])
        calls = _landing_steps(monkeypatch, {
            "land-check": _batch_of(far, plain),
            "train --begin": (0, {"state": "begun", "brought_up": {far: "moved"}, "accept": [far]}),
            "accept": (0, {"verdict": "PASS"}),
            "train --run": (0, {"landed": [far, plain]}),
        })  # fmt: skip
        got = ap.land_batch(tmp_path, state, [far, plain])
        assert [calls[i][0] for i in _at(calls, "accept")] == [["accept", "008"]], calls
        assert not _at(calls, "train", "--stop") and not _at(calls, "train", "--eject"), calls
        assert got["held"] == {} and got["landed"] == [far, plain], got


    def test_a_change_whose_checks_fail_after_begin_leaves_the_train_alone(
        tmp_path, monkeypatch
    ) -> None:
        """635 R3, R4: after `--begin`, a change whose checks fail and one whose checks run out of
        time are each ejected before `train --run`, held in 529's words, which the train's own
        `ejected` list never replaces; the passing one lands; no `train --stop`; every command is one
        of `TRAIN_COMMANDS` or `AUTOPILOT_STEPS`."""
        assert ap.TRAIN_COMMANDS["eject"] == ("train", "--eject", "{num}")
        broke, late, fine = "008-broke", "009-late", "010-fine"
        names = [broke, late, fine]
        state = _with_checks(tmp_path, monkeypatch, names)
        calls = _landing_steps(monkeypatch, {
            "land-check": _batch_of(*names),
            "train --begin": (0, {"state": "begun", "accept": names}),
            "accept 008": (1, {"verdict": "FAIL"}),
            "accept 009": (1, {"verdict": "FAIL", "timed_out": ["It runs (300s)"]}),
            "accept 010": (0, {"verdict": "PASS"}),
            "train --eject": (0, {"state": "ejected", "cause": "refusal"}),
            "train --run": (0, {"landed": [fine], "ejected": [
                {"change": broke, "reason": "its acceptance checks failed on its tree as it stands"},
                {"change": late, "reason": "its acceptance checks timed out on its tree as it stands"},
            ]}),
        })  # fmt: skip
        got = ap.land_batch(tmp_path, state, names)
        assert got["held"] == {
            broke: "its acceptance checks didn't pass",
            late: "its acceptance checks timed out",
        }, got["held"]
        assert got["landed"] == [fine], got
        order = [argv[:2] if argv[0] == "train" else argv[:1] for argv, _ in calls]
        assert order == [
            ["land-check"], ["train", "--begin"], ["accept"], ["accept"], ["accept"],
            ["train", "--eject"], ["train", "--eject"], ["train", "--run"],
        ], calls  # fmt: skip
        assert [calls[i][0] for i in _at(calls, "train", "--eject")] == [
            ["train", "--eject", "008"], ["train", "--eject", "009"],
        ]  # fmt: skip
        assert all(_named(argv) for argv, _ in calls), calls


    def test_land_batch_stops_the_train_when_an_eject_is_refused(tmp_path, monkeypatch) -> None:
        """635 R9: an eject autopilot runs that is refused leaves a change `train --run` would stop
        at, so the train is ended with `train --stop`, `--run` never runs, and every change is held:
        the refused one with the eject's words, the rest naming that stop."""
        broke, fine = "008-broke", "009-fine"
        state = _with_checks(tmp_path, monkeypatch, [broke, fine])
        why = "the train names no fault in 008-broke: run train first"
        calls = _landing_steps(monkeypatch, {
            "land-check": _batch_of(broke, fine),
            "train --begin": (0, {"state": "begun", "accept": [broke, fine]}),
            "accept 008": (1, {"verdict": "FAIL"}),
            "accept 009": (0, {"verdict": "PASS"}),
            "train --eject": (1, {"refusals": [why]}),
            "train --stop": (0, {"state": "stopped", "put_back": []}),
        })  # fmt: skip
        got = ap.land_batch(tmp_path, state, [broke, fine])
        assert len(_at(calls, "train", "--stop")) == 1 and not _at(calls, "train", "--run"), calls
        assert got["held"] == {
            broke: f"train --eject 008: {why}",
            fine: f"the train stopped at train --eject 008: {why}",
        }, got["held"]
        assert got["landed"] == [], got


    def test_land_batch_skips_a_current_pass(tmp_path, monkeypatch) -> None:
        """308 R10, 635 R10: a change whose `PASS` stands on a tree `--begin` didn't move (its
        `accept` leaves it out) lands with no `accept` run; one it names runs it, after the begin."""
        passed, plain = "008-passed", "009-plain"
        state = _with_checks(tmp_path, monkeypatch, [passed, plain])
        calls = _landing_steps(monkeypatch, {
            "land-check": _batch_of(passed, plain),
            "train --begin": (0, {"state": "begun", "accept": [plain]}),
            "accept": (0, {"verdict": "PASS"}),
            "train --run": (0, {"landed": [passed, plain]}),
        })  # fmt: skip
        got = ap.land_batch(tmp_path, state, [passed, plain])
        assert [calls[i][0] for i in _at(calls, "accept")] == [["accept", "009"]], calls
        assert _at(calls, "accept")[0] > _at(calls, "train", "--begin")[0], calls
        assert got["held"] == {} and got["landed"] == [passed, plain]


    def test_autopilot_holds_a_check_out_of_time_and_never_reruns_it(tmp_path, monkeypatch) -> None:
        """529 R13, 635 R10: a change whose record on the build as it stands already says its checks
        ran out of time (`precheck`'s) is held before `land-check` and `--begin`, nothing run again;
        after `--begin`, one whose own `accept` runs out of time is held saying so, one that failed in
        the words it was. Each is only the person's to run again."""
        late, broke, before = "008-late", "009-broke", "010-before"
        names = [late, broke, before]
        state = _with_checks(tmp_path, monkeypatch, names)
        monkeypatch.setattr(factory, "accept_build", lambda root, folder: "f0f0")
        record = tmp_path / before / ".sdlc" / "work" / before / "build" / "land-accept.md"
        record.parent.mkdir(parents=True)
        record.write_text(
            "ACCEPT: FAIL\\n\\n## Attempt 1\\n\\nVerdict: FAIL\\nBuild: f0f0\\nBy: precheck\\n"
            "Timed out: It builds (300s)\\n\\n- It builds: timed out after 300s\\n",
            encoding="utf-8",
        )
        calls = _landing_steps(monkeypatch, {
            "land-check": _batch_of(late, broke),
            "train --begin": (0, {"state": "begun", "accept": [late, broke]}),
            "accept 008": (1, {"verdict": "FAIL", "timed_out": ["It builds (300s)"]}),
            "accept 009": (1, {"verdict": "FAIL"}),
            "train --eject": (0, {"state": "ejected"}),
            "train --run": (0, {"landed": [], "done": True}),
        })  # fmt: skip
        got = ap.land_batch(tmp_path, state, names)
        assert [calls[i][0] for i in _at(calls, "accept")] == [["accept", "008"], ["accept", "009"]]
        for i in _at(calls, "land-check") + _at(calls, "train", "--begin"):
            assert "010" not in calls[i][0], calls[i]
        assert got["held"] == {
            late: "its acceptance checks timed out",
            broke: "its acceptance checks didn't pass",
            before: "its acceptance checks timed out",
        }, got["held"]


    '''
    s = s[:start] + new + s[end:]
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_autopilot.py")
    s = p.read_text()
    old = '''            self.batch = [n for n in self.names() if n.split("-")[0] in argv[2:-2]]
                return {"state": "begun"}
    '''
    new = '''            self.batch = [n for n in self.names() if n.split("-")[0] in argv[2:-2]]
                # Each change with checks is due: none has an accept record here (632 R3).
                due = [n for n in self.batch
                       if factory.landing._checks_now(cwd / ".sdlc" / "work" / n, cwd)[0]]  # fmt: skip
                return {"state": "begun", "accept": due}
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''    """R21: acceptance checks every one of which `read_only_command()` passes run through
        `accept` before the train; one it refuses holds the change; `cases` and `run-cases` never
        run."""'''
    new = '''    """R21, 635 R1: acceptance checks every one of which `read_only_command()` passes run
        through `accept` once the train has begun, never before; one it refuses holds the change;
        `cases` and `run-cases` never run."""'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''    assert len(accepts) == 1 and steps.log.index(accepts[0]) < steps.log.index(
            steps.ran("train", "--begin")[0]
        )'''
    new = '''    assert len(accepts) == 1 and steps.log.index(accepts[0]) > steps.log.index(
            steps.ran("train", "--begin")[0]
        ), steps.log'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "begin_names_after or far_behind_change_whose_checks or fail_after_begin or eject_is_refused or out_of_time or current_pass or unlisted_command" 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
            ), steps.log
    E       AssertionError: [('main', ['agent', '--task', 'wave']), ('main', ['agent', '--task', 'intent', '--seed', '2026-11-21-1']), ('001-keep-..., ['verdicts', '001', '--head', 'fbd304f', '--record']), ('001-keep-drafts', ['agent', '001', '
    E       assert (1 == 1 and 20 > 22)
    E        +  where 1 = len([('001-keep-drafts', ['accept', '001'])])
    E        +  and   20 = <built-in method index of list object at 0x10caaa000>(('001-keep-drafts', ['accept', '001']))
    E        +    where <built-in method index of list object at 0x10caaa000> = [('main', ['agent', '--task', 'wave']), ('main', ['agent', '--task', 'intent', '--seed', '2026-11-21-1']), ('001-keep-..., ['verdicts', '001', '--head', 'fbd304f',
    E        +      where [('main', ['agent', '--task', 'wave']), ('main', ['agent', '--task', 'intent', '--seed', '2026-11-21-1']), ('001-keep-..., ['verdicts', '001', '--head', 'fbd304f', '--record']), ('001-keep-drafts', ['agent', '001', '--
    E        +  and   22 = <built-in method index of list object at 0x10caaa000>(('main', ['train', '--begin', '001', '--by', 'autopilot']))
    E        +    where <built-in method index of list object at 0x10caaa000> = [('main', ['agent', '--task', 'wave']), ('main', ['agent', '--task', 'intent', '--seed', '2026-11-21-1']), ('001-keep-..., ['verdicts', '001', '--head', 'fbd304f',
    E        +      where [('main', ['agent', '--task', 'wave']), ('main', ['agent', '--task', 'intent', '--seed', '2026-11-21-1']), ('001-keep-..., ['verdicts', '001', '--head', 'fbd304f', '--record']), ('001-keep-drafts', ['agent', '001', '--

    tests/test_autopilot.py:2504: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_land_batch_runs_the_checks_begin_names_after_it
    FAILED tests/test_autopilot.py::test_land_batch_lands_a_far_behind_change_whose_checks_pass_after_begin
    FAILED tests/test_autopilot.py::test_a_change_whose_checks_fail_after_begin_leaves_the_train_alone
    FAILED tests/test_autopilot.py::test_land_batch_stops_the_train_when_an_eject_is_refused
    FAILED tests/test_autopilot.py::test_land_batch_skips_a_current_pass - Assert...
    FAILED tests/test_autopilot.py::test_autopilot_runs_no_paid_or_unlisted_command
    6 failed, 1 passed, 187 deselected in 1.34s

### Call 30

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "out_of_time" 2>&1 | tail -4
Exit: 0
Stages: 1 0
Output:
    tests/test_autopilot.py:627: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_autopilot_holds_a_check_out_of_time_and_never_reruns_it
    1 failed, 193 deselected in 0.28s

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/autopilot.py")
    s = p.read_text()
    old = '''    "stop": ("train", "--stop"),
        "cancel": ("train", "--cancel"),
    }'''
    new = '''    "stop": ("train", "--stop"),
        "cancel": ("train", "--cancel"),
        "eject": ("train", "--eject", "{num}"),
    }'''
    assert s.count(old) == 1; s = s.replace(old, new)

    start = s.index("def land_batch(main: Path, state: dict, names: list[str]) -> dict:")
    end = s.index("    left = [n for n in names if n not in held]\n", start)
    new_head = '''def land_batch(main: Path, state: dict, names: list[str]) -> dict:
        """Land `names` as a train by autopilot: a change whose acceptance checks' newest attempt on
        the build as it stands ran out of time is held first, never run again (529 R13): only the
        person weighs another run. Then
        `land-check` (a change it excludes, or one with skills' cases in scope, a person's step,
        a signal from the host's probe, 365 R10, a config of its own that sets what a close runs,
        a `commands` signal, 452 R10, or what the build doesn't follow yet, an `unbuilt` signal,
        456 R27, held), then `train --begin --by autopilot`, and after it, never before, the checks
        `--begin`'s `accept` names as still to run on the trees as brought up (`accept_checks()`,
        635), then `train --run`; a train stop the loop can't take is ended with `train --stop`, which
        puts every change not landed back, and those are held."""
        held, results, kinds = {}, [], {}
        for name in names:
            tree = Path(state["changes"][name]["worktree"])
            folder = tree / factory.work_rel(tree) / name
            last = factory.landing._accept_last(tree, folder) or {}
            if last.get("timed_out") and factory.landing._checks_now(folder, tree)[0]:
                held[name] = CHECKS_TIMED_OUT
    '''
    s = s[:start] + new_head + s[end:]

    old = '''    if why := _failed(begin):
            return {"held": {**held, **dict.fromkeys(batch, f"train --begin: {why}")},
                    "landed": [], "results": results, "kinds": kinds}  # fmt: skip
        return train_ran(main, batch, held, results, kinds)
    '''
    new = '''    if why := _failed(begin):
            return {"held": {**held, **dict.fromkeys(batch, f"train --begin: {why}")},
                    "landed": [], "results": results, "kinds": kinds}  # fmt: skip
        if stopped := accept_checks(main, state, batch, (begin["out"] or {}).get("accept") or [],
                                    held, results):  # fmt: skip
            results.append(run_step(main, list(TRAIN_COMMANDS["stop"]), main))
            for name in batch:
                held.setdefault(name, f"the train stopped at {stopped}")
            return {"held": held, "landed": [], "results": results, "kinds": kinds}
        return train_ran(main, batch, held, results, kinds)


    def accept_checks(
        main: Path, state: dict, batch: list[str], due: list[str], held: dict, results: list
    ) -> str | None:
        """The acceptance checks `train --begin` named (`due`, its `accept`: `landing.accept_due()`,
        the land skill's rule too, 632 R5), each run once by `accept` in its change's worktree, in
        that order, on the tree that will be committed (635 R1). A change whose checks don't pass is
        held in 529's words, then ejected (`train --eject`, its fault the checks still due), so the
        rest lands. The first eject refused, as `train --eject <NNN>: <why>`, its change held so,
        for the caller to stop the train on: a change left in it would stop `train --run` at its
        commit, a step autopilot can't take. Else None."""
        failing = []
        for name in [n for n in due if n in batch]:
            tree = Path(state["changes"][name]["worktree"])
            result = run_step(main, commands("accept", num=name.split("-")[0])[0], tree)
            results.append(result)
            out = result["out"] or {}
            if _failed(result) or out.get("verdict") not in (None, "PASS"):
                held[name] = CHECKS_TIMED_OUT if out.get("timed_out") else CHECKS_FAILED
                failing.append(name)
        for name in failing:
            num = name.split("-")[0]
            eject = [part.format(num=num) for part in TRAIN_COMMANDS["eject"]]
            results.append(result := run_step(main, eject, main))
            if why := _failed(result):
                held[name] = f"train --eject {num}: {why}"
                return held[name]
        return None
    '''
    assert s.count(old) == 1; s = s.replace(old, new)

    old = '''CHECKS_TIMED_OUT = "its acceptance checks timed out"
    '''
    new = '''CHECKS_TIMED_OUT = "its acceptance checks timed out"
    # Why a change whose own acceptance checks failed, or were refused a run, is held.
    CHECKS_FAILED = "its acceptance checks didn't pass"
    '''
    assert s.count(old) == 1; s = s.replace(old, new)

    old = '''    for e in run_out.get("ejected") or []:
            held[e["change"]] = f"ejected by the train: {e.get('reason')}"
    '''
    new = '''    for e in run_out.get("ejected") or []:
            # A hold `land_batch()` gave before the run keeps its words (635 R3).
            held.setdefault(e["change"], f"ejected by the train: {e.get('reason')}")
    '''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    sed -n 1514,1545p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        635), then `train --run`; a train stop the loop can't take is ended with `train --stop`, which
        puts every change not landed back, and those are held."""
        held, results, kinds = {}, [], {}
        for name in names:
            tree = Path(state["changes"][name]["worktree"])
            folder = tree / factory.work_rel(tree) / name
            last = factory.landing._accept_last(tree, folder) or {}
            if last.get("timed_out") and factory.landing._checks_now(folder, tree)[0]:
                held[name] = CHECKS_TIMED_OUT
        left = [n for n in names if n not in held]
        if not left:
            return {"held": held, "landed": [], "results": results, "kinds": kinds}
        ids = [n.split("-")[0] for n in left]
        check = run_step(main, ["land-check", *ids], main)
        results.append(check)
        out = check["out"] or {}
        for entry in out.get("excluded") or []:
            held[entry["change"]] = "land-check excludes it: " + "; ".join(entry.get("excluded") or [])
        batch = []
        for entry in out.get("batch") or []:

### Call 32

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "begin_names_after or far_behind_change_whose_checks or fail_after_begin or eject_is_refused or out_of_time or current_pass or unlisted_command or land_batch" 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    .........                                                                [100%]
    9 passed, 185 deselected in 0.40s

### Call 33

Command:
    sed -n 847,860p tests/test_train.py; sed -n 911,915p tests/test_train.py; grep -n "def read_land_stop" -A25 plugins/factory/scripts/run_records.py | head -40; grep -n "def fresh_branch" -A6 plugins/factory/scripts/factory.py
Exit: 0
Output:
    ) -> Path:
        """A change made by `sdlc.py new`, in process (`uv`'s path is `test_adoption.py`'s and the
        `train --run` tests'), built (each path in `edit` written, each in `gone` deleted), at `stage:
        test` with the approver's READY and a minor impact, one build round every reviewer passed, as a
        factory run leaves one. Returns its worktree. With `reported` false the round is built but
        holds no report, snapshot or review yet, as when the builder's `check` runs (587)."""
        assert sdlc.cmd_new(root, slug, tier, None, worktree=True) == 0
    def _move(root: Path, n: int) -> None:
        """The base branch moves on, touching nothing a change does."""
        (root / f"elsewhere-{n}.txt").write_text("moved on\n", encoding="utf-8")
        _git(root, "add", f"elsewhere-{n}.txt")
        _git(root, "commit", "-q", "-m", f"main moves on, {n}")
    ugrep: warning: plugins/factory/scripts/run_records.py: No such file or directory
    12771:def fresh_branch(root: Path, name: str, base: str | None) -> tuple[str, str | None, str | None]:
    12772-    """`fresh`'s move of change `name`'s branch onto `base` in its worktree `root`, whatever its
    12773-    stage: `sdlc.py base`, and `sdlc.py resolve` when `base` refuses on a conflict it can take on,
    12774-    a real conflict aborted (`resolve --abort`), no agent run. Its state (`current`,
    12775-    `fast-forwarded`, `rebased` or `resolved`), the undo, and why it didn't move, or None. A real
    12776-    conflict aborted cleanly is `conflict`, its words naming the files and nothing of who settles
    12777-    it: `cmd_fresh()` before a run leaves it for the person, and the landing train's begin keeps a

### Call 34

Command:
    grep -rn "def read_land_stop" -A25 scripts/run_records.py | head -35; grep -n "BEGIN_AFTER =" scripts/run_records.py
Exit: 0
Output:
    scripts/run_records.py-678-    try:
    scripts/run_records.py-679-        lines = (folder / LAND_STEP).read_text(encoding="utf-8", errors="replace")
    scripts/run_records.py-680-    except OSError:
    scripts/run_records.py-681-        return None
    scripts/run_records.py-682-    lines = lines.splitlines()
    scripts/run_records.py-683-    step = STEP_RE.match(lines[0]) if lines else None
    scripts/run_records.py-684-    if not step or step.group(1) not in LAND_STOPS:
    scripts/run_records.py-685-        return None
    scripts/run_records.py-686-    after = [m.group(1) for m in map(AFTER_RE.match, lines) if m]
    scripts/run_records.py-687-    return {
    scripts/run_records.py-688-        "after": after[0] if after else None,
    scripts/run_records.py-689-        "problems": [m.group(1) for m in map(PROBLEM_RE.match, lines) if m],
    scripts/run_records.py-690-    }
    scripts/run_records.py-691-
    scripts/run_records.py-692-
    scripts/run_records.py-693-def landing(folder: Path, stage: str | None) -> tuple[bool, str | None]:
    scripts/run_records.py-694-    """Whether a factory landing is in flight in `folder`, and the problem its record makes: at
    scripts/run_records.py-695-    `test` or `shipped`, a `runs/land-step.md` opening with a `STEP:` line that names a step of
    scripts/run_records.py-696-    the landing's track (`LAND_STEPS`) other than a stop (`LAND_STOPS`). A record that doesn't open
    276:BEGIN_AFTER = "begin"

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    s = p.read_text()
    anchor = '''@needs_uv
    @pytest.mark.parametrize("due", [True, False])
    def test_one_rule_says_whether_a_changes_checks_are_due('''
    assert s.count(anchor) == 1
    new = '''def _timed_out_on(tree: Path) -> None:
        """An accept attempt on the change's build as it stands that ran out of time, as `precheck`
        or `accept` records one."""
        folder = _folder(tree)
        build = factory.accept_build(tree, folder)
        path = factory.accept_path(folder)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            f"ACCEPT: FAIL\\n\\n## Attempt 1\\n\\nVerdict: FAIL\\nBuild: {build}\\nBy: autopilot\\n"
            "Timed out: Its file (300s)\\n\\n- Its file: timed out after 300s\\n",
            encoding="utf-8",
            newline="\\n",
        )


    EJECT_ON_CHECKS = {
        "failed": "its acceptance checks failed on its tree as it stands",
        "timed_out": "its acceptance checks timed out on its tree as it stands",
        "none": "its acceptance checks haven't passed on its tree as it stands",
    }


    @needs_uv
    @pytest.mark.parametrize("attempt", ["failed", "timed_out", "none", "passed"])
    def test_eject_takes_checks_still_due_as_the_fault(tmp_path, capsys, attempt) -> None:
        """635 R5, R6: with no other fault named, a live change whose checks are still due before its
        commit (`accept_due()`) is ejected, cause `refusal`, the reason worded from its newest attempt,
        its branch never moved, recorded as begin records a change it leaves out: an `eject` after
        `begin` whose problem ends with the way on, and one `refusal` row. One whose checks passed is
        still refused."""
        root = _repo(tmp_path)
        tree = _ready(root, "aa", {"aa.txt": "aa\\n"})
        _checks(tree, ("Its file", "test -f bb.txt" if attempt == "failed" else "test -f aa.txt"))
        code, out = _begun(root, capsys, tree)
        assert code == 0 and out["accept"] == [tree.name], out
        folder = _folder(tree)
        if attempt in ("failed", "passed"):
            _run(capsys, factory.cmd_accept, tree, "001")
            verdict = factory.landing._accept_state(tree, folder)
            assert verdict == ("PASS" if attempt == "passed" else "FAIL"), verdict
        elif attempt == "timed_out":
            _timed_out_on(tree)
        head = _git(tree, "rev-parse", "HEAD")
        code, out = _run(capsys, factory.train.cmd_train, root, eject="001")
        assert _git(tree, "rev-parse", "HEAD") == head, "nothing moves"
        if attempt == "passed":
            assert code == 1 and "the train names no fault in" in out["refusals"][0], out
            return
        assert code == 0 and out["state"] == "ejected", out
        assert (out["reason"], out["cause"]) == (EJECT_ON_CHECKS[attempt], "refusal"), out
        stop = factory.run_records.read_land_stop(folder)
        assert stop["after"] == factory.run_records.BEGIN_AFTER, stop
        said = stop["problems"][0]
        assert EJECT_ON_CHECKS[attempt] in said, said
        assert said.endswith(
            "fix what they say, then /sdlc-factory:land 001, which runs them again after its yes"
        ), said
        rows = (folder / factory.run_records.EJECTIONS).read_text(encoding="utf-8").splitlines()
        assert [json.loads(r)["cause"] for r in rows] == ["refusal"], rows


    @needs_uv
    def test_an_ejected_brought_up_change_offers_its_bring_up_undo(tmp_path, capsys) -> None:
        """635 R7: a far-behind change `--begin` brought up, ejected on its checks still due, which
        the eject can't undo, offers the bring-up's recorded undo as `moved_undo`, by `--stop`'s
        rule."""
        root = _repo(tmp_path)
        tree = _checked_behind(root)
        _passed(capsys, tree)
        _main_edits_readme(root)
        code, out = _begun(root, capsys, tree)
        assert code == 0 and list(out["brought_up"]) == [tree.name], out
        moved = factory.read_train(root)["changes"][tree.name]["moved"]
        code, out = _run(capsys, factory.train.cmd_train, root, eject="001")
        assert code == 0 and out["reason"] == EJECT_ON_CHECKS["none"], out
        assert moved["undo"] and out["moved_undo"] == moved["undo"], out


    @needs_uv
    def test_a_train_whose_every_change_left_on_its_checks_ends_done(tmp_path, capsys) -> None:
        """635 R8: once every change has left on its checks, the train's reading says `done` with
        nothing landed, and no train state is left."""
        root = _repo(tmp_path)
        tree = _ready(root, "aa", {"aa.txt": "aa\\n"})
        _checks(tree, ("Its file", "test -f aa.txt"))
        code, out = _begun(root, capsys, tree)
        assert code == 0, out
        code, out = _run(capsys, factory.train.cmd_train, root, eject="001")
        assert code == 0, out
        code, reading = _run(capsys, factory.train.cmd_train, root)
        assert reading["next"] == "done", reading
        assert factory.read_train(root) is None


    @needs_uv
    def test_begin_refuses_a_batch_whose_every_change_couldnt_be_brought_up(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """635 R11 (nit 2026-12-27-24): when `fresh` refuses every far-behind change, no train begins
        and each refusal names its change, the reason, and the bring-up's way on, the one text
        `_record_left_out()` writes too."""
        root = _repo(tmp_path)
        _behind_one(root)
        trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\\n"}) for slug in ("aa", "bb")]
        _move(root, 1)
        monkeypatch.setattr(
            factory, "fresh_branch", lambda tree, name, base: ("refused", None, "it is dirty")
        )
        code, out = _begun(root, capsys, *trees)
        assert code == 1 and factory.read_train(root) is None, out
        for tree, said in zip(trees, out["refusals"], strict=True):
            way = factory.train.BRING_UP_WAY.format(num=tree.name.split("-")[0])
            assert said.startswith(f"{tree.name}: couldn't be brought up to date"), said
            assert said.endswith(f": {way}"), said


    '''
    s = s.replace(anchor, new + anchor)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -n 4 -k "checks_still_due_as_the_fault or offers_its_bring_up_undo or every_change_left_on_its_checks or couldnt_be_brought_up" 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
            _checks(tree, ("Its file", "test -f bb.txt" if attempt == "failed" else "test -f aa.txt"))
            if attempt in ("failed", "passed"):
                assert verdict == ("PASS" if attempt == "passed" else "FAIL"), verdict
            if attempt == "passed":
    E       AssertionError: {'refusals': ['the train names no fault in 001-aa: run train first']}
    E       assert (1 == 0)
    ____________ test_eject_takes_checks_still_due_as_the_fault[failed] ____________
    attempt = 'failed'
        @pytest.mark.parametrize("attempt", ["failed", "timed_out", "none", "passed"])
            `begin` whose problem ends with the way on, and one `refusal` row. One whose checks passed is
            _checks(tree, ("Its file", "test -f bb.txt" if attempt == "failed" else "test -f aa.txt"))
            if attempt in ("failed", "passed"):
                assert verdict == ("PASS" if attempt == "passed" else "FAIL"), verdict
            if attempt == "passed":
    E       AssertionError: {'refusals': ['the train names no fault in 001-aa: run train first']}
    E       assert (1 == 0)
    E           AttributeError: module 'factory_train' has no attribute 'BRING_UP_WAY'
    E       AssertionError: {'refusals': ['the train names no fault in 001-aa: run train first']}
    E       assert 1 == 0
            _passed(capsys, tree)

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()

    # R11: one bring-up way, and every refusal names its change and way.
    old = '''        return factory.emit(
                {"refusals": [f"{n}: {why}" if n in ways else why for n, why in said.items()]}, 1
            )'''
    new = '''        return factory.emit(
                {"refusals": [f"{n}: {why}: {ways.get(n) or _bring_up_way(n)}"
                              for n, why in left.items()]}, 1  # fmt: skip
            )'''
    assert s.count(old) == 1; s = s.replace(old, new)

    old = '''def _record_left_out(
        state: dict, left: dict[str, str], ways: dict[str, str] | None = None
    ) -> list[str]:
        """Each change `train --begin` left out recorded as every other ejection is (583): an `eject`
        in its `runs/land-step.md` after `begin` (`run_records.BEGIN_AFTER`), so `needs_of()` reads
        it as a stop and puts it under Needs you, its problem the reason and the way on, its own in
        `ways` (632 R6), else the bring-up's; and a row in its `runs/ejections.jsonl`, cause
        `refusal`, for the retrospective. Uncommitted, since begin commits nothing for a change it
        leaves out. The rows that couldn't be written, as problems."""
        problems = []
        for name, reason in left.items():
            tree = Path(state["changes"][name]["worktree"])
            folder = tree / factory.work_rel(tree) / name
            num = name.split("-")[0]
            way = (ways or {}).get(name) or (
                f"bring it up to date with /sdlc:ship {num} from its worktree or sdlc.py resolve; "
                f"then /sdlc-factory:land {num}"
            )
            factory._record_land(
                tree, folder, "eject", [f"left out of the train: {reason}: {way}"],'''
    new = '''# The way on for a far-behind change `fresh` refused to bring up, `{num}` its number (415).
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
                tree, folder, "eject", [f"left out of the train: {reason}: {way}"],'''
    assert s.count(old) == 1; s = s.replace(old, new)

    # R5/R6/R7: the eject's checks fault.
    old = '''    mine = state["changes"][name]
        reason = mine.get("fault") or mine.get("failed")
        if not reason:
            return factory.emit(
                {"refusals": [f"the train names no fault in {name}: run train first"]}, 1
            )
        # A fault from a state written before the cause was kept reads as a refusal, which pauses.
        cause = (mine.get("fault_cause") if mine.get("fault") else None) or "refusal"
        tree = Path(mine["worktree"])
        folder = tree / factory.work_rel(tree) / name
    '''
    new = '''    mine = state["changes"][name]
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
    '''
    assert s.count(old) == 1; s = s.replace(old, new)

    old = '''        factory.landing._write_train_record(tree, folder, state, name)
            if problem := _amend_left(tree, folder, edits):
                out["problems"].append(problem)
        first = train_live(state)[0] == name
    '''
    new = '''        factory.landing._write_train_record(tree, folder, state, name)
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
    '''
    assert s.count(old) == 1; s = s.replace(old, new)

    old = '''def _amend_left(tree: Path, folder: Path, edits: dict | None) -> str | None:'''
    new = '''def _accept_fault(tree: Path, folder: Path, mine: dict) -> str | None:
        """Change `folder`'s fault when its acceptance checks are still due before its commit
        (`landing.accept_due()`, with the checks `--begin` recorded, the rule its `accept` and the
        commit step's `before` follow, 632 R5), worded from its newest attempt on its build
        (`landing._accept_last()`); None when they aren't due (635 R5)."""
        if not factory.landing.accept_due(tree, folder, mine.get("checks") or []):
            return None
        last = factory.landing._accept_last(tree, folder)
        if last is None:
            said = "haven't passed"
        else:
            said = "timed out" if last.get("timed_out") else "failed"
        return f"its acceptance checks {said} on its tree as it stands"


    def _moved_undo(tree: Path, name: str, mine: dict) -> str | None:
        """The undo of `train --begin`'s move of change `mine` (422), offered once it is put back
        only while the put-back didn't undo the move and the work is still uncommitted: once a
        landing commit holds it, a reset to before the move would take the work off the branch."""
        moved = mine.get("moved") or {}
        undone = _back_to(mine) == moved.get("from")
        committed = _landing_commit(tree, name) is not None
        if moved.get("undo") and moved.get("state") != "refused" and not undone and not committed:
            return moved["undo"]
        return None


    def _amend_left(tree: Path, folder: Path, edits: dict | None) -> str | None:'''
    assert s.count(old) == 1; s = s.replace(old, new)

    old = '''        # A move the put-back couldn't undo, offered to the person only while the work is still
            # uncommitted (422): once a landing commit holds it, a reset to before the move would
            # take the work off the branch, so only the base under it moved, and nothing is offered.
            moved = mine.get("moved") or {}
            undone = _back_to(mine) == moved.get("from")
            committed = _landing_commit(tree, name) is not None
            if moved.get("undo") and moved.get("state") != "refused" and not undone and not committed:
                entry["moved_undo"] = moved["undo"]
    '''
    new = '''        if moved_undo := _moved_undo(tree, name, mine):
                entry["moved_undo"] = moved_undo
    '''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -n 4 -k "checks_still_due_as_the_fault or offers_its_bring_up_undo or every_change_left_on_its_checks or couldnt_be_brought_up or every_change_has_an_unseen" 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -30
Exit: 0
Stages: 0 0 0
Output:
    8 passed in 2.05s

### Call 37

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "begin_names_after or current_pass" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [(['land-check', '008', '009'], PosixPath('<tmp>/pytest-of-jafaeldo...ate/var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/pytest-of-<user>/pytest-2424/test_land_b
    E       assert [(['accept', .../009-other'))] == [(['accept', ...k0/008-due'))]
    E
    E         Left contains one more item: (['accept', '009'], PosixPath('<tmp>/pytest-of-<user>/pytest-2424/test_land_batch_runs_the_check0/009-other'))
    E         Use -v to get more diff
            passed, plain = "008-passed", "009-plain"
            state = _with_checks(tmp_path, monkeypatch, [passed, plain])
                "land-check": _batch_of(passed, plain),

### Call 38

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "far_behind_change_whose_checks" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [(['land-check', '008', '009'], PosixPath('<tmp>/pytest-of-jafaeldo...ate/var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/pytest-of-<user>/pytest-2425/test_land_b
    E       assert (not [] and not [3])
    E        +  where [] = _at([(['land-check', '008', '009'], PosixPath('<tmp>/pytest-of-jafaeldo...ate/var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/pytest-of-<user>/pytest-2425/test_lan
    E        +  and   [3] = _at([(['land-check', '008', '009'], PosixPath('<tmp>/pytest-of-jafaeldo...ate/var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/pytest-of-<user>/pytest-2425/test_la

### Call 39

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "fail_after_begin" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
                    {"change": broke, "reason": "its acceptance checks failed on its tree as it stands"},
    E       AssertionError: {'008-broke': 'ejected by the train: its acceptance checks failed on its tree as it stands', '009-late': 'ejected by the train: its acceptance checks timed out on its tree as it stands'}
    E       assert {'008-broke':...as it stands'} == {'008-broke':...ks timed out'}
    E

### Call 40

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "fail_after_begin or eject_is_refused" 2>&1 | grep -E "^E  |passed|failed|^____" | head -12
Exit: 0
Stages: 1 0 0
Output:
    ______ test_a_change_whose_checks_fail_after_begin_leaves_the_train_alone ______
    E       AssertionError: assert ('train', '--...um}', '--now') == ('train', '--eject', '{num}')
    E
    E         Left contains one more item: '--now'
    E         Use -v to get more diff
    ___________ test_land_batch_stops_the_train_when_an_eject_is_refused ___________
    E       AssertionError: [(['land-check', '008', '009'], PosixPath('<tmp>/pytest-of-jafaeldo...ate/var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/pytest-of-<user>/pytest-2427/test_land_b
    E       assert (0 == 1)
    E        +  where 0 = len([])
    E        +    where [] = _at([(['land-check', '008', '009'], PosixPath('<tmp>/pytest-of-jafaeldo...ate/var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/pytest-of-<user>/pytest-2427/test_l
    2 failed, 192 deselected in 0.14s

### Call 41

Command:
    uv run --group dev pytest -q tests/test_train.py -n 4 -k "checks_still_due_as_the_fault or offers_its_bring_up_undo" 2>&1 | grep -E "^E   .*(Assertion|assert )|passed|failed|^____" | head -20
Exit: 0
Stages: 1 0 0
Output:
    _____________ test_eject_takes_checks_still_due_as_the_fault[none] _____________
        @pytest.mark.parametrize("attempt", ["failed", "timed_out", "none", "passed"])
            `begin` whose problem ends with the way on, and one `refusal` row. One whose checks passed is
            _checks(tree, ("Its file", "test -f bb.txt" if attempt == "failed" else "test -f aa.txt"))
            if attempt in ("failed", "passed"):
                assert verdict == ("PASS" if attempt == "passed" else "FAIL"), verdict
            if attempt == "passed":
    E       AssertionError: left out of the train: its acceptance checks haven't passed on its tree as it stands: fix what they say, then /sdlc-factory:land 001
    E       assert False
    E        +    where <built-in method endswith of str object at 0x1103196e0> = "left out of the train: its acceptance checks haven't passed on its tree as it stands: fix what they say, then /sdlc-factory:land 001".endswith
    __________ test_eject_takes_checks_still_due_as_the_fault[timed_out] ___________
        @pytest.mark.parametrize("attempt", ["failed", "timed_out", "none", "passed"])
            `begin` whose problem ends with the way on, and one `refusal` row. One whose checks passed is
            _checks(tree, ("Its file", "test -f bb.txt" if attempt == "failed" else "test -f aa.txt"))
            if attempt in ("failed", "passed"):
                assert verdict == ("PASS" if attempt == "passed" else "FAIL"), verdict
            if attempt == "passed":
    E       AssertionError: {'change': '001-aa', 'state': 'ejected', 'reason': 'its acceptance checks failed on its tree as it stands', 'cause': 'refusal', ...}
    E       assert ('its accepta...s', 'refusal') == ('its accepta...s', 'refusal')
    E         At index 0 diff: 'its acceptance checks failed on its tree as it stands' != 'its acceptance checks timed out on its tree as it stands'

### Call 42

Command:
    uv run --group dev pytest -q tests/test_train.py -n 4 -k "checks_still_due_as_the_fault or offers_its_bring_up_undo" 2>&1 | grep -E "^FAILED|passed|failed|moved_undo" | head -12
Exit: 0
Stages: 1 0 0
Output:
        @pytest.mark.parametrize("attempt", ["failed", "timed_out", "none", "passed"])
            `begin` whose problem ends with the way on, and one `refusal` row. One whose checks passed is
            _checks(tree, ("Its file", "test -f bb.txt" if attempt == "failed" else "test -f aa.txt"))
            if attempt in ("failed", "passed"):
                assert verdict == ("PASS" if attempt == "passed" else "FAIL"), verdict
            if attempt == "passed":
    E       AssertionError: left out of the train: its acceptance checks haven't passed on its tree as it stands: fix what they say, then /sdlc-factory:land 001
    E        +    where <built-in method endswith of str object at 0x10bf70870> = "left out of the train: its acceptance checks haven't passed on its tree as it stands: fix what they say, then /sdlc-factory:land 001".endswith
        @pytest.mark.parametrize("attempt", ["failed", "timed_out", "none", "passed"])
            `begin` whose problem ends with the way on, and one `refusal` row. One whose checks passed is
            _checks(tree, ("Its file", "test -f bb.txt" if attempt == "failed" else "test -f aa.txt"))
            if attempt in ("failed", "passed"):

### Call 43

Command:
    uv run --group dev pytest -q -rf tests/test_train.py -n 4 -k "checks_still_due_as_the_fault or offers_its_bring_up_undo" 2>&1 | tail -6
Exit: 0
Stages: 1 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_eject_takes_checks_still_due_as_the_fault[none]
    FAILED tests/test_train.py::test_eject_takes_checks_still_due_as_the_fault[timed_out]
    FAILED tests/test_train.py::test_eject_takes_checks_still_due_as_the_fault[failed]
    FAILED tests/test_train.py::test_an_ejected_brought_up_change_offers_its_bring_up_undo
    4 failed, 1 passed in 2.21s

### Call 44

Command:
    uv run --group dev pytest -q -rf tests/test_train.py -n 4 -k "every_change_left_on_its_checks or couldnt_be_brought_up" 2>&1 | grep -E "^E   .*(Assertion|assert )|^FAILED|passed|failed" | head -10
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: couldn't be brought up to date on main: it is dirty
    E           assert False
    E       AssertionError: {'under_way': True, 'next': 'commit', 'change': '001-aa', 'worktree': '<tmp>/pytest-of-<user>/pytest-2431/popen-gw0/test_a_train_whose_every_chang0/host/.claude/w
    E       assert 'commit' == 'done'
    FAILED tests/test_train.py::test_begin_refuses_a_batch_whose_every_change_couldnt_be_brought_up
    FAILED tests/test_train.py::test_a_train_whose_every_change_left_on_its_checks_ends_done
    2 failed in 1.02s

### Call 45

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "out_of_time" 2>&1 | grep -E "^E   .*(Assertion|assert )|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
            after `--begin`, one whose own `accept` runs out of time is held saying so, one that failed in
    E           AssertionError: (['land-check', '008', '009', '010'], PosixPath('<tmp>/pytest-of-<user>/pytest-2432/test_autopilot_holds_a_check_o0'))
    E           assert '010' not in ['land-check', '008', '009', '010']
    1 failed, 193 deselected in 0.16s

### Call 46

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -n 4 2>&1 | tail -2; uv run --group dev pytest -q -n 4 tests/test_train.py -k "eject or begin or checks or stop or every_change or moved" 2>&1 | tail -2; uv run --group dev pytest -q -n 4 tests/test_land.py -k "moved or stop or behind" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ..................................................                       [100%]
    194 passed in 20.95s
    ....................................                                     [100%]
    108 passed in 68.57s (0:01:08)
    ................................                                         [100%]
    32 passed in 7.80s

### Call 47

Command:
    git grep -n -i "accept" -- plugins/factory/scripts/autopilot.py | sed -n 1,40p | grep -v "^.*accept_\|AUTOPILOT_STEPS" | head -30; git grep -n "before the train\|before its train\|before the landing" -- plugins/factory/README.md docs/REFERENCE.md plugins/factory/skills/autopilot | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/autopilot.py:14:`factory.AUTOPILOT_RUN_ENV` naming the lock, the one way `--by autopilot` is accepted (R2), and
    plugins/factory/scripts/autopilot.py:118:    "accept": (("accept", "{num}"),),
    plugins/factory/scripts/autopilot.py:224:    """Every `[autopilot.risk_weights]` key autopilot accepts, with its default, in a fixed
    plugins/factory/scripts/autopilot.py:870:    if result["argv"][0] in ("gate", "accept") and not out.get("refusals"):
    plugins/factory/scripts/autopilot.py:1048:    218), which `finish()` would otherwise answer and land unbuilt, or an acceptance check
    plugins/factory/scripts/autopilot.py:1085:        causes.append(f"its acceptance checks can't be read: {why}")
    plugins/factory/scripts/autopilot.py:1088:            causes.append(f"acceptance check {check['name']!r} isn't read-only: {refused}")
    plugins/factory/scripts/autopilot.py:1511:# Why a change whose own acceptance checks ran out of time is held.
    plugins/factory/scripts/autopilot.py:1512:CHECKS_TIMED_OUT = "its acceptance checks timed out"
    plugins/factory/scripts/autopilot.py:1513:# Why a change whose own acceptance checks failed, or were refused a run, is held.
    plugins/factory/scripts/autopilot.py:1514:CHECKS_FAILED = "its acceptance checks didn't pass"
    plugins/factory/scripts/autopilot.py:1518:    """Land `names` as a train by autopilot: a change whose acceptance checks' newest attempt on
    plugins/factory/scripts/autopilot.py:1588:    the land skill's rule too, 632 R5), each run once by `accept` in its change's worktree, in
    plugins/factory/scripts/autopilot.py:1597:        result = run_step(main, commands("accept", num=name.split("-")[0])[0], tree)
    docs/REFERENCE.md:1870:is amended into its landing commit before the train moves on; the tip is gated again. Up to 3
    docs/REFERENCE.md:3025:`By: train`; autopilot's, before its train, `By: autopilot`; a loop's attempt recorded before its
    docs/REFERENCE.md:3580:landing started, from the latest handback row in its `runs/ready-waits.jsonl` before the landing;
    plugins/factory/README.md:220:  autopilot's train it is ejected instead, back to its commit as it was before the train with the
    plugins/factory/README.md:361:  change puts it back at its commit as it was before the train, its landing records back in its
    plugins/factory/README.md:369:  the next train names `commit` for it, before the train records its pre-train commit, so a later

### Call 48

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, old, new):
        p = Path(path); s = p.read_text()
        assert s.count(old) == 1, (path, old[:60])
        p.write_text(s.replace(old, new))

    rep("docs/REFERENCE.md",
    "`By: train`; autopilot's, before its train, `By: autopilot`;",
    "`By: train`; autopilot's, after its train begins, `By: autopilot`;")

    rep("plugins/factory/scripts/factory.py",
    """    changed ones both the read-only list and the approver cleared; and autopilot before its
        train. A loop's attempt""",
    """    changed ones both the read-only list and the approver cleared; and autopilot after its train
        begins, for the changes `train --begin`'s `accept` names (635). A loop's attempt""")

    rep("plugins/factory/scripts/train.py",
    """    `--eject` puts the change at fault back at its pre-train commit,""",
    """    `--eject` takes, where the train names no fault, a change's acceptance checks still due
        before its commit (`landing.accept_due()`) as its fault, cause `refusal`, recorded as begin
        records a change it leaves out (635 R5).
        It puts the change at fault back at its pre-train commit,""")

    rep("plugins/factory/README.md",
    """lands what is ready as a train (`land-check`, `train --begin --by autopilot`, `train --run`),
    waiting""",
    """lands what is ready as a train (`land-check`, `train --begin --by autopilot`, `train --run`),
    running each change's acceptance checks after its train begins, never before it: `factory.py
    accept` for each change `--begin` names as still to run, on the tree as brought up, so each runs
    once. A change whose checks don't pass there is held in the words a run out of time or a failure
    gets, and taken out with `train --eject`, whose fault, where the train names none, is checks still
    due before the commit (cause `refusal`, recorded as a change `--begin` leaves out, its way on
    `/sdlc-factory:land <NNN>`, which runs them again after its yes); the rest lands. An eject
    refused there ends the train with `train --stop`. It waits""")
    EOF
    sed -n 1808,1822p plugins/factory/README.md
Exit: 0
Output:
    and the intent-writer for each seed's intent (`agent --task intent --seed`, its brief carrying the
    plan's tier and reason), opened by `sdlc.py new` with `idea:`, `serves:` (the goal's open
    outcomes, else the writer's, else `none`), the seed's `origin:`, its number in the heading and
    `opened_by: autopilot`; and
    lands what is ready as a train (`land-check`, `train --begin --by autopilot`, `train --run`),
    running each change's acceptance checks after its train begins, never before it: `factory.py
    accept` for each change `--begin` names as still to run, on the tree as brought up, so each runs
    once. A change whose checks don't pass there is held in the words a run out of time or a failure
    gets, and taken out with `train --eject`, whose fault, where the train names none, is checks still
    due before the commit (cause `refusal`, recorded as a change `--begin` leaves out, its way on
    `/sdlc-factory:land <NNN>`, which runs them again after its yes); the rest lands. An eject
    refused there ends the train with `train --stop`. It waits up to `wait` minutes for a change nearly ready when landing them together saves a run.
    Where the base branch lands through pull requests, its question says it proposes the rest as pull
    requests, and a train stopped at `wait` is no stop: each change it proposed is placed `proposed`
    with its pull request, the run builds on, reads the train again at most once in `MERGE_EVERY` and

### Call 49

Command:
    git grep -n "before.*\`train --begin\`\|accept.*before.*begin\|pre-train accept\|before the train.*accept\|accept.*before the train" -- docs README.md plugins/factory/README.md plugins/factory/skills plugins/factory/scripts/autopilot.py plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py plugins/factory/scripts/train.py | head
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:3300:may be behind the base branch before `land-check` signals it and `train --begin` brings it up to
    plugins/factory/scripts/landing.py:2907:    rule `_land_readiness()` (its `before`) and `train --begin` (its `accept`) read (632 R5): it
    plugins/factory/scripts/train.py:132:    earlier train's (`rounds_before`, from `train --begin`): a change brought up to date by hand
    plugins/factory/scripts/train.py:417:    """A change's branch back at its pre-train commit (`_back_to()`: before `train --begin` moved
    plugins/factory/scripts/train.py:991:    """The commit a put-back returns change `mine` to: the one it had before `train --begin`

### Call 50

Command:
    sed -n 2905,2910p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def accept_due(root: Path, folder: Path, checks: list) -> bool:
        """Whether change `folder`'s acceptance checks must run before its landing commit, the one
        rule `_land_readiness()` (its `before`) and `train --begin` (its `accept`) read (632 R5): it
        has `checks`, isn't committed yet (`stage: test`, or a change shipped whose commit failed,
        316), and has no `PASS` from `_accept_state()` on its build as it stands."""
        if not checks:

### Call 51

Command:
    sh -c "! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF \"autopilot's, before its train\" && ! tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF 'and autopilot before its' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF \"autopilot's, after its train begins\" && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'is checks still due before the commit'"
Exit: 0
Output:
    (Bash completed with no output)

### Call 52

Command:
    uv run --group dev ruff check plugins/factory/scripts tests/test_autopilot.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts tests/test_autopilot.py tests/test_train.py; git diff plugins/factory/scripts/train.py | head -150
Exit: 0
Stages: 0 0
Output:
    +    committed = _landing_commit(tree, name) is not None
    +    if moved.get("undo") and moved.get("state") != "refused" and not undone and not committed:
    +        return moved["undo"]
    +    return None
    +
    +
     def _amend_left(tree: Path, folder: Path, edits: dict | None) -> str | None:
         """An eject's or a stop's amend of its own records after the put-back (634 R1), leaving the
         edits the put-back carried (`edits`, R8) where they are (R9): what git said, or None."""
    @@ -2599,14 +2648,8 @@ def _train_stop(main: Path, state: dict) -> int:
                     problems.append(f"{name}: {problem}")
             entry = {"change": name, "undo": undo, "edits": edits,
                      "head": (factory._git(tree, "rev-parse", "HEAD") or "")[:12]}  # fmt: skip
    -        # A move the put-back couldn't undo, offered to the person only while the work is still
    -        # uncommitted (422): once a landing commit holds it, a reset to before the move would
    -        # take the work off the branch, so only the base under it moved, and nothing is offered.
    -        moved = mine.get("moved") or {}
    -        undone = _back_to(mine) == moved.get("from")
    -        committed = _landing_commit(tree, name) is not None
    -        if moved.get("undo") and moved.get("state") != "refused" and not undone and not committed:

### Call 53

Command:
    sed -n 13045,13058p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def cmd_accept(root: Path, ident: str) -> int:
        """Run change `ident`'s acceptance checks through `sdlc.py accept`, in its worktree, and add
        the attempt to `build/land-accept.md`, in the gate file's shape: never reading or running
        `checks.md` itself. No skill's rule grants it, so the harness asks before a person's run; a
        landing train's loop runs it unasked only on a change as stacked whose checks
        `landing.checks_clearance()` clears: the commands the person's yes covered word for word, or
        changed ones both the read-only list and the approver cleared; and autopilot after its train
        begins, for the changes `train --begin`'s `accept` names (635). A loop's attempt carries its `By:` line (`_accept_by()`), so only a person's is counted
        as a stop. Before
        the landing's commit it records the landing step `checks` (`_record_land()`), for the board;
        after, `recheck`, its own step after the gate. Both after it holds an accept's weight in the
        machine's pool at `land` (355 R4): past the wait, a refusal with no attempt recorded (R8),
        only the wait's own row (359 R10)."""
        folder, refusal = find_change(root, ident)

### Call 54

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, old, new):
        p = Path(path); s = p.read_text()
        assert s.count(old) == 1, (path, old[:60])
        p.write_text(s.replace(old, new))
    rep("plugins/factory/scripts/factory.py",
    """    begins, for the changes `train --begin`'s `accept` names (635). A loop's attempt carries its `By:` line (`_accept_by()`), so only a person's is counted
        as a stop. Before
        the landing's commit""",
    """    begins, for the changes `train --begin`'s `accept` names (635). A loop's attempt carries its
        `By:` line (`_accept_by()`), so only a person's is counted as a stop. Before the landing's
        commit""")
    rep("plugins/factory/scripts/train.py",
    """    last = factory.landing._accept_last(tree, folder)
        if last is None:
            said = "haven't passed"
        else:
            said = "timed out" if last.get("timed_out") else "failed"
        return""",
    """    last = factory.landing._accept_last(tree, folder)
        said = "haven't passed" if last is None else "timed out" if last.get("timed_out") else "failed"
        return""")
    EOF
    uv run --group dev ruff check plugins/factory/scripts tests/test_autopilot.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts tests/test_autopilot.py tests/test_train.py
Exit: 1
Output:
    All checks passed!
    unformatted: File would be reformatted
       --> plugins/factory/scripts/train.py:853:14
        |
    852 |         return factory.emit(
        -             {"refusals": [f"{n}: {why}: {ways.get(n) or _bring_up_way(n)}"
        -                           for n, why in left.items()]}, 1  # fmt: skip
    853 +             {
    854 +                 "refusals": [
    855 +                     f"{n}: {why}: {ways.get(n) or _bring_up_way(n)}" for n, why in left.items()
    856 +                 ]
    857 +             },
    858 +             1,  # fmt: skip
    859 |         )
        |

    1 file would be reformatted, 12 files already formatted

### Call 55

Command:
    uv run --group dev ruff check plugins/factory/scripts tests && uv run --group dev ruff format --check plugins/factory/scripts tests && uv run --group dev pytest -q -n 4 tests/test_train.py -k "checks_still_due_as_the_fault or offers_its_bring_up_undo or every_change_left_on_its_checks or couldnt_be_brought_up or every_change_has_an_unseen" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    226 files already formatted
    8 passed in 2.56s

### Call 56

Command:
    echo "SDLC_CPUS=$SDLC_CPUS"; git grep -n "TRAIN_COMMANDS\b" -- docs plugins/factory/README.md | head; git grep -n '"stop", "cancel"\|stop, cancel' -- plugins/factory/README.md | head -3; git status --short
Exit: 0
Output:
    SDLC_CPUS=1
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/train.py
     M tests/test_autopilot.py
     M tests/test_train.py
    ?? .sdlc/work/635-autopilot-checks-after-begin/

### Call 57

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 635 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 3.087 tests/test_next_up.py
    remote-gate-time 2.930 tests/test_nits.py
    remote-gate-time 0.722 tests/test_nothing_local.py
    remote-gate-time 1.817 tests/test_output_checks.py
    remote-gate-time 0.250 tests/test_playbook.py
    remote-gate-time 5.742 tests/test_prompt_paths.py
    remote-gate-time 4.146 tests/test_register_edits.py
    remote-gate-time 4.898 tests/test_register_lands.py
    remote-gate-time 10.982 tests/test_release.py
    remote-gate-time 0.812 tests/test_ship_ledger.py
    remote-gate-time 3.000 tests/test_ship_rounds.py
    remote-gate-time 5.816 tests/test_supervisor.py
    remote-gate-time 683.501 tests/test_train.py
    remote-gate-time 16.122 tests/test_train_lifecycle.py
    remote-gate-time 1.466 tests/test_upstream.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_train.py::test_the_step_memos_change_no_step - AssertionError: 549 git processes
    Remote gate red (red at gate (1): pytest): run 52126727180
    635-autopilot-checks-after-begin: the remote gate warns: the gate mirror's Actions budget runs out in about 0.1 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $162 would carry it there

### Call 58

Command:
    grep -n "def test_the_step_memos_change_no_step" -A60 tests/test_train.py | head -80
Exit: 0
Stages: 0 0
Output:
    6699-# and the base's `factory.toml` read once a commit (388 R9, its notes.md), and 142 still with 407's
    6700-# cuts to the readings. Measured again at 156 on 2026-12-20 (487), on the base after 484 landed,
    6701-# whose calls had grown to meet the old bound exactly: the bound is that plus 10%, so the next
    6702-# change that adds a git call to a landing step has room.
    6703-STEP_GIT_BOUND = 171
    6704-
    6705-
    6706-# ---------------------------------------------------------------- a kept change at landing (311)
    6707-
    6708-
    6709-def _landed_alone(tmp_path: Path, line: str) -> tuple[Path, Path]:
    6710-    """A repo whose `HEAD` is a landing commit ending in `line`, and change `001-alone`'s folder."""
    6711-    tmp_path.mkdir(parents=True)
    6712-    root = _plain_repo(tmp_path)
    6713-    folder = root / ".sdlc" / "work" / "001-alone"
    6714-    folder.mkdir(parents=True)
    6715-    (folder / "intent.md").write_text("---\nid: 001\nstage: shipped\n---\n", encoding="utf-8")
    6716-    _git(root, "add", "-A")
    6717-    _git(root, "commit", "-q", "-m", f"Alone\n\nIt does.\n\nRefs #1\n{line}")
    6718-    return root, folder

### Call 59

Command:
    git grep -n "TRAIN_GIT_BOUND =" -B8 tests/ | head -20
Exit: 0
Stages: 128 0
Output:
    fatal: option '-B8' must come before non-option arguments

### Call 60

Command:
    git grep -n -B10 "TRAIN_GIT_BOUND =" -- tests/ | head -20
Exit: 0
Stages: 0 0
Output:
    tests/test_train.py-6643-# 468 with its cuts to the readings (407's notes.md, `## Bounds`), the bound that plus 10%.
    tests/test_train.py-6644-# Counted on `test_the_step_memos_change_no_step`'s memo-on run since 416. 515 on the base branch
    tests/test_train.py-6645-# before 558, at the bound; 532 with its reading of the base branch's `[register] backend`, one
    tests/test_train.py-6646-# `show` a command (`base_config()`) and the factory's own where no other reader asked, the bound
    tests/test_train.py-6647-# that exactly (558's notes.md). 531 on the stack before 598; 539 with its reading of the base
    tests/test_train.py-6648-# branch's `round_check` and `round_remote` in every `load_config()` (the wide room), 533 once that
    tests/test_train.py-6649-# reading is kept a commit a process (`_base_file()`) and shown with the argv the base's other
    tests/test_train.py-6650-# readers give, the bound that exactly. 546 with the marshal's plan and its call on the red tip
    tests/test_train.py-6651-# (596), each reply read and its checked record vouched, the bound that exactly. 547 with the
    tests/test_train.py-6652-# put-back's one `git status` for the edits left outside the ejected change's folder (634).
    tests/test_train.py:6653:TRAIN_GIT_BOUND = 547

### Call 61

Command:
    uv run --group dev pytest -q tests/test_train.py::test_the_step_memos_change_no_step tests/test_train.py::test_an_ejected_brought_up_change_offers_its_bring_up_undo 2>&1 | tail -3; uv run --group dev pytest -q tests/test_land.py -k moved 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    ..                                                                       [100%]
    2 passed in 8.29s
    3 passed, 346 deselected in 2.15s

### Call 62

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 635 2>&1 | tail -6
Exit: 0
Stages: 0 0
Output:
    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    635-autopilot-checks-after-begin: the remote gate warns: the gate mirror's Actions budget runs out in about 0.1 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $163 would carry it there

### Call 63

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "begin_names_after or far_behind_change_whose_checks or fail_after_begin or eject_is_refused or out_of_time or current_pass or unlisted_command or land_batch"
Exit: 0
Output:
    .........                                                                [100%]
    9 passed, 185 deselected in 0.39s

### Call 64

Command:
    uv run --group dev pytest -q tests/test_train.py -k "checks_still_due_as_the_fault or offers_its_bring_up_undo or every_change_left_on_its_checks or couldnt_be_brought_up or every_change_has_an_unseen or checks_run_once_after_begin or step_memos_change_no_step"
Exit: 0
Output:
    ..........                                                               [100%]
    10 passed, 484 deselected in 12.99s

### Call 65

Command:
    uv run --group dev pytest -q tests/test_land.py -k moved
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 66

Command:
    SDLC_BASE=$(git merge-base HEAD main) sh -c "! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF \"autopilot's, before its train\" && ! tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF 'and autopilot before its' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF \"autopilot's, after its train begins\" && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'is checks still due before the commit'"
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 67

Command:
    uv run --group dev pytest -q tests/test_land.py -k moved
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 346 deselected in 2.59s

### Call 68

Command:
    SDLC_BASE=$(git merge-base HEAD main) sh -c "! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF \"autopilot's, before its train\" && ! tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF 'and autopilot before its' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF \"autopilot's, after its train begins\" && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'is checks still due before the commit'"
Exit: 0
Output:
    (Bash completed with no output)

### Call 69

Command:
    ! git grep -n "TRAIN_COMMANDS" -- docs README.md plugins/factory/README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 70

Command:
    ! git grep -n "and autopilot before its\|autopilot's, before its train" -- docs README.md plugins/factory
Exit: 0
Output:
    (Bash completed with no output)

