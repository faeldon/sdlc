# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0a186459-cd21-4179-a064-b21423840c0f
Task: build

### Call 1

Command:
    ls .sdlc/work/455-board-reads-at-a-glance && cat .sdlc/work/455-board-reads-at-a-glance/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Problem

    The board (`scripts/board.html`, served by `scripts/board.py`) is where the person sees what the
    factory needs from them, and a review of its screenshots on 2026-12-19 found it explains itself in
    sentences where a glance should do. The five seeds this change takes each fix one part:

    - **The header and Machine strip (2026-12-19-5).** The Seeds button counts nits an open change
      already takes in and ideas still waiting on an `After:` seed, because `register()` sums
      `next_up()`'s theme counts. The subtitle repeats the base branch. The Machine strip is a
      sentence about the pool, "N of M slots in use" and a fit/weight split, where a CPU reading, a
      memory word and a legend of what holds the slots would say it at a glance; its meter is
      `aria-hidden` because the sentence named it. Gate queue rows show the change's folder name,
      which `overflow-wrap: anywhere` breaks mid-word, and Waiting on others rows don't say how long
      each has waited (a hold's `SINCE:` and a change's `opened:` stamp never reach the card).
    - **The attention band and card colour (2026-12-19-6).** Needs you and Stalled sit as two
      columns, 3fr to 1fr, each saying "nothing waiting here" when empty, so an empty band still takes
      a strip of the page. A card's state is told by a fill in one column (`--ready-bg`), a stripe in
      others, and nothing on an owed deploy. An empty column is a sentence. The page has no SVG and
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/455-board-reads-at-a-glance/intent.md && ls -R .sdlc/work/455-board-reads-at-a-glance/runs && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Open questions

    - ~~Do the five seeds land as one change, or does the spec split the drawer (2026-12-19-11) or the
      depth split (2026-12-19-10) out if the spec grows past what one review reads well?~~ Resolved:
      one change; the spec groups its requirements A to E by seed, and the run's yes kept them whole.
    - ~~The builder model on the card reads "–" until the builder runs, since `models_at` lives only in
      `start`'s output: is that enough, or should a card read the run's planned model from somewhere
      it is recorded?~~ Resolved: the spec's R16 reads it from `runs/session-start.jsonl`, written as the
      builder's session starts, and "–" before that.
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    ?? .sdlc/work/455-board-reads-at-a-glance/
    c34bb15e Update 2026-12-19-9, 2026-12-19-10, 2026-12-19-11, 2026-12-19-12
    2482880b Update 2026-12-19-7, 2026-12-19-8, 2026-12-19-12
    81109921 File 2026-12-19-5, 2026-12-19-6, 2026-12-19-7, 2026-12-19-8, 2026-12-19-9, 2026-12-19-10, 2026-12-19-11, 2026-12-19-12, 2026-12-19-13

### Call 3

Command:
    cat .sdlc/work/455-board-reads-at-a-glance/spec.md
Exit: 0
Output:
    - **Narrowing the theme counts themselves**, so the Seeds button could keep summing them. Rejected: `status`'s Themes line and the no-theme nudge read those counts, and the intent keeps them listing every open entry. A separate count is the
    - **Working out the narrower count in `board.py` from `groups`.** Rejected: it would redo `next_up()`'s `taken_ids` and waiting rules outside it, which the "never ranked again" rule forbids, and the two could drift.
    - **Inline SVG markup, an icon font or emoji.** Rejected: markup needs a parser the page refuses, a font is an external asset the page doesn't load, and the intent rules out emoji.
    - **Keeping two attention columns and hiding an empty one.** This was the subtraction considered, and it was rejected: a lone Stalled card would still take a 1fr column beside an empty space. One gallery with a stripe per card says the same
    - **A second `opened:` parser in `board.py`**, which would avoid touching `closing.py`. Rejected: two readers of one stamp can disagree about a malformed one, and the deep review the move costs is small.
    - **Showing the planned builder model from `start`'s `models_at`.** Rejected: it lives only in `start`'s output, and the core never runs the factory. `session-start.jsonl` gives the model from the moment the builder's session starts.
    - **Dropping the slot meter and keeping the sentence.** This is the other subtraction, and it was rejected: the meter shows the pool at a glance, and the sentence is the part that needed explaining. Removing the sentence and labelling the m
    - **Splitting the depth medians into a later change**, as seed 2026-12-19-10's own text says. The intent bundles it. It is small (R23, R24) and builds on R18's basis title, so it is kept here unless the person splits it.
    - **Separate tables for each step's depth in history.** Rejected: one pass that builds both keys reads history once a tip, as now.

    ## Verification

    - `./check.sh` passes: ruff, the format check, the suite and `claude plugin validate --strict` all clean.
    - `uv run --group dev pytest -q -rs tests/test_board.py tests/test_board_browser.py tests/test_next_up.py tests/test_modules.py tests/test_gate_queue.py tests/test_archive.py -n auto --dist worksteal` passes. Its skip summary should list no
    - `uv run --quiet --script scripts/sdlc.py status --json` prints `next_up.startable`, a whole number no larger than the sum of `next_up.themes[*].counts`.
    - `factory.py accept` (or `/sdlc:ship`) runs the `checks.md` sections *opened_at lives beside OPENED_FORMAT* and *The docs say the board's new words*, each exiting 0.
    - The person's checks:
      - Open `uv run --quiet --script scripts/sdlc.py board` in light and dark, with a factory run in flight, a held change and an open register, and compare it with the design canvas "Board redesign from the review".
      - Run ship's UI passes (`sdlc:ui`, `sdlc:ux`), which run only at the person's prompt.

### Call 4

Command:
    cat .sdlc/work/455-board-reads-at-a-glance/plan.md && wc -l scripts/board.html scripts/board.py scripts/sdlc.py scripts/factory_records.py scripts/closing.py tests/test_board.py tests/test_board_browser.py tests/test_next_up.py tests/test_modules.py tests/test_archive.py && ls tests/fixtures/board/ && echo $SDLC_CPUS && which node
Exit: 0
Output:
    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
        1483 scripts/board.html
        1333 scripts/board.py
       14207 scripts/sdlc.py
        2756 scripts/factory_records.py
        1818 scripts/closing.py
        5168 tests/test_board.py
         620 tests/test_board_browser.py
        1145 tests/test_next_up.py
        2521 tests/test_modules.py
        3435 tests/test_archive.py
       34486 total
    build.sh
    changes
    serve.sh
    1
    <home>/.nvm/versions/node/v20.0.0/bin/node

### Call 5

Command:
    grep -n "^def \|^@needs_node\|^NODE\|^_HARNESS\|^def _run_cards" tests/test_board.py | head -400
Exit: 0
Output:
    4719:def test_the_machine_lines_are_built_as_text() -> None:
    4735:def _machine_line(machine: dict) -> str:
    4761:@needs_node
    4771:def test_the_strip_says_the_cpu_reading_beside_memory(repo, figures, said) -> None:
    4789:def test_a_park_on_the_machine_reads_apart_from_a_host_park(repo) -> None:
    4809:def test_a_finding_is_neither_pending_nor_assumed_in_any_reader(tmp_path) -> None:
    4831:def test_the_state_lists_the_persons_open_instructions(repo: Path) -> None:
    4863:def test_the_state_and_page_carry_each_open_deploy(repo: Path) -> None:
    4890:def _epoch(text: str) -> float:
    4894:def _cost_row(role: str, started: str, ended: str) -> str:
    4901:def test_a_factory_card_times_its_run(repo) -> None:
    4949:def test_each_file_gets_its_note(repo) -> None:
    5008:def test_the_register_gives_nits_the_ready_group(repo, monkeypatch) -> None:
    5040:def test_status_json_carries_no_board_fields(repo, capsys) -> None:
    5058:def _run_cards(call: str, given: object) -> object:
    5087:@needs_node
    5088:def test_a_cards_findings_never_print_an_object() -> None:
    5114:@needs_node
    5115:def test_the_strip_says_cpu_only_when_read() -> None:
    5159:def test_the_bands_keep_their_place() -> None:

### Call 6

Command:
    sed -n 1,135p tests/test_board.py && sed -n 2278,2400p tests/test_board.py && sed -n 4700,4800p tests/test_board.py && sed -n 5040,5168p tests/test_board.py
Exit: 0
Output:
            {**CARD, "id": "019", "waits_on": ["005", "007"], "held": None, "next": "plan mode"},
            {**CARD, "id": "020", "waits_on": [], "held": None},
        ])  # fmt: skip
        rows = _nodes(waits[0], "li")
        assert [_text(r) for r in rows] == ["018 waits on 005 held", "019 waits on 005, 007 depends_on"]
        assert rows[0]["attrs"]["title"] == "next: waits on 005", rows[0]["attrs"]
        assert "Waiting on others · 2" in _text(waits[0]) and waits[1] is None, "absent when none"


    @pytest.mark.portable
    def test_the_bands_keep_their_place() -> None:
        """450 R13: under the header, the autopilot band, then the Machine strip, then the person's
        instructions, then the board, each in the page's own markup."""
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        body = page[page.index("<body>") : page.index("<script>")]
        at = [
            body.index(f'id="{name}"') for name in ("autopilot", "gate-queue", "instructions", "board")
        ]
        assert body.index("</header>") < at[0] and at == sorted(at), at
        assert re.search(r"body\.autopilot \{[^}]*border[^}]*\}", page), "the run's border"

### Call 7

Command:
    grep -n "def next_up\|def _next_themes\|OPENED_FORMAT\|def _with_opened\|QUIET_HOURS\|def machine_use\|def gate_queue\|taken_ids\|def _nit_claims\|def frontmatter_list\|def load_change\|def _section\|def _body_of" scripts/sdlc.py | head -60; grep -n "opened_at" scripts/*.py tests/*.py plugins/factory/scripts/*.py | head -30
Exit: 0
Output:
    1816:def frontmatter_list(text: str, key: str) -> list[str] | None:
    2912:OPENED_FORMAT = "%Y-%m-%dT%H:%MZ"
    2915:def _with_opened(text: str, stamp: str) -> str:
    3021:            text = _with_opened(text, datetime.now(UTC).strftime(OPENED_FORMAT))
    4424:def gate_queue(home: Path) -> list[dict]:
    4480:def machine_use(home: Path, trunk: str | None = None) -> dict:
    6723:QUIET_HOURS = 24
    8020:def _body_of(text: str) -> str:
    8027:def _section(text: str, heading: str) -> str:
    10315:def next_up(home: Path, cfg: dict, open_changes: list[dict], today: date) -> dict:
    10377:    taken_ids = {i for ids in drafts.values() for i in ids} | set(claimed)
    10378:    taken_ids |= {
    10454:        items, every + pending, nits, today, command, nits_command, pending, taken_ids
    10522:def _next_themes(
    10811:def _nit_claims(home: Path, ids: list[str]) -> dict[str, str]:
    14071:        rec["quiet"] = touched is None or now - touched > QUIET_HOURS * 3600
    scripts/closing.py:356:def opened_at(text: str) -> datetime | None:
    scripts/closing.py:504:    opened = opened_at(text)
    tests/test_archive.py:2536:    assert sdlc.closing.opened_at(text) == datetime.strptime(stamp, "%Y-%m-%dT%H:%MZ").replace(
    tests/test_archive.py:2894:    assert sdlc.closing.opened_at(intent) > CLOSED_AT, "a time that parses, not a malformed one"

### Call 8

Command:
    sed -n 2905,2930p scripts/sdlc.py && sed -n 350,375p scripts/closing.py && sed -n 495,510p scripts/closing.py && sed -n 10315,10660p scripts/sdlc.py
Exit: 0
Output:
    TRIAGE_REF_NEEDED = ("resolved", "duplicate")


    def _triage_verdicts(
        triaged: list[str], whys: list[str], refusals: list[str]
    ) -> tuple[list[str], list[str], list[int]]:
        """`--triaged <N>=<verdict>[:<ref>]` and `--why <N>=<text>` as the `Sdlc-Triaged:` trailers,
        the `Why #N:` body lines and the issue numbers, adding to `refusals` what's malformed: a
        verdict not in TRIAGE_VERDICTS, a resolved or duplicate one with no ref, any other with no
        why. The why is the reason the issue's closing comment gives."""
        said: dict[int, str] = {}
        for w in whys:
            n, _, text = w.partition("=")
            if not n.strip().lstrip("#").isdigit() or not text.strip():
                refusals.append(f"--why {w}: give it as <N>=<one line>")
                continue
            said[int(n.strip().lstrip("#"))] = " ".join(text.split())
        trailers, body, numbers = [], [], []
        for t in triaged:
            n, _, rest = t.partition("=")

### Call 9

Command:
    sed -n 1,80p tests/test_next_up.py && grep -n "^def test\|^def _" tests/test_next_up.py | head -80 && sed -n 4300,4400p tests/test_board.py && sed -n 5000,5040p tests/test_board.py
Exit: 0
Output:
            found.append(real(*a, **k))
            return found[-1]

        monkeypatch.setattr(sdlc, "next_up", keep)
        reg = board.state(repo)["register"]
        [got] = found
        rows = [r for g in reg["groups"] for r in g["items"]]
        theirs = [r for g in got["all"] for r in g["items"]]
        assert [r["id"] for r in rows] == [r["id"] for r in theirs], "next_up()'s order"
        nits = [r for r in rows if r["kind"] == "nit"]
        assert nits and all(r["group"] == "ready" for r in nits), nits
        for mine, row in zip(rows, theirs, strict=True):
            assert mine == {**row, **({"group": "ready"} if row["kind"] == "nit" else {})}, mine
        assert all("group" not in r for r in theirs if r["kind"] == "nit"), "its own rows untouched"
        for mine, group in zip(reg["groups"], got["all"], strict=True):
            assert {**mine, "items": None} == {**group, "items": None}, "no other field changes"


    @pytest.mark.portable
    def test_status_json_carries_no_board_fields(repo, capsys) -> None:

### Call 10

Command:
    grep -n "^def \|^[A-Z_]* = \|^SINCE_RE\|^HELD" scripts/factory_records.py | head -200
Exit: 0
Output:
    1674:def timed_rows(text: str) -> list[tuple[datetime, datetime, str]]:
    1686:def ejections(show) -> list[dict]:
    1693:def land_asks(listing) -> int:
    1699:def spend_rows(show, dropped: bool = False) -> dict:
    1747:NO_ROUNDS = "runs recorded before rounds"
    1748:NO_ARBITER = "no arbiter record"
    1749:NO_SENDER = "no round sent it back"
    1750:REWORK_MISSING = (NO_ROUNDS, NO_ARBITER, NO_SENDER)
    1752:SENDERS = {"decided": "answer", "direct": "direction"}
    1755:def _apportion(units: int, weights: dict[str, Fraction]) -> dict[str, int]:
    1766:def rework_causes(show, rows: list[dict]) -> list[dict | None]:
    1834:def land_sinces(text: str) -> list[datetime]:
    1839:def landing_accepts(text: str) -> int:
    1849:def ready_waits(text: str) -> dict[str, list[tuple[datetime, datetime]]]:
    1863:ANSWER_TASKS = ("decided", "direct", "reask")
    1866:def idle_waits(show, listing, ready: datetime) -> dict:
    1912:def train_spans(text: str, closed: datetime) -> list[tuple[datetime, datetime]]:
    1943:CLONE_MARK = "<path-to-clone>"
    1944:HOME_MARK = "<home>"
    1945:TMP_MARK = "<tmp>"

### Call 11

Command:
    sed -n 1,57p scripts/factory_records.py && sed -n 360,400p scripts/factory_records.py && sed -n 875,1150p scripts/factory_records.py && sed -n 1190,1240p scripts/factory_records.py && sed -n 1600,1700p scripts/factory_records.py
Exit: 0
Output:
            if start and end and start <= end:
                out.append((start, end, str(row.get("role") or "")))
        return out


    def ejections(show) -> list[dict]:
        """`runs/ejections.jsonl`'s rows, read through `show`, in order: each time a train put the
        change back, `{"at", "land", "cause", "train"}` (`train`, the train's `began`, from 180 on). A
        line that doesn't parse as an object is passed over."""
        return _json_rows(show(EJECTIONS.as_posix()) or "")


    def land_asks(listing) -> int:
        """How many fixes the person asked for at landing: the change's `build/land-<n>.ask.md`
        files (`LAND_ASK_RE`), read through `listing`."""
        return sum(1 for path in (listing("build") or "").splitlines() if LAND_ASK_RE.match(path))


    def spend_rows(show, dropped: bool = False) -> dict:
        """Each agent run's spend in a change's `runs/costs.jsonl`, read through `show`, in order:

### Call 12

Command:
    grep -n "def held_record" -A30 plugins/factory/scripts/holding.py; grep -n "SESSION_STARTS\|HELD_TEXTS" plugins/factory/scripts/*.py tests/*.py | head -20; grep -n "def vouched_in\|def read_gate_attempts\|def gate_attempts\|def vouched_in" -A14 scripts/factory_records.py
Exit: 0
Output:
    2020-    except FileNotFoundError:
    2021-        return []
    2022-    return read_gate_attempts(text)
    2023-
    2024-
    2025:def read_gate_attempts(text: str) -> list[dict]:
    2026-    """A gate record's attempts, oldest first, each its verdict, build, exit, seconds and slot
    2027-    wait (`waited`, None for an attempt from before the `Waited:` line), the command it ran
    2028-    (`command`, None before the `Command:` line), its `scope` (`round` for a round check's
    2029-    attempt, else `full`) and its output's tail, unindented (`tail`, [] for
    2030-    none), read by line as `factory.py`'s `read_gate_file()` reads one: the output is indented,
    2031-    so a line of it never reads as the record's."""
    2032-    attempts: list[dict] = []
    2033-    in_tail = False
    2034-    for line in text.splitlines():
    2035-        if line.startswith("## Attempt "):
    2036-            attempts.append(
    2037-                {"verdict": None, "build": None, "exit": None, "seconds": None, "waited": None,
    2038-                 "command": None, "scope": "full", "tail": []}
    2039-            )  # fmt: skip

### Call 13

Command:
    sed -n 5415,5460p plugins/factory/scripts/factory.py && sed -n 2270,2330p tests/test_modules.py && grep -n "def test_every_shared_name_is_the_factorys" -A40 tests/test_modules.py | head -60 && cat .sdlc/work/455-board-reads-at-a-glance/runs/session-start.jsonl | head -3
Exit: 0
Output:
    1879-    records = _load("factory_records_park_pins", RECORDS_PY)
    1880-    factory = _load("factory_park_pins_theirs", FACTORY_PY)
    1881-    shared = {
    1882-        name
    1883-        for name in set(vars(records)) & set(vars(factory))
    1884-        if not name.startswith("__") and _comparable(getattr(records, name))
    1885-    }
    1886-    park = {"PARKED", "PARKED_RE", "RESOURCE_RE", "HOLDER_RE", "RETRY_RE", "DEADLINE_RE",
    1887-            "ATTEMPTS_RE", "NOTE_RE", "CONTROL_RE"}  # fmt: skip
    1888-    assert park <= shared, f"no longer pinned: {sorted(park - shared)}"
    1889-
    1890-
    1891-def test_the_hold_records_names_stay_pinned() -> None:
    1892-    """338 R4: the hold record's names stay among those `test_every_shared_name_is_the_factorys`
    1893-    compares, so none of `factory_records.py`'s copies drops out of its pin."""
    1894-    records = _load("factory_records_hold_pins", RECORDS_PY)
    1895-    factory = _load("factory_hold_pins_theirs", FACTORY_PY)
    1896-    shared = {
    {"session": "eab79a38-fedc-4d4e-9768-83115d980888", "role": "spec-writer", "model": "opus", "effort": "high", "model_from": "config"}
    {"session": "0a186459-cd21-4179-a064-b21423840c0f", "role": "builder", "model": "opus", "effort": "high", "model_from": "config"}

### Call 14

Command:
    head -c 600 .sdlc/work/455-board-reads-at-a-glance/runs/costs.jsonl; echo; head -c 400 .sdlc/work/455-board-reads-at-a-glance/runs/machine-use.jsonl; echo; grep -n "def record_cost" -A30 plugins/factory/scripts/factory.py | grep -n "effort\|model" | head
Exit: 0
Output:
    {"session": "eab79a38-fedc-4d4e-9768-83115d980888", "role": "spec-writer", "model": "opus", "effort": "high", "model_from": "config", "cost_usd": 3.0935575999999996, "duration_ms": 352426, "turns": 63, "in": 80, "out": 38088, "cache_create"

    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 10, "admitted": "fit", "since": "2026-12-19T01:58:35Z", "until": "2026-12-19T01:58:36Z", "wall": 0.468, "cpu": 0.048, "peak_kb": 5984}
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 10, "admitted": "fit", "since": "2026-12-19T01:58:38Z", "unti
    2:9749-    folder: Path, session: str, role: str, model: str, figures: dict,
    4:9751-    *, effort: str | None = None, model_from: str = "config",
    7:9754-    model, the `effort` it passed (None when it passed no flag, `effort_args()`) and whose choice
    8:9755-    the model was, `person` or `config` (454 R6), when it `started` and `ended` (`_utc_now()`'s
    15:9762-    passed = effort if effort_args(effort) else None
    16:9763-    row = {"session": session, "role": role, "model": model, "effort": passed,
    17:9764-           "model_from": model_from, **figures, **times, **(tagged or {})}  # fmt: skip
    26:9773-    and `by_model`; `tokens`, every run's own usage summed; `runs`, the lines read; and `unknown`,

### Call 15

Command:
    sed -n 4424,4560p scripts/sdlc.py && sed -n 14060,14080p scripts/sdlc.py && grep -n "def requirements" -A25 scripts/metrics.py
Exit: 0
Output:
    2139-    try:
    2140-        start = next(i for i, line in enumerate(lines) if line.strip() == "## Requirements")
    2141-    except StopIteration:
    2142-        return {}
    2143-    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    2144-    section = lines[start + 1 : end]
    2145-
    2146-    def items(regex: re.Pattern) -> dict[str, str]:
    2147-        found: dict[str, list[str]] = {}
    2148-        current = None
    2149-        for line in section:
    2150-            m = regex.match(line)
    2151-            if m:
    2152-                current = f"R{m.group(1)}"
    2153-                body = line.strip()
    2154-                body = re.sub(r"^[-*+]\s+", "", body).removeprefix("**")
    2155-                found.setdefault(current, []).append(body)
    2156-            elif current and (not line.strip() or line[:1].isspace()):
    2157-                found[current].append(line)
    2158-            else:

### Call 16

Command:
    grep -n "def test\|totals\|Copied\|Copy failed\|nothing waiting\|col-stalled\|slots in use\|API-equivalent\|touched" tests/test_board_browser.py | head -60; ls tests/fixtures/board/changes; cat tests/fixtures/board/build.sh | head -60
Exit: 0
Output:
    if [ -f "$changes/seed-entry.md" ]; then
      seed=.sdlc/reports/seeds/2026-11-20-1
      mkdir -p "$seed/runs"
      printf '*\n' > .sdlc/reports/.gitignore
      cp "$changes/seed-entry.md" "$seed/entry.md"
      cp "$changes/seed-intent.md" "$seed/intent.md"
      printf 'fixture-spec-session\n' > "$seed/runs/spec-writer.sessions"
    fi

    # A gate record a change carries (`build/round-<n>.gate.md`, `build/land-<n>.gate.md`) is vouched
    # in the factory's records ledger, as the factory vouches each one it writes: a line of its change,
    # its path in the folder and its text's sha256.
    ledger="$(g rev-parse --path-format=absolute --git-common-dir)/sdlc-factory-records.jsonl"
    digest() {
      if command -v sha256sum > /dev/null 2>&1; then sha256sum "$1"; else shasum -a 256 "$1"; fi |
        cut -d ' ' -f 1
    }

    for src in "$changes"/[0-9]*-*/; do
      name=$(basename "$src")

### Call 17

Command:
    sed -n 36,92p tests/test_board_browser.py && sed -n 269,430p tests/test_board_browser.py && sed -n 540,590p tests/test_board_browser.py; python3 -c "import playwright" 2>&1; uv run --group dev python -c "import playwright; print('pw ok')" 2>&1 | tail -1
Exit: 0
Output:
        said, held, command = _copy_says(chromium, url, ["clipboard-read", "clipboard-write"], None)
        assert said == "Copied", said
        assert held == command, (held, command)


    @pytest.mark.browser
    def test_the_next_seeds_copy_says_when_it_failed(board_url, chromium) -> None:
        """450 R10: a clipboard that rejects the write makes Copy say `Copy failed`, never
        `Copied`."""
        _, url = board_url
        said, _, _ = _copy_says(chromium, url, ["clipboard-read", "clipboard-write"], REJECT_COPY)
        assert said == "Copy failed", said


    @pytest.mark.browser
    def test_the_change_drawer_groups_its_files(board_url, chromium) -> None:
    Traceback (most recent call last):
      File "<string>", line 1, in <module>
    ModuleNotFoundError: No module named 'playwright'
    pw ok

### Call 18

Command:
    grep -n "base branch and the live status line\|slots in use\|every ready or waiting idea and bug\|API-equivalent\|nothing waiting here\|touched\b" docs/REFERENCE.md docs/FEATURES.md plugins/factory/MACHINE.md docs/*.md README.md plugins/factory/README.md | head -30; grep -n "Landing\|attention band\|Machine strip" docs/FEATURES.md | head; grep -n "def test_the_machine_doc_quotes_what_the_code_prints" -A40 tests/*.py
Exit: 0
Output:
    tests/test_gate_queue.py-994-    free = list(range(6))  # the agents' room, 6 to 9, full: 4 of the pool in use
    tests/test_gate_queue.py-995-    agent = (
    tests/test_gate_queue.py-996-        f"waiting for {factory._slots_text('agent', 1)} ({factory._use_text('agent', free, 10, 1)})"
    tests/test_gate_queue.py-997-    )
    tests/test_gate_queue.py-998-    place = factory._place_line(
    tests/test_gate_queue.py-999-        "NNN-slug", 1, {"effective": "normal", "dependents": 1}, 40.0,
    tests/test_gate_queue.py-1000-        factory._slots_text("agent", 1),
    tests/test_gate_queue.py-1001-    )  # fmt: skip
    tests/test_gate_queue.py-1002-    room = factory.ROOM_LINE.format(change="NNN-slug", what=factory.ROOM_WHAT[0], waited="301.4")
    tests/test_gate_queue.py-1003-    memory = "waiting for memory (the machine reports memory pressure)"
    tests/test_gate_queue.py-1004-    source = (ROOT / "plugins" / "factory" / "scripts" / "factory.py").read_text(encoding="utf-8")
    tests/test_gate_queue.py-1005-    assert f'{{change}}: {memory}"' in source
    tests/test_gate_queue.py-1006-    flat = " ".join(page.split())
    tests/test_gate_queue.py-1007-    hand = f"NNN-slug: {gate}, up to {sdlc._wait_text(sdlc.SLOT_WAIT)}"
    tests/test_gate_queue.py-1008-    told = (f"NNN-slug: {gate}", f"NNN-slug: {agent}", place, room, f"NNN-slug: {memory}", hand)
    tests/test_gate_queue.py-1009-    for said in told:
    tests/test_gate_queue.py-1010-        assert f"`{said}`" in flat, said
    tests/test_gate_queue.py-1011-
    tests/test_gate_queue.py-1012-
    tests/test_gate_queue.py-1013-AT = "2026-12-18T12:07:00Z"

### Call 19

Command:
    sed -n 90,135p plugins/factory/MACHINE.md && sed -n 160,175p plugins/factory/MACHINE.md && sed -n 1080,1160p docs/REFERENCE.md && sed -n 1225,1245p docs/REFERENCE.md
Exit: 0
Output:
    `normal` gate, ranked by the open changes waiting on its change and by how long it has waited,
    behind any landing's gate. It prints its place after its waiting line (`NNN-slug: place 2 in line
    for 7 gate slots (normal; 0 open changes wait on it; waited 12s)`), and `/sdlc:status` lists the
    whole line under `Gate queue`, each step's kind and weight with it, and why it waits (`slots
    full`, `memory pressure`, `cores busy`, or `cause unknown` for a step that doesn't say), while
    any step waits (`plugins/factory/README.md`, *The gate queue*). While any step holds
    slots, `status` also prints `Machine: <used> of <slots> slots in use (…); slots by measured fit <n>,
    by fixed weight <n>`. The board's Machine strip, one row under its header, shows three parts.
    Machine is a meter of the pool's slots, each filled by the kind of step holding it, beside the
    same words, `8 of 10 slots in use (gate 7, agent 1); slots by measured fit 0, by fixed weight 8 ·
    memory: no pressure at <time>`, from the holds the running steps keep, a hand gate's among them,
    and the memory reading the last wait decided on, with `cpu <load>/<cores>` only when that reading
    holds both: a step admitted by its fixed weight, on Windows, or with `SDLC_NO_CPU_READING=1` takes
    none, so neither says `cpu`. Gate queue is one row per waiting step: its place, change, kind, cause and wait, its
    weight, level and dependents on hover. Waiting on others, shown only while a change waits on
    another, is one row per such change: `018 waits on 005`, and `held` for a held build. A card whose change has a step in the line says `waiting for
    the machine: place 2 · agent · 3m · slots full`. The board and `status` only read the queue, the
    holds and the reading: they make, take or remove none.

    A change may keep its **acceptance checks** in `.sdlc/work/NNN-slug/checks.md`: proof that only a

### Call 20

Command:
    grep -n "live status\|attention band\|Needs you and Stalled\|nothing waiting\|API-equivalent\|estimate\b\|Landing\*\*\|being shipped" docs/REFERENCE.md | head -20; sed -n 1015,1040p docs/REFERENCE.md
Exit: 0
Output:
    the same open changes as a live page on `127.0.0.1` until it is stopped, in columns that name the
    state of the work, the same for a change built by hand or by the factory: **Planned** (an intent,
    nothing built), **Designing** (a Tier 2's spec, a factory change at `stage: plan` included while
    its spec-writer runs or its draft waits for the yes, its `stage:` untouched), **Building** (code
    being written, by hand or in the factory's rounds), **Ready** (built and checked, nothing committed:
    a factory change the approver called READY or whose escalation is answered, or a change built by
    hand whose review is written or whose gate is green), **Landing** (being shipped by hand, or
    committed and on its way to the base branch: shipped or dropped and waiting on close, or a factory
    landing or train in flight), **Stalled** (a factory change at `build` idle more than ten minutes at
    a step its supervisor owes, with nothing running on it, its card naming the step and
    `/sdlc-factory:build NNN`, by the rule `■ Stalled` reads, above), and **Needs you** for one with a
    file that won't read, at any stage, or
    whatever else it needs from the person, each card naming it on a `needs you:` line (the texts
    `/sdlc:status`'s `■ Needs you` gives, above): a run that stopped or a blocking decision at `build`,
    an ESCALATE at `test` while its ledger holds an unticked line, a look is unacknowledged (its
    reconsider note's among them), a gate reason isn't green, or it holds no decision at all, an open
    finding at `build` or `test` (`read finding D<n>`), a READY change's included, which is then in
    Needs you rather than Ready until the person ticks it, a landing that stopped, before its commit
    or after, and a written spec waiting on its approval. Each card's
    `next:` line names its own tool's command.

### Call 21

Command:
    sed -n 1040,1060p docs/REFERENCE.md; sed -n 165,175p docs/FEATURES.md; grep -n "test_feature_map\|FEATURES" tests/test_feature_map.py | head -5
Exit: 0
Output:
    decision as `decision-<n>.md`, a file of its folder, and is in Building again. A change built by
    hand moves on from its `stage:` line by what it has touched: to Building once its branch or worktree
    changes a path outside `.sdlc/work/`, to Ready once ship's review has written its `findings.md` or
    its gate run by hand is green on the build as it stands (below), never while that record is current
    - **`Planned`**: an intent, nothing built. Specified: `scripts/board.html`. Depends on: `stage: plan`.
    - **`Designing`**: a Tier 2's spec being written. Specified: `scripts/board.html`. Depends on: `stage: design`.
    - **`Building`**: code, by hand or in a factory's rounds. Specified: `scripts/board.html`. Depends on: `stage: build`.
    - **`Ready`**: built and checked, not yet committed. Specified: `scripts/board.html`. Depends on: `stage: test`.
    - **`Landing`**: committed, on its way to the base branch. Specified: `scripts/board.html`. Depends on: `stage: shipped`.
    - **`Stalled`**: a factory change idle at a step only its supervisor takes, nothing running on it for more than ten minutes, naming the step and `/sdlc-factory:build NNN`, which takes it. Specified: `scripts/board.html`. Depends on: `sweep`
    - **`Needs you`**: a change waiting on the person, each card saying for what. Specified: `scripts/board.html`. Depends on: `WAIT`.
    - **`attention band`**: Needs you and Stalled, leading the page at every width above the five columns of the flow. Specified: `scripts/board.html`. Depends on: `Needs you`, `Stalled`.
    - **`Machine strip`**: one row under the board's header: the pool's slots as a meter with the slots in use, memory and CPU; the gate queue; and the changes waiting on others. Specified: `plugins/factory/MACHINE.md`. Depends on: `factory`.
    - **`card`**: one change in its column: tier, stage, next command and what it needs. Specified: `scripts/board.py`. Depends on: `change`.
    - **`step track`**: a factory run's round as a row of its steps, the current one timed. Specified: `scripts/board.html`. Depends on: `factory`.
    1:"""The two maps (179): `docs/FEATURES.md`, every feature a host gets with its definition, where it
    18:FEATURES = ROOT / "docs" / "FEATURES.md"
    50:    for line in _text(FEATURES).splitlines():
    103:    text = _text(FEATURES)
    114:    text = _text(FEATURES)

### Call 22

Command:
    grep -n "estimate\|touched\b\|API-equivalent\|nothing waiting here\|col-stalled\|decisionWord\|progressRow\|roundRow\|base \${st.trunk}\|slots in use\|ready-bg\|being shipped\|\"samples\"\|\[\"samples\"\]\|machineWait\|money(\|STEP_WORDS\|ago(" tests/test_board.py | head -80
Exit: 0
Output:
    2864:    assert table["land-gate/1"] == {"seconds": 40, "samples": 3}
    2867:    assert (progress["typical"], progress["fraction"], progress["samples"]) == (40, 0.95, 3)
    2875:    rounds = re.search(r"function roundRow\(r\) \{(.*?)\n\}", script, re.S).group(1)
    2877:    row = re.search(r"function progressRow\(p\) \{(.*?)\n\}", script, re.S).group(1)
    2887:    row = re.search(r"function progressRow\(p\) \{(.*?)\n\}", script, re.S).group(1)
    3270:    assert table["land-ship/2"] == {"seconds": 20, "samples": 3}
    3279:    history = {f"land-{step}/1": {"seconds": 60, "samples": 3} for step in factory.LAND_STEPS}
    3405:    for name in ("column", "_seen", "_touched", "_rebasing"):
    3557:    Designing, on the board and in `status`, its `stage:` line untouched; one with neither, or
    3768:    words = re.search(r"const STEP_WORDS = \{(.*?)\};", page).group(1)
    3990:    who = "being shipped, or committed and on its way to the base"
    4722:    assert re.search(r"function machineWait\(w\) \{", script)
    4725:    for words in ("slots full", "memory pressure", "cause unknown", "slots in use"):
    4727:    body = re.search(r"function machineWait\(w\) \{(.*?)\n\}", script, re.S).group(1)
    4730:    assert "machineWait(c.machine_wait)" in card, "the card draws its wait"
    4783:        "Machine1 of 10 slots in use (agent 1); slots by measured fit 0, by fixed weight 1"
    5010:    and changes nothing else: the same rows in `next_up()`'s order, its own rows untouched."""
    5034:    assert all("group" not in r for r in theirs if r["kind"] == "nit"), "its own rows untouched"
    5128:        "Machine8 of 10 slots in use (gate 7, agent 1); slots by measured fit 0, "
    5132:    assert texts[3] == "Machine0 of 0 slots in use · no memory reading yet", texts[3]

### Call 23

Command:
    sed -n 1445,1530p scripts/sdlc.py | grep -n "created\|return\|opened" ; grep -n "^metrics = \|^factory_records = \|metrics = _load\|def _load_board" scripts/sdlc.py | head; cat tests/fixtures/board/changes/018-draft-undo/runs/held.md 2>/dev/null; ls tests/fixtures/board/changes/018-draft-undo tests/fixtures/board/changes/018-draft-undo/runs 2>/dev/null; sed -n 60,140p tests/fixtures/board/build.sh
Exit: 0
Output:
      for record in "$tree/.sdlc/work/$name"/build/*.gate.md; do
        [ -f "$record" ] || continue
        printf '{"change": "%s", "record": "build/%s", "sha256": "%s"}\n' \
          "$name" "$(basename "$record")" "$(digest "$record")" >> "$ledger"
      done
      step="$tree/.sdlc/work/$name/runs/step.md"
      if [ -f "$step" ]; then
        sed "s/^SINCE: @NOW@\$/SINCE: $(date -u +%Y-%m-%dT%H:%M:%SZ)/" "$step" > "$step.new"
        mv "$step.new" "$step"
      fi
      verdict=$(sed -n "s/^$name //p" "$changes/gates")
      if [ "$verdict" = fail ]; then
        printf 'red\n' > "$tree/RED"
      fi
      g -C "$tree" add -A
      g -C "$tree" commit -q -m "$name"
      if [ -n "$verdict" ]; then
        (cd "$tree" && uv run --quiet --script "$sdlc" gate "$name" > /dev/null) || true
      fi
    done

### Call 24

Command:
    sed -n 83,118p tests/test_next_up.py && sed -n 905,1030p tests/test_next_up.py && sed -n 183,198p tests/test_next_up.py
Exit: 0
Output:
    # ---------------------------------------------------------------- 294: a seed's standing


    def test_a_seed_waits_while_its_after_seed_is_open(tmp_path: Path) -> None:
        root = _repo(tmp_path)
        first = _seed("2026-10-01", "Reopen drafts")
        second = _seed("2026-10-02", "Share drafts", after='"Reopen drafts"')
        _ideas(root, first, second)
        assert [i["title"] for i in _next(root)["items"]] == ["Reopen drafts"]

        # The first phase shipped, so its entry left the register: the second is next in its series.
        _close(root, "001-reopen-drafts", "Reopen drafts")
        _ideas(root, second)
        [item] = _next(root)["items"]
        assert item["rule"] == "series" and item["label"] == 'next in series after "Reopen drafts"'
        assert _next(root)["warnings"] == []


    def test_a_mistyped_after_title_warns_and_is_never_next_in_series(tmp_path: Path) -> None:

### Call 25

Command:
    sed -n 430,440p tests/test_next_up.py && tail -30 tests/test_next_up.py
Exit: 0
Output:
            root,
            _entry("2026-10-01", "Reopen drafts"),
            _after("2026-10-02", "Share drafts", "Reopen drafts"),
            _entry("2026-10-03", "Sync drafts"),
        )
        _write(
            root,
            ".sdlc/work/009-reopen/intent.md",
            "---\nid: 009\nslug: reopen\ntier: 1\nstage: build\ncreated: 2026-10-20\n"
            "updated: 2026-10-20\nidea: 2026-10-01-1\n---\n\n# 009 — reopen\n",
        )
        monkeypatch.chdir(root)
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--json"])
        sdlc.main()
        data = json.loads(capsys.readouterr().out)["next_up"]
        assert set(data) == {"items", "warnings", "seeds"}
        assert data["seeds"]["2026-10-02-1"]["depends_on"] == ["009"]
        a = sdlc.analyze(root)
        want = sdlc.next_up(root, sdlc.load_config(root)[0], a["open"], date.fromisoformat(a["today"]))
        assert json.dumps(data["items"]) == json.dumps(want["items"])

### Call 26

Command:
    grep -n '"seeds": ' scripts/sdlc.py | head; grep -n '"warnings": .*"seeds"\|next_up\]\|\["next_up"\] = ' scripts/sdlc.py | head
Exit: 0
Output:
    10036:                "groups": {"changes": [], "seeds": []},
    10210:            out["milestones"].append({**row, "seeds": list(dict.fromkeys(seeds))})
    10491:            "all": grouped, "seeds": _standings(ideas, states, holder, taker)}  # fmt: skip
    14039:                                      "seeds": found["seeds"]},
    14154:    a["next_up"] = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))

### Call 27

Command:
    sed -n 14030,14042p scripts/sdlc.py
Exit: 0
Output:
                i["id"] for i in product["items"] if i["status"] == "open"
            ]  # fmt: skip
            # And each seed's standing (294): its state, its `After:` seeds and the changes taking
            # them, which build's seed path and `/sdlc:intent <id>` read.
            # And the person's open instructions about the queue (434 R8).
            alive = _alive(a, ready_to_close(root) + held_by_rebase(home))
            lines, _ = instructions(home, cfg["git"]["base"], alive)
            # And each open change with its `stalled` (435 R11), `stalled_of()`'s, or null.
            print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"],
                                          "seeds": found["seeds"]},
                              "direction": direction_open(home, cfg),
                              "outcomes": outcomes, "instructions": lines,
                              "changes": _stalled_changes(root, home, a),

### Call 28

Command:
    cat >> tests/test_next_up.py <<'EOF'


    # ---------------------------------------------------------------- 455: what can start now


    @pytest.mark.portable
    def test_startable_leaves_out_taken_and_waiting_seeds(tmp_path: Path) -> None:
        """455 R1: `startable` counts the ready ideas and bugs and the open nits of any cost, less
        every id `taken_ids` holds (a seed draft's, a nit an open change takes in by its `idea:` line
        or `_nit_claims()`), and never a waiting seed; the themes' counts are unchanged."""
        root = _repo(tmp_path)
        _ideas(
            root,
            _entry("2026-10-01", "Share drafts", "idea", "Theme: drafts"),
            _entry("2026-10-02", "Saving twice", "bug", "Theme: drafts", "Severity: high"),
            _entry("2026-10-03", "Sync drafts", "idea", "Theme: drafts"),
            _after("2026-10-04", "Merge drafts", "Share drafts"),
            _nit("005-1", "drafts", "2026-10-05"),
            _nit("006-1", "drafts", "2026-10-06", cost="M"),
            _nit("007-1", "drafts", "2026-10-07"),
            _nit("008-1", "drafts", "2026-10-08"),
        )
        before = _next(root)
        assert before["startable"] == 7, before["startable"]
        _draft(root, "2026-10-03-1")
        _write(
            root,
            ".sdlc/work/009-tidy/intent.md",
            "---\nid: 009\nslug: tidy\ntier: 1\nstage: build\ncreated: 2026-10-20\n"
            "updated: 2026-10-20\n---\n\n# 009 — tidy\n\n## Approach\n\n"
            "Nits taken in: 2026-10-07-1.\n",
        )
        changes = [{"id": "010", "slug": "keep", "fixes": ["2026-10-08-1"]}]
        after = _next(root, changes)
        # Share, Saving twice, the nits 005 and 006: the draft's, the claimed and the fixed are out,
        # and Merge drafts waits on Share drafts.
        assert after["startable"] == 4, after["startable"]
        assert [t["counts"] for t in after["themes"]] == [t["counts"] for t in before["themes"]]
        assert sum(sum(t["counts"].values()) for t in after["themes"]) == 8


    @pytest.mark.portable
    def test_a_waiting_bug_carries_its_severity(tmp_path: Path) -> None:
        """455 R26: a waiting row carries `severity`, a bug's `Severity:` line, else None, as a ready
        row does."""
        root = _repo(tmp_path)
        _ideas(
            root,
            _entry("2026-10-01", "Share drafts", "idea", "Theme: drafts"),
            _entry("2026-10-02", "Saving twice", "bug", "Theme: drafts", "Severity: high",
                   'After: "Share drafts"'),
            _entry("2026-10-03", "Merge drafts", "idea", "Theme: drafts", 'After: "Share drafts"'),
        )  # fmt: skip
        [group] = _next(root)["all"]
        severity = {w["title"]: w["severity"] for w in group["waiting"]}
        assert severity == {"Saving twice": "high", "Merge drafts": None}, severity
    EOF
    grep -n "^def _after" -A5 tests/test_next_up.py
Exit: 0
Output:
    1031:def _after(day: str, title: str, *after: str) -> str:
    1032-    return _entry(day, title, "idea", "After: " + ", ".join(f'"{t}"' for t in after))
    1033-
    1034-
    1035-@pytest.mark.portable
    1036-def test_a_seeds_standing_names_each_after_seed_and_its_change(tmp_path: Path) -> None:

### Call 29

Command:
    uv run --group dev pytest -q tests/test_next_up.py -k "startable or waiting_bug_carries" 2>&1 | tail -8
Exit: 0
Output:
                                    ^^^^^^^^^^^^^
    E       KeyError: 'severity'

    tests/test_next_up.py:1200: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_next_up.py::test_startable_leaves_out_taken_and_waiting_seeds
    FAILED tests/test_next_up.py::test_a_waiting_bug_carries_its_severity - KeyEr...
    2 failed, 46 deselected in 0.81s

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    old = '''    taken_ids |= {
            n["id"] for n in nits if any(c in live and ref_matches(ref, n) for ref, c in named)
        }
    '''
    new = old + '''    # What can start now (455 R1): the ready ideas and bugs and the open nits, of any cost, less
        # every taken id; a waiting seed never counts. The board's Seeds button reads it.
        startable = sum(1 for e in [*every, *nits] if e["id"] not in taken_ids)
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old2 = '''            "all": grouped, "seeds": _standings(ideas, states, holder, taker)}  # fmt: skip'''
    new2 = '''            "all": grouped, "seeds": _standings(ideas, states, holder, taker),
                "startable": startable}  # fmt: skip'''
    assert s.count(old2) == 1
    s = s.replace(old2, new2)
    old3 = '''                 "issues": entry_issues(e), "after": list(e["after"])}
                    for e in waiting if entry_theme(e) == name]  # fmt: skip'''
    new3 = '''                 "issues": entry_issues(e), "after": list(e["after"]),
                     "severity": e["fields"].get("Severity") if is_bug(e) else None}
                    for e in waiting if entry_theme(e) == name]  # fmt: skip'''
    assert s.count(old3) == 1
    s = s.replace(old3, new3)
    old4 = '''        print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"],
                                          "seeds": found["seeds"]},'''
    new4 = '''        print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"],
                                          "seeds": found["seeds"], "startable": found["startable"]},'''
    assert s.count(old4) == 1
    s = s.replace(old4, new4)
    p.write_text(s)
    EOF
    grep -n "def nit_entries" -A12 scripts/sdlc.py | grep -n '"id"' 
Exit: 0
Output:
    (Bash completed with no output)

### Call 31

Command:
    grep -n "def nit_entries" -A40 scripts/sdlc.py | grep -n "id" | head
Exit: 0
Output:
    3:2296-    nit is deleted by the ship that retires it; history keeps it. Its raised date is its id's, and
    20:2313-            "id": e["id"],
    38:2331-    fields, name, problems = e["fields"], e["id"], []

### Call 32

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_next_up.py")
    s = p.read_text()
    old = '''    assert set(data) == {"items", "warnings", "seeds"}
    '''
    new = '''    assert set(data) == {"items", "warnings", "seeds", "startable"}
        # 455 R2: what can start now, beside them: Sync drafts alone (Reopen is built, Share waits).
        assert data["startable"] == 1, data["startable"]
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)

    p = Path("tests/test_board.py")
    s = p.read_text()
    old = '''    """287 R1, R3: the board's register is `next_up()`'s, as `status` calls it: its count the
        themes' counts summed, its groups `all` in order, its next the first item; a waiting seed
        shows only under its theme's `waiting`, with what it waits on."""
        monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))
        _register(repo)
        reg = board.state(repo)["register"]
        found = _status_next(repo)
        assert reg["count"] == sum(sum(t["counts"].values()) for t in found["themes"]) == 5
    '''
    new = '''    """287 R1, R3, 455 R2: the board's register is `next_up()`'s, as `status` calls it: its count
        `startable`, fewer than the themes' counts summed, its groups `all` in order, its next the
        first item; a waiting seed shows only under its theme's `waiting`, with what it waits on."""
        monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))
        _register(repo)
        reg = board.state(repo)["register"]
        found = _status_next(repo)
        total = sum(sum(t["counts"].values()) for t in found["themes"])
        assert reg["count"] == found["startable"] == 4 and total == 5, (reg["count"], total)
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''    assert len(rows) + len(held) == reg["count"]
    '''
    new = '''    assert len(rows) + len(held) == total, "the drawer still lists every open entry"
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_next_up.py -k "startable or waiting_bug_carries or status_json_carries_each" tests/test_board.py::test_the_register_is_status_s_ranking 2>&1 | tail -8
Exit: 0
Output:
    >       assert data["startable"] == 1, data["startable"]
    E       AssertionError: 2
    E       assert 2 == 1

    <path-to-clone>/.claude/worktrees/455-board-reads-at-a-glance/tests/test_next_up.py:1143: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_next_up.py::test_status_json_carries_each_seeds_standing - ...
    1 failed, 2 passed, 46 deselected in 41.25s

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_next_up.py")
    s = p.read_text()
    old = '''    # 455 R2: what can start now, beside them: Sync drafts alone (Reopen is built, Share waits).
        assert data["startable"] == 1, data["startable"]
    '''
    new = '''    # 455 R2: what can start now, beside them: Share and Sync drafts, Reopen being built (Share's
        # `After:` seed is being built, so it is ready, as `next_up()` reads it).
        assert data["startable"] == 2, data["startable"]
    '''
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py::test_the_register_is_status_s_ranking 2>&1 | tail -5
Exit: 0
Output:
    tests/test_board.py:4342: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_register_is_status_s_ranking - Assertion...
    1 failed in 0.78s

### Call 34

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.py")
    s = p.read_text()
    old = '''    """The register as `status` ranks it (287): one `next_up()` call on the open changes `status`
        passes it, reshaped and never re-ranked. `count` is its themes' counts summed (every ready or
        waiting idea and bug no open change builds, and every open nit), `groups` its `all`, in order,
        each nit row given the `ready` group, and `next` its first item, or None. A register that
        won't read is a `problem`, never a 500."""'''
    new = '''    """The register as `status` ranks it (287): one `next_up()` call on the open changes `status`
        passes it, reshaped and never re-ranked. `count` is its `startable` (455 R2: the ready ideas
        and bugs and the open nits no open change or seed draft takes, never a waiting seed),
        `groups` its `all`, in order, each nit row given the `ready` group, so the drawer still lists
        every open entry, and `next` its first item, or None. A register that won't read is a
        `problem`, never a 500."""'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''        "count": sum(sum(t["counts"].values()) for t in found["themes"]),'''
    new = '''        "count": found["startable"],'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py::test_the_register_is_status_s_ranking tests/test_next_up.py::test_status_json_carries_each_seeds_standing tests/test_next_up.py::test_startable_leaves_out_taken_and_waiting_seeds tests/test_next_up.py::test_a_waiting_bug_carries_its_severity 2>&1 | tail -3
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed in 0.76s

### Call 35

Command:
    grep -n "sdlc.closing.opened_at" tests/test_archive.py && sed -i '' 's/sdlc\.closing\.opened_at(/sdlc.opened_at(/g' tests/test_archive.py 2>/dev/null; git diff --stat tests/test_archive.py; ls tests/test_archive.py*
Exit: 0
Output:
    2536:    assert sdlc.closing.opened_at(text) == datetime.strptime(stamp, "%Y-%m-%dT%H:%MZ").replace(
    2894:    assert sdlc.closing.opened_at(intent) > CLOSED_AT, "a time that parses, not a malformed one"
     tests/test_archive.py | 4 ++--
     1 file changed, 2 insertions(+), 2 deletions(-)
    tests/test_archive.py

### Call 36

Command:
    awk 'NR<=2536 && /^def test/ {a=$0} NR==2536 {print a} NR<=2894 && /^def test/ {b=$0} NR==2894 {print b}' tests/test_archive.py
Exit: 0
Output:
    def test_new_writes_opened_under_github_numbering(tmp_path, gh) -> None:
    def test_a_change_opened_after_its_close_says_bad_opened(tmp_path, gh, capsys, monkeypatch):

### Call 37

Command:
    uv run --group dev pytest -q tests/test_archive.py::test_new_writes_opened_under_github_numbering tests/test_archive.py::test_a_change_opened_after_its_close_says_bad_opened 2>&1 | tail -4
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_archive.py::test_new_writes_opened_under_github_numbering
    FAILED tests/test_archive.py::test_a_change_opened_after_its_close_says_bad_opened
    2 failed in 1.73s

### Call 38

Command:
    grep -n "^from datetime\|^import datetime" scripts/sdlc.py scripts/closing.py; grep -n "datetime\b\|\bUTC\b" scripts/closing.py | head -5; uv run --group dev pytest -q tests/test_archive.py::test_new_writes_opened_under_github_numbering tests/test_archive.py::test_a_change_opened_after_its_close_says_bad_opened 2>&1 | tail -2
Exit: 0
Output:
    scripts/sdlc.py:70:from datetime import UTC, date, datetime
    scripts/closing.py:51:from datetime import UTC, date, datetime, timedelta
    scripts/closing.py:52:from datetime import time as dtime
    51:from datetime import UTC, date, datetime, timedelta
    52:from datetime import time as dtime
    285:def _close_times(main: Path, trunk: str) -> dict[str, datetime]:
    297:            found[name] = datetime.fromisoformat(when)
    358:) -> tuple[datetime | None, datetime | None, datetime | None, list, str]:
    ..                                                                       [100%]
    2 passed in 2.01s

### Call 39

Command:
    cat >> tests/test_board.py <<'EOF'


    # ---------------------------------------------------------------- 455: the board reads at a glance


    def _intent_with(folder: Path, line: str) -> None:
        """`folder`'s intent with `line` added after its `created:` line."""
        path = folder / "intent.md"
        text = path.read_text(encoding="utf-8").replace("created: 2026-11-17\n",
                                                         f"created: 2026-11-17\n{line}")  # fmt: skip
        _write(path, text)


    @pytest.mark.portable
    def test_a_card_says_when_it_was_opened(repo) -> None:
        """455 R9: a card's `opened` is its intent's `opened:` stamp when it parses by
        `OPENED_FORMAT`, else its `created:` date, else None, read by `sdlc.opened_at()`; its
        `opened_ago` counts from it, a date from its midnight UTC."""
        _intent_with(repo / ".sdlc" / "work" / "001-reopen-drafts", "opened: 2026-11-18T09:30Z\n")
        _intent_with(repo / ".sdlc" / "work" / "002-draft-history", "opened: yesterday\n")
        four = repo / ".sdlc" / "work" / "004-draft-purge" / "intent.md"
        _write(four, four.read_text(encoding="utf-8").replace("created: 2026-11-17\n", ""))
        cards = _cards(repo)
        assert cards["001-reopen-drafts"]["opened"] == "2026-11-18T09:30Z"
        assert cards["002-draft-history"]["opened"] == "2026-11-17", "a bad stamp falls back"
        assert cards["004-draft-purge"]["opened"] is None
        now = datetime.now(UTC).timestamp()
        stamp = datetime(2026, 11, 18, 9, 30, tzinfo=UTC).timestamp()
        assert abs(cards["001-reopen-drafts"]["opened_ago"] - (now - stamp)) < 120
        midnight = datetime(2026, 11, 17, tzinfo=UTC).timestamp()
        assert abs(cards["002-draft-history"]["opened_ago"] - (now - midnight)) < 120
        assert cards["004-draft-purge"]["opened_ago"] is None
    EOF
    uv run --group dev pytest -q tests/test_board.py::test_a_card_says_when_it_was_opened 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_a_card_says_when_it_was_opened - KeyError: '...
    1 failed in 0.87s

### Call 40

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_card_says_when_it_was_opened 2>&1 | tail -3
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.38s

### Call 41

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    s = p.read_text()
    anchor = '''@pytest.mark.portable
    def test_held_step_names_an_approved_run() -> None:'''
    new = '''@pytest.mark.portable
    @pytest.mark.parametrize("text", HELD_TEXTS)
    def test_held_since_reads_as_the_hold_does(tmp_path, text) -> None:
        """455 R8: core's `held_since()` reads `runs/held.md`'s `SINCE:` as `holding.held_record()`
        does, and gives None wherever that gives no record."""
        records = _load("factory_records_held_since", RECORDS_PY)
        factory = _load("factory_held_since", FACTORY_PY)
        assert records.held_since(tmp_path) is None
        (tmp_path / "runs").mkdir()
        (tmp_path / "runs" / "held.md").write_text(text, encoding="utf-8", newline="\\n")
        theirs = factory.holding.held_record(tmp_path)
        assert records.held_since(tmp_path) == (theirs["since"] if theirs else None), text


    ''' + anchor
    assert s.count(anchor) == 1
    s = s.replace(anchor, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py -k held_since_reads 2>&1 | tail -2
Exit: 0
Output:
    FAILED tests/test_modules.py::test_held_since_reads_as_the_hold_does[HELD: 288\nAPPROVES: maybe\n]
    11 failed, 156 deselected in 0.62s

### Call 42

Command:
    uv run --group dev pytest -q tests/test_modules.py -k held_since_reads 2>&1 | tail -2
Exit: 0
Output:
    ...........                                                              [100%]
    11 passed, 156 deselected in 0.22s

### Call 43

Command:
    grep -n "ledger_line\|RECORDS_LEDGER\|def _vouch" tests/test_board.py | head; sed -n 4955,4985p tests/test_board.py
Exit: 0
Output:
        ledger = repo / ".git" / records.RECORDS_LEDGER
        vouched = []

        def gate(rel: str, verdicts: list[str], vouch: bool = True) -> None:
            text = "".join(f"## Attempt {i}\n\nVerdict: {v}\nExit: 0\n\n"
                           for i, v in enumerate(verdicts, 1))  # fmt: skip
            _write(folder / rel, text)
            if vouch:
                vouched.append(records.ledger_line(folder.name, rel, text))

        gate("build/round-1.gate.md", ["FAIL", "PASS"])
        gate("build/land-1.gate.md", ["FAIL"])
        gate("build/land-accept.md", ["PASS"], vouch=False)
        unrun = "reviews/round-2/test.md: its commands were refused\n"
        _write(folder / records.UNRUN, unrun)
        vouched.append(records.ledger_line(folder.name, records.UNRUN.as_posix(), unrun))
        ledger.write_text("".join(vouched), encoding="utf-8", newline="\n")

        card = _cards(repo)["003-draft-export"]
        assert card["file_notes"] == {

### Call 44

Command:
    sed -n 281,288p scripts/factory_records.py; grep -n "land-.*\.md\b" plugins/factory/scripts/factory.py | grep -i "def land_gate_path\|build.*land-" | head -5
Exit: 0
Output:
    def no_verdict(n: int, role: str, kind: str = "round") -> str:
        return (
            f"reviews/{kind}-{n}/{role}.md holds no VERDICT: PASS or VERDICT: CHANGES the script "
            "reads (first, or the only answer it gives)"
        )


    def read_stop(folder: Path) -> dict | None:
    4978:    return folder / "build" / f"land-{n}.gate.md"
    4984:    return folder / "build" / f"land-{n}.build.md"
    4990:    return folder / "build" / f"land-{n}.checks.md"
    5040:    "build/land-*.gate.md",
    5041:    "build/land-*.build.md",

### Call 45

Command:
    cat >> tests/test_board.py <<'EOF'


    def _gate_file(folder: Path, rel: str, verdicts: list[str], vouched: list[str] | None) -> None:
        """A gate record at `rel` in `folder`, one attempt a verdict, its ledger line added to
        `vouched` unless that is None."""
        text = "".join(f"## Attempt {i}\n\nVerdict: {v}\nExit: 0\n\n" for i, v in enumerate(verdicts, 1))
        _write(folder / rel, text)
        if vouched is not None:
            vouched.append(sdlc.factory_records.ledger_line(folder.name, rel, text))


    @pytest.mark.portable
    def test_card_reading_reads_each_rounds_gate_and_the_landing_rounds(repo) -> None:
        """455 R19: each round carries `gate`, its record's last verdict while the records ledger
        vouches for it, else None, never green; `land_rounds` reads `reviews/land-<n>/` and
        `build/land-<n>.gate.md` in the rounds' shape."""
        records = sdlc.factory_records
        folder = repo / ".sdlc" / "work" / "003-draft-export"
        vouched: list[str] = []
        _gate_file(folder, "build/round-1.gate.md", ["FAIL", "PASS"], vouched)
        _gate_file(folder, "build/round-2.gate.md", ["PASS"], None)
        _write(folder / "reviews" / "land-1" / "code.md", "VERDICT: CHANGES\n- CHANGE: a: b\n")
        _write(folder / "reviews" / "land-1" / "verified.md", "- KEPT: code: a: b\n")
        _gate_file(folder, "build/land-1.gate.md", ["FAIL"], vouched)
        _gate_file(folder, "build/land-2.gate.md", ["PASS"], vouched)
        (repo / ".git" / records.RECORDS_LEDGER).write_text("".join(vouched), encoding="utf-8")
        card = _cards(repo)["003-draft-export"]
        assert [(r["round"], r["gate"]) for r in card["rounds"]] == [(1, "PASS"), (2, None)]
        assert card["land_rounds"] == [
            {"round": 1, "built": False, "reviews": {"code": {"verdict": "CHANGES", "changes": 1}},
             "verified": {"kept": 1, "dropped": 0}, "gate": "FAIL"},
            {"round": 2, "built": False, "reviews": {}, "verified": None, "gate": "PASS"},
        ], card["land_rounds"]
        assert card["column"] == "ready", "the reading adds no problem"
        hand = _cards(repo)["001-reopen-drafts"]
        assert "land_rounds" not in hand, "a card built by hand reads no run"
    EOF
    uv run --group dev pytest -q tests/test_board.py::test_card_reading_reads_each_rounds_gate_and_the_landing_rounds 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_card_reading_reads_each_rounds_gate_and_the_landing_rounds
    1 failed in 0.84s

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/factory_records.py")
    s = p.read_text()
    old = '''    unrun = _unrun(folder, ledger, problems)
        rounds = []
        base = folder / "reviews"
        dirs = [p for p in base.glob("round-*") if p.is_dir() and p.name[6:].isdigit()]
        for path in sorted(dirs, key=lambda p: int(p.name[6:])):
            n = int(path.name[6:])
            reviews = {}
            for file in sorted(path.glob("*.md")):
                if file.name == VERIFIED:
                    continue
                if f"reviews/{path.name}/{file.name}" in unrun:
                    reviews[file.stem] = {"verdict": "UNRUN", "changes": 0}
                    continue
                lines = file.read_text(encoding="utf-8", errors="replace").splitlines()
                answer = opening(lines, VERDICT_RE)
                if not answer:
                    problems.append(no_verdict(n, file.stem))
                    continue
                at, m = answer
                changes = sum(1 for line in lines[at + 1 :] if CHANGE_RE.match(line))
                reviews[file.stem] = {"verdict": m.group(1), "changes": changes}
            verified = None
            if (path / VERIFIED).is_file():
                lines = (path / VERIFIED).read_text(encoding="utf-8", errors="replace").splitlines()
                verified = {
                    "kept": sum(1 for line in lines if KEPT_RE.match(line)),
                    "dropped": sum(1 for line in lines if DROPPED_RE.match(line)),
                }
            built = (folder / "build" / f"round-{n}.md").is_file()
            rounds.append({"round": n, "built": built, "reviews": reviews, "verified": verified})
    '''
    new = '''    unrun = _unrun(folder, ledger, problems)
        base = folder / "reviews"
        dirs = [p for p in base.glob("round-*") if p.is_dir() and p.name[6:].isdigit()]
        rounds = [
            _round(folder, "round", int(p.name[6:]), unrun, problems, ledger)
            for p in sorted(dirs, key=lambda p: int(p.name[6:]))
        ]
        # The landing's rounds (455 R19), from its review folders and its gate records alike; a
        # landing reply that won't read is its own track's to say, never a problem here.
        landed = {int(p.name[5:]) for p in base.glob("land-*") if p.is_dir() and p.name[5:].isdigit()}
        landed |= {
            int(m.group(1))
            for p in (folder / "build").glob("land-*.gate.md")
            if (m := re.match(r"^land-(\\d+)\\.gate\\.md$", p.name))
        }
        land_rounds = [_round(folder, "land", n, unrun, [], ledger) for n in sorted(landed)]
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''        "accept": accept_verdict(folder), "specifying": read["specifying"],
            "findings": read["findings"],
        }  # fmt: skip
    '''
    new = '''        "accept": accept_verdict(folder), "specifying": read["specifying"],
            "findings": read["findings"], "land_rounds": land_rounds,
        }  # fmt: skip


    def _round(
        folder: Path, kind: str, n: int, unrun: dict[str, str], problems: list[str],
        ledger: Path | None,
    ) -> dict:  # fmt: skip
        """One review round of `kind` (`round`, or a landing's `land`), as a card shows it: each
        reply's verdict and its changes (`UNRUN` for one the `UNRUN` note lists, one with no verdict
        a line added to `problems`), the arbiter's kept and dropped counts, whether its builder
        reported (`build/<kind>-<n>.md`), and its gate (`round_gate()`)."""
        path = folder / "reviews" / f"{kind}-{n}"
        reviews = {}
        for file in sorted(path.glob("*.md")):
            if file.name == VERIFIED:
                continue
            if f"reviews/{path.name}/{file.name}" in unrun:
                reviews[file.stem] = {"verdict": "UNRUN", "changes": 0}
                continue
            lines = file.read_text(encoding="utf-8", errors="replace").splitlines()
            answer = opening(lines, VERDICT_RE)
            if not answer:
                problems.append(no_verdict(n, file.stem, kind))
                continue
            at, m = answer
            changes = sum(1 for line in lines[at + 1 :] if CHANGE_RE.match(line))
            reviews[file.stem] = {"verdict": m.group(1), "changes": changes}
        verified = None
        if (path / VERIFIED).is_file():
            lines = (path / VERIFIED).read_text(encoding="utf-8", errors="replace").splitlines()
            verified = {
                "kept": sum(1 for line in lines if KEPT_RE.match(line)),
                "dropped": sum(1 for line in lines if DROPPED_RE.match(line)),
            }
        built = (folder / "build" / f"{kind}-{n}.md").is_file()
        gate = round_gate(folder, f"build/{kind}-{n}.gate.md", ledger)
        return {"round": n, "built": built, "reviews": reviews, "verified": verified, "gate": gate}


    def round_gate(folder: Path, rel: str, ledger: Path | None) -> str | None:
        """The last verdict of the gate record at `rel` in `folder` (455 R19), as `file_notes()` reads
        it, only while the records ledger at `ledger` vouches for it: None with no record, no ledger,
        an unvouched record or no verdict, so an unvouched gate never reads green."""
        try:
            text = (folder / rel).read_text(encoding="utf-8", errors="replace")
        except OSError:
            return None
        if ledger is None or not vouched_in(ledger, folder.name, rel, text):
            return None
        verdicts = [a["verdict"] for a in read_gate_attempts(text)]
        return verdicts[-1] if verdicts else None
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py::test_card_reading_reads_each_rounds_gate_and_the_landing_rounds 2>&1 | tail -3
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.52s

### Call 47

Command:
    cat >> tests/test_board.py <<'EOF'


    SPEC_THREE = """\
    # 003 — spec

    ## Requirements

    1. R1. A draft exports.
    2. R2. A draft exports as CSV.
    3. R3. A draft exports as JSON.

    ## Design

    Written.
    """


    @pytest.mark.portable
    def test_a_cards_size_reads_its_records(repo) -> None:
        """455 R15, R16: a card's `size` is its tier, a Tier 2's requirements in a filled spec or a
        Tier 1's top-level Outcome bullets, the run's review depth, and the builder's model and
        effort, the newest builder row of `runs/session-start.jsonl`, else of `runs/costs.jsonl`; a
        part not known yet is None, and a card built by hand reads no run."""
        work = repo / ".sdlc" / "work"
        _write(work / "003-draft-export" / "spec.md", SPEC_THREE)
        _write(work / "003-draft-export" / "runs" / "session-start.jsonl",
               '{"session": "s-0", "role": "spec-writer", "model": "haiku", "effort": null}\n')
        _write(work / "003-draft-export" / "runs" / "costs.jsonl",
               '{"session": "s-1", "role": "builder", "model": "sonnet", "effort": "low"}\n'
               'not json\n'
               '{"session": "s-3", "role": "builder", "model": "opus", "effort": "high"}\n'
               '{"session": "s-4", "role": "code", "model": "haiku", "effort": null}\n')
        one = work / "001-reopen-drafts" / "intent.md"
        _write(one, one.read_text(encoding="utf-8") + "\n## Outcome\n\n- one\n  - nested\n- two\n")
        four = work / "004-draft-purge"
        _write(four / "runs" / "step.md", "STEP: review\nROUND: 1\nDEPTH: light\n")
        _write(four / "runs" / "session-start.jsonl",
               '{"session": "s-2", "role": "builder", "model": "sonnet", "effort": "medium"}\n')
        bare = _change(repo, "006-draft-trim", 1, "build", "Draft trim")
        _write(bare / "runs" / "builder.sessions", "s-5\n")
        cards = _cards(repo)
        size = {name: cards[name]["size"] for name in
                ("001-reopen-drafts", "002-draft-history", "003-draft-export", "004-draft-purge",
                 "006-draft-trim")}  # fmt: skip
        assert size == {
            "001-reopen-drafts": {"tier": 1, "requirements": 2, "depth": None, "model": None,
                                  "effort": None},
            "002-draft-history": {"tier": 2, "requirements": None, "depth": None, "model": None,
                                  "effort": None},
            "003-draft-export": {"tier": 2, "requirements": 3, "depth": None, "model": "opus",
                                 "effort": "high"},
            "004-draft-purge": {"tier": 1, "requirements": None, "depth": "light", "model": "sonnet",
                                "effort": "medium"},
            "006-draft-trim": {"tier": 1, "requirements": None, "depth": None, "model": None,
                               "effort": None},
        }, size  # fmt: skip
        assert sdlc.factory_records.SESSION_STARTS.as_posix() == "runs/session-start.jsonl"


    @pytest.mark.portable
    def test_quiet_follows_status_s_hours(repo, monkeypatch) -> None:
        """455 R17: `quiet_ago` is `touched_ago` once past `sdlc.QUIET_HOURS`, as `status` calls a
        change quiet, None before it, and True for a change nothing ever touched."""
        now = time.time()
        monkeypatch.setattr(sdlc, "QUIET_HOURS", 2)
        touched = {"001": now - 2 * 3600 - 600, "002": now - 3600, "003": None}
        monkeypatch.setattr(sdlc, "last_touched", lambda root, rec, trunk: touched.get(rec["id"]))
        cards = _cards(repo)
        assert abs(cards["001-reopen-drafts"]["quiet_ago"] - (2 * 3600 + 600)) < 60
        assert cards["002-draft-history"]["quiet_ago"] is None
        assert cards["003-draft-export"]["quiet_ago"] is True


    @pytest.mark.portable
    def test_a_waiting_card_says_how_long_it_has_waited(repo) -> None:
        """455 R7: a waiting card's `waited` counts from its hold's `SINCE:`, else its intent's
        `opened:` stamp, else its `created:` date, `waited_from` naming which; with none, no time."""
        held = _change(repo, "006-draft-trim", 1, "plan", "Draft trim")
        _write(held / "runs" / "held.md", "HELD: 001\nSINCE: 2026-11-18T08:00:00Z\n")
        opened = _change(repo, "007-draft-tags", 1, "plan", "Draft tags", "[1]")
        _intent_with(opened, "opened: 2026-11-19T10:00Z\n")
        bare = _change(repo, "008-draft-sort", 1, "plan", "Draft sort", "[1]")
        path = bare / "intent.md"
        _write(path, path.read_text(encoding="utf-8").replace("created: 2026-11-17\n", ""))
        now = datetime.now(UTC).timestamp()
        cards = _cards(repo)
        want = {
            "006-draft-trim": ("held", datetime(2026, 11, 18, 8, tzinfo=UTC)),
            "007-draft-tags": ("opened", datetime(2026, 11, 19, 10, tzinfo=UTC)),
            "002-draft-history": ("created", datetime(2026, 11, 17, tzinfo=UTC)),
        }
        for name, (source, since) in want.items():
            card = cards[name]
            assert card["waited_from"] == source, card
            assert abs(card["waited"] - (now - since.timestamp())) < 120, card
        assert cards["006-draft-trim"]["held_since"] == "2026-11-18T08:00:00Z"
        assert cards["008-draft-sort"]["waits_on"] == ["001"]
        assert (cards["008-draft-sort"]["waited"], cards["008-draft-sort"]["waited_from"]) == (
            None, None
        )  # fmt: skip
        assert "waited" not in cards["001-reopen-drafts"], "a card that waits on nothing"
    EOF
    grep -n "^import time\|^import" tests/test_board.py | head -20
Exit: 0
Output:
    9:import argparse
    10:import importlib.util
    11:import json
    12:import os
    13:import re
    14:import shutil
    15:import subprocess
    16:import sys
    17:import threading
    18:import time
    19:import urllib.error
    20:import urllib.parse
    21:import urllib.request
    26:import pytest

### Call 48

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    old = '''    assert (wait["place"], wait["kind"], wait["cause"]) == (1, "gate", "memory"), wait
    '''
    new = '''    assert (wait["place"], wait["kind"], wait["cause"]) == (1, "gate", "memory"), wait
        # 455 R21: the slots it waits to take, for its one line.
        assert wait["weight"] == 3, wait
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py::test_a_cards_size_reads_its_records tests/test_board.py::test_quiet_follows_status_s_hours tests/test_board.py::test_a_waiting_card_says_how_long_it_has_waited tests/test_board.py::test_a_card_says_its_step_waits_for_the_machine 2>&1 | tail -6
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_a_cards_size_reads_its_records - KeyError: '...
    FAILED tests/test_board.py::test_quiet_follows_status_s_hours - KeyError: 'qu...
    FAILED tests/test_board.py::test_a_waiting_card_says_how_long_it_has_waited
    FAILED tests/test_board.py::test_a_card_says_its_step_waits_for_the_machine
    4 failed in 1.81s

### Call 49

Command:
    grep -n "def _text_or_empty" -A7 scripts/factory_records.py
Exit: 0
Output:
    651:def _text_or_empty(path: Path) -> str:
    652-    """`path`'s text, read as UTF-8 with a byte that won't decode replaced, or "" with no file. An
    653-    `OSError` is the caller's, each reader handling it its own way. A reader that must refuse an
    654-    undecodable file (`open_ledger()`) or agree with a strict copy in `factory.py` keeps its own
    655-    read, saying why."""
    656-    return path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""
    657-
    658-

### Call 50

Command:
    grep -n "_mark_waits\|_mark_machine_waits" scripts/*.py tests/*.py | head; grep -n "^def _section" -A12 scripts/sdlc.py | head -14
Exit: 0
Output:
    scripts/board.py:169:    _mark_waits(changes)
    scripts/board.py:171:    _mark_machine_waits(changes, queue)
    scripts/board.py:191:def _mark_machine_waits(changes: list[dict], queue: list[dict]) -> None:
    scripts/board.py:204:def _mark_waits(changes: list[dict]) -> None:
    8038:def _section(text: str, heading: str) -> str:
    8039-    """The prose under `## heading` in an artifact, up to the next `## `; empty when absent."""
    8040-    out: list[str] = []
    8041-    inside = fenced = False
    8042-    for line in text.splitlines():
    8043-        if FENCE_RE.match(line):
    8044-            fenced = not fenced
    8045-        if not fenced and line.startswith("## "):
    8046-            if inside:
    8047-                break
    8048-            inside = line[3:].strip().lower() == heading.lower()
    8049-            continue
    8050-        if inside:

### Call 51

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.py")
    s = p.read_text()

    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)

    rep('''    _mark_waits(changes)
    ''', '''    _mark_waits(changes, now)
    ''')
    rep('''    """Set `machine_wait` on each card whose folder name is a live ticket's `change` (359 R8):
        its first ticket's place in `queue`'s order, counted from 1, its `kind`, `waited` seconds and
        `cause`. A card with no ticket gets none."""
        for place, ticket in enumerate(queue, 1):
            for card in changes:
                if card["change"] == ticket["change"] and "machine_wait" not in card:
                    card["machine_wait"] = {
                        "place": place, "kind": ticket["kind"], "waited": ticket["waited"],
                        "cause": ticket["cause"],
                    }  # fmt: skip
    ''', '''    """Set `machine_wait` on each card whose folder name is a live ticket's `change` (359 R8):
        its first ticket's place in `queue`'s order, counted from 1, its `kind`, the slots it waits to
        take (`weight`, 455 R21), `waited` seconds and `cause`. A card with no ticket gets none."""
        for place, ticket in enumerate(queue, 1):
            for card in changes:
                if card["change"] == ticket["change"] and "machine_wait" not in card:
                    card["machine_wait"] = {
                        "place": place, "kind": ticket["kind"], "weight": ticket["weight"],
                        "waited": ticket["waited"], "cause": ticket["cause"],
                    }  # fmt: skip
    ''')
    rep('''def _mark_waits(changes: list[dict]) -> None:
        """Set `waits_on` on each card (291): what its `depends_on` names among the cards still open
        (`sdlc.waiting_on()`, the rule `status` reads), and a held card's next step from it."""
        alive = [c["change"] for c in changes if c["stage"] != "dropped"]
        for card in changes:
            card["waits_on"] = sdlc.waiting_on(card, alive)
            if card.get("held"):
                card["next"] = next_action(card)
    ''', '''def _mark_waits(changes: list[dict], now: float) -> None:
        """Set `waits_on` on each card (291): what its `depends_on` names among the cards still open
        (`sdlc.waiting_on()`, the rule `status` reads), and a held card's next step from it. A card
        that waits, by a hold or on its `depends_on`, gets `waited`, the seconds to `now`, and
        `waited_from` (455 R7): a hold from its `SINCE:` (`held`), else from the card's `opened`, its
        intent's stamp (`opened`) or its `created:` date's midnight UTC (`created`); with none, both
        None."""
        alive = [c["change"] for c in changes if c["stage"] != "dropped"]
        for card in changes:
            card["waits_on"] = sdlc.waiting_on(card, alive)
            if card.get("held"):
                card["next"] = next_action(card)
            if card["waits_on"] or card.get("held"):
                since, source = _waited_since(card)
                card["waited"] = None if since is None else max(0, round(now - since))
                card["waited_from"] = source if since is not None else None


    def _waited_since(card: dict) -> tuple[float | None, str | None]:
        """When a waiting card began to wait, and from what: `_mark_waits()`'s rule."""
        if card.get("held") and card.get("held_since"):
            return _since(card["held_since"]), "held"
        opened = card.get("opened")
        if not opened:
            return None, None
        try:
            return datetime.strptime(opened, sdlc.OPENED_FORMAT).replace(tzinfo=UTC).timestamp(), (
                "opened"
            )
        except ValueError:
            day = date.fromisoformat(opened)
            return datetime(day.year, day.month, day.day, tzinfo=UTC).timestamp(), "created"
    ''')
    rep('''    entry["opened"], opened = read("intent.md", lambda: _opened(folder, rec), (None, None))
        entry["opened_ago"] = None if opened is None else round(now - opened)
    ''', '''    entry["opened"], opened = read("intent.md", lambda: _opened(folder, rec), (None, None))
        entry["opened_ago"] = None if opened is None else round(now - opened)
        # Quiet as `status` calls it (455 R17): touched longer ago than `QUIET_HOURS`, or never.
        entry["quiet_ago"] = (
            True if touched is None
            else entry["touched_ago"] if entry["touched_ago"] > sdlc.QUIET_HOURS * 3600 else None
        )  # fmt: skip
        # Its size at a glance (455 R15): tier, requirements, review depth and builder model.
        entry["size"] = read("its size", lambda: _size(folder, rec, entry["mode"] == "factory"),
                             {"tier": rec["tier"], "requirements": None, "depth": None,
                              "model": None, "effort": None})  # fmt: skip
    ''')
    rep('''    # A run upgraded to Tier 2 (401): at `plan`, its factory run drafts the spec, never a hand.''',
    '''    # When the hold was made (455 R7), for how long it has waited.
        entry["held_since"] = sdlc.factory_records.held_since(folder) if entry["held"] else None
        # A run upgraded to Tier 2 (401): at `plan`, its factory run drafts the spec, never a hand.''')
    rep('''def _plan_named(text: str) -> list[str]:''', '''def _size(folder: Path, rec: dict, factory: bool) -> dict:
        """A card's size (455 R15): its `tier`; `requirements`, a Tier 2's numbered requirements in a
        filled `spec.md` (`metrics.requirements()`) or a Tier 1's top-level `## Outcome` list items;
        and for a factory run the review `depth` its step record names and the builder's `model` and
        `effort` (`factory_records.builder_model()`). A part not known yet is None."""
        count = 0
        if rec["tier"] == 2:
            spec = folder / "spec.md"
            if spec.is_file() and not sdlc.is_unfilled(spec):
                count = len(sdlc.metrics.requirements(spec.read_text(encoding="utf-8",
                                                                      errors="replace")))  # fmt: skip
        elif rec["tier"] == 1:
            text = (folder / "intent.md").read_text(encoding="utf-8", errors="replace")
            outcome = sdlc._section(sdlc._body_of(text), "Outcome")
            count = sum(1 for line in outcome.splitlines() if re.match(r"^[-*+]\\s+", line))
        depth = None
        model = sdlc.factory_records.builder_model(folder) if factory else None
        step = folder / sdlc.factory_records.STEP
        if factory and step.is_file():
            found = sdlc.factory_records.read_step(step.read_text(encoding="utf-8", errors="replace"))
            depth = found["depth"] if found else None
        return {"tier": rec["tier"], "requirements": count or None, "depth": depth,
                "model": (model or {}).get("model"), "effort": (model or {}).get("effort")}  # fmt: skip


    def _plan_named(text: str) -> list[str]:''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py::test_a_cards_size_reads_its_records tests/test_board.py::test_quiet_follows_status_s_hours tests/test_board.py::test_a_waiting_card_says_how_long_it_has_waited tests/test_board.py::test_a_card_says_its_step_waits_for_the_machine 2>&1 | tail -15
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed in 1.27s

### Call 52

Command:
    sed -n 820,860p tests/test_board.py && sed -n 1177,1265p tests/test_board.py
Exit: 0
Output:
        progress = _cards(repo)["016-draft-tags"]["progress"]
        assert progress["elapsed"] > 0
        assert (progress["typical"], progress["fraction"], progress["samples"]) == (None, None, None)
        _closed(repo, "032-draft-c", 2, rows)
        progress = _cards(repo)["016-draft-tags"]["progress"]
        assert (progress["typical"], progress["fraction"], progress["samples"]) == (60, 0.95, 3)
        fresh = board._progress(
            {"stage": "build", "tier": 2, "built": [1], "decision": None, "stopped": None},
            repo / ".sdlc" / "work" / "016-draft-tags",
            [],
            {"build/2": {"seconds": 600, "samples": 3}},
            board._since("2000-01-01T00:00:00Z") + 60,
        )
        assert (fresh["elapsed"], fresh["fraction"]) == (60, 0.1)


    @pytest.mark.portable
    def test_history_is_read_once_per_base_branch_tip(repo, monkeypatch) -> None:
        """R10: one `rev-parse` a request; the walk again only once the tip moves."""
        rows = [_row("builder", 60)]

### Call 53

Command:
    sed -n 2545,2600p tests/test_board.py; sed -n 3270,3300p tests/test_board.py
Exit: 0
Output:
        for step in factory.LAND_STEPS:
            if step in sdlc.factory_records.LAND_STOPS:
                continue
            out = {"step": step, "round": 1, "moves": 0, "limit": 3}
            _write(folder / factory.LAND_STEP, factory.land_step_text(out, "2000-01-01T00:00:00Z"))
            found = board._land_progress(entry, folder, [], history, 1e9)
            if step in board.LAND_OPEN:
                assert (found["fraction"], found["typical"], found["running"]) == (None, None, True)
            else:
                assert found["fraction"] == board.CAP and found["running"] is False, step
            assert found["elapsed"] > 0
            bare = board._land_progress(entry, folder, [], {}, 1e9)
            assert (bare["fraction"], bare["running"]) == (None, True), step
        assert set(board.LAND_OPEN) == {"resolve", "fix", "mend", "cases", "wait"}


    @pytest.mark.portable
    def test_a_train_of_three_shows_its_step_place_and_wait(repo) -> None:
        """145 R23, the intent's test: one change stacking and two waiting their turn, each card with
        its step, its place, and what it waits on, never the last step it finished."""

### Call 54

Command:
    sed -n 2531,2545p tests/test_board.py; grep -n "samples\[(" tests/test_board.py
Exit: 0
Output:
    ) -> Path:
        """A factory change the approver passed, landing: its record written by `factory.py`'s own
        writer, at `stage` (`test` before its commit, `shipped` after)."""
        folder = _worktree(root, name, 1, stage, commit=["src/land.py"], factory=True)
        _write(folder / "build" / "round-1.md", "Built.\n")
    1225:    assert samples[("build", 2)] == {"020-draft-a": [100], "021-draft-b": [200],
    1227:    assert samples[("review", 2)]["020-draft-a"] == [50, 12], "the slowest of each round"
    1228:    assert samples[("arbitrate", 2)] == {"020-draft-a": [20]}
    1229:    assert samples[("rework", 2)] == {"020-draft-a": [40]}, "a row with no duration is skipped"
    1230:    assert samples[("approve", 2)]["020-draft-a"] == [15], "the landing's rows are not the run's"
    1231:    assert samples[("gate", 2)] == {"020-draft-a": [5.0, 6.0], "021-draft-b": [9.0]}
    1232:    assert set(samples[("build", 1)]) == {"023-draft-d"}
    2859:    assert samples[("land-review", 1)]["060-draft-a"] == [90, 70]
    2860:    assert samples[("land-arbitrate", 1)]["060-draft-a"] == [30]
    2861:    assert samples[("land-gate", 1)]["060-draft-a"] == [40.0]
    2862:    assert samples[("approve", 1)]["060-draft-a"] == [15]
    3133:    assert samples[("land-gate", 1)]["070-draft-a"] == [40.0]
    3134:    assert samples[("gate", 1)]["070-draft-a"] == [5.0, 6.0]
    3266:    assert samples[("land-ship", 2)]["080-draft-a"] == [20]
    3267:    assert samples[("land-recheck", 2)]["081-draft-b"] == [7]

### Call 55

Command:
    python3 - <<'EOF'
    import re
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    s, n = re.subn(r'samples\[\("([a-z-]+)", (\d)\)\]', r'samples[("\1", \2, None)]', s)
    print(n)
    p.write_text(s)
    EOF
    cat >> tests/test_board.py <<'EOF'


    @pytest.mark.portable
    def test_typical_times_split_by_depth(repo) -> None:
        """455 R23: each sample is keyed by its change's review depth, its `runs/step.md`'s `DEPTH:`
        at the `Close` commit's parent, None without one; `<step>/<tier>` takes every sample and
        `<step>/<tier>/<depth>` that depth's alone, each from `MIN_CHANGES` changes or more, and a
        depthless sample never counts as light."""
        rows = [_row("builder", 60), _row("code", 30), _row("approver", 10)]
        light = [_row("builder", 60), _row("code", 10), _row("approver", 10)]
        for i, depth in enumerate(["light", "light", "light", "full", "full", None]):
            files = {"runs/step.md": f"STEP: done\nDEPTH: {depth}\n"} if depth else None
            _closed(repo, f"04{i}-draft-{i}", 1, light if depth == "light" else rows, files=files)
        samples = board.history_samples(repo, "main")
        assert set(samples[("review", 1, "light")]) == {"040-draft-0", "041-draft-1", "042-draft-2"}
        assert set(samples[("review", 1, None)]) == {"045-draft-5"}
        table = board.typical_times(repo, "main")
        assert table["review/1/light"] == {"seconds": 10, "samples": 3}
        assert "review/1/full" not in table, "two full changes give no figure"
        assert table["review/1"] == {"seconds": 20, "samples": 6}, "every sample, whatever its depth"
        assert not [k for k in table if k.endswith("/None")]


    @pytest.mark.portable
    def test_a_card_times_its_step_by_its_depth(repo) -> None:
        """455 R24, R18: a card times its step by `<step>/<tier>/<depth>` when its depth has a figure,
        else `<step>/<tier>`, and says which in `basis`: a build card's depth from `runs/step.md`, a
        landing card's from the same file, one with no depth the tier's."""
        history = {"review/2": {"seconds": 600, "samples": 7},
                   "review/2/light": {"seconds": 300, "samples": 3},
                   "land-review/1": {"seconds": 200, "samples": 5},
                   "land-review/1/full": {"seconds": 100, "samples": 4}}  # fmt: skip
        folder = _run_at(repo, "review", since="2000-01-01T00:00:00Z")
        entry = {"stage": "build", "tier": 2, "built": [1], "decision": None, "stopped": None}
        start = board._since("2000-01-01T00:00:00Z")
        bare = board._progress(entry, folder, [], history, start + 60)
        assert (bare["typical"], bare["basis"]) == (
            600, {"samples": 7, "tier": 2, "depth": None, "window": board.WINDOW}
        )  # fmt: skip
        step = folder / sdlc.factory_records.STEP
        _write(step, step.read_text(encoding="utf-8") + "DEPTH: light\n")
        deep = board._progress(entry, folder, [], history, start + 60)
        assert (deep["typical"], deep["basis"]["depth"], deep["basis"]["samples"]) == (300, "light", 3)
        _write(step, step.read_text(encoding="utf-8").replace("light", "full"))
        assert board._progress(entry, folder, [], history, start + 60)["basis"]["depth"] is None
        land = _landing_at(repo, "review")
        _write(land / "runs" / "step.md", "STEP: done\nDEPTH: full\n")
        found = board._land_progress({"stage": "shipped", "tier": 1}, land, [], history, start + 60)
        assert (found["typical"], found["basis"]) == (
            100, {"samples": 4, "tier": 1, "depth": "full", "window": board.WINDOW}
        )  # fmt: skip
        assert board._land_progress({"stage": "shipped", "tier": 1}, land, [], {}, 1e9)["basis"] is None
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "typical_times or split_by_depth or times_its_step_by_its_depth or estimate_is_capped or landing_typical or land_step_times or hand_gate_record_is_no" 2>&1 | tail -10
Exit: 0
Output:
    15
    E       KeyError: 'basis'

    tests/test_board.py:5377: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_typical_times_come_from_closed_factory_runs
    FAILED tests/test_board.py::test_landing_typical_times_come_from_closed_factory_runs
    FAILED tests/test_board.py::test_a_hand_gate_record_is_no_land_gate_sample - ...
    FAILED tests/test_board.py::test_typical_times_split_by_depth - KeyError: ('r...
    FAILED tests/test_board.py::test_a_card_times_its_step_by_its_depth - KeyErro...
    5 failed, 1 passed, 547 deselected in 3.40s

### Call 56

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.py")
    s = p.read_text()

    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)

    rep('''def typical_times(home: Path, trunk: str | None) -> dict:
        """`{"<step>/<tier>": {"seconds", "samples"}}`: the median seconds of each step at each tier
        over the closed factory changes `history_samples()` reads, where `MIN_CHANGES` or more give a
        sample. Each call runs one `rev-parse`; history is read again only when the tip has moved.
        Empty without a base branch, or when git fails: the card then shows elapsed time alone."""''',
    '''def typical_times(home: Path, trunk: str | None) -> dict:
        """`{"<step>/<tier>": {"seconds", "samples"}}`: the median seconds of each step at each tier
        over the closed factory changes `history_samples()` reads, where `MIN_CHANGES` or more give a
        sample; and beside it `"<step>/<tier>/<depth>"` from the changes run at that review depth
        alone, by the same bar (455 R23), a change with no depth counted only in the first. Each call
        runs one `rev-parse`; history is read again only when the tip has moved. Empty without a base
        branch, or when git fails: the card then shows elapsed time alone."""''')
    rep('''        table = {}
            for (step, tier), by in samples.items():
                if len(by) >= MIN_CHANGES:
                    values = [v for vs in by.values() for v in vs]
                    table[f"{step}/{tier}"] = {
                        "seconds": round(statistics.median(values)), "samples": len(by),
                    }  # fmt: skip
            _HISTORY[key] = (tip, table)''', '''        # One pass: each sample under its tier's key and, with a depth, under that depth's too.
            keyed: dict[str, dict[str, list[float]]] = {}
            for (step, tier, depth), by in samples.items():
                for name in [f"{step}/{tier}"] + ([f"{step}/{tier}/{depth}"] if depth else []):
                    for change, values in by.items():
                        keyed.setdefault(name, {}).setdefault(change, []).extend(values)
            table = {}
            for name, by in keyed.items():
                if len(by) >= MIN_CHANGES:
                    values = [v for vs in by.values() for v in vs]
                    table[name] = {"seconds": round(statistics.median(values)), "samples": len(by)}
            _HISTORY[key] = (tip, table)''')
    rep('''def history_samples(home: Path, trunk: str) -> dict[tuple[str, int], dict[str, list[float]]]:
        """Each step's seconds at each tier, by change, from the newest `WINDOW` `Close` commits on the
        base branch's first-parent line that removed a `runs/costs.jsonl`: the change's own files,
        read at the `Close` commit's parent, where its folder last stood, its landing's step times
        (`runs/land-times.jsonl`) among them."""''', '''def history_samples(
        home: Path, trunk: str
    ) -> dict[tuple[str, int, str | None], dict[str, list[float]]]:
        """Each step's seconds at each tier and review depth, by change, from the newest `WINDOW`
        `Close` commits on the base branch's first-parent line that removed a `runs/costs.jsonl`: the
        change's own files, read at the `Close` commit's parent, where its folder last stood, its
        landing's step times (`runs/land-times.jsonl`) among them, and its depth the `DEPTH:` of its
        `runs/step.md` there (455 R23), None without one."""''')
    rep('''    found: dict[tuple[str, int], dict[str, list[float]]] = {}''',
        '''    found: dict[tuple[str, int, str | None], dict[str, list[float]]] = {}''')
    rep('''        times = sdlc._git(home, "show", f"{at}/{sdlc.factory_records.LAND_TIMES.as_posix()}") or ""
            for step, values in step_samples(costs, gates["round"], gates["land"], times).items():
                if values:
                    found.setdefault((step, int(tier)), {})[name] = values''',
    '''        times = sdlc._git(home, "show", f"{at}/{sdlc.factory_records.LAND_TIMES.as_posix()}") or ""
            record = sdlc.factory_records.read_step(
                sdlc._git(home, "show", f"{at}/{sdlc.factory_records.STEP.as_posix()}") or ""
            )
            depth = record["depth"] if record else None
            for step, values in step_samples(costs, gates["round"], gates["land"], times).items():
                if values:
                    found.setdefault((step, int(tier), depth), {})[name] = values''')

    # _progress
    rep('''    key = "rework" if step in ("fix", "direct") else step
        found = (history or {}).get(f"{key}/{entry['tier']}") if running else None
        typical = found["seconds"] if found else None
        fraction = None
        if typical and elapsed is not None:
            fraction = round(min(elapsed / typical, CAP), 3)
        return {
            "kind": "build", "steps": steps, "round": rnd, "limit": rec["limit"], "step": step,
            "paused": paused, "stopped": False, "problems": [], "moves": None, "early": early,
            "elapsed": elapsed, "typical": typical if fraction is not None else None,
            "fraction": fraction, "samples": found["samples"] if fraction is not None else None,
            "plan": None,
        }  # fmt: skip''', '''    key = "rework" if step in ("fix", "direct") else step
        found, basis = _typical(history, key, entry["tier"], rec.get("depth")) if running else (None,
                                                                                            None)
        typical = found["seconds"] if found else None
        fraction = None
        if typical and elapsed is not None:
            fraction = round(min(elapsed / typical, CAP), 3)
        return {
            "kind": "build", "steps": steps, "round": rnd, "limit": rec["limit"], "step": step,
            "paused": paused, "stopped": False, "problems": [], "moves": None, "early": early,
            "elapsed": elapsed, "typical": typical if fraction is not None else None,
            "fraction": fraction, "samples": found["samples"] if fraction is not None else None,
            "basis": basis if fraction is not None else None, "plan": None,
        }  # fmt: skip


    def _typical(
        history: dict | None, key: str, tier: int | None, depth: str | None
    ) -> tuple[dict | None, dict | None]:
        """The typical time of step `key` at `tier` (455 R24): `<key>/<tier>/<depth>` when the run's
        review depth has a figure, else `<key>/<tier>`; and its `basis`, `{samples, tier, depth,
        window}`, `depth` None when the tier's figure was used. `(None, None)` with neither."""
        table = history or {}
        if depth and (found := table.get(f"{key}/{tier}/{depth}")):
            return found, {"samples": found["samples"], "tier": tier, "depth": depth, "window": WINDOW}
        if found := table.get(f"{key}/{tier}"):
            return found, {"samples": found["samples"], "tier": tier, "depth": None, "window": WINDOW}
        return None, None''')
    rep('''    timed = step not in LAND_OPEN and not stopped
        found = (history or {}).get(f"land-{step}/{entry['tier']}") if timed else None''',
    '''    timed = step not in LAND_OPEN and not stopped
        # The run's review depth, from its build's step record (455 R24).
        record = folder / sdlc.factory_records.STEP
        built = (
            sdlc.factory_records.read_step(record.read_text(encoding="utf-8", errors="replace"))
            if record.is_file()
            else None
        )
        depth = built["depth"] if built else None
        found, basis = _typical(history, f"land-{step}", entry["tier"], depth) if timed else (None,
                                                                                            None)''')
    rep('''        "samples": found["samples"] if fraction is not None else None, "plan": None,
            "running": not stopped and fraction is None, "unattended": False,''',
    '''        "samples": found["samples"] if fraction is not None else None, "plan": None,
            "basis": basis if fraction is not None else None,
            "running": not stopped and fraction is None, "unattended": False,''')
    p.write_text(s)
    EOF
    uv run --group dev ruff format scripts/board.py >/dev/null; uv run --group dev pytest -q tests/test_board.py -k "typical_times or split_by_depth or times_its_step_by_its_depth or estimate_is_capped or landing_typical or land_step_times or hand_gate_record_is_no or open_ended_step" 2>&1 | tail -10
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 546 deselected in 5.02s
    [This command modified 1 file you've previously read: scripts/board.py. Call Read before editing.]

### Call 57

Command:
    grep -n "_typical(history" -B1 -A4 scripts/board.py
Exit: 0
Output:
    828-    found, basis = (
    829:        _typical(history, key, entry["tier"], rec.get("depth")) if running else (None, None)
    830-    )
    831-    typical = found["seconds"] if found else None
    832-    fraction = None
    833-    if typical and elapsed is not None:
    --
    952-    found, basis = (
    953:        _typical(history, f"land-{step}", entry["tier"], depth) if timed else (None, None)
    954-    )
    955-    typical = found["seconds"] if found else None
    956-    fraction = None
    957-    if typical and elapsed is not None:

### Call 58

Command:
    uv run --group dev pytest -q -x -p no:randomly tests/test_board.py tests/test_modules.py tests/test_next_up.py 2>&1 | tail -15
Exit: 0
Output:
                        for p in reports.rglob("*") if p.is_file()}  # fmt: skip

            kept = held()
            for path in ("/", "/state.json", "/file?change=003-draft-export&path=decision.md"):
                _get(url + path)
            st = json.loads(_get(url + "/state.json")[1])
            assert {c["change"]: c for c in st["changes"]}["016-draft-tags"]["progress"]["step"] == "review"
    >       assert st["register"]["count"] == 5 and len(st["seed_drafts"]) == 2
    E       assert (4 == 5)

    tests/test_board.py:679: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_board_writes_nothing - assert (4 == 5)
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed, 26 passed in 11.38s

### Call 59

Command:
    sed -n 652,682p tests/test_board.py
Exit: 0
Output:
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

### Call 60

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py tests/test_modules.py tests/test_next_up.py 2>&1 | tail -15
Exit: 0
Output:
                "items": [], "done_milestones": [], "warnings": [], "themes": [], "waiting": 0,
                "building": [], "themeless": 0, "all": [], "seeds": {},
            }  # fmt: skip
    E       AssertionError: assert {'items': [],...mes': [], ...} == {'items': [],...mes': [], ...}
    E
    E         Omitting 9 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'startable': 0}
    E         Use -v to get more diff

    tests/test_next_up.py:137: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_board_fixture_shows_every_card_state - a...
    FAILED tests/test_next_up.py::test_next_up_is_empty_without_registers - Asser...
    2 failed, 698 passed, 68 skipped in 139.63s (0:02:19)

### Call 61

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_next_up.py")
    s = p.read_text()
    old = '''            "building": [], "themeless": 0, "all": [], "seeds": {},
            }  # fmt: skip'''
    new = '''            "building": [], "themeless": 0, "all": [], "seeds": {}, "startable": 0,
            }  # fmt: skip'''
    assert s.count(old) == 1
    p.write_text(s.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_board.py::test_the_board_fixture_shows_every_card_state 2>&1 | grep -E "^E " | head -20
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 8, in <module>
    AssertionError
    E       assert (3 == 4)

### Call 62

Command:
    sed -n 133,140p tests/test_next_up.py; grep -n "== 4\|count\"\] ==" tests/test_board.py | sed -n 1,20p | grep -n "" | head; sed -n 1904,1990p tests/test_board.py | grep -n "count\|4" | head
Exit: 0
Output:
    def test_next_up_is_empty_without_registers(tmp_path: Path, capsys, monkeypatch) -> None:
        root = _repo(tmp_path)
        assert _next(root) == {
            "items": [], "done_milestones": [], "warnings": [], "themes": [], "waiting": 0,
            "building": [], "themeless": 0, "all": [], "seeds": {},
        }  # fmt: skip
    1:327:    assert _get(f"{url}/file?{query}")[0] == 404
    2:609:    assert code == 200 and st["board"] == "sdlc" and len(st["changes"]) == 4
    3:613:        assert _get(url + "/state.json", method)[0] == 405, method
    4:614:    assert _get(url + "/anything")[0] == 404
    5:615:    assert _get(url + "/state.json", headers={"Host": "evil.example:80"})[0] == 404, "rebinding"
    6:617:        assert _get(url + "/state.json", headers={"Host": host})[0] == 404, host
    7:643:        assert _get(f"{url}/file?{query}")[0] == 404, (change, path)
    8:648:    assert _get(f"{url}/file?change=001-reopen-drafts&path=link.txt")[0] == 404
    9:680:    assert st["register"]["count"] == 4 and len(st["seed_drafts"]) == 2
    10:1284:    assert board.typical_times(repo, "main")["build/2"]["samples"] == 4
    15:    # 287: a register for the header's count and view, and a seed whose spec-writer runs.
    16:    assert st["register"]["count"] == 4 and st["register"]["next"]["id"] == "2026-11-02-1"
    22:    # 450 R15: what the redesign draws, so the UI review's shots show it: a wait on an open
    86:    folder = _escalated(repo, "040-esc-done", "test", commit=["src/done.py"])

### Call 63

Command:
    grep -n '    assert st\["register"\]\["count"\] == 4 and st\["register"\]\["next"\]' tests/test_board.py; grep -n "^## \|After:" tests/fixtures/board/changes/inbox.md
Exit: 0
Output:
    1919:    assert st["register"]["count"] == 4 and st["register"]["next"]["id"] == "2026-11-02-1"
    5:## [2026-11-01-1] [idea] Reopen saved drafts
    10:## [2026-11-02-1] [bug] Drafts lose their title on save
    18:## [2026-11-03-1] [idea] Document reopening a draft
    22:After: "Reopen saved drafts"
    24:## [2026-11-04-1] [nit] Name the draft helper for what it does

### Call 64

Command:
    uv run --group dev pytest -q tests/test_board.py::test_the_board_fixture_shows_every_card_state tests/test_next_up.py::test_next_up_is_empty_without_registers 2>&1 | tail -2; uv run --group dev pytest -q -rs tests/test_board.py -k "markdown" 2>&1 | grep SKIP | head -3
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 4.27s

### Call 65

Command:
    sed -n 783,820p tests/test_board.py; sed -n 1325,1380p tests/test_board.py; sed -n 2186,2280p tests/test_board.py
Exit: 0
Output:
        """2026-11-17-52: the column head is two rows, CSS alone, at every width: the heading and its
        count on the first, the `who` subtitle on a row of its own under the heading, so a wrapped
        subtitle never sits indented beside a one-line title."""
        css, script = _page_parts()

        def rule(selector: str) -> re.Match:
            return re.search(rf"(?m)^{re.escape(selector)} \{{([^}}]*)\}}", css)

        head = rule(".col-head").group(1)
        assert re.search(r"display:\s*grid", head) and "flex" not in head, head
        assert re.search(r"grid-template-columns:\s*1fr auto", head), head
        who = rule(".col-head .who").group(1)
        assert re.search(r"grid-column:\s*1 / -1", who) and re.search(r"grid-row:\s*2", who), who
        count = rule(".col-head .count").group(1)
        assert re.search(r"grid-row:\s*1", count) and "margin-left" not in count, count
        assert 'h("h2", {}, col.label), h("span", { class: "who" }, col.who)' in script, "DOM order"


    @pytest.mark.portable
    def test_an_empty_column_says_so() -> None:

### Call 66

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.html")
    s = p.read_text()

    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (s.count(old), old)
        s = s.replace(old, new)

    # Kind tints in each theme block (R25, R29).
    rep('''  --slot-gate: #0f7a72; --slot-agent: #2f5fd0; --slot-accept: #a1520f; --slot-ui: #6b4fbb;
      --shadow: 0 1px 2px rgba(16, 24, 40, .06);''', '''  --slot-gate: #0f7a72; --slot-agent: #2f5fd0; --slot-accept: #a1520f; --slot-ui: #6b4fbb;
      --kind-bug: #9f1239; --kind-bug-bg: #ffe4e6; --kind-idea: #6d28d9; --kind-idea-bg: #ede9fe;
      --kind-nit: #0f5e66; --kind-nit-bg: #dff1f2;
      --shadow: 0 1px 2px rgba(16, 24, 40, .06);''')
    rep('''    --slot-gate: #2ba89e; --slot-agent: #5b86f0; --slot-accept: #f2b36b; --slot-ui: #b49cff;
        --shadow: none;''', '''    --slot-gate: #2ba89e; --slot-agent: #5b86f0; --slot-accept: #f2b36b; --slot-ui: #b49cff;
        --kind-bug: #fda4af; --kind-bug-bg: #3b1520; --kind-idea: #c4b5fd; --kind-idea-bg: #2a1f4a;
        --kind-nit: #7fd3d8; --kind-nit-bg: #12302f;
        --shadow: none;''')
    rep('''  --slot-gate: #2ba89e; --slot-agent: #5b86f0; --slot-accept: #f2b36b; --slot-ui: #b49cff;
      --shadow: none;''', '''  --slot-gate: #2ba89e; --slot-agent: #5b86f0; --slot-accept: #f2b36b; --slot-ui: #b49cff;
      --kind-bug: #fda4af; --kind-bug-bg: #3b1520; --kind-idea: #c4b5fd; --kind-idea-bg: #2a1f4a;
      --kind-nit: #7fd3d8; --kind-nit-bg: #12302f;
      --shadow: none;''')

    # The attention band: one section, one gallery, a slim line when empty (R10).
    rep('''/* The attention band, Needs you and Stalled side by side, over a labelled divider and the five
       columns of the flow (450 R6), stacked when narrow: the DOM is the order at every width. */
    main.board { display: flex; flex-direction: column; gap: 18px; padding: 16px; }
    .attention { display: grid; grid-template-columns: minmax(0, 3fr) minmax(0, 1fr); gap: 16px; align-items: start; }
    ''', '''/* The attention band (455 R10), one section holding Needs you's cards then Stalled's in one
       gallery, over a labelled divider and the five columns of the flow; empty, a slim muted line.
       The DOM is the order at every width. */
    main.board { display: flex; flex-direction: column; gap: 18px; padding: 16px; }
    .col.attention .cards { grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); }
    .col.attention.quiet .col-head { margin: 0; }
    .col.attention.quiet .col-head h2 { color: var(--muted); font-weight: 600; }
    ''')
    rep('''@media (max-width: 760px) {
      .attention, .flow { grid-template-columns: 1fr; }
    }''', '''@media (max-width: 760px) {
      .flow { grid-template-columns: 1fr; }
    }''')
    rep('''.col.needs-you .cards { grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); }
    ''', '')
    rep('''.empty { color: var(--muted); padding: 8px 2px; }''',
        '''.empty { color: var(--muted); padding: 8px 2px; }
    /* An empty column is its dashed-card icon (455 R13), never a sentence. */
    .col .empty { display: flex; justify-content: center; padding: 14px 2px; }
    .col .empty .icon { width: 28px; height: 28px; stroke-width: 1.2; }''')
    # A card's state is its stripe alone (R11).
    rep('''.card.needs-you { border-left: 3px solid var(--stop); }
    .card.stalled { border-left: 3px solid var(--stall); }
    .card.ready { border-left: 3px solid var(--accent); background: var(--ready-bg); }
    .card.landing { border-left: 3px solid var(--land); }''', '''/* A card's state is a 3px stripe and nothing else (455 R11): never a fill. */
    .card.needs-you { border-left: 3px solid var(--stop); }
    .card.stalled { border-left: 3px solid var(--stall); }
    .card.ready { border-left: 3px solid var(--accent); }
    .card.landing { border-left: 3px solid var(--slot-gate); }''')
    # Icons (R14).
    rep('''code { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; }''',
        '''code { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; }
    /* Every icon (455 R14): a stroke drawing in the text's own colour. */
    .icon {
      width: 14px; height: 14px; flex: none; vertical-align: -2px; fill: none; stroke: currentColor;
      stroke-width: 1.5; stroke-linecap: round; stroke-linejoin: round;
    }''')
    # The strip (R4-R7).
    rep('''.m-words { color: var(--muted); overflow-wrap: anywhere; }
    ''', '''.m-headline { display: flex; gap: 4px 10px; align-items: baseline; flex-wrap: wrap; }
    .m-cpu, .m-mem { color: var(--muted); font-variant-numeric: tabular-nums; }
    .m-cpu.over, .m-mem.over { color: var(--wait); font-weight: 600; }
    .cpu-bar { height: 3px; border-radius: 2px; background: var(--chip); overflow: hidden; max-width: 286px; }
    .cpu-bar .fill { height: 100%; background: var(--muted); }
    .legend { display: flex; flex-wrap: wrap; gap: 2px 10px; margin: 0; padding: 0; list-style: none; color: var(--muted); }
    .legend li { display: inline-flex; gap: 4px; align-items: center; }
    .legend li::before { content: ""; width: 8px; height: 8px; border-radius: 2px; background: var(--accent); }
    .legend li.k-gate::before { background: var(--slot-gate); }
    .legend li.k-agent::before { background: var(--slot-agent); }
    .legend li.k-accept::before { background: var(--slot-accept); }
    .legend li.k-ui-agent::before { background: var(--slot-ui); }
    ''')
    rep('''.rows .row {
      display: flex; gap: 6px; align-items: baseline; padding: 3px 0; border-bottom: 1px solid var(--line);
      min-width: 0; overflow-wrap: anywhere;
    }
    .rows .row .waited { margin-left: auto; color: var(--wait); font-weight: 600; font-variant-numeric: tabular-nums; }
    .rows .row .why, .rows .row .wait-kind { color: var(--muted); }''', '''/* One line a row (455 R6): never wrapped, never a word broken; a long cause is cut short. */
    .rows .row {
      display: flex; gap: 6px; align-items: baseline; padding: 3px 0; border-bottom: 1px solid var(--line);
      min-width: 0; white-space: nowrap;
    }
    .rows .row .waited { margin-left: auto; color: var(--wait); font-weight: 600; font-variant-numeric: tabular-nums; }
    .rows .row .why, .rows .row .wait-kind { color: var(--muted); }
    .rows .row .why { min-width: 0; overflow: hidden; text-overflow: ellipsis; }''')
    # The card's body (R15, R17, R19, R21).
    rep('''/* A step waiting for the machine (359): an amber box, its words saying why. */
    .machine-wait { margin-top: 6px; background: var(--wait-bg); color: var(--wait); border-radius: 6px; padding: 5px 8px; }''',
    '''/* A step waiting for the machine (359, 455 R21): one line in the wait colour, no box. */
    .machine-wait { margin-top: 6px; color: var(--wait); font-size: 12px; display: flex; gap: 4px; align-items: center; flex-wrap: wrap; }
    /* A card's size (455 R15): four icons, each with its figure. */
    .size { display: flex; flex-wrap: wrap; gap: 4px 12px; color: var(--muted); font-size: 12px; margin-top: 2px; }
    .size-part { display: inline-flex; gap: 4px; align-items: center; }
    /* A run's rounds (455 R19): one row a round, then the step under way. */
    .round-rows { margin-top: 6px; display: grid; gap: 3px; }
    .round-row { display: flex; gap: 3px; align-items: center; flex-wrap: wrap; }
    .round-row .r { color: var(--muted); font-size: 11px; width: 26px; font-variant-numeric: tabular-nums; }
    .now-line { font-size: 12px; color: var(--accent); font-weight: 600; }''')
    rep('''.rounds { margin-top: 6px; display: grid; gap: 4px; }
    .round { display: flex; gap: 4px; align-items: center; flex-wrap: wrap; }
    .round .r { color: var(--muted); font-size: 11px; width: 22px; }
    ''', '')
    rep('''.track { display: flex; gap: 3px; align-items: center; flex-wrap: wrap; }
    .track .r { color: var(--muted); font-size: 11px; margin-right: 2px; }
    ''', '')
    # The drawer's rounds table (R20), and the copy feedback's live region (R27).
    rep('''.d-needs code { font-size: 12px; overflow-wrap: anywhere; }''',
        '''.d-needs code { font-size: 12px; overflow-wrap: anywhere; }
    .rounds-table { border-collapse: collapse; font-size: 12px; margin-top: 6px; }
    .rounds-table th, .rounds-table td { border: 1px solid var(--line); padding: 2px 8px; text-align: left; font-variant-numeric: tabular-nums; }
    .rounds-table thead th { background: var(--chip); font-weight: 600; }
    .sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }''')
    # The register (R25, R27, R28).
    rep('''.copy {
      font: inherit; font-size: 11px; padding: 1px 8px; border-radius: 4px; cursor: pointer;
      border: 1px solid var(--line); background: var(--panel); color: var(--ink);
    }
    .kind { font-size: 11px; padding: 0 6px; border-radius: 99px; background: var(--chip); color: var(--muted); }''',
    '''.copy {
      font: inherit; line-height: 1; padding: 3px 4px; border-radius: 4px; cursor: pointer; vertical-align: middle;
      border: 1px solid var(--line); background: var(--panel); color: var(--muted);
    }
    .copy:hover { color: var(--accent); border-color: var(--accent); }
    /* A seed's command, marked as one (455 R27), then its copy button. */
    .cmd { display: flex; gap: 6px; align-items: center; }
    .cmd code { color: var(--accent); }
    /* A seed's kind (455 R25): a tinted pill with its icon, each kind its own colour. */
    .kind {
      display: inline-flex; gap: 3px; align-items: center; font-size: 11px; font-weight: 600;
      padding: 0 6px; border-radius: 99px; background: var(--chip); color: var(--muted);
    }
    .kind.bug { color: var(--kind-bug); background: var(--kind-bug-bg); }
    .kind.idea { color: var(--kind-idea); background: var(--kind-idea-bg); }
    .kind.nit { color: var(--kind-nit); background: var(--kind-nit-bg); }
    .seed-row .seed-id { color: var(--muted); font-variant-numeric: tabular-nums; }''')
    rep('''.seeds-view h4 { margin: 1.2em 0 .4em; font-size: 14px; }''',
        '''.seeds-view h4 { margin: 1.2em 0 .4em; font-size: 14px; display: flex; align-items: baseline; }
    .seeds-view h4 .n { margin-left: auto; color: var(--muted); font-weight: 400; font-size: 12px; }''')
    p.write_text(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 67

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.html")
    s = p.read_text()

    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (s.count(old), old)
        s = s.replace(old, new)

    rep('''    <button class="d-close" id="d-close" aria-label="Close">×</button>
    ''', '''    <button class="d-close" id="d-close" aria-label="Close">×</button>
        <span class="sr-only" id="d-live" aria-live="polite"></span>
    ''')
    rep('''  { key: "landing", label: "Landing", who: "being shipped, or committed and on its way to the base" },''',
        '''  { key: "landing", label: "Landing", who: "being shipped, or committed" },''')
    rep('''  return el;
    }

    // ---- markdown''', '''  return el;
    }

    // The one maker of SVG nodes (455 R14): each by name in the SVG namespace, each attribute set
    // alone. It parses no markup; its children are nodes it made.
    const SVG_NS = "http://www.w3.org/2000/svg";
    function svgEl(tag, attrs, ...children) {
      const el = document.createElementNS(SVG_NS, tag);
      for (const [k, v] of Object.entries(attrs || {})) {
        if (v === null || v === undefined || v === false) continue;
        el.setAttribute(k, String(v));
      }
      for (const c of children.flat()) {
        if (c) el.append(c);
      }
      return el;
    }

    // ---- markdown''')
    p.write_text(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 68

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.html")
    s = p.read_text()

    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (s.count(old), old)
        s = s.replace(old, new)

    # Icons, the age, the money.
    rep('''// ---- cards: what the page builds from the state, each node by h(), none reading the page.

    function ago(seconds) {
      if (seconds === null || seconds === undefined) return "never touched";
      const m = Math.max(Math.floor(seconds / 60), 0);
      if (m < 60) return `touched ${m}m ago`;
      return m < 1440 ? `touched ${Math.floor(m / 60)}h ago` : `touched ${Math.floor(m / 1440)}d ago`;
    }

    function money(cost) {
      if (!cost) return "cost —";
      const mins = cost.duration_ms ? ` · ${Math.round(cost.duration_ms / 60000)} min` : "";
      return `$${cost.usd.toFixed(2)} API-equivalent${mins}`;
    }

    function roundRow(r) {
      // `B` for a build round: `R` is a requirement's letter, and the ledger's for the person's words.
      const chips = [h("span", { class: "r" }, `B${r.round}`)];
      chips.push(h("span", { class: "chip", title: "builder report" }, r.built ? "build" : "build …"));
      for (const [role, v] of Object.entries(r.reviews)) {
        const text = v.verdict === "CHANGES" ? `${role} ${v.changes}` : role;
        // A reply whose session couldn't run its commands (421): never counted, so never its PASS.
        const title = v.verdict === "UNRUN"
          ? `${role}: unrun, its commands were refused for the machine's room` : `${role}: ${v.verdict}`;
        chips.push(h("span", { class: `chip ${v.verdict}`, title }, text));
      }
      if (r.verified) {
        chips.push(h("span", { class: "chip", title: "the arbiter kept / dropped" },
          `arbiter: kept ${r.verified.kept} · dropped ${r.verified.dropped}`));
      }
      return h("div", { class: "round" }, chips);
    }
    ''', '''// ---- cards: what the page builds from the state, each node by h(), none reading the page.

    // The page's icons (455 R14): each a fixed list of stroke shapes on a 16-unit grid, drawn by
    // svgEl(), its attributes these fixed strings, never anything from the state.
    const ICONS = {
      layers: [["path", { d: "M8 2 2 5l6 3 6-3-6-3ZM2 8l6 3 6-3M2 11l6 3 6-3" }]],
      checklist: [["path", { d: "M6.5 4H14M6.5 8H14M6.5 12H14M2 4l1 1 1.5-2M2 8l1 1 1.5-2M2 12l1 1 1.5-2" }]],
      shield: [["path", { d: "M8 1.5 3 3.5v4c0 3 2.2 5.4 5 6.5 2.8-1.1 5-3.5 5-6.5v-4L8 1.5Z" }]],
      chip: [["rect", { x: 4, y: 4, width: 8, height: 8, rx: 1 }],
        ["path", { d: "M6 1.5V4M10 1.5V4M6 12v2.5M10 12v2.5M1.5 6H4M1.5 10H4M12 6h2.5M12 10h2.5" }]],
      hourglass: [["path", { d: "M4 1.5h8M4 14.5h8M5 1.5c0 3 6 3.5 6 6.5s-6 3.5-6 6.5M11 1.5c0 3-6 3.5-6 6.5s6 3.5 6 6.5" }]],
      empty: [["rect", { x: 2.5, y: 3.5, width: 11, height: 9, rx: 1.5, "stroke-dasharray": "2 2" }]],
      bug: [["rect", { x: 5, y: 5, width: 6, height: 8.5, rx: 3 }],
        ["path", { d: "M8 5V3M6 3.5 5 2M10 3.5 11 2M5 8H2.5M13.5 8H11M5 11H3M13 11h-2" }]],
      bulb: [["path", { d: "M6 12h4M6.5 14h3M8 2a4 4 0 0 0-2.5 7.1c.6.5 1 1.2 1 1.9h3c0-.7.4-1.4 1-1.9A4 4 0 0 0 8 2Z" }]],
      sparkle: [["path", { d: "M8 2v3M8 11v3M2 8h3M11 8h3M4 4l1.5 1.5M10.5 10.5 12 12M12 4l-1.5 1.5M5.5 10.5 4 12" }]],
      copy: [["rect", { x: 5, y: 5, width: 8.5, height: 8.5, rx: 1.5 }],
        ["path", { d: "M3 10.5V3.5A1.5 1.5 0 0 1 4.5 2h6" }]],
      "cause-slots": [["path", { d: "M2 3h5v4H2zM9 3h5v4H9zM2 9h5v4H2zM9 9h5v4H9z" }]],
      "cause-memory": [["path", { d: "M2.5 5h11v6h-11zM5 5V3M8 5V3M11 5V3M5 11v2M8 11v2M11 11v2" }]],
      "cause-cpu": [["rect", { x: 4, y: 4, width: 8, height: 8, rx: 1 }],
        ["path", { d: "M6 1.5V4M10 1.5V4M6 12v2.5M10 12v2.5M1.5 6H4M1.5 10H4M12 6h2.5M12 10h2.5M6.5 6.5h3v3h-3z" }]],
      "cause-unknown": [["path", { d: "M6 6a2 2 0 1 1 2.6 1.9c-.4.2-.6.5-.6.9V10M8 12.5v.5" }]],
    };

    // An icon by name, labelled for assistive tech: every icon the page draws comes from here.
    function icon(name, label) {
      return svgEl("svg", { class: `icon i-${name}`, viewBox: "0 0 16 16", role: "img", "aria-label": label,
        focusable: "false" }, (ICONS[name] || []).map(([tag, attrs]) => svgEl(tag, attrs)));
    }

    // A count of seconds as a short age: minutes, hours, else days.
    function age(seconds) {
      const m = Math.max(Math.floor(seconds / 60), 0);
      return m < 60 ? `${m}m` : m < 1440 ? `${Math.floor(m / 60)}h` : `${Math.floor(m / 1440)}d`;
    }

    // What a run cost (455 R17): `$<usd>`, and as its title the API-equivalent words and the minutes.
    function money(cost) {
      if (!cost) return null;
      const mins = cost.duration_ms ? ` · ${Math.round(cost.duration_ms / 60000)} min` : "";
      return [`$${cost.usd.toFixed(2)}`, `$${cost.usd.toFixed(2)} API-equivalent${mins}`];
    }
    ''')
    p.write_text(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 69

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.html")
    s = p.read_text()

    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (s.count(old), old)
        s = s.replace(old, new)

    rep('''// How far a factory run has got: the round's six steps, the current one's time against what it
    // typically takes (an estimate, never drawn past the server's cap), and the plan's files touched.
    // A landing's track is the same row, labelled with its landing round and the base branch's moves
    // it has followed out of its bound; on a stop its problems are the card's fold (`fold()`).
    // A step's state is said in its text, never by colour alone.''',
    '''// How far a factory run has got (455 R19): one row a round, `B<n>` then a landing's `L<n>`, each
    // step's state said in its text, never by colour alone, the current round's live step marked;
    // then `→ now:` and the step under way, its time against what it typically takes (never drawn
    // past the server's cap), the plan's files touched, and a landing's place, wait and moves; on a
    // stop its problems are the card's fold (`fold()`).''')
    old_start = s.index("function progressRow(p) {")
    old_end = s.index("// A problem as its record words it")
    s = s[:old_start] + '''// The typical time's basis (455 R18), in words: how many closed changes, at which tier and depth.
    function basisWords(b) {
      if (!b) return null;
      return `median of ${b.samples} Tier ${b.tier} ${b.depth ? `${b.depth}-review ` : ""}changes, last ${b.window} closed`;
    }

    // One step's cell in a round's row: its state in words, then its label.
    function stepCell(state, label, title) {
      return h("span", { class: `step ${state}`, title: title || null }, `${STEP_WORDS[state] || ""}${label}`);
    }

    // A round's reviews, each reviewer's verdict, as the reviews cell's title.
    function reviewsSaid(r) {
      const said = Object.entries(r ? r.reviews : {}).map(([role, v]) => `${role}: ${v.verdict === "CHANGES"
        ? `CHANGES ${v.changes}` : v.verdict === "UNRUN" ? "unrun, its commands were refused for the machine's room" : v.verdict}`);
      return said.length ? said.join(", ") : "no reply yet";
    }

    // A finished build round's row, from its records alone: build, gate, reviews, arbitrate, rework.
    function pastRow(r, label, reworked) {
      const n = Object.keys(r.reviews).length;
      const done = (yes) => (yes ? "done" : "todo");
      return h("div", { class: "round-row" }, h("span", { class: "r" }, label),
        label.startsWith("B") ? stepCell(done(r.built), "build", "builder report") : null,
        stepCell(done(r.gate === "PASS"), r.gate === "PASS" ? "gate" : `gate ${r.gate || "–"}`, `gate: ${r.gate || "no vouched record"}`),
        stepCell(done(n > 0), `reviews ${n}/${n}`, reviewsSaid(r)),
        stepCell(done(Boolean(r.verified)), "arbitrate",
          r.verified ? `the arbiter kept ${r.verified.kept} · dropped ${r.verified.dropped}` : "no arbiter yet"),
        label.startsWith("B") ? stepCell(done(reworked), "rework") : null);
    }

    function roundRows(c) {
      const p = c.progress;
      const build = p && p.kind === "build" ? p : null;
      const now = build && build.round ? build.round : null;
      const rows = (c.rounds || []).filter((r) => r.round !== now).map((r, i, all) =>
        pastRow(r, `B${r.round}`, i + 1 < all.length || now !== null));
      if (build && now !== null) {
        // The round under way: the track's own five steps, its live one marked, the approve step said
        // on the `→ now:` line.
        const r = (c.rounds || []).find((x) => x.round === now);
        rows.push(h("div", { class: "round-row" }, h("span", { class: "r", title: build.limit ? `of ${build.limit}` : null }, `B${now}`),
          build.steps.filter((s) => s.name !== "approve").map((s) => stepCell(s.state, s.label,
            s.name === "review" ? reviewsSaid(r) : s.name === "gate" && r ? `gate: ${r.gate || "no vouched record"}` : null))));
      }
      const land = p && p.kind === "land" ? p : null;
      const live = p ? p.steps.find((s) => s.state !== "done" && s.state !== "todo") : null;
      for (const r of c.land_rounds || []) {
        const row = pastRow(r, `L${r.round}`, false);
        if (land && live && land.round === r.round) {
          for (const cell of row.childNodes) {
            if (cell.textContent.includes(live.name)) cell.className = `step ${live.state}`;
          }
        }
        rows.push(row);
      }
      const parts = rows.length ? [h("div", { class: "round-rows" }, rows)] : [];
      if (p) {
        const said = live ? `${live.state === "current" ? "" : STEP_WORDS[live.state] || ""}${live.label}` : p.step;
        parts.push(h("div", { class: "now-line" }, `→ now: ${land ? `landing${p.round ? ` L${p.round}` : ""} · ` : ""}${said}`));
        parts.push(...progressNotes(p));
      }
      return parts.length ? h("div", { class: "progress" }, parts) : null;
    }

    // What follows the `→ now:` line: the step's time, the plan, a landing's place, wait and moves,
    // and why a run stopped early.
    function progressNotes(p) {
      const land = p.kind === "land";
      const parts = [];
      if (p.fraction !== null && p.fraction !== undefined) {
        // Inside the card's button a role would be dropped: the line under it says the same in text.
        parts.push(h("div", { class: "bar", "aria-hidden": "true" },
          h("div", { class: "fill", style: `width: ${Math.round(p.fraction * 100)}%` })));
        parts.push(h("div", { class: "meta", title: basisWords(p.basis) },
          `${dur(p.elapsed)} · ~${dur(p.typical)} typical`));
      } else if (p.elapsed !== null && p.elapsed !== undefined) {
        // No typical time to draw against (an open-ended step, or none in history): no bar, never a guess.
        parts.push(h("div", { class: "meta" }, `${dur(p.elapsed)} so far${p.running ? " · running" : ""}`));
      }
      if (p.plan) parts.push(h("div", { class: "meta" }, `plan: ${p.plan.touched} of ${p.plan.named} files touched`));
      if (land && p.train) parts.push(h("div", { class: "meta" }, `${p.train} in a train`));
      if (land && p.unattended) parts.push(h("div", { class: "meta" }, "running unattended: train --run takes each step"));
      if (land && p.wait) parts.push(h("div", { class: "meta" }, p.wait));
      if (land && p.moves) parts.push(h("div", { class: "meta" }, `base moved ${p.moves} of ${p.limit || "?"} times`));
      // A run stopped early goes to the approver with rounds left, not yet to the person (283): a
      // state line, never red. One reason is said in full; more are counted, and fold under the card.
      const reasons = earlyReasons(p);
      if (reasons.length === 1) parts.push(h("div", { class: "state" }, `stopped early: ${reasons[0]}`));
      if (reasons.length > 1) parts.push(h("div", { class: "state" }, `stopped early, for the approver: ${reasons.length} reasons`));
      return parts;
    }

    // The drawer's rounds table (455 R20): rounds down, `B<n>` then `L<n>`, and across the gate,
    // each reviewer seen and the arbiter, each cell its verdict in words.
    function roundsTable(c) {
      const rows = [...(c.rounds || []).map((r) => [`B${r.round}`, r]), ...(c.land_rounds || []).map((r) => [`L${r.round}`, r])];
      if (!rows.length) return null;
      const roles = [...new Set(rows.flatMap(([, r]) => Object.keys(r.reviews)))];
      const said = (v) => !v ? "–" : v.verdict === "CHANGES" ? `CHANGES ${v.changes}` : v.verdict;
      return h("table", { class: "rounds-table" },
        h("thead", {}, h("tr", {}, h("th", { scope: "col" }, "round"), h("th", { scope: "col" }, "gate"),
          roles.map((role) => h("th", { scope: "col" }, role)), h("th", { scope: "col" }, "arbiter"))),
        h("tbody", {}, rows.map(([label, r]) => h("tr", {}, h("th", { scope: "row" }, label),
          h("td", {}, r.gate || "–"), roles.map((role) => h("td", {}, said(r.reviews[role]))),
          h("td", {}, r.verified ? `kept ${r.verified.kept} · dropped ${r.verified.dropped}` : "–")))));
    }

    ''' + s[old_end:]
    p.write_text(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 70

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.html")
    s = p.read_text()

    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (s.count(old), old)
        s = s.replace(old, new)

    rep('''// A finished build round's row, from its records alone: build, gate, reviews, arbitrate, rework.
    function pastRow(r, label, reworked) {
      const n = Object.keys(r.reviews).length;
      const done = (yes) => (yes ? "done" : "todo");
      return h("div", { class: "round-row" }, h("span", { class: "r" }, label),
        label.startsWith("B") ? stepCell(done(r.built), "build", "builder report") : null,
        stepCell(done(r.gate === "PASS"), r.gate === "PASS" ? "gate" : `gate ${r.gate || "–"}`, `gate: ${r.gate || "no vouched record"}`),
        stepCell(done(n > 0), `reviews ${n}/${n}`, reviewsSaid(r)),
        stepCell(done(Boolean(r.verified)), "arbitrate",
          r.verified ? `the arbiter kept ${r.verified.kept} · dropped ${r.verified.dropped}` : "no arbiter yet"),
        label.startsWith("B") ? stepCell(done(reworked), "rework") : null);
    }
    ''', '''// A round's row from its records alone: a build round's build, gate, reviews, arbitrate and
    // rework, a landing round's gate, reviews and arbitrate; `live`, the landing's step under way in
    // this round, marks its own cell in the track's words.
    function pastRow(r, label, reworked, live) {
      const n = Object.keys(r.reviews).length;
      const done = (yes) => (yes ? "done" : "todo");
      const building = label.startsWith("B");
      const cells = [
        building ? ["build", stepCell(done(r.built), "build", "builder report")] : null,
        ["gate", stepCell(done(r.gate === "PASS"), r.gate === "PASS" ? "gate" : `gate ${r.gate || "–"}`,
          `gate: ${r.gate || "no vouched record"}`)],
        ["review", stepCell(done(n > 0), `reviews ${n}/${n}`, reviewsSaid(r))],
        ["arbitrate", stepCell(done(Boolean(r.verified)), "arbitrate",
          r.verified ? `the arbiter kept ${r.verified.kept} · dropped ${r.verified.dropped}` : "no arbiter yet")],
        building ? ["rework", stepCell(done(reworked), "rework")] : null,
      ].filter(Boolean);
      return h("div", { class: "round-row" }, h("span", { class: "r" }, label),
        cells.map(([key, cell]) => (live && live.name === key ? stepCell(live.state, live.label, cell.getAttribute
          ? null : null) : cell)));
    }
    ''')
    rep('''  for (const r of c.land_rounds || []) {
        const row = pastRow(r, `L${r.round}`, false);
        if (land && live && land.round === r.round) {
          for (const cell of row.childNodes) {
            if (cell.textContent.includes(live.name)) cell.className = `step ${live.state}`;
          }
        }
        rows.push(row);
      }''', '''  for (const r of c.land_rounds || []) {
        rows.push(pastRow(r, `L${r.round}`, false, land && land.round === r.round ? live : null));
      }''')
    rep('''    cells.map(([key, cell]) => (live && live.name === key ? stepCell(live.state, live.label, cell.getAttribute
          ? null : null) : cell)));''', '''    cells.map(([key, cell]) => (live && live.name === key ? stepCell(live.state, live.label) : cell)));''')
    p.write_text(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 71

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.html")
    s = p.read_text()

    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (s.count(old), old)
        s = s.replace(old, new)

    rep('''function card(c) {
      const have = c.artifacts.map((a) => a.replace(/\\.md$/, "") + (c.unfilled.includes(a) ? "~" : ""));
      const meta = [
        c.tier ? `T${c.tier}` : "T?",
        have.join(" ") || "(empty)",
        c.open_questions ? `${c.open_questions} open question(s)` : null,''', '''// A card's size (455 R15): four icons, each its figure and, spelled out, its label and title;
    // what isn't known yet reads `–`. A card built by hand shows its tier and requirements alone.
    function sizeLine(c) {
      const s = c.size || { tier: c.tier };
      const part = (name, said, words) => h("span", { class: "size-part", title: words }, icon(name, words), said);
      const parts = [
        part("layers", s.tier ? `T${s.tier}` : "–", s.tier ? `Tier ${s.tier}` : "tier not known"),
        part("checklist", s.requirements ? String(s.requirements) : "–",
          s.requirements ? plural(s.requirements, "requirement") : "requirements not counted yet"),
      ];
      if (c.mode === "factory") {
        parts.push(part("shield", s.depth || "–", s.depth ? `${s.depth} review` : "review depth not known yet"),
          part("chip", s.model || "–", s.model
            ? `builder model ${s.model}${s.effort ? `, ${s.effort} effort` : ""}` : "builder not started yet"));
      }
      return h("div", { class: "size" }, parts);
    }

    // The card's foot (455 R17): when it was opened, a factory run's clock and cost, and `quiet`
    // once nothing has touched it for `QUIET_HOURS`, each a title saying the rest.
    function footEnd(c) {
      const factory = c.mode === "factory";
      const touched = c.touched_ago === null || c.touched_ago === undefined ? "never touched"
        : `last touched ${age(c.touched_ago)} ago`;
      const cost = factory ? money(c.cost) : null;
      const parts = [
        c.opened_ago !== null && c.opened_ago !== undefined
          ? h("span", { class: "opened", title: `opened ${c.opened}` }, `opened ${age(c.opened_ago)}`) : null,
        factory && c.run ? h("span", { class: "clock", title: "the run's time, from its first agent session to the "
          + `approver's decision, or to now while it runs; ${touched}` }, `run ${dur(c.run.elapsed)}`) : null,
        cost ? h("span", { class: "cost", title: cost[1] }, cost[0]) : null,
        c.quiet_ago ? h("span", { class: "quiet", title: touched },
          c.quiet_ago === true ? "quiet" : `quiet ${age(c.quiet_ago)}`) : null,
      ].filter(Boolean);
      return h("span", { class: "foot-end" }, parts.flatMap((n, i) => (i ? [" · ", n] : [n])));
    }

    function card(c) {
      const meta = [
        c.open_questions ? `${c.open_questions} open question(s)` : null,''')
    rep('''    c.behind ? `behind by ${c.behind}` : null,
        ago(c.touched_ago),
      ].filter(Boolean).map((t) => h("span", {}, t));''', '''    c.behind ? `behind by ${c.behind}` : null,
      ].filter(Boolean).map((t) => h("span", {}, t));''')
    rep('''  const chip = decisionWord(c);
      const badges = [''', '''  const badges = [''')
    rep('''    c.opened_by === "autopilot" ? h("span", { class: "badge autopilot" }, "autopilot") : null,
        chip ? h("span", { class: "badge" }, chip) : null,
      ].filter(Boolean);
      // The run's clock and cost (450 R8), in the foot and on a collapsed card's line alike.
      const clock = () => c.run ? h("span", { class: "clock", title: "the run's time" }, `run ${dur(c.run.elapsed)}`) : null;
      const cost = () => factory ? h("span", { class: "cost" }, money(c.cost)) : null;''', '''    c.opened_by === "autopilot" ? h("span", { class: "badge autopilot" }, "autopilot") : null,
      ].filter(Boolean);''')
    rep('''  const body = h("div", { class: "card-body" },
        h("div", { class: "meta" }, meta),
        // A ship run by hand under way (245), only from its marker's reading.
        c.shipping ? h("div", { class: "meta" }, `shipping: ${c.shipping.step}`) : null,
        factory && c.progress ? progressRow(c.progress) : null,
        factory && c.rounds.length ? h("div", { class: "rounds" }, c.rounds.map(roundRow)) : null,''', '''  const body = h("div", { class: "card-body" },
        meta.length ? h("div", { class: "meta" }, meta) : null,
        // A ship run by hand under way (245), only from its marker's reading.
        c.shipping ? h("div", { class: "meta" }, `shipping: ${c.shipping.step}`) : null,
        factory ? roundRows(c) : null,''')
    rep('''    h("div", { class: "foot" },
          h("div", { class: "next" }, "next: ", h("code", {}, c.next)),
          h("span", { class: "foot-end" }, clock(), cost())));''', '''    h("div", { class: "foot" },
          h("div", { class: "next" }, "next: ", h("code", {}, c.next)),
          footEnd(c)));''')
    rep('''    h("div", { class: "title" }, c.title.replace(/^\\d+\\s*—\\s*/, "") || c.slug),
        h("div", { class: "card-line", hidden: true }, pill, h("span", { class: "foot-end" }, clock(), cost())),
        body);''', '''    h("div", { class: "title" }, c.title.replace(/^\\d+\\s*—\\s*/, "") || c.slug),
        sizeLine(c),
        h("div", { class: "card-line", hidden: true }, pill, footEnd(c)),
        body);''')
    # The deploy card stripes as Needs you (R11).
    rep('''  return h("div", { class: "card deploy", "data-deploy": d.change },''',
        '''  return h("div", { class: "card deploy needs-you", "data-deploy": d.change },''')
    p.write_text(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 72

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.html")
    s = p.read_text()

    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (s.count(old), old)
        s = s.replace(old, new)

    rep('''// One seed in the register's view: what `status --all` prints of it and the lines it carries.
    // The one `status` recommends next is marked, in its text and for assistive tech.
    function seedRow(r, next) {
      const marked = Boolean(next && r.id && r.id === next.id);
      const facts = [
        r.severity ? `severity ${r.severity}` : r.cost ? `cost ${r.cost}` : null,''', '''// A seed's kind (455 R25): a tinted pill with its icon, a bug's severity beside its word.
    const KIND_ICONS = { bug: "bug", idea: "bulb", nit: "sparkle" };
    function kindPill(r) {
      const words = r.kind === "bug" && r.severity ? `bug · ${r.severity}` : r.kind;
      return h("span", { class: `kind ${r.kind}` }, icon(KIND_ICONS[r.kind] || "bulb", r.kind), words);
    }

    // A command the person can copy (455 R27): marked as one, then its button, an icon its only
    // content, so its feedback goes to its label, never its text.
    function copyable(command) {
      return h("div", { class: "next cmd" }, h("code", {}, command),
        h("button", { type: "button", class: "copy", "data-copy": command, "aria-label": "Copy command",
          title: "Copy command" }, icon("copy", "copy")));
    }

    // One seed in the register's view: what `status --all` prints of it and the lines it carries.
    // The one `status` recommends next is marked, in its text and for assistive tech. A waiting row
    // has no command, so nothing to copy.
    function seedRow(r, next) {
      const marked = Boolean(next && r.id && r.id === next.id);
      const facts = [
        r.cost ? `cost ${r.cost}` : null,''')
    rep('''    marked ? h("strong", {}, "next: ") : null,
        h("span", { class: "num" }, r.id), " ", h("span", { class: "kind" }, r.kind), " ", r.title,
        h("div", { class: "meta" }, facts.map((f) => h("span", {}, f))),
        r.command ? h("div", { class: "next" }, h("code", {}, r.command)) : null);''', '''    marked ? h("strong", {}, "next: ") : null,
        kindPill(r), " ", h("span", { class: "seed-id" }, r.id), " ", r.title,
        facts.length ? h("div", { class: "meta" }, facts.map((f) => h("span", {}, f))) : null,
        r.command ? copyable(r.command) : null);''')
    rep('''      h("p", {}, "Next up, as status ranks it: ", h("strong", {}, next.id ? `${next.id} ${next.title}` : next.title)),
          h("div", { class: "next" }, h("code", {}, next.command), " ",
            h("button", { type: "button", class: "copy", "data-copy": next.command }, "Copy")))''', '''      h("p", {}, "Next up, as status ranks it: ", h("strong", {}, next.id ? `${next.id} ${next.title}` : next.title)),
          copyable(next.command))''')
    rep('''    out.push(h("section", { class: "seed-group" },
          h("h4", {}, g.theme),''', '''    // Its heading counts what the filter in force shows of it (455 R28).
        out.push(h("section", { class: "seed-group" },
          h("h4", {}, g.theme, " ", h("span", { class: "n", title: `${g.shown.length} shown` }, g.shown.length)),''')
    rep('''function shownAs(k, v) {
      if (k === "touched_ago") return ago(v);''', '''function shownAs(k, v) {
      if (k === "touched_ago" || k === "opened_ago") return v === null || v === undefined ? v : age(v);
      if (k === "quiet_ago") return v === null || v === undefined || v === true ? v : age(v);''')
    # The card's machine wait: one line (R21).
    rep('''// A card's wait for the machine (359 R8), from `c.machine_wait` alone: its place in the gate
    // queue, the kind of step, how long and why. Built by h().
    function machineWait(w) {
      if (!w) return null;
      return h("div", { class: "meta machine-wait" },
        `waiting for the machine: place ${w.place} · ${w.kind} · ${dur(w.waited)} · ${CAUSE_WORDS[w.cause] || CAUSE_WORDS.unknown}`);
    }''', '''// A card's wait for the machine (359 R8, 455 R21), from `c.machine_wait` alone, on one line: an
    // hourglass, its place in the gate queue and the slots it waits to take, why, by its icon, and
    // how long; the whole wait in words, as `status` says it, its title. Built by h().
    function machineWait(w) {
      if (!w) return null;
      const cause = w.cause in CAUSE_WORDS ? w.cause : "unknown";
      const said = `waiting for the machine: place ${w.place} · ${w.kind} · ${dur(w.waited)} · ${CAUSE_WORDS[cause]}`;
      return h("div", { class: "machine-wait", title: said },
        icon("hourglass", "waiting for the machine"), `#${w.place} · ${plural(w.weight, "slot")} ·`,
        icon(`cause-${cause}`, CAUSE_WORDS[cause]), dur(w.waited));
    }''')
    start = s.index("// The strip's pool (359 R8, 450 R7)")
    end = s.index("// The person's open instructions about the queue (434 R9)")
    s = s[:start] + '''// The strip's pool (359 R8, 450 R7, 455 R4, R5), from `st.machine` alone: a heading line, `cpu
    // <load>/<cores>` only when the reading holds both, never a stand-in figure, in the wait colour
    // while load passes the cores, and `mem ok`, `mem pressure` or `mem –`, each titled with when the
    // reading was taken; a meter of the slots, each filled by the kind of step holding it, labelled
    // by the slots used, its title the split by how each was admitted (366 R13); a CPU-load bar only
    // with both figures; and a legend of the kinds holding slots, in their meter colours.
    function machineLine(m) {
      if (!m) return null;
      const r = m.reading;
      const both = Boolean(r && Number.isFinite(r.load) && Number.isFinite(r.cores) && r.cores > 0);
      const when = !r ? "no memory reading yet" : `read at ${r.at}${r.stalled === true ? " · stalled" : ""}`;
      const mem = !r || (r.pressure !== true && r.pressure !== false) ? "–" : r.pressure ? "pressure" : "ok";
      const cells = [];
      for (const [k, n] of Object.entries(m.by_kind || {})) {
        for (let i = 0; i < n && cells.length < m.slots; i++) cells.push(h("span", { class: `cell k-${k}` }));
      }
      while (cells.length < m.slots) cells.push(h("span", { class: "cell" }));
      const by = m.by_admission;
      const kinds = Object.entries(m.by_kind || {});
      return h("div", { class: "m-part" },
        h("div", { class: "m-headline" }, h("h2", { class: "m-head" }, "Machine"),
          both ? h("span", { class: r.load > r.cores ? "m-cpu over" : "m-cpu", title: when }, ` cpu ${r.load.toFixed(1)}/${r.cores}`) : null,
          h("span", { class: mem === "pressure" ? "m-mem over" : "m-mem", title: when }, ` mem ${mem}`)),
        h("div", { class: "meter", role: "img", "aria-label": `${m.used} of ${m.slots} slots used`,
          title: by ? `slots by measured fit ${by.fit}, by fixed weight ${by.weight}` : null }, cells),
        both ? h("div", { class: "cpu-bar", "aria-hidden": "true" },
          h("div", { class: "fill", style: `width: ${Math.round(Math.min(r.load / r.cores, 1) * 100)}%` })) : null,
        kinds.length ? h("ul", { class: "legend", "aria-label": "slots by kind" },
          kinds.map(([k, n]) => h("li", { class: `k-${k}` }, `${k} ${n}`))) : null);
    }

    // A change's number from its folder name (455 R6): its leading digits, for display alone, never
    // to match a change by.
    function changeNumber(name) {
      const m = /^\\d+/.exec(String(name));
      return m ? m[0] : String(name);
    }

    // The Machine strip (309, 355, 450 R7, 455 R6), from `st.gate_queue` and `st.machine` alone: the
    // pool, then each step waiting for the machine's slots in the order freed slots go to it, one
    // line each, its place, change number, kind, why and wait, its weight, level, the open changes
    // waiting on it and its folder name in the row's title. Every node by h().
    function gateQueue(q, m) {
      const waiting = q || [];
      if (!m && !waiting.length) return null;
      const rows = waiting.map((g, i) => h("li", { class: "row",
        title: `${plural(g.weight, "slot")} · ${g.level} · ${plural(g.dependents, "change")} waiting on it · ${g.change}` },
        h("span", { class: "place" }, `${i + 1}.`), " ", h("span", { class: "num" }, changeNumber(g.change)), " ",
        h("strong", {}, `${g.kind}`), " · ",
        h("span", { class: "why" }, CAUSE_WORDS[g.cause] || CAUSE_WORDS.unknown), " · ",
        h("span", { class: "waited" }, `waited ${dur(g.waited)}`)));
      return h("div", { class: "strip" }, machineLine(m),
        h("div", { class: "m-part" },
          h("h2", { class: "m-head", title: "the order a freed slot goes to: landings, then urgent, then the most waited on" },
            `Gate queue · ${waiting.length}`),
          rows.length ? h("ol", { class: "rows" }, rows) : h("div", { class: "empty" }, "no step waits for a slot")));
    }

    // What waits on other changes (450 R7, 455 R7), from each card's `waits_on`, `held` and `waited`
    // alone: one row each, the change and what it waits on, whether a hold or its `depends_on` keeps
    // it, and how long it has waited, right-aligned (in days from a `created:` date), its next step in
    // the row's title. None while nothing waits.
    function waitingRows(changes) {
      const waits = changes.filter((c) => (c.waits_on && c.waits_on.length) || (c.held && c.held.length));
      if (!waits.length) return null;
      const waited = (c) => c.waited === null || c.waited === undefined ? null
        : h("span", { class: "waited", title: `waiting since it was ${c.waited_from}` },
          c.waited_from === "created" ? `${Math.floor(c.waited / 86400)}d` : dur(c.waited));
      return h("div", { class: "m-part" },
        h("h2", { class: "m-head" }, `Waiting on others · ${waits.length}`),
        h("ul", { class: "rows" }, waits.map((c) => h("li", { class: "row", title: `next: ${c.next}` },
          h("code", {}, c.id), " waits on ",
          h("code", {}, (c.waits_on && c.waits_on.length ? c.waits_on : c.held).join(", ")), " ",
          h("span", { class: "wait-kind" }, c.held && c.held.length ? "held" : "depends_on"),
          waited(c) ? " " : null, waited(c)))));
    }

    ''' + s[end:]
    p.write_text(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 73

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.html")
    s = p.read_text()

    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (s.count(old), old)
        s = s.replace(old, new)

    rep('''    waits.map((c) => h("li", { class: "row", title: `next: ${c.next}` },
          h("code", {}, c.id), " waits on ",
          h("code", {}, (c.waits_on && c.waits_on.length ? c.waits_on : c.held).join(", ")), " ",
          h("span", { class: "wait-kind" }, c.held && c.held.length ? "held" : "depends_on"),
          waited(c) ? " " : null, waited(c)))));''', '''    waits.map((c) => {
          const time = waited(c);
          return h("li", { class: "row", title: `next: ${c.next}` },
            h("code", {}, c.id), " waits on ",
            h("code", {}, (c.waits_on && c.waits_on.length ? c.waits_on : c.held).join(", ")), " ",
            h("span", { class: "wait-kind" }, c.held && c.held.length ? "held" : "depends_on"),
            time ? " " : null, time);
        })));''')
    rep('''  const totals = `${openCount} open${st.trunk ? ` · base ${st.trunk}` : ""}`;''',
        '''  const totals = `${openCount} open`;''')
    rep('''  const cols = columnOrder().map((col) => {
        const cards = st.changes.filter((c) => c.column === col.key);
        const seeds = col.key === "designing" ? drafts : [];
        const owed = col.key === "needs-you" ? deploys : [];
        const n = cards.length + seeds.length + owed.length;
        return h("section", { class: `col ${col.key}`, id: `col-${col.key}`, "aria-label": col.label },
          h("div", { class: "col-head" }, h("h2", {}, col.label), h("span", { class: "who" }, col.who),
            h("span", { class: "count" }, n || "")),
          n ? h("div", { class: "cards" }, [...owed.map(deployCard), ...seeds.map(seedCard), ...cards.map(card)])
            : h("div", { class: "empty" }, "nothing waiting here"));
      });
      // The attention band, a divider counting the flow, then the flow's five columns (450 R6).
      const inFlow = columnOrder().slice(ATTENTION.length).reduce((n, col) => n + inColumn(col.key).length, 0);
      $("board").replaceChildren(
        h("div", { class: "attention" }, cols.slice(0, ATTENTION.length)),
        h("div", { class: "divider" }, `Workflow · ${inFlow} in flow`),
        h("div", { class: "flow" }, cols.slice(ATTENTION.length)));
      // A link per state in the header, with its count, to its column (450 R5).
      $("states").replaceChildren(...columnOrder().map((col) => h("a", { class: "state-link",
        href: `#col-${col.key}`, "data-col": col.key }, col.label, " ", h("span", { class: "n" }, inColumn(col.key).length))));''',
    '''  // The flow's columns, each its cards, or, empty, its dashed-card icon (455 R13).
      const cols = columnOrder().slice(ATTENTION.length).map((col) => {
        const cards = st.changes.filter((c) => c.column === col.key);
        const seeds = col.key === "designing" ? drafts : [];
        const n = cards.length + seeds.length;
        return h("section", { class: `col ${col.key}`, id: `col-${col.key}`, "aria-label": col.label },
          h("div", { class: "col-head" }, h("h2", {}, col.label), h("span", { class: "who" }, col.who),
            h("span", { class: "count" }, n || "")),
          n ? h("div", { class: "cards" }, [...seeds.map(seedCard), ...cards.map(card)])
            : h("div", { class: "empty" }, icon("empty", "empty")));
      });
      // The attention band (455 R10): one section, headed by both counts, one gallery of the owed
      // deploys, then Needs you's cards, then Stalled's; with neither, its heading alone, quiet.
      const needing = [...deploys, ...st.changes.filter((c) => c.column === "needs-you")];
      const stalled = st.changes.filter((c) => c.column === "stalled");
      const quiet = !needing.length && !stalled.length;
      const band = h("section", { class: `col needs-you attention${quiet ? " quiet" : ""}`, id: "col-needs-you",
        "aria-label": "Needs you and Stalled" },
        h("div", { class: "col-head" }, h("h2", {}, `Needs you ${needing.length} · Stalled ${stalled.length}`)),
        quiet ? null : h("div", { class: "cards" },
          [...deploys.map(deployCard), ...needing.slice(deploys.length).map(card), ...stalled.map(card)]));
      // The attention band, a divider counting the flow, then the flow's five columns (450 R6).
      const inFlow = columnOrder().slice(ATTENTION.length).reduce((n, col) => n + inColumn(col.key).length, 0);
      $("board").replaceChildren(
        band,
        h("div", { class: "divider" }, `Workflow · ${inFlow} in flow`),
        h("div", { class: "flow" }, cols));
      // A link per state in the header, with its count, to its column: Needs you and Stalled both
      // to the attention band (450 R5, 455 R10).
      $("states").replaceChildren(...columnOrder().map((col) => h("a", { class: "state-link",
        href: ATTENTION.includes(col.key) ? "#col-needs-you" : `#col-${col.key}`, "data-col": col.key },
        col.label, " ", h("span", { class: "n" }, inColumn(col.key).length))));''')
    # The drawer.
    rep('''    factory ? h("span", {}, plural(c.rounds.length, "round")) : null,
        c.run ? h("span", {}, `run ${dur(c.run.elapsed)}`) : null,
        factory ? h("span", {}, money(c.cost)) : null,
      ];''', '''    factory ? h("span", {}, plural(c.rounds.length, "round")) : null,
        c.run ? h("span", {}, `run ${dur(c.run.elapsed)}`) : null,
        factory && c.cost ? h("span", { title: money(c.cost)[1] }, money(c.cost)[0]) : null,
      ];''')
    rep('''  $("d-needs").replaceChildren(
        (c.needs || []).length ? h("div", { class: "d-need" }, `needs you: ${c.needs.join(" · ")}`) : "",
        h("div", {}, "next: ", h("code", {}, c.next)));''', '''  // Under its needs and next step, a factory run's rounds table (455 R20).
      const table = c.mode === "factory" ? roundsTable(c) : null;
      $("d-needs").replaceChildren(
        (c.needs || []).length ? h("div", { class: "d-need" }, `needs you: ${c.needs.join(" · ")}`) : "",
        h("div", {}, "next: ", h("code", {}, c.next)), ...(table ? [table] : []));''')
    rep('''// A rendered link to another file of the change opens it here, and focus goes to the pane. In
    // the register's view, a filter shows its seeds, and Copy copies the next seed's command.''',
    '''// A rendered link to another file of the change opens it here, and focus goes to the pane. In
    // the register's view, a filter shows its seeds, and a copy button copies its command.''')
    rep('''  const copy = e.target.closest("[data-copy]");
      if (copy) {
        const said = (words) => { copy.textContent = words; };''', '''  const copy = e.target.closest("[data-copy]");
      if (copy) {
        // Its feedback goes to its label and title and the drawer's live region, its icon kept
        // (455 R27).
        const said = (words) => {
          copy.setAttribute("aria-label", words);
          copy.title = words;
          $("d-live").textContent = words;
        };''')
    p.write_text(s)
    EOF
    grep -n "ago(\|progressRow\|roundRow(\|decisionWord(c)" scripts/board.html
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 10, in <module>
      File "<stdin>", line 7, in rep
    AssertionError: (0, '    waits.map((c) => h("li", { class: "row", title: `next: ${c.next}` },\n      h("code", {}, c.id), " waits on ",\n      h("code", {}, (c.waits_on && c.waits_on.length ? c.waits_on : c.held).join(", ")), " ",\n      h(
    1025:function decisionWord(c) {
    1512:  const word = factory ? decisionWord(c) : null;

### Call 74

Command:
    grep -n "waits.map((c) => h(" -A4 scripts/board.html
Exit: 0
Output:
    1260:    h("ul", { class: "rows" }, waits.map((c) => h("li", { class: "row", title: `next: ${c.next}` },
    1261-      h("code", {}, c.id), " waits on ",
    1262-      h("code", {}, (c.waits_on && c.waits_on.length ? c.waits_on : c.held).join(", ")), " ",
    1263-      h("span", { class: "wait-kind" }, c.held && c.held.length ? "held" : "depends_on"),
    1264-      waited(c) ? " " : null, waited(c)))));

### Call 75

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.html")
    s = p.read_text()

    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (s.count(old), old)
        s = s.replace(old, new)

    rep('''  const totals = `${openCount} open${st.trunk ? ` · base ${st.trunk}` : ""}`;''',
        '''  const totals = `${openCount} open`;''')
    rep('''  const cols = columnOrder().map((col) => {
        const cards = st.changes.filter((c) => c.column === col.key);
        const seeds = col.key === "designing" ? drafts : [];
        const owed = col.key === "needs-you" ? deploys : [];
        const n = cards.length + seeds.length + owed.length;
        return h("section", { class: `col ${col.key}`, id: `col-${col.key}`, "aria-label": col.label },
          h("div", { class: "col-head" }, h("h2", {}, col.label), h("span", { class: "who" }, col.who),
            h("span", { class: "count" }, n || "")),
          n ? h("div", { class: "cards" }, [...owed.map(deployCard), ...seeds.map(seedCard), ...cards.map(card)])
            : h("div", { class: "empty" }, "nothing waiting here"));
      });
      // The attention band, a divider counting the flow, then the flow's five columns (450 R6).
      const inFlow = columnOrder().slice(ATTENTION.length).reduce((n, col) => n + inColumn(col.key).length, 0);
      $("board").replaceChildren(
        h("div", { class: "attention" }, cols.slice(0, ATTENTION.length)),
        h("div", { class: "divider" }, `Workflow · ${inFlow} in flow`),
        h("div", { class: "flow" }, cols.slice(ATTENTION.length)));
      // A link per state in the header, with its count, to its column (450 R5).
      $("states").replaceChildren(...columnOrder().map((col) => h("a", { class: "state-link",
        href: `#col-${col.key}`, "data-col": col.key }, col.label, " ", h("span", { class: "n" }, inColumn(col.key).length))));''',
    '''  // The flow's columns, each its cards, or, empty, its dashed-card icon (455 R13).
      const cols = columnOrder().slice(ATTENTION.length).map((col) => {
        const cards = st.changes.filter((c) => c.column === col.key);
        const seeds = col.key === "designing" ? drafts : [];
        const n = cards.length + seeds.length;
        return h("section", { class: `col ${col.key}`, id: `col-${col.key}`, "aria-label": col.label },
          h("div", { class: "col-head" }, h("h2", {}, col.label), h("span", { class: "who" }, col.who),
            h("span", { class: "count" }, n || "")),
          n ? h("div", { class: "cards" }, [...seeds.map(seedCard), ...cards.map(card)])
            : h("div", { class: "empty" }, icon("empty", "empty")));
      });
      // The attention band (455 R10): one section, headed by both counts, one gallery of the owed
      // deploys, then Needs you's cards, then Stalled's; with neither, its heading alone, quiet.
      const needing = [...deploys, ...st.changes.filter((c) => c.column === "needs-you")];
      const stalled = st.changes.filter((c) => c.column === "stalled");
      const quiet = !needing.length && !stalled.length;
      const band = h("section", { class: `col needs-you attention${quiet ? " quiet" : ""}`, id: "col-needs-you",
        "aria-label": "Needs you and Stalled" },
        h("div", { class: "col-head" }, h("h2", {}, `Needs you ${needing.length} · Stalled ${stalled.length}`)),
        quiet ? null : h("div", { class: "cards" },
          [...deploys.map(deployCard), ...needing.slice(deploys.length).map(card), ...stalled.map(card)]));
      // The attention band, a divider counting the flow, then the flow's five columns (450 R6).
      const inFlow = columnOrder().slice(ATTENTION.length).reduce((n, col) => n + inColumn(col.key).length, 0);
      $("board").replaceChildren(
        band,
        h("div", { class: "divider" }, `Workflow · ${inFlow} in flow`),
        h("div", { class: "flow" }, cols));
      // A link per state in the header, with its count, to its column: Needs you and Stalled both
      // to the attention band (450 R5, 455 R10).
      $("states").replaceChildren(...columnOrder().map((col) => h("a", { class: "state-link",
        href: ATTENTION.includes(col.key) ? "#col-needs-you" : `#col-${col.key}`, "data-col": col.key },
        col.label, " ", h("span", { class: "n" }, inColumn(col.key).length))));''')
    rep('''    factory ? h("span", {}, plural(c.rounds.length, "round")) : null,
        c.run ? h("span", {}, `run ${dur(c.run.elapsed)}`) : null,
        factory ? h("span", {}, money(c.cost)) : null,
      ];''', '''    factory ? h("span", {}, plural(c.rounds.length, "round")) : null,
        c.run ? h("span", {}, `run ${dur(c.run.elapsed)}`) : null,
        factory && c.cost ? h("span", { title: money(c.cost)[1] }, money(c.cost)[0]) : null,
      ];''')
    rep('''  $("d-needs").replaceChildren(
        (c.needs || []).length ? h("div", { class: "d-need" }, `needs you: ${c.needs.join(" · ")}`) : "",
        h("div", {}, "next: ", h("code", {}, c.next)));''', '''  // Under its needs and next step, a factory run's rounds table (455 R20).
      const table = c.mode === "factory" ? roundsTable(c) : null;
      $("d-needs").replaceChildren(
        (c.needs || []).length ? h("div", { class: "d-need" }, `needs you: ${c.needs.join(" · ")}`) : "",
        h("div", {}, "next: ", h("code", {}, c.next)), ...(table ? [table] : []));''')
    rep('''// A rendered link to another file of the change opens it here, and focus goes to the pane. In
    // the register's view, a filter shows its seeds, and Copy copies the next seed's command.''',
    '''// A rendered link to another file of the change opens it here, and focus goes to the pane. In
    // the register's view, a filter shows its seeds, and a copy button copies its command.''')
    rep('''  const copy = e.target.closest("[data-copy]");
      if (copy) {
        const said = (words) => { copy.textContent = words; };''', '''  const copy = e.target.closest("[data-copy]");
      if (copy) {
        // Its feedback goes to its label and title and the drawer's live region, its icon kept
        // (455 R27).
        const said = (words) => {
          copy.setAttribute("aria-label", words);
          copy.title = words;
          $("d-live").textContent = words;
        };''')
    p.write_text(s)
    EOF
    grep -n "\bago(\|progressRow\|roundRow(\|decisionWord(c)\|nothing waiting" scripts/board.html; node -e "
    const fs=require('fs');const t=fs.readFileSync('scripts/board.html','utf8');const m=t.match(/<script>([\s\S]*?)<\/script>/);new Function(m[1]);console.log('parses')"
Exit: 1
Output:
    1025:function decisionWord(c) {
    1527:  const word = factory ? decisionWord(c) : null;
    undefined:903
      const band = h("section", { class: `col needs-you attention${quiet ? " quiet" : ""}`, id: "col-needs-you",
            ^

    SyntaxError: Identifier 'band' has already been declared
        at new Function (<anonymous>)
        at [eval]:2:125
        at Script.runInThisContext (node:vm:122:12)
        at Object.runInThisContext (node:vm:300:38)
        at node:internal/process/execution:83:21
        at [eval]-wrapper:6:24
        at runScript (node:internal/process/execution:82:62)
        at evalScript (node:internal/process/execution:104:10)
        at node:internal/main/eval_string:50:3

    Node.js v20.0.0

### Call 76

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.html")
    s = p.read_text()
    old1 = '''  const band = h("section", { class: `col needs-you attention${quiet ? " quiet" : ""}`, id: "col-needs-you",'''
    new1 = '''  const attention = h("section", { class: `col needs-you attention${quiet ? " quiet" : ""}`, id: "col-needs-you",'''
    old2 = '''  $("board").replaceChildren(
        band,
    '''
    new2 = '''  $("board").replaceChildren(
        attention,
    '''
    assert s.count(old1) == 1 and s.count(old2) == 1
    s = s.replace(old1, new1).replace(old2, new2)
    p.write_text(s)
    EOF
    node -e "
    const fs=require('fs');const t=fs.readFileSync('scripts/board.html','utf8');const m=t.match(/<script>([\s\S]*?)<\/script>/);new Function(m[1]);console.log('parses')"
Exit: 0
Output:
    parses

### Call 77

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()

    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (s.count(old), old)
        s = s.replace(old, new)

    rep('''class El extends Node {
      constructor(tag) { super(); this.tag = tag; this.attrs = {}; this.kids = []; }''',
    '''class El extends Node {
      constructor(tag, ns) { super(); this.tag = tag; this.attrs = {}; this.kids = []; if (ns) this.ns = ns; }''')
    rep('''  setAttribute(k, v) { this.attrs[k] = String(v); }''',
        '''  setAttribute(k, v) { this.attrs[k] = String(v); }
      getAttribute(k) { return k in this.attrs ? this.attrs[k] : null; }''')
    rep('''  toJSON() { return { tag: this.tag, attrs: this.attrs, kids: this.kids }; }
    }
    const document = { createElement: (t) => new El(t), createTextNode: (t) => new Text(t) };''',
    '''  toJSON() { return { tag: this.tag, attrs: this.attrs, kids: this.kids, ...(this.ns ? { ns: this.ns } : {}) }; }
    }
    // 455 R14: an SVG node records its namespace, so a test reads it as it reads an HTML one.
    const document = { createElement: (t) => new El(t), createElementNS: (ns, t) => new El(t, ns),
                       createTextNode: (t) => new Text(t) };''')
    rep('''    _, script = _page_parts()
        helper = re.search(r"^function h\\(tag, attrs, \\.\\.\\.children\\) \\{.*?^\\}$", script, re.S | re.M)
        section = re.search(r"^// ---- cards\\b.*?^// ---- end cards$", script, re.S | re.M)
        assert helper and section, "h() and the page's cards section"
        program = "\\n".join([
            '"use strict";', _FAKE_DOM, _CARDS_DOM, helper.group(0), section.group(0),''',
    '''    _, script = _page_parts()
        helper = re.search(r"^function h\\(tag, attrs, \\.\\.\\.children\\) \\{.*?^\\}$", script, re.S | re.M)
        # 455 R14: the SVG builder beside h(), which the cards' icons call.
        svg = re.search(r"^const SVG_NS = .*?^function svgEl\\(.*?^\\}$", script, re.S | re.M)
        section = re.search(r"^// ---- cards\\b.*?^// ---- end cards$", script, re.S | re.M)
        assert helper and svg and section, "h(), svgEl() and the page's cards section"
        program = "\\n".join([
            '"use strict";', _FAKE_DOM, _CARDS_DOM, helper.group(0), svg.group(0), section.group(0),''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_board.py 2>&1 | grep -E "^FAILED|passed|failed" | head -40
Exit: 0
Output:
    FAILED tests/test_board.py::test_an_early_stop_shows_on_the_card - AttributeE...
    FAILED tests/test_board.py::test_the_bar_is_drawn_from_the_capped_fraction - ...
    FAILED tests/test_board.py::test_the_render_key_holds_what_is_shown - assert ...
    FAILED tests/test_board.py::test_aria_live_sits_on_the_status_line_alone - As...
    FAILED tests/test_board.py::test_an_empty_column_says_so - assert 'h("div", {...
    FAILED tests/test_board.py::test_the_page_says_unattended_only_from_the_lock
    FAILED tests/test_board.py::test_rounds_are_labelled_b_and_landings_l - Attri...
    FAILED tests/test_board.py::test_the_page_labels_a_landing_track_and_says_why_it_stopped
    FAILED tests/test_board.py::test_a_stopped_landing_is_in_needs_you - assert None
    FAILED tests/test_board.py::test_the_tracks_and_chip_say_arbitrate_and_acceptance
    FAILED tests/test_board.py::test_the_page_says_shipping_only_from_the_marker
    FAILED tests/test_board.py::test_the_seeds_view_and_seed_cards_are_built_from_the_state
    FAILED tests/test_board.py::test_the_machine_lines_are_built_as_text - Assert...
    FAILED tests/test_board.py::test_the_strip_says_the_cpu_reading_beside_memory[figures0- \xb7 cpu 11.7/10]
    FAILED tests/test_board.py::test_the_strip_says_the_cpu_reading_beside_memory[figures1- \xb7 cpu 3.0/8, stalled]
    FAILED tests/test_board.py::test_the_strip_says_the_cpu_reading_beside_memory[figures2-]
    FAILED tests/test_board.py::test_the_strip_says_the_cpu_reading_beside_memory[figures3-]
    FAILED tests/test_board.py::test_the_state_and_page_carry_each_open_deploy - ...
    FAILED tests/test_board.py::test_the_strip_says_cpu_only_when_read - Assertio...
    19 failed, 466 passed, 68 skipped in 102.19s (0:01:42)

### Call 78

Command:
    sed -n 887,918p tests/test_board.py; sed -n 2851,2866p tests/test_board.py; sed -n 2880,2910p tests/test_board.py
Exit: 0
Output:
        script = _page_parts()[1]
        row = re.search(r"function progressRow\(p\) \{(.*?)\n\}", script, re.S).group(1)
        assert 'p.kind === "land"' in row and "`landing${" in row
        assert "base moved ${p.moves} of" in row
        assert "p.problems" not in row, "a landing's problems fold under its card, never flags"
        card = re.search(r"function card\(c\) \{(.*?)\n\}", script, re.S).group(1)
        assert re.search(r'c\.progress\.kind === "land" \? c\.progress\.problems', card), card


    @pytest.mark.portable
    def test_a_landing_card_names_the_landing_not_close(repo) -> None:
        """133 round 1: a landing under way, before or after its commit, names the landing as its next
        step, never the hand-run close or ship; a stopped one names the way on, close by hand for a
        change already shipped, and no landing record leaves close as it was."""
        folder = _landing_at(repo, "review")
        card = _cards(repo)["030-draft-land"]
        assert card["next"] == (
            "the factory is landing it, at review: wait for it, or /sdlc-factory:land 030 if its "
            "session ended"
        )

### Call 79

Command:
    sed -n 2838,2853p tests/test_board.py; sed -n 2870,2880p tests/test_board.py; grep -n "def test_a_stopped_landing_is_in_needs_you" -A32 tests/test_board.py | grep -n "script\|re.search\|assert" | head; grep -n "def test_the_tracks_and_chip_say_arbitrate_and_acceptance" -A16 tests/test_board.py
Exit: 0
Output:
    25:2949-    assert running, "a landing under way keeps its column"
    26:2950-    css, script = _page_parts()
    27:2951-    assert "landing-stopped" not in css and "landing-stopped" not in script
    3670:def test_the_tracks_and_chip_say_arbitrate_and_acceptance() -> None:
    3671-    """187 R17: the step tracks' positions and labels, and the round chip, say the new words."""
    3672-    assert board.TRACK == ("build", "gate", "review", "arbitrate", "rework", "approve")
    3673-    assert board.LAND_TRACK == (
    3674-        "ship", "rebase", "gate", "acceptance", "review", "arbitrate", "close"
    3675-    )  # fmt: skip
    3676-    assert board.LAND_LABEL["checks"] == board.LAND_LABEL["recheck"] == "acceptance"
    3677-    assert "arbitrate" in board.LAND_TIMED and "verify" not in board.LAND_AT
    3678-    _, script = _page_parts()
    3679-    chip = re.search(r"if \(r\.verified\) \{(.*?)\n  \}", script, re.S)
    3680-    assert chip and 'title: "the arbiter kept / dropped"' in chip.group(1)
    3681-    assert re.search(r"`arbiter: kept \$\{r\.verified\.kept\} · dropped", chip.group(1))
    3682-    assert "verifier" not in script and "check(s)" not in script
    3683-
    3684-
    3685-@pytest.mark.portable
    3686-def test_a_card_counts_acceptance_and_its_last_run(repo) -> None:

### Call 80

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_stopped_landing_is_in_needs_you tests/test_board.py::test_the_state_and_page_carry_each_open_deploy 2>&1 | grep -E "^E |test_board.py:[0-9]+" | head -12; sed -n 3985,4005p tests/test_board.py
Exit: 0
Output:
        """245 R9: the card says `shipping: <step>` only from `c.shipping`, as text; Landing's
        subtitle names a ship under way."""
        html = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        lines = [line for line in html.splitlines() if "shipping: " in line]
        assert len(lines) == 1, lines
        assert re.search(
            r"c\.shipping \? h\(\"div\", \{ class: \"meta\" \}, `shipping: \$\{c\.shipping\.step\}`\)",
            lines[0],
        ), lines[0]
        who = "being shipped, or committed and on its way to the base"
        assert f'{{ key: "landing", label: "Landing", who: "{who}" }}' in html


    # ---------------------------------------------------------------- an autopilot run (245)

    RUN_ID = "20261204T010000Z"


    def _common(root: Path) -> Path:
        return Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))

### Call 81

Command:
    sed -n 2948,2954p tests/test_board.py; sed -n 4868,4895p tests/test_board.py; sed -n 4478,4515p tests/test_board.py
Exit: 0
Output:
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


    # ---------------------------------------------------------------- 291 R13: a held card

### Call 82

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()

    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (s.count(old), old)
        s = s.replace(old, new)

    # early stop: the notes under the `→ now:` line hold it now (455 R19).
    rep('''    script = _page_parts()[1]
        row = re.search(r"function progressRow\\(p\\) \\{(.*?)\\n\\}", script, re.S).group(1)
        # 283: the approver, not the person, weighs an early stop: a neutral state line, never red.''',
    '''    script = _page_parts()[1]
        row = re.search(r"function progressNotes\\(p\\) \\{(.*?)\\n\\}", script, re.S).group(1)
        # 283: the approver, not the person, weighs an early stop: a neutral state line, never red.''')
    # unattended
    rep('''    row = html[html.index("function progressRow") :]
        row = row[: row.index("\\n}\\n")]
        text = "running unattended: train --run takes each step"
        lines = [line for line in row.splitlines() if text in line]
        assert len(lines) == 1 and html.count(text) == 1, "said once, in progressRow"''',
    '''    row = html[html.index("function progressNotes") :]
        row = row[: row.index("\\n}\\n")]
        text = "running unattended: train --run takes each step"
        lines = [line for line in row.splitlines() if text in line]
        assert len(lines) == 1 and html.count(text) == 1, "said once, in progressNotes"''')
    # B and L labels
    rep('''    rounds = re.search(r"function roundRow\\(r\\) \\{(.*?)\\n\\}", script, re.S).group(1)
        assert "`B${r.round}`" in rounds and "R${" not in rounds
        row = re.search(r"function progressRow\\(p\\) \\{(.*?)\\n\\}", script, re.S).group(1)
        assert "`B${p.round}" in row and "L${p.round}" in row and "R${" not in row''',
    '''    # 455 R19: one block of round rows, `B<n>` then the landing's `L<n>`.
        rows = re.search(r"function roundRows\\(c\\) \\{(.*?)\\n\\}", script, re.S).group(1)
        assert "`B${r.round}`" in rows and "`L${r.round}`" in rows and "`B${now}`" in rows
        assert "L${p.round}" in rows and "R${" not in rows''')
    # landing track words
    rep('''    script = _page_parts()[1]
        row = re.search(r"function progressRow\\(p\\) \\{(.*?)\\n\\}", script, re.S).group(1)
        assert 'p.kind === "land"' in row and "`landing${" in row
        assert "base moved ${p.moves} of" in row
        assert "p.problems" not in row, "a landing's problems fold under its card, never flags"''',
    '''    script = _page_parts()[1]
        row = re.search(r"function roundRows\\(c\\) \\{(.*?)\\n\\}", script, re.S).group(1)
        notes = re.search(r"function progressNotes\\(p\\) \\{(.*?)\\n\\}", script, re.S).group(1)
        assert 'p.kind === "land"' in row and "`landing${" in row
        assert "base moved ${p.moves} of" in notes
        assert "p.problems" not in row + notes, "a landing's problems fold under its card, never flags"''')
    # Landing's subtitle (R12)
    rep('''    assert re.search(r'key: "landing", label: "Landing", who: "[^"]*on its way', script)''',
        '''    assert re.search(r'key: "landing", label: "Landing", who: "being shipped, or committed"', script)''')
    rep('''    who = "being shipped, or committed and on its way to the base"
        assert f'{{ key: "landing", label: "Landing", who: "{who}" }}' in html''',
    '''    # 455 R12: the subtitle says both states in four words.
        who = "being shipped, or committed"
        assert f'{{ key: "landing", label: "Landing", who: "{who}" }}' in html''')
    # the arbiter's words in a round's row
    rep('''    _, script = _page_parts()
        chip = re.search(r"if \\(r\\.verified\\) \\{(.*?)\\n  \\}", script, re.S)
        assert chip and 'title: "the arbiter kept / dropped"' in chip.group(1)
        assert re.search(r"`arbiter: kept \\$\\{r\\.verified\\.kept\\} · dropped", chip.group(1))''',
    '''    _, script = _page_parts()
        row = re.search(r"function pastRow\\(r, label, reworked, live\\) \\{(.*?)\\n\\}", script, re.S)
        assert row and '"arbitrate"' in row.group(1)
        assert re.search(r"`the arbiter kept \\$\\{r\\.verified\\.kept\\} · dropped", row.group(1))''')
    # deploys under the attention band
    rep('''    assert "st.deploys" in script and 'col.key === "needs-you"' in script''',
        '''    # 455 R10: first in the attention band's one gallery.
        assert "st.deploys" in script and "[...deploys.map(deployCard)," in script''')
    # seeds view: the kind and severity are the pill's (455 R25)
    rep('''    for field in ("r.kind", "r.severity", "r.cost", "r.priority", "r.age_days", "r.issues",
                      "r.after", "r.command", "r.id === next.id"):  # fmt: skip
            assert field in row.group(1), field''', '''    for field in ("kindPill(r)", "r.cost", "r.priority", "r.age_days", "r.issues", "r.after",
                      "r.command", "r.id === next.id"):  # fmt: skip
            assert field in row.group(1), field
        pill = re.search(r"function kindPill\\(r\\) \\{(.*?)\\n\\}", script, re.S)
        assert pill and "r.kind" in pill.group(1) and "r.severity" in pill.group(1)''')
    # render key: ages, not `ago`.
    rep('''    assert re.search(r'k === "touched_ago"\\) return ago\\(v\\)', body)''',
        '''    # 455 R17: the ages the foot shows, as it shows them.
        assert re.search(r'k === "touched_ago" \\|\\| k === "opened_ago"\\) return [^\\n]*age\\(v\\)', body)
        assert re.search(r'k === "quiet_ago"\\) return [^\\n]*age\\(v\\)', body)''')
    # aria-live: the status line, and the drawer's copy feedback (455 R27).
    rep('''    live = re.findall(r"<[^>]*aria-live[^>]*>", page)
        assert live == ['<span class="status" id="status" aria-live="polite">'], live''',
    '''    live = re.findall(r"<[^>]*aria-live[^>]*>", page)
        # 455 R27: and the drawer's, which says a copy button's `Copied` or `Copy failed` alone.
        assert live == ['<span class="status" id="status" aria-live="polite">',
                        '<span class="sr-only" id="d-live" aria-live="polite">'], live
        assert script.count('$("d-live").textContent') == 1, "set by the copy handler alone"''')
    p.write_text(s)
    EOF
    grep -n "def test_aria_live_sits_on_the_status_line_alone" -A6 tests/test_board.py | head -8
Exit: 0
Output:
    2243:def test_aria_live_sits_on_the_status_line_alone() -> None:
    2244-    """R15: a screen reader hears the board connect, drop, or its Needs you count change, never
    2245-    the whole board each poll, nor the time."""
    2246-    page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
    2247-    live = re.findall(r"<[^>]*aria-live[^>]*>", page)
    2248-    # 455 R27: and the drawer's, which says a copy button's `Copied` or `Copy failed` alone.
    2249-    assert live == ['<span class="status" id="status" aria-live="polite">',

### Call 83

Command:
    python3 - <<'EOF'
    import re
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()

    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (s.count(old), old)
        s = s.replace(old, new)

    def replace_func(name, new):
        """Replace the whole top-level test function `name` (from its decorators) with `new`."""
        global s
        m = re.search(rf"((?:@[^\n]*\n)*)def {name}\(.*?(?=\n\n\n|\Z)", s, re.S)
        assert m, name
        s = s[: m.start()] + new.rstrip("\n") + s[m.end():]

    replace_func("test_the_bar_is_drawn_from_the_capped_fraction", '''@pytest.mark.portable
    def test_the_bar_is_drawn_from_the_capped_fraction() -> None:
        """R13, 455 R5, R18: the only widths the page sets from data are `progress.fraction`'s and the
        CPU-load bar's, capped at the cores, and the step's time reads against its typical time, its
        basis in the title, never `estimate`."""
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        script = re.search(r"<script>(.*?)</script>", page, re.S).group(1)
        widths = re.findall(r"width:\\s*\\$\\{(.*?)\\}%", script)
        assert sorted(widths) == sorted([
            "Math.round(p.fraction * 100)", "Math.round(Math.min(r.load / r.cores, 1) * 100)",
        ]), widths  # fmt: skip
        rest = re.sub(r"style: `width: \\$\\{.*?\\}%`", "", script)
        assert "style" not in rest, "no other style is set"
        assert "typical" in script and "files touched" in script and "estimate" not in script
        assert "function progressNotes(" in script and "progressNotes(p)" in script''')

    replace_func("test_an_empty_column_says_so", '''@pytest.mark.portable
    def test_an_empty_column_says_so() -> None:
        """2026-11-17-56, 455 R13: an empty column shows its dashed-card icon, labelled `empty` for
        assistive tech, never a sentence or a bare dash."""
        _, script = _page_parts()
        assert 'h("div", { class: "empty" }, icon("empty", "empty"))' in script
        assert "nothing waiting here" not in script and 'class: "empty" }, "—"' not in script
        assert re.search(r'^  empty: \\[\\["rect", \\{[^\\n]*"stroke-dasharray"', script, re.M), "dashed"''')

    replace_func("test_needs_you_and_stalled_lead_at_every_width", '''@pytest.mark.portable
    def test_needs_you_and_stalled_lead_at_every_width() -> None:
        """099 (2026-11-17-24), 450 R6, 455 R10: Needs you, then Stalled, lead the board in the DOM at
        every width, so Tab and a screen reader meet them first, as the eye does: one attention
        section, `col-needs-you`, headed by both counts and holding one gallery, the owed deploys, then
        Needs you's cards, then Stalled's, quiet when both are 0; no `col-stalled`, and both header
        links point to the band; no width is tested for the order, and no CSS `order` sets a look the
        DOM doesn't follow."""
        css, script = _page_parts()
        order = re.search(r"function columnOrder\\(\\) \\{(.*?)\\n\\}", script, re.S)
        assert order, "one place says the order"
        assert 'const ATTENTION = ["needs-you", "stalled"];' in script, "Needs you, then Stalled"
        body = order.group(1)
        assert "ATTENTION.map(" in body and "!ATTENTION.includes(c.key)" in body, body
        assert "matchMedia" not in body and "NARROW" not in script, "no width decides the order"
        assert "columnOrder().slice(ATTENTION.length).map(" in script and "COLUMNS.map(" not in script
        assert not re.search(r"(?<![\\w-])order:", css), "the DOM is the order"
        render = re.search(r"function render\\(st\\) \\{(.*?)\\n\\}", script, re.S).group(1)
        assert 'id: "col-needs-you"' in render and "col-stalled" not in script
        assert "`Needs you ${needing.length} · Stalled ${stalled.length}`" in render
        assert "[...deploys.map(deployCard), ...needing.slice(deploys.length).map(card), ...stalled.map(card)]" in render
        assert 'quiet ? " quiet" : ""' in render and "quiet ? null :" in render, "its heading alone"
        assert 'ATTENTION.includes(col.key) ? "#col-needs-you"' in render
        assert render.index("attention,") < render.index("Workflow · ${inFlow} in flow")''')

    replace_func("test_the_machine_lines_are_built_as_text", '''@pytest.mark.portable
    def test_the_machine_lines_are_built_as_text() -> None:
        """359 R8, 455 R21: the card's line and the band's are built by `h()`, in the words the spec
        names: the card's whole wait in its title, as `status` says it."""
        _, script = _page_parts()
        assert re.search(r"function machineWait\\(w\\) \\{", script)
        assert re.search(r"function machineLine\\(m\\) \\{", script)
        assert "waiting for the machine: place " in script
        for words in ("slots full", "memory pressure", "cause unknown", " mem ${mem}", "slots used"):
            assert words in script, words
        assert "slots in use" not in script, "the pool sentence is gone"
        body = re.search(r"function machineWait\\(w\\) \\{(.*?)\\n\\}", script, re.S).group(1)
        assert "h(" in body and "innerHTML" not in body and 'icon("hourglass"' in body
        card = re.search(r"function card\\(c\\) \\{(.*?)\\n\\}", script, re.S).group(1)
        assert "machineWait(c.machine_wait)" in card, "the card draws its wait"
        render = re.search(r"function render\\(st\\) \\{(.*?)\\n\\}", script, re.S).group(1)
        assert "gateQueue(st.gate_queue, st.machine)" in render, "the strip is given the pool"''')

    rep('''    assert _machine_line(got) == (
            "Machine1 of 10 slots in use (agent 1); slots by measured fit 0, by fixed weight 1"
            f" · memory: no pressure at 2026-12-18T12:07:00Z{said}"
        )''', '''    # 455 R4: the heading line says the cpu reading, then the memory word, then the legend.
        assert _machine_line(got) == f"Machine{said} mem okagent 1"''')
    rep('''    [
            ({"load": 11.7, "cores": 10, "stalled": False}, " · cpu 11.7/10"),
            ({"load": 3, "cores": 8, "stalled": True}, " · cpu 3.0/8, stalled"),
            ({}, ""),
            ({"load": 11.7, "cores": 0}, ""),
        ],''', '''    [
            ({"load": 11.7, "cores": 10, "stalled": False}, " cpu 11.7/10"),
            ({"load": 3, "cores": 8, "stalled": True}, " cpu 3.0/8"),
            ({}, ""),
            ({"load": 11.7, "cores": 0}, ""),
        ],''')
    rep('''    """449: the board's strip shows `cpu <load>/<cores>` after its memory words, from
        `/state.json`'s `machine.reading` as `machine_use()` reads it, and `stalled` when PSI said
        so; with no figures, no `cpu` words."""''', '''    """449, 455 R4: the board's strip shows `cpu <load>/<cores>` before its memory word, from
        `/state.json`'s `machine.reading` as `machine_use()` reads it; with no figures, no `cpu`
        words."""''')

    replace_func("test_the_strip_says_cpu_only_when_read", '''@needs_node
    def test_the_strip_says_cpu_only_when_read() -> None:
        """450 R7, 455 R4-R7: the strip's heading line says `cpu <load>/<cores>` only when the reading
        holds both, in the wait colour while load passes the cores, and `mem ok`, `mem pressure` or
        `mem –`, each titled with the reading's time and `stalled`; the meter is labelled by the slots
        used, the fit/weight split its title; a CPU-load bar only with both figures, capped at 100%;
        a legend of the kinds holding slots; each queued step one line by change number."""
        loaded = {**MACHINE, "reading": {**MACHINE["reading"], "load": 11.66, "cores": 10,
                                         "stalled": True}}  # fmt: skip
        under = {**MACHINE, "reading": {**MACHINE["reading"], "load": 5, "cores": 10,
                                        "pressure": True}}  # fmt: skip
        half = {**MACHINE, "reading": {**MACHINE["reading"], "load": 11.66}}
        empty = {"slots": 0, "used": 0, "by_kind": {}, "by_admission": {"fit": 0, "weight": 0},
                 "reading": None}  # fmt: skip
        got = _run_cards("input.map(machineLine)", [loaded, under, half, empty])
        texts = [_text(t) for t in got]
        assert texts == ["Machine cpu 11.7/10 mem okgate 7agent 1",
                         "Machine cpu 5.0/10 mem pressuregate 7agent 1",
                         "Machine mem okgate 7agent 1", "Machine mem –"], texts  # fmt: skip

        def spans(tree, cls: str) -> list[dict]:
            return [n for n in _nodes(tree, "span") if n["attrs"].get("class", "").startswith(cls)]

        [cpu] = spans(got[0], "m-cpu")
        assert cpu["attrs"] == {"class": "m-cpu over", "title": "read at 2026-12-18T10:00:00Z · stalled"}
        assert spans(got[1], "m-cpu")[0]["attrs"]["class"] == "m-cpu", "under the cores"
        assert spans(got[1], "m-mem")[0]["attrs"]["class"] == "m-mem over", "under pressure"
        assert spans(got[2], "m-mem")[0]["attrs"]["title"] == "read at 2026-12-18T10:00:00Z"
        assert spans(got[3], "m-mem")[0]["attrs"]["title"] == "no memory reading yet"
        assert not spans(got[2], "m-cpu") and not spans(got[3], "m-cpu"), "no stand-in figure"
        [meter] = [n for n in _nodes(got[0], "div") if n["attrs"].get("class") == "meter"]
        assert "aria-hidden" not in meter["attrs"], meter["attrs"]
        assert (meter["attrs"]["role"], meter["attrs"]["aria-label"], meter["attrs"]["title"]) == (
            "img", "8 of 10 slots used", "slots by measured fit 0, by fixed weight 8"
        )  # fmt: skip
        cells = [n["attrs"]["class"] for n in _nodes(got[0], "span") if "cell" in n["attrs"]["class"]]
        assert cells == ["cell k-gate"] * 7 + ["cell k-agent"] + ["cell"] * 2, cells
        assert not [n for n in _nodes(got[3], "span") if "cell" in n["attrs"].get("class", "")]

        def bar(tree) -> list[str]:
            return [n["kids"][0]["attrs"]["style"] for n in _nodes(tree, "div")
                    if n["attrs"].get("class") == "cpu-bar"]  # fmt: skip

        assert bar(got[0]) == ["width: 100%"] and bar(got[1]) == ["width: 50%"], (bar(got[0]), bar(got[1]))
        assert bar(got[2]) == [] and bar(got[3]) == [], "no bar without both figures"
        legend = [(n["attrs"]["class"], _text(n)) for n in _nodes(got[0], "li")]
        assert legend == [("k-gate", "gate 7"), ("k-agent", "agent 1")], legend
        assert not _nodes(got[3], "ul"), "no legend with no holds"

        strip = _run_cards("[gateQueue(input.q, input.m), gateQueue([], input.m), gateQueue([], null)]",
                           {"q": QUEUED, "m": MACHINE})  # fmt: skip
        [row] = _nodes(strip[0], "li")
        assert _text(row) == "1. 003 gate · memory pressure · waited 2m", _text(row)
        assert row["attrs"]["title"] == "3 slots · land · 1 change waiting on it · 003-draft-export"
        assert "Gate queue · 1" in _text(strip[0]) and "Gate queue · 0" in _text(strip[1])
        assert "no step waits for a slot" in _text(strip[1]) and strip[2] is None

        waits = _run_cards("[waitingRows(input), waitingRows([input[2]])]", [
            {**CARD, "id": "018", "waits_on": ["005"], "held": ["005"], "next": "waits on 005",
             "waited": 7500, "waited_from": "held"},
            {**CARD, "id": "019", "waits_on": ["005", "007"], "held": None, "next": "plan mode",
             "waited": None, "waited_from": None},
            {**CARD, "id": "020", "waits_on": [], "held": None},
        ])  # fmt: skip
        rows = _nodes(waits[0], "li")
        assert [_text(r) for r in rows] == ["018 waits on 005 held 2h 5m",
                                            "019 waits on 005, 007 depends_on"]  # fmt: skip
        assert rows[0]["attrs"]["title"] == "next: waits on 005", rows[0]["attrs"]
        assert "Waiting on others · 2" in _text(waits[0]) and waits[1] is None, "absent when none"''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "bar_is_drawn or empty_column or lead_at_every or machine_lines or cpu_reading_beside or cpu_only_when or early_stop or unattended_only or labelled_b or landing_track_and_says or stopped_landing_is_in or arbitrate_and_acceptance or shipping_only or seeds_view_and_seed or render_key or aria_live or open_deploy" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -30
Exit: 0
Output:
    E       ValueError: too many values to unpack (expected 1)
    FAILED tests/test_board.py::test_the_strip_says_cpu_only_when_read - ValueErr...
    1 failed, 19 passed, 533 deselected in 6.19s

### Call 84

Command:
    uv run --group dev python -c "
    import sys; sys.path.insert(0,'tests')
    import test_board as t
    loaded = {**t.MACHINE, 'reading': {**t.MACHINE['reading'], 'load': 11.66, 'cores': 10, 'stalled': True}}
    got = t._run_cards('input.map(machineLine)', [loaded])
    print([n['attrs'] for n in t._nodes(got[0], 'span') if n['attrs'].get('class','').startswith('m-')])
    "
Exit: 0
Output:
    [{'class': 'm-cpu over', 'title': 'read at 2026-12-18T10:00:00Z · stalled'}, {'class': 'm-mem', 'title': 'read at 2026-12-18T10:00:00Z · stalled'}]

### Call 85

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    old = '''    [row] = _nodes(strip[0], "li")
        assert _text(row) == "1. 003 gate · memory pressure · waited 2m", _text(row)'''
    new = '''    [row] = [n for n in _nodes(strip[0], "li") if n["attrs"].get("class") == "row"]
        assert _text(row) == "1. 003 gate · memory pressure · waited 2m", _text(row)'''
    assert s.count(old) == 1
    p.write_text(s.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_board.py::test_the_strip_says_cpu_only_when_read 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    1 passed in 2.92s

### Call 86

Command:
    cat >> tests/test_board.py <<'EOF'


    # ---------------------------------------------------------------- 455: the page


    @pytest.mark.portable
    def test_the_subtitle_names_no_base_branch() -> None:
        """455 R3: the header's subtitle reads `<N> open`, never the base branch."""
        _, script = _page_parts()
        render = re.search(r"function render\(st\) \{(.*?)\n\}", script, re.S).group(1)
        assert "const totals = `${openCount} open`;" in render
        assert "base ${st.trunk}" not in script and "st.trunk" not in script


    @pytest.mark.portable
    def test_a_strip_row_never_breaks_a_word() -> None:
        """455 R6: a strip row is one line: never wrapped, a word never broken, its cause cut short."""
        css, _ = _page_parts()
        row = re.search(r"(?m)^\.rows \.row \{([^}]*)\}", css).group(1)
        assert "overflow-wrap: anywhere" not in row and "white-space: nowrap" in row, row
        why = re.search(r"(?m)^\.rows \.row \.why \{([^}]*)\}", css).group(1)
        assert "text-overflow: ellipsis" in why and "overflow: hidden" in why, why


    @needs_node
    def test_a_waiting_row_ends_with_its_wait() -> None:
        """455 R7: a Waiting on others row ends with how long it has waited, from an `opened:` stamp
        as a time and from a `created:` date in whole days; with no time, nothing."""
        rows = _run_cards("waitingRows(input)", [
            {**CARD, "id": "018", "waits_on": ["005"], "held": None, "next": "plan mode",
             "waited": 3 * 86400 + 7200, "waited_from": "created"},
            {**CARD, "id": "019", "waits_on": ["005"], "held": None, "next": "plan mode",
             "waited": 125, "waited_from": "opened"},
        ])  # fmt: skip
        assert [_text(r) for r in _nodes(rows, "li")] == [
            "018 waits on 005 depends_on 3d", "019 waits on 005 depends_on 2m"
        ]  # fmt: skip
        waited = [n for n in _nodes(rows, "span") if n["attrs"].get("class") == "waited"]
        assert waited[0]["attrs"]["title"] == "waiting since it was created", waited


    def _rule(css: str, selector: str) -> str:
        found = re.search(rf"(?m)^{re.escape(selector)} \{{([^}}]*)\}}", css)
        assert found, selector
        return found.group(1)


    @pytest.mark.portable
    def test_a_cards_state_is_its_stripe_alone() -> None:
        """455 R11: each column's card rule is a 3px left stripe and no fill: red under Needs you,
        orange under Stalled, blue in Ready, the gate's teal-green in Landing."""
        css, _ = _page_parts()
        for column, colour in (("needs-you", "stop"), ("stalled", "stall"), ("ready", "accent"),
                               ("landing", "slot-gate")):  # fmt: skip
            rule = _rule(css, f".card.{column}")
            assert rule.strip() == f"border-left: 3px solid var(--{colour});", (column, rule)
        assert not re.search(r"\.card\.[\w-]+[^{]*\{[^}]*background: var\(--ready-bg\)", css)


    @needs_node
    def test_an_owed_deploy_stripes_as_needs_you() -> None:
        """455 R11: an owed deploy's card carries `needs-you`, so it takes that column's stripe."""
        got = _run_cards("deployCard(input)", {"change": "290-open-two", "state": "owed",
                                               "said": "run ./admin.sh 290"})  # fmt: skip
        assert got["attrs"]["class"] == "card deploy needs-you", got["attrs"]


    @pytest.mark.portable
    def test_icons_are_built_never_parsed() -> None:
        """455 R14: one SVG builder makes every SVG node by name in the SVG namespace and sets each
        attribute alone; every icon comes through `icon()` with a label; no sink is used."""
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        _, script = _page_parts()
        builder = re.search(r"^function svgEl\(tag, attrs, \.\.\.children\) \{.*?^\}$", script,
                            re.S | re.M).group(0)  # fmt: skip
        assert "document.createElementNS(SVG_NS, tag)" in builder and "setAttribute" in builder
        assert script.count("createElementNS") == 1, "only the builder makes an SVG node"
        assert 'const SVG_NS = "http://www.w3.org/2000/svg";' in script
        outside = script.replace(builder, "")
        assert outside.count("svgEl(") == len(re.findall(r"\bsvgEl\(", outside)) and re.findall(
            r"\bsvgEl\(", re.search(r"^function icon\(name, label\) \{.*?^\}$", script,
                                    re.S | re.M).group(0)), "icon() draws through it"  # fmt: skip
        calls = [m.start() for m in re.finditer(r"(?<![\w.])icon\(", script)]
        assert len(calls) > 5, calls
        for at in calls:
            if script[at - 9 : at] == "function ":
                continue
            depth, i, comma = 0, at + len("icon("), False
            while depth >= 0:
                ch = script[i]
                depth += ch in "([{"
                depth -= ch in ")]}"
                comma = comma or (ch == "," and depth == 0)
                i += 1
            assert comma, f"an icon with no label: {script[at:i]}"
        for sink in ("innerHTML", "outerHTML", "insertAdjacentHTML", "document.write", "eval(",
                     "DOMParser", "createContextualFragment"):  # fmt: skip
            assert sink not in page, sink


    @needs_node
    def test_an_icon_is_an_svg_node_with_its_label() -> None:
        """455 R14: an icon is an `svg` in the SVG namespace, `role="img"` and labelled, its shapes
        SVG nodes too."""
        got = _run_cards('icon("copy", "copy")', None)
        assert got["ns"] == "http://www.w3.org/2000/svg" and got["tag"] == "svg"
        assert (got["attrs"]["role"], got["attrs"]["aria-label"]) == ("img", "copy")
        assert [k["tag"] for k in got["kids"]] == ["rect", "path"]
        assert all(k["ns"] == got["ns"] for k in got["kids"])


    def _labels(tree) -> list[str]:
        return [n["attrs"]["aria-label"] for n in _nodes(tree, "svg")]


    def _part(tree, cls: str) -> dict:
        found = [n for n in _nodes(tree) if n["attrs"].get("class") == cls]
        assert len(found) == 1, (cls, found)
        return found[0]


    @needs_node
    def test_a_cards_size_line_spells_out_each_icon() -> None:
        """455 R15: the size line's four icons, each labelled and titled in words, `–` for what isn't
        known yet; a card built by hand shows its tier and requirements alone."""
        known = {**CARD, "tier": 2, "size": {"tier": 2, "requirements": 3, "depth": "light",
                                             "model": "opus", "effort": "high"}}  # fmt: skip
        bare = {**CARD, "size": {"tier": 1, "requirements": None, "depth": None, "model": None,
                                 "effort": None}}  # fmt: skip
        hand = {**bare, "mode": "manual", "size": {**bare["size"], "requirements": 2}}
        got = _run_cards("input.map(card)", [known, bare, hand])
        sizes = [_part(t, "size") for t in got]
        assert _labels(sizes[0]) == ["Tier 2", "3 requirements", "light review",
                                     "builder model opus, high effort"], _labels(sizes[0])
        assert _text(sizes[0]) == "T23lightopus"
        assert [p["attrs"]["title"] for p in sizes[0]["kids"]] == _labels(sizes[0])
        assert _labels(sizes[1]) == ["Tier 1", "requirements not counted yet",
                                     "review depth not known yet", "builder not started yet"]
        assert _text(sizes[1]) == "T1–––"
        assert _labels(sizes[2]) == ["Tier 1", "2 requirements"] and _text(sizes[2]) == "T12"
        meta = [n for n in _nodes(got[0]) if n["attrs"].get("class") == "meta"]
        assert all("intent" not in _text(m) and "T2" not in _text(m) for m in meta), "no documents"


    @needs_node
    def test_a_cards_foot_says_opened_run_cost_and_quiet() -> None:
        """455 R17: a factory card's foot reads `opened <age> · run <time> · $<usd>`, a hand-built
        card's `opened <age>`, and either adds `· quiet <age>`, or `· quiet` never touched; never
        `touched` or `API-equivalent`, which titles say."""
        cost = {"usd": 2.04, "duration_ms": 600000, "by_role": {}, "by_model": {}, "runs": 3,
                "unknown": 0}  # fmt: skip
        fresh = {**CARD, "opened": "2026-12-16T09:00Z", "opened_ago": 3 * 86400 + 60,
                 "run": {"elapsed": 4320}, "cost": cost, "touched_ago": 60, "quiet_ago": None}
        quiet = {**fresh, "touched_ago": 2 * 86400 + 30, "quiet_ago": 2 * 86400 + 30}
        never = {**fresh, "touched_ago": None, "quiet_ago": True}
        hand = {**fresh, "mode": "manual", "run": None, "cost": None}
        got = _run_cards("input.map(card)", [fresh, quiet, never, hand])
        feet = [_text(_part(_part(t, "foot"), "foot-end")) for t in got]
        assert feet == ["opened 3d · run 1h 12m · $2.04", "opened 3d · run 1h 12m · $2.04 · quiet 2d",
                        "opened 3d · run 1h 12m · $2.04 · quiet", "opened 3d"], feet  # fmt: skip
        texts = [_text(t) for t in got]
        assert all("touched" not in t and "API-equivalent" not in t for t in texts), texts
        titles = {n["attrs"].get("class"): n["attrs"].get("title") for n in _nodes(got[0], "span")}
        assert titles["cost"] == "$2.04 API-equivalent · 10 min", titles
        assert "approver's decision" in titles["clock"] and "last touched 1m ago" in titles["clock"]
        assert titles["opened"] == "opened 2026-12-16T09:00Z"
        quiet_titles = [n["attrs"]["title"] for n in _nodes(got[2], "span")
                        if n["attrs"].get("class") == "quiet"]  # fmt: skip
        assert quiet_titles == ["never touched"], quiet_titles


    @needs_node
    def test_a_timed_step_says_its_typical_time_and_its_basis() -> None:
        """455 R18: a timed step reads `<elapsed> · ~<typical> typical`, its basis in the title,
        `<depth>-review` when the depth's figure was used; `estimate` is gone."""
        step = {"kind": "build", "fraction": 0.5, "elapsed": 16, "typical": 14, "steps": [],
                "early": None, "basis": {"samples": 5, "tier": 2, "depth": "light", "window": 20}}
        got = _run_cards("[progressNotes(input[0]), progressNotes(input[1])]",
                         [step, {**step, "basis": {**step["basis"], "depth": None}}])  # fmt: skip
        lines = [[n for n in parts if n["attrs"].get("class") == "meta"][0] for parts in got]
        assert [_text(n) for n in lines] == ["16s · ~14s typical"] * 2
        assert [n["attrs"]["title"] for n in lines] == [
            "median of 5 Tier 2 light-review changes, last 20 closed",
            "median of 5 Tier 2 changes, last 20 closed",
        ]


    ROUND_ONE = {"round": 1, "built": True, "gate": "PASS",
                 "reviews": {"code": {"verdict": "CHANGES", "changes": 2},
                             "test": {"verdict": "PASS", "changes": 0}},
                 "verified": {"kept": 1, "dropped": 1}}  # fmt: skip


    def _track(names: tuple[str, ...], at: int, label: str | None = None) -> list[dict]:
        return [{"name": n, "state": "done" if i < at else "todo" if i > at else "current",
                 "label": label if i == at and label else n} for i, n in enumerate(names)]


    @needs_node
    def test_a_cards_rounds_are_one_block_of_rows() -> None:
        """455 R19: each build round a row, `B<n>`, its steps' states in words, the current round
        last with its live step marked; a landing's rounds follow as `L<n>`; one `→ now:` line ends
        the block; the reviews' title names each verdict; an unvouched gate reads `–`."""
        build = {"kind": "build", "round": 2, "limit": 3, "step": "review", "early": None,
                 "steps": _track(board.TRACK, 2, "reviews 1/2"), "fraction": None, "elapsed": None}
        two = {**ROUND_ONE, "round": 2, "gate": None, "reviews": {"code": {"verdict": "PASS",
                                                                           "changes": 0}},
               "verified": None}  # fmt: skip
        card_two = {**CARD, "rounds": [ROUND_ONE, two], "progress": build, "land_rounds": []}
        land = {"kind": "land", "round": 1, "limit": 3, "step": "review", "early": None,
                "steps": _track(board.LAND_TRACK, 4), "fraction": None, "elapsed": 30,
                "running": True}  # fmt: skip
        landing = {**CARD, "stage": "shipped", "rounds": [ROUND_ONE], "progress": land,
                   "land_rounds": [{"round": 1, "built": False, "gate": "FAIL", "verified": None,
                                    "reviews": {"code": {"verdict": "CHANGES", "changes": 1}}}]}
        got = _run_cards("[roundRows(input[0]), roundRows(input[1])]", [card_two, landing])
        rows = [[_text(r) for r in _nodes(g) if r["attrs"].get("class") == "round-row"] for g in got]
        assert rows[0] == ["B1✓ build✓ gate✓ reviews 2/2✓ arbitrate✓ rework",
                           "B2✓ build✓ gatenow: reviews 1/2arbitraterework"], rows[0]
        assert rows[1] == ["B1✓ build✓ gate✓ reviews 2/2✓ arbitraterework",
                           "L1gate FAILnow: reviewarbitrate"], rows[1]
        now = [[_text(n) for n in _nodes(g) if n["attrs"].get("class") == "now-line"] for g in got]
        assert now == [["→ now: reviews 1/2"], ["→ now: landing L1 · review"]], now
        cells = {_text(n): n["attrs"].get("title") for n in _nodes(got[0], "span")
                 if n["attrs"].get("class", "").startswith("step ")}  # fmt: skip
        assert cells["✓ reviews 2/2"] == "code: CHANGES 2, test: PASS"
        assert cells["now: reviews 1/2"] == "code: PASS" and cells["✓ gate"] == "gate: PASS"
        unvouched = _run_cards("roundRows(input)", {**CARD, "rounds": [{**ROUND_ONE, "gate": None}],
                                                    "progress": None, "land_rounds": []})
        assert "gate –" in _text(unvouched) and "✓ gate" not in _text(unvouched)


    @needs_node
    def test_the_drawer_shows_a_rounds_table() -> None:
        """455 R20: the drawer's rounds table: `B<n>` then `L<n>` down, the gate, each reviewer seen
        and the arbiter across, each cell its verdict; none for a run with no rounds."""
        land = {"round": 1, "built": False, "gate": "FAIL", "verified": None,
                "reviews": {"code": {"verdict": "CHANGES", "changes": 1}}}
        got = _run_cards("[roundsTable(input[0]), roundsTable(input[1])]", [
            {**CARD, "rounds": [ROUND_ONE], "land_rounds": [land]},
            {**CARD, "rounds": [], "land_rounds": []},
        ])  # fmt: skip
        assert got[1] is None
        rows = [[_text(c) for c in r["kids"]] for r in _nodes(got[0], "tr")]
        assert rows == [["round", "gate", "code", "test", "arbiter"],
                        ["B1", "PASS", "CHANGES 2", "PASS", "kept 1 · dropped 1"],
                        ["L1", "FAIL", "CHANGES 1", "–", "–"]], rows  # fmt: skip


    @needs_node
    def test_a_machine_wait_is_one_line() -> None:
        """455 R21: a card's machine wait is one line, no box: an hourglass, `#<place> · <weight>
        slots ·`, the cause's icon and the wait, the whole wait in words its title."""
        got = _run_cards("[machineWait(input[0]), machineWait(input[1])]", [
            {"place": 1, "kind": "gate", "weight": 3, "waited": 125, "cause": "memory"},
            {"place": 2, "kind": "agent", "weight": 1, "waited": 30, "cause": "odd"},
        ])  # fmt: skip
        assert got[0]["attrs"] == {"class": "machine-wait", "title":
                                   "waiting for the machine: place 1 · gate · 2m · memory pressure"}
        assert _text(got[0]) == "#1 · 3 slots ·2m"
        assert _labels(got[0]) == ["waiting for the machine", "memory pressure"]
        assert _labels(got[1]) == ["waiting for the machine", "cause unknown"]
        assert _text(got[1]) == "#2 · 1 slot ·30s"


    @needs_node
    def test_no_card_shows_the_decision_pill() -> None:
        """455 R22: a READY or ESCALATE card at `test` shows no decision badge; the drawer's head
        still says the word."""
        cards = [{**CARD, "stage": "test", "column": "ready", "decision": "READY"},
                 {**CARD, "stage": "test", "column": "needs-you", "decision": "ESCALATE"}]
        got = _run_cards("input.map(card)", cards)
        badges = [_text(n) for t in got for n in _nodes(t, "span")
                  if n["attrs"].get("class", "").startswith("badge")]  # fmt: skip
        assert badges == ["factory", "factory"], badges
        assert all("READY" not in _text(t) and "ESCALATE" not in _text(t) for t in got)
        _, script = _page_parts()
        card = re.search(r"function card\(c\) \{(.*?)\n\}", script, re.S).group(1)
        assert "decisionWord" not in card
        meta = re.search(r"function drawerMeta\(c\) \{(.*?)\n\}", script, re.S).group(1)
        assert "decisionWord(c)" in meta


    SEED_ROWS = [
        {"id": "2026-11-02-1", "kind": "bug", "severity": "high", "title": "Drafts lose their title",
         "theme": "drafts", "age_days": 3, "issues": [], "after": [], "group": "ready",
         "command": "/sdlc:intent 2026-11-02-1"},
        {"id": "2026-11-05-1", "kind": "bug", "severity": None, "title": "Saving twice",
         "theme": "drafts", "age_days": 1, "issues": [], "after": [], "group": "decide",
         "command": "/sdlc:intent 2026-11-05-1"},
        {"id": "2026-11-01-1", "kind": "idea", "title": "Reopen saved drafts", "theme": "drafts",
         "age_days": 5, "issues": [], "after": [], "group": "ready",
         "command": "/sdlc:intent 2026-11-01-1"},
        {"id": "2026-11-04-1", "kind": "nit", "cost": "S", "title": "Name the draft helper",
         "theme": "drafts", "age_days": 2, "issues": [], "after": [], "group": "ready",
         "command": "/sdlc:intent pay down the [drafts] nits"},
    ]  # fmt: skip
    WAITING_ROW = {"id": "2026-11-03-1", "kind": "bug", "severity": "low", "title": "Document it",
                   "age_days": 4, "issues": [], "after": ["Reopen saved drafts"]}  # fmt: skip


    @needs_node
    def test_a_seed_row_leads_with_its_kind() -> None:
        """455 R25: a register row leads with a tinted kind pill and its icon, a bug's severity beside
        its word; the id follows, muted; the meta line no longer says `severity`."""
        got = _run_cards("[...input.map((r) => seedRow(r, null))]", [*SEED_ROWS, WAITING_ROW])
        pills = [_part(t, f"kind {r['kind']}") for t, r in zip(got, [*SEED_ROWS, WAITING_ROW])]
        assert [_text(p) for p in pills] == ["bug · high", "bug", "idea", "nit", "bug · low"]
        assert [_labels(p) for p in pills] == [["bug"], ["bug"], ["idea"], ["nit"], ["bug"]]
        assert [n["attrs"]["class"] for n in got[0]["kids"][:3]] == ["kind bug", "seed-id"] or (
            got[0]["kids"][0]["attrs"]["class"] == "kind bug"
        )  # fmt: skip
        assert _text(_part(got[0], "seed-id")) == "2026-11-02-1"
        assert all("severity" not in _text(t) for t in got), [_text(t) for t in got]
        assert "cost S" in _text(got[3])


    @needs_node
    def test_every_ready_row_has_one_copy_button() -> None:
        """455 R27: each row's command, and the Next up box's, is marked as one and followed by one
        copy button, labelled `Copy command`, an icon its only content; a waiting row has none."""
        reg = {"groups": [{"theme": "drafts", "items": SEED_ROWS, "command": None,
                           "waiting": [WAITING_ROW]}], "next": SEED_ROWS[0]}  # fmt: skip
        got = _run_cards("seedsView(input)", reg)
        buttons = [n for n in _nodes(got, "button") if n["attrs"].get("class") == "copy"]
        assert len(buttons) == len(SEED_ROWS) + 1, len(buttons)
        for b in buttons:
            assert (b["attrs"]["aria-label"], b["attrs"]["title"]) == ("Copy command", "Copy command")
            assert [k["tag"] for k in b["kids"]] == ["svg"] and _text(b) == "", b
        commands = sorted(b["attrs"]["data-copy"] for b in buttons)
        assert commands == sorted([r["command"] for r in SEED_ROWS] + [SEED_ROWS[0]["command"]])
        rows = [n for n in _nodes(got, "li") if "seed-row" in n["attrs"].get("class", "")]
        waiting = [r for r in rows if "2026-11-03-1" in _text(r)]
        assert waiting and not _nodes(waiting[0], "button"), "a waiting row has nothing to copy"
        cmds = [n for n in _nodes(got, "div") if n["attrs"].get("class") == "next cmd"]
        assert len(cmds) == len(buttons) and all(_nodes(c, "code") for c in cmds)


    @needs_node
    def test_a_theme_heading_counts_what_the_filter_shows() -> None:
        """455 R28: each theme's heading shows, muted, how many of its seeds the filter in force
        shows, and the count follows the filter."""
        reg = {"groups": [{"theme": "drafts", "items": SEED_ROWS, "command": None, "waiting": []}],
               "next": None}  # fmt: skip
        got = _run_cards("[seedsView(input), (seedFilter = 'ready', seedsView(input)), "
                         "(seedFilter = 'decide', seedsView(input))]", reg)  # fmt: skip
        heads = [[(_text(h4), _part(h4, "n")) for h4 in _nodes(view, "h4")] for view in got]
        assert [[t for t, _ in hs] for hs in heads] == [["drafts 4"], ["drafts 3"], ["drafts 1"]]
        assert heads[1][0][1]["attrs"]["title"] == "3 shown"


    def _luminance(colour: str) -> float:
        channels = [int(colour[i : i + 2], 16) / 255 for i in (1, 3, 5)]
        lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
        return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


    def _contrast(a: str, b: str) -> float:
        hi, lo = sorted((_luminance(a), _luminance(b)), reverse=True)
        return (hi + 0.05) / (lo + 0.05)


    @pytest.mark.portable
    def test_the_new_colours_meet_contrast() -> None:
        """455 R29: in light, the system's dark and the chosen dark, each kind pill's text on its tint
        meets 4.5:1 and each stripe colour 3:1 against `--panel` (WCAG's ratio)."""
        css, _ = _page_parts()
        blocks = [
            re.search(r"(?m)^:root \{(.*?)\}", css, re.S).group(1),
            re.search(r':root:not\(\[data-theme="light"\]\) \{(.*?)\}', css, re.S).group(1),
            re.search(r':root\[data-theme="dark"\] \{(.*?)\}', css, re.S).group(1),
        ]
        for block in blocks:
            props = dict(re.findall(r"--([\w-]+):\s*(#[0-9a-fA-F]{6})", block))
            for kind in ("bug", "idea", "nit"):
                ratio = _contrast(props[f"kind-{kind}"], props[f"kind-{kind}-bg"])
                assert ratio >= 4.5, (kind, ratio)
            for stripe in ("stop", "stall", "accent", "slot-gate"):
                ratio = _contrast(props[stripe], props["panel"])
                assert ratio >= 3, (stripe, ratio)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "subtitle_names_no or never_breaks_a_word or ends_with_its_wait or stripe_alone or stripes_as_needs or built_never_parsed or svg_node_with or size_line_spells or foot_says or typical_time_and_its_basis or one_block_of_rows or rounds_table or machine_wait_is_one or decision_pill or leads_with_its_kind or one_copy_button or theme_heading_counts or meet_contrast" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -40
Exit: 0
Output:
    E       AssertionError: ['never touched', 'never touched']
    E       assert ['never touch...ever touched'] == ['never touched']
    E
    E         Left contains one more item: 'never touched'
    E         Use -v to get more diff
    E       AssertionError: assert ('code: PASS' == 'code: PASS'
    E
    E           code: PASS and 'gate: no vouched record' == 'gate: PASS'
    E
    E         - gate: PASS
    E         + gate: no vouched record)
    E       TypeError: string indices must be integers, not 'str'
    FAILED tests/test_board.py::test_a_cards_foot_says_opened_run_cost_and_quiet
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows - Asser...
    FAILED tests/test_board.py::test_a_seed_row_leads_with_its_kind - TypeError: ...
    3 failed, 15 passed, 553 deselected in 1.67s

### Call 87

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()

    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (s.count(old), old)
        s = s.replace(old, new)

    rep('''    quiet_titles = [n["attrs"]["title"] for n in _nodes(got[2], "span")
                        if n["attrs"].get("class") == "quiet"]  # fmt: skip''',
    '''    quiet_titles = [n["attrs"]["title"] for n in _nodes(_part(got[2], "foot"), "span")
                        if n["attrs"].get("class") == "quiet"]  # fmt: skip''')
    rep('''    cells = {_text(n): n["attrs"].get("title") for n in _nodes(got[0], "span")
                 if n["attrs"].get("class", "").startswith("step ")}  # fmt: skip
        assert cells["✓ reviews 2/2"] == "code: CHANGES 2, test: PASS"
        assert cells["now: reviews 1/2"] == "code: PASS" and cells["✓ gate"] == "gate: PASS"''',
    '''    cells = [(_text(n), n["attrs"].get("title")) for n in _nodes(got[0], "span")
                 if n["attrs"].get("class", "").startswith("step ")]  # fmt: skip
        assert ("✓ reviews 2/2", "code: CHANGES 2, test: PASS") in cells
        assert ("now: reviews 1/2", "code: PASS") in cells
        assert [t for t in cells if t[0] == "✓ gate"] == [("✓ gate", "gate: PASS"),
                                                          ("✓ gate", "gate: no vouched record")]''')
    rep('''    assert [n["attrs"]["class"] for n in got[0]["kids"][:3]] == ["kind bug", "seed-id"] or (
            got[0]["kids"][0]["attrs"]["class"] == "kind bug"
        )  # fmt: skip
    ''', '''    assert _text(got[0]).startswith("bug · high 2026-11-02-1 Drafts lose their title"), _text(got[0])
    ''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "foot_says or one_block_of_rows or leads_with_its_kind" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -20
Exit: 0
Output:
    3 passed, 568 deselected in 0.75s

### Call 88

Command:
    mkdir -p /tmp/455-red && cp scripts/board.html /tmp/455-red/board.html.mine && git show HEAD:scripts/board.html > scripts/board.html && uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "subtitle_names_no or never_breaks_a_word or ends_with_its_wait or stripe_alone or stripes_as_needs or built_never_parsed or svg_node_with or size_line_spells or foot_says or typical_time_and_its_basis or one_block_of_rows or rounds_table or machine_wait_is_one or decision_pill or leads_with_its_kind or one_copy_button or theme_heading_counts or meet_contrast or empty_column_says or lead_at_every_width or cpu_only_when_read or shipping_only_from" 2>&1 | grep -E "passed|failed" ; cp /tmp/455-red/board.html.mine scripts/board.html && cmp scripts/board.html /tmp/455-red/board.html.mine && echo restored
Exit: 0
Output:
    22 failed, 549 deselected in 14.64s
    restored

### Call 89

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -20
Exit: 0
Output:
    503 passed, 68 skipped in 101.29s (0:01:41)

### Call 90

Command:
    grep -n "skipif\|pytest.skip(" tests/test_board.py | head; grep -n "addopts\|markers\|-m " pyproject.toml | head
Exit: 0
Output:
    1638:        pytest.skip(f"{high[0]} and {low[0]} set different stages")
    1641:        pytest.skip(f"{high[0]} and {low[0]} are two readings of one record")
    1915:@pytest.mark.skipif(
    2377:needs_node = pytest.mark.skipif(
    4072:@pytest.mark.skipif(os.name == "nt", reason="the flock path; Windows unlocks its byte")
    38:markers = [

### Call 91

Command:
    uv run --group dev pytest -q -rs tests/test_board_browser.py::test_the_header_reads_in_order 2>&1 | grep -E "^E  |SKIP|passed|failed" | head
Exit: 0
Output:
    E       assert 0 == 1
    E        +  where 0 = count()
    E        +    where count = <Locator frame=<Frame name= url='http://127.0.0.1:58442/'> selector='internal:role=button[name="4 open seeds"i]'>.count
    E        +      where <Locator frame=<Frame name= url='http://127.0.0.1:58442/'> selector='internal:role=button[name="4 open seeds"i]'> = get_by_role('button', name='4 open seeds')
    E        +        where get_by_role = <Page url='http://127.0.0.1:58442/'>.get_by_role
    1 failed in 8.73s

### Call 92

Command:
    cd tests/fixtures/board/changes && for d in [0-9]*/; do printf "%s %s %s\n" "$d" "$(grep -m1 '^stage:' $d/intent.md)" "$(ls $d/runs 2>/dev/null | tr '\n' ' ')"; done
Exit: 0
Output:
    001-draft-labels/ stage: plan
    002-draft-history/ stage: design
    003-draft-export/ stage: build
    004-draft-search/ stage: build
    005-draft-sharing/ stage: build builder.sessions step.md
    006-draft-purge/ stage: build builder.sessions stopped.md
    007-draft-tags/ stage: build builder.sessions
    008-draft-import/ stage: test builder.sessions
    009-draft-merge/ stage: test builder.sessions costs.jsonl
    010-draft-archive/ stage: dropped builder.sessions
    011-draft-preview/ stage: build builder.sessions
    012-draft-publish/ stage: shipped builder.sessions land-step.md
    013-draft-rename/ stage: build builder.sessions step.md stopped.md
    014-draft-notify/ stage: build builder.sessions step.md
    015-draft-filters/ stage: plan spec-writer.sessions
    016-draft-folders/ stage: plan costs.jsonl spec-draft.md spec-writer.sessions
    017-draft-sort/ stage: build builder.sessions owed.md
    018-draft-undo/ stage: plan held.md

### Call 93

Command:
    cd <path-to-clone>/.claude/worktrees/455-board-reads-at-a-glance && cat tests/fixtures/board/changes/005-draft-sharing/runs/step.md && grep -n "005-draft-sharing\|005" tests/test_board.py | sed -n 1,10p | grep -i fixture; grep -n "005-draft-sharing" tests/test_board_browser.py tests/test_board.py | head
Exit: 0
Output:
    STEP: review
    ROUND: 1
    LIMIT: 2
    REVIEWERS: code, test

### Call 94

Command:
    printf '%s\n' '{"session": "fixture-builder-1", "role": "builder", "model": "opus", "effort": "high", "model_from": "config"}' > tests/fixtures/board/changes/005-draft-sharing/runs/session-start.jsonl && printf 'DEPTH: light\n' >> tests/fixtures/board/changes/005-draft-sharing/runs/step.md && cat tests/fixtures/board/changes/005-draft-sharing/runs/step.md && sed -n 92,152p tests/test_board_browser.py | head -30
Exit: 0
Output:
        card.click()
        assert page.evaluate("() => document.activeElement.id") == "d-close"

        # Once round the drawer and past its last node: focus never leaves it.
        for _ in range(page.evaluate(FOCUSABLE) + 1):
            page.keyboard.press("Tab")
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

### Call 95

Command:
    python3 - <<'EOF'
    import re
    from pathlib import Path
    p = Path("tests/test_board_browser.py")
    s = p.read_text()

    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (s.count(old), old)
        s = s.replace(old, new)

    def replace_func(name, new):
        global s
        m = re.search(rf"((?:@[^\n]*\n)*)def {name}\(.*?(?=\n\n\n|\Z)", s, re.S)
        assert m, name
        s = s[: m.start()] + new.rstrip("\n") + s[m.end():]

    # The register's count: what can start now (455 R2), the waiting idea left out.
    rep('''    assert count.get_attribute("aria-label") == "4 open seeds"''',
        '''    # 455 R2: what can start now, the waiting idea left out.
        assert count.get_attribute("aria-label") == "3 open seeds"''')
    rep('''    assert "2026-11-02-1" in marked.inner_text() and "severity high" in marked.inner_text()''',
        '''    # 455 R25: the row leads with its kind, a bug's severity beside it.
        assert "2026-11-02-1" in marked.inner_text() and "bug · high" in marked.inner_text()''')
    # The machine wait: one line, its words in the title (455 R21); the meter labelled (R5).
    rep('''        line = page.locator('.card[data-change="001-draft-labels"] .machine-wait')
            line.wait_for()
            assert re.fullmatch(
                r"waiting for the machine: place 1 · gate · .+ · memory pressure", line.inner_text()
            ), line.inner_text()
            assert page.locator(".machine-wait").count() == 1
            strip = page.locator("#gate-queue")
            assert re.search(r"\\d+ of \\d+ slots in use", strip.inner_text()), strip.inner_text()
            assert "memory pressure" in strip.inner_text()''',
    '''        line = page.locator('.card[data-change="001-draft-labels"] .machine-wait')
            line.wait_for()
            # 455 R21: one line, its icons labelled, the whole wait in words its title.
            assert re.fullmatch(
                r"waiting for the machine: place 1 · gate · .+ · memory pressure",
                line.get_attribute("title"),
            ), line.get_attribute("title")
            assert re.fullmatch(r"#1 · 3 slots ·\\s*\\S+", line.inner_text()), line.inner_text()
            labels = line.locator("svg").evaluate_all("(ns) => ns.map((n) => n.getAttribute('aria-label'))")
            assert labels == ["waiting for the machine", "memory pressure"], labels
            assert page.locator(".machine-wait").count() == 1
            strip = page.locator("#gate-queue")
            meter = strip.locator(".meter")
            assert re.fullmatch(r"\\d+ of \\d+ slots used", meter.get_attribute("aria-label"))
            assert "slots in use" not in strip.inner_text()
            assert "memory pressure" in strip.inner_text()''')
    rep('''LINKS = """() => [...document.querySelectorAll('#states a')]
      .map((a) => [a.textContent, a.getAttribute('href')])"""''', '''LINKS = """() => [...document.querySelectorAll('#states a')]
      .map((a) => [a.textContent, a.getAttribute('href')])"""
    # 455 R10: Needs you and Stalled share the attention band.
    ANCHORS = ["needs-you", "needs-you", "planned", "designing", "building", "ready", "landing"]''')
    rep('''    assert kids == ["seeds", "where", "states", "collapse-all", "theme"], kids
        assert page.get_by_role("button", name="4 open seeds").count() == 1
        assert page.locator("#seeds").inner_text().split() == ["Seeds", "4"]
        open_count = sum(c["stage"] not in ("shipped", "dropped") for c in st["changes"])
        assert page.locator("#totals").inner_text() == f"{open_count} open · base main"
        counts = _counts(st)
        want = [
            [f"{label} {counts[key]}", f"#col-{key}"] for label, key in zip(ORDER, KEYS, strict=True)
        ]''', '''    assert kids == ["seeds", "where", "states", "collapse-all", "theme"], kids
        assert page.get_by_role("button", name="3 open seeds").count() == 1
        assert page.locator("#seeds").inner_text().split() == ["Seeds", "3"]
        open_count = sum(c["stage"] not in ("shipped", "dropped") for c in st["changes"])
        # 455 R3: the open count alone, never the base branch.
        assert page.locator("#totals").inner_text() == f"{open_count} open"
        counts = _counts(st)
        want = [
            [f"{label} {counts[key]}", f"#col-{anchor}"]
            for label, key, anchor in zip(ORDER, KEYS, ANCHORS, strict=True)
        ]''')
    rep('''    """450 R5: the header's Seeds button first, named by its count; the repo over its open count
        and base; a link per state, Needs you first, each with its column's count and its anchor;
        then the collapse and theme switches."""''', '''    """450 R5, 455 R3, R10: the header's Seeds button first, named by its count; the repo over its
        open count; a link per state, Needs you first, each with its column's count and its anchor,
        Needs you's and Stalled's the attention band; then the collapse and theme switches."""''')

    replace_func("test_the_attention_band_leads_the_flow", '''@pytest.mark.browser
    def test_the_attention_band_leads_the_flow(board_url, chromium) -> None:
        """450 R6, 455 R10, R11: at a desktop's width and a phone's, one attention section leads the
        board, headed by both counts, its one gallery the Needs you cards and then the Stalled ones,
        each told by its stripe; then a divider counting the flow, then the flow's five columns, in
        one row on the desktop."""
        root, url = board_url
        flow_keys = KEYS[2:]
        for width in (1280, 600):
            page = chromium.new_page(viewport={"width": width, "height": 900})
            st = _loaded(page, url)
            sections = page.evaluate(SECTIONS)
            assert sections == [["Needs you and Stalled", "col-needs-you"]] + [
                [label, f"col-{key}"] for label, key in zip(ORDER[2:], flow_keys, strict=True)
            ], sections
            counts = _counts(st)
            band = page.locator("#col-needs-you")
            needing = counts["needs-you"] + len(st["deploys"])
            assert band.locator("h2").inner_text() == (
                f"Needs you {needing} · Stalled {counts['stalled']}"
            )  # fmt: skip
            classes = band.locator(".cards > *").evaluate_all(
                "(ns) => ns.map((n) => (n.querySelector('.card') || n).className)"
            )
            assert classes == sorted(classes, key=lambda c: "stalled" in c), "Needs you, then Stalled"
            assert sum("stalled" in c for c in classes) == counts["stalled"], classes
            stripes = band.locator(".card").evaluate_all(
                "(ns) => ns.map((n) => [getComputedStyle(n).borderLeftWidth, "
                "getComputedStyle(n).backgroundColor === getComputedStyle(document.body.querySelector("
                "'.flow .card') || n).backgroundColor])"
            )
            assert all(w == "3px" for w, _ in stripes), stripes
            flow = sum(n for key, n in counts.items() if key not in ("needs-you", "stalled"))
            assert page.locator("#board .divider").inner_text().upper() == f"WORKFLOW · {flow} IN FLOW"
            boxes = {key: page.locator(f"#col-{key}").bounding_box() for key in flow_keys}
            assert all(boxes[key]["y"] > band.bounding_box()["y"] for key in flow_keys)
            if width == 1280:
                tops = {boxes[key]["y"] for key in flow_keys}
                assert len(tops) == 1, f"the flow in one row: {tops}"
            page.close()


    @pytest.mark.browser
    def test_an_empty_attention_band_is_one_quiet_line(board_url, chromium) -> None:
        """455 R10, R13: with nothing needing the person and nothing stalled, the band is its heading
        alone, `quiet`; an empty flow column shows its dashed-card icon, labelled, and no sentence."""
        _, url = board_url
        page = chromium.new_page(viewport={"width": 1280, "height": 900})
        _loaded(page, url)
        seen = page.evaluate("""() => fetch('/state.json').then((r) => r.json()).then((st) => {
          st.deploys = [];
          st.changes = st.changes.filter((c) => c.column !== "needs-you" && c.column !== "stalled"
            && c.column !== "planned");
          render(st);
          const band = document.getElementById("col-needs-you");
          const empty = document.querySelector("#col-planned .empty svg");
          return [band.className, band.textContent, band.children.length,
                  empty && empty.getAttribute("aria-label"),
                  document.getElementById("col-planned").textContent];
        })""")
        assert seen[:3] == ["col needs-you attention quiet", "Needs you 0 · Stalled 0", 1], seen
        assert seen[3] == "empty" and "nothing waiting here" not in seen[4], seen''')

    rep('''    assert re.search(r"\\d+ of \\d+ slots in use", strip.inner_text()), strip.inner_text()
        row = strip.locator(".m-part", has_text="Waiting on others").locator("li")
        assert row.count() == 1 and row.inner_text().split() == ["018", "waits", "on", "005", "held"]''',
    '''    # 455 R4: the heading line's memory word; R7: how long the held change has waited.
        assert "mem " in strip.locator(".m-headline").inner_text(), strip.inner_text()
        row = strip.locator(".m-part", has_text="Waiting on others").locator("li")
        words = row.inner_text().split()
        assert row.count() == 1 and words[:5] == ["018", "waits", "on", "005", "held"], words
        assert row.locator(".waited").get_attribute("title") == "waiting since it was held"''')
    rep('''    """450 R7: the Machine strip is one row of the pool, the gate queue and, for the fixture's held
        change, a Waiting on others row naming what it waits on and why."""''', '''    """450 R7, 455 R7: the Machine strip is one row of the pool, the gate queue and, for the
        fixture's held change, a Waiting on others row naming what it waits on, why, and since its
        hold."""''')
    # Copy: feedback to the label and the live region, the icon kept (455 R27).
    rep('''    """The register drawer's Next up Copy button, clicked in a context granted `permissions` and
        running `init` before the page: its text once it no longer says `Copy`, what the clipboard
        then holds (`None` unless it said `Copied`), and the next seed's command it copies."""''',
    '''    """The register drawer's Next up copy button, clicked in a context granted `permissions` and
        running `init` before the page: its label once it no longer says `Copy command`, what the
        clipboard then holds (`None` unless it said `Copied`), and the next seed's command it copies.
        455 R27: the live region says the same, and the button keeps its icon."""''')
    rep('''    button = page.locator("#d-doc .next-box button.copy")
        assert button.inner_text() == "Copy"
        button.click()
        page.wait_for_function("() => document.querySelector('.next-box .copy').textContent !== 'Copy'")
        said = button.inner_text()''', '''    button = page.locator("#d-doc .next-box button.copy")
        assert button.get_attribute("aria-label") == "Copy command" and button.inner_text() == ""
        button.click()
        page.wait_for_function(
            "() => document.querySelector('.next-box .copy').getAttribute('aria-label') !== 'Copy command'"
        )
        said = button.get_attribute("aria-label")
        assert button.get_attribute("title") == said
        assert page.locator("#d-live").inner_text() == said
        assert button.locator("svg").count() == 1, "the icon stays"''')
    rep('''    """450 R10: with the clipboard granted, Copy puts the next seed's command on it and says
        `Copied`, never `Copy failed`."""''', '''    """450 R10, 455 R27: with the clipboard granted, the copy button puts the next seed's command
        on it and says `Copied`, never `Copy failed`."""''')
    rep('''    """450 R10: a clipboard that rejects the write makes Copy say `Copy failed`, never
        `Copied`."""''', '''    """450 R10, 455 R27: a clipboard that rejects the write makes the copy button say `Copy
        failed`, never `Copied`."""''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_board_browser.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -30
Exit: 0
Output:
    E           playwright._impl._errors.Error: Page.evaluate: ReferenceError: progressRow is not defined
    E               at eval (eval at evaluate (:370:30), <anonymous>:3:31)
    E               at UtilityScript.evaluate (<anonymous>:377:18)
    E               at UtilityScript.<anonymous> (<anonymous>:1:44)
    E           AssertionError: assert 'NEEDS YOU 4 · STALLED 1' == 'Needs you 4 · Stalled 1'
    E
    E             - Needs you 4 · Stalled 1
    E             + NEEDS YOU 4 · STALLED 1
    E           AssertionError: ('ready', [])
    E           assert [] == ['2026-11-02-...2026-11-04-1']
    E
    E             Right contains 2 more items, first extra item: '2026-11-02-1'
    E             Use -v to get more diff
    FAILED tests/test_board_browser.py::test_a_stop_early_is_a_state_line_and_folds
    FAILED tests/test_board_browser.py::test_the_attention_band_leads_the_flow - ...
    FAILED tests/test_board_browser.py::test_the_seeds_drawer_filters_from_the_left
    3 failed, 15 passed in 85.64s (0:01:25)

### Call 96

Command:
    grep -n "def test_a_stop_early_is_a_state_line_and_folds" -A32 tests/test_board_browser.py; grep -n "def test_the_seeds_drawer_filters_from_the_left" -A40 tests/test_board_browser.py
Exit: 0
Output:
    585-
    586-    page.locator('[data-filter="decide"]').click()
    587-    old = page.locator('[data-filter="decide"]').element_handle()
    588-    name = "006-draft-purge"
    589-    folder = next(root.glob(f".claude/worktrees/{name}/.sdlc/work/{name}"))
    590-    (folder / "notes.md").write_text("# Notes\n", encoding="utf-8", newline="\n")
    591-    page.wait_for_function("(el) => !el.isConnected", arg=old)
    592-    assert page.locator('[data-filter="decide"]').get_attribute("aria-pressed") == "true"
    593-
    594-    box = page.locator("#d-doc .next-box")
    595-    assert st["register"]["next"]["command"] in box.inner_text()
    596-    assert box.locator("button.copy").inner_text() == "Copy"
    597-
    598-
    599-# A rejecting `writeText`, set before the board's own script reads `navigator.clipboard`.
    600-REJECT_COPY = (
    601-    "navigator.clipboard.writeText = () => Promise.reject(new DOMException('denied', "
    602-    "'NotAllowedError'));"
    603-)
    604-

### Call 97

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board_browser.py")
    s = p.read_text()

    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (s.count(old), old)
        s = s.replace(old, new)

    rep('''    one = """() => progressRow({kind: "build", steps: [], round: 2, limit: 3, fraction: null,
          elapsed: null, early: {stuck: [], untestable: ["R1: judged by eye"]}})
          .querySelector('.state').textContent"""''', '''    one = """() => progressNotes({kind: "build", steps: [], round: 2, limit: 3, fraction: null,
          elapsed: null, early: {stuck: [], untestable: ["R1: judged by eye"]}})
          .find((n) => n.className === "state").textContent"""''')
    rep('''        assert band.locator("h2").inner_text() == (''', '''        assert band.locator("h2").text_content() == (''')
    rep('''        got = page.locator("#d-doc .seed-group .seed-row .num").all_inner_texts()''',
        '''        got = page.locator("#d-doc .seed-group .seed-row .seed-id").all_inner_texts()''')
    rep('''    assert box.locator("button.copy").inner_text() == "Copy"''',
        '''    assert box.locator("button.copy").get_attribute("aria-label") == "Copy command"''')
    rep('''    pill chosen holds across a poll; Next up is boxed with a Copy button."""''',
        '''    pill chosen holds across a poll; Next up is boxed with a copy button."""''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_board_browser.py::test_a_stop_early_is_a_state_line_and_folds tests/test_board_browser.py::test_the_attention_band_leads_the_flow tests/test_board_browser.py::test_the_seeds_drawer_filters_from_the_left 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -20
Exit: 0
Output:
    3 passed in 17.56s

### Call 98

Command:
    cat >> tests/test_board_browser.py <<'EOF'


    @pytest.mark.browser
    def test_a_cards_size_line_names_its_builder(board_url, chromium) -> None:
        """455 R15, R16: the fixture's building run shows its tier, review depth and the builder's
        model from its session's start row, each icon labelled in words."""
        _, url = board_url
        page = chromium.new_page(viewport={"width": 1280, "height": 900})
        _loaded(page, url)
        size = page.locator('.card[data-change="005-draft-sharing"] .size')
        labels = size.locator("svg").evaluate_all("(ns) => ns.map((n) => n.getAttribute('aria-label'))")
        assert labels[0] == "Tier 1" or labels[0].startswith("Tier "), labels
        assert labels[2:] == ["light review", "builder model opus, high effort"], labels
        assert "opus" in size.inner_text() and "light" in size.inner_text()
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_board_browser.py::test_a_cards_size_line_names_its_builder 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    1 passed in 5.89s

### Call 99

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_gate_queue.py")
    s = p.read_text()
    old = '''    strip = line.removeprefix("■ Machine: ") + " · memory: no pressure at …"
        assert f"\\n{strip}\\n" in page, "the board's strip says what status does, then memory"
    '''
    new = '''    # 455 R30: the board's strip is words at a glance, quoted as the page builds them.
        assert "slots in use (agent 1); slots by measured fit 1, by fixed weight 0 · memory" not in page
        board = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        flat_page = " ".join(page.split())
        for quoted, built in (
            ("`Machine cpu 11.7/10 mem ok`", ("\\"Machine\\"", "` cpu ${r.load.toFixed(1)}/${r.cores}`",
                                              "` mem ${mem}`", '"pressure" : "ok"')),
            ("`mem pressure`", ('"pressure" : "ok"',)),
            ("`mem –`", ('? "–"',)),
            ("`8 of 10 slots used`", ("`${m.used} of ${m.slots} slots used`",)),
            ("`gate 7`", ("`${k} ${n}`",)),
            ("`1. 003 gate · memory pressure · waited 2m`", ("`${i + 1}.`", "`waited ${dur(g.waited)}`")),
        ):  # fmt: skip
            assert quoted in flat_page, quoted
            for piece in built:
                assert piece in board, piece
    '''
    assert s.count(old) == 1
    p.write_text(s.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       assert 'slots in us...t 0 · memory' not in "# How the f...sn't book.\n"
    E
    E         'slots in use (agen...d weight 0 · memory' is contained here:
    E           t

### Call 100

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/MACHINE.md")
    s = p.read_text()
    start = s.index("**The board's Machine strip**")
    end = s.index("**`sdlc.py status`** prints the same two things")
    new = '''**The board's Machine strip** (from `machine_use()` and `gate_queue()` in `scripts/sdlc.py`,
    drawn by `scripts/board.html`) is one row under the page's header, in three parts. The first,
    Machine, opens with a heading line like:

    ```text
    Machine cpu 11.7/10 mem ok
    ```

    - `cpu 11.7/10` is the last reading's load average against the cores, shown only when the
      reading holds both, in the wait colour while the load is above the cores. A step admitted by
      measured fit reads the CPU, as it entered or as its last wait for cores decided; one admitted by
      its fixed weight, or on Windows, reads none, and with either figure missing the strip shows no
      `cpu` text at all, never a stand-in.
    - `mem ok` or `mem pressure` is the last memory reading a waiting step took, `mem –` before the
      first. Hovering either word gives when the reading was taken, and `stalled` when it marks it.

    Under it is a meter of the pool's slots, one cell a slot, each booked cell coloured by the kind
    of step holding it. Assistive tech reads it as `8 of 10 slots used`: **booked** slots, the
    weights of the live holds, not the CPU in use, so a machine can be fully busy with one slot
    booked (see the worked cases). Hovering it gives the same slots by how each step was admitted
    (`slots by measured fit 0, by fixed weight 8`). Under the meter, a thin bar fills to the load
    against the cores, capped at full, only when the reading holds both; and a legend names each kind
    holding slots in its meter colour, `gate 7`, `agent 1`.

    The second part, `Gate queue · N`, has one line per waiting step, in the order freed slots go to
    them: its place, its change's number, its kind, why it waits and how long it has waited, like
    `1. 003 gate · memory pressure · waited 2m`. Its weight, level, the open changes waiting on it
    and the change's folder name are on the row's hover. With nothing waiting it says so. A waiting
    change's card shows the same on one line, an hourglass, `#1 · 3 slots ·`, the cause's icon and the
    wait, with `waiting for the machine: place … · … · … · <cause>` on its hover.

    The third part, `Waiting on others · N`, is there only while a change waits on another: one row
    per such change, `018 waits on 005`, and `held` when its build is held until those land, then how
    long it has waited, since its hold, else since it was opened (in days, from a `created:` date).
    Its next step is on the row's hover.

    '''
    s = s[:start] + new + s[end:]
    s = s.replace("**Free slots, and nothing starts.** The strip says `1 of 10 slots in use`, and six agent commands",
                  "**Free slots, and nothing starts.** The strip's meter shows one slot booked, and six agent commands")
    p.write_text(s)
    EOF
    grep -n "slots in use" plugins/factory/MACHINE.md; uv run --group dev pytest -q tests/test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    137:■ Machine: 1 of 10 slots in use (agent 1); slots by measured fit 1, by fixed weight 0
    E           AssertionError: `Machine cpu 11.7/10 mem ok`
    E           assert '`Machine cpu 11.7/10 mem ok`' in "# How the factory shares the machine This page explains how parallel changes share one machine, for someone new to th...ints to a pool that could be larger. Long `cores busy` waits with
    1 failed in 2.18s

### Call 101

Command:
    grep -n "def test_the_machine_doc_quotes_what_the_code_prints" -A45 tests/test_gate_queue.py
Exit: 0
Output:
    999-        ("`mem –`", ('? "–"',)),
    1000-        ("`8 of 10 slots used`", ("`${m.used} of ${m.slots} slots used`",)),
    1001-        ("`gate 7`", ("`${k} ${n}`",)),
    1002-        ("`1. 003 gate · memory pressure · waited 2m`", ("`${i + 1}.`", "`waited ${dur(g.waited)}`")),
    1003-    ):  # fmt: skip
    1004-        assert quoted in flat_page, quoted
    1005-        for piece in built:
    1006-            assert piece in board, piece
    1007-    gate = f"waiting for {factory._slots_text('gate', 7)} ({factory._use_text('gate', [0], 10, 1)})"
    1008-    free = list(range(6))  # the agents' room, 6 to 9, full: 4 of the pool in use
    1009-    agent = (
    1010-        f"waiting for {factory._slots_text('agent', 1)} ({factory._use_text('agent', free, 10, 1)})"
    1011-    )
    1012-    place = factory._place_line(
    1013-        "NNN-slug", 1, {"effective": "normal", "dependents": 1}, 40.0,
    1014-        factory._slots_text("agent", 1),
    1015-    )  # fmt: skip
    1016-    room = factory.ROOM_LINE.format(change="NNN-slug", what=factory.ROOM_WHAT[0], waited="301.4")
    1017-    memory = "waiting for memory (the machine reports memory pressure)"
    1018-    source = (ROOT / "plugins" / "factory" / "scripts" / "factory.py").read_text(encoding="utf-8")

### Call 102

Command:
    grep -n 'board.html\|"Machine"\|slots used\|`${k} ${n}`\|waited ${dur\|`${i + 1}.`' scripts/board.html | head; grep -n "MACHINE.md" -r tests | head
Exit: 0
Output:
    454:<div id="gate-queue" class="strip" role="region" aria-label="Machine" hidden></div>
    1194:// by the slots used, its title the split by how each was admitted (366 R13); a CPU-load bar only
    1210:    h("div", { class: "m-headline" }, h("h2", { class: "m-head" }, "Machine"),
    1213:    h("div", { class: "meter", role: "img", "aria-label": `${m.used} of ${m.slots} slots used`,
    1218:      kinds.map(([k, n]) => h("li", { class: `k-${k}` }, `${k} ${n}`))) : null);
    1237:    h("span", { class: "place" }, `${i + 1}.`), " ", h("span", { class: "num" }, changeNumber(g.change)), " ",
    1240:    h("span", { class: "waited" }, `waited ${dur(g.waited)}`)));
    tests/test_gate_queue.py:974:    """443: `plugins/factory/MACHINE.md` quotes `status`'s `Machine` line, the board's strip and
    tests/test_gate_queue.py:977:    page = (ROOT / "plugins" / "factory" / "MACHINE.md").read_text(encoding="utf-8")

### Call 103

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.97s

### Call 104

Command:
    grep -n "R31\|R30\|R29" -A6 .sdlc/work/455-board-reads-at-a-glance/spec.md | head -40; grep -n "slots in use\|nothing waiting here\|API-equivalent\|estimate\|base branch and the live\|every ready or waiting idea\|attention band\|Landing" docs/REFERENCE.md docs/FEATURES.md README.md plugins/factory/README.md | head -40
Exit: 0
Output:
    212-- **Inline SVG markup, an icon font or emoji.** Rejected: markup needs a parser the page refuses, a font is an external asset the page doesn't load, and the intent rules out emoji.
    docs/REFERENCE.md:965:Ready` and `■ Landing`, each with its count, and one with nothing under it printed alone. `Landing`
    docs/REFERENCE.md:984:`status` ends with `■ Needs you`, which on the board leads the attention band at the top of the
    docs/REFERENCE.md:1011:(`runs/land-step.md`), at `test` before its commit or on a shipped change, whose Landing card says
    docs/REFERENCE.md:1027:hand whose review is written or whose gate is green), **Landing** (being shipped by hand, or
    docs/REFERENCE.md:1041:Needs you and Stalled lead the page at every width, as its attention band, above a
    docs/REFERENCE.md:1067:A change `/sdlc:ship` is working on sits under Landing, its card saying `shipping: <step>`
    docs/REFERENCE.md:1106:bar labelled an estimate that never fills past 95%, or its elapsed time alone with fewer than 3 of
    docs/REFERENCE.md:1119:landing marked at its step with why, in Landing before its commit and after. Its next step names the
    docs/REFERENCE.md:1142:header's Seeds button counts the register's open seeds (every ready or waiting idea and bug no
    docs/REFERENCE.md:1156:open change (one in `/sdlc:status`'s open or Landing lists, not dropped) carries `waits on 288,
    docs/REFERENCE.md:1166:the latest review round, earlier rounds folded under `Earlier rounds (N)`, Landing, Runs. Each
    docs/REFERENCE.md:1232:slots, `status` also prints `Machine: <used> of <slots> slots in use (…); slots by measured fit <n>,
    docs/REFERENCE.md:1235:same words, `8 of 10 slots in use (gate 7, agent 1); slots by measured fit 0, by fixed weight 8 ·
    docs/REFERENCE.md:1686:report gives it as `Landing catches: <caught> of <reviewed> factory-reviewed changes`.
    docs/FEATURES.md:169:- **`Landing`**: committed, on its way to the base branch. Specified: `scripts/board.html`. Depends on: `stage: shipped`.
    docs/FEATURES.md:172:- **`attention band`**: Needs you and Stalled, leading the page at every width above the five columns of the flow. Specified: `scripts/board.html`. Depends on: `Needs you`, `Stalled`.
    docs/FEATURES.md:173:- **`Machine strip`**: one row under the board's header: the pool's slots as a meter with the slots in use, memory and CPU; the gate queue; and the changes waiting on others. Specified: `plugins/factory/MACHINE.md`. Dep
    plugins/factory/README.md:1056:`[models]` or `rounds` from it. It is the API-equivalent figure Claude Code reports; on a
    plugins/factory/README.md:1338:`/sdlc:retro` counts how often this holds, as `Landing catches: k of n factory-reviewed changes`,

### Call 105

Command:
    sed -n 1020,1170p docs/REFERENCE.md
Exit: 0
Output:
    any change exists (its folder under `.sdlc/reports/seeds/`) is a card of its own in Designing, by
    its ids and title, saying whether it is drafting its intent, its spec-writer is running (and for
    how long, until the agent's 3-hour timeout), its draft waits for your yes, or a Tier 2 has no
    spec draft yet; it opens nothing, and it goes once `open-seed` opens the change, whose own card
    takes its place, or `seed --discard` removes the folder. A change whose `depends_on:` names an
    open change (one in `/sdlc:status`'s open or Landing lists, not dropped) carries `waits on 288,
    290` on its `/sdlc:status` line and its card. A change `/sdlc-factory:build` held until those land
    (its `runs/held.md`, at `plan` or `design`) stays in Planned or Designing, never Needs you. Its
    next step, on the card and as `/sdlc:status`'s `→` line, is `waits on 288, 290 to land, then
    /sdlc-factory:build NNN` while any is open, and `/sdlc-factory:build NNN` once none is. A hold
    whose yes approved the run (its record's `APPROVES:` line, not yet released) reads `waits on 288,
    290 to land, then builds on its approved run`, and then `/sdlc-factory:build NNN starts its
    approved run, with no question`. A
    click on a card opens its drawer, headed by the change's id, mode, tier, stage, rounds, run's
    clock and cost, then what it needs and its next step. Its files are grouped: Documents, Build,
    the latest review round, earlier rounds folded under `Earlier rounds (N)`, Landing, Runs. Each
    file carries a note read from it, a dot coloured by its tone: a review's verdict (`PASS`,
    `CHANGES 2`, `UNRUN`), the arbiter's `kept 1 · dropped 0`, a decision's `READY` or `ESCALATE`, a
    gate record's attempts (`FAIL→PASS`, or `unvouched` for one the records ledger doesn't vouch for),
    the open decisions, the undone notes and the findings by disposition. A click opens

### Call 106

Command:
    sed -n 1225,1245p docs/REFERENCE.md
Exit: 0
Output:
    `normal` gate, ranked by the open changes waiting on its change and by how long it has waited,
    behind any landing's gate. It prints its place after its waiting line (`NNN-slug: place 2 in line
    for 7 gate slots (normal; 0 open changes wait on it; waited 12s)`), and `/sdlc:status` lists the
    whole line under `Gate queue`, each step's kind and weight with it, and why it waits (`slots
    full`, `memory pressure`, `cores busy`, or `cause unknown` for a step that doesn't say), while
    any step waits (`plugins/factory/README.md`, *The gate queue*). While any step holds
    slots, `status` also prints `Machine: <used> of <slots> slots in use (…); slots by measured fit <n>,
    by fixed weight <n>`. The board's Machine strip, one row under its header, shows three parts.
    Machine is a meter of the pool's slots, each filled by the kind of step holding it, beside the
    same words, `8 of 10 slots in use (gate 7, agent 1); slots by measured fit 0, by fixed weight 8 ·
    memory: no pressure at <time>`, from the holds the running steps keep, a hand gate's among them,
    and the memory reading the last wait decided on, with `cpu <load>/<cores>` only when that reading
    holds both: a step admitted by its fixed weight, on Windows, or with `SDLC_NO_CPU_READING=1` takes
    none, so neither says `cpu`. Gate queue is one row per waiting step: its place, change, kind, cause and wait, its
    weight, level and dependents on hover. Waiting on others, shown only while a change waits on
    another, is one row per such change: `018 waits on 005`, and `held` for a held build. A card whose change has a step in the line says `waiting for
    the machine: place 2 · agent · 3m · slots full`. The board and `status` only read the queue, the
    holds and the reading: they make, take or remove none.

    A change may keep its **acceptance checks** in `.sdlc/work/NNN-slug/checks.md`: proof that only a

### Call 107

Command:
    sed -n 90,124p .sdlc/work/455-board-reads-at-a-glance/spec.md
Exit: 0
Output:
        - a landing card reads the same file;
        - a card with no depth yet uses the tier key.

        Check: `test_board.py::test_a_card_times_its_step_by_its_depth`, covering build and landing.

    **E. The register drawer (2026-12-19-11)**

    25. R25. A register row leads with its kind, as a tinted pill with an icon:
        - bug: `bug · <severity>`, or `bug` with none, in rose;
        - idea: `idea`, in violet;
        - nit: `nit`, in slate-teal.

        The id follows, muted, and the meta line no longer says `severity`. Check: a node test of `seedRow()` for each kind, with and without a severity.
    26. R26. `_next_themes()`'s waiting rows carry `severity`: a bug's `Severity`, else None. Check: `tests/test_next_up.py::test_a_waiting_bug_carries_its_severity`.
    27. R27. Each ready row's command, and the Next up box's, shows in `--accent`, followed by one copy button (`aria-label="Copy command"`, an SVG icon, `data-copy`). Waiting rows have none. One handler serves them all, and its `Copied` / `Cop
    28. R28. Each theme's heading shows, muted and to the right, how many of its seeds the filter in force shows. The count changes when a filter is pressed. Check: a node test of `seedsView()` under `all` and `ready`.

    **F. Colours and docs**

    29. R29. The new colours meet contrast in light and dark: each kind pill's text on its tint at 4.5:1 or more, and each stripe colour against `--panel` at 3:1 or more. Check: `test_board.py::test_the_new_colours_meet_contrast`, which reads t

### Call 108

Command:
    sed -n 40,89p .sdlc/work/455-board-reads-at-a-glance/spec.md
Exit: 0
Output:
        Check: `test_board.py::test_icons_are_built_never_parsed`. It fails if `createElementNS` appears outside the builder, if an `icon(` call passes no label, or if any sink the page tests already refuse appears.

    **C. The card body (2026-12-19-9)**

    15. R15. A factory card's tier and document list become a size line of four icons, each with an aria-label and a title spelling it out:
        - tier, `T<n>`;
        - requirements: a Tier 2's `metrics.requirements()` count of a filled `spec.md`, or a Tier 1's top-level Outcome bullets;
        - review depth, `runs/step.md`'s `DEPTH:`;
        - the builder's model, its effort in the title.

        A part not known yet reads `–`. A card built by hand shows tier and requirements alone. `_entry()` carries them as `size`. Check: `test_board.py::test_a_cards_size_reads_its_records`. It covers a Tier 2 with three requirements, a Tier 1
    16. R16. The builder's model is the newest `builder` row of `runs/session-start.jsonl`, else of `runs/costs.jsonl`, read by `factory_records.builder_model()`. It is display only and decides nothing. `factory_records.SESSION_STARTS` has `fac
    17. R17. The card's foot reads:
        - a factory card: `opened <age> · run <time> · $<usd>`;
        - a card built by hand: `opened <age>`;
        - either one, while quiet: `· quiet <age>`, only when the change was last touched more than `sdlc.QUIET_HOURS` ago, or `· quiet` alone when it has never been touched.

        `touched`, `API-equivalent` and the minutes aren't shown. The clock's title says what `run_span()` times and when the change was last touched. The cost's title holds `API-equivalent` and the minutes. `_entry()` carries `quiet_ago`. Chec
    18. R18. A timed step reads `<elapsed> · ~<typical> typical`. Its title names the basis: `median of <n> Tier <t> changes, last <WINDOW> closed`, with `<depth>-review` before `changes` when the depth key was used. `estimate (<n> runs)` is go
    19. R19. The build track's step row and `roundRow()`'s chips become one block:

### Call 109

Command:
    grep -n "being shipped by hand, or\|committed and on its way" docs/REFERENCE.md && grep -n '"Landing"\|who:' scripts/board.html | head
Exit: 0
Output:
    1027:hand whose review is written or whose gate is green), **Landing** (being shipped by hand, or
    1028:committed and on its way to the base branch: shipped or dropped and waiting on close, or a factory
    477:  { key: "planned", label: "Planned", who: "intent, nothing built" },
    478:  { key: "designing", label: "Designing", who: "a Tier 2's spec" },
    479:  { key: "building", label: "Building", who: "code, by hand or in rounds" },
    480:  { key: "ready", label: "Ready", who: "built and checked, not committed" },
    481:  { key: "landing", label: "Landing", who: "being shipped, or committed" },
    482:  { key: "stalled", label: "Stalled", who: "a factory step its supervisor owes, with nothing running" },
    483:  { key: "needs-you", label: "Needs you", who: "what each card says it needs" },
    1550:    ["Earlier rounds", [], tail], ["Landing", [], (f) => f], ["Runs", [], tail], ["Other", [], (f) => f],

### Call 110

Command:
    grep -n "^function basisWords\|^function stepCell\|^function sizeLine\|^function footEnd\|^function roundRows\|^function pastRow" scripts/board.html
Exit: 0
Output:
    757:function basisWords(b) {
    763:function stepCell(state, label, title) {
    777:function pastRow(r, label, reworked, live) {
    794:function roundRows(c) {
    899:function sizeLine(c) {
    917:function footEnd(c) {

### Call 111

Command:
    sed -n 750,935p scripts/board.html
Exit: 0
Output:
    // once nothing has touched it for `QUIET_HOURS`, each a title saying the rest.
    function footEnd(c) {
      const factory = c.mode === "factory";
      const touched = c.touched_ago === null || c.touched_ago === undefined ? "never touched"
        : `last touched ${age(c.touched_ago)} ago`;
      const cost = factory ? money(c.cost) : null;
      const parts = [
        c.opened_ago !== null && c.opened_ago !== undefined
          ? h("span", { class: "opened", title: `opened ${c.opened}` }, `opened ${age(c.opened_ago)}`) : null,
        factory && c.run ? h("span", { class: "clock", title: "the run's time, from its first agent session to the "
          + `approver's decision, or to now while it runs; ${touched}` }, `run ${dur(c.run.elapsed)}`) : null,
        cost ? h("span", { class: "cost", title: cost[1] }, cost[0]) : null,
        c.quiet_ago ? h("span", { class: "quiet", title: touched },
          c.quiet_ago === true ? "quiet" : `quiet ${age(c.quiet_ago)}`) : null,
      ].filter(Boolean);
      return h("span", { class: "foot-end" }, parts.flatMap((n, i) => (i ? [" · ", n] : [n])));
    }

    function card(c) {
      const meta = [

### Call 112

Command:
    grep -n "^function money" -A12 scripts/board.html; grep -n "a step track\|step track\|track of the round" docs/REFERENCE.md
Exit: 0
Output:
    728:function money(cost) {
    729-  if (!cost) return null;
    730-  const mins = cost.duration_ms ? ` · ${Math.round(cost.duration_ms / 60000)} min` : "";
    731-  return [`$${cost.usd.toFixed(2)}`, `$${cost.usd.toFixed(2)} API-equivalent${mins}`];
    732-}
    733-
    734-function dur(seconds) {
    735-  if (seconds < 60) return `${seconds}s`;
    736-  const m = Math.round(seconds / 60);
    737-  return m < 60 ? `${m}m` : `${Math.floor(m / 60)}h ${m % 60}m`;
    738-}
    739-
    740-// How far a factory run has got (455 R19): one row a round, `B<n>` then a landing's `L<n>`, each

### Call 113

Command:
    grep -n "header's Seeds button" -A10 docs/REFERENCE.md
Exit: 0
Output:
    1156:header's Seeds button counts the register's open seeds (every ready or waiting idea and bug no
    1157-open change builds, and every open nit, the total of the themes `/sdlc:status` prints), and a click
    1158-on it opens the register in a drawer from the left as `status --all` ranks and groups it, never
    1159-ranked again. Its filters, `All`, `Ready to build` and `Needs a decision`, each with its count,
    1160-show the seeds of that group, a nit counted ready; the one `status` recommends next is named at
    1161-the top with a Copy button for its command. Under them come each theme's seeds with their kind,
    1162-severity or cost, priority, age, `Issue:` and `After:` lines and the command that starts each,
    1163-the one recommended marked, and the command that takes a theme as one change; under `All`, a
    1164-`Waiting` section lists the seeds still waiting on another. A seed group `/sdlc-factory:build <register id>` is drafting before
    1165-any change exists (its folder under `.sdlc/reports/seeds/`) is a card of its own in Designing, by
    1166-its ids and title, saying whether it is drafting its intent, its spec-writer is running (and for

### Call 114

Command:
    grep -n "^function machineWait" -A14 scripts/board.html
Exit: 0
Output:
    1181:function machineWait(w) {
    1182-  if (!w) return null;
    1183-  const cause = w.cause in CAUSE_WORDS ? w.cause : "unknown";
    1184-  const said = `waiting for the machine: place ${w.place} · ${w.kind} · ${dur(w.waited)} · ${CAUSE_WORDS[cause]}`;
    1185-  return h("div", { class: "machine-wait", title: said },
    1186-    icon("hourglass", "waiting for the machine"), `#${w.place} · ${plural(w.weight, "slot")} ·`,
    1187-    icon(`cause-${cause}`, CAUSE_WORDS[cause]), dur(w.waited));
    1188-}
    1189-
    1190-// The strip's pool (359 R8, 450 R7, 455 R4, R5), from `st.machine` alone: a heading line, `cpu
    1191-// <load>/<cores>` only when the reading holds both, never a stand-in figure, in the wait colour
    1192-// while load passes the cores, and `mem ok`, `mem pressure` or `mem –`, each titled with when the
    1193-// reading was taken; a meter of the slots, each filled by the kind of step holding it, labelled
    1194-// by the slots used, its title the split by how each was admitted (366 R13); a CPU-load bar only
    1195-// with both figures; and a legend of the kinds holding slots, in their meter colours.

### Call 115

Command:
    sed -n 160,180p docs/FEATURES.md; grep -n "nothing waiting here\|labelled an estimate\|slots in use (gate\|estimate (" -r docs README.md plugins/factory/README.md plugins/factory/MACHINE.md skills | head
Exit: 0
Output:
    - **`docs.reviewed`**: the further docs, beside `docs.context`, that the docs review reads, from the base branch's config: a folder when it ends in `/`, else a glob. Specified: `docs/REFERENCE.md`. Depends on: `context`.

    ## The board

    - **`Planned`**: an intent, nothing built. Specified: `scripts/board.html`. Depends on: `stage: plan`.
    - **`Designing`**: a Tier 2's spec being written. Specified: `scripts/board.html`. Depends on: `stage: design`.
    - **`Building`**: code, by hand or in a factory's rounds. Specified: `scripts/board.html`. Depends on: `stage: build`.
    - **`Ready`**: built and checked, not yet committed. Specified: `scripts/board.html`. Depends on: `stage: test`.
    - **`Landing`**: committed, on its way to the base branch. Specified: `scripts/board.html`. Depends on: `stage: shipped`.
    - **`Stalled`**: a factory change idle at a step only its supervisor takes, nothing running on it for more than ten minutes, naming the step and `/sdlc-factory:build NNN`, which takes it. Specified: `scripts/board.html`. Depends on: `sweep`
    - **`Needs you`**: a change waiting on the person, each card saying for what. Specified: `scripts/board.html`. Depends on: `WAIT`.
    - **`attention band`**: Needs you and Stalled, leading the page at every width above the five columns of the flow. Specified: `scripts/board.html`. Depends on: `Needs you`, `Stalled`.
    - **`Machine strip`**: one row under the board's header: the pool's slots as a meter with the slots in use, memory and CPU; the gate queue; and the changes waiting on others. Specified: `plugins/factory/MACHINE.md`. Depends on: `factory`.
    - **`card`**: one change in its column: tier, stage, next command and what it needs. Specified: `scripts/board.py`. Depends on: `change`.
    - **`step track`**: a factory run's round as a row of its steps, the current one timed. Specified: `scripts/board.html`. Depends on: `factory`.
    - **`drawer`**: the panel a card opens, showing every file in the change's folder, grouped, each with a note read from it. Specified: `scripts/board.html`. Depends on: `card`.

    ## Tracking documents

    - **`intent.md`**: why a change is worth making, in its originator's words; every tiered change has one. Specified: `templates/intent.md`. Depends on: nothing.

### Call 116

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/FEATURES.md")
    s = p.read_text()
    pairs = [
     ("- **`Landing`**: committed, on its way to the base branch.",
      "- **`Landing`**: being shipped, or committed and on its way to the base branch."),
     ("- **`attention band`**: Needs you and Stalled, leading the page at every width above the five columns of the flow.",
      "- **`attention band`**: Needs you and Stalled, one section headed with both counts, leading the page at every width above the five columns of the flow, one quiet line while both are empty."),
     ("- **`Machine strip`**: one row under the board's header: the pool's slots as a meter with the slots in use, memory and CPU; the gate queue; and the changes waiting on others.",
      "- **`Machine strip`**: one row under the board's header: a `Machine cpu … mem …` heading over the pool's slots as a meter, the CPU load and a legend of the kinds holding slots; the gate queue, a line a waiting step; and the changes waiting on others, with how long each has waited."),
     ("- **`card`**: one change in its column: tier, stage, next command and what it needs.",
      "- **`card`**: one change in its column, its state its left stripe: its size, next command, what it needs, and when it was opened."),
     ("- **`step track`**: a factory run's round as a row of its steps, the current one timed.",
      "- **`step track`**: a factory run's rounds as rows of their steps, build rounds then landing rounds, the current step timed against its typical time."),
    ]
    for a, b in pairs:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_feature_map.py 2>&1 | tail -3
Exit: 0
Output:
    .............                                                            [100%]
    13 passed in 1.24s

### Call 117

Command:
    git show HEAD:docs/REFERENCE.md | tr -s '[:space:]' ' ' | grep -cF 'its base branch and the live status line'; git show HEAD:docs/FEATURES.md | grep -F -- '- **`Landing`**:' | grep -cF 'being shipped'
Exit: 0
Output:
    1
    0

### Call 118

Command:
    grep -q '^def opened_at(text: str) -> datetime | None:' scripts/sdlc.py && ! grep -q '^def opened_at' scripts/closing.py && grep -q 'sdlc\.opened_at(text)' scripts/closing.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 119

Command:
    ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'its base branch and the live status line' && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '8 of 10 slots in use (gate 7' && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'every ready or waiting idea and bug' && grep -F -- '- **`Landing`**:' docs/FEATURES.md | grep -qF 'being shipped'
Exit: 0
Output:
    (Bash completed with no output)

### Call 120

Command:
    git status --short && uv run --group dev ruff check scripts tests plugins && uv run --group dev ruff format --check scripts tests plugins
Exit: 1
Output:
    622 |     page.wait_for_function(
    623 |         "() => document.querySelector('.next-box .copy').getAttribute('aria-label') !== 'Copy command'"
        |                                                                                                     ^^^
    624 |     )
    625 |     said = button.get_attribute("aria-label")
        |

    E501 Line too long (102 > 100)
        --> tests/test_gate_queue.py:1002:101
         |
    1000 |         ("`8 of 10 slots used`", ("`${m.used} of ${m.slots} slots used`",)),
    1001 |         ("`gate 7`", ("`${k} ${n}`",)),
    1002 |         ("`1. 003 gate · memory pressure · waited 2m`", ("`${i + 1}.`", "`waited ${dur(g.waited)}`")),
         |                                                                                                     ^^
    1003 |     ):  # fmt: skip
    1004 |         assert quoted in flat_page, quoted
         |

    Found 14 errors.
    1 unsafe fix available with `--fix --unsafe-fixes`.

### Call 121

Command:
    uv run --group dev ruff format tests/test_board.py tests/test_board_browser.py tests/test_gate_queue.py tests/test_modules.py tests/test_next_up.py tests/test_archive.py scripts/board.py scripts/sdlc.py scripts/closing.py scripts/factory_records.py && uv run --group dev ruff check scripts tests plugins --output-format concise
Exit: 1
Output:
    3 files reformatted, 7 files left unchanged
    tests/test_board.py:1389:101: E501 Line too long (104 > 100)
    tests/test_board.py:2326:101: E501 Line too long (106 > 100)
    tests/test_board.py:2334:101: E501 Line too long (113 > 100)
    tests/test_board.py:5855:56: B905 `zip()` without an explicit `strict=` parameter
    tests/test_board_browser.py:625:101: E501 Line too long (103 > 100)
    tests/test_gate_queue.py:1002:101: E501 Line too long (102 > 100)
    Found 6 errors.
    1 unsafe fix available with `--fix --unsafe-fixes`.

### Call 122

Command:
    sed -n 1384,1392p tests/test_board.py; sed -n 2324,2336p tests/test_board.py; sed -n 5853,5857p tests/test_board.py; sed -n 622,628p tests/test_board_browser.py; git diff --stat
Exit: 0
Output:
            "() => document.querySelector('.next-box .copy').getAttribute('aria-label') !== 'Copy command'"
        )
        said = button.get_attribute("aria-label")
        assert button.get_attribute("title") == said
     docs/FEATURES.md                                   |  10 +-
     docs/REFERENCE.md                                  |  86 +-
     plugins/factory/MACHINE.md                         |  55 +-
     scripts/board.html                                 | 509 ++++++++---
     scripts/board.py                                   | 174 +++-
     scripts/closing.py                                 |  12 +-
     scripts/factory_records.py                         | 126 ++-
     scripts/sdlc.py                                    |  22 +-
     .../board/changes/005-draft-sharing/runs/step.md   |   1 +
     tests/test_archive.py                              |   6 +-
     tests/test_board.py                                | 948 +++++++++++++++++++--
     tests/test_board_browser.py                        | 163 +++-
     tests/test_gate_queue.py                           |  18 +-
     tests/test_modules.py                              |  14 +
     tests/test_next_up.py                              |  63 +-
     15 files changed, 1797 insertions(+), 410 deletions(-)

### Call 123

Command:
    uv run --group dev ruff check scripts tests plugins && uv run --group dev ruff format --check scripts tests plugins
Exit: 1
Output:
    E501 Line too long (102 > 100)
        --> tests/test_board.py:2335:101
         |
    2333 |   set textContent(v) { this.kids = [new Text(v)]; }
    2334 |   toJSON() {
    2335 |     return { tag: this.tag, attrs: this.attrs, kids: this.kids, ...(this.ns ? { ns: this.ns } : {}) };
         |                                                                                                     ^^
    2336 |   }
    2337 | }
         |

    Found 1 error.

### Call 124

Command:
    uv run --group dev ruff check scripts tests plugins && uv run --group dev ruff format --check scripts tests plugins
Exit: 0
Output:
    All checks passed!
    236 files already formatted

### Call 125

Command:
    ls .sdlc/work/455-board-reads-at-a-glance/ && cat .sdlc/work/455-board-reads-at-a-glance/notes.md 2>/dev/null
Exit: 1
Output:
    checks.md
    intent.md
    plan.md
    runs
    spec.md

### Call 126

Command:
    ls <path-to-clone>/templates/ | head -30; grep -rn "notes.md" scripts/sdlc.py | head -5
Exit: 0
Output:
    changelog.md
    checks.md
    direction.md
    findings.md
    inbox.md
    intent.md
    issue.md
    notes.md
    plan.md
    retro.md
    spec.md
    scripts/sdlc.py:223:# notes.md is free-form, with one rule: anything left undone is an unticked `- [ ]` line.
    scripts/sdlc.py:420:# `.sdlc/work/inbox.md`, a change's `notes.md`, its `checks.md` and its `findings.md`; and the
    scripts/sdlc.py:426:    "notes.md",
    scripts/sdlc.py:1858:    """The unticked `- [ ]` lines in a change's notes.md, with their line numbers. A marker inside
    scripts/sdlc.py:1860:    path = folder / "notes.md"

### Call 127

Command:
    cat templates/notes.md
Exit: 0
Output:
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

### Call 128

Command:
    echo "SDLC_CPUS=$SDLC_CPUS"
Exit: 0
Output:
    SDLC_CPUS=1

### Call 129

Command:
    uv run --group dev pytest -q tests/test_next_up.py tests/test_modules.py tests/test_gate_queue.py tests/test_feature_map.py tests/test_archive.py
Exit: 0
Output:
    ........................................................................ [ 14%]
    ........................................................................ [ 28%]
    ........................................................................ [ 42%]
    ........................................................................ [ 57%]
    ........................................................................ [ 71%]
    ........................................................................ [ 85%]
    ........................................................................ [100%]
    504 passed in 212.08s (0:03:32)

### Call 130

Command:
    uv run --group dev pytest -q tests/test_board.py
Exit: 0
Output:
    ........................................................................ [ 12%]
    .....sss.........ss..................................s.sssssssss..s..... [ 25%]
    ..................s......................................ss.........ss.. [ 37%]
    ...s.........ss..............ss......sssssssss..s................sssss.s [ 50%]
    s..s......sss..s.....sss..s....sss..s...sss..s..sss..s..ss..s..s........ [ 63%]
    ........................................................................ [ 75%]
    ........................................................................ [ 88%]
    ...................................................................      [100%]
    503 passed, 68 skipped in 104.28s (0:01:44)

### Call 131

Command:
    uv run --group dev pytest -q tests/test_board_browser.py
Exit: 0
Output:
    ...................                                                      [100%]
    19 passed in 94.53s (0:01:34)

### Call 132

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 455
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/455-board-reads-at-a-glance/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 133

Command:
    sed -n '/^## Verification/,/^## /p' .sdlc/work/455-board-reads-at-a-glance/spec.md
Exit: 0
Output:
    ## Verification

    - `./check.sh` passes: ruff, the format check, the suite and `claude plugin validate --strict` all clean.
    - `uv run --group dev pytest -q -rs tests/test_board.py tests/test_board_browser.py tests/test_next_up.py tests/test_modules.py tests/test_gate_queue.py tests/test_archive.py -n auto --dist worksteal` passes. Its skip summary should list no
    - `uv run --quiet --script scripts/sdlc.py status --json` prints `next_up.startable`, a whole number no larger than the sum of `next_up.themes[*].counts`.
    - `factory.py accept` (or `/sdlc:ship`) runs the `checks.md` sections *opened_at lives beside OPENED_FORMAT* and *The docs say the board's new words*, each exiting 0.
    - The person's checks:
      - Open `uv run --quiet --script scripts/sdlc.py board` in light and dark, with a factory run in flight, a held change and an open register, and compare it with the design canvas "Board redesign from the review".
      - Run ship's UI passes (`sdlc:ui`, `sdlc:ux`), which run only at the person's prompt.

### Call 134

Command:
    mkdir -p /tmp/455-verify && cat > /tmp/455-verify/startable.py <<'EOF'
    import json, sys
    data = json.load(open(sys.argv[1]))["next_up"]
    total = sum(sum(t["counts"].values()) for t in data["themes"])
    print("startable", data["startable"], "of", total)
    assert isinstance(data["startable"], int) and 0 <= data["startable"] <= total
    EOF
    cd <path-to-clone>/.claude/worktrees/455-board-reads-at-a-glance && uv run --quiet --script scripts/sdlc.py status --json > /tmp/455-verify/status.json && python3 /tmp/455-verify/startable.py /tmp/455-verify/status.json
Exit: 1
Output:
    Traceback (most recent call last):
      File "/tmp/455-verify/startable.py", line 3, in <module>
        total = sum(sum(t["counts"].values()) for t in data["themes"])
    KeyError: 'themes'

### Call 135

Command:
    python3 -c "import json; d=json.load(open('/tmp/455-verify/status.json'))['next_up']; print(list(d)); print(d.get('startable')); print(json.dumps(d, indent=1)[:1500])"
Exit: 0
Output:
      },
      "2026-11-21-33": {
       "state": "ready",
       "change": null,
       "after": [
        {
         "id": null,
         "title": "2026-11-21-32",
         "open": false,
         "change": null
        }
       ],
       "depends_on": []
      },
      "2026-12-19-5": {
       "state": "building",
       "change": "455-board-reads-at-a-glance",
       "after": [],
       "depends_on": []
      },

### Call 136

Command:
    python3 -c "import json; d=json.load(open('/tmp/455-verify/status.json')); print(list(d)); t=d.get('themes'); print(json.dumps(t, indent=1)[:800])"
Exit: 0
Output:
    ['next_up', 'direction', 'outcomes', 'instructions', 'changes', 'deploys']
    null

### Call 137

Command:
    grep -n '"startable"' scripts/sdlc.py && grep -n 'def register' -A25 scripts/board.py | grep -n "themes\|total\|count"
Exit: 0
Output:
    10506:            "startable": startable}  # fmt: skip
    14055:                                      "seeds": found["seeds"], "startable": found["startable"]},
    3:240-    passes it, reshaped and never re-ranked. `count` is its `startable` (455 R2: the ready ideas
    13:250-    # Every nit row is ready, as `status` counts nits under `READY_RULES` (450 R3): copied, so
    21:258-        "count": found["startable"],

### Call 138

Command:
    uv run --quiet --script scripts/sdlc.py status --json --all > /tmp/455-verify/status-all.json; python3 -c "import json; d=json.load(open('/tmp/455-verify/status-all.json'))['next_up']; print(list(d))"; sed -n 14045,14060p scripts/sdlc.py
Exit: 0
Output:
    ['items', 'warnings', 'seeds', 'startable']
            outcomes = None if product is None else [
                i["id"] for i in product["items"] if i["status"] == "open"
            ]  # fmt: skip
            # And each seed's standing (294): its state, its `After:` seeds and the changes taking
            # them, which build's seed path and `/sdlc:intent <id>` read.
            # And the person's open instructions about the queue (434 R8).
            alive = _alive(a, ready_to_close(root) + held_by_rebase(home))
            lines, _ = instructions(home, cfg["git"]["base"], alive)
            # And each open change with its `stalled` (435 R11), `stalled_of()`'s, or null.
            print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"],
                                          "seeds": found["seeds"], "startable": found["startable"]},
                              "direction": direction_open(home, cfg),
                              "outcomes": outcomes, "instructions": lines,
                              "changes": _stalled_changes(root, home, a),
                              "deploys": deploys_of(home)}))  # fmt: skip
            return 0

### Call 139

Command:
    grep -n "^def next_up" -A3 scripts/sdlc.py && sed -n 10495,10507p scripts/sdlc.py && grep -n "next_up(" scripts/board.py
Exit: 0
Output:
    10327-    """What to work on once the open changes are done, from the main checkout's ideas, nits and
    10328-    direction doc, ordered by NEXT_RULES. Read-only, and a missing file adds nothing. Also the
    10329-    open milestones with nothing left in their groups, and `After:` lines that can never be met."""
        )
        # What open changes build, by their `idea:` and `fixes:` lines, and what a legacy `[building]`
        # tag alone says is (`change` None): counted in status, listed under `--all`.
        being_built = [
            {"id": e["id"], "title": e["title"], "kind": entry_kind(e), "change": holder[e["title"]]}
            for e in ideas
            if states[e["title"]] == "building"
        ]
        return {"items": items, "done_milestones": done, "warnings": warnings, "themes": themes,
                "waiting": len(waiting), "building": being_built, "themeless": themeless,
                "all": grouped, "seeds": _standings(ideas, states, holder, taker),
                "startable": startable}  # fmt: skip

    38:`register` is the register as `status` ranks it, one `sdlc.next_up()` call reshaped and never
    239:    """The register as `status` ranks it (287): one `next_up()` call on the open changes `status`
    247:        found = sdlc.next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
    251:    # `next_up()`'s own rows are never changed, and in its order.

### Call 140

Command:
    sed -n 236,262p scripts/board.py && grep -n "def state" -A12 scripts/board.py | head -20
Exit: 0
Output:
        ]  # fmt: skip
        return {
            "count": found["startable"],
            "groups": groups,
            "next": found["items"][0] if found["items"] else None,
        }

    151:def state(root: Path) -> dict:
    152-    """Every open change this checkout can see, as `status` finds them, each a card's worth, and
    153-    each shipped or dropped one still waiting on `/sdlc:close`."""
    154-    home = sdlc.main_root(root)
    155-    cfg = sdlc.load_config(home)[0]
    156-    trunk = cfg["git"]["base"]
    157-    issues = _issue_base(home, cfg)
    158-    now = datetime.now(UTC).timestamp()
    159-    history = typical_times(home, trunk)
    160-    rebasing = sdlc.rebasing_branches(home)
    161-    # Autopilot's run lock tried once a state read, at the first change it opened (435 R10).
    162-    stall = sdlc._stall_reading(home)
    163-    changes = [

### Call 141

Command:
    cat > /tmp/455-verify/themes.py <<'EOF'
    """455's Verification: `next_up()`'s `startable` is a whole number no larger than the seeds its
    themes count. Loads `scripts/sdlc.py` by path, as the tests do, on the checkout given."""
    import importlib.util
    import sys
    from datetime import date
    from pathlib import Path

    root = Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("sdlc", root / "scripts" / "sdlc.py")
    sdlc = importlib.util.module_from_spec(spec)
    sys.modules["sdlc"] = sdlc
    spec.loader.exec_module(sdlc)
    home = sdlc.main_root(root)
    cfg = sdlc.load_config(home)[0]
    a = sdlc.analyze(root)
    found = sdlc.next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
    total = sum(sum(t["counts"].values()) for t in found["themes"])
    print("startable", found["startable"], "of", total, "counted in", len(found["themes"]), "themes")
    assert isinstance(found["startable"], int) and 0 <= found["startable"] <= total
    EOF
    cd <path-to-clone>/.claude/worktrees/455-board-reads-at-a-glance && grep -n '"counts"' scripts/sdlc.py | head -3
Exit: 0
Output:
    3789:    return {"change": path.name, **found, "counts": counts, "agents": len(entries) - len(own),
    10561:        t = by.setdefault(theme or NO_THEME, {"theme": theme or NO_THEME, "counts": {},
    10563:        t["counts"][kind] = t["counts"].get(kind, 0) + 1

### Call 142

Command:
    uv run --group dev python /tmp/455-verify/themes.py <path-to-clone>/.claude/worktrees/455-board-reads-at-a-glance
Exit: 0
Output:
    startable 2 of 4 counted in 3 themes

### Call 143

Command:
    uv run --quiet --script scripts/sdlc.py status --json > /tmp/455-verify/status.json
Exit: 0
Output:
    (Bash completed with no output)

### Call 144

Command:
    python3 -c "import json; print(json.load(open('/tmp/455-verify/status.json'))['next_up']['startable'])"
Exit: 0
Output:
    2

### Call 145

Command:
    uv run --quiet --script scripts/sdlc.py vet
Exit: 0
Output:
    ■ Problems: 0
        none ✅

### Call 146

Command:
    uv run --group dev python /tmp/455-verify/themes.py .
Exit: 0
Output:
    startable 2 of 4 counted in 3 themes

## Run 2

Session: 0a186459-cd21-4179-a064-b21423840c0f
Task: direct

### Call 1

Command:
    cat .sdlc/work/455-board-reads-at-a-glance/decisions.md; echo ----; grep -n "held\|depends_on\|Waiting on others\|lands after\|paused" .sdlc/work/455-board-reads-at-a-glance/spec.md .sdlc/work/455-board-reads-at-a-glance/intent.md
Exit: 0
Output:
    - [ ] D1 (builder round 1, default): A landing round's reply that doesn't read adds no problem to the card; the build rounds' problems are unchanged. Going ahead with this unless told otherwise.
      - OPTION: no card problem from a landing reply — the landing's own stop already says what it needs, and the card doesn't report it twice; a bad landing reply shows only in the landing's own record
      - OPTION: count landing replies as card problems — every bad reply is listed in the card's fold; a stopped landing's card shows the same trouble twice
      - WHY: R19 asks `land_rounds` for the rounds' verdicts, not new card problems, and the landing already reports its own stop
    - [ ] D2 (builder round 1, finding): The spec's Verification checks `startable` against `next_up.themes[*].counts` in `status --json`, but `status --json` prints no `themes`. I checked it against `next_up()`'s own themes instead (2 of 4). W
    ----
    .sdlc/work/455-board-reads-at-a-glance/spec.md:45:7. R7. Each Waiting on others row ends with how long the change has waited, right-aligned:
    .sdlc/work/455-board-reads-at-a-glance/spec.md:46:   - A held change counts from its hold's `SINCE:`.
    .sdlc/work/455-board-reads-at-a-glance/spec.md:47:   - A change waiting only on its `depends_on:` counts from its intent's `opened:` stamp, else from its `created:` date in whole days.
    .sdlc/work/455-board-reads-at-a-glance/spec.md:50:   `_mark_waits()` sets `waited` (seconds) and `waited_from` (`held`, `opened` or `created`). Check: `test_board.py::test_a_waiting_card_says_how_long_it_has_waited`, with four cards: a hold
    .sdlc/work/455-board-reads-at-a-glance/spec.md:51:8. R8. `factory_records.held_since(folder)` reads `runs/held.md`'s `SINCE:` stamp as `holding.held_record()` does, and returns None where it returns no record. Check: `tests/test_modules.py`
    .sdlc/work/455-board-reads-at-a-glance/spec.md:138:- `held_since(folder)`: the first `SINCE_RE` match in `runs/held.md`, only when a `HELD:` line is there, as `holding.held_record()` reads it.
    .sdlc/work/455-board-reads-at-a-glance/spec.md:148:  - `held_since`, through the new reader.
    .sdlc/work/455-board-reads-at-a-glance/spec.md:185:- A `held.md` with no `SINCE:` falls back to the opened rule.
    .sdlc/work/455-board-reads-at-a-glance/spec.md:191:**Tests.** The node harness's stand-in `document` gains `createElementNS`, recording the namespace, so the node tests read SVG nodes as they read HTML ones. The browser fixture (`tests/fixt
    .sdlc/work/455-board-reads-at-a-glance/spec.md:198:- **`factory_records.py`'s copies of `factory.py`'s parsing stay pinned by `tests/test_modules.py`, and the module stays pure.** `held_since()` is pinned against `holding.held_record()` (R8
    .sdlc/work/455-board-reads-at-a-glance/spec.md:227:  - Open `uv run --quiet --script scripts/sdlc.py board` in light and dark, with a factory run in flight, a held change and an open register, and compare it with the design canvas "Board re
    .sdlc/work/455-board-reads-at-a-glance/intent.md:11:depends_on:
    .sdlc/work/455-board-reads-at-a-glance/intent.md:33:  which `overflow-wrap: anywhere` breaks mid-word, and Waiting on others rows don't say how long
    .sdlc/work/455-board-reads-at-a-glance/intent.md:65:  Waiting on others rows end with how long each has waited.

### Call 2

Command:
    grep -n "^function waitingRows" -A22 scripts/board.html; grep -n "approves\|APPROVES\|\"held\"" scripts/board.py | head
Exit: 0
Output:
    1263-        h("code", {}, c.id), " waits on ",
    1264-        h("code", {}, (c.waits_on && c.waits_on.length ? c.waits_on : c.held).join(", ")), " ",
    1265-        h("span", { class: "wait-kind" }, c.held && c.held.length ? "held" : "depends_on"),
    1266-        time ? " " : null, time);
    1267-    })));
    1268-}
    1269-
    1270-// The person's open instructions about the queue (434 R9), from `st.instructions` alone: each
    1271-// line's id, words, what it names, its condition and any pointer. Every node by h().
    1272-function instructionsBand(lines) {
    1273-  if (!lines || !lines.length) return null;
    1274-  return h("div", { class: "queue-strip" }, h("strong", {}, `your instructions: ${lines.length}`),
    214:        if card.get("held"):
    216:        if card["waits_on"] or card.get("held"):
    224:    if card.get("held") and card.get("held_since"):
    225:        return _since(card["held_since"]), "held"
    609:    entry["held"] = (
    616:    entry["held_since"] = sdlc.factory_records.held_since(folder) if entry["held"] else None
    619:    # What an approving hold approves (303), so its next step names the approved run.
    620:    entry["held_approves"] = sdlc.factory_records.held_approves(folder) if entry["held"] else None

### Call 3

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_waiting_card_says_how_long_it_has_waited tests/test_board.py::test_a_waiting_row_ends_with_its_wait
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 38.06s

## Run 3

Session: 0a186459-cd21-4179-a064-b21423840c0f
Task: decided

### Call 1

Command:
    grep -n "R32" -A3 .sdlc/work/455-board-reads-at-a-glance/spec.md; grep -n "def test_a_waiting_row_ends_with_its_wait" -A30 tests/test_board.py; grep -n "^WAITING_ROW\|^def _text\|^def _run_cards" tests/test_board.py
Exit: 0
Output:
    5524-
    5525-
    5526-def _rule(css: str, selector: str) -> str:
    5527-    found = re.search(rf"(?m)^{re.escape(selector)} \{{([^}}]*)\}}", css)
    5528-    assert found, selector
    5529-    return found.group(1)
    5530-
    5531-
    5532-@pytest.mark.portable
    5533-def test_a_cards_state_is_its_stripe_alone() -> None:
    5534-    """455 R11: each column's card rule is a 3px left stripe and no fill: red under Needs you,
    5535-    orange under Stalled, blue in Ready, the gate's teal-green in Landing."""
    5536-    css, _ = _page_parts()
    5537-    for column, colour in (("needs-you", "stop"), ("stalled", "stall"), ("ready", "accent"),
    5538-                           ("landing", "slot-gate")):  # fmt: skip
    5539-        rule = _rule(css, f".card.{column}")
    5540-        assert rule.strip() == f"border-left: 3px solid var(--{colour});", (column, rule)
    2381:def _text(tree) -> str:
    5105:def _run_cards(call: str, given: object) -> object:
    5849:WAITING_ROW = {"id": "2026-11-03-1", "kind": "bug", "severity": "low", "title": "Document it",

### Call 2

Command:
    grep -n "depends_on [0-9]\|depends_on\"\|depends_on'\|wait-kind\|waits on 005 held\|\"held\"\|'held'\| held \`\|\`held\`" tests/test_board.py tests/test_board_browser.py tests/test_gate_queue.py docs/REFERENCE.md docs/FEATURES.md plugins/factory/MACHINE.md plugins/factory/README.md scripts/board.html | grep -v "^scripts/board.py"
Exit: 0
Output:
    tests/test_board.py:5228:         "waited": 7500, "waited_from": "held"},
    tests/test_board.py:5229:        {**CARD, "id": "019", "waits_on": ["005", "007"], "held": None, "next": "plan mode",
    tests/test_board.py:5231:        {**CARD, "id": "020", "waits_on": [], "held": None},
    tests/test_board.py:5234:    assert [_text(r) for r in rows] == ["018 waits on 005 held 2h 5m",
    tests/test_board.py:5235:                                        "019 waits on 005, 007 depends_on"]  # fmt: skip
    tests/test_board.py:5419:        "006-draft-trim": ("held", datetime(2026, 11, 18, 8, tzinfo=UTC)),
    tests/test_board.py:5514:        {**CARD, "id": "018", "waits_on": ["005"], "held": None, "next": "plan mode",
    tests/test_board.py:5516:        {**CARD, "id": "019", "waits_on": ["005"], "held": None, "next": "plan mode",
    tests/test_board.py:5520:        "018 waits on 005 depends_on 3d", "019 waits on 005 depends_on 2m"
    tests/test_board_browser.py:482:    assert row.count() == 1 and words[:5] == ["018", "waits", "on", "005", "held"], words
    tests/test_gate_queue.py:372:    """A change worktree `name`, its intent's frontmatter holding `front`, and `held` as its
    tests/test_gate_queue.py:897:                    done.append("held")
    tests/test_gate_queue.py:910:        assert done == ["held"] and sdlc.gate_queue(root) == []
    docs/REFERENCE.md:907:key, the open change that takes it on a `Nits taken in:` line or a held `Retire` line, else null.
    docs/REFERENCE.md:1261:waits on 005`, and `held` for a held build, then how long it has waited, since its hold, else
    plugins/factory/MACHINE.md:125:per such change, `018 waits on 005`, and `held` when its build is held until those land, then how
    plugins/factory/README.md:499:  on another (`018 waits on 005`, `held` for a held build). Only the
    scripts/board.html:205:.rows .row .why, .rows .row .wait-kind { color: var(--muted); }
    scripts/board.html:1248:// What waits on other changes (450 R7, 455 R7), from each card's `waits_on`, `held` and `waited`
    scripts/board.html:1265:        h("span", { class: "wait-kind" }, c.held && c.held.length ? "held" : "depends_on"),

### Call 3

Command:
    grep -n "def held_approves" -A14 scripts/factory_records.py; grep -rn "held_approves" scripts/board.html scripts/sdlc.py | head
Exit: 0
Output:
    394:def held_approves(folder: Path) -> str | None:
    395-    """What an unspent hold approves (303 R9): `build` or `spec`, from its `APPROVES:` line, or
    396-    None for a plain hold, one with no `HELD:` line, or one `hold --release` spent. A copy of
    397-    `factory.py`'s, pinned. Never raises."""
    398-    try:
    399-        text = (folder / HELD).read_text(encoding="utf-8", errors="replace")
    400-    except OSError:
    401-        return None
    402-    lines = text.splitlines()
    403-    if not any(HELD_RE.match(x) for x in lines) or any(RELEASED_RE.match(x) for x in lines):
    404-        return None
    405-    return next((m.group(1) for m in map(APPROVES_RE.match, lines) if m), None)
    406-
    407-
    408-# ---------------------------------------------------------------- the supervisor ledger (434)
    scripts/sdlc.py:7687:    None for a change not held. With `held_approves` (303 R9), a hold whose yes approved the run:
    scripts/sdlc.py:7694:    if rec.get("held_approves"):
    scripts/sdlc.py:14157:        rec["held_approves"] = (
    scripts/sdlc.py:14158:            factory_records.held_approves(Path(root, rec["dir"])) if rec["held"] else None

### Call 4

Command:
    grep -n "^needs_node\|^def needs_node\|needs_node =" tests/test_board.py | head -2
Exit: 0
Output:
    2389:needs_node = pytest.mark.skipif(

### Call 5

Command:
    sed -n 5505,5512p tests/test_board.py
Exit: 0
Output:
        why = re.search(r"(?m)^\.rows \.row \.why \{([^}]*)\}", css).group(1)
        assert "text-overflow: ellipsis" in why and "overflow: hidden" in why, why


    @needs_node
    def test_a_waiting_row_ends_with_its_wait() -> None:
        """455 R7: a Waiting on others row ends with how long it has waited, from an `opened:` stamp
        as a time and from a `created:` date in whole days; with no time, nothing."""

### Call 6

Command:
    ! uv run --group dev pytest -q tests/test_board.py::test_a_waiting_row_says_why_in_plain_words
Exit: 0
Output:
                 "next": "waits on 005", "waited": 125, "waited_from": "held"},
                {**CARD, "id": "020", "waits_on": ["005", "007"], "held": None, "next": "plan mode",
                 "waited": None, "waited_from": None},
            ])  # fmt: skip
            said = [_text(r) for r in _nodes(rows, "li")]
    >       assert said == [
                "018 waits on 005 paused · starts when they land 2h 5m",
                "019 waits on 005 paused · asks when they land 2m",
                "020 waits on 005, 007 lands after",
            ], said
    E       AssertionError: ['018 waits on 005 held 2h 5m', '019 waits on 005 held 2m', '020 waits on 005, 007 depends_on']
    E       assert ['018 waits o...7 depends_on'] == ['018 waits o... lands after']
    E
    E         At index 0 diff: '018 waits on 005 held 2h 5m' != '018 waits on 005 paused · starts when they land 2h 5m'
    E         Use -v to get more diff

    tests/test_board.py:5540: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_a_waiting_row_says_why_in_plain_words - Asse...
    1 failed in 0.88s

### Call 7

Command:
    sed -n 1244,1252p scripts/board.html
Exit: 0
Output:
            `Gate queue · ${waiting.length}`),
          rows.length ? h("ol", { class: "rows" }, rows) : h("div", { class: "empty" }, "no step waits for a slot")));
    }

    // What waits on other changes (450 R7, 455 R7), from each card's `waits_on`, `held` and `waited`
    // alone: one row each, the change and what it waits on, whether a hold or its `depends_on` keeps
    // it, and how long it has waited, right-aligned (in days from a `created:` date), its next step in
    // the row's title. None while nothing waits.
    function waitingRows(changes) {

### Call 8

Command:
    grep -n '"// ---- cards"\|// ---- cards\|// ---- end cards' scripts/board.html | head
Exit: 0
Output:
    690:// ---- cards: what the page builds from the state, each node by h(), none reading the page.
    1285:// ---- end cards

### Call 9

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_waiting_row_says_why_in_plain_words
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.16s

### Call 10

Command:
    sed -n 5218,5240p tests/test_board.py; sed -n 470,490p tests/test_board_browser.py; cat tests/fixtures/board/changes/018*/runs/held.md 2>/dev/null; ls tests/fixtures/board/changes/ | grep 018
Exit: 0
Output:
        root, url = board_url
        page = chromium.new_page(viewport={"width": 1280, "height": 900})
        _loaded(page, url)
        strip = page.locator("#gate-queue")
        # 455 R4: the heading line's memory word; R7: how long the held change has waited.
        assert "mem " in strip.locator(".m-headline").inner_text(), strip.inner_text()
        row = strip.locator(".m-part", has_text="Waiting on others").locator("li")
        words = row.inner_text().split()
        assert row.count() == 1 and words[:5] == ["018", "waits", "on", "005", "held"], words
        assert row.locator(".waited").get_attribute("title") == "waiting since it was held"
        assert row.get_attribute("title").startswith("next: waits on 005 to land")
        parts = strip.locator(":scope > .m-part")
        tops = {parts.nth(i).bounding_box()["y"] for i in range(parts.count())}
        assert parts.count() == 3 and len(tops) == 1, "one row"


    @pytest.mark.browser
    HELD: 005
    SINCE: 2026-11-18T08:00:00Z
    018-draft-undo

### Call 11

Command:
    sed -n 494,502p plugins/factory/README.md; sed -n 122,128p plugins/factory/MACHINE.md
Exit: 0
Output:
      strip shows from them a meter of the pool's slots, each booked cell coloured by the kind of step
      holding it, and how many are in use, by kind of step and by measured fit or fixed weight (each
      hold says how it was admitted, and the cores it declares; `sdlc.py status` prints the same as
      its `Machine` line while any step holds slots), and the last reading, its `cpu <load>/<cores>`
      only when the reading holds both. Its third part, Waiting on others, lists each change that waits
      on another (`018 waits on 005`, `held` for a held build). Only the
      factory removes a dead hold. A step that waited (a gate, a `check`, a `precheck`, an `accept`,
      an agent session or, per command, an agent's command, a UI review's screenshots), in a change
      whose folder has `runs/`, adds a row to the change's `runs/machine-waits.jsonl`: its step and kind, when it began and ended, its seconds waiting for
    wait, with `waiting for the machine: place … · … · … · <cause>` on its hover.

    The third part, `Waiting on others · N`, is there only while a change waits on another: one row
    per such change, `018 waits on 005`, and `held` when its build is held until those land, then how
    long it has waited, since its hold, else since it was opened (in days, from a `created:` date).
    Its next step is on the row's hover.

### Call 12

Command:
    grep -rn "held\` for a held\|\`held\` when its build" docs plugins/factory/README.md plugins/factory/MACHINE.md README.md; grep -n "waiting on others\|Waiting on others" docs/FEATURES.md
Exit: 0
Output:
    173:- **`Machine strip`**: one row under the board's header: a `Machine cpu … mem …` heading over the pool's slots as a meter, the CPU load and a legend of the kinds holding slots; the gate queue, a line a waiting step; and the changes wait

### Call 13

Command:
    grep -rn "place 2 · agent\|slots full\`" tests | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 14

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_waiting_row_says_why_in_plain_words tests/test_board.py::test_a_waiting_row_ends_with_its_wait tests/test_board.py::test_the_machine_lines_are_built_as_text tests/test_board_browser.py::test_the_strip_names_what_waits_on_others tests/test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints tests/test_feature_map.py
Exit: 0
Output:
    ..................                                                       [100%]
    18 passed in 6.83s

### Call 15

Command:
    awk 'NR<=5226 && /^def test_/ {name=$0} END{}; NR==5226{print name}' tests/test_board.py
Exit: 0
Output:
    def test_the_strip_says_cpu_only_when_read() -> None:

### Call 16

Command:
    uv run --group dev pytest -q tests/test_board.py::test_the_strip_says_cpu_only_when_read
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.23s

### Call 17

Command:
    ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'its base branch and the live status line' && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '8 of 10 slots in use (gate 7' && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'every ready or waiting idea and bug' && grep -F -- '- **`Landing`**:' docs/FEATURES.md | grep -qF 'being shipped'
Exit: 0
Output:
    (Bash completed with no output)

### Call 18

Command:
    uv run --group dev ruff check scripts tests plugins && uv run --group dev ruff format --check scripts tests plugins
Exit: 0
Output:
    All checks passed!
    236 files already formatted

