# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 742c7b2d-d9e8-431d-ad05-6c274fdae844
Task: build

### Call 1

Command:
    ls .sdlc/work/257-answer-round-reviews-delta && cat .sdlc/work/257-answer-round-reviews-delta/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      - more than `ANSWER_DELTA_PATHS` (5) paths;
      - a kept change still open in round `N-1`, or `N-1` unsettled or outside this run;
      - a missing snapshot;
      - an unvouched or stale record;
      - an empty narrowed list.
    - **Whether a restart narrows:** no. A restart is a fresh builder's rebuild, so its round always
      reviews in full. Only the `decided` step narrows. This drops the restart half of the intent's
      first Outcome bullet, and R6 pins it.

    Left for the person:
    - **The size bound.** 5 paths is a fixed constant, a judgement call with no data behind it. Raising
      it narrows more answer rounds. Lowering it sends more of them to the full list. Making it a key
      would add config surface the intent didn't ask for.
    - **Whether a gate `fix` after an answer should keep the narrowing.** This spec chooses the full
      list. Keeping the narrowing would save more on answers that go red at the gate, at the cost of
      tracking the report's parts.
    ?? .sdlc/work/257-answer-round-reviews-delta/
    ada30d5 File 2026-12-04-31
    5b06617 File 2026-12-04-29, 2026-12-04-30
    4f994f6 Update 2026-12-04-10, 2026-12-04-12, 2026-12-04-13, 2026-12-04-14, 2026-12-04-15, 2026-12-04-16, 2026-12-04-17

### Call 2

Command:
    wc -l plugins/factory/scripts/*.py && cat plugins/factory/scripts/run_state.py
Exit: 0
Output:
    def read_gate(folder: Path, n: int) -> dict | None:
        """`build/round-<N>.gate.md` as its attempts, oldest first, each its verdict and the build it
        ran on, or None when the gate never ran on round `n`."""
        return factory.read_gate_file(factory.gate_path(folder, n))


    def _gate_state(root: Path, folder: Path, built: int) -> tuple[dict | None, str | None]:
        """The gate as it stands for round `built`'s build, or None and why there is no gate: the
        command, its fails so far this round, and the last attempt's verdict when it ran on this
        build exactly (`current`), else None, which calls for a fresh attempt."""
        base = factory._base(root)
        command = factory._base_check(root, base) if base else None
        if command is None:
            return None, "the base branch's .sdlc/config.toml has no [commands] check"
        record = read_gate(folder, built) or {"attempts": [], "fails": 0}
        last = record["attempts"][-1] if record["attempts"] else None
        now = factory.build_hash(folder, built)
        current = last["verdict"] if last and last["build"] == now else None
        out = {"command": command, "round": built, "fails": record["fails"], "current": current}
        return out | {"exit": last["exit"] if last else None}, None

### Call 3

Command:
    grep -n "^def \|^[A-Z_]* = \|^@command" plugins/factory/scripts/factory.py | head -400
Exit: 0
Output:
    4570:def _pause(seconds: float) -> None:
    4575:def _stamp_time(stamp: str) -> datetime:
    4579:def _stamp_of(when: datetime) -> str:
    4583:def busy_of(code: int | None, output: str, cfg: dict, root: Path | None = None) -> dict | None:
    4606:def _until(text: str | None, now: datetime) -> datetime | None:
    4618:def park_fields(
    4647:def park_text(fields: dict, notes: list[str]) -> str:
    4659:def read_park(text: str) -> dict | None:
    4682:def capped_park(park: dict, cfg: dict) -> dict:
    4691:def park_now(root: Path, folder: Path, cfg: dict, now: datetime) -> dict | None:
    4708:def cmd_check(root: Path, ident: str) -> int:
    4753:@command(
    4758:def cli_check(root: Path, args) -> int:
    4762:def busy_line(busy: dict) -> str:
    4767:def _gate_busy(root: Path, folder: Path, n: int, busy: dict, cfg: dict, land: bool) -> int:
    4796:def cmd_gate(root: Path, ident: str, land: bool = False, build: bool = False) -> int:
    4910:@command(
    4917:def cli_gate(root: Path, args) -> int:
    4922:PARK_POLL = 5
    4925:def cmd_park(root: Path, ident: str, wait: bool = False, clear: bool = False) -> int:

### Call 4

Command:
    sed -n 1034,1200p plugins/factory/scripts/factory.py && sed -n 1457,1505p plugins/factory/scripts/factory.py && sed -n 1620,1690p plugins/factory/scripts/factory.py
Exit: 0
Output:
        return ROLE_PASS.get(role, "correctness"), text


    def _change_path(change: str) -> str:
        """The path a `CHANGE:` names, `path/to/file.py:42: what` → `path/to/file.py`, past a pass
        tag it opens with."""
        return finding_pass("", change)[1].split(":", 1)[0].strip().strip("`")


    def build_round(folder: Path) -> int:
        """The newest builder report's round, `build/round-<N>.md`; 0 before the first."""
        names = [p.stem[6:] for p in (folder / "build").glob("round-*.md")]
        return max((int(n) for n in names if n.isdigit()), default=0)


    def _substitutes(command: str) -> bool:
        """Whether the shell would run something inside `command` before it runs: a backtick, `$(`,
        `<(` or `>(` anywhere but in single-quoted text, where the shell substitutes nothing."""
        quote, escaped = "", False
        for i, ch in enumerate(command):

### Call 5

Command:
    sed -n 3394,3490p plugins/factory/scripts/factory.py && sed -n 3845,3930p plugins/factory/scripts/factory.py
Exit: 0
Output:
            lines = (where / RECORDS_LEDGER).read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError, ValueError):
            return False
        for line in lines:
            try:
                if json.loads(line) == want:
                    return True
            except ValueError:
                continue
        return False


    # The ledger's other row: what a change's intent said it closes (`closes:`, as text) when a run
    # started on it, `{"change", "closes"}`. With no `record` or `sha256` it never vouches for a
    # record. Appended by `record_closes()` before any agent runs and never rewritten, so a build
    # that edits its own intent can add an issue to what the change closes, never drop one (219).
    # The factory's alone: core never reads it.


    def _closes_line(change: str, value: str) -> str:

### Call 6

Command:
    grep -n "^def \|^[A-Z_]* = \|^@command" plugins/factory/scripts/factory.py | sed -n '400,900p'
Exit: 0
Output:
    7994:@command(
    8000:def cli_slice(root: Path, args) -> int:
    8013:def _load_landing():
    8029:def _load_run_state():
    8045:def _load_autopilot():
    8061:@command(
    8079:def cli_autopilot(root: Path, args) -> int:
    8085:@command(
    8090:def cli_land_check(root: Path, args) -> int:
    8094:@command(
    8101:def cli_land(root: Path, args) -> int:
    8109:@command(
    8119:def cli_resolve(root: Path, args) -> int:
    8123:@command(
    8134:def cli_train(root: Path, args) -> int:
    8140:@command(
    8146:def cli_land_verdicts(root: Path, args) -> int:
    8150:@command(
    8160:def cli_land_fix(root: Path, args) -> int:
    8164:def main() -> int:

### Call 7

Command:
    sed -n 5385,5512p plugins/factory/scripts/factory.py && sed -n 5936,6190p plugins/factory/scripts/factory.py
Exit: 0
Output:
        if role == "builder":
            where = f"build/round-{state['built']}.md"
            return evidence_mend(state["problems"], where), folder / where, False
        if role in RUNS_THE_CHANGE:
            where = f"reviews/round-{reviewed}/{role}.md"
            return (
                head + prompt_part("review", "main", round=reviewed) + " "
                + evidence_mend(state["problems"], where),
                folder / where,
                False,
            )  # fmt: skip
        return (
            f"only the builder and {', '.join(RUNS_THE_CHANGE)} owe evidence; a reviewer, the approver "
            "and the arbiter are mended to answer in their shape"
        )


    def evidence_mend(problems: list[str], where: str) -> str:
        """The evidence mend's prompt for the reply at `where`, naming every problem found in it
        (those starting with its path), joined by `; `, and no other reply's."""

### Call 8

Command:
    sed -n 6415,6600p plugins/factory/scripts/factory.py && cat plugins/factory/prompts/review.md
Exit: 0
Output:
    ## upgraded

    This change was upgraded from Tier 1 to Tier 2 before this round (${decision}): review it against spec.md.

    ## reworked

    Reworked: ${reworked}. Kept last round: ${kept}. Settled, never raise again: ${settled}.

    ## raise-again

    Raise again, word for word, any change kept last round that the rework didn't make.

    ## handed

    Nits handed to the builder last round: ${handed}; raise again, word for word with its weights, any the rework didn't make.

    ## earlier

    Nits you raised in round ${before}: ${nits}; raise again, word for word with its weights, any that are still true.

### Call 9

Command:
    ls tests/ | grep -i factory; wc -l tests/test_factory_loop.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_evidence_record.py tests/test_modules.py; grep -n "RECORD_GLOBS" -r tests plugins scripts | head; grep -n "run_state\|placement\|def test" tests/test_modules.py | head -40
Exit: 0
Output:
    456:def test_the_factory_never_loads_sdlc_py(path: Path) -> None:
    457:    """R9, 171 R8: `factory.py`, `landing.py` and `run_state.py` never import `sdlc.py` nor load
    618:def test_factory_records_is_pure_and_loaded_once() -> None:
    660:def test_the_board_and_close_read_records_through_sdlc() -> None:
    675:def test_the_record_readers_live_in_factory_records() -> None:
    690:def test_no_factory_record_is_named_outside_its_reader() -> None:
    728:def test_every_shared_name_is_the_factorys() -> None:
    758:def test_reconsider_section_is_the_factorys(text) -> None:
    793:def test_both_park_readers_read_a_record_alike(text) -> None:
    800:def test_park_records_read_back_what_the_factory_writes() -> None:
    811:def test_both_park_caps_cut_a_record_alike(minutes) -> None:
    827:def test_both_gate_readers_read_the_command_and_tail_alike(tmp_path, text) -> None:
    841:def test_land_ask_re_reads_the_factorys_path(tmp_path) -> None:
    852:def test_spec_sessions_is_the_spec_writers_file() -> None:
    862:def test_look_seen_is_the_decide_skills_answer() -> None:
    882:def test_preview_cut_is_a_pinned_copy() -> None:
    890:def test_preview_cut_keeps_forty_lines(script: Path) -> None:
    915:def test_the_exit_rule_is_one_rule() -> None:
    947:def test_the_bands_figures_are_autopilots(tmp_path, n) -> None:
    979:def test_agents_md_names_every_state_write_and_factory_read() -> None:

### Call 10

Command:
    sed -n 180,360p tests/test_modules.py; sed -n 675,730p tests/test_modules.py
Exit: 0
Output:
        if isinstance(value, dict):
            return all(_comparable(k) and _comparable(v) for k, v in value.items())
        return isinstance(value, str | int | float | Path | re.Pattern)


    def _shape(value):
        """`value` with every regex replaced by its pattern and flags, and every dict by its sorted
        items, so two copies loaded apart compare equal when they say the same."""
        if isinstance(value, tuple):
            return tuple(_shape(v) for v in value)
        if isinstance(value, dict):
            return ("dict", tuple(sorted((k, _shape(v)) for k, v in value.items())))
        if isinstance(value, re.Pattern):
            return ("pattern", value.pattern, value.flags)
        return value


    def test_every_shared_name_is_the_factorys() -> None:
        """163 R6: each constant, regex and path the module shares with `factory.py` by name has the
        factory's value, so a copy added later under the factory's name is pinned with no new test."""

### Call 11

Command:
    sed -n 1,180p tests/test_modules.py | grep -n "RUN_STATE_NAMES\|reworked" ; grep -n "RUN_STATE_NAMES = " -A 30 tests/test_modules.py | head -40
Exit: 0
Output:
    137-
    138-# 216: autopilot's command, its run's named state, and its loop. `factory.py` keeps the lock and
    139-# what other modules read (`autopilot_running()`, `answer`, the agent's change-less tasks).
    140-AUTOPILOT_NAMES = {
    141-    "cmd_autopilot",
    142-    "AUTOPILOT_CANCEL",
    143-    "AUTOPILOT_STEPS",
    144-    "TRAIN_COMMANDS",
    145-    "autopilot_lock",
    146-    "autopilot_config",
    147-    "candidates",
    148-    "review_debt",
    149-    "change_risk",
    150-    "hold_causes",
    151-    "run_step",
    152-    "run_loop",
    153-    "summary",
    154-    "write_summary",
    155-}
    156-

### Call 12

Command:
    grep -rn "reworked(" tests plugins scripts | grep -v "^plugins/factory/scripts/run_state.py:3[0-9]:" | head -20; grep -rn "_rounds_at_depth" plugins scripts tests | head
Exit: 0
Output:
    tests/test_prompts.py:327:    "review-reworked-kept": lambda c: _review_reworked(c, kept=True),
    tests/test_factory_loop.py:824:def _reworked(root: Path, *nits: str) -> Path:
    tests/test_factory_loop.py:895:    folder = _reworked(root, "src/a.py:1: cheap {style S med}")
    tests/test_factory_loop.py:912:    _reworked(root, "src/a.py:3: X {style M med}")
    tests/test_factory_loop.py:934:    _reworked(root, *weighed)
    tests/test_factory_loop.py:962:    folder = _reworked(root, "src/a.py:3: X {style M med}", "src/b.py:1: gone {style M low}")
    tests/test_factory_loop.py:1008:    _reworked(root, "src/a.py:1: cheap {style S med}", "src/b.py:2: rename it {refactor M med}")
    tests/test_factory_loop.py:1118:def test_a_round_with_only_nits_is_never_reworked(tmp_path, capsys) -> None:
    plugins/factory/scripts/run_state.py:6:rework is handed (`cheap_nits()`), what a rework changed (`reworked()`), whether the approver's
    plugins/factory/scripts/run_state.py:197:    out["reworked"] = reworked(folder, built) if built else None
    plugins/factory/scripts/landing.py:245:        rounds, _, _ = factory._rounds_at_depth(root, folder, cfg)
    plugins/factory/scripts/landing.py:454:    return factory.agent_findings(factory._rounds_at_depth(root, folder, cfg)[0])
    plugins/factory/scripts/landing.py:632:    rounds, _, _ = factory._rounds_at_depth(root, folder, cfg)
    plugins/factory/scripts/landing.py:1787:        factory.write_findings(folder, factory._rounds_at_depth(root, folder, cfg)[0] + landing)
    plugins/factory/scripts/landing.py:3302:    rounds, _, run = factory._rounds_at_depth(root, folder, cfg)
    plugins/factory/scripts/run_state.py:147:    rounds, problems, run = factory._rounds_at_depth(root, folder, cfg)
    plugins/factory/scripts/factory.py:1634:def _rounds_at_depth(root: Path, folder: Path, cfg: dict) -> tuple[list[dict], list[str], dict]:
    plugins/factory/scripts/factory.py:3501:    rounds, _, _ = _rounds_at_depth(root, folder, cfg)
    tests/test_land.py:1414:    roles = factory._rounds_at_depth(tree, folder, cfg)[2]["reviewers"]
    tests/test_land.py:2171:    rounds = factory._rounds_at_depth(tree, folder, factory.load_config(tree)[0])[0]

### Call 13

Command:
    sed -n 1,140p tests/factory_helpers.py; sed -n 150,200p tests/test_prompts.py; sed -n 300,360p tests/test_prompts.py
Exit: 0
Output:
        "approve": lambda c: _approve(c),
        "approve-upgraded": lambda c: _approve(c, upgraded=UPGRADE),
        "approve-stuck": lambda c: _approve(c, stuck=["code: src/a.py:1: rename a"]),
        "approve-untestable": lambda c: _approve(c, untestable=["R4: judged by eye"]),
        "approve-exhausted": lambda c: _approve(c, exhausted=True),
        "approve-defaults": lambda c: _approve_defaults(c, bare=False),
        "approve-defaults-bare": lambda c: _approve_defaults(c, bare=True),
        "approve-defaults-sensitive": lambda c: _approve_defaults(
            c, bare=False, sensitive=["src/auth.py"]
        ),
        "approve-defaults-closes": _approve_defaults_closes,
        "approve-irreversible": _approve_irreversible,
        "decided-builder": lambda c: _decided(c, "builder round 1"),
        "decided-other": lambda c: _decided(c, "code round 1"),
        "mend-approver": lambda c: _mend(c, "approver"),
        "mend-confirm": _mend_confirm,
        "mend-reason": _mend_reason,
        "mend-arbiter": lambda c: _mend(c, "arbiter"),
        "mend-verdict": lambda c: _mend(c, "code"),
        "mend-builder": lambda c: _mend(c, "builder"),

### Call 14

Command:
    sed -n 360,460p tests/test_prompts.py; grep -n "review-" tests/test_prompts.py | head; ls tests/ | grep -i prompt; ls tests/prompts 2>/dev/null | head
Exit: 0
Output:
    323:    "review-upgraded": lambda c: c.task(
    326:    "review-reworked": lambda c: _review_reworked(c, kept=False),
    327:    "review-reworked-kept": lambda c: _review_reworked(c, kept=True),
    328:    "review-handed": lambda c: c.task(
    331:    "review-earlier": _review_earlier,
    368:    "land-review-resolved": lambda c: _land_review(c, "resolved"),
    369:    "land-review-asked": lambda c: _land_review(c, "asked"),
    prompts
    test_prompts.py
    approve-autopilot.txt
    approve-defaults-bare.txt
    approve-defaults-closes.txt
    approve-defaults-sensitive.txt
    approve-defaults.txt
    approve-exhausted.txt
    approve-irreversible.txt
    approve-stuck.txt
    approve-untestable.txt
    approve-upgraded.txt

### Call 15

Command:
    grep -n "PROMPT_PARTS\|def test" tests/test_prompts.py | head -40; sed -n 100,150p tests/test_prompts.py
Exit: 0
Output:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")

        def task(self, state: dict, task: str, role: str, decided: str | None = None, **kw) -> str:
            planned = factory._task(self.root, self.folder, state, task, role, decided, **kw)
            assert not isinstance(planned, str), planned
            return planned[0]

        def land(self, task: str, role: str) -> str:
            self.write("reviews/land-1/.keep", "")
            planned = factory._land_task(self.root, self.folder, task, role)
            assert not isinstance(planned, str), planned
            return planned[0]


    def _state(**over) -> dict:
        state = {
            "next": "build", "round": 1, "missing": [], "rounds": [], "reworked": None,
            "settled": [], "untouched": [], "repeats": [], "handed": [], "exhausted": False,
            "built": 1, "problems": [], "upgraded": None, "restart": None, "stuck": [],

### Call 16

Command:
    sed -n 462,530p tests/test_prompts.py; sed -n 1,80p tests/test_factory_loop.py; grep -n "^def test\|^def _" tests/test_factory_loop.py | head -120
Exit: 0
Output:
    1403:def test_a_change_asking_for_a_new_file_is_never_pre_existing(tmp_path, capsys) -> None:
    1417:def test_a_changes_verdict_with_nothing_to_change_stops_the_run(tmp_path, capsys) -> None:
    1429:def test_record_writes_the_step_it_read(tmp_path, capsys) -> None:
    1445:def test_record_writes_the_runs_depth(tmp_path, capsys) -> None:
    1460:def test_record_writes_an_early_stops_reason(tmp_path, capsys) -> None:
    1491:def test_the_step_record_keeps_its_since_while_the_step_holds(
    1512:def test_a_decide_record_keeps_the_step_it_paused_at(tmp_path, capsys) -> None:
    1526:def test_the_step_record_never_reaches_the_loop(tmp_path, capsys) -> None:
    1573:def _move_run(tmp_path: Path, ledger: str | None = MOVE_LINE, spec: str = MOVE_SPEC) -> Path:
    1584:def _move(root, capsys) -> tuple[int, dict]:
    1603:def test_only_the_persons_answer_moves_a_requirement(tmp_path, ledger, moves) -> None:
    1612:def test_a_decided_move_names_the_move_step(tmp_path, capsys) -> None:
    1639:def test_a_move_the_spec_cannot_place_stops(tmp_path, capsys, spec, why) -> None:
    1650:def test_move_edits_the_spec_exactly(tmp_path, capsys) -> None:
    1678:def test_move_refuses_and_writes_nothing(tmp_path, capsys) -> None:
    1704:def test_decided_waits_for_the_move(tmp_path, capsys, claude) -> None:
    1721:def test_an_untestable_line_for_a_moved_requirement_stops_nothing(tmp_path, capsys) -> None:
    1739:def _approved_once(root: Path, decision: str) -> Path:
    1747:def test_an_escalate_with_no_reason_it_reads_is_a_stop(tmp_path, capsys) -> None:
    1774:def test_an_escalate_with_one_look_reason_is_done(tmp_path, capsys, body) -> None:

### Call 17

Command:
    sed -n 179,270p tests/test_factory_loop.py; sed -n 1352,1380p tests/test_factory_loop.py; grep -n "^def _verdicts\|^def _restart\|^def _head\|^def _report\|^def _gate\b\|^def _gate_config\|^def _record\b" -A 25 tests/factory_helpers.py | head -150
Exit: 0
Output:
    267-
    268-needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    269-
    270-
    271-def _commit_on_main(root: Path, name: str, text: str) -> None:
    272-    (root / name).write_text(text, encoding="utf-8")
    273-    _git(root, "add", name)
    274-    _git(root, "commit", "-q", "-m", f"main changes {name}")
    275-
    276-
    277-def _files(folder: Path) -> dict[str, bytes]:
    278-    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob("*")
    279-            if p.is_file()}  # fmt: skip
    280-
    281-
    282-# ---------------------------------------------------------------- gates share the machine (101)
    283-
    284-
    285-FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    286-

### Call 18

Command:
    grep -n "decided\|^def \|_claude" tests/test_factory_agent.py | head -80
Exit: 0
Output:
    808:def test_split_draft_without_a_separator_keeps_the_whole_draft(reply, expected) -> None:
    812:def test_the_spec_draft_is_written_whole_to_runs(tmp_path, capsys, claude, monkeypatch) -> None:
    838:def test_spec_agent_reply_previews_requirements(tmp_path, capsys, claude, monkeypatch) -> None:
    859:def test_a_long_spec_preview_is_cut(tmp_path, capsys, claude, monkeypatch) -> None:
    878:def _drafted(tmp_path: Path, tier: int = 2, stage: str = "plan") -> Path:
    889:def test_write_spec_copies_the_draft_byte_for_byte(tmp_path, capsys) -> None:
    914:def test_write_spec_refuses_and_writes_nothing(tmp_path, capsys, case, why) -> None:
    929:def test_the_scaffold_rule_is_sdlc_s_own() -> None:
    937:def test_a_revision_reaches_the_same_spec_writer_through_the_ledger(tmp_path, capsys, claude):
    967:def test_every_task_has_a_purpose() -> None:
    986:        ("decided", "builder", 1, 1, "build"), ("decided", "builder", 2, 1, "rework"),
    995:def test_purpose_by_task_and_round(task, role, rnd, first, purpose) -> None:
    1002:def test_a_second_run_of_a_step_is_a_rerun() -> None:
    1020:def test_a_row_names_its_purpose_task_and_round(tmp_path, capsys, claude, monkeypatch) -> None:
    1043:def test_a_run_with_no_figures_leaves_the_next_try_its_own_purpose(
    1070:def test_the_verifier_role_and_task_are_gone(tmp_path, argv) -> None:
    1083:def test_models_verifier_is_an_unknown_role() -> None:
    1095:def test_the_arbiter_writes_verified_md(tmp_path, capsys, claude, monkeypatch) -> None:
    1113:def test_an_old_verifier_mend_counts_for_its_round(tmp_path, capsys) -> None:
    1134:def test_an_old_verifier_session_is_resumed_as_the_arbiter(tmp_path, capsys, claude, monkeypatch):

### Call 19

Command:
    sed -n 1,40p tests/test_factory_agent.py; sed -n 656,735p tests/test_factory_agent.py; grep -rn "task.*decided\|\"decided\"" tests/*.py | grep -v test_prompts | head -20
Exit: 0
Output:
    tests/test_autopilot.py:168:        assert ledger[ident]["decided"], ident
    tests/test_autopilot.py:1028:    decided = [a for _, a in steps.ran("agent") if "decided" in a]
    tests/test_autopilot.py:1029:    assert decided == [["agent", name[:3], "--task", "decided", "--decision", "D2"]]
    tests/test_factory_loop.py:1711:    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
    tests/test_factory_loop.py:1715:    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
    tests/test_factory_agent.py:986:        ("decided", "builder", 1, 1, "build"), ("decided", "builder", 2, 1, "rework"),
    tests/test_factory_decisions.py:82:    assert (d1["decided"], d1["answer"], d1["text"]) == (
    tests/test_factory_decisions.py:124:    assert (d2["superseded_by"], d2["decided"], d2["open"], d2["answer"]) == (
    tests/test_factory_decisions.py:152:        ("decided", ["- DECISION: [default] Page at 50.\n"], "D1", "decided"),
    tests/test_factory_decisions.py:170:    if case == "decided":
    tests/test_factory_decisions.py:200:    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
    tests/test_factory_decisions.py:269:         "decided": False, "open": True, "answer": None, "superseded_by": None,
    tests/test_factory_decisions.py:272:         "decided": True, "open": False, "answer": "30 days", "superseded_by": None,
    tests/test_factory_decisions.py:416:@pytest.mark.parametrize("case", ["blocking", "decided", "superseded", "unknown", "twice"])
    tests/test_factory_decisions.py:429:    target = {"blocking": "D1", "decided": "D4", "superseded": "D2", "unknown": "D9"}.get(
    tests/test_factory_decisions.py:454:    assert (d1["settled"], d1["decided"], d1["open"], d1["answer"]) == (
    tests/test_factory_decisions.py:458:    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
    tests/test_factory_decisions.py:1411:        code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, decision)
    tests/test_factory_gate.py:955:    def prompt(state: dict, task: str, role: str, decided: str | None = None) -> str:
    tests/test_factory_gate.py:956:        planned = factory._task(root, folder, state, task, role, decided)

### Call 20

Command:
    sed -n 140,215p tests/test_factory_decisions.py; sed -n 1395,1420p tests/test_factory_decisions.py
Exit: 0
Output:
    def test_decided_refuses_while_an_upgrade_is_under_way(tmp_path, capsys, claude) -> None:
        """R9: the upgrading decision never, and no decision at upgrade, spec or round P's build."""
        other = "- [x] D2 (builder round 1, blocking): CSV or JSON? → decided: CSV\n"
        root, folder = _tier1_run(tmp_path, UPGRADE_LINE + other)
        (folder / "runs").mkdir()
        (folder / "runs" / "builder.sessions").write_text("s-1\n", encoding="utf-8")

        def refused(decision: str) -> list[str]:
            code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, decision)
            assert code == 1, out
            return out["refusals"]

        assert _verdicts(root, capsys)["next"] == "upgrade"
        assert refused("D1") and refused("D2")
        _upgraded(root, folder)
        assert _verdicts(root, capsys)["next"] == "spec"
        assert refused("D1") and refused("D2")
        _approved(folder)

### Call 21

Command:
    sed -n 1,80p tests/test_factory_depth.py; sed -n 195,207p tests/factory_helpers.py; sed -n 335,350p tests/test_evidence_record.py; grep -n "reworked\|depth\|round-<N>.files\|snapshot" plugins/factory/README.md | head -30
Exit: 0
Output:
    239:  touch as `- PREEXISTING:`, carried to `notes.md` for ship, never reworked here. A finding may
    315:  `.sdlc/config.toml`, a diff touching none of those paths runs the light depth (`[light]` below);
    316:  one touching any runs the full depth, and a run never lightens. With no list, every run is full.
    319:  reads the tests against the spec's numbered requirements, each only when the full depth runs it:
    321:  never the depth.
    415:never make a run's depth full. Neither has a shell: before each runs, `factory.py agent` starts
    426:**The docs reviewer** joins on its own too, at either depth, whatever `reviewers` and `[light]
    431:the diff deletes or renames. It never makes a run's depth full, and `max_runs` counts it in every
    444:  build/round-<N>.files         what each round's build left, hashed by path
    484:                                track, the depth it reviews at (DEPTH: full or light), and
    518:reviewers = ["code", "security", "test", "behaviour"]   # the full depth: which reviewers run
    521:[light]                                    # the depth a diff touching no sensitive path gets
    523:rounds = 2                                 # each when the full depth has it; set, it is used as
    611:A run takes at most `2 + rounds × (reviewers + 4)` agent runs at the full depth (26 with the
    614:it, whatever depth the diff turns out to need.
    709:The light depth's reviewers and the reviewers' model were chosen from what four light factory
    716:| 125 | 1 | 1 | code on haiku | behaviour: "no gate configured" said when no base branch was read | the behaviour reviewer, absent from the light depth |
    720:- **The behaviour reviewer joins the light depth**, since 125's miss was its own: the landing runs
    738:answers, the ledger, the depth the diff calls for, and which step the loop takes next (`build`,
    776:whole script: a change to the landing is reviewed in depth, a change elsewhere in `factory.py`

### Call 22

Command:
    sed -n 225,250p plugins/factory/README.md; sed -n 310,325p plugins/factory/README.md; sed -n 436,452p plugins/factory/README.md
Exit: 0
Output:
    ### The loop's states

    Every step `verdicts` can name (`STEPS` in `factory.py`), the stage the change is at, what moves it
    ```
    .sdlc/work/NNN-slug/
      build/round-<N>.md            the builder's reports, each ending with its ## Evidence
      build/round-<N>.evidence.md   what each builder session ran, from its own stream: a ## Run
                                    section a run, each Bash call's command, exit and output's tail;
                                    build/round-<N>.behaviour.evidence.md and build/land-<n>…
                                    likewise for the behaviour check's and the landing's replies,
                                    each read only while the records ledger vouches for it
      build/round-<N>.files         what each round's build left, hashed by path
      build/round-<N>.gate.md       opens GATE: PASS or GATE: FAIL, then each attempt of the gate;
                                    read only while the records ledger vouches for it, as every
                                    landing gate, build and accept record is
      runs/parked.md                PARKED: gate, then what is held, by whom, since, the retry, the
                                    deadline and the attempts: a busy host's park, vouched as a gate
                                    record is, removed by the next attempt that isn't busy
      reviews/round-<N>/<role>.md   each opens VERDICT: PASS or VERDICT: CHANGES, then - CHANGE: lines
      reviews/round-<N>/verified.md - KEPT: and - DROPPED: lines, one per change asked for, by its id

### Call 23

Command:
    grep -rn "snapshot" plugins/factory/skills plugins/factory/scripts/autopilot.py | head; sed -n 3735,3770p plugins/factory/scripts/factory.py
Exit: 0
Output:
            return emit({"refusals": [refusal]}, 1)
        if n < 1:
            return emit({"refusals": ["a round is 1 or more"]}, 1)
        base = _base(root)
        if base is None:
            return emit({"refusals": ["no base branch: set [git] base in .sdlc/config.toml"]}, 1)
        lines = [f"{digest}  {p}\n" for p, digest in _tree_hashes(root, base).items()]
        path = snapshot_path(folder, n)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(lines), encoding="utf-8", newline="\n")
        rel = path.relative_to(root).as_posix()
        return emit({"change": folder.name, "snapshot": rel, "paths": len(lines)})


    @command(
        "snapshot",
        "hash what a round's build left, for the next",
        arg("id"),
        arg("--round", dest="round", type=int, required=True),
    )

### Call 24

Command:
    sed -n 241,262p tests/factory_helpers.py; grep -n "_restart(root" tests/*.py | head -5; sed -n 5370,5380p plugins/factory/scripts/factory.py; grep -n "def claude\b\|def claude(" -A 25 tests/conftest.py | head -40
Exit: 0
Output:
    # What the builder resumes on when a task carries on its own session. Never `train-resolve`: the
    # resolver is a session of its own, with every change in the train, not one change's builder.
    RESUMES = ("fix", "rework", "decided", "mend", "resolve", "land-fix")
    # The mends `agent` has filed, `<role> <round>` a line: the record that holds each to once a round.
    MENDED = Path("runs") / "mended"
    # The names a record from before the verifier became the arbiter holds, each read as the name it
    293:def claude(tmp_path: Path, monkeypatch):
    294-    """A fake `claude` on PATH that records each call's argv and cwd; returns a reader for them."""
    295-    bin_dir = tmp_path / "claude-bin"
    296-    bin_dir.mkdir()
    297-    (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
    298-    (bin_dir / "claude").chmod(0o755)
    299-    log = tmp_path / "claude.jsonl"
    300-    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    301-    monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
    302-    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
    303-    monkeypatch.delenv("FAKE_CLAUDE_EXIT", raising=False)
    304-    monkeypatch.delenv("FAKE_CLAUDE_FIGURES", raising=False)
    305-    monkeypatch.delenv("FAKE_CLAUDE_REPLIES", raising=False)
    306-    return lambda: [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []

### Call 25

Command:
    sed -n 2517,2562p plugins/factory/scripts/factory.py; sed -n 5836,5857p plugins/factory/scripts/factory.py
Exit: 0
Output:
    ) -> str:
        """What a run of `task` for `role` is for, one of `PURPOSES`: a `rerun` when a row `earlier`
        in the change's `costs.jsonl` ran the same `RERUNNABLE` task for the same role in the same
        round (`rnd`) or landing round (`land`); else the task's own (`TASK_PURPOSE`), or, for
        `ROUND_PURPOSE`'s tasks, `build` in the run's `first` round (a restart's or an upgrade's) and
        `rework` after it. A row with no `task`, from before purposes, never matches. A run whose
        `claude` reported no figures writes no row (`cmd_agent()`), so the next try of the same task
        in the same round is never a `rerun` of it (nit -36)."""
        if task in RERUNNABLE:
            key, value = ("land", land) if task in LAND_TASKS else ("round", rnd)
            if any(
                r.get("task") == task and r.get("role") == role and r.get(key) == value for r in earlier
            ):
                return "rerun"
        if task in ROUND_PURPOSE:
            return "rework" if rnd is not None and rnd > first else "build"
        return TASK_PURPOSE[task]


    def cost_rows(folder: Path) -> list[dict]:

### Call 26

Command:
    grep -rn "RECORD_GLOBS\|answered" scripts/*.py | head; sed -n 110,135p plugins/factory/scripts/landing.py; grep -n "\.files\|build/round" plugins/factory/scripts/landing.py | head -20
Exit: 0
Output:
    def forged_records(root: Path, folder: Path) -> list[str]:
        """The records in change `folder` (`factory.RECORD_GLOBS`) the script didn't write
        (`factory.vouched()`), as paths from the folder, sorted: what `land` refuses (199)."""
        found = {p for pattern in factory.RECORD_GLOBS for p in folder.glob(pattern) if p.is_file()}
        return sorted(
            p.relative_to(folder).as_posix() for p in found if not factory.vouched(root, folder, p)
        )


    def _land_gate_state(root: Path, folder: Path, n: int, settled: bool = False) -> dict | None:
        """The gate on landing round `n`'s rebased change, as `_gate_state` reads a build's: None when
        the base branch names no check. `settled` reads a round already reviewed: its last attempt's
        verdict stands whatever `HEAD` is now, which the landing's own record and later rebases move.
        In a train, the tip's PASS covers every change stacked under it (`train_names()`)."""
        base = factory._base(root)
        command = factory._base_check(root, base) if base else None
        if command is None:
            return None
        # In a train the tip's gate stands in for each change's own: a PASS on a commit that has the
        # change's stacked commit as an ancestor gated this change as it stands in the stack.

### Call 27

Command:
    grep -rn 'glob(' plugins/factory/scripts/*.py scripts/factory_records.py scripts/board.py | grep -i "round\|build" | head -20
Exit: 0
Output:
    plugins/factory/scripts/landing.py:743:    if list(folder.glob("build/land-*.ask.md")):
    plugins/factory/scripts/landing.py:1769:        if list(folder.glob("build/land-*.ask.md")):
    scripts/factory_records.py:350:        if any((folder / "build").glob("round-*.md")) or (folder / STOPPED).exists():
    scripts/factory_records.py:424:    names = [p.stem[6:] for p in (folder / "build").glob("round-*.md")]
    scripts/factory_records.py:427:        int(p.name[6:]) for p in (folder / "reviews").glob("round-*")
    scripts/factory_records.py:525:    dirs = [p for p in base.glob("round-*") if p.is_dir() and p.name[6:].isdigit()]
    scripts/factory_records.py:550:        int(p.stem[6:]) for p in (folder / "build").glob("round-*.md") if p.stem[6:].isdigit()
    scripts/factory_records.py:601:    for file in (folder / "reviews" / f"round-{n}").glob("*.md"):
    plugins/factory/scripts/factory.py:1682:    names = [p.stem[6:] for p in (folder / "build").glob("round-*.md")]
    plugins/factory/scripts/factory.py:2316:        p for p in (folder / "build").glob(f"round-*{suffix}") if p.name[6 : -len(suffix)].isdigit()
    plugins/factory/scripts/factory.py:2424:    for path in (folder / "build").glob("round-*.upgraded.md"):
    plugins/factory/scripts/factory.py:2457:        int(p.name[6:]) for p in (folder / "reviews").glob("round-*")
    plugins/factory/scripts/factory.py:2618:        sources += [(f, f"{f.stem} round {path.name[6:]}") for f in sorted(path.glob("*.md"))]
    plugins/factory/scripts/factory.py:2969:    for path in sorted((folder / "build").glob("round-*.md")):
    plugins/factory/scripts/factory.py:6910:    if any(UPGRADED_FILE_RE.match(p.name) for p in (folder / "build").glob("round-*.upgraded.md")):

### Call 28

Command:
    sed -n 420,430p scripts/factory_records.py; sed -n 2602,2630p plugins/factory/scripts/factory.py; sed -n 2961,2990p plugins/factory/scripts/factory.py
Exit: 0
Output:
            if not m:
                continue
            for line in unfenced_lines(path.read_text(encoding="utf-8")):
                if b := BUILT_RE.match(line):
                    built[b.group(1)] = max(built.get(b.group(1), 0), int(m.group(1)))
        found = []
        for d in lines:
            if d["kind"] != "default" or d["source"].startswith("builder"):
                continue
            # A source naming no round (a supervisor's) reads as round 0: any `- BUILT:` line counts.
            raised = re.search(r"round (\d+)$", d["source"])
            if built.get(d["id"], 0) > (int(raised.group(1)) if raised else 0):
                continue
            found.append({"id": d["id"], "source": d["source"], "question": d["text"]})
        return found


    def cmd_ask(root: Path, ident: str, answered: str | None) -> int:
        """What the person has to decide on a change at `stage: test`, for `/sdlc-factory:decide`,
        writing nothing: the approver's `decision`; `items`, every open ledger line in id order, each

### Call 29

Command:
    cat >> tests/test_factory_agent.py <<'EOF'


    # ---------------------------------------------------------------- an answer's round (257)


    ANSWERS = (
        "# Decisions\n\n"
        "- [x] D1 (code round 1, blocking): Soft delete or hard? → decided: soft\n"
        "- [x] D2 (code round 1, blocking): Page at 50 or 100? → decided: 50\n"
    )


    def _answering(root: Path, monkeypatch) -> Path:
        """Round 1 reviewed and passed, two of its reviewer's decisions answered, the builder's session
        on record, and a stand-in builder that answers with a short report."""
        folder = root / ".sdlc" / "work" / NAME
        _round(root, 1)
        (folder / "decisions.md").write_text(ANSWERS, encoding="utf-8")
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered it."], None, None))
        return folder


    def _decide(root: Path, capsys, decision: str) -> dict:
        code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, decision)
        assert code == 0, out
        return out


    @pytest.mark.portable
    def test_a_decided_round_records_its_answer(tmp_path, capsys, monkeypatch) -> None:
        """257 R1: a `decided` that creates the round's report writes its answered record, vouched,
        naming the answer and the report's hash as written."""
        root = _change(tmp_path)
        folder = _answering(root, monkeypatch)
        _decide(root, capsys, "D1")
        record = folder / "build" / "round-2.answered.md"
        report = (folder / "build" / "round-2.md").read_text(encoding="utf-8")
        assert factory.read_answered(folder, 2) == {
            "decisions": ["D1"],
            "report": factory._record_digest(report),
        }
        assert record.read_text(encoding="utf-8").splitlines()[0] == "ANSWERED: D1"
        assert factory.vouched(root, folder, record)


    @pytest.mark.portable
    def test_a_second_answer_adds_to_the_record(tmp_path, capsys, monkeypatch) -> None:
        """257 R2: a second `decided` appending to a report only answers wrote keeps the record, both
        ids and the new report's hash, vouched again."""
        root = _change(tmp_path)
        folder = _answering(root, monkeypatch)
        _decide(root, capsys, "D1")
        _decide(root, capsys, "D2")
        report = (folder / "build" / "round-2.md").read_text(encoding="utf-8")
        assert report.count("Answered it.") == 2
        assert factory.read_answered(folder, 2) == {
            "decisions": ["D1", "D2"],
            "report": factory._record_digest(report),
        }
        assert factory.vouched(root, folder, folder / "build" / "round-2.answered.md")


    @pytest.mark.portable
    def test_a_decided_append_to_other_work_records_nothing(tmp_path, capsys, monkeypatch) -> None:
        """257 R2: an answer added to a round the builder's own work wrote (a rework's) writes no
        record, and neither does one added after that work changed a recorded report."""
        root = _change(tmp_path)
        folder = _answering(root, monkeypatch)
        _build_report(root, 2)
        _decide(root, capsys, "D1")
        assert not (folder / "build" / "round-2.answered.md").exists()
        # A recorded round a gate fix then added to: the next answer leaves the record as it was.
        other = _change(tmp_path / "other")
        folder = _answering(other, monkeypatch)
        _decide(other, capsys, "D1")
        record = folder / "build" / "round-2.answered.md"
        before = record.read_text(encoding="utf-8")
        report = folder / "build" / "round-2.md"
        report.write_text(report.read_text(encoding="utf-8") + "\nFixed it.\n", encoding="utf-8")
        _decide(other, capsys, "D2")
        assert record.read_text(encoding="utf-8") == before
    EOF
    uv run --group dev pytest -q tests/test_factory_agent.py -k "answer or decided_append" 2>&1 | tail -8
Exit: 0
Output:
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-1258/test_a_decided_append_to_other0/other/repo/.sdlc/work/008-reopen-drafts/build/round-2.

    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
    =========================== short test summary info ============================
    FAILED tests/test_factory_agent.py::test_a_decided_round_records_its_answer
    FAILED tests/test_factory_agent.py::test_a_second_answer_adds_to_the_record
    FAILED tests/test_factory_agent.py::test_a_decided_append_to_other_work_records_nothing
    3 failed, 15 passed, 88 deselected in 5.23s

### Call 30

Command:
    python3 - <<'EOF'
    p = "plugins/factory/scripts/factory.py"
    s = open(p).read()
    s = s.replace('''GATE_FIXES = 2
    ''', '''GATE_FIXES = 2
    # The most paths an answer's round may change and still be reviewed narrowed (`answer_round()`):
    # past it, the round's reviewers are the run's whole list again.
    ANSWER_DELTA_PATHS = 5
    ''', 1)
    old = '''def emit(out: dict, code: int = 0) -> int:'''
    new = '''def reworked(folder: Path, n: int) -> list[str] | None:
        """The paths round `n`'s build changed since round `n - 1`'s, by their snapshots: every
        changed path in round 1. None when a snapshot is missing, so the reviewers read it all."""
        now = read_snapshot(folder, n)
        if now is None:
            return None
        if n == 1:
            return sorted(now)
        before = read_snapshot(folder, n - 1)
        if before is None:
            return None
        return sorted(p for p in set(now) | set(before) if now.get(p) != before.get(p))


    # A round only answers wrote (257): `build/round-<N>.answered.md`, each answer's id on an
    # `ANSWERED:` line, then the hash of the report as the last answer left it. Written by
    # `agent --task decided` alone, vouched by the records ledger before it is written.
    ANSWERED_RE = re.compile(r"^ANSWERED: (D\\d+)\\s*$")
    ANSWER_REPORT_RE = re.compile(r"^REPORT: ([0-9a-f]{64})\\s*$")


    def answered_path(folder: Path, n: int) -> Path:
        return folder / "build" / f"round-{n}.answered.md"


    def answered_text(ids: list[str], report: str) -> str:
        """The answered record for `ids`, the report's text as it stands being `report`."""
        lines = [f"ANSWERED: {i}" for i in ids] + [f"REPORT: {_record_digest(report)}"]
        return "\\n".join(lines) + "\\n"


    def read_answered(folder: Path, n: int) -> dict | None:
        """Round `n`'s answered record as `{"decisions", "report"}`, or None when it is missing or a
        line of it won't read: the ids in order, then the one `REPORT:` line, last."""
        path = answered_path(folder, n)
        try:
            lines = [x for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]
        except (OSError, UnicodeDecodeError):
            return None
        if not lines or not (last := ANSWER_REPORT_RE.match(lines[-1])):
            return None
        ids = [m.group(1) if (m := ANSWERED_RE.match(x)) else None for x in lines[:-1]]
        if not ids or None in ids:
            return None
        return {"decisions": ids, "report": last.group(1)}


    def record_answer(root: Path, folder: Path, report: Path, decided: str, before: str | None) -> bool:
        """Write round `report`'s answered record for `decided`, after the ledger vouches for it, and
        say whether it was written: when `decided` created the report (`before` None), or added to
        one whose record is vouched and holds the hash of `before`, the report before the append.
        Any other report holds work besides the answers, and gets none."""
        n = int(report.name[len("round-") : -len(".md")])
        path = answered_path(folder, n)
        ids = [decided]
        if before is not None:
            old = read_answered(folder, n)
            if old is None or old["report"] != _record_digest(before):
                return False
            if not vouched(root, folder, path):
                return False
            ids = list(dict.fromkeys([*old["decisions"], decided]))
        text = answered_text(ids, report.read_text(encoding="utf-8"))
        try:
            _vouch(root, folder, path, text)
        except OSError:
            return False
        path.write_text(text, encoding="utf-8", newline="\\n")
        return True


    def emit(out: dict, code: int = 0) -> int:'''
    assert old in s
    s = s.replace(old, new, 1)
    s = s.replace('''    "build/*.evidence.md",
        "runs/parked.md",
    )''', '''    "build/*.evidence.md",
        "build/round-*.answered.md",
        "runs/parked.md",
    )''', 1)
    old = '''    if append:
            before = target.read_text(encoding="utf-8")
            text = before + ("" if before.endswith("\\n") else "\\n") + "\\n" + text
        target.write_text(text, encoding="utf-8", newline="\\n")
    '''
    new = '''    before = target.read_text(encoding="utf-8") if append else None
        if before is not None:
            text = before + ("" if before.endswith("\\n") else "\\n") + "\\n" + text
        target.write_text(text, encoding="utf-8", newline="\\n")
        # A round only answers wrote is recorded, so its review reads what they changed (257).
        if task == "decided":
            out["answered"] = record_answer(root, folder, target, decided, before)
    '''
    assert old in s
    s = s.replace(old, new, 1)
    open(p, "w").write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_agent.py -k "answer or decided_append" 2>&1 | tail -4
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..................                                                       [100%]
    18 passed, 88 deselected in 4.46s

### Call 31

Command:
    sed -n 1,40p tests/test_evidence_record.py | grep -n "import\|from\|_change\|NAME" ; cat >> tests/test_evidence_record.py <<'EOF'


    @pytest.mark.portable
    def test_an_answer_record_is_a_vouched_record(tmp_path) -> None:
        """257 R12: a round's answered record is one the ledger vouches for, so the landing names one
        the script didn't write, and not one it did."""
        assert "build/round-*.answered.md" in factory.RECORD_GLOBS
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _build_report(root, 2)
        report = folder / "build" / "round-2.md"
        assert factory.record_answer(root, folder, report, "D1", None)
        assert factory.landing.forged_records(root, folder) == []
        record = folder / "build" / "round-2.answered.md"
        record.write_text(record.read_text(encoding="utf-8").replace("D1", "D9"), encoding="utf-8")
        assert factory.landing.forged_records(root, folder) == ["build/round-2.answered.md"]
    EOF
    grep -n "^from factory_helpers" -A 20 tests/test_evidence_record.py | head -25
Exit: 0
Output:
    17-from test_prompts import Case, _reviewed
    18-from test_prompts import factory as prompted
    19-
    20-STREAM = Path(__file__).resolve().parent / "fixtures" / "stream-bash-calls.jsonl"
    21-SCRIPTS = Path(__file__).resolve().parents[1] / "plugins" / "factory" / "scripts"
    22-
    23-# ---------------------------------------------------------------- R1: the mend names its problems
    24-
    25-BUILDER = "build/round-1.md: `./check.sh` has no `exit:` line"
    26-BEHAVIOUR = "reviews/round-1/behaviour.md's `## Evidence` shows no command run (`$ <command>`)"
    27-OTHER = "reviews/round-1/verified.md: C2 answered twice"
    28-
    29-
    30-def test_the_evidence_mend_names_each_problem(tmp_path, monkeypatch) -> None:
    31-    """R1: a builder mend, a behaviour mend and a behaviour land-mend each name every problem
    32-    found in that role's reply, and no other role's."""
    33-    problems = [BUILDER, BEHAVIOUR, OTHER]
    34-    case = Case(tmp_path / "build", monkeypatch)
    35-    state = _reviewed(1, next="stop", problems=problems, mend=["builder"])
    36-    told = case.task(state, "mend", "builder")

### Call 32

Command:
    sed -i '' 's/^from factory_helpers import NAME, _change, _git, _run, factory, sdlc$/from factory_helpers import NAME, _build_report, _change, _git, _run, factory, sdlc/' tests/test_evidence_record.py && python3 - <<'EOF'
    p = "plugins/factory/scripts/run_state.py"
    s = open(p).read()
    start = s.index("def reworked(")
    end = s.index("def _untouched(")
    s = s[:start] + s[end:]
    s = s.replace('out["reworked"] = reworked(folder, built)', 'out["reworked"] = factory.reworked(folder, built)')
    s = s.replace("""rework is handed (`cheap_nits()`), what a rework changed (`reworked()`), whether the approver's""",
    """rework is handed (`cheap_nits()`), whether the approver's""")
    open(p, "w").write(s)
    p = "tests/test_modules.py"
    s = open(p).read()
    s = s.replace('    "cheap_nits",\n    "reworked",\n', '    "cheap_nits",\n', 1)
    open(p, "w").write(s)
    EOF
    sed -n 1,12p plugins/factory/scripts/run_state.py; uv run --group dev pytest -q tests/test_evidence_record.py -k answer tests/test_modules.py 2>&1 | tail -3
Exit: 0
Output:
    """run_state — the build loop's one reading, apart from `factory.py`, where every change meets it.

    What lives here is `loop_state()`, the one reading of a build run that `verdicts` prints and
    `agent` builds its prompt from, and the helpers only it calls: the early stop (`early_stop()`),
    what earlier rounds settled (`settled()`), the untouched changes (`_untouched()`), the cheap nits a
    rework is handed (`cheap_nits()`), whether the approver's
    reply disagrees with itself (`decision_preamble()`), the open defaults a READY may not carry to
    the landing (`uncarried()`), an ESCALATE with no reason the script reads (`unreasoned()`), and
    the gate as it stands (`_gate_state()`, `read_gate()`) and the park in front of it
    (`_park_state()`). It decides from the rounds alone,
    reading no state file but `runs/mended` and the vouched `runs/parked.md`, and the clock only for a
    park, as `now`, which its caller may give (222 R7); it writes nothing, and runs no process but the
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed, 82 deselected in 0.21s
    [This command modified 1 file you've previously read: tests/test_modules.py. Call Read before editing.]

### Call 33

Command:
    cat >> tests/factory_helpers.py <<'EOF'


    # ---------------------------------------------------------------- an answer's round (257)


    ANSWER_LEDGER = (
        "# Decisions\n\n- [x] D1 (code round 1, blocking): Soft delete or hard? → decided: soft\n"
    )


    def _answered_round(root: Path, capsys, monkeypatch, *paths: str) -> Path:
        """Round 1 built (`src/a.py`), snapshotted and passed by every reviewer the run names, then
        D1's answer through `agent --task decided`, its builder writing each of `paths`, as round 2,
        snapshotted: a round only the answer wrote."""
        folder = root / ".sdlc" / "work" / NAME
        _touch(root, "src/a.py")
        _build_report(root, 1)
        _run(capsys, factory.cmd_snapshot, root, "008", 1)
        for role in _verdicts(root, capsys)["missing"]:
            _review(root, 1, role, "VERDICT: PASS")
        (folder / "decisions.md").write_text(ANSWER_LEDGER, encoding="utf-8")
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")

        def session(argv, cwd):
            for p in paths:
                (root / p).parent.mkdir(parents=True, exist_ok=True)
                (root / p).write_text("answered\n", encoding="utf-8")
            return 0, ["Answered it.\n" + EVIDENCE], None, None

        monkeypatch.setattr(factory, "_claude", session)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
        assert code == 0 and out["answered"], out
        _run(capsys, factory.cmd_snapshot, root, "008", 2)
        return folder
    EOF
    cat >> tests/test_factory_loop.py <<'EOF'


    # ---------------------------------------------------------------- an answer's round (257)


    def _sensitive_on_main(root: Path, listed: str) -> None:
        """Commit `[review] sensitive = [listed]` as the base branch's config, back on the change."""
        _git(root, "checkout", "-q", "main")
        (root / ".sdlc").mkdir(exist_ok=True)
        text = f'[review]\nsensitive = ["{listed}"]\n'
        (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
        _git(root, "add", ".sdlc/config.toml")
        _git(root, "commit", "-q", "-m", "sensitive")
        _git(root, "checkout", "-q", NAME)


    def test_an_answer_round_reviews_with_the_narrowed_list(tmp_path, capsys, monkeypatch) -> None:
        """257 R3, R8: a round only D1's answer wrote, on one path no rule widens, is reviewed by code,
        test, behaviour and the docs reviewer its delta calls for, never security, and says why."""
        root = _change(tmp_path)
        _answered_round(root, capsys, monkeypatch, "src/b.py")
        out = _verdicts(root, capsys)
        assert (out["next"], out["round"]) == ("review", 2)
        assert "security" in out["reviewers"], "the run itself is at the full depth"
        assert out["missing"] == ["code", "test", "behaviour", "docs"]
        assert out["answered"] == {
            "round": 2,
            "narrowed": True,
            "why": "round 2's only new work is the answer to D1, on 1 path(s)",
            "decisions": ["D1"],
            "delta": ["src/b.py"],
            "reviewers": ["code", "test", "behaviour", "docs"],
        }


    def _stale(root: Path, folder: Path) -> str:
        report = folder / "build" / "round-2.md"
        report.write_text(report.read_text(encoding="utf-8") + "\nFixed it.\n", encoding="utf-8")
        return "round 2's report holds work besides the answer"


    def _unvouched(root: Path, folder: Path) -> str:
        record = folder / "build" / "round-2.answered.md"
        record.write_text("ANSWERED: D1\n" + record.read_text(encoding="utf-8"), encoding="utf-8")
        return "round 2's report holds work besides the answer"


    def _no_snapshot(root: Path, folder: Path) -> str:
        (folder / "build" / "round-2.files").unlink()
        return "no snapshot to read round 2's delta from"


    def _unsettled(root: Path, folder: Path) -> str:
        _review(root, 1, "code", "VERDICT: CHANGES", "src/a.py:1: rename it")
        return "round 1 isn't a settled round of this run"


    def _kept(root: Path, folder: Path) -> str:
        _review(root, 1, "code", "VERDICT: CHANGES", "src/a.py:1: rename it")
        _verified(root, 1, kept=["code: src/a.py:1: rename it"])
        return "round 1 kept changes no rework made"


    @pytest.mark.parametrize(
        "spoil",
        [_stale, _unvouched, _no_snapshot, _unsettled, _kept],
        ids=["report-changed", "record-unvouched", "no-snapshot", "unsettled", "kept"],
    )
    def test_an_answer_round_reviews_in_full_when_in_doubt(tmp_path, capsys, monkeypatch, spoil):
        """257 R4: a record the report or the ledger no longer bears out, a missing snapshot, and a
        round before that isn't settled or kept changes each give the run's whole list, and why."""
        root = _change(tmp_path)
        folder = _answered_round(root, capsys, monkeypatch, "src/b.py")
        why = spoil(root, folder)
        out = _verdicts(root, capsys)
        assert (out["next"], out["round"]) == ("review", 2), out["problems"]
        assert out["missing"] == out["reviewers"] and "security" in out["missing"]
        assert (out["answered"]["narrowed"], out["answered"]["why"]) == (False, why)
        assert out["answered"]["reviewers"] == out["reviewers"]


    def test_an_answer_touching_a_sensitive_path_brings_security_back(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """257 R4: the delta matched against the base branch's `[review] sensitive`."""
        root = _change(tmp_path, config='[review]\nsensitive = ["src/secret/"]\n')
        _answered_round(root, capsys, monkeypatch, "src/secret/key.py")
        out = _verdicts(root, capsys)
        assert out["missing"] == out["reviewers"] and "security" in out["missing"]
        assert out["answered"]["why"] == "the delta touches sensitive path(s) src/secret/key.py"
        assert out["answered"]["narrowed"] is False


    def test_an_answer_past_the_size_reviews_in_full(tmp_path, capsys, monkeypatch) -> None:
        """257 R4: more than `ANSWER_DELTA_PATHS` paths changed."""
        assert factory.ANSWER_DELTA_PATHS == 5
        root = _change(tmp_path)
        _answered_round(root, capsys, monkeypatch, *(f"src/n{i}.py" for i in range(6)))
        out = _verdicts(root, capsys)
        assert out["missing"] == out["reviewers"] and "security" in out["missing"]
        assert out["answered"]["why"] == "the delta changes 6 paths, past 5"


    def test_an_answer_no_reviewer_is_called_for_reviews_in_full(tmp_path, capsys, monkeypatch):
        """257 R4: a run of security and docs alone, and a delta under `tests/`, which calls neither
        the docs reviewer nor any other in."""
        root = _change(tmp_path)
        _on_main(root, 'reviewers = ["security"]\n')
        _answered_round(root, capsys, monkeypatch, "tests/test_b.py")
        out = _verdicts(root, capsys)
        assert out["reviewers"] == ["security", "docs"]
        assert out["missing"] == ["security", "docs"]
        assert out["answered"]["why"] == "no reviewer of this run is one an answer's delta calls for"


    def test_a_rework_round_an_answer_adds_to_reviews_in_full(tmp_path, capsys, monkeypatch) -> None:
        """257 R5: round 2 written by a rework, then an answer added to it: every reviewer."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _round(root, 1, code="CHANGES")
        _review(root, 1, "docs", "VERDICT: PASS")
        _verified(root, 1, kept=["code: code fix 1"])
        _build_report(root, 2)
        (folder / "decisions.md").write_text(ANSWER_LEDGER, encoding="utf-8")
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered."], None, None))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
        assert code == 0 and out["answered"] is False, out
        out = _verdicts(root, capsys)
        assert (out["next"], out["round"]) == ("review", 2)
        assert out["missing"] == out["reviewers"] and "security" in out["missing"]
        assert out["answered"] is None


    def test_a_restart_round_reviews_in_full(tmp_path, capsys, monkeypatch) -> None:
        """257 R6: a restart's round is a fresh build, and an answer added to it is no record."""
        root = _change(tmp_path)
        folder = _escalated(root)
        code, out = _restart(root, capsys)
        assert code == 0, out
        _build_report(root, 4)
        (folder / "decisions.md").write_text(
            (folder / "decisions.md").read_text(encoding="utf-8") + ANSWER_LEDGER.split("\n\n")[1],
            encoding="utf-8",
        )
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered."], None, None))
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
        code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
        assert code == 0 and out["answered"] is False, out
        out = _verdicts(root, capsys)
        assert (out["next"], out["round"]) == ("review", 4)
        assert out["missing"] == out["reviewers"] and "security" in out["missing"]


    def test_a_narrowed_round_completes_on_its_own_list(tmp_path, capsys, monkeypatch) -> None:
        """257 R7: once its narrowed reviewers filed, the round is complete: all PASS is `approve`, a
        CHANGES `arbitrate`, never a review asking security."""
        root = _change(tmp_path)
        _answered_round(root, capsys, monkeypatch, "src/b.py")
        for role in ("code", "test", "behaviour", "docs"):
            _review(root, 2, role, "VERDICT: PASS")
        out = _verdicts(root, capsys)
        assert (out["next"], out["round"], out["missing"], out["answered"]) == ("approve", 2, [], None)
        assert out["rounds"][-1]["complete"] is True
        _review(root, 2, "code", "VERDICT: CHANGES", "src/b.py:1: rename it")
        assert (_verdicts(root, capsys)["next"], _verdicts(root, capsys)["round"]) == ("arbitrate", 2)


    def test_a_rule_flipping_asks_the_rest(tmp_path, capsys, monkeypatch) -> None:
        """257 R7: a narrowed round reads incomplete again once a rule widens it, here the base
        branch's sensitive list growing to cover its delta, and the reviewers it lacks are asked."""
        root = _change(tmp_path)
        _answered_round(root, capsys, monkeypatch, "src/b.py")
        for role in ("code", "test", "behaviour", "docs"):
            _review(root, 2, role, "VERDICT: PASS")
        assert _verdicts(root, capsys)["next"] == "approve"
        _sensitive_on_main(root, "src/b.py")
        out = _verdicts(root, capsys)
        assert (out["next"], out["round"], out["missing"]) == ("review", 2, ["security"])
        assert out["answered"]["why"] == "the delta touches sensitive path(s) src/b.py"


    def test_answered_is_null_without_a_record(tmp_path, capsys) -> None:
        """257 R8: a round with no answered record, and every step but `review`, says null."""
        root = _change(tmp_path)
        _build_report(root, 1)
        out = _verdicts(root, capsys)
        assert out["next"] == "review" and out["answered"] is None
        assert _verdicts(_change(tmp_path / "other"), capsys)["answered"] is None


    def test_the_readme_names_the_answer_round() -> None:
        """257 R13: the factory README says the record and its bound, and `verdicts` its field."""
        text = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
        assert "round-<N>.answered.md" in text and "ANSWER_DELTA_PATHS" in text
        assert "`answered`" in inspect.getdoc(factory.cmd_verdicts)
    EOF
    python3 - <<'EOF'
    p = "tests/test_factory_loop.py"
    s = open(p).read()
    s = s.replace("from factory_helpers import (\n    FULL,\n", "from factory_helpers import (\n    ANSWER_LEDGER,\n    FULL,\n", 1)
    s = s.replace("    _all = None\n", "")
    s = s.replace("    _main_moves,\n", "    _answered_round,\n    _main_moves,\n    _on_main,\n", 1)
    open(p, "w").write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_loop.py -k "answer or restart_round or narrowed or flipping" 2>&1 | tail -20
Exit: 0
Output:
    E       assert ('round-<N>.answered.md' in '# sdlc-factory — agents for the change loop, optional\n\nA companion to the `sdlc` plugin. `sdlc` on its own is **man...he idea behind zazencodes\' "Software\nFactory for Claude Code"; no text of

    tests/test_factory_loop.py:1980: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_loop.py::test_an_answer_round_reviews_with_the_narrowed_list
    FAILED tests/test_factory_loop.py::test_an_answer_round_reviews_in_full_when_in_doubt[report-changed]
    FAILED tests/test_factory_loop.py::test_an_answer_round_reviews_in_full_when_in_doubt[record-unvouched]
    FAILED tests/test_factory_loop.py::test_an_answer_round_reviews_in_full_when_in_doubt[no-snapshot]
    FAILED tests/test_factory_loop.py::test_an_answer_round_reviews_in_full_when_in_doubt[unsettled]
    FAILED tests/test_factory_loop.py::test_an_answer_round_reviews_in_full_when_in_doubt[kept]
    FAILED tests/test_factory_loop.py::test_an_answer_touching_a_sensitive_path_brings_security_back
    FAILED tests/test_factory_loop.py::test_an_answer_past_the_size_reviews_in_full
    FAILED tests/test_factory_loop.py::test_an_answer_no_reviewer_is_called_for_reviews_in_full
    FAILED tests/test_factory_loop.py::test_a_rework_round_an_answer_adds_to_reviews_in_full
    FAILED tests/test_factory_loop.py::test_a_restart_round_reviews_in_full - Ass...
    FAILED tests/test_factory_loop.py::test_a_narrowed_round_completes_on_its_own_list
    FAILED tests/test_factory_loop.py::test_a_rule_flipping_asks_the_rest - Asser...
    FAILED tests/test_factory_loop.py::test_answered_is_null_without_a_record - K...
    FAILED tests/test_factory_loop.py::test_the_readme_names_the_answer_round - a...
    15 failed, 21 passed, 92 deselected in 58.56s

### Call 34

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "answer or restart_round or narrowed or flipping" 2>&1 | grep -E "^E  " | sort | uniq -c | head -20
Exit: 0
Output:
       3 E
       1 E         - approve
       1 E         + review
       1 E         At index 0 diff: 'code' != 'security'
       1 E         At index 1 diff: 'security' != 'test'
       1 E         Left contains 3 more items, first extra item: 'test'
       1 E         Left contains one more item: 'docs'
       2 E         Use -v to get more diff
       1 E       assert ('round-<N>.answered.md' in '# sdlc-factory — agents for the change loop, optional\n\nA companion to the `sdlc` plugin. `sdlc` on its own is **man...he idea behind zazencodes\' "Software\nFactory for Claude Code"; no tex
       1 E       assert 1 == 0
       1 E       AssertionError: {'refusals': ['restart takes a tier 1 or 2 change at stage: test; 008-reopen-drafts is tier 2 at stage: design']}
       1 E       AssertionError: assert 'review' == 'approve'
       1 E       AssertionError: assert ['code', 'sec...iour', 'docs'] == ['code', 'tes...iour', 'docs']
       1 E       AssertionError: assert ['code', 'sec...iour', 'docs'] == ['security', 'docs']
      10 E       KeyError: 'answered'

### Call 35

Command:
    grep -n "_restart(root, capsys)" -B 12 tests/test_factory_decisions.py | grep -n "_change" | head -3
Exit: 0
Output:
    10:924-    root = _change(tmp_path, 2, "test")
    25:939-    root = _change(tmp_path, 2, "test")
    47:961-    root = _change(tmp_path, 2, "test")

### Call 36

Command:
    python3 - <<'EOF'
    p = "tests/test_factory_loop.py"
    s = open(p).read()
    old = '''    """257 R6: a restart's round is a fresh build, and an answer added to it is no record."""
        root = _change(tmp_path)'''
    assert old in s
    s = s.replace(old, '''    """257 R6: a restart's round is a fresh build, and an answer added to it is no record."""
        root = _change(tmp_path, 2, "test")''')
    old = '''    root = _change(tmp_path)
        _on_main(root, 'reviewers = ["security"]\\n')
    '''
    assert old in s
    s = s.replace(old, '''    root = _change(tmp_path)
        (root / ".sdlc" / "factory.toml").write_text('reviewers = ["security"]\\n', encoding="utf-8")
    ''')
    s = s.replace("    _answered_round,\n    _main_moves,\n    _on_main,\n", "    _answered_round,\n    _main_moves,\n")
    open(p, "w").write(s)

    p = "plugins/factory/scripts/factory.py"
    s = open(p).read()
    old = '''def emit(out: dict, code: int = 0) -> int:'''
    new = '''# The reviewers who always review a round only answers wrote; the docs and UI reviewers join it
    # by its delta, and security only when the whole list returns (`answer_round()`).
    ANSWER_REVIEWERS = ("code", "test", "behaviour")


    def answer_round(
        root: Path,
        folder: Path,
        cfg: dict,
        run: dict,
        rounds: list[dict],
        n: int,
        first: int,
        listed: list[str],
        docs: list[str],
    ) -> dict | None:
        """Round `n`'s reading as an answer's round (257), or None when it has no answered record:
        `reviewers`, the list the round is judged against, narrowed to what its delta (`reworked()`)
        calls for (`ANSWER_REVIEWERS`, the docs reviewer by `docs_review()` on the delta, the UI
        reviewers by `[ui] paths`, never security) only when every rule holds, else the run's whole
        list, the first rule that fails its `why`: the record vouched and bearing out the report as it
        stands, both snapshots there, round `n - 1` settled in this run (at or after `first`,
        complete, arbitrated) with no change kept, no path of the base branch's sensitive list
        (`listed`) touched, at most `ANSWER_DELTA_PATHS` paths, and someone left to review. `rounds`
        are read with their `complete` already judged up to round `n - 1`."""
        path = answered_path(folder, n)
        if not path.is_file():
            return None
        record = read_answered(folder, n)
        delta = reworked(folder, n)
        full = list(run["reviewers"])
        ids = record["decisions"] if record else []
        out = {"round": n, "narrowed": False, "decisions": ids, "delta": delta, "reviewers": full}
        report = folder / "build" / f"round-{n}.md"
        text = report.read_text(encoding="utf-8") if report.is_file() else None
        prev = next((r for r in rounds if r["round"] == n - 1), None)
        unarbitrated = bool(prev) and prev["verified"] is None and any(
            v["verdict"] == "CHANGES" for v in prev["reviews"].values()
        )
        ui = cfg.get("ui") or {}
        if record is None or text is None or record["report"] != _record_digest(text):
            why = f"round {n}'s report holds work besides the answer"
        elif not vouched(root, folder, path):
            why = f"round {n}'s report holds work besides the answer"
        elif delta is None:
            why = f"no snapshot to read round {n}'s delta from"
        elif prev is None or n - 1 < first or not prev["complete"] or unarbitrated:
            why = f"round {n - 1} isn't a settled round of this run"
        elif (prev["verified"] or {}).get("kept"):
            why = f"round {n - 1} kept changes no rework made"
        elif hit := risk_paths(delta, listed):
            shown = ", ".join(hit[:5]) + (f" and {len(hit) - 5} more" if len(hit) > 5 else "")
            why = f"the delta touches sensitive path(s) {shown}"
        elif len(delta) > ANSWER_DELTA_PATHS:
            why = f"the delta changes {len(delta)} paths, past {ANSWER_DELTA_PATHS}"
        else:
            calls = set(ANSWER_REVIEWERS)
            if docs_review(docs, [], delta, root):
                calls.add("docs")
            if run.get("ui") and risk_paths(delta, ui.get("paths") or []):
                calls.update(UI_REVIEWERS)
            narrowed = [r for r in full if r in calls]
            if not narrowed:
                why = "no reviewer of this run is one an answer's delta calls for"
            else:
                shown = ", ".join(ids)
                why = f"round {n}'s only new work is the answer to {shown}, on {len(delta)} path(s)"
                out.update(narrowed=True, reviewers=narrowed)
        return out | {"why": why}


    def emit(out: dict, code: int = 0) -> int:'''
    s = s.replace(old, new, 1)

    old = '''    base = _base(root)
        docs = reviewed_docs(root, base) if base else []
        run["docs"] = docs_review(docs, rounds, run["changed"], root)
        if run["docs"] and "docs" not in run["reviewers"]:
            run["reviewers"].append("docs")
        for r in rounds:
            r["complete"] = set(run["reviewers"]) <= set(r["reviews"])
        return rounds, problems, run
    '''
    new = '''    base = _base(root)
        docs = reviewed_docs(root, base) if base else []
        run["docs"] = docs_review(docs, rounds, run["changed"], root)
        if run["docs"] and "docs" not in run["reviewers"]:
            run["reviewers"].append("docs")
        # Each round only answers wrote is judged against its own reading (257), in order, so the
        # round after reads this one's `complete` as judged.
        restart = run["restart"]
        first = max(restart["round"] if restart else 1, upgrade["round"] if upgrade else 1)
        listed = _sensitive(root, base) if base else []
        run["answered"] = {}
        for n in sorted({r["round"] for r in rounds} | {build_round(folder)} - {0}):
            reading = answer_round(root, folder, cfg, run, rounds, n, first, listed, docs)
            if reading:
                run["answered"][n] = reading
            expected = reading["reviewers"] if reading else run["reviewers"]
            for r in rounds:
                if r["round"] == n:
                    r["complete"] = set(expected) <= set(r["reviews"])
        return rounds, problems, run
    '''
    assert old in s
    s = s.replace(old, new, 1)
    open(p, "w").write(s)

    p = "plugins/factory/scripts/run_state.py"
    s = open(p).read()
    old = '''    elif unreviewed:
            out["next"], out["round"], out["missing"] = "review", built, list(run["reviewers"])
        elif not last["complete"]:
            out["next"], out["round"] = "review", last["round"]
            out["missing"] = [r for r in run["reviewers"] if r not in last["reviews"]]
    '''
    new = '''    elif unreviewed:
            # A round only answers wrote is reviewed by the list its delta calls for (257).
            expected = (run["answered"].get(built) or run)["reviewers"]
            out["next"], out["round"], out["missing"] = "review", built, list(expected)
        elif not last["complete"]:
            out["next"], out["round"] = "review", last["round"]
            expected = (run["answered"].get(last["round"]) or run)["reviewers"]
            out["missing"] = [r for r in expected if r not in last["reviews"]]
    '''
    assert old in s
    s = s.replace(old, new, 1)
    old = '''    # The cheap nits a rework is handed,'''
    new = '''    # The round's reading as an answer's round, at a review alone (257).
        out["answered"] = run["answered"].get(out["round"]) if out["next"] == "review" else None
        # The cheap nits a rework is handed,'''
    assert old in s
    s = s.replace(old, new, 1)
    s = s.replace('''(`_park_state()`). It decides from the rounds alone,
    reading no state file but `runs/mended` and the vouched `runs/parked.md`, and''', '''(`_park_state()`). It decides from the rounds alone,
    reading no state file but `runs/mended`, the vouched `runs/parked.md` and the vouched answered
    records (`build/round-<N>.answered.md`, `factory.answer_round()`), and''')
    open(p, "w").write(s)
    EOF
    grep -n "vouched answered" plugins/factory/scripts/run_state.py; uv run --group dev pytest -q tests/test_factory_loop.py -k "answer or restart_round or narrowed or flipping" 2>&1 | tail -8
Exit: 0
Output:
    11:reading no state file but `runs/mended`, the vouched `runs/parked.md` and the vouched answered
    E       assert ('round-<N>.answered.md' in '# sdlc-factory — agents for the change loop, optional\n\nA companion to the `sdlc` plugin. `sdlc` on its own is **man...he idea behind zazencodes\' "Software\nFactory for Claude Code"; no text of

    tests/test_factory_loop.py:1979: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_loop.py::test_an_answer_touching_a_sensitive_path_brings_security_back
    FAILED tests/test_factory_loop.py::test_a_restart_round_reviews_in_full - Fil...
    FAILED tests/test_factory_loop.py::test_the_readme_names_the_answer_round - a...
    3 failed, 33 passed, 92 deselected in 31.80s

### Call 37

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "sensitive_path_brings or restart_round" 2>&1 | grep -E "^E  |Error" | head -20
Exit: 0
Output:
    E       assert "round 1 isn'...d of this run" == 'the delta to...secret/key.py'
    E
    E         - the delta touches sensitive path(s) src/secret/key.py
    E         + round 1 isn't a settled round of this run
    tests/test_factory_loop.py:1872: AssertionError
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-1269/test_a_restart_round_reviews_i0/repo/.sdlc/work/008-reopen-drafts/decisions.md'
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError

### Call 38

Command:
    python3 - <<'EOF'
    p = "tests/test_factory_loop.py"
    s = open(p).read()
    old = '''    _answered_round(root, capsys, monkeypatch, "src/secret/key.py")
        out = _verdicts(root, capsys)'''
    new = '''    _answered_round(root, capsys, monkeypatch, "src/secret/key.py")
        # Round 1 ran light; the run is full now, so round 1 owes security to be settled.
        assert _verdicts(root, capsys)["answered"]["why"] == "round 1 isn't a settled round of this run"
        _review(root, 1, "security", "VERDICT: PASS")
        out = _verdicts(root, capsys)'''
    assert old in s
    s = s.replace(old, new)
    old = '''    (folder / "decisions.md").write_text(
            (folder / "decisions.md").read_text(encoding="utf-8") + ANSWER_LEDGER.split("\\n\\n")[1],
            encoding="utf-8",
        )
    '''
    assert old in s
    s = s.replace(old, '''    (folder / "decisions.md").write_text(ANSWER_LEDGER, encoding="utf-8")
    ''')
    open(p, "w").write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_loop.py -k "sensitive_path_brings or restart_round" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Output:
    2 passed, 126 deselected in 3.74s

### Call 39

Command:
    cat >> tests/test_factory_depth.py <<'EOF'


    @pytest.mark.parametrize("config", [None, LISTED], ids=["full", "light"])
    def test_an_answer_record_never_moves_the_runs_depth(tmp_path, capsys, monkeypatch, config):
        """257 R9: the same change read with its answered record and without it has the same depth,
        why, reviewers, sensitive paths, limit and first: only the round's list narrows."""
        root = _change(tmp_path, config=config)
        folder = _answered_round(root, capsys, monkeypatch, "src/b.py")
        keys = ("depth", "why", "reviewers", "sensitive", "limit", "first")
        narrowed = _verdicts(root, capsys)
        assert narrowed["answered"]["narrowed"] is True
        (folder / "build" / "round-2.answered.md").unlink()
        whole = _verdicts(root, capsys)
        assert whole["answered"] is None
        assert {k: narrowed[k] for k in keys} == {k: whole[k] for k in keys}
    EOF
    sed -i '' 's/^    _build_report,\n    _change,/&/' tests/test_factory_depth.py && python3 - <<'EOF'
    p = "tests/test_factory_depth.py"
    s = open(p).read()
    s = s.replace("    ROOT,\n    _build_report,\n", "    ROOT,\n    _answered_round,\n    _build_report,\n", 1)
    open(p, "w").write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_depth.py -k answer_record 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed, 64 deselected in 3.80s

### Call 40

Command:
    python3 - <<'EOF'
    p = "tests/test_factory_agent.py"
    s = open(p).read()
    s = s.replace("from factory_helpers import (\n    FACTORY_PY,\n", "from factory_helpers import (\n    FACTORY_PY,\n    _answered_round,\n", 1)
    s += '''

    def _review_prompt(root: Path, capsys, monkeypatch, role: str) -> tuple[int, dict, list]:
        """`agent --task review --role <role>` with a stand-in session that keeps its argv."""
        seen = []
        reply = "VERDICT: PASS\\n"
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: seen.append(argv) or (0, [reply], None, None))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", role, None)
        return code, out, seen


    def test_a_narrowed_review_is_told_the_answer(tmp_path, capsys, monkeypatch) -> None:
        """257 R10: a narrowed round's reviewer is told the answer, the round before and the delta,
        in place of the rework's part; a round reviewed in full gets today's prompt."""
        root = _change(tmp_path)
        folder = _answered_round(root, capsys, monkeypatch, "src/b.py")
        code, out, seen = _review_prompt(root, capsys, monkeypatch, "code")
        assert code == 0, out
        prompt = seen[0][seen[0].index("-p") + 1]
        assert "Round 2's only new work is the answer to D1: soft." in prompt
        assert "since round 1, the last reviewed: src/b.py." in prompt
        assert "Reworked:" not in prompt
        # The same round with a fix added to its report is reviewed in full, as any round is.
        (folder / "reviews" / "round-2" / "code.md").unlink()
        report = folder / "build" / "round-2.md"
        report.write_text(report.read_text(encoding="utf-8") + "\\nFixed it.\\n", encoding="utf-8")
        code, out, seen = _review_prompt(root, capsys, monkeypatch, "code")
        assert code == 0, out
        prompt = seen[0][seen[0].index("-p") + 1]
        assert "only new work" not in prompt
        assert "Reworked: src/b.py. Kept last round: none." in prompt


    def test_a_narrowed_review_refuses_security(tmp_path, capsys, monkeypatch) -> None:
        """257 R10: security isn't among a narrowed round's missing reviewers, so it is refused."""
        root = _change(tmp_path)
        _answered_round(root, capsys, monkeypatch, "src/b.py")
        code, out, seen = _review_prompt(root, capsys, monkeypatch, "security")
        assert code == 1 and seen == []
        assert "security isn't among round 2's missing reviewers" in out["refusals"][0]
    '''
    open(p, "w").write(s)

    p = "tests/test_prompts.py"
    s = open(p).read()
    old = '''def _review_earlier(c: Case) -> str:'''
    new = '''def _review_answered(c: Case) -> str:
        """257 R10: a round only D1's answer wrote, reviewed narrowed: told the answer and its delta."""
        c.write("decisions.md", "# Decisions\\n\\n- [x] D1 (code round 1, blocking): Soft? → decided: soft\\n")
        rounds = [{"round": 1, "reviews": REVIEWS, "verified": {"kept": []}}]
        answered = {"round": 2, "narrowed": True, "why": "", "decisions": ["D1"],
                    "delta": ["src/a.py"], "reviewers": ["code"]}  # fmt: skip
        state = _state(next="review", round=2, rounds=rounds, missing=["code"], answered=answered)
        state.update(reworked=["src/a.py"], settled=["D1: 50"])
        return c.task(state, "review", "code")


    def _review_earlier(c: Case) -> str:'''
    assert old in s
    s = s.replace(old, new, 1)
    s = s.replace('''    "review-earlier": _review_earlier,''', '''    "review-earlier": _review_earlier,
        "review-answered": _review_answered,''', 1)
    open(p, "w").write(s)
    EOF
    uv run --group dev ruff format tests/ >/dev/null; uv run --group dev pytest -q tests/test_factory_agent.py tests/test_prompts.py -k "narrowed or answered or part_is_rendered" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E       assert "Round 2's only new work is the answer to D1: soft." in 'Change folder: .sdlc/work/008-reopen-drafts. Worktree: <tmp>/pytes...wed_review_is_told0/repo. Review round 2. Rework
    E       FileNotFoundError: [Errno 2] No such file or directory: '<path-to-clone>/.claude/worktrees/257-answer-round-reviews-delta/tests/prompts/review-answered.txt'
    2 failed, 2 passed, 179 deselected in 2.39s
    [This command modified 1 file you've previously read: tests/test_prompts.py. Call Read before editing.]

### Call 41

Command:
    git status --short && python3 - <<'EOF'
    p = "plugins/factory/scripts/factory.py"
    s = open(p).read()
    old = '''        "review": {"main": "round", "upgraded": "decision", "reworked": "reworked kept settled",
                       "raise-again": "", "handed": "handed", "earlier": "before nits"},'''
    new = '''        "review": {"main": "round", "upgraded": "decision", "reworked": "reworked kept settled",
                       "raise-again": "", "handed": "handed", "earlier": "before nits",
                       "answered": "round before answers delta settled"},'''
    assert old in s
    s = s.replace(old, new, 1)
    old = '''        before = [r for r in state["rounds"] if r["round"] < rnd and role in r["reviews"]]
            if before and state["reworked"] is not None:'''
    new = '''        before = [r for r in state["rounds"] if r["round"] < rnd and role in r["reviews"]]
            answered = state.get("answered") or {}
            if answered.get("narrowed"):
                # A round only answers wrote (257): told each answer and what it changed, in place of
                # the rework's part; the round before kept nothing, so nothing is raised again.
                ledger = {d["id"]: d for d in read_ledger(folder)}
                answers = [f"{i}: {(ledger.get(i) or {}).get('answer')}" for i in answered["decisions"]]
                prompt += " " + prompt_part(
                    "review", "answered", round=rnd, before=rnd - 1, answers="; ".join(answers),
                    delta=", ".join(answered["delta"] or []) or "nothing",
                    settled="; ".join(state["settled"]) or "none",
                )  # fmt: skip
            elif before and state["reworked"] is not None:'''
    assert old in s
    s = s.replace(old, new, 1)
    open(p, "w").write(s)
    p = "plugins/factory/prompts/review.md"
    s = open(p).read()
    s += '''
    ## answered

    Round ${round}'s only new work is the answer to ${answers}. It changed, since round ${before}, the last reviewed: ${delta}. Your review covers what that answer changed: read those paths, and the change only as far as they reach. Settled, never raise again: ${settled}.
    '''
    open(p, "w").write(s)
    EOF
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k "review_answered or review-answered" 2>&1 | tail -1; cat tests/prompts/review-answered.txt; echo; uv run --group dev pytest -q tests/test_factory_agent.py tests/test_prompts.py 2>&1 | tail -2
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/run_state.py
     M tests/factory_helpers.py
     M tests/test_evidence_record.py
     M tests/test_factory_agent.py
     M tests/test_factory_depth.py
     M tests/test_factory_loop.py
     M tests/test_modules.py
     M tests/test_prompts.py
    ?? .sdlc/work/257-answer-round-reviews-delta/
    1 passed, 74 deselected in 0.10s
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Review round 2. Round 2's only new work is the answer to D1: None. It changed, since round 1, the last reviewed: src/a.py. Your review covers what that answer changed: read thos
    .......................................                                  [100%]
    183 passed in 32.72s

### Call 42

Command:
    grep -n "self.ledger\|ledger =" tests/test_prompts.py | head
Exit: 0
Output:
    93:        self.ledger: list[dict] = []
    106:        mp.setattr(factory, "read_ledger", lambda folder: self.ledger)
    224:    c.ledger = LEDGER if bare else LEDGER[:1]
    235:    c.ledger = [{**LEDGER[0], "decided": True, "open": False, "answer": "50", "source": source}]

### Call 43

Command:
    grep -n "^LEDGER" -A 6 tests/test_prompts.py | head -8; python3 - <<'EOF'
    p = "tests/test_prompts.py"
    s = open(p).read()
    start = s.index("def _review_answered(")
    end = s.index("    rounds = [", start)
    s = s[:start] + '''def _review_answered(c: Case) -> str:
        """257 R10: a round only D1's answer wrote, reviewed narrowed: told the answer and its delta."""
        c.ledger = [{**LEDGER[0], "decided": True, "open": False, "answer": "soft"}]
    ''' + s[end:]
    open(p, "w").write(s)
    EOF
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k "review-answered" 2>&1 | tail -1; cat tests/prompts/review-answered.txt; echo; git status --short tests/prompts
Exit: 0
Output:
    74:LEDGER = [
    75-    {"id": "D1", "kind": "default", "open": True, "decided": False, "answer": None,
    76-     "source": "builder round 1", "options": [{"option": "50"}, {"option": "100"}]},
    77-    {"id": "D2", "kind": "default", "open": True, "decided": False, "answer": None,
    78-     "source": "code round 1", "options": []},
    79-]  # fmt: skip
    80-TRAIN_INTENT = "---\nid: {n}\ntier: {tier}\n---\n\n# {n} — {title}\n"
    1 passed, 74 deselected in 0.06s
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Review round 2. Round 2's only new work is the answer to D1: soft. It changed, since round 1, the last reviewed: src/a.py. Your review covers what that answer changed: read thos
    ?? tests/prompts/review-answered.txt

### Call 44

Command:
    python3 - <<'EOF'
    p = "tests/test_prompts.py"
    s = open(p).read()
    s = s.replace('''    "never break or relax one yourself",
    )''', '''    "never break or relax one yourself",
        "Your review covers what that answer changed",
    )''', 1)
    open(p, "w").write(s)

    p = "plugins/factory/README.md"
    s = open(p).read()
    old = '''  filed at landing, five a change at most, and one of `low` value is only recorded.
    '''
    new = '''  filed at landing, five a change at most, and one of `low` value is only recorded.
    - **An answer's round reads what the answer changed.** When `agent --task decided` writes a
      round's report itself, it records `build/round-<N>.answered.md` (each answer's id and the
      report's hash, vouched by the records ledger), and adds to it for each answer after. Such a
      round is reviewed by the code, test and behaviour reviewers, the docs reviewer when the paths
      the answer changed since round `N-1`'s snapshot call it in, and the UI reviewers when they touch
      `[ui] paths`: never security, and each is told the answer and those paths. The run's whole list
      returns, its `why` in `verdicts`' `answered`, whenever the record is missing, unvouched or no
      longer matches the report (a gate fix or a mend added to it), a snapshot is missing, round
      `N-1` isn't settled in this run or kept a change, the delta touches a `[review] sensitive`
      path, it changes more than `ANSWER_DELTA_PATHS` (5) paths, or no reviewer is left. A restart's
      round, a fresh build, is always reviewed in full. The run's depth and rounds never change.
    '''
    assert old in s
    s = s.replace(old, new, 1)
    old = '''  build/round-<N>.files         what each round's build left, hashed by path
    '''
    new = '''  build/round-<N>.files         what each round's build left, hashed by path
      build/round-<N>.answered.md   ANSWERED: lines and the report's REPORT: hash, for a round only
                                    answers wrote; read only while the records ledger vouches for it
    '''
    assert old in s
    s = s.replace(old, new, 1)
    open(p, "w").write(s)

    p = "plugins/factory/scripts/factory.py"
    s = open(p).read()
    old = '''    after it names to the roles that raised them. Nits never make a step: a round with nits and no
        kept change goes to `approve`.
        """'''
    new = '''    after it names to the roles that raised them. Nits never make a step: a round with nits and no
        kept change goes to `approve`. At a `review` step, `answered` is the round's reading as a round
        only answers wrote (`answer_round()`): whether its reviewers narrowed, why, the answers, the
        delta and the list it is judged against; null at any other step or with no record.
        """'''
    assert old in s
    s = s.replace(old, new, 1)
    open(p, "w").write(s)
    EOF
    uv run --group dev ruff format plugins tests >/dev/null; uv run --group dev ruff check plugins tests; git status --short
Exit: 0
Output:
       -     _answered_round,
    32 |     _main_moves,
       |

    Found 3 errors.
    [*] 3 fixable with `--fix`.
     M plugins/factory/README.md
     M plugins/factory/prompts/review.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/run_state.py
     M tests/factory_helpers.py
     M tests/test_evidence_record.py
     M tests/test_factory_agent.py
     M tests/test_factory_depth.py
     M tests/test_factory_loop.py
     M tests/test_modules.py
     M tests/test_prompts.py
    ?? .sdlc/work/257-answer-round-reviews-delta/
    ?? tests/prompts/review-answered.txt
    [This command modified 3 files you've previously read: plugins/factory/scripts/factory.py, plugins/factory/README.md, tests/test_prompts.py. Call Read before editing.]

### Call 45

Command:
    python3 - <<'EOF'
    p = "plugins/factory/scripts/factory.py"
    s = open(p).read()
    old = '''    if record is None or text is None or record["report"] != _record_digest(text):
            why = f"round {n}'s report holds work besides the answer"
        elif not vouched(root, folder, path):
            why = f"round {n}'s report holds work besides the answer"
    '''
    new = '''    borne = bool(record) and text is not None and record["report"] == _record_digest(text)
        if not borne or not vouched(root, folder, path):
            why = f"round {n}'s report holds work besides the answer"
    '''
    assert old in s
    s = s.replace(old, new, 1)
    open(p, "w").write(s)
    EOF
    uv run --group dev ruff check --fix -q plugins tests; uv run --group dev ruff format -q plugins tests; uv run --group dev ruff check plugins tests scripts && uv run --group dev ruff format --check plugins tests scripts | tail -1
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    171 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 46

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_loop.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_evidence_record.py tests/test_modules.py tests/test_prompts.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 93%]
    .............................                                            [100%]
    461 passed in 91.99s (0:01:31)

### Call 47

Command:
    grep -n "complete" scripts/factory_records.py | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 48

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 257 2>&1 | tail -15
Exit: 0
Output:
    Command did not complete within its 600s timeout and was moved to the background (ID: b57n2suk6). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-257-answer-round-reviews-delta/7

### Call 49

Command:
    git diff plugins/factory/scripts/ | head -320
Exit: 0
Output:
         asked = [
             f"{role}: {c}"
    @@ -292,16 +279,21 @@ def loop_state(
         elif unreviewed and gate and gate["current"] == "FAIL":
             out["next"], out["round"] = "fix", built
         elif unreviewed:
    -        out["next"], out["round"], out["missing"] = "review", built, list(run["reviewers"])
    +        # A round only answers wrote is reviewed by the list its delta calls for (257).
    +        expected = (run["answered"].get(built) or run)["reviewers"]
    +        out["next"], out["round"], out["missing"] = "review", built, list(expected)
         elif not last["complete"]:
             out["next"], out["round"] = "review", last["round"]
    -        out["missing"] = [r for r in run["reviewers"] if r not in last["reviews"]]
    +        expected = (run["answered"].get(last["round"]) or run)["reviewers"]
    +        out["missing"] = [r for r in expected if r not in last["reviews"]]
         elif changes and last["verified"] is None:
             out["next"], out["round"] = "arbitrate", last["round"]
         elif kept and not stuck and not untestable and last["round"] - first + 1 < run["rounds"]:
             out["next"], out["round"] = "rework", last["round"]
         else:

### Call 50

Command:
    python3 - <<'EOF'
    p = "plugins/factory/scripts/run_state.py"
    s = open(p).read()
    old = '''what earlier rounds settled (`settled()`), the untouched changes (`_untouched()`), the cheap nits a
    rework is handed (`cheap_nits()`), whether the approver's
    reply disagrees with itself (`decision_preamble()`), the open defaults a READY may not carry to
    the landing (`uncarried()`), an ESCALATE with no reason the script reads (`unreasoned()`), and
    the gate as it stands (`_gate_state()`, `read_gate()`) and the park in front of it
    (`_park_state()`). It decides from the rounds alone,
    reading no state file'''
    new = '''what earlier rounds settled (`settled()`), the untouched changes (`_untouched()`), the cheap nits a
    rework is handed (`cheap_nits()`), whether the approver's reply disagrees with itself
    (`decision_preamble()`), the open defaults a READY may not carry to the landing (`uncarried()`),
    an ESCALATE with no reason the script reads (`unreasoned()`), and the gate as it stands
    (`_gate_state()`, `read_gate()`) and the park in front of it (`_park_state()`). What a round
    changed (`reworked()`) and a round only answers wrote (`answer_round()`) are `factory.py`'s, since
    it reads them too. It decides from the rounds alone, reading no state file'''
    assert old in s
    s = s.replace(old, new, 1)
    open(p, "w").write(s)
    p = "plugins/factory/scripts/factory.py"
    s = open(p).read()
    old = '''answers = [f"{i}: {(ledger.get(i) or {}).get('answer')}" for i in answered["decisions"]]'''
    new = '''answers = [
                    f"{i}: {(ledger.get(i) or {}).get('answer') or 'not answered in decisions.md'}"
                    for i in answered["decisions"]
                ]'''
    assert old in s
    s = s.replace(old, new, 1)
    open(p, "w").write(s)
    EOF
    sed -n 1,16p plugins/factory/scripts/run_state.py; uv run --group dev ruff format -q plugins && uv run --group dev ruff check -q plugins tests
Exit: 1
Output:
    (`_gate_state()`, `read_gate()`) and the park in front of it (`_park_state()`). What a round
    changed (`reworked()`) and a round only answers wrote (`answer_round()`) are `factory.py`'s, since
    it reads them too. It decides from the rounds alone, reading no state file but `runs/mended`, the vouched `runs/parked.md` and the vouched answered
    records (`build/round-<N>.answered.md`, `factory.answer_round()`), and the clock only for a
    park, as `now`, which its caller may give (222 R7); it writes nothing, and runs no process but the
    `git` calls `factory._git` makes for it: never `claude`, never a host's command.

    The line between here and `factory.py` is a rule `tests/test_modules.py` holds: a function lives
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (147 > 100)
      --> plugins/factory/scripts/run_state.py:11:101
       |
     9 | … it (`_park_state()`). What a round
    10 | …nswer_round()`) are `factory.py`'s, since
    11 | …ing no state file but `runs/mended`, the vouched `runs/parked.md` and the vouched answered
       |                                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    12 | …ound()`), and the clock only for a
    13 | …ites nothing, and runs no process but the
       |

### Call 51

Command:
    python3 - <<'EOF'
    p = "plugins/factory/scripts/run_state.py"
    s = open(p).read()
    old = '''it reads them too. It decides from the rounds alone, reading no state file but `runs/mended`, the vouched `runs/parked.md` and the vouched answered
    records (`build/round-<N>.answered.md`, `factory.answer_round()`), and the clock only for a
    park, as `now`,'''
    new = '''it reads them too. It decides from the rounds alone, reading no state file but `runs/mended`,
    the vouched `runs/parked.md` and the vouched answered records (`build/round-<N>.answered.md`),
    and the clock only for a park, as `now`,'''
    assert old in s
    s = s.replace(old, new, 1)
    open(p, "w").write(s)
    EOF
    uv run --group dev ruff check -q plugins tests && uv run --group dev ruff format --check -q plugins tests && echo ok
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (123 > 100)
      --> plugins/factory/scripts/run_state.py:13:101
       |
    11 | it reads them too. It decides from the rounds alone, reading no state file but `runs/mended`,
    12 | the vouched `runs/parked.md` and the vouched answered records (`build/round-<N>.answered.md`),
    13 | and the clock only for a park, as `now`, which its caller may give (222 R7); it writes nothing, and runs no process but the
       |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^
    14 | `git` calls `factory._git` makes for it: never `claude`, never a host's command.
       |

### Call 52

Command:
    python3 - <<'EOF'
    p = "plugins/factory/scripts/run_state.py"
    s = open(p).read()
    old = '''and the clock only for a park, as `now`, which its caller may give (222 R7); it writes nothing, and runs no process but the
    `git` calls `factory._git` makes for it: never `claude`, never a host's command.'''
    new = '''and the clock only for a park, as `now`, which its caller may give (222 R7); it writes nothing,
    and runs no process but the `git` calls `factory._git` makes for it: never `claude`, never a
    host's command.'''
    assert old in s
    s = s.replace(old, new, 1)
    open(p, "w").write(s)
    EOF
    uv run --group dev ruff check -q plugins tests && uv run --group dev ruff format --check -q plugins tests && echo ok
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ok

### Call 53

Command:
    tail -15 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-257-answer-round-reviews-delta/742c7b2d-d9e8-431d-ad05-6c274fdae844/tasks/b57n2suk6.output
Exit: 0
Output:
    (Bash completed with no output)

### Call 54

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_loop.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_evidence_record.py tests/test_modules.py tests/test_prompts.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 15%]
    ........................................................................ [ 31%]
    ........................................................................ [ 46%]
    ........................................................................ [ 62%]
    ........................................................................ [ 78%]
    ........................................................................ [ 93%]
    .............................                                            [100%]
    461 passed in 93.97s (0:01:33)

### Call 55

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-257-answer-round-reviews-delta/742c7b2d-d9e8-431d-ad05-6c274fdae844/tasks/b57n2suk6.output; for i in $(seq 110); do test -s $f && break; sleep 5; done; cat $f | tail -20
Exit: 0
Output:
            assert code == 0, out
            state = ap.read_state(root)
            assert state["seeds"][S3] == {"change": None, "why": "fixed: `.gitignore` already keeps it out",
                                          "left": "fixed"}, state["seeds"]  # fmt: skip
            assert not steps.ran("agent", "--task", "intent", "--seed", S3), "never opened"
    >       assert len(steps.briefs) == 2 and S3 not in steps.briefs[1], "never offered again"
    E       AssertionError: never offered again
    E       assert (1 == 2)
    E        +  where 1 = len(['# Brief\n\n## Goal\n\n- Goal: Keep drafts working "Keep drafts working"\n- Source: stated (stated in the bounds)\n\n...how kept drafts (idea, theme none)\n- 2026-11-21-3 [None] Trim logs (idea, theme none)\n\n##
    E        +    where ['# Brief\n\n## Goal\n\n- Goal: Keep drafts working "Keep drafts working"\n- Source: stated (stated in the bounds)\n\n...how kept drafts (idea, theme none)\n- 2026-11-21-3 [None] Trim logs (idea, theme none)\n\n## In fli

    tests/test_autopilot.py:2083: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_a_seed_the_planner_leaves_is_left_for_the_person
    1 failed, 4427 passed, 30 skipped in 373.80s (0:06:13)

    [exited with code 0]

### Call 56

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_a_seed_the_planner_leaves_is_left_for_the_person
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 71.06s (0:01:11)

### Call 57

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 257
Exit: 0
Output:
    ........................................................................ [ 71%]
    ........................................................................ [ 72%]
    ........................................................................ [ 74%]
    ........................................................................ [ 75%]
    ........................................................................ [ 77%]
    ........................................................................ [ 79%]
    ........................................................................ [ 80%]
    ........................................................................ [ 82%]
    ........................................................................ [ 83%]
    ........................................................................ [ 85%]
    ........................................................................ [ 87%]
    ........................................................................ [ 88%]
    ........................................................................ [ 90%]
    ........................................................................ [ 92%]
    ........................................................................ [ 93%]
    ........................................................................ [ 95%]
    ........................................................................ [ 96%]
    ........................................................................ [ 98%]
    ...................................................s...........
    Command did not complete within its 600s timeout and was moved to the background (ID: bxgjfn0l5). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-257-answer-round-reviews-delta/7

### Call 58

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-257-answer-round-reviews-delta/742c7b2d-d9e8-431d-ad05-6c274fdae844/tasks/bxgjfn0l5.output; for i in $(seq 110); do grep -qE "passed|failed|error" $f && grep -qE "validat|Valid|✔|exit" $f && break; sleep 5; done; tail -8 $f
Exit: 0
Output:
    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

    [exited with code 0]

### Call 59

Command:
    grep -E "passed|failed" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-257-answer-round-reviews-delta/742c7b2d-d9e8-431d-ad05-6c274fdae844/tasks/bxgjfn0l5.output | tail -2; cd <path-to-clone>/.claude/worktrees/257-answer-round-reviews-delta && git status --short && git log --oneline -1
Exit: 0
Output:
    ✔ Validation passed
    ✔ Validation passed
     M plugins/factory/README.md
     M plugins/factory/prompts/review.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/run_state.py
     M tests/factory_helpers.py
     M tests/test_evidence_record.py
     M tests/test_factory_agent.py
     M tests/test_factory_depth.py
     M tests/test_factory_loop.py
     M tests/test_modules.py
     M tests/test_prompts.py
    ?? .sdlc/work/257-answer-round-reviews-delta/
    ?? tests/prompts/review-answered.txt
    ada30d5 File 2026-12-04-31

### Call 60

Command:
    grep -E "[0-9]+ passed" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-257-answer-round-reviews-delta/742c7b2d-d9e8-431d-ad05-6c274fdae844/tasks/bxgjfn0l5.output
Exit: 0
Output:
    4428 passed, 30 skipped in 386.56s (0:06:26)

