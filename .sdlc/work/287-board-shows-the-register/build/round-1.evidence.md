# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0f75e4b3-b8cb-437b-a293-fe37c57b5016
Task: build

### Call 1

Command:
    ls .sdlc/work/287-board-shows-the-register/ && cat .sdlc/work/287-board-shows-the-register/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    Healthy output:
    - `check.sh` ends green: ruff, the format check, the suite and `claude plugin validate --strict`.
    - The new tests in R1–R9 are listed as passed.
    - The browser test passes, or skips and names the missing library.

    Only you can run these checks:
    - Run `uv run --quiet --script scripts/sdlc.py board` from the main checkout. The header shows a
      count equal to the total of the themes `status` prints. Clicking it opens the drawer, which
      lists the same groups and order as `sdlc.py status --all`, the waiting seeds under their
      themes, and a mark on the line `status` lists first.
    - Run `/sdlc-factory:build <a Tier 2 register id>`. While the spec-writer runs (a paid run), a
      card in Designing says the spec-writer is running, with its elapsed time. Once the draft is
      back, it says the draft waits for your yes. Answer no and run `seed <id> --discard`: the card
      is gone on the next poll. Run it again and answer yes: the seed card goes and the change's own
      card appears.

    ?? .sdlc/work/287-board-shows-the-register/
    4727c614 Close 284-status-recommends-build
    d1082763 With the factory on, status recommends build for a seed, not intent
    6cff1586 Close 280-evidence-cleanup

### Call 2

Command:
    wc -l scripts/board.py scripts/board.html scripts/factory_records.py scripts/sdlc.py tests/test_board.py tests/test_modules.py tests/test_board_browser.py && grep -n "def next_up\|def _next_themes\|def entry_priority\|def cmd_status\|def cli_status\|def analyze\b\|def analyze(" scripts/sdlc.py
Exit: 0
Output:
        1115 scripts/board.py
         826 scripts/board.html
        1496 scripts/factory_records.py
       12178 scripts/sdlc.py
        3998 tests/test_board.py
        1018 tests/test_modules.py
         262 tests/test_board_browser.py
       20893 total
    1774:def entry_priority(entry: dict) -> str | None:
    1901:def analyze(root: Path, today: date | None = None) -> dict:
    8021:def next_up(home: Path, cfg: dict, open_changes: list[dict], today: date) -> dict:
    8174:def _next_themes(
    12024:def cli_status(root: Path, home: Path, args) -> int:

### Call 3

Command:
    grep -n "seed\|SEED\|ENTRY_RE\|DRAFT_TITLE\|ENTRY_TITLE\|^REPORTS\|^AGENT_TIMEOUT\|^SPEC_SESSIONS\|^SPEC_DRAFT\|^COSTS\b\|^COSTS =" plugins/factory/scripts/factory.py | head -120
Exit: 0
Output:
    8583:def cli_seed(root: Path, args) -> int:
    8584:    return cmd_seed(root, args.id, args.discard)
    8587:def _seed_draft(folder: Path) -> tuple[str | None, dict, str | None]:
    8588:    """The seed's draft `intent.md`, its frontmatter, and its title (`# NNN — <title>`, else the
    8595:    m = DRAFT_TITLE_RE.search(text)
    8599:def seed_scaffold(main: Path, slug: str, title: str) -> str | None:
    8610:def seed_spec_prompt(main: Path, folder: Path, words: str | None, recheck: bool) -> str:
    8611:    """The seed's spec-writer prompt: a revision's or a recheck's part to the session resumed,
    8612:    else `common.head` naming the seed folder and the main checkout, `spec.draft`, and
    8613:    `spec.seed`, which says the change isn't opened and its scaffold's `NNN` stays."""
    8620:    return f"{head} {prompt_part('spec', 'draft')} {prompt_part('spec', 'seed')}"
    8623:def cmd_seed_spec(root: Path, seed: str, revise: str | None, recheck: bool) -> int:
    8624:    """Run the spec-writer on seed `seed`'s draft intent before any change exists, as a session in
    8625:    the main checkout, and file its reply in the seed folder's `runs/` as `agent` files a change's
    8629:    no agent, with no seed folder, no draft intent, or a draft that isn't Tier 2."""
    8631:    folder = seed_folder(main, seed)
    8633:    text, meta, title = _seed_draft(folder)
    8636:        refusals.append(f"no seed folder {rel}: run seed {seed} first")
    8653:    scaffold = None if refusals or resumed else seed_scaffold(main, meta.get("slug") or "", title)
    8657:        return emit({"seed": seed, "refusals": refusals}, 1)

### Call 4

Command:
    sed -n 8255,8300p plugins/factory/scripts/factory.py && sed -n 8385,8450p plugins/factory/scripts/factory.py && sed -n 8585,8600p plugins/factory/scripts/factory.py && sed -n 8620,8720p plugins/factory/scripts/factory.py && grep -n "def _other_folders" -A25 plugins/factory/scripts/factory.py
Exit: 0
Output:
    8455-        held = seed_ids(folder) if folder.is_dir() else None
    8456-        if held is None:
    8457-            continue
    8458-        if folder.name == lead:
    8459-            if held != ids:
    8460-                found.append(
    8461-                    f"{lead}'s folder holds another group ({', '.join(held)}): run seed {lead} "
    8462-                    "--discard first"
    8463-                )  # fmt: skip
    8464-        elif shared := [i for i in ids if i in held]:
    8465-            found.append(
    8466-                f"{', '.join(shared)} already in seed {folder.name}'s folder: build it there, or "
    8467-                f"run seed {folder.name} --discard first"
    8468-            )  # fmt: skip
    8469-    return found
    8470-
    8471-
    8472-def cmd_seed(root: Path, ids: list[str] | str, discard: bool = False) -> int:
    8473-    """Prepare the private draft folder of the seed group `ids` (one or more register ids, a
    8474-    repeat once, the first its lead), `.sdlc/reports/seeds/<lead>/`, writing only its `entry.md`,

### Call 5

Command:
    sed -n 1,80p scripts/factory_records.py && grep -n "^[A-Z_]* = \|^def \|^# ---" scripts/factory_records.py
Exit: 0
Output:
    1253:def vouched_in(ledger: Path, change: str, record: str, text: str) -> bool:
    1271:def gate_attempts(path: Path) -> list[dict]:
    1280:def read_gate_attempts(text: str) -> list[dict]:
    1314:def _login() -> str | None:
    1323:def placeholders(text: str, root: Path, main: Path) -> str:
    1354:def _terms(home: Path) -> list[str]:
    1375:DEFUSE = (
    1383:TERMS_FILE = Path(".sdlc", "terms.local")
    1384:TERM_MARK = "<term>"
    1387:# ---------------------------------------------------------------- an autopilot run (245)
    1393:AUTOPILOT_RUN_LOCK = "sdlc-factory-autopilot-run.lock"
    1394:AUTOPILOT_STATE = "sdlc-factory-autopilot.json"
    1395:REPORTS = Path(".sdlc") / "reports"
    1397:AUTOPILOT_FILES = ("escalations", "summary")
    1399:RISK_OTHER = 1
    1400:AUTOPILOT_TIME = "%Y-%m-%dT%H:%M:%SZ"
    1403:def review_debt(state: dict) -> dict:
    1417:def change_risk(state: dict) -> dict:
    1442:def _stamp_ok(value: object) -> bool:
    1452:def autopilot_state(text: str) -> tuple[dict | None, str | None]:

### Call 6

Command:
    sed -n 395,430p scripts/factory_records.py && sed -n 1120,1140p scripts/factory_records.py && sed -n 1385,1400p scripts/factory_records.py && sed -n 1460,1496p scripts/factory_records.py
Exit: 0
Output:
            return None, "autopilot's state has no risk weights the board can read"
        if not all(
            isinstance(m, dict)
            and all(isinstance(m.get(k), str) for k in ("name", "worktree", "place"))
            for m in state["changes"].values()
        ):
            return None, "autopilot's state has a change the board can't read"
        for mine in state["changes"].values():
            signals = mine.get("signals") or []
            if not isinstance(signals, list) or not all(
                isinstance(s, list) and len(s) == 2 for s in signals
            ):
                return None, f"autopilot's state has signals of {mine['name']} the board can't read"
        if not all(isinstance(c, dict) for c in state["calls"]):
            return None, "autopilot's state has a call the board can't read"
        if "ended" in state:
            end = state["ended"]
            if not isinstance(end, dict) or not _stamp_ok(end.get("at")):
                return None, "autopilot's state has an end the board can't read"
        return state, None

### Call 7

Command:
    sed -n 8021,8260p scripts/sdlc.py && sed -n 1774,1790p scripts/sdlc.py
Exit: 0
Output:
            i = tags.index(t["tag"])
            before = major(tags[i - 1]) if i > 0 else None
            now = major(t["tag"])
    def entry_priority(entry: dict) -> str | None:
        """The entry's `Priority:` word, lowercased; None without the line."""
        word = (entry["fields"].get("Priority") or "").strip().lower()
        return word or None


    def entry_theme(entry: dict) -> str | None:
        """The entry's `Theme:`, which a nit always has and an idea or a bug may; None without one."""
        return (entry["fields"].get("Theme") or "").strip() or None


    def priority_problems(entries: list[dict]) -> list[str]:
        """A `Priority:` word that isn't one of PRIORITIES, or a `Priority:` on a nit."""
        problems = []
        for e in entries:
            word = entry_priority(e)
            if word is None:

### Call 8

Command:
    sed -n 1,80p scripts/board.py && grep -n "^def \|^[A-Z_]* = \|next_up\|main_root\|factory_records\|\"autopilot\"\|def state" scripts/board.py
Exit: 0
Output:
    717:        f"{work}/*/{sdlc.factory_records.COSTS.as_posix()}",
    730:        costs = sdlc._git(home, "show", f"{at}/{sdlc.factory_records.COSTS.as_posix()}")
    737:            if kind := sdlc.factory_records.gate_kind(gate):
    739:                gates[kind] += sdlc.factory_records.gate_seconds(text)
    740:        times = sdlc._git(home, "show", f"{at}/{sdlc.factory_records.LAND_TIMES.as_posix()}") or ""
    747:def step_samples(
    761:    for row in sdlc.factory_records.read_land_times(land_times):
    778:        role = sdlc.factory_records.RENAMED.get(role, role) if isinstance(role, str) else role
    779:        if role in sdlc.factory_records.REVIEWERS:
    798:def next_action(entry: dict) -> str:
    920:def file_at(root: Path, change: str, rel: str) -> Path | None:
    938:def route(root: Path, path: str, notice: str | None = None) -> tuple[int, bytes, str]:
    960:_FRESH = itertools.count()
    963:def _signature() -> tuple | None:
    972:def _load_pair():
    1029:def _handler(root: Path, port: int) -> type[BaseHTTPRequestHandler]:
    1069:def serve(root: Path, port: int) -> ThreadingHTTPServer:
    1078:def _board_on(port: int) -> dict | None:
    1089:def cmd_board(root: Path, port: int) -> int:
    1100:            if found.get("repo_id") == _repo_id(sdlc.main_root(root)):

### Call 9

Command:
    sed -n 130,160p scripts/board.py && sed -n 336,400p scripts/board.py && grep -n "def cli_status" -A80 scripts/sdlc.py | grep -n "next_up\|analyze\|today" 
Exit: 0
Output:
            # Opened with no person's yes (216): the page marks autopilot's.
            "opened_by": rec.get("opened_by"),
        }  # fmt: skip
        if entry["mode"] == "manual" or rec["stage"] == "test":
            # The record a gate run by hand left (`sdlc.py gate`); a factory run's gate is its own
            # while it builds, and at `test` the hand gate clears the approver's `gate` reasons.
            entry["gate"] = read(
                sdlc.factory_records.HAND_GATE.as_posix(),
                lambda: sdlc.hand_gate(folder, home, trunk),
                None,
            )
            problems += (entry["gate"] or {}).get("problems", [])
        if entry["mode"] == "factory":
            entry.update(sdlc.factory_records.card_reading(folder, problems))
    2:12025-    a = analyze(root)
    4:12027-        # The factory's autopilot reads its candidates here (216 R10): `next_up()`'s items, in
    10:12033-        found = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
    15:12038-        print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"]},
    23:12046-    # A problem here, not in `analyze()`: every change refuses to start without a base branch,
    31:12054-    # Here, not in `analyze()`: a stale base is a nudge, and `vet --strict` refuses on any problem.

### Call 10

Command:
    grep -n "^def \|^@pytest\|^[A-Z_]* = " tests/test_board.py | head -150
Exit: 0
Output:
    1215:@pytest.mark.portable
    1216:def test_the_open_drawer_keeps_tab_inside_it() -> None:
    1237:def _escalated(root: Path, name: str, stage: str, commit=()) -> Path:
    1248:@pytest.mark.portable
    1249:def test_each_factory_signal_counts_only_at_its_stage(repo) -> None:
    1282:@pytest.mark.portable
    1283:def test_a_file_that_wont_read_needs_the_person_at_any_stage(repo) -> None:
    1293:@pytest.mark.portable
    1294:def test_a_restarted_factory_card_is_in_build_with_its_old_decision_as_a_file(served) -> None:
    1315:@pytest.mark.portable
    1316:def test_a_card_with_a_problem_never_names_close(repo) -> None:
    1336:PRECEDENCE = [
    1393:BOTH = {
    1418:def _in_states(*states: dict) -> dict | None:
    1431:@pytest.mark.portable
    1432:@pytest.mark.parametrize(
    1438:def test_a_card_in_two_states_names_the_higher_ones_step(high, low) -> None:
    1450:@pytest.mark.portable
    1451:def test_a_card_with_a_problem_and_a_decision_names_both(repo) -> None:
    1462:@pytest.mark.portable

### Call 11

Command:
    sed -n 20,132p tests/test_board.py && sed -n 560,660p tests/test_board.py && sed -n 740,760p tests/test_board.py && sed -n 1185,1240p tests/test_board.py
Exit: 0
Output:
        assert trap, "the trap's handler"
        body = trap.group(1)
        assert "querySelectorAll(FOCUSABLE)" in body and "e.preventDefault()" in body
        assert "e.shiftKey" in body and ".contains(document.activeElement)" in body
        handler = r'document\.addEventListener\("keydown", \(e\) => \{(.*?)\n\}\);'
        keys = re.search(handler, script, re.S)
        assert keys and "if (!open) return;" in keys.group(1)
        assert 'e.key === "Escape"' in keys.group(1) and 'e.key === "Tab"' in keys.group(1)
        assert "trapTab(e)" in keys.group(1)
        assert "back.focus()" in script, "focus returns to the card that opened it"
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        assert re.search(r'<div class="doc" tabindex="0"[^>]*aria-label="[^"]+"', page), (
            "the scrolling pane is a stop of the trap's, not a way out"
        )


    def _escalated(root: Path, name: str, stage: str, commit=()) -> Path:
        """A factory change in a worktree of its own, as a run leaves one the approver escalated: a
        round built and reviewed, `decision.md` saying ESCALATE, and `stage:` at whatever the person's
        answer moved it to."""

### Call 12

Command:
    grep -n "def test_\|RECORD_NAMES\|names a record\|spells\|SPEC_DRAFT\|spec-draft" tests/test_modules.py | head -60
Exit: 0
Output:
    663:def test_the_board_and_close_read_records_through_sdlc() -> None:
    678:def test_the_record_readers_live_in_factory_records() -> None:
    682:    assert not RECORD_NAMES - defined, f"the module lacks {sorted(RECORD_NAMES - defined)}"
    684:        left = (RECORD_NAMES | OLD_NAMES) & _defined(_tree(path))
    693:def test_no_factory_record_is_named_outside_its_reader() -> None:
    731:def test_every_shared_name_is_the_factorys() -> None:
    772:def test_sub_lines_is_the_factorys(lines) -> None:
    780:def test_reconsider_section_is_the_factorys(text) -> None:
    816:def test_both_park_readers_read_a_record_alike(text) -> None:
    823:def test_park_records_read_back_what_the_factory_writes() -> None:
    834:def test_both_park_caps_cut_a_record_alike(minutes) -> None:
    850:def test_both_gate_readers_read_the_command_and_tail_alike(tmp_path, text) -> None:
    864:def test_land_ask_re_reads_the_factorys_path(tmp_path) -> None:
    875:def test_spec_sessions_is_the_spec_writers_file() -> None:
    885:def test_look_seen_is_the_decide_skills_answer() -> None:
    905:def test_preview_cut_is_a_pinned_copy() -> None:
    913:def test_preview_cut_keeps_forty_lines(script: Path) -> None:
    938:def test_the_exit_rule_is_one_rule() -> None:
    970:def test_the_bands_figures_are_autopilots(tmp_path, n) -> None:
    1002:def test_agents_md_names_every_state_write_and_factory_read() -> None:

### Call 13

Command:
    sed -n 480,770p tests/test_modules.py && sed -n 1000,1018p tests/test_modules.py
Exit: 0
Output:
    def test_agents_md_names_every_state_write_and_factory_read() -> None:
        """245 R19: AGENTS.md names the ship marker among the writes made with no WAIT (251 R17: with
        its review rounds), and
        autopilot's state, its run lock and the run's report folder among core's reads of the
        factory."""
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        for name in ("SHIP_MARKER", "UPDATE_CACHE", "CI_CACHE", "AUTOPILOT_STATE",
                     "AUTOPILOT_RUN_LOCK", ".sdlc/reports/autopilot/"):  # fmt: skip
            assert name in agents, name
        updates = agents[agents.index("**Updates:") :]
        updates = " ".join(updates[: updates.index("\n\n")].split())
        assert "SHIP_MARKER" in updates and "three writes made with no WAIT" in updates
        # 251 R17: the marker also holds ship's review rounds, and a deep diff's blobs are said.
        assert "review rounds" in updates and "hash-object -w" in updates
        reads = agents[agents.index("**The factory:") :]
        reads = reads[: reads.index("\n\n")]
        assert "AUTOPILOT_STATE" in reads and "AUTOPILOT_RUN_LOCK" in reads

### Call 14

Command:
    grep -n "[\"'][^\"' ]*opened[^\"' ]*[\"']" scripts/*.py scripts/trackers/*.py | grep -v factory_records | head -30; grep -n "entry\.md\|seeds" scripts/*.py | grep -v factory_records.py | head
Exit: 0
Output:
    scripts/closing.py:384:    if sdlc.frontmatter_list(text, "opened") is None:
    scripts/closing.py:388:        return None, "lead=bad-opened"
    scripts/closing.py:395:            return None, "lead=bad-opened"
    scripts/board.py:271:            "opened": len(changes),
    scripts/board.py:388:        "opened_by": rec.get("opened_by"),
    scripts/retro.py:700:    "lead=bad-opened": "opened: unreadable",
    scripts/sdlc.py:1074:    opened_by = frontmatter_list(text, "opened_by") or []
    scripts/sdlc.py:1077:    rec["opened_by"] = opened_by[0] if opened_by == list(OPENED_BY) else None
    scripts/sdlc.py:11837:    if rec.get("opened_by"):
    scripts/sdlc.py:11839:        undone += f"  · opened by {rec['opened_by']}"
    scripts/retro.py:310:    (`unlinked`, from before the doc) or say `none`, and those by their seeds' themes; the open
    scripts/retro.py:392:    """The closed changes serving no outcome, by the `Theme:` of the seeds their `idea:` names, as
    scripts/retro.py:393:    the register held them at each change's base: ship deletes a change's seeds on its branch, so
    scripts/retro.py:395:    under `(no theme)` when none of its seeds has one. Rows by count, then theme; `recurring` at
    scripts/retro.py:442:def _work_class(rec: dict, seeds: list[dict], process: bool) -> dict:
    scripts/retro.py:445:    when none does. `seeds` are the register's entries its `idea:` and `fixes:` name, as its base
    scripts/retro.py:453:    if any(sdlc.is_bug(e) for e in seeds):
    scripts/retro.py:459:    if any(sdlc.is_nit(e) for e in seeds):
    scripts/retro.py:461:    theme = next((t for e in seeds if (t := sdlc.entry_theme(e)) in DEBT_THEMES), None)
    scripts/retro.py:487:        seeds = [e for e in entries if any(sdlc.ref_matches(r, e) for r in refs)]

### Call 15

Command:
    grep -n "^ENTRY_RE\|^SEEDS\|^ENTRY_TITLE_RE\|^DRAFT_TITLE_RE\|^SEED_" scripts/sdlc.py scripts/board.py scripts/retro.py scripts/closing.py; grep -n "^ENTRY_RE" -A2 scripts/sdlc.py; grep -n "def frontmatter\b\|^def frontmatter(" -A12 plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    scripts/sdlc.py:189:ENTRY_RE = re.compile(r"^##\s*\[(\d{4}-\d{2}-\d{2})-(\d+)\]\s*\[([^\]]+)\]\s*(.+)$")
    189:ENTRY_RE = re.compile(r"^##\s*\[(\d{4}-\d{2}-\d{2})-(\d+)\]\s*\[([^\]]+)\]\s*(.+)$")
    190-# A heading from before ids, `[2026-10-17]` with no count, read for good where history is: an
    191-# older intent's `idea:` may hold a whole heading (`_seed_title`). Never an entry.
    923:def frontmatter(text: str) -> dict[str, str]:
    924-    """The `key: value` lines of a `---` block, as text. Enough for `tier` and `stage`."""
    925-    lines = text.splitlines()
    926-    if not lines or lines[0].strip() != "---":
    927-        return {}
    928-    out: dict[str, str] = {}
    929-    for line in lines[1:]:
    930-        if line.strip() == "---":
    931-            break
    932-        key, sep, value = line.partition(":")
    933-        if sep:
    934-            out[key.strip()] = value.strip()
    935-    return out

### Call 16

Command:
    sed -n 1,120p tests/test_board_browser.py && grep -n "_next_themes\|def nit_entries" scripts/*.py && grep -n "def test_.*next_up\|def test_.*status_all\|def test_.*themes" tests/test_sdlc.py | head -20
Exit: 0
Output:
            assert page.evaluate(IN_DRAWER)
        page.keyboard.press("Shift+Tab")
        assert page.evaluate(IN_DRAWER)

        # A poll that finds the change moved rebuilds every card: the node the drawer opened from is
        # gone, and focus has to find the new one.
        old = card.element_handle()
        folder = next(root.glob(f".claude/worktrees/{name}/.sdlc/work/{name}"))
        (folder / "notes.md").write_text("# Notes\n", encoding="utf-8", newline="\n")
        page.wait_for_function("(el) => !el.isConnected", arg=old)

        page.keyboard.press("Escape")
        assert page.evaluate("() => document.getElementById('drawer').hidden")
        assert page.evaluate("() => document.activeElement.dataset.change") == name


    # The text nodes a card and its fold draw in the stop colour, as `[class, text]`: each element
    scripts/sdlc.py:1671:def nit_entries(root: Path) -> tuple[list[dict], list[str]]:
    scripts/sdlc.py:8135:    themes, grouped = _next_themes(items, every + pending, nits, today, command, nits_command)
    scripts/sdlc.py:8174:def _next_themes(

### Call 17

Command:
    ls tests/fixtures/board/ && cat tests/fixtures/board/build.sh | head -60 && ls tests/fixtures/board/changes && grep -n "inbox\|next_up(" tests/test_sdlc.py | head -30
Exit: 0
Output:
    014-draft-notify
    gates
    527:    (tmp_path / ".sdlc" / "work" / "inbox.md").write_text(
    539:    (tmp_path / ".sdlc" / "work" / "inbox.md").write_text(
    549:    promotion, `[seed]`, while work/inbox.md now says `[building]`, so the match is on the title."""
    555:    (tmp_path / ".sdlc" / "work" / "inbox.md").write_text(
    573:    (tmp_path / ".sdlc" / "work" / "inbox.md").write_text(
    597:def test_a_hosts_inbox_and_notes_templates_win(tmp_path: Path) -> None:
    598:    for name in ("inbox.md", "notes.md"):
    1753:    (root / ".sdlc" / "work" / "inbox.md").write_text(
    2402:    register = root / ".sdlc" / "work" / "inbox.md"
    2405:    _git(root, "add", "--", ".sdlc/work/inbox.md")
    2520:    assert (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8") == ideas
    2531:    assert (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8") == ideas
    2548:    assert (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8") == IDEAS
    2549:    assert ".sdlc/work/inbox.md" not in _staged(root)
    2560:        and (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8") == IDEAS
    2759:    assert (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8") == IDEAS
    2771:    assert (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8") == IDEAS
    3360:    (root / ".sdlc" / "work" / "inbox.md").write_text(

### Call 18

Command:
    grep -n "next_up" tests/*.py | head -20
Exit: 0
Output:
    tests/test_autopilot.py:386:            data = {"next_up": {"items": ITEMS}}
    tests/test_autopilot.py:677:            return 0, {"next_up": {"items": self.items}, "outcomes": self.outcomes}, ""
    tests/test_autopilot.py:1614:    """R10 through the real `sdlc.py` (no stand-in for `_sdlc`): `status --json` gives `next_up`'s
    tests/test_autopilot.py:1925:    assert why is None and items, "next_up is still read"
    tests/test_autopilot.py:2080:        return 0, {"next_up": {"items": items}, "direction": direction}, ""
    tests/test_bugs.py:236:    return sdlc.next_up(root, sdlc.load_config(root)[0], [], date(2026, 10, 25))["items"]
    tests/test_bugs.py:239:def test_next_up_puts_bugs_first_most_severe_then_oldest(tmp_path: Path) -> None:
    tests/test_bugs.py:626:def test_a_bug_an_open_change_fixes_leaves_next_up_and_the_count(
    tests/test_bugs.py:632:    items = sdlc.next_up(root, sdlc.load_config(root)[0], a["open"], date(2026, 10, 25))["items"]
    tests/test_bugs.py:1050:        nxt = sdlc.next_up(root, sdlc.load_config(root)[0], sdlc.analyze(root)["open"],
    tests/test_factory_seed.py:793:    `open-seed` reads `next_up` again and refuses, running no `new` and keeping the folder."""
    tests/test_factory_seed.py:1155:    found = sdlc.next_up(root, sdlc.load_config(root)[0], [], date.today())["items"]
    tests/test_inbox.py:196:    return sdlc.next_up(root, sdlc.load_config(root)[0], open_changes or [], date(2026, 10, 25))
    tests/test_inbox.py:199:def test_next_up_waits_on_an_id_and_names_each_command_by_id(tmp_path: Path) -> None:
    tests/test_inbox.py:211:def test_next_up_leaves_out_the_seed_an_open_change_names_by_id(tmp_path: Path) -> None:
    tests/test_next_up.py:1:"""What `status` puts forward once the open changes are done: `next_up()` over the main checkout's
    tests/test_next_up.py:18:    spec = importlib.util.spec_from_file_location("sdlc_next_up", ROOT / "scripts" / "sdlc.py")
    tests/test_next_up.py:90:    return sdlc.next_up(root, sdlc.load_config(root)[0], open_changes or [], TODAY)
    tests/test_next_up.py:133:def test_next_up_is_empty_without_registers(tmp_path: Path, capsys, monkeypatch) -> None:
    tests/test_next_up.py:157:def test_next_up_skips_a_seed_an_open_change_builds(tmp_path: Path) -> None:

### Call 19

Command:
    sed -n 1,132p tests/test_next_up.py && grep -n "Theme:\|After:\|Severity\|Cost:" tests/test_next_up.py | head -20
Exit: 0
Output:
    65:    line = f"\nAfter: {after}\n" if after else ""
    76:        f"Theme: {theme}\nPaths: `scripts/drafts.py`\nCost: {cost}\nValue: low\n"
    247:    # No `Priority:` or `Theme:` line anywhere: the order is today's, and nothing has a theme
    336:    """R7 (nit 2026-10-25-15): an open milestone and a dangling `After:` both read the closed
    412:        "2026-10-04-1: a nit has no Priority: its Cost: and Value: rank it",
    427:        _entry("2026-10-05", "Drafts lose their title", "bug", "Severity: high"),
    429:        _entry("2026-10-07", "Urgent bug", "bug", "Severity: low", "Priority: high"),
    456:        _entry("2026-10-05", "Drafts lose their title", "bug", "Severity: high"),
    457:        _entry("2026-10-06", "Follows a shipped one", "idea", 'After: "Reopen drafts"'),
    501:        _entry("2026-10-01", "Share drafts", "idea", "Theme: drafts"),
    502:        _entry("2026-10-02", "Sync drafts", "idea", "Theme: drafts"),
    503:        _entry("2026-10-03", "Lint the docs", "idea", "Theme: docs"),
    565:        _entry("2026-10-02", "Share drafts", "idea", "Theme: drafts"),
    566:        _entry("2026-10-03", "Drafts lose their title", "bug", "Severity: high", "Theme: drafts"),
    592:        _entry("2026-10-13", "Share drafts", "idea", "Theme: drafts"),
    708:        _entry("2026-10-02", "Share drafts", "idea", 'After: "Reopen drafts"'),
    709:        _entry("2026-10-03", "Drafts lose their title", "bug", "Severity: high"),
    711:        _entry("2026-10-05", "Merge drafts", "idea", "Theme: drafts"),
    730:        _entry("2026-10-02", "Drafts lose their title", "bug", "Severity: high"),
    737:    themed = [e.replace("doing.\n", "doing.\nTheme: drafts\n", 1) for e in plain[:3]]

### Call 20

Command:
    grep -n "^def _entry" -A8 tests/test_next_up.py && sed -n 1,60p tests/test_sdlc.py | grep -n "sdlc =\|^def \|import" && sed -n 1671,1700p scripts/sdlc.py && grep -n "def entry_issues" -A10 scripts/sdlc.py
Exit: 0
Output:
                "theme": (fields.get("Theme") or "").strip(),
                "title": e["title"],
                "raised": e["date"],
                "by": raised.group(1) if raised else None,
                "pass": raised.group(2) if raised else None,
                "paths": [p.strip().strip("`") for p in paths.split(",") if p.strip()],
                "cost": fields.get("Cost"),
                "value": fields.get("Value"),
                "text": " ".join(e["text"]),
    1638:def entry_issues(entry: dict) -> list[int] | None:
    1639-    """The issue numbers an entry's `Issue:` line names, in order, the first the others' parent;
    1640-    [] with no line, None when a value on it isn't `#N`."""
    1641-    raw = entry["fields"].get("Issue")
    1642-    if not raw:
    1643-        return []
    1644-    out = []
    1645-    for part in raw.split(","):
    1646-        m = ISSUE_REF_RE.match(part.strip())
    1647-        if not m:
    1648-            return None

### Call 21

Command:
    grep -n "def _seed_state" -A20 scripts/sdlc.py && sed -n 40,60p tests/test_sdlc.py && grep -n "def _repo\b\|def _git\b\|def _init\|^def _write" tests/test_sdlc.py | head
Exit: 0
Output:
    sdlc = _load()


    INTENT = """\
    ---
    id: 007
    slug: reopen-drafts
    tier: 2
    stage: build
    created: 2026-10-01
    updated: 2026-10-05
    idea:
    ---

    # 007 — Reopen saved drafts

    ## Problem

    737:def _git(root: Path, *args: str) -> str:
    747:def _repo(tmp_path: Path, trunk: str = "main") -> Path:

### Call 22

Command:
    grep -n "def ideas_of" -A12 scripts/sdlc.py && sed -n 737,775p tests/test_sdlc.py
Exit: 0
Output:
            (root / ".sdlc" / "config.toml").write_text(f'[git]\nbase = "{trunk}"\n', "utf-8")
        _git(root, "init", "-q", "-b", trunk)
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        return root


    def _sibling(root: Path, name: str) -> Path:
        tree = root.parent / name
        _git(root, "worktree", "add", "-q", "-b", name, str(tree), "main")
        return tree


    def test_next_id_reads_the_main_checkout_from_a_worktree(tmp_path: Path) -> None:
        """A worktree reading only its own work/ would hand out a number the main checkout already
        holds. Run from the worktree, it reads the main checkout's."""
        root = _repo(tmp_path)
        tree = _sibling(root, "side")
        _change(root, "020-in-the-main-checkout", _fm(id="020"))
        assert sdlc.next_id(sdlc.main_root(tree)) == "021"

### Call 23

Command:
    cat >> tests/test_sdlc.py <<'EOF'


    def test_next_up_rows_carry_their_entry_lines(tmp_path: Path, monkeypatch) -> None:
        """287 R2: a seed row carries its `Severity:`, `Priority:`, `Issue:` and `After:` lines, and a
        nit row its `Cost:`, for the board's register view; the printed text never shows them."""
        monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))
        root = _repo(tmp_path)
        (root / ".sdlc" / "work").mkdir(parents=True)
        (root / ".sdlc" / "work" / "inbox.md").write_text(
            "# Ideas\n\nSeeds, not a backlog.\n\n"
            "## [2026-10-01-1] [idea] Reopen drafts\n\nWhy.\n\n"
            "## [2026-10-02-1] [bug] Drafts lose their title\n\nWhy.\nSeverity: high\n"
            'Priority: high\nIssue: #12\nAfter: "Reopen drafts"\n\n'
            "## [2026-10-03-1] [nit] A small thing in drafts\n\nTheme: drafts\n"
            "Paths: `scripts/drafts.py`\nCost: S\nValue: low\n"
            "Raised by: 001-reopen-drafts (correctness)\n\n",
            encoding="utf-8",
        )
        # An open change builds the seed the bug comes after, so the bug is ready, not waiting.
        building = [{"id": "009", "slug": "reopen-drafts", "ideas": ["2026-10-01-1"]}]
        found = sdlc.next_up(root, sdlc.load_config(root)[0], building, date(2026, 10, 25))
        bug = next(i for i in found["items"] if i["id"] == "2026-10-02-1")
        assert bug["severity"] == "high" and bug["priority"] == "high"
        assert bug["issues"] == [12] and bug["after"] == ["Reopen drafts"]
        rows = [r for g in found["all"] for r in g["items"]]
        assert next(r for r in rows if r["id"] == "2026-10-02-1") == bug
        nit = next(r for r in rows if r["id"] == "2026-10-03-1")
        assert nit["cost"] == "S" and nit["issues"] == [] and nit["after"] == []
    EOF
    uv run --group dev pytest -q tests/test_sdlc.py::test_next_up_rows_carry_their_entry_lines 2>&1 | tail -5
Exit: 0
Output:
    tests/test_sdlc.py:3466: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_sdlc.py::test_next_up_rows_carry_their_entry_lines - KeyErr...
    1 failed in 0.90s

### Call 24

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text(encoding="utf-8")
    old = '''        row = {"rule": rule, "label": label, "title": e["title"], "id": e["id"],
                   "kind": entry_kind(e), "theme": entry_theme(e), "issues": entry_issues(e),
                   "age_days": _age_days({"created": e["date"]}, today)}  # fmt: skip
            return row | {"command": command([row])}'''
    new = '''        row = {"rule": rule, "label": label, "title": e["title"], "id": e["id"],
                   "kind": entry_kind(e), "theme": entry_theme(e), "issues": entry_issues(e),
                   "age_days": _age_days({"created": e["date"]}, today)}  # fmt: skip
            # The entry's own lines, for the board's register view (287): status prints none of them.
            row |= {"severity": e["fields"].get("Severity") if is_bug(e) else None,
                    "priority": entry_priority(e), "after": list(e["after"])}  # fmt: skip
            return row | {"command": command([row])}'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = "    themes, grouped = _next_themes(items, every + pending, nits, today, command, nits_command)"
    new = ("    themes, grouped = _next_themes(\n"
           "        items, every + pending, nits, today, command, nits_command, waiting=pending\n"
           "    )")
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''    nits_command: Callable[[str], str],
    ) -> tuple[list[dict], list[dict]]:'''
    new = '''    nits_command: Callable[[str], str],
        waiting: list[dict] = (),
    ) -> tuple[list[dict], list[dict]]:'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''    with the command that takes a theme's ideas as one change, `command`'s for them (284)."""'''
    new = '''    with the command that takes a theme's ideas as one change, `command`'s for them (284), and its
        `waiting` seeds, in register order, with no command: none can start yet (287)."""'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''                  "age_days": _age_days({"created": n["raised"]}, today),
                      "command": nits_command(n["theme"])}
                     for n in nits if (n["theme"] or None) == name]  # fmt: skip'''
    new = '''                  "age_days": _age_days({"created": n["raised"]}, today),
                      "cost": n["cost"], "issues": [], "after": [],
                      "command": nits_command(n["theme"])}
                     for n in nits if (n["theme"] or None) == name]  # fmt: skip'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''        grouped.append({"theme": t["theme"], "items": rows, "command": group})'''
    new = '''        held = [{"id": e["id"], "title": e["title"], "kind": entry_kind(e),
                     "age_days": _age_days({"created": e["date"]}, today),
                     "issues": entry_issues(e), "after": list(e["after"])}
                    for e in waiting if entry_theme(e) == name]  # fmt: skip
            grouped.append({"theme": t["theme"], "items": rows, "command": group, "waiting": held})'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_sdlc.py::test_next_up_rows_carry_their_entry_lines 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 0.88s

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text(encoding="utf-8")
    s = s.replace("    waiting: list[dict] = (),\n) -> tuple", "    waiting: list[dict],\n) -> tuple", 1)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q -n auto tests/test_next_up.py tests/test_inbox.py tests/test_bugs.py tests/test_sdlc.py tests/test_autopilot.py tests/test_factory_seed.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 99%]
    .                                                                        [100%]
    577 passed in 59.41s

### Call 26

Command:
    sed -n 12030,12050p scripts/sdlc.py && grep -n "def analyze" -A30 scripts/sdlc.py | grep -n "write\|today\|return" | head
Exit: 0
Output:
        arg("--json", action="store_true", help="Next up's ranked items as JSON, for the factory"),
    )
    def cli_status(root: Path, home: Path, args) -> int:
        a = analyze(root)
        if getattr(args, "json", False):
            # The factory's autopilot reads its candidates here (216 R10): `next_up()`'s items, in
            # rank order, each with its `id`, `group`, `rule`, `label`, `kind` and `theme`. Read-only.
            # Beside them, the direction doc's open goals and milestones, a run's goal (231 R1), and
            # the product doc's open outcome ids, null with no doc: the `serves:` an intent autopilot
            # opens may name (253).
            cfg = load_config(home)[0]
            found = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
            product = product_doc(home, cfg)
            outcomes = None if product is None else [
                i["id"] for i in product["items"] if i["status"] == "open"
            ]  # fmt: skip
            print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"]},
    1:1901:def analyze(root: Path, today: date | None = None) -> dict:
    2:1902-    today = today or date.today()
    15:1915-        rec["age_days"] = _age_days(rec, today)

### Call 27

Command:
    sed -n 1,20p tests/test_board.py && tail -30 tests/test_board.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_a_card_autopilot_opened_carries_its_mark(repo) -> None:
        """245 R18: a card carries `opened_by` from its intent; the page marks it only when it is
        autopilot's, as text."""
        folder = _worktree(repo, "044-ap-opened", 1, "build")
        intent = folder / "intent.md"
        intent.write_text(
            intent.read_text(encoding="utf-8").replace("idea:\n", "idea:\nopened_by: autopilot\n"),
            encoding="utf-8", newline="\n",
        )  # fmt: skip
        cards = _cards(repo)
        assert cards["044-ap-opened"]["opened_by"] == "autopilot"
        assert cards["001-reopen-drafts"]["opened_by"] is None
        html = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        lines = [line for line in html.splitlines() if "opened_by" in line]
        assert len(lines) == 1, lines
        assert re.search(
            r'c\.opened_by === "autopilot" \? h\("span", \{ class: "badge autopilot" \}, "autopilot"\)',
            lines[0],
        ), lines[0]

### Call 28

Command:
    cat >> tests/test_board.py <<'EOF'


    # ---------------------------------------------------------------- the register and seed drafts (287)

    # A register as `status` ranks it: a high-priority bug and a plain idea under `drafts`, an idea
    # waiting on that one under `docs`, and a nit in each theme.
    REGISTER = """\
    # Ideas

    Seeds, not a backlog.

    ## [2026-11-01-1] [idea] Reopen drafts

    Why it's worth doing.
    Theme: drafts

    ## [2026-11-02-1] [bug] Drafts lose their title

    Why it's worth fixing.
    Severity: high
    Priority: high
    Theme: drafts
    Issue: #12

    ## [2026-11-03-1] [idea] Document reopening

    Why it's worth doing.
    Theme: docs
    After: "Reopen drafts"

    ## [2026-11-04-1] [nit] A small thing in drafts

    Theme: drafts
    Paths: `scripts/drafts.py`
    Cost: S
    Value: low
    Raised by: 001-reopen-drafts (correctness)

    ## [2026-11-05-1] [nit] A small thing in docs

    Theme: docs
    Paths: `docs/drafts.md`
    Cost: M
    Value: low
    Raised by: 001-reopen-drafts (docs)
    """


    def _register(root: Path) -> None:
        _write(root / ".sdlc" / "work" / "inbox.md", REGISTER)


    def _status_next(root: Path) -> dict:
        a = sdlc.analyze(root)
        return sdlc.next_up(root, sdlc.load_config(root)[0], a["open"], date.fromisoformat(a["today"]))


    @pytest.mark.portable
    def test_the_register_is_status_s_ranking(repo, monkeypatch) -> None:
        """287 R1, R3: the board's register is `next_up()`'s, as `status` calls it: its count the
        themes' counts summed, its groups `all` in order, its next the first item; a waiting seed
        shows only under its theme's `waiting`, with what it waits on."""
        monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))
        _register(repo)
        reg = board.state(repo)["register"]
        found = _status_next(repo)
        assert reg["count"] == sum(sum(t["counts"].values()) for t in found["themes"]) == 5
        assert reg["groups"] == found["all"] and [g["theme"] for g in reg["groups"]][:2] == [
            "drafts", "docs"
        ]  # fmt: skip
        assert reg["next"] == found["items"][0] and reg["next"]["id"] == "2026-11-02-1"
        rows = [r["id"] for g in reg["groups"] for r in g["items"]]
        held = [(g["theme"], w) for g in reg["groups"] for w in g["waiting"]]
        assert "2026-11-03-1" not in rows
        assert [(t, w["id"], w["after"]) for t, w in held] == [
            ("docs", "2026-11-03-1", ["Reopen drafts"])
        ]
        assert "command" not in held[0][1]
        assert len(rows) + len(held) == reg["count"]
        json.dumps(reg)


    @pytest.mark.portable
    def test_a_register_that_wont_read_is_a_problem_not_a_failure(repo, monkeypatch) -> None:
        """287: `next_up()` raising is the register's `problem`; the rest of the state still comes."""

        def broken(*_a, **_k):
            raise ValueError("bad register")

        monkeypatch.setattr(sdlc, "next_up", broken)
        st = board.state(repo)
        assert st["register"] == {"problem": "the register couldn't be read: bad register"}
        assert len(st["changes"]) == 5
    EOF
    grep -n "^from datetime" tests/test_board.py
Exit: 0
Output:
    21:from datetime import UTC, datetime

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text(encoding="utf-8")
    s = s.replace("from datetime import UTC, datetime\n", "from datetime import UTC, date, datetime\n", 1)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "register" 2>&1 | tail -4
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_register_is_status_s_ranking - KeyError:...
    FAILED tests/test_board.py::test_a_register_that_wont_read_is_a_problem_not_a_failure
    2 failed, 397 deselected in 1.26s

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.py")
    s = p.read_text(encoding="utf-8")
    old = '''    _mark_unattended(home, changes)
        return {
            "board": MARKER, "repo": home.name, "repo_id": _repo_id(home), "trunk": trunk, "at": now,
            "changes": changes, "autopilot": autopilot_band(home, now),
        }  # fmt: skip
    '''
    new = '''    _mark_unattended(home, changes)
        return {
            "board": MARKER, "repo": home.name, "repo_id": _repo_id(home), "trunk": trunk, "at": now,
            "changes": changes, "autopilot": autopilot_band(home, now),
            "register": register(root, home, cfg),
            "seed_drafts": sdlc.factory_records.seed_drafts(home, now),
        }  # fmt: skip


    def register(root: Path, home: Path, cfg: dict) -> dict:
        """The register as `status` ranks it (287): one `next_up()` call on the open changes `status`
        passes it, reshaped and never re-ranked. `count` is its themes' counts summed (every ready or
        waiting idea and bug no open change builds, and every open nit), `groups` its `all`, in order,
        and `next` its first item, or None. A register that won't read is a `problem`, never a 500."""
        try:
            a = sdlc.analyze(root)
            found = sdlc.next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
        except Exception as e:
            return {"problem": f"the register couldn't be read: {e}"}
        return {
            "count": sum(sum(t["counts"].values()) for t in found["themes"]),
            "groups": found["all"],
            "next": found["items"][0] if found["items"] else None,
        }
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    s = s.replace("from datetime import UTC, datetime\n", "from datetime import UTC, date, datetime\n", 1)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    grep -n "^from datetime" scripts/board.py
Exit: 0
Output:
    56:from datetime import UTC, date, datetime

### Call 31

Command:
    cat >> tests/test_board.py <<'EOF'


    SEED_DRAFT = """\
    ---
    id: NNN
    slug: draft-folders
    tier: {tier}
    stage: intent
    ---

    {heading}

    ## Problem

    Written.
    """


    def _seed_folder(
        root: Path, lead: str, tier: str | None = None, heading: str = "# NNN — Folders for drafts",
        more: tuple[str, ...] = (),
    ) -> Path:  # fmt: skip
        """A seed group's private folder as `factory.py seed` leaves it: `entry.md` holding the lead's
        entry and `more`'s, and, with a `tier`, the supervisor's draft `intent.md`."""
        folder = root / ".sdlc" / "reports" / "seeds" / lead
        _write(folder / "entry.md", "\n".join(
            f"## [{i}] [idea] Draft folders {n}\n\nWhy it's worth doing.\n"
            for n, i in enumerate((lead, *more))
        ))  # fmt: skip
        if tier is not None:
            _write(folder / "intent.md", SEED_DRAFT.format(tier=tier, heading=heading))
        return folder


    def _drafts(root: Path) -> dict[str, dict]:
        return {d["seed"]: d for d in board.state(root)["seed_drafts"]}


    @pytest.mark.portable
    def test_a_seed_folder_shows_a_card_until_it_opens(served) -> None:
        """287 R4, R6: a seed folder with `entry.md` is a card in `/state.json`, named by its lead and
        titled by its draft's heading, else its lead entry's; a folder without `entry.md`, or one
        `open-seed` has opened, shows nothing, and none shows once the folder is gone."""
        root, url, _ = served
        folder = _seed_folder(root, "2026-11-06-1", "1", more=("2026-11-07-1",))
        _seed_folder(root, "2026-11-08-1", "1", heading="# A draft with no NNN heading")
        (root / ".sdlc" / "reports" / "seeds" / "2026-11-09-1").mkdir()

        def cards() -> dict[str, dict]:
            st = json.loads(_get(url + "/state.json")[1])
            return {d["seed"]: d for d in st["seed_drafts"]}

        got = cards()
        assert sorted(got) == ["2026-11-06-1", "2026-11-08-1"]
        assert got["2026-11-06-1"] == {
            "seed": "2026-11-06-1", "ids": ["2026-11-06-1", "2026-11-07-1"],
            "title": "Folders for drafts", "tier": "1", "state": "waits", "since": None,
            "problems": [],
        }  # fmt: skip
        assert got["2026-11-08-1"]["title"] == "Draft folders 0", "the lead entry's title"
        _write(folder / "opened", "042-draft-folders\n")
        assert "2026-11-06-1" not in cards()
        shutil.rmtree(folder)
        assert "2026-11-06-1" not in cards() and "2026-11-08-1" in cards()


    @pytest.mark.portable
    def test_a_seed_card_says_whether_its_spec_writer_runs_or_its_draft_waits(repo) -> None:
        """287 R5, R6: a card's state is `intent` with no draft, `specifying` while the newest
        spec-writer session has no costs row and is younger than AGENT_TIMEOUT (`since` its sessions
        file's mtime), `waits` for a Tier 1's draft or a Tier 2's spec draft, else `undrafted`; a file
        that won't read is a problem line, never a failure."""
        records = sdlc.factory_records
        _seed_folder(repo, "2026-11-10-1")
        running = _seed_folder(repo, "2026-11-11-1", "2")
        _write(running / "runs" / "spec-writer.sessions", "s-1\n")
        drafted = _seed_folder(repo, "2026-11-12-1", "2")
        _write(drafted / "runs" / "spec-writer.sessions", "s-1\n")
        _write(drafted / "runs" / "costs.jsonl", '{"session": "s-1", "usd": 1.0}\n')
        _write(drafted / "runs" / "spec-draft.md", "# spec\n")
        _seed_folder(repo, "2026-11-13-1", "2")
        stale = _seed_folder(repo, "2026-11-14-1", "2")
        _write(stale / "runs" / "spec-writer.sessions", "s-1\n")
        old = time.time() - records.AGENT_TIMEOUT - 60
        os.utime(stale / "runs" / "spec-writer.sessions", (old, old))
        broken = _seed_folder(repo, "2026-11-15-1", "2")
        (broken / "intent.md").write_bytes(b"---\ntier: 2\n---\n\n# NNN \xff\xfe\n")

        got = _drafts(repo)
        assert {k: v["state"] for k, v in got.items()} == {
            "2026-11-10-1": "intent", "2026-11-11-1": "specifying", "2026-11-12-1": "waits",
            "2026-11-13-1": "undrafted", "2026-11-14-1": "undrafted", "2026-11-15-1": "undrafted",
        }  # fmt: skip
        mtime = (running / "runs" / "spec-writer.sessions").stat().st_mtime
        assert got["2026-11-11-1"]["since"] == mtime
        assert all(got[k]["since"] is None for k in got if k != "2026-11-11-1")
        assert got["2026-11-10-1"]["tier"] is None and got["2026-11-12-1"]["tier"] == "2"
        assert got["2026-11-10-1"]["title"] == "Draft folders 0"
        assert got["2026-11-15-1"]["title"] == "Draft folders 0"
        assert len(got["2026-11-15-1"]["problems"]) == 1
        assert got["2026-11-15-1"]["problems"][0].startswith("intent.md couldn't be read")
        assert all(not got[k]["problems"] for k in got if k != "2026-11-15-1")
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 32

Command:
    cat >> scripts/factory_records.py <<'EOF'


    # ---------------------------------------------------------------- a seed's private folder (287)
    #
    # `/sdlc-factory:build <register id>` drafts a seed group in `.sdlc/reports/seeds/<lead>/` in the
    # main checkout before any change exists: `entry.md` (the group's entries, in order), the draft
    # `intent.md`, and for a Tier 2 the spec-writer's `runs/` records. `open-seed` writes `opened` the
    # moment the change is made, then removes the folder. The board shows each folder as a card until
    # then, read here under `factory.py`'s names, pinned by `tests/test_modules.py`.
    SEEDS = REPORTS / "seeds"
    SEED_ENTRY = "entry.md"
    SEED_OPENED = "opened"
    ENTRY_RE = re.compile(r"^##\s*\[(\d{4}-\d{2}-\d{2}-\d+)\]\s*\[[^\]]+\]")
    DRAFT_TITLE_RE = re.compile(r"^# NNN — (.+?)\s*$", re.M)
    ENTRY_TITLE_RE = re.compile(r"^##\s*\[[^\]]+\]\s*\[[^\]]+\]\s*(.*?)\s*$", re.M)
    SEED_STATES = ("intent", "specifying", "waits", "undrafted")


    def seed_entries(text: str) -> list[tuple[str, str]]:
        """A seed folder's `entry.md` as `(id, text)` pairs, in order: a copy of `factory.py`'s
        `seed_entries()`, pinned by a test."""
        found: list[tuple[str, list[str]]] = []
        for line in text.splitlines():
            if m := ENTRY_RE.match(line):
                found.append((m.group(1), []))
            if found:
                found[-1][1].append(line)
        return [(i, "\n".join(lines).strip() + "\n") for i, lines in found]


    def _draft_tier(text: str) -> str | None:
        """The `tier:` line of a draft's frontmatter, as text, as `factory.py`'s `frontmatter()`
        reads it; None without one."""
        lines = text.splitlines()
        if not lines or lines[0].strip() != "---":
            return None
        for line in lines[1:]:
            if line.strip() == "---":
                break
            key, sep, value = line.partition(":")
            if sep and key.strip() == "tier":
                return value.strip()
        return None


    def seed_draft(folder: Path, now: float) -> dict | None:
        """A seed folder's card: None with no `entry.md` (as `factory.py`'s `_other_folders()` skips
        one) or with `opened` (the change it opened has its own card). Else `seed` (the folder's lead),
        `ids` (`entry.md`'s, in order), `title` (the draft's `# NNN — <title>`, else the lead entry's
        heading title), `tier` (the draft's `tier:` line, as text), `state` and `since`, and
        `problems`, one line for each file that won't read. `state` is one of SEED_STATES, by the rule
        `specifying()` applies to a change: `intent` with no draft; `specifying` while the newest
        spec-writer session has no `runs/costs.jsonl` row and its sessions file is younger than
        AGENT_TIMEOUT at `now` (`since` that file's mtime); `waits` for a Tier 1's draft, or a Tier 2's
        `runs/spec-draft.md`; else `undrafted`. A draft whose tier won't read follows a Tier 2's rule.
        Never raises on a file's contents."""
        if not (folder / SEED_ENTRY).is_file() or (folder / SEED_OPENED).exists():
            return None
        problems: list[str] = []

        def read(rel: str) -> str | None:
            path = folder / rel
            if not path.is_file():
                return None
            try:
                return path.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError) as e:
                problems.append(f"{rel} couldn't be read: {e}")
                return None

        entries = seed_entries(read(SEED_ENTRY) or "")
        draft = read("intent.md")
        m = DRAFT_TITLE_RE.search(draft or "")
        lead = ENTRY_TITLE_RE.search(entries[0][1]) if entries else None
        title = m.group(1) if m else lead.group(1) if lead else ""
        tier = _draft_tier(draft) if draft is not None else None
        since = None
        if not (folder / "intent.md").exists():
            state = "intent"
        elif tier is not None and tier != "2":
            state = "waits"
        else:
            sessions = read(SPEC_SESSIONS.as_posix())
            ids = (sessions or "").split()
            rows = _json_rows(read(COSTS.as_posix()) or "") if ids else []
            try:
                mtime = (folder / SPEC_SESSIONS).stat().st_mtime if ids else None
            except OSError:
                mtime = None
            if (
                ids
                and mtime is not None
                and ids[-1] not in {row.get("session") for row in rows}
                and now - mtime < AGENT_TIMEOUT
            ):
                state, since = "specifying", mtime
            elif (folder / SPEC_DRAFT).is_file():
                state = "waits"
            else:
                state = "undrafted"
        return {"seed": folder.name, "ids": [i for i, _ in entries], "title": title, "tier": tier,
                "state": state, "since": since, "problems": problems}  # fmt: skip


    def seed_drafts(home: Path, now: float) -> list[dict]:
        """Every seed folder under the main checkout's SEEDS that is still a draft (`seed_draft()`), in
        name order; none when the folder isn't there or won't list."""
        try:
            folders = sorted(p for p in (home / SEEDS).iterdir() if p.is_dir())
        except OSError:
            return []
        return [card for f in folders if (card := seed_draft(f, now)) is not None]
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "register or seed" 2>&1 | tail -8
Exit: 0
Output:
    >       assert len(st["changes"]) == 5
    E       AssertionError: assert 4 == 5
    E        +  where 4 = len([{'change': '001-reopen-drafts', 'id': '001', 'slug': 'reopen-drafts', 'title': '001 — Reopen drafts', ...}, {'change'...ft export', ...}, {'change': '004-draft-purge', 'id': '004', 'slug': 'draft-purge', 'title':

    tests/test_board.py:4091: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_a_register_that_wont_read_is_a_problem_not_a_failure
    1 failed, 3 passed, 397 deselected in 2.25s

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text(encoding="utf-8")
    old = '''    assert st["register"] == {"problem": "the register couldn't be read: bad register"}
        assert len(st["changes"]) == 5'''
    new = '''    assert st["register"] == {"problem": "the register couldn't be read: bad register"}
        assert len(st["changes"]) == 4'''
    s = s.replace(old, new, 1)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "register or seed" 2>&1 | tail -2
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed, 397 deselected in 3.97s

### Call 34

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    s = p.read_text(encoding="utf-8")
    old = '''    # 262: a Reconsider section, filed as a look.
        "RECONSIDER_LOOK", "reconsider_look",
    }  # fmt: skip'''
    new = '''    # 262: a Reconsider section, filed as a look.
        "RECONSIDER_LOOK", "reconsider_look",
        # 287: a seed's private folder, for the board's seed cards.
        "SEEDS", "SEED_ENTRY", "SEED_OPENED", "ENTRY_RE", "DRAFT_TITLE_RE", "ENTRY_TITLE_RE",
        "seed_entries", "seed_draft", "seed_drafts",
    }  # fmt: skip'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''UNRELATED = {("sdlc.py", "MOVES_RE")}'''
    new = '''UNRELATED = {("sdlc.py", "MOVES_RE")}
    # `sdlc.py`'s `ENTRY_RE` reads a register heading's parts; the module's is the factory's, splitting
    # a seed folder's `entry.md`.
    UNRELATED |= {("sdlc.py", "ENTRY_RE")}'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''def _comparable(value) -> bool:'''
    new = '''# 287 R7: a seed folder's names, which only the module spells: a string naming the folder or its
    # `entry.md`, and a path joined with its `opened` marker.
    SEED_NAMES = ("seeds/", "entry.md")


    def _names_a_seed_file(source: str) -> list[str]:
        """R7's checker: each string literal in `source`, outside a docstring and holding no
        whitespace, that is `seeds` or names SEED_NAMES, and each `/ "opened"` path join."""
        tree = ast.parse(source)
        hits = [
            f"line {node.lineno}: {node.value!r}"
            for node in _strings(tree)
            if not any(ch.isspace() for ch in node.value)
            and (node.value == "seeds" or any(name in node.value for name in SEED_NAMES))
        ]
        hits += [
            f"line {node.lineno}: / 'opened'"
            for node in ast.walk(tree)
            if isinstance(node, ast.BinOp)
            and isinstance(node.op, ast.Div)
            and isinstance(node.right, ast.Constant)
            and node.right.value == "opened"
        ]
        return hits


    def test_no_seed_folder_is_named_outside_its_reader() -> None:
        """287 R7: no core script but the module spells a seed folder's names; the checker is shown
        to catch each first."""
        assert _names_a_seed_file('p = home / ".sdlc" / "reports" / "seeds"\\n')
        assert _names_a_seed_file('p = f"{home}/.sdlc/reports/seeds/{lead}"\\n')
        assert _names_a_seed_file('p = folder / "entry.md"\\n')
        assert _names_a_seed_file('done = (folder / "opened").exists()\\n')
        assert not _names_a_seed_file('n = state["counts"]["opened"]\\n')
        assert not _names_a_seed_file('def f():\\n    """Reads `entry.md`."""\\n')
        scripts = [*(ROOT / "scripts").glob("*.py"), *(ROOT / "scripts" / "trackers").glob("*.py")]
        found = {
            p.name: hits
            for p in sorted(scripts)
            if p != RECORDS_PY and (hits := _names_a_seed_file(p.read_text(encoding="utf-8")))
        }
        assert not found, f"a seed folder's name outside factory_records.py: {found}"


    # Seed folders as `factory.py seed` and the supervisor leave them: a group of two with a Tier 2
    # draft, a Tier 1 draft, one with no draft yet, and a draft with no `# NNN — ` heading.
    SEED_SAMPLES = {
        "2026-11-06-1": (
            "## [2026-11-06-1] [idea] Draft folders\\n\\nWhy.\\n\\n## [2026-11-07-2] [bug] Lost\\n\\n"
            "Severity: high\\n",
            "---\\nid: NNN\\nslug: draft-folders\\ntier: 2\\n---\\n\\n# NNN — Folders for drafts\\n",
        ),
        "2026-11-08-1": (
            "## [2026-11-08-1] [nit] A small thing\\n\\nTheme: drafts\\n",
            "---\\ntier:   1  \\nslug: small-thing\\n---\\n\\n# NNN — A small thing, fixed\\n",
        ),
        "2026-11-09-1": ("## [2026-11-09-1] [idea] Undrafted\\n\\nWhy.\\n", None),
        "2026-11-10-1": (
            "## [2026-11-10-1] [idea] Headless\\n",
            "---\\ntier: 2\\nslug: headless\\n---\\n\\n# Not the template's heading\\n",
        ),
    }


    def test_the_seed_reader_is_a_pinned_copy(tmp_path) -> None:
        """287 R7: the module's seed reader and `factory.py`'s `seed_ids()` and `_seed_draft()` agree
        on a folder's ids, tier and, where the draft has its heading, title; and both split
        `entry.md` alike (`seed_entries()`)."""
        records = _load("factory_records_seeds", RECORDS_PY)
        factory = _load("factory_seeds_theirs", FACTORY_PY)
        for lead, (entry, draft) in SEED_SAMPLES.items():
            folder = tmp_path / lead
            folder.mkdir()
            (folder / "entry.md").write_text(entry, encoding="utf-8", newline="\\n")
            if draft is not None:
                (folder / "intent.md").write_text(draft, encoding="utf-8", newline="\\n")
            card = records.seed_draft(folder, 0.0)
            assert records.seed_entries(entry) == factory.seed_entries(entry), lead
            assert card["ids"] == factory.seed_ids(folder), lead
            _, meta, title = factory._seed_draft(folder)
            assert card["tier"] == meta.get("tier"), lead
            if draft is not None and factory.DRAFT_TITLE_RE.search(draft):
                assert card["title"] == title, lead
        assert card["title"] == "Headless", "with no heading, the lead entry's title"


    def _comparable(value) -> bool:'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_modules.py 2>&1 | tail -4
Exit: 0
Output:
    tests/test_modules.py:756: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_no_seed_folder_is_named_outside_its_reader
    1 failed, 64 passed in 7.32s

### Call 35

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_no_seed_folder_is_named_outside_its_reader 2>&1 | grep -E "^E" | head -5
Exit: 0
Output:
    E       AssertionError: a seed folder's name outside factory_records.py: {'retro.py': ["line 646: 'seeds'", "line 635: 'seeds'", "line 1953: 'seeds'"], 'sdlc.py': ["line 7887: 'seeds'", "line 9207: 'seeds'", "line 7804: 'seeds'", "line 7774
    E       assert not {'retro.py': ["line 646: 'seeds'", "line 635: 'seeds'", "line 1953: 'seeds'"], 'sdlc.py': ["line 7887: 'seeds'", "line 9207: 'seeds'", "line 7804: 'seeds'", "line 7774: 'seeds'", "line 7932: 'seeds'", "line 7930: 'seeds'"

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    s = p.read_text(encoding="utf-8")
    old = '''# 287 R7: a seed folder's names, which only the module spells: a string naming the folder or its
    # `entry.md`, and a path joined with its `opened` marker.
    SEED_NAMES = ("seeds/", "entry.md")


    def _names_a_seed_file(source: str) -> list[str]:
        """R7's checker: each string literal in `source`, outside a docstring and holding no
        whitespace, that is `seeds` or names SEED_NAMES, and each `/ "opened"` path join."""
        tree = ast.parse(source)
        hits = [
            f"line {node.lineno}: {node.value!r}"
            for node in _strings(tree)
            if not any(ch.isspace() for ch in node.value)
            and (node.value == "seeds" or any(name in node.value for name in SEED_NAMES))
        ]
        hits += [
            f"line {node.lineno}: / 'opened'"
            for node in ast.walk(tree)
            if isinstance(node, ast.BinOp)
            and isinstance(node.op, ast.Div)
            and isinstance(node.right, ast.Constant)
            and node.right.value == "opened"
        ]
        return hits'''
    new = '''# 287 R7: a seed folder's names, which only the module spells: a string naming the folder or its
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
            f"line {node.lineno}: / {node.right.value!r}"
            for node in ast.walk(tree)
            if isinstance(node, ast.BinOp)
            and isinstance(node.op, ast.Div)
            and isinstance(node.right, ast.Constant)
            and node.right.value in SEED_PARTS
        ]
        return hits'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    s = s.replace('''    assert not _names_a_seed_file('n = state["counts"]["opened"]\\n')''',
     '''    assert not _names_a_seed_file('n = state["counts"]["opened"] + by["seeds"]\\n')''', 1)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_modules.py 2>&1 | tail -2
Exit: 0
Output:
    .................................................................        [100%]
    65 passed in 33.52s

### Call 37

Command:
    cp scripts/factory_records.py /tmp/fr287.bak && python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/factory_records.py")
    s = p.read_text(encoding="utf-8")
    s = s.replace('            return value.strip()\n    return None', '            return value\n    return None', 1)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_modules.py::test_the_seed_reader_is_a_pinned_copy 2>&1 | tail -2; cp /tmp/fr287.bak scripts/factory_records.py && rm /tmp/fr287.bak && git diff --stat
Exit: 0
Output:
    FAILED tests/test_modules.py::test_the_seed_reader_is_a_pinned_copy - Asserti...
    1 failed in 0.08s
     scripts/board.py           |  21 ++++-
     scripts/factory_records.py | 112 ++++++++++++++++++++++++++
     scripts/sdlc.py            |  18 ++++-
     tests/test_board.py        | 197 ++++++++++++++++++++++++++++++++++++++++++++-
     tests/test_modules.py      |  94 +++++++++++++++++++++
     tests/test_sdlc.py         |  28 +++++++
     6 files changed, 465 insertions(+), 5 deletions(-)

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text(encoding="utf-8")
    old = '''    _in_train(root, "stack", 1, "030-draft-land")
        _git(root, "add", "-A")
        common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
        before = _git(root, "status", "--porcelain", "--ignored")
        listed = sorted(p.name for p in common.iterdir())
        for path in ("/", "/state.json", "/file?change=003-draft-export&path=decision.md"):
            _get(url + path)
        st = json.loads(_get(url + "/state.json")[1])
        assert {c["change"]: c for c in st["changes"]}["016-draft-tags"]["progress"]["step"] == "review"
        _get(url + "/state.json", "POST")
        assert _git(root, "status", "--porcelain", "--ignored") == before
        assert sorted(p.name for p in common.iterdir()) == listed, "nothing new in the git common dir"
    '''
    new = '''    _in_train(root, "stack", 1, "030-draft-land")
        # 287 R8: a register and seed folders, one with its spec-writer running, read and left alone.
        _register(root)
        _write(root / ".sdlc" / "reports" / ".gitignore", "*\\n")
        running = _seed_folder(root, "2026-11-11-1", "2")
        _write(running / "runs" / "spec-writer.sessions", "s-1\\n")
        _seed_folder(root, "2026-11-12-1", "1")
        _git(root, "add", "-A")
        common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
        before = _git(root, "status", "--porcelain", "--ignored")
        listed = sorted(p.name for p in common.iterdir())
        reports = root / ".sdlc" / "reports"

        def held() -> dict[str, tuple[bytes, float]]:
            return {p.relative_to(reports).as_posix(): (p.read_bytes(), p.stat().st_mtime)
                    for p in reports.rglob("*") if p.is_file()}  # fmt: skip

        kept = held()
        for path in ("/", "/state.json", "/file?change=003-draft-export&path=decision.md"):
            _get(url + path)
        st = json.loads(_get(url + "/state.json")[1])
        assert {c["change"]: c for c in st["changes"]}["016-draft-tags"]["progress"]["step"] == "review"
        assert st["register"]["count"] == 5 and len(st["seed_drafts"]) == 2
        _get(url + "/state.json", "POST")
        assert _git(root, "status", "--porcelain", "--ignored") == before
        assert held() == kept, "the seed folders are as they were"
        assert sorted(p.name for p in common.iterdir()) == listed, "nothing new in the git common dir"
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''    root, url, _ = served
        (root / "secret.txt").write_text("nope\\n", encoding="utf-8")
        folder = root / ".sdlc" / "work" / "001-reopen-drafts"
        for change, path in [
    '''
    new = '''    root, url, _ = served
        (root / "secret.txt").write_text("nope\\n", encoding="utf-8")
        folder = root / ".sdlc" / "work" / "001-reopen-drafts"
        # 287 R8: a seed folder is a card's, never a file `/file` serves.
        _register(root)
        _seed_folder(root, "2026-11-12-1", "1")
        assert len(json.loads(_get(url + "/state.json")[1])["seed_drafts"]) == 1
        for change, path in [
            ("2026-11-12-1", "intent.md"),
            ("001-reopen-drafts", "../../reports/seeds/2026-11-12-1/intent.md"),
            ("001-reopen-drafts", "../../work/inbox.md"),
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "writes_nothing or never_leaves or three_gets" 2>&1 | tail -2
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 398 deselected in 5.48s

### Call 39

Command:
    cat >> tests/test_board.py <<'EOF'


    @pytest.mark.portable
    def test_the_seeds_view_and_seed_cards_are_built_from_the_state() -> None:
        """287 R9: the header's count is a button that opens the seeds view in the drawer; the view
        reads the register's groups, each group's waiting seeds and its next, marking the next's row;
        seed cards come from `seed_drafts` into Designing; every node by `h()`, none from HTML."""
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        css, script = _page_parts()
        header = page[page.index("<header>") : page.index("</header>")]
        assert re.search(r'<button[^>]*id="seeds"[^>]*type="button"', header), "the count's button"
        view = re.search(r"function seedsView\(reg\) \{(.*?)\n\}", script, re.S)
        assert view, "the view's builder"
        body = view.group(1)
        assert "reg.groups" in body and "g.waiting" in body and "reg.next" in body
        assert "reg.problem" in body and "g.command" in body
        row = re.search(r"function seedRow\(r, next\) \{(.*?)\n\}", script, re.S)
        assert row, "a row's builder"
        for field in ("r.kind", "r.severity", "r.cost", "r.priority", "r.age_days", "r.issues",
                      "r.after", "r.command", "r.id === next.id"):  # fmt: skip
            assert field in row.group(1), field
        assert '"aria-current"' in row.group(1), "the marked row says so to assistive tech too"
        cardfn = re.search(r"function seedCard\(d\) \{(.*?)\n\}", script, re.S)
        assert cardfn and "d.ids" in cardfn.group(1) and "d.state" in cardfn.group(1)
        assert "d.elapsed" in cardfn.group(1), "the time a spec-writer has run"
        assert "st.seed_drafts" in script and 'col.key === "designing"' in script
        assert re.search(r'\$\("seeds"\)\.addEventListener\("click", openSeeds\)', script)
        opener = re.search(r"function openSeeds\(\) \{(.*?)\n\}", script, re.S)
        assert opener and '$("d-files").hidden = true' in opener.group(1)
        assert "seedsView(" in opener.group(1) or "paintSeeds()" in opener.group(1)
        assert ".card.seed" in css
    EOF
    uv run --group dev pytest -q tests/test_board.py::test_the_seeds_view_and_seed_cards_are_built_from_the_state 2>&1 | tail -2
Exit: 0
Output:
    FAILED tests/test_board.py::test_the_seeds_view_and_seed_cards_are_built_from_the_state
    1 failed in 2.78s

### Call 40

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.html")
    s = p.read_text(encoding="utf-8")

    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)

    rep('''[hidden] { display: none !important; }
    </style>''', '''/* The register (287): its count in the header, its view in the drawer, and a seed being drafted
       as a card of its own in Designing, which opens nothing. */
    .seeds-btn {
      font: inherit; font-size: 13px; background: var(--chip); color: var(--ink); border: 1px solid var(--line);
      border-radius: 99px; padding: 1px 10px; cursor: pointer;
    }
    .seeds-btn:hover, .seeds-btn:focus-visible { border-color: var(--accent); outline: none; }
    .card.seed { cursor: default; border-style: dashed; }
    .card.seed:hover { border-color: var(--line); }
    .badge.seed { color: var(--accent); }
    .seeds-view { max-width: 72ch; overflow-wrap: anywhere; }
    .seeds-view h4 { margin: 1.2em 0 .4em; font-size: 14px; }
    .seeds-view h5 { margin: .8em 0 .3em; font-size: 12px; color: var(--muted); text-transform: uppercase; letter-spacing: .04em; }
    .seeds-view ul { list-style: none; margin: 0; padding: 0; }
    .seed-row { padding: 6px 8px; border: 1px solid var(--line); border-radius: 6px; margin: 0 0 6px; }
    .seed-row.next-up { border-left: 3px solid var(--accent); background: var(--ready-bg); }
    [hidden] { display: none !important; }
    </style>''')

    rep('''  <span class="status" id="totals"></span>
    </header>''', '''  <span class="status" id="totals"></span>
      <button class="seeds-btn" id="seeds" type="button" aria-haspopup="dialog" hidden></button>
    </header>''')

    rep('''// A count of seconds as the page shows it, so the render key changes only when what a person''',
    '''// A seed being drafted by `/sdlc-factory:build <register id>` (287), before any change exists:
    // a card of its own in Designing, saying where its draft is. It opens nothing: its folder is
    // private, and `/file` serves only an open change's.
    const SEED_STATE = {
      intent: "drafting its intent",
      specifying: "the spec-writer is running",
      waits: "its draft waits for your yes",
      undrafted: "no spec draft yet",
    };
    function seedCard(d) {
      const running = d.state === "specifying" && d.elapsed !== null && d.elapsed !== undefined;
      return h("div", { class: "card seed", "data-seed": d.seed },
        h("div", { class: "card-top" },
          h("span", { class: "num" }, d.ids.join(", ") || d.seed),
          h("span", { class: "badge seed" }, "seed"),
          d.tier ? h("span", { class: "badge" }, `T${d.tier}`) : null),
        h("div", { class: "title" }, d.title || d.seed),
        h("div", { class: "state" }, SEED_STATE[d.state] || d.state, running ? ` · ${dur(d.elapsed)} so far` : null),
        d.problems.length ? fold(`seed ${d.seed}`, plural(d.problems.length, "problem"), d.problems) : null);
    }

    // One seed in the register's view: what `status --all` prints of it and the lines it carries.
    // The one `status` recommends next is marked, in its text and for assistive tech.
    function seedRow(r, next) {
      const marked = Boolean(next && r.id && r.id === next.id);
      const facts = [
        r.kind,
        r.severity ? `severity ${r.severity}` : r.cost ? `cost ${r.cost}` : null,
        r.priority ? `priority ${r.priority}` : null,
        r.age_days !== null && r.age_days !== undefined ? `${r.age_days}d old` : null,
        ...(r.issues || []).map((n) => `Issue: #${n}`),
        ...(r.after || []).map((t) => `After: "${t}"`),
      ].filter(Boolean);
      return h("li", { class: marked ? "seed-row next-up" : "seed-row", "aria-current": marked ? "true" : null },
        marked ? h("strong", {}, "next: ") : null,
        h("span", { class: "num" }, r.id), " ", r.title,
        h("div", { class: "meta" }, facts.map((f) => h("span", {}, f))),
        r.command ? h("div", { class: "next" }, h("code", {}, r.command)) : null);
    }

    // The register as `status` ranks it, from `st.register` alone: what it recommends next, then each
    // theme's seeds, the command that takes its ideas as one change, and the seeds still waiting.
    function seedsView(reg) {
      if (reg.problem) return [h("p", { class: "flag" }, reg.problem)];
      const next = reg.next;
      const out = [next
        ? h("p", {}, "Next, as status ranks it: ", h("strong", {}, next.id ? `${next.id} ${next.title}` : next.title),
          " ", h("code", {}, next.command))
        : h("p", {}, "Nothing ready to start next.")];
      if (!reg.groups.length) out.push(h("p", { class: "empty" }, "no open seeds"));
      for (const g of reg.groups) {
        out.push(h("section", { class: "seed-group" },
          h("h4", {}, g.theme),
          g.items.length ? h("ul", {}, g.items.map((r) => seedRow(r, next))) : null,
          g.command ? h("div", { class: "next" }, "as one change: ", h("code", {}, g.command)) : null,
          g.waiting.length ? h("h5", {}, "waiting") : null,
          g.waiting.length ? h("ul", {}, g.waiting.map((r) => seedRow(r, null))) : null));
      }
      return out;
    }

    // A count of seconds as the page shows it, so the render key changes only when what a person''')

    rep('''  const key = JSON.stringify([NARROW.matches, st.changes], shownAs);
      if (key === last) return;''', '''  // The register's count, and its view while it is open, follow every poll.
      const reg = st.register;
      const count = !reg ? "" : reg.problem ? "register: can't read" : plural(reg.count, "open seed");
      if ($("seeds").textContent !== count) $("seeds").textContent = count;
      $("seeds").hidden = !reg;
      const regKey = JSON.stringify(reg);
      if (open && open.seeds && regKey !== lastReg) paintSeeds();
      lastReg = regKey;
      // A seed card's elapsed time, from `since` and the state's `at`, as the step track's is.
      const drafts = (st.seed_drafts || []).map((d) => ({ ...d,
        elapsed: d.since === null || d.since === undefined ? null : Math.max(Math.round(st.at - d.since), 0) }));
      const key = JSON.stringify([NARROW.matches, st.changes], shownAs) + JSON.stringify(drafts, shownAs);
      if (key === last) return;''')

    rep('''  const cols = columnOrder().map((col) => {
        const cards = st.changes.filter((c) => c.column === col.key);
        return h("section", { class: `col ${col.key}`, "aria-label": col.label },
          h("div", { class: "col-head" }, h("h2", {}, col.label), h("span", { class: "who" }, col.who),
            h("span", { class: "count" }, cards.length || "")),
          cards.length ? cards.map(card) : h("div", { class: "empty" }, "nothing waiting here"));
      });''', '''  const cols = columnOrder().map((col) => {
        const cards = st.changes.filter((c) => c.column === col.key);
        const seeds = col.key === "designing" ? drafts : [];
        const n = cards.length + seeds.length;
        return h("section", { class: `col ${col.key}`, "aria-label": col.label },
          h("div", { class: "col-head" }, h("h2", {}, col.label), h("span", { class: "who" }, col.who),
            h("span", { class: "count" }, n || "")),
          n ? [...seeds.map(seedCard), ...cards.map(card)] : h("div", { class: "empty" }, "nothing waiting here"));
      });''')

    rep('''let last = "";
    let lastBand = "";''', '''let last = "";
    let lastBand = "";
    let lastReg = "";''')

    rep('''  open = c;
      $("d-title").textContent = c.title || c.change;''', '''  open = c;
      $("d-files").hidden = false;
      $("d-title").textContent = c.title || c.change;''')

    rep('''function closeDrawer() {
      $("scrim").hidden = $("drawer").hidden = true;
      const back = open && document.querySelector(`[data-change="${CSS.escape(open.change)}"]`);''',
    '''// The register's view, in the drawer (287): no file list and no Raw toggle, only the view.
    function openSeeds() {
      if (!shown || !shown.register) return;
      open = { seeds: true, change: null, files: [] };
      asking++;
      $("d-title").textContent = "The register";
      $("d-links").replaceChildren("");
      $("d-files").hidden = true;
      $("d-raw").hidden = true;
      paintSeeds();
      $("scrim").hidden = $("drawer").hidden = false;
      $("d-close").focus();
    }

    function paintSeeds() {
      $("d-doc").replaceChildren(h("div", { class: "seeds-view" }, seedsView(shown.register)));
    }

    function closeDrawer() {
      $("scrim").hidden = $("drawer").hidden = true;
      const back = open && (open.seeds ? $("seeds")
        : document.querySelector(`[data-change="${CSS.escape(open.change)}"]`));''')

    rep('''$("board").addEventListener("click", (e) => {
      const b = e.target.closest(".card");
      if (b) openDrawer(b.dataset.change);
    });''', '''$("board").addEventListener("click", (e) => {
      const b = e.target.closest(".card");
      if (b && b.dataset.change) openDrawer(b.dataset.change);
    });
    $("seeds").addEventListener("click", openSeeds);''')
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q -n auto tests/test_board.py 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_render_key_holds_what_is_shown - Asserti...
    1 failed, 372 passed, 29 skipped in 31.85s

### Call 41

Command:
    grep -n "def test_the_render_key_holds_what_is_shown" -A25 tests/test_board.py
Exit: 0
Output:
    2027-    shown = re.search(r"function shownAs\(k, v\) \{(.*?)\n\}", script, re.S)
    2028-    assert shown, "the replacer"
    2029-    body = shown.group(1)
    2030-    assert re.search(r'k === "touched_ago"\) return ago\(v\)', body)
    2031-    assert re.search(r'k === "elapsed"\)[^\n]*dur\(v\)', body)
    2032-    assert re.search(r'k === "fraction"\)[^\n]*Math\.round\(v \* 100\)', body)
    2033-    assert "Math.round(p.fraction * 100)" in script, "the same percent the bar draws"
    2034-
    2035-
    2036-@pytest.mark.portable
    2037-def test_a_rebuild_puts_focus_back() -> None:
    2038-    """R14: the card that held focus gets it back after a rebuild, unless the drawer is open."""
    2039-    _, script = _page_parts()
    2040-    render = re.search(r"function render\(st\) \{(.*?)\n\}", script, re.S).group(1)
    2041-    held = render.index("document.activeElement")
    2042-    swap = render.index('$("board").replaceChildren(')
    2043-    back = re.search(r'querySelector\(`\[data-change="\$\{CSS\.escape\(held\)\}"\]`\)', render)
    2044-    assert held < swap < back.start(), "read before, restored after"
    2045-    assert re.search(r"if \(held && !open\)", render), "an open drawer keeps its focus"
    2046-    # `open` there is the drawer's: a local of that name in render() is read before it is set,

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.html")
    s = p.read_text(encoding="utf-8")
    old = '''  $("seeds").hidden = !reg;
      const regKey = JSON.stringify(reg);
      if (open && open.seeds && regKey !== lastReg) paintSeeds();
      lastReg = regKey;
      // A seed card's elapsed time, from `since` and the state's `at`, as the step track's is.
      const drafts = (st.seed_drafts || []).map((d) => ({ ...d,
        elapsed: d.since === null || d.since === undefined ? null : Math.max(Math.round(st.at - d.since), 0) }));
      const key = JSON.stringify([NARROW.matches, st.changes], shownAs) + JSON.stringify(drafts, shownAs);
      if (key === last) return;
      last = key;'''
    new = '''  $("seeds").hidden = !reg;
      // A seed card's elapsed time, from `since` and the state's `at`, as the step track's is.
      const drafts = (st.seed_drafts || []).map((d) => ({ ...d,
        elapsed: d.since === null || d.since === undefined ? null : Math.max(Math.round(st.at - d.since), 0) }));
      const key = JSON.stringify([NARROW.matches, st.changes, drafts, reg], shownAs);
      if (key === last) return;
      last = key;
      if (open && open.seeds) paintSeeds();'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    s = s.replace('let last = "";\nlet lastBand = "";\nlet lastReg = "";', 'let last = "";\nlet lastBand = "";', 1)
    p.write_text(s, encoding="utf-8", newline="\n")

    p = Path("tests/test_board.py")
    t = p.read_text(encoding="utf-8")
    old = '''    assert keys == ["[NARROW.matches, st.changes], shownAs"], keys'''
    new = '''    # 287: the seed cards and the register are in the one key too.
        assert keys == ["[NARROW.matches, st.changes, drafts, reg], shownAs"], keys'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    old = '''    assert re.search(r"JSON\\.stringify\\(\\[NARROW\\.matches, st\\.changes\\], shownAs\\)", script), ('''
    new = '''    assert re.search(r"JSON\\.stringify\\(\\[NARROW\\.matches, st\\.changes[^\\]]*\\], shownAs\\)", script), ('''
    assert t.count(old) == 1, "needs-you"
    t = t.replace(old, new)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    grep -n "lastReg" scripts/board.html; uv run --group dev pytest -q -n auto tests/test_board.py 2>&1 | tail -2
Exit: 0
Output:
    ..........................................                               [100%]
    373 passed, 29 skipped in 60.94s (0:01:00)

### Call 43

Command:
    grep -rn "fixtures/board\|FIXTURE" tests/*.py | grep -v "^tests/test_board_browser.py:1[0-9]:" | head -20; cat tests/fixtures/board/serve.sh; uv run --group dev python -c "import playwright; print('pw ok')"
Exit: 0
Output:
    tests/test_evals.py:65:@pytest.mark.parametrize("fixture", FIXTURES)
    tests/test_evals.py:99:    for fixture in FIXTURES[1:]:
    tests/test_evals.py:125:    assert fixture in FIXTURES and flag == "--sandbox", case
    tests/test_evals.py:151:    assert (fixture, flag) == ("set-up", "--sandbox") and fixture in FIXTURES
    tests/test_factory_ui.py:94:    table, wrong = factory._ui_table({"fixture": "tests/fixtures/board/changes"})
    tests/test_factory_ui.py:95:    assert (table["fixture"], wrong) == ("tests/fixtures/board/changes", [])
    tests/test_factory_ui.py:232:FIXTURE_SERVE = """\
    tests/test_factory_ui.py:244:    (tmp_path / "fixture_serve.py").write_text(FIXTURE_SERVE)
    tests/test_update.py:29:FIXTURE = ROOT / "tests" / "fixtures" / "plugin-list.json"
    #!/bin/sh
    # serve.sh <fixture> <port>: the board this checkout's own scripts/sdlc.py serves on <port>, over
    # a scratch repo built inside <fixture>, the copy of changes/ that `factory.py shots` made for this
    # shot (`[ui] serve` in .sdlc/factory.toml). Runs until stopped.
    set -eu
    here=$(cd "$(dirname "$0")" && pwd)
    sh "$here/build.sh" "$1" "$1/drafts"
    cd "$1/drafts"
    exec uv run --quiet --script "$here/../../../scripts/sdlc.py" board --port "$2"
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    pw ok

### Call 44

Command:
    cd <path-to-clone>/.claude/worktrees/287-board-shows-the-register/tests/fixtures/board/changes && cat > inbox.md <<'EOF'
    # Ideas

    Seeds, not a backlog: the register the fixture board's header counts and its view lists.

    ## [2026-11-01-1] [idea] Reopen saved drafts

    Why it's worth doing: a draft closed by mistake is lost.
    Theme: drafts

    ## [2026-11-02-1] [bug] Drafts lose their title on save

    What happens: the title is blank after a save.
    Severity: high
    Priority: high
    Theme: drafts
    Issue: #12

    ## [2026-11-03-1] [idea] Document reopening a draft

    Why it's worth doing: nobody finds the button.
    Theme: docs
    After: "Reopen saved drafts"

    ## [2026-11-04-1] [nit] Name the draft helper for what it does

    Theme: drafts
    Paths: `scripts/drafts.py`
    Cost: S
    Value: low
    Raised by: 003-draft-export (correctness)
    EOF
    cat > seed-entry.md <<'EOF'
    ## [2026-11-20-1] [idea] Folders for drafts

    Why it's worth doing: a long list of drafts has no shape.
    EOF
    cat > seed-intent.md <<'EOF'
    ---
    id: NNN
    slug: draft-folders
    tier: 2
    stage: intent
    ---

    # NNN — Folders for drafts

    ## Problem

    A long list of drafts has no shape.
    EOF
    ls
Exit: 0
Output:
    001-draft-labels
    002-draft-history
    003-draft-export
    004-draft-search
    005-draft-sharing
    006-draft-purge
    007-draft-tags
    008-draft-import
    009-draft-merge
    010-draft-archive
    011-draft-preview
    012-draft-publish
    013-draft-rename
    014-draft-notify
    gates
    inbox.md
    seed-entry.md
    seed-intent.md

### Call 45

Command:
    cd <path-to-clone>/.claude/worktrees/287-board-shows-the-register && sed -n 1705,1765p tests/test_board.py && sed -n 120,262p tests/test_board_browser.py
Exit: 0
Output:
        page = chromium.new_page()
        page.set_default_timeout(PATIENT)
        page.goto(url)
        name = "011-draft-preview"
        card = page.locator(f'.card[data-change="{name}"]')
        card.wait_for()
        assert card.get_attribute("class").split() == ["card", "needs-you"]
        assert card.locator(".flag").count() == 0
        assert page.evaluate(RED_LINES, name) == [["needs", "needs you: fix its 2 problems"]]

        fold = page.locator(f'details.fold[data-fold="{name}"]')
        assert fold.get_attribute("open") is None
        assert fold.locator("summary").inner_text().strip() == "2 problems"
        fold.locator("summary").click()
        unfolded = page.evaluate(UNFOLDED, name)
        assert len(unfolded) == 2 and unfolded[0].startswith("findings.md: ## Evidence: `$ uv run")
        assert unfolded[0].endswith("src/drafts.py` has no `exit:` line"), unfolded
        assert unfolded[1].startswith("reviews/round-1/code.md holds no VERDICT"), unfolded
        cut = fold.locator("code[title]").first
        assert cut.inner_text().endswith("…") and len(cut.inner_text()) < 48

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    t = p.read_text(encoding="utf-8")
    old = '''    cards = {c["change"]: c for c in board.state(repo)["changes"]}
        assert set(cards) == {p.name for p in (FIXTURE / "changes").iterdir() if p.is_dir()}'''
    new = '''    st = board.state(repo)
        cards = {c["change"]: c for c in st["changes"]}
        assert set(cards) == {p.name for p in (FIXTURE / "changes").iterdir() if p.is_dir()}
        # 287: a register for the header's count and view, and a seed whose spec-writer runs.
        assert st["register"]["count"] == 4 and st["register"]["next"]["id"] == "2026-11-02-1"
        assert any(g["waiting"] for g in st["register"]["groups"]), "a waiting seed"
        assert [(d["seed"], d["state"]) for d in st["seed_drafts"]] == [("2026-11-20-1", "specifying")]'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t, encoding="utf-8", newline="\n")

    p = Path("tests/test_board_browser.py")
    t = p.read_text(encoding="utf-8")
    t += '''

    @pytest.mark.browser
    def test_the_register_count_opens_the_seeds_view(board_url, chromium) -> None:
        """287 R9: the header's count opens the register in the drawer, `status`'s next seed marked
        and named at the top, focus kept inside and back on the count once it closes; a seed being
        drafted is a card in Designing saying its spec-writer runs."""
        root, url = board_url
        page = chromium.new_page()
        page.set_default_timeout(PATIENT)
        page.goto(url)
        count = page.locator("#seeds")
        page.wait_for_function("() => /open seed/.test(document.getElementById('seeds').textContent)")
        assert count.inner_text() == "4 open seeds"

        seed = page.locator('section.designing .card.seed[data-seed="2026-11-20-1"]')
        assert seed.locator(".state").inner_text().startswith("the spec-writer is running")
        assert seed.locator(".title").inner_text() == "Folders for drafts"

        count.click()
        assert page.evaluate("() => document.activeElement.id") == "d-close"
        assert page.evaluate("() => document.getElementById('d-files').hidden")
        marked = page.locator(".seed-row.next-up")
        assert marked.count() == 1 and marked.get_attribute("aria-current") == "true"
        assert "2026-11-02-1" in marked.inner_text() and "severity high" in marked.inner_text()
        assert "Drafts lose their title on save" in page.locator("#d-doc p").first.inner_text()
        assert 'After: "Reopen saved drafts"' in page.locator("#d-doc").inner_text()

        for _ in range(page.evaluate(FOCUSABLE) + 1):
            page.keyboard.press("Tab")
            assert page.evaluate(IN_DRAWER)
        page.keyboard.press("Escape")
        assert page.evaluate("() => document.getElementById('drawer').hidden")
        assert page.evaluate("() => document.activeElement.id") == "seeds"
    '''
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_board_browser.py tests/test_board.py::test_the_board_fixture_shows_every_card_state 2>&1 | tail -4
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........                                                                 [100%]
    8 passed in 117.72s (0:01:57)

### Call 47

Command:
    grep -n -i "board" README.md | head -20; grep -n "The board" docs/REFERENCE.md
Exit: 0
Output:
    14:| `/sdlc:dashboard` | to watch it: a live board of every open change in your browser, on localhost. Read-only |
    747:**The board.** `/sdlc:dashboard` runs `sdlc.py board [--port N]` (5170 unless named), which serves
    890:pre-approved, since it runs a command: no skill runs it, and ship's own gate is unchanged. The board

### Call 48

Command:
    sed -n 745,800p docs/REFERENCE.md; grep -n "dashboard\|board" README.md
Exit: 0
Output:
    Ship's own script steps write the marker with `--shipping`, as `sdlc-ship.<NNN-slug>.json` in the
    git common dir, never in a checkout; `ship` removes it, and one an interrupted ship left stops
    counting after three hours.
    A change whose worktree is stopped mid-rebase (by `resolve`, or a landing) keeps its card, shipped
    or not, with a
    `rebasing` badge, its branch read from the rebase's own record, and `sdlc.py resolve`'s
    `--continue` or `--abort` as its next step, saying that `--abort` keeps the resolved work under
    `refs/sdlc/end/<branch>`; a factory landing whose agent is resolving the conflict says so, its
    next step to wait for it, or `/sdlc-factory:land NNN` if its session ended. A card with a file
    that won't read names that as its next step, at any
    stage. Its next step follows its `needs you:` line: a decision still to make (`decide D<n>`) is
    named first, before the problem a card also has; on an escalation at `test`, a decision or
    default to confirm makes it `/sdlc-factory:decide NNN for D2 and 1 default`, then `/sdlc:ship`; a blocking decision at
    `build` names the session running `/sdlc-factory:build NNN`, which asks it again when rerun. A stop
    record that won't read is a stop, its next step `read runs/stopped.md`, on the board as in
    `/sdlc:status`.
    Each card gives the change's tier,
    artifacts, open questions, undone notes, findings, how far behind `main` it is, when it was last
    touched, and the command to run next; a change the factory ran on (its folder holds `runs/`) adds
    14:| `/sdlc:dashboard` | to watch it: a live board of every open change in your browser, on localhost. Read-only |

### Call 49

Command:
    sed -n 800,830p docs/REFERENCE.md; sed -n 8,20p README.md
Exit: 0
Output:
    place in a train (`2 of 3`) and
    what it waits on there (`waiting to stack on 140`), the current step timed against closed
    changes' landings (each step's time is kept in `runs/land-times.jsonl` as the next replaces it),
    or, for a step with no history or one that is open-ended (a conflict, a fix, a mend, a paid case
    run, a turn in a train), its elapsed time and `running`, never a made-up bar; and a stopped
    landing marked at its step with why, in Landing before its commit and after. Its next step names the landing, not
    `/sdlc:close` or `/sdlc:ship`, while it runs; once it stops, the card is in Needs you (`landing
    plan.

    | Skill | When |
    |---|---|
    | `/sdlc:setup` | once per repo, and after each update: set it up, or refresh what the update changed |
    | `/sdlc:status` | any time: where every change stands, and the one thing to do next. Read-only |
    | `/sdlc:dashboard` | to watch it: a live board of every open change in your browser, on localhost. Read-only |
    | `/sdlc:intent` | to start a change: say why, in your words; it gets its own worktree and branch |
    | `/sdlc:spec` | for a substantial (Tier 2) change: numbered requirements and the design |
    | plan mode | to build: Claude reads the code, you approve the plan, then it implements |
    | `/sdlc:ship` | when it's built: the gate, a review in passes, one commit |
    | `/sdlc:close` | after ship: land it on `main` and tidy away its worktree and branch |
    | `/sdlc:drop` | for a change that won't ship: record why, and keep what it cost |

### Call 50

Command:
    sed -n 830,860p docs/REFERENCE.md
Exit: 0
Output:
    and never creating it, and `runs/land-step.md` alone never claims a live loop. While
    `/sdlc-factory:autopilot` runs, the page has a red border and a band at the top: its time used and
    left, its cost against its cap, its review debt and change risk against their limits, the wave
    under way, the changes it opened, built, landed and parked, and its calls waiting for review,
    linked to the run's `escalations.md`. It is read from autopilot's state and run lock in the git
    common dir, opened read-only and never created, the lock tried only when the state exists. Once
    the run ends, the band says when and why, with a link to its `summary.md`, for a day; a run whose
    loop died says it was interrupted. A card autopilot opened carries an `autopilot` mark. A
    click opens
    any file in the change's folder, a markdown file rendered (its text never parsed as HTML; a link
    followed only to the web, in a new tab, or to another file of the change) with a `Raw` toggle for
    its exact text. It writes nothing, answers only `GET` for the page, `/state.json`,
    `/file` (one file inside the folder of a change it shows) and `/autopilot` (the current run's
    `escalations.md` or `summary.md`), refuses a request naming another host,
    and a second `board` on a port this repo's board holds says so rather than starting again (each
    board's `/state.json` names its repo by a hash of the main checkout's path, never the path);
    another repo's board on the port, or anything else, is a refusal naming the port. `--port 0` takes
    a port the OS picks, and prints it. A running board serves `board.py` and `sdlc.py` as they are
    on disk, loading the pair afresh when either (or a module beside them) changes, so a change that
    lands needs no restart; a file that won't load leaves it serving the pair it had, and the page

### Call 51

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md")
    s = p.read_text(encoding="utf-8")
    old = '''`scripts/factory_records.py`, as `status`, the hand gate and close do, its copies of `factory.py`'s
    parsing pinned by `tests/test_modules.py`, and the page builds every node with `textContent`, never
    from a string of HTML.'''
    new = '''`scripts/factory_records.py`, as `status`, the hand gate and close do, its copies of `factory.py`'s
    parsing pinned by `tests/test_modules.py`, and the page builds every node with `textContent`, never
    from a string of HTML. Its register is one `next_up()` call, as `status` makes it, reshaped and
    never ranked again (`register()`), and a seed group the factory drafts before any change exists
    is a card of its own from its folder under `.sdlc/reports/seeds/` (`seed_drafts()`), never a
    change, so it enters neither `column()` nor `needs_of()`.'''
    assert s.count(old) == 1, "board"
    s = s.replace(old, new)
    old = '''`escalations.md` and `summary.md`), for the board's band (`autopilot_band()`), and the base'''
    new = '''`escalations.md` and `summary.md`), for the board's band (`autopilot_band()`), a seed group's
    private folder, `.sdlc/reports/seeds/<lead>/`, for the board's seed cards (`seed_drafts()`), and the base'''
    assert s.count(old) == 1, "factory"
    s = s.replace(old, new)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    git diff --stat
Exit: 0
Output:
     AGENTS.md                     |   8 +-
     README.md                     |   2 +-
     docs/REFERENCE.md             |  14 ++-
     scripts/board.html            | 120 ++++++++++++++++++-
     scripts/board.py              |  21 +++-
     scripts/factory_records.py    | 112 ++++++++++++++++++
     scripts/sdlc.py               |  18 ++-
     tests/fixtures/board/build.sh |  15 +++
     tests/test_board.py           | 262 +++++++++++++++++++++++++++++++++++++++++-
     tests/test_board_browser.py   |  34 ++++++
     tests/test_modules.py         |  94 +++++++++++++++
     tests/test_sdlc.py            |  28 +++++
     12 files changed, 711 insertions(+), 17 deletions(-)

### Call 52

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.py")
    s = p.read_text(encoding="utf-8")
    old = '''opened read-only, never created, and the lock tried only when the state exists.
    `/state.json` names its repo by `repo_id`'''
    new = '''opened read-only, never created, and the lock tried only when the state exists.
    `register` is the register as `status` ranks it, one `sdlc.next_up()` call reshaped and never
    ranked again (`register()`), and `seed_drafts` each seed group `/sdlc-factory:build <register id>`
    is drafting before any change exists, read from its folder under `.sdlc/reports/seeds/` by
    `factory_records.seed_drafts()`: a card the page puts in Designing, never a change, and never a
    file `/file` serves.
    `/state.json` names its repo by `repo_id`'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s, encoding="utf-8", newline="\n")
    p = Path("scripts/factory_records.py")
    s = p.read_text(encoding="utf-8")
    old = '''lives here, and nothing else in core opens one of those files its own way or spells its name'''
    new = '''lives here, and so does the reader of a seed group's private folder, `.sdlc/reports/seeds/<lead>/`,
    which the board shows before any change exists; nothing else in core opens one of those files its
    own way or spells its name'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev ruff format scripts tests && uv run --group dev ruff check scripts tests
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file reformatted, 146 files left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (101 > 100)
        --> tests/test_board.py:4029:101
         |
    4029 | # ---------------------------------------------------------------- the register and seed drafts (287)
         |                                                                                                     ^
    4030 |
    4031 | # A register as `status` ranks it: a high-priority bug and a plain idea under `drafts`, an idea
         |

    Found 1 error.

### Call 53

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text(encoding="utf-8")
    s = s.replace("# ---------------------------------------------------------------- the register and seed drafts (287)",
                  "# ------------------------------------------------------------ the register and seed drafts (287)", 1)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    git diff --stat -- scripts tests | tail -1; uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check .
Exit: 0
Output:
     9 files changed, 701 insertions(+), 16 deletions(-)
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    375 files already formatted
    [This command modified 1 file you've previously read: tests/test_board.py. Call Read before editing.]

### Call 54

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 287
Exit: 0
Output:
    ........................................................................ [ 73%]
    ........................................................................ [ 74%]
    ........................................................................ [ 76%]
    ........................................................................ [ 77%]
    ........................................................................ [ 79%]
    ........................................................................ [ 80%]
    ........................................................................ [ 82%]
    ........................................................................ [ 83%]
    ........................................................................ [ 85%]
    ........................................................................ [ 86%]
    ........................................................................ [ 88%]
    ........................................................................ [ 89%]
    ........................................................................ [ 91%]
    ........................................................................ [ 92%]
    ........................................................................ [ 94%]
    ........................................................................ [ 95%]
    ........................................................................ [ 97%]
    ........................................................................ [ 98%]
    ................................................
    Command did not complete within its 600s timeout and was moved to the background (ID: brzb5a9gf). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-287-board-shows-the-register/0f7

### Call 55

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-287-board-shows-the-register/0f75e4b3-b8cb-437b-a293-fe37c57b5016/tasks/brzb5a9gf.output; for i in $(seq 100); do grep -q "short test summary\|passed in\|failed in" "$f" && break; sleep 5; done; grep -n "FAILED\|passed\|failed\|Error" "$f" | tail -15
Exit: 0
Output:
    3:All checks passed!
    87:tests/test_feature_map.py:337: AssertionError
    89:FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [1...
    90:1 failed, 4701 passed, 30 skipped in 486.07s (0:08:06)

### Call 56

Command:
    awk 'length > 100 {print NR": "length}' AGENTS.md && grep -n "private folder, \`.sdlc/reports/seeds" -A2 AGENTS.md
Exit: 0
Output:
    12: 103
    198: 134
    307: 105
    307:private folder, `.sdlc/reports/seeds/<lead>/`, for the board's seed cards (`seed_drafts()`), and the base
    308-branch's `[ui]` and the screenshot sets under
    309-`.sdlc/reports/shots/<change>/`, for ship's UI review (`_ui_at()`, `_current_shots()`), and its

### Call 57

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py::test_agents_md_names_every_state_write_and_factory_read
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .........F.                                                              [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [198] == []
    E
    E         Left contains one more item: 198
    E         Use -v to get more diff

    tests/test_feature_map.py:337: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [1...
    1 failed, 10 passed in 18.91s

### Call 58

Command:
    sed -n 196,200p AGENTS.md; git diff AGENTS.md | head -30
Exit: 0
Output:
    -from a string of HTML. Its `/state.json` names its repo by `repo_id`, a hash of the main checkout's
    +from a string of HTML. Its register is one `next_up()` call, as `status` makes it, reshaped and
    +never ranked again (`register()`), and a seed group the factory drafts before any change exists
    +is a card of its own from its folder under `.sdlc/reports/seeds/` (`seed_drafts()`), never a
    +change, so it enters neither `column()` nor `needs_of()`. Its `/state.json` names its repo by `repo_id`, a hash of the main checkout's
     path, so a second `board` calls a port's board its own only when the ids match (`cmd_board()`); a
     train card says it runs unattended only while another process holds the train's run lock, which the
     board opens read-only, never creating it, and tries only while a train is under way. Its docstring;
    @@ -300,8 +303,9 @@ open defaults in `decisions.md` in the landing's own form (`cmd_ship()`'s `--con
     reads the train's run lock, for the board
     (`train_run_held()`), autopilot's state and run lock in the git common dir (`AUTOPILOT_STATE`,
     `AUTOPILOT_RUN_LOCK`) and its run's report folder, `.sdlc/reports/autopilot/<id>/` (its costs,
    -`escalations.md` and `summary.md`), for the board's band (`autopilot_band()`), and the base
    -branch's `[ui]` and the screenshot sets under
    +`escalations.md` and `summary.md`), for the board's band (`autopilot_band()`), a seed group's
    +private folder, `.sdlc/reports/seeds/<lead>/`, for the board's seed cards (`seed_drafts()`), and
    +the base branch's `[ui]` and the screenshot sets under
     `.sdlc/reports/shots/<change>/`, for ship's UI review (`_ui_at()`, `_current_shots()`), and its
     skill folders' names and `factory.py`'s `@command` names, as text, for the retrospective's `surface`
     (`COMMAND_RE`), never running `factory.py`: each reads the other's files with copies of its parsing

### Call 59

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py::test_agents_md_names_every_state_write_and_factory_read
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .........F.                                                              [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [199] == []
    E
    E         Left contains one more item: 199
    E         Use -v to get more diff

    tests/test_feature_map.py:337: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [1...
    1 failed, 10 passed in 1.44s

### Call 60

Command:
    sed -n 198,201p AGENTS.md
Exit: 0
Output:
    change, so it enters neither `column()` nor `needs_of()`. Its `/state.json` names its repo by
    `repo_id`, a hash of the main checkout's path, so a second `board` calls a port's board its own only when the ids match (`cmd_board()`); a
    train card says it runs unattended only while another process holds the train's run lock, which the
    board opens read-only, never creating it, and tries only while a train is under way. Its docstring;

### Call 61

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py::test_agents_md_names_every_state_write_and_factory_read
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .........F.                                                              [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [200] == []
    E
    E         Left contains one more item: 200
    E         Use -v to get more diff

    tests/test_feature_map.py:337: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [2...
    1 failed, 10 passed in 0.17s

### Call 62

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import textwrap
    p = Path("AGENTS.md")
    lines = p.read_text(encoding="utf-8").split("\n")
    start = 198  # 0-based index of line 199
    end = start
    while lines[end].strip():
        end += 1
    para = " ".join(l.strip() for l in lines[start:end])
    wrapped = textwrap.wrap(para, 100, break_on_hyphens=False, break_long_words=False)
    lines[start:end] = wrapped
    p.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    EOF
    git diff AGENTS.md | sed -n 1,40p; uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py::test_agents_md_names_every_state_write_and_factory_read
Exit: 0
Output:
    +holds the train's run lock, which the board opens read-only, never creating it, and tries only while
    +a train is under way. Its docstring; REFERENCE.md, *`.sdlc/work/` and worktrees* (The board).

     **The register: `inbox_entries()`.** `.sdlc/work/inbox.md` is the one register of change requests.
     Every entry is a seed, and its tag is its kind (`[idea]`, `[bug]` or `[nit]`), so say "seed" for any
    @@ -300,8 +303,9 @@ open defaults in `decisions.md` in the landing's own form (`cmd_ship()`'s `--con
     reads the train's run lock, for the board
     (`train_run_held()`), autopilot's state and run lock in the git common dir (`AUTOPILOT_STATE`,
     `AUTOPILOT_RUN_LOCK`) and its run's report folder, `.sdlc/reports/autopilot/<id>/` (its costs,
    -`escalations.md` and `summary.md`), for the board's band (`autopilot_band()`), and the base
    -branch's `[ui]` and the screenshot sets under
    +`escalations.md` and `summary.md`), for the board's band (`autopilot_band()`), a seed group's
    +private folder, `.sdlc/reports/seeds/<lead>/`, for the board's seed cards (`seed_drafts()`), and
    +the base branch's `[ui]` and the screenshot sets under
     `.sdlc/reports/shots/<change>/`, for ship's UI review (`_ui_at()`, `_current_shots()`), and its
     skill folders' names and `factory.py`'s `@command` names, as text, for the retrospective's `surface`
     (`COMMAND_RE`), never running `factory.py`: each reads the other's files with copies of its parsing
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........                                                              [100%]
    11 passed in 0.17s

### Call 63

Command:
    uv run --group dev pytest -q -n auto tests/test_board.py tests/test_board_browser.py tests/test_modules.py tests/test_feature_map.py tests/test_next_up.py tests/test_inbox.py tests/test_bugs.py tests/test_sdlc.py::test_next_up_rows_carry_their_entry_lines
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    .s.............sss.....s..s.........s....ss....................s......s. [ 12%]
    ........s...........................ssss.........s..s.......ss....s..s.. [ 24%]
    ....ss.............ss............ss..................................... [ 36%]
    .........s.............................................................. [ 48%]
    ........................................................................ [ 60%]
    ........................................................................ [ 72%]
    ........................................................................ [ 84%]
    ........................................................................ [ 96%]
    ........................                                                 [100%]
    571 passed, 29 skipped in 41.68s

### Call 64

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    375 files already formatted

### Call 65

Command:
    uv run --group dev pytest -q -rs tests/test_board_browser.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .......                                                                  [100%]
    7 passed in 18.93s

### Call 66

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/287-board-shows-the-register/plan.md")
    s = p.read_text(encoding="utf-8")
    s = s.replace('''- `scripts/board.py`: `state()` gains `register` (`_register()`, one `sdlc.next_up()` call on''',
    '''- `scripts/board.py`: `state()` gains `register` (`register()`, one `sdlc.next_up()` call on''', 1)
    s = s.replace('''- `tests/test_board_browser.py`: a case clicking the count and finding the marked row; the fixture
      (`tests/fixtures/board/build.sh`) gains a small register so the view has rows.''',
    '''- `tests/test_board_browser.py`: a case clicking the count and finding the marked row. The fixture
      gains `changes/inbox.md`, `changes/seed-entry.md` and `changes/seed-intent.md`, flat files, since
      a new folder in `changes/` would read as a change; `build.sh` commits the register on `main` and
      makes a seed folder under a self-ignoring `.sdlc/reports/`, its spec-writer session started
      as it builds, so the UI review's shots show a running seed card too.
      `test_the_board_fixture_shows_every_card_state` asserts both.
    - `tests/test_board.py`'s two pins of the render key (`test_the_render_key_holds_what_is_shown`,
      `test_needs_you_comes_first_at_phone_width_and_nowhere_else`): the page's one
      `JSON.stringify` key now also holds the seed cards and the register, as
      `[NARROW.matches, st.changes, drafts, reg]`, so a poll still rebuilds only when what shows
      changes.''', 1)
    s = s.replace('''## Tests
    ''', '''## Departures while building

    - The seed-name check (`test_no_seed_folder_is_named_outside_its_reader`) flags a string naming
      `seeds/` or `entry.md`, and a path joined with `"seeds"`, `"entry.md"` or `"opened"`: core
      already uses `"seeds"` and `"opened"` as plain dict keys, so a bare word can't count.
    - A card's title falls back to the lead entry's heading (R6), where `factory.py`'s `_seed_draft()`
      falls back to the slug, so the pin compares titles only where the draft has its heading.
    - A draft whose `intent.md` won't read is a problem line, its tier unknown, and it follows a
      Tier 2's rule (`undrafted` with no session or draft).

    ## Tests
    ''', 1)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    git status --short
Exit: 0
Output:
     M AGENTS.md
     M README.md
     M docs/REFERENCE.md
     M scripts/board.html
     M scripts/board.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/fixtures/board/build.sh
     M tests/test_board.py
     M tests/test_board_browser.py
     M tests/test_modules.py
     M tests/test_sdlc.py
    ?? .sdlc/work/287-board-shows-the-register/
    ?? tests/fixtures/board/changes/inbox.md
    ?? tests/fixtures/board/changes/seed-entry.md
    ?? tests/fixtures/board/changes/seed-intent.md

## Run 2

Session: 0f75e4b3-b8cb-437b-a293-fe37c57b5016
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py::test_agents_md_names_every_state_write_and_factory_read
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........                                                              [100%]
    11 passed in 0.17s

### Call 2

Command:
    uv run --group dev pytest -q -n auto tests/test_board.py tests/test_board_browser.py tests/test_modules.py tests/test_feature_map.py tests/test_next_up.py tests/test_inbox.py tests/test_bugs.py tests/test_sdlc.py::test_next_up_rows_carry_their_entry_lines
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ss....s...s........s......s.s......s........s............s.............. [ 12%]
    .s..............s.......s............s....s....s.s......s.....s.....s.s. [ 24%]
    ..ss..............s.........s..s.s.s.................................... [ 36%]
    .........s.............................................................. [ 48%]
    ........................................................................ [ 60%]
    ........................................................................ [ 72%]
    ........................................................................ [ 84%]
    ........................................................................ [ 96%]
    ........................                                                 [100%]
    571 passed, 29 skipped in 30.27s

### Call 3

Command:
    uv run --group dev pytest -q -rs tests/test_board_browser.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .......                                                                  [100%]
    7 passed in 19.38s

### Call 4

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    379 files already formatted

