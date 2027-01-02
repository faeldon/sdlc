# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 23a41ef8-8aa8-4d9b-9c89-de171a04f90e
Task: build

### Call 1

Command:
    ls .sdlc/work/849-card-shows-what-ran/ && cat .sdlc/work/849-card-shows-what-ran/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    # 849 — A factory card draws only the steps that ran, a failed gate in orange, and says where its landing is

    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    A factory card on the board draws every step of every round, whether or not it happened, so its
    rows don't say what did. Seen on a landing card with two build rounds, four patch rounds and three
    landing rounds:

    - **A failed gate looks like one that hasn't run.** `gate FAIL` is the same grey as a step still to
      come, though orange already means "this step ran and sent work back" on the same card.
    - **Most of a landing row is steps that never run.** Each ends in a grey `reviews 0/0` and
      `arbitrate`. Of this repo's 20 newest landing rounds 9 were reviewed, and of its last 129 one
      reached the arbiter. The last build round keeps a grey `arbitrate` and `rework` the same way.
    - **Some green ticks are false.** While a change waits for approval, its newest round shows
      `✓ arbitrate` and `✓ rework` by position alone. In 144 of the last 148 closed factory changes that
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/849-card-shows-what-ran/intent.md .sdlc/work/849-card-shows-what-ran/spec.md
Exit: 0
Output:
    ## Verification

    - `./check.sh` passes.
    - `uv run --group dev pytest tests/test_board.py -q -n auto --dist worksteal` passes, with `node` on the path. It includes:
      - the table's cases in `test_a_cards_rounds_are_one_block_of_rows`;
      - the extended tests named in R4, R10, R11 and R12;
      - the new tests for R6, R7 with R8, and R10's clock.
    - `SDLC_BROWSER=required uv run --group dev pytest tests/test_board_browser.py -q` passes, R13's test and the amber test's new texts among them. Install Chromium first, where it's missing, with `uv run --group dev playwright install --only-
    - `uv run --group dev pytest tests/test_modules.py -q -k ask_record` passes.
    - The `checks.md` sections `## The card names no command the person doesn't run` and `## REFERENCE.md says what the card draws` exit 0, run through `factory.py accept` at the landing.
    - The person's, not a requirement's:
      - Ship's UI pass over the fixture board, at its prompt.
      - A look at a real landing card with `uv run --quiet --script scripts/sdlc.py board` at the narrowest column and on a phone. That look is also what judges whether the hover and the label read well.

    ## Boundaries

    - **Always:** draw a cell only from a record the card already carries; tick only what the ledger vouches for; build every node with `h()`; keep patch and landing rows in their order; keep the steps still to come on a running build or patch
    - **Asks first:** any change to `column()`, `needs_of()`, `yours()`, `next_action()` or `/sdlc:status`'s wording; a word for an orange cell other than R9's, if R13's test can't pass with them; any change to the track `_progress()` gives.
    - **Never:** move a card between columns; name which change caused a red landing gate; read a pass from `runs/land-times.jsonl`; edit `plugins/factory/`; take in the landing gate's mixed typical times, or any nit not asked for.

### Call 3

Command:
    cat .sdlc/work/849-card-shows-what-ran/plan.md; ls -R .sdlc/work/849-card-shows-what-ran/build .sdlc/work/849-card-shows-what-ran/runs; git status --short; git log --oneline -3; wc -l scripts/board.html scripts/board.py scripts/run_records.py tests/test_board.py tests/test_board_browser.py
Exit: 0
Output:
    base-shots.md

    .sdlc/work/849-card-shows-what-ran/runs:
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    ?? .sdlc/work/
    4326ee86d Close 843-one-yes-one-landing
    86ed1c632 A landing yes starts one landing, autopilot's summary lists the approver's notes, and a refused file keeps its fix
    55a3e3ce4 Close 846-cards-follow-the-work
        2196 scripts/board.html
        1919 scripts/board.py
        5231 scripts/run_records.py
        9328 tests/test_board.py
         894 tests/test_board_browser.py
       19568 total

### Call 4

Command:
    grep -n "function \|STEP_WORDS\|\.step" scripts/board.html | head -200
Exit: 0
Stages: 0 0
Output:
    1849:function saying(node) {
    1858:function stored(key) {
    1861:function store(key, value) {
    1872:function applyCollapse() {
    1885:function themeNow() {
    1888:function paintTheme() {
    1900:function say(text, down) {
    1906:async function poll() {
    1930:function paint() {
    1942:async function show(change, path) {
    1967:function fileGroups(files) {
    1990:function fileList(c) {
    2014:function openDrawer(name, at) {
    2039:function openSeeds() {
    2057:function paintSeeds() {
    2066:function openDeploy(name) {
    2080:function paintDeploy() {
    2089:function closeDrawer() {
    2162:function copyFrom(e) {
    2179:function trapTab(e) {

### Call 5

Command:
    sed -n 280,360p scripts/board.html && sed -n 800,1135p scripts/board.html
Exit: 0
Output:
      return {
        meta: [h("span", { class: "num" }, c.id),
          h("span", { class: "d-pill" }, c.mode === "factory" ? "factory" : "by hand"),
          col ? h("span", { class: "d-pill" }, col.label.toLowerCase()) : null].filter(Boolean),
        title: (c.title || "").replace(/^\d+\s*—\s*/, "") || c.change,
        under: [actionRow(c), sizeLine(c), footEnd(c)].filter(Boolean),
        link: c.issue ? h("a", { class: "d-issue", href: c.issue, target: "_blank", rel: "noopener noreferrer" },
          icon("github", "GitHub"), `GitHub issue #${parseInt(c.id, 10)}`) : null,
        // The pull request it waits on (527), only as a link GitHub gave: never another scheme.
        pull: c.proposal && /^https:\/\//.test(c.proposal.url || "") ? h("a", { class: "d-issue", href: c.proposal.url,
          target: "_blank", rel: "noopener noreferrer" }, icon("github", "GitHub"), "Pull request") : null,
      };
    }

    function card(c) {
      const meta = [
        c.open_questions ? `${c.open_questions} open question(s)` : null,
        c.undone.length ? `${c.undone.length} undone` : null,
        // A factory card's findings are its open finding lines (378); one built by hand's, its
        // review's findings counted by disposition (450 R4).

### Call 6

Command:
    sed -n 1135,1210p scripts/board.html && grep -n "proposal\|machine_wait\|column" scripts/board.html | sed -n 1,80p
Exit: 0
Stages: 0 0
Output:
    1090:  return h("div", { class: `yours ${c.column}`, title: y.why, "data-yours": c.change },
    1110:// number with two neutral lowercase pills, its mode and its column; its title, its number left to
    1115:  const col = COLUMNS.find((x) => x.key === c.column);
    1125:    pull: c.proposal && /^https:\/\//.test(c.proposal.url || "") ? h("a", { class: "d-issue", href: c.proposal.url,
    1168:    c.proposal ? h("div", { class: "meta" }, c.proposal.said) : null,
    1172:    machineWait(c.machine_wait),
    1175:  const button = h("button", { class: `card ${c.column}`, type: "button", "data-change": c.change },
    1476:// A card's wait for the machine (359 R8, 455 R21), from `c.machine_wait` alone, on one line: an
    1688:  const need = st.changes.filter((c) => c.column === "needs-you").length;
    1792:  // Each column's cards; Designing's begin with the seeds being drafted, Landing's with deploys.
    1793:  const inColumn = (key) => [...(key === "designing" ? drafts : []), ...(key === "needs-you" ? yourDeploys : []), ...(key === "landing" ? landingDeploys : []), ...st.changes.filter((c) => c.column === key)];
    1794:  // The flow's columns, each its cards, or, empty, its dashed-card icon (455 R13).
    1795:  const cols = columnOrder().slice(ATTENTION.length).map((col) => {
    1796:    const cards = st.changes.filter((c) => c.column === col.key);
    1809:  const needing = [...yourDeploys, ...st.changes.filter((c) => c.column === "needs-you")];
    1810:  const stalled = st.changes.filter((c) => c.column === "stalled");
    1817:  // The attention band, a divider counting the flow, then the flow's five columns (450 R6).
    1818:  const inFlow = columnOrder().slice(ATTENTION.length).reduce((n, col) => n + inColumn(col.key).length, 0);
    1823:  // A link per state in the header, with its count, to its column: Needs you and Stalled both
    1825:  $("states").replaceChildren(...columnOrder().map((col) => h("a", { class: "state-link",

### Call 7

Command:
    sed -n 1,120p scripts/board.py && grep -n "def \|LAND_AT\|LAND_TRACK\|land_rounds\|patch_rounds\|\"run\"\|land_sinces\|unattended\|\"wait\"" scripts/board.py
Exit: 0
Output:
    1501:def _patching(entry: dict) -> dict | None:
    1503:    `patch_rounds` while it runs, at `test` or on a change a train put back at `shipped`, its live
    1507:    rows = entry.get("patch_rounds") or []
    1532:def next_action(entry: dict) -> str:
    1638:    if landing.get("kind") == "land" and landing.get("wait"):
    1724:def file_at(root: Path, change: str, rel: str) -> Path | None:
    1742:def route(root: Path, path: str, notice: str | None = None) -> tuple[int, bytes, str]:
    1767:def _signature() -> tuple | None:
    1776:def _load_pair():
    1797:    def __init__(self, name: str, error: Exception) -> None:
    1810:    def __init__(self) -> None:
    1814:    def current(self) -> tuple:
    1833:def _handler(root: Path, port: int) -> type[BaseHTTPRequestHandler]:
    1838:        def do_GET(self) -> None:
    1845:        def _refuse(self) -> None:
    1850:        def _send(self, code: int, body: bytes, kind: str, extra: dict | None = None) -> None:
    1867:        def log_message(self, *args) -> None:
    1873:def serve(root: Path, port: int) -> ThreadingHTTPServer:
    1882:def _board_on(port: int) -> dict | None:
    1893:def cmd_board(root: Path, port: int) -> int:

### Call 8

Command:
    sed -n 560,760p scripts/board.py && sed -n 820,870p scripts/board.py
Exit: 0
Output:
        return day.isoformat(), datetime(day.year, day.month, day.day, tzinfo=UTC).timestamp()


    def _size(folder: Path, rec: dict, factory: bool) -> dict:
        """A card's size (455 R15): its `tier`; `requirements`, a Tier 2's numbered requirements in a
        filled `spec.md` (`metrics.requirements()`) or a Tier 1's top-level `## Outcome` list items;
        and for a factory run the review `depth` its step record names and the builder's `model` and
        `effort` (`run_records.builder_model()`). A part not known yet is None."""
        count = 0
        if rec["tier"] == 2:
            spec = folder / "spec.md"
            if spec.is_file() and not sdlc.is_unfilled(spec):
                count = len(sdlc.metrics.requirements(spec.read_text(encoding="utf-8",
                                                                      errors="replace")))  # fmt: skip
        elif rec["tier"] == 1:
            text = (folder / "intent.md").read_text(encoding="utf-8", errors="replace")
            outcome = sdlc._section(sdlc._body_of(text), "Outcome")
            count = sum(1 for line in outcome.splitlines() if re.match(r"^[-*+]\s+", line))
        depth = None
        model = sdlc.run_records.builder_model(folder) if factory else None

### Call 9

Command:
    sed -n 125,200p scripts/board.py && sed -n 380,420p scripts/board.py && sed -n 760,822p scripts/board.py && sed -n 1060,1110p scripts/board.py && sed -n 1295,1366p scripts/board.py
Exit: 0
Output:
        if typical and elapsed is not None:
            fraction = round(min(elapsed / typical, CAP), 3)
        # The change it waits on by its number, as a card names a change.
        waits = re.sub(r"\b(\d{3,})-[a-z0-9][a-z0-9-]*", r"\1", rec["waits"] or "")
        return {
            "kind": "land", "steps": steps, "round": rec["round"], "limit": rec["limit"],
            "moves": rec["moves"], "step": step, "after": rec["after"] if stopped else None,
            "patched": rec["patched"] if stopped else None,
            "train": f"{rec['train']['k']} of {rec['train']['n']}" if rec["train"] else None,
            "wait": f"waiting to {waits}" if step == "wait" and waits else None,
            "paused": False, "stopped": stopped, "early": None,
            "problems": rec["problems"], "elapsed": elapsed,
            "typical": typical if fraction is not None else None, "fraction": fraction,
            "samples": found["samples"] if fraction is not None else None, "plan": None,
            "basis": basis if fraction is not None else None,
            "running": not stopped and fraction is None, "unattended": False,
        }  # fmt: skip


    def typical_times(home: Path, trunk: str | None) -> dict:

### Call 10

Command:
    grep -n "def card_reading\|def patch_round_rows\|def gate_of\|def read_gate_attempts\|def land_sinces\|PATCH_GATE_RE\|def read_patch_ask\|def empty_card_reading\|def land_rounds\|def _land_rounds\|land_rounds\|LAND_TIMES\b\|LAND_TIMES =" scripts/run_records.py
Exit: 0
Output:
    373:LAND_TIMES = Path("runs") / "land-times.jsonl"
    1282:PATCH_GATE_RE = re.compile(r"^GATE: (\S+) attempt (\d+)\s*$")
    2110:    PATCH_UNTRACKED_RE, PATCH_OPENED_RE, PATCH_CAUSE_RE, PATCH_GATE_RE, PATCH_TERMS_RE,
    2125:def patch_round_rows(
    2297:def card_reading(folder: Path, problems: list[str], ledger: Path | None = None) -> dict:
    2319:    land_rounds = [_round(folder, "land", n, unrun, [], ledger) for n in sorted(landed)]
    2362:        "findings": read["findings"], "land_rounds": land_rounds,
    2368:def empty_card_reading() -> dict:
    2375:        "land_rounds": [], "unbuilt": [], "patch": None, "patch_rounds": [],
    2434:def gate_of(folder: Path, kind: str, n: int, ledger: Path | None) -> str | None:
    2584:        sinces = land_sinces(_text_or_empty(folder / LAND_TIMES))
    3220:    (`accept_check_times()`, 619); `check_steps`, the seconds of the `checks` rows of `LAND_TIMES`;
    3221:    `resolves`, the `resolve` rows of `LAND_TIMES`; `conflicts`, the files `CONFLICTS` names; and
    3262:    land_times = read_land_times(show(LAND_TIMES.as_posix()) or "")
    3554:def land_sinces(text: str) -> list[datetime]:
    3803:def read_gate_attempts(text: str) -> list[dict]:

### Call 11

Command:
    sed -n 1270,1300p scripts/run_records.py && sed -n 2095,2470p scripts/run_records.py
Exit: 0
Output:
        return verdicts[-1] if verdicts else None


    def accept_verdict(folder: Path) -> str | None:
        """The verdict of the last attempt in the landing's acceptance record (`LAND_ACCEPT`), `PASS`
        or `FAIL`; None before one ran, or when its last attempt has no verdict line."""
        try:
            attempts = gate_attempts(folder / LAND_ACCEPT)
        except OSError:
            return None
        return attempts[-1]["verdict"] if attempts else None


    def reviewed(folder: Path, n: int) -> int:
        """How many replies in `reviews/round-<n>/` hold a verdict `opening()` reads, `verified.md`
        aside."""
        count = 0
        for file in (folder / "reviews" / f"round-{n}").glob("*.md"):
            if file.name == VERIFIED:
                continue

### Call 12

Command:
    grep -n "def _patch_end\|def _patch_asked\|def _vouched_record\|def patch_ask_builds" scripts/run_records.py; sed -n "$(grep -n 'def _patch_end' scripts/run_records.py | cut -d: -f1),+40p" scripts/run_records.py; sed -n 3550,3570p scripts/run_records.py; sed -n 3800,3830p scripts/run_records.py; grep -n "def read_patch_ask" -A40 plugins/factory/scripts/*.py | head -60
Exit: 0
Output:
    plugins/factory/scripts/factory.py-4596-            continue
    plugins/factory/scripts/factory.py-4597-        if m := run_records.PATCH_CAUSE_RE.match(line):
    plugins/factory/scripts/factory.py-4598-            out["cause"] = m.group(1)
    plugins/factory/scripts/factory.py-4599-            continue
    plugins/factory/scripts/factory.py-4600-        if m := run_records.PATCH_GATE_RE.match(line):
    plugins/factory/scripts/factory.py-4601-            out["gate"] = {"file": m.group(1), "attempt": int(m.group(2))}
    plugins/factory/scripts/factory.py-4602-            continue
    plugins/factory/scripts/factory.py-4603-        if m := run_records.PATCH_TERMS_RE.match(line):
    plugins/factory/scripts/factory.py-4604-            out["terms"].setdefault(m.group(1), set()).add(m.group(2))
    plugins/factory/scripts/factory.py-4605-            continue
    plugins/factory/scripts/factory.py-4606-        if m := run_records.PATCH_ANSWER_RE.match(line):
    plugins/factory/scripts/factory.py-4607-            out["answers"].append(m.group(1))
    plugins/factory/scripts/factory.py-4608-        elif m := run_records.PATCH_KEPT_RE.match(line):
    plugins/factory/scripts/factory.py-4609-            out["kept"].append({"round": m.group(1), "role": m.group(2), "change": m.group(3)})
    plugins/factory/scripts/factory.py-4610-        elif m := run_records.PATCH_DIRECTION_RE.match(line):
    plugins/factory/scripts/factory.py-4611-            out["directions"].append(m.group(1))
    plugins/factory/scripts/factory.py-4612-        elif m := run_records.PATCH_BASE_RE.match(line):
    plugins/factory/scripts/factory.py-4613-            if out["base"] is not None:
    plugins/factory/scripts/factory.py-4614-                return None
    plugins/factory/scripts/factory.py-4615-            out["base"] = m.group(1)

### Call 13

Command:
    grep -rn "GATE: \|attempt {\|\"gate\"\]\[\"file\"\]\|gate\[\"file\"\]" plugins/factory/scripts/*.py | head -20; grep -n "test_core_reads_an_ask_record_as_the_factory_does" -A60 tests/*.py | head -90
Exit: 0
Stages: 0 0
Output:
    tests/test_modules.py-4169-def test_core_reads_unbuilt_answers_as_the_factory_does(tmp_path, capsys, monkeypatch) -> None:
    tests/test_modules.py-4170-    """456 R4: `run_records.unbuilt()` reads the R1, R2 and R28 fixtures as `factory.py`'s
    tests/test_modules.py-4171-    `unbuilt_answers()` does, with the records ledger; with none, no directed or answered record or
    tests/test_modules.py-4172-    done patch round counts, erring towards Needs you; `patch_reading()` agrees with
    tests/test_modules.py-4173-    `patch_state()`, and with no ledger reads no patch round."""
    tests/test_modules.py-4174-    import test_factory_decisions as decisions
    tests/test_modules.py-4175-    from factory_helpers import factory
    tests/test_modules.py-4176-
    tests/test_modules.py-4177-    records = _load("run_records_unbuilt_pin", RECORDS_PY)
    tests/test_modules.py-4178-    root, folder = decisions._unbuilt_fixture(tmp_path / "r1")
    tests/test_modules.py-4179-    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    tests/test_modules.py-4180-    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
    tests/test_modules.py-4181-    without = {u["id"] for u in records.unbuilt(folder)}
    tests/test_modules.py-4182-    # No ledger: no directed or answered record (D6, D18) nor a done patch round (D9) counts.
    tests/test_modules.py-4183-    assert without - {u["id"] for u in factory.unbuilt_answers(root, folder)} == {"D6", "D9", "D18"}
    tests/test_modules.py-4184-
    tests/test_modules.py-4185-    # R28: a BUILT line after the raise in its own round's report, read alike, ledger or none.
    tests/test_modules.py-4186-    root, folder = decisions._raised_and_built_fixture(tmp_path / "r28")
    tests/test_modules.py-4187-    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    tests/test_modules.py-4188-    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)

### Call 14

Command:
    sed -n 940,965p plugins/factory/scripts/patch_round.py; sed -n 1105,1120p plugins/factory/scripts/patch_round.py; grep -n "^ASKS" -A40 tests/test_modules.py | head -50
Exit: 0
Stages: 0 0
Output:
    4139-    root = tmp_path / "repo"
    4140-    folder = root / ".sdlc" / "work" / "516-patch-asks"
    4141-    (folder / "build").mkdir(parents=True)
    4142-    subprocess.run(["git", "init", "-q", str(root)], check=True)
    4143-    for k, text in enumerate(ASKS, 1):
    4144-        path = factory.patch_path(folder, k, "ask")
    4145-        path.write_text(text, encoding="utf-8", newline="\n")
    4146-        factory._vouch(root, folder, path, text)
    4147-    ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    4148-    rows = {r["round"]: r for r in records.patch_round_rows(folder, ledger)}
    4149-    assert sorted(rows) == list(range(1, len(ASKS) + 1)), rows
    4150-    for k in rows:
    4151-        ask = factory.read_patch_ask(folder, k)
    4152-        want = ask and {
    4153-            "answers": ask["answers"], "directions": ask["directions"],
    4154-            "kept": [f"{x['round']} {x['role']}" for x in ask["kept"]],
    4155-        }  # fmt: skip
    4156-        assert rows[k]["builds"] == want, (k, rows[k]["builds"], ask)
    4157-    assert rows[1]["builds"] == {"answers": ["D6"], "directions": ["R1"], "kept": ["land-1 code"]}
    4158-    assert [k for k in rows if rows[k]["builds"] is None] == [4, 5, 6]

### Call 15

Command:
    grep -n "\"file\": " plugins/factory/scripts/train.py plugins/factory/scripts/landing.py | head -20
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/train.py:1703:                "cause": "gate", "gate": {"file": red["file"], "attempt": red["attempt"]},
    plugins/factory/scripts/train.py:2345:            red_at = {"file": tip_red["file"], "attempt": tip_red["attempt"]}
    plugins/factory/scripts/train.py:2850:                "exit": attempt["exit"], "file": f"{name}/{path.relative_to(folder).as_posix()}",
    plugins/factory/scripts/train.py:2881:                "file": f"{name}/{path.relative_to(folder).as_posix()}",

### Call 16

Command:
    grep -n "def _run_cards\|def test_a_cards_rounds_are_one_block_of_rows\|def test_a_patch_row_says_each_step\|def test_a_cards_foot_says_opened_run_cost_and_quiet\|def test_a_landings_notes_say_its_place_wait_and_moves\|def test_the_page_says_unattended_only_from_the_lock\|def test_the_drawer_shows_a_rounds_table\|def _card_of\|def _node\|NODE" tests/test_board.py
Exit: 0
Output:
    3106:def _nodes(tree, tag: str | None = None) -> list[dict]:
    3565:def test_a_landings_notes_say_its_place_wait_and_moves() -> None:
    3762:def test_the_page_says_unattended_only_from_the_lock() -> None:
    6562:def _run_cards(call: str, given: object) -> object:
    7610:def test_a_cards_foot_says_opened_run_cost_and_quiet() -> None:
    7684:def test_a_cards_rounds_are_one_block_of_rows() -> None:
    7748:def test_the_drawer_shows_a_rounds_table() -> None:
    8860:def test_a_patch_row_says_each_step() -> None:

### Call 17

Command:
    sed -n 6540,6640p tests/test_board.py; sed -n 3090,3130p tests/test_board.py
Exit: 0
Output:
                    found.append(n)
                found += _nodes(n["kids"], tag)
        return found


    def _text(tree) -> str:
        if isinstance(tree, str):
            return tree
        if isinstance(tree, list):
            return "".join(_text(n) for n in tree)
        return _text(tree["kids"])


    MARKDOWN = """\
    ---
    id: 005
    stage: build
    ---

    # 005 — Share drafts

### Call 18

Command:
    sed -n 7600,7800p tests/test_board.py
Exit: 0
Output:
    @needs_node
    def test_a_round_that_sent_work_back_takes_the_changes_tone() -> None:
        """568: a past round whose reviewer said CHANGES has its reviews cell in the changes tone, and
        its arbitrate cell when the arbiter kept anything; a clean round stays as it was; the words
        never change. A landing round, a patch round and the round under way's done reviews cell read
        the same; in the drawer's table a CHANGES cell and a kept arbiter take the tone."""
        rows = _run_cards(
            "[pastRow(input[0], 'B1', true), pastRow(input[1], 'B2', false),"
            " pastRow(input[0], 'L1', false)]",
            [ROUND_ONE, CLEAN_ROUND],
        )
        sent, clean, land = (_tones(r) for r in rows)
        assert sent["✓ reviews 2/2"] == "step done changes", sent
        assert sent["✓ arbitrate"] == "step done changes", sent
        assert sent["✓ gate"] == "step done", sent
        assert clean == {"✓ build": "step done", "✓ gate": "step done",
                         "✓ reviews 2/2": "step done", "✓ arbitrate": "step done",
                         "rework": "step todo"}, clean  # fmt: skip
        assert land["✓ reviews 2/2"] == land["✓ arbitrate"] == "step done changes", land
        patch = {**ROUND_ONE, "state": "done", "why": None, "builds": PATCH_BUILDS}

### Call 19

Command:
    sed -n 7800,7830p tests/test_board.py; sed -n 8820,8960p tests/test_board.py
Exit: 0
Output:
    THEIRS = {"change": "012-sort-drafts", "title": "Sort the drafts",
              "said": "approved by 1, checks passing", "url": "https://github.com/o/r/pull/12",
              "command": "sdlc.py checkout 012"}  # fmt: skip


    @needs_node
    def test_the_remote_section_shows_each_teammate_s_pull_request() -> None:
        """536 R15, R18: under the flow, in a section of its own: a card with the title, the state, the
        link and the command, whose button copies it; why some may be missing, with or without a card;
        and no section when there is nothing to say."""
        note = "GitHub's open pull requests couldn't be read: boom"
        states = [
            _state(),
            _state(remote_changes=[THEIRS], remote_note=None),
            _state(remote_changes=[], remote_note=note),
            _state(remote_changes=[], remote_note=None),
        ]
        drive = """
          const drawn = input.map((st) => { render(st); return copyOf($("remote")); });
          render(input[1]);

### Call 20

Command:
    grep -n "def _patch_row\|def _patching_of\|^PATCH_BUILDS" -A22 tests/test_board.py | head -80; sed -n 3565,3620p tests/test_board.py; sed -n 3762,3800p tests/test_board.py
Exit: 0
Output:
            _closed(repo, name, 1, rows, land_gates=(40.0,))
        samples = board.history_samples(repo, "main")
        assert samples[("land-review", 1, None)]["060-draft-a"] == [90, 70]
        assert samples[("land-arbitrate", 1, None)]["060-draft-a"] == [30]
        assert samples[("land-gate", 1, None)]["060-draft-a"] == [40.0]
        assert samples[("approve", 1, None)]["060-draft-a"] == [15]
        table = board.typical_times(repo, "main")
        assert table["land-gate/1"] == {"seconds": 40, "samples": 3}
        _landing_at(repo, "gate", since="2000-01-01T00:00:00Z")
        progress = _cards(repo)["030-draft-land"]["progress"]
        assert (progress["typical"], progress["fraction"], progress["samples"]) == (40, 0.95, 3)


    @pytest.mark.portable
    def test_the_page_labels_a_landing_track_and_says_why_it_stopped() -> None:
        """133: a stop's problems are in the drawer's Yours section (457 R6, R11), from a landing's
        track alone; the page's row and notes for a landing are run under node in
        `test_a_landings_notes_say_its_place_wait_and_moves`."""
        card = {"stage": "test", "column": "needs-you", "needs": ["landing stopped at gate"],
                "land_stop": {"after": "gate", "problems": ["red"]},

### Call 21

Command:
    ls tests/fixtures/board/ tests/fixtures/board/changes/ && cat tests/fixtures/board/build.sh | head -150
Exit: 0
Stages: 0 0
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

### Call 22

Command:
    for d in tests/fixtures/board/changes/0*; do echo "== $d"; (cd $d && find . -type f | sort | tr '\n' ' '); echo; done; cat tests/fixtures/board/changes/gates
Exit: 0
Output:
    ./build/round-1.md ./decision.md ./dropped.md ./intent.md ./runs/builder.sessions ./spec.md
    == tests/fixtures/board/changes/011-draft-preview
    ./build/round-1.md ./findings.md ./intent.md ./reviews/round-1/code.md ./runs/builder.sessions
    == tests/fixtures/board/changes/012-draft-publish
    ./build/round-1.md ./decision.md ./intent.md ./reviews/land-1/behaviour.md ./reviews/round-1/code.md ./runs/builder.sessions ./runs/land-step.md
    == tests/fixtures/board/changes/013-draft-rename
    ./build/round-1.md ./intent.md ./runs/builder.sessions ./runs/step.md ./runs/stopped.md
    == tests/fixtures/board/changes/014-draft-notify
    ./build/round-1.gate.md ./build/round-1.md ./build/round-2.md ./intent.md ./reviews/round-1/code.md ./reviews/round-1/verified.md ./reviews/round-2/code.md ./reviews/round-2/verified.md ./runs/builder.sessions ./runs/step.md
    == tests/fixtures/board/changes/015-draft-filters
    ./intent.md ./runs/spec-writer.sessions ./spec.md
    == tests/fixtures/board/changes/016-draft-folders
    ./intent.md ./runs/costs.jsonl ./runs/spec-draft.md ./runs/spec-writer.sessions ./spec.md
    == tests/fixtures/board/changes/017-draft-sort
    ./build/round-1.md ./intent.md ./runs/builder.sessions ./runs/owed.md
    == tests/fixtures/board/changes/018-draft-undo
    ./intent.md ./runs/held.md
    # The hand gates build.sh runs, by change: pass or fail.
    003-draft-export fail
    004-draft-search pass

### Call 23

Command:
    cd tests/fixtures/board/changes/012-draft-publish && for f in $(find . -type f | sort); do echo "--- $f"; cat $f; done; cd ../014-draft-notify && cat build/round-1.gate.md runs/step.md
Exit: 0
Output:
    Last 2 lines of its output:
        FAILED tests/test_notify.py::test_sends_once
        1 failed, 11 passed

    ## Attempt 2

    Verdict: PASS
    Build: 8c1d0e2f4a6b7c93
    Exit: 0
    Seconds: 39.8
    Command: ./check.sh
    Last 1 lines of its output:
        12 passed
    STEP: approve
    ROUND: 2
    LIMIT: 3
    REVIEWERS: code
    SINCE: @NOW@
    - STUCK: code: src/notify.py:8: send once per reader
    - UNTESTABLE: R1: the notification reads well in a mail client, judged by eye

### Call 24

Command:
    cd <path-to-clone>/.claude/worktrees/849-card-shows-what-ran && sed -n 1,120p tests/test_board_browser.py && grep -n "def test_\|012-draft\|014-draft" tests/test_board_browser.py
Exit: 0
Output:
    292:    name = "014-draft-notify"
    317:def test_a_cards_problems_fold_under_it(board_url, chromium) -> None:
    343:def test_the_register_count_opens_the_seeds_view(board_url, chromium) -> None:
    386:def test_a_machine_wait_shows_on_its_card(board_url, chromium) -> None:
    460:def test_the_header_reads_in_order(board_url, chromium) -> None:
    486:def test_the_attention_band_leads_the_flow(board_url, chromium) -> None:
    528:def test_an_empty_attention_band_is_one_quiet_line(board_url, chromium) -> None:
    550:def test_the_strip_names_what_waits_on_others(board_url, chromium) -> None:
    573:def test_cards_collapse_and_expand(board_url, chromium) -> None:
    601:    name = "014-draft-notify"
    622:def test_the_theme_switch_is_remembered(board_url, chromium) -> None:
    652:def test_the_seeds_drawer_filters_from_the_left(board_url, chromium) -> None:
    728:def test_the_next_seeds_copy_says_copied(board_url, chromium) -> None:
    738:def test_the_next_seeds_copy_says_when_it_failed(board_url, chromium) -> None:
    747:def test_the_row_opens_the_drawer_at_yours(board_url, chromium) -> None:
    778:def test_the_yours_command_copies(board_url, chromium) -> None:
    803:def test_the_change_drawer_groups_its_files(board_url, chromium) -> None:
    811:    name = "014-draft-notify"
    860:def test_a_round_that_sent_work_back_reads_amber(board_url, chromium) -> None:
    884:def test_a_cards_size_line_names_its_builder(board_url, chromium) -> None:

### Call 25

Command:
    sed -n 120,170p tests/test_board_browser.py && sed -n 855,894p tests/test_board_browser.py; grep -rn "fixture\|019\|018-draft" tests/test_board.py | grep -i "fixtures/board\|FIXTURE\|018-draft\|len(.*changes" | head -20
Exit: 0
Stages: 0 0 0
Output:
        assert labels[2:] == ["light review", "builder model opus, high effort"], labels
        assert "opus" in size.inner_text() and "light" in size.inner_text()
    tests/test_board.py:94:@pytest.fixture
    tests/test_board.py:601:    cases = json.loads((ROOT / "tests" / "fixtures" / "opening-cases.json").read_text("utf-8"))
    tests/test_board.py:695:@pytest.fixture
    tests/test_board.py:1190:    folder = _change(repo, "018-draft-spec", 2, "plan", "Draft spec")
    tests/test_board.py:1194:    assert cards["018-draft-spec"]["progress"] is None
    tests/test_board.py:1765:# A patch report saying the answers `TICKED` and its kin give are built (456 R1), so a fixture's
    tests/test_board.py:2263:FIXTURE = ROOT / "tests" / "fixtures" / "board"
    tests/test_board.py:2267:def test_the_board_fixture_stops_as_the_factory_writes() -> None:
    tests/test_board.py:2268:    """120 (decision-1): the shots are rendered from the fixture, so each stop record in it is
    tests/test_board.py:2271:    assert records, "the fixture holds a stopped run"
    tests/test_board.py:2281:def test_the_board_fixture_lands_as_the_factory_writes() -> None:
    tests/test_board.py:2282:    """133: each landing record in the fixture is what `land_step_text()` writes for its fields."""
    tests/test_board.py:2284:    assert records, "the fixture holds a landing"
    tests/test_board.py:2296:def test_the_board_fixture_shows_every_card_state(tmp_path: Path, monkeypatch) -> None:
    tests/test_board.py:2298:    a card can show, built by the fixture's own script, so a screenshot shows them all."""
    tests/test_board.py:4353:    cases = json.loads((ROOT / "tests" / "fixtures" / "land-record-cases.json").read_text("utf-8"))
    tests/test_board.py:7042:    # The ledger above replaced the fixture's vouch of its built answer (456).
    tests/test_board.py:9193:@pytest.fixture(scope="module")

### Call 26

Command:
    sed -n 2260,2380p tests/test_board.py
Exit: 0
Output:
        assert max(reasons) >= 2, "a run stopped early, with reasons to fold"
        assert any(
            len(c["problems"]) >= 2 and max(map(len, c["problems"])) > 120 for c in cards.values()
        ), "a card with long problems"
        assert _git(repo, "status", "--porcelain") == "", "the main checkout is left clean"


    # ---------------------------------------------------------------- what each card needs (107)

    TICKED = (
        "# Decisions\n\n"
        "- [x] D1 (code round 1, blocking): keep drafts 30 days? → decided: 30\n"
        "- [x] D2 (builder round 1, default): page at 50 → decided: 50\n"
        "- [x] R1 (person, restart): try the other store\n"
    )


    @pytest.mark.portable
    def test_an_answered_escalation_is_ready_to_ship(repo) -> None:
        """R5: every ledger line ticked and no Reconsider section: Ready to ship, marked answered."""

### Call 27

Command:
    echo "cpus=$SDLC_CPUS"; which node; timeout 600 uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_board.py -k "rounds_are_one_block or patch_row_says or foot_says_opened or landings_notes_say or unattended_only_from_the_lock or drawer_shows_a_rounds_table or sent_work_back_takes" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    cpus=1
    <home>/.local/share/mise/installs/node/lts/bin/node
    bringing up nodes...
    bringing up nodes...

    .......                                                                  [100%]
    7 passed in 4.99s

### Call 28

Command:
    sed -n 1475,1490p scripts/run_records.py; sed -n 2575,2595p scripts/run_records.py; grep -n "patch_ask_builds\|land_sinces" tests/test_modules.py | head; sed -n 2840,2860p plugins/factory/scripts/train.py
Exit: 0
Output:
            for i, attempt in enumerate((factory.read_gate_file(path) or {"attempts": []})["attempts"],
                                        1):  # fmt: skip
                if not attempt["build"] or not stacked.startswith(attempt["build"]):
                    continue
                if (name, stacked, i) in seen:
                    continue
                seen.add((name, stacked, i))
                builds.append({
                    "change": name, "commit": stacked, "attempt": i, "verdict": attempt["verdict"],
                    "exit": attempt["exit"], "file": f"{name}/{path.relative_to(folder).as_posix()}",
                })  # fmt: skip
        return forged


    def _read_gates(main: Path, state: dict, trees: dict[str, Path]) -> list[str]:
        """Every attempt in the live changes' current gate files that gated a stacked commit of the
        train, recorded once each in the state (`gates`), oldest first; and each file the script
        didn't write (`factory.vouched()`), as `<change>/<record>`, copied from never."""
        seen = {(g["change"], g["commit"], g["attempt"]) for g in state["gates"]}
        forged = []

### Call 29

Command:
    sed -n 2440,2480p tests/test_modules.py; sed -n 2540,2560p tests/test_modules.py
Exit: 0
Output:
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
        "UI_DEFAULTS", "_park_deadline_at", "mend_running", "waiting_on", "held_step",
    }  # fmt: skip

### Call 30

Command:
    grep -n "^def _worktree\|^def _vouch\|^PATCH_ASK\|^def _cards\|^def _landing_at\|^def _write\b\|^def _write(" -A14 tests/test_board.py | head -120
Exit: 0
Stages: 0 0
Output:
    8162-    _write(folder / "build" / "round-1.md", "Built.\n\n## Evidence\n\n$ ./check.sh\nexit: 0\n")
    8163-    _write(folder / "reviews" / "round-1" / "code.md", "VERDICT: PASS\n")
    8164-    _write(folder / "decision.md", "DECISION: READY\n\nIt does what the spec says.\n")
    8165-    _write(folder / "decisions.md", "# Decisions\n\n"
    --
    8665:PATCH_ASK = "ANSWER: D6\nDIRECTION: R1\nKEPT: land-1: code: say it louder\n" + PATCH_BASE
    8666-PATCH_BUILDS = {"answers": ["D6"], "directions": ["R1"], "kept": ["land-1 code"]}
    8667-GREEN = "GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\n"
    8668-RED = "GATE: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\n"
    8669-
    8670-
    8671-def _patch_at(repo: Path, folder: Path, k: int, report=False, gate=None, vouch_gate=True,
    8672-              reviews=(), end=None, vouch_ask=True) -> None:  # fmt: skip
    8673-    """Patch round `k` of `folder` as far as its records say: its ask record (vouched or not), a
    8674-    builder report, a gate record (vouched or not), reviewers' replies, and an end record."""
    8675-    ask = f"build/patch-{k}.ask.md"
    8676-    _vouch(repo, folder, ask, PATCH_ASK) if vouch_ask else _write(folder / ask, PATCH_ASK)
    8677-    if report:
    8678-        _write(folder / "build" / f"patch-{k}.md", "Patched.\n- BUILT: D6: built\n")
    8679-    if gate:

### Call 31

Command:
    grep -n "def _run_time" -A12 scripts/run_records.py; grep -n "land-times\|LAND_TIMES" tests/test_board.py | head -8; sed -n 3344,3365p tests/test_board.py; grep -n "READ_AT\b =" tests/test_board.py; grep -n "def state(" -A30 scripts/board.py | grep -n "now" 
Exit: 0
Stages: 0 0
Output:
            factory.land_step_text(out, since, after, list(problems)),
        )
        return folder


    LANDS = {
        "checks": ["current", "todo", "todo", "todo", "todo", "todo", "todo"],
        "cases": ["current", "todo", "todo", "todo", "todo", "todo", "todo"],
        "ship": ["current", "todo", "todo", "todo", "todo", "todo", "todo"],
        "rebase": ["done", "current", "todo", "todo", "todo", "todo", "todo"],
        "resolve": ["done", "current", "todo", "todo", "todo", "todo", "todo"],
        "gate": ["done", "done", "current", "todo", "todo", "todo", "todo"],
        # 470: the slow gate (`gate --land --build`), at the gate's position, labelled its own.
        "build": ["done", "done", "current", "todo", "todo", "todo", "todo"],
        # 145 R26: the acceptance checks rerun after the commit, a position of their own.
        "recheck": ["done", "done", "done", "current", "todo", "todo", "todo"],
    6664:READ_AT = datetime(2026, 12, 18, 10, tzinfo=UTC).timestamp()
    8:207-    now = datetime.now(UTC).timestamp()
    24:223-        _entry(root, home, f, trunk, issues, now, history, rebasing=f.name in rebasing,
    30:229-    _mark_waits(changes, now)

### Call 32

Command:
    sed -n 6430,6450p tests/test_board.py; grep -n "RUN_TIME_FORMAT =" scripts/run_records.py
Exit: 0
Output:
               + _cost_row("approver", "2026-11-17T11:00:00Z", "2026-11-17T11:05:00Z"))  # fmt: skip
        decided = records.run_span(folder, "test", True)
        assert decided == {"started": _epoch("2026-11-17T10:00:00Z"),
                           "ended": _epoch("2026-11-17T11:05:00Z")}, decided  # fmt: skip
        assert records.run_span(folder, "build", True)["ended"] is None, "only at test or past it"

        _write(folder / records.LAND_TIMES, json.dumps(
            {"step": "ship", "round": 1, "since": "2026-11-17T11:30:00Z"}) + "\n")  # fmt: skip
        _write(folder / records.COSTS, (folder / records.COSTS).read_text(encoding="utf-8")
               + _cost_row("approver", "2026-11-17T11:40:00Z", "2026-11-17T11:45:00Z"))  # fmt: skip
        assert records.run_span(folder, "shipped", True)["ended"] == _epoch("2026-11-17T11:05:00Z"), (
            "a landing's approver row is the landing's, not the run's"
        )

        cards = _cards(repo)
        run = cards["003-draft-export"]["run"]
        assert run == {"started": _epoch("2026-11-17T10:00:00Z"),
                       "ended": _epoch("2026-11-17T11:05:00Z"), "elapsed": 3900}, run  # fmt: skip
        assert cards["001-reopen-drafts"]["run"] is None, "a change built by hand has no run"
    3371:RUN_TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"

### Call 33

Command:
    sed -n 8712,8735p tests/test_board.py
Exit: 0
Output:
        _patch_at(repo, folder, 8)
        card = _cards(repo)["060-patch-rows"]
        assert card["patch_rounds"] == [
            _patch_row(1, True, "PASS", "done", ["code", "docs"]),
            _patch_row(2, True, "PASS", "done"),
            _patch_row(3, True, "FAIL", "stopped", why="the gate was red three times"),
            _patch_row(5, True, "FAIL", "running"),
            _patch_row(6, True, "PASS", "running", ["code"]),
            _patch_row(7, True, None, "running"),
            _patch_row(8, False, None, "running"),
        ], card["patch_rounds"]
        assert card["patch"] == {"round": 8, "state": "running", "why": None}
        assert (card["patching"]["round"], card["patching"]["step"]) == (8, "build"), card["patching"]
        # A ledger that won't read vouches for nothing: no rows at all.
        assert sdlc.run_records.patch_round_rows(folder, None) == []


    def _patching_of(row: dict, stage: str = "test", put_back: bool = False) -> dict | None:
        return board._patching({"stage": stage, "put_back": put_back, "patch_rounds": [
            _patch_row(1, True, "PASS", "done"), row]})  # fmt: skip

### Call 34

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    old = '''def _patch_row(k: int, built: bool, gate, state: str, reviews=(), why=None) -> dict:
        replies = {role: {"verdict": "PASS", "changes": 0} for role in reviews}
        return {"round": k, "built": built, "reviews": replies, "verified": None, "gate": gate,
                "state": state, "why": why, "builds": PATCH_BUILDS}  # fmt: skip
    '''
    new = '''def _patch_row(k: int, built: bool, gate, state: str, reviews=(), why=None) -> dict:
        replies = {role: {"verdict": "PASS", "changes": 0} for role in reviews}
        return {"round": k, "built": built, "reviews": replies, "verified": None, "gate": gate,
                "state": state, "why": why, "builds": PATCH_BUILDS, "answers": None}  # fmt: skip
    '''
    assert old in s
    s = s.replace(old, new)
    anchor = '''    # A ledger that won't read vouches for nothing: no rows at all.
        assert sdlc.run_records.patch_round_rows(folder, None) == []
    '''
    add = anchor + '''

    def _asks_gate(file: str, attempt: int) -> str:
        """A train round's ask record opened for the red at `file`'s attempt `attempt`."""
        return f"OPENED-BY: train 2027-01-01T00:00:00Z\\nCAUSE: gate\\nGATE: {file} attempt {attempt}\\n" + (
            PATCH_BASE
        )


    @pytest.mark.portable
    def test_a_landing_gate_is_answered_only_by_its_own_done_round(repo) -> None:
        """849 R6: a landing round's `answered` is the newest done patch round whose vouched ask names
        this change's own `build/land-<n>.gate.md` at its last attempt: never one naming an earlier
        attempt, another change's file, an unvouched ask or a stopped round. Each row's `answers` is
        what its ask names of this change's own landing gates."""
        name = "062-draft-answered"
        folder = _worktree(repo, name, 1, "test", factory=True)
        two = "GATE: FAIL\\n\\n## Attempt 1\\n\\nVerdict: FAIL\\n\\n## Attempt 2\\n\\nVerdict: FAIL\\n"
        _vouch(repo, folder, "build/land-1.gate.md", two)
        own = f"{name}/build/land-1.gate.md"
        _patch_at(repo, folder, 1, report=True, gate=GREEN, end="done", asked=_asks_gate(own, 1))
        _patch_at(repo, folder, 2, report=True, gate=GREEN, end="done",
                  asked=_asks_gate("099-draft-other/build/land-1.gate.md", 2))  # fmt: skip
        _patch_at(repo, folder, 3, report=True, gate=GREEN, end="done", vouch_ask=False,
                  asked=_asks_gate(own, 2))  # fmt: skip
        _patch_at(repo, folder, 4, report=True, gate=RED, end="stop", asked=_asks_gate(own, 2))
        card = _cards(repo)[name]
        assert [r["answers"] for r in card["patch_rounds"]] == [
            {"round": 1, "attempt": 1}, None, {"round": 1, "attempt": 2}
        ], card["patch_rounds"]  # fmt: skip
        [land] = card["land_rounds"]
        assert (land["gate"], land["answered"]) == ("FAIL", None), land
        _patch_at(repo, folder, 5, report=True, gate=GREEN, end="done", asked=_asks_gate(own, 2))
        _patch_at(repo, folder, 6, report=True, gate=GREEN, end="done", asked=_asks_gate(own, 1))
        [land] = _cards(repo)[name]["land_rounds"]
        assert land["answered"] == 5, land
    '''
    assert anchor in s
    s = s.replace(anchor, add, 1)
    p.write_text(s)
    EOF
    grep -n "^PATCH_BASE" tests/test_board.py
Exit: 0
Output:
    8664:PATCH_BASE = "BASE-TREE: " + "a" * 40 + "\n"

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    anchor = '''    [land] = _cards(repo)[name]["land_rounds"]
        assert land["answered"] == 5, land
    '''
    add = anchor + '''

    @pytest.mark.portable
    def test_a_landing_card_carries_its_landing_clock(repo) -> None:
        """849 R10: a card whose track is a landing's carries `land_clock`, from the earliest `since`
        in `runs/land-times.jsonl`, else its land-step record's `SINCE:`, timed to now; a build's card
        carries none."""
        records = sdlc.run_records
        timed = _landing_at(repo, "gate", since="2026-11-17T12:00:00Z")
        rows = [{"step": "ship", "round": 2, "since": "2026-11-17T11:30:00Z"},
                {"step": "ship", "round": 1, "since": "2026-11-17T10:00:00Z"}]  # fmt: skip
        _write(timed / records.LAND_TIMES, "".join(json.dumps(r) + "\\n" for r in rows))
        _landing_at(repo, "review", since="2026-11-17T12:00:00Z", name="031-draft-step")
        building = _worktree(repo, "032-draft-build", 1, "build", factory=True)
        _write(building / "runs" / "step.md", "STEP: gate\\nROUND: 1\\nLIMIT: 3\\nSINCE:\\n")
        before = time.time()
        cards = _cards(repo)
        for name, since in (("030-draft-land", "2026-11-17T10:00:00Z"),
                            ("031-draft-step", "2026-11-17T12:00:00Z")):  # fmt: skip
            clock = cards[name]["land_clock"]
            assert clock["since"] == since, (name, clock)
            assert abs(clock["elapsed"] - (before - _epoch(since))) < 60, (name, clock)
        assert cards["032-draft-build"]["progress"]["kind"] == "build"
        assert cards["032-draft-build"].get("land_clock") is None
    '''
    assert anchor in s
    s = s.replace(anchor, add, 1)
    p.write_text(s)
    EOF
    grep -n "^import time\|^def _epoch" tests/test_board.py
Exit: 0
Output:
    19:import time
    6399:def _epoch(text: str) -> float:

### Call 36

Command:
    timeout 600 uv run --group dev pytest -q -p no:xdist tests/test_board.py -k "answered_only_by_its_own or carries_its_landing_clock or patch_round_rows_read_each_state" 2>&1 | grep -E "Error|assert|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    >       assert card["patch_rounds"] == [
    E       AssertionError: [{'round': 1, 'built': True, 'reviews': {'code': {'verdict': 'PASS', 'changes': 0}, 'docs': {'verdict': 'PASS', 'chang...'PASS', 'changes': 0}}, 'verified': None, ...}, {'round': 7, 'built': True, 'reviews': {}, 'ver
    E       assert [{'round': 1,...ne, ...}, ...] == [{'round': 1,...ne, ...}, ...]
    tests/test_board.py:8716: AssertionError
    >       assert [r["answers"] for r in card["patch_rounds"]] == [
    E       KeyError: 'answers'
    tests/test_board.py:8756: KeyError
    E           KeyError: 'land_clock'
    tests/test_board.py:8784: KeyError
    3 failed, 820 deselected in 3.24s

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/run_records.py")
    s = p.read_text()
    old = '''def patch_round_rows(
        folder: Path, ledger: Path | None, unrun: dict[str, str] | None = None
    ) -> list[dict]:
        """Each patch round whose ask record `ledger` vouches for, in order, as a card's row (516
        R11): its records read as `_round()` reads a build or landing round's (`build/patch-<k>.md`,
        its vouched gate, `reviews/patch-<k>/`), its `state` and `why` by `patch_reading()`'s rule
        (`_patch_end()`), and `builds`, the ids its ask record names (`patch_ask_builds()`). No row
        for an unvouched ask record, and none with no ledger."""
        rows = []
        for k in _patch_asked(folder):
            name = {key: rel.format(k=k) for key, rel in PATCH_RECORDS.items()}
            ask = _vouched_record(folder, name["ask"], ledger)
            if ask is None:
                continue
            row = _round(folder, "patch", k, unrun or {}, [], ledger)
            rows.append({**row, **_patch_end(folder, name, ledger), "builds": patch_ask_builds(ask)})
        return rows
    '''
    new = '''def patch_ask_gate(text: str) -> dict | None:
        """The red landing gate an ask record's round was opened for, `{file, attempt}`, its
        `PATCH_GATE_RE` line as `factory.py`'s `read_patch_ask()` reads it (pinned); None with none."""
        for line in text.splitlines():
            if m := PATCH_GATE_RE.match(line):
                return {"file": m.group(1), "attempt": int(m.group(2))}
        return None


    def _answers(folder: Path, ask: str) -> dict | None:
        """Which of change `folder`'s own landing gates its ask record's round answers (849 R6),
        `{round, attempt}`, only for a `GATE:` line naming `<change>/build/land-<n>.gate.md` of this
        change: another change's red is the stack's, never matched."""
        gate = patch_ask_gate(ask)
        m = gate and re.fullmatch(rf"{re.escape(folder.name)}/build/land-(\\d+)\\.gate\\.md", gate["file"])
        return {"round": int(m.group(1)), "attempt": gate["attempt"]} if m else None


    def patch_round_rows(
        folder: Path, ledger: Path | None, unrun: dict[str, str] | None = None
    ) -> list[dict]:
        """Each patch round whose ask record `ledger` vouches for, in order, as a card's row (516
        R11): its records read as `_round()` reads a build or landing round's (`build/patch-<k>.md`,
        its vouched gate, `reviews/patch-<k>/`), its `state` and `why` by `patch_reading()`'s rule
        (`_patch_end()`), `builds`, the ids its ask record names (`patch_ask_builds()`), and
        `answers`, the landing gate of this change it was opened for (`_answers()`, 849 R6), None for
        an ask record that won't read. No row for an unvouched ask record, and none with no ledger."""
        rows = []
        for k in _patch_asked(folder):
            name = {key: rel.format(k=k) for key, rel in PATCH_RECORDS.items()}
            ask = _vouched_record(folder, name["ask"], ledger)
            if ask is None:
                continue
            row = _round(folder, "patch", k, unrun or {}, [], ledger)
            builds = patch_ask_builds(ask)
            answers = _answers(folder, ask) if builds is not None else None
            rows.append({**row, **_patch_end(folder, name, ledger), "builds": builds,
                         "answers": answers})  # fmt: skip
        return rows


    def _answered(folder: Path, n: int, rows: list[dict], ledger: Path | None) -> int | None:
        """The newest done patch round of `rows` whose `answers` names landing round `n`'s vouched
        gate at its last attempt (849 R6), by its number; None with none. No pass is read from
        `LAND_TIMES`, which nothing vouches for."""
        text = _vouched_record(folder, f"build/land-{n}.gate.md", ledger)
        last = len(read_gate_attempts(text)) if text is not None else 0
        done = [r["round"] for r in rows if r["state"] == "done"
                and r["answers"] == {"round": n, "attempt": last}]  # fmt: skip
        return max(done) if last and done else None
    '''
    assert old in s
    s = s.replace(old, new)
    old2 = '''    land_rounds = [_round(folder, "land", n, unrun, [], ledger) for n in sorted(landed)]
    '''
    new2 = '''    patch_rows = patch_round_rows(folder, ledger, unrun)
        land_rounds = [
            {**_round(folder, "land", n, unrun, [], ledger),
             "answered": _answered(folder, n, patch_rows, ledger)}
            for n in sorted(landed)
        ]  # fmt: skip
    '''
    assert old2 in s
    s = s.replace(old2, new2)
    old3 = '''        "patch_rounds": patch_round_rows(folder, ledger, unrun),
        }  # fmt: skip'''
    new3 = '''        "patch_rounds": patch_rows,
        }  # fmt: skip'''
    assert old3 in s
    s = s.replace(old3, new3)
    p.write_text(s)
    EOF
    grep -n "^import re\|^import" scripts/run_records.py | head
Exit: 0
Stages: 0 0
Output:
    4:imports `sdlc.py`. Both read a run's records (its decision, ledger, rounds, gate records, step and
    55:import getpass
    56:import hashlib
    57:import json
    58:import re
    59:import tempfile

### Call 38

Command:
    sed -n 1295,1320p scripts/board.py; grep -n "def read_land_step" -A5 scripts/run_records.py | head
Exit: 0
Stages: 0 0
Output:
        path = folder / sdlc.run_records.LAND_STEP
        rec = sdlc.run_records.read_land_step(path.read_text(encoding="utf-8", errors="replace"))
        if rec is None:
            problems.append(f"{sdlc.run_records.LAND_STEP.as_posix()} doesn't open with STEP:")
            return None
        renamed = sdlc.run_records.RENAMED
        step = renamed.get(rec["step"], rec["step"])
        rec["after"] = renamed.get(rec["after"], rec["after"]) if rec["after"] else rec["after"]
        stopped = step in sdlc.run_records.LAND_STOPS
        at = LAND_AT.get(rec["after"] or "", LAND_AT.get(step, 0)) if stopped else LAND_AT.get(step)
        if at is None:
            return None
        named = rec["after"] if stopped else step
        steps = []
    2724:def read_land_step(text: str) -> dict | None:
    2725-    """`runs/land-step.md`'s fields, as `factory.py`'s `read_land_step()` reads them (a test pins
    2726-    the two), or None when it doesn't open with a `STEP:` line."""
    2727-    lines = text.splitlines()
    2728-    step = STEP_RE.match(lines[0]) if lines else None
    2729-    if not step:

### Call 39

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.py")
    s = p.read_text()
    old = '''    entry["run"] = (
            {**span, "elapsed": max(0, round((span["ended"] or now) - span["started"]))}
            if span
            else None
        )
    '''
    new = old + '''    # The landing's own clock (849 R10), beside the run's, only on a landing's track.
        entry["land_clock"] = (
            read("its landing's times", lambda: _land_clock(folder, now), None)
            if (entry.get("progress") or {}).get("kind") == "land"
            else None
        )
    '''
    assert old in s
    s = s.replace(old, new)
    old2 = '''def _gate_as_recorded('''
    new2 = '''def _land_clock(folder: Path, now: float) -> dict | None:
        """How long a landing has taken (849 R10), `{since, elapsed}`: from the earliest `since` in
        `runs/land-times.jsonl` (`run_records.land_sinces()`, the mark close times a landing from),
        else its land-step record's `SINCE:`, to `now`, stops and restarts included. None with
        neither."""
        times = folder / sdlc.run_records.LAND_TIMES
        text = times.read_text(encoding="utf-8", errors="replace") if times.is_file() else ""
        sinces = sdlc.run_records.land_sinces(text)
        if sinces:
            since = min(sinces).strftime(sdlc.run_records.RUN_TIME_FORMAT)
        else:
            step = folder / sdlc.run_records.LAND_STEP
            rec = sdlc.run_records.read_land_step(step.read_text(encoding="utf-8", errors="replace"))
            since = rec["since"] if rec else None
        start = _since(since)
        return None if start is None else {"since": since, "elapsed": max(0, round(now - start))}


    def _gate_as_recorded('''
    assert old2 in s
    s = s.replace(old2, new2, 1)
    p.write_text(s)
    EOF
    timeout 600 uv run --group dev pytest -q -p no:xdist tests/test_board.py -k "answered_only_by_its_own or carries_its_landing_clock or patch_round_rows_read_each_state" 2>&1 | grep -E "Error|assert|passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    3 passed, 820 deselected in 2.47s

### Call 40

Command:
    timeout 600 uv run --group dev pytest -q -p no:xdist tests/test_board.py -k "answered_only_by_its_own" 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'round': 1, 'built': False, 'reviews': {}, 'verified': None, ...}
    E       assert ('FAIL', 4) == ('FAIL', None)
    E
    E         At index 1 diff: 4 != None
    E         Use -v to get more diff

### Call 41

Command:
    timeout 600 uv run --group dev pytest -q -p no:xdist tests/test_board.py -k "answered_only_by_its_own" 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [{'round': 1, 'built': True, 'reviews': {}, 'verified': None, ...}, {'round': 2, 'built': True, 'reviews': {}, 'verified': None, ...}, {'round': 4, 'built': True, 'reviews': {}, 'verified': None, ...}]
    E       assert [{'round': 1,...'attempt': 2}] == [{'round': 1,...'attempt': 2}]
    E
    E         At index 1 diff: {'round': 1, 'attempt': 2} != None
    E         Use -v to get more diff

### Call 42

Command:
    timeout 600 uv run --group dev pytest -q -p no:xdist tests/test_board.py -k "carries_its_landing_clock" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ('030-draft-land', {'since': '2026-11-17T11:30:00Z', 'elapsed': 3945565})
    E           assert '2026-11-17T11:30:00Z' == '2026-11-17T10:00:00Z'
    E
    E             - 2026-11-17T10:00:00Z

### Call 43

Command:
    timeout 600 uv run --group dev pytest -q -p no:xdist tests/test_board.py -k "answered_only_by_its_own or carries_its_landing_clock" 2>&1 | tail -1; git diff --stat
Exit: 0
Output:
    2 passed, 821 deselected in 0.71s
     scripts/board.py       | 24 +++++++++++++++++
     scripts/run_records.py | 53 ++++++++++++++++++++++++++++++++-----
     tests/test_board.py    | 71 ++++++++++++++++++++++++++++++++++++++++++++++----
     3 files changed, 136 insertions(+), 12 deletions(-)

### Call 44

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    s = p.read_text()
    old = '''    "ANSWER: D4\\n",
        BASE_TREE + BASE_TREE,
    ]
    '''
    new = '''    "ANSWER: D4\\n",
        BASE_TREE + BASE_TREE,
        # 849 R6: a train round opened for this change's own red landing gate, and one for another's.
        "OPENED-BY: train 2027-01-01T00:00:00Z\\nCAUSE: gate\\n"
        "GATE: 516-patch-asks/build/land-2.gate.md attempt 3\\n" + BASE_TREE,
        "CAUSE: gate\\nGATE: 099-draft-other/build/land-1.gate.md attempt 1\\n" + BASE_TREE,
    ]
    '''
    assert old in s
    s = s.replace(old, new)
    old = '''    reads as `run_records.<name>`; `patch_round_rows()` reads each ask fixture's answers,
        directions and kept lines as `read_patch_ask()` does, and none from one it won't read."""'''
    new = '''    reads as `run_records.<name>`; `patch_round_rows()` reads each ask fixture's answers,
        directions and kept lines as `read_patch_ask()` does, and none from one it won't read; and
        its `answers` (849 R6) is `read_patch_ask()`'s `gate` when that names this change's own
        landing gate, else None."""'''
    assert old in s
    s = s.replace(old, new)
    old = '''        assert rows[k]["builds"] == want, (k, rows[k]["builds"], ask)
        assert rows[1]["builds"] == {"answers": ["D6"], "directions": ["R1"], "kept": ["land-1 code"]}
        assert [k for k in rows if rows[k]["builds"] is None] == [4, 5, 6]
    '''
    new = '''        assert rows[k]["builds"] == want, (k, rows[k]["builds"], ask)
            red = (ask or {}).get("gate")
            own = red and re.fullmatch(rf"{folder.name}/build/land-(\\d+)\\.gate\\.md", red["file"])
            answers = {"round": int(own.group(1)), "attempt": red["attempt"]} if own else None
            assert rows[k]["answers"] == answers, (k, rows[k]["answers"], ask)
        assert rows[1]["builds"] == {"answers": ["D6"], "directions": ["R1"], "kept": ["land-1 code"]}
        assert [k for k in rows if rows[k]["builds"] is None] == [4, 5, 6]
        assert [k for k in rows if rows[k]["answers"]] == [7], "only this change's own red"
    '''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "^import re" tests/test_modules.py; timeout 600 uv run --group dev pytest -q -p no:xdist tests/test_modules.py -k ask_record 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    15:import re
    .                                                                        [100%]
    1 passed, 255 deselected in 0.61s

### Call 45

Command:
    timeout 600 uv run --group dev pytest -q -p no:xdist tests/test_modules.py -k ask_record 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: (7, {'round': 2, 'attempt': 4}, {'answers': [], 'kept': [], 'directions': [], 'base': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', ...})
    E           assert {'round': 2, 'attempt': 4} == {'round': 2, 'attempt': 3}
    E

### Call 46

Command:
    sed -n "$(grep -n '^def _progress' scripts/board.py | cut -d: -f1),+110p" scripts/board.py | grep -n "label\|state\|reviews" | head -40
Exit: 0
Output:
    62:        state = "done" if i < at else "todo" if i > at else "paused" if paused else "current"
    63:        label = name
    65:            label = "fixing"
    67:            label = "directed"
    69:            state = "parked"
    70:            label = sdlc.park_line(entry["parked"]) if entry.get("parked") else "parked"
    73:            label = f"reviews {sdlc.run_records.reviewed(folder, rnd)}/{len(rec['reviewers'])}"
    77:                label += f", builder skipped {', '.join(s['role'] for s in skipped)}"
    81:                label += f", left out {', '.join(s['role'] for s in left)}"
    86:            label = f"approve ({', '.join(kinds)})"
    87:        step_row = {"name": name, "state": state, "label": label}

### Call 47

Command:
    sed -n "$(( $(grep -n '^def _progress' scripts/board.py | cut -d: -f1) + 55 )),+40p" scripts/board.py
Exit: 0
Output:
                    label += f", builder skipped {', '.join(s['role'] for s in skipped)}"
                # The UI reviewers the round left out, their shots the base's (651 R14), named the same
                # way, after the builder's skips.
                if left := rec.get("left_out"):
                    label += f", left out {', '.join(s['role'] for s in left)}"
                if skipped or left:
                    said = [*(skipped or []), *(left or [])]
                    title = "; ".join(f"{s['role']}: {s['why']}" for s in said)
            if name == "approve" and kinds:
                label = f"approve ({', '.join(kinds)})"
            step_row = {"name": name, "state": state, "label": label}
            steps.append({**step_row, "title": title} if title else step_row)
        running = step in AT
        start = rec.get("at") or _since(rec["since"])
        elapsed = max(0, round(now - start)) if running and start is not None else None
        key = "rework" if step in ("fix", "direct") else step
        found, basis = (
            _typical(history, key, entry["tier"], rec.get("depth")) if running else (None, None)
        )
        typical = found["seconds"] if found else None

### Call 48

Command:
    sed -n "$(grep -n '^function machineWait' scripts/board.html | cut -d: -f1),+16p" scripts/board.html; grep -n "machine_wait\":\|machine_wait=" tests/test_board.py | head -3; grep -n "LAND_STOPS =" -A2 scripts/run_records.py
Exit: 0
Output:
      if (!w) return null;
      const cause = w.cause in CAUSE_WORDS ? w.cause : "unknown";
      const said = `waiting for the machine: place ${w.place} · ${w.kind} · ${dur(w.waited)} · ${w.said || CAUSE_WORDS[cause]}`;
      return h("div", { class: "machine-wait", title: said },
        icon("hourglass", "waiting for the machine"), `#${w.place} · ${plural(w.weight, "slot")} ·`,
        icon(`cause-${cause}`, CAUSE_WORDS[cause]), dur(w.waited));
    }

    // How old the Machine strip's reading may be before its words read `stale` (459): a step takes a
    // reading only as it waits for slots, so between steps none is taken, and a reading older than
    // five minutes says too little of the machine now to be drawn as current.
    const MACHINE_STALE_SECONDS = 300;

    // Bytes as GB of 2³⁰, to one decimal (464 R7), as `status`'s `_gb()` says them; `whole` drops a
    // trailing `.0`, as a memory's has reads (`of 32`).
    function gb(bytes, whole) {
    4776:        {**CARD, "machine_wait": wait},
    301:LAND_STOPS = ("stop", "eject")
    302-# The `AFTER:` of the stop `train --begin` records for a change it leaves out (583), which no
    303-# landing step names: `needs_of()` words that stop from its problem, the reason and the way on.

### Call 49

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    start = s.index("@needs_node\ndef test_a_cards_rounds_are_one_block_of_rows() -> None:")
    end = s.index("@needs_node\ndef test_the_drawer_shows_a_rounds_table() -> None:")
    new = '''def _passes(*roles: str) -> dict:
        return {role: {"verdict": "PASS", "changes": 0} for role in roles}


    def _rnd(n: int, gate="PASS", reviews=None, verified=None, built=True) -> dict:
        """A round's record as `card_reading()` gives it."""
        return {"round": n, "built": built, "gate": gate, "reviews": reviews or {},
                "verified": verified}  # fmt: skip


    def _building(rnd: int, step: str, labels=None, gate=None) -> dict:
        """A build round's track at `step`, as `_progress()` gives it, each step's label its name but
        for `labels`; `gate`, its gate step as `_gate_as_recorded()` says a verdict other than PASS."""
        steps = _track(board.TRACK, board.AT[step], (labels or {}).get(step))
        for s in steps:
            s["label"] = (labels or {}).get(s["name"], s["label"])
            if s["name"] == "gate" and gate:
                s.update(state="todo", label=f"gate {gate}", verdict=gate)
            elif s["name"] == "gate" and s["state"] == "done":
                s["verdict"] = "PASS"
        return {"kind": "build", "round": rnd, "limit": 3, "step": step, "early": None,
                "steps": steps, "fraction": None, "elapsed": None}  # fmt: skip


    def _landing(rnd, step: str, stopped: bool = False, **more: object) -> dict:
        """A landing's track at `step` (or stopped after it), as `_land_progress()` gives it."""
        at = board.LAND_AT[step]
        steps = []
        for i, name in enumerate(board.LAND_TRACK):
            state = "done" if i < at else "todo" if i > at else "stopped" if stopped else "current"
            steps.append({"name": name, "state": state,
                          "label": board.LAND_LABEL.get(step, name) if i == at else name})  # fmt: skip
        return {"kind": "land", "round": rnd, "limit": 3, "moves": 0, "step": "stop" if stopped
                else step, "after": step if stopped else None, "steps": steps, "early": None,
                "fraction": None, "elapsed": None, "stopped": stopped, "problems": [],
                **more}  # fmt: skip


    SENT_BACK = {**ROUND_ONE}  # code CHANGES 2, test PASS; the arbiter kept 1
    ROUND_CASES = [
        pytest.param({**CARD, "rounds": [_rnd(1, reviews=_passes("code", "test"))], "built": [1],
                      "progress": _building(1, "approve", {"review": "reviews 2/2"})},
                     "B1", ["✓ build", "✓ gate", "✓ reviews 2/2"], set(), id="R1a"),
        pytest.param({**CARD, "rounds": [_rnd(1, reviews=_passes("code", "test"),
                                              verified={"kept": 0, "dropped": 1})], "built": [1],
                      "progress": _building(1, "approve", {"review": "reviews 2/2"})},
                     "B1", ["✓ build", "✓ gate", "✓ reviews 2/2", "✓ arbitrate"], set(), id="R1b"),
        pytest.param({**CARD, "rounds": [SENT_BACK, _rnd(2, reviews=_passes("code"))], "built": [1, 2],
                      "progress": _building(2, "review", {"review": "mending code"})},
                     "B2", ["✓ build", "✓ gate", "now: mending code", "arbitrate", "rework"], set(),
                     id="R1c"),
        pytest.param({**CARD, "rounds": [SENT_BACK, _rnd(2, reviews=_passes("code"))], "built": [1, 2],
                      "progress": _building(2, "review", {"review": "reviews 1/2"})},
                     "B2", ["✓ build", "✓ gate", "now: reviews 1/2", "arbitrate", "rework"], set(),
                     id="R1-reviewing"),
        pytest.param({**CARD, "rounds": [SENT_BACK, _rnd(2, reviews=_passes("code"))], "built": [1, 2]},
                     "B1", ["✓ build", "✓ gate", "✓ reviews 2 · 1 asked for changes",
                            "✓ arbiter kept 1", "✓ rework"],
                     {"✓ reviews 2 · 1 asked for changes", "✓ arbiter kept 1"}, id="R2a"),
        pytest.param({**CARD, "stage": "shipped", "rounds": [_rnd(1, reviews=_passes("code"))],
                      "built": [1], "progress": _landing(1, "gate"), "land_rounds": []},
                     "B1", ["✓ build", "✓ gate", "✓ reviews 1"], set(), id="R2b"),
        pytest.param({**CARD, "rounds": [_rnd(1, gate=None)], "built": [1]},
                     "B1", ["✓ build", "gate –"], set(), id="R2c"),
        pytest.param({**CARD, "stage": "shipped", "rounds": [_rnd(1)], "progress": _landing(2, "ship"),
                      "land_rounds": [_rnd(1, gate=None, built=False)]},
                     "L1", None, set(), id="R3a"),
        pytest.param({**CARD, "stage": "shipped", "rounds": [_rnd(1)], "progress": _landing(2, "ship"),
                      "land_rounds": [_rnd(1, gate="FAIL", reviews=_passes("code"), built=False)]},
                     "L1", ["✗ gate", "✓ reviews 1"], {"✗ gate"}, id="R3b"),
        pytest.param({**CARD, "stage": "shipped", "rounds": [_rnd(1)],
                      "progress": _landing(1, "review", train="1 of 2"),
                      "land_rounds": [_rnd(1, gate=None, built=False)]},
                     "L1", ["now: review"], set(), id="R3c"),
        pytest.param({**CARD, "rounds": [_rnd(1, gate="FAIL", reviews=_passes("code"))], "built": [1],
                      "progress": _building(1, "review", {"review": "reviews 0/1"}, gate="FAIL")},
                     "B1", ["✓ build", "✗ gate", "now: reviews 0/1", "arbitrate", "rework"],
                     {"✗ gate"}, id="R5a"),
        pytest.param({**CARD, "stage": "test", "rounds": [_rnd(1)],
                      "patch_rounds": [_patch_row(1, True, "FAIL", "stopped", why="red three times"),
                                       _patch_row(2, True, "PASS", "done")]},
                     "P1", ["✓ build", "✗ gate", "stopped"], {"✗ gate", "stopped"}, id="R5b"),
        pytest.param({**CARD, "rounds": [_rnd(1, reviews=_passes("code"),
                                              verified={"kept": 2, "dropped": 0})], "built": [1]},
                     "B1", ["✓ build", "✓ gate", "✓ reviews 1", "✓ arbiter kept 2"],
                     {"✓ arbiter kept 2"}, id="R9a"),
    ]  # fmt: skip


    @needs_node
    @pytest.mark.parametrize(("c", "label", "cells", "orange"), ROUND_CASES)
    def test_a_cards_rounds_are_one_block_of_rows(c, label, cells, orange) -> None:
        """455 R19, 849 R1, R2, R3, R5, R9: a card's rounds are one block of rows, `B<n>`, then
        `P<k>`, then `L<n>`, each step's state in words. A finished row draws only the steps its
        records show ran, and the round under way ticks only what ran, keeping its live step and the
        steps still to come; a landing row draws no grey step, and none at all with nothing left. A
        failed gate reads `✗ gate` in the failed state with a title and a label, and each orange cell
        says in words what sent work back."""
        got = _run_cards("roundRows(input)", {"land_rounds": [], "patch_rounds": [], **c})
        rows = {_cells(r)[0]: r for r in _nodes(got) if r["attrs"].get("class") == "round-row"}
        if cells is None:
            assert label not in rows, _cells(rows[label])
            return
        assert _cells(rows[label])[1] == cells, _cells(rows[label])
        spans = [n for n in rows[label]["kids"] if isinstance(n, dict)][1:]
        classes = {_text(n): n["attrs"]["class"].split() for n in spans}
        assert {t for t, k in classes.items() if "changes" in k or "failed" in k} == orange, classes
        for n in spans:
            if "failed" in n["attrs"]["class"].split():
                assert n["attrs"].get("title") and n["attrs"].get("aria-label"), n["attrs"]


    @needs_node
    def test_a_rounds_cells_say_each_verdict_in_their_titles() -> None:
        """455 R19: the reviews' title names each verdict, the gate's its record; an under-way round's
        done reviews cell that sent work back says so in words (849 R9); one `→ now:` line ends the
        block."""
        c = {**CARD, "rounds": [SENT_BACK, _rnd(2, gate=None, reviews=_passes("code"))],
             "built": [1, 2], "land_rounds": [], "progress": _building(2, "review",
                                                                       {"review": "reviews 1/2"})}
        got = _run_cards("roundRows(input)", c)
        cells = [(_text(n), n["attrs"].get("title")) for n in _nodes(got, "span")
                 if n["attrs"].get("class", "").startswith("step ")]  # fmt: skip
        assert ("✓ reviews 2 · 1 asked for changes", "code: CHANGES 2, test: PASS") in cells, cells
        assert ("now: reviews 1/2", "code: PASS") in cells, cells
        assert [t for t in cells if t[0] == "✓ gate"] == [("✓ gate", "gate: PASS")] * 2, cells
        now = [_text(n) for n in _nodes(got) if n["attrs"].get("class") == "now-line"]
        assert now == ["→ now: reviews 1/2"], now
        arbitrating = {**c, "rounds": [SENT_BACK], "built": [1], "progress": _building(1, "arbitrate")}
        said = _tones(_run_cards("roundRows(input)", arbitrating))
        assert said["✓ review · 1 asked for changes"] == "step done changes", said


    '''
    s = s[:start] + new + s[end:]
    p.write_text(s)
    EOF
    grep -n "^def _cells\|^def _tones\|^def _patch_row\|^ROUND_ONE\|^ROUND_CASES" tests/test_board.py
Exit: 0
Output:
    7666:ROUND_ONE = {"round": 1, "built": True, "gate": "PASS",
    7722:ROUND_CASES = [
    7844:def _tones(tree) -> dict[str, str]:
    8761:def _patch_row(k: int, built: bool, gate, state: str, reviews=(), why=None) -> dict:
    8983:def _cells(row) -> tuple[str, list[str]]:

### Call 50

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    pr = '''def _patch_row(k: int, built: bool, gate, state: str, reviews=(), why=None) -> dict:
        replies = {role: {"verdict": "PASS", "changes": 0} for role in reviews}
        return {"round": k, "built": built, "reviews": replies, "verified": None, "gate": gate,
                "state": state, "why": why, "builds": PATCH_BUILDS, "answers": None}  # fmt: skip


    '''
    assert pr in s
    s = s.replace(pr, "")
    pb = 'PATCH_BUILDS = {"answers": ["D6"], "directions": ["R1"], "kept": ["land-1 code"]}\n'
    assert pb in s
    s = s.replace(pb, "")
    s = s.replace("def _passes(*roles: str) -> dict:", pb + "\n\n" + pr + "def _passes(*roles: str) -> dict:", 1)
    s = s.replace('SENT_BACK = {**ROUND_ONE}  # code CHANGES 2, test PASS; the arbiter kept 1\n', '')
    s = s.replace("SENT_BACK", "ROUND_ONE")
    s = s.replace('''    c = {**CARD, "rounds": [ROUND_ONE, _rnd(2, gate=None, reviews=_passes("code"))],''', '''    c = {**CARD, "rounds": [ROUND_ONE, _rnd(2, reviews=_passes("code"))],''')
    p.write_text(s)
    EOF
    uv run --group dev ruff format tests/test_board.py tests/test_modules.py scripts/run_records.py scripts/board.py >/dev/null; uv run --group dev ruff check tests/test_board.py tests/test_modules.py scripts/ 2>&1 | tail -5; timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "rounds_are_one_block or say_each_verdict" 2>&1 | grep -E "^FAILED|passed|failed|rror" | head -30
Exit: 0
Stages: 1 0 0
Output:
    tests/test_board.py:7794: AssertionError
            failed gate reads `✗ gate` in the failed state with a title and a label, and each orange cell
    E       AssertionError: ('B1', ['✓ build', 'gate –', 'reviews 0/0', 'arbitrate', 'rework'])
    tests/test_board.py:7794: AssertionError
            failed gate reads `✗ gate` in the failed state with a title and a label, and each orange cell
    E           AssertionError: ('L1', ['gate –', 'reviews 0/0', 'arbitrate'])
    tests/test_board.py:7792: AssertionError
            failed gate reads `✗ gate` in the failed state with a title and a label, and each orange cell
    E       AssertionError: ('L1', ['gate FAIL', '✓ reviews 1/1', 'arbitrate'])
    tests/test_board.py:7794: AssertionError
            failed gate reads `✗ gate` in the failed state with a title and a label, and each orange cell
    E       AssertionError: ('L1', ['gate –', 'now: review', 'arbitrate'])
    tests/test_board.py:7794: AssertionError
            failed gate reads `✗ gate` in the failed state with a title and a label, and each orange cell
    E       AssertionError: ('B1', ['✓ build', 'gate FAIL', 'now: reviews 0/1', 'arbitrate', 'rework'])
    tests/test_board.py:7794: AssertionError
            failed gate reads `✗ gate` in the failed state with a title and a label, and each orange cell
    E       AssertionError: ('P1', ['✓ build', 'gate FAIL', 'reviews 0', 'stopped'])
    tests/test_board.py:7794: AssertionError
    [This command modified 1 file you've previously read: tests/test_board.py. Call Read before editing.]

### Call 51

Command:
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "rounds_are_one_block or say_each_verdict" -rA 2>&1 | grep -E "^(PASSED|FAILED)" | cut -c1-120
Exit: 0
Stages: 1 0 0
Output:
    PASSED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R1c]
    PASSED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R1-reviewing]
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R1a] - ...
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R1b] - ...
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R2a] - ...
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R2b] - ...
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R2c] - ...
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R3a] - ...
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R3b] - ...
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R3c] - ...
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R5a] - ...
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R5b] - ...
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R9a] - ...
    FAILED tests/test_board.py::test_a_rounds_cells_say_each_verdict_in_their_titles

### Call 52

Command:
    sed -n 560,580p scripts/board.html
Exit: 0
Output:
    // Every node is made here, its text set with textContent: nothing from the state is parsed as HTML.
    function h(tag, attrs, ...children) {
      const el = document.createElement(tag);
      for (const [k, v] of Object.entries(attrs || {})) {
        if (v === null || v === undefined || v === false) continue;
        if (k === "class") el.className = v;
        else el.setAttribute(k, v === true ? "" : String(v));
      }
      for (const c of children.flat()) {
        if (c === null || c === undefined || c === false) continue;
        el.append(c instanceof Node ? c : document.createTextNode(String(c)));
      }
      return el;
    }

    // The one maker of SVG nodes (455 R14): each by name in the SVG namespace, each attribute set
    // alone. It parses no markup; its children are nodes it made.
    const SVG_NS = "http://www.w3.org/2000/svg";
    function svgEl(tag, attrs, ...children) {

### Call 53

Command:
    grep -n "ATTEMPT_VERDICT_RE =" scripts/run_records.py
Exit: 0
Output:
    3743:ATTEMPT_VERDICT_RE = re.compile(r"^Verdict: (PASS|FAIL)\s*$")

### Call 54

Command:
    grep -n "round-row\|round-rows\|now-line" scripts/board.html | head; sed -n 826,836p scripts/board.html
Exit: 0
Output:
    275:.round-row { display: flex; gap: 3px; align-items: center; flex-wrap: wrap; }
    276:.round-row .r { color: var(--muted); font-size: 11px; width: 26px; font-variant-numeric: tabular-nums; }
    277:.now-line { font-size: 12px; color: var(--accent); font-weight: 600; }
    889:  return h("div", { class: "round-row" }, h("span", { class: "r" }, label),
    911:  return h("div", { class: "round-row" }, h("span", { class: "r" }, label),
    935:    rows.push(h("div", { class: "round-row" }, h("span", { class: "r", title: build.limit ? `of ${build.limit}` : null }, `B${now}`),
    948:  const parts = rows.length ? [h("div", { class: "round-rows" }, rows)] : [];
    954:    parts.push(h("div", { class: "now-line" }, `→ now: patching · ${c.patching.label}`));
    957:    parts.push(h("div", { class: "now-line" }, `→ now: ${land ? `landing${p.round ? ` L${p.round}` : ""} · ` : ""}${said}`));
      if (m < 60) return `${m}m`;
      if (m < 1440) return `${Math.floor(m / 60)}h ${m % 60}m`;
      return `${Math.floor(m / 1440)}d ${Math.floor((m % 1440) / 60)}h`;
    }

    // How far a factory run has got (455 R19): one row a round, `B<n>` then a landing's `L<n>`, each
    // step's state said in its text, never by colour alone, the current round's live step marked;
    // then `→ now:` and the step under way, its time against what it typically takes (never drawn
    // past the server's cap), the plan's files touched, and a landing's place, wait and moves; on a
    // stop its problems are the card's fold (`fold()`).
    const STEP_WORDS = { done: "✓ ", current: "now: ", paused: "waiting on you: ", parked: "⏸ ", stopped: "stopped: ", todo: "" };

### Call 55

Command:
    cat > /tmp/849-cells.js <<'EOF'
    // One step's cell in a round's row: its state in words, then its label; `tone`, a class beside
    // the state, never in its place (568: `changes`, a step that ran and sent work back, or, 849 R8,
    // a stop that no longer needs the person); `aria`, its label where its words need more said.
    function stepCell(state, label, title, tone, aria) {
      return h("span", { class: `step ${state}${tone ? ` ${tone}` : ""}`, title: title || null,
        "aria-label": aria || null }, `${STEP_WORDS[state] || ""}${label}`);
    }

    // Whether any of a round's reviewers said CHANGES (568), as the tone of its reviews cell.
    function saidChanges(r) {
      return Object.values(r ? r.reviews : {}).some((v) => v.verdict === "CHANGES") ? "changes" : null;
    }

    // A round's reviews, each reviewer's verdict, as the reviews cell's title.
    function reviewsSaid(r) {
      const said = Object.entries(r ? r.reviews : {}).map(([role, v]) => `${role}: ${v.verdict === "CHANGES"
        ? `CHANGES ${v.changes}` : v.verdict === "UNRUN" ? "unrun, its commands were refused for the machine's room" : v.verdict}`);
      return said.length ? said.join(", ") : "no reply yet";
    }

    // What sent a round's work back, in words (849 R9): ` · <k> asked for changes`, else nothing.
    function askedFor(r) {
      const k = Object.values(r ? r.reviews : {}).filter((v) => v.verdict === "CHANGES").length;
      return k ? ` · ${k} asked for changes` : "";
    }

    // A round's gate cell from its vouched record (849 R5, R6): `✓ gate`; `✗ gate`, failed, its hover
    // and label saying so, a landing's that it ran on the stack, never which change caused it, and
    // `, then P<k>` once a done patch round answered it; with none, `gate –` on a build round alone.
    function gateCell(r, kind) {
      if (r && r.gate === "PASS") return stepCell("done", "gate", "gate: PASS");
      if (r && r.gate === "FAIL") {
        const then = r.answered ? `, then P${r.answered}` : "";
        const said = kind === "land"
          ? `the landing gate failed; it ran on the stack, not this change alone${r.answered ? `; patch round P${r.answered} answered it` : ""}`
          : "the gate failed";
        return stepCell("failed", `gate${then}`, said, null, said);
      }
      return kind === "build" ? stepCell("todo", "gate –", "gate: no vouched record") : null;
    }

    // A round's reviews cell, with a reply alone (849 R2, R9): `reviews <n>`, and in the changes tone
    // how many asked for changes.
    function reviewsCell(r) {
      const n = Object.keys(r ? r.reviews : {}).length;
      return n ? stepCell("done", `reviews ${n}${askedFor(r)}`, reviewsSaid(r), saidChanges(r)) : null;
    }

    // A round's arbiter cell, with its `verified` alone: `arbitrate`, or `arbiter kept <k>` in the
    // changes tone.
    function arbiterCell(r) {
      const v = r && r.verified;
      if (!v) return null;
      return stepCell("done", v.kept > 0 ? `arbiter kept ${v.kept}` : "arbitrate",
        `the arbiter kept ${v.kept} · dropped ${v.dropped}`, v.kept > 0 ? "changes" : null);
    }

    function roundRow(label, cells, title) {
      return h("div", { class: "round-row" }, h("span", { class: "r", title: title || null }, label), cells);
    }

    // A finished round's row, from its records alone, only the steps that ran (849 R2, R3): a build
    // round's build with a report, its gate always, its reviews with a reply, its arbiter with its
    // `verified` and its rework when a later round exists; a landing round's gate, reviews and
    // arbiter each on its record alone, and, with none, no row.
    function pastRow(r, label, reworked) {
      const building = label.startsWith("B");
      const cells = [
        building && r.built ? stepCell("done", "build", "builder report") : null,
        gateCell(r, building ? "build" : "land"),
        reviewsCell(r),
        arbiterCell(r),
        building && reworked ? stepCell("done", "rework") : null,
      ].filter(Boolean);
      return cells.length ? roundRow(label, cells) : null;
    }

    // A stop is red only while the card needs the person (849 R8), else orange, still `stopped`.
    const stopTone = (red) => (red ? null : "changes");

    // The landing round under way's row (849 R7): its recorded cells, and its live step or its stop
    // placed by the step's index on the track (`p.steps`, in `LAND_TRACK`'s order), in place of the
    // gate's, reviews' or arbiter's cell for those steps; a patch round the train opened leaves the
    // gate cell as recorded. `r` is null before the round has a record.
    function landRow(r, label, p, live, c) {
      const at = (name) => p.steps.findIndex((s) => s.name === name);
      const cells = [["gate", gateCell(r, "land")], ["review", reviewsCell(r)], ["arbitrate", arbiterCell(r)]]
        .filter(([name, cell]) => cell && (p.step === "patch" || name !== live.name));
      const mark = stepCell(live.state, live.label, live.title,
        live.state === "stopped" ? stopTone(c.column === "needs-you") : null);
      const i = cells.findIndex(([name]) => at(name) > at(live.name));
      cells.splice(i < 0 ? cells.length : i, 0, [live.name, mark]);
      return roundRow(label, cells.map(([, cell]) => cell));
    }

    // A patch round's row (516 R13, 849 R4): a finished one's build with a report, gate with a vouched
    // record and `reviews <n>` with a reply, else `no review` on a done round, muted; a running one
    // keeps its steps still to come. Its end is always drawn: `✓ done`, `stopped` or `set aside`, its
    // why as the title, red only on the newest round of a card that needs the person (R8), or, while
    // it runs, an empty cell; `live`, the card's `patching` reading, marks the step under way on its
    // own round's row alone.
    function patchRow(r, label, live, c) {
      const running = r.state === "running";
      const rounds = (c && c.patch_rounds) || [];
      const newest = rounds.length > 0 && rounds[rounds.length - 1].round === r.round;
      const n = Object.keys(r.reviews).length;
      const end = r.state === "done" ? stepCell("done", "done")
        : r.state === "stopped" ? h("span", { class: `step stopped${newest && c.column === "needs-you" ? "" : " changes"}`,
          title: r.why || null }, "stopped")
        : r.state === "aside" ? stepCell("skipped", "set aside", r.why)
        : h("span", { class: "step todo", title: "not ended yet" }, "");
      const cells = [
        ["build", r.built ? stepCell("done", "build", "builder report") : running ? stepCell("todo", "build") : null],
        ["gate", r.gate ? gateCell(r, "patch") : running ? stepCell("todo", "gate", "gate: no vouched record") : null],
        ["review", n ? reviewsCell(r) : r.state === "done" ? stepCell("skipped", "no review", "done with no review")
          : running ? stepCell("todo", "reviews 0", reviewsSaid(r)) : null],
        ["end", end],
      ].filter(([, cell]) => cell);
      const steps = live && live.round === r.round ? live.steps : [];
      return roundRow(label, cells.map(([key, cell]) => {
        const step = steps.find((s) => s.name === key && s.state === "current");
        return step ? stepCell("current", step.label) : cell;
      }));
    }

    // What the patch round under way builds (516 R15), by id alone: never an answer's words.
    function patchBuilds(c) {
      const b = c.patching && c.patching.builds;
      const ids = b ? [...b.answers, ...b.directions, ...b.kept] : [];
      return ids.length ? h("div", { class: "meta" }, `P${c.patching.round} builds: ${ids.join(", ")}`) : null;
    }

    // The build round under way (849 R1): the track's own steps, its live one marked and the steps
    // still to come kept, the approve step said on the `→ now:` line. A step the track calls done by
    // its position alone is ticked only on the round's own record, `arbitrate` on its `verified` and
    // `rework` on a later round's builder report (`c.built`), and has no cell without it; a gate the
    // track is past is drawn from its record (`gateCell()`). The review step's title leads with the
    // builder's skips (569 R11), and done, it says what sent work back (R9).
    function underWay(c, build, now) {
      const r = (c.rounds || []).find((x) => x.round === now);
      const steps = build.steps.filter((s) => s.name !== "approve");
      const past = steps.slice(steps.findIndex((s) => s.name === "gate") + 1).some((s) => s.state !== "todo");
      const reworked = (c.built || []).some((n) => n > now);
      const cells = steps.map((s) => {
        if (s.name === "gate" && past) return gateCell({ ...r, gate: r ? r.gate : s.verdict || null }, "build");
        if (s.name === "arbitrate" && s.state === "done") return arbiterCell(r);
        if (s.name === "rework" && s.state === "done") return reworked ? stepCell("done", "rework") : null;
        if (s.name === "review") {
          const sent = s.state === "done" ? saidChanges(r) : null;
          return stepCell(s.state, `${s.label}${sent ? askedFor(r) : ""}`,
            [s.title ? `builder skipped ${s.title}` : null, reviewsSaid(r)].filter(Boolean).join(" · "), sent);
        }
        return stepCell(s.state, s.label, s.name === "gate" && r ? `gate: ${r.gate || "no vouched record"}` : null);
      }).filter(Boolean);
      return roundRow(`B${now}`, cells, build.limit ? `of ${build.limit}` : null);
    }

    function roundRows(c) {
      const p = c.progress;
      const build = p && p.kind === "build" ? p : null;
      const now = build && build.round ? build.round : null;
      const rows = (c.rounds || []).filter((r) => r.round !== now).map((r, i, all) =>
        pastRow(r, `B${r.round}`, i + 1 < all.length || now !== null));
      if (build && now !== null) rows.push(underWay(c, build, now));
      // A patch round's rows (516 R13) between the build's and the landing's, the one under way marked.
      for (const r of c.patch_rounds || []) rows.push(patchRow(r, `P${r.round}`, c.patching, c));
      const land = p && p.kind === "land" ? p : null;
      const live = p ? p.steps.find((s) => s.state !== "done" && s.state !== "todo") : null;
      // The landing's current row (849 R7): the round its track names, else its newest, else a row
      // of its own for the step under way.
      const lands = c.land_rounds || [];
      const current = land && live ? land.round || (lands.length ? lands[lands.length - 1].round : 1) : null;
      for (const r of lands) {
        rows.push(r.round === current ? landRow(r, `L${r.round}`, land, live, c) : pastRow(r, `L${r.round}`, false));
      }
      if (current !== null && !lands.some((r) => r.round === current)) rows.push(landRow(null, `L${current}`, land, live, c));
      const shown = rows.filter(Boolean);
      const parts = shown.length ? [h("div", { class: "round-rows" }, shown)] : [];
      const builds = patchBuilds(c);
      if (builds) parts.push(builds);
      if (c.patching) {
        // A patch round under way (516 R14) is what happens now, in place of the build's or the
        // landing's line and notes.
        parts.push(h("div", { class: "now-line" }, `→ now: patching · ${c.patching.label}`));
      } else if (p) {
        const said = live ? `${live.state === "current" ? "" : STEP_WORDS[live.state] || ""}${live.label}` : p.step;
        // What the track waits on is said here alone (849 R11): in a `wait` step's place, else after
        // its step; a pull request the card's proposal line names is said there alone.
        const wait = p.wait && !(c.proposal && c.waiting_on) ? p.wait : null;
        const step = wait ? (p.step === "wait" ? wait : `${said} · ${wait}`) : said;
        parts.push(h("div", { class: "now-line" }, `→ now: ${land ? `landing${p.round ? ` L${p.round}` : ""} · ` : ""}${step}`
          + `${land && p.unattended ? " · unattended" : ""}`));
        parts.push(...progressNotes(p, c));
      }
      return parts.length ? h("div", { class: "progress" }, parts) : null;
    }

    // What follows the `→ now:` line: the step's time, the plan, a landing's place and moves, and why
    // a run stopped early. A card that waits, on its track or for the machine, never says `running`.
    function progressNotes(p, c) {
      const land = p.kind === "land";
      const waits = Boolean(p.wait || (c && c.machine_wait) || p.step === "wait");
      const parts = [];
      if (p.fraction !== null && p.fraction !== undefined) {
        // Inside the card's button a role would be dropped: the line under it says the same in text.
        parts.push(h("div", { class: "bar", "aria-hidden": "true" },
          h("div", { class: "fill", style: `width: ${Math.round(p.fraction * 100)}%` })));
        parts.push(h("div", { class: "meta", title: basisWords(p.basis) },
          `${dur(p.elapsed)} · ~${dur(p.typical)} typical`));
      } else if (p.elapsed !== null && p.elapsed !== undefined) {
        // No typical time to draw against (an open-ended step, or none in history): no bar, never a guess.
        parts.push(h("div", { class: "meta" }, `${dur(p.elapsed)} so far${p.running && !waits ? " · running" : ""}`));
      }
      if (p.plan) parts.push(h("div", { class: "meta" }, `plan: ${p.plan.touched} of ${p.plan.named} files touched`));
      if (land && p.train) parts.push(h("div", { class: "meta" }, `${p.train} in a train`));
      if (land && p.moves) parts.push(h("div", { class: "meta" }, `base moved ${p.moves} of ${p.limit || "?"} times`));
      // A run stopped early goes to the approver with rounds left, not yet to the person (283): a
      // state line, never red. One reason is said in full; more are counted, and fold under the card.
      const reasons = earlyReasons(p);
      if (reasons.length === 1) parts.push(h("div", { class: "state" }, `stopped early: ${reasons[0]}`));
      if (reasons.length > 1) parts.push(h("div", { class: "state" }, `stopped early, for the approver: ${reasons.length} reasons`));
      return parts;
    }

    // The drawer's rounds table (455 R20): rounds down, `B<n>`, then a patch round's `P<k>` (849
    // R12), then `L<n>`, and across the gate, each reviewer seen and the arbiter, each cell its
    // verdict in words, and with a patch round an `end` column saying how each ended; a reviewer's
    // CHANGES, an arbiter that kept anything and a gate's FAIL in the changes tone too (568).
    function roundsTable(c) {
      const patches = c.patch_rounds || [];
      const rows = [...(c.rounds || []).map((r) => [`B${r.round}`, r]), ...patches.map((r) => [`P${r.round}`, r]),
        ...(c.land_rounds || []).map((r) => [`L${r.round}`, r])];
      if (!rows.length) return null;
      const roles = [...new Set(rows.flatMap(([, r]) => Object.keys(r.reviews)))];
      const said = (v) => !v ? "–" : v.verdict === "CHANGES" ? `CHANGES ${v.changes}` : v.verdict;
      const ended = (label, r) => !label.startsWith("P") ? "–" : r.state === "done" ? "done"
        : r.state === "stopped" ? `stopped: ${r.why}` : r.state === "aside" ? `set aside: ${r.why}` : "running";
      return h("table", { class: "rounds-table" },
        h("thead", {}, h("tr", {}, h("th", { scope: "col" }, "round"), h("th", { scope: "col" }, "gate"),
          roles.map((role) => h("th", { scope: "col" }, role)), h("th", { scope: "col" }, "arbiter"),
          patches.length ? h("th", { scope: "col" }, "end") : null)),
        h("tbody", {}, rows.map(([label, r]) => h("tr", {}, h("th", { scope: "row" }, label),
          h("td", { class: r.gate === "FAIL" ? "changes" : null }, r.gate || "–"),
          roles.map((role) => h("td", { class: (r.reviews[role] || {}).verdict === "CHANGES" ? "changes" : null },
            said(r.reviews[role]))),
          h("td", { class: r.verified && r.verified.kept > 0 ? "changes" : null },
            r.verified ? `kept ${r.verified.kept} · dropped ${r.verified.dropped}` : "–"),
          patches.length ? h("td", {}, ended(label, r)) : null))));
    }

    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.html")
    s = p.read_text()
    start = s.index("// One step's cell in a round's row")
    end = s.index("// A problem as its record words it")
    s = s[:start] + Path("/tmp/849-cells.js").read_text() + s[end:]
    old = 'const STEP_WORDS = { done: "✓ ", current: "now: ", paused: "waiting on you: ", parked: "⏸ ", stopped: "stopped: ", todo: "" };'
    new = '''const STEP_WORDS = { done: "✓ ", current: "now: ", paused: "waiting on you: ", parked: "⏸ ", stopped: "stopped: ",
      failed: "✗ ", skipped: "", todo: "" };'''
    assert old in s
    s = s.replace(old, new)
    old = '''/* 568: a step that ran and sent work back: a reviewer said CHANGES, or the arbiter kept one. */
    .step.done.changes { background: var(--changes-bg); color: var(--changes); }
    '''
    new = old + '''/* 849: a gate that failed, in the same tone with no tick (R5); a step a round skipped, muted, no
       chip (R4); and a stop that no longer needs the person, orange, not red (R8). */
    .step.failed { background: var(--changes-bg); color: var(--changes); }
    .step.skipped { color: var(--muted); }
    .step.stopped.changes { background: var(--changes-bg); border-color: var(--changes); color: var(--changes); }
    '''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "rounds_are_one_block or say_each_verdict" -rA 2>&1 | grep -E "^(PASSED|FAILED)|^E " | cut -c1-160
Exit: 0
Stages: 0 0 0
Output:
    PASSED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R1a]
    PASSED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R1b]
    PASSED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R1c]
    PASSED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R1-reviewing]
    PASSED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R2a]
    PASSED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R2b]
    PASSED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R2c]
    PASSED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R3a]
    PASSED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R3b]
    PASSED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R3c]
    PASSED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R5a]
    PASSED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R5b]
    PASSED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R9a]
    PASSED tests/test_board.py::test_a_rounds_cells_say_each_verdict_in_their_titles

### Call 56

Command:
    grep -n "_gate_as_recorded\|\"gate FAIL\"\|'gate FAIL'\|gate FAIL\|gate –" tests/*.py | head -20
Exit: 0
Stages: 0 0
Output:
    tests/test_board.py:7704:    for `labels`; `gate`, its gate step as `_gate_as_recorded()` says a verdict other than PASS."""
    tests/test_board.py:7754:                 "B1", ["✓ build", "gate –"], set(), id="R2c"),
    tests/test_board.py:9013:        ("P3", ["✓ build", "gate FAIL", "reviews 0", "stopped"]),
    tests/test_board.py:9019:    assert _cells(unmarked)[1] == ["✓ build", "gate FAIL", "reviews 0", ""]
    tests/test_board.py:9299:        (None, "todo", "gate –"),
    tests/test_board.py:9300:        ("unvouched", "todo", "gate –"),
    tests/test_board.py:9301:        ("FAIL", "todo", "gate FAIL"),

### Call 57

Command:
    sed -n 9285,9340p tests/test_board.py
Exit: 0
Output:
        steps = {s["name"]: s for s in _cards(repo)["016-draft-tags"]["progress"]["steps"]}
        assert (steps["gate"]["state"], steps["gate"]["label"]) == (state, label), steps["gate"]
        assert steps["build"]["state"] == "done" and steps["review"]["state"] == "done"


    # ---------------------------------------------------------------- 846: a fix after a stop


    @pytest.fixture(scope="module")
    def cells(tmp_path_factory) -> tuple[Path, dict]:
        """Every cell of 846 R6's table as a change in one repo on `main`."""
        import land_fix_cells

        root = tmp_path_factory.mktemp("cells") / "repo"
        root.mkdir()
        _write(root / "README.md", "a repo\n")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        return root, land_fix_cells.build(root, sdlc, factory)

### Call 58

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    old = '''    """741 (bug 2026-12-30-67): past the gate, the round under way's gate step is `done` only
        while its record is there, vouched for and a pass; otherwise it reads as an earlier round's
        does, with or without a review yet."""'''
    new = '''    """741 (bug 2026-12-30-67): past the gate, the round under way's gate step is `done` only
        while its record is there, vouched for and a pass; otherwise it reads as an earlier round's
        does, with or without a review yet. Its `verdict` is the vouched record's (849 R5), so the
        page draws a failed gate as failed before the round has a review folder."""'''
    assert old in s
    s = s.replace(old, new)
    old = '''    assert (steps["gate"]["state"], steps["gate"]["label"]) == (state, label), steps["gate"]
        assert steps["build"]["state"] == "done" and steps["review"]["state"] == "done"
    '''
    new = '''    assert (steps["gate"]["state"], steps["gate"]["label"]) == (state, label), steps["gate"]
        assert steps["gate"]["verdict"] == (record if record in ("PASS", "FAIL") else None)
        assert steps["build"]["state"] == "done" and steps["review"]["state"] == "done"
    '''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "ticked_only_on_its_vouched_pass" 2>&1 | tail -1
Exit: 0
Stages: 1 0
Output:
    8 failed in 1.99s

### Call 59

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.py")
    s = p.read_text()
    old = '''    """`_progress()`'s `track`, a build's gate step `done` only on the round's own gate record, a
        `PASS` the records `ledger` vouches for (`run_records.gate_of()`), else said as an earlier
        round's row says it (`gate –`, `gate FAIL`), since the page has no row of its own for a round
        with no review yet."""
        if not track or track["kind"] != "build":
            return track
        rnd = track["round"]
        for step in track["steps"]:
            if step["name"] == "gate" and step["state"] == "done":
                verdict = (
                    sdlc.run_records.gate_of(folder, "round", rnd, ledger)
                    if rnd else None
                )  # fmt: skip
                if verdict != "PASS":'''
    new = '''    """`_progress()`'s `track`, a build's gate step `done` only on the round's own gate record, a
        `PASS` the records `ledger` vouches for (`run_records.gate_of()`), else `todo`, labelled
        `gate –` or `gate FAIL`; past the gate, the step carries that record's `verdict` (None
        without one), from which the page draws the cell an earlier round's row draws (`✓ gate`,
        `✗ gate`, `gate –`, 849 R5), since it has no round record for a round with no review yet."""
        if not track or track["kind"] != "build":
            return track
        rnd = track["round"]
        for step in track["steps"]:
            if step["name"] == "gate" and step["state"] == "done":
                verdict = (
                    sdlc.run_records.gate_of(folder, "round", rnd, ledger)
                    if rnd else None
                )  # fmt: skip
                step["verdict"] = verdict
                if verdict != "PASS":'''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "ticked_only_on_its_vouched_pass" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    8 passed in 1.17s

### Call 60

Command:
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "rounds_are_one_block" -rA 2>&1 | grep -E "^FAILED|^E .*Assertion" | cut -c1-140
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ('B1', ['✓ build', '✓ gate', '✓ reviews 2/2', '✓ arbitrate'])
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R1a] - ...

### Call 61

Command:
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "rounds_are_one_block" -rA 2>&1 | grep -E "^FAILED|^E .*Assertion" | cut -c1-140
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ('B1', ['✓ build', '✓ gate', '✓ reviews 1', 'rework'])
    E       AssertionError: ('B1', ['✓ build', 'gate –', 'rework'])
    E       AssertionError: ('B1', ['✓ build', '✓ gate', '✓ reviews 1', '✓ arbiter kept 2', 'rework'])
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R2b] - ...
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R2c] - ...
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R9a] - ...

### Call 62

Command:
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "rounds_are_one_block" -rA 2>&1 | grep -E "^FAILED|^E .*Assertion" | cut -c1-140
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ('L1', ['gate –'])
    E       AssertionError: ('L1', ['gate –', 'now: review'])
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R3a] - ...
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R3c] - ...

### Call 63

Command:
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "rounds_are_one_block" -rA 2>&1 | grep -E "^FAILED|^E .*Assertion" | cut -c1-140
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ('L1', ['gate FAIL', '✓ reviews 1'])
    E       AssertionError: ('B1', ['✓ build', 'gate FAIL', 'now: reviews 0/1', 'arbitrate', 'rework'])
    E       AssertionError: ('P1', ['✓ build', 'gate FAIL', 'stopped'])
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R3b] - ...
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R5a] - ...
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R5b] - ...

### Call 64

Command:
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "rounds_are_one_block" -rA 2>&1 | grep -E "^FAILED|^E .*Assertion" | cut -c1-140
Exit: 0
Stages: 1 0 0
Output:
    E               AssertionError: {'class': 'step failed', 'title': 'the landing gate failed; it ran on the stack, not this change alone'}
    E               AssertionError: {'class': 'step failed', 'title': 'the gate failed'}
    E               AssertionError: {'class': 'step failed', 'title': 'the gate failed'}
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R3b] - ...
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R5a] - ...
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R5b] - ...

### Call 65

Command:
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "rounds_are_one_block or say_each_verdict" -rA 2>&1 | grep -E "^FAILED|^E .*Assertion" | cut -c1-140
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ('B1', ['✓ build', '✓ gate', '✓ reviews 2', '✓ arbiter kept 1', '✓ rework'])
    E       AssertionError: [('✓ build', 'builder report'), ('✓ gate', 'gate: PASS'), ('✓ reviews 2', 'code: CHANGES 2, test: PASS'), ('✓ arbite
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R2a] - ...
    FAILED tests/test_board.py::test_a_rounds_cells_say_each_verdict_in_their_titles

### Call 66

Command:
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "rounds_are_one_block or say_each_verdict" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    14 passed in 0.64s

### Call 67

Command:
    sed -n "$(grep -n '^def test_a_patch_row_says_each_step' tests/test_board.py | cut -d: -f1),+28p" tests/test_board.py
Exit: 0
Output:
        live = _patching_of(running)
        rows = _run_cards(
            "input.rows.map((r) => patchRow(r, `P${r.round}`, input.live))",
            {"rows": [done, quiet, stopped, running], "live": live},
        )
        assert [_cells(r) for r in rows] == [
            ("P1", ["✓ build", "✓ gate", "✓ reviews 2", "✓ done"]),
            ("P2", ["✓ build", "✓ gate", "✓ no review", "✓ done"]),
            ("P3", ["✓ build", "gate FAIL", "reviews 0", "stopped"]),
            ("P4", ["✓ build", "now: fixing", "reviews 0", ""]),
        ], [_cells(r) for r in rows]
        [end] = [n for n in _nodes(rows[2], "span") if _text(n) == "stopped"]
        assert end["attrs"]["title"] == "the gate was red three times", end
        unmarked = _run_cards("patchRow(input, 'P4', null)", running)
        assert _cells(unmarked)[1] == ["✓ build", "gate FAIL", "reviews 0", ""]


    PATCH_CARD = {**CARD, "stage": "test", "column": "building",
                  "rounds": [{"round": 1, "built": True, "reviews": {}, "verified": None,
                              "gate": "PASS"}],

### Call 68

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    start = s.index("def test_a_patch_row_says_each_step() -> None:")
    end = s.index("PATCH_CARD = {**CARD,")
    new = '''def test_a_patch_row_says_each_step() -> None:
        """516 R13, 849 R4: a patch round's row is `P<k>` and its cells, each its state in words. A
        finished round draws only what ran: build with a report, gate with a vouched record, `reviews
        <n>` with a reply, else `no review` on a done round, muted, with no tick; its end is always
        drawn, `✓ done`, `stopped` or `set aside`, each with its why as the title. A running round
        keeps its steps still to come and an empty end, and the card's `patching` reading marks its
        live step on its own row alone."""
        done = _patch_row(1, True, "PASS", "done", ["code", "docs"])
        quiet = _patch_row(2, True, "PASS", "done")
        stopped = _patch_row(3, True, "FAIL", "stopped", why="the gate was red three times")
        running = _patch_row(4, True, "FAIL", "running")
        aside = _patch_row(5, True, None, "aside", why="it shared src/drafts.py with 061")
        unbuilt = _patch_row(6, False, None, "stopped", why="the builder's session ended")
        fresh = _patch_row(7, False, None, "running")
        live = _patching_of(running)
        rows = _run_cards(
            "input.rows.map((r) => patchRow(r, `P${r.round}`, input.live))",
            {"rows": [done, quiet, stopped, running, aside, unbuilt, fresh], "live": live},
        )
        assert [_cells(r) for r in rows] == [
            ("P1", ["✓ build", "✓ gate", "✓ reviews 2", "✓ done"]),
            ("P2", ["✓ build", "✓ gate", "no review", "✓ done"]),
            ("P3", ["✓ build", "✗ gate", "stopped"]),
            ("P4", ["✓ build", "now: fixing", "reviews 0", ""]),
            ("P5", ["✓ build", "set aside"]),
            ("P6", ["stopped"]),
            ("P7", ["build", "gate", "reviews 0", ""]),
        ], [_cells(r) for r in rows]
        [skipped] = [n for n in _nodes(rows[1], "span") if _text(n) == "no review"]
        assert "skipped" in skipped["attrs"]["class"].split(), skipped
        ends = {(label, _text(n)): n["attrs"].get("title") for r in rows
                for label, n in [(_cells(r)[0], [k for k in r["kids"] if isinstance(k, dict)][-1])]}  # fmt: skip
        assert ends[("P3", "stopped")] == "the gate was red three times", ends
        assert ends[("P5", "set aside")] == "it shared src/drafts.py with 061", ends
        assert ends[("P6", "stopped")] == "the builder's session ended", ends
        assert ends[("P4", "")] == ends[("P7", "")] == "not ended yet", ends
        assert all(t != "not ended yet" for (label, _), t in ends.items() if label not in ("P4", "P7"))
        unmarked = _run_cards("patchRow(input, 'P4', null)", running)
        assert _cells(unmarked)[1] == ["✓ build", "✗ gate", "reviews 0", ""]


    '''
    s = s[:start] + new + s[end:]
    p.write_text(s)
    EOF
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "patch_row_says_each_step" 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 0.61s

### Call 69

Command:
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "patch_row_says_each_step" 2>&1 | grep -E "^E  " | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [('P1', ['✓ build', '✓ gate', '✓ reviews 2', '✓ done']), ('P2', ['✓ build', '✓ gate', '✓ no review', '✓ done']), ('P3'...ed']), ('P4', ['✓ build', 'now: fixing', 'reviews 0', '']), ('P5', ['✓ build', 'set aside']), (
    E       assert [('P1', ['✓ b...opped']), ...] == [('P1', ['✓ b...opped']), ...]
    E

### Call 70

Command:
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "patch_row_says_each_step" 2>&1 | grep -E "^E  " | head -2
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [('P1', ['✓ build', '✓ gate', '✓ reviews 2', '✓ done']), ('P2', ['✓ build', '✓ gate', 'no review', '✓ done']), ('P3', ...✓ build', 'now: fixing', 'reviews 0', '']), ('P5', ['✓ build', 'gate', 'set aside']), ('P6', ['
    E       assert [('P1', ['✓ b...opped']), ...] == [('P1', ['✓ b...opped']), ...]

### Call 71

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    anchor = "@needs_node\ndef test_a_rounds_cells_say_each_verdict_in_their_titles() -> None:"
    add = '''LAND_RECORDED = [("gate", "✗ gate"), ("review", "✓ reviews 1"), ("arbitrate", "✓ arbitrate")]


    def _placed(step: str, mark: str, drawn: bool) -> list[str]:
        """849 R7: the current landing row's cells with `mark` at its step's place on the track: in
        place of the gate, reviews or arbiter cell for those steps, else between them by the track's
        order; a patch round the train opened keeps the gate as recorded."""
        name = board.LAND_TRACK[board.LAND_AT[step]]
        kept = [(n, t) for n, t in LAND_RECORDED if drawn and (step == "patch" or n != name)]
        at = board.LAND_TRACK.index
        i = next((j for j, (n, _) in enumerate(kept) if at(n) > at(name)), len(kept))
        return [t for _, t in [*kept[:i], (name, mark), *kept[i:]]]


    @needs_node
    @pytest.mark.parametrize("step", list(board.LAND_AT))
    def test_a_landing_marks_its_live_step_and_keeps_red_for_you(step) -> None:
        """849 R7, R8: a landing marks its live step, or its stop, in its current row alone, exactly
        once, in its place on the track: the round its track names, else its newest, else a row of
        its own holding the live cell alone. A stop, the landing's or a patch round's, is red only
        while the card needs the person, and a patch round's only while it is the newest; otherwise
        it is orange, still `stopped`."""
        older = _rnd(1, built=False)
        current = _rnd(2, gate="FAIL", reviews=_passes("code"), verified={"kept": 0, "dropped": 0},
                       built=False)  # fmt: skip
        cases = []
        for stopped in (False, step in sdlc.run_records.LAND_STOPS or None):
            if stopped is None:
                continue
            for rnd, lands, row in ((2, [older, current], "L2"), (None, [older, current], "L2"),
                                    (None, [], "L1")):  # fmt: skip
                for column in ("needs-you", "landing"):
                    cases.append(({**CARD, "stage": "shipped", "column": column, "rounds": [_rnd(1)],
                                   "land_rounds": lands, "patch_rounds": [],
                                   "progress": _landing(rnd, step, stopped=bool(stopped) or True
                                                        if stopped else False)},
                                  row, bool(lands), column))  # fmt: skip
        for stopped_after in (True,):
            for rnd, lands, row in ((2, [older, current], "L2"), (None, [], "L1")):
                for column in ("needs-you", "landing"):
                    cases.append(({**CARD, "stage": "test", "column": column, "rounds": [_rnd(1)],
                                   "land_rounds": lands, "patch_rounds": [],
                                   "progress": _landing(rnd, step, stopped=stopped_after)},
                                  row, bool(lands), column))  # fmt: skip
        got = _run_cards("input.map(roundRows)", [c for c, *_ in cases])
        for (c, row, drawn, column), tree in zip(cases, got, strict=True):
            rows = {_cells(r)[0]: r for r in _nodes(tree) if r["attrs"].get("class") == "round-row"}
            stop = c["progress"]["stopped"]
            label = board.LAND_LABEL.get(step, board.LAND_TRACK[board.LAND_AT[step]])
            mark = f"{'stopped: ' if stop else 'now: '}{label}"
            assert _cells(rows[row])[1] == _placed(step, mark, drawn), (row, c["progress"]["round"],
                                                                       _cells(rows[row]))  # fmt: skip
            marks = {name: [n["attrs"]["class"].split() for n in r["kids"] if isinstance(n, dict)
                            and {"current", "stopped"} & set(n["attrs"].get("class", "").split())]
                     for name, r in rows.items()}  # fmt: skip
            assert [name for name, m in marks.items() if m] == [row], marks
            assert len(marks[row]) == 1, marks
            tone = "changes" in marks[row][0]
            assert tone == (stop and column != "needs-you"), (column, marks[row])
        # A patch round's stop: red only on the newest round of a card that needs the person.
        patches = [_patch_row(1, True, "FAIL", "stopped", why="red"),
                   _patch_row(2, True, "FAIL", "stopped", why="red")]  # fmt: skip
        cards = [{**CARD, "stage": "test", "column": col, "rounds": [], "land_rounds": [],
                  "patch_rounds": patches} for col in ("needs-you", "landing")]  # fmt: skip
        for c, tree in zip(cards, _run_cards("input.map(roundRows)", cards), strict=True):
            ends = {_cells(r)[0]: [n for n in r["kids"] if isinstance(n, dict)][-1]["attrs"]["class"]
                    for r in _nodes(tree) if r["attrs"].get("class") == "round-row"}  # fmt: skip
            red = c["column"] == "needs-you"
            assert ends == {"P1": "step stopped changes",
                            "P2": "step stopped" if red else "step stopped changes"}, ends  # fmt: skip


    '''
    assert anchor in s
    s = s.replace(anchor, add + anchor, 1)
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
    p = Path("tests/test_board.py")
    s = p.read_text()
    start = s.index("    cases = []\n    for stopped in (False, step in sdlc.run_records.LAND_STOPS or None):")
    end = s.index('    got = _run_cards("input.map(roundRows)", [c for c, *_ in cases])')
    new = '''    # A train's `eject` is a stop of its own; every other step is live, or stopped after.
        stops = (True,) if step in sdlc.run_records.LAND_STOPS else (False, True)
        cases = [
            ({**CARD, "stage": "shipped", "column": column, "rounds": [_rnd(1)], "land_rounds": lands,
              "patch_rounds": [], "progress": _landing(rnd, step, stopped=stopped)}, row, bool(lands))
            for stopped in stops
            for rnd, lands, row in ((2, [older, current], "L2"), (None, [older, current], "L2"),
                                    (None, [], "L1"))
            for column in ("needs-you", "landing")
        ]  # fmt: skip
    '''
    s = s[:start] + new + s[end:]
    s = s.replace('''    for (c, row, drawn, column), tree in zip(cases, got, strict=True):''', '''    for (c, row, drawn), tree in zip(cases, got, strict=True):''')
    s = s.replace('''        tone = "changes" in marks[row][0]
            assert tone == (stop and column != "needs-you"), (column, marks[row])''', '''        tone = "changes" in marks[row][0]
            assert tone == (stop and c["column"] != "needs-you"), (c["column"], marks[row])''')
    p.write_text(s)
    EOF
    uv run --group dev ruff format tests/test_board.py >/dev/null; timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "marks_its_live_step" -rA 2>&1 | grep -E "^(PASSED|FAILED)|^E  " | cut -c1-170 | head -40
Exit: 0
Stages: 1 0 0 0
Output:
    E             At index 0 diff: 'stopped: patching' != '✗ gate'
    E             Right contains one more item: '✓ arbitrate'
    E             Use -v to get more diff
    PASSED tests/test_board.py::test_a_landing_marks_its_live_step_and_keeps_red_for_you[checks]
    PASSED tests/test_board.py::test_a_landing_marks_its_live_step_and_keeps_red_for_you[cases]
    PASSED tests/test_board.py::test_a_landing_marks_its_live_step_and_keeps_red_for_you[ship]
    PASSED tests/test_board.py::test_a_landing_marks_its_live_step_and_keeps_red_for_you[rebase]
    PASSED tests/test_board.py::test_a_landing_marks_its_live_step_and_keeps_red_for_you[stack]
    PASSED tests/test_board.py::test_a_landing_marks_its_live_step_and_keeps_red_for_you[wait]
    PASSED tests/test_board.py::test_a_landing_marks_its_live_step_and_keeps_red_for_you[resolve]
    PASSED tests/test_board.py::test_a_landing_marks_its_live_step_and_keeps_red_for_you[gate]
    PASSED tests/test_board.py::test_a_landing_marks_its_live_step_and_keeps_red_for_you[build]
    PASSED tests/test_board.py::test_a_landing_marks_its_live_step_and_keeps_red_for_you[recheck]
    PASSED tests/test_board.py::test_a_landing_marks_its_live_step_and_keeps_red_for_you[review]
    PASSED tests/test_board.py::test_a_landing_marks_its_live_step_and_keeps_red_for_you[mend]
    PASSED tests/test_board.py::test_a_landing_marks_its_live_step_and_keeps_red_for_you[arbitrate]
    PASSED tests/test_board.py::test_a_landing_marks_its_live_step_and_keeps_red_for_you[close]
    PASSED tests/test_board.py::test_a_landing_marks_its_live_step_and_keeps_red_for_you[eject]
    FAILED tests/test_board.py::test_a_landing_marks_its_live_step_and_keeps_red_for_you[patch]
    [This command modified 1 file you've previously read: tests/test_board.py. Call Read before editing.]

### Call 73

Command:
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "marks_its_live_step" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    16 passed in 1.13s

### Call 74

Command:
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "marks_its_live_step" 2>&1 | grep -E "^E  .*Assert|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ('L2', 2, ('L2', ['✗ gate', '✓ reviews 1', '✓ arbitrate', 'now: acceptance']))
    E           AssertionError: ('L2', 2, ('L2', ['✗ gate', '✓ reviews 1', '✓ arbitrate', 'now: cases']))
    E           AssertionError: ('L2', 2, ('L2', ['✗ gate', '✓ reviews 1', '✓ arbitrate', 'now: ship']))
    E           AssertionError: ('L2', 2, ('L2', ['✗ gate', '✓ reviews 1', '✓ arbitrate', 'now: rebase']))

### Call 75

Command:
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "marks_its_live_step" 2>&1 | grep -E "^E  .*Assert|passed|failed" | head -3
Exit: 0
Stages: 1 1 0
Output:
    E           AssertionError: ('landing', [['step', 'stopped']])
    E           AssertionError: ('landing', [['step', 'stopped']])
    E           AssertionError: ('landing', [['step', 'stopped']])

### Call 76

Command:
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "marks_its_live_step" 2>&1 | grep -E "^E  .*Assert|passed|failed" | head -2
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: {'P1': 'step stopped', 'P2': 'step stopped'}
    E           AssertionError: {'P1': 'step stopped', 'P2': 'step stopped'}

### Call 77

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    # R6's cell, a case of the table
    anchor = '''        id="R3b",
        ),'''
    assert anchor in s, "anchor"
    EOF
    grep -n 'id="R3b"' -B4 tests/test_board.py | head
Exit: 0
Stages: 0 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 7, in <module>
    AssertionError: anchor
    7756-                  "land_rounds": [_rnd(1, gate=None, built=False)]},
    7757-                 "L1", None, set(), id="R3a"),
    7758-    pytest.param({**CARD, "stage": "shipped", "rounds": [_rnd(1)], "progress": _landing(2, "ship"),
    7759-                  "land_rounds": [_rnd(1, gate="FAIL", reviews=_passes("code"), built=False)]},
    7760:                 "L1", ["✗ gate", "✓ reviews 1"], {"✗ gate"}, id="R3b"),

### Call 78

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()

    # R10: the foot
    old = '''    hand = {**fresh, "mode": "manual", "run": None, "cost": None}
        got = _run_cards("input.map(card)", [fresh, quiet, never, hand])
        feet = [_text(_part(_part(t, "foot"), "foot-end")) for t in got]
        assert feet == ["opened 3d · run 1h 12m · $2.04", "opened 3d · run 1h 12m · $2.04 · quiet 2d",
                        "opened 3d · run 1h 12m · $2.04 · quiet", "opened 3d"], feet  # fmt: skip
    '''
    new = '''    hand = {**fresh, "mode": "manual", "run": None, "cost": None}
        landing = {**fresh, "land_clock": {"since": "2026-12-19T09:00:00Z", "elapsed": 5400}}
        got = _run_cards("input.map(card)", [fresh, quiet, never, hand, landing])
        feet = [_text(_part(_part(t, "foot"), "foot-end")) for t in got]
        assert feet == ["opened 3d · run 1h 12m · $2.04", "opened 3d · run 1h 12m · $2.04 · quiet 2d",
                        "opened 3d · run 1h 12m · $2.04 · quiet", "opened 3d",
                        "opened 3d · run 1h 12m · landing 1h 30m · $2.04"], feet  # fmt: skip
    '''
    assert old in s
    s = s.replace(old, new)
    old = '''    """455 R17: a factory card's foot reads `opened <age> · run <time> · $<usd>`, a hand-built
        card's `opened <age>`, and either adds `· quiet <age>`, or `· quiet` never touched; never
        `touched` or `API-equivalent`, which titles say."""'''
    new = '''    """455 R17: a factory card's foot reads `opened <age> · run <time> · $<usd>`, a hand-built
        card's `opened <age>`, and either adds `· quiet <age>`, or `· quiet` never touched; never
        `touched` or `API-equivalent`, which titles say. A landing's adds `landing <time>` beside
        its run's (849 R10), with a title, and its cost's title says more than a build's."""'''
    assert old in s
    s = s.replace(old, new)
    old = '''    assert titles["opened"] == "opened 2026-12-16T09:00Z"
    '''
    new = '''    assert titles["opened"] == "opened 2026-12-16T09:00Z"
        landed = {n["attrs"].get("class"): n["attrs"].get("title") for n in _nodes(got[4], "span")}
        assert landed["land-clock"] and landed["cost"] != titles["cost"], landed
    '''
    assert old in s
    s = s.replace(old, new)

    # R12: the drawer's table
    old = '''    got = _run_cards("[roundsTable(input[0]), roundsTable(input[1])]", [
            {**CARD, "rounds": [ROUND_ONE], "land_rounds": [land]},
            {**CARD, "rounds": [], "land_rounds": []},
        ])  # fmt: skip
        assert got[1] is None
        rows = [[_text(c) for c in r["kids"]] for r in _nodes(got[0], "tr")]
        assert rows == [["round", "gate", "code", "test", "arbiter"],
                        ["B1", "PASS", "CHANGES 2", "PASS", "kept 1 · dropped 1"],
                        ["L1", "FAIL", "CHANGES 1", "–", "–"]], rows  # fmt: skip
    '''
    new = '''    patches = [_patch_row(1, True, "FAIL", "stopped", why="the gate was red three times"),
                   _patch_row(2, True, "PASS", "done", ["code"])]  # fmt: skip
        got = _run_cards("input.map(roundsTable)", [
            {**CARD, "rounds": [ROUND_ONE], "land_rounds": [land]},
            {**CARD, "rounds": [], "land_rounds": []},
            {**CARD, "rounds": [ROUND_ONE], "land_rounds": [land], "patch_rounds": patches},
        ])  # fmt: skip
        assert got[1] is None
        rows = [[_text(c) for c in r["kids"]] for r in _nodes(got[0], "tr")]
        assert rows == [["round", "gate", "code", "test", "arbiter"],
                        ["B1", "PASS", "CHANGES 2", "PASS", "kept 1 · dropped 1"],
                        ["L1", "FAIL", "CHANGES 1", "–", "–"]], rows  # fmt: skip
        # 849 R12: a row for each patch round between the build's and the landing's, and an `end`.
        rows = [[_text(c) for c in r["kids"]] for r in _nodes(got[2], "tr")]
        assert rows == [["round", "gate", "code", "test", "arbiter", "end"],
                        ["B1", "PASS", "CHANGES 2", "PASS", "kept 1 · dropped 1", "–"],
                        ["P1", "FAIL", "–", "–", "–", "stopped: the gate was red three times"],
                        ["P2", "PASS", "PASS", "–", "–", "done"],
                        ["L1", "FAIL", "CHANGES 1", "–", "–", "–"]], rows  # fmt: skip
        fails = [c["attrs"].get("class") for r in _nodes(got[2], "tr") for c in r["kids"]
                 if _text(c) == "FAIL"]  # fmt: skip
        assert fails == ["changes", "changes"], fails
    '''
    assert old in s
    s = s.replace(old, new)
    old = '''    """455 R20: the drawer's rounds table: `B<n>` then `L<n>` down, the gate, each reviewer seen
        and the arbiter across, each cell its verdict; none for a run with no rounds."""'''
    new = '''    """455 R20, 849 R12: the drawer's rounds table: `B<n>`, then each patch round's `P<k>`, then
        `L<n>` down, the gate, each reviewer seen and the arbiter across, each cell its verdict, a
        `FAIL` in the changes tone; with a patch round, an `end` column saying how each ended; none
        for a run with no rounds."""'''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "rounds_are_one_block or foot_says_opened or drawer_shows_a_rounds_table" 2>&1 | grep -E "^E  .*Assert|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['opened 3d · run 1h 12m · $2.04', 'opened 3d · run 1h 12m · $2.04 · quiet 2d', 'opened 3d · run 1h 12m · $2.04 · quiet', 'opened 3d', 'opened 3d · run 1h 12m · $2.04']
    1 failed, 15 passed in 1.20s

### Call 79

Command:
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "foot_says_opened" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed in 0.70s

### Call 80

Command:
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "drawer_shows_a_rounds_table or rounds_are_one_block" -rA 2>&1 | grep -E "^FAILED|^E  .*Assert" | cut -c1-150
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ('L1', ['✗ gate'])
    E       AssertionError: [['round', 'gate', 'code', 'test', 'arbiter', 'end'], ['B1', 'PASS', 'CHANGES 2', 'PASS', 'kept 1 · dropped 1', '–'], ['L1', '
    FAILED tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows[R6] - A...
    FAILED tests/test_board.py::test_the_drawer_shows_a_rounds_table - AssertionE...

### Call 81

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    start = s.index("def test_a_landings_notes_say_its_place_wait_and_moves() -> None:")
    end = s.index("# ---------------------------------------------------------------- the train's run lock (167)")
    new = '''def test_a_landings_notes_say_its_place_wait_and_moves() -> None:
        """139 R18, 145 R23, 133, 849 R11: under a landing's `→ now:` line, naming the landing and its
        round, the page says its place in a train and the moves it followed out of its bound, each as
        text; what it waits on is said once, on the `→ now:` line, in a `wait` step's place or after
        its step, and a card that waits never says `running`; a pull request its proposal line names
        is said there alone. A build's track says none of them; a stop's problems are the drawer's,
        never the card's (260, 457 R11)."""
        land = {"kind": "land", "round": 1, "limit": 3, "moves": 2, "train": "2 of 3",
                "wait": "waiting to stack on 030", "problems": ["red"], "step": "wait",
                "steps": _track(board.LAND_TRACK, 1, "waiting"), "fraction": None,
                "elapsed": 30, "running": True}  # fmt: skip
        rnd = {"round": 1, "built": False, "gate": None, "verified": None, "reviews": {}}
        card = {**CARD, "mode": "factory", "progress": land, "land_rounds": [rnd]}
        proposed = {**land, "step": "gate", "steps": _track(board.LAND_TRACK, 2), "wait": "waiting on #12",
                    "train": None, "moves": 0}  # fmt: skip
        pull = {"said": "pull request #12: checks running", "url": "https://github.com/o/r/pull/12"}
        machine = {"place": 2, "kind": "gate", "waited": 40, "cause": "slots", "weight": 1}
        notes, built, rows, gating, told, held = _run_cards(
            "[progressNotes(input[0], input[2]), progressNotes(input[1]), roundRows(input[2]),"
            " roundRows(input[3]), card(input[4]), progressNotes(input[5], input[6])]",
            [land, {**land, "kind": "build"}, card, {**card, "progress": proposed},
             {**card, "stage": "shipped", "progress": proposed, "proposal": pull, "waiting_on": 12},
             {**proposed, "wait": None}, {**card, "machine_wait": machine}],
        )  # fmt: skip
        assert [_text(n) for n in notes] == ["30s so far", "2 of 3 in a train", "base moved 2 of 3 times"]
        assert [_text(n) for n in built] == ["30s so far · running"], "a build's track has no landing's"
        now = [_text(n) for n in _nodes(rows) if n["attrs"].get("class") == "now-line"]
        assert now == ["→ now: landing L1 · waiting to stack on 030"], now
        assert "red" not in _text(rows), "its problems are the drawer's"
        now = [_text(n) for n in _nodes(gating) if n["attrs"].get("class") == "now-line"]
        assert now == ["→ now: landing L1 · gate · waiting on #12"], now
        assert "running" not in _text(gating) and "running" not in _text(told), _text(told)
        assert _text(told).count("#12") == 1, _text(told)
        assert [_text(n) for n in held] == ["30s so far"], "a machine wait is a wait"


    '''
    s = s[:start] + new + s[end:]
    old = '''def test_the_page_says_unattended_only_from_the_lock() -> None:
        """167 R11: the page says a train runs unattended only on a landing's `p.unattended`, which
        `board.py` sets from the run lock alone, as text: never without it, nor on a build."""
        land = {"kind": "land", "round": 1, "steps": [], "fraction": None, "elapsed": None}
        got = _run_cards("input.map(progressNotes)", [
            {**land, "unattended": True}, {**land, "unattended": False},
            {**land, "kind": "build", "unattended": True},
        ])  # fmt: skip
        assert [[_text(n) for n in notes] for notes in got] == [
            ["running unattended: train --run takes each step"], [], []
        ], got  # fmt: skip
    '''
    new = '''def test_the_page_says_unattended_only_from_the_lock() -> None:
        """167 R11, 849 R11: the page says a train runs unattended only on a landing's
        `p.unattended`, which `board.py` sets from the run lock alone, as `· unattended` at the end of
        its `→ now:` line: never without it, nor on a build, and in no line of its own."""
        land = {"kind": "land", "round": 1, "step": "gate", "steps": _track(board.LAND_TRACK, 2),
                "fraction": None, "elapsed": None}  # fmt: skip
        build = {**land, "kind": "build", "round": 1, "steps": _track(board.TRACK, 1)}
        got = _run_cards("input.map(roundRows)", [
            {**CARD, "progress": {**land, "unattended": True}, "land_rounds": []},
            {**CARD, "progress": {**land, "unattended": False}, "land_rounds": []},
            {**CARD, "progress": {**build, "unattended": True}, "land_rounds": []},
        ])  # fmt: skip
        lines = [[_text(n) for n in _nodes(g) if n["attrs"].get("class") == "now-line"] for g in got]
        assert lines == [["→ now: landing L1 · gate · unattended"], ["→ now: landing L1 · gate"],
                         ["→ now: gate"]], lines  # fmt: skip
        assert all("train --run" not in _text(g) for g in got), [_text(g) for g in got]
    '''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "landings_notes_say or unattended_only_from_the_lock" 2>&1 | grep -E "^E  .*Assert|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: a build's track has no landing's
    1 failed, 1 passed in 1.14s

### Call 82

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    old = '''        [land, {**land, "kind": "build"}, card, {**card, "progress": proposed},'''
    new = '''        [land, {**land, "kind": "build", "step": "review", "wait": None}, card,
             {**card, "progress": proposed},'''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev ruff format tests/test_board.py >/dev/null; timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "landings_notes_say or unattended_only_from_the_lock" 2>&1 | grep -E "^E  .*Assert|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: 008factoryReopen draftsT1–––now: gatepull request #12: checks runningL1now: gate→ now: landing L1 · gate30s so far▾
    1 failed, 1 passed in 1.15s
    [This command modified 1 file you've previously read: tests/test_board.py. Call Read before editing.]

### Call 83

Command:
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "landings_notes_say" 2>&1 | grep -E "^>|^E" | head -12
Exit: 0
Stages: 1 0 0
Output:
    >       assert "running" not in _text(gating) and "running" not in _text(told), _text(told)
    E       AssertionError: 008factoryReopen draftsT1–––now: gatepull request #12: checks runningL1now: gate→ now: landing L1 · gate30s so far▾
    E       assert ('running' not in 'L1now: gate...1230s so far'
    E
    E         'running' is contained here:
    E           230s so far and 'running' not in '008factoryR...e30s so far▾'
    E
    E         'running' is contained here:
    E           2: checks runningL1now: gate→ now: landing L1 · gate30s so far▾
    E         ?           +++++++)

### Call 84

Command:
    sed -n "$(grep -n 'pull = {"said": "pull request #12: checks running"' tests/test_board.py | cut -d: -f1),+0p" tests/test_board.py
Exit: 0
Output:
        pull = {"said": "pull request #12: checks running", "url": "https://github.com/o/r/pull/12"}

### Call 85

Command:
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "landings_notes_say or unattended_only_from_the_lock" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    2 passed in 1.09s

### Call 86

Command:
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "landings_notes_say or unattended_only_from_the_lock" -rA 2>&1 | grep -E "^FAILED|^E  .*Assert" | cut -c1-150
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ['30s so far ...2 of 3 times'] == ['30s so far'...2 of 3 times']
    E       AssertionError: [['→ now: landing L1 · gate'], ['→ now: landing L1 · gate'], ['→ now: gate']]
    FAILED tests/test_board.py::test_a_landings_notes_say_its_place_wait_and_moves
    FAILED tests/test_board.py::test_the_page_says_unattended_only_from_the_lock

### Call 87

Command:
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_board.py -k "landings_notes_say or unattended_only_from_the_lock" -rA 2>&1 | grep -E "^FAILED|^E  .*Assert" | cut -c1-150
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: 008factoryReopen draftsT1–––now: gatepull request #12: checks pendingL1now: gate→ now: landing L1 · gate · waiting on #1230s s
    FAILED tests/test_board.py::test_a_landings_notes_say_its_place_wait_and_moves

### Call 88

Command:
    timeout 900 uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_board.py 2>&1 | grep -E "^FAILED|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_board.py::test_an_escalation_on_answered_lines_is_ready - T...
    FAILED tests/test_board.py::test_a_finding_alone_never_holds_a_card - TypeErr...
    FAILED tests/test_board.py::test_a_train_with_no_loop_running_needs_you[test]
    FAILED tests/test_board.py::test_a_train_with_no_loop_running_needs_you[shipped]
    FAILED tests/test_board.py::test_a_change_left_out_at_begin_needs_you[test]
    FAILED tests/test_board.py::test_a_change_left_out_at_begin_needs_you[shipped]
    FAILED tests/test_board.py::test_the_board_and_status_read_a_landing_in_flight_alike
    FAILED tests/test_board.py::test_status_places_each_change_under_its_board_column
    FAILED tests/test_board.py::test_a_plan_change_being_specified_is_designing
    FAILED tests/test_board.py::test_a_rounds_arbitrate_cell_says_what_the_arbiter_kept
    FAILED tests/test_board.py::test_a_ship_under_way_sits_under_landing - TypeEr...
    FAILED tests/test_board.py::test_card_reading_reads_each_rounds_gate_and_the_landing_rounds
    FAILED tests/test_board.py::test_a_round_that_sent_work_back_takes_the_changes_tone
    13 failed, 744 passed, 96 skipped in 80.76s (0:01:20)

### Call 89

Command:
    timeout 900 uv run --group dev pytest -q -n 1 tests/test_board.py -k "escalation_on_answered_lines_is_ready or rounds_arbitrate_cell_says or card_reading_reads_each_rounds_gate" 2>&1 | grep -E "^E  |Error" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       TypeError: _placed() missing 2 required positional arguments: 'mark' and 'drawn'
    <path-to-clone>/.claude/worktrees/849-card-shows-what-ran/tests/test_board.py:2448: TypeError
    E       AssertionError: []
    E       assert [] == [('✓ arbitrat...arbiter yet')]
    E
    E         Right contains 2 more items, first extra item: ('✓ arbitrate', 'the arbiter kept 1 · dropped 1')
    E         Use -v to get more diff
    tests/test_board.py:4735: AssertionError
    E       AssertionError: [{'round': 1, 'built': False, 'reviews': {'code': {'verdict': 'CHANGES', 'changes': 1}}, 'verified': {'kept': 1, 'dropped': 0}, ...}, {'round': 2, 'built': False, 'reviews': {}, 'verified': None, ...}]
    E       assert [{'round': 1,...': None, ...}] == [{'round': 1,...': None, ...}]
    E
    E         At index 0 diff: {'round': 1, 'built': False, 'reviews': {'code': {'verdict': 'CHANGES', 'changes': 1}}, 'verified': {'kept': 1, 'dropped': 0}, 'gate': 'FAIL', 'answered': None} != {'round': 1, 'built': False, 'reviews': {'code':
    E         Use -v to get more diff
    tests/test_board.py:7068: AssertionError

### Call 90

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    s = s.replace("def _placed(step: str, mark: str, drawn: bool) -> list[str]:", "def _land_cells(step: str, mark: str, drawn: bool) -> list[str]:")
    s = s.replace("== _placed(step, mark, drawn)", "== _land_cells(step, mark, drawn)")
    p.write_text(s)
    EOF
    grep -n "_land_cells\|_placed(step" tests/test_board.py | head; sed -n "$(grep -n 'def test_a_rounds_arbitrate_cell_says_what_the_arbiter_kept' tests/test_board.py | cut -d: -f1),+30p" tests/test_board.py; sed -n 7040,7075p tests/test_board.py
Exit: 0
Output:
        vouched: list[str] = []
        _gate_file(folder, "build/round-1.gate.md", ["FAIL", "PASS"], vouched)
        _gate_file(folder, "build/round-2.gate.md", ["PASS"], None)
        _write(folder / "reviews" / "land-1" / "code.md", "VERDICT: CHANGES\n- CHANGE: a: b\n")
        _write(folder / "reviews" / "land-1" / "verified.md", "- KEPT: code: a: b\n")
        _gate_file(folder, "build/land-1.gate.md", ["FAIL"], vouched)
        _gate_file(folder, "build/land-2.gate.md", ["PASS"], vouched)
        (repo / ".git" / records.RECORDS_LEDGER).write_text("".join(vouched), encoding="utf-8")
        # The ledger above replaced the fixture's vouch of its built answer (456).
        _patched(repo, folder)
        card = _cards(repo)["003-draft-export"]
        assert [(r["round"], r["gate"]) for r in card["rounds"]] == [(1, "PASS"), (2, None)]
        assert card["land_rounds"] == [
            {
                "round": 1,
                "built": False,
                "reviews": {"code": {"verdict": "CHANGES", "changes": 1}},
                "verified": {"kept": 1, "dropped": 0},
                "gate": "FAIL",
            },

### Call 91

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    old = '''    """187 R17: a past round's arbitrate cell says `arbitrate`, done once the arbiter wrote, its
        title what the arbiter kept and dropped, or that there is no arbiter yet; never `verifier`."""
        unweighed = {**ROUND_ONE, "round": 2, "verified": None}
        got = _run_cards("roundRows(input)", {**CARD, "mode": "factory", "progress": None,
                                              "rounds": [ROUND_ONE, unweighed],
                                              "land_rounds": []})  # fmt: skip
        cells = [(_text(n), n["attrs"].get("title")) for n in _nodes(got, "span")
                 if "arbitrate" in _text(n)]  # fmt: skip
        assert cells == [("✓ arbitrate", "the arbiter kept 1 · dropped 1"),
                         ("arbitrate", "no arbiter yet")], cells  # fmt: skip
    '''
    new = '''    """187 R17, 849 R2, R9: a past round's arbitrate cell is drawn once the arbiter wrote, its
        title what the arbiter kept and dropped: `arbitrate` when it kept none, `arbiter kept <k>`
        when it kept any; a round with no arbiter has no cell; never `verifier`."""
        unweighed = {**ROUND_ONE, "round": 2, "verified": None}
        clean = {**ROUND_ONE, "round": 3, "verified": {"kept": 0, "dropped": 2}}
        got = _run_cards("roundRows(input)", {**CARD, "mode": "factory", "progress": None,
                                              "rounds": [ROUND_ONE, unweighed, clean],
                                              "land_rounds": []})  # fmt: skip
        cells = [(_text(n), n["attrs"].get("title")) for n in _nodes(got, "span")
                 if "arbit" in _text(n)]  # fmt: skip
        assert cells == [("✓ arbiter kept 1", "the arbiter kept 1 · dropped 1"),
                         ("✓ arbitrate", "the arbiter kept 0 · dropped 2")], cells  # fmt: skip
    '''
    assert old in s
    s = s.replace(old, new)
    old = '''            "verified": {"kept": 1, "dropped": 0},
                "gate": "FAIL",
            },'''
    assert s.count(old) == 1
    s = s.replace(old, '''            "verified": {"kept": 1, "dropped": 0},
                "gate": "FAIL",
                "answered": None,
            },''')
    p.write_text(s)
    EOF
    sed -n 7076,7090p tests/test_board.py
Exit: 0
Output:
                "gate": "FAIL",
                "answered": None,
            },
            {"round": 2, "built": False, "reviews": {}, "verified": None, "gate": "PASS"},
        ], card["land_rounds"]
        assert card["column"] == "ready", "the reading adds no problem"
        hand = _cards(repo)["001-reopen-drafts"]
        assert "land_rounds" not in hand, "a card built by hand reads no run"


    SPEC_THREE = """\
    # 003 — spec

    ## Requirements

### Call 92

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    old = '''        {"round": 2, "built": False, "reviews": {}, "verified": None, "gate": "PASS"},
        ], card["land_rounds"]'''
    assert s.count(old) == 1
    s = s.replace(old, '''        {"round": 2, "built": False, "reviews": {}, "verified": None, "gate": "PASS",
             "answered": None},
        ], card["land_rounds"]''')
    p.write_text(s)
    EOF
    uv run --group dev ruff format tests/test_board.py > /dev/null; timeout 900 uv run --group dev pytest -q -n 1 tests/test_board.py -k "escalation_on_answered_lines_is_ready or rounds_arbitrate_cell_says or card_reading_reads_each_rounds_gate or finding_alone_never or train_with_no_loop or left_out_at_begin or landing_in_flight_alike or under_its_board_column or being_specified_is_designing or ship_under_way or sent_work_back_takes" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: '✓ reviews 2/2'
    1 failed, 15 passed in 8.44s
    [This command modified 1 file you've previously read: tests/test_board.py. Call Read before editing.]

### Call 93

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    start = s.index("def test_a_round_that_sent_work_back_takes_the_changes_tone() -> None:")
    end = s.index('    table = _run_cards("roundsTable(input)", {**CARD, "rounds": [ROUND_ONE, CLEAN_ROUND],', start)
    seg = s[start:end]
    reps = [
        ('''    never change. A landing round, a patch round and the round under way's done reviews cell read
        the same; in the drawer's table a CHANGES cell and a kept arbiter take the tone."""''',
         '''    say so in words (849 R9). A landing round, a patch round and the round under way's done
        reviews cell read the same; in the drawer's table a CHANGES cell and a kept arbiter take the
        tone."""'''),
        ('''    assert sent["✓ reviews 2/2"] == "step done changes", sent
        assert sent["✓ arbitrate"] == "step done changes", sent''',
         '''    assert sent["✓ reviews 2 · 1 asked for changes"] == "step done changes", sent
        assert sent["✓ arbiter kept 1"] == "step done changes", sent'''),
        ('''                     "✓ reviews 2/2": "step done", "✓ arbitrate": "step done",
                         "rework": "step todo"}, clean  # fmt: skip''',
         '''                     "✓ reviews 2": "step done", "✓ arbitrate": "step done"}, clean  # fmt: skip'''),
        ('''    assert land["✓ reviews 2/2"] == land["✓ arbitrate"] == "step done changes", land''',
         '''    assert land["✓ reviews 2 · 1 asked for changes"] == land["✓ arbiter kept 1"] == (
            "step done changes"
        ), land'''),
        ('''    assert _tones(patched[0])["✓ reviews 2"] == "step done changes"''',
         '''    assert _tones(patched[0])["✓ reviews 2 · 1 asked for changes"] == "step done changes"'''),
        ('''    assert _tones(now[0])["✓ review"] == "step done changes", _tones(now[0])''',
         '''    assert _tones(now[0])["✓ review · 1 asked for changes"] == "step done changes", _tones(now[0])'''),
    ]
    for a, b in reps:
        assert a in seg, a
        seg = seg.replace(a, b)
    s = s[:start] + seg + s[end:]
    p.write_text(s)
    EOF
    sed -n "$(grep -n 'def test_a_round_that_sent_work_back_takes_the_changes_tone' tests/test_board.py | cut -d: -f1),+6p" tests/test_board.py; uv run --group dev ruff format tests/test_board.py > /dev/null; timeout 900 uv run --group dev pytest -q -n 1 tests/test_board.py -k "sent_work_back_takes" 2>&1 | tail -1
Exit: 0
Output:
    def test_a_round_that_sent_work_back_takes_the_changes_tone() -> None:
        """568: a past round whose reviewer said CHANGES has its reviews cell in the changes tone, and
        its arbitrate cell when the arbiter kept anything; a clean round stays as it was; the words
        say so in words (849 R9). A landing round, a patch round and the round under way's done
        reviews cell read the same; in the drawer's table a CHANGES cell and a kept arbiter take the
        tone."""
        rows = _run_cards(
    1 passed in 1.10s
    [This command modified 1 file you've previously read: tests/test_board.py. Call Read before editing.]

### Call 94

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    old = '''    its arbitrate cell when the arbiter kept anything; a clean round stays as it was; the words
        say so in words (849 R9).'''
    assert old in s
    s = s.replace(old, '''    its arbitrate cell when the arbiter kept anything, each saying so in words (849 R9); a clean
        round stays as it was.''')
    p.write_text(s)
    EOF
    timeout 900 uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_board.py tests/test_modules.py 2>&1 | grep -E "^FAILED|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_modules.py::test_no_record_reader_is_defined_twice - Assert...
    1 failed, 1012 passed, 96 skipped in 94.28s (0:01:34)

### Call 95

Command:
    timeout 600 uv run --group dev pytest -q -p no:xdist tests/test_modules.py -k "no_record_reader_is_defined_twice" 2>&1 | grep -E "^E " | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: defined in run_records.py and again in a factory script: [('factory.py', '_answers')]
    E       assert not [('factory.py', '_answers')]

### Call 96

Command:
    grep -n "_answers\b" scripts/run_records.py; grep -n "def _answered\b\|def _own_land_gate" plugins/factory/scripts/*.py scripts/*.py
Exit: 0
Output:
    1487:def _sent_answers(folder: Path, ledger: Path | None) -> set[str]:
    1509:def _restart_answers(folder: Path, ledger: Path | None) -> list[tuple[int, set[str]]]:
    1511:    `ANSWER:` lines name: a copy of `factory.py`'s `restart_answers()` (760), none with no
    1526:    `unbuilt_answers()` (456 R4), pinned by `tests/test_modules.py` over the same fixtures, but
    1535:    (`_restart_answers()`), each vouched. Each `{id, source, question, why}`."""
    1621:            restarts = _restart_answers(folder, ledger) if restarts is None else restarts
    1633:            sent = _sent_answers(folder, ledger) if sent is None else sent
    2134:def _answers(folder: Path, ask: str) -> dict | None:
    2150:    `answers`, the landing gate of this change it was opened for (`_answers()`, 849 R6), None for
    2160:        answers = _answers(folder, ask) if builds is not None else None
    scripts/metrics.py:1108:def _answered(content: object, calls: dict[str, dict]) -> None:
    scripts/run_records.py:2166:def _answered(folder: Path, n: int, rows: list[dict], ledger: Path | None) -> int | None:

### Call 97

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/run_records.py")
    s = p.read_text()
    for a, b in [("def _answers(folder: Path, ask: str)", "def _own_land_gate(folder: Path, ask: str)"),
                 ("(`_answers()`, 849 R6)", "(`_own_land_gate()`, 849 R6)"),
                 ("answers = _answers(folder, ask) if", "answers = _own_land_gate(folder, ask) if"),
                 ("def _answered(folder: Path, n: int", "def _land_answered(folder: Path, n: int"),
                 ('"answered": _answered(folder, n, patch_rows, ledger)', '"answered": _land_answered(folder, n, patch_rows, ledger)'),
                 ("(`_answered()`, 849 R6)", "(`_land_answered()`, 849 R6)")]:
        assert a in s, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev ruff format scripts/run_records.py >/dev/null; uv run --group dev ruff check scripts tests 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    9148 |     ends = {(label, _text(n)): n["attrs"].get("title") for r in rows
    9149 |             for label, n in [(_cells(r)[0], [k for k in r["kids"] if isinstance(k, dict)][-1])]}  # fmt: skip
         |                                                                                                     ^^^^^^^^^
    9150 |     assert ends[("P3", "stopped")] == "the gate was red three times", ends
    9151 |     assert ends[("P5", "set aside")] == "it shared src/drafts.py with 061", ends
         |

    Found 4 errors.
    [This command modified 1 file you've previously read: scripts/run_records.py. Call Read before editing.]

### Call 98

Command:
    uv run --group dev ruff check scripts tests --output-format concise 2>&1 | tail -6
Exit: 0
Stages: 1 0
Output:
    scripts/run_records.py:2150:101: E501 Line too long (103 > 100)
    scripts/run_records.py:2333:101: E501 Line too long (101 > 100)
    tests/test_board.py:3578:101: E501 Line too long (103 > 100)
    tests/test_board.py:9149:101: E501 Line too long (109 > 100)
    Found 4 errors.

### Call 99

Command:
    sed -n 2134,2152p scripts/run_records.py; sed -n 2326,2336p scripts/run_records.py; sed -n 3576,3580p tests/test_board.py; sed -n 9146,9150p tests/test_board.py
Exit: 0
Output:
        return read_unrun(text)


    def card_reading(folder: Path, problems: list[str], ledger: Path | None = None) -> dict:
        """What a factory run left, as a board card shows it: its rounds, its landing rounds, each
        with the done patch round that `answered` its red gate (`_land_answered()`, 849 R6), its patch
        rounds' rows (`patch_round_rows()`, 516), the approver's decision, the ledger, the cost, the last
        acceptance run's verdict and whether its spec is under way (`specifying()`), each file that
        won't parse a line added to `problems`. A reply the
        `UNRUN` note lists shows its verdict as `UNRUN`, never the one it wrote, since `verdicts`
        rnd = {"round": 1, "built": False, "gate": None, "verified": None, "reviews": {}}
        card = {**CARD, "mode": "factory", "progress": land, "land_rounds": [rnd]}
        proposed = {**land, "step": "gate", "steps": _track(board.LAND_TRACK, 2), "wait": "waiting on #12",
                    "train": None, "moves": 0}  # fmt: skip
        pull = {"said": "pull request #12: checks pending", "url": "https://github.com/o/r/pull/12"}
        [skipped] = [n for n in _nodes(rows[1], "span") if _text(n) == "no review"]
        assert "skipped" in skipped["attrs"]["class"].split(), skipped
        ends = {(label, _text(n)): n["attrs"].get("title") for r in rows
                for label, n in [(_cells(r)[0], [k for k in r["kids"] if isinstance(k, dict)][-1])]}  # fmt: skip
        assert ends[("P3", "stopped")] == "the gate was red three times", ends

### Call 100

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/run_records.py")
    s = p.read_text()
    reps = [
    ('''    (`_patch_end()`), `builds`, the ids its ask record names (`patch_ask_builds()`), and
        `answers`, the landing gate of this change it was opened for (`_own_land_gate()`, 849 R6), None for
        an ask record that won't read. No row for an unvouched ask record, and none with no ledger."""''',
    '''    (`_patch_end()`), `builds`, the ids its ask record names (`patch_ask_builds()`), and
        `answers`, the landing gate of this change it was opened for (`_own_land_gate()`, 849 R6),
        None for an ask record that won't read. No row for an unvouched ask record, and none with no
        ledger."""'''),
    ('''    """What a factory run left, as a board card shows it: its rounds, its landing rounds, each
        with the done patch round that `answered` its red gate (`_land_answered()`, 849 R6), its patch
        rounds' rows (`patch_round_rows()`, 516), the approver's decision, the ledger, the cost, the last
        acceptance run's verdict and whether its spec is under way (`specifying()`), each file that
        won't parse a line added to `problems`. A reply the
    ''',
    '''    """What a factory run left, as a board card shows it: its rounds, its landing rounds, each
        with the done patch round that `answered` its red gate (`_land_answered()`, 849 R6), its
        patch rounds' rows (`patch_round_rows()`, 516), the approver's decision, the ledger, the
        cost, the last acceptance run's verdict and whether its spec is under way (`specifying()`),
        each file that won't parse a line added to `problems`. A reply the
    '''),
    ('''    m = gate and re.fullmatch(rf"{re.escape(folder.name)}/build/land-(\\d+)\\.gate\\.md", gate["file"])''',
    '''    own = rf"{re.escape(folder.name)}/build/land-(\\d+)\\.gate\\.md"
        m = gate and re.fullmatch(own, gate["file"])'''),
    ]
    for a, b in reps:
        assert a in s, a[:60]
        s = s.replace(a, b)
    p.write_text(s)
    p = Path("tests/test_board.py")
    s = p.read_text()
    reps = [
    ('''    proposed = {**land, "step": "gate", "steps": _track(board.LAND_TRACK, 2), "wait": "waiting on #12",
                    "train": None, "moves": 0}  # fmt: skip''',
    '''    proposed = {**land, "step": "gate", "steps": _track(board.LAND_TRACK, 2),
                    "wait": "waiting on #12", "train": None, "moves": 0}  # fmt: skip'''),
    ('''    ends = {(label, _text(n)): n["attrs"].get("title") for r in rows
                for label, n in [(_cells(r)[0], [k for k in r["kids"] if isinstance(k, dict)][-1])]}  # fmt: skip''',
    '''    last = [(_cells(r)[0], [k for k in r["kids"] if isinstance(k, dict)][-1]) for r in rows]
        ends = {(label, _text(n)): n["attrs"].get("title") for label, n in last}'''),
    ]
    for a, b in reps:
        assert a in s, a[:60]
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev ruff format scripts tests >/dev/null; uv run --group dev ruff check scripts tests --output-format concise 2>&1 | tail -3; timeout 900 uv run --group dev pytest -q -n 1 tests/test_modules.py -k "no_record_reader_is_defined_twice or ask_record" tests/test_board.py -k "no_record_reader_is_defined_twice or ask_record or patch_row_says or landings_notes" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    4 passed in 1.80s
    [This command modified 2 files you've previously read: tests/test_board.py, scripts/run_records.py. Call Read before editing.]

### Call 101

Command:
    git grep -n "018-draft-undo\|draft-undo" -- ':!tests/fixtures/board/changes/018-draft-undo' | head; git grep -n "def ledger_line" -A6 scripts/run_records.py; grep -rn "DONE\\\\n\|\"DONE\"\|^DONE" plugins/factory/scripts/patch_round.py | head -5
Exit: 0
Stages: 1 0
Output:
    fatal: option '-A6' must come before non-option arguments

### Call 102

Command:
    git grep -n "draft-undo" | grep -v "^tests/fixtures/board/changes/018" | head; git grep -n -A6 "def ledger_line" scripts/run_records.py; grep -n "DONE\b" plugins/factory/scripts/patch_round.py | head -5
Exit: 0
Stages: 0 0
Output:
    scripts/run_records.py:3809:def ledger_line(change: str, record: str, text: str) -> str:
    scripts/run_records.py-3810-    """The ledger's line for one version of `record` (its path from the change's folder, POSIX)
    scripts/run_records.py-3811-    in change folder `change`."""
    scripts/run_records.py-3812-    row = {"change": change, "record": record, "sha256": record_digest(text)}
    scripts/run_records.py-3813-    return json.dumps(row) + "\n"
    scripts/run_records.py-3814-
    scripts/run_records.py-3815-
    769:    <change>` each, its `DONE-TREE:` and whether it was gated at the tip alone (`GATE: tip`, 614
    995:    reviewed, its tree as it ended (`DONE-TREE:`, 789 R1), refused, writing nothing, when git
    1011:        done = f"{factory.PATCH_DONE}\nREVIEWED: {reviewed}\n"
    1015:        done += f"DONE-TREE: {tree}\n"

### Call 103

Command:
    cd <path-to-clone>/.claude/worktrees/849-card-shows-what-ran/tests/fixtures/board/changes && cat 014-draft-notify/reviews/round-1/code.md 014-draft-notify/reviews/round-1/verified.md 014-draft-notify/intent.md; grep -n "PATCH_DONE =\|PATCH_STOP\b =" ../../../../plugins/factory/scripts/*.py ../../../../scripts/run_records.py | head
Exit: 0
Stages: 0 0
Output:
    created: 2026-11-10
    updated: 2026-11-12
    idea:
    depends_on:
    ---

    # 014 — Notify on a shared draft

    ## Problem

    A reader never hears that a draft was shared.

    ## Outcome

    - Sharing a draft notifies its reader.

    ## Open questions

    - ~~Which drafts count?~~ Resolved: every saved one.
    ../../../../plugins/factory/scripts/factory.py:10046:PATCH_DONE, PATCH_STOP = "DONE", "STOP"

### Call 104

Command:
    cd <path-to-clone>/.claude/worktrees/849-card-shows-what-ran && F=tests/fixtures/board/changes/019-draft-pins && mkdir -p $F/build $F/reviews/round-1 $F/reviews/round-2 $F/reviews/land-2 $F/runs && cat > $F/intent.md <<'EOF'
    ---
    id: 019
    slug: draft-pins
    tier: 1
    impact: minor
    stage: test
    created: 2026-11-14
    updated: 2026-11-20
    idea:
    depends_on:
    ---

    # 019 — Pin a draft to the top of the list

    ## Problem

    A draft in use sinks under newer ones.

    ## Outcome

    - A pinned draft stays at the top of the list.

    ## Open questions

    - ~~How many pins?~~ Resolved: three.
    EOF
    printf 'Built slice 1.\n\n## Evidence\n\n$ ./check.sh\n12 passed\nexit: 0\n' > $F/build/round-1.md
    printf 'Reworked the pin order.\n\n## Evidence\n\n$ ./check.sh\n13 passed\nexit: 0\n' > $F/build/round-2.md
    printf '# Gate, round 1\n\n## Attempt 1\n\nVerdict: PASS\nBuild: 5b1e9c0d7a2f4e38\nExit: 0\nSeconds: 38.4\nCommand: ./check.sh\nLast 1 lines of its output:\n    12 passed\n' > $F/build/round-1.gate.md
    printf '# Gate, round 2\n\n## Attempt 1\n\nVerdict: PASS\nBuild: 7c3a1d9e0b4f6a52\nExit: 0\nSeconds: 39.1\nCommand: ./check.sh\nLast 1 lines of its output:\n    13 passed\n' > $F/build/round-2.gate.md
    printf 'VERDICT: CHANGES\n- CHANGE: src/pins.py:14: keep the pin order stable\n- CHANGE: src/pins.py:30: cap pins at three\n\n## Notes\n\nRead.\n' > $F/reviews/round-1/code.md
    printf 'VERDICT: PASS\n\n## Notes\n\nFine.\n' > $F/reviews/round-1/test.md
    printf -- '- KEPT: code: src/pins.py:14: keep the pin order stable\n- DROPPED: code: src/pins.py:30: cap pins at three: the spec sets no cap\n' > $F/reviews/round-1/verified.md
    printf 'VERDICT: PASS\n\n## Notes\n\nFine.\n' > $F/reviews/round-2/code.md
    printf 'DECISION: READY\n\nIt does what the intent says.\n\n- IMPACT: minor — a new action\n' > $F/decision.md
    printf 's-builder\n' > $F/runs/builder.sessions
    printf 'GATE: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nBuild: 9d2f4a6c8e0b1d37\nExit: 1\nSeconds: 44.0\nCommand: ./check.sh\nLast 2 lines of its output:\n    FAILED tests/test_pins.py::test_order_survives_a_reload\n    1 failed, 12 passed\n' > $F/build/land-1.gate.md
    printf 'GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nBuild: 2e8b0c4d6f1a3e59\nExit: 0\nSeconds: 40.2\nCommand: ./check.sh\nLast 1 lines of its output:\n    13 passed\n' > $F/build/land-2.gate.md
    printf 'VERDICT: PASS\n\n## Notes\n\nStill reads as built.\n' > $F/reviews/land-2/behaviour.md
    BASE=$(printf 'a%.0s' $(seq 40))
    for k in 1 2; do
      printf 'OPENED-BY: train 2026-11-19T10:00:00Z\nCAUSE: gate\nGATE: 019-draft-pins/build/land-1.gate.md attempt 1\nBASE-TREE: %s\n' "$BASE" > $F/build/patch-$k.ask.md
    done
    printf 'Patched the reload order.\n' > $F/build/patch-1.md
    printf 'GATE: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nBuild: 4a6c8e0b2d1f3a57\nExit: 1\nSeconds: 43.5\nCommand: ./check.sh\nLast 1 lines of its output:\n    1 failed, 12 passed\n' > $F/build/patch-1.gate.md
    printf 'STOP\nWHY: its session ended before the gate passed\n' > $F/build/patch-1.stop.md
    printf 'Patched the reload order again.\n' > $F/build/patch-2.md
    printf 'GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nBuild: 6b8d0f2a4c3e5b71\nExit: 0\nSeconds: 41.0\nCommand: ./check.sh\nLast 1 lines of its output:\n    13 passed\n' > $F/build/patch-2.gate.md
    printf 'DONE\nREVIEWED: no\n' > $F/build/patch-2.done.md
    printf '{"step": "ship", "round": 1, "since": "2026-11-19T09:00:00Z", "seconds": 60}\n' > $F/runs/land-times.jsonl
    uv run --quiet python -c "
    import importlib.util, sys
    sys.path.insert(0, 'plugins/factory/scripts')
    spec = importlib.util.spec_from_file_location('f', 'plugins/factory/scripts/factory.py'); f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
    print(f.land_step_text({'step': 'review', 'round': 2, 'moves': 1, 'limit': 3}, '', None, []), end='')
    " > $F/runs/land-step.md 2>/tmp/ls.err || cat /tmp/ls.err | tail -3; cat $F/runs/land-step.md; diff <(sed -n 1,20p tests/fixtures/board/changes/012-draft-publish/runs/land-step.md) $F/runs/land-step.md
Exit: 0
Output:
    STEP: review
    ROUND: 2
    MOVES: 1
    LIMIT: 3
    SINCE:
    2c2
    < ROUND: 1
    ---
    > ROUND: 2

### Call 105

Command:
    cd <path-to-clone>/.claude/worktrees/849-card-shows-what-ran && python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/fixtures/board/build.sh")
    s = p.read_text()
    old = '''# A gate record a change carries (`build/round-<n>.gate.md`, `build/land-<n>.gate.md`) is vouched
    # in the factory's records ledger, as the factory vouches each one it writes: a line of its change,
    # its path in the folder and its text's sha256.'''
    new = '''# A gate record a change carries (`build/round-<n>.gate.md`, `build/land-<n>.gate.md`,
    # `build/patch-<k>.gate.md`), and a patch round's ask, done, stop and aside records, are vouched in
    # the factory's records ledger, as the factory vouches each one it writes: a line of its change,
    # its path in the folder and its text's sha256.'''
    assert old in s
    s = s.replace(old, new)
    old = '''  for record in "$tree/.sdlc/work/$name"/build/*.gate.md; do'''
    new = '''  work="$tree/.sdlc/work/$name"
      for record in "$work"/build/*.gate.md "$work"/build/patch-*.ask.md "$work"/build/patch-*.done.md \\
        "$work"/build/patch-*.stop.md "$work"/build/patch-*.aside.md; do'''
    assert old in s
    s = s.replace(old, new)
    s = s.replace('''# fails as it says; a round's gate record a change carries is vouched as the factory vouches one.''', '''# fails as it says; a round's gate record, and a patch round's records, a change carries are
    # vouched as the factory vouches each.''')
    p.write_text(s)
    EOF
    sed -n 1,10p tests/fixtures/board/build.sh; sed -n 55,72p tests/fixtures/board/build.sh; sh -n tests/fixtures/board/build.sh && echo syntax-ok
Exit: 0
Output:
    # board fixture's data for the UI review (`[ui] fixture` in .sdlc/factory.toml), and for
    ledger="$(g rev-parse --path-format=absolute --git-common-dir)/sdlc-factory-records.jsonl"
    digest() {
      if command -v sha256sum > /dev/null 2>&1; then sha256sum "$1"; else shasum -a 256 "$1"; fi |
        cut -d ' ' -f 1
    }

    for src in "$changes"/[0-9]*-*/; do
      name=$(basename "$src")
      tree=".claude/worktrees/$name"
      g worktree add -q -b "$name" "$tree" main
      mkdir -p "$tree/.sdlc/work"
      cp -R "${src%/}" "$tree/.sdlc/work/$name"
      work="$tree/.sdlc/work/$name"
      for record in "$work"/build/*.gate.md "$work"/build/patch-*.ask.md "$work"/build/patch-*.done.md \
        "$work"/build/patch-*.stop.md "$work"/build/patch-*.aside.md; do
        [ -f "$record" ] || continue
        printf '{"change": "%s", "record": "build/%s", "sha256": "%s"}\n' \
          "$name" "$(basename "$record")" "$(digest "$record")" >> "$ledger"
    syntax-ok

### Call 106

Command:
    D=$(mktemp -d)/drafts && env -u VIRTUAL_ENV sh tests/fixtures/board/build.sh tests/fixtures/board/changes "$D" >/dev/null 2>&1; echo "built=$?"; uv run --quiet python - "$D" <<'EOF'
    import importlib.util, sys, json
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("sdlc_x", "scripts/sdlc.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    b = m._load_board()
    st = b.state(Path(sys.argv[1]))
    c = {x["change"]: x for x in st["changes"]}["019-draft-pins"]
    print(c["column"], c["stage"], c["problems"])
    print("rounds", [(r["round"], r["gate"], r.get("verified")) for r in c["rounds"]])
    print("land", [(r["round"], r["gate"], r["answered"]) for r in c["land_rounds"]])
    print("patch", [(r["round"], r["gate"], r["state"], r["answers"]) for r in c["patch_rounds"]])
    print("progress", c["progress"]["kind"], c["progress"]["step"], c["progress"]["round"])
    print("land_clock", c["land_clock"], "patching", c["patching"], "needs", c["needs"])
    EOF
Exit: 0
Output:
    built=0
    landing test []
    rounds [(1, 'PASS', {'kept': 1, 'dropped': 1}), (2, 'PASS', None)]
    land [(1, 'FAIL', 2), (2, 'PASS', None)]
    patch [(1, 'FAIL', 'stopped', {'round': 1, 'attempt': 1}), (2, 'PASS', 'done', {'round': 1, 'attempt': 1})]
    progress land review 2
    land_clock {'since': '2026-11-19T09:00:00Z', 'elapsed': 3783337} patching None needs []

### Call 107

Command:
    grep -n "def _loaded" -A12 tests/test_board_browser.py; sed -n 573,622p tests/test_board_browser.py; sed -n 838,858p tests/test_board_browser.py
Exit: 0
Output:
    def test_the_theme_switch_is_remembered(board_url, chromium) -> None:
        assert early.get_attribute("aria-current") == "false"


    # Each step cell's text and computed background on a card's round rows, as `[row, text, bg]`, and
    # the backgrounds `--changes-bg` and `--pass-bg` resolve to.
    TONES = """(name) => {
      const bg = (v) => {
        const probe = document.createElement('span');
        probe.style.background = `var(${v})`;
        document.body.append(probe);
        const got = getComputedStyle(probe).backgroundColor;
        probe.remove();
        return got;
      };
      const rows = document.querySelectorAll(`.card[data-change="${name}"] .round-row`);
      const cells = [...rows].flatMap((row) => [...row.querySelectorAll('.step')].map((s) =>
        [row.querySelector('.r').textContent, s.textContent, getComputedStyle(s).backgroundColor]));
      return { cells, changes: bg('--changes-bg'), pass: bg('--pass-bg') };
    }"""

### Call 108

Command:
    cat tests/fixtures/board/changes/008-draft-import/reviews/round-1/*.md; grep -n "matchMedia\|innerWidth" scripts/board.html | head
Exit: 0
Stages: 0 0
Output:
    VERDICT: CHANGES
    - CHANGE: src/import.py:12: read the front matter

    ## Notes

    Read.
    - KEPT: code: src/import.py:12: read the front matter
    1962:const DARK = window.matchMedia("(prefers-color-scheme: dark)");

### Call 109

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board_browser.py")
    s = p.read_text()
    old = '''    assert tone[("B1", "✓ reviews 1/1")] == got["changes"], got
        assert tone[("B1", "✓ arbitrate")] == got["changes"], got'''
    new = '''    assert tone[("B1", "✓ reviews 1 · 1 asked for changes")] == got["changes"], got
        assert tone[("B1", "✓ arbiter kept 1")] == got["changes"], got'''
    assert old in s
    s = s.replace(old, new)
    old = '''    """568: the fixture's 008 sent work back in B1 (code said CHANGES, the arbiter kept it) and
        passed clean in B2: B1's reviews and arbitrate cells are drawn in the changes background, B2's
        reviews cell in the plain done one, each still saying `✓`; in the drawer's rounds table the
        CHANGES cell takes the changes background too."""'''
    new = '''    """568: the fixture's 008 sent work back in B1 (code said CHANGES, the arbiter kept it) and
        passed clean in B2: B1's reviews and arbitrate cells are drawn in the changes background, B2's
        reviews cell in the plain done one, each still saying `✓`, B1's saying what sent work back
        (849 R9); in the drawer's rounds table the CHANGES cell takes the changes background too."""'''
    assert old in s
    s = s.replace(old, new)
    s = s.rstrip("\n") + '''


    # Each step cell of a card's round rows that reaches past the card's right edge, and whether the
    # page scrolls sideways, at the viewport the page was opened in.
    SPILLS = """(name) => {
      const card = document.querySelector(`.card[data-change="${name}"]`);
      const edge = card.getBoundingClientRect().right;
      const cells = [...card.querySelectorAll('.round-row .step')];
      const shown = cells.filter((s) => s.getBoundingClientRect().width > 0);
      const out = shown.filter((s) => s.getBoundingClientRect().right > edge + 0.5)
        .map((s) => [s.textContent, s.getBoundingClientRect().right, edge]);
      const root = document.documentElement;
      return { shown: shown.length, out, sideways: root.scrollWidth > root.clientWidth };
    }"""


    @pytest.mark.browser
    @pytest.mark.parametrize("size", [(1101, 900), (390, 844)], ids=["narrowest-column", "phone"])
    def test_the_card_fits_at_its_narrowest_and_on_a_phone(board_url, chromium, size) -> None:
        """849 R13: the fixture's 019, mid-landing with two build rounds, a stopped and a done patch
        round and a landing gate the done one answered, keeps every step cell inside its card at the
        narrowest a column gets (five columns at 1101 wide) and at phone width, and the page never
        scrolls sideways."""
        _, url = board_url
        page = chromium.new_page(viewport={"width": size[0], "height": size[1]})
        _loaded(page, url)
        got = page.evaluate(SPILLS, "019-draft-pins")
        assert got["shown"] >= 10, got
        assert got["out"] == [] and not got["sideways"], got
    '''
    p.write_text(s)
    EOF
    uv run --group dev ruff format tests/test_board_browser.py >/dev/null; timeout 900 env SDLC_BROWSER=required uv run --group dev pytest -q -p no:xdist tests/test_board_browser.py -k "fits_at_its_narrowest or sent_work_back_reads_amber" 2>&1 | grep -E "^E  |passed|failed|skipped" | head
Exit: 0
Stages: 0 0 0
Output:
    3 passed, 23 deselected in 11.79s

### Call 110

Command:
    timeout 900 env SDLC_BROWSER=required uv run --group dev pytest -q -p no:xdist tests/test_board_browser.py -k "fits_at_its_narrowest" 2>&1 | grep -E "^E  .*Assert|passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'shown': 18, 'out': [['✓ reviews 2 · 1 asked for changes', 1221.46875, 1085], ['✓ arbiter kept 1', 1320.0625, 1085], ...eviews 1', 1105.53125, 1085], ['stopped', 1087.265625,
    E       AssertionError: {'shown': 18, 'out': [['✓ arbiter kept 1', 453.671875, 374], ['✓ rework', 517.09375, 374]], 'sideways': True}
    2 failed, 24 deselected in 6.24s

### Call 111

Command:
    mkdir -p /tmp/849shot && cat > /tmp/849shot/shot.py <<'EOF'
    import importlib.util, subprocess, sys, threading, tempfile
    from pathlib import Path
    from playwright.sync_api import sync_playwright
    root = Path(sys.argv[1]); out = Path(sys.argv[2])
    d = Path(tempfile.mkdtemp()) / "drafts"
    subprocess.run(["sh", str(root / "tests/fixtures/board/build.sh"), str(root / "tests/fixtures/board/changes"), str(d)], check=True, capture_output=True)
    spec = importlib.util.spec_from_file_location("s", root / "scripts/sdlc.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    srv = m._load_board().serve(d, 0); threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{srv.server_address[1]}/"
    with sync_playwright() as p:
        b = p.chromium.launch()
        for w, h in ((1101, 900), (390, 844)):
            pg = b.new_page(viewport={"width": w, "height": h}); pg.goto(url); pg.locator("#col-needs-you").wait_for()
            for name in ("019-draft-pins", "008-draft-import"):
                el = pg.locator(f'.card[data-change="{name}"]'); el.wait_for(); el.screenshot(path=str(out / f"{name}-{w}.png"))
        b.close()
    srv.shutdown()
    EOF
    env -u VIRTUAL_ENV timeout 300 uv run --group dev python -I /tmp/849shot/shot.py "$PWD" /tmp/849shot && ls /tmp/849shot
Exit: 0
Output:
    008-draft-import-1101.png
    008-draft-import-390.png
    019-draft-pins-1101.png
    019-draft-pins-390.png
    shot.py

### Call 112

Command:
    grep -n "gate FAIL\|train --run takes\|arbitrate\|reviews <n>\|round row\|B<n>\|L<n>\|P<k>\|unattended\|rounds table\|\`run \|foot" docs/REFERENCE.md | head -40
Exit: 0
Stages: 0 0
Output:
    379:the agent (the harness's `Co-Authored-By:` line and "Generated with" footer; the commits
    861:call that only reads with the commands a landing may run unattended, `sed -n` by line number or
    2079:land it`), a stall (`Stalled at arbitrate for 25 minutes`), a Ready built by hand (`Ready · ship
    2147:its effort on hover), a part not known yet reading `–`. Its foot says when it was opened (`opened
    2149:clock (`run 2h 14m`: from its first agent session to the approver's decision before its landing,
    2153:`runs/`) adds its rounds as one block of rows, each build round `B<n>` and each landing round
    2154:`L<n>`, a row's cells its build, gate, `reviews <k>/<n>` (each reviewer's verdict on hover;
    2157:arbitrate and rework, each said `✓`, `now:` or nothing, and a `→ now: <step>` line under them.
    2159:any reviewer said CHANGES, and its arbitrate cell when the arbiter kept any, as the table's
    2161:Each patch round adds a `P<k>` row between them, its cells build, gate, `reviews <n>` (`no
    2165:one: `reviews <n>`), the line reads `→ now: patching · <step>`, and one more line names what it
    2168:under way (build, gate, reviews *n/m*, arbitrate, rework, approve) is read from the
    2186:arbitrate, close; while a train gates or builds at its tip, or at a bisected prefix, each change
    2222:a loop holds that lock, each train card not stopped says `running unattended: train --run takes
    2273:while it waits on the person, its size line and foot; beside `Raw`, a `GitHub issue #14` button
    2275:a factory run's rounds table. Its files are grouped: Documents, Build,
    3178:candidate is hidden then; with fewer than three measured, it names nothing. `footprint` is what
    3182:null and `why.footprint` says so. `growth`, in the plugin's own repo only (null elsewhere, with
    3409:and `arbitrate` runs are shared equally among the `rework`, `decided` and `direct` runs that sent
    3577:footprint and growth too, never in a host's), and last `## Hosts`, which in your repo is one line

### Call 113

Command:
    sed -n 2140,2230p docs/REFERENCE.md; sed -n 2268,2280p docs/REFERENCE.md
Exit: 0
Output:
    and never creating it, and `runs/land-step.md` alone never claims a live loop: a train card
    whose step is in flight while no loop holds the lock is under Needs you, in `/sdlc:status` too,
    saying the landing loop isn't running and that `/sdlc-factory:land` takes it from its last step.
    While
    `/sdlc-factory:autopilot` runs, the page has a red border and a band at the top: its time used and
    left, its cost against its cap, its review debt and change risk against their limits, the wave
    under way, the changes it opened, built, landed and parked, and its calls waiting for review,
    whose yes approved the run (its record's `APPROVES:` line, not yet released) reads `waits on 288,
    290 to land, then builds on its approved run`, and then `/sdlc-factory:build NNN starts its
    approved run, with no question`. A
    click on a card opens its drawer, headed by the change's number with two plain pills, `factory`
    or `by hand` and its column (`needs you`), then its title, then the card's own action row, only
    while it waits on the person, its size line and foot; beside `Raw`, a `GitHub issue #14` button
    opens the change's issue in a new tab when it has one. Under the head come the Yours section and
    a factory run's rounds table. Its files are grouped: Documents, Build,
    the latest review round, earlier rounds folded under `Earlier rounds (N)`, Landing, Runs. Each
    file carries a note read from it, a dot coloured by its tone: a review's verdict (`PASS`,
    `CHANGES 2`, `UNRUN`), the arbiter's `kept 1 · dropped 0`, a decision's `READY` or `ESCALATE`, a
    gate record's attempts (`FAIL→PASS`, or `unvouched` for one the records ledger doesn't vouch for),
    the open decisions, the undone notes and the findings by disposition. A click opens

### Call 114

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    reps = [
    ('''or to now while it runs) and what its agents cost (`$4.12`, the API-equivalent figure and the
    minutes on hover), then `quiet 2d` once nothing has touched it for as long as `/sdlc:status` calls
    a change quiet (`quiet` alone if nothing ever has). A change the factory ran on (its folder holds
    `runs/`) adds its rounds as one block of rows, each build round `B<n>` and each landing round
    `L<n>`, a row's cells its build, gate, `reviews <k>/<n>` (each reviewer's verdict on hover;
    `reviews <k>/<n>, builder skipped <reviewers>` on the round under way when the run's builder left
    reviewers out of its light panel, each skip's reason on hover),
    arbitrate and rework, each said `✓`, `now:` or nothing, and a `→ now: <step>` line under them.
    A round that sent work back keeps its `✓` but draws its reviews cell in the changes tone when
    any reviewer said CHANGES, and its arbitrate cell when the arbiter kept any, as the table's
    cells do; a clean round stays green.
    Each patch round adds a `P<k>` row between them, its cells build, gate, `reviews <n>` (`no
    review` for a done round with none) and its end (`done`, or `stopped` with its why on hover).
    While the newest one runs, at `test` or on a change a train put back, its step under way is read
    from its own records alone (no report: build; no gate yet: gate; a red gate: `fixing`; a green
    one: `reviews <n>`), the line reads `→ now: patching · <step>`, and one more line names what it
    builds, by id alone (`P1 builds: D6, R1, land-1 code`);
    its drawer adds a table of the rounds against the gate, each reviewer and the arbiter. The round''',
    '''or to now while it runs), while it lands how long its landing has taken (`landing <dur>`, such
    as `landing 1h 30m`: from its first landing step, in `runs/land-times.jsonl`, else the step under
    way, to now, stops and restarts included), and what its agents cost (`$4.12`, the API-equivalent
    figure and the minutes on hover, which say a landing's sessions are in it), then `quiet 2d` once
    nothing has touched it for as long as `/sdlc:status` calls a change quiet (`quiet` alone if
    nothing ever has). A change the factory ran on (its folder holds `runs/`) adds its rounds as one
    block of rows, each build round `B<n>`, then each patch round `P<k>`, then each landing round
    `L<n>`, each step's state said in its words (`✓`, `✗`, `now:`, `stopped:`, or nothing for a step
    still to come), and a `→ now: <step>` line under them. A finished row draws only the steps that
    ran: a build round's build (with its report), its gate always (`✓ gate` on a vouched pass, `✗
    gate` on a vouched fail, `gate –` with no vouched record), `reviews <n>` with a reply (each
    reviewer's verdict on hover), `arbitrate` with the arbiter's record, and `✓ rework` when a later
    round exists; a landing round's gate, reviews and arbitrate each only on its record, and no row
    at all with none. The round under way keeps the track's own steps, its live one marked and those
    still to come (`reviews <k>/<n>`, and `reviews <k>/<n>, builder skipped <reviewers>` when the
    run's builder left reviewers out of its light panel, each skip's reason on hover), but ticks
    `arbitrate` only on its arbiter's record and `rework` only on a later round's builder report, and
    draws neither without it. A failed gate reads `✗ gate` in orange with no tick, on build, patch
    and landing rows, its hover and label saying it failed (a landing gate's, that it ran on the
    stack, never which change caused it), and `✗ gate, then P<k>` once a done patch round opened for
    that red, at its last attempt, answered it. A round that sent work back keeps its `✓` and says
    why in words, in orange: `reviews <n> · <k> asked for changes`, `arbiter kept <k>`; a clean round
    stays green. A patch round's row draws build with its report, gate with a vouched record,
    `reviews <n>` with a reply, else `no review`, muted, on a done round with none, and its end always,
    `✓ done`, `stopped` or `set aside`, its why on hover; a running one keeps its steps still to
    come. A stopped round is red only while it is the newest and the card needs the person, and
    orange, still `stopped`, otherwise. While the newest one runs, at `test` or on a change a train
    put back, its step under way is read from its own records alone (no report: build; no gate yet:
    gate; a red gate: `fixing`; a green one: `reviews <n>`), the line reads `→ now: patching ·
    <step>`, and one more line names what it builds, by id alone (`P1 builds: D6, R1, land-1 code`);
    its drawer adds a table of the rounds against the gate (a `FAIL` in orange), each reviewer and the
    arbiter, a `P<k>` row for each patch round between the `B<n>` and `L<n>` rows and, with any patch
    round, an `end` column (`done`, `stopped: <why>`, `set aside: <why>` or `running`). The round'''),
    ('''`runs/land-step.md` each landing command writes as it starts its step: the landing round, how
    often the base branch has moved out of `[land] moves`, register-only moves aside, a change's
    place in a train (`2 of 3`) and
    what it waits on there (`waiting to stack on 140`), the current step timed against closed
    changes' landings (each step's time is kept in `runs/land-times.jsonl` as the next replaces it),
    or, for a step with no history or one that is open-ended (a conflict, a mend, a paid case
    run, a turn in a train), its elapsed time and `running`, never a made-up bar; and a stopped
    landing marked at its step with why, in Landing before its commit and after.''',
    '''`runs/land-step.md` each landing command writes as it starts its step: the landing round, how
    often the base branch has moved out of `[land] moves`, register-only moves aside, a change's
    place in a train (`2 of 3`) and
    what it waits on there, said once, on the `→ now:` line (`→ now: landing L1 · waiting to stack on
    140`, or after its step, `· waiting on #12`, but for a pull request the card's proposal line
    already names), the current step timed against closed
    changes' landings (each step's time is kept in `runs/land-times.jsonl` as the next replaces it),
    or, for a step with no history or one that is open-ended (a conflict, a mend, a paid case
    run, a turn in a train), its elapsed time, and `running` unless the card waits, on its track or
    for the machine, never a made-up bar; and a stopped
    landing marked at its step with why, in Landing before its commit and after. Its current row, the
    landing round its track names, else its newest, else a row of its own, marks the step under way,
    whichever it is, in its place on the track (`now: ship` before the gate, `now: acceptance`
    between the gate and the reviews, `now: close` after the arbiter, in the gate's, reviews' or
    arbiter's place for those steps, beside the gate as recorded for `patching`), and a stop there
    as `stopped: <step>`, red only while the card needs the person.'''),
    ('''a loop holds that lock, each train card not stopped says `running unattended: train --run takes
    each step`; the board reads the lock''',
    '''a loop holds that lock, each train card not stopped ends its `→ now:` line `· unattended`; the
    board reads the lock'''),
    ]
    for a, b in reps:
        assert a in s, a[:80]
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    git diff --stat docs/REFERENCE.md
Exit: 0
Output:
     docs/REFERENCE.md | 69 ++++++++++++++++++++++++++++++++++++-------------------
     1 file changed, 46 insertions(+), 23 deletions(-)

### Call 115

Command:
    grep -n "✗$\|^gate\` on\|✗ gate\|then P<k>\|landing <dur>\|train --run takes" docs/REFERENCE.md
Exit: 0
Output:
    2150:or to now while it runs), while it lands how long its landing has taken (`landing <dur>`, such
    2159:ran: a build round's build (with its report), its gate always (`✓ gate` on a vouched pass, `✗
    2160:gate` on a vouched fail, `gate –` with no vouched record), `reviews <n>` with a reply (each
    2167:draws neither without it. A failed gate reads `✗ gate` in orange with no tick, on build, patch
    2169:stack, never which change caused it), and `✗ gate, then P<k>` once a done patch round opened for

### Call 116

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    old = '''ran: a build round's build (with its report), its gate always (`✓ gate` on a vouched pass, `✗
    gate` on a vouched fail, `gate –` with no vouched record), `reviews <n>` with a reply (each'''
    new = '''ran: a build round's build (with its report), its gate always (`✓ gate` on a vouched pass,
    `✗ gate` on a vouched fail, `gate –` with no vouched record), `reviews <n>` with a reply (each'''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    sed -n 2145,2200p docs/REFERENCE.md | awk 'length > 100 {print NR": "length}'
Exit: 0
Stages: 0 0
Output:
    (Bash completed with no output)

### Call 117

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.py")
    s = p.read_text()
    old = '''`test` or `shipped` with a `runs/land-step.md`) shows the landing's track instead, from the step
    its last landing command recorded, a stop with its problems; a train card that isn't stopped says'''
    new = '''`test` or `shipped` with a `runs/land-step.md`) shows the landing's track instead, from the step
    its last landing command recorded, a stop with its problems, and its `land_clock`, how long the
    landing has taken (`_land_clock()`, 849); a train card that isn't stopped says'''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev ruff check scripts/board.py --output-format concise | tail -2
Exit: 0
Stages: 0 0
Output:
    All checks passed!

### Call 118

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.html")
    s = p.read_text()
    old = '''// How far a factory run has got (455 R19): one row a round, `B<n>` then a landing's `L<n>`, each
    // step's state said in its text, never by colour alone, the current round's live step marked;
    // then `→ now:` and the step under way, its time against what it typically takes (never drawn
    // past the server's cap), the plan's files touched, and a landing's place, wait and moves; on a
    // stop its problems are the card's fold (`fold()`).'''
    new = '''// How far a factory run has got (455 R19): one row a round, `B<n>`, a patch round's `P<k>`, then a
    // landing's `L<n>`, each step's state said in its text, never by colour alone, the current round's
    // live step marked; then `→ now:` and the step under way with what it waits on, its time against
    // what it typically takes (never drawn past the server's cap), the plan's files touched, and a
    // landing's place and moves; on a stop its problems are the card's fold (`fold()`).'''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 119

Command:
    uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -15
Exit: 0
Stages: 0 0
Output:
    usage: sdlc.py accept [-h] [--shipping] [--base BASE] id

    positional arguments:
      id           the 3-digit id, e.g. 025

    options:
      -h, --help   show this help message and exit
      --shipping   a step of /sdlc:ship: mark the change as being shipped, for the
                   board
      --base BASE  the commit the change's own work sits on, given to the checks
                   as SDLC_BASE; an ancestor of HEAD, else refused (default: the
                   merge base)

### Call 120

Command:
    F=.sdlc/work/849-card-shows-what-ran/checks.md && awk '/^```sh$/{on=1; n++; next} /^```$/{on=0; next} on{print > ("/tmp/849check-" n ".sh")}' $F && for n in 1 2; do sh -e /tmp/849check-$n.sh; echo "check $n exit=$?"; done; git status --short
Exit: 0
Output:
    check 1 exit=0
    check 2 exit=0
     M docs/REFERENCE.md
     M scripts/board.html
     M scripts/board.py
     M scripts/run_records.py
     M tests/fixtures/board/build.sh
     M tests/test_board.py
     M tests/test_board_browser.py
     M tests/test_modules.py
    ?? .sdlc/work/
    ?? tests/fixtures/board/changes/019-draft-pins/

### Call 121

Command:
    git grep -n "running unattended\|train --run takes\|gate FAIL\|reviews <k>/<n>\|reviews 2/2\|no review\|rounds table\|patch round.*row\|\`run [0-9]\|land_rounds\|patch_rounds" -- README.md docs plugins/factory/README.md '*.md' ':!.sdlc/work' | grep -v "^docs/REFERENCE.md:21[4-9]\|^docs/REFERENCE.md:22[0-3]" | head -20
Exit: 0
Stages: 0 0 0
Output:
    .sdlc/retros/2026-11-20.md:78:- Evidence: process.underneath.changed.models is true. The window records claude-opus-5-5 and claude-sonnet-5-5 on 28 of 44 changes, and the previous window recorded none of its 86. The escape rate is 0.2 per c
    .sdlc/retros/2026-11-20.md:213:- Landings with paths no review read: 0 of 0 (0 paths); unknown 0, none 0.
    .sdlc/retros/2026-11-22.md:214:- Landings with paths no review read: 0 of 0 (0 paths); unknown 0, none 0.
    .sdlc/retros/2026-12-07.md:218:- Landings with paths no review read: 0 of 0 (0 paths); unknown 0, none 0.
    .sdlc/retros/2026-12-11.md:224:- Landings with paths no review read: 0 of 0 (0 paths); unknown 0, none 0.
    .sdlc/retros/2026-12-20.md:293:- Landings with paths no review read: 3 of 3 (7 paths); unknown 0, none 0.
    .sdlc/retros/2026-12-24.md:305:- Landings with paths no review read: 3 of 3 (6 paths); unknown 0, none 0.
    .sdlc/retros/2026-12-30.md:345:- Landings with paths no review read: 11 of 11 (83 paths); unknown 0, none 0.
    .sdlc/retros/2027-01-01.md:319:- Landings with paths no review read: 1 of 1 (2 paths); unknown 0, none 0.
    docs/REFERENCE.md:2298:a factory run's rounds table. Its files are grouped: Documents, Build,
    docs/REFERENCE.md:3856:was added, a change with no review recorded) is null, never 0.
    docs/REFERENCE.md:4086:  `- UNCHECKED: <what no reviewer checked> — <why>` line for what a reviewer didn't read, run or
    docs/RETRO-SCORECARD.md:202:  paths no review read (`Sdlc-Landed … unreviewed=n`), and changes to irreversible paths.
    docs/RETRO-SCORECARD.md:207:  (`pipeline.depth`, from each run's `DEPTH:` line), the landings with paths no review read
    plugins/factory/README.md:435:  decision, a finding no person has read, a default the approver settled, an issue someone filed, a resolved conflict no reviewer
    plugins/factory/README.md:436:  has seen, a path no review read, what the build doesn't follow yet (an answer, changes the last
    plugins/factory/README.md:617:  changes the tree, starts no reviewer: the builder fixes it, at most twice a round, and a third
    plugins/factory/README.md:970:  path, it changes more than `ANSWER_DELTA_PATHS` (5) paths, or no reviewer is left. A restart's
    plugins/factory/README.md:1206:it changed those files or not, so an amend cut short takes in the same edits when it runs again; they land with it, named as changed since its last review, since no review read
    plugins/factory/README.md:1288:  `decision.md` is in, so no build lands that no reviewer read.

### Call 122

Command:
    git grep -n "unattended" -- docs/FEATURES.md docs/PROCESS.md docs/CONTRIBUTING.md plugins/factory/README.md README.md | grep -i "board\|card" | head; git grep -n "✓\|step cell\|round row" -- docs/FEATURES.md docs/PROCESS.md docs/CONTRIBUTING.md plugins/factory/README.md README.md | head
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 123

Command:
    sed -n "$(grep -n '^def _open_ended' scripts/board.py | cut -d: -f1),+40p" scripts/board.py
Exit: 0
Output:
        started."""
        role = mend["role"] or "builder"
        name = _role_at(role, mend["round"])
        return _open_ended(name, f"mending {role}", "mend", mend["round"], mend["since"], now)


    def _answer_progress(answer: dict, now: float) -> dict:
        """A run's track while its builder acts on the person's answer (638, `sdlc.answer_running()`):
        the builder's step, labelled `decided D<n>` or `directed`, timed since its session started."""
        label = f"decided {answer['decided']}" if answer["task"] == "decided" else "directed"
        if answer["task"] == "decided" and not answer["decided"]:
            label = "decided"
        name = _role_at("builder", answer["round"])
        return _open_ended(name, label, answer["task"], answer["round"], answer["since"], now)


    def _land_progress(
        entry: dict, folder: Path, problems: list[str], history: dict | None, now: float
    ) -> dict | None:
        """A landing's track, from the step its last command recorded (`runs/land-step.md`): the

### Call 124

Command:
    uv run --group dev ruff check . --output-format concise | tail -2 && uv run --group dev ruff format --check . | tail -2; git diff --check | head
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    587 files already formatted

### Call 125

Command:
    timeout 890 uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 849 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 61.232 tests/test_pr_reading.py
    remote-gate-time 10.611 tests/test_prompt_paths.py
    remote-gate-time 2.559 tests/test_prompts.py
    remote-gate-time 78.446 tests/test_record_pull_request.py
    remote-gate-time 6.259 tests/test_register_lands.py
    remote-gate-time 13.629 tests/test_release.py
    remote-gate-time 10.186 tests/test_release_lifecycle.py
    remote-gate-time 89.407 tests/test_release_pull_request.py
    remote-gate-time 19.786 tests/test_retro_hosts.py
    remote-gate-time 0.388 tests/test_risk.py
    remote-gate-time 23.892 tests/test_round_gate.py
    remote-gate-time 0.296 tests/test_session_temp.py
    remote-gate-time 0.962 tests/test_ship_ledger.py
    remote-gate-time 2.978 tests/test_stalled.py
    remote-gate-time 6.817 tests/test_status.py
    remote-gate-time 3.098 tests/test_worktree_lock.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_prompt_paths.py::test_no_prompt_assertion_guards_a_word_a_slug_can_hold - assert ['test_board.... _text(told)'] == []
    Remote gate red (red at gate (1): pytest): run 53245495236

### Call 126

Command:
    timeout 300 uv run --group dev pytest -q -p no:xdist tests/test_prompt_paths.py -k no_prompt_assertion_guards_a_word 2>&1 | grep -E "^E |def test|\"\"\"" | head -20; grep -n "def test_no_prompt_assertion_guards_a_word_a_slug_can_hold" -A25 tests/test_prompt_paths.py | head -40
Exit: 0
Stages: 0 0
Output:
    137-        for path in sorted(TESTS.glob("test_*.py"))
    138-        for line, word, right in _guards(path)
    139-        if "unpathed(" not in right
    140-    ]
    141-    assert exposed == []
    142-
    143-
    144-def test_the_guard_finds_an_exposed_assertion(tmp_path) -> None:
    145-    """The scan above can fail: it finds a bare word, and a module constant, guarded on a prompt
    146-    read whole, and passes one read through `unpathed()` or holding a space. Nit 2026-12-18-13:
    147-    it reads `seen` and `sent` as prompts in a function that fills them with the prompt after
    148-    `-p`, or takes them from a helper that does, and never where they hold anything else."""
    149-    sample = tmp_path / "test_sample.py"
    150-    sample.write_text(
    151-        'NIT = "2026-12-10-1"\n'
    152-        "def test_x(prompt):\n"
    153-        '    assert "later" not in prompt and NIT not in prompt.split("x", 1)[1]\n'
    154-        '    assert "later" not in unpathed(prompt) and "two things" not in prompt\n'
    155-        "def _prompts(monkeypatch):\n"
    156-        "    seen = []\n"

### Call 127

Command:
    grep -n "\btold\b" tests/test_board.py | sed -n 1,10p
Exit: 0
Stages: 0 0
Output:
    3582:    notes, built, rows, gating, told, held = _run_cards(
    3601:    assert "running" not in _text(gating) and "running" not in _text(told), _text(told)
    3602:    assert _text(told).count("#12") == 1, _text(told)
    9486:    stopped one names the round, and a stop it can't be told came before, a round set aside or

### Call 128

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    for a, b in [("    notes, built, rows, gating, told, held = _run_cards(", "    notes, built, rows, gating, pulled, held = _run_cards("),
                 ('''    assert "running" not in _text(gating) and "running" not in _text(told), _text(told)
        assert _text(told).count("#12") == 1, _text(told)''', '''    assert "running" not in _text(gating) and "running" not in _text(pulled), _text(pulled)
        assert _text(pulled).count("#12") == 1, _text(pulled)''')]:
        assert a in s
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    timeout 600 uv run --group dev pytest -q -n 1 tests/test_prompt_paths.py tests/test_board.py -k "no_prompt_assertion_guards or landings_notes_say" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    2 passed in 2.97s

### Call 129

Command:
    timeout 890 uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 849 2>&1 | tail -6
Exit: 0
Stages: 0 0
Output:
    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 130

Command:
    ls .sdlc/work/849-card-shows-what-ran/build/; git status --short
Exit: 0
Output:
    base-shots.md
     M docs/REFERENCE.md
     M scripts/board.html
     M scripts/board.py
     M scripts/run_records.py
     M tests/fixtures/board/build.sh
     M tests/test_board.py
     M tests/test_board_browser.py
     M tests/test_modules.py
    ?? .sdlc/work/
    ?? tests/fixtures/board/changes/019-draft-pins/

### Call 131

Command:
    grep -n 'slice(0, 0)\|? "" : ""\|(m.group(2)) + 1\|in ("done", "stopped")\|max(sinces)\|red ? null : null\|nowrap; white-space\|\[^/\]+/build/land' scripts/board.html scripts/board.py scripts/run_records.py; echo "leftovers: $?"; git diff --stat | tail -1
Exit: 0
Stages: 0 0
Output:
    leftovers: 1
     8 files changed, 763 insertions(+), 248 deletions(-)

