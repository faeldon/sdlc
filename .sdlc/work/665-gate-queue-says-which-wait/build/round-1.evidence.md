# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9ed0d5dd-ecc4-4ca9-ba83-e6a3c08384ab
Task: build

### Call 1

Command:
    ls .sdlc/work/665-gate-queue-says-which-wait/ && cat .sdlc/work/665-gate-queue-says-which-wait/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    `machineWait` near 1425), shows each waiting step with one of four words: "slots full", "memory
    pressure", "cores reserved" or "cause unknown". The ticket carries only `cause` (`slots`,
    `memory`, `cpu` or none; `run_records.read_ticket()`, `TICKET_CAUSES`), written by
    `machine_pool.machine_slots()` and the hand gate's copy in `sdlc.py`. Each word hides several
    waits, and the person can't tell them apart:

    - On 2026-12-28, 661 and 659 sat at "cores reserved" on an idle machine (load 3.0 of 18) behind
      660's remote check, which had declared 10.2 cores it never used (bug 2026-12-28-33, change 664).
      The person read "cores reserved" as CPU in use; it was cores *booked* by another hold.
    - `cpu` is any of: cores booked by other holds, the load itself, CPU stalled (Linux PSI), or a
      step that would fit but is behind one ahead owed cores (no overtaking).
    - `memory` is any of: pressure the factory's own steps make, pressure from a process outside it
      (which waiting won't clear; `outside_pressure()` already tells it, but only command-run and the
      agent start read it), the critical level, or pressure whose holder can't be read.
    - `slots` is any of: every slot held, a gate's share (3/4 of the pool) not free, the agents' room
      full while other slots are free, the gates' turn held by another gate, free slots owed to steps
      ahead in line, or the turn kept for a gate ahead that waits for cores.
    - "cause unknown" is also what a step shows in its first quarter-second, before any check.
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/665-gate-queue-says-which-wait/intent.md .sdlc/work/665-gate-queue-says-which-wait/spec.md; git status --short; git log --oneline -3
Exit: 0
Output:
    - **Two renderers, one in `sdlc.py` and one in `board.html`, pinned to each other.** One renderer, `wait_words()`, is simpler, and the board shows its string. `CAUSE_WORDS` stays pinned as it is today.
    - **Rename the fallback's `step`.** That would split `MACHINE_HISTORY`'s measure, which `measured_cores()` keys by step. A flag says the same thing without that cost.
    - **Rewrite the ticket at every poll.** A slots poll runs every 0.25 s, which would be four writes a second per waiting step for words that haven't changed.
    - **A `critical` kind of its own.** It would hide whose pressure it is. Making it an attribute of each memory kind says both.
    - **The hand gate reading whose memory it is.** That would copy the process list, the split and the factory's roots into `sdlc.py` for a step a person runs by hand. `mem-unread` is true there.
    - **Name every holder.** A row is one line. Three by slots, then a count, keeps it readable.

    ## Verification

    - `./check.sh` is green: ruff, the format check, `pytest --static`, the suite and `claude plugin validate --strict`.
    - `uv run --group dev pytest -q tests/test_gate_queue.py tests/test_machine.py tests/test_hand_gate.py tests/test_board.py tests/test_run_records.py tests/test_modules.py` passes, with each test R1 to R15 names among those collected.
    - `uv run --group dev pytest -q -m portable` passes. R1, R4, R5, R11, R12 and R13's word test are marked `portable`.
    - The tests R7 names pass with their assertions unedited. `git diff` on those tests shows no change to an assertion.
    - The `checks.md` section `## The docs name each kind of wait` exits 0.
    - **The person's own check:** with several factory builds queued, `sdlc.py status` and the board's Machine strip should show each row's step and a wait that names its kind, not one of the four cause words. A step behind another should read

    ?? .sdlc/work/665-gate-queue-says-which-wait/
    8b093dd3 Update 2026-12-28-34
    806db9fd File 2026-12-28-34
    16672369 Update 2026-12-28-33

### Call 3

Command:
    cat .sdlc/work/665-gate-queue-says-which-wait/plan.md; ls -R .sdlc/work/665-gate-queue-says-which-wait/build .sdlc/work/665-gate-queue-says-which-wait/runs; ls .sdlc/work/665-gate-queue-says-which-wait/; echo $SDLC_CPUS
Exit: 0
Output:
    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    .sdlc/work/665-gate-queue-says-which-wait/build:
    base-shots.md

    .sdlc/work/665-gate-queue-says-which-wait/runs:
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    build
    intent.md
    plan.md
    runs
    spec.md
    1

### Call 4

Command:
    git log --oneline -40 | grep -iE '66[0-9]|Close' | head -20; git branch -a | grep -E '66[0-9]'; wc -l scripts/run_records.py plugins/factory/scripts/machine_pool.py scripts/sdlc.py scripts/board.html scripts/board.py tests/test_gate_queue.py tests/test_machine.py tests/test_hand_gate.py
Exit: 0
Output:
    41b16be9 Close 647-tests-pass-by-the-code-alone
    56fc5490 Close 650-holds-wait-only-on-code-they-use
    291e5c9c Close 649-echoed-defaults-open-no-patch
    9fbc4108 Close 648-checks-and-skips-read-what-they-say
    417eb328 Close 646-check-runs-static-tests-first
    + 660-reports-reads-and-fixed-nits
    + 661-register-shows-what-is-free
    + 662-checkout-v7-setup-uv-v10
    + 663-manifests-say-what-ships
    + 664-remote-check-takes-no-slot
    * 665-gate-queue-says-which-wait
        4411 scripts/run_records.py
        1206 plugins/factory/scripts/machine_pool.py
       17902 scripts/sdlc.py
        2128 scripts/board.html
        1821 scripts/board.py
        1471 tests/test_gate_queue.py
        5830 tests/test_machine.py
        1696 tests/test_hand_gate.py
       36465 total

### Call 5

Command:
    grep -nE '^def |^[A-Z_]+ *=|^class ' scripts/run_records.py | grep -niE 'ticket|cause|take_plan|slot_pick|queue_order|read_hold|step_weight|slot_range|gate_turn|urgent|hold|CONTROL_RE|PROCESS_NAME|_whole|STEP_KINDS|GATE_SHARE|read_reading|_gb'
Exit: 0
Stages: 0 0
Output:
    378:3706:def step_weight(kind: str, slots: int) -> int:
    379:3724:def gate_turns(slots: int) -> range:
    380:3731:def slot_range(kind: str, slots: int, wide: bool = False) -> range:
    381:3745:def slot_pick(
    382:3767:def take_plan(
    383:3801:def read_urgent(text: str) -> set[str]:
    384:3812:def queue_order(tickets: list[dict], urgent: set[str], now: float) -> list[dict]:
    385:3846:HOLD_NAME = "sdlc-factory-gate-hold-{}.json"
    386:3847:HOLD_LOCK = "sdlc-factory-gate-hold-{}.lock"
    387:3848:HOLD_GLOB = "sdlc-factory-gate-hold-*.json"
    392:3855:SLOT_BUSY = {"resource": "gate slot", "holder": "another gate", "until": None}
    393:3859:MEMORY_BUSY = {"resource": "memory", "holder": "other processes", "until": None}
    394:3863:OUTSIDE_BUSY = {"resource": "memory", "holder": "a process outside the factory", "until": None}
    395:3866:WAIT_CAUSES = ("pool", "memory", "unknown")
    396:3869:def _whole(value: object) -> bool:
    397:3873:def read_hold(text: str) -> dict | None:
    398:3909:def read_reading(text: str) -> dict | None:
    399:3951:PROCESS_NAME_CUT = 64
    409:4012:CONTROL_RE = re.compile(r"[\x00-\x1f\x7f-\x9f]")
    414:4073:def _whole_or_none(value: object) -> int | None:

### Call 6

Command:
    grep -nE 'CAUSE_WORDS|def gate_queue|def _take_ticket|def _note_cause|def _hand_gate|def hand_gate|slot_pick|take_plan|queue_order|read_ticket|def _gb\b' scripts/sdlc.py scripts/board.py scripts/board.html plugins/factory/scripts/*.py | grep -v 'machine_pool.py'
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:5275:            ticket = records.read_ticket(path.read_text(encoding="utf-8"))
    scripts/sdlc.py:5284:    """The gate queue now, in `run_records.queue_order()`'s order, with the urgent marks."""
    scripts/sdlc.py:5290:    return run_records.queue_order(_queue_tickets(common, mine, clear), urgent, time.time())
    scripts/sdlc.py:5293:def gate_queue(home: Path) -> list[dict]:
    scripts/sdlc.py:5456:def _take_ticket(common: Path, change: str, dependents: int, weight: int) -> tuple[str, int]:
    scripts/sdlc.py:5477:def _note_cause(common: Path, token: <redacted>, cause: str) -> None:
    scripts/sdlc.py:5519:    plan = run_records.take_plan(queue, mine, set(free), machine["slots"])
    scripts/sdlc.py:5534:    only when `run_records.take_plan()` gives them, its ticket gone once it holds them and on
    scripts/sdlc.py:5575:            mine = run_records.slot_pick("gate", need, set(free), slots)
    scripts/sdlc.py:6342:def hand_gate(folder: Path, home: Path, trunk: str | None) -> dict | None:
    scripts/sdlc.py:8305:def _gb(size: int, whole: bool = False) -> str:
    scripts/sdlc.py:8790:CAUSE_WORDS = {"slots": "slots full", "memory": "memory pressure", "cpu": "cores reserved",
    scripts/sdlc.py:17375:                  f"{CAUSE_WORDS.get(q.get('cause'), CAUSE_WORDS['unknown'])}")  # fmt: skip
    scripts/board.html:1419:// Why a step waits for the machine (359), in the words `status` says (`sdlc.py`'s `CAUSE_WORDS`).
    scripts/board.html:1420:const CAUSE_WORDS = { slots: "slots full", memory: "memory pressure", cpu: "cores reserved", unknown: "cause unknown" };
    scripts/board.html:1427:  const cause = w.cause in CAUSE_WORDS ? w.cause : "unknown";
    scripts/board.html:1428:  const said = `waiting for the machine: place ${w.place} · ${w.kind} · ${dur(w.waited)} · ${CAUSE_WORDS[cause]}`;
    scripts/board.html:1431:    icon(`cause-${cause}`, CAUSE_WORDS[cause]), dur(w.waited));
    scripts/board.html:1568:    h("span", { class: "why" }, CAUSE_WORDS[g.cause] || CAUSE_WORDS.unknown), " · ",
    plugins/factory/scripts/factory.py:6790:def hand_gate_state(root: Path, folder: Path) -> dict:

### Call 7

Command:
    sed -n 8285,8330p scripts/sdlc.py; sed -n 8780,8800p scripts/sdlc.py
Exit: 0
Output:
        "hand": "ship it by hand",
    }


    # The ways whose stop the supervisor answers itself, a mend or a reask, recorded as a `mend` step.
    MENDING_WAYS = ("mend", "reask")


    # Why a step waits for the machine (359 R6, R8), in the words `status` and the board's card say.
    CAUSE_WORDS = {"slots": "slots full", "memory": "memory pressure", "cpu": "cores reserved",
                   "unknown": "cause unknown"}  # fmt: skip


    def park_line(park: dict) -> str:
        """A parked run's one line (222 R16), the same on the board's card and in `status`: what is
        held, by whom, the next retry and the deadline. A gate parked past its wait on the machine
        (`run_records.SLOT_BUSY` or `MEMORY_BUSY`) says so in its own words (359 R9), so it never
        reads as a host's resource. An agent step parked under memory pressure from outside the
        factory (`OUTSIDE_BUSY`, 468 R10) says that, never a gate's wait."""
        when = f"retry {park['retry']}, deadline {park['deadline']}"

### Call 8

Command:
    grep -n '_mark_machine_waits' -A40 scripts/board.py | head -70; sed -n 1410,1440p scripts/board.html; sed -n 1545,1590p scripts/board.html
Exit: 0
Output:
        h("div", { class: "m-part" },
          h("h2", { class: "m-head", title: "the order a freed slot goes to: landings, then urgent, then the most waited on" },
            `Gate queue · ${waiting.length}`),
          rows.length ? h("ol", { class: "rows" }, rows) : h("div", { class: "empty" }, "no step waits for a slot")));
    }

    // Why a change waits on others, in plain words (455 R32): a hold whose yes approved the run starts
    // when they land, any other hold asks then, and a change kept only by its `depends_on:` lands after.
    function waitWords(c) {
      if (!(c.held && c.held.length)) return "lands after";
      return c.held_approves ? "paused · starts when they land" : "paused · asks when they land";
    }

    // What waits on other changes (450 R7, 455 R7), from each card's `waits_on`, `held`,
    // `held_approves` and `waited` alone: one row each, the change and what it waits on, why in plain
    // words (`waitWords()`), and how long it has waited, right-aligned (in days from a `created:`
    // date), its next step in the row's title. None while nothing waits.
    function waitingRows(changes) {
      const waits = changes.filter((c) => (c.waits_on && c.waits_on.length) || (c.held && c.held.length));
      if (!waits.length) return null;

### Call 9

Command:
    sed -n 1,80p tests/test_gate_queue.py; grep -n '^def \|^@pytest' tests/test_gate_queue.py | head -150
Exit: 0
Stages: 0 0
Output:
    1093:def test_the_board_names_the_agents_room(tmp_path, monkeypatch, remote) -> None:
    1112:def test_the_machine_doc_quotes_what_the_code_prints(tmp_path, capsys, monkeypatch) -> None:
    1159:def _span(tree, cls: str) -> dict:
    1166:def test_the_machine_doc_quotes_the_strip_as_the_board_builds_it() -> None:
    1223:@pytest.mark.parametrize(
    1241:def test_the_reading_gives_its_cpu_figures_when_well_formed(written, got) -> None:
    1262:@pytest.mark.parametrize(
    1288:def test_the_reading_gives_its_memory_figures_when_well_formed(written, got) -> None:
    1299:@pytest.mark.parametrize(
    1313:def test_status_says_the_cpu_reading_beside_the_slots(
    1343:def test_status_prints_no_machine_line_with_nothing_held(tmp_path, capsys, monkeypatch) -> None:
    1352:def test_status_names_a_newer_claude_beside_the_machine(tmp_path, capsys, monkeypatch) -> None:
    1380:def test_status_names_a_cpu_wait(tmp_path, capsys, monkeypatch) -> None:
    1397:@pytest.mark.portable
    1398:def test_the_boards_cause_words_are_statuss() -> None:
    1410:def _warning_note(root: Path, text: object, at: str) -> Path:
    1417:def test_status_shows_the_remote_warning_with_its_age(tmp_path, capsys, monkeypatch) -> None:
    1448:@pytest.mark.portable
    1449:@pytest.mark.parametrize(
    1464:def test_read_remote_warning_refuses_bad_shapes(note) -> None:

### Call 10

Command:
    sed -n 729,945p tests/test_gate_queue.py; sed -n 1105,1225p tests/test_gate_queue.py; sed -n 1375,1410p tests/test_gate_queue.py
Exit: 0
Output:
        finally:
            factory.machine_pool._drop_ticket(where, token, fd)
        [line] = [ln for ln in lines if "010-x" in ln and "waited" in ln]
        assert line.endswith("cores reserved"), line


    @pytest.mark.portable
    def test_the_boards_cause_words_are_statuss() -> None:
        """366 R13: the board's `CAUSE_WORDS` are `status`'s, key for key and word for word."""
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        body = re.search(r"const CAUSE_WORDS = \{(.*?)\};", page).group(1)
        theirs = dict(re.findall(r'(\w+): "([^"]*)"', body))
        assert theirs == sdlc.CAUSE_WORDS
        assert set(sdlc.CAUSE_WORDS) == {*factory.run_records.TICKET_CAUSES, "unknown"}


    # ---------------------------------------------------------------- 602: a remote's warning


    def _warning_note(root: Path, text: object, at: str) -> Path:

### Call 11

Command:
    sed -n 1,120p tests/test_machine.py; grep -n '^def \|^@pytest\|^[A-Z_]* = ' tests/test_machine.py | sed -n 1,400p | grep -iE 'cpu|fit|cores|370|476|behind|wait|fallback|remote|_fit|helper|_hold|ticket' | head -80
Exit: 0
Stages: 0 0 0 0
Output:
    2866:def test_rules_matching_the_command_keep_holds(tmp_path, monkeypatch, slots_on, kind, mode):
    2921:def test_per_command_holds_record_the_claude_they_ran_under(
    2983:def test_this_repos_own_rules_hold_per_command(tmp_path, monkeypatch, slots_on, finding, mode):
    3096:def test_a_session_with_command_slots_waits_for_nothing(
    3205:def test_a_fallback_session_has_no_prefix(tmp_path, monkeypatch) -> None:
    3228:def test_a_sessions_bash_timeouts_make_room_for_the_wait(
    3311:def test_a_fallback_session_has_no_timeout_hook(tmp_path, monkeypatch) -> None:
    3331:WAIT_MS = factory.COMMAND_WAIT * 1000
    3339:def test_command_timeout_raises_a_set_timeout_by_the_wait(capsys, timeout, cap, raised) -> None:
    3383:def test_a_gate_never_waits_behind_a_thinking_session(
    3428:def test_a_ui_reviews_hold_covers_only_its_screenshots(
    3451:def test_a_ui_reviews_screenshots_wait_for_their_two_slots(
    3642:def _hist(step: str, level: str, cores: list[float]) -> list[dict]:
    3647:def test_measured_cores_is_the_ninetieth_percentile_of_recent_rows() -> None:
    3673:@pytest.mark.parametrize(("cores", "fixed", "want"), [
    3680:def test_a_fit_weight_never_exceeds_the_fixed_weight(monkeypatch, cores, fixed, want) -> None:
    3687:def test_cpu_of_reads_psi() -> None:
    3706:@pytest.mark.portable
    3707:@pytest.mark.parametrize("case", ["switch", "no-getloadavg", "raises", "nan", "inf"])
    3708:def test_cpu_reading_is_none_where_it_fails(monkeypatch, case) -> None:

### Call 12

Command:
    grep -n '^def \|^@pytest\|^[A-Z_]* = ' tests/test_machine.py | sed -n '/3708/,$p' | head -150
Exit: 0
Stages: 0 0 0
Output:
    5455:@pytest.mark.portable
    5456:def test_the_local_figure_is_the_90th_percentile() -> None:
    5467:@pytest.mark.portable
    5468:def test_the_overhead_figure_is_the_median_of_its_own_key() -> None:
    5492:STAGE_SHELLS = [
    5502:def _stage_file(tmp_path: Path) -> Path:
    5509:def _staged_run(root: Path, script: str, stages: Path | None, log: Path | None = None) -> int:
    5514:@pytest.mark.parametrize("shell", STAGE_SHELLS)
    5515:def test_a_piped_call_records_its_stage_exits(tmp_path, monkeypatch, capfd, shell) -> None:
    5538:NO_STAGE_LINE = [
    5554:@pytest.mark.parametrize("shell", STAGE_SHELLS)
    5555:def test_no_stage_line_for_a_shape_it_cant_read(tmp_path, monkeypatch, capfd, shell) -> None:
    5582:STAGED_ALIKE = [
    5607:@pytest.mark.parametrize("shell", STAGE_SHELLS)
    5608:@pytest.mark.parametrize("command", STAGED_ALIKE)
    5609:def test_a_staged_command_behaves_as_it_would(tmp_path, monkeypatch, capfd, shell, command) -> None:
    5635:@pytest.mark.parametrize("shell", STAGE_SHELLS)
    5636:def test_a_call_run_without_its_capture_notes_its_key(tmp_path, monkeypatch, capfd, shell) -> None:
    5667:@pytest.mark.parametrize("shell", STAGE_SHELLS)
    5668:def test_a_word_shlex_cant_split_runs_as_handed(tmp_path, monkeypatch, capfd, shell) -> None:

### Call 13

Command:
    sed -n 3993,4110p tests/test_machine.py; sed -n 4153,4190p tests/test_machine.py; sed -n 4283,4460p tests/test_machine.py
Exit: 0
Output:
            seen.append(json.loads((where / factory.run_records.TICKET_NAME.format(token)).read_text()))

        monkeypatch.setattr(factory.machine_pool, "_note_cause", note)
        with (
            _declared(root, {"1-a": _held_by("001-a", 1.0)}),
            pytest.raises(factory.SlotWaitExpired),
            factory.machine_pool.machine_slots(root, machine, "008-x"),
        ):
            raise AssertionError("it ran")
        assert [(t["cause"], t["cores"]) for t in seen] == [("cpu", 2.0)], seen


    # ---------------------------------------------------------------- 370: a fit gate in the pool


    def test_two_gates_admitted_by_fit_run_at_once(tmp_path, monkeypatch, capsys) -> None:
        """370 R3: under the one turn, two gates admitted by fit whose cores fit together both
        start at once, neither waiting nor holding the turn, each held `fit`."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        _seed(root, "gate", "normal", 2.0)

### Call 14

Command:
    grep -rn '_note_cause\|_note_ticket' tests/ plugins/factory/scripts/ scripts/ | grep -v '^plugins/factory/scripts/machine_pool.py:\(19[4-9]\|20[0-9]\|21[0-4]\)'
Exit: 0
Stages: 0 0
Output:
    tests/test_machine.py:4418:        factory.machine_pool._note_cause(where, token, "cpu")
    tests/test_machine.py:4437:    seen, real = [], factory.machine_pool._note_cause
    tests/test_machine.py:4443:    monkeypatch.setattr(factory.machine_pool, "_note_cause", note)
    tests/test_machine.py:4762:        factory.machine_pool._note_ticket(where, token, cores=4.0)
    tests/test_machine.py:4763:        factory.machine_pool._note_cause(where, token, "cpu")
    tests/test_board.py:5986:        factory.machine_pool._note_cause(common, tickets[0][0], "memory")
    tests/test_hand_gate.py:1656:            sdlc._note_cause(common, ticket, cause)
    tests/test_hand_gate.py:1688:    sdlc._note_cause(common, "1-gone", "slots")
    tests/test_hand_gate.py:1693:        sdlc._note_cause(common, "1-odd", "memory")
    tests/test_modules.py:406:    "_note_cause", "_note_ticket", "_take_hold", "_clear_dead_holds",
    tests/test_modules.py:1312:# 491 R11: the module's functions the docs already name, `_note_cause()` and `_take_hold()` as
    tests/test_modules.py:1316:    "outside_pressure", "_note_cause", "_take_hold",
    tests/test_modules.py:3059:             "_vouch()", "_note_cause()", "_take_hold()")  # fmt: skip
    plugins/factory/scripts/machine_pool.py:611:            _note_cause(where, token, now_cause)
    plugins/factory/scripts/machine_pool.py:670:                    _note_ticket(where, token, weight=need, turn=True)
    plugins/factory/scripts/machine_pool.py:692:                        _note_ticket(where, token, cores=cores)
    scripts/sdlc.py:5477:def _note_cause(common: Path, token: <redacted>, cause: str) -> None:
    scripts/sdlc.py:5478:    """`machine_pool.py`'s `_note_cause()`: rewrite ticket `token` with why it waits (`slots` or
    scripts/sdlc.py:5541:    (`_note_cause()`: `slots`, or `memory`), and while it holds its slots it keeps a hold in the
    scripts/sdlc.py:5558:            _note_cause(where, token, now)

### Call 15

Command:
    sed -n 1,60p tests/test_hand_gate.py; sed -n 1600,1696p tests/test_hand_gate.py; grep -n '^def ' tests/test_hand_gate.py | head -80
Exit: 0
Stages: 0 0
Output:
    1013:def test_a_hand_gate_on_a_factory_run_is_counted_in_no_factory_figure(repo, capsys) -> None:
    1029:def test_the_factorys_hand_build_is_sdlcs(repo) -> None:
    1043:def _body(path: Path, name: str) -> str:
    1054:def test_the_factorys_hand_digests_are_sdlcs_word_for_word(name: str) -> None:
    1059:def _sha(data: bytes) -> str:
    1064:def test_a_path_no_line_can_hold_is_hashed_by_its_bytes(tmp_path: Path, mod) -> None:
    1077:def test_a_failed_hash_object_falls_back_to_the_bytes(tmp_path: Path, monkeypatch, mod) -> None:
    1095:def _ledger_rows(root: Path) -> list[dict]:
    1101:def test_the_hand_gate_vouches_for_its_record(repo, capsys) -> None:
    1113:def test_the_hand_gate_refuses_an_unvouched_record(repo, capsys, tmp_path) -> None:
    1128:def test_a_hand_written_hand_gate_clears_nothing(repo, capsys) -> None:
    1148:def test_a_hand_gate_record_forged_while_it_ran_is_never_appended_to(repo, capsys, tmp_path):
    1166:def _cores(monkeypatch, count: int | None) -> None:
    1174:def test_the_hand_gate_gives_its_check_the_share(repo, capsys, monkeypatch, tmp_path, factory_on):
    1191:def test_the_share_copies_are_the_factorys(monkeypatch) -> None:
    1214:def _readings(monkeypatch, *values) -> list[float]:
    1228:def test_a_hand_gate_waits_while_memory_is_short(repo, capsys, monkeypatch, tmp_path, factory_on):
    1252:def test_a_hand_gate_past_its_memory_wait_refuses(repo, capsys, monkeypatch, tmp_path) -> None:
    1273:def test_the_memory_copies_are_the_factorys() -> None:
    1288:def _source_of(name: str, module) -> str:

### Call 16

Command:
    grep -rn 'machine_slots(' plugins/factory/scripts/ | grep -v 'def machine_slots'
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/machine_pool.py:7:the step ends (`_machine()`, `machine_slots()`).
    plugins/factory/scripts/machine_pool.py:34:first, as a ticket's), which only `machine_slots()` removes once dead. Each memory reading is kept
    plugins/factory/scripts/machine_pool.py:56:`machine_slots()`.
    plugins/factory/scripts/machine_pool.py:1112:    `command-run` gives up; `machine_slots()`' admission never reads it. True only under
    plugins/factory/scripts/landing.py:2621:        with factory.machine_pool.machine_slots(
    plugins/factory/scripts/factory.py:7377:    """`machine_slots()` waited `SLOT_WAIT` seconds without its weight free: `waited`, the
    plugins/factory/scripts/factory.py:7386:    """`machine_slots()` found its weight free but the machine still short of memory at
    plugins/factory/scripts/factory.py:7428:# What a held block's caller may hand its history row through `machine_slots(done=...)` (575 R5,
    plugins/factory/scripts/factory.py:7780:        with machine_pool.machine_slots(
    plugins/factory/scripts/factory.py:7994:    """One run of a gate's `command` in `machine_pool.machine_slots(**held)`, told `cpus` and
    plugins/factory/scripts/factory.py:8005:    with machine_pool.machine_slots(**held, done=taught) as (slot, waited):
    plugins/factory/scripts/factory.py:10792:    """`machine_slots()` for an agent session (355 R4), its wait recorded in `record`, the change
    plugins/factory/scripts/factory.py:10804:    with machine_pool.machine_slots(
    plugins/factory/scripts/factory.py:10858:    """`machine_slots()` for one of an agent's commands (R5): an agent's weight, kind `agent`,
    plugins/factory/scripts/factory.py:10864:    with machine_pool.machine_slots(
    plugins/factory/scripts/factory.py:12356:                machine_pool.machine_slots(
    plugins/factory/scripts/factory.py:12378:                    machine_pool.machine_slots(
    plugins/factory/scripts/factory.py:13323:        with machine_pool.machine_slots(
    plugins/factory/scripts/factory.py:15570:        with machine_pool.machine_slots(

### Call 17

Command:
    f=plugins/factory/scripts/factory.py; sed -n 7740,7800p $f; echo ----; sed -n 7960,8060p $f; echo ----; sed -n 10785,10880p $f
Exit: 0
Output:
        Measured by its `size`, `command_kind()`'s, when given (566). A `small` one takes the wide
        room where `machine` says `wide`, the base branch's round gates running remotely first: it
        never waits on a check inside its session, so the agents' room needn't bound it (598 R2)."""
        with machine_pool.machine_slots(
            root, machine, change, "agent", level, step="command", record=record,
            wait=COMMAND_WAIT if wait is None else wait, size=size,
            wide=bool(machine.get("wide")) and size == "small",
        ) as got:  # fmt: skip
            yield got


    # `sed -n`'s script when all it does is print lines by number (560 R3): `5p`, `1,40p`, `10,$p`, or
    # several joined by `;`.
    SED_LINES_RE = re.compile(r"[0-9]+(?:,(?:[0-9]+|\$))?p(?:;[0-9]+(?:,(?:[0-9]+|\$))?p)*")


    def _tool_parts(script: str) -> tuple[str, str, bool, str] | None:
        """A Bash tool's `script` (`BASH_TOOL_RE`) as `(before, command, stdin, cwd_file)`: the text
        before its first `eval`, the agent's own command, whether a ` < /dev/null` follows it, and
        the file `pwd -P` is written to; None unless what follows that `eval` is exactly one word, an

### Call 18

Command:
    f=plugins/factory/scripts/factory.py; grep -n '_held_run(\|REMOTE_FALLBACK_EXIT\|"step": \|held = {\|held=dict\|held\["' $f | head -40; sed -n 12345,12390p $f; sed -n 13315,13335p $f; sed -n 15560,15580p $f; sed -n 2610,2635p plugins/factory/scripts/landing.py
Exit: 0
Output:
        # An accept's weight in the machine's pool (355 R4), its wait never in `since` (R9); past
        # the wait, a refusal with no attempt recorded (R8), only the wait's own row (359 R10).
        machine = factory.load_config(root)[0]["machine"]
        done: dict = {}
        try:
            with factory.machine_pool.machine_slots(
                root, machine, folder.name, "accept", "normal", step="precheck", record=folder,
                done=done,
            ):  # fmt: skip
                since = factory._utc_now()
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

### Call 19

Command:
    f=plugins/factory/scripts/factory.py; sed -n 7640,7700p $f; sed -n 7800,7845p $f; sed -n 8150,8200p $f; grep -n 'agent_hold(' $f
Exit: 0
Output:
                        runs.append(_held_run(held, base, command, cpus, extra, land, {"scope": scope}))
                        fallback = (
                            f"[commands] {remote_key} couldn't run (exit {REMOTE_FALLBACK_EXIT}), so "
                            f"[commands] {local_key} ran here: {reason}"
                        )
                else:
                    held = {**pool, "kind": "gate", "step": "build" if build else "gate"}
                    runs.append(_held_run(held, base, command, cpus, extra, land, {"scope": scope}))
            except SlotWaitExpired as e:
                # The check never ran (or, after a remote's 75, never ran here), so it changed nothing.
                busy = dict(
                    run_records.MEMORY_BUSY
                    if isinstance(e, MemoryWaitExpired)
                    else run_records.SLOT_BUSY
    10244:    environment is `child_env()` with the share of the weight `agent_hold()` holds for it for
    10317:# What this process's agent session holds in the machine's pool while `agent_hold()`'s block
    10788:def agent_hold(
    12338:            agent_hold(
    12711:        with agent_hold(main, cfg["machine"], f"autopilot-{task}"):
    14587:        hold.enter_context(agent_hold(main, cfg["machine"], f"seed-{seed}"))

### Call 20

Command:
    f=plugins/factory/scripts/factory.py; grep -n '^TASKS\|^LAND_TASKS\|^AGENT_TASKS\|TASK_NAMES' $f | head; grep -rn '_reserved_cores\|_waiting_cores' tests/ | head; grep -n 'def test_no_record_reader_is_defined_twice' -A30 tests/test_modules.py; sed -n 12320,12345p $f
Exit: 0
Output:
        if task in TASK_STEP and machine_pool.outside_pressure(_agent_reading(root)):
            out = {"change": folder.name, "task": task, "role": role, "round": state["round"]}
            mine = role if task == "review" else None
            return parking._agent_busy(root, folder, state["round"], cfg, out, mine)
        # The session's weight in the machine's pool (355 R4), taken once nothing that needs no hold
        # is left to refuse it, before the screenshots and anything the run records, and held until
        # the session ends; past the wait, a problem, the folder as it was but for the wait's row
        # (R8, 359 R10).
        level = "land" if task in LAND_TASKS else "normal"
        hold = ExitStack()
        try:
            hold.enter_context(
                agent_hold(
                    root,
                    cfg["machine"],
                    folder.name,
                    "ui-agent" if shooting else "agent",
                    level,
                    record=folder,
                    whole=starved,

### Call 21

Command:
    f=plugins/factory/scripts/factory.py; sed -n 9592,9630p $f; sed -n 395,420p tests/test_modules.py; sed -n 1305,1325p tests/test_modules.py; sed -n 3050,3065p tests/test_modules.py; sed -n 4240,4260p tests/test_machine.py
Exit: 0
Output:
        assert CORES_READS_HEADING.removeprefix("### ") in factory, "the map doesn't point to it"
        assert (fit["admitted"], fit["cores"], fit["weight"]) == ("fit", 3.0, 3), fit
        assert (by_weight["admitted"], by_weight["cores"]) == ("weight", 1), by_weight
        if factory.machine_pool._children_usage() is not None:  # no accounting writes no row (360 R5)
            assert [r["admitted"] for r in _use_rows(record)] == ["fit", "weight"]
        old = {"change": "009-old", "kind": "gate", "step": "gate", "weight": 4, "slots": [0, 1, 2, 3],
               "since": 1.0}  # fmt: skip
        got = RECORDS.read_hold(json.dumps(old))
        assert (got["admitted"], got["cores"]) == ("weight", None), got
        odd = RECORDS.read_hold(json.dumps({**old, "admitted": "x", "cores": "2"}))
        assert (odd["admitted"], odd["cores"]) == ("weight", None), odd
        where = _common(root)
        (where / factory.run_records.HOLD_NAME.format("1-old")).write_text(json.dumps(old))
        fd = os.open(where / factory.run_records.HOLD_LOCK.format("1-old"), os.O_RDWR | os.O_CREAT)
        try:
            assert factory._try_lock(fd)
            # 10 cores times 4 of 10 slots: 4.0.
            assert factory.machine_pool._reserved_cores(where, 10) == 4.0
        finally:
            os.close(fd)

### Call 22

Command:
    grep -n 'QUEUED\s*=\|def test_a_machine_wait_is_one_line\|def _run_cards\|machine_wait\|def test_the_board_says_status_cause_words' tests/test_board.py | head -20
Exit: 0
Stages: 0 0
Output:
    4665:        {**CARD, "machine_wait": wait},
    5977:    """359 R8: a card whose change has a live ticket carries `machine_wait`: its place in the
    5991:    wait = cards["003-draft-export"]["machine_wait"]
    5996:    other = cards["001-reopen-drafts"]["machine_wait"]
    5998:    assert "machine_wait" not in cards["002-draft-history"]
    6006:    `test_a_machine_wait_is_one_line`, the band's in
    6358:def _run_cards(call: str, given: object) -> object:
    6457:QUEUED = [{"change": "003-draft-export", "kind": "gate", "weight": 3, "level": "land",
    7622:def test_a_machine_wait_is_one_line() -> None:

### Call 23

Command:
    sed -n 4650,4690p tests/test_board.py; sed -n 5970,6015p tests/test_board.py; sed -n 6450,6470p tests/test_board.py; sed -n 7610,7660p tests/test_board.py; grep -n 'gateQueue(' tests/test_board.py | head
Exit: 0
Stages: 0 0
Output:
            {**CARD, "stage": "test", "column": "needs-you", "decision": "ESCALATE"},
        ]
        got, heads = _run_cards("[input.map(card), input.map(drawerHead)]", cards)
        badges = [_text(n) for t in got for n in _nodes(t, "span")
                  if n["attrs"].get("class", "").startswith("badge")]  # fmt: skip
        assert badges == ["factory", "factory"], badges
        assert all("READY" not in _text(t) and "ESCALATE" not in _text(t) for t in got)
        pills = [[_text(n) for n in h["meta"] if n["attrs"].get("class") == "d-pill"] for h in heads]
        assert pills == [["factory", "ready"], ["factory", "needs you"]], pills
        said = [_text([*h["meta"], *h["under"]]) for h in heads]
        assert all("READY" not in t and "ESCALATE" not in t for t in said), said


    SEED_ROWS = [
        {"id": "2026-11-02-1", "kind": "bug", "severity": "high", "title": "Drafts lose their title",
         "theme": "drafts", "age_days": 3, "issues": [], "after": [], "group": "ready",
    5835:    none; the board makes and removes no ticket, a dead one included. The page's `gateQueue()`
    5867:    page's `gateQueue()` draws both, run under node in
    6709:    strip = _run_cards("[gateQueue(input.q, input.m, input.now), gateQueue([], input.m, input.now),"
    6710:                       " gateQueue([], null, input.now)]",

### Call 24

Command:
    tail -30 tests/test_gate_queue.py
Exit: 0
Output:
            "{", "[]", "7",
            {"text": "", "remote": "round_remote", "at": "2026-12-26T10:00:00Z"},
            {"text": 7, "remote": "round_remote", "at": "2026-12-26T10:00:00Z"},
            {"text": "x" * (records.WARNING_CUT + 1), "remote": "round_remote",
             "at": "2026-12-26T10:00:00Z"},
            {"text": "low\x1b[31m", "remote": "round_remote", "at": "2026-12-26T10:00:00Z"},
            {"text": "low", "remote": "round remote; rm", "at": "2026-12-26T10:00:00Z"},
            {"text": "low", "remote": None, "at": "2026-12-26T10:00:00Z"},
            {"text": "low", "remote": "round_remote", "at": "yesterday"},
            {"text": "low", "remote": "round_remote"},
        ],
    )  # fmt: skip
    def test_read_remote_warning_refuses_bad_shapes(note) -> None:
        """602 R14: a note that isn't an object, or whose text is empty, too long or holds a control
        character, whose remote isn't a key's shape, or whose time won't read, is None."""
        text = note if isinstance(note, str) else json.dumps(note)
        assert records.read_remote_warning(text) is None
        good = {"text": "x" * records.WARNING_CUT, "remote": "round_remote",
                "at": "2026-12-26T10:00:00Z"}  # fmt: skip
        assert records.read_remote_warning(json.dumps(good)) == good

### Call 25

Command:
    cat >> tests/test_gate_queue.py <<'EOF'


    # ---------------------------------------------------------------- 665: which wait it is

    GiB = 2**30


    def _queued(token: <redacted>, kind: str = "gate", weight: int = 6, **more) -> dict:
        """A ticket in `take_plan()`'s queue: `change` from its token, its step a round check."""
        return {"token": <redacted>, "change": f"{token}-x", "kind": kind, "weight": weight,
                "turn": True, "wide": False, "cause": None, "step": "round-check", **more}  # fmt: skip


    def _hold(change: str, slots: list[int], label: str | None = "round-check") -> dict:
        return {"change": change, "kind": "gate", "step": "gate", "weight": len(slots),
                "slots": slots, "since": 1.0, "admitted": "weight", "cores": None,
                "label": label}  # fmt: skip


    @pytest.mark.portable
    @pytest.mark.parametrize(
        ("extra", "field"),
        [
            ({"wait": "deciding"}, "wait"),
            ({"wait": {"kind": "nope"}}, "wait"),
            ({"wait": {}}, "wait"),
            ({"wait": {"kind": "short", "need": 3}}, "wait"),
            ({"wait": {"kind": "short", "need": -1, "free": 2}}, "wait"),
            ({"wait": {"kind": "short", "need": True, "free": 2}}, "wait"),
            ({"wait": {"kind": "short", "need": float("nan"), "free": 2}}, "wait"),
            ({"wait": {"kind": "short", "need": 3, "free": 2.5}}, "wait"),
            ({"wait": {"kind": "mem-outside", "name": "\x1b\x07", "bytes": 1, "own": 1}}, "wait"),
            ({"wait": {"kind": "mem-outside", "name": 7, "bytes": 1, "own": 1}}, "wait"),
            ({"wait": {"kind": "behind", "ahead": {"step": "round-check"}}}, "wait"),
            ({"wait": {"kind": "behind", "ahead": "661"}}, "wait"),
            ({"wait": {"kind": "mem-unread", "critical": "yes"}}, "wait"),
            ({"wait": {"kind": "pool-full", "slots": 8, "holders": "a", "others": 0}}, "wait"),
            ({"step": "nope"}, "step"),
            ({"step": 3}, "step"),
            ({"task": "Build"}, "task"),
            ({"task": "x" * 25}, "task"),
            ({"task": "two words"}, "task"),
            ({"task": 3}, "task"),
        ],
    )
    def test_a_wait_that_wont_read_leaves_the_ticket(extra, field) -> None:
        """665 R1: a `wait`, `step` or `task` that won't read, or a kind this reader doesn't know,
        leaves the ticket in the queue with that field None; a well-formed one reads, cleaned."""
        found = records.read_ticket(json.dumps({**TICKET, **extra}))
        assert found is not None, extra
        assert found[field] is None, found
        good = {
            "wait": {"kind": "mem-outside", "name": "fse\x1bvents" + "d" * 80, "bytes": 3, "own": 1,
                     "critical": True, "stray": 1},
            "step": "round-check", "task": "land-review",
        }  # fmt: skip
        read = records.read_ticket(json.dumps({**TICKET, **good}))
        assert read["step"] == "round-check" and read["task"] == "land-review", read
        assert read["wait"] == {"kind": "mem-outside", "name": ("fsevents" + "d" * 80)[:64],
                                "bytes": 3, "own": 1, "critical": True}  # fmt: skip
        assert records.read_ticket(json.dumps({**TICKET, "task": "x" * 24}))["task"] == "x" * 24


    OLDER = [
        ({}, "cause unknown"),
        ({"cause": "slots"}, "slots full"),
        ({"cause": "memory"}, "memory pressure"),
        ({"cause": "cpu"}, "cores reserved"),
        ({"cause": "slots", "wait": "pool-full"}, "slots full"),
        ({"cause": "memory", "wait": {"kind": "mem-own"}}, "memory pressure"),
        ({"cause": "cpu", "wait": {"kind": "cpu-booked-later"}}, "cores reserved"),
        ({"cause": "slots", "wait": {"kind": "mem-own", "own": 1, "has": 2}}, "slots full"),
        ({"cause": "memory", "wait": {"kind": "cpu-busy", "need": 1, "load": 2, "cores": 4}},
         "memory pressure"),
        ({"cause": "cpu", "wait": {"kind": "short", "need": 3, "free": 1}}, "cores reserved"),
        ({"cause": "slots", "wait": {"kind": "deciding"}}, "slots full"),
        ({"wait": {"kind": "short", "need": 3, "free": 1}}, "cause unknown"),
    ]  # fmt: skip


    @pytest.mark.portable
    @pytest.mark.parametrize(("extra", "said"), OLDER)
    def test_an_older_ticket_reads_as_its_cause(extra, said) -> None:
        """665 R2: a ticket with no wait, one that won't read or that this reader doesn't know, or one
        of another cause than the ticket's, shows its cause's words; the fields `read_ticket()`
        gave before read the same with the new ones beside them."""
        ticket = records.read_ticket(json.dumps({**TICKET, **extra}))
        assert sdlc.queue_said(ticket) == said, (extra, ticket)
        old = ("change", "level", "dependents", "pid", "since", "kind", "weight", "cause", "turn",
               "wide")  # fmt: skip
        bare = records.read_ticket(json.dumps({**TICKET, "cause": extra.get("cause")}))
        assert {k: ticket[k] for k in old} == {k: bare[k] for k in old}


    @pytest.mark.portable
    def test_behind_shows_under_any_cause_and_deciding_under_none() -> None:
        """665 R2: `behind` and `turn-kept` belong to every cause; `deciding` to none."""
        behind = {"kind": "behind", "ahead": {"change": "661-x", "step": "round-check"}}
        for cause in records.TICKET_CAUSES:
            ticket = records.read_ticket(json.dumps({**TICKET, "cause": cause, "wait": behind}))
            assert sdlc.queue_said(ticket) == "behind 661 in line", cause
        ticket = records.read_ticket(json.dumps({**TICKET, "wait": {"kind": "deciding"}}))
        assert sdlc.queue_said(ticket) == "deciding"


    # R4's table: queues over a pool of 8 (a gate 6, the agents' room 5 to 7, the wide room 1 to 7).
    PLAN_QUEUES = [
        [_queued("a")],
        [_queued("a", turn=False, weight=2)],
        [_queued("a", "accept")],
        [_queued("a", "agent", 1)],
        [_queued("a", "agent", 1, wide=True)],
        [_queued("g"), _queued("a", "agent", 1, wide=True), _queued("b", "agent", 1, wide=True)],
        [_queued("a", "agent", 1), _queued("g"), _queued("b", "agent", 1)],
        [_queued("f", turn=False, weight=2, cause="cpu"), _queued("g"), _queued("a", "agent", 1)],
        [_queued("g"), _queued("h"), _queued("i", "accept")],
        [_queued("c", "agent", 2, cause="cpu"), _queued("g", weight=3), _queued("a", "agent", 1)],
        [_queued("f", turn=False, weight=3, cause="memory"), _queued("g", turn=False, weight=4)],
    ]
    FREE_SETS = [set(range(8)), set(range(1, 8)), {0, 1}, {5, 6, 7}, {7}, set(), {0, 3, 4, 7},
                 set(range(5))]  # fmt: skip


    @pytest.mark.portable
    def test_slot_wait_agrees_with_take_plan() -> None:
        """665 R4: over every queue, free set, strictness and ticket, `slot_wait()` gives a wait
        exactly when `take_plan()` gives that ticket no slots."""
        tried = 0
        for queue in PLAN_QUEUES:
            for free in FREE_SETS:
                for strict in (False, True):
                    for ticket in queue:
                        plan = records.take_plan(queue, ticket["token"], free, 8, strict)
                        wait = records.slot_wait(queue, ticket["token"], free, 8, strict, [])
                        assert (plan is None) == (wait is not None), (queue, free, strict, ticket)
                        tried += 1
        assert tried > 300, tried


    HOLDS = [_hold("660-a", [1, 2, 3, 4], "remote-check"), _hold("657-b", [5, 6], "round-check"),
             _hold("659-c", [7], "session"), _hold("658-d", [0], None)]  # fmt: skip
    SLOT_WAITS = [
        ("turn-held", [_queued("a")], "a", set(range(1, 8)), HOLDS,
         {"kind": "turn-held", "holder": {"change": "658-d", "step": None}}),
        ("turn-held, no hold", [_queued("a")], "a", set(range(1, 8)), [],
         {"kind": "turn-held"}),
        ("behind", [_queued("g", cause="memory"), _queued("a")], "a", set(range(8)), [],
         {"kind": "behind", "ahead": {"change": "g-x", "step": "round-check", "cause": "memory"}}),
        ("behind an agent", [_queued("b", "agent", 1), _queued("a", "agent", 1)], "a", {7}, [],
         {"kind": "behind", "ahead": {"change": "b-x", "step": "round-check", "cause": None}}),
        ("turn-kept", [_queued("f", turn=False, weight=2, cause="cpu"), _queued("a")], "a",
         set(range(8)), [],
         {"kind": "turn-kept", "ahead": {"change": "f-x", "step": "round-check", "cause": "cpu"}}),
        ("room-full", [_queued("a", "agent", 1)], "a", set(range(5)), [],
         {"kind": "room-full", "size": 3, "wide": False}),
        ("wide room-full", [_queued("a", "agent", 1, wide=True)], "a", {0}, [],
         {"kind": "room-full", "size": 7, "wide": True}),
        ("pool-full", [_queued("a")], "a", set(), HOLDS,
         {"kind": "pool-full", "slots": 8, "others": 1,
          "holders": [{"change": "660-a", "step": "remote-check", "slots": 4},
                      {"change": "657-b", "step": "round-check", "slots": 2},
                      {"change": "658-d", "step": None, "slots": 1}]}),
        ("short", [_queued("a", "accept")], "a", {0, 1, 2}, [],
         {"kind": "short", "need": 6, "free": 3}),
        ("short on its turn", [_queued("a")], "a", {0, 6}, [],
         {"kind": "short", "need": 6, "free": 2}),
    ]  # fmt: skip


    @pytest.mark.portable
    @pytest.mark.parametrize(("case", "queue", "mine", "free", "holds", "want"), SLOT_WAITS,
                             ids=[c[0] for c in SLOT_WAITS])  # fmt: skip
    def test_each_slots_wait_names_itself(case, queue, mine, free, holds, want) -> None:
        """665 R5: each slots wait is its kind, in R5's order, naming who holds it up."""
        got = records.slot_wait(queue, mine, free, 8, False, holds)
        assert got == want, (case, got)
        assert records.read_wait(want) == want, "a wait slot_wait() gives reads back as it is"


    STEPS = [
        (("gate", "gate", "normal"), {}, "round-check"),
        (("gate", "gate", "land"), {}, "landing-gate"),
        (("gate", "build", "land"), {}, "slow-gate"),
        (("gate", "gate", "land"), {"fallback": True}, "fallback"),
        (("gate", "check", "normal"), {"fallback": True}, "fallback"),
        (("agent", "remote-gate", "normal"), {}, "remote-check"),
        (("gate", "check", "normal"), {}, "check"),
        (("accept", "precheck", "normal"), {}, "precheck"),
        (("accept", "accept", "land"), {}, "accept"),
        (("accept", None, "land"), {}, "accept"),
        (("agent", "agent", "normal"), {}, "session"),
        (("ui-agent", "agent", "land"), {}, "session"),
        (("ui-agent", "shots", "normal"), {}, "screenshots"),
        (("agent", "command", "normal"), {"size": "small"}, "small-command"),
        (("agent", "command", "normal"), {"size": "suite"}, "suite-command"),
        (("agent", "command", "normal"), {"size": "remote"}, "remote-command"),
        (("agent", "command", "normal"), {}, "command"),
        (("gate", "hand-gate", "normal"), {}, "hand-gate"),
        (("gate", None, "normal"), {}, "round-check"),
        (("gate", "something-new", "normal"), {}, None),
    ]  # fmt: skip


    @pytest.mark.portable
    @pytest.mark.parametrize(("args", "more", "key"), STEPS)
    def test_each_step_names_itself(args, more, key) -> None:
        """665 R11: `step_label()` gives each step its key from what `machine_slots()` gets, and each
        key has its words."""
        assert records.step_label(*args, **more) == key
        if key is not None:
            assert records.STEP_LABELS[key]
        assert records.step_words("session", "land-review") == "land-review session"
        assert records.step_words("session", None) == "agent session"
        assert records.step_words("fallback", None) == "fallback after a remote"
        assert records.step_words(None, None) is None


    @pytest.mark.portable
    def test_urgent_says_marked_or_aged() -> None:
        """665 R12: `queue_order()` says why a ticket is urgent: `marked` (the mark wins over age),
        `aged` past `URGENT_AFTER`, else None, and orders as before."""
        late = records.URGENT_AFTER + 1
        table = [
            _ticket("m", "001-m", ago=5), _ticket("a", "002-a", ago=late),
            _ticket("b", "003-b", ago=late), _ticket("n", "004-n", ago=5),
            _ticket("l", "005-l", level="land", ago=late),
        ]  # fmt: skip
        got = records.queue_order(table, {"001-m", "003-b", "005-l"}, NOW)
        assert {t["token"]: t["urgent_by"] for t in got} == {
            "m": "marked", "a": "aged", "b": "marked", "n": None, "l": None,
        }  # fmt: skip
        assert [t["token"] for t in got] == ["l", "a", "b", "m", "n"]
        assert [t["token"] for t in records.queue_order(TABLE, URGENT, NOW)] == ORDER


    WORDS = [
        ({"kind": "deciding"}, "deciding"),
        ({"kind": "pool-full", "slots": 18, "others": 2,
          "holders": [{"change": "660-x", "step": "remote-check", "slots": 10},
                      {"change": "657-y", "step": "round-check", "slots": 6}]},
         "slots full: 18 of 18 held by 660's remote check (10), 657's round check (6) and 2 more"),
        ({"kind": "pool-full", "slots": 4, "others": 0,
          "holders": [{"change": "hand", "step": None, "slots": 4}]},
         "slots full: 4 of 4 held by hand (4)"),
        ({"kind": "pool-full", "slots": 4, "others": 0, "holders": []}, "slots full: 4 of 4 held"),
        ({"kind": "short", "need": 13, "free": 5}, "needs 13 slots, 5 free"),
        ({"kind": "room-full", "size": 5, "wide": False}, "agents' room full: 5 of 5 held"),
        ({"kind": "room-full", "size": 17, "wide": True},
         "small commands' room full: 17 of 17 held"),
        ({"kind": "turn-held", "holder": {"change": "657-y", "step": "round-check"}},
         "gates' turn held by 657's round check"),
        ({"kind": "turn-held"}, "gates' turn held"),
        ({"kind": "behind", "ahead": {"change": "661-z", "step": "round-check", "cause": "slots"}},
         "behind 661 in line"),
        ({"kind": "behind", "ahead": {"change": "661-z", "step": None, "cause": "memory"}},
         "behind 661 in line, which waits for memory"),
        ({"kind": "behind", "ahead": {"change": "661-z", "step": None, "cause": "cpu"}},
         "behind 661 in line, which waits for cores"),
        ({"kind": "turn-kept", "ahead": {"change": "661-z", "step": "round-check", "cause": "cpu"}},
         "behind 661's round check, which waits for cores"),
        ({"kind": "mem-own", "own": int(22.1 * GiB), "has": 36 * GiB},
         "memory pressure: the factory's steps hold 22.1 of 36.0 GB"),
        ({"kind": "mem-outside", "name": "fseventsd", "bytes": int(16.7 * GiB), "own": 6 * GiB},
         "memory pressure from outside: fseventsd holds 16.7 GB (factory 6.0 GB)"),
        ({"kind": "mem-unread"}, "memory pressure (whose can't be read)"),
        ({"kind": "mem-unread", "critical": True}, "critical memory pressure (whose can't be read)"),
        ({"kind": "mem-own", "own": 1 * GiB, "has": 2 * GiB, "critical": True},
         "critical memory pressure: the factory's steps hold 1.0 of 2.0 GB"),
        ({"kind": "cpu-booked", "need": 10.2, "reserved": 10.2, "cores": 18, "load": 3.0,
          "owed": 0.0, "others": 0, "holder": {"change": "660-x", "step": "remote-check",
                                               "cores": 10.2}},
         "cores booked: needs 10.2, 660's remote check holds 10.2 of 18 (load 3.0)"),
        ({"kind": "cpu-booked", "need": 10.2, "reserved": 14.0, "cores": 18, "load": 3.0,
          "owed": 0.9, "others": 2, "holder": {"change": "660-x", "step": "remote-check",
                                               "cores": 10.2}},
         "cores booked: needs 10.2, 14.0 of 18 booked, the most by 660's remote check (10.2) "
         "(load 3.0); 0.9 owed to steps ahead"),
        ({"kind": "cpu-booked", "need": 2.0, "reserved": 0.0, "cores": 8, "load": 0.0,
          "owed": 4.0, "others": 0},
         "cores booked: needs 2.0, 0.0 of 8 booked (load 0.0); 4.0 owed to steps ahead"),
        ({"kind": "cpu-busy", "need": 10.2, "load": 15.4, "cores": 18},
         "CPU busy: needs 10.2, load 15.4 of 18"),
        ({"kind": "cpu-stalled", "load": 17.9, "cores": 18}, "CPU stalled: load 17.9 of 18"),
        ({"kind": "cpu-behind", "ahead": {"change": "661-z", "step": "round-check", "cores": 0.9}},
         "behind 661, which waits for cores (needs 0.9)"),
    ]  # fmt: skip


    @pytest.mark.portable
    @pytest.mark.parametrize(("wait", "said"), WORDS, ids=[f"{w['kind']}-{i}" for i, (w, _) in
                                                           enumerate(WORDS)])  # fmt: skip
    def test_each_wait_has_its_words(wait, said) -> None:
        """665 R13: `wait_words()` says each kind as the spec's table has it; every kind is said."""
        assert records.read_wait(wait) is not None, wait
        assert records.wait_words(wait) == said
        assert {w["kind"] for w, _ in WORDS} == set(records.WAIT_KINDS)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_gate_queue.py -k "wont_read or older_ticket or behind_shows or agrees or names_itself or urgent_says or has_its_words" 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_gate_queue.py::test_each_wait_has_its_words[behind-10] - At...
    FAILED tests/test_gate_queue.py::test_each_wait_has_its_words[behind-11] - At...
    FAILED tests/test_gate_queue.py::test_each_wait_has_its_words[turn-kept-12]
    FAILED tests/test_gate_queue.py::test_each_wait_has_its_words[mem-own-13] - A...
    FAILED tests/test_gate_queue.py::test_each_wait_has_its_words[mem-outside-14]
    FAILED tests/test_gate_queue.py::test_each_wait_has_its_words[mem-unread-15]
    FAILED tests/test_gate_queue.py::test_each_wait_has_its_words[mem-unread-16]
    FAILED tests/test_gate_queue.py::test_each_wait_has_its_words[mem-own-17] - A...
    FAILED tests/test_gate_queue.py::test_each_wait_has_its_words[cpu-booked-18]
    FAILED tests/test_gate_queue.py::test_each_wait_has_its_words[cpu-booked-19]
    FAILED tests/test_gate_queue.py::test_each_wait_has_its_words[cpu-booked-20]
    FAILED tests/test_gate_queue.py::test_each_wait_has_its_words[cpu-busy-21] - ...
    FAILED tests/test_gate_queue.py::test_each_wait_has_its_words[cpu-stalled-22]
    FAILED tests/test_gate_queue.py::test_each_wait_has_its_words[cpu-behind-23]
    89 failed, 112 deselected in 2.35s

### Call 26

Command:
    grep -n '^def _number\|^def _named\|^def _listed\|^def _in_gb\|^def _whole_cores\|^def _held_by\|^def _who\b\|^def _fact\b' scripts/run_records.py scripts/sdlc.py plugins/factory/scripts/*.py
Exit: 0
Output:
    scripts/run_records.py:3753:def _fact(kind: str, value: object) -> tuple[bool, object]:
    scripts/run_records.py:3774:def _who(value: object) -> dict | None:
    scripts/run_records.py:4020:def _held_by(record: dict) -> dict:
    scripts/run_records.py:4082:def _number(change: str) -> str:
    scripts/run_records.py:4088:def _named(who: dict) -> str:
    scripts/run_records.py:4094:def _listed(parts: list[str]) -> str:
    scripts/run_records.py:4098:def _in_gb(size: int) -> str:
    scripts/run_records.py:4102:def _whole_cores(cores: float) -> str:
    scripts/run_records.py:4376:def _number(value: object) -> float | None:
    scripts/sdlc.py:1567:def _number(name: str) -> int:
    plugins/factory/scripts/factory.py:2162:def _listed(names: list[str]) -> str:
    plugins/factory/scripts/factory.py:15013:def _numbered(body: str, number: str) -> str:
    plugins/factory/scripts/factory.py:15153:def _listed_value(ids: list[str]) -> str:
    plugins/factory/scripts/train.py:1911:def _named_gate(main: Path, cfg: dict, state: dict, trees: dict[str, Path]) -> dict | None:

### Call 27

Command:
    python3 - <<'EOF'
    import re
    p='scripts/run_records.py'
    s=open(p).read()
    start=s.index('def wait_words(')
    end=s.index('def read_urgent(')
    seg=s[start:end]
    seg=seg.replace('_number(', '_change_number(').replace('_listed(', '_and_listed(')
    s=s[:start]+seg+s[end:]
    open(p,'w',newline='\n').write(s)
    EOF
    grep -n '_change_number\|_and_listed' scripts/run_records.py | head; uv run --group dev pytest -q -p no:randomly tests/test_gate_queue.py -k "wont_read or older_ticket or behind_shows or agrees or names_itself or urgent_says or has_its_words" 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    4048:        held = f" by {_and_listed(named)}" if named else ""
    4064:        return f"behind {_change_number(ahead['change'])}, which waits for cores{needs}"
    4082:def _change_number(change: str) -> str:
    4091:    return f"{_change_number(who['change'])}'s {words}" if words else _change_number(who["change"])
    4094:def _and_listed(parts: list[str]) -> str:
    FAILED tests/test_gate_queue.py::test_an_older_ticket_reads_as_its_cause[extra0-cause unknown]
    FAILED tests/test_gate_queue.py::test_an_older_ticket_reads_as_its_cause[extra1-slots full]
    FAILED tests/test_gate_queue.py::test_an_older_ticket_reads_as_its_cause[extra2-memory pressure]
    FAILED tests/test_gate_queue.py::test_an_older_ticket_reads_as_its_cause[extra3-cores reserved]
    FAILED tests/test_gate_queue.py::test_an_older_ticket_reads_as_its_cause[extra4-slots full]
    FAILED tests/test_gate_queue.py::test_an_older_ticket_reads_as_its_cause[extra5-memory pressure]
    FAILED tests/test_gate_queue.py::test_an_older_ticket_reads_as_its_cause[extra6-cores reserved]
    FAILED tests/test_gate_queue.py::test_an_older_ticket_reads_as_its_cause[extra7-slots full]
    FAILED tests/test_gate_queue.py::test_an_older_ticket_reads_as_its_cause[extra8-memory pressure]
    FAILED tests/test_gate_queue.py::test_an_older_ticket_reads_as_its_cause[extra9-cores reserved]
    FAILED tests/test_gate_queue.py::test_an_older_ticket_reads_as_its_cause[extra10-slots full]
    FAILED tests/test_gate_queue.py::test_an_older_ticket_reads_as_its_cause[extra11-cause unknown]
    FAILED tests/test_gate_queue.py::test_behind_shows_under_any_cause_and_deciding_under_none
    FAILED tests/test_gate_queue.py::test_each_slots_wait_names_itself[pool-full]
    14 failed, 75 passed, 112 deselected in 0.42s

### Call 28

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_gate_queue.py -k "names_itself and pool" 2>&1 | grep -E 'assert|Error' | head -5
Exit: 0
Stages: 1 0 0
Output:
    >       assert got == want, (case, got)
    E       AssertionError: ('pool-full', {'kind': 'turn-held', 'holder': {'change': '658-d', 'step': None}})
    E       assert {'kind': 'tur...'step': None}} == {'kind': 'poo... 'slots': 1}]}
    tests/test_gate_queue.py:1647: AssertionError

### Call 29

Command:
    python3 - <<'EOF'
    p='tests/test_gate_queue.py'
    s=open(p).read()
    old='    ("pool-full", [_queued("a")], "a", set(), HOLDS,'
    assert s.count(old)==1
    s=s.replace(old,'    ("pool-full", [_queued("a", turn=False)], "a", set(), HOLDS,')
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_gate_queue.py -k "names_itself" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ..............................                                           [100%]
    30 passed, 171 deselected in 0.17s

### Call 30

Command:
    grep -nE '^(SLOT_GRACE|SLOT_GRACE_POLL|SLOT_POLL|MEMORY_POLL|CPU_POLL|SLOT_WAIT|COMMAND_WAIT) *=' plugins/factory/scripts/factory.py; sed -n 256,300p tests/test_gate_queue.py; sed -n 481,510p tests/test_gate_queue.py
Exit: 0
Output:
            try:
                with factory.machine_pool.machine_slots(
                    root, factory.machine_pool.machine_of(1), NAME, "gate", "land"
                ):
                    pass
            except factory.MemoryWaitExpired:
                raised.append(time.time())

        thread = threading.Thread(target=head)
        thread.start()
        _until(lambda: _jsons(root) == 1)
        behind = _waiter(root, "009-behind", "normal")
        thread.join(timeout=30)
        out, err = behind.communicate(timeout=60)
        assert raised, "the head never gave up"
        assert float(out.split()[2]) >= raised[0], "a ticket behind took the head's slot"


    def test_an_uncontested_gate_starts_as_before(tmp_path, capsys) -> None:
        """R12: alone with a free slot, or with a slot to spare for every ticket ahead (an agent's,

### Call 31

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/machine_pool.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:80]
        s=s.replace(old,new)

    rep('''def _take_ticket(
        where: Path, change: str, level: str, dependents: int, kind: str = "gate", weight: int = 1,
        turn: bool = True, wide: bool = False,
    ) -> tuple[str, int]:  # fmt: skip
        """Put a ticket in line: its lock taken first, then its content written, so a ticket is never
        readable without a live holder. `turn` False for a gate that needs no turn (370 R1); `wide`
        for an agent's `small` command that may take the wide room (598 R2). Returns its token and
        the lock's descriptor."""''','''def _take_ticket(
        where: Path, change: str, level: str, dependents: int, kind: str = "gate", weight: int = 1,
        turn: bool = True, wide: bool = False, step: str | None = None, task: str | None = None,
    ) -> tuple[str, int]:  # fmt: skip
        """Put a ticket in line: its lock taken first, then its content written, so a ticket is never
        readable without a live holder. `turn` False for a gate that needs no turn (370 R1); `wide`
        for an agent's `small` command that may take the wide room (598 R2). Its first wait is
        `deciding`, until its first check (665 R3), and it names its `step` key and an agent
        session's `task` when given (R11). Returns its token and the lock's descriptor."""''')
    rep('''                  "weight": weight, "turn": turn, "wide": wide}  # fmt: skip
            factory._write_atomic(''','''                  "weight": weight, "turn": turn, "wide": wide,
                      "wait": {"kind": "deciding"},
                      **({"step": step} if step else {}), **({"task": task} if task else {})}  # fmt: skip
            factory._write_atomic(''')
    rep('''def _note_cause(where: Path, token: <redacted>, cause: str) -> None:
        """Rewrite ticket `token` with why it waits (359 R2), everything else as written."""
        path = where / factory.run_records.TICKET_NAME.format(token)
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                factory._record_write(path, json.dumps({**data, "cause": cause}))''','''def _note_cause(where: Path, token: <redacted>, cause: str, wait: dict | None = None) -> None:
        """Rewrite ticket `token` with why it waits (359 R2), and which wait it is with `wait`, in the
        one rewrite, so no reader sees a wait without its cause (665 R10); everything else as
        written."""
        path = where / factory.run_records.TICKET_NAME.format(token)
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                said = {"cause": cause, **({"wait": wait} if wait is not None else {})}
                factory._record_write(path, json.dumps({**data, **said}))''')
    open(p,'w',newline='\n').write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 32

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/machine_pool.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:80]
        s=s.replace(old,new)

    rep('''    wait: float | None = None, size: str | None = None, done: dict | None = None,
        wide: bool = False,
    ) -> Iterator[tuple[int | None, float]]:  # fmt: skip''','''    wait: float | None = None, size: str | None = None, done: dict | None = None,
        wide: bool = False, fallback: bool = False, task: str | None = None,
    ) -> Iterator[tuple[int | None, float]]:  # fmt: skip''')
    rep('''    agents' room."""
        where = factory._slot_dir(root)''','''    agents' room.

        Which wait it is (665): its ticket and its hold name its step's key (`step_label()`, with
        `fallback` for the local run after a remote's exit 75, and an agent session's `task` on the
        ticket), and each poll that leaves it waiting writes its `wait` beside its `cause`: the slots
        wait `slot_wait()` names, and when that says a step ahead is owed its slots (`behind`,
        `turn-kept`), that one whatever memory and CPU go on to say (R6); else the memory branch's
        `memory_wait()` and the CPU branch's `cpu_wait()`. A slots wait is written only when its kind or
        whom it names moves, a memory or CPU wait at each of its polls (`wait_moved()`, R10), and the
        holds a slots wait names are read at most once a `MEMORY_POLL`."""
        where = factory._slot_dir(root)''')
    rep('''    kind = "agent" if kind == "ui-agent" else kind
        what = _slots_text(kind, need)''','''    label = factory.run_records.step_label(kind, used["step"], level, size, fallback)
        kind = "agent" if kind == "ui-agent" else kind
        what = _slots_text(kind, need)''')
    rep('''    spent, cause, mark = {"slots": 0.0, "memory": 0.0, "cpu": 0.0}, None, start

        def charge(now_cause: str | None) -> None:
            nonlocal cause, mark
            now = time.monotonic()
            if now_cause or cause:
                spent[now_cause or cause] += now - mark
            mark = now
            if now_cause and now_cause != cause:
                cause = now_cause
                _note_cause(where, token, now_cause)
    ''','''    spent, cause, mark = {"slots": 0.0, "memory": 0.0, "cpu": 0.0}, None, start
        # The wait last written on the ticket, and the holds a slots wait names, with when read.
        written, holds, holds_at = None, [], None

        def charge(now_cause: str | None, now_wait: dict | None = None) -> None:
            nonlocal cause, mark, written
            now = time.monotonic()
            if now_cause or cause:
                spent[now_cause or cause] += now - mark
            mark = now
            if now_cause and now_cause != cause:
                cause, written = now_cause, now_wait
                _note_cause(where, token, now_cause, now_wait)
            elif now_cause and factory.run_records.wait_moved(written, now_wait):
                written = now_wait
                _note_ticket(where, token, wait=now_wait)

        def slots_wait(queue: list[dict], free: list[int]) -> dict | None:
            nonlocal holds, holds_at
            records = factory.run_records
            found = records.slot_wait(queue, token, set(free), slots, held > 0)
            if found is None or found["kind"] not in ("pool-full", "turn-held"):
                return found
            if holds_at is None or time.monotonic() - holds_at >= factory.MEMORY_POLL:
                holds, holds_at = _live_holds(where), time.monotonic()
            return records.slot_wait(queue, token, set(free), slots, held > 0, holds)
    ''')
    rep('''        token, ticket_fd = _take_ticket(where, change, level, dependents, kind, need, turn, wide)''','''        token, ticket_fd = _take_ticket(
                where, change, level, dependents, kind, need, turn, wide, label, task
            )''')
    rep('''            # A step behind the head reads memory too while it could take a free slot (317, 355
                # R10): under pressure the head lets its slots go, and the true reason to wait is
                # memory. A gate with no turn free could take none, so it waits on the slot.
                mine = factory.run_records.slot_pick(kind, need, set(free), slots, turn=turn, wide=wide)
                if (taken is not None or mine) and _read_memory(where, seen):
                    for k in taken or []:
                        factory._unlock(fds[k])
                    taken = None
                    charge("memory")''','''            # Which slots wait it is, decided before memory and CPU are read (665 R6): one owed
                # its slots by a step ahead waits its turn, whatever they go on to say.
                in_slots = slots_wait(queue, free) if taken is None else None
                in_line = in_slots if in_slots and in_slots["kind"] in ("behind", "turn-kept") else None
                # A step behind the head reads memory too while it could take a free slot (317, 355
                # R10): under pressure the head lets its slots go, and the true reason to wait is
                # memory. A gate with no turn free could take none, so it waits on the slot.
                mine = factory.run_records.slot_pick(kind, need, set(free), slots, turn=turn, wide=wide)
                if (taken is not None or mine) and _read_memory(where, seen):
                    for k in taken or []:
                        factory._unlock(fds[k])
                    taken = None
                    charge("memory", in_line or memory_wait(factory._LAST_READING.get("reading")))''')
    rep('''                reserved = _reserved_cores(where, slots)
                    # A step waiting for cores ahead in line is owed them first: its declared cores
                    # count as in use, so a lighter step behind never overtakes it on CPU (R9).
                    owed = _waiting_cores(where, queue[:place])''','''                live = _live_holds(where)
                    reserved = _reserved_cores(where, slots, live)
                    # A step waiting for cores ahead in line is owed them first: its declared cores
                    # count as in use, so a lighter step behind never overtakes it on CPU (R9).
                    owed = _waiting_cores(where, queue[:place])''')
    rep('''                    if cause != "cpu":
                            _note_ticket(where, token, cores=cores)
                        charge("cpu")''','''                    if cause != "cpu":
                            _note_ticket(where, token, cores=cores)
                        charge("cpu", in_line or cpu_wait(
                            cores, reading["load"], stalled, reserved, owed, usable_cores(),
                            [(h, _hold_cores(h, slots)) for h in live],
                            _first_waiting(where, queue[:place]) if owed else None,
                        ))  # fmt: skip''')
    rep('''            if taken is None:
                    charge("slots")
                    if not said:''','''            if taken is None:
                    charge("slots", in_slots)
                    if not said:''')
    rep('''            "change": change, "kind": kind, "step": step or kind, "weight": need,
                "slots": taken, "since": time.time(), "admitted": used["admitted"],
                "cores": cores if cores is not None else used["share"],
            })  # fmt: skip''','''            "change": change, "kind": kind, "step": step or kind, "weight": need,
                "slots": taken, "since": time.time(), "admitted": used["admitted"],
                "cores": cores if cores is not None else used["share"], "label": label,
            })  # fmt: skip''')
    rep('''def _reserved_cores(where: Path, slots: int) -> float | None:
        """The cores every other live hold declares, for a step admitted by fit (366 R6, R7):
        `read_hold()`'s, an older writer's estimated from its weight (R12). The cores in use are the
        larger of these and the load; the wait's line names the two apart (566). None while no other
        live hold exists: a lone step waits on CPU only behind a step ahead in line waiting for cores
        (`_waiting_cores()`)."""
        head, tail = factory.run_records.HOLD_NAME.split("{}")
        total, found = 0.0, False
        try:
            paths = sorted(where.glob(factory.run_records.HOLD_GLOB))
        except OSError:
            paths = []
        for path in paths:
            token = <redacted> : -len(tail)]
            if not factory._ticket_alive(where / factory.run_records.HOLD_LOCK.format(token)):
                continue
            try:
                hold = factory.run_records.read_hold(path.read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError):
                hold = None
            if hold is None:
                continue
            found = True
            cores = hold["cores"]
            total += cores if cores is not None else usable_cores() * hold["weight"] / max(1, slots)
        return total if found else None
    ''','''def _reserved_cores(where: Path, slots: int, holds: list[dict] | None = None) -> float | None:
        """The cores every other live hold declares, for a step admitted by fit (366 R6, R7):
        `read_hold()`'s, an older writer's estimated from its weight (R12), of `holds`, else of
        `_live_holds()`. The cores in use are the larger of these and the load; the wait's line names
        the two apart (566). None while no other live hold exists: a lone step waits on CPU only
        behind a step ahead in line waiting for cores (`_waiting_cores()`)."""
        holds = _live_holds(where) if holds is None else holds
        return sum(_hold_cores(h, slots) for h in holds) if holds else None


    def _hold_cores(hold: dict, slots: int) -> float:
        """The cores a hold declares, an older writer's estimated from its weight (366 R12)."""
        cores = hold["cores"]
        return cores if cores is not None else usable_cores() * hold["weight"] / max(1, slots)


    def _live_holds(where: Path) -> list[dict]:
        """Every live hold beside the slots, as `read_hold()` reads it: a dead one, or one that won't
        read, is left out, never removed."""
        head, tail = factory.run_records.HOLD_NAME.split("{}")
        try:
            paths = sorted(where.glob(factory.run_records.HOLD_GLOB))
        except OSError:
            paths = []
        found = []
        for path in paths:
            token = <redacted> : -len(tail)]
            if not factory._ticket_alive(where / factory.run_records.HOLD_LOCK.format(token)):
                continue
            try:
                hold = factory.run_records.read_hold(path.read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError):
                hold = None
            if hold is not None:
                found.append(hold)
        return found
    ''')
    rep('''def _waiting_cores(where: Path, ahead: list[dict]) -> float:
        """The cores the tickets `ahead` (the queue before a step, `gate_queue_at()`'s) wait for on
        CPU: each whose `cause` is `cpu`, by the `cores` its writer put in it as it began to wait.
        A ticket that won't read, or has no such number, counts none."""
        total = 0.0
        for ticket in ahead:
            if ticket.get("cause") != "cpu":
                continue
            try:
                data = json.loads(
                    (where / factory.run_records.TICKET_NAME.format(ticket["token"])).read_text("utf-8")
                )
            except (OSError, ValueError, UnicodeDecodeError):
                continue
            value = data.get("cores") if isinstance(data, dict) else None
            if isinstance(value, int | float) and not isinstance(value, bool) and 0 <= value < 1e9:
                total += value
        return total
    ''','''def _waiting_cores(where: Path, ahead: list[dict]) -> float:
        """The cores the tickets `ahead` (the queue before a step, `gate_queue_at()`'s) wait for on
        CPU: each whose `cause` is `cpu`, by the `cores` its writer put in it as it began to wait.
        A ticket that won't read, or has no such number, counts none."""
        return sum(cores for _, cores in _cores_waited(where, ahead))


    def _first_waiting(where: Path, ahead: list[dict]) -> dict | None:
        """The first of the tickets `ahead` waiting for cores, as a wait names it (665 R9): its change,
        its step's key and the cores it waits for; None with none."""
        for ticket, cores in _cores_waited(where, ahead):
            return {"change": ticket["change"], "step": ticket.get("step"), "cores": cores}
        return None


    def _cores_waited(where: Path, ahead: list[dict]) -> Iterator[tuple[dict, float]]:
        """Each of the tickets `ahead` whose `cause` is `cpu`, with the `cores` its writer put in it as
        it began to wait; one that won't read, or has no such number, is left out."""
        for ticket in ahead:
            if ticket.get("cause") != "cpu":
                continue
            try:
                data = json.loads(
                    (where / factory.run_records.TICKET_NAME.format(ticket["token"])).read_text("utf-8")
                )
            except (OSError, ValueError, UnicodeDecodeError):
                continue
            value = data.get("cores") if isinstance(data, dict) else None
            if isinstance(value, int | float) and not isinstance(value, bool) and 0 <= value < 1e9:
                yield ticket, value


    def memory_wait(reading: dict | None) -> dict:
        """Which memory wait a reading is (665 R8), from the reading `_read_memory()` kept:
        `mem-outside` when `outside_pressure()` says so, naming the process and its bytes beside the
        factory's own; else `mem-own` when memory wanted, has, the factory's own and the largest
        process outside it all read, the factory's bytes of the machine's; else `mem-unread`. Each
        with `critical` where the reading's `mem_critical` is true. Pure."""
        reading = reading if isinstance(reading, dict) else {}
        critical = {"critical": True} if reading.get("mem_critical") is True else {}
        records = factory.run_records
        if outside_pressure(reading):
            out = reading["mem_outside"]
            wait = {"kind": "mem-outside", "name": out.get("name"), "bytes": out["bytes"],
                    "own": reading["mem_own"], **critical}  # fmt: skip
        elif all(records._whole(reading.get(k)) for k in ("mem_wanted", "mem_has", "mem_own")) and (
            isinstance(reading.get("mem_outside"), dict)
        ):
            wait = {"kind": "mem-own", "own": reading["mem_own"], "has": reading["mem_has"], **critical}
        else:
            wait = {"kind": "mem-unread", **critical}
        return records.read_wait(wait) or {"kind": "mem-unread", **critical}


    def cpu_wait(
        need: float, load: float, stalled: bool, reserved: float | None, owed: float, cores: int,
        holds: list[tuple[dict, float]], ahead: dict | None,
    ) -> dict:  # fmt: skip
        """Which CPU wait a step admitted by fit is (665 R9), needing `need` cores of the usable
        `cores` at `load`: `cpu-behind` when cores are `owed` to a step ahead (`ahead`, the first) and
        without them it would fit; `cpu-stalled` when PSI says so; `cpu-booked` when the `reserved`
        cores are at least the load, naming the hold (of `holds`, each with the cores it declares)
        that declares the most and counting the others; else `cpu-busy`. Pure."""
        booked = reserved or 0.0
        if owed > 0 and ahead is not None and max(load, booked) + need <= cores:
            return {"kind": "cpu-behind", "ahead": ahead}
        if stalled:
            return {"kind": "cpu-stalled", "load": load, "cores": cores}
        if booked >= load:
            ranked = sorted(holds, key=lambda pair: (-pair[1], pair[0]["change"]))
            most = (
                {"holder": {"change": ranked[0][0]["change"], "step": ranked[0][0].get("label"),
                            "cores": ranked[0][1]}}
                if ranked else {}
            )  # fmt: skip
            return {"kind": "cpu-booked", "need": need, "reserved": booked, "cores": cores,
                    "load": load, "owed": owed, "others": max(0, len(ranked) - 1), **most}  # fmt: skip
        return {"kind": "cpu-busy", "need": need, "load": load, "cores": cores}
    ''')
    open(p,'w',newline='\n').write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 33

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/machine_pool.py'
    s=open(p).read()
    old='    return sum(cores for _, cores in _cores_waited(where, ahead))'
    assert s.count(old)==1
    s=s.replace(old,'    return sum((cores for _, cores in _cores_waited(where, ahead)), 0.0)')
    open(p,'w',newline='\n').write(s)
    p='scripts/run_records.py'
    s=open(p).read()
    old='''def shown_wait(ticket: dict) -> dict | None:'''
    new='''def wait_moved(written: dict | None, wait: dict | None) -> bool:
        """Whether a waiting step rewrites its ticket's `wait` (665 R10): a slots wait only when its
        kind or a change or step it names moves, so a wait that stays the same writes once; a memory
        or CPU wait at each of its polls. Never for no wait. Pure."""
        if wait is None:
            return False
        if written is None or WAIT_KINDS.get(wait["kind"], ("",))[0] not in ("slots", "any"):
            return True
        return _names_of(written) != _names_of(wait)


    def _names_of(wait: dict) -> tuple:
        """A wait's kind and the change and step of each it names."""
        named = [wait.get("holder"), wait.get("ahead"), *(wait.get("holders") or [])]
        return wait["kind"], [(w["change"], w.get("step")) for w in named if isinstance(w, dict)]


    def shown_wait(ticket: dict) -> dict | None:'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''    admitted = data.get("admitted")
        return {
            **{k: data[k] for k in ("change", "kind", "step", "weight", "slots", "since")},
            "admitted": admitted if admitted in ADMISSIONS else "weight",
            "cores": cores,
        }'''
    new='''    admitted, label = data.get("admitted"), data.get("label")
        return {
            **{k: data[k] for k in ("change", "kind", "step", "weight", "slots", "since")},
            "admitted": admitted if admitted in ADMISSIONS else "weight",
            "cores": cores,
            # 665 R11: the step's key, as its ticket named it; None for an older writer's.
            "label": label if isinstance(label, str) and label in STEP_LABELS else None,
        }'''
    assert s.count(old)==1
    s=s.replace(old,new)
    s=s.replace('''    of 0 or more as written, else None, which an older writer's hold is."""
        try:''','''    of 0 or more as written, else None, which an older writer's hold is. And `label`, its step's
        key in `STEP_LABELS`, else None (665 R11)."""
        try:''',1)
    open(p,'w',newline='\n').write(s)
    EOF
    grep -n "and \`label\`" scripts/run_records.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 34

Command:
    grep -n "key in .STEP_LABELS., else None (665 R11)" scripts/run_records.py; grep -n 'which an older writer' scripts/run_records.py
Exit: 0
Output:
    4205:    or more as written, else None, which an older writer's hold is."""

### Call 35

Command:
    sed -n 4198,4207p scripts/run_records.py
Exit: 0
Output:
    def read_hold(text: str) -> dict | None:
        """A hold's fields from its JSON, or None for one that won't read: `change` and `step`
        strings, `kind` one of `TICKET_KINDS`, `weight` a whole number of 1 or more, `slots` a list
        of whole numbers and `since` a number of seconds. And how it was admitted (366 R12):
        `admitted`, one of `ADMISSIONS` as written, else `weight`, and `cores`, a finite number of 0
        or more as written, else None, which an older writer's hold is."""
        try:
            data = json.loads(text)

### Call 36

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:80]
        s=s.replace(old,new)
    rep('''                    held = {**pool, "kind": "gate", "step": "gate"}
                        reason = _placeholders(''','''                    held = {**pool, "kind": "gate", "step": "gate", "fallback": True}
                        reason = _placeholders(''')
    rep('''            step="check",
                record=folder,
                done=taught,
            ):
                sys.stdout.flush()''','''            step="check",
                record=folder,
                done=taught,
                # 665 R11: here only after the remote couldn't run, so its ticket says so.
                fallback=remote is not None,
            ):
                sys.stdout.flush()''')
    rep('''    root: Path, machine: dict, change: str, kind: str = "agent", level: str = "normal",
        record: Path | None = None, whole: bool = False,
    ) -> Iterator[tuple[int | None, float]]:  # fmt: skip''','''    root: Path, machine: dict, change: str, kind: str = "agent", level: str = "normal",
        record: Path | None = None, whole: bool = False, task: str | None = None,
    ) -> Iterator[tuple[int | None, float]]:  # fmt: skip''')
    rep('''    and its commands, run with no wrapper, can't be refused for room."""
        weight = run_records.step_weight(kind, machine["slots"])''','''    and its commands, run with no wrapper, can't be refused for room. Its ticket names the
        session's `task` when given (665 R11)."""
        weight = run_records.step_weight(kind, machine["slots"])''')
    rep('''        root, machine, change, kind, level, held, step="agent", record=record
        ) as got:''','''        root, machine, change, kind, level, held, step="agent", record=record, task=task
        ) as got:''')
    rep('''                record=folder,
                    whole=starved,
                )''','''                record=folder,
                    whole=starved,
                    task=task,
                )''')
    open(p,'w',newline='\n').write(s)
    EOF
    grep -n 'whole=starved' -B10 plugins/factory/scripts/factory.py | head -14
Exit: 0
Stages: 0 0
Output:
    12338-    hold = ExitStack()
    12339-    try:
    12340-        hold.enter_context(
    12341-            agent_hold(
    12342-                root,
    12343-                cfg["machine"],
    12344-                folder.name,
    12345-                "ui-agent" if shooting else "agent",
    12346-                level,
    12347-                record=folder,
    12348:                whole=starved,

### Call 37

Command:
    python3 - <<'EOF'
    import re
    for p in ['tests/test_machine.py','tests/test_gate_queue.py']:
        s=open(p).read()
        n0=s.count('lambda w, t, c: noted.append(c) or real(w, t, c)')
        s=s.replace('lambda w, t, c: noted.append(c) or real(w, t, c)','lambda w, t, c, *r: noted.append(c) or real(w, t, c, *r)')
        old='''    def note(where, token, cause):
            real(where, token, cause)'''
        n1=s.count(old)
        s=s.replace(old,'''    def note(where, token, cause, wait=None):
            real(where, token, cause, wait)''')
        print(p,n0,n1)
        open(p,'w',newline='\n').write(s)
    EOF
Exit: 0
Output:
    tests/test_machine.py 2 1
    tests/test_gate_queue.py 0 1

### Call 38

Command:
    timeout 900 uv run --group dev pytest -q -x -p no:randomly tests/test_gate_queue.py tests/test_hand_gate.py 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
                    path.write_text(json.dumps({**json.loads(path.read_text()), "cause": cause}))
                causes = {q["change"]: q["cause"] for q in sdlc.gate_queue(root)}
                assert causes == {"010-x": "slots", "011-x": "memory", "012-x": "unknown"}
                lines = _status(root, capsys, monkeypatch)
                at = lines.index("■ Gate queue: 3")
                said = {ln.split()[1]: ln for ln in lines[at + 1 : at + 4]}
                assert "slots full" in said["010-x"] and "memory pressure" in said["011-x"]
    >           assert "cause unknown" in said["012-x"]
    E           AssertionError: assert 'cause unknown' in '    3. 012-x  gate (1)  normal  0 open changes wait on it  waited 0s  deciding'

    <path-to-clone>/.claude/worktrees/665-gate-queue-says-which-wait/tests/test_gate_queue.py:820: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_gate_queue.py::test_status_names_each_waits_cause - Asserti...
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed, 49 passed in 14.08s

### Call 39

Command:
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_gate_queue.py tests/test_hand_gate.py 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    E         Extra items in the right set:
    E         'label'
    E         Use -v to get more diff

    tests/test_hand_gate.py:1634: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_hand_gate.py::test_the_hold_copies_are_the_factorys - Asser...
    1 failed, 290 passed in 52.55s

### Call 40

Command:
    sed -n 1555,1605p tests/test_hand_gate.py; grep -n 'HAND_FOUR\s*=\|^def repo\|def _ticket_count\|def _hold_files' -A6 tests/test_hand_gate.py | head -40
Exit: 0
Stages: 0 0
Output:
    93-    _git(root, "init", "-q", "-b", "main")
    --
    1406:def _ticket_count(repo: Path) -> int:
    1407-    return len(list(_common(repo).glob("sdlc-factory-gate-ticket-*")))
    1408-
    1409-
    1410-def test_the_hand_gate_honours_the_urgent_file(repo) -> None:
    1411-    """309 R14, C2: a change the person marked urgent ranks `urgent` in the queue the hand gate,
    1412-    `status` and the board read, ahead of an older `normal` ticket with more dependents."""
    --
    1542:HAND_FOUR = {"slots": 4, "gate_weight": 3}
    1543-
    1544-
    1545:def _hold_files(repo: Path) -> list[Path]:
    1546-    return sorted(_common(repo).glob("sdlc-factory-gate-hold-*"))
    1547-
    1548-
    1549-def test_the_hand_gates_slots_count_as_used(repo, monkeypatch) -> None:
    1550-    """374 R14: while the hand gate holds its slots, it keeps a hold in the factory's shape, so
    1551-    `machine_use()` counts its weight in `used` and under `gate`, and the factory reads it; it is

### Call 41

Command:
    grep -n '^HAND_ONE' tests/test_hand_gate.py && cat >> tests/test_hand_gate.py <<'EOF'


    # ---------------------------------------------------------------- 665: which wait it is


    def test_a_new_ticket_says_deciding(repo) -> None:
        """665 R3: the hand gate's ticket starts as `deciding`, naming its step, and `status` reads it
        so until its first check; one with neither wait nor cause still reads `cause unknown`."""
        common = _common(repo)
        token, fd = sdlc._take_ticket(common, NAME, 0, 1)
        try:
            path = common / sdlc.run_records.TICKET_NAME.format(token)
            written = json.loads(path.read_text(encoding="utf-8"))
            assert (written["wait"], written["step"]) == ({"kind": "deciding"}, "hand-gate")
            [row] = sdlc.gate_queue(repo)
            assert (row["said"], row["step"]) == ("deciding", "hand gate"), row
            path.write_text(json.dumps({k: v for k, v in written.items() if k != "wait"}))
            assert sdlc.gate_queue(repo)[0]["said"] == "cause unknown"
        finally:
            sdlc._drop_ticket(common, token, fd)


    def test_the_hand_gate_says_which_wait(repo, monkeypatch) -> None:
        """665 R15: behind a factory gate holding the gates' turn the hand gate's ticket says
        `turn-held`, naming that gate's change and step; once the turn is free and memory short,
        `mem-unread`, beside its `memory` cause, never a CPU wait."""
        monkeypatch.setattr(sdlc, "SLOT_GRACE", 0.0)
        monkeypatch.setattr(sdlc, "SLOT_POLL", 0.05)
        monkeypatch.setattr(sdlc, "MEMORY_POLL", 0.05)
        short = {"now": False}
        monkeypatch.setattr(sdlc, "memory_pressure", lambda: short["now"])
        seen: list[tuple] = []
        done: list[object] = []

        def gate() -> None:
            try:
                with sdlc._hand_slot(repo, HAND_ONE, NAME, 20) as got:
                    done.append(got)
            except Exception as e:  # noqa: BLE001 - the thread's failure is the test's
                done.append(e)

        def watch(until) -> None:
            end = time.monotonic() + 20
            while not until():
                assert time.monotonic() < end, f"timed out; saw {seen}"
                for path in _common(repo).glob(sdlc.run_records.TICKET_GLOB):
                    with contextlib.suppress(OSError, ValueError):
                        data = json.loads(path.read_text(encoding="utf-8"))
                        if data.get("change") == NAME:
                            seen.append((data.get("cause"), json.dumps(data.get("wait"))))
                time.sleep(0.02)

        holder = {"change": "009-other", "step": "round-check"}
        turn_held = ("slots", json.dumps({"kind": "turn-held", "holder": holder}))
        unread = ("memory", json.dumps({"kind": "mem-unread"}))
        thread = threading.Thread(target=gate)
        with factory.machine_pool.machine_slots(repo, factory.machine_pool.machine_of(1), "009-other"):
            thread.start()
            watch(lambda: turn_held in seen)
            short["now"] = True
        watch(lambda: unread in seen)
        short["now"] = False
        thread.join(timeout=30)
        assert done and not isinstance(done[0], Exception), done
        causes = {cause: wait for cause, wait in seen if cause}
        assert causes == {"slots": turn_held[1], "memory": unread[1]}, seen
    EOF
    grep -n '^import contextlib\|^from contextlib' tests/test_hand_gate.py
Exit: 0
Output:
    615:HAND_ONE = {"slots": 1, "gate_weight": 1}

### Call 42

Command:
    python3 - <<'EOF'
    p='tests/test_hand_gate.py'
    s=open(p).read()
    s=s.replace('import ast\nimport hashlib\n','import ast\nimport contextlib\nimport hashlib\n',1)
    old='''    causes = {cause: wait for cause, wait in seen if cause}
        assert causes == {"slots": turn_held[1], "memory": unread[1]}, seen'''
    assert s.count(old)==1
    s=s.replace(old,'''    assert {pair for pair in seen if pair[0]} == {turn_held, unread}, seen''')
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 600 uv run --group dev pytest -q -p no:randomly tests/test_hand_gate.py -k "says_deciding or says_which_wait" 2>&1 | grep -E 'Error|assert|passed|failed' | head
Exit: 0
Stages: 1 0 0
Output:
    >           assert (written["wait"], written["step"]) == ({"kind": "deciding"}, "hand-gate")
    E           KeyError: 'wait'
    tests/test_hand_gate.py:1711: KeyError
                    assert time.monotonic() < end, f"timed out; saw {seen}"
                        with contextlib.suppress(OSError, ValueError):
    >           assert time.monotonic() < end, f"timed out; saw {seen}"
    E           AssertionError: timed out; saw [('slots', 'null'), ('slots', 'null'), ('slots', 'null'), ('slots', 'null'), ('slots', 'null'), ('slots', 'null'), ('slots', 'null'), ('slots', 'null'), ('slots', 'null'), ('slots', 'null'), ('slot
    E           assert 214514.709120583 < 214514.69842475
    tests/test_hand_gate.py:1742: AssertionError
    FAILED tests/test_hand_gate.py::test_a_new_ticket_says_deciding - KeyError: '...

### Call 43

Command:
    python3 - <<'EOF'
    p='tests/test_hand_gate.py'
    s=open(p).read()
    old='''            assert time.monotonic() < end, f"timed out; saw {seen}"
                for path in _common(repo)'''
    assert s.count(old)==1
    s=s.replace(old,'''            assert time.monotonic() < end, f"timed out; saw {sorted(set(seen))}"
                for path in _common(repo)''')
    old='''    assert {pair for pair in seen if pair[0]} == {turn_held, unread}, seen'''
    s=s.replace(old,'''    assert {pair for pair in seen if pair[0]} == {turn_held, unread}, sorted(set(seen))''')
    open(p,'w',newline='\n').write(s)

    p='scripts/sdlc.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:80]
        s=s.replace(old,new)
    rep('''def _take_ticket(common: Path, change: str, dependents: int, weight: int) -> tuple[str, int]:
        """`machine_pool.py`'s `_take_ticket()` at `normal`, a gate's of `weight`: the lock taken first,
        then the content written by temp file and `os.replace()`. Returns the token and the lock's
        descriptor."""''','''def _take_ticket(common: Path, change: str, dependents: int, weight: int) -> tuple[str, int]:
        """`machine_pool.py`'s `_take_ticket()` at `normal`, a gate's of `weight`: the lock taken first,
        then the content written by temp file and `os.replace()`, `deciding` until its first check
        and naming its step, the hand gate (665 R3, R11). Returns the token and the lock's
        descriptor."""''')
    rep('''                  "pid": os.getpid(), "since": time.time(), "kind": "gate",
                      "weight": weight}  # fmt: skip
            _replace_json(common, common / records.TICKET_NAME.format(token), ticket)''','''                  "pid": os.getpid(), "since": time.time(), "kind": "gate",
                      "weight": weight, "wait": {"kind": "deciding"},
                      "step": records.step_label("gate", "hand-gate", "normal")}  # fmt: skip
            _replace_json(common, common / records.TICKET_NAME.format(token), ticket)''')
    rep('''def _note_cause(common: Path, token: <redacted>, cause: str) -> None:
        """`machine_pool.py`'s `_note_cause()`: rewrite ticket `token` with why it waits (`slots` or
        `memory`, 374 R15), every other field as written; an `OSError` or a ticket that won't read
        is dropped, so noting never stops the gate. Pinned by `tests/test_hand_gate.py`."""
        path = common / run_records.TICKET_NAME.format(token)
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                _replace_json(common, path, {**data, "cause": cause})
        except (OSError, ValueError):
            pass''','''def _note_cause(common: Path, token: <redacted>, cause: str, wait: dict | None = None) -> None:
        """`machine_pool.py`'s `_note_cause()`: rewrite ticket `token` with why it waits (`slots` or
        `memory`, 374 R15), and which wait it is with `wait`, in the one rewrite (665 R10), every
        other field as written; an `OSError` or a ticket that won't read is dropped, so noting never
        stops the gate. Pinned by `tests/test_hand_gate.py`."""
        _rewrite_ticket(common, token, {"cause": cause, **({"wait": wait} if wait is not None else {})})


    def _rewrite_ticket(common: Path, token: <redacted>, fields: dict) -> None:
        """Rewrite ticket `token` with `fields` over it, everything else as written: `machine_pool.py`'s
        `_note_ticket()`, which an `OSError` or a ticket that won't read leaves as it was."""
        path = common / run_records.TICKET_NAME.format(token)
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                _replace_json(common, path, {**data, **fields})
        except (OSError, ValueError):
            pass''')
    rep('''    every other way out, and a dead ticket ahead removed. Slots found free while the machine''','''    every other way out, and a dead ticket ahead removed. Its ticket says which wait it is (665
        R15): each slots wait `run_records.slot_wait()` names, and `mem-unread` for memory, since it
        reads no process list; it has no CPU wait, admitting by its fixed weight alone. Slots found
        free while the machine''')
    rep('''    start, fds, taken, token, ticket_fd = time.monotonic(), [], None, None, None
        cause = None

        def note(now: str) -> None:
            nonlocal cause
            if now != cause:
                cause = now
                _note_cause(where, token, now)
    ''','''    start, fds, taken, token, ticket_fd = time.monotonic(), [], None, None, None
        cause, written, holds, holds_at = None, None, [], None

        def note(now: str, wait: dict | None) -> None:
            nonlocal cause, written
            if now != cause:
                cause, written = now, wait
                _note_cause(where, token, now, wait)
            elif run_records.wait_moved(written, wait):
                written = wait
                _rewrite_ticket(where, token, {"wait": wait})

        def slots_wait(queue: list[dict], free: list[int]) -> dict | None:
            nonlocal holds, holds_at
            found = run_records.slot_wait(queue, token, set(free), slots)
            if found is None or found["kind"] not in ("pool-full", "turn-held"):
                return found
            if holds_at is None or time.monotonic() - holds_at >= MEMORY_POLL:
                holds, holds_at = _live_holds(where), time.monotonic()
            return run_records.slot_wait(queue, token, set(free), slots, False, holds)
    ''')
    rep('''            # Behind the head, a free slot it could take means memory is read too (317, 355 R10),
                # as `machine_slots()`.
                mine = run_records.slot_pick("gate", need, set(free), slots)
                if (taken is not None or mine) and _short_of_memory():
                    for k in taken or []:
                        _slot_unlock(fds[k])
                    taken = None
                    if time.monotonic() - start >= wait:
                        raise MemoryTimeout
                    note("memory")''','''            # Which slots wait it is, before memory is read: one owed its slots by a step ahead
                # waits its turn whatever memory says (665 R6).
                in_slots = slots_wait(queue, free) if taken is None else None
                in_line = in_slots if in_slots and in_slots["kind"] in ("behind", "turn-kept") else None
                # Behind the head, a free slot it could take means memory is read too (317, 355 R10),
                # as `machine_slots()`.
                mine = run_records.slot_pick("gate", need, set(free), slots)
                if (taken is not None or mine) and _short_of_memory():
                    for k in taken or []:
                        _slot_unlock(fds[k])
                    taken = None
                    if time.monotonic() - start >= wait:
                        raise MemoryTimeout
                    note("memory", in_line or {"kind": "mem-unread"})''')
    rep('''                if time.monotonic() - start >= wait:
                        raise SlotTimeout
                    note("slots")''','''                if time.monotonic() - start >= wait:
                        raise SlotTimeout
                    note("slots", in_slots)''')
    rep('''            "change": change, "kind": "gate", "step": "gate", "weight": need, "slots": taken,
                "since": time.time(), "admitted": "weight", "cores": machine_share(need, slots),
            })  # fmt: skip''','''            "change": change, "kind": "gate", "step": "gate", "weight": need, "slots": taken,
                "since": time.time(), "admitted": "weight", "cores": machine_share(need, slots),
                "label": run_records.step_label("gate", "hand-gate", "normal"),
            })  # fmt: skip''')
    open(p,'w',newline='\n').write(s)
    EOF
    grep -n '_live_holds\|_rewrite_ticket' scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
    5498:    _rewrite_ticket(common, token, {"cause": cause, **({"wait": wait} if wait is not None else {})})
    5501:def _rewrite_ticket(common: Path, token: <redacted>, fields: dict) -> None:
    5587:            _rewrite_ticket(where, token, {"wait": wait})
    5595:            holds, holds_at = _live_holds(where), time.monotonic()

### Call 44

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:80]
        s=s.replace(old,new)
    rep('''    where = git_common_dir(home)
        if not where:
            return out
        head, tail = records.HOLD_NAME.split("{}")
        for path in sorted(where.glob(records.HOLD_GLOB)):
            token = <redacted> : -len(tail)]
            if not _ticket_alive(where / records.HOLD_LOCK.format(token)):
                continue
            try:
                hold = records.read_hold(path.read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError):
                hold = None
            if hold is not None:
                out["used"] += hold["weight"]''','''    where = git_common_dir(home)
        if not where:
            return out
        for hold in _live_holds(where):
            if hold is not None:
                out["used"] += hold["weight"]''')
    rep('''def _hand_dependents(home: Path, change: str) -> int:''','''def _live_holds(common: Path) -> list[dict]:
        """`machine_pool.py`'s `_live_holds()`: every live hold in the git common dir, read through
        `run_records.read_hold()`, each lock opened read-only and never created; a dead one, or one
        that won't read, is left out and left in place."""
        records = run_records
        head, tail = records.HOLD_NAME.split("{}")
        found = []
        for path in sorted(common.glob(records.HOLD_GLOB)):
            token = <redacted> : -len(tail)]
            if not _ticket_alive(common / records.HOLD_LOCK.format(token)):
                continue
            try:
                hold = records.read_hold(path.read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError):
                hold = None
            if hold is not None:
                found.append(hold)
        return found


    def _hand_dependents(home: Path, change: str) -> int:''')
    open(p,'w',newline='\n').write(s)
    EOF
    sed -n '/^def machine_use/,/^    with suppress(OSError, UnicodeDecodeError):/p' scripts/sdlc.py | tail -14
Exit: 0
Stages: 0 0
Output:
               "small": {"used": 0, "size": len(wide)} if machine["wide"] else None}  # fmt: skip
        where = git_common_dir(home)
        if not where:
            return out
        for hold in _live_holds(where):
            if hold is not None:
                out["used"] += hold["weight"]
                out["by_kind"][hold["kind"]] = out["by_kind"].get(hold["kind"], 0) + hold["weight"]
                out["by_admission"][hold["admitted"]] += hold["weight"]
                if hold["kind"] == "agent":
                    out["agents"]["used"] += sum(k in room for k in hold["slots"])
                    if out["small"] is not None:
                        out["small"]["used"] += sum(k in wide for k in hold["slots"])
        with suppress(OSError, UnicodeDecodeError):

### Call 45

Command:
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_hand_gate.py tests/test_gate_queue.py 2>&1 | tail -6
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 24%]
    ........................................................................ [ 49%]
    ........................................................................ [ 73%]
    ........................................................................ [ 98%]
    .....                                                                    [100%]
    293 passed in 53.46s

### Call 46

Command:
    grep -n 'exit 75\|REMOTE_FALLBACK_EXIT' tests/*.py | head -20; sed -n 4950,4960p tests/test_machine.py
Exit: 0
Output:
    tests/test_factory_gate.py:826:    busy = 'printf "SDLC-BUSY-RESOURCE: staging db\\n"; exit 75'
    tests/test_factory_gate.py:841:    _land_remote_config(root, f"{_marker(remote)}; exit 75")
    tests/test_factory_gate.py:999:    _bisect_remote_config(root, "echo remote-said; exit 75", check)
    tests/test_factory_gate.py:1004:    why = "[commands] bisect_remote couldn't run (exit 75), so [commands] bisect_check ran here: "
    tests/test_factory_gate.py:2589:    _remote_config(root, "echo fast-said", "echo remote-said; exit 75", check=command)
    tests/test_factory_gate.py:2610:    _remote_config(root, "true", "exit 75", check=_seen_holds(root, seen))
    tests/test_factory_gate.py:2627:    remote = {"red": "echo remote-said; exit 3", "edits": "echo more >> README.md; exit 75"}[case]
    tests/test_factory_gate.py:3064:    remote += {"75": "; exit 75", "timeout": "; sleep 3"}.get(how, "; sleep 0.1")
    tests/test_factory_gate.py:3162:    remote = f"echo remote >> {shlex.quote(str(order))}; exit 75"
    GB = 2**30


    def _reading(**over) -> dict:
        """A reading under pressure on a 16 GB machine, 8 GB outside, 1 GB the factory's own."""
        out = {"pressure": True, "mem_wanted": 18 * GB, "mem_has": 16 * GB, "mem_own": GB,
               "mem_outside": {"name": "examplecached", "bytes": 8 * GB}}  # fmt: skip
        return {**out, **over}


    @pytest.mark.portable

### Call 47

Command:
    sed -n 2575,2625p tests/test_factory_gate.py; grep -n 'def _remote_config\|def _seen_holds\|def _gate\b\|def _check\b\|^def _run_gate\|^def _gate_out' -A12 tests/test_factory_gate.py | head -60
Exit: 0
Stages: 0 0
Output:
    422-    """The base branch's `check`, `round_check` and `round_remote`, in a pool of 6 slots: a gate
    423-    weighs 4 of them and is told 12 of 18 cores, an agent 1 and 3 (with `_cores(18)`)."""
    424-    extra = f"round_check = {json.dumps(fast)}\nround_remote = {json.dumps(remote)}\n"
    425-    _gate_config(root, check, extra=extra)
    426-    _on_main(root, "[machine]\nslots = 6\n")
    427-
    428-
    429:def _seen_holds(root: Path, out: Path) -> str:
    430-    """A shell command writing every live hold's JSON, one a line, and `SDLC_CPUS` to `out`."""
    431-    holds = shlex.quote(str(factory._slot_dir(root))) + "/" + factory.run_records.HOLD_GLOB
    432-    return (
    433-        f'for f in {holds}; do cat "$f"; echo; done > {shlex.quote(str(out))}.holds; '
    434-        f'printf %s "$SDLC_CPUS" > {shlex.quote(str(out))}.cpus'
    435-    )
    436-
    437-
    438-def _read_holds(out: Path) -> tuple[list[dict], str]:
    439-    text = Path(f"{out}.holds").read_text(encoding="utf-8")
    440-    holds = [json.loads(line) for line in text.splitlines() if line.strip()]
    441-    return holds, Path(f"{out}.cpus").read_text(encoding="utf-8")

### Call 48

Command:
    sed -n 488,522p tests/test_factory_gate.py; grep -n '^def _cores\|^def _gate_out\|^def _round_gate' -A8 tests/test_factory_gate.py | head -30
Exit: 0
Stages: 0 0
Output:
        assert [(h["kind"], h["step"], h["weight"]) for h in holds] == [("gate", "gate", 4)], holds
        assert cpus == "12", "a gate's share, never an agent's"
        assert _read_holds(remote)[1] == "3"
        same = Path(f"{told}.remote").read_text(encoding="utf-8")
        assert "new.txt" in same.split("|")[0].split("\n"), same
        assert Path(f"{told}.local").read_text(encoding="utf-8") == same


    def test_a_remote_fallback_is_one_attempt(tmp_path, capsys, monkeypatch) -> None:
        """567 R5: a fallback is one attempt of a round attempt's lines alone: `Command:` and `Exit:`
        `round_check`'s, `Seconds:` the two runs' and `Waited:` the two waits' sums, its tail the
    2716:def _cores(monkeypatch, count: int | None) -> None:
    2717-    """Stand in `count` usable cores, whichever way the running Python would count them."""
    2718-    monkeypatch.setattr(os, "process_cpu_count", lambda: count, raising=False)
    2719-    monkeypatch.delattr(os, "sched_getaffinity", raising=False)
    2720-    monkeypatch.setattr(os, "cpu_count", lambda: count)
    2721-
    2722-
    2723-@pytest.mark.portable
    2724-@pytest.mark.parametrize(

### Call 49

Command:
    grep -n '^def _repo\|^def _common\|^def _holds' -A6 tests/test_machine.py | head -30; grep -n 'NO_MEMORY_READING\|NO_CPU_READING' tests/conftest.py | head
Exit: 0
Stages: 0 0
Output:
    784-    )  # fmt: skip
    785-    return Path(out.stdout.strip())
    786-
    --
    1377:def _holds(root: Path) -> list[dict]:
    1378-    return [json.loads(p.read_text(encoding="utf-8"))
    1379-            for p in sorted(_common(root).glob(factory.run_records.HOLD_GLOB))]  # fmt: skip
    1380-
    1381-
    1382-def test_a_step_holding_slots_says_so_and_clears_it(tmp_path) -> None:
    1383-    """359 R4: while a step holds its slots it keeps a hold in the git common dir (its change,
    307:    """The suite's memory switch, `SDLC_NO_MEMORY_READING=1`, set once a session on a
    314:        patched.setenv("SDLC_NO_MEMORY_READING", "1")
    413:    gives no reading, and `SDLC_NO_MEMORY_READING=1` (the scripts' `NO_MEMORY_READING`) turns it off
    417:        monkeypatch.delenv("SDLC_NO_MEMORY_READING", raising=False)
    419:    monkeypatch.setenv("SDLC_NO_MEMORY_READING", "1")
    429:    """A step in a test never reads this machine's CPU (366 R15): `SDLC_NO_CPU_READING=1` (the
    430:    factory's `NO_CPU_READING`) makes `cpu_reading()` give none, in this process and every child,
    434:        monkeypatch.delenv("SDLC_NO_CPU_READING", raising=False)
    436:    monkeypatch.setenv("SDLC_NO_CPU_READING", "1")

### Call 50

Command:
    cat >> tests/test_machine.py <<'EOF'


    # ---------------------------------------------------------------- 665: which wait it is


    def _written(monkeypatch) -> list[tuple]:
        """Each rewrite of a ticket's cause or wait, as `(cause, wait)` read back from the ticket."""
        out: list[tuple] = []
        cause, note = factory.machine_pool._note_cause, factory.machine_pool._note_ticket

        def read(where, token) -> dict:
            return json.loads((where / factory.run_records.TICKET_NAME.format(token)).read_text())

        def noted(where, token, c, wait=None):
            cause(where, token, c, wait)
            out.append((read(where, token)["cause"], read(where, token).get("wait")))

        def ticket(where, token, **fields):
            note(where, token, **fields)
            if "wait" in fields:
                out.append((read(where, token)["cause"], read(where, token).get("wait")))

        monkeypatch.setattr(factory.machine_pool, "_note_cause", noted)
        monkeypatch.setattr(factory.machine_pool, "_note_ticket", ticket)
        return out


    def _locked(stack: ExitStack, root: Path, ks) -> None:
        """Hold slots `ks` as a step outside the queue would, for the `stack`'s life."""
        where = _common(root)
        for k in ks:
            fd = os.open(where / factory.SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT)
            stack.callback(os.close, fd)
            assert factory._try_lock(fd)


    @pytest.mark.parametrize("case", ["memory", "cores"])
    def test_a_step_behind_in_line_says_so_under_pressure(tmp_path, monkeypatch, case) -> None:
        """665 R6: a step whose slots are owed to the step ahead records `behind`, whatever memory and
        CPU say: under memory pressure, behind a landing's gate of 7 it would fit beside; and a fit
        gate behind one waiting for cores. Its cause is today's, `memory` and `cpu`."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
        where = _common(root)
        written = _written(monkeypatch)
        with ExitStack() as stack:
            if case == "memory":
                monkeypatch.setattr(factory.machine_pool, "_short_of_memory", lambda: True)
                head = factory.machine_pool._take_ticket(where, "002-head", "land", 0, "gate", 7)
                raised, want = factory.MemoryWaitExpired, "memory"
            else:
                _seed(root, "gate", "normal", 2.0)
                _readings(monkeypatch, 0.0)
                _locked(stack, root, range(3, 10))
                head = factory.machine_pool._take_ticket(
                    where, "002-head", "normal", 0, "gate", 2, False
                )
                factory.machine_pool._note_ticket(where, head[0], cores=4.0)
                factory.machine_pool._note_cause(where, head[0], "cpu")
                written.clear()
                raised, want = factory.SlotWaitExpired, "cpu"
            stack.callback(factory.machine_pool._drop_ticket, where, *head)
            with pytest.raises(raised), factory.machine_pool.machine_slots(root, machine, "008-x"):
                raise AssertionError("it took the head's slots")
        assert written and {cause for cause, _ in written} == {want}, written
        kinds = {wait["kind"] for _, wait in written}
        assert kinds <= {"behind", "turn-kept"}, written
        assert all(wait["ahead"]["change"] == "002-head" for _, wait in written), written


    @pytest.mark.portable
    @pytest.mark.parametrize(
        ("over", "want"),
        [
            ({}, {"kind": "mem-outside", "name": "examplecached", "bytes": 8 * GB, "own": GB}),
            ({"mem_critical": True},
             {"kind": "mem-outside", "name": "examplecached", "bytes": 8 * GB, "own": GB,
              "critical": True}),
            ({"mem_outside": {"name": "/usr/sbin/a\x1b[31m\x85" + "b" * 90, "bytes": 8 * GB}},
             {"kind": "mem-outside", "name": ("/usr/sbin/a[31m" + "b" * 90)[:64], "bytes": 8 * GB,
              "own": GB}),
            ({"mem_own": 6 * GB}, {"kind": "mem-own", "own": 6 * GB, "has": 16 * GB}),
            ({"mem_own": 6 * GB, "mem_critical": True},
             {"kind": "mem-own", "own": 6 * GB, "has": 16 * GB, "critical": True}),
            ({"mem_outside": None}, {"kind": "mem-unread"}),
            ({"mem_own": None, "mem_critical": True}, {"kind": "mem-unread", "critical": True}),
            ({"mem_wanted": None}, {"kind": "mem-unread"}),
            ({"mem_outside": {"name": "\x1b", "bytes": 8 * GB}}, {"kind": "mem-unread"}),
        ],
    )  # fmt: skip
    def test_each_memory_wait_names_whose(over, want) -> None:
        """665 R8: a memory wait's kind is `outside_pressure()`'s rule over the reading kept: from
        outside, naming the process (cleaned and cut) and the factory's share; the factory's own
        while every figure reads; else unread; each `critical` as the reading says."""
        got = factory.machine_pool.memory_wait(_reading(**over))
        assert got == want, got
        assert factory.machine_pool.memory_wait(None) == {"kind": "mem-unread"}


    def _cpu_hold(change: str, cores: float, label: str = "remote-check") -> dict:
        return {**_held_by(change, cores), "label": label}


    @pytest.mark.portable
    @pytest.mark.parametrize(
        ("args", "want"),
        [
            # The 2026-12-28 wait: load 3.0 of 18, one hold declaring 10.2 it never used.
            ((10.2, 3.0, False, 10.2, 0.0, 18, [(_cpu_hold("660-x", 10.2), 10.2)], None),
             {"kind": "cpu-booked", "need": 10.2, "reserved": 10.2, "cores": 18, "load": 3.0,
              "owed": 0.0, "others": 0,
              "holder": {"change": "660-x", "step": "remote-check", "cores": 10.2}}),
            ((10.2, 3.0, False, 14.0, 0.9, 18,
              [(_cpu_hold("657-y", 1.0, "round-check"), 1.0), (_cpu_hold("660-x", 10.2), 10.2),
               (_cpu_hold("659-z", 2.8, "session"), 2.8)], None),
             {"kind": "cpu-booked", "need": 10.2, "reserved": 14.0, "cores": 18, "load": 3.0,
              "owed": 0.9, "others": 2,
              "holder": {"change": "660-x", "step": "remote-check", "cores": 10.2}}),
            ((10.2, 15.4, False, 4.0, 0.0, 18, [(_cpu_hold("660-x", 4.0), 4.0)], None),
             {"kind": "cpu-busy", "need": 10.2, "load": 15.4, "cores": 18}),
            ((2.0, 17.9, True, 4.0, 0.0, 18, [(_cpu_hold("660-x", 4.0), 4.0)], None),
             {"kind": "cpu-stalled", "load": 17.9, "cores": 18}),
            ((2.0, 3.0, True, 4.0, 4.0, 10, [],
              {"change": "661-a", "step": "round-check", "cores": 4.0}),
             {"kind": "cpu-behind", "ahead": {"change": "661-a", "step": "round-check",
                                              "cores": 4.0}}),
            ((2.0, 9.0, False, 4.0, 4.0, 10, [],
              {"change": "661-a", "step": "round-check", "cores": 4.0}),
             {"kind": "cpu-busy", "need": 2.0, "load": 9.0, "cores": 10}),
        ],
    )  # fmt: skip
    def test_each_cpu_wait_names_itself(args, want) -> None:
        """665 R9: a CPU wait is the first of `cpu-behind`, `cpu-stalled`, `cpu-booked` and
        `cpu-busy` that holds, with its facts."""
        got = factory.machine_pool.cpu_wait(*args)
        assert got == want, got
        assert factory.run_records.read_wait(got) == got


    def test_the_cores_booked_wait_of_2026_12_28_is_written(tmp_path, monkeypatch) -> None:
        """665 R9: a round check measured at 10.2 cores on an idle machine of 18 (load 3.0), behind a
        remote check's hold declaring 10.2, writes `cpu-booked` naming that hold, and `status` says
        `cores booked`, never load."""
        root = _repo(tmp_path)
        monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 18)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        monkeypatch.setattr(factory, "CPU_POLL", 0.05)
        _seed(root, "gate", "normal", 10.2)
        _readings(monkeypatch, 3.0)
        written = _written(monkeypatch)
        with (
            _declared(root, {"1-a": _cpu_hold("660-x", 10.2)}),
            pytest.raises(factory.SlotWaitExpired),
            factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(18), "661-y"),
        ):
            raise AssertionError("it started past the cores")
        [(cause, wait), *_] = written
        assert cause == "cpu" and wait["kind"] == "cpu-booked", written
        assert factory.run_records.wait_words(wait) == (
            "cores booked: needs 10.2, 660's remote check holds 10.2 of 18 (load 3.0)"
        )


    def test_a_wait_is_written_when_it_changes(tmp_path, monkeypatch) -> None:
        """665 R10: a slots wait that stays the same over many polls writes the ticket once; once the
        hold it names changes, the next poll writes it again, and once the wait turns to memory, the
        next poll writes that, beside its cause."""
        root = _repo(tmp_path)
        monkeypatch.setattr(factory, "SLOT_POLL", 0.01)
        monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
        short = {"now": False}
        monkeypatch.setattr(factory.machine_pool, "_short_of_memory", lambda: short["now"])
        polls = []
        real = factory.machine_pool._take_place
        monkeypatch.setattr(factory.machine_pool, "_take_place",
                            lambda *a: polls.append(1) or real(*a))  # fmt: skip
        written = _written(monkeypatch)
        turn = {"kind": "turn-held"}
        named = {"kind": "turn-held", "holder": {"change": "001-a", "step": "landing-gate"}}
        done: list = []

        def run() -> None:
            try:
                with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME):
                    done.append("ran")
            except Exception as e:  # noqa: BLE001 - the thread's failure is the test's
                done.append(e)

        def until(what) -> None:
            for _ in range(2000):
                if what():
                    return
                threading.Event().wait(0.01)
            raise AssertionError(f"timed out: {written}")

        hold = {"change": "001-a", "kind": "gate", "step": "gate", "weight": 1, "slots": [0],
                "since": 1.0, "label": "landing-gate"}  # fmt: skip
        thread = threading.Thread(target=run)
        with ExitStack() as stack:
            _locked(stack, root, [0])
            thread.start()
            until(lambda: len(polls) > 30)
            assert [w for _, w in written] == [turn], written
            stack.enter_context(contextmanager(_declared)(root, {"1-a": hold}))
            until(lambda: named in [w for _, w in written])
            short["now"] = True
        until(lambda: any(w["kind"] == "mem-unread" for _, w in written))
        short["now"] = False
        thread.join(timeout=30)
        assert done == ["ran"], done
        waits = [w for _, w in written]
        assert waits[:2] == [turn, named] and waits.count(named) == 1, written
        assert {(c, w["kind"]) for c, w in written[2:]} == {("memory", "mem-unread")}, written


    def test_a_fallback_says_so(tmp_path, capsys, capfd, monkeypatch) -> None:
        """665 R11: the local run after a remote's exit 75, a round gate's and `check`'s, puts
        `fallback` on its ticket and its hold; the remote's own says `remote-check`."""
        from test_factory_gate import _cores, _gate, _read_holds, _remote_config, _seen_holds

        root = _change(tmp_path)
        steps: list = []
        real = factory.machine_pool._take_ticket
        monkeypatch.setattr(factory.machine_pool, "_take_ticket",
                            lambda *a, **k: steps.append(a[8]) or real(*a, **k))  # fmt: skip
        local, remote = tmp_path / "local", tmp_path / "remote"
        _remote_config(root, _seen_holds(root, local), f"{_seen_holds(root, remote)}; exit 75",
                       check=_seen_holds(root, local))  # fmt: skip
        _cores(monkeypatch, 18)
        _build_report(root, 1)
        code, out = _gate(root, capsys)
        assert code == 0, out
        assert steps == ["remote-check", "fallback"], steps
        assert [h["label"] for h in _read_holds(local)[0]] == ["fallback"]
        assert [h["label"] for h in _read_holds(remote)[0]] == ["remote-check"]
        steps.clear()
        assert factory.cmd_check(root, "008") == 0, capfd.readouterr()
        assert steps == ["remote-check", "fallback"], steps
        assert [h["label"] for h in _read_holds(local)[0]] == ["fallback"]
    EOF
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_machine.py -k "behind_in_line or memory_wait_names or cpu_wait_names or 2026_12_28 or written_when or fallback_says" 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            # they are only needed for recreation, which is not possible anymore
            del self.args, self.kwds, self.func
            try:
    >           return next(self.gen)
                       ^^^^^^^^^^^^^^
    E           TypeError: '_GeneratorContextManager' object is not an iterator

    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/contextlib.py:137: TypeError
    ----------------------------- Captured stderr call -----------------------------
    008-reopen-drafts: waiting for a gate slot (1 of 1 in use)
    008-reopen-drafts: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_wait_is_written_when_it_changes - TypeEr...
    ERROR tests/test_machine.py::test_a_fallback_says_so
    1 failed, 19 passed, 619 deselected, 1 error in 2.78s

### Call 51

Command:
    python3 - <<'EOF'
    p='tests/test_machine.py'
    s=open(p).read()
    for old,new in [('stack.enter_context(contextmanager(_declared)(root, {"1-a": hold}))','stack.enter_context(_declared(root, {"1-a": hold}))'),
     ('def test_a_fallback_says_so(tmp_path, capsys, capfd, monkeypatch) -> None:','def test_a_fallback_says_so(tmp_path, capfd, monkeypatch) -> None:'),
     ('    code, out = _gate(root, capsys)\n    assert code == 0, out\n    assert steps == ["remote-check", "fallback"], steps','    code, out = _gate(root, capfd)\n    assert code == 0, out\n    assert steps == ["remote-check", "fallback"], steps')]:
        assert s.count(old)==1, old
        s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_machine.py -k "written_when or fallback_says" 2>&1 | grep -E '^E |passed|failed' | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: []
    E       assert [] == ['remote-check', 'fallback']
    E
    E         Right contains 2 more items, first extra item: 'remote-check'
    E         Use -v to get more diff
    008-reopen-drafts: this code already passed round 1's gate; nothing ran
    1 failed, 1 passed, 638 deselected in 1.85s

### Call 52

Command:
    python3 - <<'EOF'
    p='tests/test_machine.py'
    s=open(p).read()
    old='''    steps.clear()
        assert factory.cmd_check(root, "008") == 0, capfd.readouterr()'''
    assert s.count(old)==1
    s=s.replace(old,'''    steps.clear()
        (root / "new.txt").write_text("new\\n", encoding="utf-8")  # code the gate never passed
        assert factory.cmd_check(root, "008") == 0, capfd.readouterr()''')
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_machine.py -k "fallback_says" 2>&1 | grep -E '^E |passed|failed' | head -20
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 639 deselected in 1.12s

### Call 53

Command:
    cat >> tests/test_gate_queue.py <<'EOF'


    def test_a_new_ticket_says_deciding(tmp_path, monkeypatch) -> None:
        """665 R3: a step's ticket says `deciding` from its first write until its first check, in
        `status`'s words too; a ticket with neither wait nor cause still says `cause unknown`."""
        root = _change(tmp_path)
        where = _common(root)
        token, fd = factory.machine_pool._take_ticket(where, "010-x", "normal", 0, "gate", 1)
        try:
            path = where / factory.run_records.TICKET_NAME.format(token)
            assert json.loads(path.read_text())["wait"] == {"kind": "deciding"}
            assert [q["said"] for q in sdlc.gate_queue(root)] == ["deciding"]
            path.write_text(json.dumps({k: v for k, v in json.loads(path.read_text()).items()
                                        if k != "wait"}))  # fmt: skip
            assert [q["said"] for q in sdlc.gate_queue(root)] == ["cause unknown"]
        finally:
            factory.machine_pool._drop_ticket(where, token, fd)
        # A step in its grace window, its slot held, reads `deciding` until the grace ends.
        monkeypatch.setattr(factory, "SLOT_GRACE", 60.0)
        taken = os.open(where / factory.SLOT_NAME.format(0), os.O_RDWR | os.O_CREAT, 0o644)
        done: list = []

        def run() -> None:
            with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME):
                done.append("ran")

        thread = threading.Thread(target=run)
        try:
            assert factory._try_lock(taken)
            thread.start()
            _until(lambda: [q["said"] for q in sdlc.gate_queue(root)] == ["deciding"])
        finally:
            factory._unlock(taken)
            os.close(taken)
            thread.join(timeout=30)
        assert done == ["ran"]


    def test_status_says_which_wait(tmp_path, capsys, monkeypatch) -> None:
        """665 R13: `status` prints each waiting step's line as place and change, kind, weight and
        step, level with why it is urgent, its dependents and wait, then which wait it is."""
        root = _change(tmp_path)
        where = _common(root)
        take = factory.machine_pool._take_ticket
        tickets = [
            take(where, "010-x", "normal", 0, "gate", 7, True, False, "round-check"),
            take(where, "011-x", "normal", 1, "agent", 1, True, False, "session", "review"),
            take(where, "012-x", "normal", 0, "accept", 7, True, False, "accept"),
        ]
        (where / records.URGENT_FILE).write_text(json.dumps({"changes": {"010-x": "x"}}))
        try:
            ahead = {"change": "010-x", "step": "round-check", "cause": "memory"}
            notes = [("slots", {"kind": "turn-held", "holder": {"change": "657-y",
                                                               "step": "landing-gate"}}),
                     ("memory", {"kind": "behind", "ahead": ahead}),
                     ("cpu", {"kind": "cpu-busy", "need": 3.0, "load": 9.5, "cores": 10})]  # fmt: skip
            for (token, _), (cause, wait) in zip(tickets, notes, strict=True):
                factory.machine_pool._note_cause(where, token, cause, wait)
            old = time.time() - records.URGENT_AFTER - 5
            factory.machine_pool._note_ticket(where, tickets[1][0], since=old)
            rows = sdlc.gate_queue(root)
            assert [(q["step"], q["urgent_by"]) for q in rows] == [
                ("review session", "aged"), ("round check", "marked"), ("acceptance checks", None)
            ], rows  # fmt: skip
            lines = _status(root, capsys, monkeypatch)
        finally:
            for token, fd in tickets:
                factory.machine_pool._drop_ticket(where, token, fd)
        at = lines.index("■ Gate queue: 3")
        said = [re.sub(r"waited \d+s", "waited Ns", ln) for ln in lines[at + 1 : at + 4]]
        assert said == [
            "    1. 011-x  agent (1) review session  urgent (aged)  1 open changes wait on it  "
            "waited Ns  behind 010 in line, which waits for memory",
            "    2. 010-x  gate (7) round check  urgent (marked)  0 open changes wait on it  "
            "waited Ns  gates' turn held by 657's landing gate",
            "    3. 012-x  accept (7) acceptance checks  normal  0 open changes wait on it  "
            "waited Ns  CPU busy: needs 3.0, load 9.5 of 10",
        ], said
    EOF
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_gate_queue.py -k "new_ticket_says or status_says_which" 2>&1 | grep -E '^E |passed|failed' | head -20
Exit: 0
Stages: 0 0 0
Output:
    2 passed, 201 deselected in 0.43s

### Call 54

Command:
    sed -n 6695,6740p tests/test_board.py; grep -n '\.why\|class="why"\|\.row .why\|why {' scripts/board.html | head
Exit: 0
Stages: 0 0
Output:
        rows = _nodes(waits[0], "li")
        assert [_text(r) for r in rows] == ["018 waits on 005 paused · asks when they land 2h 5m",
                                            "019 waits on 005, 007 lands after"]  # fmt: skip
        assert rows[0]["attrs"]["title"] == "next: waits on 005", rows[0]["attrs"]
        assert "Waiting on others · 2" in _text(waits[0]) and waits[1] is None, "absent when none"


    @needs_node
    def test_the_focus_panel_shows_a_row_a_line() -> None:
        """494, 531 R12: the person's open instructions are a panel of their own, headed by the name
        `status` gives them, each line one `details` row: its summary the id, the rank when ranked and
        the name, or the words with none; its body the words, what it names and the how-to-check
        words, each only when it has them. None, no panel."""
        lines = [
            {"id": "S1", "rank": 1, "name": "Build the newer milestones", "words": "Okay, as a "
    246:.rows .row .why, .rows .row .wait-kind { color: var(--muted); }
    247:.rows .row .why { min-width: 0; overflow: hidden; text-overflow: ellipsis; }
    897:    : r.state === "stopped" ? h("span", { class: "step stopped", title: r.why || null }, "stopped")
    1087:  return h("div", { class: `yours ${c.column}`, title: y.why, "data-yours": c.change },
    1247:  if (d.why) return d.started ? d.why : `never ran: ${d.why}`;

### Call 55

Command:
    grep -n '^board = \|^board=\|board = _load\|^from\|^import' tests/test_board.py | head -20
Exit: 0
Stages: 0 0
Output:
    8:from __future__ import annotations
    10:import argparse
    11:import importlib.util
    12:import json
    13:import os
    14:import re
    15:import shutil
    16:import subprocess
    17:import sys
    18:import threading
    19:import time
    20:import urllib.error
    21:import urllib.parse
    22:import urllib.request
    23:from datetime import UTC, date, datetime
    24:from html.parser import HTMLParser
    25:from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
    26:from pathlib import Path
    28:import pytest
    42:board = sdlc._load_board()

### Call 56

Command:
    python3 - <<'EOF'
    p='tests/test_board.py'
    s=open(p).read()
    old='''    assert _labels(got[1]) == ["waiting for the machine", "cause unknown"]
        assert _text(got[1]) == "#2 · 1 slot ·30s"
    '''
    new='''    assert _labels(got[1]) == ["waiting for the machine", "cause unknown"]
        assert _text(got[1]) == "#2 · 1 slot ·30s"
        # 665 R14: which wait it is, where the card is given it, in place of the cause's words; the
        # icon still the cause's.
        [said] = _run_cards("[machineWait(input)]", {
            "place": 1, "kind": "gate", "weight": 3, "waited": 125, "cause": "memory",
            "said": "behind 661 in line",
        })  # fmt: skip
        assert said["attrs"]["title"] == "waiting for the machine: place 1 · gate · 2m · behind 661 in line"
        assert _labels(said) == ["waiting for the machine", "memory pressure"]


    @needs_node
    def test_a_queue_row_says_which_wait() -> None:
        """665 R14: a Machine strip row shows which wait it is and its step's words after its kind,
        and its hover why it is urgent and the wait in full; a card's wait carries the row's words.
        A row with none of them reads as before."""
        rows = [{**QUEUED[0], "level": "urgent", "urgent_by": "aged", "step": "round check",
                 "said": "gates' turn held by 657's landing gate"},
                {**QUEUED[0], "change": "004-x", "level": "normal", "urgent_by": None, "step": None,
                 "said": "deciding"}]  # fmt: skip
        strip = _run_cards("gateQueue(input.q, input.m, input.now)",
                           {"q": rows, "m": MACHINE, "now": READ_AT})  # fmt: skip
        got = [n for n in _nodes(strip, "li") if n["attrs"].get("class") == "row"]
        assert [_text(r) for r in got] == [
            "1. 003 gate round check · gates' turn held by 657's landing gate · waited 2m",
            "2. 004 gate · deciding · waited 2m",
        ], [_text(r) for r in got]
        assert got[0]["attrs"]["title"] == (
            "3 slots · urgent (aged) · 1 change waiting on it · 003-draft-export · "
            "gates' turn held by 657's landing gate"
        )
        assert got[1]["attrs"]["title"].startswith("3 slots · normal · "), got[1]["attrs"]
        cards = [{"change": "003-draft-export"}]
        board._mark_machine_waits(cards, [{**rows[0], "kind": "gate", "cause": "slots"}])
        assert cards[0]["machine_wait"]["said"] == "gates' turn held by 657's landing gate"
    '''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "machine_wait_is_one_line or queue_row_says" 2>&1 | grep -E '^E |passed|failed|skipped' | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'waiting for ...mory pressure' == 'waiting for ...d 661 in line'
    E
    E         Skipping 37 identical leading characters in diff, use -v to show
    E         - te · 2m · behind 661 in line
    E         + te · 2m · memory pressure
    E       AssertionError: ['1. 003 gate · memory pressure · waited 2m', '2. 004 gate · memory pressure · waited 2m']
    E       assert ['1. 003 gate... · waited 2m'] == ['1. 003 gate... · waited 2m']
    E
    E         At index 0 diff: '1. 003 gate · memory pressure · waited 2m' != "1. 003 gate round check · gates' turn held by 657's landing gate · waited 2m"
    E         Use -v to get more diff

### Call 57

Command:
    python3 - <<'EOF'
    p='scripts/board.html'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:80]
        s=s.replace(old,new)
    rep('''// A card's wait for the machine (359 R8, 455 R21), from `c.machine_wait` alone, on one line: an
    // hourglass, its place in the gate queue and the slots it waits to take, why, by its icon, and
    // how long; the whole wait in words, as `status` says it, its title. Built by h().
    function machineWait(w) {
      if (!w) return null;
      const cause = w.cause in CAUSE_WORDS ? w.cause : "unknown";
      const said = `waiting for the machine: place ${w.place} · ${w.kind} · ${dur(w.waited)} · ${CAUSE_WORDS[cause]}`;''','''// A card's wait for the machine (359 R8, 455 R21), from `c.machine_wait` alone, on one line: an
    // hourglass, its place in the gate queue and the slots it waits to take, why, by its icon, and
    // how long; the whole wait in words, as `status` says it, its title, which wait it is when given
    // (665 R14). Built by h().
    function machineWait(w) {
      if (!w) return null;
      const cause = w.cause in CAUSE_WORDS ? w.cause : "unknown";
      const said = `waiting for the machine: place ${w.place} · ${w.kind} · ${dur(w.waited)} · ${w.said || CAUSE_WORDS[cause]}`;''')
    rep('''// line each, its place, change number, kind, why and wait, its weight, level, the open changes
    // waiting on it and its folder name in the row's title. Every node by h().
    function gateQueue(q, m, now) {
      const waiting = q || [];
      if (!m && !waiting.length) return null;
      const rows = waiting.map((g, i) => h("li", { class: "row",
        title: `${plural(g.weight, "slot")} · ${g.level} · ${plural(g.dependents, "change")} waiting on it · ${g.change}` },
        h("span", { class: "place" }, `${i + 1}.`), " ", h("span", { class: "num" }, changeNumber(g.change)), " ",
        h("strong", {}, `${g.kind}`), " · ",
        h("span", { class: "why" }, CAUSE_WORDS[g.cause] || CAUSE_WORDS.unknown), " · ",''','''// line each, its place, change number, kind and step, which wait it is and its wait, its weight,
    // level and why it is urgent, the open changes waiting on it, its folder name and the wait in full
    // in the row's title (665 R14). Every node by h().
    function gateQueue(q, m, now) {
      const waiting = q || [];
      if (!m && !waiting.length) return null;
      const rows = waiting.map((g, i) => h("li", { class: "row",
        title: `${plural(g.weight, "slot")} · ${g.level}${g.urgent_by ? ` (${g.urgent_by})` : ""} · ${plural(g.dependents, "change")} waiting on it · ${g.change}${g.said ? ` · ${g.said}` : ""}` },
        h("span", { class: "place" }, `${i + 1}.`), " ", h("span", { class: "num" }, changeNumber(g.change)), " ",
        h("strong", {}, `${g.kind}`), g.step ? h("span", { class: "wait-step" }, ` ${g.step}`) : null, " · ",
        h("span", { class: "why" }, g.said || CAUSE_WORDS[g.cause] || CAUSE_WORDS.unknown), " · ",''')
    open(p,'w',newline='\n').write(s)

    p='scripts/board.py'
    s=open(p).read()
    old='''    """Set `machine_wait` on each card whose folder name is a live ticket's `change` (359 R8):
        its first ticket's place in `queue`'s order, counted from 1, its `kind`, the slots it waits to
        take (`weight`, 455 R21), `waited` seconds and `cause`. A card with no ticket gets none."""
        for place, ticket in enumerate(queue, 1):
            for card in changes:
                if card["change"] == ticket["change"] and "machine_wait" not in card:
                    card["machine_wait"] = {
                        "place": place, "kind": ticket["kind"], "weight": ticket["weight"],
                        "waited": ticket["waited"], "cause": ticket["cause"],
                    }  # fmt: skip'''
    new='''    """Set `machine_wait` on each card whose folder name is a live ticket's `change` (359 R8):
        its first ticket's place in `queue`'s order, counted from 1, its `kind`, the slots it waits to
        take (`weight`, 455 R21), `waited` seconds and `cause`, and which wait it is in `status`'s
        words, `said` (665 R14). A card with no ticket gets none."""
        for place, ticket in enumerate(queue, 1):
            for card in changes:
                if card["change"] == ticket["change"] and "machine_wait" not in card:
                    card["machine_wait"] = {
                        "place": place, "kind": ticket["kind"], "weight": ticket["weight"],
                        "waited": ticket["waited"], "cause": ticket["cause"],
                        "said": ticket.get("said"),
                    }  # fmt: skip'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    grep -n 'node --check\|test_the_page_parses\|wait-step' tests/test_board.py | head -3
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "machine_wait_is_one_line or queue_row_says or card_says_its_step_waits" 2>&1 | grep -E '^E |passed|failed|skipped' | head
Exit: 0
Stages: 0 0 0
Output:
    3 passed, 753 deselected in 0.61s

### Call 58

Command:
    python3 - <<'EOF'
    p='scripts/board.html'
    s=open(p).read()
    old='.rows .row .why, .rows .row .wait-kind { color: var(--muted); }'
    assert s.count(old)==1
    s=s.replace(old,'.rows .row .why, .rows .row .wait-kind, .rows .row .wait-step { color: var(--muted); }')
    open(p,'w',newline='\n').write(s)
    EOF
    git diff --stat
Exit: 0
Output:
     plugins/factory/scripts/factory.py      |  12 +-
     plugins/factory/scripts/machine_pool.py | 180 ++++++++++++---
     scripts/board.html                      |  18 +-
     scripts/board.py                        |   4 +-
     scripts/run_records.py                  | 358 +++++++++++++++++++++++++++--
     scripts/sdlc.py                         | 134 +++++++----
     tests/test_board.py                     |  34 +++
     tests/test_gate_queue.py                | 384 +++++++++++++++++++++++++++++++-
     tests/test_hand_gate.py                 |  66 ++++++
     tests/test_machine.py                   | 248 ++++++++++++++++++++-
     10 files changed, 1331 insertions(+), 107 deletions(-)

### Call 59

Command:
    uv run --group dev ruff check . 2>&1 | tail -20; uv run --group dev ruff format --check . 2>&1 | tail -5; timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_modules.py 2>&1 | grep -E '^E  |passed|failed' | head -20
Exit: 0
Stages: 0 0 0
Output:
    3786 |         if key in value:
         |

    E501 Line too long (104 > 100)
        --> tests/test_board.py:7643:101
         |
    7641 |         "said": "behind 661 in line",
    7642 |     })  # fmt: skip
    7643 |     assert said["attrs"]["title"] == "waiting for the machine: place 1 · gate · 2m · behind 661 in line"
         |                                                                                                     ^^^^
    7644 |     assert _labels(said) == ["waiting for the machine", "memory pressure"]
         |

    Found 3 errors.
    7646 +     )
    7647 |     assert _labels(said) == ["waiting for the machine", "memory pressure"]
         |

    2 files would be reformatted, 523 files already formatted
    211 passed in 46.82s

### Call 60

Command:
    uv run --group dev ruff format --check . 2>&1 | grep -v 'already' ; uv run --group dev ruff format scripts/run_records.py tests/test_board.py plugins/factory/scripts/machine_pool.py tests/test_gate_queue.py tests/test_machine.py tests/test_hand_gate.py scripts/sdlc.py >/dev/null; uv run --group dev ruff check . 2>&1 | grep -E '^\s+--> |^[A-Z]+[0-9]+' 
Exit: 0
Stages: 1 0
Output:
    3786 +         "step": step if isinstance(step, str) and step in STEP_LABELS else None,
    3787 +     }
    3788 |     for key, kind in (("slots", "whole"), ("cores", "number")):
         |

    unformatted: File would be reformatted
        --> tests/test_board.py:7643:12
         |
    7642 |     })  # fmt: skip
         -     assert said["attrs"]["title"] == "waiting for the machine: place 1 · gate · 2m · behind 661 in line"
    7643 +     assert (
    7644 +         said["attrs"]["title"]
    7645 +         == "waiting for the machine: place 1 · gate · 2m · behind 661 in line"
    7646 +     )
    7647 |     assert _labels(said) == ["waiting for the machine", "memory pressure"]
         |

    E501 Line too long (102 > 100)
       --> plugins/factory/scripts/machine_pool.py:160:101
    [This command modified 1 file you've previously read: scripts/run_records.py. Call Read before editing.]

### Call 61

Command:
    sed -n 155,162p plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
            factory._try_lock(fd)
            ticket = {"change": change, "level": level, "dependents": dependents,
                      "pid": os.getpid(), "since": time.time(), "kind": kind,
                      "weight": weight, "turn": turn, "wide": wide,
                      "wait": {"kind": "deciding"},
                      **({"step": step} if step else {}), **({"task": task} if task else {})}  # fmt: skip
            factory._write_atomic(
                where / factory.run_records.TICKET_NAME.format(token), json.dumps(ticket)

### Call 62

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1; git diff --stat -- scripts/sdlc.py tests/test_gate_queue.py tests/test_machine.py | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    525 files already formatted
     3 files changed, 720 insertions(+), 46 deletions(-)

### Call 63

Command:
    grep -n 'The causes' -A30 plugins/factory/MACHINE.md | head -50; grep -n '^#.*[Gg]ate queue' plugins/factory/README.md docs/REFERENCE.md plugins/factory/MACHINE.md
Exit: 0
Output:
    197-**The `waiting for …` messages** a step prints, once each, on stderr:
    198-
    199-- `NNN-slug: waiting for 7 gate slots (9 of 10 in use)`: slots.
    200-- `NNN-slug: waiting for an agent slot (4 of the 4 slots agents may hold in use; 4 of 10 in the
    201-  pool)`: an agent names its own room first, because agents may never hold the whole pool.
    202-- `NNN-slug: waiting for memory (the machine reports memory pressure)`: memory.
    203-- `NNN-slug: waiting for cores (1.0 of 10 reserved, load 9.5; this step needs 2.0)`: cores.
    204-  `reserved` is the cores the other live holds declare plus those owed to steps ahead in line,
    205-  and `load` the load average; the step waits while the larger of the two, plus what it needs,
    206-  is over the usable cores. On Linux, while CPU pressure says the CPU is stalled, it ends `; CPU is stalled)`.
    207-- `NNN-slug: no CPU reading now, so this step waits on its fixed weight: 7 gate slots`: a step
    208-  admitted by measured fit that finds no CPU reading waits on its fixed weight from then on.
    209-- `NNN-slug: place 2 in line for an agent slot (normal; 1 open changes wait on it; waited 40s)`:
    210-  its place, printed again whenever the place or the level changes.
    211-
    212-A gate run by hand (`sdlc.py gate`) prints the slots and memory lines with how long it will wait
    213-added, like `NNN-slug: waiting for 7 gate slots (9 of 10 in use), up to 30 minutes`.
    214-
    215-An agent's single command prints none of these. If its slot doesn't come free within
    216-`COMMAND_WAIT`, it exits 75 with one line naming the machine's slots, like `NNN-slug: the

### Call 64

Command:
    sed -n 150,186p plugins/factory/MACHINE.md; grep -n -i 'gate queue' plugins/factory/README.md docs/REFERENCE.md | head
Exit: 0
Stages: 0 0
Output:
    says the same. The line ends with the last reading's figures,
    each only when read, `, stalled` after the CPU's when Linux says so and `, pressure` or
    `, critical` after memory's while the kernel says so, then the reading's age:

    ```text
    ■ Machine: 1 of 10 slots in use (agent 1); agents 1 of 4; slots by measured fit 1, by fixed weight 0
    ■ Machine: 1 of 10 slots in use (agent 1); agents 1 of 4; slots by measured fit 1, by fixed weight 0 · cpu 1.2× (11.7 on 10 cores) · mem 1.1× (36.0 GB of 32) · 3m ago
    ```

    **The causes** on a ticket (`CAUSE_WORDS`):
    plugins/factory/README.md:739:- **The gate queue.** Freed slots go to the waiting step first in line, never to whichever poller
    plugins/factory/README.md:761:  `sdlc.py status` lists the line under `Gate queue`, each step's kind, weight and cause with it,
    plugins/factory/README.md:762:  and the board shows it in the Gate queue part of its Machine strip, a row a step, and on each
    plugins/factory/README.md:2146:The machine's pool (the budget and the weights, the gate queue and its slots, the holds and the
    plugins/factory/README.md:2232:  `run_records.ledger_line()`, the factory's own); the hand gate's ticket in the gate queue there
    plugins/factory/README.md:2235:- **The gate queue's tickets and the person's urgent marks**, for the hand gate, `status` and the
    docs/REFERENCE.md:727:reads again every 5 seconds. A step behind the head of the gate queue that finds a slot of its own
    docs/REFERENCE.md:1993:no slot, reads no memory and is told every core. With it, the hand gate waits its turn in the factory's gate queue as a
    docs/REFERENCE.md:1997:whole line under `Gate queue`, each step's kind and weight with it, and why it waits (`slots
    docs/REFERENCE.md:1999:any step waits (`plugins/factory/README.md`, *The gate queue*). While any step holds

### Call 65

Command:
    sed -n 735,770p plugins/factory/README.md; sed -n 1990,2002p docs/REFERENCE.md
Exit: 0
Output:
      Once a step holds its slots it keeps a hold beside them (`sdlc-factory-gate-hold-<token>.json`
      and its lock, held as a ticket's is) until it ends, and each memory reading is kept in
      `sdlc-factory-machine-reading.json`, both in the git common dir, with, from a step admitted by
      measured fit, the CPU reading it last took (the 1-minute `load`, the usable `cores` and whether
      CPU PSI said `stalled`; a step admitted by its fixed weight reads and keeps none), and memory
      wanted and has, in bytes, with their parts (`mem_wanted`, `mem_has`, `mem_parts`, and on macOS
      `mem_critical`), which nothing waits on: the Machine part of the board's
    clock as its slot wait: still short of memory at its end, it refuses with `the machine stayed short
    of memory for 30 minutes: nothing was judged, run it again`, exits 1, and leaves the record as it
    was. Its check runs with `SDLC_CPUS`, a gate's share of the machine. Without the factory it takes
    no slot, reads no memory and is told every core. With it, the hand gate waits its turn in the factory's gate queue as a
    `normal` gate, ranked by the open changes waiting on its change and by how long it has waited,
    behind any landing's gate. It prints its place after its waiting line (`NNN-slug: place 2 in line
    for 7 gate slots (normal; 0 open changes wait on it; waited 12s)`), and `/sdlc:status` lists the
    whole line under `Gate queue`, each step's kind and weight with it, and why it waits (`slots
    full`, `memory pressure`, `cores reserved`, or `cause unknown` for a step that doesn't say), while
    any step waits (`plugins/factory/README.md`, *The gate queue*). While any step holds
    slots, `status` also prints `Machine: <used> of <slots> slots in use (…); agents <n> of <n>; slots by
    measured fit <n>, by fixed weight <n>`, the agents' room (the slots agent holds take inside it, and
    its size), with `, small commands <n> of <n>` after it where the base branch names both

### Call 66

Command:
    python3 - <<'EOF'
    p='plugins/factory/MACHINE.md'
    s=open(p).read()
    old=s[s.index('**The causes** on a ticket (`CAUSE_WORDS`):'):s.index('**The `waiting for …` messages**')]
    new='''**The causes** on a ticket (`CAUSE_WORDS`):

    - `slots full`: the slots it needs aren't free, because other steps have booked them or a step
      ahead in line is owed them.
    - `memory pressure`: its slots are free, but the machine reports memory pressure.
    - `cores reserved`: its slots are free, but it was admitted by measured fit and its cores don't
      fit beside the cores the other holds reserve, or beside the load, or cores owed to steps ahead.
      It says *reserved* because the reservation, not load you could find in `top`, is what usually
      holds it.
    - `cause unknown`: a ticket from a writer that didn't say.

    **Which wait it is.** Each cause hides several waits, so a waiting step also writes which one it
    is beside its cause, with the numbers and who holds it up, and `status` and the board show that
    in the cause's place. A ticket from an older writer, or one whose wait doesn't belong to its cause,
    still shows the cause's words.

    - `deciding`: the step's first quarter-second, before its first check.
    - The slots: `gates' turn held by 657's round check`; `behind 661 in line` (with `, which waits
      for memory` or `for cores` when the step ahead does) when the free slots are owed to a step
      ahead; `behind 661's round check, which waits for cores` when they are the turn a fit gate ahead
      keeps; `agents' room full: 5 of 5 held` (`small commands' room` for the wide one); `slots full:
      18 of 18 held by 660's remote check (10), 657's round check (6) and 2 more`; `needs 13 slots, 5
      free`. A step behind in line reads `behind …`, never memory or cores, whatever they say.
    - Memory: `memory pressure: the factory's steps hold 22.1 of 36.0 GB`; `memory pressure from
      outside: fseventsd holds 16.7 GB (factory 6.0 GB)`, which waiting won't clear; `memory pressure
      (whose can't be read)`, as the hand gate always says. Each starts `critical memory pressure`
      where the kernel names that level.
    - Cores: `cores booked: needs 10.2, 660's remote check holds 10.2 of 18 (load 3.0)`, cores another
      hold declares rather than uses; `CPU busy: needs 10.2, load 15.4 of 18`; `CPU stalled: load 17.9
      of 18`; `behind 661, which waits for cores (needs 0.9)`.

    Each row also names its step after its kind: `round check`, `landing gate`, `slow gate`,
    `fallback after a remote` (the local run after a remote's exit 75), `remote check`, `check`,
    `precheck`, `acceptance checks`, an agent's session (`review session`, or `agent session`),
    `screenshots`, `small command`, `suite command`, `remote command`, `command` or `hand gate`. An
    `urgent` row says why: `urgent (marked)` when the person marked its change, `urgent (aged)` when it
    has waited 30 minutes.

    '''
    s=s.replace(old,new)
    old='''them: its place, its change's number, its kind, why it waits and how long it has waited, like
    `1. 003 gate · memory pressure · waited 2m`. Its weight, level, the open changes waiting on it
    and the change's folder name are on the row's hover. With nothing waiting it says so. A waiting
    change's card shows the same on one line, an hourglass, `#1 · 3 slots ·`, the cause's icon and the
    wait, with `waiting for the machine: place … · … · … · <cause>` on its hover.'''
    assert s.count(old)==1
    s=s.replace(old,'''them: its place, its change's number, its kind and step, which wait it is (*Which wait it is*,
    below) and how long it has waited, like `1. 003 gate · memory pressure · waited 2m`. Its weight,
    level (with why it is urgent), the open changes waiting on it, the change's folder name and the
    wait in full are on the row's hover. With nothing waiting it says so. A waiting change's card shows
    the same on one line, an hourglass, `#1 · 3 slots ·`, the cause's icon and the wait, with `waiting
    for the machine: place … · … · … · <which wait>` on its hover.''')
    open(p,'w',newline='\n').write(s)

    p='plugins/factory/README.md'
    s=open(p).read()
    old='''  `sdlc.py status` lists the line under `Gate queue`, each step's kind, weight and cause with it,
      and the board shows it in the Gate queue part of its Machine strip, a row a step, and on each
      waiting change's card.'''
    assert s.count(old)==1
    s=s.replace(old,'''  Beside its cause each poll writes which wait it is, with its numbers and who holds it up:
      `deciding` before its first check; for the slots, the gates' turn held, `behind` a step ahead
      in line (whatever memory and cores say), the room or the pool full, or too few free; for memory,
      the factory's own, from outside, or whose can't be read; for cores, `cores booked` by other
      holds, CPU busy or stalled, or behind a step waiting for cores. A ticket also names its step
      (a round check, a landing gate, the `fallback` after a remote's exit 75, a review's session …),
      and an `urgent` one says whether the person marked it or it aged.
      `sdlc.py status` lists the line under `Gate queue`, each step's kind, weight, step and which
      wait it is with it, and the board shows it in the Gate queue part of its Machine strip, a row a
      step, and on each waiting change's card. A ticket from an older writer shows its cause's words.
      `MACHINE.md`, *Which wait it is*.''')
    open(p,'w',newline='\n').write(s)

    p='docs/REFERENCE.md'
    s=open(p).read()
    old='''whole line under `Gate queue`, each step's kind and weight with it, and why it waits (`slots
    full`, `memory pressure`, `cores reserved`, or `cause unknown` for a step that doesn't say), while
    any step waits (`plugins/factory/README.md`, *The gate queue*).'''
    assert s.count(old)==1
    s=s.replace(old,'''whole line under `Gate queue`, each step's kind, weight and step with it (`round check`, the
    `fallback` after a remote, `hand gate` …), `urgent (marked)` or `urgent (aged)` for an urgent one,
    and which wait it is: `deciding` before its first check, then the kind of wait with who holds it
    up, such as `gates' turn held by 657's round check`, `behind 661 in line`, `memory pressure (whose
    can't be read)` or `cores booked: needs 10.2, 660's remote check holds 10.2 of 18 (load 3.0)`;
    a step from an older writer says only its cause (`slots full`, `memory pressure`, `cores
    reserved`, or `cause unknown`), while any step waits (`plugins/factory/README.md`, *The gate
    queue*; `plugins/factory/MACHINE.md`, *Which wait it is*).''')
    open(p,'w',newline='\n').write(s)
    EOF
    for f in plugins/factory/MACHINE.md docs/REFERENCE.md plugins/factory/README.md; do for t in 'cores booked' behind deciding fallback; do grep -qF "$t" $f || echo "MISSING $t in $f"; done; done
Exit: 0
Output:
    (Bash completed with no output)

### Call 67

Command:
    uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -5; sh -ec "$(awk '/^```sh/{f=1;next}/^```/{f=0}f' .sdlc/work/665-gate-queue-says-which-wait/checks.md)" && echo CHECK-OK
Exit: 0
Output:
    usage: sdlc.py accept [-h] [--shipping] [--base BASE] id

    positional arguments:
      id           the 3-digit id, e.g. 025

    CHECK-OK

### Call 68

Command:
    timeout 1500 uv run --group dev pytest -q -p no:randomly tests/test_machine.py tests/test_factory_gate.py 2>&1 | grep -E '^(FAILED|ERROR)|passed|failed' | head -30
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_machine.py::test_a_ticket_without_a_weight_reads_as_one_gate_slot
    1 failed, 889 passed in 162.18s (0:02:42)

### Call 69

Command:
    sed -n 225,245p tests/test_machine.py
Exit: 0
Output:
    RECORDS = _load("run_records_machine", ROOT / "scripts" / "run_records.py")
    OLD_TICKET = '{"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 12}'


    @pytest.mark.portable
    def test_a_ticket_without_a_weight_reads_as_one_gate_slot() -> None:
        """R13: an older writer's ticket is one gate slot; a new one reads its kind and weight."""
        assert RECORDS.read_ticket(OLD_TICKET) == {
            "change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 12,
            "kind": "gate", "weight": 1, "cause": None, "turn": True, "wide": False,
        }  # fmt: skip
        new = OLD_TICKET[:-1] + ', "kind": "agent", "weight": 2}'
        assert (RECORDS.read_ticket(new)["kind"], RECORDS.read_ticket(new)["weight"]) == ("agent", 2)


    @pytest.mark.portable
    @pytest.mark.parametrize(
        "extra",
        ['"weight": 0', '"weight": -1', '"weight": true', '"weight": 1.5', '"weight": "2"',
         '"kind": "build"', '"kind": 3', '"kind": "ui-agent"'],

### Call 70

Command:
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_machine.py::test_a_ticket_without_a_weight_reads_as_one_gate_slot 2>&1 | tail -1; timeout 1500 uv run --group dev pytest -q -p no:randomly tests/test_board.py tests/test_run_records.py tests/test_board_browser.py 2>&1 | grep -E '^(FAILED|ERROR)|passed|failed' | head -20
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 2.69s
    708 passed, 87 skipped in 190.62s (0:03:10)

### Call 71

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_gate_queue.py -k wont_read 2>&1 | grep -E '^E  +(assert|Assertion)|passed|failed' | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '008-x', 'level': 'normal', 'dependents': 0, 'pid': 7, ...}
    E       assert 'deciding' is None
    E       AssertionError: {'change': '008-x', 'level': 'normal', 'dependents': 0, 'pid': 7, ...}
    E       assert {'kind': 'nope'} is None

### Call 72

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_gate_queue.py -k "wont_read or older_ticket" 2>&1 | grep -E '^E  +(assert|Assertion)|passed|failed' | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ({'cause': 'slots', 'wait': {'kind': 'mem-own', 'own': 1, 'has': 2}}, {'change': '008-x', 'level': 'normal', 'dependents': 0, 'pid': 7, ...})
    E       assert 'memory press...0.0 of 0.0 GB' == 'slots full'
    E       AssertionError: ({'cause': 'memory', 'wait': {'kind': 'cpu-busy', 'need': 1, 'load': 2, 'cores': 4}}, {'change': '008-x', 'level': 'normal', 'dependents': 0, 'pid': 7, ...})
    E       assert 'CPU busy: ne...load 2.0 of 4' == 'memory pressure'

### Call 73

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_gate_queue.py -k "older_ticket or new_ticket_says" tests/test_hand_gate.py 2>&1 | grep -E '^E  +(assert|Assertion|KeyError)|passed|failed' | head -6
Exit: 0
Stages: 1 0 0
Output:
    E           KeyError: 'wait'
    E           KeyError: 'wait'
    2 failed, 12 passed, 281 deselected in 2.94s

### Call 74

Command:
    grep -n 'json.loads(path.read_text())\["wait"\]\|(written\["wait"\], written\["step"\])' tests/test_gate_queue.py tests/test_hand_gate.py
Exit: 0
Output:
    tests/test_gate_queue.py:1780:        assert json.loads(path.read_text())["wait"] == {"kind": "deciding"}
    tests/test_hand_gate.py:1711:        assert (written["wait"], written["step"]) == ({"kind": "deciding"}, "hand-gate")

### Call 75

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_gate_queue.py::test_a_new_ticket_says_deciding tests/test_hand_gate.py::test_a_new_ticket_says_deciding 2>&1 | grep -E '^E  +(assert|Assertion|KeyError)|passed|failed' | head -6
Exit: 0
Stages: 1 0 0
Output:
    E           assert None == {'kind': 'deciding'}
    E           AssertionError: assert (None, 'hand-gate') == ({'kind': 'de..., 'hand-gate')
    2 failed in 0.34s

### Call 76

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_gate_queue.py::test_a_new_ticket_says_deciding tests/test_hand_gate.py::test_a_new_ticket_says_deciding tests/test_gate_queue.py::test_slot_wait_agrees_with_take_plan 2>&1 | grep -E '^E  +(assert|Assertion)|passed|failed' | head -4
Exit: 0
Stages: 1 0 0
Output:
    E                       AssertionError: ([{'token': <redacted>, 'change': 'a-x', 'kind': 'gate', 'weight': 6, ...}], {0, 1, 2, 3, 4, 5, ...}, False, {'token': <redacted>, 'change': 'a-x', 'kind': 'gate', 'weight': 6, ...})
    E                       assert ([0, 1, 2, 3, 4, 5] is None) == ({'kind': 'short', 'need': 6, 'free': 8} is not None)
    1 failed, 2 passed in 0.46s

### Call 77

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_gate_queue.py::test_slot_wait_agrees_with_take_plan tests/test_gate_queue.py::test_each_slots_wait_names_itself 2>&1 | grep -E '^E  +(assert|Assertion)|passed|failed' | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ('turn-kept', {'kind': 'behind', 'ahead': {'change': 'f-x', 'step': 'round-check', 'cause': 'cpu'}})
    E       assert {'kind': 'beh...ause': 'cpu'}} == {'kind': 'tur...ause': 'cpu'}}
    1 failed, 10 passed in 0.14s

### Call 78

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_gate_queue.py::test_each_slots_wait_names_itself tests/test_machine.py::test_a_step_behind_in_line_says_so_under_pressure 2>&1 | grep -E '^E  +(assert|Assertion)|passed|failed' | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [('memory', {'kind': 'mem-unread'}), ('memory', {'kind': 'mem-unread'}), ('memory', {'kind': 'mem-unread'}), ('memory', {'kind': 'mem-unread'}), ('memory', {'kind': 'mem-unread'}), ('memory', {'kind': 'mem-unread'})]
    E       assert {'mem-unread'} <= {'behind', 'turn-kept'}
    E       AssertionError: [('cpu', {'kind': 'cpu-behind', 'ahead': {'change': '002-head', 'step': None, 'cores': 4.0}}), ('cpu', {'kind': 'cpu-b...': None, 'cores': 4.0}}), ('cpu', {'kind': 'cpu-behind', 'ahead': {'change': '002-head', 'step'
    E       assert {'cpu-behind'} <= {'behind', 'turn-kept'}
    2 failed, 10 passed in 1.36s

### Call 79

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_machine.py::test_a_step_behind_in_line_says_so_under_pressure tests/test_machine.py::test_a_fit_gate_waiting_on_cores_keeps_the_turn_from_those_behind 2>&1 | grep -E '^E  +(assert|Assertion)|passed|failed' | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ('cpu', [0, 3, 4, 5, 6, 7, ...])
    E           assert ([0, 3, 4, 5, 6, 7, ...] is not None) is False
    1 failed, 2 passed in 1.26s

### Call 80

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_machine.py::test_a_fit_gate_waiting_on_cores_keeps_the_turn_from_those_behind tests/test_machine.py::test_each_memory_wait_names_whose 2>&1 | grep -E '^E  +(assert|Assertion)|passed|failed' | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'kind': 'mem-own', 'own': 1073741824, 'has': 17179869184}
    E       assert {'kind': 'mem...: 17179869184} == {'kind': 'mem...': 1073741824}
    E       AssertionError: {'kind': 'mem-own', 'own': 1073741824, 'has': 17179869184, 'critical': True}
    E       assert {'kind': 'mem...itical': True} == {'kind': 'mem...73741824, ...}

### Call 81

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_machine.py::test_each_memory_wait_names_whose tests/test_machine.py::test_each_cpu_wait_names_itself tests/test_machine.py::test_the_cores_booked_wait_of_2026_12_28_is_written 2>&1 | grep -E '^E  +(assert|Assertion)|passed|failed' | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'kind': 'cpu-busy', 'need': 10.2, 'load': 3.0, 'cores': 18}
    E       assert {'kind': 'cpu..., 'cores': 18} == {'kind': 'cpu...res': 18, ...}
    E       AssertionError: {'kind': 'cpu-busy', 'need': 10.2, 'load': 3.0, 'cores': 18}
    E       assert {'kind': 'cpu..., 'cores': 18} == {'kind': 'cpu...res': 18, ...}
    E       AssertionError: [('cpu', {'kind': 'cpu-busy', 'need': 10.2, 'load': 3.0, 'cores': 18}), ('cpu', {'kind': 'cpu-busy', 'need': 10.2, 'lo..., 'need': 10.2, 'load': 3.0, 'cores': 18}), ('cpu', {'kind': 'cpu-busy', 'need': 10.2, 'load':
    E       assert ('cpu' == 'cpu'

### Call 82

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_machine.py::test_each_cpu_wait_names_itself tests/test_machine.py::test_the_cores_booked_wait_of_2026_12_28_is_written tests/test_machine.py::test_a_wait_is_written_when_it_changes 2>&1 | grep -E '^E  +(assert|Assertion)|passed|failed' | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: [('slots', {'kind': 'turn-held'}), ('slots', {'kind': 'turn-held'}), ('slots', {'kind': 'turn-held'}), ('slots', {'kind': 'turn-held'}), ('slots', {'kind': 'turn-held'}), ('slots', {'kind': 'turn-held'}), ...]
    E           assert [{'kind': 'tu...n-held'}, ...] == [{'kind': 'turn-held'}]
    1 failed, 7 passed in 1.03s

### Call 83

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_machine.py::test_a_wait_is_written_when_it_changes tests/test_machine.py::test_a_fallback_says_so tests/test_gate_queue.py::test_each_step_names_itself 2>&1 | grep -E '^E  +(assert|Assertion)|passed|failed' | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['remote-check', 'round-check']
    E       assert ['remote-chec...'round-check'] == ['remote-check', 'fallback']
    E       AssertionError: assert 'round-check' == 'landing-gate'
    2 failed, 20 passed in 2.20s

### Call 84

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_machine.py::test_a_fallback_says_so tests/test_gate_queue.py::test_each_step_names_itself 2>&1 | grep -E '^E  +(assert|Assertion)|passed|failed' | head -6
Exit: 0
Stages: 1 0 0
Output:
            (root / "new.txt").write_text("new\n", encoding="utf-8")  # code the gate never passed
    E       AssertionError: ['remote-check', 'check']
    E       assert ['remote-check', 'check'] == ['remote-check', 'fallback']
    1 failed, 20 passed in 1.61s

### Call 85

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_machine.py::test_a_fallback_says_so tests/test_gate_queue.py::test_urgent_says_marked_or_aged 2>&1 | grep -E '^E  +(assert|Assertion)|passed|failed' | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'l': None, '...'marked', ...} == {'m': 'marked...n': None, ...}
    1 failed, 1 passed in 1.44s

### Call 86

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_gate_queue.py::test_urgent_says_marked_or_aged tests/test_gate_queue.py::test_each_wait_has_its_words tests/test_gate_queue.py::test_status_says_which_wait 2>&1 | grep -E '^E  +(assert|Assertion)|passed|failed' | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       assert "agents' room full" == "agents' room...: 5 of 5 held"
    E       assert "small commands' room full" == 'small comman...17 of 17 held'
    E       AssertionError: ['    1. 011-x  agent (1) review session  urgent  1 open changes wait on it  waited Ns  behind 010 in line, which wait...12-x  accept (7) acceptance checks  normal  0 open changes wait on it  waited Ns  CPU busy: nee
    E       assert ['    1. 011-...ad 9.5 of 10'] == ['    1. 011-...ad 9.5 of 10']
    3 failed, 23 passed in 0.97s

### Call 87

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_gate_queue.py::test_each_wait_has_its_words tests/test_gate_queue.py::test_status_says_which_wait tests/test_board.py::test_a_queue_row_says_which_wait tests/test_board.py::test_a_machine_wait_is_one_line 2>&1 | grep -E '^E  +(assert|Assertion)|passed|failed' | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['1. 003 gate round check · memory pressure · waited 2m', '2. 004 gate · memory pressure · waited 2m']
    E       assert ['1. 003 gate... · waited 2m'] == ['1. 003 gate... · waited 2m']
    E       AssertionError: assert 'waiting for ...mory pressure' == 'waiting for ...d 661 in line'
    2 failed, 25 passed in 1.37s

### Call 88

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_a_queue_row_says_which_wait tests/test_board.py::test_a_machine_wait_is_one_line tests/test_hand_gate.py::test_the_hand_gate_says_which_wait 2>&1 | grep -E '^E  +(assert|Assertion)|passed|failed' | head -6
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: timed out; saw [('slots', '{"kind": "short"}')]
    E           assert 215433.097743083 < 215433.070127125
    1 failed, 2 passed in 21.01s

### Call 89

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_hand_gate.py::test_the_hand_gate_says_which_wait 2>&1 | tail -1; grep -c deciding plugins/factory/MACHINE.md docs/REFERENCE.md plugins/factory/README.md; git diff --stat | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed in 0.62s
    plugins/factory/MACHINE.md:1
    docs/REFERENCE.md:2
    plugins/factory/README.md:3
     13 files changed, 1390 insertions(+), 118 deletions(-)

### Call 90

Command:
    git diff | grep -nE '^\+.*(if False:|load \+ 100|fallback=False|"kind": "short"\}\)|\{"kind": "mem-own"\}\))' ; echo "--- docs:"; git grep -n -E 'cause unknown|cores reserved|slots full' -- README.md docs/ plugins/factory/README.md plugins/factory/MACHINE.md AGENTS.md | grep -v '^plugins/factory/MACHINE.md:1[89][0-9]' | head -20
Exit: 0
Stages: 0 0 0
Output:
    --- docs:
    docs/REFERENCE.md:2002:a step from an older writer says only its cause (`slots full`, `memory pressure`, `cores
    docs/REFERENCE.md:2003:reserved`, or `cause unknown`), while any step waits (`plugins/factory/README.md`, *The gate
    plugins/factory/MACHINE.md:177:<size>` beside it, so an agent's `slots full` wait can be checked against it; the board's legend
    plugins/factory/MACHINE.md:207:  keeps; `agents' room full: 5 of 5 held` (`small commands' room` for the wide one); `slots full:
    plugins/factory/MACHINE.md:250:wait with `cores reserved`. This is correct. The commands were admitted by measured fit, so each needs
    plugins/factory/MACHINE.md:304:  Long `cores reserved` waits with low slot use point to load the factory doesn't book.
    plugins/factory/README.md:758:  `cpu` while they are but, admitted by measured fit, its cores don't fit (`cores reserved`). A step

### Call 91

Command:
    sed -n 244,256p plugins/factory/MACHINE.md; sed -n 298,306p plugins/factory/MACHINE.md; git grep -n -E 'Gate queue|gate_queue' -- docs/FEATURES.md docs/PROCESS.md docs/CONTRIBUTING.md | head
Exit: 0
Stages: 1 0
Output:
    `COMMAND_WAIT`, it exits 75 with one line naming the machine's slots, like `NNN-slug: the
    machine's slots stayed short for 301.4s, so the command didn't run`.

    ## Worked cases

    **Free slots, and nothing starts.** The strip's meter shows one slot booked, and six agent commands
    wait with `cores reserved`. This is correct. The commands were admitted by measured fit, so each needs
    its cores to fit under the 10 usable cores beside the load average. The 1-minute load average
    was 12 to 15, for two reasons:

    - it decays over minutes, so it still carried a burst of builds that had already ended;
    - work outside the factory (a container's VM, file-system indexing, a malware scan) was using
      about three cores that no slot booked.
      - `runs/machine-waits.jsonl`: per wait, its seconds on slots or cores and on memory;
      - the `Sdlc-Use` (and `Sdlc-Lead`'s wait) trailers close writes from those files onto each
        `Close` commit;
      - the retrospective's cores-used and wait figures, by step and by cause.

      A step that uses well under its share most of the time points to a pool that could be larger.
      Long `cores reserved` waits with low slot use point to load the factory doesn't book.

### Call 92

Command:
    git grep -n "CPU busy: needs 1.0\|cores reserved\`. This is correct" -- tests/ | head; timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_gate_queue.py -k "machine_doc" tests/test_modules.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ..                                                                       [100%]
    2 passed, 412 deselected in 0.64s

### Call 93

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/machine_pool.py'
    s=open(p).read()
    old='''`MemoryWaitExpired`, holding nothing. `outside_pressure()` alone decides from whose memory the
    pressure is, read as an agent's session starts and as `command-run` gives up, never by admission.'''
    assert s.count(old)==1
    s=s.replace(old,'''`MemoryWaitExpired`, holding nothing. `outside_pressure()` alone decides from whose memory the
    pressure is, read as an agent's session starts, as `command-run` gives up and for a memory wait's
    words (`memory_wait()`, 665), never by admission.''')
    old='''    """Whether a reading's memory pressure is outside the factory's own (468 R5): the one rule by
        which the reading decides anything, read only as `agent` starts a session and as
        `command-run` gives up; `machine_slots()`' admission never reads it.'''
    assert s.count(old)==1
    s=s.replace(old,'''    """Whether a reading's memory pressure is outside the factory's own (468 R5): the one rule by
        which the reading decides anything, read only as `agent` starts a session, as `command-run`
        gives up and for the words of a memory wait (`memory_wait()`, 665 R8); `machine_slots()`'
        admission never reads it.''')
    open(p,'w',newline='\n').write(s)
    EOF
    git grep -n 'outside_pressure' -- AGENTS.md plugins/factory/README.md docs/ | head
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 94

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1 && uv run --group dev pytest -q --static 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    526 files already formatted
    ........                                                                 [100%]
    8 passed, 724 deselected in 2.44s

### Call 95

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 665 > /tmp/665-check.log 2>&1; echo "exit $?"; tail -25 /tmp/665-check.log
Exit: 0
Output:
    [gw11] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/665-gate-queue-says-which-wait/.venv/bin/python

        def test_the_set_passes_within_its_budget() -> None:
            """The set's run passes, and pytest's own time for it stays under `BUDGET_S`."""
            run = _pytest("--static")
            assert run.returncode == 0, run.stdout + run.stderr
            [took] = re.findall(r"(\d+) passed(?:, \d+ deselected)? in ([\d.]+)s", run.stdout)
            assert int(took[0]) == len(static_gate.STATIC), run.stdout
    >       assert float(took[1]) < static_gate.BUDGET_S, run.stdout
    E       AssertionError: ........                                                                 [100%]
    E         8 passed, 724 deselected in 16.96s
    E
    E       assert 16.96 < 5.0
    E        +  where 16.96 = float('16.96')
    E        +  and   5.0 = static_gate.BUDGET_S

    tests/test_static_gate.py:80: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_static_gate.py::test_the_set_passes_within_its_budget - Ass...
    1 failed, 11268 passed, 94 skipped in 569.10s (0:09:29)

### Call 96

Command:
    grep -c . /tmp/665-check.log; head -5 /tmp/665-check.log; uv run --group dev pytest -q tests/test_static_gate.py::test_the_set_passes_within_its_budget 2>&1 | tail -1; uptime
Exit: 0
Output:
    191
    665-gate-queue-says-which-wait: weighed check 662.7s here, round_remote 97.7s overhead, so remote
    ........                                                                 [100%]
    8 passed, 724 deselected in 1.64s
    SDLC-REMOTE-WARN: the gate mirror's Actions budget runs out in about 0.9 days, on 2026-12-29, before the month resets on 2027-01-01: raising it by $115 would carry it there
    The remote gate couldn't run: the gate mirror's .github/workflows/gate.yml differs from this tree's: see docs/CONTRIBUTING.md, *The round gate off this machine*. The gate to run here: ./check.sh --round.
    1 failed in 88.65s (0:01:28)
    19:26  up 2 days, 12:13, 2 users, load averages: 45.93 23.77 16.22

### Call 97

Command:
    uv run --group dev pytest -q tests/test_static_gate.py::test_the_set_passes_within_its_budget 2>&1 | grep -E '^E ' | head -6; uptime
Exit: 0
Output:
    19:26  up 2 days, 12:13, 2 users, load averages: 44.46 24.20 16.46

### Call 98

Command:
    uv run --group dev pytest -q tests/test_static_gate.py::test_the_set_passes_within_its_budget 2>&1 | tail -4; uptime
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 3.06s
    19:26  up 2 days, 12:13, 2 users, load averages: 44.94 24.97 16.82

### Call 99

Command:
    sed -n 2228,2240p plugins/factory/README.md; git grep -n -E '"cause"|`cause`' -- docs/ plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    - **The files a run leaves in a change's folder**, among them `runs/ready-waits.jsonl`'s
      `precheck` rows and its handback row, which close reads from the branch for `wait_handed`
      (`run_records.handbacks()`, 518), `runs/builder.sessions`, whose presence makes a Tier 2's
      `plan.md` its builder's choice (`run_records.built_by()`, 597), and, for the hand gate, the base
      branch's `[machine] slots` (never `gate_jobs`, which is no longer read: `[machine] slots`
      replaces it) and the machine slots' lock files (`_machine_at()`, `_hand_slot()`).
    - **The base branch's `factory.toml`**, for setup's drift of the keys the factory is dropping or
      has dropped (`FACTORY_KEYS`, `_factory_drift()`, pinned to its `REMOVED_KEYS`, and its copy of
      `key_line()`, pinned).
    - **The three files core writes**, their names and readers `run_records.py`'s: the hand gate's
      line in the factory's records ledger in the git common dir (`_vouch()`, its line
      `run_records.ledger_line()`, the factory's own); the hand gate's ticket in the gate queue there
    docs/REFERENCE.md:1880:ejection with `cause` `patch`. Two changes the marshal's `FAULT` proves at fault in one red are
    docs/REFERENCE.md:3088:changes a factory run built (`n`): `ejections`, the landing train's ejections by `cause` (`gate`,
    plugins/factory/README.md:228:  (each change kept after what it `depends_on:`), `PUT BACK <change>` (ejected, `cause`
    plugins/factory/README.md:354:  3 rounds a change, a set-aside one counted. The train stops for you, `eject` with `cause` `patch`, on a fourth round; on a

### Call 100

Command:
    sed -n 2240,2250p plugins/factory/README.md
Exit: 0
Output:
      `run_records.ledger_line()`, the factory's own); the hand gate's ticket in the gate queue there
      while it waits, its cause noted (`_note_cause()`); and the hand gate's hold there while it holds
      its slots (`_take_hold()`, `_hand_slot()`, 309, 374).
    - **The gate queue's tickets and the person's urgent marks**, for the hand gate, `status` and the
      board (`gate_queue()`), and the holds of the steps holding slots and the last memory reading
      (`HOLD_NAME`, `MACHINE_READING`), for the board's strip and `status`'s `Machine` line
      (`machine_use()`, 359, 366).
    - **The `claude` version the newest per-command session ran under** (`CLAUDE_SEEN`), for
      `status`'s newer-`claude` note (425).
    - **The last warning a remote printed** (`REMOTE_WARNING`, `SDLC-REMOTE-WARN:`), for `status`'s
      `⚠` line under `■ Machine` (`read_remote_warning()`, 602).

### Call 101

Command:
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_modules.py tests/test_feature_map.py 2>&1 | tail -1; sh -ec "$(awk '/^```sh/{f=1;next}/^```/{f=0}f' .sdlc/work/665-gate-queue-says-which-wait/checks.md)" && echo CHECK-OK; git status --short
Exit: 0
Output:
    226 passed in 47.80s
    CHECK-OK
     M docs/REFERENCE.md
     M plugins/factory/MACHINE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/machine_pool.py
     M scripts/board.html
     M scripts/board.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_gate_queue.py
     M tests/test_hand_gate.py
     M tests/test_machine.py
    ?? .sdlc/work/665-gate-queue-says-which-wait/

