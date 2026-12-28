# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 405ef4b2-7af3-4fd9-b2a2-5ad00a599454
Task: build

### Call 1

Command:
    ls .sdlc/work/650-holds-wait-only-on-code-they-use/ && cat .sdlc/work/650-holds-wait-only-on-code-they-use/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Dropping the overlap hold altogether, or holding only on a true API dependency.** No rule can tell a real dependency from an intent alone, and such a rule would miss a change that ports another change's text (615). The hold stays one an
    - **The subtraction: no `recommended` key, `yes` simply first.** This would remove a field the build skill reads and its labelling rule, for no saving in code: `recommended` already exists and the skill's rule is generic. Keeping it means t
    - **Narrowing the hold by an overlap's size or `sensitive` flag.** The measure is shown and never decides (`waits_on()`'s rule, 460). Same code is the one signal the person already sees named in the question.
    - **The skill passing kinds to `hold` (`--kinds`).** The supervisor would relay what the script can compute from `waits_on()`, and a mistyped kind would corrupt the measure. Logic a record depends on goes in the script.
    - **Putting the kind into `HELD:` itself (`HELD: 288 overlap`), or as separate `DEPENDS:` and `OVERLAPS:` lines.** The first changes the format every `held()` caller parses, and a base-branch reader of another version (*Two versions of the
    - **Refusing a `depends_on:` the script can't trace to used code.** The person may still declare an order (the 595 and 603 advice ordering was a fair preference), so the rule is on what drafts propose, never on what `start` accepts.
    - **A retrospective figure for the two kinds now.** It is deferred: the record has to exist before a figure can be counted (intent, open question 1).

    ## Verification

    - `./check.sh` passes: ruff, the format check, the whole pytest suite, and `claude plugin validate --strict`.
    - `uv run --group dev pytest -q tests/test_holding.py tests/test_modules.py -k "hold or held"` runs R1 to R7's tests and passes.
    - `uv run --group dev pytest -q tests/test_skills.py -k "budget"` stays green with its ceilings unchanged (R9).
    - `uv run --quiet --script scripts/sdlc.py accept <NNN>` runs the two `checks.md` sections (R8, R9) and exits 0.
    - For the person, at their discretion: the next `/sdlc-factory:build` that overlaps an open change in the same code shows `yes (Recommended)` first, names the same code, and offers `yes, build once <same-code changes> land` second. After a

    ?? .sdlc/work/650-holds-wait-only-on-code-they-use/
    55537a04 A red tip gate's bisect names its failing tests from a remote run
    bea70d33 File 2026-12-28-8, 2026-12-28-9, 2026-12-28-10, 2026-12-28-11, 2026-12-28-12, 2026-12-28-13, 2026-12-28-14
    566c0d79 Close 644-gate-fresh-while-code-unchanged

### Call 2

Command:
    wc -l plugins/factory/scripts/holding.py && cat -n plugins/factory/scripts/holding.py
Exit: 0
Output:
       6 edit is layout only, and which of the symbols the texts name its hunks reach (`waits_on()`, the
       7 overlap measure under it). A wait holds, and the question puts the hold first, only for
       8 `depends_on` or a path git couldn't read (460). Every overlap, the same code (a named symbol the
       9 open change's diff reaches, never a rewrap) included, is measured, shown, offered typed, and left
      10 to the landing train; the question says when it is in the same code, so the person can still
      11 type the hold. The full rule is `waits_on()`'s docstring, where the build skill and the factory
      12 README point.
      13
      14 After the person's yes, `hold` records it: the change's `depends_on:` set to what it waits on, and
      15 `runs/held.md`, its lines `HELD:` (the ids), `SINCE:` (a UTC stamp) and, for a hold whose answer
      16 approved the run (303), `APPROVES:` (`build`, or `spec` for a Tier 2 at `stage: plan`), `RUN:` (the
      17 digest of the run `start` showed, `run_digest()`) and `SEEN:` (every overlap the yes saw beside
      18 what it holds on, which a release never reads as a new wait). The records ledger vouches for an
      19 approving hold before it is written. A hold stands only where no builder has started (`HOLDS`),
      20 never under autopilot.
      21
      22 `hold --release` spends an approving hold on the one run it approved, adding `RELEASED:`, vouched
      23 before it is written, only when `release_state()` says it starts: the record vouched and unspent,
    ...
    </persisted-output>

### Call 3

Command:
    grep -n "def \|HELD_RE\|SINCE_RE\|SEEN_RE" scripts/run_records.py | grep -n -i "held\|hold\|SEEN\|SINCE\|APPROVES\|RELEASED\|release_state\|vouch" 
Exit: 0
Stages: 0 0
Output:
    2:249:HELD_RE = re.compile(r"^HELD: (.+?)\s*$")
    8:441:    keys = {"round": ROUND_RE, "resource": RESOURCE_RE, "holder": HOLDER_RE, "since": SINCE_RE,
    12:484:def held(folder: Path) -> list[str] | None:
    13:492:        if m := HELD_RE.match(line):
    14:497:def held_since(folder: Path) -> str | None:
    15:508:    return next((m.group(1) for m in map(SINCE_RE.match, lines) if m), None)
    16:511:def held_approves(folder: Path) -> str | None:
    17:520:    if not any(HELD_RE.match(x) for x in lines) or any(RELEASED_RE.match(x) for x in lines):
    61:1399:def _vouched_record(folder: Path, rel: str, ledger: Path | None) -> str | None:
    66:1598:def deploy_state(entry: dict | None, held: bool) -> str | None:
    67:1650:def train_state(train: dict | None, held: bool) -> str | None:
    72:1802:def release_state(entry: dict | None, answer: str | None, moved: bool) -> str | None:
    84:2055:def ever_vouched_in(ledger: Path, change: str, record: str) -> bool:
    98:2362:        "since": field(SINCE_RE), "after": field(AFTER_RE),
    101:2388:        "since": field(SINCE_RE), "after": field(AFTER_RE),
    134:3181:def land_sinces(text: str) -> list[datetime]:
    142:3372:def vouched_in(ledger: Path, change: str, record: str, text: str) -> bool:
    146:3456:def placeholders(text: str, root: Path, main: Path) -> str:
    161:3796:def read_hold(text: str) -> dict | None:
    165:3918:def seen_note(text: str) -> str | None:

### Call 4

Command:
    sed -n 215,260p scripts/run_records.py; echo ----; sed -n 475,530p scripts/run_records.py
Exit: 0
Output:
    def held_approves(folder: Path) -> str | None:
        """What an unspent hold approves (303 R9): `build` or `spec`, from its `APPROVES:` line, or
        None for a plain hold, one with no `HELD:` line, or one `hold --release` spent. Never
        raises."""
        try:
            text = (folder / HELD).read_text(encoding="utf-8", errors="replace")
        except OSError:
            return None
        lines = text.splitlines()
        if not any(HELD_RE.match(x) for x in lines) or any(RELEASED_RE.match(x) for x in lines):
            return None
        return next((m.group(1) for m in map(APPROVES_RE.match, lines) if m), None)


    # ---------------------------------------------------------------- the supervisor ledger (434)
    #
    # The person's instructions about the queue, across changes or before a change exists (`hold B
    # until we've read A`, `land A alone first`, `refactor the deploy handling`): one append-only JSON
    # line a row, in the git common dir beside the train's state, so it never rides a change's branch.
    # A `line` row holds the person's words, of any length, read from `INSTRUCTION_FILE` alone, the

### Call 5

Command:
    grep -n "^def \|^    def " plugins/factory/scripts/holding.py
Exit: 0
Output:
    339:def named_paths(tracked: list[str], texts: list[str]) -> tuple[set[str], set[str]]:
    373:def named_symbols(texts: list[str], tracked: list[str]) -> set[str]:
    401:def _md_spans(lines: list[str]) -> list[tuple[str, int, int]]:
    416:def _string_after(line: str, open_quote: str | None) -> str | None:
    440:def _code_spans(lines: list[str]) -> list[tuple[str, int, int]]:
    476:def symbol_spans(path: str, text: str) -> list[tuple[str, int, int]]:
    490:def _hunks(diff: str) -> list[tuple[int, int]]:
    500:def overlap_of(
    558:def _names_span(symbols: set[str], span: str, path: str) -> bool:
    571:def _tracked(root: Path, base: str) -> list[str]:
    575:def change_texts(folder: Path) -> list[str]:
    588:def waits_on(
    649:def release_state(root: Path, folder: Path, start: dict) -> dict | None:
    705:def _id_key(ident: str) -> int:
    710:def set_depends(text: str, ids: list[str]) -> str:
    729:def spend_hold(root: Path, folder: Path) -> str:
    743:def hold_release(root: Path, ident: str) -> int:
    768:def _pause(seconds: float) -> None:
    775:def hold_wait(root: Path, ident: str) -> int:
    814:def cmd_hold(

### Call 6

Command:
    wc -l tests/test_holding.py && grep -n "^def \|^@" tests/test_holding.py | head -150
Exit: 0
Stages: 0 0
Output:
    1303:def test_hold_wait_returns_when_the_last_wait_closes(tmp_path, capsys, monkeypatch) -> None:
    1324:def test_hold_wait_returns_when_the_folder_goes(tmp_path, capsys, monkeypatch) -> None:
    1337:def test_hold_wait_returns_when_the_change_moves_on(tmp_path, capsys, monkeypatch) -> None:
    1352:def test_hold_wait_returns_at_its_bound_still_waiting(tmp_path, capsys, monkeypatch) -> None:
    1369:def _flat(rel: str) -> str:
    1373:def _flat_skill(rel: str) -> str:
    1380:@pytest.mark.portable
    1381:def test_the_build_skill_starts_a_released_hold_without_asking() -> None:
    1391:@pytest.mark.portable
    1392:def test_the_land_skill_reports_released_holds() -> None:
    1400:@pytest.mark.portable
    1401:def test_the_docs_name_the_approving_hold() -> None:
    1418:def test_seen_names_every_overlap_the_yes_saw(tmp_path, capsys) -> None:
    1442:def test_a_mixed_wait_releases_once_the_holding_change_closes(tmp_path, capsys) -> None:
    1495:def test_the_run_fields_are_the_run_start_names(tmp_path, capsys) -> None:
    1526:def test_a_round_check_on_the_base_is_the_same_run_from_start_to_release(tmp_path, capsys) -> None:
    1551:def test_a_hold_past_where_it_stands_never_releases(tmp_path, capsys) -> None:
    1573:@pytest.mark.portable
    1574:def test_the_build_skill_waits_out_a_hold_in_the_open() -> None:
    1587:def test_an_approving_hold_on_fable_releases_its_run(tmp_path, capsys, as_the_person) -> None:

### Call 7

Command:
    grep -n "held_since\|held(\|held_approves\|held_record" tests/*.py | grep -v "^tests/test_holding.py" | head -30
Exit: 0
Stages: 0 0 0
Output:
    tests/test_board.py:7026:        {**CARD, "id": "018", "waits_on": ["005"], "held": ["005"], "held_approves": "build",
    tests/test_board.py:7028:        {**CARD, "id": "019", "waits_on": ["005"], "held": ["005"], "held_approves": None,
    tests/test_deploy_lifecycle.py:373:def _held(root: Path, ident: str, check: bool, capsys, monkeypatch) -> bool:
    tests/test_deploy_lifecycle.py:393:            assert _held(root, "001", True, capsys, monkeypatch), state
    tests/test_deploy_lifecycle.py:394:            assert _held(root, "001", False, capsys, monkeypatch), state
    tests/test_deploy_lifecycle.py:395:            assert not _held(root, "002", True, capsys, monkeypatch), state
    tests/test_deploy_lifecycle.py:397:        assert not _held(root, "001", True, capsys, monkeypatch)
    tests/test_deploy_lifecycle.py:401:        assert not _held(root, "001", True, capsys, monkeypatch)
    tests/test_deploy_lifecycle.py:402:        assert not _held(root, "001", False, capsys, monkeypatch)
    tests/test_deploy.py:555:def _held(root: Path, branch: str):
    tests/test_deploy.py:682:    fd = _held(root, branch)
    tests/test_deploy.py:704:    fd = _held(root, branch)
    tests/test_deploy.py:838:    fd = _held(root, "009-other")
    tests/test_deploy.py:894:    fd = _held(root, "009-other") if kind == "running" else None
    tests/test_deploy.py:964:    fd = _held(root, "009-other")
    tests/test_factory_agent.py:2527:    agent's own commands keep it (`_run_unheld()`, as `command-run` runs them); `tell` run with it
    tests/test_factory_agent.py:2543:    factory._run_unheld("true")
    tests/test_factory_seed.py:1380:    assert factory.run_records.held(change) == ["007"]
    tests/test_factory_seed.py:1849:        factory.run_records.held(change) == ["009"]
    tests/test_factory_seed.py:1850:        and factory.run_records.held_approves(change) == "spec"

### Call 8

Command:
    grep -n "held_since\|HELD\b\|held\.md" tests/test_modules.py | head; grep -rn "held.md\|APPROVES:\|SEEN:" plugins/factory/README.md | head; grep -n "hold\` or \`yes\|recommended\|same code" plugins/factory/skills/build/SKILL.md plugins/factory/skills/build/*.md | head -20
Exit: 0
Stages: 0 0
Output:
    3073:              "HELD:  \n", "prose\nHELD: 012,  13 \n",
    3074:              f"HELD: 288\nSINCE: 2026-12-07T05:00:00Z\nAPPROVES: build\nRUN: {RUN}\n",
    3075:              f"HELD: 288\nSINCE: 2026-12-07T05:00:00Z\nAPPROVES: spec\nRUN: {RUN}\n",
    3076:              f"HELD: 288\nAPPROVES: build\nRUN: {RUN}\nRELEASED: 2026-12-08T05:00:00Z\n",
    3077:              "APPROVES: build\n", "HELD: 288\nAPPROVES: maybe\n"]  # fmt: skip
    plugins/factory/README.md:86:--approves build --run <digest>`, which sets `depends_on:` in place and writes `runs/held.md`
    plugins/factory/README.md:87:with `APPROVES:` and `RUN:`, the digest of that run (`run_digest()`), vouched by the records
    plugins/factory/README.md:1411:  runs/held.md                  HELD: the changes a hold waits on, then SINCE: when; for a hold
    plugins/factory/README.md:1412:                                whose yes approved the run, APPROVES: build or spec, RUN: its
    plugins/factory/README.md:1413:                                digest and SEEN: every overlap the yes was told the train
    plugins/factory/README.md:2092:overlap's measure) and the hold (`runs/held.md`, `hold`, `hold --release` and `hold --wait`) live
    plugins/factory/skills/build/SKILL.md:115:puts the hold first (`hold.first`). An overlap, in the same code or not, holds nothing unless
    plugins/factory/skills/build/SKILL.md:249:reasons, when `fable.recommended`; second, with no recommendation, otherwise. It carries
    plugins/factory/skills/build/SKILL.md:258:printed, the one `hold.recommended` names (`hold` or `yes`) labelled ` (Recommended)`, which is no
    plugins/factory/skills/build/SKILL.md:259:part of the answer; the question says which overlap is in the same code.
    plugins/factory/skills/build/hold.md:11:`hold.first` says whether a wait holds, the hold first; with overlaps alone, `hold.recommended`
    plugins/factory/skills/build/SKILL.md:115:puts the hold first (`hold.first`). An overlap, in the same code or not, holds nothing unless
    plugins/factory/skills/build/SKILL.md:249:reasons, when `fable.recommended`; second, with no recommendation, otherwise. It carries
    plugins/factory/skills/build/SKILL.md:258:printed, the one `hold.recommended` names (`hold` or `yes`) labelled ` (Recommended)`, which is no
    plugins/factory/skills/build/SKILL.md:259:part of the answer; the question says which overlap is in the same code.

### Call 9

Command:
    sed -n 3060,3130p tests/test_modules.py; sed -n 1240,1260p tests/test_modules.py; sed -n 2135,2150p tests/test_modules.py
Exit: 0
Output:
        """338 R9: the factory README and AGENTS.md name `holding.py` and leave the hold's rules to
        its docstring: neither names a function it defines but `waits_on()` and `spend_hold()`."""
        functions = set(_functions(_tree(HOLDING_PY))) - {"waits_on", "spend_hold"}
        for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
        # 287: a seed's private folder, for the board's seed cards.
        "SEEDS", "SEED_ENTRY", "SEED_OPENED", "ENTRY_RE", "DRAFT_TITLE_RE", "ENTRY_TITLE_RE",
        "seed_entries", "seed_draft", "seed_drafts",
        # 290: each mend's cause, for the retrospective.
        "MEND_CAUSES", "MEND_CAUSE_NAMES",
        # 490: each citation a mend refused as never ran, and its shapes, for the retrospective.
        "NEVER_RAN", "NEVER_RAN_SHAPES",
        # 291: a change held until what it waits on lands.
        "HELD", "HELD_RE", "held",
        # 307: autopilot's log of its calls in a change, for the overturned figure.
        "AUTOPILOT_NOTES", "AUTOPILOT_NOTE_RE",
        # 303: what an approving hold approves, until it is released.
        "APPROVES_RE", "RELEASED_RE", "held_approves",
        # 308: what a ready change waited on, for close's split of `ready_wait`.
        "READY_WAITS", "TRAIN_LOG", "ready_waits", "train_spans", "PRECHECK_BY", "landing_accepts",
        # 316: the lines of an accept attempt a loop ran unasked, which no stop counts.

### Call 10

Command:
    awk 'NR>=2050 && NR<=2135' tests/test_modules.py | grep -n "def \|^[A-Z_]* = \|\"\"\"" | head; grep -n "^RECORDS_NAMES\|^[A-Z_]* = (\|^[A-Z_]* = \[\|^[A-Z_]* = {" tests/test_modules.py | awk -F: '$1>2000 && $1<2300'
Exit: 0
Stages: 0 0
Output:
    16:def test_one_env_builder() -> None:
    17:    """293 R8: `child_env()` is the one builder of a host command's or agent's environment:
    19:    `agent_env`."""
    27:RECORDS_PY = ROOT / "scripts" / "run_records.py"
    28:BOARD_PY = ROOT / "scripts" / "board.py"
    29:RETRO_PY = ROOT / "scripts" / "retro.py"
    32:RECORD_NAMES = {
    2081:RECORD_NAMES = {
    2168:OLD_NAMES = {
    2184:CONSUMER_NAMES = {
    2193:UNRELATED = {("sdlc.py", "MOVES_RE")}
    2199:RECORD_FILES = (

### Call 11

Command:
    sed -n 2081,2090p tests/test_modules.py; sed -n 2150,2290p tests/test_modules.py
Exit: 0
Output:
    def test_run_records_is_pure_and_loaded_twice() -> None:
        """163 R1, 495 R2, R3: `sdlc.py` and `factory.py` alone load the module by path, each once,
        each binding it as `run_records` and nothing into it, the factory from beside the `sdlc.py`
        `sdlc_path()` names, so both read one file; the module runs no process, names no `sdlc`,
        loads nothing, only defines names while it loads, and holds no attribute it doesn't define."""
        assert RECORDS_PY.exists(), "scripts/run_records.py is missing"
        scripts = [
            *sorted((ROOT / "scripts").glob("*.py")),
            *(ROOT / "scripts" / "trackers").glob("*.py"),
            *sorted((ROOT / "plugins" / "factory" / "scripts").glob("*.py")),
        ]
        sites = {p.name: _loads_of(_tree(p), "run_records.py") for p in scripts}
        sites = {k: len(v) for k, v in sites.items() if v}
        assert sites == {"sdlc.py": 1, "factory.py": 1}, sites
        for path in (SDLC_PY, FACTORY_PY):
            assert _binds_at_top(_tree(path), "run_records") == 1, f"{path.name} binds it once"
        tree = _tree(RECORDS_PY)
        names = (
            _named(tree)
            | _reached(tree, "importlib")

### Call 12

Command:
    sed -n 1,60p tests/test_modules.py | grep -n "import\|^from\|_load\b"; grep -n "^def _load\|^def _wait_repo" -A25 tests/test_modules.py | head -60; cat tests/factory_helpers.py | head -60
Exit: 0
Stages: 0 0
Output:
    created: 2026-10-01
    updated: 2026-10-02
    idea:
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

### Call 13

Command:
    sed -n 3128,3200p tests/test_modules.py
Exit: 0
Output:
    def test_a_stray_byte_in_the_ledger_reads_past_it(tmp_path) -> None:
        """315: a ledger holding a byte UTF-8 can't decode (a `—` saved as cp1252's 0x97) reads as
        the rest of its lines, as `reading()` reads it, in the board's card and in ship's rerun of
        `--confirmed`, rather than raising or reading as empty."""
        records = _load("run_records_stray", RECORDS_PY)
        folder = tmp_path / "001-x"
        folder.mkdir()
        (folder / records.LEDGER_FILE).write_bytes(
            b"# Decisions \x97 a stray byte\n"
            b"- [ ] D1 (builder, default): Page at 50?\n"
            b"- [x] D2 (reviewer, default): Keep drafts 30 days?"
            + (records.DECIDED + records.CONFIRMED).encode("utf-8")
            + b"\n"
        )
        card = records.card_reading(folder, [])
        assert [d["id"] for d in card["assumed"]] == ["D1"] and card["ledger_lines"] == 2
        assert records.confirmed_defaults(folder) == {"D2"}
        assert [d["id"] for d in records.reading(folder)["assumed"]] == ["D1"]

### Call 14

Command:
    grep -n "^HOLDS\|^def _vouch\|^def vouched\|^SEEN_RE\|^RUN_RE\|^def _listed" -A4 plugins/factory/scripts/factory.py | head -50
Exit: 0
Stages: 0 0
Output:
    5724-    _append_ledger(root, _ledger_line(folder.name, path.relative_to(folder).as_posix(), text))
    5725-
    --
    5786:def vouched(root: Path, folder: Path, path: Path) -> bool:
    5787-    """Whether the record at `path`, in change `folder`, is one the script wrote: a ledger line
    5788-    names this change, this record's path and the hash of the file as it stands. A missing or
    5789-    unreadable file or ledger vouches nothing, and a line that won't parse is skipped."""
    5790-    try:
    --
    5797:def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
    5798-    """`vouched()` for a record's `text` read from anywhere, a commit included: a ledger line
    5799-    names change `folder`, `record` (its POSIX path from the folder) and `text`'s hash."""
    5800-    where = _slot_dir(root)
    5801-    if where is None:
    --
    14918:def _listed_value(ids: list[str]) -> str:
    14919-    """A frontmatter value as intent writes it: `[a, b]`."""
    14920-    return f"[{', '.join(ids)}]"
    14921-
    14922-

### Call 15

Command:
    grep -n '"holds"' -A6 scripts/run_records.py | head -12; grep -n "^APPROVES = \|^APPROVES=" -A6 tests/test_holding.py
Exit: 0
Output:
    1707:    "holds": ((1, "plan"), (2, "plan"), (2, "design")),
    1708-    "patches": ("test", "shipped"),
    1709-    "prechecks": ("build",),
    1710-    "owes_spec": ("design", "build", "test", "ship", "shipped"),
    1711-    "owes_plan": ("build", "test", "ship", "shipped"),
    1712-    "owes_plan_by": ("hand",),
    1713-    "lands": ("test", "shipped"),
    227:APPROVES = (
    228-    "once they have all closed, this answer starts {what} with no second question; it stops and "
    229-    "asks instead if fresh can't bring the change up to date, if the base branch's factory config "
    230-    "or gate has changed, or if a change it waits on was dropped."
    231-)
    232-
    233-

### Call 16

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_holding.py")
    t = p.read_text()
    old1 = '''    assert "Recommended: yes, since it only shares files" in out["question"], "the short form"'''
    new1 = '''    assert RECOMMEND_YES.format(changes="288-open-one") in out["question"], "the short form"'''
    old2 = '''        + " Recommended: yes, since it only shares files with 288-open-one. "'''
    new2 = '''        + " "
            + RECOMMEND_YES.format(changes="288-open-one")
            + " "'''
    assert t.count(old1) == 1 and t.count(old2) == 1
    p.write_text(t.replace(old1, new1).replace(old2, new2), newline="\n")
    EOF
    grep -rn "only shares files\|reaches the same code as" --include=*.py --include=*.md . | grep -v "^./.sdlc/work/650-holds-wait-only-on-code-they-use"
Exit: 0
Output:
    (eval):14: no matches found: --include=*.py

### Call 17

Command:
    git status --short; git grep -n "only shares files\|reaches the same code as\|Recommended: hold"
Exit: 0
Output:
     M tests/test_holding.py
    ?? .sdlc/work/650-holds-wait-only-on-code-they-use/
    plugins/factory/scripts/holding.py:130:        return f"Recommended: hold, since it reaches the same code as {reach}."
    plugins/factory/scripts/holding.py:132:    return f"Recommended: yes, since it only shares files with {shared}."

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_holding.py")
    t = p.read_text()
    reps = [
    ('''    """303 R3: `hold --approves --run` writes `HELD:`, `SINCE:`, `APPROVES:` and `RUN:`, vouched
        by the records ledger; a rerun with the same ids, approval and run changes no byte; without
        `--approves` the record is 291's two lines."""''',
    '''    """303 R3: `hold --approves --run` writes `HELD:`, `SINCE:`, `APPROVES:` and `RUN:`, vouched
        by the records ledger; a rerun with the same ids, approval and run changes no byte; without
        `--approves` the record is 291's two lines and 650's `KINDS:`."""'''),
    ('''    assert lines[2:] == ["APPROVES: build", f"RUN: {hold['run']}"], lines''',
    '''    assert lines[2:] == ["KINDS: 288 dependency", "APPROVES: build", f"RUN: {hold['run']}"], lines'''),
    ('''    assert len(lines) == 2 and lines[0] == "HELD: 288", lines''',
    '''    assert len(lines) == 3 and lines[0] == "HELD: 288", lines
        assert lines[2] == "KINDS: 288 dependency", lines'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t, newline="\n")
    EOF
    uv run --group dev pytest -q -p no:cacheprovider tests/test_holding.py -k "same_code_overlap_recommends or overlap_hold_waits_only or narrowed_hold or says_each_id or small_overlap or approving_hold_records" 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
            code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", "288")
            assert code == 0, out
            lines = (folder / "runs" / "held.md").read_text(encoding="utf-8").splitlines()
    >       assert lines[0] == "HELD: 288" and lines[1].startswith("SINCE: ") and len(lines) == 3, lines
    E       AssertionError: ['HELD: 288', 'SINCE: 2026-12-28T02:44:36Z']
    E       assert ('HELD: 288' == 'HELD: 288'
    E
    E           HELD: 288 and True and 2 == 3)
    E        +  where True = <built-in method startswith of str object at 0x1079f50c0>('SINCE: ')
    E        +    where <built-in method startswith of str object at 0x1079f50c0> = 'SINCE: 2026-12-28T02:44:36Z'.startswith
    E        +  and   2 = len(['HELD: 288', 'SINCE: 2026-12-28T02:44:36Z'])

    tests/test_holding.py:1133: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_holding.py::test_an_approving_hold_records_its_run_and_is_vouched
    FAILED tests/test_holding.py::test_a_same_code_overlap_recommends_yes_and_still_names_the_same_code
    FAILED tests/test_holding.py::test_a_small_overlap_offers_yes_first_and_the_hold_second
    FAILED tests/test_holding.py::test_an_overlap_hold_waits_only_on_the_same_code
    FAILED tests/test_holding.py::test_the_hold_record_says_each_id_s_kind - Asse...
    5 failed, 1 passed, 82 deselected in 2.45s

### Call 19

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_holding.py -k "same_code_overlap_recommends or overlap_hold_waits_only or small_overlap or approving_hold_records" 2>&1 | grep -E "^E  " | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['HELD: 288', 'SINCE: 2026-12-28T02:44:40Z', 'APPROVES: build', 'RUN: 5f0d12a3993491f1db2b0240f439403aa7ddb300ad12a552ec96e66524b18e00']
    E       assert ['APPROVES: b...e66524b18e00'] == ['KINDS: 288 ...e66524b18e00']
    E
    E         At index 0 diff: 'APPROVES: build' != 'KINDS: 288 dependency'
    E         Right contains one more item: 'RUN: 5f0d12a3993491f1db2b0240f439403aa7ddb300ad12a552ec96e66524b18e00'
    E         Use -v to get more diff
    E       AssertionError: {'on': ['288'], 'answer': 'yes, build once 288 land', 'plain': 'hold until 288 land, then ask me', 'first': False, ...}
    E       assert 'hold' == 'yes'
    E
    E         - yes
    E         + hold
    E       AssertionError: the short form
    E       assert 'Recommended: yes, since the landing train absorbs the overlap with 288-open-one: a resolve takes minutes, a hold hours.' in 'Yes builds 008-reopen-drafts in the factory: the builder plans and builds it, reviewers check it, a
    E        +  where 'Recommended: yes, since the landing train absorbs the overlap with 288-open-one: a resolve takes minutes, a hold hours.' = <built-in method format of str object at 0x10914e970>(changes='288-open-one')
    E        +    where <built-in method format of str object at 0x10914e970> = 'Recommended: yes, since the landing train absorbs the overlap with {changes}: a resolve takes minutes, a hold hours.'.format
    E       AssertionError: {'on': ['288', '290'], 'answer': 'yes, build once 288 and 290 land', 'plain': 'hold until 288 and 290 land, then ask me', 'first': False, ...}
    E       assert (False is False and 'hold' == 'yes'
    E
    E         - yes
    E         + hold)

### Call 20

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py -k "held_kinds" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AttributeError: module 'factory_run_records' has no attribute 'held_kinds'. Did you mean: 'held_since'?
    1 failed, 209 deselected in 0.20s

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/run_records.py")
    t = p.read_text()
    a = '''HELD_RE = re.compile(r"^HELD: (.+?)\\s*$")
    '''
    b = '''HELD_RE = re.compile(r"^HELD: (.+?)\\s*$")
    # Each held id's kind (650 R5): `<id> dependency` (on `depends_on:`, or an unread path) or `<id>
    # overlap` (a wait that didn't hold), comma-separated in `HELD:`'s order; a record from before 650
    # has no such line.
    KINDS_RE = re.compile(r"^KINDS: (.+?)\\s*$")
    HELD_KINDS = ("dependency", "overlap")
    '''
    assert t.count(a) == 1
    t = t.replace(a, b)
    a = '''def held_approves(folder: Path) -> str | None:'''
    b = '''def held_kinds(folder: Path) -> dict[str, str | None] | None:
        """Each id `held()` reads, mapped to its `KINDS:` word, `dependency` or `overlap` (650 R6), or
        None where the line names it with no such word or not at all; None without a readable record,
        a `HELD:` line or a `KINDS:` line, as a record from before 650 reads. Never raises."""
        ids = held(folder)
        if ids is None:
            return None
        try:
            text = (folder / HELD).read_text(encoding="utf-8", errors="replace")
        except OSError:
            return None
        line = next((m.group(1) for m in map(KINDS_RE.match, text.splitlines()) if m), None)
        if line is None:
            return None
        said: dict[str, str] = {}
        for item in line.split(","):
            ident, _, kind = item.strip().partition(" ")
            if kind.strip() in HELD_KINDS:
                said.setdefault(ident, kind.strip())
        return {i: said.get(i) for i in ids}


    def held_approves(folder: Path) -> str | None:'''
    assert t.count(a) == 1
    t = t.replace(a, b)
    p.write_text(t, newline="\n")

    p = Path("plugins/factory/scripts/holding.py")
    t = p.read_text()
    a = '''    found["seen"] = [i.strip() for i in seen.split(",") if i.strip()]
        return found'''
    b = '''    found["seen"] = [i.strip() for i in seen.split(",") if i.strip()]
        found["kinds"] = factory.run_records.held_kinds(folder)
        return found'''
    assert t.count(a) == 1
    t = t.replace(a, b)
    a = '''    overlaps the yes saw beside them (`SEEN:`, empty without one); `released`, the stamp
        `hold --release` wrote, or None; and `text`. None without a record with a `HELD:` line."""'''
    b = '''    overlaps the yes saw beside them (`SEEN:`, empty without one); `released`, the stamp
        `hold --release` wrote, or None; `kinds`, each id's kind (`held_kinds()`, 650), None for a
        record from before; and `text`. None without a record with a `HELD:` line."""'''
    assert t.count(a) == 1
    t = t.replace(a, b)
    p.write_text(t, newline="\n")
    EOF
    uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py -k "held_kinds or held_since or held_record_is_one" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E           FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-2951/test_held_kinds_reads_new_reco0/host/repo'
    1 failed, 22 passed, 187 deselected in 0.25s

### Call 22

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py -k "held_kinds" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 209 deselected in 0.36s

### Call 23

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_holding.py tests/test_modules.py -k "hold or held" 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -20
Exit: 0
Stages: 0 0 0
Output:
    153 passed, 145 deselected in 32.56s

### Call 24

Command:
    git grep -ln "held.md\|cmd_hold\|held_question\|Recommended: \|recommended\"\]" tests/ | tr '\n' ' '; echo; uv run --group dev pytest -q -p no:cacheprovider -n 4 tests/test_factory_seed.py tests/test_board.py tests/test_factory_start.py -k "hold or held or overlap or recommend or wait" 2>&1 | tail -3
Exit: 0
Stages: 5 0
Output:
    tests/test_board.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_factory_seed.py tests/test_gate_queue.py tests/test_hand_gate.py tests/test_holding.py tests/test_land.py tests/test_land_pr.py tests/test_modules.py tes


    no tests ran in 0.17s

### Call 25

Command:
    echo "SDLC_CPUS=$SDLC_CPUS"; uv run --group dev pytest -q -p no:cacheprovider -n "${SDLC_CPUS:-4}" tests/test_board.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_factory_seed.py tests/test_gate_queue.py tests/test_hand_gate.py tests/test_land.py tests/test_land_pr.py tests/test_short_questions.py tests/test_stage_lifecycle.py tests/test_supervisor.py -k "hold or held or overlap or recommend or wait or seed" 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    SDLC_CPUS=1

    tests/test_short_questions.py:313: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_short_questions.py::test_each_fact_is_in_the_short_form[held, overlaps only]
    1 failed, 338 passed, 16 skipped in 174.97s (0:02:54)

### Call 26

Command:
    uv run --group dev pytest -q -p no:cacheprovider "tests/test_short_questions.py::test_each_fact_is_in_the_short_form" 2>&1 | grep -E "^E  " | head; git grep -n "overlaps only\|Recommended" tests/test_short_questions.py
Exit: 0
Output:
    E       AssertionError: (['`yes, build once 289 and 290 land`'], 'Yes builds 008-reopen-drafts in the factory: the builder plans and builds it...l terms show the details prints? (yes / yes, build once 289 land / show the details / change th
    E       assert not ['`yes, build once 289 and 290 land`']
    tests/test_short_questions.py:120:    "held, overlaps only": lambda: _build(_start(), waits=[WAIT_SAME, WAIT_OTHER]),
    tests/test_short_questions.py:128:    "seed, overlaps only": lambda: _seed(_start(1), waits=[WAIT_OTHER]),
    tests/test_short_questions.py:293:    ("restart, Fable recommended", ["Recommended: yes, on Fable", WHY[0], factory.FABLE_SPEND]),
    tests/test_short_questions.py:299:    ("held, overlaps only", ["Overlaps 290-open-three", "not in the same code",

### Call 27

Command:
    sed -n 285,320p tests/test_short_questions.py; grep -n "^WAIT_SAME\|^WAIT_OTHER" -A6 tests/test_short_questions.py
Exit: 0
Output:
        """R4: each fact a run has is in `question`, never only in `details`."""
        question = FORMS[form]()["question"]
        missing = [f for f in facts if f not in question]
        assert not missing, (missing, question)


    def test_a_seeds_own_facts_are_in_the_short_form() -> None:
        """R4, a seed's: every id, the GitHub issue a yes opens, each nit taken in beyond the group
        and the setup command its yes runs."""
        start = _start(1, ids=["2026-12-20-36", "2026-12-20-37"], nits_beyond=["2026-12-20-9"])
        question = _seed(start, "github", "make setup")["question"]
    33:WAIT_SAME = {"change": "289-open-two", "why": "edits src/run_state.py", "hold": False,
    34-             "overlap": [SAME]}  # fmt: skip
    35:WAIT_OTHER = {"change": "290-open-three", "why": "edits src/evidence.py", "hold": False,
    36-              "overlap": [OTHER]}  # fmt: skip
    37-PATCH = {"round": 1, "answers": [{"id": "D1"}, {"id": "D3"}], "kept": [], "carried": None,
    38-         "words_required": False, "running": False,
    39-         "review": {"sensitive": False, "lines": 40}}  # fmt: skip
    40-
    41-

### Call 28

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_short_questions.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    .....................                                                    [100%]
    93 passed in 1.22s

### Call 29

Command:
    grep -n "depends_on\|land after\|waits on another" plugins/factory/agents/intent-writer.md skills/intent/SKILL.md
Exit: 0
Output:
    plugins/factory/agents/intent-writer.md:28:  whole change; `2` when it needs numbered requirements a reviewer checks), `depends_on:` (the
    plugins/factory/agents/intent-writer.md:29:  change numbers, or seed ids, it must land after; empty when none), and `serves:` (the open
    skills/intent/SKILL.md:67:the register has no entry for at all (no entry has that id). A `ready` seed's `depends_on` (the numbers of the changes that took its `After:` seeds) goes
    skills/intent/SKILL.md:68:on the draft's `depends_on:` line, the group's numbers once each, shown in Step 3.
    skills/intent/SKILL.md:135:  tier as often as the size of the diff does. Ask too whether it waits on another open change
    skills/intent/SKILL.md:136:  (`status` lists them): each one goes on the frontmatter's `depends_on:` line by id,
    skills/intent/SKILL.md:137:  `depends_on: [003]`, and a tracker that links issues shows it as blocked by that one. When the
    skills/intent/SKILL.md:340:line and any `reworks:` line under `depends_on:`, exactly as shown in Step 3.
    skills/intent/SKILL.md:351:`fixes: [<id>, <id>]` under `depends_on:`, each bug's id, and draft the Problem from the entry's own
    skills/intent/SKILL.md:357:`depends_on:`, every number of each but the number `new` took as the change's own, so the issues

### Call 30

Command:
    sed -n 24,32p plugins/factory/agents/intent-writer.md; echo ----; sed -n 128,142p skills/intent/SKILL.md; git grep -n "intent-writer\|skills/intent/SKILL" tests/ | grep -i "budget\|size\|len(\|bytes\|lines" | head
Exit: 0
Stages: 0 1 0
Output:
      change numbers, or seed ids, it must land after; empty when none), and `serves:` (the open
      outcomes of the product doc, `sdlc.py config`'s `docs.product`, that it serves, as `[O1, O3]`,
      or `none`). The run's goal's outcomes take its place when the goal has them, and the script
      keeps only ids the doc holds open, so a pick it can't use becomes `none`;
    ----
    - **Outcome** — what's true when it's done, stated so it could be checked: a test that passes, a
      command whose output changes, a figure that matches.
    - **Adds or removes** — what this adds or patches (a rule, a field, a check, a refusal, a special
      case); would removing or changing something underneath do it instead, and if not, why not. If
      nothing is added, say so in a line.
    - **Affected** — which part of the repo, and **what reads it**. Something with users is a different
      change from something with none; ask who or what is downstream, because that is what decides the
      tier as often as the size of the diff does. Ask too whether it waits on another open change
      (`status` lists them): each one goes on the frontmatter's `depends_on:` line by id,
      `depends_on: [003]`, and a tracker that links issues shows it as blocked by that one. When the
      problem traces to an earlier change, its code or its design, ask which: each one goes on a
      `reworks:` line by id, `reworks: [041]`, the rework `/sdlc:retro` counts. A change that only
      builds on another reworks nothing; ask only when the human's account points back at one.
    - **Constraints** — what must not break. The policy doc's invariants are the first place to look.
    - **Open questions** — what they don't know yet. Record these; do not resolve them here.

### Call 31

Command:
    git grep -n "same code" plugins/factory/README.md plugins/factory/skills/ docs/ README.md AGENTS.md skills/ | cut -c1-220; sed -n 1408,1416p plugins/factory/README.md
Exit: 0
Output:
    plugins/factory/README.md:73:lines it changes, and whether it is the same code (a function, symbol or section the intent or
    plugins/factory/README.md:78:An overlap, the same code included, is shown with its measure, and holds nothing unless the
    plugins/factory/README.md:80:recommends one (`hold.recommended`): the hold, first, when an overlap is in the same code, so a
    plugins/factory/README.md:1414:                                absorbs, the same code included (a new overlap stops nothing:
    plugins/factory/skills/build/SKILL.md:115:puts the hold first (`hold.first`). An overlap, in the same code or not, holds nothing unless
    plugins/factory/skills/build/SKILL.md:259:part of the answer; the question says which overlap is in the same code.
                                    record is, removed by the next attempt that isn't busy; or
                                    PARKED: agent, an agent step's under memory held outside the
                                    factory, removed as its session starts
      runs/held.md                  HELD: the changes a hold waits on, then SINCE: when; for a hold
                                    whose yes approved the run, APPROVES: build or spec, RUN: its
                                    digest and SEEN: every overlap the yes was told the train
                                    absorbs, the same code included (a new overlap stops nothing:
                                    a release reads only a new depends_on: wait), vouched, and
                                    RELEASED: once hold --release spent it,

### Call 32

Command:
    sed -n 68,92p plugins/factory/README.md; echo; sed -n 1416,1420p plugins/factory/README.md; echo -----; sed -n 110,122p plugins/factory/skills/build/SKILL.md; echo; sed -n 252,262p plugins/factory/skills/build/SKILL.md; echo ----; cat plugins/factory/skills/build/hold.md | head -30
Exit: 0
Stages: 0 0
Output:
    `hold.first` says whether a wait holds, the hold first; with overlaps alone, `hold.recommended`
    says which of the hold and `yes` comes first.

    **A hold whose yes approved the run.** `start` gives such a change `released`.

    **With `released.starts` true, ask no question:** that yes approved this run, and nothing changed
    since. Spend it, then bring the change up to date:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --release && \
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh <NNN>
    ```

    If either refuses, show the refusal, naming the change, and stop: the next `/sdlc-factory:build NNN`
    asks. Otherwise, with `released.approves` `spec`, run Step 1's spec-writer, and show its draft and
    ask Step 2's question as always: nothing builds on a spec the person hasn't read. With `build`, say
    `NNN-slug: <the changes> landed; starting the run the hold approved`, show the change and the run as
    Step 1 does, and go to Step 3 as after a yes without a spec draft.

    **With `released.starts` false and `released.why` saying only `still waits on`,** its yes still

### Call 33

Command:
    git grep -n "def test_the_factory_build_and_land_skills_stay_under_their_budgets\|def test_the_supervisor_s_prose_stays_under_its_budgets" tests/ 
Exit: 0
Output:
    tests/test_skills.py:1896:def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
    tests/test_skills.py:1911:def test_the_supervisor_s_prose_stays_under_its_budgets() -> None:

### Call 34

Command:
    sed -n 1870,1940p tests/test_skills.py
Exit: 0
Output:
    # 552 R4, R6: the build skill's guards, each in the file that holds it, and the opening words of
    # the condition in `SKILL.md` that reads each side file. A cut that needs one of these changed asks
    # the person first.
    BUILD_GUARDS = {
        "SKILL.md": [
            # the overview
            "It never builds, reviews or edits code",
            "The supervisor never lands or ships anything",
            "No agent commits, pushes or merges, and a change stops if its `HEAD` moves",
            # Steps 0 and 1
            "If there are refusals, show them and stop.",
            "If `fresh` refuses, show its refusal and stop.",
            "It is a write before this skill's WAIT, by a named exception",
            "never stashes, merges the base or forces",
            "it is the `--head` every `verdicts` is given",
            "an ignored file that decides nothing",
            # Step 2
            "then asks the same dialog again from the same `start` output",

### Call 35

Command:
    wc -c plugins/factory/skills/build/SKILL.md; cat plugins/factory/skills/build/*.md | wc -c
Exit: 0
Stages: 0 0
Output:
       31662 plugins/factory/skills/build/SKILL.md
       61408

### Call 36

Command:
    wc -c plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
       31680 plugins/factory/skills/build/SKILL.md

### Call 37

Command:
    sed -n 1405,1420p plugins/factory/README.md | awk '{print length": "$0}'
Exit: 0
Stages: 0 0
Output:
    97:   build/gate.md                 the gate run by hand (sdlc.py gate), in a round gate's shape, its
    93:                                 line in the records ledger; read only while it vouches for it
    95:   runs/parked.md                PARKED: gate, then what is held, by whom, since, the retry, the
    96:                                 deadline and the attempts: a busy host's park, vouched as a gate
    90:                                 record is, removed by the next attempt that isn't busy; or
    92:                                 PARKED: agent, an agent step's under memory held outside the
    70:                                 factory, removed as its session starts
    95:   runs/held.md                  HELD: the changes a hold waits on, then SINCE: when, and KINDS:
    100:                                 each one's kind, dependency or overlap (none before 650); for a hold
    93:                                 whose yes approved the run, APPROVES: build or spec, RUN: its
    89:                                 digest and SEEN: every overlap the yes was told the train
    93:                                 absorbs, the same code included (a new overlap stops nothing:
    90:                                 a release reads only a new depends_on: wait), vouched, and
    71:                                 RELEASED: once hold --release spent it,
    87:                                 or start did before a stop's question (never for a hold
    55:                                 that only still waits);

### Call 38

Command:
    grep -n "for them alone (R7)\|(\`HELD\` and its regexes" -A1 plugins/factory/scripts/holding.py
Exit: 0
Output:
    41:(`HELD` and its regexes, `held()`, `held_approves()`), read as `factory.run_records.<name>`,
    42-`depends_ids()`, which the gate queue and the seed path read too, and the
    --
    827:    no kinds is never rewritten for them alone (R7). A hold on overlaps alone is offered on the
    828-    ones in the same code (`held_question()`), the rest then `SEEN:`. No agent, no

### Call 39

Command:
    uv run --quiet --script scripts/sdlc.py accept 650 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "55537a049e67f6df20ab41b7bf24859a2095f3e4",
      "problems": [],
      "warnings": [
        "checks.md: ## The docs say the overlap rule and the record's kinds: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: join the file's whitespace first, tr -s '[:space:]' ' ' < <file> | grep
      ]
    }

### Call 40

Command:
    uv run --quiet --script scripts/sdlc.py accept 650 2>&1 | grep -E '"passed"|warnings|greps' 
Exit: 0
Stages: 0 0
Output:
          "passed": true,
          "passed": true,
      "passed": true,
      "warnings": []

### Call 41

Command:
    d=$(mktemp -d) && for f in plugins/factory/agents/intent-writer.md skills/intent/SKILL.md plugins/factory/README.md plugins/factory/skills/build/SKILL.md; do mkdir -p "$d/$(dirname $f)"; git show HEAD:$f > "$d/$f"; done && cd "$d" && sh -c 'for f in plugins/factory/agents/intent-writer.md skills/intent/SKILL.md; do flat=$(tr -s "[:space:]" " " < "$f"); printf "%s" "$flat" | grep -qF "new code, interface or file" || { echo "$f: no rule"; exit 1; }; done'; echo "R8 check on base: exit $?"; sh -c "! tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'the hold, first, when an overlap is in the same code' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'KINDS:'"; echo "R9 check on base: exit $?"; rm -rf "$d"
Exit: 0
Output:
    plugins/factory/agents/intent-writer.md: no rule
    R8 check on base: exit 1
    R9 check on base: exit 1
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/650-holds-wait-only-on-code-they-use

### Call 42

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_holding.py::test_a_same_code_overlap_recommends_yes_and_still_names_the_same_code 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'on': ['288'], 'answer': 'yes, build once 288 land', 'plain': 'hold until 288 land, then ask me', 'first': False, ...}
    E       assert 'hold' == 'yes'
    E
    E         - yes

### Call 43

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_holding.py::test_a_mixed_wait_holds_only_on_depends_on 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: Yes builds 008-reopen-drafts in the factory: the builder plans and builds it, reviewers check it, and it is left uncommitted for you to land.
    E         ⚠ No gate configured: nothing checks a build before its reviewers read it.
    E         ⚠ Waits on 288-open-one (depends_on), not yet closed.

### Call 44

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_holding.py::test_an_overlap_hold_waits_only_on_the_same_code 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'on': ['288', '290'], 'answer': 'yes, build once 288 and 290 land', 'plain': 'hold until 288 and 290 land, then ask me', 'first': False, ...}
    E       assert ['288', '290'] == ['288']
    E

### Call 45

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_holding.py::test_a_narrowed_hold_sees_the_rest_and_releases_without_them 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['HELD: 288', 'SINCE: 2026-12-28T02:51:40Z', 'KINDS: 288 overlap', 'APPROVES: build', 'RUN: 5f0d12a3993491f1db2b0240f439403aa7ddb300ad12a552ec96e66524b18e00']
    E       assert ('HELD: 288' in ['HELD: 288', 'SINCE: 2026-12-28T02:51:40Z', 'KINDS: 288 overlap', 'APPROVES: build', 'RUN: 5f0d12a3993491f1db2b0240f439403aa7ddb300ad12a552ec96e66524b18e00'] and 'SEEN: 290' in ['HELD: 288', 'SINCE: 2026-12-2
    1 failed in 0.42s

### Call 46

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_holding.py::test_the_hold_record_says_each_id_s_kind 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['HELD: 288', 'SINCE: 2026-12-28T02:51:48Z', 'KINDS: 288 dependency', 'APPROVES: build', 'RUN: 5f0d12a3993491f1db2b0240f439403aa7ddb300ad12a552ec96e66524b18e00', 'SEEN: 290']
    E       assert ('KINDS: 288 dependency' == 'KINDS: 288 overlap'
    E

### Call 47

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_holding.py::test_the_hold_record_says_each_id_s_kind 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['HELD: 288', 'SINCE: 2026-12-28T02:51:52Z', 'KINDS: 288 dependency']
    E       assert 'KINDS: 288 dependency' == 'KINDS: 288 overlap'
    E

### Call 48

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_holding.py::test_the_hold_record_says_each_id_s_kind 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: a rerun over an old record changes no byte
    E       assert (0 == 0 and {'intent.md':...dependency\n'} == {'intent.md':...T05:00:00Z\n'}
    E

### Call 49

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py::test_held_kinds_reads_new_records_and_old_ones_read_as_before 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: plain
    E           assert {'288': None} is None
    E            +  where {'288': None} = <function held_kinds at 0x107295260>(PosixPath('<tmp>/pytest-of-<user>/pytest-2965/test_held_kinds_reads_new_reco0/008-reopen-drafts'))

### Call 50

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py::test_held_kinds_reads_new_records_and_old_ones_read_as_before 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: KINDS: 290 overlap
    E           assert {'290': 'overlap'} == {'288': None,...0': 'overlap'}
    E

### Call 51

Command:
    git diff --stat && uv run --group dev ruff format scripts/run_records.py plugins/factory/scripts/holding.py tests/test_holding.py tests/test_modules.py tests/test_short_questions.py && uv run --group dev ruff check scripts/run_records.py plugins/factory/scripts/holding.py tests/test_holding.py tests/test_modules.py tests/test_short_questions.py && uv run --group dev pytest -q -p no:cacheprovider tests/test_holding.py tests/test_short_questions.py tests/test_modules.py -k "hold or held or short or overlap or docstring or modules or record" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
     plugins/factory/README.md               |  14 +--
     plugins/factory/agents/intent-writer.md |   5 +-
     plugins/factory/scripts/holding.py      |  74 ++++++++------
     plugins/factory/skills/build/SKILL.md   |   4 +-
     plugins/factory/skills/build/hold.md    |   4 +-
     scripts/run_records.py                  |  27 ++++++
     skills/intent/SKILL.md                  |   7 +-
     tests/test_holding.py                   | 165 ++++++++++++++++++++++++++++----
     tests/test_modules.py                   |  74 ++++++++++++++
     tests/test_short_questions.py           |   2 +-
     10 files changed, 310 insertions(+), 66 deletions(-)
    5 files left unchanged
    All checks passed!
    ........................................................................ [ 92%]
    ...............................                                          [100%]
    391 passed in 54.95s

### Call 52

Command:
    git diff plugins/factory/scripts/holding.py | grep "^[-+]" | grep -v '^[-+]\s*\(`\|[a-z(].*[a-z.,;:)]$\)' | head -60
Exit: 0
Stages: 0 0 0 0
Output:
    -    (`same_code()`, 460 R4), or not in the same code (`_overlaps()`)."""
    +    on the overlaps in the same code (`same_code()`) when any is, on every one when none is (650
    +    R3); the question names them all. Either way an overlap that doesn't hold is named in the
    +    code (`_overlaps()`)."""
    -    recommended = "hold" if first or any(same_code(w) for w in held_on) else "yes"
    +    recommended = "hold" if first else "yes"
    -            f"{who} overlaps {_overlaps(held_on, closed=True)}: the landing train absorbs that, "
    -            f"or `{answer}` holds it instead: {sets} {_recommended(held_on)}"
    +            f"{who} overlaps {_overlaps(waits, closed=True)}: the landing train absorbs that, "
    +            f"or `{answer}` holds it instead: {sets} {_recommended(waits)}"
    +    record from before; and `text`. None without a record with a `HELD:` line."""
    -        shown, _ = waits_on(
    -        )
    +    was = (now or {}).get("kinds") or {}
    +    overlaps = [w["change"] for w in shown if not w["hold"]]
    +    kinds = {i: "overlap" if was.get(i) == "overlap"
    +             or any(factory.names_change(n, i) for n in overlaps) else "dependency"
    -    ) != want:  # fmt: skip
    +    ) != want or (now["kinds"] is not None and now["kinds"] != kinds):  # fmt: skip
    +        body += f"KINDS: {', '.join(f'{i} {kinds[i]}' for i in ids)}\n"

### Call 53

Command:
    git grep -n "SEEN:\|APPROVES:" -- README.md docs/ AGENTS.md plugins/ scripts/ skills/ ':!*.py' | cut -c1-160; echo ----; git grep -n -i "recommends the hold\|hold.recommended\|recommended\` \`hold\|hold, first" -- README.md docs/ AGENTS.md plugins/ skills/ scripts/ | cut -c1-180
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:1923:whose yes approved the run (its record's `APPROVES:` line, not yet released) reads `waits on 288,
    plugins/factory/README.md:88:with `APPROVES:` and `RUN:`, the digest of that run (`run_digest()`), vouched by the records
    plugins/factory/README.md:1414:                                a hold whose yes approved the run, APPROVES: build or spec, RUN: its
    plugins/factory/README.md:1415:                                digest and SEEN: every overlap the yes was told the train
    ----
    plugins/factory/README.md:80:(`hold.recommended`), first, for any overlap, the same code included: a resolve takes minutes, a
    plugins/factory/skills/build/SKILL.md:258:printed, `yes` first, labelled ` (Recommended)` (`hold.recommended`), which is no part of the
    plugins/factory/skills/build/hold.md:12:`hold.recommended` says, and the hold waits only on the overlaps in the same code, when any is.

### Call 54

Command:
    git grep -n "held()\|held_approves\|held_since" -- scripts/run_records.py docs/ plugins/factory/README.md AGENTS.md | grep -v "^scripts/run_records.py:[0-9]*:def " | cut -c1-200 | head; git grep -n -i "depends_on" -- docs/REFERENCE.md README.md | grep -i "land after\|waits on another\|order" | cut -c1-200
Exit: 0
Stages: 0 0 0
Output:
    plugins/factory/README.md:2202:  read-only), for `status`'s and the board's Stalled (`stalled_of()`, `busy_held()`, 435), never
    plugins/factory/README.md:2210:- **The train's run lock**, for the board and `status` (`train_run_held()`); the train state
    scripts/run_records.py:309:# life, which `sdlc.py`'s `busy_held()` tries read-only. A change whose step is the supervisor's,
    scripts/run_records.py:319:# matching another's longer slug (a slug holds no dot). `sweep` and `sdlc.py` (`busy_held()`,
    scripts/run_records.py:517:    """Each id `held()` reads, mapped to its `KINDS:` word, `dependency` or `overlap` (650 R6), or
    docs/REFERENCE.md:1580:asks one question for all, and creates them in that order, each `depends_on:` the number `new`

### Call 55

Command:
    git grep -n "held.md" -- plugins/factory/README.md docs/ AGENTS.md | cut -c1-200; git grep -n -i "depends_on:" -- docs/REFERENCE.md README.md docs/CONTRIBUTING.md | head -20 | cut -c1-200
Exit: 0
Stages: 0 0 0
Output:
    docs/REFERENCE.md:1920:(its `runs/held.md`, at `plan` or `design`) stays in Planned or Designing, never Needs you. Its
    plugins/factory/README.md:87:--approves build --run <digest>`, which sets `depends_on:` in place and writes `runs/held.md`
    plugins/factory/README.md:1412:  runs/held.md                  HELD: the changes a hold waits on, then SINCE: when, and KINDS:
    plugins/factory/README.md:2094:overlap's measure) and the hold (`runs/held.md`, `hold`, `hold --release` and `hold --wait`) live
    docs/REFERENCE.md:1529:`/sdlc:intent <id>`, with those changes' numbers on its `depends_on:`, and the factory offers to
    docs/REFERENCE.md:1580:asks one question for all, and creates them in that order, each `depends_on:` the number `new`
    docs/REFERENCE.md:1917:takes its place, or `seed --discard` removes the folder. A change whose `depends_on:` names an
    docs/REFERENCE.md:2029:`depends_on:` alone), then how long it has waited, since its hold, else since it was opened. A
    docs/REFERENCE.md:2237:  `depends_on:` line shows as blocking it. `/sdlc:close` renders it a last time, labels it
    docs/REFERENCE.md:3296:Waits while a `depends_on:` change is still open count as **blocked**. It also records the stops
    docs/REFERENCE.md:3586:`wait_depends` (a change on its `depends_on:` line not yet closed, from ready to that change's
    docs/REFERENCE.md:3587:`Close` commit on the base branch; 0 with no `depends_on:`, and nothing for one with no `Close`

### Call 56

Command:
    grep -n "^##.*What sdlc reads" plugins/factory/README.md; awk '/What sdlc reads and writes/{f=1} f&&/hold|HELD/{print NR": "$0}' plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    2167:### What sdlc reads and writes of the factory's
    2190:   while it waits, its cause noted (`_note_cause()`); and the hand gate's hold there while it holds
    2191:   its slots (`_take_hold()`, `_hand_slot()`, 309, 374).
    2193:   board (`gate_queue()`), and the holds of the steps holding slots and the last memory reading
    2201:   each `agent`, `gate`, `check` and `precheck` holds there for its life (`BUSY_GLOB`, tried
    2231:   still holds (on GitHub issues, its issue still holds them, so none is put back). The factory's

### Call 57

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 650 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/650-holds-wait-only-on-code-they-use/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    650-holds-wait-only-on-code-they-use: the remote gate warns: the gate mirror's Actions budget is spent, so remote gates fall back here until 2027-01-01: raising it by $149 would carry it there

### Call 58

Command:
    ls .sdlc/work/650-holds-wait-only-on-code-they-use/build/ 2>/dev/null; ls .sdlc/work/650-holds-wait-only-on-code-they-use/runs/ 2>/dev/null; git status --short
Exit: 0
Output:
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    owed.md
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
     M plugins/factory/README.md
     M plugins/factory/agents/intent-writer.md
     M plugins/factory/scripts/holding.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/build/hold.md
     M scripts/run_records.py
     M skills/intent/SKILL.md
     M tests/test_holding.py
     M tests/test_modules.py
     M tests/test_short_questions.py
    ?? .sdlc/work/650-holds-wait-only-on-code-they-use/

### Call 59

Command:
    head -5 check.sh; grep -n "pytest\|validate" check.sh
Exit: 0
Output:
    set -euo pipefail
    cd "$(dirname "$0")"
    9:# steps, with pytest told `--round`, which leaves out the slow scratch-repo tests
    11:# triggers. `--rest` (484) is pytest alone, told `--rest`, which runs exactly what `--round` left
    16:# that failed there, pytest alone runs, told `--failed`, which keeps only those ids; when it can't
    17:# (a failure outside pytest, an error, fewer ids than pytest's count, a remote gate's failures
    23:# format check and pytest there; its 0 leaves only the validates to run here, and any other exit
    28:# `pytest --round` there, handed back to `round_check`, `./check.sh --round`. `--remote` alone is
    29:# its `land_remote` (572), `run --full`, the whole of pytest across the runners' shards, handed
    53:# `TMPDIR` points there, so pytest's numbered `pytest-of-<user>/pytest-N` folders, one a run, go
    67:  exec uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal --rest
    77:  exec uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal --failed
    82:  # The round's pytest there, or, for a landing or a bisect that named no ids, the whole of it.
    99:  # No tolerance for pytest's exit 5 ("no tests collected"): discovery breaking is a red gate.
    100:  # The tests run across the cores (pytest-xdist), which keeps pytest's exit codes: as many
    104:  # tests on a machine without Chromium (docs/CONTRIBUTING.md, *The gate*). `pytest -rs` names
    106:  uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal ${round[@]+"${round[@]}"}
    108:# The sdlc plugin and the marketplace live in one folder here, so one validate covers both. The
    110:claude plugin validate --strict .
    111:claude plugin validate --strict plugins/factory

