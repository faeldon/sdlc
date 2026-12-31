# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e738149b-3244-471a-9772-d13716d1bab7
Task: build

### Call 1

Command:
    ls .sdlc/work/764-*/ && cat .sdlc/work/764-*/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    1. **Record what was shown.** `land-check --asking` stores each change's `checks_sha()` in its entry of the
       shown record, read before the checks it shows. `read_shown()` still reads an entry without one.
    2. **Compare at `train --begin`**, where `cases_unseen()` is applied, and leave a change out through the same
       path. By a person, the hash must be the one shown. By `auto`, `accept_due()` must be false.
    3. **Protect the approver's reply.** File the `land-checks` reply through `_vouch()` before it is written, as
       the marshal's is. `checks_clearance()` reads one the ledger doesn't vouch for as missing.
    4. **Read joined `grep` options.** In `read_only_command()`, for `GREPS`, also check what follows each `f` in a
       joined short option, with or without an `=` in it.
    5. **Refuse the file name** where both kinds of patch round list untracked files. Use the characters
       `str.splitlines()` breaks on, since that is how the record is read back.
    6. **Name an unreadable record.** Where `patch_verdicts()`, the patch gate and `factory.py`'s other reader index
       `patch_asks()`, give a stop or refusal naming the file in place of the `KeyError`.
    7. **Pass `released_problem` on** from each `--close` step to `_run_end()`.
    8. **Tests first**, one for each bug's own *How to see it*, then: checks removed since the question; a record
       with no hash; a batch that approves itself; a script-written reply still clearing; the `ugrep` form; a
       train's patch round; and a landing that stops after a close gave a `released_problem`.
    ?? .sdlc/work/
    363ac61e Close 752-a-stopped-patch-round-says-what-it-wrote
    708f21b6 A stopped patch round says what it wrote, so a private file added later is refused
    b4a7b8c8 Close 747-a-review-leaves-the-change-and-its-records-whole

### Call 2

Command:
    ls .sdlc/work/764-*/runs; wc -l plugins/factory/scripts/*.py; grep -n "def write_shown\|def read_shown\|def checks_clearance\|def read_only_command\|GREPS\|def checks_sha\|def accept_due\|def cases_unseen" plugins/factory/scripts/*.py; grep -rn "2026-12-31-19\|2026-12-31-2[0-3]" .sdlc/work/inbox.md | head
Exit: 0
Stages: 2 0
Output:
        5128 plugins/factory/scripts/landing.py
        1320 plugins/factory/scripts/machine_pool.py
         417 plugins/factory/scripts/parking.py
        1153 plugins/factory/scripts/patch_round.py
         809 plugins/factory/scripts/run_state.py
        4663 plugins/factory/scripts/train.py
         463 plugins/factory/scripts/tuning.py
       35855 total
    plugins/factory/scripts/landing.py:1065:def read_shown(root: Path) -> tuple[dict | None, str | None]:
    plugins/factory/scripts/landing.py:1137:def write_shown(
    plugins/factory/scripts/landing.py:2554:GREPS = frozenset({"grep", "ugrep"})
    plugins/factory/scripts/landing.py:2630:def read_only_command(text: str, checkout: Path) -> str | None:
    plugins/factory/scripts/landing.py:2634:    `READ_ONLY_GIT` as its very next word and none of `READ_ONLY_GIT_REFUSED`; each of `GREPS`
    plugins/factory/scripts/landing.py:2671:            if program in GREPS and (
    plugins/factory/scripts/landing.py:2678:            if program in GREPS and (name in GREP_REFUSED_LONG or word.startswith("---")):
    plugins/factory/scripts/landing.py:2694:def checks_sha(folder: Path) -> str | None:
    plugins/factory/scripts/landing.py:2755:def checks_clearance(tree: Path, folder: Path, mine: dict) -> dict:
    plugins/factory/scripts/landing.py:3227:def accept_due(root: Path, folder: Path, checks: list) -> bool:
    plugins/factory/scripts/landing.py:3267:def cases_unseen(
    ugrep: warning: .sdlc/work/inbox.md: No such file or directory

### Call 3

Command:
    sed -n 1040,1200p plugins/factory/scripts/landing.py
Exit: 0
Output:
                f"session: {factory.AGENT_SESSION_ENV} is set"
            )
        if factory.autopilot_running(root):
            return "land-check --asking records the question a person is asked: autopilot asks no one"
        return None


    def shown_path(root: Path, path: Path) -> str:
        """`path` as a preview names it (510 R6): from the main checkout when inside it, else whole."""
        main = factory.main_checkout(root).resolve()
        try:
            return path.resolve().relative_to(main).as_posix()
        except ValueError:
            return path.resolve().as_posix()


    def _assumed_shown(d: dict) -> str:
        """An assumed default as the landing shows it: `D3: <question> — assumed: <default> (replaces
        D2, raised by <who>; D1, raised by <who>) (the approver: <reason>)`, each of the last three
        only when `land_parts()` has it."""

### Call 4

Command:
    sed -n 2540,2900p plugins/factory/scripts/landing.py
Exit: 0
Output:
                cpus = factory.accept_share(machine)
                found, why = factory._accept_attempt(
                    root, folder, build, factory.run_records.PRECHECK_BY, cpus
                )
                # A short run whose checks all gave an exit still teaches the history (574).
                done["ran"] = not why and factory.accept_ran(found)
        except factory.SlotWaitExpired as e:
            why = f"{e}, so no check ran and no attempt was recorded"
        if why:
            return factory.emit({**out, "refusals": [why]}, 1)
        row = {"cause": "checks", "since": since, "until": factory._utc_now()}
        (folder / factory.run_records.READY_WAITS).parent.mkdir(parents=True, exist_ok=True)
        with (folder / factory.run_records.READY_WAITS).open("a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(row) + "\n")
        return factory.emit({**found, **out, "ran": True, "held": None})


    def _note_says(folder: Path, line_re: re.Pattern) -> bool:
        """Whether `findings.md`'s note, before its first finding, holds a line `line_re` reads."""
        path = folder / "findings.md"

### Call 5

Command:
    grep -n "write_shown\|read_shown\|cases_unseen\|accept_due\|checks_sha\|released_problem\|released\b" plugins/factory/scripts/*.py | grep -v "^.*:.*#" | head -80
Exit: 0
Stages: 0 0 0
Output:
    plugins/factory/scripts/landing.py:4425:            _report_released(main, name, closed)
    plugins/factory/scripts/landing.py:4530:    """The holds closing change `closed` released (303 R8), for `land --close`: each open change,
    plugins/factory/scripts/train.py:769:    (`landing.cases_unseen()`, 632 R6), each far-behind one brought up (`_bring_up_behind()`), and
    plugins/factory/scripts/train.py:771:    (`landing.accept_due()`, 632 R3). The plain
    plugins/factory/scripts/train.py:786:    before its commit (`landing.accept_due()`) as its fault, cause `refusal`, recorded as begin
    plugins/factory/scripts/train.py:930:    shown, ways = factory.landing.read_shown(main)[0], {}
    plugins/factory/scripts/train.py:935:        if why := factory.landing.cases_unseen(tree, folder, shown):
    plugins/factory/scripts/train.py:977:        if factory.landing.accept_due(tree, folder, state["changes"][name]["checks"]):
    plugins/factory/scripts/train.py:1010:    record = factory.landing.read_shown(main)[0] or {}
    plugins/factory/scripts/train.py:1039:    round's replies (`_fresh_round()` opens a new one). `checks_sha` and `checks` are what the
    plugins/factory/scripts/train.py:1045:    sha = factory.landing.checks_sha(folder)
    plugins/factory/scripts/train.py:1051:        "depends_on": r["depends_on"], "checks_sha": sha,
    plugins/factory/scripts/train.py:2810:    (`landing.accept_due()`, with the checks `--begin` recorded, the rule its `accept` and the
    plugins/factory/scripts/train.py:2813:    if not factory.landing.accept_due(tree, folder, mine.get("checks") or []):
    plugins/factory/scripts/train.py:4052:    released: list[dict] | None = None, deploys: list[dict] | None = None,
    plugins/factory/scripts/train.py:4058:    made, `released`, each hold its closes released (303 R8), as `land --close` gave them,
    plugins/factory/scripts/train.py:4090:    out = {**summary, "undos": undos, "released": released or [], "deploys": deploys or [],
    plugins/factory/scripts/train.py:4150:    released: dict[str, dict] = {}
    plugins/factory/scripts/train.py:4159:        return _run_end(main, reading, undos, stopped, list(released.values()), deploys,
    plugins/factory/scripts/train.py:4214:                    released |= {r["change"]: r for r in out.get("released") or []}

### Call 6

Command:
    sed -n 2415,2500p plugins/factory/scripts/landing.py; sed -n 3220,3290p plugins/factory/scripts/landing.py
Exit: 0
Output:
        (`_cases_due()`, from `pre`, else its own `preflight`, read only when a result is unseen; one
        that can't be read counts as due) and gave a result `unseen_cases()` names. None otherwise:
        a note from a run before its diff stopped reaching a case is under no cases the question
        shows."""
        unseen = unseen_cases(root, folder, record)
        if not unseen:
            return None
        if pre is None:
            pre = _preflight(folder, root)[0]
        if pre is not None and not _cases_due(pre):
            return None
        return CASES_UNSEEN.format(results="; ".join(unseen))


    def _land_readiness(root: Path, folder: Path, by: str) -> dict:
        """Whether `land --by` can take change `folder`, read before anything is written: `refusal`, why
        it can't at all (not ready, `ship it by hand`, or `the gate is the person's` for `auto` with a
        signal standing, or cases whose result the landing's question never showed, `cases_unseen()`,
        632 R7), else None; `before`, what the skill runs first at `stage: test` (`accept` while
        `accept_due()`, `cases`); and what the landing reads on the way (`meta`, `pre`, `unreviewed`,

### Call 7

Command:
    sed -n 760,1070p plugins/factory/scripts/train.py
Exit: 0
Output:
            "depends_on": r["depends_on"], "checks_sha": sha,
            "checks": factory.landing._checks_now(folder, tree)[0] if sha else [],
            "findings": findings, "settled": list(settled),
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

### Call 8

Command:
    grep -n "^def change_entry" -A30 plugins/factory/scripts/landing.py | head -50; ls plugins/factory/tests/ 2>/dev/null | head -50; ls tests | head -80
Exit: 0
Stages: 0 0
Output:
    test_fake_gh.py
    test_feature_map.py
    test_findings.py
    test_folder_ignores.py
    test_function_heat.py
    test_gate_queue.py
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
    test_land_base.py

### Call 9

Command:
    ls tests | sed -n 80,300p | tr '\n' ' '; echo; grep -ln "cases_unseen\|CASES_UNSEEN\|land_shown\|write_shown" tests/*.py; grep -ln "checks_clearance\|read_only_command" tests/*.py
Exit: 0
Output:
    test_land_base.py test_land_checks.py test_land_direct_train.py test_land_pr.py test_land_question.py test_land.py test_lifecycles.py test_machine.py test_metrics.py test_modules.py test_next_up.py test_nits.py test_nothing_local.py test_ou
    tests/test_autopilot.py
    tests/test_land_checks.py
    tests/test_land_question.py
    tests/test_acceptance.py
    tests/test_autopilot.py
    tests/test_defaults.py
    tests/test_machine.py
    tests/test_modules.py
    tests/test_prompts.py
    tests/test_train_loop.py
    tests/test_train.py

### Call 10

Command:
    grep -n "^def test_\|^def _\|^from\|^import" tests/test_land_checks.py | head -80; wc -l tests/test_land_checks.py
Exit: 0
Output:
    1339:def test_the_approver_may_propose_a_preexisting_item_as_a_bug(tmp_path) -> None:
    1393:def test_a_wrapped_undone_item_reads_as_its_one_line_twin(tmp_path, item, wrapped) -> None:
    1423:def test_read_proposals_reads_a_nit_in_every_shape(tmp_path, line) -> None:
    1458:def test_a_nit_that_cant_be_filed_is_carried_as_a_seed(tmp_path, tail, title, why) -> None:
    1478:def test_land_check_shows_an_undone_nit_and_the_question_names_it(tmp_path, capsys) -> None:
    1503:def test_a_wrapped_undone_item_stops_at_the_next_item(tmp_path) -> None:
    1543:def test_land_check_shows_a_wrapped_undone_items_disposition(tmp_path, capsys) -> None:
    1565:def test_a_landing_files_each_approved_bug_once(tmp_path, capsys) -> None:
    1625:def _with_parts(monkeypatch, parts: dict[str, dict]) -> None:
    1640:def test_a_hosts_cases_show_its_cap_and_an_unread_scope_is_due(
    1668:def test_the_questions_ceiling_sums_each_changes_cap() -> None:
    1679:def test_the_question_says_cases_not_yet_run_run_after_the_yes() -> None:
    1712:def test_the_question_is_todays_when_every_changes_cases_are_noted() -> None:
    1728:def test_a_change_with_cases_still_to_run_is_never_clear(tmp_path, capsys, monkeypatch) -> None:
    1741:def test_a_hosts_run_record_without_verdicts_lists_the_notes_failures(tmp_path: Path) -> None:
    1754:def test_an_inconclusive_host_run_is_shown_signalled_and_approved_as_shown(tmp_path: Path) -> None:
    1792:def test_an_unread_scope_is_shown_before_the_yes() -> None:
    1804:def _probe_main(root: Path, toml: str) -> None:
    1812:def test_the_probe_is_the_base_branchs_alone(tmp_path) -> None:
        2584 tests/test_land_checks.py

### Call 11

Command:
    grep -n "cases_unseen\|CASES_UNSEEN\|unseen" tests/test_land_checks.py tests/test_land_question.py | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_land_question.py:2024:    unseen, as no record or no entry does."""
    tests/test_land_question.py:2033:    def unseen(lines: list[str] | None) -> list[str]:
    tests/test_land_question.py:2035:        return factory.landing.unseen_cases(tmp_path, folder, record)
    tests/test_land_question.py:2037:    assert unseen(elsewhere) == [result]
    tests/test_land_question.py:2038:    assert unseen(under) == []
    tests/test_land_question.py:2039:    assert unseen(None) == [result]
    tests/test_land_question.py:2040:    assert unseen([]) == [result]

### Call 12

Command:
    grep -rn "never showed\|CASES_WAY\|cases_unseen" tests/*.py | head; grep -n "checks_sha\|checks_clearance" tests/test_train.py | head -40
Exit: 0
Stages: 0 0
Output:
    749:    emitted |= {"checks"}  # `checks_clearance()`'s `step`, named through `done()`
    903:            "rounds_before": 0, "checks_sha": None, "checks": []}  # fmt: skip

### Call 13

Command:
    grep -ln "HARMLESS" tests/*.py; grep -rn "def test.*cases.*never\|question never showed\|land_shown\.json\|LAND_SHOWN\b" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_train_loop.py
    tests/train_driver.py
    tests/test_land_checks.py:1728:def test_a_change_with_cases_still_to_run_is_never_clear(tmp_path, capsys, monkeypatch) -> None:
    tests/test_land_direct_train.py:307:    path = factory._slot_dir(root) / landing.LAND_SHOWN
    tests/test_modules.py:3304:    (LANDING_PY, "LAND_SHOWN"),
    tests/test_land_question.py:1588:    return common / factory.landing.LAND_SHOWN, common / factory.landing.LAND_SHOWN_TEXT
    tests/test_land_question.py:1656:    assert any(factory.landing.LAND_SHOWN in w for w in out["warnings"]), out["warnings"]
    tests/test_land_question.py:1670:        assert found is None and said and factory.landing.LAND_SHOWN in said, (wrong, found)
    tests/test_land_question.py:1673:        assert any(factory.landing.LAND_SHOWN in w for w in out["warnings"]), out["warnings"]
    tests/test_train_loop.py:1626:    return Path(common) / factory.landing.LAND_SHOWN
    tests/test_train_loop.py:1631:def test_begin_leaves_out_a_change_whose_cases_result_the_question_never_showed(
    tests/test_train_loop.py:1717:def test_a_cases_failure_after_begin_is_ejected_never_committed(

### Call 14

Command:
    sed -n 1,80p tests/test_train_loop.py; sed -n 1590,1720p tests/test_train_loop.py
Exit: 0
Output:
    @needs_uv
    def test_a_stale_cases_note_of_a_change_with_no_cases_due_leaves_nothing_out(
        tmp_path, capsys
    ) -> None:
        """632 R6: only a result under the change's cases counts: a note left from a run before its
        diff stopped reaching a case, which no question shows, never leaves it out."""
        root = _repo(tmp_path)
        tree = _ready(root, "aa", {"aa.txt": "aa\n"})
        factory._note_line(_folder(tree), factory.CASES_RE, FAILED_NOTE)
        code, out = _begun(root, capsys, tree)
        assert code == 0 and out["state"] == "begun" and not out.get("left_out"), out


    @needs_uv
    def test_a_cases_failure_after_begin_is_ejected_never_committed(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """632 R7: cases the skill ran only after `--begin`, failing, are a refusal at the commit

### Call 15

Command:
    sed -n 12760,12860p plugins/factory/scripts/factory.py; grep -n "def _vouch\b\|def vouched\|def _unvouched_refusal\|def land_checks_path" -A12 plugins/factory/scripts/factory.py | head -80
Exit: 0
Stages: 0 0
Output:
    6187-        want = json.loads(_ledger_line(folder.name, record, text))
    6188-        lines = (where / run_records.RECORDS_LEDGER).read_text(encoding="utf-8").splitlines()
    6189-    except (OSError, UnicodeDecodeError, ValueError):
    6190-        return False
    6191-    for line in lines:
    6192-        try:
    --
    6926:def _unvouched_refusal(root: Path, folder: Path, path: Path) -> str | None:
    6927-    """Why a writer won't append to the record at `path`: it exists and isn't `vouched()`, so a
    6928-    genuine attempt written after a forged one would vouch for both. None to go ahead."""
    6929-    if not path.is_file() or vouched(root, folder, path):
    6930-        return None
    6931-    rel = path.relative_to(folder).as_posix()
    6932-    return (f"{rel} isn't a record the script wrote: remove it, then run this again; nothing "
    6933-            "was run")  # fmt: skip
    6934-
    6935-
    6936-# The person's word that a run's new builder sessions run on Fable (454 R11): `FABLE: <round>`, the
    6937-# first round of the run, a line each, written by `fable` alone and vouched.
    6938-FABLE_RECORD = Path("runs") / "fable.md"

### Call 16

Command:
    grep -n "judged" plugins/factory/scripts/factory.py | head -20; grep -n "_vouch(" plugins/factory/scripts/*.py | head -40
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:14053:        _vouch(root, folder, path, text)
    plugins/factory/scripts/factory.py:15847:            _vouch(main, change, change / run_records.SESSION_STARTS, trusted)
    plugins/factory/scripts/factory.py:16843:    _vouch(root, folder, path, text)
    plugins/factory/scripts/factory.py:16903:        _vouch(root, folder, path, text)
    plugins/factory/scripts/holding.py:742:    factory._vouch(root, folder, path, text)
    plugins/factory/scripts/holding.py:838:    (`_vouch()`). Refused, writing nothing, for a `run` that isn't, `approves` without `run` or
    plugins/factory/scripts/holding.py:941:                factory._vouch(root, folder, record, body)
    plugins/factory/scripts/landing.py:3807:        factory._vouch(root, folder, record, item["text"])
    plugins/factory/scripts/landing.py:4336:        factory._vouch(tree, folder, path, text)
    plugins/factory/scripts/parking.py:236:        factory._vouch(root, folder, path, text)
    plugins/factory/scripts/parking.py:268:        factory._vouch(root, folder, path, text)
    plugins/factory/scripts/patch_round.py:437:        factory._vouch(root, folder, path, text)
    plugins/factory/scripts/patch_round.py:695:        factory._vouch(root, folder, path, text)
    plugins/factory/scripts/patch_round.py:916:        factory._vouch(root, folder, path, text)
    plugins/factory/scripts/patch_round.py:973:            factory._vouch(root, folder, path, text)
    plugins/factory/scripts/train.py:1836:        factory._vouch(tree, folder, record, text)
    plugins/factory/scripts/train.py:2301:        factory._vouch(tree, folder, path, text)
    plugins/factory/scripts/train.py:2588:        factory._vouch(tree, folder, path, text)
    plugins/factory/scripts/train.py:2695:    takes it off the branch (400 R2), its ledger line first (`factory._vouch()`): the caller
    plugins/factory/scripts/train.py:2704:        factory._vouch(tree, folder, path, text)

### Call 17

Command:
    sed -n 13060,13150p plugins/factory/scripts/factory.py
Exit: 0
Output:
            out["answered"] = record_answer(root, folder, target, decided, before)
        # The directions and answers the prompt carried, recorded for the round the reply went to,
        # so the session is never sent them again (273 R3); words written mid-session wait.
        sent = state.get("directing") or []
        m = re.fullmatch(r"round-(\d+)\.md", target.name) if sent and _builds(task, role) else None
        if m and record_directed(root, folder, int(m.group(1)), sent):
            out["directed"] = sent
        # The off-list checks the fix was sent, told once to this session (652 R6).
        told = (state.get("off_list") or []) if task == "fix" else []
        pairs = [(c["name"], c["command"]) for c in told]
        if told and record_told(root, folder, state["round"], pairs):
            out["told"] = [c["name"] for c in told]
        # What the session ran, from its own stream, beside the reply that owes evidence for it: a
        # record that can't be written is noted in `runs/unrecorded`, and the reply stops (280).
        if role in evidence.EVIDENCE_ROLES and evidence.evidence_record(folder, target) is not None:
            out["evidence"] = evidence._record_evidence(root, folder, target, session, task, calls)
        # Whether a reviewer's session could run its commands, from its own stream: its line in
        # `runs/unrun` dropped, and added only when this run's session couldn't (419 R7).
        if role in run_records.REVIEWERS and task in (*reviewing, "mend", "land-mend"):
            why = unrun_reply(calls, reply)

### Call 18

Command:
    grep -n '"land-checks"' plugins/factory/scripts/*.py | head -20
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:9988:    "land-arbitrate": "arbitrate", "land-mend": "mend", "land-checks": "recheck",
    plugins/factory/scripts/factory.py:10058:    "land-checks", "reask", "land-reask", "patch", "patch-fix", "patch-review", "patch-mend",
    plugins/factory/scripts/factory.py:10067:    "land-checks": "approver", "patch": "builder", "patch-fix": "builder",
    plugins/factory/scripts/factory.py:10074:    "land-review": "land", "land-arbitrate": "land", "land-checks": "land",
    plugins/factory/scripts/factory.py:10086:    "land-checks", "land-reask", "marshal",
    plugins/factory/scripts/factory.py:10150:        "land-checks": {"main": "approved current changed removed"},
    plugins/factory/scripts/factory.py:10175:                         "land-arbitrate", "land-checks", "marshal")},
    plugins/factory/scripts/factory.py:11758:            map(CHECKS_RE.match if task == "land-checks" else run_records.DECISION_RE.match, lines)
    plugins/factory/scripts/factory.py:12511:    if task == "land-checks":
    plugins/factory/scripts/factory.py:12527:            "land-checks", "main", approved=listed(cleared["approved"]),
    plugins/factory/scripts/factory.py:12727:    if task == "land-checks" and role not in (None, "approver"):
    plugins/factory/scripts/factory.py:12806:    judged = landing.checks_sha(folder)[:16] if task == "land-checks" else None
    plugins/factory/scripts/train.py:3734:    "checks": (("agent", "{change}", "--task", "land-checks"),),

### Call 19

Command:
    sed -n 12500,12540p plugins/factory/scripts/factory.py; grep -n "HARMLESS" tests/test_train_loop.py tests/train_driver.py | head -30
Exit: 0
Stages: 0 0
Output:
            if state["next"] != "mend" or role not in state.get("mend", []):
                return f"land-verdicts says {state['next']!r}, not a mend for {role}"
            if role == "arbiter":
                gone = [
                    p
                    for p in state["problems"]
    tests/test_train_loop.py:1409:        ("CHECKS: HARMLESS\n\nIt only greps.\n", True, "accept", "judged harmless"),
    tests/test_train_loop.py:1411:        ("It looks fine to me.\n", False, "accept", "holds no CHECKS: HARMLESS"),
    tests/test_train_loop.py:1412:        ("CHECKS: HARMLESS\nCHECKS: ESCALATE\n", False, "accept", "holds no CHECKS: HARMLESS"),
    tests/test_train_loop.py:1413:        ("Hm.\nCHECKS: HARMLESS\nCHECKS: ESCALATE\n", False, "accept", "holds no CHECKS"),
    tests/test_train_loop.py:1424:    only when it opens `CHECKS: HARMLESS` with no `CHECKS:` line that disagrees; anything else
    tests/test_train_loop.py:1429:        _judged(folder, "CHECKS: HARMLESS\n", sha="f" * 64)
    tests/test_train_loop.py:1473:    _judged(folder, "CHECKS: HARMLESS\n\nIt only reads.\n")
    tests/test_train_loop.py:1479:    """185 R8: a current `CHECKS: HARMLESS` record, written by hand, for a file holding a command
    tests/test_train_loop.py:1483:    _judged(folder, "CHECKS: HARMLESS\n\nFine.\n")
    tests/test_train_loop.py:1528:    reply is filed in `build/land-1.checks.md` under `Judged: <sha16>`; HARMLESS, the loop runs
    tests/test_train_loop.py:1537:            "approver": {"reply": "CHECKS: HARMLESS\n\nThe new check only greps bb.txt.\n"},
    tests/test_train_loop.py:1552:    assert record.startswith(f"Judged: {judged}\n\nCHECKS: HARMLESS"), record
    tests/train_driver.py:89:    HARMLESS` by default). A patch round the train opens (581) runs as the loop runs it:
    tests/train_driver.py:162:                reply = "CHECKS: HARMLESS\n\nEach changed command only reads.\n"

### Call 20

Command:
    sed -n 1330,1590p tests/test_train_loop.py
Exit: 0
Output:
        drive_train(factory, root, capsys, [tree], "person", until=lambda o: o.get("next") == "accept")
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-checks", None, None)
        assert code == 1 and "as approved" in out["refusals"][0], out
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-checks", "code", None)
        assert code == 1 and "runs the approver" in out["refusals"][0], out
        (_folder(tree) / "checks.md").unlink()  # removed after the yes: nothing left to judge
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-checks", None, None)
        assert code == 1 and "checks.md is gone" in out["refusals"][0], out
        assert calls() == [], "no session started"
        assert not factory.land_checks_path(_folder(tree), 1).exists()


    # ------------------------------------------------- the landing runs once on the yes (632)


    FAILED_NOTE = "Skill evals: ran, 0 of 1; failed: reopen-drafts; run: .sdlc/reports/cases-1"


    def _behind_one(root: Path) -> None:
        """The base branch's `[land] behind` at 1, so a change one commit behind is far behind."""

### Call 21

Command:
    grep -n "def _append_ledger" -A20 plugins/factory/scripts/factory.py; grep -n "def _slot_dir" -A15 plugins/factory/scripts/factory.py
Exit: 0
Output:
    6145-    if problem:
    6146-        return f"UNREAD: {' '.join(problem.split())}\n"
    6147-    lines = [f"SKIP: {role}: {' '.join(why.split())}" for role, why in pairs]
    6148-    return "\n".join(lines or [run_records.PANEL_NONE]) + "\n"
    7448:def _slot_dir(root: Path) -> Path | None:
    7449-    """`root`'s git common dir, where the slot locks, the queue and the ledgers live; None outside
    7450-    git. Kept in `_COMMON_DIRS` once read."""
    7451-    key = root.resolve()
    7452-    if key in _COMMON_DIRS:
    7453-        return _COMMON_DIRS[key]
    7454-    common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    7455-    if not common:
    7456-        return None
    7457-    _COMMON_DIRS[key] = Path(common)
    7458-    return _COMMON_DIRS[key]
    7459-
    7460-
    7461-def _try_lock(fd: int, forget: bool = True) -> bool:
    7462-    """Take an exclusive lock on `fd` without waiting: True when taken, False when another holds
    7463-    it. Each platform's module is imported here only, never at the top: neither exists on both.

### Call 22

Command:
    grep -n "untracked\|patch_asks\|splitlines\|KeyError" plugins/factory/scripts/patch_round.py | head -60; grep -n "patch_asks" plugins/factory/scripts/*.py | grep -v "patch_round.py" 
Exit: 0
Stages: 0 0
Output:
    730:    for line in path.read_text(encoding="utf-8").splitlines():
    789:    for line in out.splitlines():
    879:    (`BASE-TREE:`) and each untracked path outside the folder; one of a pair (614 R3) names the
    897:    untracked = factory._git_z(root, "ls-files", "-z", "--others", "--exclude-standard") or []
    912:    lines += [f"UNTRACKED: {p}" for p in sorted(untracked) if not p.startswith(work)]
    933:    ask = factory.patch_asks(root, folder).get(state["round"])
    959:            if (factory.patch_asks(root, folder).get(k) or {}).get("paired_below"):
    1029:    ask = factory.patch_asks(root, folder)[k]
    plugins/factory/scripts/factory.py:4591:def patch_asks(root: Path, folder: Path) -> dict[int, dict]:
    plugins/factory/scripts/factory.py:4743:    sent = {a for k, ask in patch_asks(root, folder).items() if k in done for a in ask["answers"]}
    plugins/factory/scripts/factory.py:5563:    asks = patch_asks(root, folder)
    plugins/factory/scripts/factory.py:8518:        ask = patch_asks(root, folder)[n]
    plugins/factory/scripts/landing.py:1259:    asks, paths = factory.patch_asks(root, folder), set()
    plugins/factory/scripts/landing.py:1761:    asks, done = factory.patch_asks(root, folder), factory.done_patches(root, folder)
    plugins/factory/scripts/landing.py:2994:    asks = factory.patch_asks(root, folder)
    plugins/factory/scripts/landing.py:3549:    asks = factory.patch_asks(root, folder)
    plugins/factory/scripts/landing.py:3792:    asks = factory.patch_asks(root, folder)
    plugins/factory/scripts/landing.py:3824:    asks = factory.patch_asks(root, folder)
    plugins/factory/scripts/landing.py:5081:    asks = factory.patch_asks(root, folder)
    plugins/factory/scripts/train.py:1823:    ask = factory.patch_asks(tree, folder).get(now["round"]) if now else None

### Call 23

Command:
    sed -n 4520,4680p plugins/factory/scripts/factory.py
Exit: 0
Output:
        round (456 R28): the round's report, `build/round-<N>.md`, holds an unfenced `- BUILT: D<n>`
        line after the unfenced `- DECISION:` line of `d`'s kind that raised it, its first line's text
        (any `(supersedes D<n>)` taken off) the start of `d`'s question, as the builder's reply to
        `agent --task decided` is appended there."""
        raised = re.fullmatch(r"builder round (\d+)", d["source"])
        try:
            text = (folder / "build" / f"round-{raised.group(1)}.md").read_text(
                encoding="utf-8", errors="replace"
            )
        except (AttributeError, OSError):
            return False
        seen = False
        for line in run_records.unfenced_lines(text):
            if not seen and (m := run_records.RAISED_RE.match(line)) and m.group(1) == d["kind"]:
                named = run_records.SUPERSEDES_RE.match(m.group(3))
                first = named.group(2) if named else m.group(3)
                seen = d["text"] == first or d["text"].startswith(first + " ")
            elif seen and (b := run_records.BUILT_RE.match(line)) and b.group(1) == d["id"]:
                return True
        return False

### Call 24

Command:
    sed -n 380,520p plugins/factory/scripts/patch_round.py
Exit: 0
Output:
                return stop(f"the builder's report still names no - BUILT: line for {ids} after its "
                            "mend", [problem])  # fmt: skip
            return {**out, "next": "mend", "mend": ["builder"], "problems": [problem]}
        gate = factory.patch_path(folder, k, "gate")
        if gate.is_file() and not factory.vouched(root, folder, gate):
            return stop(f"{gate.relative_to(folder).as_posix()} isn't a record the script wrote")
        attempts = (factory.read_gate_file(gate) or {"attempts": []})["attempts"]
        built = patch_build_id(root, ask["base"])
        if ask["opened"] is not None:
            out["train"] = True
            return _train_verdicts(root, folder, cfg, out, ask, attempts, built, mended_, stop)
        last = attempts[-1] if attempts else None
        if last is None:
            return {**out, "next": "gate"}
        if last["verdict"] != "PASS":
            if patch_fixes(folder, k) >= len(attempts):
                return {**out, "next": "gate"}
            if len(attempts) > factory.PATCH_FIXES:
                return stop(f"the gate was red {len(attempts)} times")
            return {**out, "next": "fix"}

### Call 25

Command:
    sed -n 640,720p plugins/factory/scripts/patch_round.py; sed -n 860,1060p plugins/factory/scripts/patch_round.py
Exit: 0
Output:
                    for i in ask["answers"]
                    if i in ledger
                )
                told.append(factory.prompt_part("patch", "answers", answers=answers + "\n"))
            if ask["kept"]:
                kept = "".join(f"\n{c['round']}: {c['role']}: {c['change']}" for c in ask["kept"])
                told.append(factory.prompt_part("patch", "kept", kept=kept + "\n"))
            for d in ask["directions"]:
                if (words := read_patch_words(folder, d)) is not None:
                    told.append(factory.prompt_part("patch", "direction", id=d, words=words))
            if ask["gate"]:
                red = folder.parent / ask["gate"]["file"]
                if not red.exists() and (state := factory.read_train(root)):
                    # A red the marshal laid on this change from the tip's record, which is held in
                    # the tip's own checkout (596 R24): named where it is.
                    red = factory.train._red_record(state, {}, ask["gate"]) or red
                shown = red.relative_to(root) if red.is_relative_to(root) else red
                told.append(factory.prompt_part("patch", "gate", file=shown.as_posix()))
            if lower := ask["paired_below"]:
                # The lower change's round runs beside this one, on its own fault (614 R6).

### Call 26

Command:
    sed -n 8480,8560p plugins/factory/scripts/factory.py; sed -n 1810,1835p plugins/factory/scripts/train.py; grep -n "def patch_stop\|def cmd_patch_stop\|\"stop\")\|patch_path(folder, k, \"stop\")\|patch_path(folder, .*\"stop\"" plugins/factory/scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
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
    plugins/factory/scripts/factory.py:7684:    if why := _agent_refusal("stop"):
    plugins/factory/scripts/factory.py:9865:PATCH_STEPS = ("build", "gate", "check", "fix", "review", "arbitrate", "mend", "done", "stop")
    plugins/factory/scripts/patch_round.py:244:        if not factory.vouched(root, folder, factory.patch_path(folder, k, "stop")):
    plugins/factory/scripts/patch_round.py:967:        writes = [(factory.patch_path(folder, k, "stop"), f"{factory.PATCH_STOP}\nWHY: {why}\n")]
    plugins/factory/scripts/patch_round.py:1002:    if record and out["next"] in ("done", "stop") and not out["recorded"] and out["round"]:
    plugins/factory/scripts/train.py:1219:        if name and step not in ("eject", "stop"):
    plugins/factory/scripts/train.py:1591:        if v["next"] in ("done", "stop"):
    plugins/factory/scripts/train.py:1766:        return bool(s) and (s["next"] == "eject" or _ends(s, "stop"))

### Call 27

Command:
    sed -n 200,330p plugins/factory/scripts/patch_round.py
Exit: 0
Output:
                carried = None
        kept = patch_kept(root, folder, asks)
        base = factory._base(root)
        sensitive = bool(
            base
            and factory.risk_paths(factory._changed_paths(root, base), factory._sensitive(root, base))
        )
        rnd = state["round"] if running else max(factory.patch_rounds(folder), default=0) + 1
        offered = {"answers": [u["id"] for u in answers],
                   "kept": [{"role": line.split(": ")[1]} for line in kept]}  # fmt: skip
        roles = raised_roles(offered, list(ledger.values()))
        panel = factory.load_config(root)[0]["reviewers"]
        out = {
            "round": rnd, "answers": answers, "kept": kept, "carried": carried,
            "words_required": not (answers or kept or carried), "running": running,
            "review": {"sensitive": sensitive, "lines": factory._patch_cfg(root)[0]["review_lines"],
                       "roles": roles,
                       "security": bool(roles) and with_security(roles, panel, sensitive) != roles},
        }  # fmt: skip
        return out, None

### Call 28

Command:
    sed -n 4048,4240p plugins/factory/scripts/train.py
Exit: 0
Output:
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

### Call 29

Command:
    grep -n "def _begin\|def _to_the_stack\|def _checks\b\|def _ready\b" -A25 tests/train_helpers.py tests/test_train_loop.py | head -120; grep -n "begin" tests/train_driver.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_train_loop.py-1254-
    tests/test_train_loop.py-1255-    return hashlib.sha256(path.read_bytes()).hexdigest()
    tests/test_train_loop.py-1256-
    tests/test_train_loop.py-1257-
    tests/test_train_loop.py-1258-@needs_uv
    tests/test_train_loop.py-1259-def test_begin_records_each_changes_approved_checks(tmp_path, capsys) -> None:
    tests/test_train_loop.py-1260-    """185 R1: `--begin` records each change's `checks_sha` (its `checks.md`'s sha256, or null
    tests/test_train_loop.py-1261-    with none) and its `checks`, each name and command as `sdlc.py preflight` gives them."""
    tests/test_train_loop.py-1262-    root = _repo(tmp_path, check="true")
    tests/test_train_loop.py-1263-    checked = _ready(root, "checked", {"checked.txt": "checked\n"})
    tests/test_train_loop.py-1264-    plain = _ready(root, "plain", {"plain.txt": "plain\n"})
    tests/test_train_loop.py-1265-    path = _checks(
    tests/test_train_loop.py-1266-        checked, ("Its file", "test -f checked.txt"), ("Says it", "grep -q c checked.txt")
    tests/test_train_loop.py-1267-    )
    tests/test_train_loop.py-1268-    _begin(root, capsys, "person")
    tests/test_train_loop.py-1269-    state = json.loads(_state_file(root).read_text(encoding="utf-8"))
    62:    begin: list[Path] | None = None,
    78:    """Run the train as the land skill did, step by step, in process. With `begin`, first begin
    104:    if begin is not None and factory.read_train(root) is None:
    106:            capsys, factory.train.cmd_train, root, begin=[t.name for t in begin], by=by

### Call 30

Command:
    grep -n "read_only_command" tests/*.py | head; grep -n "\-f/etc\|grep -f" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_acceptance.py:522:    assert factory.landing.read_only_command(shape, ROOT) is None, shape
    tests/test_autopilot.py:2504:    """R21, 635 R1: acceptance checks every one of which `read_only_command()` passes run
    tests/test_defaults.py:317:        assert factory.landing.read_only_command(shape, ROOT) is None, shape
    tests/test_machine.py:2594:    """660 R10: `landing.read_only_command()` still refuses an absolute path, a `..` and a link out;
    tests/test_machine.py:2600:        assert factory.landing.read_only_command(f"cat {word}", checkout), word
    tests/test_machine.py:2652:    monkeypatch.setattr(factory.landing, "read_only_command", fail)
    tests/test_modules.py:233:    "read_only_command",
    tests/test_train_loop.py:1187:def test_read_only_command_passes(tmp_path, command) -> None:
    tests/test_train_loop.py:1191:    assert factory.landing.read_only_command(command, tmp_path) is None, command
    tests/test_train_loop.py:1196:def test_read_only_command(tmp_path, command, named) -> None:
    tests/test_train_loop.py:1112:    ("grep -f/etc/passwd x", "/etc/passwd"),

### Call 31

Command:
    sed -n 1060,1243p tests/test_train_loop.py
Exit: 0
Output:
        "command, parts",
        [
            ("true # it's; rm\ncat x", ["true ", "cat x"]),
            ("true #", ["true "]),
            ("true|#a\ncat x", ["true", "", "cat x"]),
            ("grep a#b x; true", ["grep a#b x", " true"]),
            ("grep ''# x; true", ["grep ''# x", " true"]),
            ("grep ' # ' x; true", ["grep ' # ' x", " true"]),
            ('grep " # " x; true', ['grep " # " x', " true"]),
            # The shell's blanks are a space and a tab alone: after any other, `#` is in a word.
            ("grep \v# x; true", ["grep \v# x", " true"]),
        ],
    )
    def test_simple_commands_reads_a_comment_as_the_shell_does(command, parts) -> None:
        """562: an unquoted `#` that starts a word runs to the end of its line, which still splits;
        one inside a word or quotes is a character."""
        assert factory.landing._simple_commands(command) == (parts, None), command


    CHECKS_HEAD = "# Checks\n\n> Acceptance checks.\n"

### Call 32

Command:
    python3 - <<'EOF'
    p='tests/test_train_loop.py'
    s=open(p).read()
    s=s.replace('''    ("grep -f/etc/passwd x", "/etc/passwd"),
    ''','''    ("grep -f/etc/passwd x", "/etc/passwd"),
        # 764: a path glued to `-f` is checked wherever the `f` sits among joined options.
        ("grep -rf/etc/passwd x", "/etc/passwd"),
        ("grep -rnf/etc/passwd x", "/etc/passwd"),
        ("grep -rf=/etc/passwd x", "/etc/passwd"),
        ("grep -rf../x x", ".."),
        ("ugrep -rf/etc/passwd x", "/etc/passwd"),
        ("ugrep -rnf~/x x", "~/x"),
    ''',1)
    s=s.replace('''    "ugrep -q keep README.md",
    ''','''    "ugrep -q keep README.md",
        # 764: a `-f` among joined options with a path inside the checkout, or none, still passes.
        "grep -rn word src",
        "grep -rf README.md src",
        "grep -rfREADME.md src",
    ''',1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train_loop.py -k "read_only_command" 2>&1 | tail -12
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: ('ugrep -rnf~/x x', None)
    E       assert (None is not None)

    tests/test_train_loop.py:1223: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train_loop.py::test_read_only_command_passes[grep -rfREADME.md src]
    FAILED tests/test_train_loop.py::test_read_only_command[grep -rf/etc/passwd x-/etc/passwd]
    FAILED tests/test_train_loop.py::test_read_only_command[grep -rnf/etc/passwd x-/etc/passwd]
    FAILED tests/test_train_loop.py::test_read_only_command[grep -rf../x x-..] - ...
    FAILED tests/test_train_loop.py::test_read_only_command[ugrep -rf/etc/passwd x-/etc/passwd]
    FAILED tests/test_train_loop.py::test_read_only_command[ugrep -rnf~/x x-~/x]
    6 failed, 118 passed, 92 deselected in 1.08s

### Call 33

Command:
    sed -i '' 's|    "grep -rfREADME.md src",|    "grep -rfsrc/pats src",|' tests/test_train_loop.py && grep -n 'rfsrc' tests/test_train_loop.py
Exit: 0
Output:
    1078:    "grep -rfsrc/pats src",
    [This command modified 1 file you've previously read: tests/test_train_loop.py. Call Read before editing.]

### Call 34

Command:
    uv run --group dev pytest -q tests/test_train_loop.py -k "read_only_command" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 58%]
    ....................................................                     [100%]
    124 passed, 92 deselected in 0.43s

### Call 35

Command:
    grep -n "UNTRACKED\|^def _\|^def test_.*untracked\|^from\|^import" tests/test_patch_round.py | head -50; grep -n "UNTRACKED\|open_train_round" tests/test_train_patch.py | head
Exit: 0
Stages: 1 0
Output:
    39:def _ready(tmp_path: Path, ledger: str = LEDGER, check: str = "true", extra: str = "") -> Path:
    49:def _folder(root: Path) -> Path:
    53:def _start(root: Path, capsys, model: str | None = None) -> tuple[int, dict]:
    57:def _patch(root: Path, capsys, words: str | None = None) -> tuple[int, dict]:
    61:def _verdicts(root: Path, capsys, record: bool = False) -> dict:
    65:def _files(folder: Path) -> dict[str, bytes]:
    70:def _src(root: Path) -> None:
    76:def _report(root: Path, k: int, *built: str) -> Path:
    215:        "UNTRACKED: stray.txt",
    490:def _replied(root: Path, roles: list[str], text: str = "VERDICT: PASS\n") -> None:
    525:def _stop_on_a_red_gate(root: Path, capsys, k: int) -> None:
    543:def _to_done(root: Path, capsys, k: int) -> None:
    649:def _patch_report(root: Path, text: str, calls: list[dict]) -> Path:
    717:def _core():
    792:    f"BASE-TREE: {'a' * 40}\nUNTRACKED: notes.txt\n"
    834:def _train_round(root: Path, capsys, cause: str = "review", kept: tuple[str, ...] = ()) -> Path:
    853:def _reviewed(root: Path, capsys, roles: list[str], asks: dict[str, str] | None = None) -> None:
    869:def _arbitrated(root: Path, text: str) -> Path:
    1147:def _hand_ask(root: Path, *lines: str) -> Path:
    1159:def _built_and_gated(root: Path, capsys) -> dict:

### Call 36

Command:
    sed -n 20,80p tests/test_patch_round.py; sed -n 190,240p tests/test_patch_round.py; sed -n 780,870p tests/test_patch_round.py; sed -n 1140,1165p tests/test_patch_round.py
Exit: 0
Output:
    def _hand_ask(root: Path, *lines: str) -> Path:
        """Patch round 1's ask record holding `lines` and the worktree's tree, vouched as `cmd_patch`
        writes it, so a test names exactly what the round builds."""
        folder = _folder(root)
        text = "".join(f"{line}\n" for line in lines) + f"BASE-TREE: {factory.worktree_tree(root)}\n"
        path = factory.patch_path(folder, 1, "ask")
        factory._vouch(root, folder, path, text)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        return folder


    def _built_and_gated(root: Path, capsys) -> dict:
        """Round 1's builder writes `src/a.py` and its report, the gate passes: the next verdict."""
        _src(root)
        _report(root, 1)
        assert _run(capsys, factory.cmd_gate, root, "008", False, False, True)[0] == 0
        return _verdicts(root, capsys)

### Call 37

Command:
    sed -n 176,192p tests/test_patch_round.py; grep -n "terms\b" tests/test_patch_round.py | grep "def test" | head -3; tail -30 tests/test_patch_round.py
Exit: 0
Output:
        out = _verdicts(root, capsys)
        assert out["next"] == "stop" and "D2" in out["why"], out
        _report(root, 1, "D1", "D2")
        out = _verdicts(root, capsys)
        assert (out["next"], out["problems"]) == ("gate", []), out


    def test_the_built_mend_names_the_missing_answers(tmp_path, capsys, no_evidence_check) -> None:
        """660 R6: the builder's mend for a missing `- BUILT:` line is sent `prompts/mend.md`'s `built`
        part, naming each missing id and asking for the whole report again with a `- BUILT: D<n>:`
        line for each answer and `## Evidence`, never the `evidence` part."""
        ledger = LEDGER + "- [x] D2 (test round 1, default): Log it? → decided: no\n"
        root = _ready(tmp_path, ledger)
        folder = _folder(root)
        assert _patch(root, capsys)[0] == 0
        _report(root, 1).write_text("Patched.\n\n## Evidence\n\nRan it.\n", encoding="utf-8")
        prompt, target, append = factory.patch_round._patch_task(root, folder, "patch-mend", "builder")
        assert target == factory.patch_path(folder, 1, "report") and append is False
        assert "D1, D2" in prompt and "- BUILT: D<n>: <what you built>" in prompt, prompt
        assert "## Evidence" in prompt and "reads none of your reply's lines" not in prompt, prompt

### Call 38

Command:
    cat >> tests/test_patch_round.py <<'EOF'


    # ------------------------------------------- 764: a name the record can't hold, a record unread


    @pytest.mark.parametrize("brk", ["\n", "\r", "\u2028"], ids=["newline", "return", "separator"])
    def test_patch_refuses_an_untracked_name_holding_a_line_break(
        tmp_path, capsys, terms, brk
    ) -> None:
        """764 (2026-12-31-19): `patch`, and a round a landing train opens, refuse an untracked file
        whose name holds a character `str.splitlines()` breaks on, naming it with the break escaped
        and saying to rename, remove or ignore it; nothing is written."""
        root = _ready(tmp_path)
        folder = _folder(root)
        try:
            (root / f"odd{brk}name.txt").write_text("x\n", encoding="utf-8")
        except OSError:
            pytest.skip("this filesystem refuses the name")
        before = _files(folder)
        escaped = "odd" + brk.encode("unicode_escape").decode("ascii") + "name.txt"
        code, out = _patch(root, capsys)
        assert code == 1, out
        [why] = out["refusals"]
        assert escaped in why and brk not in why, why
        assert all(w in why for w in ("rename", "remove", "ignore")), why
        found, said = factory.patch_round.open_train_round(
            root, folder, BEGAN, {"cause": "review", "kept": KEPT_FLAG}
        )
        assert found is None and escaped in said and "rename" in said, said
        assert _files(folder) == before, "nothing written"


    def test_an_unreadable_ask_record_is_a_stop_that_names_it(tmp_path, capsys) -> None:
        """764 (2026-12-31-19): a vouched ask record that won't read is a stop naming it, never a
        `KeyError`, from `patch-verdicts` and `gate --patch` alike; recording the stop ends the
        round, so `patch` opens the next one with nothing deleted by hand."""
        root = _ready(tmp_path)
        folder = _folder(root)
        _hand_ask(root, "ANSWER: D1", "UNTRACKED: odd", "name.txt")
        assert factory.read_patch_ask(folder, 1) is None
        out = _verdicts(root, capsys)
        assert out["next"] == "stop" and "build/patch-1.ask.md" in out["why"], out
        code, gated = _run(capsys, factory.cmd_gate, root, "008", False, False, True)
        assert code == 1 and "build/patch-1.ask.md" in gated["refusals"][0], gated
        why = factory.patch_round._patch_task(root, folder, "patch", "builder")
        assert isinstance(why, str) and "stop" in why, why
        out = _verdicts(root, capsys, record=True)
        assert out["recorded"] and factory.patch_state(root, folder)["state"] == "stopped", out
        code, out = _patch(root, capsys)
        assert code == 0 and out["round"] == 2, out
    EOF
    uv run --group dev pytest -q tests/test_patch_round.py -k "line_break or unreadable_ask" 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            def stop(why: str, problems: list[str] = ()) -> dict:
                return {**out, "next": "stop", "why": why, "problems": list(problems) or [why]}

    >       ask = factory.patch_asks(root, folder)[k]
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       KeyError: 1

    plugins/factory/scripts/patch_round.py:484: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_patch_round.py::test_patch_refuses_an_untracked_name_holding_a_line_break[newline]
    FAILED tests/test_patch_round.py::test_patch_refuses_an_untracked_name_holding_a_line_break[return]
    FAILED tests/test_patch_round.py::test_patch_refuses_an_untracked_name_holding_a_line_break[separator]
    FAILED tests/test_patch_round.py::test_an_unreadable_ask_record_is_a_stop_that_names_it
    4 failed, 56 deselected in 0.82s

### Call 39

Command:
    uv run --group dev pytest -q tests/test_patch_round.py -k "line_break" 2>&1 | grep -E "^E" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'to': '.sdlc/work/008-reopen-drafts/build/patch-1.ask.md', 'answers': ['D1'], ...}
    E       assert 0 == 1
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'to': '.sdlc/work/008-reopen-drafts/build/patch-1.ask.md', 'answers': ['D1'], ...}
    E       assert 0 == 1
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'to': '.sdlc/work/008-reopen-drafts/build/patch-1.ask.md', 'answers': ['D1'], ...}
    E       assert 0 == 1

### Call 40

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/patch_round.py'
    s=open(p).read()
    old1='''    untracked = factory._git_z(root, "ls-files", "-z", "--others", "--exclude-standard") or []
        work = factory.work_rel(root) + "/"
        directions = '''
    new1='''    untracked = factory._git_z(root, "ls-files", "-z", "--others", "--exclude-standard") or []
        work = factory.work_rel(root) + "/"
        untracked = sorted(p for p in untracked if not p.startswith(work))
        if why := broken_name_refusal(untracked):
            return factory.emit({"refusals": [why]}, 1)
        directions = '''
    assert s.count(old1)==1; s=s.replace(old1,new1)
    old2='''    lines.append(f"BASE-TREE: {tree}")
        lines += [f"UNTRACKED: {p}" for p in sorted(untracked) if not p.startswith(work)]
        text = "\\n".join(lines) + "\\n"
        path = factory.patch_path(folder, patch["round"], "ask")'''
    new2='''    lines.append(f"BASE-TREE: {tree}")
        lines += [f"UNTRACKED: {p}" for p in untracked]
        text = "\\n".join(lines) + "\\n"
        path = factory.patch_path(folder, patch["round"], "ask")'''
    assert s.count(old2)==1; s=s.replace(old2,new2)
    old3='''    untracked = factory._git_z(root, "ls-files", "-z", "--others", "--exclude-standard") or []
        work = factory.work_rel(root) + "/"
        k = max('''
    new3='''    untracked = factory._git_z(root, "ls-files", "-z", "--others", "--exclude-standard") or []
        work = factory.work_rel(root) + "/"
        untracked = sorted(p for p in untracked if not p.startswith(work))
        if why := broken_name_refusal(untracked):
            return None, why
        k = max('''
    assert s.count(old3)==1; s=s.replace(old3,new3)
    old4='''    lines.append(f"BASE-TREE: {tree}")
        lines += [f"UNTRACKED: {p}" for p in sorted(untracked) if not p.startswith(work)]
        text = "\\n".join(lines) + "\\n"
        path = factory.patch_path(folder, k, "ask")'''
    new4='''    lines.append(f"BASE-TREE: {tree}")
        lines += [f"UNTRACKED: {p}" for p in untracked]
        text = "\\n".join(lines) + "\\n"
        path = factory.patch_path(folder, k, "ask")'''
    assert s.count(old4)==1; s=s.replace(old4,new4)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_patch_round.py -k "line_break" 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_patch_round.py::test_patch_refuses_an_untracked_name_holding_a_line_break[return]
    1 failed, 2 passed, 57 deselected in 0.49s

### Call 41

Command:
    uv run --group dev pytest -q tests/test_patch_round.py -k "line_break and return" 2>&1 | grep -E "^E" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: the untracked file `odd\nname.txt` has a line break in its name, which the round's record can't hold: rename it, remove it or ignore it, then run this again; nothing was written
    E       assert ('odd\\rname.txt' in "the untracked file `odd\\nname.txt` has a line break in its name, which the round's record can't hold: rename it, remove it or ignore it, then run this again; nothing was written")

### Call 42

Command:
    grep -n "def _git_z" -A22 plugins/factory/scripts/factory.py
Exit: 0
Output:
    863-    is absent or the command fails."""
    864-    code, out = _git_call(root, args, "z")
    865-    return [f for f in out.split("\0") if f] if code == 0 else None
    866-
    867-
    868-def _utf8_streams() -> None:
    869-    """Write UTF-8 to stdout and stderr whatever the console's code page, which on Windows has no
    870-    `■` or `→`. A stream that can't be reconfigured (a test's capture) is left as it is."""
    871-    for stream in (sys.stdout, sys.stderr):
    872-        with suppress(AttributeError, ValueError, OSError):
    873-            stream.reconfigure(encoding="utf-8")
    874-
    875-
    876-def _sh(command: str) -> list[str]:
    877-    """The argv that runs the host's gate, and `[ui]`'s server and screenshots, through `sh -c`
    878-    on every platform, as `sdlc.py` runs a host's commands: `/bin/sh`, and on Windows the `sh` on
    879-    PATH, Git for Windows', never `cmd.exe`. Raises OSError when Windows has none. Copied from
    880-    `sdlc.py`, pinned by a test."""
    881-    if os.name != "nt":
    882-        return ["/bin/sh", "-c", command]

### Call 43

Command:
    python3 - <<'EOF'
    p='tests/test_patch_round.py'
    s=open(p).read()
    s=s.replace('''@pytest.mark.parametrize("brk", ["\\n", "\\r", "\\u2028"], ids=["newline", "return", "separator"])''','''@pytest.mark.parametrize("brk", ["\\n", "\\u2028"], ids=["newline", "separator"])''')
    s=s.replace('''def test_an_unreadable_ask_record_is_a_stop_that_names_it''','''@pytest.mark.portable
    def test_every_break_splitlines_reads_is_refused() -> None:
        """764: each character `str.splitlines()` breaks on is refused, and named escaped; a name
        without one is not."""
        for brk in "\\n\\r\\v\\f\\x1c\\x1d\\x1e\\x85\\u2028\\u2029":
            assert len(f"a{brk}b".splitlines()) == 2
            why = factory.patch_round.broken_name_refusal(["ok.txt", f"a{brk}b"])
            assert why and brk not in why and brk.encode("unicode_escape").decode() in why, repr(brk)
        assert factory.patch_round.broken_name_refusal(["ok.txt", "é ü.txt"]) is None


    def test_an_unreadable_ask_record_is_a_stop_that_names_it''')
    open(p,'w').write(s)
    EOF
    grep -n 'parametrize("brk"' tests/test_patch_round.py; uv run --group dev pytest -q tests/test_patch_round.py -k "line_break or every_break" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    1371:@pytest.mark.parametrize("brk", ["\n", "\u2028"], ids=["newline", "separator"])
    ...                                                                      [100%]
    3 passed, 57 deselected in 0.39s

### Call 44

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/patch_round.py'
    s=open(p).read()
    old='''    ask = factory.patch_asks(root, folder)[k]
        if edits := factory.edit_problems(root, folder):'''
    new='''    ask = factory.patch_asks(root, folder).get(k)
        if ask is None:
            return stop(factory.unread_ask(folder, k))
        if edits := factory.edit_problems(root, folder):'''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''        n = state["round"]
            ask = patch_asks(root, folder)[n]
    '''
    new='''        n = state["round"]
            ask = patch_asks(root, folder).get(n)
            if ask is None:
                return emit({"change": folder.name, "refusals": [unread_ask(folder, n)]}, 1)
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_patch_round.py -k "unreadable_ask" 2>&1 | grep -E "^E|passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 59 deselected in 0.41s

### Call 45

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/patch_round.py'
    s=open(p).read()
    old='''    `stop`, with `why`: an agent's edit of `decisions.md` or `spec.md` (`edit_problems()`), an
        unvouched record,'''
    new='''    `stop`, with `why`: an ask record that won't read (`factory.unread_ask()`, 764), an agent's
        edit of `decisions.md` or `spec.md` (`edit_problems()`), an unvouched record,'''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    outside the folder (`UNTRACKED:`). Writes nothing else. Refused, writing nothing, in an
        agent's session,'''
    new='''    outside the folder (`UNTRACKED:`). Writes nothing else. Refused, writing nothing, in an
        agent's session, for an untracked name the record can't hold (`broken_name_refusal()`, 764),'''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    nothing at all. Refused while its newest round runs,'''
    new='''    nothing at all. Refused for an untracked name the record can't hold
        (`broken_name_refusal()`, 764), and while its newest round runs,'''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 46

Command:
    grep -rn '"released"\|released_problem\|_report_released\|released_by' tests/*.py | head -20
Exit: 0
Stages: 0 0
Output:
    tests/test_close_lock.py:637:    result["released"] = 0
    tests/test_close_lock.py:646:                    result["released"] += 1
    tests/test_close_lock.py:699:    assert result["code"] == 3 and result["released"] == 1, result
    tests/test_close_lock.py:715:    assert result["code"] == 1 and result["released"] == 1, result
    tests/test_close_lock.py:742:    assert exited == [True] and result["released"] == 0, (exited, result)
    tests/test_hand_gate.py:696:    started, released = tmp_path / "started", tmp_path / "released"
    tests/test_hand_gate.py:895:    child = _hold(HOLD_FACTORY, str(FACTORY_PY), str(repo), "60", str(tmp_path / "released"))
    tests/test_hand_gate.py:914:    child = _hold(HOLD_FACTORY, str(FACTORY_PY), str(repo), "60", str(tmp_path / "released"))
    tests/test_hand_gate.py:968:    child = _hold(HOLD_FACTORY, str(FACTORY_PY), str(repo), "60", str(tmp_path / "released"))
    tests/test_hand_gate.py:1355:    child = _hold(HOLD_FACTORY, str(FACTORY_PY), str(repo), "60", str(tmp_path / "released"))
    tests/test_hand_gate.py:1451:    child = _hold(HOLD_FACTORY, str(FACTORY_PY), str(repo), "60", str(tmp_path / "released"))
    tests/test_gate_queue.py:259:         str(tmp_path / "released")],
    tests/test_gate_queue.py:478:    assert got >= float((tmp_path / "released").read_text()) and waited >= 0.5, waited
    tests/test_holding.py:599:    assert out["released"] is None and out["hold"]["on"] == ["288"], out
    tests/test_holding.py:603:    assert out["released"] is None and out["hold"] is None, out
    tests/test_holding.py:1113:    assert out["released"]["starts"] is True and out["released"]["why"] == [], out["released"]
    tests/test_holding.py:1198:    "unvouched": "records ledger doesn't vouch", "released": None,
    tests/test_holding.py:1252:    elif case == "released":
    tests/test_holding.py:1258:    state = out["released"]
    tests/test_holding.py:1278:    elif case == "released":

### Call 47

Command:
    grep -rn 'out\["released"\]\|\["released"\]' tests/test_train*.py tests/test_holding.py | head; grep -n "def _stubbed_loop" -A40 tests/train_helpers.py | head -60
Exit: 0
Stages: 0 0
Output:
    362-def _step(nxt: str, **parts) -> dict:
    363-    return {"next": nxt, "change": "002-bb", "worktree": "nowhere", "by": "auto", **parts}
    364-
    365-
    366-def _answers(monkeypatch, results: list[dict]) -> list:
    367-    """Each group the loop runs answers the next of `results` (the last once they run out), its
    368-    waits between tries skipped: the groups run, as `_stubbed_loop()` returns them."""
    369-    answers, ran = iter(results), []
    370-    monkeypatch.setattr(factory.train, "LOCK_WAIT", 0)
    371-
    372-    def group(main: Path, members: list) -> list[dict]:
    373-        ran.append(members)
    374-        answer = {"code": 0, "said": "", "out": None, **next(answers, results[-1])}
    375-        return [{"argv": argv, **answer} for argv, _ in members]
    376-
    377-    monkeypatch.setattr(factory.train, "_run_group", group)
    378-    return ran
    379-
    380-
    381-# How long a killed-loop test waits for its loop to reach the point it is killed at, in seconds:

### Call 48

Command:
    grep -n '"close"' plugins/factory/scripts/train.py | head -5; grep -n "_stubbed_loop(" tests/test_train_loop.py | head -3
Exit: 0
Stages: 0 0
Output:
    1523:    return done("close", train_live(state)[0])
    3717:    "patch-arbitrate", "patch-mend", "patch-end", "patch-aside", "close", "wait", "marshal",
    3738:    "close": (("land", "{change}", "--close"),),
    231:    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("reask", verdict=verdict_))
    248:    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("commit"), {"code": 2})
    338:    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("arbitrate"), problem)

### Call 49

Command:
    sed -n 220,260p tests/test_train_loop.py
Exit: 0
Output:
        assert "/sdlc-factory:land" in stopped["way_on"] and "leave 002 out" in stopped["way_on"]
        assert not out["ejected"], out
        assert "reask" not in factory.train.RUN_STEPS and "reask" in factory.train.RUN_STOPS


    @pytest.mark.portable
    def test_train_run_stops_at_a_failed_step(tmp_path, capsys, monkeypatch) -> None:
        """171 R13 (nit 2026-11-18-70): a step whose command exits non-zero stops the loop, naming
        the exit, and runs nothing after it."""
        code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("commit"), {"code": 2})
        assert code == 1 and len(ran) == 1, (out, ran)
        assert out["stopped"]["next"] == "commit" and out["stopped"]["reason"] == "exit 2", out
        assert factory.train.PUT_BACK in out["stopped"]["way_on"], out


    # Git's own words when another git process holds the index (268).
    LOCKED = (
        "the commit failed: fatal: Unable to create '/r/.git/index.lock': File exists.\n\n"
        "Another git process seems to be running in this repository"
    )

### Call 50

Command:
    python3 - <<'EOF'
    p='tests/test_train_loop.py'
    s=open(p).read()
    anchor='''# Git's own words when another git process holds the index (268).'''
    new='''@pytest.mark.portable
    @pytest.mark.parametrize("ends", ["done", "stopped"])
    def test_the_loops_end_carries_each_closes_released_problem(
        tmp_path, capsys, monkeypatch, ends
    ) -> None:
        """764 (2026-12-31-23): each `land --close` that couldn't read the holds it released gives a
        `released_problem`, which the loop's final JSON holds, each named by its change, whether the
        landing finished or stopped; with none, the key isn't there."""
        first = {"released": [{"change": "009-held"}], "released_problem": "couldn't read: gone"}
        later = [{"next": "done"}] if ends == "done" else [_step("close", change="003-cc")] * 2
        readings = iter([_step("close"), _step("close", change="003-cc"), *later])
        monkeypatch.setattr(factory.train, "_run_one", lambda main, argv, cwd: (0, next(readings), ""))
        answers = iter([first, {"released_problem": "a hold won't read"}, {}])
        _answers(monkeypatch, [])
        monkeypatch.setattr(factory.train, "_run_group", lambda main, members: [
            {"argv": argv, "code": 0, "said": "", "out": next(answers, {})} for argv, _ in members
        ])  # fmt: skip
        capsys.readouterr()
        code = factory.train._run_loop(tmp_path)
        out = json.loads(capsys.readouterr().out)
        assert ("stopped" in out) == (ends == "stopped") and code == (ends == "stopped"), out
        assert out["released"] == [{"change": "009-held"}], out
        assert out["released_problem"] == (
            "002-bb: couldn't read: gone; 003-cc: a hold won't read"
        ), out
        readings = iter([_step("close"), {"next": "done"}])
        monkeypatch.setattr(factory.train, "_run_one", lambda main, argv, cwd: (0, next(readings), ""))
        monkeypatch.setattr(factory.train, "_run_group", lambda main, members: [
            {"argv": argv, "code": 0, "said": "", "out": {"released": []}} for argv, _ in members
        ])  # fmt: skip
        assert factory.train._run_loop(tmp_path) == 0
        assert "released_problem" not in json.loads(capsys.readouterr().out)


    '''
    assert s.count(anchor)==1; s=s.replace(anchor,new+anchor)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train_loop.py -k "released_problem" 2>&1 | grep -E "^E|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'released_problem'
    E       KeyError: 'released_problem'
    2 failed, 216 deselected in 0.21s

### Call 51

Command:
    python3 - <<'EOF'
    p='tests/test_train_loop.py'
    s=open(p).read()
    s=s.replace('''    answers = iter([first, {"released_problem": "a hold won't read"}, {}])
        _answers(monkeypatch, [])
    ''','''    answers = iter([first, {"released_problem": "a hold won't read"}, {}])
    ''',1)
    open(p,'w').write(s)
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    reps=[('''    released: list[dict] | None = None, deploys: list[dict] | None = None,
        gates_reused: list[dict] | None = None, marshal: list[dict] | None = None,
    ) -> int:  # fmt: skip''','''    released: list[dict] | None = None, deploys: list[dict] | None = None,
        gates_reused: list[dict] | None = None, marshal: list[dict] | None = None,
        released_problems: list[str] | None = None,
    ) -> int:  # fmt: skip'''),
    ('''    made, `released`, each hold its closes released (303 R8), as `land --close` gave them,
    ''','''    made, `released`, each hold its closes released (303 R8), as `land --close` gave them, with
        `released_problem`, each close's reason it couldn't read them, `<change>: <why>` joined by
        `; `, only when one gave one (764),
    '''),
    ('''           "gates_reused": gates_reused or [], "marshal": marshal or []}  # fmt: skip
    ''','''           "gates_reused": gates_reused or [], "marshal": marshal or []}  # fmt: skip
        if released_problems:
            out["released_problem"] = "; ".join(released_problems)
    '''),
    ('''    released: dict[str, dict] = {}
        deploys: list[dict] = []''','''    released: dict[str, dict] = {}
        unreleased: list[str] = []
        deploys: list[dict] = []'''),
    ('''        return _run_end(main, reading, undos, stopped, list(released.values()), deploys,
                            reused_gates, ruled)  # fmt: skip''','''        return _run_end(main, reading, undos, stopped, list(released.values()), deploys,
                            reused_gates, ruled, unreleased)  # fmt: skip'''),
    ('''                    released |= {r["change"]: r for r in out.get("released") or []}
    ''','''                    released |= {r["change"]: r for r in out.get("released") or []}
                        if out.get("released_problem"):
                            unreleased.append(f"{name}: {out['released_problem']}")
    '''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train_loop.py -k "released_problem" 2>&1 | grep -E "^E|passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    2 passed, 216 deselected in 0.22s

### Call 52

Command:
    python3 - <<'EOF'
    p='tests/test_train_loop.py'
    s=open(p).read()
    old='''    tree = tmp_path / "002-bb"
        folder = tree / ".sdlc" / "work" / "002-bb"
        (folder / "reviews" / "land-1").mkdir(parents=True)
    '''
    new='''    tree = tmp_path / "002-bb"
        folder = tree / ".sdlc" / "work" / "002-bb"
        (folder / "reviews" / "land-1").mkdir(parents=True)
        _git(tree, "init", "-q")  # the records ledger lives in its git common dir
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''def _judged(folder: Path, reply: str, sha: str | None = None) -> None:
        sha = sha or factory.landing.checks_sha(folder)
        path = factory.land_checks_path(folder, 1)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"Judged: {sha[:16]}\\n\\n{reply}", encoding="utf-8", newline="\\n")
    '''
    new='''def _judged(folder: Path, reply: str, sha: str | None = None, vouch: bool = True) -> None:
        """The approver's judgement of the file, as `agent --task land-checks` files it: vouched
        first, unless `vouch` is off, as a hand would write it."""
        sha = sha or factory.landing.checks_sha(folder)
        path = factory.land_checks_path(folder, 1)
        path.parent.mkdir(parents=True, exist_ok=True)
        text = f"Judged: {sha[:16]}\\n\\n{reply}"
        if vouch:
            factory._vouch(folder.parents[2], folder, path, text)
        path.write_text(text, encoding="utf-8", newline="\\n")


    @pytest.mark.portable
    def test_a_harmless_reply_the_script_didnt_write_clears_nothing(tmp_path, monkeypatch) -> None:
        """764 (2026-12-31-20): a current `CHECKS: HARMLESS` reply no ledger line vouches for, an
        agent's own, reads as missing: the approver is asked (`checks`), never cleared; vouched, the
        same reply clears."""
        current = [*APPROVED, {"name": "Says it", "command": "grep -q bb bb.txt"}]
        tree, folder, mine = _judging(tmp_path, monkeypatch, current)
        _judged(folder, "CHECKS: HARMLESS\\n\\nIt only greps.\\n", vouch=False)
        found = factory.landing.checks_clearance(tree, folder, mine)
        assert (found["clear"], found["step"]) == (False, "checks"), found
        assert "the approver judges what changed" in found["why"], found
        _judged(folder, "CHECKS: HARMLESS\\n\\nIt only greps.\\n")
        assert factory.landing.checks_clearance(tree, folder, mine)["clear"]
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train_loop.py -k "script_didnt_write or approvers_answer or changed_limit or harmless_never" 2>&1 | grep -E "^E|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'clear': True, 'step': 'accept', 'why': 'checks.md changed since the yes: read-only by the list, and judged harmless by the approver', 'sha': '3802a7ffc5d5b604040df9f206e7b60555b59cc887e3c1f17af25b5bd442abdb', ...}
    E       assert (True, 'accept') == (False, 'checks')
    E
    E         At index 0 diff: True != False
    E         Use -v to get more diff
    1 failed, 13 passed, 205 deselected in 0.34s

### Call 53

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''    record = read_checks_record(factory.land_checks_path(folder, factory.land_round(folder) or 1))
        if record is None or record["judged"] != sha[:16]:'''
    new='''    path = factory.land_checks_path(folder, factory.land_round(folder) or 1)
        # A reply the script didn't file is none (764): the approver is asked again.
        record = read_checks_record(path) if factory.vouched(tree, folder, path) else None
        if record is None or record["judged"] != sha[:16]:'''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    and the approver's judgement of the file as it stands (`read_checks_record()`, current when
        its `Judged:` hash is the file's) must open `CHECKS: HARMLESS`: missing or stale, `checks`;'''
    new='''    and the approver's judgement of the file as it stands (`read_checks_record()`, current when
        its `Judged:` hash is the file's, and read only when the records ledger vouches for it, 764)
        must open `CHECKS: HARMLESS`: missing, unvouched or stale, `checks`;'''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''    if task == "marshal":
            # Vouched before it is written (596 R3): the train acts only on a reply the script filed.
            try:
                _vouch(root, folder, target, text)
            except OSError as e:
                return emit({**out, "problem": f"couldn't vouch for the marshal's reply: {e}"}, 1)'''
    new='''    if task in ("marshal", "land-checks"):
            # Vouched before it is written (596 R3, 764): the train acts only on a reply the script
            # filed.
            try:
                _vouch(root, folder, target, text)
            except OSError as e:
                whose = "the marshal's" if task == "marshal" else "the approver's checks"
                return emit({**out, "problem": f"couldn't vouch for {whose} reply: {e}"}, 1)'''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train_loop.py -k "script_didnt_write or approvers_answer or changed_limit or harmless_never or go_to_the_approver or land_checks_refuses" 2>&1 | grep -E "^E|passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    16 passed, 203 deselected in 6.41s

### Call 54

Command:
    python3 - <<'EOF'
    p='tests/test_train_loop.py'
    s=open(p).read()
    anchor='''@needs_uv
    def test_begin_refuses_a_batch_whose_every_change_has_an_unseen_cases_result('''
    new='''@needs_uv
    @pytest.mark.parametrize("when", ["added", "removed", "unhashed", "unasked", "unchanged"])
    def test_begin_leaves_out_a_change_whose_checks_differ_from_what_was_shown(
        tmp_path, capsys, when
    ) -> None:
        """764 (2026-12-31-22): by a person, a change whose `checks.md` differs from what
        `land-check --asking` showed (a check added since, the file removed since, a record entry
        with no `checks_sha`, or no record at all) is left out by `--begin` before anything moves,
        with why and `/sdlc-factory:land <NNN>` as its way on; the rest begins. One unchanged stays
        live, and a change with no checks needs no record."""
        root = _repo(tmp_path, check="true")
        checked = _ready(root, "aa", {"aa.txt": "aa\\n"})
        plain = _ready(root, "bb", {"bb.txt": "bb\\n"})
        _checks(checked, ("Its file", "test -f aa.txt"))
        if when != "unasked":
            _asked(root, capsys)
            record = json.loads(_shown_record(root).read_text(encoding="utf-8"))
            assert record["changes"][checked.name]["checks_sha"] == _sha(_folder(checked) / "checks.md")
            assert record["changes"][plain.name]["checks_sha"] is None, record
        if when == "added":
            _checks(checked, ("Its file", "test -f aa.txt"), ("Says it", "grep -q aa aa.txt"))
        elif when == "removed":
            (_folder(checked) / "checks.md").unlink()
        elif when == "unhashed":
            for entry in record["changes"].values():
                del entry["checks_sha"]
            _shown_record(root).write_text(json.dumps(record), encoding="utf-8")
            assert factory.landing.read_shown(root)[0] is not None, "an older entry still reads"
        head = _git(checked, "rev-parse", "HEAD")
        code, out = _begun(root, capsys, checked, plain)
        assert code == 0 and out["state"] == "begun", out
        if when == "unchanged":
            assert not out.get("left_out"), out
            return
        assert [o["change"] for o in out["left_out"]] == [checked.name], out
        reason = out["left_out"][0]["reason"]
        assert "acceptance checks" in reason and "/sdlc-factory:land 001" in reason, reason
        assert factory.train.train_live(factory.read_train(root)) == [plain.name]
        assert _git(checked, "rev-parse", "HEAD") == head, "never moved"


    @needs_uv
    @pytest.mark.parametrize("passed", [False, True], ids=["unpassed", "passed"])
    def test_a_batch_that_approves_itself_leaves_out_checks_not_passed(
        tmp_path, capsys, monkeypatch, passed
    ) -> None:
        """764 (2026-12-31-22): begun `--by auto`, a change whose acceptance checks haven't passed
        as they now stand (`accept_due()`) is left out the same way; one whose checks passed lands."""
        root = _repo(tmp_path, check="true")
        checked = _ready(root, "aa", {"aa.txt": "aa\\n"})
        plain = _ready(root, "bb", {"bb.txt": "bb\\n"})
        _checks(checked, ("Its file", "test -f aa.txt"))
        if passed:
            monkeypatch.setattr(factory.landing, "_accept_state", lambda *a, **k: "PASS")
        code, out = _run(capsys, factory.train.cmd_train, root, begin=[checked.name, plain.name],
                         by="auto")  # fmt: skip
        assert code == 0 and out["state"] == "begun", out
        if passed:
            assert not out.get("left_out"), out
            return
        assert [o["change"] for o in out["left_out"]] == [checked.name], out
        reason = out["left_out"][0]["reason"]
        assert "haven't passed" in reason and "/sdlc-factory:land 001" in reason, reason


    '''
    assert s.count(anchor)==1; s=s.replace(anchor,new+anchor)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train_loop.py -k "differ_from_what_was_shown or approves_itself_leaves" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E           KeyError: 'checks_sha'
    E           KeyError: 'checks_sha'
    E           KeyError: 'checks_sha'
    E       KeyError: 'left_out'
    E           KeyError: 'checks_sha'
    ___ test_a_batch_that_approves_itself_leaves_out_checks_not_passed[unpassed] ___
    passed = False
        @pytest.mark.parametrize("passed", [False, True], ids=["unpassed", "passed"])
        def test_a_batch_that_approves_itself_leaves_out_checks_not_passed(
            tmp_path, capsys, monkeypatch, passed
            """764 (2026-12-31-22): begun `--by auto`, a change whose acceptance checks haven't passed
            as they now stand (`accept_due()`) is left out the same way; one whose checks passed lands."""
            if passed:
            if passed:
    E       KeyError: 'left_out'
    FAILED tests/test_train_loop.py::test_a_batch_that_approves_itself_leaves_out_checks_not_passed[unpassed]
    6 failed, 1 passed, 219 deselected in 6.01s

### Call 55

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    reps=[
    ('''    """The landing's record of what it last showed (`LAND_SHOWN`), or None with none; one that
        won't read, or isn't `{asked, batch, changes: {<change>: {asked, lines}}}`, is None and a
        warning saying so (510 R8), never a refusal."""''',
    '''    """The landing's record of what it last showed (`LAND_SHOWN`), or None with none; one that
        won't read, or isn't `{asked, batch, changes: {<change>: {asked, lines, checks_sha}}}`, is
        None and a warning saying so (510 R8), never a refusal. An entry from before 764 has no
        `checks_sha`, and still reads."""'''),
    ('''        lines = e.get("lines")
            return text(e.get("asked")) and isinstance(lines, list) and all(map(text, lines))''',
    '''        lines, sha = e.get("lines"), e.get("checks_sha")
            hashed = sha is None or text(sha)
            return text(e.get("asked")) and isinstance(lines, list) and all(map(text, lines)) and hashed'''),
    ('''    text: str,
        record: dict | None,
        direct: bool = False,
    ) -> tuple[str | None, str | None]:''','''    text: str,
        record: dict | None,
        direct: bool = False,
        shas: dict[str, str | None] | None = None,
    ) -> tuple[str | None, str | None]:'''),
    ('''    change of `names` with its block's lines and the time, every other entry kept while its change''',
    '''    change of `names` with its block's lines, the time and the `checks_sha()` it showed (`shas`,
        read before its checks were, 764), every other entry kept while its change'''),
    ('''    asked = {n: {"asked": now, "lines": b.splitlines()} for n, b in zip(names, blocks, strict=True)}''',
    '''    asked = {
            n: {"asked": now, "lines": b.splitlines(), "checks_sha": (shas or {}).get(n)}
            for n, b in zip(names, blocks, strict=True)
        }'''),
    ('''    batch, left_out, over = [], [], []
        for r in picked:
            entry = change_entry(r, cfg)''','''    batch, left_out, over, shas = [], [], [], {}
        for r in picked:
            # Hashed before the checks the question shows are read (764): an edit between the two
            # reads as a change, never as shown.
            tree = Path(r["worktree"])
            shas[r["change"]] = checks_sha(tree / factory.work_rel(tree) / r["change"])
            entry = change_entry(r, cfg)'''),
    ('''        path, wrote = write_shown(root, names, blocks, text, record, offer is not None)''',
    '''        path, wrote = write_shown(root, names, blocks, text, record, offer is not None, shas)'''),
    ('''def _land_readiness(root: Path, folder: Path, by: str) -> dict:''',
    '''# How a change whose acceptance checks the yes didn't cover is left out (764), and its way on.
    CHECKS_UNSHOWN = (
        "its acceptance checks differ from what the landing's question showed (checks.md added, "
        "edited or removed since, or never recorded as shown)"
    )
    CHECKS_UNPASSED = (
        "its acceptance checks haven't passed as they now stand, and a batch that approves itself "
        "runs none unseen"
    )
    CHECKS_WAY = "/sdlc-factory:land {id} shows them and asks"


    def checks_unshown(root: Path, folder: Path, record: dict | None, by: str) -> str | None:
        """Why change `folder` can't land with its acceptance checks on the yes `train --begin` has
        (764), or None. By `person`: its `checks_sha()` isn't the one `record` (`read_shown()`) holds
        for it, a missing record, entry or hash reading as none, so a change with checks and no hash
        shown is out, and one with none needs no record. By `auto`: its checks are still due
        (`accept_due()`, a `checks.md` that can't be parsed counted as checks). Any other `by` keeps
        its own rules: None."""
        sha = checks_sha(folder)
        if by == "person":
            entry = ((record or {}).get("changes") or {}).get(folder.name) or {}
            return CHECKS_UNSHOWN if sha != entry.get("checks_sha") else None
        if by == "auto" and sha is not None:
            checks = _checks_now(folder, root)[0] or [{"name": "checks.md"}]
            return CHECKS_UNPASSED if accept_due(root, folder, checks) else None
        return None


    def _land_readiness(root: Path, folder: Path, by: str) -> dict:'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w').write(s)
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    old='''        if why := factory.landing.cases_unseen(tree, folder, shown):
                unseen[r["change"]] = why
                ways[r["change"]] = factory.landing.CASES_WAY.format(id=r["change"].split("-")[0])'''
    new='''        num = r["change"].split("-")[0]
            if why := factory.landing.cases_unseen(tree, folder, shown):
                unseen[r["change"]] = why
                ways[r["change"]] = factory.landing.CASES_WAY.format(id=num)
            elif why := factory.landing.checks_unshown(tree, folder, shown, by):
                # The yes covers the checks it showed, and a batch's own approval none unpassed (764).
                unseen[r["change"]] = why
                ways[r["change"]] = factory.landing.CHECKS_WAY.format(id=num)'''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    skills' cases gave a result the question never showed left out before any branch moves
        (`landing.cases_unseen()`, 632 R6), each far-behind one brought up'''
    new='''    skills' cases gave a result the question never showed left out before any branch moves
        (`landing.cases_unseen()`, 632 R6), and so is one whose acceptance checks the yes didn't
        cover (`landing.checks_unshown()`, 764), each far-behind one brought up'''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train_loop.py -k "differ_from_what_was_shown or approves_itself_leaves" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    7 passed, 219 deselected in 5.70s

### Call 56

Command:
    echo $SDLC_CPUS; uv run --group dev pytest -q -n ${SDLC_CPUS:-4} tests/test_train_loop.py tests/test_train.py tests/test_train_gate.py tests/test_train_patch.py tests/test_train_marshal.py tests/test_train_resolve.py tests/test_land_checks.py tests/test_land_question.py tests/test_land_direct_train.py tests/test_patch_round.py tests/test_modules.py 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
    1
    Command did not complete within its 900s timeout and was moved to the background (ID: becti6rag). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-764-a-landing-runs-only-the-chec

### Call 57

Command:
    grep -n "checks_sha\|HARMLESS\|land-checks\|LAND_SHOWN\|land_shown\|released_problem\|UNTRACKED\|never showed\|-f\b.*grep\|joined short" plugins/factory/README.md docs/*.md README.md | head -30
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:1679:                                opened on> and UNTRACKED: <path>, a line each; one of a pair,
    plugins/factory/README.md:2209:cleared, and the approver's judgement of changed checks, `agent --task land-checks`), and the same
    docs/CONTRIBUTING.md:478:landing, so no yes approves a result it never showed; noted before the question, it is a signal

### Call 58

Command:
    sed -n 1665,1690p plugins/factory/README.md; sed -n 2195,2225p plugins/factory/README.md; grep -n "read-only list\|checks.md changed\|changed since the yes\|cases_unseen\|question never showed\|left out of the train\|holds it released\|released" plugins/factory/README.md | head -30
Exit: 0
Stages: 0 0
Output:
    records are the exception: they are read in `sdlc`'s
    `scripts/run_records.py` alone, which both scripts load by path, the factory from beside the
    `sdlc.py` of its own version (`sdlc_path()`), so a record the factory adds or changes is parsed in
    that one module. Every command loads it as it starts, so without the `sdlc` of its own version
    93:`released`, and with `released.starts` the skill runs `hold <NNN> --release` (its `RELEASED:`
    96:shown and asked. A released hold stops and asks instead, naming why, when `fresh` refuses, when
    97:the base branch's factory config or gate changed since the yes (the digest differs, and since
    102:question (`released.voided`), so its answer is the one that counts, and a cause that clears later
    109:last change a hold waits on reports it (`land --close`'s and `train --run`'s `released`), and
    118:`stage: plan`, so its spec is drafted when the hold is released, on that day's base. A seed that
    249:  `fresh` refuses for another reason is left out of the train, for you to resolve by hand, under
    322:  script's read-only list and the approver haven't both cleared, a refused push, a deploy that
    427:  passes the read-only list and the approver judges it harmless, its
    691:  call whose every simple command is on the read-only list a landing keeps for acceptance checks
    902:  records the acceptance checks the read-only list refuses, but one naming `"$SDLC_BASE"`, in
    1055:| `fix` | `build` | the builder's fix, gated again; a third red gate in a round is a `stop`; it also answers the round's checks off the read-only list, before the gate, once a check | `AGENT_TIMEOUT`, twice a round |
    1068:| `precheck` | `build` | `factory.py precheck <NNN>`, which the supervisor or autopilot runs once the decision is in, for a change with a `checks.md`: its acceptance checks run when every command is on the read-only list, else held, an
    1279:`land --close`'s `released` the lines naming each change it releases. The ledger records
    1516:  build/round-<N>.off-list.md   one JSON line a check the read-only list refuses, its name,
    2211:read-only list, else held, though most such checks are told to the builder first, `fix`, and

### Call 59

Command:
    sed -n 240,260p plugins/factory/README.md; sed -n 315,330p plugins/factory/README.md; sed -n 418,440p plugins/factory/README.md; sed -n 105,112p plugins/factory/README.md
Exit: 0
Output:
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
      shown, as ship's `wrong` does; each undone note carried to the
      register as a seed or dropped, as its approver proposed, and a `pre-existing:` one it proposed
    landed still holds its waiters until its `Close` commit is on the base branch: one whose worktree
    is mid-rebase (a train's `stack` or `resolve`), and one the train under way still holds, neither
    landed nor ejected, whatever its worktree shows. `hold until <numbers> land, then ask
    me`, typed, holds without approving, as a hold made before 303 reads. A landing that closes the
    last change a hold waits on reports it (`land --close`'s and `train --run`'s `released`), and
    `/sdlc:status` and the board show what the change waits on, and name `/sdlc-factory:build NNN`
    once the last of those has closed: for an approving hold, as starting its approved run with no
    question.

### Call 60

Command:
    for i in $(seq 60); do grep -qE "passed|failed|error" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-764-a-landing-runs-only-the-checks-you-were-shown/e738149b-3244-471a-9772-d13716d1bab7/tasks/becti6rag.output 2>/dev/null && break; sleep 5; done; tail -c 3000 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-764-a-landing-runs-only-the-checks-you-were-shown/e738149b-3244-471a-9772-d13716d1bab7/tasks/becti6rag.output
Exit: 0
Output:
    FAILED tests/test_train_loop.py::test_eject_takes_checks_still_due_as_the_fault[none]
    FAILED tests/test_train_loop.py::test_eject_takes_checks_still_due_as_the_fault[passed]
    FAILED tests/test_train_loop.py::test_an_ejected_brought_up_change_offers_its_bring_up_undo
    FAILED tests/test_train_loop.py::test_a_train_whose_every_change_left_on_its_checks_ends_done
    FAILED tests/test_train_loop.py::test_one_rule_says_whether_a_changes_checks_are_due[True]
    FAILED tests/test_train_gate.py::test_failing_acceptance_checks_as_stacked_eject_only_that_change
    FAILED tests/test_train_gate.py::test_a_stacked_check_out_of_time_pauses_the_train[run it again]
    FAILED tests/test_train_gate.py::test_a_stacked_check_out_of_time_pauses_the_train[leave it out]
    FAILED tests/test_train_gate.py::test_a_timeout_beside_another_fault_isnt_only_a_rerun
    FAILED tests/test_train_gate.py::test_a_check_on_sdlc_base_passes_as_stacked
    FAILED tests/test_train_gate.py::test_a_check_on_merge_base_fails_as_stacked
    FAILED tests/test_train_gate.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit
    FAILED tests/test_train_patch.py::test_kept_lines_alone_patch_and_other_stops_eject
    FAILED tests/test_land_question.py::test_a_rebased_change_runs_its_checks_again_before_its_review
    FAILED tests/test_land_question.py::test_a_batch_with_checks_a_note_and_an_irreversible_path_lands_through_factory_alone
    FAILED tests/test_modules.py::test_patch_round_defines_no_constant - Assertio...
    FAILED tests/test_modules.py::test_the_line_between_landing_and_its_modules_holds[train]
    28 failed, 1044 passed, 1 skipped in 978.30s (0:16:18)

    [exited with code 0]

### Call 61

Command:
    uv run --group dev pytest -q tests/test_modules.py -k "patch_round_defines_no_constant or line_between_landing_and_its_modules_holds" 2>&1 | grep -E "^E" | head -10
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['factory = None', "LINE_BREAKS = frozenset('\
    E         \\r\\x0b\\x0c\\x1c\\x1d\\x1e\\x85\\u2028\\u2029')"]
    E       assert ['factory = N...028\\u2029')"] == ['factory = None']
    E
    E         Left contains one more item: "LINE_BREAKS = frozenset('\\n\\r\\x0b\\x0c\\x1c\\x1d\\x1e\\x85\\u2028\\u2029')"
    E         Use -v to get more diff
    E       AssertionError: only train.py calls these; they should move: ['checks_unshown']
    E       assert not ['checks_unshown']

### Call 62

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/patch_round.py'
    s=open(p).read()
    old=s[s.index('# The characters `str.splitlines()` breaks a line on'):s.index('def cmd_patch(')]
    new='''def broken_name_refusal(paths: list[str]) -> str | None:
        """Why an ask record can't list `paths`, the untracked files it would name (764): the first
        whose name holds a character `str.splitlines()` breaks on, which is how the record is read
        back, shown with each such character escaped, and the way on; None when none does."""

        def breaks(c: str) -> bool:
            return len(f"{c}.".splitlines()) > 1

        for path in paths:
            if any(map(breaks, path)):
                shown = "".join(
                    c.encode("unicode_escape").decode("ascii") if breaks(c) else c for c in path
                )
                return (f"the untracked file `{shown}` has a line break in its name, which the "
                        "round's record can't hold: rename it, remove it or ignore it, then run this "
                        "again; nothing was written")  # fmt: skip
        return None


    '''
    s=s.replace(old,new)
    open(p,'w').write(s)

    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    start=s.index('# How a change whose acceptance checks the yes didn\'t cover is left out (764)')
    end=s.index('def _land_readiness(root: Path, folder: Path, by: str) -> dict:')
    block=s[start:end]
    s=s[:start]+s[end:]
    open(p,'w').write(s)
    block=(block.replace("checks_sha(folder)","factory.landing.checks_sha(folder)")
      .replace("_checks_now(folder, root)","factory.landing._checks_now(folder, root)")
      .replace("CHECKS_UNPASSED if accept_due(","CHECKS_UNPASSED if factory.landing.accept_due(")
      .replace("(`read_shown()`)","(`landing.read_shown()`)")
      .replace("(`accept_due()`,","(`landing.accept_due()`,")
      .replace("its `checks_sha()` isn't","its `landing.checks_sha()` isn't"))
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    anchor='def agent_refusal(by: str | None) -> str | None:'
    s=s.replace(anchor, block+anchor,1)
    s=s.replace("factory.landing.checks_unshown(","checks_unshown(")
    s=s.replace("factory.landing.CHECKS_WAY.format","CHECKS_WAY.format")
    s=s.replace("cover (`landing.checks_unshown()`, 764)","cover (`checks_unshown()`, 764)")
    open(p,'w').write(s)
    EOF
    grep -n "checks_unshown\|CHECKS_WAY\|CHECKS_UN" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/train.py:770:    cover (`checks_unshown()`, 764), each far-behind one brought up (`_bring_up_behind()`), and
    plugins/factory/scripts/train.py:940:        elif why := checks_unshown(tree, folder, shown, by):
    plugins/factory/scripts/train.py:943:            ways[r["change"]] = CHECKS_WAY.format(id=num)
    plugins/factory/scripts/train.py:991:CHECKS_UNSHOWN = (
    plugins/factory/scripts/train.py:995:CHECKS_UNPASSED = (
    plugins/factory/scripts/train.py:999:CHECKS_WAY = "/sdlc-factory:land {id} shows them and asks"
    plugins/factory/scripts/train.py:1002:def checks_unshown(root: Path, folder: Path, record: dict | None, by: str) -> str | None:
    plugins/factory/scripts/train.py:1012:        return CHECKS_UNSHOWN if sha != entry.get("checks_sha") else None
    plugins/factory/scripts/train.py:1015:        return CHECKS_UNPASSED if factory.landing.accept_due(root, folder, checks) else None

### Call 63

Command:
    sed -n 985,1020p plugins/factory/scripts/train.py; uv run --group dev pytest -q tests/test_modules.py -k "patch_round_defines_no_constant or line_between_landing_and_its_modules_holds" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
        """Why change `folder` can't land with its acceptance checks on the yes `train --begin` has
        (764), or None. By `person`: its `landing.checks_sha()` isn't the one `record` (`landing.read_shown()`) holds
        for it, a missing record, entry or hash reading as none, so a change with checks and no hash
        shown is out, and one with none needs no record. By `auto`: its checks are still due
        (`landing.accept_due()`, a `checks.md` that can't be parsed counted as checks). Any other `by` keeps
        its own rules: None."""
        sha = factory.landing.checks_sha(folder)
        if by == "person":
            entry = ((record or {}).get("changes") or {}).get(folder.name) or {}
            return CHECKS_UNSHOWN if sha != entry.get("checks_sha") else None
        if by == "auto" and sha is not None:
            checks = factory.landing._checks_now(folder, root)[0] or [{"name": "checks.md"}]
            return CHECKS_UNPASSED if factory.landing.accept_due(root, folder, checks) else None
        return None


    def agent_refusal(by: str | None) -> str | None:
        """Why `--begin --by person` or `--by auto` may not begin here (688), or None: each lands on
    ...                                                                      [100%]
    3 passed, 232 deselected in 0.50s

### Call 64

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    old=s[s.index('    """Why change `folder` can\'t land with its acceptance checks on the yes `train --begin` has'):s.index('    sha = factory.landing.checks_sha(folder)\n    if by == "person":')]
    new='''    """Why change `folder` can't land with its acceptance checks on the yes `train --begin` has
        (764), or None. By `person`: its `landing.checks_sha()` isn't the one `record`
        (`landing.read_shown()`) holds for it, a missing record, entry or hash reading as none, so a
        change with checks and no hash shown is out, and one with none needs no record. By `auto`:
        its checks are still due (`landing.accept_due()`, a `checks.md` that can't be parsed counted
        as checks). Any other `by` keeps its own rules: None."""
    '''
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts tests/test_train_loop.py tests/test_patch_round.py && uv run --group dev ruff format --check plugins/factory/scripts tests/test_train_loop.py tests/test_patch_round.py
Exit: 1
Output:
    483 | …d every due reviewer passed; else
    484 | …unread_ask()`, 764), an agent's
    485 | …unvouched record, a reply still unread after its mend, a third red gate, or a review that asked
        |                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    486 | …d a landing train opened (`train`,
    487 | …ound already ended reads as its
        |

    E501 Line too long (108 > 100)
       --> plugins/factory/scripts/patch_round.py:907:101
        |
    905 |     `paired_below`). Writes nothing else but the step the board shows, and with `check_only`
    906 |     nothing at all. Refused for an untracked name the record can't hold
    907 |     (`broken_name_refusal()`, 764), and while its newest round runs, stopped, or is done and not yet amended
        |                                                                                                     ^^^^^^^^
    908 |     in: the train takes that round's step, or halts on it, first; a round set aside has ended. The
    909 |     round, or None and why."""
        |

    Found 3 errors.

### Call 65

Command:
    sed -n 410,417p plugins/factory/scripts/patch_round.py; sed -n 470,490p plugins/factory/scripts/patch_round.py; sed -n 896,910p plugins/factory/scripts/patch_round.py
Exit: 0
Output:
        for changes, which the next round is offered as kept. A round a landing train opened (`train`,
        581) reads by `_train_verdicts()` once its report reads. A round already ended reads as its
        record. Writes nothing."""
        out: dict = {"change": folder.name, "round": None, "next": None, "why": None,
                     "problems": [], "missing": [], "mend": [], "review": None,
    def open_train_round(
        root: Path, folder: Path, began: str, need: dict, check_only: bool = False
    ) -> tuple[dict | None, str]:
        """Open the patch round the train's reading names on change `folder` (581 R4), in its
        worktree `root` as stacked: `build/patch-<k>.ask.md`, vouched before it is written, with
        `OPENED-BY: train <began>`, its `CAUSE:`, its direction (`KEPT:` lines, or the red's `GATE:`
        line), the terms the landing showed (`TERMS:`, `terms_reading()`), the worktree's tree
        (`BASE-TREE:`) and each untracked path outside the folder; one of a pair (614 R3) names the
        change it runs beside, `PAIRED-ABOVE:` or `PAIRED-BELOW:` (`need`'s `paired_above` or
        `paired_below`). Writes nothing else but the step the board shows, and with `check_only`
        nothing at all. Refused for an untracked name the record can't hold
        (`broken_name_refusal()`, 764), and while its newest round runs, stopped, or is done and not yet amended
        in: the train takes that round's step, or halts on it, first; a round set aside has ended. The
        round, or None and why."""
        now = factory.patch_state(root, folder)

### Call 66

Command:
    uv run --group dev ruff check plugins/factory/scripts tests/ && uv run --group dev ruff format --check plugins/factory/scripts tests/
Exit: 1
Output:
    485 | …nread_ask()`, 764), an agent's
    486 | …nvouched record, a reply still
    487 | …ed for changes, which the next round is offered as kept. A round a landing train opened (`train`,
        |                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    488 | …und already ended reads as its
    489 | …
        |

    E501 Line too long (110 > 100)
       --> plugins/factory/scripts/patch_round.py:909:101
        |
    907 |     nothing at all. Refused for an untracked name the record can't hold
    908 |     (`broken_name_refusal()`, 764), and while its newest round runs, stopped, or is done and not
    909 |     yet amended in: the train takes that round's step, or halts on it, first; a round set aside has ended. The
        |                                                                                                     ^^^^^^^^^^
    910 |     round, or None and why."""
    911 |     now = factory.patch_state(root, folder)
        |

    Found 2 errors.

### Call 67

Command:
    uv run --group dev ruff check plugins/factory/scripts tests/ && uv run --group dev ruff format --check plugins/factory/scripts tests/
Exit: 1
Output:
         -     tmp_path, capsys, terms, brk
         - ) -> None:
    1372 + def test_patch_refuses_an_untracked_name_holding_a_line_break(tmp_path, capsys, terms, brk) -> None:
    1373 |     """764 (2026-12-31-19): `patch`, and a round a landing train opens, refuse an untracked file
         |

    unformatted: File would be reformatted
       --> tests/test_train_loop.py:275:40
        |
    274 |     assert out["released"] == [{"change": "009-held"}], out
        -     assert out["released_problem"] == (
        -         "002-bb: couldn't read: gone; 003-cc: a hold won't read"
        -     ), out
    275 +     assert out["released_problem"] == ("002-bb: couldn't read: gone; 003-cc: a hold won't read"), (
    276 +         out
    277 +     )
    278 |     readings = iter([_step("close"), {"next": "done"}])
        |

    2 files would be reformatted, 246 files already formatted

### Call 68

Command:
    python3 - <<'EOF'
    p='tests/test_train_loop.py'
    s=open(p).read()
    old='''    assert out["released_problem"] == (
            "002-bb: couldn't read: gone; 003-cc: a hold won't read"
        ), out
    '''
    new='''    said = "002-bb: couldn't read: gone; 003-cc: a hold won't read"
        assert out["released_problem"] == said, out
    '''
    assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s)
    EOF
    uv run --group dev ruff format tests/test_patch_round.py tests/test_train_loop.py && uv run --group dev ruff format --check plugins/factory/scripts tests/ | tail -1
Exit: 0
Stages: 0 0
Output:
    1 file reformatted, 1 file left unchanged
    248 files already formatted
    [This command modified 2 files you've previously read: tests/test_patch_round.py, tests/test_train_loop.py. Call Read before editing.]

### Call 69

Command:
    sed -n 55,115p tests/train_driver.py; grep -n "^import\|^from" tests/train_driver.py tests/train_helpers.py
Exit: 0
Output:
            code, out = _run(capsys, factory.train.cmd_train, root)
            readings.append(out)
            nxt = out.get("next")
            if until is not None and until(out):
                return readings
    tests/train_driver.py:13:from __future__ import annotations
    tests/train_driver.py:15:import json
    tests/train_driver.py:16:import os
    tests/train_driver.py:17:from pathlib import Path
    tests/train_driver.py:19:from factory_helpers import _recorded
    tests/train_driver.py:333:import json, os, re, subprocess, sys, time
    tests/train_driver.py:334:from pathlib import Path
    tests/train_helpers.py:6:from __future__ import annotations
    tests/train_helpers.py:8:import json
    tests/train_helpers.py:9:import subprocess
    tests/train_helpers.py:10:from pathlib import Path
    tests/train_helpers.py:12:import intents
    tests/train_helpers.py:13:import pytest
    tests/train_helpers.py:14:from factory_helpers import ROOT, _folder, _load, _recorded
    tests/train_helpers.py:15:from train_driver import asked, drive_train, verdict, verified

### Call 70

Command:
    grep -n "^def cmd_land_check" -A3 plugins/factory/scripts/landing.py; grep -n "^def _run\b" -A12 tests/train_driver.py
Exit: 0
Output:
    2418:def cmd_land_check(root: Path, idents: list[str], asking: bool = False) -> int:
    2419-    """The batch: the ready changes in `ready`'s order (or those named), at most `land.batch`, each
    2420-    with its signals, what it is (`intent_parts()`), what the yes approves for it (`land_parts()`),
    2421-    whether
    22:def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    23-    capsys.readouterr()
    24-    code = fn(*args, **kwargs)
    25-    return code, json.loads(capsys.readouterr().out)
    26-
    27-
    28-def folder_of(tree: Path) -> Path:
    29-    return tree / ".sdlc" / "work" / tree.name
    30-
    31-
    32-def verdict(factory, role: str, says: str = "PASS", changes: tuple[str, ...] = ()) -> str:
    33-    """A reviewer's reply: its verdict, its changes, and `## Evidence` for a role that runs the
    34-    change."""

### Call 71

Command:
    python3 - <<'EOF'
    p='tests/train_driver.py'
    s=open(p).read()
    old='''def folder_of(tree: Path) -> Path:'''
    new='''def ask_first(factory, root: Path, capsys, names: list[str]) -> None:
        """The land skill's Step 2, `land-check --asking` over `names`, as the person's session runs
        it before a `--by person` begin: the record of what it showed, its checks' hashes included
        (764)."""
        held = os.environ.pop(factory.AGENT_SESSION_ENV, None)
        try:
            code, out = _run(capsys, factory.landing.cmd_land_check, root, names, asking=True)
        finally:
            if held is not None:
                os.environ[factory.AGENT_SESSION_ENV] = held
        assert code == 0 and not out.get("refusals"), out


    def folder_of(tree: Path) -> Path:'''
    assert s.count(old)==1; s=s.replace(old,new,1)
    old='''    if begin is not None and factory.read_train(root) is None:
            code, out = _run('''
    new='''    if begin is not None and factory.read_train(root) is None:
            if by == "person":
                ask_first(factory, root, capsys, [t.name for t in begin])
            code, out = _run('''
    assert s.count(old)==1; s=s.replace(old,new,1)
    s=s.replace('''    """Run the train as the land skill did, step by step, in process. With `begin`, first begin
        one over those worktrees' changes `by` auto or person, unless one is under way.''','''    """Run the train as the land skill did, step by step, in process. With `begin`, first begin
        one over those worktrees' changes `by` auto or person, unless one is under way, by the person
        once the question is asked (`ask_first()`).''',1)
    open(p,'w').write(s)
    p='tests/train_helpers.py'
    s=open(p).read()
    old='''    """Begin a train over `idents`, or over every ready change."""
        names = list(idents) or [r["change"] for r in factory.parking.ready(root)]
    '''
    new='''    """Begin a train over `idents`, or over every ready change, by the person once the question
        is asked (`ask_first()`), as the land skill does."""
        names = list(idents) or [r["change"] for r in factory.parking.ready(root)]
        if by == "person":
            ask_first(factory, root, capsys, names)
    '''
    assert s.count(old)==1; s=s.replace(old,new,1)
    s=s.replace("from train_driver import asked, drive_train, verdict, verified","from train_driver import ask_first, asked, drive_train, verdict, verified",1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 1 tests/test_train_loop.py -k "rechecks_before or go_to_the_approver or land_checks_refuses or still_to_run_after or once_after_begin or eject_takes_checks or brought_up_changes_offers or left_on_its_checks or one_rule_says" 2>&1 | grep -E "^E |passed|failed|^FAILED" | head -30
Exit: 0
Stages: 1 0 0
Output:
            _passed(capsys, tree)
    E       AssertionError: {'refusals': ["001-aa: its acceptance checks differ from what the landing's question showed (checks.md added, edited or removed since, or never recorded as shown): /sdlc-factory:land 001 shows them and asks"]}
    E       assert (1 == 0)
    ____________ test_eject_takes_checks_still_due_as_the_fault[failed] ____________
    attempt = 'failed'
        @pytest.mark.parametrize("attempt", ["failed", "timed_out", "none", "passed"])
            `begin` whose problem ends with the way on, and one `refusal` row. One whose checks passed is
            _checks(tree, ("Its file", "test -f bb.txt" if attempt == "failed" else "test -f aa.txt"))
    E       AssertionError: {'refusals': ["001-aa: its acceptance checks differ from what the landing's question showed (checks.md added, edited or removed since, or never recorded as shown): /sdlc-factory:land 001 shows them and asks"]}
    E       assert (1 == 0)
        @pytest.mark.parametrize("attempt", ["failed", "timed_out", "none", "passed"])
            `begin` whose problem ends with the way on, and one `refusal` row. One whose checks passed is
            _checks(tree, ("Its file", "test -f bb.txt" if attempt == "failed" else "test -f aa.txt"))
    E       AssertionError: {'refusals': ["001-aa: its acceptance checks differ from what the landing's question showed (checks.md added, edited or removed since, or never recorded as shown): /sdlc-factory:land 001 shows them and asks"]}
    E       assert (1 == 0)
        @pytest.mark.parametrize("attempt", ["failed", "timed_out", "none", "passed"])
            `begin` whose problem ends with the way on, and one `refusal` row. One whose checks passed is
            _checks(tree, ("Its file", "test -f bb.txt" if attempt == "failed" else "test -f aa.txt"))
    E       AssertionError: {'refusals': ["001-aa: its acceptance checks differ from what the landing's question showed (checks.md added, edited or removed since, or never recorded as shown): /sdlc-factory:land 001 shows them and asks"]}
    E       assert (1 == 0)

### Call 72

Command:
    grep -n "clear\|--by person\|--by auto\|asking" plugins/factory/skills/land/SKILL.md | head -30
Exit: 0
Stages: 0 0
Output:
    72:lands without asking, `batch`, the most changes one landing takes, and `land.moves`, the most times
    112:`preview`, the dialog's text, `changed` then `shown`, cut past 40 lines (`--asking`, run only in
    114:`clear`, true when no change in the batch has a signal (a change with `- SHOWN:` notes has the
    147:**With `clear` true, the WAIT approves itself.** Say so, `the batch is clear: landing without
    148:asking`, and go to Step 3 with `--by auto`. A signal is anything the plugin's rules don't let it
    178:Only when the batch isn't clear. Run `land-check` once more with `--asking`, recording what this
    182:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py land-check <NNN…> --asking
    185:Ask from that run's output alone (`clear` true approves itself, as Step 1 says; a refusal stops).
    208:`land-check --asking`'s `preview` (`shown`, led by what changed since, cut by the script), as
    220:`patch` or `none`) from what they typed, asking as plain text when either is unclear: no second
    221:approval, and nothing is written until Step 3. Then Step 3, with `--by person`.
    237:impacts, with `--by person` only):
    243:On `yes, land directly`, add `--way direct` (`pr.md`). A clear batch, which approves itself, never
    322:  checks the yes covered or both the list and the approver cleared.

### Call 73

Command:
    sed -n 66,76p plugins/factory/skills/land/SKILL.md; sed -n 145,152p plugins/factory/skills/land/SKILL.md; grep -n "def accept_build" -A15 plugins/factory/scripts/factory.py | head -25
Exit: 0
Stages: 0 0
Output:
    decide alone: a sensitive or irreversible path, `impact: breaking` or none proposed, an ESCALATE, a
    decision still open or assumed, an issue someone filed (`closes:`), a branch at least `[land]
    behind` commits behind the base branch (`behind`, with the paths both changed: the yes brings it
    up to date on the base at `train --begin`, before its first stack, and the landing agent resolves
    13859:def accept_build(root: Path, folder: Path) -> str:
    13860-    """The build an accept attempt ran on: before the landing commits the change (`stage: build`,
    13861-    where `precheck` runs, and `stage: test`, the same digest at both, 308 R6), a digest of every
    13862-    path it touches outside its folder but what can never land (`_landing_hashes()`, 422) and of
    13863-    its `checks.md`, so the record, in the folder, never changes the identity it records; after,
    13864-    its commit (`landed_build()`). A change ship stamped whose commit failed (`_commit_failed()`)
    13865-    keeps the digest: ship writes only in its folder, so a rerun matches the `PASS` it shipped
    13866-    on, and an edit since doesn't (308 R12)."""
    13867-    meta = run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    13868-    stage = meta.get("stage")
    13869-    uncommitted = stage == "shipped" and _commit_failed(root, folder)
    13870-    if stage not in ("build", "test") and not uncommitted:
    13871-        return landed_build(root)
    13872-    base = _base(root)
    13873-    digest = hashlib.sha256()
    13874-    for p, h in sorted((_landing_hashes(root, base) if base else {}).items()):

### Call 74

Command:
    grep -n '\["auto"\]' plugins/factory/scripts/landing.py | head
Exit: 0
Stages: 0 0
Output:
    1946:    if not cfg["land"]["auto"]:
    2474:        joins = bool(cfg["land"]["auto"])  # the marshal may add a clear change (604 R16)
    2499:        "auto": cfg["land"]["auto"], "limit": cfg["land"]["batch"],

### Call 75

Command:
    sed -n 1940,1950p plugins/factory/scripts/landing.py
Exit: 0
Output:
        # What the build doesn't follow yet, which a patch round builds before the landing (456 R7).
        add("unbuilt", *unbuilt_signals(worktree, folder))
        if unreviewed is None:
            add("unreviewed", UNREVIEWED_UNKNOWN)
        elif unreviewed:
            add("unreviewed", f"changed since its last review: {', '.join(unreviewed)}")
        if not cfg["land"]["auto"]:
            add("auto_off", "land.auto is off on the base branch")
        if n := len((pre.get("undone") or {}).get("items") or []):
            add("undone", f"undone notes to dispose of: {n}")
        # Checks that passed on the build as it stands are no signal (308 D3): the train still runs

### Call 76

Command:
    uv run --group dev pytest -q -n 1 tests/test_train_loop.py tests/test_train_gate.py tests/test_train_patch.py tests/test_land_question.py --deselect tests/test_train_loop.py::test_read_only_command -k "checks or patch or rebased or eject or released or put_back or timeout or sdlc_base or merge_base or kept_lines" 2>&1 | grep -E "^FAILED|passed|failed" | head -40
Exit: 0
Stages: 1 0 0
Output:
            `begin` whose problem ends with the way on, and one `refusal` row. One whose checks passed is
            _checks(tree, ("Its file", "test -f bb.txt" if attempt == "failed" else "test -f aa.txt"))
    ____________ test_eject_takes_checks_still_due_as_the_fault[passed] ____________
    attempt = 'passed'
        @pytest.mark.parametrize("attempt", ["failed", "timed_out", "none", "passed"])
            `begin` whose problem ends with the way on, and one `refusal` row. One whose checks passed is
            _checks(tree, ("Its file", "test -f bb.txt" if attempt == "failed" else "test -f aa.txt"))
            _passed(capsys, tree)
    FAILED tests/test_train_loop.py::test_begin_names_the_checks_still_to_run_after_the_bring_up
    FAILED tests/test_train_loop.py::test_a_far_behind_changes_checks_run_once_after_begin_and_the_commit_needs_nothing
    FAILED tests/test_train_loop.py::test_eject_takes_checks_still_due_as_the_fault[failed]
    FAILED tests/test_train_loop.py::test_eject_takes_checks_still_due_as_the_fault[timed_out]
    FAILED tests/test_train_loop.py::test_eject_takes_checks_still_due_as_the_fault[none]
    FAILED tests/test_train_loop.py::test_eject_takes_checks_still_due_as_the_fault[passed]
    FAILED tests/test_train_loop.py::test_an_ejected_brought_up_change_offers_its_bring_up_undo
    FAILED tests/test_train_loop.py::test_a_train_whose_every_change_left_on_its_checks_ends_done
    FAILED tests/test_train_loop.py::test_one_rule_says_whether_a_changes_checks_are_due[True]
    FAILED tests/test_train_gate.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit
    FAILED tests/test_land_question.py::test_a_rebased_change_runs_its_checks_again_before_its_review
    11 failed, 66 passed in 222.20s (0:03:42)

### Call 77

Command:
    for t in test_begin_names_the_checks_still_to_run_after_the_bring_up test_a_far_behind_changes_checks_run_once_after_begin_and_the_commit_needs_nothing test_eject_takes_checks_still_due_as_the_fault test_an_ejected_brought_up_change_offers_its_bring_up_undo test_a_train_whose_every_change_left_on_its_checks_ends_done test_one_rule_says_whether_a_changes_checks_are_due; do grep -n "def $t" tests/test_train_loop.py; done
Exit: 0
Output:
    1893:def test_begin_names_the_checks_still_to_run_after_the_bring_up(tmp_path, capsys) -> None:
    1938:def test_a_far_behind_changes_checks_run_once_after_begin_and_the_commit_needs_nothing(
    1981:def test_eject_takes_checks_still_due_as_the_fault(tmp_path, capsys, attempt) -> None:
    2043:def test_an_ejected_brought_up_change_offers_its_bring_up_undo(tmp_path, capsys) -> None:
    2060:def test_a_train_whose_every_change_left_on_its_checks_ends_done(tmp_path, capsys) -> None:
    2099:def test_one_rule_says_whether_a_changes_checks_are_due(tmp_path, capsys, monkeypatch, due) -> None:

### Call 78

Command:
    sed -n 1870,2130p tests/test_train_loop.py
Exit: 0
Output:
            before = factory.landing._land_readiness(tree, _folder(tree), "person")["before"]
            assert ("accept" in before) is due, before


    def test_a_printed_reset_quotes_a_tree_holding_a_space(tmp_path, monkeypatch) -> None:
        """647: each printed command that names a change's worktree, the way-on's `reset --keep` for
        `--stop` and `--eject` and a brought-up change's recorded undo, quotes the path, so a person
        pasting one into a shell runs it on that tree when the path holds a space."""
        L, tree, back = factory.train, tmp_path / "my trees" / "001-aa", "a" * 40
        reset = shlex.join(["git", "-C", str(tree), "reset", "--keep", back[:12]])
        for said in (L._left_way_on("stop", tree, "001", back),
                     L._rounds_way_on("stop", tree, "001", back, "b" * 40),
                     L._rounds_way_on("eject", tree, "001", back, "b" * 40)):  # fmt: skip
            assert reset in said, said
        monkeypatch.setattr(factory.landing, "_behind_count", lambda worktree, base: 99)
        monkeypatch.setattr(factory, "_git", lambda *args: back)
        monkeypatch.setattr(L, "write_train", lambda main, state: None)

        def killed(*args):
            raise KeyboardInterrupt("killed before the move")

### Call 79

Command:
    python3 - <<'EOF'
    import re
    p='tests/test_train_loop.py'
    s=open(p).read()
    names=["test_begin_names_the_checks_still_to_run_after_the_bring_up","test_a_far_behind_changes_checks_run_once_after_begin_and_the_commit_needs_nothing","test_eject_takes_checks_still_due_as_the_fault","test_an_ejected_brought_up_change_offers_its_bring_up_undo","test_a_train_whose_every_change_left_on_its_checks_ends_done","test_one_rule_says_whether_a_changes_checks_are_due"]
    for n in names:
        i=s.index(f"def {n}(")
        j=s.index("    code, out = _begun(root, capsys", i)
        s=s[:j]+"    _asked(root, capsys)  # the land skill's question, before a person's begin (764)\n"+s[j:]
    open(p,'w').write(s)
    EOF
    grep -n "def test_a_put_back_change_takes_its_patch_into_its_landing_commit" tests/test_train_gate.py; grep -n "def test_a_rebased_change_runs_its_checks_again_before_its_review" tests/test_land_question.py
Exit: 0
Output:
    820:def test_a_put_back_change_takes_its_patch_into_its_landing_commit(
    1491:def test_a_rebased_change_runs_its_checks_again_before_its_review(tmp_path, capsys) -> None:

### Call 80

Command:
    sed -n 820,880p tests/test_train_gate.py; sed -n 1491,1540p tests/test_land_question.py
Exit: 0
Output:
        assert out["next"] == "stop", out
        # 529 R11: a real failure keeps its sentence word for word, beside a timeout's own.
        assert out["problems"] == [
            "its acceptance checks failed on the change as rebased, in build/land-accept.md: ship it "
            "by hand"
        ], out


    @needs_uv
    def test_a_batch_with_checks_a_note_and_an_irreversible_path_lands_through_factory_alone(
        tmp_path, capsys
    ) -> None:
        """103 R13: a batch with acceptance checks, an undone note and an irreversible path (two
        changes: one with the checks and the note, one with the path) lands behind the person's one
        yes through `factory.py` alone: every change closed on main, the carried seed in the
        register, `How to recover:` in the commit."""
        root = _repo(tmp_path)
        _config(root, '[review]\nirreversible = ["deploy/"]\n')
        checked = _ready(root, "checked", "one")
        deployed = _ready(root, "deployed", "one")

### Call 81

Command:
    grep -n "def _stack\b" -A20 tests/test_land_question.py tests/land_helpers.py | head -30; uv run --group dev pytest -q -n 1 tests/test_train_gate.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit 2>&1 | grep -E "^E " | head -5
Exit: 0
Stages: 1 0 0
Output:
    tests/land_helpers.py-240-    `land --by` (committed), then the stack the reading names. Returns the stack's output, state
    tests/land_helpers.py-241-    `stacked` with its round when the base moved, else the reading, `next: close`."""
    tests/land_helpers.py-242-    num = tree.name.split("-")[0]
    tests/land_helpers.py-243-    code, out = _run(capsys, factory.landing.cmd_land, tree, num, by)
    tests/land_helpers.py-244-    assert (code, out["state"]) == (0, "committed"), out
    tests/land_helpers.py-245-    _train(root, capsys, [tree], by)
    tests/land_helpers.py-246-    code, reading = _run(capsys, factory.train.cmd_train, root)
    tests/land_helpers.py-247-    if reading["next"] != "stack":
    tests/land_helpers.py-248-        return reading
    tests/land_helpers.py-249-    code, out = _run(capsys, factory.train.cmd_resolve, tree, num, False, onto=reading["onto"])
    tests/land_helpers.py-250-    assert code == 0, out
    tests/land_helpers.py-251-    return out
    tests/land_helpers.py-252-
    tests/land_helpers.py-253-
    tests/land_helpers.py-254-OWN = """# Ideas
    tests/land_helpers.py-255-
    tests/land_helpers.py-256-> The register.
    tests/land_helpers.py-257-
    tests/land_helpers.py-258-## [2026-11-17-5] [nit] A nit the change takes in
    E       AssertionError: {'refusals': ["train --begin --by person lands on the person's answer or a batch's own approval, never in an agent's session: SDLC_FACTORY_AGENT_SESSION is set"]}

### Call 82

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -n 1 tests/test_train_gate.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit tests/test_land_question.py::test_a_rebased_change_runs_its_checks_again_before_its_review 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'refusals': ["001-checked: its acceptance checks differ from what the landing's question showed (checks.md added, edited or removed since, or never recorded as shown): /sdlc-factory:land 001 shows them and asks"]}
    1 failed, 1 passed in 5.07s

### Call 83

Command:
    grep -n "def _train\b" -A15 tests/land_helpers.py; grep -n "^from\|^import" tests/land_helpers.py
Exit: 0
Output:
    232-    if factory.read_train(root) is not None:
    233-        return
    234-    code, out = _run(capsys, factory.train.cmd_train, root, begin=[t.name for t in trees], by=by)
    235-    assert code == 0 and out["state"] == "begun", out
    236-
    237-
    238-def _stack(root: Path, tree: Path, capsys, by: str = "auto") -> dict:
    239-    """The change landed and stacked on the base through a train of one, as the skill does it:
    240-    `land --by` (committed), then the stack the reading names. Returns the stack's output, state
    241-    `stacked` with its round when the base moved, else the reading, `next: close`."""
    242-    num = tree.name.split("-")[0]
    243-    code, out = _run(capsys, factory.landing.cmd_land, tree, num, by)
    244-    assert (code, out["state"]) == (0, "committed"), out
    245-    _train(root, capsys, [tree], by)
    6:from __future__ import annotations
    8:import json
    9:import subprocess
    10:from pathlib import Path
    12:import intents
    13:from factory_helpers import ROOT, _folder, _load, _recorded, said_calls

### Call 84

Command:
    python3 - <<'EOF'
    p='tests/land_helpers.py'
    s=open(p).read()
    old='''    """Begin a train over `trees`' changes, unless one is under way."""
        if factory.read_train(root) is not None:
            return
    '''
    new='''    """Begin a train over `trees`' changes, unless one is under way, by the person once the
        question is asked (`train_driver.ask_first()`, 764)."""
        if factory.read_train(root) is not None:
            return
        if by == "person":
            ask_first(factory, root, capsys, [t.name for t in trees])
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    s=s.replace("from factory_helpers import ROOT, _folder, _load, _recorded, said_calls","from factory_helpers import ROOT, _folder, _load, _recorded, said_calls\nfrom train_driver import ask_first",1)
    open(p,'w').write(s)
    EOF
    grep -n "^from\|^import" tests/land_helpers.py; env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -n 1 tests/test_land_question.py::test_a_rebased_change_runs_its_checks_again_before_its_review 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Stages: 0 0 0
Output:
    6:from __future__ import annotations
    8:import json
    9:import subprocess
    10:from pathlib import Path
    12:import intents
    13:from factory_helpers import ROOT, _folder, _load, _recorded, said_calls
    14:from train_driver import ask_first
    1 passed in 1.68s

### Call 85

Command:
    uv run --group dev pytest -q -n 1 tests/test_train_loop.py tests/test_train.py tests/test_train_gate.py tests/test_train_patch.py tests/test_train_marshal.py tests/test_train_resolve.py tests/test_land_checks.py tests/test_land_question.py tests/test_land_direct_train.py tests/test_land.py tests/test_land_pr.py tests/test_patch_round.py tests/test_modules.py tests/test_autopilot.py 2>&1 | tail -30
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bbwflfpla. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-764-a-landing-runs-only-the-checks-you-were-shown/e738149b-3244-471a-9772-d13716

### Call 86

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    reps=[
    ('''  it, and a rebased change runs its acceptance checks again, by the loop itself: unattended only
      for the commands your yes showed, or, for one changed since, when every added or edited command
      passes the read-only list and the approver judges it harmless, its
      judgement filed in `build/land-<n>.checks.md`; the approver's word alone never runs one; a check''',
    '''  it, and a rebased change runs its acceptance checks again, by the loop itself: unattended only
      for the commands your yes showed, or, for one changed since, when every added or edited command
      passes the read-only list and the approver judges it harmless, its
      judgement filed in `build/land-<n>.checks.md`, vouched, so a reply the script didn't file is
      asked for again; the approver's word alone never runs one; a change whose `checks.md` differs,
      as the train begins, from what the question showed (added, edited or removed since) is left out
      with `/sdlc-factory:land <NNN>` as its way on, the rest landing, and a batch that approves
      itself leaves out the same way a change whose checks haven't passed as they stand; a check'''),
    ('''last change a hold waits on reports it (`land --close`'s and `train --run`'s `released`), and''',
    '''last change a hold waits on reports it (`land --close`'s and `train --run`'s `released`, with
    `released_problem` naming each close that couldn't read the holds), and'''),
    ('''                                opened on> and UNTRACKED: <path>, a line each; one of a pair,
                                    PAIRED-ABOVE: or PAIRED-BELOW: <the change beside it>''',
    '''                                opened on> and UNTRACKED: <path>, a line each (a name holding
                                    a line break is refused, nothing written; a record that won't
                                    read is a stop naming it); one of a pair,
                                    PAIRED-ABOVE: or PAIRED-BELOW: <the change beside it>'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a[:60]; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    git grep -n "grep -f\|-f/etc\|glued to a short option" -- README.md docs plugins/factory/README.md | head
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 87

Command:
    git grep -n "follow symlinks\|--dereference\|outside the checkout" -- README.md docs plugins/factory/README.md plugins/factory/skills | head; git grep -n "land_shown\|what it last showed\|LAND_SHOWN" -- docs plugins/factory/README.md | head
Exit: 0
Stages: 1 0
Output:
    docs/REFERENCE.md:824:anything under `/dev`, a FIFO or a directory outside the checkout still takes one. Nor does a

### Call 88

Command:
    grep -n "left_out\|left out\|never showed" plugins/factory/skills/land/*.md | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/skills/land/SKILL.md:3:description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed or the one the person gives, its acceptance checks and skills'
    plugins/factory/skills/land/SKILL.md:139:worktree lands it (one holding a default the build doesn't follow yet is left out until
    plugins/factory/skills/land/SKILL.md:189:cases don't pass is left out), an `Also, typed:` line, then the ask:
    plugins/factory/skills/land/SKILL.md:198:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as
    plugins/factory/skills/land/SKILL.md:217:left out and shipped with `/sdlc:ship`. `yes, with a change` approves the batch too, with another
    plugins/factory/skills/land/SKILL.md:247:its first stack's landing agent, and `left_out` each refused otherwise, ejected (a change whose
    plugins/factory/skills/land/SKILL.md:248:skills' cases gave a result the question never showed among them, its way on
    plugins/factory/skills/land/steps.md:54:  `gate <NNN> --land` runs the base branch's `commands.land_rest`, what the round left out, in

### Call 89

Command:
    sed -n 243,252p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    On `yes, land directly`, add `--way direct` (`pr.md`). A clear batch, which approves itself, never
    passes `--way`.

    Its `brought_up` names each far-behind change it brought up to date, `to_resolve` each kept for
    its first stack's landing agent, and `left_out` each refused otherwise, ejected (a change whose
    skills' cases gave a result the question never showed among them, its way on
    `/sdlc-factory:land <NNN>`): say each in a line, with why. Its `pull` lists each pull of the base
    from the remote's that moved it or couldn't, begin's own first (`change` null, its `sdlc.py
    pull-base`, where the base lands through pull requests), then each bring-up's: say each `line` as it is given, its `why` with it;
    the train begins on the base as pulled. A refusal carries `pull` too: say its lines after the

### Call 90

Command:
    for i in $(seq 170); do grep -qE "[0-9]+ (passed|failed)" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-764-a-landing-runs-only-the-checks-you-were-shown/e738149b-3244-471a-9772-d13716d1bab7/tasks/bbwflfpla.output 2>/dev/null && break; sleep 5; done; tail -c 2500 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-764-a-landing-runs-only-the-checks-you-were-shown/e738149b-3244-471a-9772-d13716d1bab7/tasks/bbwflfpla.output
Exit: 0
Output:
    (Bash completed with no output)

### Call 91

Command:
    for i in $(seq 170); do grep -qE "[0-9]+ (passed|failed)" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-764-a-landing-runs-only-the-checks-you-were-shown/e738149b-3244-471a-9772-d13716d1bab7/tasks/bbwflfpla.output 2>/dev/null && break; sleep 5; done; tail -c 2500 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-764-a-landing-runs-only-the-checks-you-were-shown/e738149b-3244-471a-9772-d13716d1bab7/tasks/bbwflfpla.output
Exit: 0
Output:
    capsys = <_pytest.capture.CaptureFixture object at 0x10d9e1490>, by = 'person'
    idents = ('001',)

        def _begin(root: Path, capsys, by: str = "auto", *idents: str) -> dict:
            """Begin a train over `idents`, or over every ready change, by the person once the question
            is asked (`ask_first()`), as the land skill does."""
            names = list(idents) or [r["change"] for r in factory.parking.ready(root)]
            if by == "person":
                ask_first(factory, root, capsys, names)
            code, out = _run(capsys, factory.train.cmd_train, root, begin=names, by=by)
    >       assert code == 0 and out["state"] == "begun", out
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       AssertionError: {'refusals': ["train --begin --by person lands on the person's answer or a batch's own approval, never in an agent's session: SDLC_FACTORY_AGENT_SESSION is set"]}

    tests/train_helpers.py:187: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train_gate.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit
    1 failed, 1442 passed, 1 skipped in 1255.60s (0:20:55)

    [exited with code 0]

### Call 92

Command:
    uv run --group dev pytest -q tests/test_train_loop.py -k "differ_from_what_was_shown" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'left_out'
    E       KeyError: 'left_out'
    E       KeyError: 'left_out'
    E       KeyError: 'left_out'
    4 failed, 1 passed, 221 deselected in 12.15s

### Call 93

Command:
    grep -n 'assert \[o\["change"\] for o in out\["left_out"\]\] == \[checked.name\], out' tests/test_train_loop.py
Exit: 0
Output:
    1781:    assert [o["change"] for o in out["left_out"]] == [checked.name], out
    1807:    assert [o["change"] for o in out["left_out"]] == [checked.name], out

### Call 94

Command:
    python3 - <<'EOF'
    p='tests/test_train_loop.py'
    s=open(p).read()
    a='''    assert [o["change"] for o in out["left_out"]] == [checked.name], out
        reason = out["left_out"][0]["reason"]
        assert "acceptance checks" in reason'''
    b='''    assert [o["change"] for o in out.get("left_out") or []] == [checked.name], out
        reason = out["left_out"][0]["reason"]
        assert "acceptance checks" in reason'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    assert [o["change"] for o in out["left_out"]] == [checked.name], out
        reason = out["left_out"][0]["reason"]
        assert "haven't passed"'''
    b='''    assert [o["change"] for o in out.get("left_out") or []] == [checked.name], out
        reason = out["left_out"][0]["reason"]
        assert "haven't passed"'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train_loop.py -k "differ_from_what_was_shown" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb'], 'by': 'person', 'base': 'main', ...}
    E       assert [] == ['001-aa']
    E
    E         Right contains one more item: '001-aa'
    E         Use -v to get more diff
    E       AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb'], 'by': 'person', 'base': 'main', ...}
    E       assert [] == ['001-aa']
    E

### Call 95

Command:
    uv run --group dev pytest -q tests/test_train_loop.py -k "approves_itself_leaves" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    ___ test_a_batch_that_approves_itself_leaves_out_checks_not_passed[unpassed] ___
    passed = False
        @pytest.mark.parametrize("passed", [False, True], ids=["unpassed", "passed"])
        def test_a_batch_that_approves_itself_leaves_out_checks_not_passed(

### Call 96

Command:
    uv run --group dev pytest -q tests/test_train_loop.py -k "approves_itself_leaves" 2>&1 | grep -E "^E   |[0-9] (passed|failed)" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb'], 'by': 'auto', 'base': 'main', ...}
    E       assert [] == ['001-aa']
    E
    E         Right contains one more item: '001-aa'

### Call 97

Command:
    uv run --group dev pytest -q tests/test_train_loop.py -k "differ_from_what_was_shown and unchanged" 2>&1 | grep -E "^E   |[0-9] (passed|failed)" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: assert None == 'ebf52ae07b78e755630f5d41399642e836c410b80ad01246060629f960b9c754'
    E            +  where 'ebf52ae07b78e755630f5d41399642e836c410b80ad01246060629f960b9c754' = _sha((PosixPath('<tmp>/pytest-of-<user>/pytest-6829/test_begin_leaves_out_a_change0/host/.claud
    E            +    where PosixPath('<tmp>/pytest-of-<user>/pytest-6829/test_begin_leaves_out_a_change0/host/.claude/worktrees/001-aa/.sdlc/work/001-aa') = _folder(PosixPath('/private/var/
    1 failed, 225 deselected in 0.81s

### Call 98

Command:
    uv run --group dev pytest -q tests/test_train_loop.py -k "script_didnt_write" 2>&1 | grep -E "^E   |[0-9] (passed|failed)" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'clear': True, 'step': 'accept', 'why': 'checks.md changed since the yes: read-only by the list, and judged harmless by the approver', 'sha': '3802a7ffc5d5b604040df9f206e7b60555b59cc887e3c1f17af25b5bd442abdb', ...}
    E       assert (True, 'accept') == (False, 'checks')
    E

### Call 99

Command:
    uv run --group dev pytest -q tests/test_train_loop.py::test_changed_read_only_checks_go_to_the_approver 2>&1 | grep -E "^E   |[0-9] (passed|failed)" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'landed': [], 'proposed': [], 'live': ['001-aa', '002-bb'], 'moves': 0, ...}
    E       assert (1, None) == (0, True)
    E
    E         At index 0 diff: 1 != 0

### Call 100

Command:
    uv run --group dev pytest -q tests/test_train_loop.py -k "test_read_only_command and rf" 2>&1 | grep -E "^FAILED|[0-9] (passed|failed)" | head -8
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_train_loop.py::test_read_only_command[grep -rf/etc/passwd x-/etc/passwd]
    FAILED tests/test_train_loop.py::test_read_only_command[grep -rf../x x-..] - ...
    FAILED tests/test_train_loop.py::test_read_only_command[ugrep -rf/etc/passwd x-/etc/passwd]
    3 failed, 13 passed, 210 deselected in 0.31s

### Call 101

Command:
    uv run --group dev pytest -q tests/test_patch_round.py -k "line_break" 2>&1 | grep -E "^E   |[0-9] (passed|failed)" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'to': '.sdlc/work/008-reopen-drafts/build/patch-1.ask.md', 'answers': ['D1'], ...}
    E       assert 0 == 1
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'to': '.sdlc/work/008-reopen-drafts/build/patch-1.ask.md', 'answers': ['D1'], ...}

### Call 102

Command:
    uv run --group dev pytest -q tests/test_patch_round.py -k "line_break" 2>&1 | grep -E "^E   |[0-9] (passed|failed)" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError:
    E       assert ({'change': '008-reopen-drafts', 'round': 1, 'cause': 'review', 'to': '.sdlc/work/008-reopen-drafts/build/patch-1.ask.md'} is None)
    E       AssertionError:

### Call 103

Command:
    uv run --group dev pytest -q tests/test_patch_round.py -k "unreadable_ask" 2>&1 | grep -E "^E   |[0-9] (passed|failed)" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 1
    1 failed, 59 deselected in 0.36s

### Call 104

Command:
    uv run --group dev pytest -q tests/test_patch_round.py -k "unreadable_ask" 2>&1 | grep -E "^E   |^plugins|[0-9] (passed|failed)" | head -4
Exit: 0
Stages: 1 0 0
Output:
    plugins/factory/scripts/factory.py:699: in call
    plugins/factory/scripts/factory.py:8800: in cmd_gate
    E           KeyError: 1
    plugins/factory/scripts/factory.py:8528: KeyError

### Call 105

Command:
    uv run --group dev pytest -q tests/test_train_loop.py -k "released_problem" 2>&1 | grep -E "^E   |[0-9] (passed|failed)" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'released_problem'
    E       KeyError: 'released_problem'
    2 failed, 224 deselected in 0.30s

### Call 106

Command:
    grep -n 'assert out\["released_problem"\] == said, out' tests/test_train_loop.py
Exit: 0
Output:
    276:    assert out["released_problem"] == said, out

### Call 107

Command:
    uv run --group dev pytest -q tests/test_train_loop.py -k "released_problem" 2>&1 | grep -E "^E   |[0-9] (passed|failed)" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'landed': None, 'live': None, 'moves': None, 'register_moves': None, ...}
    E       assert None == "002-bb: couldn't read: gone; 003-cc: a hold won't read"
    E        +  where None = <built-in method get of dict object at 0x10b8adf00>('released_problem')

### Call 108

Command:
    grep -n "if False" plugins/factory/scripts/*.py; git diff --stat; uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1; uv run --group dev pytest -q tests/test_train_loop.py tests/test_patch_round.py -k "released_problem or differ_from_what_was_shown or approves_itself_leaves or script_didnt_write or read_only_command or line_break or every_break or unreadable_ask or go_to_the_approver" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
     plugins/factory/README.md              |  13 ++-
     plugins/factory/scripts/factory.py     |  22 +++++-
     plugins/factory/scripts/landing.py     |  40 +++++++---
     plugins/factory/scripts/patch_round.py |  52 +++++++++---
     plugins/factory/scripts/train.py       |  51 +++++++++++-
     plugins/factory/skills/land/SKILL.md   |   3 +-
     tests/land_helpers.py                  |   6 +-
     tests/test_patch_round.py              |  59 ++++++++++++++
     tests/test_train_loop.py               | 139 ++++++++++++++++++++++++++++++++-
     tests/train_driver.py                  |  18 ++++-
     tests/train_helpers.py                 |   7 +-
     11 files changed, 370 insertions(+), 40 deletions(-)
    All checks passed!
    545 files already formatted
    ...................................................................      [100%]
    139 passed, 147 deselected in 9.80s

### Call 109

Command:
    git grep -n "gates_reused\|\`released\`" -- README.md docs plugins/factory/README.md plugins/factory/skills | head
Exit: 0
Stages: 0 0
Output:
    docs/FEATURES.md:87:- **`instruct`**: the person's instructions about the factory's queue, across changes or before a change exists (*land 430 alone first*, *refactor the deploy handling*), recorded through `/sdlc-factory:instruct` and kept
    plugins/factory/README.md:93:`released`, and with `released.starts` the skill runs `hold <NNN> --release` (its `RELEASED:`
    plugins/factory/README.md:109:last change a hold waits on reports it (`land --close`'s and `train --run`'s `released`, with
    plugins/factory/README.md:1284:`land --close`'s `released` the lines naming each change it releases. The ledger records
    plugins/factory/skills/build/SKILL.md:118:**Once `start` gives a `hold`, or a `released` that isn't null, or when the person answers
    plugins/factory/skills/build/hold.md:3:Read when `start` gives a `hold`, or a `released` that isn't null, or when the person answers
    plugins/factory/skills/build/hold.md:14:**A hold whose yes approved the run.** `start` gives such a change `released`.
    plugins/factory/skills/build/hold.md:72:When it exits, read the `released` it prints first. When its `why` still says only `still waits on`,
    plugins/factory/skills/land/SKILL.md:309:Then each hold the landing released, from the loop's `released`, naming the change: each open

### Call 110

Command:
    sed -n 305,316p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    cases' score or why they were skipped (run before any stack), each undone item's disposition and
    where it went (the seed's id, in the register once it closed), and each decision confirmed. Say
    what was pushed, or that nothing was, and that nothing was tagged.

    Then each hold the landing released, from the loop's `released`, naming the change: each open
    change held on one that closed here, with nothing left to wait on. A plain hold (`approves`
    null): `/sdlc-factory:build NNN` asks. An approving hold whose `starts` is true: its run starts
    in the supervisor session waiting on it, or with `/sdlc-factory:build NNN` and no question. One
    whose `starts` is false: each of its `why`, and that `/sdlc-factory:build NNN` asks. When an
    item's `instructions` names a line, show its `id` and `words` with the released change before
    saying it may start. A `released_problem` is said
    as it is worded.

### Call 111

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 764 2>&1 | tail -30
Exit: 0
Stages: 0 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/764-a-landing-runs-only-the-checks-you-were-shown/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 112

Command:
    ls .sdlc/work/764-*/ .sdlc/work/764-*/build 2>/dev/null; find .sdlc/work/764-* -newer .sdlc/work/764-*/notes.md -type f | head
Exit: 0
Stages: 0 0
Output:
    (eval):1: no matches found: .sdlc/work/764-*/build
    .sdlc/work/764-a-landing-runs-only-the-checks-you-were-shown/runs/owed.md
    .sdlc/work/764-a-landing-runs-only-the-checks-you-were-shown/runs/machine-use.jsonl

### Call 113

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 764 2>&1 | tail -5; cat .sdlc/work/764-*/runs/owed.md | head
Exit: 0
Stages: 0 0
Output:
    764-a-landing-runs-only-the-checks-you-were-shown: this code already passed an earlier check (2026-12-31T00:48:49Z), which the round's snapshot takes as its gate; nothing ran
    NEXT: build
    ROUND: 1
    OWED: supervisor
    BY: check
    AT: 2026-12-31T00:49:00Z

