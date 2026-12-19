# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 19e49494-0a27-4b93-83bc-1ffe4d29249c
Task: build

### Call 1

Command:
    ls .sdlc/work/457-one-action-row-and-drawer-head/ && cat .sdlc/work/457-one-action-row-and-drawer-head/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Computing the row in the page from `needs` and `answered`.** That is what `card()` does today, and it is how the card and the drawer drifted apart. It also keeps the state logic where only node or Chromium can test it.
    - **Making the row its own button.** A button can't sit inside the card's button (450 R8). A second focusable node beside the card, like the chevron, would add a tab stop to every waiting card. Click delegation on `data-yours`, with the You
    - **Only removing the four lines (the subtraction).** The intent weighs this in its *Adds or removes*: the person still needs the command, and the happy-path or detour reading exists nowhere. Removing the lines alone would leave the command
    - **Shortening the `next:` line instead.** The command is read rarely and copied when it is. A copy button in the drawer serves that, and a shorter line still says the card's need in a second place.
    - **Reading earlier `decision-<n>.md` files, so a READY after a restart counts as a detour.** That is a new reading of a run's records, which the intent's constraints rule out. The badge says how this decision reached Ready.
    - **Letting the collapsed pill echo the row's words.** The row stays visible when collapsed, so the pill would say the need twice.
    - **Retiring 456's `unbuilt_row`/`unbuilt_hover` fields.** `yours()` reads them and 456's tests pin them. Retiring them would gain no reader.

    ## Verification

    - `uv run --group dev pytest -q tests/test_board.py -n auto --dist worksteal`. Healthy: all pass, with the new tests (`test_the_row_shows_only_while_the_card_waits_on_you`, `test_each_state_has_its_row`, `test_two_needs_keep_the_first_state
    - `uv run --group dev pytest -q -m browser tests/test_board_browser.py`, after `uv run --group dev playwright install --only-shell chromium` if it isn't there. Healthy: every browser test passes (the rewritten fold, collapse and drawer test
    - `./check.sh`. Healthy: ruff, the format check, the whole suite and `claude plugin validate --strict` all green, `sdlc.py drift` silent (no `defaults/` or `guide/` edit).
    - `uv run --quiet --script scripts/sdlc.py accept 457` runs `checks.md`'s `## Docs name the action row`. Healthy: exit 0.
    - The person's: run `sdlc.py board` on a repo with a waiting card of each kind and compare against the design canvas "Board redesign from the review". Look at the row's colour per column, the icons, the wrap of long words, the badge at the

    ?? .sdlc/work/457-one-action-row-and-drawer-head/
    7ab5f3ff Close 456-answers-built-before-landing
    6b74a86a Answers are built before landing, and the landing never edits code
    d09130b2 File 2026-12-19-16

### Call 2

Command:
    wc -l scripts/board.py scripts/board.html tests/test_board.py tests/test_board_browser.py && ls .sdlc/work/457-one-action-row-and-drawer-head/runs && cat .sdlc/work/457-one-action-row-and-drawer-head/runs/* 2>/dev/null | head -50; echo SDLC_CPUS=$SDLC_CPUS; which node
Exit: 0
Output:
    R1. `board.py` gains `yours(entry)`, a pure function that reads only fields `_entry()` has already set and opens no file. `_entry()` calls it once, after `next` and `column`, and stores the result as the card's `yours` field. `yours` is Non

    R2. The row's state is the first rule below that holds. Its icon and words come from that rule:

      - **Stopped landing** (`land_stop` set): icon `stop`. Words: `Landing stopped at <after> · fix it, then land again`, with `a step` when the record names none.
      - **Open escalation** (`stage: test`, decision `ESCALATE`, and `needs` holds an escalation need: `decide`, `confirm`, `reconsider`, `acknowledge`, `gate it green` or `read the escalation`): icon `flag`. Words: `Escalated · ` followed by t
      - **Answers not built** (`unbuilt_row` set and `needs` holds `build answers …`): icon `wrench`. Words: `UNBUILT_ROW`, `Answers not built · build it first`.
      - **Answered escalation** (column `ready` and `answered`): icon `flag-check`. Words: `Escalated, answered · land it`.
      - **Approved** (column `ready`, mode `factory`, decision `READY`): icon `check`. Words: `Approved · land it`.
      - **Stalled** (column `stalled`): no icon. Words: `Stalled at <step> since <HH:MM> UTC`, from `stalled`.
      - **Ready by hand** (column `ready`, mode `manual`): no icon. Words: `Ready · ship it`.
      - **Any other need** (column `needs-you`): no icon. Words: `needs_of()`'s needs joined by ` · `, with every `fix:` need counted as one `fix its N problems`, put first.

      A parametrised test covers each state from dict fixtures, including the 456 fixtures `_unbuilt_ready` and `_escalated` read through `_cards(repo)`. It fails if a state's icon or words differ: `test_each_state_has_its_row`.

    R3. When a card has needs the row's words don't cover (two needs at once), the row keeps the first state in R2's order. It adds ` · N more`, where N counts the `needs_of()` entries its words don't name. Example: an escalation with `decide D

    SDLC_CPUS=1
    <home>/.nvm/versions/node/v20.0.0/bin/node

### Call 3

Command:
    grep -n "^def \|^[A-Z_]* = \|unbuilt\|land_stop\|\"stalled\"\|\[\"next\"\]\|\"column\"\]" scripts/board.py | head -150
Exit: 0
Output:
    763:def _progress(
    858:def _typical(
    872:def _spec_progress(entry: dict, folder: Path, now: float) -> dict | None:
    903:def _mend_progress(entry: dict, mend: dict, now: float) -> dict:
    927:def _land_progress(
    989:def typical_times(home: Path, trunk: str | None) -> dict:
    1025:def history_samples(
    1070:def step_samples(
    1121:def next_action(entry: dict) -> str:
    1218:        return entry["stopped"]["next"]
    1235:    if stage == "test" and entry.get("unbuilt"):
    1279:def file_at(root: Path, change: str, rel: str) -> Path | None:
    1297:def route(root: Path, path: str, notice: str | None = None) -> tuple[int, bytes, str]:
    1319:_FRESH = itertools.count()
    1322:def _signature() -> tuple | None:
    1331:def _load_pair():
    1388:def _handler(root: Path, port: int) -> type[BaseHTTPRequestHandler]:
    1428:def serve(root: Path, port: int) -> ThreadingHTTPServer:
    1437:def _board_on(port: int) -> dict | None:
    1448:def cmd_board(root: Path, port: int) -> int:

### Call 4

Command:
    sed -n 185,290p scripts/board.py && sed -n 440,700p scripts/board.py
Exit: 0
Output:
    # The card's row for answers the build doesn't follow (456 R6), and its hover, one line an answer.
    UNBUILT_ROW = "Answers not built · build it first"


    def unbuilt_row(entry: dict) -> dict:
        """`unbuilt_row`, the row's text, and `unbuilt_hover`, `D<n> (<source>): <question>` for each
        answer, at `test` while `unbuilt` (`factory_records.unbuilt()`) names any; None and [] else."""
        found = (entry.get("unbuilt") or []) if entry.get("stage") == "test" else []
        return {
            "unbuilt_row": UNBUILT_ROW if found else None,
            "unbuilt_hover": [f"{u['id']} ({u['source']}): {u['question']}" for u in found],
        }


    def _plan_named(text: str) -> list[str]:
        """The paths `plan.md`'s `## Files to change` names: each list item's first backtick-quoted
        span, else its first word, less a trailing `:`, `,` or ` (new)`; only one holding a `/` or a
        `.` and no `<`, so a prompt, a line of prose or an item's wrapped line names nothing."""
        named = []
        for line in sdlc._section(sdlc._body_of(text), "Files to change").splitlines():

### Call 5

Command:
    sed -n 1,77p scripts/board.py && sed -n 145,185p scripts/board.py && sed -n 1115,1280p scripts/board.py
Exit: 0
Output:
        if step := sdlc.held_step(entry):
            # A change held until what it waits on lands (291): the wait, then the factory's build.
            return step
        if stage == "plan" and tier == 2 and entry.get("upgraded"):
            # A run upgraded to Tier 2 (401): its spec-writer drafts the spec, asked in its build.
            return (
                "its factory run drafts the spec: follow it in the session running "
                f"/sdlc-factory:build {entry['id']} (rerun it if that session ended)"
            )
        if stage == "plan":
            return "/sdlc:spec" if tier == 2 else "plan mode, then build it"
        if stage == "design":
            return "plan mode, then build it"
        if stage == "build":
            return "build it, then /sdlc:ship"
        return "/sdlc:ship"


    def file_at(root: Path, change: str, rel: str) -> Path | None:
        """The file `rel` of the folder of change `change`, one the board shows, or None: a path that

### Call 6

Command:
    grep -n "^def needs_of\|^def column\|^def answered\|^def stalled_of\|^def decide_step\|^COLUMNS\|^ESCALATION" scripts/sdlc.py
Exit: 0
Output:
    7559:def needs_of(rec: dict) -> list[str]:
    7654:def stalled_of(rec: dict) -> dict | None:
    7712:def decide_step(rec: dict) -> str | None:
    7723:def answered(rec: dict) -> bool:
    7740:def column(entry: dict) -> str:

### Call 7

Command:
    n=$(grep -n "^def needs_of" scripts/sdlc.py | cut -d: -f1) && sed -n "$n,$((n+150))p" scripts/sdlc.py
Exit: 0
Output:
            if number and number not in found:
                found.append(number)
        return found


    def held_step(rec: dict) -> str | None:
        """A held change's next step (291), at `plan` or `design`, from `held` and `waits_on`:
        `waits on <ids> to land, then /sdlc-factory:build NNN` while anything does, else the build;
        None for a change not held. With `held_approves` (303 R9), a hold whose yes approved the run:
        `waits on <ids> to land, then builds on its approved run`, then `/sdlc-factory:build NNN
        starts its approved run, with no question`. `status` and the board both name it."""
        if not rec.get("held") or rec.get("stage") not in ("plan", "design"):
            return None
        build = f"/sdlc-factory:build {rec['id']}"
        waits = rec.get("waits_on")
        if rec.get("held_approves"):
            if waits:
                return f"waits on {', '.join(waits)} to land, then builds on its approved run"
            return f"{build} starts its approved run, with no question"
        return f"waits on {', '.join(waits)} to land, then {build}" if waits else build

### Call 8

Command:
    sed -n 7712,7800p scripts/sdlc.py
Exit: 75
Output:
    457-one-action-row-and-drawer-head: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 9

Command:
    grep -n "^def \|^needs_node\|^[A-Z_]* = " tests/test_board.py | head -400 | awk -F: '{print $1": "$2}' | grep -n "" | awk 'NR<=400' | cut -c1-140 | grep -i "run_cards\|needs_node\|_cards\b\|def _cards\|_unbuilt\|_escalated\|status_json\|needs_card\|decision_pill\|card_names\|unbuilt\|_card(\|def _factory\|def _repo\|def _change\|fixture\|^.*: def _" | head -80
Exit: 0
Output:
    259:4459: def _seed_folder(
    260:4475: def _drafts(root
    264:4582: def test_a_held_card_names_its_wait_then_the_build(repo) -> None
    268:4686: def _pool_of(root
    274:4809: def _machine_line(machine
    280:4963: def _epoch(text
    281:4967: def _cost_row(role
    285:5113: def test_status_json_carries_no_board_fields(repo, capsys) -> None
    287:5131: def _run_cards(call
    294:5282: def _intent_with(folder
    296:5311: def _gate_file(folder
    308:5577: def _rule(css
    313:5647: def _labels(tree) -> list[str]
    314:5651: def _part(tree, cls
    319:5751: def _track(names
    323:5867: def test_no_card_shows_the_decision_pill() -> None
    329:5955: def _luminance(colour
    330:5961: def _contrast(a
    332:5989: def _vouch(repo
    333:5997: def _unbuilt_ready(repo

### Call 10

Command:
    sed -n 1,200p tests/test_board.py
Exit: 75
Output:
    457-one-action-row-and-drawer-head: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 11

Command:
    grep -nE 'needs you: |"next: |next: "|escalated: answered|d-needs|decisionWord|drawerMeta|pill-needs|class: "flag"|\.flag|details\.fold|class: "needs"|unbuilt_hover|fix its|function card' tests/*.py | grep -v "^tests/test_board_browser.py" | cut -c1-220
Exit: 0
Output:
    tests/test_board.py:3035:    needs = re.findall(r"^\s+(\d{3}  .*?|needs you: .*)$", tail, re.M)
    tests/test_board.py:3037:        "004", "needs you: decide D1",
    tests/test_board.py:3038:        "031", "needs you: landing stopped at ship",
    tests/test_board.py:3039:        "030", "needs you: landing stopped at close",
    tests/test_board.py:3906:    assert card["needs"] == ["stopped: fix its cause and rerun"]
    tests/test_board.py:4803:    card = re.search(r"function card\(c\) \{(.*?)\n\}", script, re.S).group(1)
    tests/test_board.py:5262:    assert rows[0]["attrs"]["title"] == "next: waits on 005", rows[0]["attrs"]
    tests/test_board.py:5880:    card = re.search(r"function card\(c\) \{(.*?)\n\}", script, re.S).group(1)
    tests/test_board.py:5881:    assert "decisionWord" not in card
    tests/test_board.py:5882:    meta = re.search(r"function drawerMeta\(c\) \{(.*?)\n\}", script, re.S).group(1)
    tests/test_board.py:5883:    assert "decisionWord(c)" in meta
    tests/test_board.py:6056:    assert card["unbuilt_hover"] == ["D1 (code round 1): page at 50"]
    tests/test_board.py:6068:    assert (card["unbuilt_row"], card["unbuilt_hover"], card["column"]) == (None, [], "ready")
    tests/test_modules.py:1864:        return ("pattern", value.pattern, value.flags)
    tests/test_next_up.py:688:STOP_NEXT = "fix its cause, then /sdlc-factory:build 001, or ship it by hand with /sdlc:ship 001"
    tests/test_sdlc.py:2991:        ("rerun", "stopped: fix its cause and rerun"),
    tests/test_sdlc.py:3039:    assert sdlc.needs_of(used_up) == ["stopped: fix its cause and rerun"]
    tests/test_sdlc.py:3064:    assert sdlc.needs_of(rec) == ["stopped: fix its cause and rerun", "decide D3", "decide D1"]
    tests/test_sdlc.py:3771:         ["stopped: fix its cause and rerun", "read finding D6"]),
    tests/test_train.py:5361:         "fix its deploy and run it by hand"),

### Call 12

Command:
    sed -n 456,480p tests/test_board.py; echo ----; sed -n 2930,2950p tests/test_board.py; echo ----; sed -n 4790,4830p tests/test_board.py; echo; grep -n "def test_" tests/test_board.py | sed -n '1,400p' | grep -iE "card|drawer|fold|stall|pill|dur|copy|collapse|escalat|answered|row" 
Exit: 0
Output:
    4974:def test_a_factory_card_times_its_run(repo) -> None:
    5163:def test_a_cards_findings_never_print_an_object() -> None:
    5291:def test_a_card_says_when_it_was_opened(repo) -> None:
    5323:def test_card_reading_reads_each_rounds_gate_and_the_landing_rounds(repo) -> None:
    5372:def test_a_cards_size_reads_its_records(repo) -> None:
    5434:def test_a_waiting_card_says_how_long_it_has_waited(repo) -> None:
    5485:def test_a_card_times_its_step_by_its_depth(repo) -> None:
    5528:def test_a_strip_row_never_breaks_a_word() -> None:
    5538:def test_a_waiting_row_ends_with_its_wait() -> None:
    5555:def test_a_waiting_row_says_why_in_plain_words() -> None:
    5584:def test_a_cards_state_is_its_stripe_alone() -> None:
    5658:def test_a_cards_size_line_spells_out_each_icon() -> None:
    5689:def test_a_cards_foot_says_opened_run_cost_and_quiet() -> None:
    5763:def test_a_cards_rounds_are_one_block_of_rows() -> None:
    5827:def test_the_drawer_shows_a_rounds_table() -> None:
    5867:def test_no_card_shows_the_decision_pill() -> None:
    5905:def test_a_seed_row_leads_with_its_kind() -> None:
    5922:def test_every_ready_row_has_one_copy_button() -> None:
    6009:def test_unbuilt_answers_send_a_ready_and_an_escalate_to_needs_you(
    6049:def test_the_card_names_its_unbuilt_answers(repo) -> None:

### Call 13

Command:
    ls tests/fixtures/board/changes/ && ls ~/<dir>/Caches/ms-playwright 2>/dev/null; grep -n "browser" pyproject.toml
Exit: 0
Output:
    010-draft-archive
    011-draft-preview
    012-draft-publish
    013-draft-rename
    014-draft-notify
    015-draft-filters
    016-draft-folders
    017-draft-sort
    018-draft-undo
    gates
    inbox.md
    seed-entry.md
    seed-intent.md
    chromium_headless_shell-1259
    chromium_headless_shell-1260
    chromium-1259
    chromium-1260
    ffmpeg-1013
    13:# Playwright, which drives the board in a browser (tests/test_board_browser.py): test dependencies
    40:  "browser: drives a page in Chromium through Playwright; skips when the browser isn't installed",

### Call 14

Command:
    grep -nE 'needs you:|next:|escalated: answered|problems fold|fold|drawer' docs/REFERENCE.md | cut -c1-260; echo ----; grep -nE '^\| *`?(card|drawer)|card`|drawer`' docs/FEATURES.md | cut -c1-400
Exit: 0
Output:
    1386:  the counter, the folders in `.sdlc/work/` and the open change worktrees, claimed under a lock
    1395:`command`) numbers them from the counter. An issue whose number a local folder already holds is
    1402:nothing needs `gh`. Only Tier 1 and 2 changes reach one: Tier 0 has no folder and no issue.
    1412:  `landed` and reads it back before it removes the folder. The issue stays open until the change is
    1423:- **`command`**: the repo's own command (`archive.command`) archives the folder at close. It has no
    1446:repo (its folder, remotes, branches, changes, entries, git user, config values), is cut to a
    1454:- **`none`**: nothing is mirrored, and the folder still goes: history has it.
    1728:folder; so a change the factory built and the person shipped by hand is `factory`. Each of
    1748:else `process` when every path it touched, past the change folders and the register, is under
    1862:the change folders, `retros/` and `reports/`, all on the base branch; with no `setup.json` it is
    2054:only in part), never folded into a class. Each gate kind gains `core_seconds`, its attempts'
    2097:`hand_record` when it touches a record (a change folder or the register, a retrospective's report,
    2169:`.sdlc/reports/harness-<YYYY-MM-DD>.json` in the main checkout, under the folder's own `*`
    2329:own (`runs/<agent>.sessions` in the change's folder; its permission mode is `.sdlc/factory.toml`'s
    2570:Each heavy step with a change folder (a round's or a landing's gate, a landing's build, `check`,
    2585:change with no `runs/` folder gets none (a `check` on a change built by hand leaves it as it was), and where the
    2652:it, so a commit the change made before its folder is counted. A `Close` commit from before the
    ----
    174:- **`card`**: one change in its column, its state its left stripe: its size, next command, what it needs, and when it was opened. Specified: `scripts/board.py`. Depends on: `change`.
    176:- **`drawer`**: the panel a card opens, showing every file in the change's folder, grouped, each with a note read from it. Specified: `scripts/board.html`. Depends on: `card`.

### Call 15

Command:
    grep -nE 'COLUMNS|d-links|issue"|"issue|d-meta|openDrawer|#d-' tests/test_board.py tests/test_board_browser.py | cut -c1-200; grep -rn "next_action\|follows the card" scripts/board.py | head; grep -n "card's \`needs you:\`" scripts/*.py
Exit: 75
Output:
    457-one-action-row-and-drawer-head: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 16

Command:
    grep -nE 'COLUMNS|d-links|d-meta|openDrawer|#d-' tests/test_board.py tests/test_board_browser.py | cut -c1-200
Exit: 0
Output:
    tests/test_board.py:1384:    assert "columnOrder().slice(ATTENTION.length).map(" in script and "COLUMNS.map(" not in script
    tests/test_board_browser.py:296:    assert "Drafts lose their title on save" in page.locator("#d-doc p").first.inner_text()
    tests/test_board_browser.py:297:    assert 'After: "Reopen saved drafts"' in page.locator("#d-doc").inner_text()
    tests/test_board_browser.py:356:HEADS = """() => [...document.querySelectorAll('#d-files h5, #d-files .fold-files')]
    tests/test_board_browser.py:585:        got = page.locator("#d-doc .seed-group .seed-row .seed-id").all_inner_texts()
    tests/test_board_browser.py:587:        assert page.locator("#d-doc .seed-waiting").count() == (key == "all"), key
    tests/test_board_browser.py:588:    assert 'After: "Reopen saved drafts"' in page.locator("#d-doc .seed-waiting").inner_text()
    tests/test_board_browser.py:598:    box = page.locator("#d-doc .next-box")
    tests/test_board_browser.py:623:    button = page.locator("#d-doc .next-box button.copy")
    tests/test_board_browser.py:632:    assert page.locator("#d-live").inner_text() == said
    tests/test_board_browser.py:667:    meta = page.locator("#d-meta").inner_text()
    tests/test_board_browser.py:670:    assert "next:" in page.locator("#d-needs").inner_text()
    tests/test_board_browser.py:673:    early = page.locator('#d-files button[data-path="reviews/round-1/code.md"]')
    tests/test_board_browser.py:675:    fold = page.locator("#d-files .fold-files")
    tests/test_board_browser.py:680:    gate = page.locator('#d-files button[data-path="build/round-1.gate.md"]')
    tests/test_board_browser.py:683:        page.locator("#d-files .tone[aria-hidden='true']").count()
    tests/test_board_browser.py:684:        == page.locator("#d-files button[data-path]").count()

### Call 17

Command:
    grep -n "^def mend_running\|^FACTORY_STOP_NEEDS\|^MENDING_WAYS" scripts/sdlc.py && n=$(grep -n "^def mend_running" scripts/sdlc.py | cut -d: -f1) && sed -n "$n,$((n+20))p" scripts/sdlc.py && n=$(grep -n "^FACTORY_STOP_NEEDS" scripts/sdlc.py | cut -d: -f1) && sed -n "$n,$((n+14))p" scripts/sdlc.py
Exit: 0
Output:
        `now` (a park and the caller's clock, as stamps), `land_stop`, `decision`, `reconsider`,
        `pending`, `assumed`, `ledger_lines`, `reasons`, `looks`, `gate` (the hand gate's record),
        `spec_filled`, `shipping` (`shipping_of()`) and `loop_idle` (a train landing in flight while
        no process holds the train's run lock, `train_run_held()`, 401). The one place the rules
        live, so the board and `status` can't disagree; it reads nothing itself, the clock included.
    FACTORY_STOP_NEEDS = {
        "ship": "review an agent's commit",
        "mend": "rerun to ask an agent again",
        "rerun": "fix its cause and rerun",
        "parked": "free what it waits on and rerun",
        "reask": "rerun to ask an agent afresh",
        "hand": "ship it by hand",
    }


    # The ways whose stop the supervisor answers itself, a mend or a reask, recorded as a `mend` step.
    MENDING_WAYS = ("mend", "reask")


    # Why a step waits for the machine (359 R6, R8), in the words `status` and the board's card say.

### Call 18

Command:
    tail -5 tests/test_board.py && grep -n "^def _write\|^TICKED\|^def _worktree\|^STOP_PROBLEMS" tests/test_board.py
Exit: 0
Output:
        _patched(repo, folder, report="Patched.\n- BUILT: D1: paged at 100\n")
        _write(folder / "decisions.md", "# Decisions\n\n"
               "- [x] D1 (code round 1, default): page at 50 → decided: 100\n")  # fmt: skip
        card = _cards(repo)["052-ready-row"]
        assert (card["unbuilt_row"], card["unbuilt_hover"], card["column"]) == (None, [], "ready")
    73:def _write(path: Path, text: str) -> None:
    196:def _worktree(
    380:STOP_PROBLEMS = [
    2012:TICKED = (

### Call 19

Command:
    cat >> tests/test_board.py <<'EOF'


    # ---------------------------------------------------------------- 457: one row of what it waits on


    def _decided(**fields) -> dict:
        """A card dict as `_entry()` leaves it: `fields` over a factory card at `build`, then its
        needs, answer, unbuilt row, next step, column and row, read by the calls `_entry()` makes, in
        its order."""
        card = {"change": "060-reopen-drafts", "id": "060", "slug": "reopen-drafts", "tier": 2,
                "stage": "build", "mode": "factory", "problems": [], "pending": [], "assumed": [],
                "findings": [], "decision": None, "stopped": None, "land_stop": None,
                "stalled": None, "progress": None, "unbuilt": [], **fields}  # fmt: skip
        card["needs"] = sdlc.needs_of(card)
        card["answered"] = sdlc.answered(card)
        card.update(board.unbuilt_row(card))
        card["next"] = board.next_action(card)
        card["column"] = sdlc.column(card)
        card["yours"] = board.yours(card)
        return card


    LAND_STOP = {"kind": "land", "stopped": True, "after": "gate", "steps": [],
                 "problems": ["the gate was red: `uv run --group dev pytest -q`"]}  # fmt: skip
    UNBUILT = [{"id": "D1", "source": "code round 1", "question": "page at 50"}]
    STALL = {"step": "arbitrate", "round": 2, "since": "2026-12-19T09:05:00Z", "by": None,
             "command": "/sdlc-factory:build 060"}  # fmt: skip
    STOP = {"way": "rerun", "problems": ["round-1 code.md holds no VERDICT"],
            "next": "fix its cause, then /sdlc-factory:build 060"}  # fmt: skip
    MEND = {"role": "builder", "round": 1, "since": "2026-12-19T09:00:00Z",
            "deadline": "2026-12-19T12:00:00Z"}  # fmt: skip

    # One card dict for each state of the row (R2), in R2's order, as `_decided()`'s fields, with the
    # state, icon and words it reads.
    ROW_STATES = [
        ("landing-stopped", {"stage": "test", "decision": "READY", "progress": LAND_STOP,
                             "land_stop": {"after": "gate", "problems": LAND_STOP["problems"]}},
         "stop", "Landing stopped at gate · fix it, then land again"),
        ("landing-stopped", {"stage": "shipped", "decision": "READY",
                             "progress": {**LAND_STOP, "after": None},
                             "land_stop": {"after": None, "problems": []}},
         "stop", "Landing stopped at a step · fix it, then land again"),
        ("escalated", {"stage": "test", "decision": "ESCALATE", "ledger_lines": 3,
                       "pending": [{"id": "D2", "text": "keep drafts?"},
                                   {"id": "D3", "text": "which store?"}],
                       "assumed": [{"id": "D4"}, {"id": "D5"}]},
         "flag", "Escalated · answer D2, D3 · confirm 2 defaults"),
        ("escalated", {"stage": "test", "decision": "ESCALATE"},
         "flag", "Escalated · read the escalation"),
        ("unbuilt", {"stage": "test", "decision": "READY", "unbuilt": UNBUILT},
         "wrench", "Answers not built · build it first"),
        ("answered", {"stage": "test", "decision": "ESCALATE", "ledger_lines": 2},
         "flag-check", "Escalated, answered · land it"),
        ("approved", {"stage": "test", "decision": "READY", "assumed": [{"id": "D2"}]},
         "check", "Approved · land it"),
        ("stalled", {"stalled": STALL}, None, "Stalled at arbitrate since 09:05 UTC"),
        ("ready-by-hand", {"mode": "manual", "seen": "ready"}, None, "Ready · ship it"),
        ("other", {"mode": "manual", "stage": "plan", "spec_filled": True}, None, "approve its spec"),
        ("other", {"stopped": STOP, "problems": ["intent.md couldn't be read: x",
                                                 "notes.md couldn't be read: y"]},
         None, "fix its 2 problems · stopped: fix its cause and rerun"),
        ("other", {"problems": ["intent.md couldn't be read: x"]}, None, "fix its 1 problem"),
    ]  # fmt: skip


    @pytest.mark.portable
    def test_the_row_shows_only_while_the_card_waits_on_you() -> None:
        """457 R1: a card has a row (`yours`) in Needs you, Stalled and Ready, with every key it holds,
        and none in Planned, Designing, Building (a mend under way and a running patch round among
        them) or Landing."""
        quiet = {
            "planned": [{"mode": "manual", "stage": "plan", "tier": 1}],
            "designing": [{"mode": "manual", "stage": "design"}],
            "building": [
                {},
                {"stopped": {**STOP, "way": "mend"}, "mending": MEND, "now": "2026-12-19T10:00:00Z"},
                {"stage": "test", "decision": "READY", "unbuilt": UNBUILT,
                 "patch": {"state": "running", "round": 1}},
            ],
            "landing": [{"stage": "shipped"}, {"stage": "test", "decision": "READY",
                                               "in_flight": True}],
        }  # fmt: skip
        for column, cards in quiet.items():
            for fields in cards:
                card = _decided(**fields)
                assert card["column"] == column, (column, fields, card["column"])
                assert card["yours"] is None, (column, fields, card["yours"])
        for _, fields, _, _ in ROW_STATES:
            card = _decided(**fields)
            assert card["column"] in ("needs-you", "stalled", "ready"), (fields, card["column"])
            assert set(card["yours"]) == {
                "state", "icon", "words", "path", "why", "detail", "problems", "command",
            }, card["yours"]  # fmt: skip


    @pytest.mark.portable
    @pytest.mark.parametrize("state,fields,icon,words", ROW_STATES)
    def test_each_state_has_its_row(state, fields, icon, words) -> None:
        """457 R2: the row's state is the first of R2's rules that holds, with its icon and words."""
        got = _decided(**fields)["yours"]
        assert (got["state"], got["icon"], got["words"]) == (state, icon, words), got


    @pytest.mark.portable
    def test_each_state_has_its_row_from_the_runs_files(repo) -> None:
        """457 R2, read through `_cards()`: 456's READY whose answer isn't built is the wrench row;
        an open escalation is the flag row, and once answered the flag-check row."""
        _unbuilt_ready(repo, "053-ready-row")
        esc = _escalated(repo, "054-esc-row", "test", commit=["src/esc.py"])
        _write(esc / "decisions.md", TICKED + "- [ ] D3 (approver, blocking): which store?\n")
        cards = _cards(repo)
        rows = {n: (cards[n]["yours"]["icon"], cards[n]["yours"]["words"])
                for n in ("053-ready-row", "054-esc-row")}  # fmt: skip
        assert rows == {
            "053-ready-row": ("wrench", "Answers not built · build it first"),
            "054-esc-row": ("flag", "Escalated · answer D3"),
        }, rows
        _write(esc / "decisions.md", TICKED)
        row = _cards(repo)["054-esc-row"]["yours"]
        assert (row["icon"], row["words"]) == ("flag-check", "Escalated, answered · land it"), row


    @pytest.mark.portable
    def test_two_needs_keep_the_first_state_and_count_the_rest() -> None:
        """457 R3: needs the row's words don't name are counted as ` · N more`, and `detail` still
        lists every one; the last state's words name every need, so it never counts more."""
        esc = _decided(stage="test", decision="ESCALATE", ledger_lines=2,
                       pending=[{"id": "D2", "text": "keep drafts?"}],
                       reasons=[{"kind": "gate"}],
                       findings=[{"id": "D5", "by": "code round 1", "text": "R4 names no table."}])  # fmt: skip
        assert esc["needs"] == ["decide D2", "gate it green", "read finding D5"], esc["needs"]
        row = esc["yours"]
        assert row["words"] == "Escalated · answer D2 · gate it green · 1 more", row["words"]
        assert {"decide D2", "gate it green", "read finding D5"} <= set(row["detail"]), row["detail"]
        stop = _decided(stage="test", decision="READY", progress=LAND_STOP,
                        land_stop={"after": "gate", "problems": []},
                        problems=["notes.md couldn't be read: x"])  # fmt: skip
        assert stop["yours"]["words"] == "Landing stopped at gate · fix it, then land again · 1 more"
        patch = _decided(stage="test", decision="READY", unbuilt=UNBUILT,
                         patch={"state": "stopped", "round": 1, "why": "the gate was red"})  # fmt: skip
        assert patch["yours"]["words"] == "Answers not built · build it first · 1 more"
        other = _decided(stopped=STOP, pending=[{"id": "D1", "text": "30 or 90 days?"}],
                         findings=[{"id": "D2", "by": "code round 1", "text": "x"}])  # fmt: skip
        assert other["yours"]["words"] == (
            "stopped: fix its cause and rerun · decide D1 · read finding D2"
        ), other["yours"]["words"]


    @pytest.mark.portable
    def test_the_path_badge_reads_the_happy_path_or_a_detour() -> None:
        """457 R4: a factory run at `test` with a decision and no stopped landing reads `straight` for
        a READY, its defaults assumed or a finding open, and `detour` for an ESCALATE, open or
        answered, or an answer not built; none for a stopped landing, a hand-built change, a stop at
        `build` or a stalled card."""
        paths = {
            "straight": [{"stage": "test", "decision": "READY"},
                         {"stage": "test", "decision": "READY", "assumed": [{"id": "D2"}]},
                         {"stage": "test", "decision": "READY",
                          "findings": [{"id": "D5", "by": "code round 1", "text": "x"}]}],
            "detour": [{"stage": "test", "decision": "ESCALATE"},
                       {"stage": "test", "decision": "ESCALATE", "ledger_lines": 2},
                       {"stage": "test", "decision": "READY", "unbuilt": UNBUILT}],
            None: [{"stage": "test", "decision": "READY", "progress": LAND_STOP,
                    "land_stop": {"after": "gate", "problems": []}},
                   {"mode": "manual", "seen": "ready"},
                   {"stopped": STOP},
                   {"stalled": STALL}],
        }  # fmt: skip
        for path, cards in paths.items():
            for fields in cards:
                row = _decided(**fields)["yours"]
                assert row is not None and row["path"] == path, (path, fields, row)


    @pytest.mark.portable
    def test_the_rows_hover_is_one_sentence() -> None:
        """457 R5: each state's hover is one fixed sentence, on one line, ending with a full stop; an
        answer not built moves its per-answer lines to `detail`."""
        whys = {}
        for state, fields, _, _ in ROW_STATES:
            why = _decided(**fields)["yours"]["why"]
            assert "\n" not in why and why.endswith(".") and ". " not in why, why
            assert whys.setdefault(state, why) == why, ("one text a state", state)
        assert len(set(whys.values())) == len(whys), whys
        assert whys["approved"] == (
            "The approver called it READY with nothing escalated and every answer built."
        )
        assert whys["unbuilt"] == "You answered after its build, and those answers aren't built yet."


    @pytest.mark.portable
    def test_yours_carries_the_detail_problems_and_command() -> None:
        """457 R6: `detail` holds every need but the `fix:` ones, each pending decision as `D<n>:
        <text>`, each unbuilt answer's line and a stalled card's `stalled at` line; `problems` the
        card's own, its stop's and a landing track's; `command` its next step, or a stalled card's
        own command."""
        stop = _decided(stopped=STOP, pending=[{"id": "D1", "text": "30 or 90 days?"}],
                        problems=["notes.md couldn't be read: x"])  # fmt: skip
        row = stop["yours"]
        assert row["detail"] == ["stopped: fix its cause and rerun", "decide D1",
                                 "D1: 30 or 90 days?"], row["detail"]  # fmt: skip
        assert row["problems"] == ["notes.md couldn't be read: x", "round-1 code.md holds no VERDICT"]
        assert row["command"] == stop["next"]
        land = _decided(stage="test", decision="READY", progress=LAND_STOP,
                        land_stop={"after": "gate", "problems": LAND_STOP["problems"]})  # fmt: skip
        assert land["yours"]["problems"] == LAND_STOP["problems"]
        assert land["yours"]["detail"] == ["landing stopped at gate"]
        unbuilt = _decided(stage="test", decision="READY", unbuilt=UNBUILT)["yours"]
        assert unbuilt["detail"] == ["build answers D1", "D1 (code round 1): page at 50"]
        stalled = _decided(stalled=STALL)["yours"]
        assert stalled["detail"] == ["stalled at arbitrate since 09:05 UTC"], stalled["detail"]
        assert stalled["command"] == "/sdlc-factory:build 060" and stalled["problems"] == []
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 20

Command:
    uv run --group dev pytest -q tests/test_board.py -k "row_shows_only or each_state_has_its_row or two_needs_keep or path_badge_reads or hover_is_one_sentence or yours_carries" 2>&1 | tail -5
Exit: 0
Output:
    FAILED tests/test_board.py::test_two_needs_keep_the_first_state_and_count_the_rest
    FAILED tests/test_board.py::test_the_path_badge_reads_the_happy_path_or_a_detour
    FAILED tests/test_board.py::test_the_rows_hover_is_one_sentence - AttributeEr...
    FAILED tests/test_board.py::test_yours_carries_the_detail_problems_and_command
    18 failed, 575 deselected in 3.76s

### Call 21

Command:
    uv run --group dev pytest -q tests/test_board.py -k "row_shows_only or each_state_has_its_row or two_needs_keep or path_badge_reads or hover_is_one_sentence or yours_carries" 2>&1 | tail -30
Exit: 0
Output:
    ..................                                                       [100%]
    18 passed, 575 deselected in 0.79s

### Call 22

Command:
    cat >> tests/test_board.py <<'EOF'


    # Each state icon's label, and the path badge's, as the page reads them to assistive tech.
    ROW_ICON_WORDS = {"stop": "landing stopped", "flag": "escalated", "wrench": "answers not built",
                      "flag-check": "escalation answered", "check": "approved"}  # fmt: skip
    PATH_WORDS = {"straight": "happy path", "detour": "detour"}


    def _waiting_cards() -> list[dict]:
        """A page card for each of `ROW_STATES`: `CARD`'s fields under the row's own."""
        return [{**CARD, **_decided(**fields)} for _, fields, _, _ in ROW_STATES]


    @needs_node
    def test_a_card_draws_its_action_row() -> None:
        """457 R8: `card()` draws `c.yours` as one row right under the title, outside the body a
        collapsed card hides: the state's icon, labelled, one words span, the path badge labelled
        `happy path` or `detour`; its class the card's column, its title the hover, `data-yours` the
        change; a card with no row draws none."""
        cards = _waiting_cards()
        got = _run_cards("input.map(card)", [*cards, CARD])
        for card, tree in zip(cards, got, strict=False):
            row = card["yours"]
            button = tree["kids"][0]
            kids = [k["attrs"].get("class") for k in button["kids"]]
            assert kids[:4] == ["card-top", "title", f"yours {card['column']}", "size"], kids
            drawn = button["kids"][2]
            assert drawn["tag"] == "div" and drawn["attrs"]["title"] == row["why"], drawn["attrs"]
            assert drawn["attrs"]["data-yours"] == card["change"]
            assert _text(drawn) == row["words"], (_text(drawn), row["words"])
            want = [ROW_ICON_WORDS[row["icon"]]] if row["icon"] else []
            want += [PATH_WORDS[row["path"]]] if row["path"] else []
            assert _labels(drawn) == want, (row["state"], _labels(drawn))
            words = [k for k in drawn["kids"] if k["attrs"].get("class") == "yours-words"]
            assert len(words) == 1 and _text(words[0]) == row["words"]
        assert not [n for n in _nodes(got[-1]) if "data-yours" in n["attrs"]], "no row, none drawn"
        _, script = _page_parts()
        for name in ("flag", "flag-check", "wrench", "stop", "check", "arrow-straight",
                     "arrow-detour", "github"):  # fmt: skip
            assert re.search(rf'^  "?{re.escape(name)}"?: \[\[', script, re.M), name
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "card_draws_its_action_row or says_what_it_needs_once or decision_pill or labels_a_landing_track" 2>&1 | tail -6
Exit: 75
Output:
    457-one-action-row-and-drawer-head: the machine's slots stayed short for 301s, so the command didn't run

### Call 23

Command:
    grep -c "ROW_ICON_WORDS" tests/test_board.py
Exit: 0
Output:
    0

### Call 24

Command:
    cat >> tests/test_board.py <<'EOF'


    # Each state icon's label, and the path badge's, as the page reads them to assistive tech.
    ROW_ICON_WORDS = {"stop": "landing stopped", "flag": "escalated", "wrench": "answers not built",
                      "flag-check": "escalation answered", "check": "approved"}  # fmt: skip
    PATH_WORDS = {"straight": "happy path", "detour": "detour"}


    def _waiting_cards() -> list[dict]:
        """A page card for each of `ROW_STATES`: `CARD`'s fields under the row's own."""
        return [{**CARD, **_decided(**fields)} for _, fields, _, _ in ROW_STATES]


    @needs_node
    def test_a_card_draws_its_action_row() -> None:
        """457 R8: `card()` draws `c.yours` as one row right under the title, outside the body a
        collapsed card hides: the state's icon, labelled, one words span, the path badge labelled
        `happy path` or `detour`; its class the card's column, its title the hover, `data-yours` the
        change; a card with no row draws none."""
        cards = _waiting_cards()
        got = _run_cards("input.map(card)", [*cards, CARD])
        for card, tree in zip(cards, got, strict=False):
            row = card["yours"]
            button = tree["kids"][0]
            kids = [k["attrs"].get("class") for k in button["kids"]]
            assert kids[:4] == ["card-top", "title", f"yours {card['column']}", "size"], kids
            drawn = button["kids"][2]
            assert drawn["tag"] == "div" and drawn["attrs"]["title"] == row["why"], drawn["attrs"]
            assert drawn["attrs"]["data-yours"] == card["change"]
            assert _text(drawn) == row["words"], (_text(drawn), row["words"])
            want = [ROW_ICON_WORDS[row["icon"]]] if row["icon"] else []
            want += [PATH_WORDS[row["path"]]] if row["path"] else []
            assert _labels(drawn) == want, (row["state"], _labels(drawn))
            words = [k for k in drawn["kids"] if k["attrs"].get("class") == "yours-words"]
            assert len(words) == 1 and _text(words[0]) == row["words"]
        assert not [n for n in _nodes(got[-1]) if "data-yours" in n["attrs"]], "no row, none drawn"
        _, script = _page_parts()
        for name in ("flag", "flag-check", "wrench", "stop", "check", "arrow-straight",
                     "arrow-detour", "github"):  # fmt: skip
            assert re.search(rf'^  "?{re.escape(name)}"?: \[\[', script, re.M), name
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 25

Command:
    uv run --group dev pytest -q tests/test_board.py -k "card_draws_its_action_row or says_what_it_needs_once or decision_pill or labels_a_landing_track" 2>&1 | tail -6
Exit: 0
Output:
    tests/test_board.py:6317: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_a_card_says_what_it_needs_once - AssertionEr...
    FAILED tests/test_board.py::test_no_card_shows_the_decision_pill - assert 'de...
    FAILED tests/test_board.py::test_a_card_draws_its_action_row - AssertionError...
    3 failed, 1 passed, 590 deselected in 3.45s

### Call 26

Command:
    ls tests/fixtures/board/changes/014-draft-notify tests/fixtures/board/changes/006-draft-purge tests/fixtures/board/changes/011-draft-preview
Exit: 0
Output:
    tests/fixtures/board/changes/006-draft-purge:
    build
    intent.md
    runs

    tests/fixtures/board/changes/011-draft-preview:
    build
    findings.md
    intent.md
    reviews
    runs

    tests/fixtures/board/changes/014-draft-notify:
    build
    intent.md
    reviews
    runs

### Call 27

Command:
    uv run --group dev pytest -q tests/test_board.py -k "card_draws_its_action_row or decision_pill or labels_a_landing_track or findings_never_print or size_line_spells or foot_says_opened or icons_are_built" 2>&1 | tail -15
Exit: 0
Output:
    E       assert 'decisionWord' not in '\n"use stri...;\npoll();\n'
    E
    E         'decisionWord' is contained here:
    E           factory ? decisionWord(c) : null;
    E         ?           ++++++++++++
    E             return [
    E               h("span", { class: "num" }, c.id),
    E               h("span", { class: `badge ${c.mode}` }, factory ? "factory" : "by hand"),...
    E
    E         ...Full output truncated (195 lines hidden), use '-vv' to show

    tests/test_board.py:5894: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_no_card_shows_the_decision_pill - assert 'de...
    1 failed, 6 passed, 587 deselected in 0.63s

### Call 28

Command:
    cat >> tests/test_board.py <<'EOF'


    @needs_node
    def test_the_yours_section_holds_the_whole_need() -> None:
        """457 R11: the drawer's Yours section is a `Yours` heading, each of `detail` a line, each
        problem through `problemLine()` (a long command cut, whole as its title), then the command,
        marked as one, with its copy button after it; none for a card with no row."""
        long = "`uv run --group dev pytest -q tests/test_drafts.py -k reopen`"
        stop = {**CARD, **_decided(stopped=STOP, pending=[{"id": "D1", "text": "30 or 90 days?"}],
                                   problems=[f"the gate failed: {long}"])}  # fmt: skip
        got = _run_cards("[yoursSection(input[0]), yoursSection(input[1])]", [stop, CARD])
        assert got[1] is None, "no row, no section"
        section = got[0]
        assert (section["tag"], section["attrs"]["aria-label"]) == ("section", "Yours")
        assert [_text(n) for n in _nodes(section, "h4")] == ["Yours"]
        detail = _part(section, "yours-detail")
        assert [_text(li) for li in detail["kids"]] == stop["yours"]["detail"]
        problems = _part(section, "yours-problems")
        assert len(problems["kids"]) == 2, problems
        [cut] = [n for n in _nodes(problems, "code") if "title" in n["attrs"]]
        assert cut["attrs"]["title"] == long.strip("`") and _text(cut).endswith("…")
        cmd = _part(section, "next cmd")
        assert [k["tag"] for k in cmd["kids"]] == ["code", "button"], "the copy icon after it"
        assert _text(cmd["kids"][0]) == stop["next"]
        assert cmd["kids"][1]["attrs"]["data-copy"] == stop["next"]
        stalled = {**CARD, **_decided(stalled=STALL)}
        cmd = _part(_run_cards("yoursSection(input)", stalled), "next cmd")
        assert cmd["kids"][1]["attrs"]["data-copy"] == "/sdlc-factory:build 060"
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "yours_section_holds" 2>&1 | tail -4
Exit: 0
Output:
    Node.js v20.0.0
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_yours_section_holds_the_whole_need - sub...
    1 failed, 594 deselected in 25.47s

### Call 29

Command:
    head -5 tests/fixtures/board/changes/006-draft-purge/runs/stopped.md
Exit: 0
Output:
    STOPPED: mend
    NEXT: rerun /sdlc-factory:build 006, or /sdlc:ship 006

    A reply lacked its ## Evidence, held answers that disagree, or no answer line the script reads. Rerunning /sdlc-factory:build 006 asks an agent again, once, for the reply in its shape; if that reply still lacks it, a rerun can ask it once m

### Call 30

Command:
    cat >> tests/test_board.py <<'EOF'


    @needs_node
    def test_the_drawer_head_follows_the_card() -> None:
        """457 R13: the drawer's head is the number with two neutral lowercase pills, its mode and its
        column's label; the title; the card's own row, only while it waits on the person; then its
        size line and foot; never the decision word, a tier or stage outside the size line, or a
        round count."""
        waiting = {**CARD, **_decided(stage="test", decision="ESCALATE", ledger_lines=1,
                                      pending=[{"id": "D2", "text": "keep drafts?"}]),
                   "title": "060 — Reopen drafts", "rounds": [ROUND_ONE, {**ROUND_ONE, "round": 2}],
                   "size": {"tier": 2, "requirements": 3, "depth": "light", "model": "opus",
                            "effort": "high"}}  # fmt: skip
        building = {**CARD, "title": "008 — Reopen drafts", "mode": "manual"}
        got = _run_cards("input.map(drawerHead)", [waiting, building])
        meta = [[(n["attrs"].get("class"), _text(n)) for n in g["meta"]] for g in got]
        assert meta == [[("num", "060"), ("d-pill", "factory"), ("d-pill", "needs you")],
                        [("num", "008"), ("d-pill", "by hand"), ("d-pill", "building")]], meta  # fmt: skip
        assert [g["title"] for g in got] == ["Reopen drafts", "Reopen drafts"]
        under = [[n["attrs"].get("class") for n in g["under"]] for g in got]
        assert under == [["yours needs-you", "size", "foot-end"], ["size", "foot-end"]], under
        assert _text(got[0]["under"][0]) == "Escalated · answer D2"
        for g in got:
            said = " ".join(_text(n) for n in [*g["meta"], *g["under"][:-2]]) + g["title"]
            for word in ("ESCALATE", "READY", "stage:", "round"):
                assert word not in said, (word, said)
            assert not re.search(r"\bT\d\b", said), said


    @needs_node
    def test_the_drawer_links_its_github_issue() -> None:
        """457 R14: with `issue` set, the head's link opens it in a new tab, in Raw's style, with the
        GitHub mark, reading `GitHub issue #<n>`, the id as an integer; with none, no link."""
        base = "https://github.com/octo/drafts/issues/"
        cards = [{**CARD, "id": "014", "issue": f"{base}14"},
                 {**CARD, "id": "1205", "issue": f"{base}1205"}, {**CARD, "issue": None}]  # fmt: skip
        got = [g["link"] for g in _run_cards("input.map(drawerHead)", cards)]
        assert got[2] is None, "no issue, no link"
        for link, (n, href) in zip(got, (("14", f"{base}14"), ("1205", f"{base}1205")), strict=False):
            assert link["tag"] == "a" and link["attrs"] == {
                "class": "d-issue", "href": href, "target": "_blank", "rel": "noopener noreferrer",
            }, link["attrs"]  # fmt: skip
            assert _text(link) == f"GitHub issue #{n}" and _labels(link) == ["GitHub"]
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "drawer_head_follows or links_its_github" 2>&1 | tail -4
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_drawer_head_follows_the_card - subproces...
    FAILED tests/test_board.py::test_the_drawer_links_its_github_issue - subproce...
    2 failed, 595 deselected in 2.01s

### Call 31

Command:
    uv run --group dev pytest -q tests/test_board.py -k "drawer_head_follows or links_its_github or yours_section_holds or decision_pill or says_what_it_needs_once or card_draws_its_action_row or aria_live or icons_are_built or open_drawer_keeps_tab or needs_you_and_stalled_lead or render_key or rebuild_puts_focus" 2>&1 | tail -6
Exit: 0
Output:
    E        +    where <built-in method index of str object at 0x7750b4800> = '\n  const meta = [\n    c.open_questions ? `${c.open_questions} open question(s)` : null,\n    c.undone.length ? `${c...ls of ${c.change}` }, "▾");\n  return h("div

    tests/test_board.py:2234: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_a_card_says_what_it_needs_once - AssertionEr...
    1 failed, 11 passed, 585 deselected in 0.53s

### Call 32

Command:
    uv run --group dev pytest -q tests/test_board.py -k "says_what_it_needs_once" 2>&1 | tail -2
Exit: 75
Output:
    457-one-action-row-and-drawer-head: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 33

Command:
    uv run --group dev pytest -q tests/test_board.py -k "says_what_it_needs_once" 2>&1 | tail -2
Exit: 75
Output:
    457-one-action-row-and-drawer-head: the machine's slots stayed short for 301.6s, so the command didn't run

### Call 34

Command:
    grep -n "on the card and as\|next step, on the card\|its card naming\|needs you:\|next:\|escalated: answered" docs/REFERENCE.md docs/FEATURES.md docs/CONTRIBUTING.md README.md plugins/factory/README.md | cut -c1-220
Exit: 0
Output:
    docs/REFERENCE.md:987:line, and under it a `needs you:` line saying what it waits for, or `nothing` when none is. Each
    docs/REFERENCE.md:1031:a step its supervisor owes, with nothing running on it, its card naming the step and
    docs/REFERENCE.md:1195:next step, on the card and as `/sdlc:status`'s `→` line, is `waits on 288, 290 to land, then
    plugins/factory/README.md:141:  answers into `decisions.md` (`→ decided:`), as the supervisor does, and says what's next: decide

### Call 35

Command:
    uv run --group dev pytest -q tests/test_board.py -k "says_what_it_needs_once or long_duration_reads" 2>&1 | tail -4
Exit: 0
Output:
    tests/test_board.py:6413: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_a_long_duration_reads_in_days - AssertionErr...
    1 failed, 1 passed, 596 deselected in 37.39s

### Call 36

Command:
    uv run --group dev pytest -q tests/test_board.py -k "long_duration_reads or foot_says_opened or waiting_row_ends or machine_wait_is_one_line or timed_step_says" 2>&1 | tail -3
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 593 deselected in 25.21s

### Call 37

Command:
    uv run --group dev pytest -q tests/test_board.py 2>&1 | tail -15
Exit: 0
Output:
                for selector in block.split(","):
                    if selector.strip().startswith("@"):
                        continue
                    for compound in re.split(r"[\s>+~]+", selector.strip()):
                        classes = set(re.findall(r"\.([A-Za-z_][\w-]*)", compound))
                        if classes & keys and not classes & {"col", "card"}:
                            clashes.append(selector.strip())
    >       assert not clashes, clashes
    E       AssertionError: ['.yours.needs-you', '.yours.stalled', '.yours.ready']
    E       assert not ['.yours.needs-you', '.yours.stalled', '.yours.ready']

    tests/test_board.py:814: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_no_column_key_is_a_class_the_page_styles_on_its_own
    1 failed, 529 passed, 68 skipped in 97.44s (0:01:37)

### Call 38

Command:
    uv run --group dev pytest -q tests/test_board.py -k "no_column_key_is_a_class" 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 597 deselected in 1.57s

### Call 39

Command:
    uv run --group dev pytest -q -m browser tests/test_board_browser.py 2>&1 | tail -30
Exit: 0
Output:
    ssssssssssssssssssss                                                     [100%]
    20 skipped, 1 deselected in 56.53s

### Call 40

Command:
    uv run --group dev pytest -q -rs -m browser tests/test_board_browser.py -k "groups_its_files" 2>&1 | tail -5
Exit: 0
Output:
    s                                                                        [100%]
    =========================== short test summary info ============================
    SKIPPED [1] tests/test_board_browser.py:712: Chromium isn't installed: uv run --group dev playwright install --only-shell chromium
    1 skipped, 20 deselected in 2.52s

### Call 41

Command:
    uv run --group dev python -c "
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        print(p.chromium.executable_path)
    " 2>&1 | tail -3; uv run --group dev playwright --version
Exit: 0
Output:
    <home>/Library/Caches/ms-playwright/chromium-1255/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing
    Version 1.65.2

### Call 42

Command:
    uv run --group dev playwright install --only-shell chromium 2>&1 | tail -5
Exit: 0
Output:
    |■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■                        |  70% of 100.8 MiB
    |■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■                |  80% of 100.8 MiB
    |■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■        |  90% of 100.8 MiB
    |■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■| 100% of 100.8 MiB
    Chrome Headless Shell 159.0.8154.6 (playwright chromium-headless-shell v1255) downloaded to <home>/Library/Caches/ms-playwright/chromium_headless_shell-1255

### Call 43

Command:
    uv run --group dev pytest -q -rs -m browser tests/test_board_browser.py 2>&1 | tail -40
Exit: 0
Output:
      File "<home>/.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/socketserver.py", line 697, in process_request_thread
        self.finish_request(request, client_address)
      File "<home>/.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/socketserver.py", line 362, in finish_request
        self.RequestHandlerClass(request, client_address, self)
      File "<home>/.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/socketserver.py", line 766, in __init__
        self.handle()
      File "<home>/.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/http/server.py", line 436, in handle
        self.handle_one_request()
      File "<home>/.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/http/server.py", line 424, in handle_one_request
        method()
      File "<path-to-clone>/.claude/worktrees/457-one-action-row-and-drawer-head/scripts/board.py", line 1501, in do_GET
        return self._send(*answer(root, self.path, notice))
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "<path-to-clone>/.claude/worktrees/457-one-action-row-and-drawer-head/scripts/board.py", line 1523, in _send
        self.wfile.write(body)
      File "<home>/.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/socketserver.py", line 845, in write
        self._sock.sendall(b)
    BrokenPipeError: [Errno 32] Broken pipe
    ----------------------------------------
    1 failed, 19 passed, 1 deselected in 97.88s (0:01:37)

### Call 44

Command:
    uv run --group dev pytest -q -rs -m browser tests/test_board_browser.py -k "holds_focus" 2>&1 | tail -3
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 20 deselected in 6.43s

### Call 45

Command:
    uv run --group dev ruff check scripts/board.py tests/test_board.py tests/test_board_browser.py && uv run --group dev ruff format --check scripts/board.py tests/test_board.py tests/test_board_browser.py
Exit: 1
Output:
    672 |     yours = page.locator("#d-yours section.yours-section")
    673 |     assert yours.locator("h4").inner_text().strip().lower() == "yours"
    674 |     assert yours.locator(".next.cmd code").inner_text() == "rerun /sdlc-factory:build 006, or /sdlc:ship 006"
        |                                                                                                     ^^^^^^^^^
    675 |     kids = page.evaluate("() => [...document.getElementById('d-yours').children].map((n) => n.className)")
    676 |     assert kids[0] == "yours-section", kids
        |

    E501 Line too long (106 > 100)
       --> tests/test_board_browser.py:675:101
        |
    673 |     assert yours.locator("h4").inner_text().strip().lower() == "yours"
    674 |     assert yours.locator(".next.cmd code").inner_text() == "rerun /sdlc-factory:build 006, or /sdlc:ship 006"
    675 |     kids = page.evaluate("() => [...document.getElementById('d-yours').children].map((n) => n.className)")
        |                                                                                                     ^^^^^^
    676 |     assert kids[0] == "yours-section", kids
    677 |     page.keyboard.press("Escape")
        |

    Found 5 errors.

### Call 46

Command:
    uv run --group dev ruff check scripts/board.py tests/test_board.py tests/test_board_browser.py && uv run --group dev ruff format --check scripts/board.py tests/test_board.py tests/test_board_browser.py
Exit: 1
Output:
    All checks passed!
    unformatted: File would be reformatted
        --> tests/test_board.py:2955:12
         |
    2954 |     assert board.yours(card)["problems"] == ["red"]
         -     assert board.yours({**card, "progress": {"kind": "build", "problems": ["red"]}})[
         -         "problems"
         -     ] == [], "a build track's are no landing's"
    2955 +     assert (
    2956 +         board.yours({**card, "progress": {"kind": "build", "problems": ["red"]}})["problems"] == []
    2957 +     ), "a build track's are no landing's"
    2958 |
         |

    1 file would be reformatted, 2 files already formatted

### Call 47

Command:
    uv run --group dev ruff format --check scripts/board.py tests/test_board.py tests/test_board_browser.py
Exit: 0
Output:
    3 files already formatted

### Call 48

Command:
    n=$(grep -n "^def cmd_accept" scripts/sdlc.py | cut -d: -f1) && sed -n "$n,$((n+25))p" scripts/sdlc.py
Exit: 0
Output:
        if path is None:
            return 1
        found = acceptance(path)
        checkout = checkout_of(path)
        results = []

        def text(out: str | bytes | None) -> str:
            # A timeout's partial output is bytes even in text mode.
            return out.decode("utf-8", "replace") if isinstance(out, bytes) else out or ""

        for check in found["checks"]:
            # Per check, so one that leaves the tree changed fails alone.
            before = _status_lines(checkout)
            start = datetime.now(UTC)
            try:
                run = subprocess.run(
                    _sh(check["command"]),
                    cwd=checkout,
                    capture_output=True,
                    encoding="utf-8",

### Call 49

Command:
    uv run --quiet --script scripts/sdlc.py accept 457
Exit: 0
Output:
    {
      "change": "457-one-action-row-and-drawer-head",
      "checks": [
        {
          "name": "Docs name the action row",
          "command": "tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'Yours section' &&\n  tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'action row' &&\n  ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'escalated: answered
          "exit": 0,
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 50

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py tests/test_nothing_local.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 38%]
    ........................................................................ [ 76%]
    .............................................                            [100%]
    189 passed in 25.59s

### Call 51

Command:
    uv run --group dev pytest -q tests/test_board.py
Exit: 0
Output:
    ........................................................................ [ 12%]
    .....sss.........ss..................................s.sssssssss..s..... [ 24%]
    ..................s......................................ss.........ss.. [ 36%]
    ...s.........ss..............ss......sssssssss..s................sssss.s [ 48%]
    s..s......sss..s.....sss..s....sss..s...sss..s..sss..s..ss..s..s........ [ 60%]
    ........................................................................ [ 72%]
    ........................................................................ [ 84%]
    ........................................................................ [ 96%]
    ......................                                                   [100%]
    530 passed, 68 skipped in 99.07s (0:01:39)

### Call 52

Command:
    uv run --group dev pytest -q -rs tests/test_board.py 2>&1 | grep SKIPPED | sed -E 's/\[[0-9]+\] tests[^ ]+//' | sort | uniq -c
Exit: 0
Output:
       1 SKIPPED  landing loop idle and landing are two readings of one record
       1 SKIPPED  landing loop idle and spec running are two readings of one record
       1 SKIPPED  landing loop idle and spec waits are two readings of one record
       1 SKIPPED  landing stopped and landing are two readings of one record
       1 SKIPPED  landing stopped and landing loop idle are two readings of one record
       1 SKIPPED  landing stopped and spec running are two readings of one record
       1 SKIPPED  landing stopped and spec waits are two readings of one record
       1 SKIPPED  shipping and shipping asking are two readings of one record
       1 SKIPPED  spec running and spec waits are two readings of one record
       1 SKIPPED  stage missing and acknowledge pending set different stages
       1 SKIPPED  stage missing and approver decided set different stages
       1 SKIPPED  stage missing and closed set different stages
       1 SKIPPED  stage missing and decision pending set different stages
       1 SKIPPED  stage missing and defaults to confirm set different stages
       1 SKIPPED  stage missing and escalation pending set different stages
       1 SKIPPED  stage missing and factory building set different stages
       1 SKIPPED  stage missing and gate owed set different stages
       1 SKIPPED  stage missing and spec running set different stages
       1 SKIPPED  stage missing and spec waits set different stages
       1 SKIPPED  stage missing and upgraded set different stages

### Call 53

Command:
    uv run --group dev pytest -q -rs -m browser tests/test_board_browser.py
Exit: 0
Output:
    ....................                                                     [100%]
    20 passed, 1 deselected in 100.48s (0:01:40)

### Call 54

Command:
    uv run --group dev ruff check scripts/board.py tests/test_board.py tests/test_board_browser.py
Exit: 0
Output:
    All checks passed!

### Call 55

Command:
    git status --short && git diff --stat && git log --oneline -1
Exit: 0
Output:
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M scripts/board.html
     M scripts/board.py
     M tests/test_board.py
     M tests/test_board_browser.py
    ?? .sdlc/work/457-one-action-row-and-drawer-head/
     docs/FEATURES.md            |   4 +-
     docs/REFERENCE.md           |  71 +++++---
     scripts/board.html          | 270 +++++++++++++++++-------------
     scripts/board.py            | 107 +++++++++++-
     tests/test_board.py         | 397 +++++++++++++++++++++++++++++++++++++++++---
     tests/test_board_browser.py | 181 +++++++++++++-------
     6 files changed, 802 insertions(+), 228 deletions(-)
    7ab5f3ff Close 456-answers-built-before-landing

## Run 2

Session: 19e49494-0a27-4b93-83bc-1ffe4d29249c
Task: mend
Replaced: 7302384ec38b3e40

### Call 1

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py tests/test_nothing_local.py
Exit: 0
Output:
    ........................................................................ [ 38%]
    ........................................................................ [ 76%]
    .............................................                            [100%]
    189 passed in 25.69s

## Run 3

Session: 19e49494-0a27-4b93-83bc-1ffe4d29249c
Task: fix

### Call 1

Command:
    grep -nE "FAIL|Error|error|failed|^E " .sdlc/work/457-one-action-row-and-drawer-head/build/round-1.gate.md | head -40; wc -l .sdlc/work/457-one-action-row-and-drawer-head/build/round-1.gate.md
Exit: 75
Output:
    457-one-action-row-and-drawer-head: the machine's slots stayed short for 301.6s, so the command didn't run

### Call 2

Command:
    uv run --group dev pytest -q tests/test_stalled.py
Exit: 0
Output:
    ...................                                                      [100%]
    19 passed in 3.22s

### Call 3

Command:
    uv run --group dev ruff check tests/test_stalled.py && uv run --group dev ruff format --check tests/test_stalled.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted

