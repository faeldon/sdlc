# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c90e4441-e895-41bd-b740-d9fc688df547
Task: build

### Call 1

Command:
    ls .sdlc/work/442-split-the-factorys-questions-by-role-and-reason/ && cat .sdlc/work/442-split-the-factorys-questions-by-role-and-reason/*.md && git status --short && git log --oneline -3
Exit: 75
Output:
    442-split-the-factorys-questions-by-role-and-reason: the machine's slots stayed short for 301s, so the command didn't run

### Call 2

Command:
    cat .sdlc/work/442-split-the-factorys-questions-by-role-and-reason/*.md
Exit: 0
Output:
    - **A free-text reason.** It would split into as many kinds as there are questions. Unknown words collapse to `other`, as unknown mend causes do (290).
    - **Requiring a reason, mending a reply without one.** A reason decides nothing, and a mend costs a session and the run's one mend a round. Absent means `unknown`.
    - **Reading reasons from the committed replies instead of the ledger.** Core would have to repeat `decisions`' matching of a raise to its line (text, first line, alternatives, supersedes, re-raises), a second copy of judgment the factory ow
    - **The subtraction: replacing `asked`'s blocking/default/look kinds with the new splits.** The kinds are read by the report, the scorecard headline and past reports' comparisons. The splits sit beside them over the same questions, so nothi
    - **A reason for looks.** The approver's `- ESCALATED: look:` line has no slot for one, and adding a slot is a change to the approver's contract that this intent doesn't ask for. The kind stands for the reason: `look`.

    ## Verification

    - `./check.sh`: ruff, the format check, the whole suite and `claude plugin validate --strict`, all green.
    - `uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_retro.py tests/test_modules.py tests/test_supervisor.py tests/test_skills.py -n auto --dist worksteal`: green, the new tests among them.
    - `uv run --quiet --script scripts/sdlc.py retro --json`, run from the change's checkout. Healthy output shows:
      - `autonomy.asked.questions` equal to `blocking + default + look`;
      - `by_role`, `by_round` and `by_reason` each summing to it;
      - `by_reason` all `unknown` or `look`, since no ledger in history carries a reason yet;
      - every other `autonomy` value equal to the same command's output on the base branch.
    - The report's `## Autonomy` shows the new line after *Questions answered*.
    - The `checks.md` section *Reasons are taught and described* passes.
    - The person's (no requirement's check): once a few factory changes have landed after this one, read the next retrospective and see whether most questions carry a reason other than `unknown`. That is the intent's Moves O6. If agents rarely

    Boundaries: the change always keeps a reasonless line's bytes, and every reader's output on an old ledger, exactly as today. It asks first before changing the approver's contract to give looks a reason. It never lets a reason reach a stop,

### Call 3

Command:
    git status --short; git log --oneline -2; F=plugins/factory/scripts/factory.py; wc -l $F scripts/factory_records.py scripts/retro.py; grep -n "RAISED_RE\|LEDGER_RE\|def raised_decisions\|def raised_findings\|def cmd_decisions\|def fill\|def sub_text\|def sub_lines\|def read_ledger\|def question_lines\|def read_instructions\|RECORD_NAMES" $F scripts/factory_records.py tests/test_modules.py | head -60
Exit: 75
Output:
    442-split-the-factorys-questions-by-role-and-reason: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 4

Command:
    F=plugins/factory/scripts/factory.py; grep -n "RAISED_RE\|LEDGER_RE\|def raised_decisions\|def raised_findings\|def cmd_decisions\|def fill\|def sub_text\|def sub_lines\|def read_ledger\|def question_lines\|def read_instructions\|RECORD_NAMES" $F scripts/factory_records.py tests/test_modules.py | head -60
Exit: 0
Output:
    plugins/factory/scripts/factory.py:3647:            m = LEDGER_RE.match(line)
    plugins/factory/scripts/factory.py:3903:        m = LEDGER_RE.match(line)
    plugins/factory/scripts/factory.py:7448:            m = LEDGER_RE.match(line)
    plugins/factory/scripts/factory.py:7500:def read_instructions(text: str) -> tuple[list[dict], list[str]]:
    plugins/factory/scripts/factory.py:8224:# ledger entry (`LEDGER_RE` reads `D` lines alone), and never on a command line.
    scripts/factory_records.py:85:LEDGER_RE = re.compile(
    scripts/factory_records.py:399:def read_instructions(text: str) -> tuple[list[dict], list[str]]:
    scripts/factory_records.py:754:        m = LEDGER_RE.match(line)
    scripts/factory_records.py:792:def sub_lines(lines: list[str]) -> tuple[list[dict], str | None]:
    scripts/factory_records.py:825:        m = LEDGER_RE.match(line)
    scripts/factory_records.py:853:        for m in map(LEDGER_RE.match, text.splitlines())
    scripts/factory_records.py:963:        m = LEDGER_RE.match(line)
    scripts/factory_records.py:1162:    entries = [e for e in map(LEDGER_RE.match, ledger.splitlines()) if e]
    scripts/factory_records.py:1215:    for e in filter(None, map(LEDGER_RE.match, (show(LEDGER_FILE) or "").splitlines())):
    tests/test_modules.py:1349:RECORD_NAMES = {
    tests/test_modules.py:1351:    "VERDICT_RE", "DECISION_RE", "CHANGE_RE", "LEDGER_RE", "REASON_RE", "LOOK_SOURCE_RE",
    tests/test_modules.py:1423:        "VERDICT_RE", "DECISION_RE", "CHANGE_RE", "LEDGER_RE", "REASON_RE", "LOOK_SOURCE_RE",
    tests/test_modules.py:1576:    assert not RECORD_NAMES - defined, f"the module lacks {sorted(RECORD_NAMES - defined)}"
    tests/test_modules.py:1578:        left = (RECORD_NAMES | OLD_NAMES) & _defined(_tree(path))
    tests/test_modules.py:1802:    assert {"LEDGER_RE", "STOPPED", "LAND_STEPS", "NO_DECISION", "REVIEWERS", "RENAMED",

### Call 5

Command:
    F=plugins/factory/scripts/factory.py; sed -n 430,470p $F; sed -n 3150,3300p $F
Exit: 0
Output:
        (`question_lines()`), up to the next raised line."""
        found = []
        for path, source in _reply_sources(folder):
            lines = [unwrapped(x) for x in path.read_text(encoding="utf-8").splitlines()]
            for i, line in enumerate(lines):
                m = FINDING_RE.match(line)
                if not m:
                    continue
                rest = lines[i + 1 :]
                stop = next(
                    (j for j, x in enumerate(rest) if FINDING_RE.match(x) or RAISED_RE.match(x)),
                    len(rest),
                )
                more, _ = question_lines(line, rest[:stop])
                found.append((source, " ".join([m.group(1), *more])))
        return found


    def unwrapped(line: str) -> str:
        """`line` with the one pair of backticks `WRAPPED_RE` finds taken off, the backticks inside it

### Call 6

Command:
    F=plugins/factory/scripts/factory.py; grep -rn "raised_decisions(" plugins scripts tests | grep -v "def raised"; sed -n 3506,3720p $F
Exit: 75
Output:
    442-split-the-factorys-questions-by-role-and-reason: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 7

Command:
    grep -rn "raised_decisions(" plugins scripts tests | grep -v "def raised"
Exit: 0
Output:
    plugins/factory/scripts/run_state.py:451:    for where, kind, text, options, why, first in factory.raised_decisions(folder):
    plugins/factory/scripts/factory.py:3279:    `raised_decisions()` reads, oldest first, as (source, text): a line in one pair of backticks
    plugins/factory/scripts/factory.py:3515:    before a question's continuation was read, `raised_decisions()`), or, when it has two options or
    plugins/factory/scripts/factory.py:3550:    for source, kind, raised, options, why, first in raised_decisions(folder):
    tests/test_evidence_record.py:630:            factory.raised_decisions(folder),

### Call 8

Command:
    sed -n 440,465p plugins/factory/scripts/run_state.py; sed -n 615,640p tests/test_evidence_record.py; grep -n "QUESTION_REASON\|REASON_RE\b" plugins/factory/scripts/factory.py scripts/factory_records.py | head; sed -n 1340,1440p tests/test_modules.py
Exit: 0
Output:
    OLD_NAMES = {
        *(f"FACTORY_{n}" for n in (
            "VERDICT_RE", "DECISION_RE", "CHANGE_RE", "LEDGER_RE", "REASON_RE", "LOOK_SOURCE_RE",
            "KEPT_RE", "DROPPED_RE", "STOPPED_RE", "NEXT_RE", "PROBLEM_RE", "STEP_RE", "AFTER_RE",
            "ROUND_RE", "UPGRADED_FILE_RE", "GATE_FAIL_RE", "REASON_KINDS", "DECIDED", "SETTLED",
            "STOPPED", "STEP", "LAND_STEP", "LAND_STOPS", "LAND_STEPS", "AGENT_TIMEOUT",
            "RECONSIDER",
        )),
        "_factory_opening", "factory_stop", "factory_land_stop", "factory_landing",
        "factory_first_build", "factory_upgraded_build", "factory_newest_round", "factory_reasons",
        "factory_reading", "_gate_attempts", "_hand_placeholders", "_hand_login", "_hand_terms",
        "HAND_DEFUSE", "HAND_TERMS_FILE", "REVIEWER_ROLES", "_factory", "_reviewed", "_timed_rows",
        "_land_sinces",
    }  # fmt: skip

    # R4: core's own rules over the records, and the copies of what isn't a run's record.
    CONSUMER_NAMES = {
        "needs_of", "column", "seen_stage", "answered", "decide_step", "touched_paths", "BY_STAGE",
        "FACTORY_STOP_NEEDS", "hand_gate", "hand_build", "cmd_gate", "GATE_TIMEOUT", "GATE_TAIL",
        "SLOT_NAME", "_try_lock", "_machine_at", "FACTORY_CONFIG", "_ui_at", "_current_shots",

### Call 9

Command:
    grep -n "def autonomy_counts\|def run_counts\|def open_ledger\|def confirmed_defaults\|def _stop_order\|def _autonomy\|def _stops_by\|INSIGHT_PILLARS =" plugins/factory/scripts/*.py scripts/*.py; sed -n 1540,1620p tests/test_modules.py
Exit: 0
Output:
    # 287 R7: a seed folder's names, which only the module spells: a string naming the folder or its
    # `entry.md`, and a path joined with any of the three. A bare `"seeds"` or `"opened"` is a word
    # core uses for its own (a dict key), so only a path join with one counts.
    SEED_NAMES = ("seeds/", "entry.md")
    SEED_PARTS = ("seeds", "entry.md", "opened")


    def _names_a_seed_file(source: str) -> list[str]:
        """R7's checker: each string literal in `source`, outside a docstring and holding no
        whitespace, that names SEED_NAMES, and each path joined with one of SEED_PARTS."""
        tree = ast.parse(source)
        hits = [
            f"line {node.lineno}: {node.value!r}"
            for node in _strings(tree)
            if not any(ch.isspace() for ch in node.value)
            and any(name in node.value for name in SEED_NAMES)
        ]
        hits += [

### Call 10

Command:
    sed -n 1780,1830p tests/test_modules.py; grep -n "INSTRUCTION_TEXTS\|def test_the_instruction_readers_are_the_factorys\|def test_.*copies.*same\|def test_.*pinned" tests/test_modules.py | head
Exit: 0
Output:
        }
        park = {"PARKED", "PARKED_RE", "RESOURCE_RE", "HOLDER_RE", "RETRY_RE", "DEADLINE_RE",
                "ATTEMPTS_RE", "NOTE_RE", "CONTROL_RE"}  # fmt: skip
        assert park <= shared, f"no longer pinned: {sorted(park - shared)}"


    def test_the_hold_records_names_stay_pinned() -> None:
        """338 R4: the hold record's names stay among those `test_every_shared_name_is_the_factorys`
        compares, so none of `factory_records.py`'s copies drops out of its pin."""
        records = _load("factory_records_hold_pins", RECORDS_PY)
    1669:def test_the_seed_reader_is_a_pinned_copy(tmp_path) -> None:
    1737:INSTRUCTION_TEXTS = [
    1755:@pytest.mark.parametrize("text", INSTRUCTION_TEXTS)
    1756:def test_the_instruction_readers_are_the_factorys(text) -> None:
    1812:def test_the_park_records_names_stay_pinned() -> None:
    1827:def test_the_hold_records_names_stay_pinned() -> None:
    1841:def test_the_stall_records_names_stay_pinned() -> None:
    1871:def test_the_machine_records_names_stay_pinned(tmp_path) -> None:
    1909:def test_the_ready_wait_records_names_stay_pinned() -> None:
    2097:def test_preview_cut_is_a_pinned_copy() -> None:

### Call 11

Command:
    grep -n "not a line or close row\|^def test_.*problem\|^from\|^import\|^def _\|^[A-Z_]* = " tests/test_supervisor.py | head -40; sed -n 7500,7525p plugins/factory/scripts/factory.py
Exit: 0
Output:
                continue
            try:
                row = json.loads(raw)
            except ValueError:
                problems.append(f"line {n}: not JSON")
                continue
            kind = row.get("kind") if isinstance(row, dict) else None
            need = {"line": INSTRUCTION_LINE_KEYS, "close": ("id", "at", "by", "why")}.get(kind)
            if need is None or any(k not in row for k in need) or not (
                isinstance(row["id"], str) and INSTRUCTION_ID_RE.match(row["id"])
            ):  # fmt: skip
                problems.append(f"line {n}: not a line or close row")
                continue
            rows.append(row)
        return rows, problems


    def _names_closed(ident: str, names: list[str]) -> bool:
        """Whether change number `ident` is one of `names`, change folders, by number."""
        return any((m := re.match(r"^(\d+)-", n)) and int(m.group(1)) == int(ident) for n in names)

### Call 12

Command:
    ls tests | grep -i "decision\|retro"; grep -n "^def \|^from\|^import\|^[A-Z_]* = " tests/test_factory_decisions.py | head -60
Exit: 0
Output:
    615:def test_a_change_closing_nothing_records_nothing(tmp_path, capsys) -> None:
    626:def test_an_agent_run_records_closes_without_start(tmp_path, capsys, claude) -> None:
    637:def test_a_confirmed_default_on_a_plain_change_is_done(tmp_path, capsys) -> None:
    644:def test_a_second_uncarried_ready_is_a_reask(tmp_path, capsys, claude, monkeypatch) -> None:
    660:def test_confirm_on_an_escalate_still_needs_deciding(tmp_path, capsys) -> None:
    677:def test_decide_answers_a_ready_changes_carried_defaults(tmp_path, capsys, answer) -> None:
    704:def _weighed(tmp_path: Path, capsys, stage: str = "test") -> Path:
    719:def _tree_bytes(root: Path) -> dict[str, bytes]:
    725:def test_ask_lists_open_items_with_their_background_and_writes_nothing(tmp_path, capsys) -> None:
    757:def test_ask_refuses_a_change_not_at_test(tmp_path, capsys, stage) -> None:
    764:def _answer(root: Path, ident: str, answer: str) -> None:
    774:def test_ask_says_rebuild_when_an_answer_overturns_a_default(tmp_path, capsys) -> None:
    790:def test_ask_says_ship_when_every_default_is_kept(tmp_path, capsys) -> None:
    805:def _reviewer_default(tmp_path: Path, capsys) -> Path:
    819:def test_ask_says_rebuild_for_a_reviewer_s_default_never_built(tmp_path, capsys) -> None:
    862:def test_ask_says_ship_once_a_later_builder_report_built_it(tmp_path, capsys, rnd, line, then):
    878:def _tree(root: Path) -> dict[str, bytes]:
    886:def _stage_of(root: Path) -> str:
    892:def test_start_takes_back_an_escalated_change(tmp_path, capsys, tier) -> None:
    906:def test_start_refuses_a_ready_or_unreadable_test_change(tmp_path, capsys) -> None:

### Call 13

Command:
    grep -n "AUTOPILOT_LEDGER\|def test_autonomy_counts\|def test_retro_says_what_autonomy\|def test_retro_autonomy\|def test_autonomy_text\|def _autonomy\|autonomy_counts" tests/test_retro.py | head -40
Exit: 0
Output:
    3816:    counts = fr.autonomy_counts(*_run(files))
    3819:    plain = fr.autonomy_counts(*_run({"decision.md": READY, "decisions.md": AUTOPILOT_LEDGER}))
    3823:def test_autonomy_counts_tell_a_landing_mend_from_a_build_mend() -> None:
    3828:    assert sdlc.factory_records.autonomy_counts(*_run(files))["mends"] == {"build": 2, "landing": 1}
    3829:    plain = sdlc.factory_records.autonomy_counts(*_run({"decision.md": READY}))
    3833:def test_autonomy_counts_read_each_mend_cause() -> None:
    3840:    counts = fr.autonomy_counts(*_run(before))
    3849:    counts = fr.autonomy_counts(*_run(mixed))
    3853:    plain = fr.autonomy_counts(*_run({"decision.md": READY}))
    4046:def _autonomy(root: Path) -> dict:
    4050:def test_retro_autonomy_leaves_hand_built_changes_out(tmp_path: Path) -> None:
    4085:    counts = sdlc.factory_records.autonomy_counts(*_run({"decision.md": READY,
    4091:def test_retro_autonomy_counts_autopilot_overturns(tmp_path: Path) -> None:
    4125:def test_autonomy_text_names_autopilot_overturns() -> None:
    4157:def test_retro_autonomy_counts_auto_landed_from_the_change_commit(tmp_path: Path) -> None:
    4185:def test_retro_autonomy_names_stops_by_cause(tmp_path: Path) -> None:
    4204:def test_autonomy_text_names_stops_by_cause() -> None:
    4235:def test_retro_autonomy_rates_kept_defaults_without_the_landings_yes(tmp_path: Path) -> None:
    4259:def test_retro_autonomy_says_a_decision_it_cannot_read(tmp_path: Path) -> None:
    4273:def test_retro_says_what_autonomy_cannot_count(tmp_path: Path) -> None:

### Call 14

Command:
    grep -n "def cmd_answer\|def _tick\|def tick_confirmed\|--confirmed" plugins/factory/scripts/factory.py scripts/sdlc.py | head; grep -n "D[0-9]* (builder round\|DECISION: \[" plugins/factory/README.md | head; grep -ln "DECISION: \[" plugins/factory/agents/*.md
Exit: 0
Output:
    plugins/factory/scripts/factory.py:3873:def cmd_answer(root: Path, ident: str, decision: str, by: str) -> int:
    plugins/factory/scripts/factory.py:5983:def _ticket_alive(lock: Path) -> bool:
    scripts/sdlc.py:4055:def _ticket_alive(lock: Path) -> bool:
    scripts/sdlc.py:5665:            f"⚠  {path.name}: --confirmed {', '.join(bad)}: not an open default in its {name}, "
    scripts/sdlc.py:5680:        + "   Answer each: a default the yes confirmed as shown goes in --confirmed; one the "
    scripts/sdlc.py:5688:def _tick_confirmed(path: Path, ledger: dict, confirmed: list[str]) -> None:
    scripts/sdlc.py:6006:        "--confirmed",
    678:raises it instead of guessing: `- DECISION: [blocking] ...` or `- DECISION: [default] ...`, with the
    683:- DECISION: [default] Page the drafts list at 50?
    713:  one names it, `- DECISION: [default] (supersedes D2) ...`, and the ledger ticks D2 `→ superseded
    plugins/factory/agents/builder.md
    plugins/factory/agents/reviewer-behaviour.md
    plugins/factory/agents/reviewer-code.md
    plugins/factory/agents/reviewer-docs.md
    plugins/factory/agents/reviewer-security.md
    plugins/factory/agents/reviewer-test.md
    plugins/factory/agents/reviewer-ui.md
    plugins/factory/agents/reviewer-ux.md

### Call 15

Command:
    grep -rn "cmd_answer(\|_tick_confirmed\|confirmed=" tests/*.py | head -8; grep -n "def by_refusal\|def autopilot_running" plugins/factory/scripts/factory.py
Exit: 0
Output:
    tests/test_archive.py:100:    return sdlc.cmd_ship(root, ident, add=sdlc._own_untracked(tree, folder)[1], confirmed=confirmed)
    tests/test_autopilot.py:85:        ("answer", lambda: factory.cmd_answer(root, "008", "D1", "autopilot")),
    tests/test_autopilot.py:1455:    """228 R5: `cmd_answer()` and `cmd_decisions()` rewrite `decisions.md` with no lock, safe
    tests/test_ship_ledger.py:108:    assert sdlc.cmd_ship(root, "001", confirmed=["D1"]) == 1
    tests/test_ship_ledger.py:120:    assert sdlc.cmd_ship(root, "001", confirmed=["D1"]) == 0, capsys.readouterr().err
    tests/test_ship_ledger.py:131:    assert sdlc.cmd_ship(root, "001", confirmed=["D1"]) == 1
    tests/test_ship_ledger.py:141:    assert sdlc.cmd_ship(root, "001", confirmed=["D1", "D3"]) == 0, capsys.readouterr().err
    tests/test_ship_ledger.py:173:    assert sdlc.cmd_ship(root, "001", confirmed=named) == 1
    6121:def autopilot_running(root: Path) -> bool:
    6144:def by_refusal(root: Path, by: str | None) -> str | None:

### Call 16

Command:
    grep -n "autopilot_running\|def _answer\|cmd_answer" tests/test_autopilot.py | head -8; grep -rn "def autopilot_answer" plugins/factory/scripts/*.py
Exit: 0
Output:
    85:        ("answer", lambda: factory.cmd_answer(root, "008", "D1", "autopilot")),
    145:    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    152:        code, out = _run(capsys, factory.cmd_answer, root, "008", ident, "autopilot")
    154:    code, out = _run(capsys, factory.cmd_answer, root, "008", "D4", "autopilot")
    156:    code, out = _run(capsys, factory.cmd_answer, root, "008", "D5", "autopilot")
    158:    code, out = _run(capsys, factory.cmd_answer, root, "008", "D6", "autopilot")
    905:            return _quiet(factory.cmd_answer, cwd, num, argv[2], "autopilot")[1]
    1455:    """228 R5: `cmd_answer()` and `cmd_decisions()` rewrite `decisions.md` with no lock, safe
    plugins/factory/scripts/factory.py:3851:def autopilot_answer(entry: dict) -> tuple[str | None, str | None]:

### Call 17

Command:
    grep -n "^def _change\|^def _build_report\|^def _round\|^def _verdicts\|^def _review\|^def _run\b\|^def _run(" tests/factory_helpers.py; sed -n 381,420p tests/test_factory_decisions.py; sed -n 3851,3872p plugins/factory/scripts/factory.py
Exit: 0
Output:
        default (`KEPT_ANSWER`), a look `LOOK_SEEN`, a blocking line the first `- OPTION:` its raiser
        gave, its recommendation. A blocking line with none, or whose first is `upgrade to Tier 2`
        (216 R18) or `move R<n> to Verification` (241 R15), is the person's."""
        if entry["kind"] == "default":
            return KEPT_ANSWER, None
        if entry["kind"] == "look":
            return LOOK_SEEN, None
        if entry["kind"] == "finding":
            return None, AUTOPILOT_FINDINGS
        if not entry["options"]:
            return None, f"{entry['id']} is blocking with no option recommended: it is the person's"
        answer = entry["options"][0]["option"]
        if UPGRADE_ANSWER_RE.match(answer):
            return None, AUTOPILOT_UPGRADES
        if MOVE_ANSWER_RE.match(answer):
            return None, AUTOPILOT_MOVES
        return answer, None


    @memo_call

### Call 18

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_factory_decisions.py -k "reason" 2>&1 | tail -30
Exit: 0
Output:
    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
    =========================== short test summary info ============================
    FAILED tests/test_factory_decisions.py::test_a_raised_decision_reads_its_reason_in_every_shape[[blocking]-blocking-None]
    FAILED tests/test_factory_decisions.py::test_a_raised_decision_reads_its_reason_in_every_shape[[blocking: spec]-blocking-spec]
    FAILED tests/test_factory_decisions.py::test_a_raised_decision_reads_its_reason_in_every_shape[[blocking:spec]-blocking-spec]
    FAILED tests/test_factory_decisions.py::test_a_raised_decision_reads_its_reason_in_every_shape[[blocking :  Spec ]-blocking-spec]
    FAILED tests/test_factory_decisions.py::test_a_raised_decision_reads_its_reason_in_every_shape[[blocking: spec gap]-blocking-other]
    FAILED tests/test_factory_decisions.py::test_a_raised_decision_reads_its_reason_in_every_shape[[blocking: ]-blocking-None]
    FAILED tests/test_factory_decisions.py::test_a_raised_decision_reads_its_reason_in_every_shape[[default: POLICY]-default-policy]
    FAILED tests/test_factory_decisions.py::test_a_raised_decision_reads_its_reason_in_every_shape[[default] (supersedes D1)-default-None]
    FAILED tests/test_factory_decisions.py::test_a_raised_decision_reads_its_reason_in_every_shape[[default: scope] (supersedes D1)-default-scope]
    FAILED tests/test_factory_decisions.py::test_a_raised_decision_reads_its_reason_in_every_shape[[default:version] (supersedes D1)-default-version]
    FAILED tests/test_factory_decisions.py::test_a_raised_decision_reads_its_reason_in_every_shape[[default: spec gap] (supersedes D1)-default-other]
    FAILED tests/test_factory_decisions.py::test_a_raised_decision_reads_its_reason_in_every_shape[[default: ] (supersedes D1)-default-None]
    FAILED tests/test_factory_decisions.py::test_a_reason_is_filed_last_under_its_line
    FAILED tests/test_factory_decisions.py::test_a_reason_is_filed_once_and_options_fill_above_it
    FAILED tests/test_factory_decisions.py::test_every_ledger_reader_ignores_a_reason_line[open_ledger]
    FAILED tests/test_factory_decisions.py::test_a_tick_keeps_the_reason_under_its_line
    FAILED tests/test_factory_decisions.py::test_a_reason_changes_no_stop_hold_or_signal
    17 failed, 13 passed in 4.58s

### Call 19

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_factory_decisions.py::test_every_ledger_reader_ignores_a_reason_line[open_ledger]" 2>&1 | grep -E "^E" | head -20
Exit: 0
Output:
    E       assert {'assumed': [...nswer first']} == {'assumed': [...nswer first']}
    E
    E         Omitting 2 identical items, use -vv to show
    E         Differing items:
    E         {'problems': ["D4 (builder round 1, blocking) is still open at decisions.md:12: ship's yes can't answer it; it needs the person's answer first"]} != {'problems': ["D4 (builder round 1, blocking) is still open at decisions.md:9: sh
    E         Use -v to get more diff

### Call 20

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_factory_decisions.py -k "reason" 2>&1 | grep -E "^E|passed|failed" | head -30
Exit: 75
Output:
    442-split-the-factorys-questions-by-role-and-reason: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 21

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_factory_decisions.py -k "reason" 2>&1 | grep -E "^E|passed|failed" | head -30
Exit: 0
Output:
    30 passed in 4.73s

### Call 22

Command:
    grep -n "^KEPT_ANSWER\|^CONFIRMED\|^RENAMED\|^LOOK_SEEN\|^MEND_CAUSE_NAMES" -A3 scripts/factory_records.py | head -30; grep -n "^ledger_reasons\|^def \(_\)\?[a-z_]*(" scripts/factory_records.py | sed -n 1,5p; sed -n 1,60p scripts/factory_records.py
Exit: 0
Output:
    from __future__ import annotations

    import getpass
    import hashlib
    import json
    import re
    import tempfile
    import time
    from collections import Counter
    from datetime import UTC, datetime, timedelta
    from fractions import Fraction
    from pathlib import Path

    # ---------------------------------------------------------------- the run's records
    #
    # The files, by name: the approver's decision and the ledger in the folder, a builder's sessions.
    DECISION_FILE = "decision.md"
    LEDGER_FILE = "decisions.md"
    # An escalated decision a restart kept, `decision-<n>.md` beside the current one: a past escalation.
    ARCHIVE_RE = re.compile(r"^decision-(\d+)\.md$")

### Call 23

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_retro.py -k "autonomy_counts_split or old_ledger_as_before" 2>&1 | grep -E "^E |passed|failed" | head -10
Exit: 75
Output:
    442-split-the-factorys-questions-by-role-and-reason: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 24

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_retro.py -k "autonomy_counts_split or old_ledger_as_before" 2>&1 | grep -E "^E |passed|failed" | head -10
Exit: 75
Output:
    442-split-the-factorys-questions-by-role-and-reason: the machine's slots stayed short for 301.6s, so the command didn't run

### Call 25

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_retro.py -k "autonomy_counts_split or old_ledger_as_before" 2>&1 | grep -E "^E |passed|failed" | head -10
Exit: 75
Output:
    442-split-the-factorys-questions-by-role-and-reason: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 26

Command:
    grep -n "read_instructions\|not a line or close" tests/test_supervisor.py | head
Exit: 0
Output:
    235:    rows, problems = factory.read_instructions(_ledger(root).read_text(encoding="utf-8"))
    253:    rows, problems = factory.read_instructions(text)

### Call 27

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_supervisor.py tests/test_retro.py tests/test_modules.py -k "wrong_types or instruction_readers or autonomy or shared_name or record_readers" 2>&1 | grep -E "^E |passed|failed|^FAILED" | head -20
Exit: 0
Output:
    E           AssertionError: ({'words': 3}, [{'kind': 'line', 'id': 'S1', 'at': '2026-12-18T00:00:00Z', 'by': 'person', ...}, {'kind': 'line', 'id': 'S2', 'at': '2026-12-18T00:00:00Z', 'by': 'person', ...}])
    E           assert ['S1', 'S2'] == ['S1']
    E
    E             Left contains one more item: 'S2'
    E             Use -v to get more diff
    FAILED tests/test_supervisor.py::test_a_row_of_the_wrong_types_is_a_problem
    1 failed, 26 passed in 12.95s

### Call 28

Command:
    cd plugins/factory/agents && grep -n "DECISION: \[" builder.md reviewer-*.md | head -40
Exit: 0
Output:
    builder.md:263:- DECISION: [blocking] Move R3 to Verification? No test the repo can run shows the drawer reads well on a phone. Recommend move R3 to Verification.
    reviewer-behaviour.md:105:not a CHANGE: raise it as `- DECISION: [blocking] ...` with the options and your recommendation.
    reviewer-behaviour.md:113:- DECISION: [blocking] Should a draft reopened twice keep both edits? Recommend the newest.
    reviewer-code.md:128:`- DECISION: [blocking] <question>, options, your recommendation` when the change can't be judged
    reviewer-code.md:131:of yours or another agent's names it: `- DECISION: [default] (supersedes D<n>) <the new default>`,
    reviewer-code.md:146:- DECISION: [default] Log the draft id? Assuming no.
    reviewer-docs.md:95:`- DECISION: [blocking] <question>, options, your recommendation`, or `[default]` with the
    reviewer-docs.md:99:`- DECISION: [default] (supersedes D<n>) <the new default>`.
    reviewer-security.md:105:they can approve) is not a CHANGE: raise it as `- DECISION: [blocking] ...` or
    reviewer-security.md:106:`- DECISION: [default] ...`, with the options and your recommendation. Read `decisions.md` first:
    reviewer-security.md:108:names it: `- DECISION: [default] (supersedes D<n>) <the new default>`, and the earlier line is
    reviewer-security.md:117:- DECISION: [default] Log the draft id? Assuming no.
    reviewer-test.md:120:raise it as `- DECISION: [blocking] ...` with the options and your recommendation, rather than
    reviewer-test.md:128:- DECISION: [blocking] Should a draft reopened twice keep both edits? Recommend the newest.
    reviewer-ui.md:84:repo's styling disagree) is not a CHANGE: raise it as `- DECISION: [blocking] ...` or
    reviewer-ui.md:87:`- DECISION: [default] (supersedes D<n>) <the new default>`, and the earlier line is marked
    reviewer-ui.md:96:- DECISION: [default] Log the draft id? Assuming no.
    reviewer-ux.md:82:trades one user's need against another's) is not a CHANGE: raise it as `- DECISION: [blocking]
    reviewer-ux.md:85:names it: `- DECISION: [default] (supersedes D<n>) <the new default>`, and the earlier line is
    reviewer-ux.md:94:- DECISION: [default] Log the draft id? Assuming no.

### Call 29

Command:
    for f in reviewer-behaviour.md:103:122 reviewer-docs.md:93:104 reviewer-security.md:103:124 reviewer-test.md:118:135 reviewer-ui.md:82:103 reviewer-ux.md:80:101; do IFS=: read n a b <<< "$f"; echo "=== $n"; sed -n "${a},${b}p" $n; done
Exit: 0
Output:
    trades one user's need against another's) is not a CHANGE: raise it as `- DECISION: [blocking]
    ...` or `[default] ...` with the options and your recommendation. Read `decisions.md` first: an
    answered decision is settled. A default that replaces an earlier one of yours or another agent's
    names it: `- DECISION: [default] (supersedes D<n>) <the new default>`, and the earlier line is
    marked superseded. Only an open default can be superseded: a ticked line with `→ decided:` is the
    person's and can't be superseded, so raise a `[blocking]` one if you think it wrong.

    Under a decision's line, give its alternatives: two to four indented `- OPTION:` lines, your own
    default first, each `<option> — <its pros and cons>`, then one `- WHY:` line saying why you chose
    it. The ledger keeps them under the line, and the approver and the person weigh it from them:

    ```
    - DECISION: [default] Log the draft id? Assuming no.
      - OPTION: no — nothing to leak; a report is harder to trace
      - OPTION: yes — a report is easy to trace; the id is personal data
      - WHY: the spec keeps personal data out of the logs
    ```

    Something the person should know now, that stops nothing and asks them nothing (the spec's scope
    is wrong, a premise in it doesn't hold), is neither a CHANGE nor a decision: write it as one line,

### Call 30

Command:
    cd <path-to-clone>/.claude/worktrees/442-split-the-factorys-questions-by-role-and-reason && grep -n "Decisions that are yours" plugins/factory/README.md; sed -n 672,720p plugins/factory/README.md; grep -n "OPTION\|ledger" plugins/factory/scripts/factory.py | sed -n 1,20p; grep -n "asked" docs/REFERENCE.md | head
Exit: 0
Output:
    1756:    """Add `ids` to round `n`'s directed record, after the ledger vouches for it, and say whether
    1757:    it was written. A record the ledger doesn't vouch for is no record: it is written anew."""
    2244:    (`_start_out()`); with none refused, what the change closes, recorded in the ledger. An
    2265:            out["refusals"].append(f"couldn't record the intent's closes: in the ledger: {e}")
    2495:# records ledger, and read by `verdicts` and `land-verdicts` (`unrun_replies()`).
    2497:# Why every reply stops when `UNRUN` is there and the records ledger doesn't vouch for it (R9).
    2499:# Why every reply stops when the ledger once vouched for `UNRUN` and it is now edited or gone
    2535:    is there and the records ledger doesn't vouch for it (419 R9), so a line deleted by hand never
    2536:    lets a reply's verdict count, or when it is gone after the ledger vouched for it (421), since
    2537:    the script never removes it; else None. The problem is `UNRUN_CHANGED` once the ledger ever
    216:to nearly every diff, is asked of a `findings.md` that exists, never of a change with none.
    440:  the Tradeoffs figures. A title asked twice is a problem, and the second is dropped. Off while
    563:`sdlc.py new` because you asked it to open a change, rather than through `/sdlc:intent`, does what
    564:you asked. What it can skip is what the skill would have written, so the script checks what each
    798:An issue too thin to judge gets its author asked, by `sdlc.py needs-info`, and the `needs-info`
    1230:asked as text.
    1261:rule would catch later, naming each; a host's own dotfile there (`.DS_Store`) is never asked
    1331:(`sdlc.py upstream`), under your own `gh` login. Nothing is sent unasked: the skill writes your
    1374:tracks changes on GitHub, with `assignees: tracker` on and the other fields asked about; one
    1523:wrote that a later one replaced, found by blame and asked about, never counted), open changes and

### Call 31

Command:
    grep -n "Retrospectives" docs/REFERENCE.md | head -3; grep -n "autonomy\|per_change" docs/REFERENCE.md | head -20
Exit: 0
Output:
    19:- [Retrospectives](#retrospectives)
    1515:## Retrospectives
    1791:Its `autonomy` is how often the factory needed the person, read from the records each factory
    1797:`DECISION: ESCALATE`s, current and archived (`total`), the changes with any, and `per_change`; a
    1800:or changed and `look`s they cleared, and `per_change`. `kept_default`: `rate` is kept over kept
    1809:and `per_change`; then `by_cause`, the mends by the cause the factory recorded for each in
    1847:`gate-fix`, `mend`, `rerun`, `ejected` and `dropped` are waste. `per_change` gives each tier's
    1850:closed with, its `Sdlc-Runtime` `plugin=` (see *Metrics*), each group in `per_change`'s shape.
    1884:`runs/machine-use.jsonl`, `build/land-accept.md` and `conflicts.md`) and from its `Sdlc-Landed`. `factory` and `by_hand` are as in `autonomy`; a change built by hand is in
    1912:landing record`: the landing gates' attempts (`gates`, `total` and `per_change`); `ejections` by
    1915:once though every change in the prefix names it, with `per_change`; `base_moves`, each change's last
    1917:`per_change` and the changes with any; `accept_stops`, the attempts in `build/land-accept.md` a
    1919:person, with `per_change` and the changes with any (an attempt run unasked isn't counted: the
    1929:counted here: `autonomy.spurious_stops` gives them, a build's apart from a landing's. `changes`,
    2108:back. The pillar sections (`{{speed}}`, `{{quality}}`, `{{autonomy}}`, `{{cost}}`,

### Call 32

Command:
    sh -c "$(awk '/^```sh$/{f=1;next}/^```$/{f=0}f' .sdlc/work/442-split-the-factorys-questions-by-role-and-reason/checks.md)" && echo OK
Exit: 75
Output:
    442-split-the-factorys-questions-by-role-and-reason: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 33

Command:
    uv run --group dev ruff format scripts/factory_records.py scripts/retro.py plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py tests/test_factory_decisions.py tests/test_retro.py tests/test_modules.py tests/test_supervisor.py && uv run --group dev ruff check scripts plugins tests
Exit: 75
Output:
    442-split-the-factorys-questions-by-role-and-reason: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 34

Command:
    uv run --group dev ruff format scripts/factory_records.py scripts/retro.py plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py tests/test_factory_decisions.py tests/test_retro.py tests/test_modules.py tests/test_supervisor.py && uv run --group dev ruff check scripts plugins tests
Exit: 1
Output:
    2 files reformatted, 6 files left unchanged
    E501 Line too long (151 > 100)
      --> plugins/factory/scripts/factory.py:91:101
       |
    89 | …locking: spec]` (`QUESTION_REASONS`, any
    90 | …ted `- REASON:` line after the
    91 | … hold or signal (442). The approver weighs every open default: one it settles from the spec,
       |                                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    92 | …s` ticks `→ settled by the approver:`,
    93 | …landing (`- CONFIRM: D<n>: <reason>`)
       |

    Found 1 error.

### Call 35

Command:
    git diff --stat; git diff tests/test_factory_decisions.py | grep "^[-+]" | head -5
Exit: 0
Output:
     plugins/factory/agents/reviewer-code.md      |   6 +
     plugins/factory/agents/reviewer-docs.md      |   6 +
     plugins/factory/agents/reviewer-security.md  |   6 +
     plugins/factory/agents/reviewer-test.md      |   6 +
     plugins/factory/agents/reviewer-ui.md        |   6 +
     plugins/factory/agents/reviewer-ux.md        |   6 +
     plugins/factory/scripts/factory.py           |  49 +++--
     plugins/factory/scripts/run_state.py         |   2 +-
     scripts/factory_records.py                   |  63 ++++++-
     scripts/retro.py                             |  26 +++
     tests/test_factory_decisions.py              | 264 +++++++++++++++++++++++++++
     tests/test_modules.py                        |  17 ++
     tests/test_retro.py                          | 165 ++++++++++++++++-
     tests/test_supervisor.py                     |  18 ++
     18 files changed, 651 insertions(+), 21 deletions(-)
    --- a/tests/test_factory_decisions.py
    +++ b/tests/test_factory_decisions.py
    +# ---------------------------------------------------------------- a question's reason (442)
    +
    +

### Call 36

Command:
    uv run --group dev ruff format --check scripts plugins tests && uv run --group dev ruff check scripts plugins tests
Exit: 1
Output:
    223 files already formatted
    E501 Line too long (174 > 100)
      --> plugins/factory/scripts/factory.py:93:101
       |
    91 | …nal (442). The approver
    92 | …round
    93 | …ver:`, its own mark and never the person's; one it carries to the landing (`- CONFIRM: D<n>: <reason>`)
       |                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    94 | …READY, unless the diff
    95 | …why()`); one it escalates
       |

    Found 1 error.

### Call 37

Command:
    uv run --group dev ruff format --check scripts plugins tests && uv run --group dev ruff check scripts plugins tests
Exit: 0
Output:
    223 files already formatted
    All checks passed!

### Call 38

Command:
    sh -c "$(awk '/^```sh$/{f=1;next}/^```$/{f=0}f' .sdlc/work/442-split-the-factorys-questions-by-role-and-reason/checks.md)"
Exit: 0
Output:
    (Bash completed with no output)

### Call 39

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" --dist worksteal tests/test_factory_decisions.py tests/test_retro.py tests/test_modules.py tests/test_supervisor.py tests/test_skills.py tests/test_ship_ledger.py tests/test_autopilot.py tests/test_evidence_record.py tests/test_decision_alternatives.py
Exit: 0
Output:
    ........................................................................ [ 14%]
    ........................................................................ [ 19%]
    ........................................................................ [ 23%]
    ........................................................................ [ 28%]
    ........................................................................ [ 33%]
    ........................................................................ [ 38%]
    ........................................................................ [ 42%]
    ........................................................................ [ 47%]
    ........................................................................ [ 52%]
    ........................................................................ [ 57%]
    ........................................................................ [ 61%]
    ........................................................................ [ 66%]
    ........................................................................ [ 71%]
    ........................................................................ [ 76%]
    ........................................................................ [ 81%]
    ........................................................................ [ 85%]
    ........................................................................ [ 90%]
    ........................................................................ [ 95%]
    .......................................................................  [100%]
    1511 passed in 417.61s (0:06:57)

### Call 40

Command:
    grep -ln "agents/\|\"agents\"\|REFERENCE.md\|factory/README" tests/*.py | tr '\n' ' '
Exit: 0
Output:
    tests/test_archive.py tests/test_autopilot.py tests/test_config_resolution.py tests/test_defaults.py tests/test_evidence_record.py tests/test_factory_agent.py tests/test_factory_decisions.py tests/test_factory_depth.py tests/test_factory_do

### Call 41

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" --dist worksteal tests/test_factory_docs.py tests/test_factory_agent.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_defaults.py tests/test_playbook.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 18%]
    ........................................................................ [ 37%]
    ........................................................................ [ 56%]
    ........................................................................ [ 75%]
    ........................................................................ [ 94%]
    ...................                                                      [100%]
    379 passed in 65.04s (0:01:05)

