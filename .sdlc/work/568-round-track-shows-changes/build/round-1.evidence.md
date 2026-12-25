# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: fb381387-d0c8-4ef5-9251-5fc6bca82317
Task: build

### Call 1

Command:
    ls .sdlc/work/568-round-track-shows-changes && cat .sdlc/work/568-round-track-shows-changes/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      green would bring the bug back one row down.

    ## Approach

    In `scripts/board.html`, a helper reads a round's reviews and returns whether any reviewer said
    CHANGES. `stepCell()` takes an optional extra class. `pastRow()` passes `changes` to the reviews cell
    when the helper says so, and to the arbitrate cell when `r.verified.kept > 0`. `patchRow()`'s reviews
    cell and the current round's done reviews cell in `roundRows()` use the same helper. A CSS rule,
    `.step.done.changes`, gives the cell the changes background and colour. In `roundsTable()`, a
    `CHANGES` cell and an arbiter cell that kept anything get `class: "changes"`, and a
    `.rounds-table td.changes` rule colours them.

    Tests: in `tests/test_board.py`, a fixture round with one reviewer at CHANGES and the arbiter keeping
    1, next to a clean round, checking each cell's classes in the rendered track and the table. In
    `tests/test_board_browser.py`, the computed background of the reviews cell differs between the two
    rounds.
    ?? .sdlc/work/568-round-track-shows-changes/
    2dfe62a8 Close 567-remote-gate-holds-one-core
    50692b26 A round gate that runs on GitHub holds one core, not a gate's share
    9981ac1f Close 559-builder-check-counts-as-round-gate

### Call 2

Command:
    wc -l scripts/board.html && grep -n "function pastRow\|function patchRow\|function roundRows\|function roundsTable\|function stepCell\|function reviewsSaid\|--changes\|STEP_WORDS\|\.step\b\|\.step\.\|rounds-table\|function done\|const done" scripts/board.html | head -80
Exit: 0
Output:
    379:.rounds-table { border-collapse: collapse; font-size: 12px; margin-top: 6px; }
    380:.rounds-table th, .rounds-table td { border: 1px solid var(--line); padding: 2px 8px; text-align: left; font-variant-numeric: tabular-nums; }
    381:.rounds-table thead th { background: var(--chip); font-weight: 600; }
    403:.files .fnote.changes { color: var(--changes); }
    407:.files .tone.changes { background: var(--changes); }
    830:const STEP_WORDS = { done: "✓ ", current: "now: ", paused: "waiting on you: ", parked: "⏸ ", stopped: "stopped: ", todo: "" };
    848:function stepCell(state, label, title) {
    849:  return h("span", { class: `step ${state}`, title: title || null }, `${STEP_WORDS[state] || ""}${label}`);
    853:function reviewsSaid(r) {
    862:function pastRow(r, label, reworked, live) {
    864:  const done = (yes) => (yes ? "done" : "todo");
    882:function patchRow(r, label, live) {
    884:  const done = (yes) => (yes ? "done" : "todo");
    911:function roundRows(c) {
    940:    const said = live ? `${live.state === "current" ? "" : STEP_WORDS[live.state] || ""}${live.label}` : p.step;
    977:function roundsTable(c) {
    982:  return h("table", { class: "rounds-table" },
    1126:  const mending = c.progress && c.progress.step === "mend";
    1141:    : live ? h("span", { class: "pill" }, `${STEP_WORDS[live.state] || ""}${live.label}`)
    1146:    c.shipping ? h("div", { class: "meta" }, `shipping: ${c.shipping.step}`) : null,

### Call 3

Command:
    sed -n 320,336p scripts/board.html && sed -n 825,1000p scripts/board.html
Exit: 0
Output:
      const said = (v) => !v ? "–" : v.verdict === "CHANGES" ? `CHANGES ${v.changes}` : v.verdict;
      return h("table", { class: "rounds-table" },
        h("thead", {}, h("tr", {}, h("th", { scope: "col" }, "round"), h("th", { scope: "col" }, "gate"),
          roles.map((role) => h("th", { scope: "col" }, role)), h("th", { scope: "col" }, "arbiter"))),
        h("tbody", {}, rows.map(([label, r]) => h("tr", {}, h("th", { scope: "row" }, label),
          h("td", {}, r.gate || "–"), roles.map((role) => h("td", {}, said(r.reviews[role]))),
          h("td", {}, r.verified ? `kept ${r.verified.kept} · dropped ${r.verified.dropped}` : "–")))));
    }

    // A problem as its record words it, each long code span in it (a chained command, most often) cut
    // to its first words, its whole text the span's title: nothing of it is lost, only folded away.
    const CODE_SHOWN = 32;
    function problemLine(text) {
      const parts = text.split("`");
      // An odd backtick closes nothing: the text after it stays text.
      if (parts.length % 2 === 0) {
        const tail = parts.pop();
        parts[parts.length - 1] += "`" + tail;
      }
      return h("li", {}, parts.map((part, i) => {

### Call 4

Command:
    grep -n "rounds-table\|round-row\|pastRow\|roundsTable\|step done\|reviewsSaid\|def _render\|node\b\|def test_.*round" tests/test_board.py | head -60; grep -n "rounds-table\|round-row\|def test_\|computed\|getComputedStyle" tests/test_board_browser.py | head -60
Exit: 0
Output:
    211:def test_a_stop_early_is_a_state_line_and_folds(board_url, chromium) -> None:
    244:def test_a_cards_problems_fold_under_it(board_url, chromium) -> None:
    270:def test_the_register_count_opens_the_seeds_view(board_url, chromium) -> None:
    309:def test_a_machine_wait_shows_on_its_card(board_url, chromium) -> None:
    383:def test_the_header_reads_in_order(board_url, chromium) -> None:
    409:def test_the_attention_band_leads_the_flow(board_url, chromium) -> None:
    435:            "(ns) => ns.map((n) => [getComputedStyle(n).borderLeftWidth, "
    436:            "getComputedStyle(n).backgroundColor === getComputedStyle(document.body.querySelector("
    451:def test_an_empty_attention_band_is_one_quiet_line(board_url, chromium) -> None:
    473:def test_the_strip_names_what_waits_on_others(board_url, chromium) -> None:
    496:def test_cards_collapse_and_expand(board_url, chromium) -> None:
    541:  getComputedStyle(document.documentElement).getPropertyValue('--bg').trim()]"""
    545:def test_the_theme_switch_is_remembered(board_url, chromium) -> None:
    575:def test_the_seeds_drawer_filters_from_the_left(board_url, chromium) -> None:
    646:def test_the_next_seeds_copy_says_copied(board_url, chromium) -> None:
    656:def test_the_next_seeds_copy_says_when_it_failed(board_url, chromium) -> None:
    665:def test_the_row_opens_the_drawer_at_yours(board_url, chromium) -> None:
    696:def test_the_yours_command_copies(board_url, chromium) -> None:
    721:def test_the_change_drawer_groups_its_files(board_url, chromium) -> None:
    760:def test_a_cards_size_line_names_its_builder(board_url, chromium) -> None:

### Call 5

Command:
    sed -n 1405,1460p tests/test_board.py; sed -n 2860,2900p tests/test_board.py; grep -n "roundsTable\|pastRow\|patchRow\|roundRows" tests/test_board.py
Exit: 0
Output:
            f"(async () => {{\n{drive}\n}})().then((out) => "
            "process.stdout.write(JSON.stringify(out ?? null)));",
        ])  # fmt: skip
        # On stdin: the page is near the longest argument Linux takes.
        out = subprocess.run(["node", "-"], input=program, capture_output=True, encoding="utf-8")
        if out.returncode:
            raise RuntimeError(out.stderr)
        return json.loads(out.stdout)


    def _render_markdown(text: str, base: str, files: list[str]) -> list:
    3322:        "[progressNotes(input[0]), progressNotes(input[1]), roundRows(input[2])]",
    4390:    got = _run_cards("roundRows(input)", {**CARD, "mode": "factory", "progress": None,
    7120:    got = _run_cards("[roundRows(input[0]), roundRows(input[1])]", [card_two, landing])
    7141:        "roundRows(input)",
    7158:    got = _run_cards("[roundsTable(input[0]), roundsTable(input[1])]", [
    8017:        "input.rows.map((r) => patchRow(r, `P${r.round}`, input.live))",
    8028:    unmarked = _run_cards("patchRow(input, 'P4', null)", running)
    8050:    got = _run_cards("roundRows(input)", c)
    8059:    plain = _run_cards("roundRows(input)", {**c, "patching": None})

### Call 6

Command:
    sed -n 7080,7185p tests/test_board.py; grep -n "def _run_cards\|def _text\|def _classes" tests/test_board.py
Exit: 0
Output:
    @needs_node
    def test_a_machine_wait_is_one_line() -> None:
        """455 R21: a card's machine wait is one line, no box: an hourglass, `#<place> · <weight>
        slots ·`, the cause's icon and the wait, the whole wait in words its title."""
        got = _run_cards("[machineWait(input[0]), machineWait(input[1])]", [
            {"place": 1, "kind": "gate", "weight": 3, "waited": 125, "cause": "memory"},
            {"place": 2, "kind": "agent", "weight": 1, "waited": 30, "cause": "odd"},
        ])  # fmt: skip
        assert got[0]["attrs"] == {
            "class": "machine-wait",
            "title": "waiting for the machine: place 1 · gate · 2m · memory pressure",
        }
        assert _text(got[0]) == "#1 · 3 slots ·2m"
        assert _labels(got[0]) == ["waiting for the machine", "memory pressure"]
        assert _labels(got[1]) == ["waiting for the machine", "cause unknown"]
        assert _text(got[1]) == "#2 · 1 slot ·30s"

    2916:def _text(tree) -> str:
    5964:def _run_cards(call: str, given: object) -> object:

### Call 7

Command:
    grep -n "^ROUND_ONE" -A12 tests/test_board.py; grep -n '"step done"\|step done' tests/test_board.py tests/test_board_browser.py | head; sed -n 8000,8070p tests/test_board.py
Exit: 0
Output:
        labels = [_text(n) for n in _nodes(got, "span") if n["attrs"].get("class") == "r"]
        assert labels == ["B1", "P1", "P2", "L1"], labels
        [now] = [n for n in _nodes(got, "div") if n["attrs"].get("class") == "now-line"]
        assert _text(now) == "→ now: patching · fixing", _text(now)
        said = _text(got)
        assert "P2 builds: D6, R1, land-1 code" in said, said
        assert "30s so far" not in said, "the landing's notes stay out"
        # With no patch round under way, the landing's line is as it was.
        plain = _run_cards("roundRows(input)", {**c, "patching": None})
        [now] = [n for n in _nodes(plain, "div") if n["attrs"].get("class") == "now-line"]
        assert _text(now).startswith("→ now: landing L1 · "), _text(now)
        assert "builds:" not in _text(plain)


    @needs_node
    def test_the_builds_line_names_ids_alone(repo) -> None:
        """516 R15: the card names what its patch round builds by id alone: none of the words the
        ledger gives D6 or the kept change appears on the card."""
        folder = _worktree(repo, "061-patch-ids", 2, "test", factory=True)
        _write(folder / "decisions.md", "# Decisions\n\n- [x] D6 (code round 1, default): Page the "

### Call 8

Command:
    sed -n 1,160p tests/test_board_browser.py; sed -n 721,800p tests/test_board_browser.py
Exit: 0
Output:
            page.locator("#d-files .tone[aria-hidden='true']").count()
            == page.locator("#d-files button[data-path]").count()
        )
        gate.click()
        assert gate.get_attribute("aria-current") == "true"
        assert early.get_attribute("aria-current") == "false"


    @pytest.mark.browser
    def test_a_cards_size_line_names_its_builder(board_url, chromium) -> None:
        """455 R15, R16: the fixture's building run shows its tier, review depth and the builder's
        model from its session's start row, each icon labelled in words."""
        _, url = board_url
        page = chromium.new_page(viewport={"width": 1280, "height": 900})
        _loaded(page, url)
        size = page.locator('.card[data-change="005-draft-sharing"] .size')
        labels = size.locator("svg").evaluate_all("(ns) => ns.map((n) => n.getAttribute('aria-label'))")
        assert labels[0].startswith("Tier "), labels
        assert labels[2:] == ["light review", "builder model opus, high effort"], labels
        assert "opus" in size.inner_text() and "light" in size.inner_text()

### Call 9

Command:
    ls tests/fixtures/board/ tests/fixtures/board/changes; find tests/fixtures/board/changes -path "*014*" | head -40; grep -n "def _loaded" -A15 tests/test_board_browser.py
Exit: 0
Output:
    tests/fixtures/board/changes/014-draft-notify/reviews/round-1/verified.md
    tests/fixtures/board/changes/014-draft-notify/reviews/round-1/code.md
    tests/fixtures/board/changes/014-draft-notify/reviews/round-2/verified.md
    tests/fixtures/board/changes/014-draft-notify/reviews/round-2/code.md
    365:def _loaded(page, url: str) -> dict:
    366-    """`url` opened in `page` once its first poll has drawn the board and the register's count;
    367-    the state it drew from."""
    368-    page.set_default_timeout(PATIENT)
    369-    page.goto(url)
    370-    page.locator("#col-needs-you").wait_for()
    371-    page.wait_for_function("() => document.getElementById('seeds').getAttribute('aria-label')")
    372-    return page.evaluate(STATE)
    373-
    374-
    375-def _counts(st: dict) -> dict[str, int]:
    376-    """Each column's cards in `st`, seed drafts counted under Designing as the column shows them."""
    377-    counts = {key: sum(c["column"] == key for c in st["changes"]) for key in KEYS}
    378-    counts["designing"] += len(st["seed_drafts"])
    379-    return counts
    380-

### Call 10

Command:
    cd <path-to-clone>/.claude/worktrees/568-round-track-shows-changes/tests/fixtures/board/changes/014-draft-notify && head -50 reviews/round-*/*.md runs/step.md; grep -n "roundRows\|function card(" ../../../../../scripts/board.html | head
Exit: 0
Output:
    - CHANGE: src/notify.py:8: send once per reader

    ## Notes

    Read.

    ==> reviews/round-2/verified.md <==
    - KEPT: code: src/notify.py:8: send once per reader

    ==> runs/step.md <==
    STEP: approve
    ROUND: 2
    LIMIT: 3
    REVIEWERS: code
    SINCE: @NOW@
    - STUCK: code: src/notify.py:8: send once per reader
    - UNTESTABLE: R1: the notification reads well in a mail client, judged by eye
    911:function roundRows(c) {
    1110:function card(c) {
    1149:    factory ? roundRows(c) : null,

### Call 11

Command:
    cd <path-to-clone>/.claude/worktrees/568-round-track-shows-changes && grep -rl "VERDICT: PASS" tests/fixtures/board/changes | head; grep -rl "VERDICT: CHANGES" tests/fixtures/board/changes | head; grep -rn "0\.0\|KEPT" tests/fixtures/board/changes/*/reviews/*/verified.md | head
Exit: 0
Output:
    tests/fixtures/board/changes/012-draft-publish/reviews/land-1/behaviour.md
    tests/fixtures/board/changes/012-draft-publish/reviews/round-1/code.md
    tests/fixtures/board/changes/009-draft-merge/reviews/round-1/code.md
    tests/fixtures/board/changes/009-draft-merge/reviews/round-1/test.md
    tests/fixtures/board/changes/005-draft-sharing/reviews/round-1/code.md
    tests/fixtures/board/changes/008-draft-import/reviews/round-2/code.md
    tests/fixtures/board/changes/014-draft-notify/reviews/round-1/code.md
    tests/fixtures/board/changes/014-draft-notify/reviews/round-2/code.md
    tests/fixtures/board/changes/008-draft-import/reviews/round-1/code.md
    tests/fixtures/board/changes/014-draft-notify/reviews/round-2/verified.md:1:- KEPT: code: src/notify.py:8: send once per reader
    tests/fixtures/board/changes/008-draft-import/reviews/round-1/verified.md:1:- KEPT: code: src/import.py:12: read the front matter
    tests/fixtures/board/changes/014-draft-notify/reviews/round-1/verified.md:1:- KEPT: code: src/notify.py:8: send once per reader

### Call 12

Command:
    cd <path-to-clone>/.claude/worktrees/568-round-track-shows-changes/tests/fixtures/board/changes && ls -R 008-draft-import 012-draft-publish | head -40; cat 008-draft-import/reviews/*/* 008-draft-import/runs/step.md 2>/dev/null | head -40; grep -n "008\|012" ../../../test_board_browser.py | head
Exit: 0
Output:
    012-draft-publish/build:
    round-1.md

    012-draft-publish/reviews:
    land-1
    round-1

    VERDICT: CHANGES
    - CHANGE: src/import.py:12: read the front matter

    ## Notes

    Read.
    - KEPT: code: src/import.py:12: read the front matter
    VERDICT: PASS

    ## Notes

    Read.

### Call 13

Command:
    cd <path-to-clone>/.claude/worktrees/568-round-track-shows-changes && sed -n 7990,8000p tests/test_board.py; grep -n "def _patch_row" -A14 tests/test_board.py; grep -n "def _nodes" -A10 tests/test_board.py
Exit: 0
Output:
    7847-@pytest.mark.portable
    7848-def test_patch_round_rows_read_each_state(repo) -> None:
    7849-    """516 R11: a card's `patch_rounds` is one row per patch round whose ask record the ledger
    7850-    vouches for, in round order, each its build report, vouched gate and replies read as a build
    7851-    round's, its state and why by `patch_reading()`'s rule, and the ids its ask record builds: done
    7852-    (reviewed and not), stopped, running at each step (a gate the ledger doesn't vouch for is no
    7853-    gate); an unvouched ask record gives no row. The newest running round is the card's
    7854-    `patching`."""
    7855-    folder = _worktree(repo, "060-patch-rows", 2, "test", factory=True)
    2906:def _nodes(tree, tag: str | None = None) -> list[dict]:
    2907-    found = []
    2908-    for n in tree if isinstance(tree, list) else [tree]:
    2909-        if isinstance(n, dict):
    2910-            if tag is None or n["tag"] == tag:
    2911-                found.append(n)
    2912-            found += _nodes(n["kids"], tag)
    2913-    return found
    2914-
    2915-
    2916-def _text(tree) -> str:

### Call 14

Command:
    cd <path-to-clone>/.claude/worktrees/568-round-track-shows-changes && grep -n "^TRACK\|^LAND_TRACK" scripts/board.py
Exit: 0
Output:
    103:TRACK = ("build", "gate", "review", "arbitrate", "rework", "approve")
    122:LAND_TRACK = ("ship", "rebase", "gate", "acceptance", "review", "arbitrate", "close")

### Call 15

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_round_that_sent_work_back_takes_the_changes_tone 2>&1 | tail -15
Exit: 0
Output:
                " pastRow(input[0], 'L1', false)]",
                [ROUND_ONE, CLEAN_ROUND],
            )
            sent, clean, land = (_tones(r) for r in rows)
    >       assert sent["✓ reviews 2/2"] == "step done changes", sent
    E       AssertionError: {'✓ build': 'step done', '✓ gate': 'step done', '✓ reviews 2/2': 'step done', '✓ arbitrate': 'step done', ...}
    E       assert 'step done' == 'step done changes'
    E
    E         - step done changes
    E         + step done

    tests/test_board.py:7193: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_a_round_that_sent_work_back_takes_the_changes_tone
    1 failed in 1.33s

### Call 16

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.html")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep(""".step.todo { background: var(--chip); color: var(--muted); }
    """, """.step.todo { background: var(--chip); color: var(--muted); }
    /* 568: a step that ran and sent work back: a reviewer said CHANGES, or the arbiter kept one. */
    .step.done.changes { background: var(--changes-bg); color: var(--changes); }
    """)
    rep(""".rounds-table thead th { background: var(--chip); font-weight: 600; }
    """, """.rounds-table thead th { background: var(--chip); font-weight: 600; }
    .rounds-table td.changes { background: var(--changes-bg); color: var(--changes); }
    """)
    rep("""// One step's cell in a round's row: its state in words, then its label.
    function stepCell(state, label, title) {
      return h("span", { class: `step ${state}`, title: title || null }, `${STEP_WORDS[state] || ""}${label}`);
    }
    """, """// One step's cell in a round's row: its state in words, then its label; `tone`, a class beside
    // the state, never in its place (568: `changes`, a step that ran and sent work back).
    function stepCell(state, label, title, tone) {
      return h("span", { class: `step ${state}${tone ? ` ${tone}` : ""}`, title: title || null },
        `${STEP_WORDS[state] || ""}${label}`);
    }

    // Whether any of a round's reviewers said CHANGES (568), as the tone of its reviews cell.
    function saidChanges(r) {
      return Object.values(r ? r.reviews : {}).some((v) => v.verdict === "CHANGES") ? "changes" : null;
    }
    """)
    rep("""    ["review", stepCell(done(n > 0), `reviews ${n}/${n}`, reviewsSaid(r))],
        ["arbitrate", stepCell(done(Boolean(r.verified)), "arbitrate",
          r.verified ? `the arbiter kept ${r.verified.kept} · dropped ${r.verified.dropped}` : "no arbiter yet")],""",
    """    ["review", stepCell(done(n > 0), `reviews ${n}/${n}`, reviewsSaid(r), saidChanges(r))],
        ["arbitrate", stepCell(done(Boolean(r.verified)), "arbitrate",
          r.verified ? `the arbiter kept ${r.verified.kept} · dropped ${r.verified.dropped}` : "no arbiter yet",
          r.verified && r.verified.kept > 0 ? "changes" : null)],""")
    rep("""      reviewsSaid(r))],
        ["end", end],""", """      reviewsSaid(r), saidChanges(r))],
        ["end", end],""")
    rep("""        s.name === "review" ? reviewsSaid(r) : s.name === "gate" && r ? `gate: ${r.gate || "no vouched record"}` : null))));""",
    """        s.name === "review" ? reviewsSaid(r) : s.name === "gate" && r ? `gate: ${r.gate || "no vouched record"}` : null,
            s.name === "review" && s.state === "done" ? saidChanges(r) : null))));""")
    rep("""      h("td", {}, r.gate || "–"), roles.map((role) => h("td", {}, said(r.reviews[role]))),
          h("td", {}, r.verified ? `kept ${r.verified.kept} · dropped ${r.verified.dropped}` : "–")))));""",
    """      h("td", {}, r.gate || "–"),
          roles.map((role) => h("td", { class: saidChanges({ reviews: { role: r.reviews[role] || {} } }) }, said(r.reviews[role]))),
          h("td", { class: r.verified && r.verified.kept > 0 ? "changes" : null },
            r.verified ? `kept ${r.verified.kept} · dropped ${r.verified.dropped}` : "–")))));""")
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py::test_a_round_that_sent_work_back_takes_the_changes_tone 2>&1 | tail -8
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 51.30s

### Call 17

Command:
    grep -n "function h(" -A20 scripts/board.html | head -25; grep -n "The drawer's rounds table" -B2 -A3 scripts/board.html
Exit: 0
Output:
    567-  for (const c of children.flat()) {
    568-    if (c === null || c === undefined || c === false) continue;
    569-    el.append(c instanceof Node ? c : document.createTextNode(String(c)));
    570-  }
    571-  return el;
    572-}
    573-
    574-// The one maker of SVG nodes (455 R14): each by name in the SVG namespace, each attribute set
    575-// alone. It parses no markup; its children are nodes it made.
    576-const SVG_NS = "http://www.w3.org/2000/svg";
    577-function svgEl(tag, attrs, ...children) {
    578-  const el = document.createElementNS(SVG_NS, tag);
    579-  for (const [k, v] of Object.entries(attrs || {})) {
    580-    if (v === null || v === undefined || v === false) continue;
    985-}
    986-
    987:// The drawer's rounds table (455 R20): rounds down, `B<n>` then `L<n>`, and across the gate,
    988-// each reviewer seen and the arbiter, each cell its verdict in words.
    989-function roundsTable(c) {
    990-  const rows = [...(c.rounds || []).map((r) => [`B${r.round}`, r]), ...(c.land_rounds || []).map((r) => [`L${r.round}`, r])];

### Call 18

Command:
    head -20 tests/fixtures/board/changes/008-draft-import/intent.md; cat tests/fixtures/board/changes/008-draft-import/decision.md | head; grep -n "008" tests/fixtures/board/build.sh tests/test_board_browser.py | head; sed -n 1,60p tests/fixtures/board/build.sh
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

### Call 19

Command:
    sed -n 496,545p tests/test_board_browser.py
Exit: 0
Output:
        assert chevron.get_attribute("aria-expanded") == "false"
        assert chevron.get_attribute("aria-label") == f"Details of {name}"
        chevron.click()
        assert page.evaluate("() => document.getElementById('drawer').hidden"), "no drawer"
        assert chevron.get_attribute("aria-expanded") == "true"
        assert page.locator(f'.card[data-change="{name}"] .card-body').is_visible()
        assert page.locator(".card-body[hidden]").count() == n - 1, "that card alone"

        page.locator("#collapse-all").click()
        assert page.locator(".card-body[hidden]").count() == 0, "expand all"
        page.locator("#collapse-all").click()
        assert page.locator(".card-body[hidden]").count() == n, "the override was cleared"


    THEME = """() => [document.documentElement.getAttribute('data-theme'),
      getComputedStyle(document.documentElement).getPropertyValue('--bg').trim()]"""


    @pytest.mark.browser
    def test_the_theme_switch_is_remembered(board_url, chromium) -> None:

### Call 20

Command:
    uv run --group dev pytest -q tests/test_board_browser.py::test_a_round_that_sent_work_back_reads_amber 2>&1 | tail -15
Exit: 0
Output:
            page = chromium.new_page(viewport={"width": 1280, "height": 900})
            _loaded(page, url)
            got = page.evaluate(TONES, "008-draft-import")
            tone = {(row, text): bg for row, text, bg in got["cells"]}
            assert got["changes"] != got["pass"], got
            assert tone[("B1", "✓ reviews 1/1")] == got["changes"], got
            assert tone[("B1", "✓ arbitrate")] == got["changes"], got
    >       assert tone[("B2", "✓ reviews 1/1")] == got["pass"], got
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       KeyError: ('B2', '✓ reviews 1/1')

    tests/test_board_browser.py:791: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_board_browser.py::test_a_round_that_sent_work_back_reads_amber
    1 failed in 5.71s

### Call 21

Command:
    uv run --group dev pytest -q tests/test_board_browser.py::test_a_round_that_sent_work_back_reads_amber 2>&1 | grep -m1 "^E  .*cells" | cut -c1-1200
Exit: 0
Output:
    (Bash completed with no output)

### Call 22

Command:
    uv run --group dev pytest -q tests/test_board_browser.py::test_a_round_that_sent_work_back_reads_amber -l 2>&1 | grep "^got \|^tone " | cut -c1-1500
Exit: 0
Output:
    got        = {'cells': [['B1', '✓ build', 'rgb(227, 244, 234)'], ['B1', 'gate –', 'rgb(238, 240, 243)'], ['B1', '✓ reviews 1/1', 'r..., 234)'], ['B2', '✓ build', 'rgb(227, 244, 234)'], ...], 'changes': 'rgb(252, 239, 223)', 'pass': 'rgb(227
    tone       = {('B1', '✓ build'): 'rgb(227, 244, 234)', ('B1', 'gate –'): 'rgb(238, 240, 243)', ('B1', '✓ reviews 1/1'): 'rgb(252, 239, 223)', ('B1', '✓ arbitrate'): 'rgb(252, 239, 223)', ...}

### Call 23

Command:
    uv run --group dev pytest -q tests/test_board_browser.py::test_a_round_that_sent_work_back_reads_amber --tb=line -o "python_files=x" 2>/dev/null | head -2; uv run --group dev python - <<'EOF'
    import re
    src=open("tests/test_board_browser.py").read()
    EOF
    uv run --group dev pytest -q tests/test_board_browser.py::test_a_round_that_sent_work_back_reads_amber -vv 2>&1 | grep -o "\['B2'[^]]*\]" | head
Exit: 0
Output:
    F                                                                        [100%]
    =================================== FAILURES ===================================

### Call 24

Command:
    uv run --group dev pytest -q tests/test_board_browser.py::test_a_round_that_sent_work_back_reads_amber 2>&1 | grep -E "^E|passed|failed" | cut -c1-900
Exit: 0
Output:
    1 passed in 3.91s

### Call 25

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_round_that_sent_work_back_takes_the_changes_tone 2>&1 | grep -E "^E|^>|passed|failed" | head -4
Exit: 0
Output:
    >       assert sent["✓ reviews 2/2"] == "step done changes", sent
    E       AssertionError: {'✓ build': 'step done', '✓ gate': 'step done', '✓ reviews 2/2': 'step done', '✓ arbitrate': 'step done changes', ...}
    E       assert 'step done' == 'step done changes'
    E

### Call 26

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_round_that_sent_work_back_takes_the_changes_tone 2>&1 | grep -E "^E|^>|passed|failed" | head -3
Exit: 0
Output:
    >       assert sent["✓ arbitrate"] == "step done changes", sent
    E       AssertionError: {'✓ build': 'step done', '✓ gate': 'step done', '✓ reviews 2/2': 'step done changes', '✓ arbitrate': 'step done', ...}
    E       assert 'step done' == 'step done changes'

### Call 27

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_round_that_sent_work_back_takes_the_changes_tone 2>&1 | grep -E "^E|^>|passed|failed" | head -3
Exit: 0
Output:
    >       assert _tones(patched[0])["✓ reviews 2"] == "step done changes"
    E       AssertionError: assert 'step done' == 'step done changes'
    E

### Call 28

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_round_that_sent_work_back_takes_the_changes_tone 2>&1 | grep -E "^E|^>|passed|failed" | head -3
Exit: 0
Output:
    >       assert _tones(now[0])["✓ review"] == "step done changes", _tones(now[0])
    E       AssertionError: {'✓ build': 'step done', '✓ gate': 'step done', '✓ review': 'step done', 'now: arbitrate': 'step current', ...}
    E       assert 'step done' == 'step done changes'

### Call 29

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_round_that_sent_work_back_takes_the_changes_tone 2>&1 | grep -E "^E|^>|passed|failed" | head -3
Exit: 0
Output:
    >       assert sent["✓ reviews 2/2"] == "step done changes", sent
    E       AssertionError: {'✓ build': 'step done', '✓ gate': 'step done', '✓ reviews 2/2': 'step changes', '✓ arbitrate': 'step changes', ...}
    E       assert 'step changes' == 'step done changes'

### Call 30

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_round_that_sent_work_back_takes_the_changes_tone 2>&1 | grep -E "^E|^>|passed|failed" | head -3
Exit: 0
Output:
    >       assert cells[1:] == [
    E       AssertionError: [[('round', None), ('gate', None), ('code', None), ('test', None), ('arbiter', None)], [('B1', None), ('PASS', None), ...t 1 · dropped 1', None)], [('B2', None), ('PASS', None), ('PASS', None), ('PASS', None), ('kept
    E       assert [[('B1', None...ed 0', None)]] == [[('B1', None...ed 0', None)]]

### Call 31

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_round_that_sent_work_back_takes_the_changes_tone 2>&1 | grep -E "^E|passed|failed" | head -2
Exit: 0
Output:
    E       AssertionError: [[('round', None), ('gate', None), ('code', None), ('test', None), ('arbiter', None)], [('B1', None), ('PASS', None), ... dropped 1', 'changes')], [('B2', None), ('PASS', None), ('PASS', None), ('PASS', None), ('kept
    E       assert [[('B1', None...ed 0', None)]] == [[('B1', None...ed 0', None)]]

### Call 32

Command:
    uv run --group dev pytest -q tests/test_board_browser.py::test_a_round_that_sent_work_back_reads_amber 2>&1 | grep -E "^>|passed|failed" | head -2
Exit: 0
Output:
            passed clean in B2: B1's reviews and arbitrate cells are drawn in the changes background, B2's
    >       assert tone[("B1", "✓ reviews 1/1")] == got["changes"], got

### Call 33

Command:
    uv run --group dev pytest -q tests/test_board_browser.py::test_a_round_that_sent_work_back_reads_amber 2>&1 | grep -E "^>|passed|failed" | head -2
Exit: 0
Output:
            passed clean in B2: B1's reviews and arbitrate cells are drawn in the changes background, B2's
    >       assert ["CHANGES 1", got["changes"]] in table, table

### Call 34

Command:
    git diff --stat && uv run --group dev pytest -q tests/test_board.py::test_a_round_that_sent_work_back_takes_the_changes_tone tests/test_board_browser.py::test_a_round_that_sent_work_back_reads_amber tests/test_board.py::test_the_drawer_shows_a_rounds_table tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows tests/test_board.py::test_a_patch_row_says_each_step tests/test_board.py::test_a_step_s_state_is_in_its_text_and_the_bar_is_hidden_from_assistive_tech 2>&1 | tail -2; uv run --group dev ruff check tests/test_board.py tests/test_board_browser.py && uv run --group dev ruff format --check tests/test_board.py tests/test_board_browser.py
Exit: 1
Output:
     scripts/board.html          | 36 ++++++++++++++++++++--------
     tests/test_board.py         | 58 +++++++++++++++++++++++++++++++++++++++++++++
     tests/test_board_browser.py | 42 ++++++++++++++++++++++++++++++++
     3 files changed, 126 insertions(+), 10 deletions(-)
    ......                                                                   [100%]
    6 passed in 4.29s
    E501 Line too long (101 > 100)
       --> tests/test_board_browser.py:791:101
        |
    789 |     assert tone[("B1", "✓ reviews 1/1")] == got["changes"], got
    790 |     assert tone[("B1", "✓ arbitrate")] == got["changes"], got
    791 |     [clean] = [bg for (row, text), bg in tone.items() if row == "B2" and text.startswith("✓ review")]
        |                                                                                                     ^
    792 |     assert clean == got["pass"], got["cells"]
    793 |     page.locator('.card[data-change="008-draft-import"] .num').click()
        |

    Found 1 error.

### Call 35

Command:
    uv run --group dev ruff check tests/test_board.py tests/test_board_browser.py && uv run --group dev ruff format --check tests/test_board.py tests/test_board_browser.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 36

Command:
    git grep -n -i "rounds table\|round's row\|amber\|changes tone" -- README.md docs plugins/factory/README.md | head
Exit: 0
Output:
    docs/REFERENCE.md:1631:a factory run's rounds table. Its files are grouped: Documents, Build,

### Call 37

Command:
    sed -n 1605,1635p docs/REFERENCE.md
Exit: 0
Output:
    how long, until the agent's 3-hour timeout), its draft waits for your yes, or a Tier 2 has no
    spec draft yet; it opens nothing, and it goes once `open-seed` opens the change, whose own card
    takes its place, or `seed --discard` removes the folder. A change whose `depends_on:` names an
    open change (one in `/sdlc:status`'s open or Landing lists, not dropped) carries `waits on 288,
    290` on its `/sdlc:status` line and its card. A change `/sdlc-factory:build` held until those land
    (its `runs/held.md`, at `plan` or `design`) stays in Planned or Designing, never Needs you. Its
    next step, on hover over its Waiting on others row and as `/sdlc:status`'s `→` line, is `waits on 288, 290 to land, then
    /sdlc-factory:build NNN` while any is open, and `/sdlc-factory:build NNN` once none is. A hold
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

### Call 38

Command:
    git grep -n 'B<n>\|`B1`\|round row\|one row a round' -- README.md docs plugins/factory/README.md | head
Exit: 0
Output:
    docs/REFERENCE.md:1540:`runs/`) adds its rounds as one block of rows, each build round `B<n>` and each landing round

### Call 39

Command:
    sed -n 1538,1550p docs/REFERENCE.md
Exit: 0
Output:
    minutes on hover), then `quiet 2d` once nothing has touched it for as long as `/sdlc:status` calls
    a change quiet (`quiet` alone if nothing ever has). A change the factory ran on (its folder holds
    `runs/`) adds its rounds as one block of rows, each build round `B<n>` and each landing round
    `L<n>`, a row's cells its build, gate, `reviews <k>/<n>` (each reviewer's verdict on hover),
    arbitrate and rework, each said `✓`, `now:` or nothing, and a `→ now: <step>` line under them.
    Each patch round adds a `P<k>` row between them, its cells build, gate, `reviews <n>` (`no
    review` for a done round with none) and its end (`done`, or `stopped` with its why on hover).
    While the newest one runs, at `test` or on a change a train put back, its step under way is read
    from its own records alone (no report: build; no gate yet: gate; a red gate: `fixing`; a green
    one: `reviews <n>`), the line reads `→ now: patching · <step>`, and one more line names what it
    builds, by id alone (`P1 builds: D6, R1, land-1 code`);
    its drawer adds a table of the rounds against the gate, each reviewer and the arbiter. The round
    under way (build, gate, reviews *n/m*, arbitrate, rework, approve) is read from the

### Call 40

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py 2>&1 | tail -2
Exit: 0
Output:
    .......................                                                  [100%]
    23 passed in 2.71s

### Call 41

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 568 2>&1 | tail -15
Exit: 0
Output:
    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/568-round-track-shows-changes/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 42

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M docs/REFERENCE.md
     M scripts/board.html
     M tests/test_board.py
     M tests/test_board_browser.py
    ?? .sdlc/work/568-round-track-shows-changes/
    2dfe62a8 Close 567-remote-gate-holds-one-core

## Run 2

Session: fb381387-d0c8-4ef5-9251-5fc6bca82317
Task: mend
Replaced: e5a859af76aa89b0

### Call 1

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_round_that_sent_work_back_takes_the_changes_tone tests/test_board_browser.py::test_a_round_that_sent_work_back_reads_amber tests/test_board.py::test_the_drawer_shows_a_rounds_table tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows tests/test_board.py::test_a_patch_row_says_each_step tests/test_board.py::test_a_step_s_state_is_in_its_text_and_the_bar_is_hidden_from_assistive_tech
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed in 49.43s

### Call 2

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py
Exit: 0
Output:
    .......................                                                  [100%]
    23 passed in 3.05s

### Call 3

Command:
    git grep -n -i "rounds table\|round's row\|amber\|changes tone" -- README.md docs plugins/factory/README.md
Exit: 0
Output:
    docs/REFERENCE.md:1543:A round that sent work back keeps its `✓` but draws its reviews cell in the changes tone when
    docs/REFERENCE.md:1634:a factory run's rounds table. Its files are grouped: Documents, Build,

### Call 4

Command:
    git grep -n 'B<n>\|`B1`\|round row\|one row a round' -- README.md docs plugins/factory/README.md
Exit: 0
Output:
    docs/REFERENCE.md:1540:`runs/`) adds its rounds as one block of rows, each build round `B<n>` and each landing round

### Call 5

Command:
    uv run --group dev ruff check tests/test_board.py tests/test_board_browser.py
Exit: 0
Output:
    All checks passed!

### Call 6

Command:
    uv run --group dev ruff format --check tests/test_board.py tests/test_board_browser.py
Exit: 0
Output:
    2 files already formatted

### Call 7

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 568 > /tmp/568-check.log 2>&1
Exit: 0
Output:
    (Bash completed with no output)

## Run 3

Session: a3e63e97-ad63-424a-aa13-008af52383af
Task: reask
Replaced: e5a859af76aa89b0

### Call 1

Command:
    cat .sdlc/work/568-round-track-shows-changes/build/round-1.md; ls .sdlc/work/568-round-track-shows-changes/build/; git status --short
Exit: 0
Output:
    ## Evidence

    ```
    $ uv run --group dev pytest -q tests/test_board.py::test_a_round_that_sent_work_back_takes_the_changes_tone tests/test_board_browser.py::test_a_round_that_sent_work_back_reads_amber tests/test_board.py::test_the_drawer_shows_a_rounds_table
    $ uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py
    $ git grep -n -i "rounds table\|round's row\|amber\|changes tone" -- README.md docs plugins/factory/README.md
    $ git grep -n 'B<n>\|`B1`\|round row\|one row a round' -- README.md docs plugins/factory/README.md
    $ uv run --group dev ruff check tests/test_board.py tests/test_board_browser.py
    $ uv run --group dev ruff format --check tests/test_board.py tests/test_board_browser.py
    $ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 568
    ```
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
     M docs/REFERENCE.md
     M scripts/board.html
     M tests/test_board.py
     M tests/test_board_browser.py
    ?? .sdlc/work/568-round-track-shows-changes/

### Call 2

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_round_that_sent_work_back_takes_the_changes_tone tests/test_board_browser.py::test_a_round_that_sent_work_back_reads_amber tests/test_board.py::test_the_drawer_shows_a_rounds_table tests/test_board.py::test_a_cards_rounds_are_one_block_of_rows tests/test_board.py::test_a_patch_row_says_each_step tests/test_board.py::test_a_step_s_state_is_in_its_text_and_the_bar_is_hidden_from_assistive_tech
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed in 13.47s

### Call 3

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py
Exit: 0
Output:
    .......................                                                  [100%]
    23 passed in 5.14s

### Call 4

Command:
    git grep -n -i "rounds table\|round's row\|amber\|changes tone" -- README.md docs plugins/factory/README.md
Exit: 0
Output:
    docs/REFERENCE.md:1543:A round that sent work back keeps its `✓` but draws its reviews cell in the changes tone when
    docs/REFERENCE.md:1634:a factory run's rounds table. Its files are grouped: Documents, Build,

### Call 5

Command:
    git grep -n 'B<n>\|`B1`\|round row\|one row a round' -- README.md docs plugins/factory/README.md
Exit: 0
Output:
    docs/REFERENCE.md:1540:`runs/`) adds its rounds as one block of rows, each build round `B<n>` and each landing round

### Call 6

Command:
    uv run --group dev ruff check tests/test_board.py tests/test_board_browser.py
Exit: 0
Output:
    All checks passed!

### Call 7

Command:
    uv run --group dev ruff format --check tests/test_board.py tests/test_board_browser.py
Exit: 0
Output:
    2 files already formatted

### Call 8

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 568
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/568-round-track-shows-changes/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

