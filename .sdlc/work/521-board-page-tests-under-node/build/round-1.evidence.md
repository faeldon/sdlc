# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 78185a96-9765-4e60-9ade-c4a1e4d7a9ad
Task: build

### Call 1

Command:
    cd .sdlc/work/521-board-page-tests-under-node && ls -R . && cat intent.md spec.md plan.md; cat decisions.md notes.md 2>/dev/null; cd ../../..; git status --short; ls tests scripts; wc -l scripts/board* tests/test_board*; node --version; which -a node
Exit: 0
Output:
    test_status.py
    test_suite_shape.py
    test_supervisor.py
    test_surface.py
    test_train.py
    test_unrun.py
    test_update.py
    test_upstream.py
    test_windows.py
    test_work_folder.py
    train_driver.py
    uv_run.py
        2051 scripts/board.html
        1643 scripts/board.py
         769 tests/test_board_browser.py
        7506 tests/test_board.py
       11969 total
    v20.0.0
    <home>/.nvm/versions/node/v20.0.0/bin/node
    <home>/.nvm/versions/node/v20.0.0/bin/node

### Call 2

Command:
    grep -rn -i "\bnode\b" --include=*.py --include=*.md --include=*.yml --include=*.sh --include=*.toml . | grep -v "^./.sdlc/work" | cut -c1-220 | head -80; cat check.sh .github/workflows/check.yml pyproject.toml
Exit: 0
Output:
    package = false

    [tool.ruff]
    line-length = 100
    target-version = "py311"

    [tool.ruff.lint]
    select = ["E", "F", "I", "UP", "B", "SIM"]

    [tool.pytest.ini_options]
    testpaths = ["tests"]
    # The Windows CI job runs only these: a test that must pass there too is marked, so the job's
    # reach is written down rather than implied.
    markers = [
      "portable: must pass on Windows too; the Windows CI job runs only these",
      "browser: drives a page in Chromium through Playwright; skips when the browser isn't installed",
      "real_memory: reads this machine's memory, which every other test stands in for (conftest.py)",
      "real_cpu: reads this machine's CPU, which every other test turns off (conftest.py)",
      "real_processes: keeps the landing's real child processes, which test_train.py and test_land.py otherwise run in-process (tests/in_process.py)",
    ]

### Call 3

Command:
    c=$(git log --format=%h --diff-filter=A -- .sdlc/work/514-tests-502-left/notes.md | tail -1); echo $c; git show $c:.sdlc/work/514-tests-502-left/notes.md; cat .sdlc/work/521-board-page-tests-under-node/runs/session-start.jsonl | head -c 600
Exit: 0
Output:
    | `test_a_running_deploy_card_is_in_landing` | kept: outside the harness | `render()`'s split of running deploys into Landing and the rest into the band; its `deployCard()` part already runs under node. |
    | `test_a_stopped_deploy_drawer_shows_its_lines_and_the_way_on` | rewritten | Its check that `OWED_HINT`, `DEPLOY_WORDS`, `owed-hint` and `deploy-steps` are gone is dropped: its node runs assert that no hint or steps words are shown. mutati
    | `test_the_deploy_drawer_is_built_by_h` | kept: outside the harness | `openDeploy()`, `paintDeploy()`, `closeDrawer()`, the card's click handler and the poll's repaint; with them, the no-`innerHTML` rule for the deploy builders, AGENTS.md
    | `test_icons_are_built_never_parsed` | kept: contract | AGENTS.md, *The board*: one builder makes every SVG node, every icon has a label, and no sink is used. |
    | `test_no_card_shows_the_decision_pill` | rewritten | Its text check that `decisionWord` is gone is replaced by a run of `drawerHead()`. mutation: card: the mode badge's `factory ? "factory" : "by hand"` → `c.decision or it` → `assert badg
    | `test_the_new_colours_meet_contrast` | kept: contract | The CSS colours of the three theme blocks. |
    | `test_a_card_draws_its_action_row` | rewritten | Its `ICONS` names are now read through `_run_cards()`, never by regex. mutation: ICONS: the `wrench` line deleted → `assert all(shapes)` |
    | `test_machine_line_names_the_culprit` | rewritten | Its regex over `machineLine()`'s body is dropped: its node runs assert the class. kept part: contract: the CSS `.m-culprit` and `.m-culprit.stale`. mutation: machineLine: the culprit's `

    - [x] 11 board page-text tests are kept: outside the harness, and 4 rewritten ones keep a part outside the harness (the table above). They read `render()`, `poll()`, `say()`, `columnOrder()`, `trapTab()`, `paint()`, `show()` and the drawer'

    ## Built

    - The seed's preview (R1, R2): `cmd_seed_start()` binds `_sensitive(main, base)` once and gives
      it to the question, the hold's `run_digest()` and `seed_preview()`.
    - The R3 test runs the real `_task()` for `review` and stands in for it for the other three
      tasks. Each case ends with the literal text, written in the test.
    - `needs_node` moved to the top of `tests/test_board.py`, so the tests before its old place can
      use it.
    {"session": "78185a96-9765-4e60-9ade-c4a1e4d7a9ad", "role": "builder", "model": "opus", "effort": "medium", "model_from": "config"}

### Call 4

Command:
    grep -n "^def \|^_[A-Z_]* = \|^PAGE\|needs_node\|^[A-Z_]* = " tests/test_board.py | cut -c1-170; grep -n "node\b" docs/CONTRIBUTING.md | head -20
Exit: 0
Output:
    7272:PATCH_ASK = "ANSWER: D6\nDIRECTION: R1\nKEPT: land-1: code: say it louder\n" + PATCH_BASE
    7273:PATCH_BUILDS = {"answers": ["D6"], "directions": ["R1"], "kept": ["land-1 code"]}
    7274:GREEN = "GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\n"
    7275:RED = "GATE: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\n"
    7278:def _patch_at(repo: Path, folder: Path, k: int, report=False, gate=None, vouch_gate=True,
    7298:def _patch_row(k: int, built: bool, gate, state: str, reviews=(), why=None) -> dict:
    7305:def test_patch_round_rows_read_each_state(repo) -> None:
    7337:def _patching_of(row: dict, stage: str = "test", put_back: bool = False) -> dict | None:
    7353:def test_the_patching_step_follows_the_records(row, step, label) -> None:
    7372:def test_a_round_that_ended_or_a_stage_past_it_is_no_patching() -> None:
    7386:def test_a_stopped_landing_being_patched_says_wait(stage, put_back) -> None:
    7411:def test_a_stopped_landing_being_patched_says_wait_from_its_files(repo) -> None:
    7424:def _cells(row) -> tuple[str, list[str]]:
    7430:@needs_node
    7431:def test_a_patch_row_says_each_step() -> None:
    7457:PATCH_CARD = {**CARD, "stage": "test", "column": "building",
    7467:@needs_node
    7468:def test_a_patching_card_says_patching_now() -> None:
    7490:@needs_node
    7491:def test_the_builds_line_names_ids_alone(repo) -> None:

### Call 5

Command:
    n=$(grep -n "<script>" scripts/board.html | cut -d: -f1); grep -n "// ----" scripts/board.html; sed -n "$n,2051p" scripts/board.html | grep -n "^  function\|^  async\|^  const\|^  let\|^  var\|^function\|^const\|^let" | cut -c1-140
Exit: 0
Output:
    1388:function paintSeeds() {
    1394:function openDeploy(name) {
    1407:function paintDeploy() {
    1408:  const d = (shown.deploys || []).find((x) => x.change === open.deploy);
    1416:function closeDrawer() {
    1418:  const back = open && (open.seeds ? $("seeds")
    1427:  const toggle = e.target.closest("[data-toggle]");
    1435:  const row = e.target.closest("[data-yours]");
    1440:  const b = e.target.closest(".card");
    1452:  const next = themeNow() === "dark" ? "light" : "dark";
    1459:  const fold = e.target.closest("[data-fold-files]");
    1467:  const b = e.target.closest("button[data-path]");
    1473:  const filter = e.target.closest("[data-filter]");
    1481:  const a = e.target.closest("a[data-path]");
    1490:  const copy = e.target.closest("[data-copy]");
    1492:  const said = (words) => {
    1504:const FOCUSABLE = 'a[href], button:not([disabled]), [tabindex]:not([tabindex="-1"])';
    1505:function trapTab(e) {
    1507:  const nodes = [...$("drawer").querySelectorAll(FOCUSABLE)].filter((n) => !n.closest("[hidden]"));
    1509:  const first = nodes[0], end = nodes[nodes.length - 1], at = document.activeElement;

### Call 6

Command:
    sed -n 480,572p scripts/board.html; echo =======; sed -n 1562,1760p scripts/board.html
Exit: 0
Output:
        chevron.textContent = closed ? "▸" : "▾";
      }
      $("collapse-all").setAttribute("aria-pressed", String(collapsedAll));
    }

    function themeNow() {
      return document.documentElement.getAttribute("data-theme") || (DARK.matches ? "dark" : "light");
    }
    function paintTheme() {
      const dark = themeNow() === "dark";
      $("theme").setAttribute("aria-pressed", String(dark));
      $("theme").textContent = dark ? "☀" : "☾";
    }
    const chosen = stored(THEME_KEY);
    if (chosen === "light" || chosen === "dark") document.documentElement.setAttribute("data-theme", chosen);
    paintTheme();
    // ---- end collapse and theme

    // The status line is the page's one live region: its words change only when the board connects,
    // drops, or its Needs you count moves, so a screen reader hears that and nothing each poll.

### Call 7

Command:
    sed -n 1760,2051p scripts/board.html
Exit: 0
Output:
    // The drawer is aria-modal: while it is open, Tab and Shift-Tab cycle its own focusable nodes.
    const FOCUSABLE = 'a[href], button:not([disabled]), [tabindex]:not([tabindex="-1"])';
    function trapTab(e) {
      // A hidden node (the Raw toggle, for a file that isn't markdown) can't take focus.
      const nodes = [...$("drawer").querySelectorAll(FOCUSABLE)].filter((n) => !n.closest("[hidden]"));
      if (!nodes.length) return;
      const first = nodes[0], end = nodes[nodes.length - 1], at = document.activeElement;
      if (!$("drawer").contains(document.activeElement)) { e.preventDefault(); (e.shiftKey ? end : first).focus(); }
      else if (e.shiftKey && at === first) { e.preventDefault(); end.focus(); }
      else if (!e.shiftKey && at === end) { e.preventDefault(); first.focus(); }
    }
    document.addEventListener("keydown", (e) => {
      if (!open) return;
      if (e.key === "Escape") closeDrawer();
      else if (e.key === "Tab") trapTab(e);
    });
    poll();
    </script>
    </body>
    </html>

### Call 8

Command:
    for r in 1,46 1403,1458 2356,2560 2659,2738 3283,3360 4893,4950 5165,5182 5512,5592; do echo "#### $r"; sed -n ${r}p tests/test_board.py; done
Exit: 0
Output:
    # A test that runs the page's script under node (`_run_cards()`) is marked so.
    needs_node = pytest.mark.skipif(
        not shutil.which("node"), reason="needs node to run the page's script"
    )

    #### 1403,1458
    def _page_parts() -> tuple[str, str]:
        """The served page's stylesheet, comments dropped, and its script."""
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        css = re.search(r"<style>(.*?)</style>", page, re.S).group(1)
        script = re.search(r"<script>(.*?)</script>", page, re.S).group(1)
        return re.sub(r"/\*.*?\*/", "", css, flags=re.S), script


    @pytest.mark.portable
    def test_needs_you_and_stalled_lead_at_every_width() -> None:
        """099 (2026-11-17-24), 450 R6, 455 R10: Needs you, then Stalled, lead the board in the DOM at
        every width, so Tab and a screen reader meet them first, as the eye does: one attention
    ...
    </persisted-output>

### Call 9

Command:
    for r in 1351,1366 4620,4664 5786,5792 6155,6175 6222,6305 6376,6442 5900,5920; do echo "#### $r"; sed -n ${r}p tests/test_board.py; done; sed -n 1,140p tests/test_board_browser.py; grep -n "^def test" tests/test_board_browser.py
Exit: 0
Output:
    93:def test_the_drawer_holds_focus_and_returns_it_to_its_card(board_url, chromium) -> None:
    155:def test_a_stop_is_one_line_and_its_problems_fold(board_url, chromium) -> None:
    188:def test_an_open_fold_stays_open_across_a_poll(board_url, chromium) -> None:
    210:def test_a_stop_early_is_a_state_line_and_folds(board_url, chromium) -> None:
    243:def test_a_cards_problems_fold_under_it(board_url, chromium) -> None:
    269:def test_the_register_count_opens_the_seeds_view(board_url, chromium) -> None:
    308:def test_a_machine_wait_shows_on_its_card(board_url, chromium) -> None:
    382:def test_the_header_reads_in_order(board_url, chromium) -> None:
    408:def test_the_attention_band_leads_the_flow(board_url, chromium) -> None:
    450:def test_an_empty_attention_band_is_one_quiet_line(board_url, chromium) -> None:
    472:def test_the_strip_names_what_waits_on_others(board_url, chromium) -> None:
    495:def test_cards_collapse_and_expand(board_url, chromium) -> None:
    544:def test_the_theme_switch_is_remembered(board_url, chromium) -> None:
    574:def test_the_seeds_drawer_filters_from_the_left(board_url, chromium) -> None:
    645:def test_the_next_seeds_copy_says_copied(board_url, chromium) -> None:
    655:def test_the_next_seeds_copy_says_when_it_failed(board_url, chromium) -> None:
    664:def test_the_row_opens_the_drawer_at_yours(board_url, chromium) -> None:
    695:def test_the_yours_command_copies(board_url, chromium) -> None:
    720:def test_the_change_drawer_groups_its_files(board_url, chromium) -> None:
    759:def test_a_cards_size_line_names_its_builder(board_url, chromium) -> None:

### Call 10

Command:
    git grep -n "d-needs" ; echo ---; git log --oneline -S'd-needs' -- scripts/board.html; git log --oneline -S'id="d-yours"' -- scripts/board.html; grep -n "d-needs\|deploy.*drawer\|501\|499" .sdlc/work/inbox.md | cut -c1-240 | head
Exit: 0
Output:
    scripts/board.html:1940:  $("d-needs").replaceChildren(d ? h("div", {}, d.said) : "");
    tests/test_board.py:2364:                 ".foot .next", ".d-needs"):  # fmt: skip
    ---
    c20ca07b3 An owed deploy lists the person's steps, and its card opens on them
    616ac2ce0 One action row on a card that waits on the person, and a drawer head that follows the card
    d535537b6 Board redesign: header, machine strip, attention band and collapsible cards
    616ac2ce0 One action row on a card that waits on the person, and a drawer head that follows the card

### Call 11

Command:
    sed -n 1410,1458p tests/test_board.py; sed -n 2355,2560p tests/test_board.py
Exit: 0
Output:
            encoding="utf-8",
            check=True,
        )
        return json.loads(out.stdout)


    def _nodes(tree, tag: str | None = None) -> list[dict]:
        found = []
        for n in tree if isinstance(tree, list) else [tree]:
            if isinstance(n, dict):
                if tag is None or n["tag"] == tag:
                    found.append(n)
                found += _nodes(n["kids"], tag)
        return found


    def _text(tree) -> str:
        if isinstance(tree, str):
            return tree
        if isinstance(tree, list):

### Call 12

Command:
    sed -n 2659,2738p tests/test_board.py; sed -n 3275,3360p tests/test_board.py;  sed -n 4890,4950p tests/test_board.py
Exit: 0
Output:
        marked = [(r["attrs"]["class"], r["attrs"].get("aria-current"), _text(r)[:6]) for r in rows]
        assert marked == [("seed-row next-up", "true", "next: "), ("seed-row", None, "idea 2"),
                          ("seed-row", None, "bug · ")], marked  # fmt: skip
        facts = [_text(s) for s in _nodes(rows[1], "span") if not s["attrs"]]
        assert facts == ["priority 2", "5d old", "Issue: #12", 'After: "Name the draft helper"']
        said = _text(view)
        assert "as one change: /sdlc:intent pay down the [drafts] nits" in said, said
        assert "Waiting" in said and "Document it" in said, "the group's waiting seeds"
        assert "Next up, as status ranks it: 2026-11-02-1 Drafts lose their title" in said
        assert [(n["attrs"]["class"], _text(n)) for n in problem] == [
            ("reg-problem", "the register won't read")
        ]  # fmt: skip
        assert seed["attrs"] == {"class": "card seed", "data-seed": "2026-11-02-1"}
        assert _text(seed) == (
            "2026-11-02-1, 2026-11-05-1seedT2Drafts lose their titlethe spec-writer is running · "
            "1m so far"
        ), _text(seed)


    # ---------------------------------------------------------------- 291 R13: a held card

### Call 13

Command:
    sed -n 5160,5182p tests/test_board.py; sed -n 5505,5592p tests/test_board.py; sed -n 5825,5900p tests/test_board.py; cat tests/fixtures/board/build.sh | head -30; sed -n 1,30p templates/entries.md 2>/dev/null; grep -rn "entries.md" plugins/factory/README.md | head -5; cat .sdlc/config.toml | head -60
Exit: 0
Output:
      "check.sh",
      ".github/workflows/",
      "scripts/closing.py",
      "plugins/factory/scripts/landing.py",
      "plugins/factory/scripts/autopilot.py",
      "plugins/factory/scripts/train.py",
    ]
    # What setup copies into a host: a revert here never reaches a host that already ran setup.
    irreversible = ["defaults/", "templates/"]

    [release]
    # The plugins' version lives in their manifests and in pyproject.toml, bumped together: sdlc and
    # the optional sdlc-factory always release as one version.
    version_files = [
      ".claude-plugin/plugin.json",
      "plugins/factory/.claude-plugin/plugin.json",
      "pyproject.toml",
    ]
    # uv.lock records pyproject.toml's version, so it's regenerated in the release commit; otherwise
    # every `uv run` after a release rewrites it.

### Call 14

Command:
    sed -n 1070,1165p scripts/board.html; sed -n 1495,1560p scripts/board.html; python3 - <<'E'
    import re
    p=open('scripts/board.html').read();s=re.search(r"<script>(.*?)</script>",p,re.S).group(1);print(len(s.encode()))
    print(re.findall(r"^(?:const|let|function|async function) (input|El|Node|Text|asked|timers|tick|served|answer|markup|press|byId)\b",s,re.M))
    E
Exit: 75
Output:
    521-board-page-tests-under-node: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 15

Command:
    grep -n "def held_entries" -A45 scripts/sdlc.py; ls templates; git log --all --oneline -3 -- '.sdlc/work/*/entries.md'; c=$(git log --all --format=%h -1 --diff-filter=A -- '.sdlc/work/*/entries.md'); git show $c --stat | grep entries; git show $c -- '.sdlc/work/*/entries.md' | head -60; grep -n "\[bug\]" -A8 .sdlc/work/inbox.md | head -30
Exit: 0
Output:
    +## [2026-12-22-4] [idea] Decide whether land_deploy_handover is a landing commands signal
    +
    +Left undone by 516-cards-say-whats-happening, carried forward when it landed: `landing.py`'s `CLOSE_KEYS` (the keys whose change a landing flags as a `commands` signal) doesn't name `land_deploy_handover`. It decides no command a close run
    +See .sdlc/work/516-cards-say-whats-happening/notes.md in its commit.
    +Raised 2026-12-22.
    +
    +## [2026-12-22-5] [idea] Make status's Landing line say a patch round is running
    +
    +Left undone by 516-cards-say-whats-happening, carried forward when it landed: `status`'s Landing line for a put-back change still says `→ /sdlc-factory:land NNN` while a patch round runs on it; R16 fixed the board's next step alone. `statu
    +See .sdlc/work/516-cards-say-whats-happening/notes.md in its commit.
    +Raised 2026-12-22.
    37:## [2026-12-22-6] [bug] The landing's kept-lines signal clears when a patch round opens, not when it's done
    38-
    39-`unbuilt_signals()` in `plugins/factory/scripts/landing.py` stops counting a landing review's kept lines as `unbuilt` as soon as a patch round names that landing round, and it counts a patch round only once it has stopped, never while it
    40-
    41-Severity: high
    42-Paths: plugins/factory/scripts/landing.py
    43-Introduced by: 456-answers-built-before-landing
    44-Theme: landing
    45-

### Call 16

Command:
    grep -n "_FAKE_DOM\|_CARDS_DOM\|_DRAWER_RUN\|_render_markdown(\|_drawer(" -r tests docs AGENTS.md | cut -c1-160; grep -n "node" docs/CONTRIBUTING.md docs/REFERENCE.md | head; grep -rn "test_the_deploy_drawer_is_built_by_h\|test_an_empty_column_says_so\|test_the_focus_trap_skips\|test_needs_you_and_stalled_lead\|test_a_rebuild_puts" --include=* . 2>/dev/null | grep -v "^./.git/" | cut -c1-160 | head; time uv run --quiet --group dev pytest -q tests/test_board.py -n 4 --durations=5 2>&1 | tail -15
Exit: 0
Output:
    tests/test_board.py:2481:def test_an_empty_column_says_so() -> None:
    tests/test_board.py:2723:def test_the_focus_trap_skips_a_hidden_node() -> None:
    tests/test_board.py:6378:def test_the_deploy_drawer_is_built_by_h() -> None:
    ..........s.s.sss.s.s..s.s.s.....s..s.ss.s...................s.s....s.s. [ 30%]
    ............s.s..ssssssssssss..s.ss....s.........s.ssss.s..s..s....s.s.s [ 40%]
    ..s.sss...s.sss.....s.....s..s......s.....s............................. [ 51%]
    ........................................................................ [ 61%]
    ...............................sss...................................... [ 71%]
    ........................................................................ [ 81%]
    ........................................................................ [ 92%]
    .......................................................                  [100%]
    ============================= slowest 5 durations ==============================
    3.61s call     tests/test_board.py::test_the_board_fixture_shows_every_card_state
    2.17s call     tests/test_board.py::test_status_places_each_change_under_its_board_column
    1.70s call     tests/test_board.py::test_an_answered_escalation_is_ready_to_ship
    1.53s call     tests/test_board.py::test_the_running_board_serves_board_py_as_it_is_on_disk
    1.38s call     tests/test_board.py::test_a_ship_under_way_sits_under_landing
    616 passed, 87 skipped in 60.79s (0:01:00)
    uv run --quiet --group dev pytest -q tests/test_board.py -n 4 --durations=5 2  58.66s user 76.63s system 219% cpu 1:01.74 total
    tail -15  0.00s user 0.00s system 0% cpu 1:01.74 total

### Call 17

Command:
    sed -n 1070,1165p scripts/board.html; sed -n 1495,1560p scripts/board.html
Exit: 0
Output:
    // The person's open instructions about the queue (434 R9), from `st.instructions` alone, a panel
    // of their own headed as the focus (494), in the order the ledger's reading gives, ranked first
    // (485 R11): each line one `details` row, its summary the id, its rank when ranked and its name,
    // or its words with none; opened, the person's words with their line breaks, and only the parts
    // it has: what it names, an old line's condition and pointers, its how-to-check words. Every node
    // by h().
    function instructionsBand(lines) {
      if (!lines || !lines.length) return null;
      return h("div", { class: "focus-panel" },
        h("strong", { class: "focus-head" }, `Focus priorities · ${lines.length}`),
        ...lines.map((i) => h("details", { class: "instruction" },
          h("summary", {}, i.id, i.rank ? h("strong", {}, ` #${i.rank}`) : null, " ", i.name || i.words),
          h("div", { class: "instruction-body" },
            h("div", { class: "instruction-words" }, i.words),
            i.names.length ? h("div", {}, `names ${i.names.join(", ")}`) : null,
            i.until ? h("div", {}, `until ${i.until}`) : null,
            (i.points || []).map((p) => h("div", {}, `→ ${p}`)),
            i.stale ? h("div", {}, "stale: its change is gone") : null,
            i.check ? h("div", { class: "instruction-words" }, `how to check: ${i.check}`) : null))));
    }

### Call 18

Command:
    grep -c "" scripts/board.html; python3 -c "
    import re
    p=open('scripts/board.html').read();s=re.search(r'<script>(.*?)</script>',p,re.S).group(1);print(len(s.encode()))
    print(re.findall(r'^(?:const|let|function|async function) (input|El|Node|Text|asked|timers|tick|served|answer|markup|press|byId)\b',s,re.M))"
Exit: 0
Output:
    2051
    81218
    []

### Call 19

Command:
    cat > /tmp/h521.py <<'PY'
    import re
    p='tests/test_board.py'
    s=open(p,encoding='utf-8').read()

    a=s.index("# A stand-in DOM, just what `h()` and the markdown section call"); b=s.index("def _nodes(tree, tag: str | None = None)")
    harness = r'''# The one stand-in for a browser that the page runs over: its nodes, whose tree reads back as JSON,
    # built from the page's own static markup; the selectors the page uses, any other refused; focus,
    # which a node that is hidden or off the page never takes; events, which bubble; and `fetch` and
    # `setTimeout`, whose turns the test gives. Nothing is laid out, and Tab moves nothing by itself:
    # what needs a real browser is `test_board_browser.py`'s.
    _FAKE_DOM = r"""
    class Node {
      remove() {
        if (this.parent) this.parent.kids.splice(this.parent.kids.indexOf(this), 1);
        this.parent = null;
      }
    }
    class Text extends Node {
      constructor(t) { super(); this.text = String(t); }
      get textContent() { return this.text; }
      toJSON() { return this.text; }
    }
    const PART = new RegExp([/(\s*,\s*)/, /(\s*>\s*)/, /(\s+)/, /:not\((.*?\])\)/, /(:scope)/,
      /\[([\w-]+)(?:="((?:\\.|[^"\\])*)")?\]/, /\.([\w-]+)/, /([\w-]+)/].map((r) => r.source).join("|"), "y");
    function selectorPaths(selector) {
      const paths = [[{ tests: [] }]];
      for (let at = 0; at < selector.length; at = PART.lastIndex) {
        PART.lastIndex = at;
        const m = PART.exec(selector);
        if (!m) throw new Error(`the stand-in DOM can't read the selector: ${selector}`);
        const [, comma, child, space, not, scope, attr, value, cls, tag] = m;
        const path = paths[paths.length - 1];
        if (comma) paths.push([{ tests: [] }]);
        else if (child || space) path.push({ child: Boolean(child), tests: [] });
        else {
          path[path.length - 1].tests.push(not ? (n) => !n.matches(not)
            : scope ? (n, root) => n === root
            : attr ? (n) => attr in n.attrs
              && (value === undefined || n.attrs[attr] === value.replace(/\\(.)/g, "$1"))
            : cls ? (n) => n.classList.contains(cls)
            : (n) => n.tag === tag);
        }
      }
      return paths;
    }
    function onPath(n, path, i, root) {
      if (!path[i].tests.every((t) => t(n, root))) return false;
      if (i === 0) return true;
      if (path[i].child) return Boolean(n.parent) && onPath(n.parent, path, i - 1, root);
      for (let up = n.parent; up; up = up.parent) if (onPath(up, path, i - 1, root)) return true;
      return false;
    }
    class El extends Node {
      constructor(tag, ns) {
        super(); this.tag = tag; this.attrs = {}; this.kids = []; this.heard = {}; if (ns) this.ns = ns;
      }
      get tagName() { return this.tag.toUpperCase(); }
      get childNodes() { return this.kids; }
      get children() { return this.kids.filter((k) => k instanceof El); }
      get firstChild() { return this.kids[0] ?? null; }
      get id() { return this.attrs.id ?? ""; }
      get className() { return this.attrs.class ?? ""; }
      set className(v) { this.attrs.class = v; }
      get title() { return this.attrs.title ?? ""; }
      set title(v) { this.attrs.title = String(v); }
      get hidden() { return "hidden" in this.attrs; }
      set hidden(v) { this.flag("hidden", v); }
      get open() { return "open" in this.attrs; }
      set open(v) { this.flag("open", v); }
      flag(k, on) { if (on) this.attrs[k] = ""; else delete this.attrs[k]; }
      get classList() {
        const has = () => this.className.split(/\s+/).filter(Boolean);
        const toggle = (c, on) => {
          this.className = [...has().filter((x) => x !== c), ...(on ? [c] : [])].join(" ");
        };
        return { contains: (c) => has().includes(c), add: (c) => toggle(c, true),
                 remove: (c) => toggle(c, false), toggle };
      }
      get dataset() {
        const name = (k) => `data-${k.replace(/[A-Z]/g, (c) => `-${c.toLowerCase()}`)}`;
        return new Proxy({}, { get: (_, k) => this.attrs[name(k)] });
      }
      setAttribute(k, v) { this.attrs[k] = String(v); }
      getAttribute(k) { return k in this.attrs ? this.attrs[k] : null; }
      append(...ns) {
        for (const n of ns) {
          const kid = n instanceof Node ? n : new Text(n);
          kid.remove(); kid.parent = this; this.kids.push(kid);
        }
      }
      replaceChildren(...ns) { for (const k of [...this.kids]) k.remove(); this.append(...ns); }
      get textContent() { return this.kids.map((k) => k.textContent).join(""); }
      set textContent(v) { this.replaceChildren(new Text(v)); }
      matches(selector, root = null) {
        return selectorPaths(selector).some((path) => onPath(this, path, path.length - 1, root));
      }
      closest(selector) {
        for (let n = this; n; n = n.parent) if (n.matches(selector)) return n;
        return null;
      }
      all() { return this.children.flatMap((k) => [k, ...k.all()]); }
      querySelectorAll(selector) { return this.all().filter((n) => n.matches(selector, this)); }
      querySelector(selector) { return this.querySelectorAll(selector)[0] ?? null; }
      contains(n) { for (; n; n = n.parent) if (n === this) return true; return false; }
      get isConnected() { return document.contains(this); }
      focus() { if (this.isConnected && !this.closest("[hidden]")) document.focused = this; }
      addEventListener(type, f) { (this.heard[type] ??= []).push(f); }
      fire(type, more) {
        const e = { type, target: this, defaultPrevented: false,
                    preventDefault() { this.defaultPrevented = true; }, ...more };
        for (let n = this; n; n = n.parent) for (const f of n.heard[type] ?? []) f(e);
        return e;
      }
      click() { return this.fire("click"); }
      toJSON() {
        const ns = this.ns ? { ns: this.ns } : {};
        return { tag: this.tag, attrs: this.attrs, kids: this.kids, ...ns };
      }
    }
    class Doc extends El {
      createElement(t) { return new El(t); }
      // 455 R14: an SVG node records its namespace, so a test reads it as it reads an HTML one.
      createElementNS(ns, t) { return new El(t, ns); }
      createTextNode(t) { return new Text(t); }
      getElementById(id) { return this.all().find((n) => n.id === id) ?? null; }
      // As a browser's: a focused node taken off the page leaves the body active.
      get activeElement() { return this.focused && this.focused.isConnected ? this.focused : this.body; }
    }
    const document = new Doc("#document");
    document.documentElement = new El("html");
    document.body = new El("body");
    document.append(document.documentElement);
    document.documentElement.append(document.body);
    const grown = ([tag, attrs, kids]) => {
      const el = new El(tag);
      for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, v);
      el.append(...kids.map((k) => (typeof k === "string" ? k : grown(k))));
      return el;
    };
    document.body.append(...markup.map(grown));
    const CSS = { escape: (s) => String(s).replace(/[^\w-]/g, "\\$&") };
    const media = [];
    const window = { matchMedia(q) { media.push(q); return { matches: false, addEventListener() {} }; } };
    const kept = new Map();
    const localStorage = { getItem: (k) => kept.get(k) ?? null, setItem: (k, v) => kept.set(k, v) };
    const navigator = {};
    // What a test drives the page with. `answer()` gives the last request to `url` its response, or
    // its failure, `status` null; `served()` runs the next poll and answers it with a state; `press()`
    // is a key where the focus is; `copyOf()` keeps a tree as it is now.
    const asked = {}, timers = [];
    const fetch = (url) => new Promise((yes, no) => { asked[url] = { yes, no }; });
    const setTimeout = (f, ms) => { timers.push({ f, ms }); };
    const tick = () => new Promise((r) => setImmediate(r));
    async function answer(url, body, status = 200) {
      if (!asked[url]) throw new Error(`the page never asked for ${url}`);
      if (status === null) asked[url].no(new Error("refused"));
      else asked[url].yes({ ok: status === 200, status, text: async () => body, json: async () => body });
      delete asked[url];
      await tick();
    }
    async function served(st, status) {
      if (timers.length) timers.shift().f();
      await answer("/state.json", st, status);
    }
    const fileUrl = (change, path) => `/file?change=${change}&path=${encodeURIComponent(path)}`;
    const press = (key, shiftKey = false) => document.activeElement.fire("keydown", { key, shiftKey });
    const copyOf = (n) => JSON.parse(JSON.stringify(n));
    """


    class _Markup(HTMLParser):
        """The page's static markup as `[tag, attrs, kids]`, the space between tags dropped."""

        def __init__(self) -> None:
            super().__init__()
            self.tree: list = []
            self.within = [self.tree]

        def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
            kids: list = []
            self.within[-1].append([tag, {k: v or "" for k, v in attrs}, kids])
            self.within.append(kids)

        def handle_endtag(self, tag: str) -> None:
            self.within.pop()

        def handle_data(self, data: str) -> None:
            if data.strip():
                self.within[-1].append(data)


    def _run_page(drive: str, given: object = None) -> object:
        """What `drive` returns, read back as JSON: the body of an async function that runs after the
        page's whole script, in its scope, under node over the stand-in DOM. `input` is `given`. The
        page's first poll waits for an answer until `served()` gives it. An error the page or `drive`
        throws is a `RuntimeError` holding node's words."""
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        markup = _Markup()
        markup.feed(page[page.index("<body>") + len("<body>") : page.index("<script>")])
        _, script = _page_parts()
        program = "\n".join([
            '"use strict";',
            f"const markup = {json.dumps(markup.tree)}, input = {json.dumps(given)};",
            _FAKE_DOM, script,
            f"(async () => {{\n{drive}\n}})().then((out) => "
            "process.stdout.write(JSON.stringify(out ?? null)));",
        ])  # fmt: skip
        # On stdin: the page is near the longest argument Linux takes.
        out = subprocess.run(["node", "-"], input=program, capture_output=True, encoding="utf-8")
        if out.returncode:
            raise RuntimeError(out.stderr)
        return json.loads(out.stdout)


    def _render_markdown(text: str, base: str, files: list[str]) -> list:
        """`renderMarkdown()` as the page has it, run under node over the stand-in DOM."""
        given = {"text": text, "ctx": {"base": base, "files": files}}
        return _run_page("return renderMarkdown(input.text, input.ctx);", given)


    '''
    s=s[:a]+harness+s[b:]

    a=s.index("# The drawer's ids, each a stand-in node, and a `fetch`"); b=s.index("@needs_node\ndef test_a_stale_response_never_paints")
    s=s[:a]+r'''
    def _drawer(files: dict[str, str], steps: list[tuple[str, str]]) -> dict:
        """The page's `show()` and `paint()` under node, by `steps`, in the order a test names them:
        ("show", path) asks for a file, ("answer", path) gives its text, ("raw", path) clicks Raw."""
        drive = """
          for (const [move, path] of input.steps) {
            if (move === "show") show("005-share", path);
            else if (move === "raw") $("d-raw").click();
            else await answer(fileUrl("005-share", path), input.files[path]);
          }
          return { doc, pane: $("d-doc"), raw: $("d-raw").hidden };
        """
        return _run_page(drive, {"files": files, "steps": steps})


    '''.lstrip("\n")+s[b:]

    a=s.index("# The stand-in DOM's text read back, as a browser's"); b=s.index('CARD = {\n    "change": "008-reopen-drafts"')
    s=s[:a]+'''def _run_cards(call: str, given: object) -> object:
        """`call`, an expression over the page's functions and `input` (`given`), as `_run_page()`
        reads it back."""
        return _run_page(f"return ({call});", given)


    '''+s[b:]
    s=s.replace("from datetime import UTC, date, datetime\n","from datetime import UTC, date, datetime\nfrom html.parser import HTMLParser\n",1)
    open(p,'w',encoding='utf-8',newline="\n").write(s)
    PY
    python3 /tmp/h521.py && uv run --quiet --group dev ruff format tests/test_board.py; uv run --quiet --group dev ruff check tests/test_board.py; uv run --quiet --group dev pytest -q tests/test_board.py -n 4 2>&1 | tail -15; sed -n '/^function icon/,/^}/p;/^function earlyReasons/,/^}/p;/^function fold(/,/^}/p' scripts/board.html
Exit: 0
Output:
    ........................................................................ [ 81%]
    ........................................................................ [ 92%]
    .......................................................                  [100%]
    616 passed, 87 skipped in 30.60s
    function icon(name, label) {
      return svgEl("svg", { class: `icon i-${name}`, viewBox: "0 0 16 16", role: "img", "aria-label": label,
        focusable: "false" }, (ICONS[name] || []).map(([tag, attrs]) => svgEl(tag, attrs)));
    }
    function earlyReasons(p) {
      const early = p.early || {};
      return [
        ...(early.stuck || []).map((s) => `kept two rounds running: ${s}`),
        ...(early.untestable || []).map((u) => `no test can show ${u}`),
      ];
    }
    function fold(key, summary, items) {
      return h("details", { class: "fold", "data-fold": key },
        h("summary", {}, summary), h("ul", {}, items.map(problemLine)));
    }
    [This command modified 1 file you've previously read: tests/test_board.py. Call Read before editing.]

### Call 20

Command:
    cat > /tmp/t521.py <<'PY'
    import re
    p='tests/test_board.py'
    s=open(p,encoding='utf-8').read()
    def sub(old,new,n=1):
        global s
        assert s.count(old)==n,(s.count(old),old[:80]); s=s.replace(old,new)
    sub('''/\\.([\\w-]+)/, /([\\w-]+)/].map((r) => r.source).join("|"), "y");''','''/\\.([\\w-]+)/, /([\\w-]+)/]
      .map((r) => r.source).join("|"), "y");''')
    sub('''  get activeElement() { return this.focused && this.focused.isConnected ? this.focused : this.body; }''','''  get activeElement() { return this.focused?.isConnected ? this.focused : this.body; }''')
    sub('''const window = { matchMedia(q) { media.push(q); return { matches: false, addEventListener() {} }; } };''','''const window = {
      matchMedia(q) { media.push(q); return { matches: false, addEventListener() {} }; },
    };''')
    sub('''  else asked[url].yes({ ok: status === 200, status, text: async () => body, json: async () => body });''','''  else {
        asked[url].yes({ ok: status === 200, status, text: async () => body, json: async () => body });
      }''')

    def func(name, new):
        """Replace a whole test, decorators included."""
        global s
        m=re.search(rf"(?:^@[^\n]*\n)+def {name}\(.*?(?=\n\n\n)", s, re.S|re.M)
        assert m,name
        s=s[:m.start()]+new.strip("\n")+s[m.end():]

    func("test_needs_you_and_stalled_lead_at_every_width", '''
    @pytest.mark.portable
    def test_needs_you_and_stalled_lead_at_every_width() -> None:
        """099 (2026-11-17-24): no CSS `order` sets a look the DOM doesn't follow. The DOM's order is
        run under node in `test_the_attention_band_leads_the_flow_in_the_dom`."""
        css, _ = _page_parts()
        assert not re.search(r"(?<![\\w-])order:", css), "the DOM is the order"


    @needs_node
    def test_the_attention_band_leads_the_flow_in_the_dom() -> None:
        """099 (2026-11-17-24), 450 R6, 455 R10: Needs you, then Stalled, lead the board in the DOM at
        every width, so Tab and a screen reader meet them first, as the eye does: one attention
        section, `col-needs-you`, headed by both counts and holding one gallery, the owed deploys, then
        Needs you's cards, then Stalled's, quiet when both are 0; no `col-stalled`, and both header
        links point to the band; the page asks no width to decide it."""
        busy = _state(
            _card("011", "landing"), _card("010", "stalled"), _card("009", "building"),
            _card("008", "needs-you"), deploys=[DEPLOYS["stopped"]],
        )  # fmt: skip
        drive = """
          const drawn = input.map((st) => { render(st); return [copyOf($("board")), copyOf($("states"))]; });
          return [...drawn, media];
        """
        [board_, states], [idle, _], media = _run_page(drive, [busy, _state()])
        band, divider, flow = board_["kids"]
        assert (band["attrs"]["id"], band["attrs"]["class"]) == ("col-needs-you", "col needs-you attention")
        assert _text(_nodes(band, "h2")) == "Needs you 2 · Stalled 1"
        assert _shown_cards(band) == ["291-open-three", "008-change", "010-change"]
        assert len(_classed(band, "cards")) == 1, "one gallery"
        assert _text(divider) == "Workflow · 2 in flow"
        columns = ["planned", "designing", "building", "ready", "landing"]
        assert [c["attrs"]["id"] for c in flow["kids"]] == [f"col-{c}" for c in columns]
        links = [(a["attrs"]["data-col"], a["attrs"]["href"], _text(_nodes(a, "span"))) for a in _nodes(states, "a")]
        assert links == [
            ("needs-you", "#col-needs-you", "2"), ("stalled", "#col-needs-you", "1"),
            ("planned", "#col-planned", "0"), ("designing", "#col-designing", "0"),
            ("building", "#col-building", "1"), ("ready", "#col-ready", "0"),
            ("landing", "#col-landing", "1"),
        ], links  # fmt: skip
        quiet = idle["kids"][0]
        assert quiet["attrs"]["class"] == "col needs-you attention quiet"
        assert _text(quiet) == "Needs you 0 · Stalled 0" and len(quiet["kids"]) == 1, "its heading alone"
        assert media == ["(prefers-color-scheme: dark)"], "no width decides the order"
    ''')

    func("test_the_open_drawer_keeps_tab_inside_it", '''
    @pytest.mark.portable
    def test_the_open_drawer_keeps_tab_inside_it() -> None:
        """099 (2026-11-17-25): the scrolling pane is a stop of the drawer's focus trap, not a way out.
        The trap runs under node in `test_tab_cycles_the_open_drawer_and_escape_closes_it`, and in a
        browser, where Tab moves real focus, in `test_board_browser.py`."""
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        assert re.search(r'<div class="doc" tabindex="0"[^>]*aria-label="[^"]+"', page)


    @needs_node
    def test_tab_cycles_the_open_drawer_and_escape_closes_it() -> None:
        """099 (2026-11-17-25): the drawer is aria-modal, so Tab past its last focusable node goes to
        its first and Shift-Tab back, between them the browser moves focus itself, focus outside it is
        pulled back in, and Escape closes it and returns focus to its card. With the drawer closed,
        the page takes no key."""
        drive = """
          render(input);
          const card = () => $("board").querySelector(".card");
          const keyed = (at, key, shift) => {
            at.focus();
            const e = press(key, shift);
            return [e.defaultPrevented, document.activeElement.id || document.activeElement.dataset.change];
          };
          const closed = [keyed(card(), "Tab"), keyed(card(), "Tab", true)];
          card().click();
          await answer(fileUrl("008-change", "intent.md"), "# Intent\\\\n");
          const open_ = [
            keyed($("d-pane"), "Tab"), keyed($("d-raw"), "Tab", true),
            keyed($("d-close"), "Tab"), keyed($("d-close"), "Tab", true),
            keyed(card(), "Tab"), keyed(card(), "Tab", true),
          ];
          $("d-close").focus();
          press("Escape");
          return [closed, open_, $("drawer").hidden, $("scrim").hidden, document.activeElement.dataset.change];
        """
        st = _state(_card("008", "building", files=["intent.md"]))
        closed, opened, *after = _run_page(drive, st)
        assert closed == [[False, "008-change"]] * 2, closed
        assert opened == [
            [True, "d-raw"], [True, "d-pane"],
            [False, "d-close"], [False, "d-close"],
            [True, "d-raw"], [True, "d-pane"],
        ], opened  # fmt: skip
        assert after == [True, True, "008-change"], after
    '''.replace("\\\\n","\\\\n"))

    func("test_the_render_key_holds_what_is_shown", '''
    @needs_node
    def test_the_render_key_holds_what_is_shown() -> None:
        """R13 (2026-11-17-50): a poll rebuilds the board only when what a person sees changes, so
        `render()`'s key is the state through `shownAs()`, which
        `test_shown_as_holds_each_figure_as_the_page_shows_it` runs: a second more keeps every node,
        and a change to a card, a seed card, the register (287) or an open deploy (448) rebuilds them."""
        draft = {"seed": "2026-11-02-1", "ids": ["2026-11-02-1"], "tier": 1, "title": "Drafts",
                 "state": "intent", "since": None, "problems": []}  # fmt: skip
        card = _card("008", "building", touched_ago=125)
        states = [
            _state(card),
            _state({**card, "touched_ago": 126}),
            _state({**card, "touched_ago": 190}),
            _state({**card, "touched_ago": 190}, seed_drafts=[draft]),
            _state({**card, "touched_ago": 190}, seed_drafts=[draft], register=_reg()),
            _state({**card, "touched_ago": 190}, seed_drafts=[draft], register=_reg(),
                   deploys=[DEPLOYS["running"]]),
        ]  # fmt: skip
        drive = """
          return input.map((st) => {
            const was = $("board").firstChild;
            render(st);
            return $("board").firstChild !== was;
          });
        """
        assert _run_page(drive, states) == [True, False, True, True, True, True]
    ''')

    func("test_a_rebuild_puts_focus_back", '''
    @needs_node
    def test_a_rebuild_puts_focus_back() -> None:
        """R14: the card, chevron, deploy or fold that held focus gets it back on its new node after a
        rebuild, a fold the person opened still open (260), unless the drawer is open, which keeps its
        own focus."""
        early = {"kind": "build", "step": "build", "steps": [], "fraction": None,
                 "early": {"stuck": ["one", "two"]}}  # fmt: skip
        st = _state(_card("008", "building", progress=early), deploys=[DEPLOYS["stopped"]])
        held = ['[data-change="008-change"]', '[data-toggle="008-change"]',
                '[data-deploy="291-open-three"]', "details.fold summary"]  # fmt: skip
        drive = """
          let n = 0;
          const moved = () => {
            const st = copyOf(input.st);
            st.changes[0].open_questions = ++n;
            render(st);
          };
          moved();
          $("board").querySelector("details.fold").open = true;
          const back = input.held.map((selector) => {
            const was = $("board").querySelector(selector);
            was.focus();
            moved();
            const at = document.activeElement;
            return [was.isConnected, at !== was && at.matches(selector),
                    $("board").querySelector("details.fold").open];
          });
          openDrawer("008-change");
          const kept = input.held.map((selector) => {
            $("board").querySelector(selector).focus();
            moved();
            return document.activeElement === document.body;
          });
          return [back, kept];
        """
        back, kept = _run_page(drive, {"st": st, "held": held})
        assert back == [[False, True, True]] * 4, dict(zip(held, back, strict=True))
        assert kept == [True] * 4, "an open drawer keeps its focus"
    ''')

    func("test_aria_live_sits_on_the_status_line_alone", '''
    @pytest.mark.portable
    def test_aria_live_sits_on_the_status_line_alone() -> None:
        """R15: the page's live regions are the status line and, 455 R27, the drawer's, which says a
        copy button's `Copied` or `Copy failed`. What they say is run under node in
        `test_the_live_regions_change_only_when_their_words_do`."""
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        live = re.findall(r"<[^>]*aria-live[^>]*>", page)
        assert live == [
            '<span class="status" id="status" aria-live="polite">',
            '<span class="sr-only" id="d-live" aria-live="polite">',
        ], live
        assert '<main class="board" id="board">' in page
        assert re.search(r'<span class="status" id="polled"></span>', page)


    @needs_node
    def test_the_live_regions_change_only_when_their_words_do() -> None:
        """R15: a screen reader hears the board connect, drop, or its Needs you count change, never
        the whole board each poll, nor the time: a poll that says the same leaves the status line's
        node alone. The drawer's region stays silent but for a copy's result (455 R27)."""
        two = [_card("008", "needs-you", yours=YOURS), _card("009", "needs-you")]
        states = [_state(*two), _state({**two[0], "open_questions": 1}, two[1]), _state(two[0])]
        drive = """
          const words = () => $("status").firstChild;
          const said = [];
          let was = words();
          const say_ = () => {
            said.push([$("status").textContent, $("status").className, $("dot").className, words() !== was]);
            was = words();
          };
          for (const st of input) { await served(st); say_(); }
          const polled = $("polled").textContent;
          await served(null, null); say_();
          await served(null, 500); say_();
          await served(input[2]); say_();
          const silent = $("d-live").textContent;
          openDrawer("008-change");
          const copied = [], copy = async () => {
            $("d-yours").querySelector("[data-copy]").click();
            await tick();
            return $("d-live").textContent;
          };
          navigator.clipboard = { writeText: async (t) => { copied.push(t); } };
          const heard = [await copy()];
          delete navigator.clipboard;
          heard.push(await copy());
          return [said, polled, silent, heard, copied, timers.map((t) => t.ms)];
        """
        said, polled, silent, heard, copied, waits = _run_page(drive, states)
        up, down = ("status", "live-dot on"), ("status down", "live-dot down")
        gone = "the board isn't answering: is `sdlc.py board` still running?"
        assert said == [
            ["live · 2 need you", *up, True], ["live · 2 need you", *up, False],
            ["live · 1 needs you", *up, True], [gone, *down, True], [gone, *down, False],
            ["live · 1 needs you", *up, True],
        ], said  # fmt: skip
        assert re.search(r"\\d:\\d\\d", polled), "the time, beside the live region"
        assert silent == "" and heard == ["Copied", "Copy failed"], (silent, heard)
        assert copied == [YOURS["command"]]
        assert waits == [2000], "and the next poll is set"
    ''')

    func("test_an_empty_column_says_so", '''
    @needs_node
    def test_an_empty_column_says_so() -> None:
        """2026-11-17-56, 455 R13: an empty column shows its dashed-card icon, labelled `empty` for
        assistive tech, never a sentence or a bare dash; one with a card doesn't."""
        drive = 'render(input); return $("board").querySelector(".flow");'
        flow = _run_page(drive, _state(_card("008", "building")))
        assert len(flow["kids"]) == 5
        for col in flow["kids"]:
            empty = _classed(col, "empty")
            if col["attrs"]["id"] == "col-building":
                assert not empty and _shown_cards(col) == ["008-change"]
                continue
            [[svg]] = [e["kids"] for e in empty]
            assert (svg["tag"], svg["attrs"]["role"], svg["attrs"]["aria-label"]) == ("svg", "img", "empty")
            assert _text(empty) == "" and not _classed(col, "cards")
            assert "stroke-dasharray" in _nodes(svg, "rect")[0]["attrs"], "dashed"
    ''')

    m=re.search(r'''    paint = re\.search\(r"function paint.*?assert "paint\(\)" in show and "renderMarkdown" not in show\n''',s,re.S); assert m
    s=s[:m.start()]+s[m.end():]
    sub('''    """124: `.md` shows rendered, unless the person asks for its raw text; every other file shows
        in the `pre` as before; code and tables scroll inside themselves at any width."""
        css, script = _page_parts()
    ''','''    """124: the drawer has a Raw toggle, unpressed, and code and tables scroll inside themselves at
        any width. What it renders is run under node in
        `test_a_markdown_file_is_rendered_and_every_other_shown_as_it_is`."""
        css, _ = _page_parts()
    ''')
    sub('''    assert "overflow-x: auto" in rule(".md .md-table")
    ''','''    assert "overflow-x: auto" in rule(".md .md-table")


    @needs_node
    def test_a_markdown_file_is_rendered_and_every_other_shown_as_it_is() -> None:
        """124: a path ending `.md` shows rendered, unless the person asks for its raw text, then
        rendered again; every other file shows in the `pre` as before, with no Raw toggle."""
        text = "# Drafts\\n"
        names = ["intent.md", "NOTES.MD", "runs/costs.tsv", "a.md.log", "readme.mdx"]
        files = dict.fromkeys(names, text)
        for path in names:
            asked = [("show", path), ("answer", path)]
            run = _drawer(files, asked)
            [pane] = run["pane"]["kids"]
            if path.lower().endswith(".md"):
                assert (pane["attrs"], run["raw"]) == ({"class": "md"}, False), path
                assert _text(pane) == "Drafts", path
            else:
                assert (pane["tag"], run["raw"], _text(pane)) == ("pre", True, text), path
        [raw] = _drawer(files, [("show", "intent.md"), ("answer", "intent.md"), ("raw", "")])["pane"]["kids"]
        assert (raw["tag"], _text(raw)) == ("pre", text), "its raw text"
        twice = [("show", "intent.md"), ("answer", "intent.md"), ("raw", ""), ("raw", "")]
        [again] = _drawer(files, twice)["pane"]["kids"]
        assert again["attrs"] == {"class": "md"}, "rendered again"
    ''')

    func("test_the_focus_trap_skips_a_hidden_node", '''
    @pytest.mark.portable
    def test_the_focus_trap_skips_a_hidden_node() -> None:
        """124 R1: a table or code block that takes focus shows it. The trap is run under node in
        `test_tab_never_goes_to_a_hidden_raw_toggle`."""
        css, _ = _page_parts()
        assert re.search(
            r"(?m)^\\.md \\.md-table:focus-visible, \\.md pre\\.md-code:focus-visible \\{[^}]*outline", css
        )


    @needs_node
    def test_tab_never_goes_to_a_hidden_raw_toggle() -> None:
        """124 R1: the Raw toggle, the drawer's first focusable node, is hidden for any file but
        `.md`, and a hidden node can't take focus, so the trap cycles from the close button instead."""
        drive = """
          render(input);
          openDrawer("008-change");
          await answer(fileUrl("008-change", "runs/costs.tsv"), "none");
          const keyed = (id, shift) => {
            $(id).focus();
            return [press("Tab", shift).defaultPrevented, document.activeElement.id];
          };
          return [$("d-raw").hidden, keyed("d-pane", false), keyed("d-close", true)];
        """
        st = _state(_card("008", "building", files=["runs/costs.tsv"]))
        assert _run_page(drive, st) == [True, [True, "d-close"], [True, "d-pane"]]
    ''')

    m=re.search(r'''    # The view, its rows and a seed card are run under node in\n.*?paintSeeds\(\)" in opener\.group\(1\)\n''',s,re.S); assert m
    s=s[:m.start()]+s[m.end():]
    sub('''    """287 R9: the header's count is a button that opens the seeds view in the drawer; the view
        reads the register's groups, each group's waiting seeds and its next, marking the next's row;
        seed cards come from `seed_drafts` into Designing; every node by `h()`, none from HTML."""
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        css, script = _page_parts()
    ''','''    """287 R9: the header's count is a button, and a seed card has its look. The view and a seed
        card are run under node in `test_the_seeds_view_and_a_seed_card_are_built_from_their_fields`,
        and where the page puts them in `test_the_count_opens_the_seeds_view_and_drafts_lead_designing`.
        """
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        css, _ = _page_parts()
    ''')
    sub('''    assert ".card.seed" in css
    ''','''    assert ".card.seed" in css


    @needs_node
    def test_the_count_opens_the_seeds_view_and_drafts_lead_designing() -> None:
        """287 R9: seed cards come from `seed_drafts` into Designing, before its changes and in its
        count, each timed from its `since`; the header's count opens the register's view in the drawer,
        from the left, with no file list and no Raw toggle, and closing it returns to the button."""
        draft = {"seed": "2026-11-02-1", "ids": ["2026-11-02-1"], "tier": 2, "title": "Drafts",
                 "state": "specifying", "since": READ_AT - 75, "problems": []}  # fmt: skip
        st = _state(_card("008", "designing"), seed_drafts=[draft], register=_reg())
        drive = """
          render(input);
          const button = copyOf($("seeds"));
          $("seeds").click();
          const opened = {
            shown: !$("drawer").hidden && !$("scrim").hidden, left: $("drawer").classList.contains("left"),
            files: $("d-files").hidden, raw: $("d-raw").hidden, title: $("d-title").textContent,
            at: document.activeElement.id, view: copyOf($("d-doc")),
          };
          $("d-close").click();
          return [$("col-designing"), button, opened, $("drawer").hidden, document.activeElement.id];
        """
        designing, button, opened, *after = _run_page(drive, st)
        [seed, change] = _classed(designing, "cards")[0]["kids"]
        assert seed["attrs"]["data-seed"] == "2026-11-02-1" and "1m so far" in _text(seed), seed
        assert _shown_cards(change) == ["008-change"]
        assert _text(_classed(designing, "count")) == "2"
        assert _text(button) == "Seeds1" and button["attrs"]["aria-label"] == "1 open seed"
        assert "hidden" not in button["attrs"]
        view = opened.pop("view")
        assert opened == {"shown": True, "left": True, "files": True, "raw": True,
                          "title": "The register", "at": "d-close"}, opened  # fmt: skip
        assert _classed(view, "seeds-view") and "Drafts lose their title" in _text(view)
        assert after == [True, "seeds"], after
    ''')

    m=re.search(r'''    toggles = \[line for line in html\.splitlines\(\).*?"function render"\) :\]\n''',s,re.S); assert m
    s=s[:m.start()]+s[m.end():]
    sub('''    """245 R17: the red border and the band come from `st.autopilot` alone, the border only
        while it runs; the band links its calls and an ended run's summary; all as text."""
    ''','''    """245 R17: the band starts hidden, and the red border is `body.autopilot`'s. What shows them
        is run under node in `test_the_border_shows_only_while_autopilot_runs`."""
    ''')
    func("test_the_autopilot_band_is_built_from_its_state", re.search(r"@needs_node\ndef test_the_autopilot_band_is_built_from_its_state.*?(?=\n\n\n)",s,re.S).group(0)+'''


    @needs_node
    def test_the_border_shows_only_while_autopilot_runs() -> None:
        """245 R17: the red border and the band come from `st.autopilot` alone: no run, neither; a
        run under way, both; an ended one, its band without the border; and none again."""
        running = {"running": True, "id": RUN_ID, "hours": {"used": 2.5, "limit": 6.0, "left": 3.5},
                   "usd": {"spent": 1.5, "limit": 50.0}, "debt": {"spent": 3, "limit": 40},
                   "risk": {"spent": 0, "limit": 30}, "wave": 2, "calls": 0,
                   "counts": {"opened": 4, "built": 2, "landed": 1, "parked": 1}}  # fmt: skip
        drive = """
          return input.map((autopilot) => {
            render({ ...autopilot.st, autopilot: autopilot.a });
            const band = $("autopilot");
            return [document.body.classList.contains("autopilot"), band.hidden, band.className,
                    band.textContent.slice(0, 17)];
          });
        """
        ways = [None, running, {"running": False, "interrupted": True}, None]
        got = _run_page(drive, [{"st": _state(), "a": a} for a in ways])
        none = [False, True, "autopilot-band", ""]
        assert (got[0], got[3]) == (none, none), got
        assert got[1] == [True, False, "autopilot-band", "autopilot running"], got[1]
        assert (got[2][0], got[2][1], got[2][3]) == (False, False, "autopilot stopped"), got[2]
    ''')

    func("test_the_machine_lines_are_built_as_text", '''
    @needs_node
    def test_the_machine_lines_are_built_as_text() -> None:
        """359 R8, 455 R21: `render()` gives the strip the pool, the queue and the served time, and
        hides it with none. The card's line and the band's words are other tests': the card drawing
        its wait in `test_a_cards_lines_come_from_its_own_fields`, the wait's words in
        `test_a_machine_wait_is_one_line`, the band's in
        `test_the_strip_draws_its_meter_legend_and_queue`."""
        drive = """
          return input.map((st) => { render(st); return [$("gate-queue").hidden, $("gate-queue").textContent]; });
        """
        full = _state(machine=MACHINE, gate_queue=QUEUED, at=READ_AT + 7200)
        [hidden, said], empty = _run_page(drive, [full, _state()])
        assert hidden is False and empty == [True, ""], empty
        assert "gate 7" in said, "the pool"
        assert "1. 003 gate · memory pressure · waited 2m" in said, "the queue"
        assert "stale · 2h 0m ago" in said, "read against the served time"
    ''')

    sub('''    changes need them. The poll shows what it builds."""''','''    changes need them. The poll shows what it builds, the stale line as down."""''')
    sub('''    _, script = _page_parts()
        poll = re.search(r"^async function poll\\(\\) \\{(.*?)^\\}$", script, re.S | re.M).group(1)
        assert "const line = statusLine(st);" in poll and "say(line.text, line.stale);" in poll
    ''','''    drive = """
          await served(input);
          return [$("status").textContent, $("status").className, $("dot").className];
        """
        assert _run_page(drive, _state(reload_error="SyntaxError: board.py line 3")) == [
            "stale · SyntaxError: board.py line 3", "status down", "live-dot down",
        ]  # fmt: skip
    ''')

    func("test_the_subtitle_names_no_base_branch", '''
    @needs_node
    def test_the_subtitle_names_no_base_branch() -> None:
        """455 R3: the header's subtitle reads `<N> open`, a change waiting on close not counted, and
        the page never names the base branch."""
        changes = [_card("008", "building"), _card("009", "planned"),
                   _card("010", "landing", stage="shipped"), _card("011", "landing", stage="dropped")]  # fmt: skip
        drive = 'render(input); return [$("totals").textContent, document.body.textContent];'
        totals, page = _run_page(drive, _state(*changes, trunk="trunk-of-drafts"))
        assert totals == "2 open" and "trunk-of-drafts" not in page, totals
    ''')

    sub('''    _, script = _page_parts()
        render = re.search(r"function render\\(st\\) \\{(.*?)\\n\\}", script, re.S).group(1)
        assert "const landingDeploys = deploys.filter((d) => d.running);" in render
        assert "const yourDeploys = deploys.filter((d) => !d.running);" in render
        assert '...(key === "landing" ? landingDeploys : [])' in render
        assert "[...seeds.map(seedCard), ...going.map(deployCard), ...cards.map(card)]" in render
    ''','''    drive = 'render(input); return [$("col-landing"), $("col-needs-you"), $("states")];'
        st = _state(_card("008", "landing"), _card("009", "needs-you"), deploys=[d])
        landing, band, states = _run_page(drive, st)
        going = [d["change"]] if d["running"] else []
        owed = [] if d["running"] else [d["change"]]
        assert _shown_cards(landing) == [*going, "008-change"]
        assert _shown_cards(band) == [*owed, "009-change"]
        counts = {a["attrs"]["data-col"]: _text(_nodes(a, "span")) for a in _nodes(states, "a")}
        assert _text(_classed(landing, "count")) == counts["landing"] == str(1 + len(going))
        assert counts["needs-you"] == str(1 + len(owed))
    ''')

    func("test_the_deploy_drawer_is_built_by_h", '''
    @needs_node
    @pytest.mark.xfail(
        raises=RuntimeError,
        strict=True,
        reason="paintDeploy() writes to #d-needs, which the page no longer has, and throws",
    )
    def test_the_deploy_drawer_is_built_by_h() -> None:
        """463 R13: a click on a deploy card opens its drawer, with no file list and no Raw toggle, a
        tail line, the host's raw output, shown as text; a poll repaints it, saying so once the entry
        is gone, and naming no cause (501), since a rerun's exit 0 clears it too."""
        d = DEPLOYS["stopped"]
        states = [_state(deploys=ds) for ds in ([d], [{**d, "said": "its deploy moved"}], [])]
        drive = """
          const seen = () => ({
            shown: !$("drawer").hidden && !$("scrim").hidden, files: $("d-files").hidden,
            raw: $("d-raw").hidden, title: $("d-title").textContent, at: document.activeElement.id,
            head: $("drawer").querySelector(".d-head").textContent, doc: copyOf($("d-doc")),
          });
          render(input[0]);
          $("board").querySelector("[data-deploy]").click();
          const drawn = [seen()];
          for (const st of input.slice(1)) { render(st); drawn.push(seen()); }
          return drawn;
        """
        opened, moved, gone = _run_page(drive, states)
        assert {k: opened[k] for k in ("shown", "files", "raw", "title", "at")} == {
            "shown": True, "files": True, "raw": True, "title": "Deploy of 291-open-three",
            "at": "d-close",
        }, opened  # fmt: skip
        assert d["said"] in opened["head"] and "its deploy moved" in moved["head"]
        assert "<b>bold</b>" in _text(opened["doc"]) and not _nodes(opened["doc"], "b")
        assert _text(gone["doc"]) == "No open deploy for 291-open-three now."
        assert gone["title"] == "Deploy of 291-open-three" and d["said"] not in gone["head"]


    @needs_node
    def test_closing_a_deploys_drawer_returns_to_its_card() -> None:
        """463 R13: closing a deploy's drawer returns focus to the deploy's card. The drawer is set
        open here, not clicked open, while the test above can't pass."""
        drive = """
          render(input);
          $("scrim").hidden = $("drawer").hidden = false;
          open = { deploy: "291-open-three", change: null, files: [] };
          $("d-close").focus();
          press("Escape");
          return [$("drawer").hidden, $("scrim").hidden, document.activeElement.dataset.deploy];
        """
        st = _state(deploys=[DEPLOYS["never"], DEPLOYS["stopped"]])
        assert _run_page(drive, st) == [True, True, "291-open-three"]
    ''')

    # shared builders, after CARD
    sub('''"gate": None, "stalled": None, "findings": [],
    }  # fmt: skip
    ''','''"gate": None, "stalled": None, "findings": [],
    }  # fmt: skip
    YOURS = {"icon": "flag", "words": "Escalated", "more": 0, "path": "straight", "hover": "Escalated",
             "detail": [], "problems": [], "command": "/sdlc-factory:decide 008"}  # fmt: skip


    def _card(ident: str, column: str, **more: object) -> dict:
        """A change's card as `/state.json` holds it, in `column`."""
        name = f"{ident}-change"
        return {**CARD, "change": name, "id": ident, "slug": "change", "title": f"{ident} — Change",
                "column": column, "files": [], "file_notes": {}, **more}  # fmt: skip


    def _state(*changes: dict, **more: object) -> dict:
        """What `/state.json` serves for these cards, with nothing else open unless `more` says."""
        return {"repo": "drafts", "repo_id": "d1", "trunk": "main", "at": READ_AT, "reload_error": None,
                "changes": list(changes), "autopilot": None, "gate_queue": [], "machine": None,
                "instructions": [], "register": None, "seed_drafts": [], "deploys": [], **more}  # fmt: skip


    def _reg() -> dict:
        """The register's part of the state, with one ready seed, its next."""
        group = {"theme": "drafts", "items": [SEED_ROWS[0]], "command": None, "waiting": []}
        return {"count": 1, "groups": [group], "next": SEED_ROWS[0]}


    def _classed(tree, cls: str) -> list[dict]:
        return [n for n in _nodes(tree) if cls in n["attrs"].get("class", "").split()]


    def _shown_cards(tree) -> list[str]:
        """The change each card in `tree` names, in order: a change's own or its deploy's."""
        cards = [n["attrs"] for n in _nodes(tree, "button") if "card" in n["attrs"]["class"].split()]
        return [a.get("data-change") or a["data-deploy"] for a in cards]
    ''')
    open(p,'w',encoding='utf-8',newline="\n").write(s)
    PY
    python3 /tmp/t521.py && uv run --quiet --group dev ruff format tests/test_board.py; uv run --quiet --group dev ruff check tests/test_board.py | grep -A3 "^[A-Z][0-9]"; uv run --quiet --group dev pytest -q tests/test_board.py -n 4 2>&1 | grep -v "^\.\|^E  .*\\\\n" | tail -70 | cut -c1-300; grep -n "yours = \|def yours" -A25 scripts/board.py | grep '"' | head -20
Exit: 0
Output:
    5899 |     return {"repo": "drafts", "repo_id": "d1", "trunk": "main", "at": READ_AT, "reload_error": None,
    --
    E501 Line too long (111 > 100)
        --> tests/test_board.py:6534:101
         |
    6532 |     the page never names the base branch."""
    bringing up nodes...
    bringing up nodes...

    623 passed, 87 skipped, 1 xfailed in 31.07s
    734-    """The card's one row of what it waits on (457), from fields `_entry()` has already set, so
    747-    step, or a stall's own. It reads no file and no clock."""
    748-    column = entry.get("column")
    751-    needs = entry.get("needs") or []
    752-    fixes = [n for n in needs if n.startswith("fix: ")]
    753-    own = [n for n in needs if not n.startswith("fix: ")]
    754-    stall = entry.get("stalled")
    756-    idle = sdlc.idle_for(stall["since"], entry.get("now")) if stall else None
    757-    stop = entry.get("land_stop")
    [This command modified 1 file you've previously read: tests/test_board.py. Call Read before editing.]

### Call 21

Command:
    cat > /tmp/f521.py <<'PY'
    p='tests/test_board.py'
    s=open(p,encoding='utf-8').read()
    def sub(a,b):
        global s
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    sub('''      const drawn = input.map((st) => { render(st); return [copyOf($("board")), copyOf($("states"))]; });
    ''','''      const drawn = input.map((st) => {
            render(st);
            return [copyOf($("board")), copyOf($("states"))];
          });
    ''')
    sub('''        return [e.defaultPrevented, document.activeElement.id || document.activeElement.dataset.change];
    ''','''        const now = document.activeElement;
            return [e.defaultPrevented, now.id || now.dataset.change];
    ''')
    sub('''      return [closed, open_, $("drawer").hidden, $("scrim").hidden, document.activeElement.dataset.change];
    ''','''      const back = document.activeElement.dataset.change;
          return [closed, open_, $("drawer").hidden, $("scrim").hidden, back];
    ''')
    sub('''runs: a second more
        keeps every node,''' if '''runs: a second more
        keeps every node,''' in s else '''runs: a second more keeps every node,
        and a change to a card, a seed card, the register (287) or an open deploy (448) rebuilds them."""''','''runs: a second more keeps every node,
        and a change to a card, a seed card, the register (287) or an open deploy (448) rebuilds
        them."""''')
    sub('''        said.push([$("status").textContent, $("status").className, $("dot").className, words() !== was]);
    ''','''        const line = $("status");
            said.push([line.textContent, line.className, $("dot").className, words() !== was]);
    ''')
    sub('''        shown: !$("drawer").hidden && !$("scrim").hidden, left: $("drawer").classList.contains("left"),
    ''','''        shown: !$("drawer").hidden && !$("scrim").hidden,
            left: $("drawer").classList.contains("left"),
    ''')
    sub('''      return input.map((st) => { render(st); return [$("gate-queue").hidden, $("gate-queue").textContent]; });
    ''','''      return input.map((st) => {
            render(st);
            return [$("gate-queue").hidden, $("gate-queue").textContent];
          });
    ''')
    sub('''    return {"repo": "drafts", "repo_id": "d1", "trunk": "main", "at": READ_AT, "reload_error": None,
                "changes"''','''    return {"repo": "drafts", "repo_id": "d1", "trunk": "main", "at": READ_AT,
                "reload_error": None, "changes"''')
    sub('''_card("010", "landing", stage="shipped"), _card("011", "landing", stage="dropped")]''','''_card("010", "landing", stage="shipped"),
                   _card("011", "landing", stage="dropped")]''')
    open(p,'w',encoding='utf-8',newline="\n").write(s)
    PY
    python3 /tmp/f521.py; uv run --quiet --group dev ruff format tests/test_board.py; uv run --quiet --group dev ruff check tests/test_board.py; git diff --stat; git diff tests/test_board.py | grep "^[-+]" | grep -n "function \|re.search\|_page_parts" | cut -c1-150
    cat > /tmp/m521.py <<'PY'
    """Run each mutation of scripts/board.html in a scratch copy, one test each."""
    import shutil,subprocess,sys,tempfile,re
    from pathlib import Path
    src=Path.cwd(); d=Path(tempfile.mkdtemp(prefix="m521-"))
    for x in ("scripts","tests","plugins","templates","defaults","guide","skills",".claude-plugin","docs"):
        shutil.copytree(src/x,d/x,ignore=shutil.ignore_patterns("__pycache__"))
    for x in ("pyproject.toml","uv.lock","AGENTS.md"): shutil.copy(src/x,d/x)
    page=d/"scripts/board.html"; orig=page.read_text("utf-8")
    FIX=('$("d-needs")','$("d-yours")')
    M=[
    ("test_the_attention_band_leads_the_flow_in_the_dom","...needing.slice(yourDeploys.length).map(card), ...stalled.map(card)]","...stalled.map(card), ...needing.slice(yourDeploys.length).map(card)]",0),
    ("test_the_attention_band_leads_the_flow_in_the_dom",'return [...ATTENTION.map((key) => COLUMNS.find((c) => c.key === key)),\n    ...COLUMNS.filter((c) => !ATTENTION.includes(c.key))];','return COLUMNS;',0),
    ("test_tab_cycles_the_open_drawer_and_escape_closes_it","else if (!e.shiftKey && at === end) { e.preventDefault(); first.focus(); }","",0),
    ("test_tab_cycles_the_open_drawer_and_escape_closes_it",'if (e.key === "Escape") closeDrawer();\n  else if','if',0),
    ("test_tab_cycles_the_open_drawer_and_escape_closes_it",'if (!$("drawer").contains(document.activeElement))','if (false)',0),
    ("test_the_render_key_holds_what_is_shown","[st.changes, drafts, reg, deploys], shownAs","[st.changes, drafts, reg], shownAs",0),
    ("test_the_render_key_holds_what_is_shown","[st.changes, drafts, reg, deploys], shownAs","[st.changes, drafts, reg, deploys]",0),
    ("test_a_rebuild_puts_focus_back","if (held && !open)","if (false)",0),
    ("test_a_rebuild_puts_focus_back","if (held && !open)","if (held)",0),
    ("test_a_rebuild_puts_focus_back","  changes = st.changes;\n","  const open = null; changes = st.changes;\n",0),
    ("test_the_live_regions_change_only_when_their_words_do",'if ($("status").textContent !== text) $("status")','$("status")',0),
    ("test_the_live_regions_change_only_when_their_words_do",'$("polled").textContent = new Date()','$("status").textContent = new Date()',0),
    ("test_the_live_regions_change_only_when_their_words_do",'() => said("Copy failed")','() => said("Copied")',0),
    ("test_an_empty_column_says_so",'h("div", { class: "empty" }, icon("empty", "empty"))','h("div", { class: "empty" }, "—")',0),
    ("test_a_markdown_file_is_rendered_and_every_other_shown_as_it_is",r'!empty && /\.md$/i.test(doc.path)',r'!empty && /\.md/i.test(doc.path)',0),
    ("test_a_markdown_file_is_rendered_and_every_other_shown_as_it_is",'md && !raw','md',0),
    ("test_tab_never_goes_to_a_hidden_raw_toggle",'.filter((n) => !n.closest("[hidden]"))','',0),
    ("test_a_board_that_wont_reload_says_so_on_the_page","say(line.text, line.stale);","say(line.text, false);",0),
    ("test_the_subtitle_names_no_base_branch","const totals = `${openCount} open`;","const totals = `${openCount} open · ${st.trunk}`;",0),
    ("test_the_subtitle_names_no_base_branch",'c.stage !== "shipped" && ','',0),
    ("test_a_running_deploy_card_is_in_landing","const landingDeploys = deploys.filter((d) => d.running);","const landingDeploys = [];",0),
    ("test_a_running_deploy_card_is_in_landing","const yourDeploys = deploys.filter((d) => !d.running);","const yourDeploys = deploys;",0),
    ("test_the_border_shows_only_while_autopilot_runs","Boolean(a && a.running)","Boolean(a)",0),
    ("test_the_count_opens_the_seeds_view_and_drafts_lead_designing",'const seeds = col.key === "designing" ? drafts : [];','const seeds = [];',0),
    ("test_the_count_opens_the_seeds_view_and_drafts_lead_designing",'$("seeds").addEventListener("click", openSeeds);','',0),
    ("test_the_machine_lines_are_built_as_text","gateQueue(st.gate_queue, st.machine, st.at)","gateQueue(st.gate_queue, null, st.at)",0),
    ("test_closing_a_deploys_drawer_returns_to_its_card",'open.deploy ? document.querySelector(`[data-deploy="${CSS.escape(open.deploy)}"]`)','open.deploy ? null',0),
    ("test_the_deploy_drawer_is_built_by_h",None,None,1),
    ("test_the_deploy_drawer_is_built_by_h","if (open && open.deploy) paintDeploy();","",1),
    ("test_the_deploy_drawer_is_built_by_h","else if (b && b.dataset.deploy) openDeploy(b.dataset.deploy);","",1),
    ("test_the_deploy_drawer_is_built_by_h","No open deploy for ${open.deploy} now.","The deployed cleared it.",1),
    ]
    for t,a,b,fix in M:
        x=orig
        if fix: assert x.count(FIX[0])==1; x=x.replace(*FIX)
        if a:
            assert x.count(a)==1,(x.count(a),a); x=x.replace(a,b)
        page.write_text(x,"utf-8")
        # a fixed page needs the xfail marker off, to read the assertion itself
        r=subprocess.run(["uv","run","--quiet","--group","dev","pytest","-q","-n0","--tb=short",*(["--runxfail"] if fix else []),f"tests/test_board.py::{t}"],cwd=d,capture_output=True,text=True)
        why=[l for l in r.stdout.splitlines() if l.startswith("E  ")][:1]
        line=[l.strip() for l in r.stdout.splitlines() if re.match(r"    assert|    \[|    return",l)][-1:]
        print("RED " if r.returncode==1 else f"exit{r.returncode}",t[5:55],"|",(a or "(page fixed only)")[:45].replace("\n"," "),"->",(b or "")[:30],"|",line,why and why[0][:150]); 
        if r.returncode not in(0,1): print(r.stdout[-800:],r.stderr[-500:])
    shutil.rmtree(d)
    PY
    python3 /tmp/m521.py
Exit: 0
Output:
    RED  the_live_regions_change_only_when_their_words_do | () => said("Copy failed") -> () => said("Copied") | ['assert silent == "" and heard == ["Copied", "Copy failed"], (silent, heard)'] E   AssertionError: ('', ['Copied', 'Copied'])
    RED  an_empty_column_says_so | h("div", { class: "empty" }, icon("empty", "e -> h("div", { class: "empty" }, " | ['assert (svg["tag"], svg["attrs"]["role"], svg["attrs"]["aria-label"]) == ('] E   TypeError: string indices must be integers,
    RED  a_markdown_file_is_rendered_and_every_other_shown_ | !empty && /\.md$/i.test(doc.path) -> !empty && /\.md/i.test(doc.pat | ['assert (pane["tag"], run["raw"], _text(pane)) == ("pre", True, text), path'] E   AssertionError: a.md.log
    RED  a_markdown_file_is_rendered_and_every_other_shown_ | md && !raw -> md | ['assert (raw["tag"], _text(raw)) == ("pre", text), "its raw text"'] E   AssertionError: its raw text
    RED  tab_never_goes_to_a_hidden_raw_toggle | .filter((n) => !n.closest("[hidden]")) ->  | ['assert _run_page(drive, st) == [True, [True, "d-close"], [True, "d-pane"]]'] E   AssertionError: assert [True, [True,...e, 'd-close']] == [True, [Tr
    RED  a_board_that_wont_reload_says_so_on_the_page | say(line.text, line.stale); -> say(line.text, false); | ['assert _run_page(drive, _state(reload_error="SyntaxError: board.py line 3")) == ['] E   AssertionError: assert ['stale · Syn...'li
    RED  the_subtitle_names_no_base_branch | const totals = `${openCount} open`; -> const totals = `${openCount} o | ['assert totals == "2 open" and "trunk-of-drafts" not in page, totals'] E   AssertionError: 2 open · trunk-of-drafts
    RED  the_subtitle_names_no_base_branch | c.stage !== "shipped" &&  ->  | ['assert totals == "2 open" and "trunk-of-drafts" not in page, totals'] E   AssertionError: 3 open
    RED  a_running_deploy_card_is_in_landing | const landingDeploys = deploys.filter((d) =>  -> const landingDeploys = []; | ['assert _shown_cards(landing) == [*going, "008-change"]'] E   AssertionError: assert ['008-change'] == ['290-open-two'
    RED  a_running_deploy_card_is_in_landing | const yourDeploys = deploys.filter((d) => !d. -> const yourDeploys = deploys; | ['assert _shown_cards(band) == [*owed, "009-change"]'] E   AssertionError: assert ['290-open-two', '009-change'] == [
    RED  the_border_shows_only_while_autopilot_runs | Boolean(a && a.running) -> Boolean(a) | ['assert (got[2][0], got[2][1], got[2][3]) == (False, False, "autopilot stopped"), got[2]'] E   AssertionError: [True, False, 'autopilot-band', 'autop
    RED  the_count_opens_the_seeds_view_and_drafts_lead_des | const seeds = col.key === "designing" ? draft -> const seeds = []; | ['[seed, change] = _classed(designing, "cards")[0]["kids"]'] E   ValueError: not enough values to unpack (expecte
    RED  the_count_opens_the_seeds_view_and_drafts_lead_des | $("seeds").addEventListener("click", openSeed ->  | ['assert opened == {"shown": True, "left": True, "files": True, "raw": True,'] E   AssertionError: {'shown': False, 'left': False,
    RED  the_machine_lines_are_built_as_text | gateQueue(st.gate_queue, st.machine, st.at) -> gateQueue(st.gate_queue, null, | ['assert "gate 7" in said, "the pool"'] E   AssertionError: the pool
    RED  closing_a_deploys_drawer_returns_to_its_card | open.deploy ? document.querySelector(`[data-d -> open.deploy ? null | ['assert _run_page(drive, st) == [True, True, "291-open-three"]'] E   AssertionError: assert [True, True, None] == [Tr
    exit0 the_deploy_drawer_is_built_by_h | (page fixed only) ->  | [] []
    RED  the_deploy_drawer_is_built_by_h | if (open && open.deploy) paintDeploy(); ->  | ['assert d["said"] in opened["head"] and "its deploy moved" in moved["head"]'] E   assert ('291-open-three\'s deploy stopped (exit 77): {"run": "./admin.sh
    RED  the_deploy_drawer_is_built_by_h | else if (b && b.dataset.deploy) openDeploy(b. ->  | ['assert {k: opened[k] for k in ("shown", "files", "raw", "title", "at")} == {'] E   AssertionError: {'shown': False, 'files': False, 'raw': True, 't
    RED  the_deploy_drawer_is_built_by_h | No open deploy for ${open.deploy} now. -> The deployed cleared it. | ['assert _text(gone["doc"]) == "No open deploy for 291-open-three now."'] E   AssertionError: assert 'The deployed cleared it.' == '
    [This command modified 1 file you've previously read: tests/test_board.py. Call Read before editing.]

### Call 22

Command:
    cat > /tmp/g521.py <<'PY'
    p='tests/test_board.py'
    s=open(p,encoding='utf-8').read()
    def sub(a,b):
        global s
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    sub('''            "reload_error": None, "changes": list(changes), "autopilot": None, "gate_queue": [], "machine": None,
                "instructions": [], "register": None, "seed_drafts": [], "deploys": [], **more}''','''            "reload_error": None, "changes": list(changes), "autopilot": None, "gate_queue": [],
                "machine": None, "instructions": [], "register": None, "seed_drafts": [],
                "deploys": [], **more}''')
    sub('''        [[svg]] = [e["kids"] for e in empty]
    ''','''        assert _text(empty) == "" and not _classed(col, "cards")
            [[svg]] = [e["kids"] for e in empty]
    ''')
    i=s.index('        [[svg]] = [e["kids"]'); j=s.index('        assert _text(empty) == "" and not _classed(col, "cards")\n',i)
    k='        assert _text(empty) == "" and not _classed(col, "cards")\n'
    s=s[:j]+s[j+len(k):]
    sub('''    assert _text(_classed(designing, "count")) == "2"\n''','')
    sub('''    [seed, change] = _classed(designing, "cards")[0]["kids"]
    ''','''    assert _text(_classed(designing, "count")) == "2"
        [seed, change] = _classed(designing, "cards")[0]["kids"]
    ''')
    sub("# A test that runs the page's script under node (`_run_cards()`) is marked so.","# A test that runs the page's script under node (`_run_page()`) is marked so.")
    open(p,'w',encoding='utf-8',newline="\n").write(s)
    p='tests/test_board_browser.py'
    s=open(p,encoding='utf-8').read()
    sub('''"""The board, driven in a real browser: what `tests/test_board.py` can only read in the page's
    source. The drawer's''','''"""The board, driven in a real browser: what `tests/test_board.py`'s stand-in DOM, which lays
    nothing out and moves no focus by itself, can't show. The drawer's''')
    open(p,'w',encoding='utf-8',newline="\n").write(s)
    m=open('/tmp/m521.py').read()
    m=m.replace("for t,a,b,fix in M:","for t,a,b,fix in [x for x in M if x[0] in ('test_an_empty_column_says_so','test_the_count_opens_the_seeds_view_and_drafts_lead_designing')]:")
    open('/tmp/m521b.py','w').write(m)
    PY
    python3 /tmp/g521.py; uv run --quiet --group dev ruff format tests/test_board.py tests/test_board_browser.py; uv run --quiet --group dev ruff check .; python3 /tmp/m521b.py; git status --short; git diff --stat -- scripts; uv run --quiet --group dev pytest -q tests/test_board.py -n 4 -rx --durations=0 2>&1 | grep -E "passed|XFAIL|call .*(attention_band_leads|tab_cycles|render_key|rebuild_puts|live_regions|empty_column|markdown_file|raw_toggle|wont_reload|subtitle_names|deploy_card_is|deploy_drawer_is|closing_a|border_shows|count_opens|machine_lines|long_duration)"; git diff tests/test_board.py | sed -n 1,60p >/dev/null; sed -n 1,30p templates/notes.md
Exit: 0
Output:
    0.06s call     tests/test_board.py::test_tab_cycles_the_open_drawer_and_escape_closes_it
    0.06s call     tests/test_board.py::test_tab_never_goes_to_a_hidden_raw_toggle
    0.05s call     tests/test_board.py::test_the_attention_band_leads_the_flow_in_the_dom
    0.05s call     tests/test_board.py::test_the_count_opens_the_seeds_view_and_drafts_lead_designing
    0.05s call     tests/test_board.py::test_the_machine_lines_are_built_as_text
    0.05s call     tests/test_board.py::test_an_empty_column_says_so
    0.05s call     tests/test_board.py::test_the_subtitle_names_no_base_branch
    0.05s call     tests/test_board.py::test_closing_a_deploys_drawer_returns_to_its_card
    0.05s call     tests/test_board.py::test_the_deploy_drawer_is_built_by_h
    0.05s call     tests/test_board.py::test_the_border_shows_only_while_autopilot_runs
    0.05s call     tests/test_board.py::test_a_long_duration_reads_in_days
    XFAIL tests/test_board.py::test_the_deploy_drawer_is_built_by_h - paintDeploy() writes to #d-needs, which the page no longer has, and throws
    623 passed, 87 skipped, 1 xfailed in 32.93s
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.
    [This command modified 1 file you've previously read: tests/test_board.py. Call Read before editing.]

### Call 23

Command:
    cat > /tmp/w521.py <<'PY'
    p='tests/test_board_browser.py'
    s=open(p,encoding='utf-8').read()
    a=s.index('"""The board, driven'); b=s.index('Playwright is a\n')
    s=s[:a]+'''"""The board, driven in a real browser: what `tests/test_board.py`'s stand-in DOM, which lays
    nothing out and moves no focus by itself, can't show. The drawer's keyboard behaviour; a card's one
    row and the drawer's Yours section, where a stop's and a card's problems are listed (457), a stop
    early's reasons folded (283) and a fold the person opened kept open across a poll (260); and the
    register's seeds view (287 R9). Each runs against `scripts/board.html` as `board.py` serves it
    (read against both by 339). '''+s[b:]
    open(p,'w',encoding='utf-8',newline="\n").write(s)
    PY
    python3 /tmp/w521.py; git diff tests/test_board_browser.py
    cat > /tmp/probe521.py <<'PY'
    import sys; sys.path.insert(0,'tests')
    import test_board as t
    d=t.DEPLOYS["stopped"]
    print(t._run_page("""
     await served(input.a);
     let threw=null; try { $("board").querySelector("[data-deploy]").click(); } catch(e) { threw=String(e); }
     const out=[threw,$("drawer").hidden];
     await served(input.b); out.push($("status").textContent, $("col-ready").textContent);
     await served(input.b); out.push($("status").textContent, $("col-ready").textContent);
     return out;""",{"a":t._state(deploys=[d]),"b":t._state(t._card("008","ready"),deploys=[d])}))
    PY
    uv run --quiet --group dev python /tmp/probe521.py
    grep -n "def cmd_vet\|\"vet\"" scripts/sdlc.py | head -3
Exit: 75
Output:
    521-board-page-tests-under-node: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 24

Command:
    git diff --stat; ls /tmp/w521.py /tmp/probe521.py
Exit: 1
Output:
     tests/test_board.py         | 923 ++++++++++++++++++++++++++++++++------------
     tests/test_board_browser.py |   4 +-
     2 files changed, 674 insertions(+), 253 deletions(-)
    ls: /tmp/probe521.py: No such file or directory
    ls: /tmp/w521.py: No such file or directory

### Call 25

Command:
    cat > /tmp/w521.py <<'PY'
    p='tests/test_board_browser.py'
    s=open(p,encoding='utf-8').read()
    a=s.index('"""The board, driven'); b=s.index('Playwright is a\n')
    s=s[:a]+'''"""The board, driven in a real browser: what `tests/test_board.py`'s stand-in DOM, which lays
    nothing out and moves no focus by itself, can't show. The drawer's keyboard behaviour; a card's one
    row and the drawer's Yours section, where a stop's and a card's problems are listed (457), a stop
    early's reasons folded (283) and a fold the person opened kept open across a poll (260); and the
    register's seeds view (287 R9). Each runs against `scripts/board.html` as `board.py` serves it
    (read against both by 339). '''+s[b:]
    open(p,'w',encoding='utf-8',newline="\n").write(s)
    PY
    python3 /tmp/w521.py; git diff tests/test_board_browser.py
    cat > /tmp/probe521.py <<'PY'
    import sys; sys.path.insert(0,'tests')
    import test_board as t
    d=t.DEPLOYS["stopped"]
    print(t._run_page("""
     await served(input.a);
     let threw=null; try { $("board").querySelector("[data-deploy]").click(); } catch(e) { threw=String(e); }
     const out=[threw,$("drawer").hidden];
     await served(input.b); out.push($("status").textContent, $("col-ready").textContent);
     await served(input.b); out.push($("status").textContent, $("col-ready").textContent);
     return out;""",{"a":t._state(deploys=[d]),"b":t._state(t._card("008","ready"),deploys=[d])}))
    PY
    uv run --quiet --group dev python /tmp/probe521.py
Exit: 0
Output:
    diff --git a/tests/test_board_browser.py b/tests/test_board_browser.py
    index 73c2f22c..0a10635b 100644
    --- a/tests/test_board_browser.py
    +++ b/tests/test_board_browser.py
    @@ -1,8 +1,9 @@
    -"""The board, driven in a real browser: what `tests/test_board.py` can only read in the page's
    -source. The drawer's keyboard behaviour; a card's one row and the drawer's Yours section, where a
    -stop's and a card's problems are listed (457), a stop early's reasons folded (283) and a fold the
    -person opened kept open across a poll (260); and the register's seeds view (287 R9). Each runs
    -against `scripts/board.html` as `board.py` serves it (read against both by 339). Playwright is a
    +"""The board, driven in a real browser: what `tests/test_board.py`'s stand-in DOM, which lays
    +nothing out and moves no focus by itself, can't show. The drawer's keyboard behaviour; a card's one
    +row and the drawer's Yours section, where a stop's and a card's problems are listed (457), a stop
    +early's reasons folded (283) and a fold the person opened kept open across a poll (260); and the
    +register's seeds view (287 R9). Each runs against `scripts/board.html` as `board.py` serves it
    +(read against both by 339). Playwright is a
     `dev`-group dependency of this repo alone; no plugin script declares or imports it. Without the
     library or its Chromium the test skips, saying which, so
     `./check.sh` stays green on a machine that has neither (docs/CONTRIBUTING.md, *The gate*)."""
    ["TypeError: Cannot read properties of null (reading 'replaceChildren')", True, "the board isn't answering: is `sdlc.py board` still running?", 'Readybuilt and checked, not committed', 'live', 'Readybuilt and checked, not committed']

### Call 26

Command:
    cat > .sdlc/work/521-board-page-tests-under-node/notes.md <<'MD'
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

    - [ ] Clicking a deploy card on the board opens nothing, and the board then misses a change. `paintDeploy()` in `scripts/board.html` writes to `$("d-needs")`, which 457 renamed `d-yours` in the markup, so it throws. `openDeploy()` has set `open` by then, so the next poll whose state changed throws in `render()` after it stored the new key: the status line says the board isn't answering, and the poll after says `live` over columns that never took the change. Fix: `$("d-needs")` → `$("d-yours")`, and take the `xfail` off `test_the_deploy_drawer_is_built_by_h`, which passes with that one edit. This change's constraint keeps the page as it is.

    ## The harness

    `_run_page()` runs the page's whole script over one stand-in DOM (`_FAKE_DOM`), grown from the
    page's own static markup, so an id the markup lacks is `null` there as in a browser.
    `_run_cards()`, `_render_markdown()` and `_drawer()` call it, so no test cuts a function or section
    out of the script by regex to run it. The Approach said a loader of a named list of functions; the
    whole script needs no list, and runs the click and key listeners too.

    None of the 15 had to stay a text check for want of a browser: focus is run as the page sets it,
    and Tab moving real focus is already `test_board_browser.py`'s. A test that also held a contract on
    the CSS or the static markup keeps that part under its old name, still `portable`, and its
    behaviour is the node test beside it.

    ## The 15 tests and their mutations

    Each mutation is one edit to `scripts/board.html`, made in a scratch copy of the tree, never here.
    Each turned its test red on the assertion that reads the behaviour, but the one marked *throws*.

    | Test in 514's table | Runs in | Mutations seen red |
    | --- | --- | --- |
    | `test_needs_you_and_stalled_lead_at_every_width` | `test_the_attention_band_leads_the_flow_in_the_dom` | Stalled's cards before Needs you's; `columnOrder()` returns `COLUMNS` |
    | `test_the_open_drawer_keeps_tab_inside_it` | `test_tab_cycles_the_open_drawer_and_escape_closes_it` | the Tab-at-the-end branch deleted; the outside-the-drawer branch off; the Escape branch deleted |
    | `test_a_rebuild_puts_focus_back` | itself | `if (held && !open)` → `if (false)`; → `if (held)`; a local `open` in `render()` (*throws*, as 107 found) |
    | `test_aria_live_sits_on_the_status_line_alone` | `test_the_live_regions_change_only_when_their_words_do` | `say()` sets the text every poll; the time goes to `#status`; a failed copy says `Copied` |
    | `test_an_empty_column_says_so` | itself | the icon → `"—"` |
    | `test_only_a_markdown_file_is_rendered` | `test_a_markdown_file_is_rendered_and_every_other_shown_as_it_is` | `/\.md$/i` → `/\.md/i`; `md && !raw` → `md` |
    | `test_the_focus_trap_skips_a_hidden_node` | `test_tab_never_goes_to_a_hidden_raw_toggle` | the `[hidden]` filter deleted |
    | `test_a_board_that_wont_reload_says_so_on_the_page` | itself | `say(line.text, line.stale)` → `say(line.text, false)` |
    | `test_the_subtitle_names_no_base_branch` | itself | `st.trunk` added to the subtitle; a shipped change counted |
    | `test_a_running_deploy_card_is_in_landing` | itself | no running deploy in Landing; every deploy in the band |
    | `test_the_deploy_drawer_is_built_by_h` | itself (`xfail`, above), and `test_closing_a_deploys_drawer_returns_to_its_card` | with `d-needs` fixed: the poll's repaint deleted; the card's click deleted; the gone line reworded. Closing: the deploy's `back` → `null` |
    | `test_the_render_key_holds_what_is_shown` (part) | itself | `deploys` out of the key; `shownAs` out of it |
    | `test_the_band_shows_only_from_state_autopilot` (part) | `test_the_border_shows_only_while_autopilot_runs` | `Boolean(a && a.running)` → `Boolean(a)` |
    | `test_the_seeds_view_and_seed_cards_are_built_from_the_state` (part) | `test_the_count_opens_the_seeds_view_and_drafts_lead_designing` | no seeds in Designing; the button's click deleted |
    | `test_the_machine_lines_are_built_as_text` (part) | itself | `render()` gives `gateQueue()` no pool |
    MD
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    438 files already formatted

### Call 27

Command:
    git diff tests/test_board.py | grep "^-" | grep -c "def test_"; git diff tests/test_board.py | grep "^-def test_"; grep -n "re.search(r.*function \|def _rule" tests/test_board.py; rm -f /tmp/*521*.py
Exit: 0
Output:
    0
    6171:def _rule(css: str, selector: str) -> str:
    6603:def _rule(css: str, selector: str) -> str:
    6826:    builder = re.search(r"^function svgEl\(tag, attrs, \.\.\.children\) \{.*?^\}$", script,
    6833:        r"\bsvgEl\(", re.search(r"^function icon\(name, label\) \{.*?^\}$", script,

### Call 28

Command:
    uv run --quiet --group dev pytest -q tests/test_board.py -n 4 -rx
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .....s...s.sssss.s.s.ss.s.....s......................................... [ 10%]
    ............ss.s...............s......s...s...........s.s.s.....s....... [ 20%]
    ........s..s.s.sss.s.s..s.s.....s....ssss...................s.s......s.s [ 30%]
    ..............s.sssssssssss.ssss....ss.............s.sss....ss.......s.s [ 40%]
    sss.s..s..s..s.s.s..s.ss..s.s.....s......s.............................. [ 50%]
    ........................................................................ [ 60%]
    .............................sss........................................ [ 70%]
    ........................................................................ [ 81%]
    ........................................................................ [ 91%]
    ...............x...............................................          [100%]
    =========================== short test summary info ============================
    XFAIL tests/test_board.py::test_the_deploy_drawer_is_built_by_h - paintDeploy() writes to #d-needs, which the page no longer has, and throws
    623 passed, 87 skipped, 1 xfailed in 32.18s

### Call 29

Command:
    uv run --quiet --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 30

Command:
    uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    438 files already formatted

### Call 31

Command:
    git diff --exit-code --stat -- scripts .github docs AGENTS.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 32

Command:
    uv run --quiet --group dev pytest -q tests/test_nothing_local.py tests/test_suite_shape.py tests/test_comment_health.py tests/test_windows.py -n 4
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 21%]
    ........................................................................ [ 42%]
    ........................................................................ [ 64%]
    ........................................................................ [ 85%]
    ...............................................                          [100%]
    335 passed in 4.88s

### Call 33

Command:
    ! git grep -n "_CARDS_DOM\|_DRAWER_RUN\|can only read in the page" -- tests docs AGENTS.md README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 34

Command:
    git status --short
Exit: 0
Output:
     M tests/test_board.py
     M tests/test_board_browser.py
    ?? .sdlc/work/521-board-page-tests-under-node/

