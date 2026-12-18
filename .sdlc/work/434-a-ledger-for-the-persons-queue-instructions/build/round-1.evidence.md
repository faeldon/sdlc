# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c5d5ed14-31d7-473a-9bf6-9dae7d0249aa
Task: build

### Call 1

Command:
    ls .sdlc/work/434-*/ && cat .sdlc/work/434-*/intent.md .sdlc/work/434-*/spec.md .sdlc/work/434-*/plan.md; ls .sdlc/work/434-*/*/ 2>/dev/null; git status --short; git log --oneline -3
Exit: 0
Output:
    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    builder.sessions
    costs.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    ?? .sdlc/work/434-a-ledger-for-the-persons-queue-instructions/
    cc3f2944 Close 431-harness-snapshot-and-built-ins-evaluated-before-adopted
    13136a5e The retrospective notices what Claude Code added, and each overlap is evaluated before sdlc adopts it
    3b7d00c8 File 2026-12-18-4, 2026-12-18-5; Triage #369, #379, #380, #382, #383, #395, #397

### Call 2

Command:
    wc -l plugins/factory/scripts/*.py scripts/sdlc.py scripts/board.py scripts/factory_records.py && grep -n "def cmd_tell\|AGENT_SESSION_ENV\|def _record_write\|def _try_lock\|def main_checkout\|def closes\b\|def closes(\|def _stamp_of\|def _clock\|RECORDS_LEDGER =\|TRAIN_STATE =\|def _slot_dir\|def _base(\|DEP_ID_RE\|def _start_out\|^@command\|def command\|def git_common\|def _common" plugins/factory/scripts/factory.py | head -120
Exit: 0
Output:
    10222:@command(
    10407:@command(
    10485:@command(
    10561:@command(
    10808:def closes(root: Path, base: str) -> tuple[dict[str, dict], list[dict]]:
    10869:@command(
    10928:def main_checkout(root: Path) -> Path:
    11339:@command(
    12001:@command(
    12308:@command(
    12331:@command(
    12399:@command(
    12459:@command(
    12556:@command(
    12580:@command(
    12589:@command(
    12604:@command(
    12618:@command(
    12654:@command(
    12664:@command(

### Call 3

Command:
    sed -n 180,260p plugins/factory/scripts/factory.py && sed -n 7230,7340p plugins/factory/scripts/factory.py
Exit: 0
Output:
                    break
            text = "".join(lines)
            out["id"] = to
        try:
            _write_row(root, folder, "decisions.md", was, text, out["id"])
        except OSError as e:
            return emit({**out, "refusals": [f"the records ledger couldn't take the write: {e}"]}, 1)
        path.write_text(text, encoding="utf-8", newline="\n")
        words_path.unlink()
        return emit({**out, "words": words, "refusals": []})


    @command(
        "tell",
        "write the person's words from runs/tell.md into decisions.md, mid-run",
        arg("id"),
        arg("--to", required=True, help="`direction`, or an open finding's D<n>"),
    )
    def cli_tell(root: Path, args) -> int:
        return cmd_tell(root, args.id, args.to)

### Call 4

Command:
    sed -n 4640,4790p plugins/factory/scripts/factory.py && sed -n 5340,5400p plugins/factory/scripts/factory.py && sed -n 5700,5730p plugins/factory/scripts/factory.py && sed -n 6700,6720p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def _clock() -> datetime:
        """Now, to the second, in UTC: the one clock a park reads, which the tests stand in for."""
        return datetime.now(UTC).replace(microsecond=0)


    def _stamp_time(stamp: str) -> datetime:
        return datetime.strptime(stamp, STAMP_FORMAT).replace(tzinfo=UTC)


    def _stamp_of(when: datetime) -> str:
        return when.strftime(STAMP_FORMAT)


    @memo_call
    def cmd_check(root: Path, ident: str) -> int:
        """Run the base branch's `[commands] check` in the change's worktree, as `gate` does, holding
        a gate's weight in the machine's pool while it runs, less what the agent session that runs it
        already holds (`MACHINE_HELD`, 355 R7), its output straight through and its exit code

### Call 5

Command:
    sed -n 1,60p plugins/factory/scripts/holding.py && grep -n "^def \|^[A-Z_]* = " plugins/factory/scripts/holding.py
Exit: 0
Output:
    255:def named_paths(tracked: list[str], texts: list[str]) -> tuple[set[str], set[str]]:
    289:def named_symbols(texts: list[str], tracked: list[str]) -> set[str]:
    317:def _md_spans(lines: list[str]) -> list[tuple[str, int, int]]:
    332:def _string_after(line: str, open_quote: str | None) -> str | None:
    356:def _code_spans(lines: list[str]) -> list[tuple[str, int, int]]:
    392:def symbol_spans(path: str, text: str) -> list[tuple[str, int, int]]:
    406:def _hunks(diff: str) -> list[tuple[int, int]]:
    416:def overlap_of(
    474:def _names_span(symbols: set[str], span: str, path: str) -> bool:
    487:def _tracked(root: Path, base: str) -> list[str]:
    491:def change_texts(folder: Path) -> list[str]:
    502:def waits_on(
    563:def release_state(root: Path, folder: Path, start: dict) -> dict | None:
    617:def _id_key(ident: str) -> int:
    622:def set_depends(text: str, ids: list[str]) -> str:
    641:def spend_hold(root: Path, folder: Path) -> str:
    655:def hold_release(root: Path, ident: str) -> int:
    679:def _pause(seconds: float) -> None:
    686:def hold_wait(root: Path, ident: str) -> int:
    723:def cmd_hold(

### Call 6

Command:
    sed -n 2160,2360p plugins/factory/scripts/factory.py && sed -n 10800,10940p plugins/factory/scripts/factory.py
Exit: 0
Output:
    ENTRY_TAG_RE = re.compile(r"^##\s*\[[^\]]+\]\s*\[([^\]]+)\]")
    SEED_INTENT = "/sdlc:intent {seed} and its `yes, for the factory`"


    # A checkout's main checkout, by the checkout resolved, asked once a process (385 R7), as
    # `_COMMON_DIRS`: a failed read is never kept.
    _MAIN_CHECKOUTS: dict[Path, Path] = {}


    def main_checkout(root: Path) -> Path:
        """The repo's main checkout, the first git lists, from any of its checkouts. Kept in
        `_MAIN_CHECKOUTS` once read; `root` itself, unkept, when git lists none."""
        key = root.resolve()
        if key in _MAIN_CHECKOUTS:
            return _MAIN_CHECKOUTS[key]
        found = _all_checkouts(root)
        if not found:
            return root
        _MAIN_CHECKOUTS[key] = found[0]
        return found[0]

### Call 7

Command:
    sed -n 165,255p plugins/factory/scripts/holding.py && sed -n 560,680p plugins/factory/scripts/holding.py && grep -n "def released_by\|released_problem\|def _train_stop\|mine.get(\"pre\") or" plugins/factory/scripts/landing.py
Exit: 0
Output:
            why = f"{factory.HELD.as_posix()} approves no run: a plain hold asks again at start"
            return factory.emit({**out, "refusals": [why]}, 1)
        if not state["starts"]:
            return factory.emit({**out, "released": state, "refusals": state["why"]}, 1)
        try:
            stamp = spend_hold(root, folder)
        except OSError as e:
            why = f"couldn't vouch for {factory.HELD.as_posix()}, so wrote nothing: {e}"
            return factory.emit({**out, "refusals": [why]}, 1)
        return factory.emit(
            {**out, "approves": state["approves"], "on": state["on"], "released": stamp}
        )


    def _pause(seconds: float) -> None:
        """Sleep `seconds`: `hold --wait`'s one pause, which the tests stand in for; the memo is
    2568:            closed["released_problem"] = f"couldn't read the holds it released: {e}"
    2578:def released_by(root: Path, closed: str) -> list[dict]:
    4062:def _train_stop(main: Path, state: dict) -> int:
    4090:        committed = mine.get("pre") or _landing_commit(tree, name) is not None

### Call 8

Command:
    sed -n 2540,2625p plugins/factory/scripts/landing.py && sed -n 4060,4100p plugins/factory/scripts/landing.py && grep -n "released" plugins/factory/scripts/landing.py | head -40
Exit: 0
Output:
            put_back.append(entry)
        write_train(main, None)
        return factory.emit(
            {"state": "stopped", "reason": reason, "put_back": put_back, "problems": problems}
        )


    # ---------------------------------------------------------------- the loop: train --run
    2563:        # Each hold this close released (303 R8): reported, never started, here.
    2565:            closed["released"] = released_by(main, folder.name)
    2567:            closed["released"] = []
    2568:            closed["released_problem"] = f"couldn't read the holds it released: {e}"
    2578:def released_by(root: Path, closed: str) -> list[dict]:
    2579:    """The holds closing change `closed` released (303 R8), for `land --close`: each open change,
    4356:    released: list[dict] | None = None,
    4361:    made, `released`, each hold its closes released (303 R8), as `land --close` gave them, and
    4378:    out = {**summary, "undos": undos, "released": released or []}
    4437:    released: dict[str, dict] = {}
    4442:        return _run_end(main, reading, undos, stopped, list(released.values()))
    4484:                    released |= {r["change"]: r for r in out.get("released") or []}

### Call 9

Command:
    sed -n 1,80p scripts/factory_records.py && grep -n "^def \|^[A-Z_]* = " scripts/factory_records.py | head -150
Exit: 0
Output:
    784:def _unrun(folder: Path, ledger: Path | None, problems: list[str]) -> dict[str, str]:
    806:def card_reading(folder: Path, problems: list[str], ledger: Path | None = None) -> dict:
    881:def accept_verdict(folder: Path) -> str | None:
    891:def reviewed(folder: Path, n: int) -> int:
    903:def read_step(text: str) -> dict | None:
    927:def read_land_step(text: str) -> dict | None:
    951:def read_land_times(text: str) -> list[dict]:
    972:def cost(folder: Path) -> dict | None:
    1017:def run_counts(show, listing) -> dict | None:
    1077:def autonomy_counts(show, listing) -> dict | None:
    1165:def _autopilot_calls(notes: str, by_id: dict) -> dict:
    1186:def reconsider_section(text: str) -> str | None:
    1197:def reconsider_look(text: str) -> str | None:
    1210:def spec_counts(show, listing) -> dict | None:
    1276:def resolved_files(text: str) -> list[str]:
    1283:def pipeline_counts(show, listing) -> dict | None:
    1342:def session_roles(show, listing) -> dict[str, str]:
    1359:def session_models(show) -> dict[str, str]:
    1375:def gate_kind(name: str) -> str | None:
    1383:def gate_seconds(text: str) -> list[float]:

### Call 10

Command:
    grep -n "def test_\|COPIED\|SHARED\|pinned\|getsource" tests/test_modules.py | head -60
Exit: 0
Output:
    975:def test_every_host_command_gets_child_env() -> None:
    992:    shared = sorted(f for f in SHARED_CHILDREN if set(shares[f]) != {1})
    993:    unshared = sorted(f for f in UNSHARED_CHILDREN if set(shares[f]) != {0})
    1050:def test_every_core_host_command_gets_host_env() -> None:
    1107:def test_every_git_call_gets_git_env() -> None:
    1171:    # 365: the landing probe's copy of `sdlc.py`'s, pinned in `tests/test_windows.py`.
    1191:def test_each_git_call_keeps_its_overrides() -> None:
    1290:def test_each_override_is_passed_where_it_is_set() -> None:
    1333:def test_one_env_builder() -> None:
    1508:def test_factory_records_is_pure_and_loaded_once() -> None:
    1550:def test_the_board_and_close_read_records_through_sdlc() -> None:
    1565:def test_the_record_readers_live_in_factory_records() -> None:
    1580:def test_no_factory_record_is_named_outside_its_reader() -> None:
    1624:def test_no_seed_folder_is_named_outside_its_reader() -> None:
    1662:def test_the_seed_reader_is_a_pinned_copy(tmp_path) -> None:
    1691:def test_read_unrun_is_the_factorys(text) -> None:
    1702:def test_ever_vouched_in_is_the_factorys(tmp_path, monkeypatch) -> None:
    1750:def test_every_shared_name_is_the_factorys() -> None:
    1752:    factory's value, so a copy added later under the factory's name is pinned with no new test."""
    1770:def test_the_park_records_names_stay_pinned() -> None:

### Call 11

Command:
    sed -n 1500,1800p tests/test_modules.py
Exit: 0
Output:
                "ATTEMPTS_RE", "NOTE_RE", "CONTROL_RE"}  # fmt: skip
        assert park <= shared, f"no longer pinned: {sorted(park - shared)}"


    def test_the_hold_records_names_stay_pinned() -> None:
        """338 R4: the hold record's names stay among those `test_every_shared_name_is_the_factorys`
        compares, so none of `factory_records.py`'s copies drops out of its pin."""
        records = _load("factory_records_hold_pins", RECORDS_PY)
        factory = _load("factory_hold_pins_theirs", FACTORY_PY)
        shared = {
            name
            for name in set(vars(records)) & set(vars(factory))
            if not name.startswith("__") and _comparable(getattr(records, name))
        }
        hold = {"HELD", "HELD_RE", "APPROVES_RE", "RELEASED_RE"}
        assert hold <= shared, f"no longer pinned: {sorted(hold - shared)}"


    def test_the_machine_records_names_stay_pinned(tmp_path) -> None:
        """359 R4, R5, R9, R11: the names of what the machine's pool publishes (the holds, the memory

### Call 12

Command:
    grep -n "RECORD_FILES\|RECORD_NAMES = \|CONSUMER_NAMES = \|OLD_NAMES = " tests/test_modules.py | head; grep -n "^RECORD_NAMES" -A40 tests/test_modules.py | head -60; grep -n "^RECORD_FILES" -A25 tests/test_modules.py
Exit: 0
Output:
    1452-
    1453-
    1454-def _loads_of(tree: ast.AST, name: str) -> list[int]:
    1455-    """The lines of every `spec_from_file_location` call naming `name` in a constant."""
    1456-    return [
    1457-        node.lineno
    1458-        for node in ast.walk(tree)
    1459-        if isinstance(node, ast.Call)
    1460-        and isinstance(node.func, ast.Attribute)
    1461-        and node.func.attr == "spec_from_file_location"
    1462-        and any(
    1463-            isinstance(c, ast.Constant) and isinstance(c.value, str) and name in c.value
    1464-            for arg in node.args
    1465-            for c in ast.walk(arg)
    1466-        )
    1467-    ]
    1468-
    1469-
    1470-def _docstrings(tree: ast.AST) -> set[int]:
    1471-    """The ids of every docstring's node: a module's, a class's or a function's first string."""

### Call 13

Command:
    sed -n 1389,1445p tests/test_modules.py; grep -n "def gate_queue\|def print_status\|def cmd_status\|\"gate_queue\"\|gate_queue(" scripts/sdlc.py | head -20; grep -n "def state\|gate_queue\|seed_drafts" scripts/board.py | head
Exit: 0
Output:
    UNRELATED = {("sdlc.py", "MOVES_RE")}
    # `sdlc.py`'s `ENTRY_RE` reads a register heading's parts; the module's is the factory's, splitting
    # a seed folder's `entry.md`.
    UNRELATED |= {("sdlc.py", "ENTRY_RE")}

    # R5: the factory's records by name. Kept here, so the module can't loosen it.
    3749:# (`tests/test_gate_queue.py`), and `gate_queue()` shows that queue to `status` and the board.
    4154:def gate_queue(home: Path) -> list[dict]:
    4181:    and never created, as `gate_queue()` tries a ticket's; no slot lock is opened, and no file is
    12784:def print_status(a: dict) -> None:
    12803:    if queue := a.get("gate_queue"):
    13101:    a["gate_queue"] = gate_queue(home)
    35:opened read-only, never created, and the lock tried only when the state exists. `gate_queue` is
    37:(`sdlc.gate_queue()`): each ticket lock opened read-only, and no ticket made or removed (309).
    39:ranked again (`register()`), and `seed_drafts` each seed group `/sdlc-factory:build <register id>`
    41:`factory_records.seed_drafts()`: a card the page puts in Designing, never a change, and never a
    146:def state(root: Path) -> dict:
    162:    queue = sdlc.gate_queue(home)
    168:        "seed_drafts": sdlc.factory_records.seed_drafts(home, now),
    169:        "gate_queue": queue, "machine": sdlc.machine_use(home, trunk),

### Call 14

Command:
    sed -n 4150,4180p scripts/sdlc.py && sed -n 12784,12830p scripts/sdlc.py && sed -n 13060,13115p scripts/sdlc.py && sed -n 140,180p scripts/board.py && grep -n "def closed_changes\|def git_common_dir\|^def names_change" scripts/sdlc.py
Exit: 0
Output:
        return {
            "board": MARKER, "repo": home.name, "repo_id": _repo_id(home), "trunk": trunk, "at": now,
            "changes": changes, "autopilot": autopilot_band(home, now),
            "register": register(root, home, cfg),
            "seed_drafts": sdlc.factory_records.seed_drafts(home, now),
            "gate_queue": queue, "machine": sdlc.machine_use(home, trunk),
        }  # fmt: skip


    def _mark_machine_waits(changes: list[dict], queue: list[dict]) -> None:
        """Set `machine_wait` on each card whose folder name is a live ticket's `change` (359 R8):
        its first ticket's place in `queue`'s order, counted from 1, its `kind`, `waited` seconds and
        `cause`. A card with no ticket gets none."""
        for place, ticket in enumerate(queue, 1):
            for card in changes:
                if card["change"] == ticket["change"] and "machine_wait" not in card:
                    card["machine_wait"] = {
    1005:def git_common_dir(root: Path) -> Path | None:
    1172:def names_change(name: str, ident: str) -> bool:
    8040:def closed_changes(

### Call 15

Command:
    sed -n 8040,8075p scripts/sdlc.py && sed -n 12830,12990p scripts/sdlc.py | grep -n "print(f\"\\\\n■\|json\|next_up\|def " ; sed -n 13020,13060p scripts/sdlc.py
Exit: 0
Output:
                "change": f"{rec['id']}-{rec['slug']}",
                "now": datetime.fromtimestamp(now, UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
            }  # fmt: skip
            # A landing in flight, and a record that won't read, as the board reads them.
            reading["in_flight"], problem = factory_records.landing(folder, rec["stage"])
            reading["problems"] += [problem] if problem else []
            # A train landing whose loop isn't running (401), as the board reads it.
            reading["loop_idle"] = loop_idle(folder, rec["stage"])
            # A ship by hand under way (245), read as the board reads it.
            rec["shipping"] = reading["shipping"] = shipping_of(
                home, reading["change"], rec["stage"], now
            )
            rec["needs"], rec["answered"] = needs_of(reading), answered(reading)
            rec["mend_running"] = mend_running(reading)
            # Its board column, by the one rule: how far a change built by hand has got, too.
            reading["needs"] = rec["needs"]
            reading["seen"] = seen_stage(reading, folder, home, a["trunk"])
            rec["column"] = column(reading)
        for rec in a["ready"]:
            # A shipped change whose landing stopped waits on the person, as on the board. At

### Call 16

Command:
    sed -n 12858,12925p scripts/sdlc.py && sed -n 12955,13000p scripts/sdlc.py
Exit: 0
Output:
            ]  # fmt: skip
            # And each seed's standing (294): its state, its `After:` seeds and the changes taking
            # them, which build's seed path and `/sdlc:intent <id>` read.
            print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"],
                                          "seeds": found["seeds"]},
                              "direction": direction_open(home, cfg),
                              "outcomes": outcomes}))  # fmt: skip
            return 0
        a["ready"] = ready_to_close(root) + held_by_rebase(home)
        # Unconfigured, status shows only a count, so the intents behind it aren't read.
        cfg = load_config(home)[0]
        a["trunk"] = cfg["git"]["base"]
        # A problem here, not in `analyze()`: every change refuses to start without a base branch,
        # but `vet --strict` refuses on any problem, and a repo whose `main` has no commit yet has
        # none to name.
        if not a["trunk"]:
            a["problems"].append({"dir": "git.base", "detail": trunk_refusal(home, None)})
        # And a red CI on its tip, read through the tracker at most once in `CI_EVERY`.
        if ci := ci_reading.ci_problem(
            ci_reading.base_ci(home, cfg, ci_reading.CI_EVERY), cfg["release"]["remote"]

### Call 17

Command:
    grep -ln "cmd_tell\|\"tell\"" tests/*.py; grep -ln "released_by\|released_problem" tests/*.py; ls tests | head -100
Exit: 0
Output:
    test_retro_hosts.py
    test_retro.py
    test_risk.py
    test_sdlc.py
    test_setup_lifecycle.py
    test_ship_ledger.py
    test_ship_marker.py
    test_ship_rounds.py
    test_skills.py
    test_spawn_git.py
    test_suite_shape.py
    test_surface.py
    test_train.py
    test_unrun.py
    test_update.py
    test_upstream.py
    test_windows.py
    test_work_folder.py
    train_driver.py
    uv_run.py

### Call 18

Command:
    sed -n 1,120p tests/test_holding.py; grep -n "^def \|released_by\|released_problem" tests/test_holding.py | head -80
Exit: 0
Output:
    990:def test_a_released_hold_starts_only_when_nothing_changed(tmp_path, capsys, case) -> None:
    1039:def test_a_release_is_spent_once(tmp_path, capsys) -> None:
    1061:def test_a_stop_that_asks_spends_the_yes(tmp_path, capsys, monkeypatch) -> None:
    1088:def test_a_hold_still_waiting_keeps_its_yes(tmp_path, capsys) -> None:
    1117:def _pauses(monkeypatch, then=None, most: int = 3) -> list[float]:
    1134:def _wait_on(capsys, tree: Path) -> tuple[int, dict]:
    1138:def test_hold_wait_returns_when_the_last_wait_closes(tmp_path, capsys, monkeypatch) -> None:
    1159:def test_hold_wait_returns_when_the_folder_goes(tmp_path, capsys, monkeypatch) -> None:
    1172:def test_hold_wait_returns_when_the_change_moves_on(tmp_path, capsys, monkeypatch) -> None:
    1187:def test_hold_wait_returns_at_its_bound_still_waiting(tmp_path, capsys, monkeypatch) -> None:
    1204:def _flat(rel: str) -> str:
    1209:def test_the_build_skill_starts_a_released_hold_without_asking() -> None:
    1220:def test_the_land_skill_reports_released_holds() -> None:
    1229:def test_the_docs_name_the_approving_hold() -> None:
    1246:def test_seen_names_only_what_the_train_absorbs(tmp_path, capsys) -> None:
    1269:def test_a_mixed_wait_releases_once_the_holding_change_closes(tmp_path, capsys) -> None:
    1316:def test_the_run_fields_are_the_run_start_names(tmp_path, capsys) -> None:
    1347:def test_a_round_check_on_the_base_is_the_same_run_from_start_to_release(tmp_path, capsys) -> None:
    1372:def test_a_hold_past_where_it_stands_never_releases(tmp_path, capsys) -> None:
    1395:def test_the_build_skill_waits_out_a_hold_in_the_open() -> None:

### Call 19

Command:
    sed -n 425,560p tests/test_holding.py; sed -n 1085,1120p tests/test_holding.py; grep -rn "released_by(" tests/*.py | head
Exit: 0
Output:
        _close(root, "288-open-one")
        assert _waits(capsys, tree)["released"]["starts"] is True, "and it starts once they land"

        root, tree, folder, _ = _approved(tmp_path / "changed", capsys, "288,290")
        _close(root, "288-open-one")
        _write(root / ".sdlc" / "factory.toml", "rounds = 2\n")
        _git(root, "add", "-A")
        _git(root, "commit", "-qm", "fewer rounds")
        record = folder / "runs" / "held.md"
        text = record.read_text(encoding="utf-8")
        state = _waits(capsys, tree)["released"]
        assert any(w.startswith("still waits on") for w in state["why"]), state
        assert len(state["why"]) == 2 and state["voided"], state
        assert record.read_text(encoding="utf-8") == text + f"RELEASED: {state['voided']}\n"


    def _pauses(monkeypatch, then=None, most: int = 3) -> list[float]:
        """Stand in for `hold --wait`'s pause: each call recorded, `then(n)` run on the n-th, and a
        failure past `most` calls, so a wait that never returns fails rather than loops. Like the real
        pause, it empties the memo after (385 R3), so what `then` moved is read anew."""

### Call 20

Command:
    grep -rn "\"released\"\]\|released_problem\|\[\"released\"" tests/*.py | head; grep -n "def cmd_seed_start" -A40 plugins/factory/scripts/factory.py | grep -n "emit\|out\[" | head; grep -n "^def _run\b\|^def _run(" -A15 tests/factory_helpers.py
Exit: 0
Output:
    24:11668-    refusals = out["refusals"]
    30:11674-        refusals.append(f"no entry.md in {out['folder']}: run seed {seed} first")
    32:11676-        refusals.append(f"no draft intent.md in {out['folder']}: run seed {seed}, then draft it")
    33:11677-    elif tier is None or not out["slug"]:
    115:def _run(capsys, fn, *args) -> tuple[int, dict]:
    116-    code = fn(*args)
    117-    return code, json.loads(capsys.readouterr().out)
    118-
    119-
    120-def _review(root: Path, n: int, role: str, verdict: str, *changes: str) -> None:
    121-    folder = root / ".sdlc" / "work" / NAME / "reviews" / f"round-{n}"
    122-    folder.mkdir(parents=True, exist_ok=True)
    123-    body = "".join(f"- CHANGE: {c}\n" for c in changes)
    124-    tail = EVIDENCE if role == "behaviour" else ""
    125-    text = f"{verdict}\n{body}\n## Notes\n\nFine.\n{tail}"
    126-    (folder / f"{role}.md").write_text(text, encoding="utf-8")
    127-    if role == "behaviour":
    128-        _recorded(folder / f"{role}.md")
    129-
    130-

### Call 21

Command:
    sed -n 11640,11730p plugins/factory/scripts/factory.py; grep -n "ENTRY_ID_RE =" plugins/factory/scripts/factory.py
Exit: 0
Output:
        hold_only = tier == 2 and spec is None
        if hold_only and not refusals and not any("depends_on" in w["why"].split("; ") for w in waits):
            refusals.append(no_spec)
        out["hold_only"] = hold_only
        if refusals:
            return emit(out, 1)
        out["light"] = {**cfg["light"], "reviewers": light_reviewers(cfg, tier)}
        out["models_at"] = {
            level: {role: model_for(role, cfg, tier, level) for role in ROLES}
            for level in ("light", "full")
        }
        base = out["base"]
        check = _base_check(main, base)
        serving = serving_clause(meta.get("serves") or "", _outcome_names(config, open_ids))
        ids_from = (config.get("archive") or {}).get("ids_from")
        setup = out["worktree_setup"] = _base_setup(main)
        out["question"] = seed_question(
            out, check, _sensitive(main, base), serving, meta.get("origin") or "self", ids_from,
            setup=setup,
    10310:ENTRY_ID_RE = re.compile(r"^\d{4}-\d{2}-\d{2}-\d+$")

### Call 22

Command:
    grep -n "def names_change" -A12 plugins/factory/scripts/factory.py scripts/sdlc.py scripts/factory_records.py; grep -n "^REPORTS\b\|^REPORTS =" plugins/factory/scripts/factory.py scripts/factory_records.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py-796-    return name == ident or name.startswith(f"{ident}-")
    plugins/factory/scripts/factory.py-797-
    plugins/factory/scripts/factory.py-798-
    plugins/factory/scripts/factory.py-799-def worktrees(root: Path) -> list[tuple[Path, str]]:
    plugins/factory/scripts/factory.py-800-    """(path, branch) for every checkout of this repo with a branch out, the main one included.
    scripts/sdlc.py:1172:def names_change(name: str, ident: str) -> bool:
    scripts/sdlc.py-1173-    """Whether `ident`, as a human types it, names the change folder or branch `name`: `42`,
    scripts/sdlc.py-1174-    `042`, `042-slug` and `042-slug` all name `042-slug`."""
    scripts/sdlc.py-1175-    if ident.isdigit():
    scripts/sdlc.py-1176-        return _number(name) == int(ident)
    scripts/sdlc.py-1177-    return name == ident or name.startswith(f"{ident}-")
    scripts/sdlc.py-1178-
    scripts/sdlc.py-1179-
    scripts/sdlc.py-1180-# The last id handed out, as the bare number, in `.sdlc/last-id`. "Last", not "next": the meaning
    scripts/sdlc.py-1181-# is in the name, so nobody has to guess which side of the off-by-one the file is on. It is
    scripts/sdlc.py-1182-# committed, so a fresh clone carries on from it, and removing a change's folder from
    scripts/sdlc.py-1183-# `.sdlc/work/` (which close does once it is archived) can't reset the numbering. `new --worktree`
    scripts/sdlc.py-1184-# writes it in the change's own worktree, so the bump reaches main with the change's commit: the
    plugins/factory/scripts/factory.py:10735:REPORTS = Path(".sdlc") / "reports"
    scripts/factory_records.py:2279:REPORTS = Path(".sdlc") / "reports"

### Call 23

Command:
    sed -n 2440,2470p plugins/factory/scripts/landing.py; grep -n "def cmd_land_close\|def land_close\|def _land_close" plugins/factory/scripts/landing.py; grep -rn "land_close\|cmd_land_close\|\"--close\"" tests/*.py | head
Exit: 0
Output:
        if why := _relanded_by_person(root, folder):
            return _close_stopped(root, folder, why)
        # Autopilot's landings are held to the same rule as a batch that passed itself (216): no one
        # read the resolution or the fix.
        said = factory._git(root, "log", "-1", "--format=%B") or ""
        found = re.search(rf"^{factory.LANDED}: by=(auto|autopilot)\b", said, re.M)
        by_ = found.group(1) if found else None
        if by_:
    2432:def cmd_land_close(root: Path, ident: str) -> int:
    2451:def _land_close_step(root: Path, ident: str) -> int:
    tests/test_modules.py:130:    "cmd_land_close",
    tests/test_modules.py:1169:    ("landing.py", "_land_close_step"): ["{'GIT_EDITOR': 'true'}"],
    tests/test_modules.py:1252:    ("landing.py", "_land_close_step"): [("_git_run", "{'GIT_EDITOR': 'true'}")],
    tests/test_land.py:538:    code, out = _run(capsys, factory.landing.cmd_land_close, second, "002")
    tests/test_land.py:555:        code, out = _run(capsys, factory.landing.cmd_land_close, tree, tree.name[:3])
    tests/test_land.py:1492:def test_land_close_reads_a_modified_first_path_in_the_folder_as_the_folders(
    tests/test_land.py:1508:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    tests/test_land.py:1682:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    tests/test_land.py:1870:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    tests/test_land.py:1927:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")

### Call 24

Command:
    sed -n 1660,1700p tests/test_land.py; sed -n 1850,1880p tests/test_land.py
Exit: 0
Output:
        assert (code, out["state"], out["retired_nits"]) == (0, "committed", ["2026-11-17-11"]), out
        message = _git(tree, "log", "-1", "--format=%B")
        assert f"Retired nits:\n- 2026-11-17-11: taken in by {tree.name}" in message, message
        # 134 R3: the branch's register keeps the nit; its `entries.md` retires it at close.
        assert _git(tree, "show", "HEAD:.sdlc/work/inbox.md") == REGISTER.rstrip("\n")
        held = _git(tree, "show", f"HEAD:.sdlc/work/{tree.name}/entries.md").splitlines()
        assert held[0] == f"# {tree.name} — entries"
        assert f"Retire 2026-11-17-11: taken in by {tree.name}" in held
        assert factory.landing.retired_ids(_folder(tree)) == ["2026-11-17-11"]
        code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
        assert code == 0 and "merge" in out["done"], out
        register = (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")
        assert "2026-11-17-11" not in register and "A nit the change takes in" not in register
        assert "## [2026-11-17-1] [nit] A nit no change names" in register, "matched whole"
        assert "## [2026-11-17-2] [nit] A nit the Problem only cites" in register, "the Approach only"
        assert "## [2026-11-17-12] [idea] An idea that stays\n" in register
        assert "Paths: README.md\n\n## [2026-11-17-12]" in register, "heading to the next heading"


    def test_the_landings_nits_are_the_ones_sdlc_reads(tmp_path) -> None:

### Call 25

Command:
    head -30 plugins/factory/skills/build/SKILL.md; grep -n "tell\|^#\|context summary\|summar" plugins/factory/skills/build/SKILL.md | head -80; ls plugins/factory/skills/build/
Exit: 0
Output:
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py move *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py amend *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tell *)'
    30:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tell *)'
    36:# Factory build — the supervisor runs a change's agents
    85:## Step 0 — The change and the run (mechanical, no confirmation needed)
    235:## Step 1 — Show it
    238:the run, open with the change's own words, quoted from its `intent.md`, never summarised or
    308:## A seed — opened and built behind the one question
    421:## Step 2 — WAIT for explicit approval
    498:## Step 3 — Run it
    660:   `.sdlc/work/NNN-slug/runs/tell.md` and record them on that line:
    663:   uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tell <NNN> --to <D>
    916:### Words for a running change
    920:them, as they gave them, on one line, to that change's `.sdlc/work/NNN-slug/runs/tell.md`, then
    924:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tell <NNN> --to direction
    936:person as any `decide` does. A refusal from `tell` is reported, and nothing is written. At
    939:## Step 4 — Report it ready to land
    975:## Out of scope
    SKILL.md

### Call 26

Command:
    sed -n 36,100p plugins/factory/skills/build/SKILL.md; sed -n 905,940p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    them, as they gave them, on one line, to that change's `.sdlc/work/NNN-slug/runs/tell.md`, then
    have the script write them into its ledger:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tell <NNN> --to direction
    ```

    It appends `- [x] R<n> (person, direction): <their words>` to `decisions.md` and removes the
    words file. It records the write as the person's, so an agent session running meanwhile is never
    stopped for it. Never `Edit` `decisions.md` for a direction. Say back which change the words are
    for, the `words` the script reports it wrote, exactly, and that they reach its builder at its next builder step (a rework, a fix, an answer, a mend,
    or the `direct` step `verdicts` then names). When their words don't name the change and more than
    one is building, ask which first. Never put the words on a command line, never write words they
    didn't give, and never add your own reading of them. The builder raises a direction that
    contradicts a numbered requirement as a blocking decision, and at Tier 2 one that asks for what no
    requirement covers as a blocking decision offering `add a requirement: …`; each comes to the
    person as any `decide` does. A refusal from `tell` is reported, and nothing is written. At
    `stage: test` write none: point them to `/sdlc-factory:decide`, or to a restart's `yes, <words>`.

    ## Step 4 — Report it ready to land

### Call 27

Command:
    grep -n "^HELD = \|^HELD_RE\|^def find_change\|^def emit\|^def frontmatter\|^def read_ledger" plugins/factory/scripts/factory.py
Exit: 0
Output:
    1317:def frontmatter(text: str) -> dict[str, str]:
    1332:def find_change(root: Path, ident: str) -> tuple[Path | None, str | None]:
    1867:def emit(out: dict, code: int = 0) -> int:
    2156:HELD = Path("runs") / "held.md"
    2157:HELD_RE = re.compile(r"^HELD: (.+?)\s*$")
    3146:def read_ledger(folder: Path) -> list[dict]:
    10313:def frontmatter_ids(text: str, key: str) -> list[str]:

### Call 28

Command:
    grep -ln "^from test_" tests/*.py | head; sed -n 1,60p tests/factory_helpers.py | head -60; grep -n "real_processes\|needs_uv" tests/conftest.py | head
Exit: 0
Output:
    origin: self
    ---

    # 008 — Reopen saved drafts

    ## Problem

    Real prose, not a template.

    ## Outcome

    A reopened draft is there.

    ## Approach

    Keep it.
    """


    def _git(root: Path, *args: str) -> str:

### Call 29

Command:
    echo $SDLC_CPUS && uv run --group dev pytest -q -x tests/test_supervisor.py 2>&1 | tail -5
Exit: 0
Output:
    1
    tests/test_supervisor.py:28: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_supervisor.py::test_instruct_writes_a_line_from_the_words_file
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed in 34.86s

### Call 30

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    s=s.replace('INSTRUCTION_FILE = REPORTS / "instruction.md"','INSTRUCTION_FILE = Path(".sdlc") / "reports" / "instruction.md"',1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_supervisor.py 2>&1 | tail -25
Exit: 0
Output:
    FAILED tests/test_supervisor.py::test_instruct_refuses_and_writes_nothing[bad name]
    FAILED tests/test_supervisor.py::test_instruct_refuses_and_writes_nothing[bad until]
    FAILED tests/test_supervisor.py::test_instruct_refuses_and_writes_nothing[lands closed]
    FAILED tests/test_supervisor.py::test_instruct_refuses_and_writes_nothing[lands unknown]
    FAILED tests/test_supervisor.py::test_instruct_refuses_and_writes_nothing[agent session]
    FAILED tests/test_supervisor.py::test_a_pointer_is_found_or_refused[True-hold]
    FAILED tests/test_supervisor.py::test_a_pointer_is_found_or_refused[True-depends_on]
    FAILED tests/test_supervisor.py::test_a_pointer_is_found_or_refused[True-direction]
    FAILED tests/test_supervisor.py::test_a_pointer_is_found_or_refused[True-after]
    FAILED tests/test_supervisor.py::test_close_appends_and_never_rewrites - asse...
    FAILED tests/test_supervisor.py::test_a_line_closes_when_its_change_lands - a...
    FAILED tests/test_supervisor.py::test_list_prints_open_lines_and_writes_nothing
    FAILED tests/test_supervisor.py::test_start_names_the_lines_about_the_change
    FAILED tests/test_supervisor.py::test_the_seed_start_names_the_lines_about_the_seed
    FAILED tests/test_supervisor.py::test_a_line_changes_nothing_start_decides - ...
    FAILED tests/test_supervisor.py::test_released_names_the_open_lines_on_the_change
    FAILED tests/test_supervisor.py::test_released_survives_a_missing_or_unreadable_ledger[missing]
    FAILED tests/test_supervisor.py::test_released_survives_a_missing_or_unreadable_ledger[unreadable]
    FAILED tests/test_supervisor.py::test_two_writers_never_share_an_id - Asserti...
    23 failed, 8 passed in 41.07s

### Call 31

Command:
    uv run --group dev pytest -q -x tests/test_supervisor.py::test_instruct_writes_a_line_from_the_words_file tests/test_supervisor.py::test_two_writers_never_share_an_id 2>&1 | grep -E "Error|error|assert|refusals" | head -20
Exit: 0
Output:
    >       assert code == 0 and out["id"] == "S1" and out["words"] == WORDS, out
    E       AssertionError: {'refusals': ["instruct is the person's write, never an agent's: SDLC_FACTORY_AGENT_SESSION is set"]}
    E       assert (1 == 0)
    tests/test_supervisor.py:66: AssertionError

### Call 32

Command:
    grep -rn "AGENT_SESSION" tests/conftest.py tests/test_factory_edits.py | head -5
Exit: 0
Output:
    tests/conftest.py:154:    `SDLC_FACTORY_AGENT_SESSION` (`AGENT_SESSION_ENV`), under which `tell` refuses, so a builder
    tests/conftest.py:157:    monkeypatch.delenv("SDLC_FACTORY_AGENT_SESSION", raising=False)

### Call 33

Command:
    sed -n 140,165p tests/conftest.py
Exit: 0
Output:
    def no_machine_hold(monkeypatch) -> None:
        """A test never inherits the weight an agent session holds (355 R7): the factory tells every
        agent it starts `SDLC_MACHINE_HELD`, and a `check` a test runs would count it. A test that
        needs it sets it itself."""
        monkeypatch.delenv("SDLC_MACHINE_HELD", raising=False)


    @pytest.fixture
    def as_the_person(monkeypatch) -> None:
        """A test that runs `tell` as the person, never an agent (426): a factory agent's session sets
        `SDLC_FACTORY_AGENT_SESSION` (`AGENT_SESSION_ENV`), under which `tell` refuses, so a builder
        running the suite would see the person's write refused. Named, never autouse: a test of that
        refusal sets the variable itself and still sees it."""
        monkeypatch.delenv("SDLC_FACTORY_AGENT_SESSION", raising=False)


    def _factory_scripts() -> list[ModuleType]:
        """Every copy of `factory.py` the test modules loaded by path: those with a
        `COMMAND_SLOTS_FROM`, found as `_scripts_that_read_memory()` finds them."""
        return [s for s in _scripts_that_read_memory() if hasattr(s, "COMMAND_SLOTS_FROM")]

### Call 34

Command:
    python3 - <<'EOF'
    p='tests/test_supervisor.py'
    s=open(p).read()
    s=s.replace('''WORDS = "land 288 alone first, then the rest"
    ''','''WORDS = "land 288 alone first, then the rest"

    # Every test here runs `instruct` as the person, never an agent (`as_the_person`, 426).
    pytestmark = pytest.mark.usefixtures("as_the_person")
    ''',1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_supervisor.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -40
Exit: 0
Output:
    E       KeyError: 'instructions'
    E       KeyError: 'instructions'
    E       KeyError: 'instructions'
    E       KeyError: 'instructions'
    E       TypeError: released_by() takes 2 positional arguments but 3 were given
    E       TypeError: released_by() takes 2 positional arguments but 3 were given
    E       AssertionError: ['S1', 'S1', 'S1', 'S1', 'S1', 'S1', ...]
    E       assert ['S1', 'S1', ...1', 'S1', ...] == ['S1', 'S2', ...5', 'S6', ...]
    E
    E         At index 1 diff: 'S1' != 'S2'
    E         Use -v to get more diff
    FAILED tests/test_supervisor.py::test_list_prints_open_lines_and_writes_nothing
    FAILED tests/test_supervisor.py::test_start_names_the_lines_about_the_change
    FAILED tests/test_supervisor.py::test_the_seed_start_names_the_lines_about_the_seed
    FAILED tests/test_supervisor.py::test_a_line_changes_nothing_start_decides - ...
    FAILED tests/test_supervisor.py::test_released_names_the_open_lines_on_the_change
    FAILED tests/test_supervisor.py::test_released_survives_a_missing_or_unreadable_ledger[missing]
    FAILED tests/test_supervisor.py::test_released_survives_a_missing_or_unreadable_ledger[unreadable]
    FAILED tests/test_supervisor.py::test_two_writers_never_share_an_id - Asserti...
    8 failed, 23 passed in 6.87s

### Call 35

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''            if row.get("kind") == "line":
                    highest = max(
                        (int(m.group(1)) for r in rows if (m := INSTRUCTION_ID_RE.match(r["id"]))),
                        default=0,
                    )
                    row = {"kind": "line", "id": f"S{highest + 1}", **row}'''
    new='''            if row.get("kind") == "line":
                    row = {"kind": "line", "id": f"S{_highest_id(text) + 1}", **row}'''
    assert old in s
    s=s.replace(old,new,1)
    old='''def _agent_refusal(what: str)'''
    new='''def _highest_id(text: str) -> int:
        """The highest `S<n>` any row of the ledger's `text` carries, one that won't read in full
        included, so no id is handed out twice; 0 with none."""
        found = 0
        for raw in text.splitlines():
            with suppress(ValueError):
                row = json.loads(raw)
                if isinstance(row, dict) and (m := INSTRUCTION_ID_RE.match(str(row.get("id")))):
                    found = max(found, int(m.group(1)))
        return found


    def _agent_refusal(what: str)'''
    s=s.replace(old,new,1)
    open(p,'w').write(s)
    p='tests/test_supervisor.py'
    s=open(p).read()
    old='''    path = _ledger(root)
        before, mtime = path.read_bytes(), path.stat().st_mtime_ns'''
    new='''    path = _ledger(root)
        (factory._slot_dir(root) / factory.SUPERVISOR_LOCK).unlink()
        before, mtime = path.read_bytes(), path.stat().st_mtime_ns'''
    assert old in s
    s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    grep -n "^from contextlib\|import suppress" plugins/factory/scripts/factory.py | head -2
Exit: 0
Output:
    130:from contextlib import ExitStack, contextmanager, nullcontext, redirect_stderr, suppress

### Call 36

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''    out.update(behind_base(root), warnings=warnings, refusals=[], question=None, preview=None)
        # A `claude` newer'''
    new='''    out.update(behind_base(root), warnings=warnings, refusals=[], question=None, preview=None)
        out["instructions"] = []
        # A `claude` newer'''
    assert old in s
    s=s.replace(old,new,1)
    old='''    out.update(change=folder.name, folder=str(folder), worktree=str(root), tier=tier, stage=stage)
    '''
    new='''    out.update(change=folder.name, folder=str(folder), worktree=str(root), tier=tier, stage=stage)
        # The person's open instructions naming the change (434 R10): read, and never acted on.
        lines, problems = open_instructions(root, out["base"])
        out["instructions"] = instructions_naming(lines, folder.name)
        out["warnings"] += problems
    '''
    assert old in s
    s=s.replace(old,new,1)
    old='''    out.update(refusals=[], question=None, preview=None, waits_on=[], hold=None)
        refusals = out["refusals"]
        spec_draft = folder / SPEC_DRAFT'''
    new='''    out.update(refusals=[], question=None, preview=None, waits_on=[], hold=None)
        # The person's open instructions naming the seed (434 R10): read, and never acted on.
        lines, problems = open_instructions(main, out["base"])
        out["instructions"] = instructions_naming(lines, None, [seed])
        out["warnings"] += problems
        refusals = out["refusals"]
        spec_draft = folder / SPEC_DRAFT'''
    assert old in s
    s=s.replace(old,new,1)
    open(p,'w').write(s)

    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''        try:
                closed["released"] = released_by(main, folder.name)
            except Exception as e:  # noqa: BLE001 - the change has landed: a report never fails it
                closed["released"] = []
                closed["released_problem"] = f"couldn't read the holds it released: {e}"'''
    new='''        problems: list[str] = []
            try:
                closed["released"] = released_by(main, folder.name, problems)
            except Exception as e:  # noqa: BLE001 - the change has landed: a report never fails it
                closed["released"] = []
                problems.insert(0, f"couldn't read the holds it released: {e}")
            if problems:
                closed["released_problem"] = "; ".join(problems)'''
    assert old in s
    s=s.replace(old,new,1)
    old='''def released_by(root: Path, closed: str) -> list[dict]:
        """The holds closing change `closed` released (303 R8), for `land --close`: each open change,
        by name, whose `runs/held.md` names `closed` and has no id still waiting (`dep_states()`),
        as `change` and `approves` (None for a plain or spent hold), and, for an approving one,
        `starts` and `why` from `release_state()` on `start`'s reading of it (`_start_out()`).
        Reads only, and starts nothing: the supervisor waiting on the hold, or the person, starts it."""
        base = factory._base(root)
        found = []'''
    new='''def released_by(root: Path, closed: str, problems: list[str] | None = None) -> list[dict]:
        """The holds closing change `closed` released (303 R8), for `land --close`: each open change,
        by name, whose `runs/held.md` names `closed` and has no id still waiting (`dep_states()`),
        as `change` and `approves` (None for a plain or spent hold), and, for an approving one,
        `starts` and `why` from `release_state()` on `start`'s reading of it (`_start_out()`); and
        `instructions`, the person's open lines in the supervisor ledger naming it (434 R11), each
        problem reading that ledger added to `problems`. Reads only, and starts nothing: the
        supervisor waiting on the hold, or the person, starts it."""
        base = factory._base(root)
        lines, said = factory.open_instructions(root, base)
        if problems is not None:
            problems += said
        found = []'''
    assert old in s
    s=s.replace(old,new,1)
    old='''        item: dict = {"change": name, "approves": approves}'''
    new='''        item: dict = {"change": name, "approves": approves,
                          "instructions": factory.instructions_naming(lines, name)}  # fmt: skip'''
    assert old in s
    s=s.replace(old,new,1)
    old='''        committed = mine.get("pre") or _landing_commit(tree, name) is not None'''
    new='''        committed = _landing_commit(tree, name) is not None'''
    assert old in s
    s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_supervisor.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -30
Exit: 0
Output:
    31 passed in 7.46s

### Call 37

Command:
    sed -n 345,376p scripts/factory_records.py
Exit: 0
Output:
        except OSError:
            return None
        for line in text.splitlines():
            if m := HELD_RE.match(line):
                return [i.strip() for i in m.group(1).split(",") if i.strip()]
        return None


    def held_approves(folder: Path) -> str | None:
        """What an unspent hold approves (303 R9): `build` or `spec`, from its `APPROVES:` line, or
        None for a plain hold, one with no `HELD:` line, or one `hold --release` spent. A copy of
        `factory.py`'s, pinned. Never raises."""
        try:
            text = (folder / HELD).read_text(encoding="utf-8", errors="replace")
        except OSError:
            return None
        lines = text.splitlines()
        if not any(HELD_RE.match(x) for x in lines) or any(RELEASED_RE.match(x) for x in lines):
            return None
        return next((m.group(1) for m in map(APPROVES_RE.match, lines) if m), None)

### Call 38

Command:
    sed -n 1000,1020p scripts/sdlc.py; grep -n "def _change_record" -A12 scripts/sdlc.py | grep -n "branch\|\"id\"" | head; grep -n "def ready_to_close\|def held_by_rebase" scripts/sdlc.py
Exit: 0
Output:
    def git_common_dir(root: Path) -> Path | None:
        """`root`'s git common dir, absolute, the one place this script asks git for it; None outside
        git. Kept in `_COMMON_DIRS` once read."""
        key = root.resolve()
        if key in _COMMON_DIRS:
            return _COMMON_DIRS[key]
        out = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
        if not out:
            return None
        _COMMON_DIRS[key] = Path(out)
        return _COMMON_DIRS[key]


    def main_root(root: Path) -> Path:
        """The main checkout, whichever worktree `root` is. Its git dir is the common one, so the
        parent of the common dir (`git_common_dir()`) is the same answer from the main checkout and
    6:7994-    rec: dict = {"id": m.group(1), "slug": m.group(2), "name": name, "title": "", "tier": None}
    6258:def ready_to_close(root: Path) -> list[dict]:
    6279:def held_by_rebase(root: Path) -> list[dict]:

### Call 39

Command:
    grep -rn "cli_status\|\"status\", \"--json\"\|status --json" tests/*.py | head -8; grep -n "def test_.*state\b\|def _board\|board.state(\|def _host\|^def _repo" tests/test_board.py | head
Exit: 0
Output:
    tests/test_autopilot.py:521:    """`sdlc.py` as the factory runs it, stood in for: `config` and `status --json` answered, every
    tests/test_autopilot.py:529:        if args[:2] == ["status", "--json"]:
    tests/test_autopilot.py:858:        if args[:2] == ["status", "--json"]:
    tests/test_autopilot.py:2068:    """R10 through the real `sdlc.py` (no stand-in for `_sdlc`): `status --json` gives `next_up`'s
    tests/test_autopilot.py:2376:    """R1 through the real `sdlc.py`: `status --json` gives `direction`, its open goals and
    tests/test_autopilot.py:2381:    code, data, said = factory._sdlc(["status", "--json"], root)
    tests/test_autopilot.py:2388:    code, data, said = factory._sdlc(["status", "--json"], root)
    tests/test_autopilot.py:2418:    """253: `status --json` gives `outcomes`, the product doc's open outcome ids in its order,
    130:    return {c["change"]: c for c in board.state(root)["changes"]}
    719:    main_st, tree_st, other_st = board.state(repo), board.state(tree), board.state(other)
    1276:    board.state(repo)
    1277:    board.state(repo)
    1280:    board.state(repo)
    1909:def test_the_board_fixture_shows_every_card_state(tmp_path: Path, monkeypatch) -> None:
    1919:    st = board.state(repo)
    2770:    board.state(repo)
    2773:    board.state(repo)
    3162:def test_hand_and_factory_changes_share_a_column_per_state(repo, state) -> None:

### Call 40

Command:
    sed -n 1,130p tests/test_board.py | grep -v "^$" | head -110; grep -n "def run\b\|def run(\|def _status\|print_status" tests/test_sdlc.py | head
Exit: 0
Output:
               "VERDICT: CHANGES\n- CHANGE: src/a.py:1: a\n- CHANGE: src/a.py:2: b\n")  # fmt: skip
        _write(three / "reviews" / "round-1" / "test.md", "VERDICT: PASS\n")
        _write(three / "reviews" / "round-1" / "verified.md",
               "- KEPT: code: src/a.py:1: a\n- DROPPED: code: src/a.py:2: b — not so\n")  # fmt: skip
        _write(three / "reviews" / "round-2" / "code.md", "VERDICT: PASS\n")
        _write(three / "decision.md", "DECISION: READY\n\nIt does what the spec says.\n")
        _write(three / "decisions.md", "# Decisions\n\n"
               "- [x] D1 (code round 1, default): CSV or JSON → decided: CSV\n"
               "- [ ] D2 (builder round 2, default): keep the old flag\n")  # fmt: skip
        four = _change(root, "004-draft-purge", 1, "build", "Draft purge")
        _write(four / "runs" / "builder.sessions", "s-2\n")
        _write(four / "reviews" / "round-1" / "code.md", "Looks fine to me.\n")
        _write(four / "decisions.md", "- [ ] D1 (code round 1, blocking): purge after 30 or 90 days?\n")
        _change(root, "005-old-thing", 1, "shipped", "Old thing")
        return root
    def _cards(root: Path) -> dict[str, dict]:
        return {c["change"]: c for c in board.state(root)["changes"]}
    703:    sdlc.print_status(a)
    1956:    sdlc.print_status(a)
    3652:def _status_text(root: Path, capsys, monkeypatch) -> str:

### Call 41

Command:
    sed -n 3645,3675p tests/test_sdlc.py; grep -n "def _main_or_run\|def main(" scripts/sdlc.py | head -3
Exit: 0
Output:
        return capsys.readouterr().out


    def test_status_names_what_a_held_change_waits_on(tmp_path: Path, capsys, monkeypatch) -> None:
        """291 R12: an open change waiting on another gets `· waits on`; a held one at `plan` also
        the `→` line naming the wait, then the build, and, once nothing waits, the build alone; it
        stays in Planned, never Needs you."""
        root = _repo(tmp_path)
        _waiting_change(root, "288-open-one", "build")
        _waiting_change(root, "008-reopen-drafts", "plan", "[288]", held=True)
        _waiting_change(root, "009-other-drafts", "build", "[288]")
        out = _status_text(root, capsys, monkeypatch)
        planned = out.split("■ Planned", 1)[1].split("■ Designing", 1)[0]
        assert "008  T1 plan" in planned and "· waits on 288" in planned, out
        assert "→ waits on 288 to land, then /sdlc-factory:build 008" in planned, out
        building = out.split("■ Building", 1)[1].split("■ Ready", 1)[0]
        line = next(ln for ln in building.splitlines() if "009  T1" in ln)
        assert "· waits on 288" in line and "/sdlc-factory:build 009" not in building, out
        assert "needs you" not in planned
    13122:def main() -> int:

### Call 42

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    old='''def machine_use(home: Path, trunk: str | None = None) -> dict:'''
    new='''def instructions(
        home: Path, trunk: str | None, open_names: list[str]
    ) -> tuple[list[dict], list[str]]:
        """The person's open instructions about the factory's queue (434 R8), as `status` and the
        board show them: each open line of the supervisor ledger in the git common dir, its `id`,
        `at`, `words`, `names`, `until`, `points` and `stale` (a `lands:` change neither among
        `open_names` nor closed on `trunk`), read through `factory_records.py`'s copies; and the
        problems of reading it. Read-only: no lock is opened and nothing is written. Empty outside
        git or with no ledger."""
        common = git_common_dir(home)
        if not common:
            return [], []
        try:
            text = (common / factory_records.SUPERVISOR_LEDGER).read_text(encoding="utf-8")
        except FileNotFoundError:
            return [], []
        except (OSError, UnicodeDecodeError) as e:
            return [], [f"couldn't read the supervisor ledger: {e}"]
        rows, problems = factory_records.read_instructions(text)
        closed = [r["name"] for r in closed_changes(home, None, trunk, read=False)]
        keys = ("id", "at", "words", "names", "until", "points", "stale")
        lines = [
            {k: s[k] for k in keys}
            for s in factory_records.instruction_state(rows, closed, open_names)
            if s["open"]
        ]
        return lines, [f"the supervisor ledger: {p}" for p in problems]


    def instruction_line(line: dict) -> str:
        """One open instruction as `status` prints it: id, words, what it names, its condition and
        any pointer."""
        points = "".join(f"  → {p}" for p in line["points"])
        stale = "  (stale: its change is gone: instruct --close it)" if line["stale"] else ""
        return (f"    {line['id']}  {line['words']}  · names {', '.join(line['names'])}"
                f"  · until {line['until']}{points}{stale}")  # fmt: skip


    def machine_use(home: Path, trunk: str | None = None) -> dict:'''
    assert old in s
    s=s.replace(old,new,1)

    old='''        for w in nxt["warnings"]:
                print(f"    ⚠  {w}")

        # Nudges, not gates'''
    new='''        for w in nxt["warnings"]:
                print(f"    ⚠  {w}")

        # The person's open instructions about the queue (434 R8): standing notes the supervisor
        # keeps, never a step waiting on the person, so a section of their own, not Needs you.
        if a.get("instructions") or a.get("instruction_problems"):
            print(f"\\n■ Your instructions: {len(a.get('instructions') or [])}")
            for line in a.get("instructions") or []:
                print(instruction_line(line))
            for p in a.get("instruction_problems") or []:
                print(f"    ⚠  {p}")

        # Nudges, not gates'''
    assert old in s
    s=s.replace(old,new,1)

    old='''        print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"],
                                          "seeds": found["seeds"]},
                              "direction": direction_open(home, cfg),
                              "outcomes": outcomes}))  # fmt: skip'''
    new='''        # And the person's open instructions about the queue (434 R8).
            alive = _alive(a, ready_to_close(root) + held_by_rebase(home))
            lines, _ = instructions(home, cfg["git"]["base"], alive)
            print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"],
                                          "seeds": found["seeds"]},
                              "direction": direction_open(home, cfg),
                              "outcomes": outcomes, "instructions": lines}))  # fmt: skip'''
    assert old in s
    s=s.replace(old,new,1)

    old='''    alive = [f"{r['id']}-{r['slug']}" for r in a["open"]] + [
            r["branch"] for r in a["ready"] if r["kind"] != "dropped"
        ]
        for rec in a["open"]:'''
    new='''    alive = _alive(a, a["ready"])
        for rec in a["open"]:'''
    assert old in s
    s=s.replace(old,new,1)

    old='''    a["gate_queue"] = gate_queue(home)
        a["machine"] = machine_use(home, cfg["git"]["base"])
        print_status(a)'''
    new='''    a["gate_queue"] = gate_queue(home)
        a["machine"] = machine_use(home, cfg["git"]["base"])
        a["instructions"], a["instruction_problems"] = instructions(home, a["trunk"], alive)
        print_status(a)'''
    assert old in s
    s=s.replace(old,new,1)

    old='''@command(
        "status",
        "what's open, at what stage (the default)",'''
    new='''def _alive(a: dict, ready: list[dict]) -> list[str]:
        """Every change still open by name: `analyze()`'s open ones and those in `ready` but dropped."""
        return [f"{r['id']}-{r['slug']}" for r in a["open"]] + [
            r["branch"] for r in ready if r["kind"] != "dropped"
        ]


    @command(
        "status",
        "what's open, at what stage (the default)",'''
    assert old in s
    s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_status.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -30
Exit: 0
Output:
    2 passed in 0.72s

### Call 43

Command:
    sed -i '' 's/help="Next up'"'"'s ranked items and each seed'"'"'s standing (seeds) as JSON",/help="Next up'"'"'s ranked items, each seed'"'"'s standing (seeds) and the open instructions as JSON",/' scripts/sdlc.py; grep -n "open instructions as JSON" scripts/sdlc.py; ls scripts/board* scripts/*.html scripts/board/ 2>/dev/null; grep -n "gate_queue\|seed_drafts" scripts/board.py | head -20
Exit: 0
Output:
    13019:        help="Next up's ranked items, each seed's standing (seeds) and the open instructions as JSON",
    scripts/board.html
    scripts/board.html
    scripts/board.py
    35:opened read-only, never created, and the lock tried only when the state exists. `gate_queue` is
    37:(`sdlc.gate_queue()`): each ticket lock opened read-only, and no ticket made or removed (309).
    39:ranked again (`register()`), and `seed_drafts` each seed group `/sdlc-factory:build <register id>`
    41:`factory_records.seed_drafts()`: a card the page puts in Designing, never a change, and never a
    162:    queue = sdlc.gate_queue(home)
    168:        "seed_drafts": sdlc.factory_records.seed_drafts(home, now),
    169:        "gate_queue": queue, "machine": sdlc.machine_use(home, trunk),
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 44

Command:
    git status --short && sed -n 13014,13022p scripts/sdlc.py && grep -n "gate_queue\|function band\|machine" scripts/board.html | head -30
Exit: 0
Output:
            "--json",
            action="store_true",
            help="Next up's ranked items, each seed's standing (seeds) and the open instructions as JSON",
        ),
    )
    def cli_status(root: Path, home: Path, args) -> int:
    467:      ? `${role}: unrun, its commands were refused for the machine's room` : `${role}: ${v.verdict}`;
    619:    // A step of the change waiting for the machine's slots (359 R8), by either tool.
    620:    machineWait(c.machine_wait),
    736:// Why a step waits for the machine (359), in the words `status` says (`sdlc.py`'s `CAUSE_WORDS`).
    739:// A card's wait for the machine (359 R8), from `c.machine_wait` alone: its place in the gate
    741:function machineWait(w) {
    743:  return h("div", { class: "meta machine-wait" },
    744:    `waiting for the machine: place ${w.place} · ${w.kind} · ${dur(w.waited)} · ${CAUSE_WORDS[w.cause] || CAUSE_WORDS.unknown}`);
    747:// The band's line (359 R8), from `st.machine` alone: the slots the live holds take out of the
    750:function machineLine(m) {
    761:// The gate queue's strip (309, 355), from `st.gate_queue` and `st.machine` alone: the pool in use
    762:// (359), while any of it is or any step waits, then each step waiting for the machine's slots in
    767:  const line = m && (m.used || waiting) ? machineLine(m) : null;
    795:  const strip = gateQueue(st.gate_queue, st.machine);

### Call 45

Command:
    sed -n 755,830p scripts/board.html; grep -n "function h(" -A15 scripts/board.html | head -25; grep -n "gate-queue\|\.gate" scripts/board.html | head
Exit: 0
Output:
    274-  }
    275-  for (const c of children.flat()) {
    276-    if (c === null || c === undefined || c === false) continue;
    277-    el.append(c instanceof Node ? c : document.createTextNode(String(c)));
    278-  }
    279-  return el;
    280-}
    281-
    282-// ---- markdown: a change's .md file, as the drawer shows it. Every node is made by h(), its text
    283-// a text node: a tag in the file shows as the text it is, and a link is followed only to the web
    73:.badge.gate-green { color: var(--accent); }
    74:.badge.gate-red { color: var(--stop); }
    75:.gate-ran { font-size: 11px; color: var(--muted); overflow-wrap: anywhere; }
    229:<div id="gate-queue" class="queue-strip" aria-label="Gate queue" hidden></div>
    606:      c.gate && c.gate.current ? h("span", { class: c.gate.verdict === "PASS" ? "badge gate-green" : "badge gate-red" },
    607:        c.gate.verdict === "PASS" ? "gate green" : "gate red") : null,
    609:      c.gate && c.gate.current && c.gate.command ? h("span", { class: "gate-ran" },
    610:        `${c.gate.command}: ${c.gate.summary ? c.gate.summary + ", " : ""}exit ${c.gate.exit}`) : null,
    761:// The gate queue's strip (309, 355), from `st.gate_queue` and `st.machine` alone: the pool in use
    795:  const strip = gateQueue(st.gate_queue, st.machine);

### Call 46

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    s=s.replace('''        help="Next up's ranked items, each seed's standing (seeds) and the open instructions as JSON",''','''        help="Next up's ranked items, each seed's standing and the open instructions as JSON",''',1)
    open(p,'w').write(s)
    p='scripts/board.html'
    s=open(p).read()
    old='''<div id="gate-queue" class="queue-strip" aria-label="Gate queue" hidden></div>'''
    new=old+'''\n<div id="instructions" class="queue-strip" aria-label="Your instructions" hidden></div>'''
    assert old in s; s=s.replace(old,new,1)
    old='''let last = "";
    let lastBand = "";
    let lastQueue = "";'''
    new='''// The person's open instructions about the queue (434 R9), from `st.instructions` alone: each
    // line's id, words, what it names, its condition and any pointer. Every node by h().
    function instructionsBand(lines) {
      if (!lines || !lines.length) return null;
      return h("div", { class: "queue-strip" }, h("strong", {}, `your instructions: ${lines.length}`),
        ...lines.map((i) => h("span", {},
          `${i.id} · ${i.words} · names ${i.names.join(", ")} · until ${i.until}${(i.points || []).map((p) => ` → ${p}`).join("")}${i.stale ? " · stale" : ""}`)));
    }

    let last = "";
    let lastBand = "";
    let lastQueue = "";
    let lastInstructions = "";'''
    assert old in s; s=s.replace(old,new,1)
    old='''  // The register's count, and its view while it is open, follow every poll.'''
    new='''  const told = instructionsBand(st.instructions);
      const toldSaid = told ? told.textContent : "";
      if (toldSaid !== lastInstructions) {
        lastInstructions = toldSaid;
        $("instructions").replaceChildren(...(told ? told.childNodes : []));
        $("instructions").hidden = !told;
      }
      // The register's count, and its view while it is open, follow every poll.'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    p='scripts/board.py'
    s=open(p).read()
    old='''        "gate_queue": queue, "machine": sdlc.machine_use(home, trunk),
        }  # fmt: skip'''
    new='''        "gate_queue": queue, "machine": sdlc.machine_use(home, trunk),
            # The person's open instructions about the queue (434 R9), as `status` reads them.
            "instructions": sdlc.instructions(home, trunk, _open_names(changes))[0],
        }  # fmt: skip


    def _open_names(changes: list[dict]) -> list[str]:
        """The cards' changes still open: every one but a dropped one."""
        return [c["change"] for c in changes if c.get("stage") != "dropped"]'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    grep -n '"stage"' scripts/board.py | head -5; sed -n 30,45p scripts/board.py
Exit: 0
Output:
    196:    alive = [c["change"] for c in changes if c["stage"] != "dropped"]
    435:        "stage": None, "title": "", "artifacts": [], "open_questions": 0, "depends_on": [],
    448:        "tier": rec["tier"], "stage": rec["stage"], "serves": rec["serves"],
    467:    if entry["mode"] == "manual" or rec["stage"] == "test":
    open change's own folder, and `/autopilot` only the current autopilot run's `escalations.md` or
    `summary.md`, for a run id that is a stamp. A change `/sdlc:ship` works on carries `shipping`,
    its marker's step (`sdlc.shipping_of()`), which keeps it under Landing until ship asks its
    question. While `/sdlc-factory:autopilot` has run, `autopilot` is its band (`autopilot_band()`):
    its state and run lock in the git common dir, read through `sdlc.factory_records`'s copies,
    opened read-only, never created, and the lock tried only when the state exists. `gate_queue` is
    the gates waiting for a slot, in the order a freed slot goes to them, as `status` lists them
    (`sdlc.gate_queue()`): each ticket lock opened read-only, and no ticket made or removed (309).
    `register` is the register as `status` ranks it, one `sdlc.next_up()` call reshaped and never
    ranked again (`register()`), and `seed_drafts` each seed group `/sdlc-factory:build <register id>`
    is drafting before any change exists, read from its folder under `.sdlc/reports/seeds/` by
    `factory_records.seed_drafts()`: a card the page puts in Designing, never a change, and never a
    file `/file` serves.
    `/state.json` names its repo by `repo_id`, a hash of the main checkout's path, never the path, so
    a second `board` on a taken port calls the board there its own only when the ids match; another
    repo's, or one too old to say, is a refusal.

### Call 47

Command:
    python3 - <<'EOF'
    p='scripts/board.py'
    s=open(p).read()
    old='''`factory_records.seed_drafts()`: a card the page puts in Designing, never a change, and never a
    file `/file` serves.
    '''
    new='''`factory_records.seed_drafts()`: a card the page puts in Designing, never a change, and never a
    file `/file` serves. `instructions` is the person's open instructions about the queue, as `status`
    lists them (`sdlc.instructions()`, 434): the supervisor ledger read, never locked or written.
    '''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    grep -n "seed_drafts\b" tests/test_board.py | head -5; grep -n "def test_.*register\b\|def test_the_state_" tests/test_board.py | head
Exit: 0
Output:
    629:    assert len(json.loads(_get(url + "/state.json")[1])["seed_drafts"]) == 1
    678:    assert st["register"]["count"] == 5 and len(st["seed_drafts"]) == 2
    1925:    assert [(d["seed"], d["state"]) for d in st["seed_drafts"]] == [("2026-11-20-1", "specifying")]
    4395:    return {d["seed"]: d for d in board.state(root)["seed_drafts"]}
    4410:        return {d["seed"]: d for d in st["seed_drafts"]}

### Call 48

Command:
    cat >> tests/test_board.py <<'EOF'


    def test_the_state_lists_the_persons_open_instructions(repo: Path) -> None:
        """434 R9: `state()`'s `instructions` lists the supervisor ledger's open lines as `status`
        does, and leaves out one the person closed and one its change's landing closed; the page
        builds the band with `h()`, and the ledger is never written."""
        _git(repo, "add", "-A")
        _git(repo, "commit", "-q", "-m", "changes")
        _git(repo, "commit", "-q", "--allow-empty", "-m", "Close 290-open-two")

        def line(ident: str, until: str) -> dict:
            return {"kind": "line", "id": ident, "at": "2026-12-18T01:00:00Z", "by": "person",
                    "words": f"words {ident}", "names": ["002"], "until": until, "points": []}  # fmt: skip

        rows = [line("S1", "said"), line("S2", "said"), line("S3", "lands:290"),
                line("S4", "lands:003"),
                {"kind": "close", "id": "S2", "at": "2026-12-18T02:00:00Z", "by": "person",
                 "why": "said"}]  # fmt: skip
        ledger = repo / ".git" / "sdlc-factory-supervisor.jsonl"
        ledger.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
        before = ledger.read_bytes()
        st = board.state(repo)
        assert [(i["id"], i["stale"]) for i in st["instructions"]] == [("S1", False), ("S4", False)]
        assert st["instructions"][0]["words"] == "words S1"
        assert ledger.read_bytes() == before
        assert not (repo / ".git" / "sdlc-factory-supervisor.lock").exists()
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        band = page.split("function instructionsBand", 1)[1].split("\n}\n", 1)[0]
        assert "h(" in band and "innerHTML" not in band
        ledger.unlink()
        assert board.state(repo)["instructions"] == []
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "instructions or html or innerHTML or textContent" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -20
Exit: 0
Output:
    2 passed, 532 deselected in 1.49s

### Call 49

Command:
    python3 - <<'EOF'
    p='tests/test_modules.py'
    s=open(p).read()
    old='''    "UNRUN", "UNRUN_FORGED", "UNRUN_CHANGED", "read_unrun", "ever_vouched_in",
    }  # fmt: skip'''
    new='''    "UNRUN", "UNRUN_FORGED", "UNRUN_CHANGED", "read_unrun", "ever_vouched_in",
        # 434: the person's instructions about the queue, for status and the board.
        "SUPERVISOR_LEDGER", "UNTIL_RE", "INSTRUCTION_LINE_KEYS", "INSTRUCTION_ID_RE",
        "read_instructions", "instruction_state", "_names_closed",
    }  # fmt: skip'''
    assert old in s; s=s.replace(old,new,1)
    old='''    "autopilot.md", "ready-waits.jsonl", "sdlc-factory-trains",
    )  # fmt: skip'''
    new='''    "autopilot.md", "ready-waits.jsonl", "sdlc-factory-trains", "sdlc-factory-supervisor",
    )  # fmt: skip'''
    assert old in s; s=s.replace(old,new,1)
    old='''def _comparable(value) -> bool:'''
    new='''# 434 R13: ledger texts the two readers must agree on: a good line and close, a landed line, a
    # stale one, a garbled row, a row missing a field, and a close of a line it never names.
    INSTRUCTION_TEXTS = [
        "",
        "not json\\n[1]\\n" + json.dumps({"kind": "line", "id": "S1"}) + "\\n",
        "".join(json.dumps(r) + "\\n" for r in [
            {"kind": "line", "id": "S1", "at": "a", "by": "person", "words": "w", "names": ["8"],
             "until": "said", "points": ["hold:8"]},
            {"kind": "line", "id": "S2", "at": "a", "by": "person", "words": "x", "names": ["9"],
             "until": "lands:290", "points": []},
            {"kind": "line", "id": "S3", "at": "a", "by": "person", "words": "y", "names": ["9"],
             "until": "lands:777", "points": []},
            {"kind": "close", "id": "S1", "at": "b", "by": "person", "why": "said"},
            {"kind": "close", "id": "S9", "at": "b", "by": "person", "why": "said"},
            {"kind": "other", "id": "S4"},
        ]),
    ]  # fmt: skip


    @pytest.mark.portable
    @pytest.mark.parametrize("text", INSTRUCTION_TEXTS)
    def test_the_instruction_readers_are_the_factorys(text) -> None:
        """434 R13: the module's reading of the supervisor ledger, and each line's state from the
        closed and open changes, are `factory.py`'s, with or without the open names."""
        records = _load("factory_records_instructions_pin", RECORDS_PY)
        factory = _load("factory_instructions_pin_theirs", FACTORY_PY)
        assert records.read_instructions(text) == factory.read_instructions(text)
        rows, _ = records.read_instructions(text)
        closed = ["290-open-two", "100-other"]
        for opened in (None, ["008-reopen-drafts"], []):
            theirs = factory.instruction_state(rows, closed, opened)
            assert records.instruction_state(rows, closed, opened) == theirs, opened
        assert {"SUPERVISOR_LEDGER", "UNTIL_RE"} <= set(vars(records)) & set(vars(factory))


    def _comparable(value) -> bool:'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    grep -n "^import json\|^import pytest" tests/test_modules.py; uv run --group dev pytest -q tests/test_modules.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -20
Exit: 0
Output:
    11:import json
    16:import pytest
    152 passed in 21.70s

### Call 50

Command:
    grep -n "^def _stack\|^def _ready\|^def _repo\|^needs_uv\|^def _hook" -A6 tests/test_land.py | head -50
Exit: 0
Output:
    456-    """A change made by `sdlc.py new`, built (its README's first line), at `stage: test` with the
    457-    approver's READY and its proposed impact, as a factory run leaves one: with `reviewed`, one
    458-    build round, snapshotted, that every reviewer at the full depth passed."""
    459-    code, _, said = factory._sdlc(["new", slug, "--tier", "1", "--worktree"], root)
    --
    1540:def _hook(root: Path, says: str | None) -> None:
    1541-    """A `commit-msg` hook in the scratch repo, shared by its worktrees, that prints `says` and
    1542-    refuses every commit; None removes it."""
    1543-    hook = Path(_git(root, "rev-parse", "--git-common-dir"))
    1544-    hook = (hook if hook.is_absolute() else root / hook) / "hooks" / "commit-msg"
    1545-    if says is None:
    1546-        hook.unlink()
    --
    3881:def _stack(root: Path, tree: Path, capsys, by: str = "auto") -> dict:
    3882-    """The change landed and stacked on the base through a train of one, as the skill does it:
    3883-    `land --by` (committed), then the stack the reading names. Returns the stack's output, state
    3884-    `stacked` with its round when the base moved, else the reading, `next: close`."""
    3885-    num = tree.name.split("-")[0]
    3886-    code, out = _run(capsys, factory.landing.cmd_land, tree, num, by)
    3887-    assert (code, out["state"]) == (0, "committed"), out

### Call 51

Command:
    cat >> tests/test_land.py <<'EOF'


    @needs_uv
    @pytest.mark.parametrize("ledger", ["missing", "unreadable"])
    def test_land_close_reports_released_whatever_the_supervisor_ledger(
        tmp_path, capsys, ledger
    ) -> None:
        """434 R11: `land --close` still reports `released` with no supervisor ledger, and with one it
        can't read, then with a `released_problem` naming it: the change has landed."""
        root = _repo(tmp_path)
        tree = _ready(root, "told", "told's one")
        common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
        if ledger == "unreadable":
            (common / factory.SUPERVISOR_LEDGER).mkdir()
        _stack(root, tree, capsys, "person")
        code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
        assert code == 0 and out["released"] == [], out
        if ledger == "missing":
            assert "released_problem" not in out, out
        else:
            assert factory.SUPERVISOR_LEDGER in out["released_problem"], out
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "supervisor_ledger" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -20
Exit: 0
Output:
    2 passed, 278 deselected in 3.58s

### Call 52

Command:
    grep -n "released\|^#\|factory.py hold\|allowed-tools" plugins/factory/skills/land/SKILL.md | head -60; ls plugins/factory/skills/land/
Exit: 0
Output:
    5:allowed-tools:
    17:# Factory land — ship and close a batch of ready changes
    45:## Step 0 — The batch (mechanical, no confirmation needed)
    87:## Step 1 — Show it
    148:## Step 2 — WAIT for explicit approval
    185:## Step 3 — The train, unattended
    346:### Resuming
    393:## Step 4 — Report and stop
    407:Then each hold the landing released, from the loop's `released`, naming the change: each open
    413:## Out of scope
    SKILL.md

### Call 53

Command:
    sed -n 1,60p plugins/factory/skills/land/SKILL.md; sed -n 340,415p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    and the base branch moved. When `ungated` is set, say that no gate ran and why, in its words. Then each change: landed (its `Close` commit and where it was
    archived), ejected (why, in the script's words; whether the loop made it on a gate fault, its
    `cause` `gate`, with its undo, or the person resumed past it; and what the person does next: for
    changes its landing review kept, `/sdlc-factory:land <NNN>`, answered `yes, with a change`, which
    offers them as the fix; otherwise `/sdlc-factory:land <NNN>` once fixed, and `/sdlc:ship <NNN>`
    from its worktree only where the reason says `ship it by hand`), put back by a stop,
    excluded, or not reached. For a landed change, each acceptance check and its result (and again as stacked), the
    cases' score or why they were skipped (run before any stack), each undone item's disposition and
    where it went (the seed's id, in the register once it closed), and each decision confirmed. Say
    what was pushed, or that nothing was, and that nothing was tagged.

    Then each hold the landing released, from the loop's `released`, naming the change: each open
    change held on one that closed here, with nothing left to wait on. A plain hold (`approves`
    null): `/sdlc-factory:build NNN` asks. An approving hold whose `starts` is true: its run starts
    in the supervisor session waiting on it, or with `/sdlc-factory:build NNN` and no question. One
    whose `starts` is false: each of its `why`, and that `/sdlc-factory:build NNN` asks.

    ## Out of scope

    - A change built by hand: `/sdlc:ship` and `/sdlc:close`.

### Call 54

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/land/SKILL.md'
    s=open(p).read()
    rule='''  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train *)'
    '''
    assert rule in s
    s=s.replace(rule, rule+'''  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct *)'
    ''',1)
    old='''uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train && \\
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py land-check <NNN…>
    ```
    '''
    new='''uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train && \\
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py land-check <NNN…> && \\
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --list
    ```

    `instruct --list` reads the person's open instructions about the queue (*land 430 alone first*),
    from the supervisor ledger in the git common dir: each line's `id`, `words`, the change numbers
    and seed ids it `names`, its `until` and its `points`. Run it again after a context summary, and
    before a step on a change or seed a line names, then act on what it shows: a line naming a change
    in the batch is shown with that change in Step 1, in the person's words. It records and never
    acts: a line that should stop a run does it through a hold, never through the ledger itself.
    '''
    assert old in s; s=s.replace(old,new,1)
    old='''whose `starts` is false: each of its `why`, and that `/sdlc-factory:build NNN` asks.
    '''
    new='''whose `starts` is false: each of its `why`, and that `/sdlc-factory:build NNN` asks. When an
    item's `instructions` names a line, show its `id` and `words` with the released change before
    saying it may start: it is what the person said about that change. A `released_problem` is said
    as it is worded.
    '''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)

    p='plugins/factory/skills/build/SKILL.md'
    s=open(p).read()
    rule='''  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tell *)'
    '''
    assert rule in s
    s=s.replace(rule, rule+'''  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct *)'
    ''',1)
    old='''**Given register ids rather than a change**, skip Steps 0 and 1:'''
    new='''**What the person said about the queue is in the repo, not this session's memory.** After a
    context summary, and before a step on a change or seed, read the open lines of the supervisor
    ledger (*Words about the queue*, below) with `instruct --list`, and act on what they say: a hold
    through `hold`, never through the ledger itself. `start`'s `instructions` gives the lines naming
    the change it reads.

    **Given register ids rather than a change**, skip Steps 0 and 1:'''
    assert old in s; s=s.replace(old,new,1)
    old='''`stage: test` write none: point them to `/sdlc-factory:decide`, or to a restart's `yes, <words>`.
    '''
    new='''`stage: test` write none: point them to `/sdlc-factory:decide`, or to a restart's `yes, <words>`.

    ### Words about the queue

    When the person tells you something about the queue rather than one running change (*hold 431
    until we've read 430's design*, *land 430 alone first*, *seed 2026-12-18-3 waits for 430*), it is
    an instruction, and it goes in the supervisor ledger, in the git common dir, where it outlives
    this session's context. Record the mechanism first where one carries its effect: a hold through
    `hold` (the hold path above), a direction through `tell`, a seed's wait as an `After:` line
    through the register's skills. Then `Write` their words, as they gave them, on one line, to
    `.sdlc/reports/instruction.md` in the main checkout, and run:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --names <ids> --until <condition> --points <pointer>
    ```

    `--names` is the change numbers and seed ids it names, comma-separated; `--until` is
    `lands:<NNN>`, an open change whose landing ends it, or `said`, until the person says so;
    `--points` (repeatable, or left out) is the mechanism you recorded it by: `hold:<NNN>`,
    `depends_on:<NNN>`, `direction:<NNN>/R<n>` or `after:<seed id>`. It appends a line with the next
    `S<n>` and removes the words file. Say back the `id` and the `words` it reports, exactly. Never
    put the words on a command line, never write words they didn't give, and never edit the ledger.
    A refusal is reported, and nothing is written. When the person says a line is done:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --close <S<n>>
    ```

    Read the open lines with:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --list
    ```

    A `stale` line names a `lands:` change that was dropped: ask the person whether to close it.
    '''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_skills.py tests/test_holding.py -k "skill or land or build" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -20
Exit: 0
Output:
    E       assert ['Bash(uv run....py train *)'] == ['Bash(uv run....py train *)']
    E
    E         At index 1 diff: 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct *)' != 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py land-check *)'
    E         Left contains one more item: 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train *)'
    E         Use -v to get more diff
    FAILED tests/test_skills.py::test_land_runs_the_train_unattended - assert ['B...
    1 failed, 550 passed, 75 deselected in 3.46s

### Call 55

Command:
    grep -n "def test_land_runs_the_train_unattended" -A30 tests/test_skills.py | grep -n "rules\|==\|land-check" | head
Exit: 0
Output:
    4:1961-    `train --run` in the background; its rules are cut to the four commands it runs itself, and it
    8:1965-    assert sorted(_bash_rules(BY_ID["sdlc-factory:land"])) == sorted(
    9:1966-        f"{prefix}{cmd} *)" for cmd in ("config", "sdlc-path", "land-check", "train")

### Call 56

Command:
    sed -n 1955,1970p tests/test_skills.py
Exit: 0
Output:
        assert "The words never go on the command line, only their id" in flat


    def test_land_runs_the_train_unattended() -> None:
        """147 R11, R12: after its question, the land skill runs each change's `accept` and `cases`
        behind the harness's prompt (named, never in a rule), begins the train, and starts
        `train --run` in the background; its rules are cut to the four commands it runs itself, and it
        no longer asks for a session of its own. The docs say how the loop works."""
        land = frontmatter.load(BY_ID["sdlc-factory:land"])
        prefix = 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py '
        assert sorted(_bash_rules(BY_ID["sdlc-factory:land"])) == sorted(
            f"{prefix}{cmd} *)" for cmd in ("config", "sdlc-path", "land-check", "train")
        )
        step3 = land.content.split("## Step 3")[1].split("## Step 4")[0]
        flat = " ".join(step3.split())
        blocks = [b.split("```")[0] for b in step3.split("```bash")[1:]]

### Call 57

Command:
    python3 - <<'EOF'
    p='tests/test_skills.py'
    s=open(p).read()
    old='''    `train --run` in the background; its rules are cut to the four commands it runs itself, and it
        no longer asks for a session of its own. The docs say how the loop works."""
        land = frontmatter.load(BY_ID["sdlc-factory:land"])
        prefix = 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py '
        assert sorted(_bash_rules(BY_ID["sdlc-factory:land"])) == sorted(
            f"{prefix}{cmd} *)" for cmd in ("config", "sdlc-path", "land-check", "train")
        )'''
    new='''    `train --run` in the background; its rules are cut to the commands it runs itself (434: and
        `instruct`, which only reads there), and it no longer asks for a session of its own. The
        docs say how the loop works."""
        land = frontmatter.load(BY_ID["sdlc-factory:land"])
        prefix = 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py '
        assert sorted(_bash_rules(BY_ID["sdlc-factory:land"])) == sorted(
            f"{prefix}{cmd} *)" for cmd in ("config", "sdlc-path", "land-check", "train", "instruct")
        )'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_skills.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -20
Exit: 0
Output:
    547 passed in 3.02s

### Call 58

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_factory_docs.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -20; grep -n "\`tell\`" docs/FEATURES.md docs/PROCESS.md plugins/factory/README.md docs/REFERENCE.md | head -20
Exit: 0
Output:
    48 passed in 3.35s
    docs/FEATURES.md:80:- **`tell`**: the person's words written into a running factory change's `decisions.md` while it builds, by `factory.py tell`: a direction (`- [x] R<n> (person, direction): …`), or their answer to a finding an agent rais
    plugins/factory/README.md:734:the run. `tell` refuses inside an agent's own session (`SDLC_FACTORY_AGENT_SESSION`, which every
    plugins/factory/README.md:873:                                it still holds; or TOLD: the ids of your words `tell` wrote into
    docs/REFERENCE.md:2189:  chain and still stops it. `tell` refuses inside an agent's session (`SDLC_FACTORY_AGENT_SESSION`,

### Call 59

Command:
    grep -n "def test_\|COMMAND_RE\|factory" tests/test_feature_map.py | head -40; grep -n "tell" docs/PROCESS.md | head
Exit: 0
Output:
    89:def test_the_feature_map_points_at_real_things() -> None:
    110:def test_every_overlap_marker_parses() -> None:
    135:def test_the_process_map_holds_every_stage_skill_and_wait() -> None:
    147:    assert set(re.findall(r"WAIT: (/sdlc(?:-factory)?:[a-z-]+)", text)) == gated
    151:def test_the_maps_cite_no_change_and_hold_no_html(path: Path) -> None:
    166:def test_every_ship_pass_and_the_docs_list_have_an_entry() -> None:
    175:def test_every_vocabulary_term_has_an_entry() -> None:
    202:    r"sdlc-factory:verifier",
    226:    "plugins/factory/README.md",
    227:    "plugins/factory/agents/**/*.md",
    228:    "plugins/factory/prompts/**/*.md",
    229:    "plugins/factory/skills/**/*.md",
    234:    "plugins/factory/.claude-plugin/plugin.json",
    304:def test_no_doc_uses_a_retired_phrasing(tmp_path: Path) -> None:
    338:def test_no_file_names_a_retired_name(tmp_path: Path) -> None:
    343:        "sdlc-factory:verifier", "--task land-verify", "agent 001 --task verify",
    359:def test_agents_md_fits_100_columns() -> None:
    365:def test_tell_and_amend_are_on_both_maps() -> None:
    369:    [build] = [ln for ln in _text(PROCESS).splitlines() if 'fbuild["/sdlc-factory:build' in ln]
    36:  build -->|factory| fbuild["/sdlc-factory:build<br/>calls: config, start, fresh, seed, open-seed, agent, gate, verdicts, carry, decisions, stage, hold, tell, move, amend<br/>builder, reviewers, arbiter and approver in rounds"]

### Call 60

Command:
    sed -n 360,385p tests/test_feature_map.py; grep -n 'fland\[' docs/PROCESS.md; sed -n 70,85p docs/FEATURES.md
Exit: 0
Output:
        calls = build.split("calls: ", 1)[1].split("<br/>", 1)[0].split(", ")
        for term in ("tell", "amend"):
            assert term in entries, term
            assert term in calls, term
    - **`proposed:`**: the proposed intents a change opens, on its intent (`proposed: [I3]`), written by `/sdlc:intent I3` from a `- I3.` line of the direction doc, which the next retrospective's follow-through reads to score the proposal. Spec
    - **`origin:`**: where a change's finding came from, on its intent: `host`, found using the plugin in another repo, or `self`, found working on this one; never which repo, and unknown with no line. Specified: `scripts/sdlc.py`. Depends on:
    - **`landed`**: committed on the base branch: a change's own commit, then its `Close` commit. Specified: `docs/REFERENCE.md`. Depends on: `change`, `Sdlc-Landed`.
    - **`retro`**: the outermost loop: a look across every change and release since the last retrospective, ending in one `Retrospective` commit. Specified: `guide/process.md`. Depends on: `change`, `direction`.
    - **`direction`**: the doc of goals, milestones and the next major release that the retro keeps. Specified: `templates/direction.md`. Depends on: `outcome`.
    - **`outcome`**: a line of the product doc saying what users get, which goals and changes cite and the retro scores. Specified: `defaults/PRODUCT.md`. Depends on: nothing.
    - **`drift`**: what a newer plugin changed in a doc setup copied, told apart from what the host changed, so setup can propose a refresh. Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:setup`.
    - **`worktree`**: the checkout a change is worked in, at `.claude/worktrees/NNN-slug`, so the main checkout stays clean. Overlaps: `flag:--worktree` (unevaluated). Specified: `guide/process.md`. Depends on: `change`.
    - **`factory`**: the optional `sdlc-factory` plugin, which builds and reviews a change with agents in rounds and lands a batch as a train. Overlaps: `tool:Workflow` (unevaluated). Specified: `plugins/factory/README.md`. Depends on: `change`
    - **`parked`**: a factory change waiting on a host resource its check said is held (the base branch's `[park] exit`), with what is held, by whom, its next retry and a deadline the host can't move; past the deadline it stops for the person.
    - **`tell`**: the person's words written into a running factory change's `decisions.md` while it builds, by `factory.py tell`: a direction (`- [x] R<n> (person, direction): …`), or their answer to a finding an agent raised (`- FINDING:`). T
    - **`amend`**: the second fixed edit of an approved Tier 2 spec, beside moving a requirement to Verification: one numbered requirement added, marked `(added by D<n>)`, by `factory.py amend`, only on the person's blocking answer starting `ad
    - **`command-run`**: the wrapper each factory session's `CLAUDE_CODE_SHELL_PREFIX` hands every shell command to, since agents hold per command by default: a Bash call, a heredoc or a `<` redirect included, holds an agent's slot of the machi
    - **`command-timeout`**: the `PreToolUse` hook a per-command session is given, which raises a Bash call's own `timeout` by its wait for a slot, changing nothing else and deciding no permission. Specified: `plugins/factory/README.md`. Depend

    ## Skills

### Call 61

Command:
    grep -n 'sdlc-factory:land' docs/PROCESS.md | head -5; cat >> tests/test_feature_map.py <<'EOF'


    def test_instruct_is_on_both_maps() -> None:
        """434 R15: the person's write about the queue, `instruct`, has an entry in the feature map,
        and a place on the process map among the calls of the build and land skills, which read it."""
        entries = _entries()
        assert "instruct" in entries
        lines = _text(PROCESS).splitlines()
        for skill in ("fbuild", "fland"):
            [line] = [ln for ln in lines if f'{skill}["/sdlc-factory:' in ln]
            calls = line.split("calls: ", 1)[1].split("<br/>", 1)[0].split(", ")
            assert "instruct" in calls, skill
    EOF
    uv run --group dev pytest -q tests/test_feature_map.py -k instruct 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -5
Exit: 0
Output:
    46:  test -->|factory batch| land["/sdlc-factory:land<br/>calls: config, train, land-check, accept, cases, sdlc-path<br/>ships and closes each change in a train, the gate at its tip"]
    47:  land --> wland["WAIT: /sdlc-factory:land"]
    E       assert 'instruct' in {'change': 'one piece of work with a number and a slug (`NNN-slug`), its folder under `.sdlc/work/`, its branch and it...p review whatever it says, and once at a factory train's tip. Specified: `guide/process.md
    FAILED tests/test_feature_map.py::test_instruct_is_on_both_maps - assert 'ins...
    1 failed, 12 deselected in 0.09s

### Call 62

Command:
    python3 - <<'EOF'
    p='tests/test_feature_map.py'
    s=open(p).read()
    old='''    for skill in ("fbuild", "fland"):
            [line] = [ln for ln in lines if f'{skill}["/sdlc-factory:' in ln]'''
    new='''    for skill in ('fbuild["/sdlc-factory:build', 'land["/sdlc-factory:land'):
            [line] = [ln for ln in lines if skill in ln]'''
    s=s.replace(old,new,1)
    open(p,'w').write(s)
    p='docs/PROCESS.md'
    s=open(p).read()
    s=s.replace('decisions, stage, hold, tell, move, amend<br/>','decisions, stage, hold, tell, instruct, move, amend<br/>',1)
    s=s.replace('calls: config, train, land-check, accept, cases, sdlc-path<br/>','calls: config, train, land-check, accept, cases, sdlc-path, instruct<br/>',1)
    open(p,'w').write(s)
    p='docs/FEATURES.md'
    s=open(p).read()
    old='''- **`amend`**: the second fixed edit'''
    new='''- **`instruct`**: the person's instructions about the factory's queue, across changes or before a change exists (*land 430 alone first*), kept by `factory.py instruct` in the supervisor ledger, `sdlc-factory-supervisor.jsonl` in the git common dir: their words from a file, the ids they name, and the condition that ends each (`lands:<NNN>` or `said`), pointing at the hold, `depends_on:`, direction or `After:` line that carries its effect. It records and never acts; status, the board, `start` and the landing's `released` show the open lines, and the build and land skills read them after a context summary. Never an agent's, which it refuses. Specified: `plugins/factory/README.md`. Depends on: `factory`, `tell`.
    - **`amend`**: the second fixed edit'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_feature_map.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -5
Exit: 0
Output:
    13 passed in 0.45s

### Call 63

Command:
    sed -n 725,740p plugins/factory/README.md; grep -n "^| \`tell\|tell <NNN>\|^  tell\|  tell " plugins/factory/README.md | head; sed -n 860,880p plugins/factory/README.md
Exit: 0
Output:
      runs/unrun                    <reply>: <k> of <n> commands refused for room for each reviewer
                                    reply whose session couldn't run its commands for the machine's
                                    room (419), its stop: written by agent from the session's
                                    stream; read only while the records ledger vouches for it, and
                                    one it doesn't, or one gone after it vouched, is a stop for
                                    every reply: one it never vouched for is removed, and one it did
                                    is restored from the copy runs/edited.md names, or else shipped
                                    by hand; the board shows each reply it lists as unrun
      runs/edited.md                EDITED: decisions.md, spec.md, runs/unrecorded or runs/unrun,
                                    then BY: the
                                    role, task and session, WAS: its hash before and COPY: the copy
                                    of it as it was, runs/<name>.<session>.before, offered only while
                                    it still holds; or TOLD: the ids of your words `tell` wrote into
                                    decisions.md during the session, which it removed (412)
                                    WAS: a builder or resolver session changed a file that is yours
                                    or the script's alone, and the run stops until you restore it and
                                    remove the record; vouched as a gate record is. The files are
                                    compared before and after each session, which is no sandbox: a
                                    process the agent left running can write after the second look
      reviews/round-<N>/<role>.md   each opens VERDICT: PASS or VERDICT: CHANGES, then - CHANGE: lines

### Call 64

Command:
    grep -n "^| \`\|^| step\|^| Step\|STEPS\|| \`hold\`\|hold --" plugins/factory/README.md | head -30
Exit: 0
Output:
    660:| `move` | `build` | `factory.py move`, run on your `move R<n> to Verification` answer | you |
    661:| `amend` | `build` | `factory.py amend`, run on your `add a requirement: <words>` answer, then the builder resumed with it | you |
    662:| `upgrade` | `build` | `factory.py upgrade`, run on your `upgrade to Tier 2` answer | you |
    663:| `spec` | `plan` or `design` | your yes to the upgraded change's spec | you |
    664:| `parked` | `build` | its retry, when the gate runs again; its deadline, a `stop` | `[park] deadline` (60 minutes, at most a day) |
    665:| `direct` | `build` | the builder's report on your direction, or on an answer it asked again, filed where a `decided` one goes and gated again | `AGENT_TIMEOUT` |
    666:| `precheck` | `build` | `factory.py precheck <NNN>`, which the supervisor or autopilot runs once the decision is in, for a change with a `checks.md`: its acceptance checks run when every command is on the read-only list, else held, an
    667:| `handback` | `build` | `factory.py stage <NNN> test`, which the supervisor or autopilot runs once the decision is in | the next step taken: the loop names it until it runs |
    668:| `done` | `test` | nothing: the run has handed the change back | terminal |
    669:| `stop` | `build` | its way: `ship` after an agent's commit, read it and ship it by hand; `mend`, the run's own `agent --task mend`, shown as `mending` and kept off Needs you until it replies; `reask` once that mend is used, your rerun
    777:| `spec-writer` | drafts `spec.md`, filed in `runs/` for you to approve, copied after your yes | no |
    778:| `builder` | writes `plan.md` and the code, test first, in slices; reworks | yes |
    779:| `reviewer-code` | correctness against the spec, contract, readability, cost | no |
    780:| `reviewer-security` | trust boundaries, injection, authz, secrets, dependencies | no |
    781:| `reviewer-test` | every requirement proven by a test that can fail; reads `checks.md`, never runs it | no |
    782:| `reviewer-behaviour` | runs the spec's end-to-end path on a gated build; reads `checks.md`, never runs it | no |
    783:| `reviewer-ui` | how the change looks: theme fit, spacing, contrast, overflow at phone width, from screenshots | no |
    784:| `reviewer-ux` | how it works for a person: the task, empty, loading and error states, labels, reach | no |
    785:| `reviewer-docs` | whether the docs still tell the truth after the diff, on sonnet; joins on its own when the diff could make a doc false | no |
    786:| `arbiter` | keeps or drops each requested change, checked against the code | no |

### Call 65

Command:
    grep -n "sdlc-factory-records.jsonl\|sdlc-factory-trains.jsonl\|^## \|^### " plugins/factory/README.md | head -60; grep -n "sdlc-factory-records.jsonl\|sdlc-factory-trains\|^## Status\|^### Status\|How a release is noticed\|say why" docs/REFERENCE.md | head -20
Exit: 0
Output:
    16:## Where it sits
    292:## Rounds that converge
    316:  hash to `sdlc-factory-records.jsonl` in the git common dir, beside the train's state. A record
    643:### The loop's states
    675:## Decisions that are yours
    773:## The agents
    824:## What it leaves in the change's folder
    965:## Configuration: `.sdlc/factory.toml`
    1094:## Autopilot
    1193:### Why these defaults
    1220:## Mechanism
    1303:## License
    542:**How a release is noticed.** The plugin ships one hook, in `hooks/hooks.json`: the update
    543:check, this one. No hook runs before a shell call; *Output checks*, below, say why. At a session's
    1107:the record is vouched for first in the factory's records ledger, `sdlc-factory-records.jsonl` in the
    2329:`sdlc-factory-trains.jsonl`), `wait_pool` and `wait_memory` (a factory step waiting for the

### Call 66

Command:
    sed -n 1220,1302p plugins/factory/README.md | grep -n "tell\|hold\|\`factory.py" | head -20; sed -n 540,546p docs/REFERENCE.md; grep -n "Gate queue\|■ Next up\|status --json\|Needs you\*\* \|^\*\*Status" docs/REFERENCE.md | head -20
Exit: 0
Output:
    18:`landing.run_probe()`), each heavy step holding its weight of
    29:and free by the host's contract, inside `sdlc.py`, never `factory.py`), the train and its next step (`train`, with `--begin`, its
    51:Autopilot's own code (`autopilot`, its state, its loop, its holds and its budgets) lives in
    64:overlap's measure) and the hold (`runs/held.md`, `hold`, `hold --release` and `hold --wait`) live
    65:in `scripts/holding.py`, loaded and bound the same way. Its docstring is the hold's rules: change
    72:runs, which is also told the weight it holds in `SDLC_MACHINE_HELD`; a session's own
    78:the factory commits) lives in `scripts/landing.py` beside it, which `factory.py` loads by path and
    81:whole script: a change to the landing is reviewed in depth, a change elsewhere in `factory.py`
       `readiness`'s `uncommitted` (the paths setup owns with uncommitted changes).

    **How a release is noticed.** The plugin ships one hook, in `hooks/hooks.json`: the update
    check, this one. No hook runs before a shell call; *Output checks*, below, say why. At a session's
    `startup` it runs `sdlc.py update --hook`, which prints one line when a newer release is out,
    `sdlc 1.11.0 is out (this session runs 1.10.0): /sdlc:update`, or, when this session is current
    but an install here isn't, `sdlc 1.11.0 is out (sdlc-factory 1.10.0 at project scope):
    815:**What comes next.** `sdlc.py status` ends with a `■ Next up` section: what to start once the open
    829:hold it until they land. `status --json` gives each idea's and bug's standing as `next_up.seeds`,
    953:landing or train in flight), and **Needs you** for one with a file that won't read, at any stage, or
    1131:whole line under `Gate queue`, each step's kind and weight with it, and why it waits (`slots
    2108:`status --json` lists it under `direction.intents`, and `retro-commit` refuses a doc that drops it.

### Call 67

Command:
    sed -n 1220,1300p plugins/factory/README.md | head -70
Exit: 0
Output:
    Autopilot's own code (`autopilot`, its state, its loop, its holds and its budgets) lives in
    `scripts/autopilot.py`, loaded and bound the same way, so `[review] sensitive` can name it too.

    The evidence check (the session's calls read from its stream, the record `agent` writes, its
    redaction, a reply's citations, the refusals' words and `evidence_problems()`, the one judge)
    lives in `scripts/evidence.py`, loaded and bound the same way. Its docstring is the evidence
    rules: change a rule there, not here.

    The park (the host's busy answer, `runs/parked.md`, `park --wait` and `park --clear`) and `ready`'s
    list live in `scripts/parking.py`, loaded and bound the same way. Its docstring is the park's
    rules and what `ready` lists: change a rule there, not here.

    What a build waits on (`depends_on:` and the open changes that touch what it names, with each
    overlap's measure) and the hold (`runs/held.md`, `hold`, `hold --release` and `hold --wait`) live
    in `scripts/holding.py`, loaded and bound the same way. Its docstring is the hold's rules: change
    a rule there, not here.

    Every host command and agent session the factory starts (the check and the build, the worktree
    setup, the UI server, the screenshot command, the landing's probe, and `claude`) gets its environment from one helper,
    `child_env()`: this one without the loops' markers or an agent's `SDLC_MACHINE_HELD`, and with

### Call 68

Command:
    sed -n 740,772p plugins/factory/README.md
Exit: 0
Output:
    what a rerun finds, so a rerun adds nothing. The builder is then resumed with your answer, and
    the next review checks the new requirement with the rest, since reviewers read `spec.md` as it
    stands. Only your answer amends the spec: never an agent, never the supervisor's own reading, and
    never autopilot, whose answer of that kind holds the change. It only adds; changing an approved
    requirement's words stays a blocking decision, then a restart or a new spec by hand.

    **A finding reaches you at once.** Something an agent thinks you should know now, but that stops
    nothing and asks nothing (the scope is wrong, a premise of the spec doesn't hold), is a
    `- FINDING: <what, and why it matters>` line in any reply `decisions` reads: the builder's report,
    a reviewer's or the behaviour check's reply, `verified.md`. A finding is read with its continued
    lines, indented or in one pair of backticks, as a decision is. `decisions` files each once, by its
    text, as `- [ ] D<n> (<source>, finding): <text>`, never as a raise asked again. It is never
    pending or assumed and never a reason, so it stops nothing and names no `decide`. `verdicts` lists
    the open ones in `findings` beside any step, and the supervisor tells you each the first time it
    sees it. Until you read it, the card sits in Needs you on the board and under `/sdlc:status`'s
    *Needs you* (`read finding D<n>`, at `build` and at `test`). Only you clear one: at `build`, the
    supervisor writes your words with `factory.py tell <NNN> --to D<n>`, which ticks that line alone;
    at `test`, `/sdlc-factory:decide` asks it as it asks a look, `seen` or your words, and an answer
    to one sends nothing back to the build. Autopilot never answers a finding, and holds a change
    that carries one.

### Call 69

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    old='''approved spec. Autopilot holds a change at `direct` for you.
    '''
    new='''approved spec. Autopilot holds a change at `direct` for you.

    **Your instructions about the queue.** What you tell the supervisor about the queue rather than one
    running change (*hold 431 until we've read 430's design*, *land 430 alone first*, *seed X waits
    for Y*) is kept in the supervisor ledger, `sdlc-factory-supervisor.jsonl` in the git common dir,
    beside the train's state, so it never rides a change's branch and outlives the session's context.
    The supervisor writes your words to `.sdlc/reports/instruction.md` in the main checkout, and
    `factory.py instruct --names <ids> --until <lands:NNN|said> [--points <pointer>]` appends a line
    `S<n>`: your words, the change numbers and seed ids it names, the condition that ends it and, where
    a mechanism carries its effect, a pointer at it (`hold:<NNN>`, `depends_on:<NNN>`,
    `direction:<NNN>/R<n>`, `after:<seed id>`), each checked before anything is written. `instruct
    --close S<n>` ends a line when you say so, and a `lands:<NNN>` line reads closed once that change's
    `Close` commit is on the base branch: read, never written, so the file only grows. `instruct
    --list` prints the open lines, writing nothing. `/sdlc:status` shows them under *Your
    instructions*, the board in a band of its own, `start` the lines naming its change or seed, and
    `land --close`'s `released` the lines naming each change it releases. The ledger records and
    reminds, and never acts: a line that should stop a run does it through `hold` or `depends_on:`.
    `instruct` refuses inside an agent's own session, as `tell` does, and never takes your words on
    its command line.
    '''
    assert old in s; s=s.replace(old,new,1)
    old='''overlap's measure) and the hold (`runs/held.md`, `hold`, `hold --release` and `hold --wait`) live
    in `scripts/holding.py`, loaded and bound the same way. Its docstring is the hold's rules: change
    a rule there, not here.
    '''
    new=old+'''
    The person's writes mid-run, `tell` into a change's `decisions.md` and `instruct` into the
    supervisor ledger (`cmd_instruct()`), stay in `factory.py`, each refused in an agent's session.
    '''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)

    p='docs/REFERENCE.md'
    s=open(p).read()
    old='''check, this one. No hook runs before a shell call; *Output checks*, below, say why. At a session's'''
    new='''check, this one. No hook runs before a shell call: see *Output checks*, below. At a session's'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    sed -n 1100,1115p docs/REFERENCE.md; sed -n 1125,1135p docs/REFERENCE.md; sed -n 2183,2195p docs/REFERENCE.md
Exit: 0
Output:
    behind any landing's gate. It prints its place after its waiting line (`NNN-slug: place 2 in line
    for 7 gate slots (normal; 0 open changes wait on it; waited 12s)`), and `/sdlc:status` lists the
    whole line under `Gate queue`, each step's kind and weight with it, and why it waits (`slots
    full`, `memory pressure`, `cores busy`, or `cause unknown` for a step that doesn't say), while
    any step waits (`plugins/factory/README.md`, *The gate queue*). While any step holds
    slots, `status` also prints `Machine: <used> of <slots> slots in use (…); slots by measured fit <n>,
    by fixed weight <n>`. The board shows the same line as a
      `runs/tell.md` and `factory.py tell NNN --to direction` appends the line, recording a
      person's-write row in the records ledger first, from the ledger's text it read to the text it
      wrote (`{"change", "record", "from", "sha256"}`, a row that vouches for no record). So a
      direction given while a builder's session runs never stops the change: the guard that stops a
      session which changed `decisions.md` reads a change chaining from the session's starting text,
      row by row, to the text now as the person's, and an agent's own edit before or after breaks the
      chain and still stops it. `tell` refuses inside an agent's session (`SDLC_FACTORY_AGENT_SESSION`,
      given to every session the factory starts and to no host command), outside `stage: build`, and
      with no words or words over more than one line. The builder's next step carries the direction.
    - **Findings.** What an agent tells the person at once, asking nothing, is a `- FINDING: <text>`
      line in its reply. Any of the builder, a reviewer, the behaviour check or the arbiter may write
      one, and `decisions` files each once by its text as `- [ ] D<n> (<source>, finding): <text>`,
      a fourth kind beside `blocking`, `default` and `look`. It stops nothing and is never pending,

### Call 70

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    old='''  with no words or words over more than one line. The builder's next step carries the direction.
    '''
    new=old+'''- **Instructions about the queue.** What the person says about the queue rather than one
      running change (*land 430 alone first*, *hold 431 until we've read 430*) is a line of the
      supervisor ledger, `sdlc-factory-supervisor.jsonl` in the git common dir, beside the train's
      state and the records ledger, never in a tree. The supervisor writes the words to
      `.sdlc/reports/instruction.md` in the main checkout, and `factory.py instruct --names <ids>
      --until <lands:NNN|said>` appends `{"kind": "line", "id": "S<n>", "at", "by": "person",
      "words", "names", "until", "points"}`, under its own lock; `--points` names the hold,
      `depends_on:`, direction or `After:` line that carries its effect, each checked first. `instruct
      --close S<n>` appends a `close` row, and a `lands:<NNN>` line reads closed once that change's
      `Close` commit is on the base branch, never by a rewrite. `instruct --list` prints the open
      lines. `/sdlc:status` lists them under *Your instructions* (and `status --json` as
      `instructions`), the board in a band, each read through core's copies in
      `scripts/factory_records.py` and never written; a `lands:` line whose change was dropped is
      `stale`. The ledger records and never acts. `instruct` refuses inside an agent's session, as
      `tell` does.
    '''
    assert old in s; s=s.replace(old,new,1)
    old='''whole line under `Gate queue`, each step's kind and weight with it,'''
    assert old in s
    open(p,'w').write(s)
    EOF
    grep -n "■ Next up\` section" docs/REFERENCE.md; sed -n 815,820p docs/REFERENCE.md
Exit: 0
Output:
    815:**What comes next.** `sdlc.py status` ends with a `■ Next up` section: what to start once the open
    **What comes next.** `sdlc.py status` ends with a `■ Next up` section: what to start once the open
    changes are done, from the main checkout's `.sdlc/work/inbox.md` and direction doc. A
    missing file adds nothing. Each entry's heading starts with its id, `## [2026-10-25-3] [idea]
    Title`: the day it came in and a count, from `sdlc.py next-entry`, which counts every checkout's
    register and every change's `entries.md`, and every commit that ever held either, so an id is never
    handed out twice. A heading without its

### Call 71

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    old='''**What comes next.** `sdlc.py status` ends with a `■ Next up` section: what to start once the open'''
    new='''**Your instructions.** With `sdlc-factory`'s supervisor ledger holding open lines, `sdlc.py
    status` prints `■ Your instructions` after `■ Next up`: each line's id, the person's words, what it
    names, its condition and any pointer, a section of its own, never under *Needs you*
    (`plugins/factory/README.md`, *Your instructions about the queue*).

    **What comes next.** `sdlc.py status` ends with a `■ Next up` section: what to start once the open'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    grep -n "tell\` is the person's write\|\`tell\` is the person\|; \`tell\` is the person's write\|\`tell\` is the person's write of" AGENTS.md; grep -n "tell" AGENTS.md
Exit: 0
Output:
    393:D<n>)` (`amend_spec()`), so no agent edits an approved spec; `tell` is the person's write of
    393:D<n>)` (`amend_spec()`), so no agent edits an approved spec; `tell` is the person's write of
    423:tell from its child.

### Call 72

Command:
    sed -n 390,400p AGENTS.md; grep -n "TRAIN_LOG\`), for" AGENTS.md; sed -n 340,346p AGENTS.md
Exit: 0
Output:
    fixed edit of `spec.md`, only on the person's blocking answer starting `move R<n> to Verification`,
    the spec itself its record (`move_spec()`), and `amend`, the second fixed edit, adds one numbered
    requirement, only on the person's blocking answer starting `add a requirement:`, marked `(added by
    D<n>)` (`amend_spec()`), so no agent edits an approved spec; `tell` is the person's write of
    `decisions.md` mid-run (a direction, or a finding's answer), which records a person's-write row in
    the records ledger first, so `session_edits()` reads a change chaining through those rows as the
    person's, never the agent's, and refuses inside an agent's session (`AGENT_SESSION_ENV`); every
    heavy step (a gate, `check`, `precheck`, `accept`, or an agent's each Bash call, per command by
    default, through the `CLAUDE_CODE_SHELL_PREFIX` wrapper `agent` gives the session and
    `command-run`, a call's own timeout raised by its wait by a `PreToolUse` hook, `command-timeout`,
    the session whole wherever that can't be relied on, `command_slots()`, 363, 374) holds
    346:common dir (`TRAIN_LOG`), for
    strip and `status`'s `Machine` line (`machine_use()`, 359, 366), and the `claude` version the
    newest per-command session ran under (`CLAUDE_SEEN`), for `status`'s newer-`claude` note (425),
    never removing one but the hand
    gate's own, and, at ship's yes alone, ticks a run's open
    defaults in `decisions.md` in the landing's own form (`cmd_ship()`'s `--confirmed`, 254), and reads
    the train's run lock, for the board and `status` (`train_run_held()`), the train log in the git
    common dir (`TRAIN_LOG`), for

### Call 73

Command:
    sed -n 346,349p AGENTS.md
Exit: 0
Output:
    common dir (`TRAIN_LOG`), for
    close's split of `ready_wait` by cause (`_ready_split()`, 308), autopilot's state and run lock in
    the git common dir (`AUTOPILOT_STATE`, `AUTOPILOT_RUN_LOCK`) and its run's report folder,
    `.sdlc/reports/autopilot/<id>/` (its costs,

### Call 74

Command:
    python3 - <<'EOF'
    p='AGENTS.md'
    s=open(p).read()
    old='''close's split of `ready_wait` by cause (`_ready_split()`, 308), autopilot's state and run lock in
    '''
    new='''close's split of `ready_wait` by cause (`_ready_split()`, 308), the supervisor ledger in the git
    common dir (`SUPERVISOR_LEDGER`), for `status`'s and the board's *Your instructions*
    (`instructions()`, 434), autopilot's state and run lock in
    '''
    assert old in s; s=s.replace(old,new,1)
    old='''person's, never the agent's, and refuses inside an agent's session (`AGENT_SESSION_ENV`); every
    '''
    new='''person's, never the agent's, and refuses inside an agent's session (`AGENT_SESSION_ENV`);
    `instruct` is the person's write about the queue, their words from a file as a line of the
    supervisor ledger in the git common dir (`SUPERVISOR_LEDGER`, `cmd_instruct()`, 434), refused
    there too, a record that never acts and decides nothing, so no write before a WAIT; every
    '''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    awk 'length > 100 {print FILENAME": "FNR}' AGENTS.md
Exit: 0
Output:
    AGENTS.md: 12

### Call 75

Command:
    sed -n 12p AGENTS.md | wc -m; git diff --stat AGENTS.md
Exit: 0
Output:
          94
     AGENTS.md | 9 +++++++--
     1 file changed, 7 insertions(+), 2 deletions(-)

### Call 76

Command:
    uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -5
Exit: 0
Output:
    usage: sdlc.py accept [-h] [--shipping] id

    positional arguments:
      id          the 3-digit id, e.g. 025

### Call 77

Command:
    grep -q 'SUPERVISOR_LEDGER`, `cmd_instruct()`' AGENTS.md && grep -q 'the supervisor ledger in the git' AGENTS.md && ! grep -q 'mine.get("pre") or _landing_commit' plugins/factory/scripts/landing.py && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'below, say why' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'No hook runs before a shell call: see *Output checks*, below.'
Exit: 0
Output:
    (Bash completed with no output)

### Call 78

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py scripts/sdlc.py scripts/board.py scripts/factory_records.py tests/test_supervisor.py tests/test_status.py tests/test_board.py tests/test_modules.py tests/test_land.py tests/test_feature_map.py tests/test_skills.py && uv run --group dev ruff check . 2>&1 | tail -20
Exit: 0
Output:
    4774 |         return {"kind": "line", "id": ident, "at": "2026-12-18T01:00:00Z", "by": "person",
    4775 |                 "words": f"words {ident}", "names": ["002"], "until": until, "points": []}  # fmt: skip
         |                                                                                                     ^^^
    4776 |
    4777 |     rows = [line("S1", "said"), line("S2", "said"), line("S3", "lands:290"),
         |

    E501 Line too long (106 > 100)
       --> tests/test_supervisor.py:320:101
        |
    318 |     hold = _waits(capsys, tree)
    319 |     intent = folder / "intent.md"
    320 |     intent.write_text(intent.read_text(encoding="utf-8").replace("depends_on: \n", "depends_on: [288]\n"),
        |                                                                                                     ^^^^^^
    321 |                       encoding="utf-8", newline="\n")  # fmt: skip
    322 |     hold = _waits(capsys, tree)["hold"]
        |

    Found 2 errors.
    [This command modified 3 files you've previously read: scripts/factory_records.py, plugins/factory/scripts/factory.py, tests/test_supervisor.py. Call Read before editing.]

### Call 79

Command:
    python3 - <<'EOF'
    p='tests/test_board.py'
    s=open(p).read()
    old='''        return {"kind": "line", "id": ident, "at": "2026-12-18T01:00:00Z", "by": "person",
                    "words": f"words {ident}", "names": ["002"], "until": until, "points": []}  # fmt: skip'''
    new='''        return {"kind": "line", "id": ident, "at": "2026-12-18T01:00:00Z", "by": "person",
                    "words": f"words {ident}", "names": ["002"], "until": until,
                    "points": []}  # fmt: skip'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    p='tests/test_supervisor.py'
    s=open(p).read()
    old='''    hold = _waits(capsys, tree)
        intent = folder / "intent.md"
        intent.write_text(intent.read_text(encoding="utf-8").replace("depends_on: \\n", "depends_on: [288]\\n"),
                          encoding="utf-8", newline="\\n")  # fmt: skip
    '''
    new='''    intent = folder / "intent.md"
        text = intent.read_text(encoding="utf-8").replace("depends_on: \\n", "depends_on: [288]\\n")
        intent.write_text(text, encoding="utf-8", newline="\\n")
    '''
    assert old in s, "x"; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format tests/test_supervisor.py tests/test_board.py && uv run --group dev ruff check . && git diff --stat
Exit: 0
Output:
     AGENTS.md                             |   9 +-
     docs/FEATURES.md                      |   1 +
     docs/PROCESS.md                       |   4 +-
     docs/REFERENCE.md                     |  22 ++-
     plugins/factory/README.md             |  21 +++
     plugins/factory/scripts/factory.py    | 314 ++++++++++++++++++++++++++++++++++
     plugins/factory/scripts/landing.py    |  23 ++-
     plugins/factory/skills/build/SKILL.md |  41 +++++
     plugins/factory/skills/land/SKILL.md  |  16 +-
     scripts/board.html                    |  18 ++
     scripts/board.py                      |  10 +-
     scripts/factory_records.py            |  69 ++++++++
     scripts/sdlc.py                       |  66 ++++++-
     tests/test_board.py                   |  32 ++++
     tests/test_feature_map.py             |  12 ++
     tests/test_land.py                    |  21 +++
     tests/test_modules.py                 |  40 ++++-
     tests/test_skills.py                  |   7 +-
     18 files changed, 702 insertions(+), 24 deletions(-)
    [This command modified 1 file you've previously read: tests/test_supervisor.py. Call Read before editing.]

### Call 80

Command:
    uv run --group dev pytest -q -n 1 tests/test_supervisor.py tests/test_status.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py tests/test_holding.py tests/test_windows.py tests/test_factory_docs.py tests/test_nothing_local.py tests/test_records_ledger.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  6%]
    ........................................................................ [ 12%]
    ........................................................................ [ 18%]
    ........................................................................ [ 25%]
    ........................................................................ [ 31%]
    ........................................................................ [ 37%]
    ........................................................................ [ 44%]
    ........................................................................ [ 50%]
    ........................................................................ [ 56%]
    ........................................................................ [ 62%]
    ........................................................................ [ 69%]
    ........................................................................ [ 75%]
    ........................................................................ [ 81%]
    ........................................................................ [ 88%]
    ........................................................................ [ 94%]
    ................................................................         [100%]
    1144 passed in 74.05s (0:01:14)

### Call 81

Command:
    uv run --group dev pytest -q -n 1 tests/test_board.py tests/test_train.py tests/test_land.py tests/test_sdlc.py -k "status or board or state or train_stop or stop or supervisor or released"
Exit: 1
Output:
    >       assert out["released"] == [
                {"change": "002-held", "approves": "build", "starts": True, "why": []},
                {"change": "003-plain", "approves": None},
                {
                    "change": "006-dropwait",
                    "approves": "build",
                    "starts": False,
                    "why": ["005 was dropped, not landed"],
                },
            ], out["released"]
    E       AssertionError: [{'change': '002-held', 'approves': 'build', 'instructions': [], 'starts': True, ...}, {'change': '003-plain', 'approves': None, 'instructions': []}, {'change': '006-dropwait', 'approves': 'build', 'instructions': []
    E       assert [{'change': '...: False, ...}] == [{'change': '...not landed']}]
    E
    E         At index 0 diff: {'change': '002-held', 'approves': 'build', 'instructions': [], 'starts': True, 'why': []} != {'change': '002-held', 'approves': 'build', 'starts': True, 'why': []}
    E         Use -v to get more diff

    tests/test_land.py:6005: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_close_reports_the_holds_it_released - Asser...
    1 failed, 546 passed, 68 skipped in 185.32s (0:03:05)

### Call 82

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    old='''    assert out["released"] == [
            {"change": "002-held", "approves": "build", "starts": True, "why": []},
            {"change": "003-plain", "approves": None},
            {
                "change": "006-dropwait",
                "approves": "build",
                "starts": False,
                "why": ["005 was dropped, not landed"],
            },
        ], out["released"]'''
    new='''    # 434 R11: each item names the person's open instructions about it, none here.
        assert out["released"] == [
            {"change": "002-held", "approves": "build", "starts": True, "why": [], "instructions": []},
            {"change": "003-plain", "approves": None, "instructions": []},
            {
                "change": "006-dropwait",
                "approves": "build",
                "starts": False,
                "why": ["005 was dropped, not landed"],
                "instructions": [],
            },
        ], out["released"]'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format --check tests/test_land.py && uv run --group dev pytest -q tests/test_land.py::test_a_close_reports_the_holds_it_released tests/test_land.py::test_land_close_reports_released_whatever_the_supervisor_ledger
Exit: 0
Output:
    1 file already formatted
    ...                                                                      [100%]
    3 passed in 8.13s
    [This command modified 1 file you've previously read: tests/test_land.py. Call Read before editing.]

### Call 83

Command:
    grep -rn '"approves": None}\|"approves": "build", "starts"' tests/*.py | grep -v test_land.py:600 | head
Exit: 0
Output:
    tests/test_train.py:4490:    released = [{"change": "003-held", "approves": "build", "starts": True, "why": []},
    tests/test_train.py:4491:                {"change": "004-plain", "approves": None}]  # fmt: skip
    tests/test_train.py:4501:    first = {"change": "005-first", "approves": None}

### Call 84

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 434 2>&1 | tail -30
Exit: 0
Output:
                    assert factory._try_lock(fd)
                    new = factory._git(root, "rev-parse", "HEAD")
                    factory._unlock(fd)
            finally:
                os.close(fd)
            assert new == _git(root, "rev-parse", "HEAD") != old
            sleeps = _unfollowed({"time.sleep"})
    >       assert sleeps == [], f"a sleep with no forget right after it: {sleeps}"
    E       AssertionError: a sleep with no forget right after it: ['factory.py:7484']
    E       assert ['factory.py:7484'] == []
    E
    E         Left contains one more item: 'factory.py:7484'
    E         Use -v to get more diff

    tests/test_git_reads.py:341: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
    FAILED tests/test_factory_park.py::test_a_repark_keeps_its_deadline - Asserti...
    FAILED tests/test_git_reads.py::test_a_lock_or_a_wait_empties_the_memo - Asse...
    3 failed, 6605 passed, 76 skipped in 441.47s (0:07:21)

### Call 85

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses tests/test_factory_park.py::test_a_repark_keeps_its_deadline 2>&1 | grep -E "^E  " | head -20
Exit: 0
Output:
    E       AssertionError: drop the argument:
    E         test_supervisor.py: test_instruct_writes_a_line_from_the_words_file: monkeypatch
    E         test_supervisor.py: test_two_writers_never_share_an_id: monkeypatch
    E       assert ['test_superv... monkeypatch'] == []
    E
    E         Left contains 2 more items, first extra item: 'test_supervisor.py: test_instruct_writes_a_line_from_the_words_file: monkeypatch'
    E         Use -v to get more diff
    E       AssertionError: assert '2026-11-21T15:05:00Z' == '2026-11-21T16:00:00Z'
    E
    E         - 2026-11-21T16:00:00Z
    E         ?             ^  ^
    E         + 2026-11-21T15:05:00Z
    E         ?             ^  ^

### Call 86

Command:
    grep -n "def test_a_repark_keeps_its_deadline" -A40 tests/test_factory_park.py | head -50; git stash list | head -0
Exit: 1
Output:
    216-    """R3: an UNTIL that won't parse is ignored, and the record says so in a `- NOTE:` line; one
    217-    in whole minutes is that many minutes from now."""
    218-    root = _busy_change(tmp_path, BUSY.replace("; exit", "; echo SDLC-BUSY-UNTIL: soon; exit"))
    219-    _at(monkeypatch, T0)
    220-    _gate(root, capsys)
    221-    park = factory.parking.read_park(_parked(root).read_text(encoding="utf-8"))
    222-    assert park["retry"] == _stamp(T0 + timedelta(minutes=5))
    223-    assert any("soon" in n for n in park["notes"]), park
    224-    fields, notes = factory.parking.park_fields(
    225-        None, {"resource": "x", "holder": "y", "until": "12"},
    226-        {"park": {"exit": 75, "deadline": 60, "retry": 5}}, T0, "gate", 1,
    227-    )  # fmt: skip
    228-    assert fields["retry"] == _stamp(T0 + timedelta(minutes=12)) and not notes
    229-
    230-
    231-def test_a_run_that_isnt_busy_ends_the_park(tmp_path, capsys, monkeypatch) -> None:
    232-    """R5: a green or a red attempt removes the park after writing its attempt."""
    233-    for verdict, command in (("PASS", "true"), ("FAIL", "exit 3")):
    234-        root = _busy_change(tmp_path / verdict)
    head: illegal line count -- 0

### Call 87

Command:
    uv run --group dev pytest -q tests/test_factory_park.py::test_a_repark_keeps_its_deadline 2>&1 | grep -E "^>|^E|test_factory_park.py:[0-9]+" | head; grep -n "^def _at\|^def _gate\|^def _busy_change" -A8 tests/test_factory_park.py | head -40
Exit: 0
Output:
    57-
    58-
    59:def _busy_change(tmp_path: Path, command: str = BUSY, park: str = PARK) -> Path:
    60-    root = _change(tmp_path)
    61-    _gate_config(root, command)
    62-    if park:
    63-        _on_main(root, park)
    64-    _build_report(root, 1)
    65-    return root
    66-
    67-
    68:def _gate(root, capsys) -> tuple[int, dict]:
    69-    return _run(capsys, factory.cmd_gate, root, "008")
    70-
    71-
    72-def _verdicts(root, capsys, now: datetime, head=None, record=False) -> dict:
    73-    return _run(capsys, factory.cmd_verdicts, root, "008", head, record, now)[1]
    74-
    75-
    76-# ---------------------------------------------------------------- the signal (R1, R3)

### Call 88

Command:
    git diff --name-only | grep -i park; grep -n "datetime.now\|time.time()" plugins/factory/scripts/parking.py | head; grep -n "UNTIL" plugins/factory/scripts/parking.py | head
Exit: 0
Output:
    6:`SDLC-BUSY-RESOURCE:`, `SDLC-BUSY-HOLDER:` and `SDLC-BUSY-UNTIL:`, the last line of each kind
    9:`unknown` when not given. `UNTIL` is a UTC time (`YYYY-MM-DDTHH:MM:SSZ`) or whole minutes from now,
    16:each (`park_text()`, `read_park()`). The retry is the host's `UNTIL`, else `[park] retry` minutes
    123:    """A host's `UNTIL` as a time: a UTC stamp, or whole minutes from `now`; None for anything
    127:    if factory.UNTIL_RE.match(text):
    140:    `UNTIL`, or `[park] retry` minutes on, never under a minute from now nor past the deadline."""
    150:            f"SDLC-BUSY-UNTIL {busy['until']!r} didn't read as a UTC time or whole minutes, so "

### Call 89

Command:
    grep -n "^UNTIL_RE" plugins/factory/scripts/factory.py scripts/factory_records.py; python3 - <<'EOF'
    import re
    for p in ['plugins/factory/scripts/factory.py','scripts/factory_records.py','tests/test_modules.py']:
        s=open(p).read()
        if p.endswith('factory.py'):
            # only rename the instruction one: definition after the ledger section and its uses
            i=s.index('# ---------------------------------------------------------------- the supervisor ledger (434)')
            head,tail=s[:i],s[i:]
            tail=re.sub(r'\bUNTIL_RE\b','INSTRUCTION_UNTIL_RE',tail)
            s=head+tail
        else:
            s=re.sub(r'(?<![A-Z_])UNTIL_RE\b','INSTRUCTION_UNTIL_RE',s)
        open(p,'w').write(s)
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''            if time.monotonic() - start >= SUPERVISOR_LOCK_WAIT:
                    raise OSError(f"{SUPERVISOR_LOCK} stayed locked for {SUPERVISOR_LOCK_WAIT:g}s")
                time.sleep(0.05)
    '''
    new=old+'''            _git_forget()
    '''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    p='tests/test_supervisor.py'
    s=open(p).read()
    s=s.replace('def test_instruct_writes_a_line_from_the_words_file(tmp_path, capsys, monkeypatch) -> None:','def test_instruct_writes_a_line_from_the_words_file(tmp_path, capsys) -> None:',1)
    s=s.replace('def test_two_writers_never_share_an_id(tmp_path, monkeypatch) -> None:','def test_two_writers_never_share_an_id(tmp_path) -> None:',1)
    open(p,'w').write(s)
    EOF
    grep -n "UNTIL_RE" plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_modules.py | head -20
Exit: 0
Output:
    plugins/factory/scripts/factory.py:6699:UNTIL_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
    plugins/factory/scripts/factory.py:7365:UNTIL_RE = re.compile(r"^(?:lands:(\d+)|said)$")
    scripts/factory_records.py:382:UNTIL_RE = re.compile(r"^(?:lands:(\d+)|said)$")
    plugins/factory/scripts/factory.py:6699:UNTIL_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
    plugins/factory/scripts/factory.py:7365:INSTRUCTION_UNTIL_RE = re.compile(r"^(?:lands:(\d+)|said)$")
    plugins/factory/scripts/factory.py:7418:        m = INSTRUCTION_UNTIL_RE.match(str(row["until"]))
    plugins/factory/scripts/factory.py:7578:    m = INSTRUCTION_UNTIL_RE.match(until)
    scripts/factory_records.py:382:INSTRUCTION_UNTIL_RE = re.compile(r"^(?:lands:(\d+)|said)$")
    scripts/factory_records.py:432:        m = INSTRUCTION_UNTIL_RE.match(str(row["until"]))
    tests/test_modules.py:1413:    "SUPERVISOR_LEDGER", "INSTRUCTION_UNTIL_RE", "INSTRUCTION_LINE_KEYS", "INSTRUCTION_ID_RE",
    tests/test_modules.py:1763:    assert {"SUPERVISOR_LEDGER", "INSTRUCTION_UNTIL_RE"} <= set(vars(records)) & set(vars(factory))

### Call 90

Command:
    python3 - <<'EOF'
    import ast,collections
    for p in ['plugins/factory/scripts/factory.py','scripts/factory_records.py','scripts/sdlc.py','scripts/board.py']:
        t=ast.parse(open(p).read())
        c=collections.Counter()
        for n in t.body:
            if isinstance(n,(ast.FunctionDef,ast.ClassDef)): c[n.name]+=1
            elif isinstance(n,ast.Assign):
                for x in n.targets:
                    if isinstance(x,ast.Name): c[x.id]+=1
        new={'SUPERVISOR_LEDGER','SUPERVISOR_LOCK','SUPERVISOR_LOCK_WAIT','INSTRUCTION_FILE','INSTRUCTION_UNTIL_RE','POINT_RE','INSTRUCTION_LINE_KEYS','INSTRUCTION_ID_RE','read_instructions','instruction_state','_names_closed','_open_names','open_instructions','instructions_naming','append_instruction','_highest_id','_agent_refusal','_point_refusal','cmd_instruct','cmd_instruct_close','cmd_instruct_list','cli_instruct','instructions','instruction_line','_alive'}
        print(p,[k for k,v in c.items() if v>1 and k in new])
    EOF
    uv run --group dev ruff format . >/dev/null && uv run --group dev ruff check . | tail -3
Exit: 0
Output:
    plugins/factory/scripts/factory.py []
    scripts/factory_records.py []
    scripts/sdlc.py []
    scripts/board.py []
    All checks passed!

### Call 91

Command:
    uv run --group dev pytest -q tests/test_factory_park.py tests/test_git_reads.py tests/test_suite_shape.py tests/test_supervisor.py tests/test_modules.py tests/test_status.py
Exit: 0
Output:
    ........................................................................ [ 30%]
    ........................................................................ [ 60%]
    ........................................................................ [ 91%]
    .....................                                                    [100%]
    237 passed in 44.05s

### Call 92

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 434 2>&1 | tail -8
Exit: 0
Output:
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 93

Command:
    uv run --group dev pytest -q tests/test_supervisor.py tests/test_status.py tests/test_modules.py tests/test_feature_map.py tests/test_skills.py tests/test_factory_park.py tests/test_git_reads.py tests/test_suite_shape.py
Exit: 0
Output:
    ........................................................................ [  9%]
    ........................................................................ [ 18%]
    ........................................................................ [ 27%]
    ........................................................................ [ 36%]
    ........................................................................ [ 45%]
    ........................................................................ [ 54%]
    ........................................................................ [ 63%]
    ........................................................................ [ 72%]
    ........................................................................ [ 81%]
    ........................................................................ [ 90%]
    ........................................................................ [ 99%]
    .....                                                                    [100%]
    797 passed in 47.31s

### Call 94

Command:
    uv run --group dev pytest -q tests/test_board.py::test_the_state_lists_the_persons_open_instructions tests/test_land.py::test_a_close_reports_the_holds_it_released tests/test_land.py::test_land_close_reports_released_whatever_the_supervisor_ledger
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed in 6.49s

### Call 95

Command:
    uv run --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 96

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 434
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/434-a-ledger-for-the-persons-queue-instructions/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of wh

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

