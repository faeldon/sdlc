---
id: 455
slug: board-reads-at-a-glance
kind: spec
created: 2026-12-19
updated: 2026-12-19
---

# 455 — The board reads at a glance · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Taken as given, each checked in this checkout:
- The page is `scripts/board.html`: plain JavaScript, no build step, every node made by `h()`.
- The server is `scripts/board.py`, bound to `sdlc.py` as `sdlc` and reading a run's records only through `scripts/factory_records.py`.
- The register's ranking is `next_up()`'s in `scripts/sdlc.py`.
- The page's functions are unit-tested under node over a stand-in DOM (`_run_cards()` in `tests/test_board.py`, `@needs_node`), and in Chromium by `tests/test_board_browser.py`. Each skips, saying why, when node or Chromium is missing.

The requirements are grouped by the seed each one comes from, so a split, if the person wants one, cuts between groups.

**A. Header and Machine strip (2026-12-19-5)**

1. R1. `next_up()` returns `startable`. It counts the ideas and bugs whose state is `ready`, plus the open nits of any cost, leaving out every id in its `taken_ids` (a seed draft's ids, and a nit an open change takes in). It never counts a waiting seed. `themes` and `all` are unchanged. Check: `tests/test_next_up.py::test_startable_leaves_out_taken_and_waiting_seeds`. It fails if any of these is counted: a nit on an open change's `idea:` line, a nit `_nit_claims()` gives, a seed draft's id, or an idea waiting on an `After:` seed. It also fails if any theme's counts change.
2. R2. The board's `register()["count"]` is `next_up()`'s `startable`. Its `groups` and `next` are as they were, so the drawer still lists every open entry, and `status --json`'s `next_up` carries `startable`. Check: `test_the_register_is_status_s_ranking`, updated. It asserts the count equals `startable` and is fewer than the themes' total on its fixture. It also asserts that ready rows plus waiting rows still add up to that total.
3. R3. The header's subtitle reads `<N> open` and never names the base branch. Check: `tests/test_board_browser.py` (its `#totals` assertion, updated), and `test_board.py::test_the_subtitle_names_no_base_branch`, which fails if the page's script still builds `base ${st.trunk}`.
4. R4. The Machine strip's heading line has these parts:
   - `Machine`.
   - `cpu <load>/<cores>`, only when the reading holds both figures, carrying the class `over` (the wait colour) while load is above cores.
   - `mem ok`, `mem pressure`, or `mem –` with no reading.
   - The title of the cpu and mem words gives the reading's time, and `stalled` when the reading marks it.

   No `slots in use` and no fit/weight words appear as visible text. Check: `test_board.py::test_the_strip_says_cpu_only_when_read`, rewritten. It covers a reading with load and cores (over and under), one with load alone, none at all, and an empty pool.
5. R5. The slot meter changes:
   - It is no longer `aria-hidden`. It carries `role="img"` and an `aria-label` naming the slots used of the pool, and the fit/weight split moves to its title.
   - Under the meter, a CPU-load bar is drawn only when the reading holds both figures, filled to `min(load / cores, 1)`.
   - Under it, a legend gives one item per kind holding slots: `<kind> <n>`, classed `k-<kind>` so it takes that kind's meter colour.

   Check: the same node test asserts the label, the title, a bar at 100% for 11.66/10 and at 50% for 5/10, no bar without both figures, and legend items `gate 7`, `agent 1` in `k-gate`, `k-agent`.
6. R6. Each gate queue row reads `<place>. <number> <kind> · <cause> · waited <time>` on one line. `<number>` is the change's number, not its folder name. The folder name goes into the row's title, after the weight, level and dependents. `.rows .row` loses `overflow-wrap: anywhere` and does not wrap, and its cause is cut with an ellipsis. Check: the node test asserts the row's text is `1. 003 gate · memory pressure · waited 2m` and that its title holds `003-draft-export`. `test_board.py::test_a_strip_row_never_breaks_a_word` fails if the `.rows .row` rule holds `overflow-wrap: anywhere`.
7. R7. Each Waiting on others row ends with how long the change has waited, right-aligned:
   - A held change counts from its hold's `SINCE:`.
   - A change waiting only on its `depends_on:` counts from its intent's `opened:` stamp, else from its `created:` date in whole days.
   - With neither readable, the row has no time.

   `_mark_waits()` sets `waited` (seconds) and `waited_from` (`held`, `opened` or `created`). Check: `test_board.py::test_a_waiting_card_says_how_long_it_has_waited`, with four cards: a hold with `SINCE:`, a dependent with `opened:`, one with only `created:`, and one with neither. The row's text is asserted under node.
8. R8. `factory_records.held_since(folder)` reads `runs/held.md`'s `SINCE:` stamp as `holding.held_record()` does, and returns None where it returns no record. Check: `tests/test_modules.py`, beside the `held()` pin. It fails if the two disagree on any of `HELD_TEXTS`.
9. R9. A card carries `opened`: the intent's `opened:` stamp when it parses by `OPENED_FORMAT`, else its `created:` date, else None. It is read by one `opened_at()`, moved from `closing.py` into `sdlc.py` beside `OPENED_FORMAT`, which close now calls as `sdlc.opened_at()`. Check: `test_archive.py`'s two `opened_at` tests, now calling `sdlc.opened_at`, and `test_board.py::test_a_card_says_when_it_was_opened`. The move itself is checked by the `checks.md` section *opened_at lives beside OPENED_FORMAT*.

**B. Attention band and card colour (2026-12-19-6)**

10. R10. The attention band is one section, `id="col-needs-you"`:
    - It is headed `Needs you <n> · Stalled <n>` and holds one gallery: owed deploys, then Needs you cards, then Stalled cards.
    - No `col-stalled` section exists, and the header's Needs you and Stalled links both point to `#col-needs-you`.
    - With both counts at 0, the section holds only its heading and carries the class `quiet`.

    The counts, the status line and the `Workflow · N in flow` divider are unchanged. Check: `test_needs_you_and_stalled_lead_at_every_width`, rewritten for one section, plus a browser test of the empty band's single line.
11. R11. A card's state is a 3px left stripe and nothing else. Each `.card.<column>` rule sets `border-left: 3px solid` and no background: `--stop` under Needs you, `--stall` under Stalled, `--accent` in Ready, `--slot-gate` in Landing. `.card.ready` loses `--ready-bg`. `deployCard()` gives its card the class `needs-you`. Check: `test_board.py::test_a_cards_state_is_its_stripe_alone`, which parses the page's CSS, and a node test of `deployCard()`'s class.
12. R12. Landing's subtitle reads `being shipped, or committed`. Check: `test_the_page_says_shipping_only_from_the_marker`, updated.
13. R13. An empty column in the flow shows a dashed-card stroke icon (`role="img"`, `aria-label="empty"`) and no sentence. Check: `test_an_empty_column_says_so`, rewritten. It fails if `nothing waiting here` is still in the page.
14. R14. The page gains one SVG builder, `svgEl(tag, attrs, ...children)`:
    - It makes nodes with `document.createElementNS` in the SVG namespace and sets each attribute with `setAttribute`.
    - It parses no markup.
    - Every icon is built from it through one `icon(name, label)` that sets `role="img"` and `aria-label`.

    Check: `test_board.py::test_icons_are_built_never_parsed`. It fails if `createElementNS` appears outside the builder, if an `icon(` call passes no label, or if any sink the page tests already refuse appears.

**C. The card body (2026-12-19-9)**

15. R15. A factory card's tier and document list become a size line of four icons, each with an aria-label and a title spelling it out:
    - tier, `T<n>`;
    - requirements: a Tier 2's `metrics.requirements()` count of a filled `spec.md`, or a Tier 1's top-level Outcome bullets;
    - review depth, `runs/step.md`'s `DEPTH:`;
    - the builder's model, its effort in the title.

    A part not known yet reads `–`. A card built by hand shows tier and requirements alone. `_entry()` carries them as `size`. Check: `test_board.py::test_a_cards_size_reads_its_records`. It covers a Tier 2 with three requirements, a Tier 1 with two Outcome bullets, `DEPTH: light`, a builder start row with no cost row yet, and a run with none of them. A node test asserts the labels and the `–`.
16. R16. The builder's model is the newest `builder` row of `runs/session-start.jsonl`, else of `runs/costs.jsonl`, read by `factory_records.builder_model()`. It is display only and decides nothing. `factory_records.SESSION_STARTS` has `factory.py`'s name and value. Check: `test_modules.py`'s shared-name pin covers `SESSION_STARTS`, and the size test above covers both sources and their order.
17. R17. The card's foot reads:
    - a factory card: `opened <age> · run <time> · $<usd>`;
    - a card built by hand: `opened <age>`;
    - either one, while quiet: `· quiet <age>`, only when the change was last touched more than `sdlc.QUIET_HOURS` ago, or `· quiet` alone when it has never been touched.

    `touched`, `API-equivalent` and the minutes aren't shown. The clock's title says what `run_span()` times and when the change was last touched. The cost's title holds `API-equivalent` and the minutes. `_entry()` carries `quiet_ago`. Check: a node test of `card()` over a fresh, a quiet, a never-touched and a hand-built card, and `test_board.py::test_quiet_follows_status_s_hours`.
18. R18. A timed step reads `<elapsed> · ~<typical> typical`. Its title names the basis: `median of <n> Tier <t> changes, last <WINDOW> closed`, with `<depth>-review` before `changes` when the depth key was used. `estimate (<n> runs)` is gone. The progress dict carries `basis: {samples, tier, depth, window}`. Check: a node test of the line and its title. `test_board.py`'s page-word test (`estimate`, `typical`) and the R8 fraction test are updated.
19. R19. The build track's step row and `roundRow()`'s chips become one block:
    - Each build round is a row, `B<n>`, with build, gate, `reviews <k>/<n>`, arbitrate and rework, each step's state said in text (`✓`, `now:`, or nothing).
    - The current round comes last, its live step marked, and landing rounds follow as `L<n>` rows.
    - One `→ now: <step>` line ends the block.
    - The reviews' title names each reviewer and verdict.

    `card_reading()` gains each round's `gate` (the last verdict of `build/round-<n>.gate.md` while the records ledger vouches for it, else None) and `land_rounds` (the same, from `reviews/land-<n>/` and `build/land-<n>.gate.md`). Check: `test_board.py::test_card_reading_reads_each_rounds_gate_and_the_landing_rounds`, where an unvouched gate reads None, and a node test of the rows and the `→ now:` line.
20. R20. A factory change's drawer shows a rounds table: rounds down (`B<n>`, then `L<n>`), the gate, each reviewer seen and the arbiter across, each cell the verdict (`CHANGES <n>` with its count). Check: a node test of `roundsTable()`.
21. R21. A card's machine wait is one line in the wait colour, with no box: an hourglass icon, `#<place> · <weight> slots ·`, the cause's icon and the wait. Its title gives the whole wait in words, as `status` says it. `_mark_machine_waits()` copies the ticket's `weight`. Check: `test_a_card_says_its_step_waits_for_the_machine`, which now asserts `weight`, and a node test of the line.
22. R22. No card shows the decision pill: `card()` no longer calls `decisionWord()`. `decision.md`'s note in the drawer still gives the word. Check: a node test of a READY and an ESCALATE card at `test`, whose text holds neither word as a badge.

**D. Typical times by review depth (2026-12-19-10)**

23. R23. `history_samples()` also reads `runs/step.md` at each `Close` commit's parent and keys each sample by step, tier and depth (None without a `DEPTH:` line). `typical_times()` builds `<step>/<tier>` from every sample, as it does now, and `<step>/<tier>/<depth>` from that depth's alone, each only with `MIN_CHANGES` or more. Check: `test_board.py::test_typical_times_split_by_depth`, with three light, two full and one depthless closed change. `review/1/light` is present, `review/1/full` absent, and `review/1` counts all six. A depthless sample never enters a light key.
24. R24. A card uses the `<step>/<tier>/<depth>` key when its depth has one, else `<step>/<tier>`, and its `basis.depth` says which:
    - a build card takes its depth from `runs/step.md`;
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
27. R27. Each ready row's command, and the Next up box's, shows in `--accent`, followed by one copy button (`aria-label="Copy command"`, an SVG icon, `data-copy`). Waiting rows have none. One handler serves them all, and its `Copied` / `Copy failed` goes to the button's `aria-label` and title and a polite live region, leaving the icon in place. Check: `test_the_next_seeds_copy_says_copied` and `…_when_it_failed`, moved to the label and the live region, which fail if the icon is gone after a click; and a node test that every ready row has one button and no waiting row has one.
28. R28. Each theme's heading shows, muted and to the right, how many of its seeds the filter in force shows. The count changes when a filter is pressed. Check: a node test of `seedsView()` under `all` and `ready`.

**F. Colours and docs**

29. R29. The new colours meet contrast in light and dark: each kind pill's text on its tint at 4.5:1 or more, and each stripe colour against `--panel` at 3:1 or more. Check: `test_board.py::test_the_new_colours_meet_contrast`, which reads the three theme blocks' custom properties and computes the WCAG ratio.
30. R30. `plugins/factory/MACHINE.md`'s board strip section quotes the new strip words, and `test_the_machine_doc_quotes_what_the_code_prints` checks them in place of the old sentence (its `status` line assertion unchanged). Check: that test.
31. R31. `docs/REFERENCE.md`'s board paragraphs (the header, the attention band, the Seeds count, the Machine strip, the card's foot and estimate) and `docs/FEATURES.md`'s `Landing`, `attention band` and `Machine strip` lines say what the page now shows. Check: the `checks.md` section *The docs say the board's new words*. It fails while REFERENCE.md still says `its base branch and the live status line`, `8 of 10 slots in use (gate 7`, or `every ready or waiting idea and bug`, or while FEATURES.md's Landing line lacks `being shipped`. `tests/test_feature_map.py` still passes.
31. R32. Each Waiting on others row says why it waits in plain words, never `held` or `depends_on`: `paused · starts when they land` for a hold whose yes approved the run (`held_approves`), `paused · asks when they land` for any other hold, and `lands after` for a change waiting only on its `depends_on:`. Check: a node test of `waitingRows()` over the three kinds of row, which fails if `held` or `depends_on` appears in any of them. (added by D3)

## Design

**Server, `scripts/sdlc.py`.**
- `next_up()` already builds `taken_ids` and each idea's state. It adds `startable`: the `ready` ideas and bugs whose id isn't in `taken_ids`, plus the nits whose id isn't in it.
- `_next_themes()` adds `severity` to each waiting row, from the same `e["fields"].get("Severity") if is_bug(e)` the ready rows use.
- `opened_at()` moves here from `closing.py`, unchanged, beside `OPENED_FORMAT` and `_with_opened()`. Close's caller becomes `sdlc.opened_at()`.

Nothing else in `sdlc.py` changes: `column()`, `needs_of()`, `gate_queue()` and `machine_use()` stay as they are. `gate_queue()` already gives `weight`, and `machine_use()` already gives the reading, `by_kind` and `by_admission`.

**Server, `scripts/factory_records.py`.** Three additions, each a file read with no subprocess, keeping the module pure:
- `held_since(folder)`: the first `SINCE_RE` match in `runs/held.md`, only when a `HELD:` line is there, as `holding.held_record()` reads it.
- `SESSION_STARTS` and `builder_model(folder)`: the newest row whose `role` is `builder`, from `runs/session-start.jsonl`, then from `runs/costs.jsonl`, as `{"model", "effort"}`. A row that won't parse is passed over, and None comes back without one.
- `card_reading()` gains each round's `gate`, through `gate_record()`, `vouched_in()` and `read_gate_attempts()` (its last verdict, `file_notes()`'s rule), and `land_rounds`, built from `reviews/land-<n>/` and `build/land-<n>.gate.md` in the shape `rounds` already has.

**Server, `scripts/board.py`.**
- `register()` returns `found["startable"]` as `count`.
- `_entry()` adds four fields:
  - `opened`, through `sdlc.opened_at()` on the intent's text, else `rec["created"]`.
  - `quiet_ago`: `touched_ago` once it passes `sdlc.QUIET_HOURS * 3600`, else None, and `True` when nothing ever touched the change, as `status` calls such a change quiet.
  - `size`: `{tier, requirements, depth, model, effort}`. Requirements come from `sdlc.metrics.requirements()` on a filled `spec.md`, or from `sdlc._section(body, "Outcome")`'s top-level list items for a Tier 1. `depth` comes from `read_step()`'s `depth`, and the model and effort from `builder_model()`.
  - `held_since`, through the new reader.
- `_mark_waits()` sets `waited` and `waited_from` on each card it marks waiting. Its clock is the state's `now`, and a `created:` date counts from its midnight UTC.
- `_mark_machine_waits()` copies `weight`.
- `history_samples()` reads `runs/step.md` at the parent of each `Close` commit, one more `git show` per closed change. It runs only when the base branch's tip moves, as now, and keys by `(step, tier, depth)`.
- `typical_times()` builds both tables from one pass.
- `_progress()` and `_land_progress()` look up the depth key first, using the step record they already read (the landing reads `runs/step.md` as well), and return `basis`.

**Page, `scripts/board.html`.**

New builders and styles:
- `svgEl()` sits beside `h()`. `icon(name, label)` draws from a fixed table of stroke paths: layers, checklist, shield, chip, hourglass, the dashed card, bug, lightbulb, sparkle, copy, and one per machine cause. The paths are attribute values in the table, never markup.
- New custom properties for the kind tints (`--kind-bug`, `--kind-idea`, `--kind-nit` and their `-bg`), in all three theme blocks, apart from `--stop`, `--stall`, `--accent` and `--land`.

Header and Machine strip:
- `render()` drops `base` from the totals.
- `machineLine()` becomes the heading line, the meter, the bar and the legend.
- `gateQueue()` rows take the number from the folder name's leading digits. This is display only, never a match.
- `waitingRows()` ends each row with `dur(waited)`, or `<n>d` for `created`.

Attention band and colour:
- `render()` builds one attention section from the Needs you and Stalled cards, so `ATTENTION` and `columnOrder()` keep their order.
- The CSS rules of `.attention` and `.card.<column>` change as R10 and R11 say.

The card:
- `card()` swaps the meta line's tier and documents for the size line, drops `ago()`, and builds the new foot.
- `progressRow()` and `roundRow()` give way to one `roundRows(c)`. Under it stay the train, moves, wait and plan lines a landing card or plan has now, and the stopped-early state line.
- `machineWait()` becomes the one-line form.
- `money()` returns `$<usd>` and its title.

Drawer and register:
- `drawerMeta()` keeps its decision word.
- `roundsTable()` goes under the drawer's needs line.
- `seedRow()`, `seedsView()` and the Copy handler change as R25 to R28 say. One `aria-live="polite"` node in the drawer head carries the copy feedback.

**Edge cases.**
- With no machine reading: no `cpu`, `mem –`, no bar.
- With no holds: an empty legend and no meter cells, as now.
- A `held.md` with no `SINCE:` falls back to the opened rule.
- A seed draft's ids drop out of `startable` but stay in the drawer.
- A run from before `DEPTH:` existed counts only toward the tier key.
- A build card before its first verdicts reading has no depth and uses the tier key.
- An unvouched round gate reads as no gate (`–`), never as green.

**Tests.** The node harness's stand-in `document` gains `createElementNS`, recording the namespace, so the node tests read SVG nodes as they read HTML ones. The browser fixture (`tests/fixtures/board/`) gains a held change with `SINCE:`, a builder start row, and a quiet change.

## Contracts touched

- **The board writes nothing and serves `127.0.0.1` alone** (AGENTS.md, *The board*). This change adds no route, no write, no lock and no server: every new field is read on a request, as the rest of `/state.json` is.
- **The page builds every node with `textContent`, never from a string of HTML.** The SVG builder makes elements by name and sets each attribute alone, and its paths are fixed strings in the page, never from the state. R14 checks this, and the existing sink tests still run.
- **The register is one `next_up()` call, reshaped and never ranked again.** The narrower count is computed inside `next_up()` (R1), so `register()` still only reshapes. `status`'s Themes line and the drawer still show every entry.
- **`factory_records.py`'s copies of `factory.py`'s parsing stay pinned by `tests/test_modules.py`, and the module stays pure.** `held_since()` is pinned against `holding.held_record()` (R8). `SESSION_STARTS` is pinned by the shared-name check. `builder_model()` and the round gate readers are file reads that call no subprocess and import nothing from `sdlc.py`.
- **`column()` and `needs_of()` decide a card's column.** They are unchanged, and the page only draws the columns differently.
- **The core never imports or runs the factory.** The builder's model is read from a file the run already writes. Calling `start`, the only place `models_at` exists, was ruled out.
- **`closing.py` holds what is close's, or what only code there calls** (AGENTS.md, *Modules loaded by path*). `opened_at()` becomes the board's reader too, so it moves to `sdlc.py`. This edits `scripts/closing.py`, which `[review] sensitive` names, so **this change gets the deep review**. The edit replaces one function with one call, and the `checks.md` section in R9 checks the move.
- **Frontmatter is read as text, never through YAML.** `opened:` and `created:` are read with `frontmatter_list()` and `load_change()`'s `created`, as close reads them now.
- **No new command, config key or write** (the intent's constraint). `status --json` gains one field, `next_up.startable`, which is only an addition. `READS_CONFIG`, `RETIRED_KEYS` and `TEMPLATE_READS` are untouched.
- **The scripts run on Windows.** There is no new subprocess beyond one more `sdlc._git(... "show" ...)` call, and no new write.
- **Nothing about a project.** The new fixtures use neutral examples (`003-draft-export` and the like).
- **A doc's claim the change made false** (REVIEW.md). REFERENCE.md, FEATURES.md and MACHINE.md say the old words. R30 and R31 cover them, and the plan greps the docs for `slots in use`, `nothing waiting here`, `API-equivalent` and `touched`.

## Alternatives rejected

- **Narrowing the theme counts themselves**, so the Seeds button could keep summing them. Rejected: `status`'s Themes line and the no-theme nudge read those counts, and the intent keeps them listing every open entry. A separate count is the narrower change.
- **Working out the narrower count in `board.py` from `groups`.** Rejected: it would redo `next_up()`'s `taken_ids` and waiting rules outside it, which the "never ranked again" rule forbids, and the two could drift.
- **Inline SVG markup, an icon font or emoji.** Rejected: markup needs a parser the page refuses, a font is an external asset the page doesn't load, and the intent rules out emoji.
- **Keeping two attention columns and hiding an empty one.** This was the subtraction considered, and it was rejected: a lone Stalled card would still take a 1fr column beside an empty space. One gallery with a stripe per card says the same in less room.
- **A second `opened:` parser in `board.py`**, which would avoid touching `closing.py`. Rejected: two readers of one stamp can disagree about a malformed one, and the deep review the move costs is small.
- **Showing the planned builder model from `start`'s `models_at`.** Rejected: it lives only in `start`'s output, and the core never runs the factory. `session-start.jsonl` gives the model from the moment the builder's session starts.
- **Dropping the slot meter and keeping the sentence.** This is the other subtraction, and it was rejected: the meter shows the pool at a glance, and the sentence is the part that needed explaining. Removing the sentence and labelling the meter cuts more text.
- **Splitting the depth medians into a later change**, as seed 2026-12-19-10's own text says. The intent bundles it. It is small (R23, R24) and builds on R18's basis title, so it is kept here unless the person splits it.
- **Separate tables for each step's depth in history.** Rejected: one pass that builds both keys reads history once a tip, as now.

## Verification

- `./check.sh` passes: ruff, the format check, the suite and `claude plugin validate --strict` all clean.
- `uv run --group dev pytest -q -rs tests/test_board.py tests/test_board_browser.py tests/test_next_up.py tests/test_modules.py tests/test_gate_queue.py tests/test_archive.py -n auto --dist worksteal` passes. Its skip summary should list no test from `test_board_browser.py` and no `needs node` test. If it does, install them (`node`; `uv run --group dev playwright install --only-shell chromium`) and run it again, since those tests check most of B, C and E.
- `uv run --quiet --script scripts/sdlc.py status --json` prints `next_up.startable`, a whole number no larger than the sum of `next_up.themes[*].counts`.
- `factory.py accept` (or `/sdlc:ship`) runs the `checks.md` sections *opened_at lives beside OPENED_FORMAT* and *The docs say the board's new words*, each exiting 0.
- The person's checks:
  - Open `uv run --quiet --script scripts/sdlc.py board` in light and dark, with a factory run in flight, a held change and an open register, and compare it with the design canvas "Board redesign from the review".
  - Run ship's UI passes (`sdlc:ui`, `sdlc:ux`), which run only at the person's prompt.

