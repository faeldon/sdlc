---
id: 450
slug: board-redesign
kind: spec
created: 2026-12-18
updated: 2026-12-18
---

# 450 — Board redesign: header, machine strip, attention band and collapsible cards · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Assumptions, each checked in this checkout's code. The page is `scripts/board.html`, served whole by `scripts/board.py`'s `route()` under a CSP of `default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'; img-src 'self' data:`. `/state.json` already carries `trunk`, `repo_id`, and each card's `waits_on`, `held`, `held_approves` and `column`, plus `machine` and `gate_queue`. `next_up()` gives each idea and bug row in `register.groups[].items` a `group` of `ready` or `decide` (`sdlc.py`, `READY_RULES`). Nit rows get no `group`, but `READY_RULES` holds `nits`. On a factory card, `card_reading()` replaces `findings` with a list of open finding lines `{id, by, text}`, and `needs_of()` reads that list (`sdlc.py` "read finding"). On a card built by hand, `findings` is the dict of counts by disposition. Change 449 (the CPU load) is open and adds `load`, `cores` and `stalled` to `machine.reading`, read by `machineLine()`. The browser tests run in CI with Chromium (`.github/workflows/check.yml`) and skip locally without it.

1. R1. Each factory card in `/state.json` gets a `run` field: `{started, ended, elapsed}`.
   - `started` is the earliest `started` among `runs/costs.jsonl`'s timed rows (`factory_records.timed_rows()`). With none, it is `builder_started()`.
   - `ended` is set only at `test`, `shipped` or `dropped` when there is a decision. It is the latest `ended` of an `approver` row that began before the run's first landing step (`land_sinces()` of `runs/land-times.jsonl`). This is the mark close's `_lead_marks()` takes as `ready`.
   - `elapsed` is whole seconds from `started` to `ended`, or to the state's `at` while `ended` is null.
   - `run` is null on a card built by hand, and on a factory card with neither source.
   - The reader is a new `factory_records.run_span()`. It reads no clock, and `board.py` computes `elapsed`.
   - Check: a new `tests/test_board.py` test writes costs rows, land times and a decision, then asserts each case: no rows, rows only, decided, decided with a landing approver row after the landing began (that row is excluded), and a card built by hand. It fails if any field differs.
2. R2. Every card gets a `file_notes` field mapping a path in its `files` to `{note, tone}`. `tone` is `pass`, `changes`, `stop` or null. `files` keeps its shape, a sorted list of path strings. Notes by file kind:
   - A review reply under `reviews/round-<n>/` or `reviews/land-<n>/`: its `VERDICT:` word (`PASS`, `CHANGES <count>`, or `UNRUN` for a reply the `runs/unrun` note lists). A reply with no verdict gets the note `no verdict` and tone `stop`.
   - `verified.md`: `kept <k> · dropped <d>`.
   - `decision.md`: its `DECISION:` word. `READY` is `pass` and `ESCALATE` is `stop`.
   - `decisions.md`: `<n> open` while any open line is left (pending, assumed, look or finding). Otherwise no note.
   - A gate or acceptance record (`build/round-<n>.gate.md`, `build/land-<n>.gate.md`, `build/gate.md`, `build/land-accept.md`): its attempts' verdicts joined by `→` (`FAIL→PASS`), with the tone of the last attempt. This applies only while the records ledger vouches for the file (`vouched_in()`). Otherwise the note is `unvouched` and the tone `stop`.
   - `notes.md`: `<n> undone`, from the card's `undone`.
   - `findings.md`: its count by disposition, from what the card already read.
   - Any other file gets no entry.

   The run-record notes come from a new `factory_records.file_notes()`, which reuses the module's own parsers (`opening()`, `VERDICT_RE`, `CHANGE_RE`, `KEPT_RE`, `DROPPED_RE`, `DECISION_RE`, `gate_attempts()`, `reading()`). The notes for `notes.md` and `findings.md` are `board.py`'s. A `tests/test_board.py` test builds one folder holding each kind and asserts the whole map. A `tests/test_modules.py` test checks that the gate paths `file_notes()` matches are the ones `factory.py`'s `gate_path()`, `land_gate_path()`, `HAND_GATE` and `LAND_ACCEPT` build.
3. R3. `register()` gives each nit row `group: "ready"`, as `status` counts nits under `READY_RULES`. It changes no other field and leaves the rows in `next_up()`'s order. Check: a `tests/test_board.py` test asserts that the rows' ids, in order, equal `next_up()['all']`'s, that every nit row is `ready`, and that `next_up()`'s own rows are not mutated.
4. R4. A factory card whose `findings` is a list renders as `<n> open finding(s)`. A card built by hand keeps `findings <n> <disposition>, …`. Neither ever prints `[object Object]`. Check: a `tests/test_board.py` node test runs the page's `card()` over a fake DOM, as the drawer tests do, with each shape. It fails on `[object Object]` or a missing count.
5. R5. **Header**, in order:
   - The Seeds button (`#seeds`, still a `type="button"` in `<header>`) is first. It shows `Seeds` and its count, and its accessible name is `<n> open seed(s)`.
   - Next is the repo name, small, above `#totals`, which reads `<n> open · base <trunk>`, or `<n> open` with no trunk. Then the live dot and `#status`.
   - On the right, a link per state in the order Needs you, Stalled, Planned, Designing, Building, Ready, Landing. Each shows the label and the count of cards in that column (seed drafts count under Designing, as the column does) and goes to `#col-<key>`.
   - Then the collapse-all switch and the theme switch.
   - The state links are built from `COLUMNS`, never from a new `{ key: "…", label:` literal, and none takes a column key as a bare class.

   Check: a `tests/test_board_browser.py` test reads the header's children in order, each state link's text and `href`, and the Seeds button's accessible name (`4 open seeds` on the fixture). The existing source tests on `COLUMNS` (`tests/test_board.py`, the column-key class rule and the exact column list) and `tests/test_feature_map.py` pass unchanged.
6. R6. **Attention band and flow.** At every width, `#board` holds, in DOM order:
   - the band: `section.col.needs-you`, then `section.col.stalled`, side by side on a desktop and stacked when narrow;
   - a divider reading `Workflow · <n> in flow`, where `<n>` counts the cards and seed drafts in the five flow columns;
   - the five flow columns (Planned, Designing, Building, Ready, Landing), in one row of five on a desktop.

   Every column is a `section.col` with `id="col-<key>"`, which keeps `.col` on the page for the UI reviewers' screenshots. Check: a `tests/test_board_browser.py` test asserts the seven sections' `aria-label`s in that order at 1280px and at 600px, and the divider's text. `test_needs_you_comes_first_at_phone_width_and_nowhere_else` is replaced by a source test that Needs you and Stalled lead `columnOrder()` with no width test, and that no CSS `order:` is used.
7. R7. **Machine strip.** `#gate-queue` is one row whenever `st.machine` is present. Each part is built by `h()`:
   - **Slots, memory and CPU** (`machineLine(m)`, kept under that name so change 449's edit has one place to land): a meter of `m.slots` cells. Each cell is filled by the kind holding it (`by_kind`), with a class that is not a column key. Beside it, `<used> of <slots> slots`, the kinds, `slots by measured fit <f>, by fixed weight <w>`, and the memory words as today. When `reading.load` and `reading.cores` are both finite numbers, it adds `cpu <load to one decimal>/<cores>`, and `, stalled` when `reading.stalled` is true. Otherwise it shows no `cpu` text and no stand-in figure.
   - **Gate queue:** one row per ticket: place, change, kind, cause (`CAUSE_WORDS`) and waited. The weight, level and dependents go in the row's `title`.
   - **Waiting on others:** one row per card with a non-empty `waits_on` or a `held`: `<id> waits on <ids>`, then `depends_on`, or `held` when held. Its next step goes in the `title`. The section is absent when no card waits.

   Check: a `tests/test_board.py` node test runs `machineLine()` and `gateQueue()` on stand-in states with and without `load` and `cores`. It asserts `cpu 11.7/10` in the first and no `cpu` in the second, and checks the queue row's text and title. A `tests/test_board_browser.py` test on the fixture finds a Waiting on others row for the fixture's wait (R15). The existing `#gate-queue` and `.machine-wait` browser assertions pass, with their wording updated only where this requirement changes it.
8. R8. **Cards.**
   - A card's top row is its id, mode and badges, followed by a collapse chevron. The chevron is a `button` outside the card's own `button`, both inside the card's wrapper, with `aria-expanded` and an `aria-label` naming the change.
   - The rest of the card, in order: the title; the round label (`B<n> of <limit>`, `landing L<n>`) before the step track; the bar and its timing line; `plan: <n> of <m> files touched`; the review rounds as verdict chips labelled `B<n>`; the machine-wait box; the needs or stalled box; and a footer.
   - The footer holds `next:` with the command, the run's clock (`dur(run.elapsed)`, absent when `run` is null) and `money(cost)`.
   - A collapsed card shows one line: a pill, then the clock and the cost. The pill is the first of these the card has: its needs, its live step, its first badge.
   - Cards render expanded on a fresh page. The collapse-all switch sets every card's state. A card's chevron overrides it for that card until the switch next changes, which clears every override.

   Check: a `tests/test_board_browser.py` test checks all of these on the fixture:
   - the fresh page has no collapsed card;
   - collapse-all collapses every card to one line;
   - one chevron expands that card alone;
   - expand-all clears the override;
   - clicking a chevron never opens the drawer.

   The existing browser tests (the drawer's focus, the stops' and folds' red lines, early stops, the seeds, the machine wait) pass with their selectors unchanged.
9. R9. **Theme.**
   - With nothing stored, the page follows `prefers-color-scheme`.
   - The icon-only switch (a text glyph, `aria-label` and `aria-pressed`) sets `data-theme="light"` or `"dark"` on the root element and stores that word, as a plain string, under `localStorage`'s `sdlc-board-theme`.
   - A reload keeps the choice.
   - A `localStorage` that throws leaves the system's choice in place, with no error.

   No theme is set through `style`. Check: a `tests/test_board_browser.py` test emulates a light scheme, toggles to dark, reloads, and asserts the attribute and the computed `--bg`. The existing `tests/test_board.py` assertion that `style` appears only in the bar's width passes unchanged.
10. R10. **Seeds drawer.**
    - The register opens in `#drawer` from the left: the drawer gets a class that places it on the left, and the same `#drawer` keeps the dialog role, focus trap and Escape.
    - It shows filter pills (`button`s with `aria-pressed`): All, Ready to build (rows whose `group` is `ready`) and Needs a decision (`decide`). A theme with no row under the filter is hidden. The chosen filter holds across polls.
    - Next up is boxed with its command and a Copy button (`navigator.clipboard.writeText`). On a failed copy the button says so in its text.
    - Then each theme's rows (id, kind pill, title, facts, command) and its `as one change:` command. Then, under All only, one section of the waiting seeds.

    Check: a `tests/test_board_browser.py` test on the fixture opens the register, asserts the drawer sits on the left, counts the rows under each pill against `register.groups`' groups, and asserts the waiting section shows under All alone. The existing seeds browser test passes, with the button's text assertion moved to its accessible name (R5).
11. R11. **Change drawer.** Its head shows:
    - id, mode, the decision as the card shows it, `T<tier>`, stage, the number of rounds, the clock and the cost;
    - `#d-title` with the title;
    - the needs line with `next:`'s command.

    The file list groups `files` as follows. Each button keeps `data-path` and `aria-current`, and carries its note's word as text and a dot that is `aria-hidden`.
    - documents: top-level files;
    - build: `build/round-*`;
    - the newest review round, `reviews/round-<max>/`;
    - earlier rounds, behind one `button` with `aria-expanded`, folded by default;
    - landing: `reviews/land-*` and `build/land-*`;
    - runs: `runs/*`.

    The selected file renders as today. Check: a `tests/test_board_browser.py` test opens 014 (two review rounds) and asserts the group headings, that round 1's files are hidden until the fold's button is pressed, and that a review file's button text holds its verdict. `test_the_drawer_holds_focus_and_returns_it_to_its_card` passes unchanged.
12. R12. **The page's standing rules still hold.** It builds every node with `h()` or `textContent` and loads nothing external. `#status` is its one `aria-live` element. There is exactly one `JSON.stringify` repaint key. The round labels are `B<n>` and `L<n>`, with no `R${`. `STEP_WORDS` has every state, and the bar is `aria-hidden`. `COLUMNS` keeps its seven entries, labels and `who` strings, word for word. `#autopilot`, `#instructions`, `#board`, `#drawer`, `#d-raw`, `#d-doc` and `#d-pane` keep their markup. Check: the existing source tests in `tests/test_board.py` that pin each of these pass. Where this spec changes a pinned string (R5's Seeds text and `#totals`, R6's column order, R7's strip text), the test is edited to the new string in the same change, and no other pinned test is edited.
13. R13. **Bands keep their place.** The order under the header is the autopilot band (`#autopilot`, with `body.autopilot`'s border), then the Machine strip (`#gate-queue`), then the instructions band (`#instructions`), then `#board`. Check: a `tests/test_board.py` source test asserts that order in the static markup.
14. R14. **Nothing core decides changes.** `column()`, `needs_of()`, `seen_stage()`, `stalled_of()`, `status`, `status --json` and `next_up()` are unchanged. The board still writes nothing, binds `127.0.0.1`, serves its four GET routes and checks `Host`. Check: the existing `tests/test_stalled.py`, the status tests and `tests/test_board.py`'s route, method and host tests pass unedited. A new `tests/test_board.py` assertion that `status --json`'s changes carry neither `run` nor `file_notes` fails if the new fields leak into it.
15. R15. **Fixture.** `tests/fixtures/board/` gains:
    - a stalled factory change at `build` (`runs/owed.md` owed to the supervisor, its `AT:` long past `STALL_MINUTES`, with no busy lock);
    - a change whose `depends_on` names an open fixture change;
    - a held change at `plan` (`runs/held.md`);
    - a filled `plan.md` with a `## Files to change` on a building Tier 2 factory change;
    - a round gate record that failed and then passed, vouched by `build.sh` as the hand gate's is.

    Check: `test_the_board_fixture_shows_every_card_state` asserts `stalled` among the columns, a card with a non-empty `waits_on`, a card with `held`, a card with `progress.plan`, a `file_notes` entry `FAIL→PASS`, one `PASS`, one `CHANGES <n>`, and a factory card with a non-null `run`.
16. R16. **Docs.**
    - `docs/REFERENCE.md` no longer calls Needs you the board's last column. It names the attention band, the Machine strip, the collapse and theme switches, the seeds drawer's filters, and the change drawer's grouped files with their notes.
    - `plugins/factory/MACHINE.md` and `plugins/factory/README.md` describe the strip as R7 builds it, not as the old one-line quote.
    - `docs/FEATURES.md`'s board section names the band and the strip.

    Check: a `## Board docs` section in the change's `checks.md`, one `sh` block of `grep` and `! grep` lines that exits 0 while all of this holds.

## Design

**Server (`board.py`, `factory_records.py`).** `state()` and the shapes of its existing fields are unchanged. The design adds:

- **`factory_records.run_span(folder, stage, decided)`** returns `{"started", "ended"}` as stamps, or None. It reads `COSTS` and `LAND_TIMES` through `timed_rows()` and `land_sinces()`, and falls back to `builder_started()`. It lives in `factory_records.py` because it names two run records, and `test_no_factory_record_is_named_outside_its_reader` refuses them anywhere else. `_entry()` calls it inside `read()`, so a failure becomes a `problems` line, and sets `entry["run"] = {..., "elapsed": round((ended or now) - started)}`. The page's `shownAs()` already maps any key named `elapsed` through `dur()`, so the repaint key changes once a shown minute does, as the step track's does today. No new repaint path is needed.
- **`factory_records.file_notes(folder, files, ledger)`** returns `{path: {"note", "tone"}}` for the run records. It matches review replies by their directory (`reviews/round-<n>/`, `reviews/land-<n>/`) and gate records by a regex of the four shapes, checked against `factory.py`'s path builders (R2's pin). It reads each file through the module's existing parsers, and vouches gate records with `vouched_in()`, given the ledger path `_entry()` already computes, now for both modes. `_entry()` adds the notes it already has (`notes.md` from `undone`, `findings.md` from the disposition counts) and stores `entry["file_notes"]`.
- **`register()`** copies each row of `found["all"]` and adds `group: "ready"` to a nit row. It never reorders.

**Page (`board.html`).** It stays one file with no external assets. Fonts are system stacks, and icons are text glyphs (`☰`, `▾`/`▸`, `☾`/`☀`), with each glyph's meaning in an `aria-label`.

- **Layout.** The static markup is the header, `#autopilot`, `#gate-queue` (the Machine strip), `#instructions`, `#board`, the scrim and `#drawer`. `columnOrder()` returns `[needs-you, stalled]`, then the five flow keys in `COLUMNS` order, at every width. `render()` builds a `div.attention` holding the first two sections, a `div.divider`, and a `div.flow` holding the five. `NARROW` stays only if some built DOM still depends on it. Otherwise it leaves the repaint key, which stays the one `JSON.stringify` (R12's test is edited to the new array).
- **Header.** The state links are built by mapping `columnOrder()`. Their counts come from `st.changes[].column` plus the seed drafts. They use the class `state-link` with `data-col`, never a column key as a class. The header is rebuilt inside the same key check as the board.
- **Collapse.** The page keeps a module-level `collapsedAll` (stored under `localStorage`'s `sdlc-board-collapsed:<repo_id>` as `"1"` or `"0"`) and an in-memory `Map` of overrides by change. `render()` builds every card whole and then applies the state, setting `hidden` on the parts a collapsed card leaves out and showing its one-line summary. The toggles apply the state to the existing nodes without a rebuild, so focus and open folds stay put. Changing the global switch clears the map.
- **Theme.** CSS variables sit on `:root`, under `@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {…} }`, and under `:root[data-theme="dark"]`. The script reads and writes one plain string. Every `localStorage` call sits in a `try`.
- **Machine strip.** `gateQueue(q, m)` returns the strip's three parts. `machineLine(m)` builds the meter and its words. A `waitingRows(changes)` helper builds the third part from `waits_on`, `held` and `next`, each read only from the card. The meter's cells are spans with a kind class (`k-gate`, `k-agent`, …), so it sets no widths and no `style`.
- **Cards.** `card(c)` keeps its pinned pieces: `const needs = …`, the `needs you:` line before `next:`, the `answered` badge, the gate badges, `rebasing`, `machineWait()`, `roundRow()` and `progressRow()`. It returns a `.card-wrap` holding the card's `button`, the chevron, and any folds. The stalled box stays a `.needs` line. No other new element in a card is drawn in `--stop`, so the red-lines browser test holds. The findings meta branches on `Array.isArray(c.findings)` (R4).
- **Drawers.** One `#drawer` serves both. `openSeeds()` adds `.left` and `openDrawer()` removes it. The seeds view keeps `seedsView(reg)` and `seedRow(r, next)`, with filter state in a module-level variable that `paintSeeds()` reads on each poll. The change drawer's head gets a `#d-meta` line. `#d-files` is filled by group, with `h5` headings and file buttons. The earlier-rounds fold is a `button` (so the focus trap's `FOCUSABLE` covers it) that toggles `hidden` on its list.

**Edge cases.** A card with no `run` shows no clock and never `0s`. A reading with no `load` shows no `cpu`. With `slots` of 0, the meter is empty and the text reads `0 of 0 slots`. With an empty register, the drawer says `no open seeds` under every pill. For a hand-built change, the drawer omits decision and rounds.

## Contracts touched

- **The board writes nothing, binds `127.0.0.1` alone and serves its four GET routes** (AGENTS.md, *The board*). The new fields are reads. `localStorage` and the clipboard are the browser's, written on the person's click (the clipboard) or toggle (`localStorage`), never into the repo or the git common dir. R14's tests stay green.
- **Every node is built with `textContent`, never from a string of HTML.** Every new node is made by `h()`, and the glyphs are text. The source test refusing `innerHTML` and its kin is unchanged.
- **`column()`, `needs_of()`, `seen_stage()`, `stalled_of()` and `status` are unchanged.** Stalled is still the server's column key. Only `columnOrder()` moves it on the page. `needs_of()` keeps reading `findings` as the list. The page alone handles both shapes (R4) rather than the server renaming a field core reads.
- **Core never imports `factory.py` or `holding.py`, and core's copies of a run's records live in `factory_records.py`, pinned.** `run_span()` and `file_notes()` are new readers in that module, reached by `board.py` as `sdlc.factory_records`. They are not copies of a factory function, so R2's pin of the gate paths is their tie to `factory.py`. The "Waiting on others" section shows only `depends_on` and holds. The overlap measure stays in `holding.py`.
- **The register is one `next_up()` call, never ranked again.** R3 adds one field to copied rows and keeps their order.
- **`status --json`'s shape is read by autopilot and the seed path.** It is not touched (R14).
- **The UI reviewers' `[ui] shoot` waits for `.col`, read from the base branch.** Every column stays a `section.col` (R6).
- No invariant needs to change.

## Alternatives rejected

- **Make `files` a list of `{path, note, group}`.** The markdown renderer's link check (`ctx.files.includes()`), the drawer's first-file pick and several tests read `files` as strings. A separate `file_notes` map adds and breaks nothing.
- **Derive every note in the page.** Review verdicts are already on the card, but land reviews, gate attempts and vouching are not. Doing it in Python keeps one rule, testable without a browser, beside the parsers it reuses.
- **End the clock at `decision.md`'s mtime, or at the handback to `stage: test`.** An mtime moves with a checkout or a rebase, and `stage:` carries no time. The approver's costs row is what close's `Sdlc-Lead` reads as `ready`, so the card and the trailer agree.
- **A clock from `opened:` for a change built by hand.** That clock is the change's lead time, not a run, and the card has no run to time. See the questions.
- **Inline SVG through a `createElementNS` builder.** It is a second builder to keep safe for a few icons. Text glyphs carry the same meaning with an `aria-label`.
- **A second drawer element for the register.** One `#drawer` keeps one focus trap, one Escape, one focus return and the pinned markup.
- **Store per-card overrides, or the theme, as JSON.** That would be a second `JSON.stringify`, and the repaint test pins one. Plain strings suffice.
- **Show the overlap rows** (`overlap · not held`). They need every open change's diff and `holding.py`, which core may not import. This is out of scope in the intent.
- **The subtraction: drop the Stalled column into Needs you, or let the server send the layout.** Both would move a decision core shares with `status` into the page's concerns, or the reverse. The redesign only moves where the page shows what `column()` already decides.

## Verification

- `./check.sh` is green. It covers ruff, the formatter, the whole suite with the R1–R15 tests, and `claude plugin validate --strict`. The browser tests run there when Chromium is installed (`uv run --group dev playwright install --only-shell chromium`) and in CI's job, which installs it. Locally without Chromium they report as skipped, never passed.
- `uv run --group dev pytest tests/test_board.py tests/test_board_browser.py tests/test_modules.py tests/test_stalled.py tests/test_feature_map.py -q` passes, with no browser test skipped on a machine with Chromium.
- `sh -c "$(sed -n '/^## Board docs/,/^## /p' checks.md | sed -n '/^```sh/,/^```/p' | sed '1d;$d')"` exits 0, or `/sdlc:ship` and the landing's `accept` rerun the section.
- The person's checks, which no requirement rests on:
  - The factory's `ui` and `ux` passes read the fixture's screenshots (`[ui] shoot`, waiting for `.col`). They should show the attention band with a stalled card, the strip with a Waiting on others row, a card with `plan:` and the clock, and both drawers.
  - Serve the fixture (`tests/fixtures/board/serve.sh`) and look at it in light and dark, collapsed and expanded, at desktop and phone width. Check the seeds drawer's three pills, Copy, and the change drawer's folded rounds. Record what it showed in `notes.md`.
  - Once change 449 is on the base, the strip shows `cpu <load>/<cores>`. Whichever of 448, 449 and this change lands second carries the other's `board.html` lines over.

