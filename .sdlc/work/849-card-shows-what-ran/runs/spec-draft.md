---
id: 849
slug: card-shows-what-ran
kind: spec
created: 2027-01-02
updated: 2027-01-02
---

# 849 — A factory card draws only the steps that ran, a failed gate in orange, and says where its landing is · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

**Where the checks are.** A test is kept only where a later change could break the behaviour by accident. Where a test already covers the behaviour, it is extended.
- The `node` tests run the page's script through `_run_cards()` in `tests/test_board.py`.
- The browser tests are in `tests/test_board_browser.py`. They skip without Chromium and fail under `SDLC_BROWSER=required`.
- No test asserts the exact words of a hover or an `aria-label`, or a background colour this change adds.
- What only a deliberate revert could break is a `checks.md` section, as the process doc's *Acceptance* says.

**R1, R2, R3, R5 and R9 share one table.** Each row of the table below is one card's records and the cells `roundRows()` draws for that round's row. The table is added as cases to the existing `test_a_cards_rounds_are_one_block_of_rows`, parametrized over its rows. For each case the test asserts:
- the texts of the row's step cells, in order;
- which cells are orange: the `changes` tone or the `failed` state;
- that a `failed` cell has a title and an `aria-label`, whatever their words.

The test's existing assertions on `B1…✓ reviews 2/2✓ arbitrate✓ rework`, `…✓ arbitraterework` and `L1gate FAIL…` change to match.

| Case | The round's records | Cells drawn (orange marked *) |
|---|---|---|
| R1a | Build round under way at `approve`; no `verified.md`; no later round | `✓ build`, `✓ gate`, `✓ reviews 2/2` |
| R1b | The same, with `verified.md` keeping none | `✓ build`, `✓ gate`, `✓ reviews 2/2`, `✓ arbitrate` |
| R1c | Round 2 under way, `mending code` at `review`, no `verified.md` | `✓ build`, `✓ gate`, `now: mending code`, `arbitrate`, `rework` |
| R2a | Finished build round, reworked; code CHANGES 2, test PASS; arbiter kept 1 | `✓ build`, `✓ gate`, `✓ reviews 2 · 1 asked for changes`*, `✓ arbiter kept 1`*, `✓ rework` |
| R2b | Last finished build round of a landing card; one PASS reply; no arbiter record | `✓ build`, `✓ gate`, `✓ reviews 1` |
| R2c | Finished build round with no vouched gate; no reply | `✓ build`, `gate –` |
| R3a | Finished landing round; review folder with no reply; no gate record | no row |
| R3b | Finished landing round; vouched gate FAIL; one PASS reply; no arbiter | `✗ gate`*, `✓ reviews 1` |
| R3c | A train member's live landing round at `review`; no gate record in its folder | `now: review` |
| R5a | Build round under way past its gate; vouched gate FAIL | `✓ build`, `✗ gate`*, then the track's own later cells |
| R5b | Finished patch round; vouched gate FAIL; stopped, not the newest | `✓ build`, `✗ gate`*, `stopped`* |
| R9a | Finished build round whose arbiter kept 2, all replies PASS | `✓ build`, `✓ gate`, `✓ reviews 1`, `✓ arbiter kept 2`* |

1. **R1. The round under way ticks only what ran.** A step the server's track calls done by its position is ticked only on the round's own record:
   - `arbitrate` needs the round's `verified`.
   - `rework` needs a builder report of a later round (`c.built`).
   - Without that record, the step has no cell.

   The build, gate and reviews cells stay, as do the live step and the steps still to come. This holds on every build track, the open-ended ones of a mend or an answer included. `_progress()` and `_open_ended()` are unchanged. Check: cases R1a–R1c.
2. **R2. A finished build round draws only the steps it ran.**
   - build, with a report.
   - gate, always: `✓ gate`, `✗ gate`, or `gate –` with no vouched record.
   - `reviews <n>`, with a reply, the repeated `/n` gone.
   - arbitrate, with `verified`.
   - rework, when a later round exists.

   Check: cases R2a–R2c.
3. **R3. No grey step on a landing row, finished or live.**
   - reviews, only with a reply.
   - arbitrate, only with `verified`.
   - gate, only with a vouched gate record or while the gate is the live step.

   A finished landing row with no cell left isn't drawn. Landing rows keep their order. Check: cases R3a–R3c.
4. **R4. A finished patch round draws only what ran.**
   - build, with a report; gate, with a vouched gate; `reviews <n>`, with a reply.
   - A done round with none reads `no review` in a muted `skipped` state, with no tick.
   - Its end cell is always drawn: `✓ done`, `stopped`, or `set aside`, each with its why as the title.
   - `not ended yet` appears only while the round runs.
   - A running patch round keeps its steps still to come.

   Check: the existing `test_a_patch_row_says_each_step`, extended. It gains a set-aside row and a stopped row with no review. Its `P2` expects `no review` with no `✓`, and its `P3` expects `✗ gate`.
5. **R5. A failed gate reads `✗ gate`, in orange, on build, patch and landing rows.**
   - It is a `failed` state of its own: no tick, drawn in the changes tone.
   - Its hover and its `aria-label` say in words that the gate failed. On a landing row they also say that the gate ran on the stack, never naming a change.
   - `✓ gate` stays for a vouched pass, and `gate –` for a build round with no vouched gate.

   Check: cases R3b, R5a and R5b.
6. **R6. A failed landing gate that a later patch round answered says so.**
   - `patch_round_rows()` gives each row an `answers` field. It holds `{round, attempt}` when the round's vouched ask record has a `GATE:` line naming this change's own `build/land-<n>.gate.md`. Otherwise it is None.
   - `card_reading()` gives each landing round an `answered` field. It holds the newest done patch round whose `answers` names that round's gate at its last attempt. Otherwise it is None.
   - The gate's cell reads `✗ gate, then P<k>`.
   - No pass is read from `runs/land-times.jsonl`.

   Check: new test `test_a_landing_gate_is_answered_only_by_its_own_done_round`. It covers an ask naming the last attempt, which is answered. It also covers an earlier attempt, another change's file, an unvouched ask and a stopped round, none of which is answered. The existing `test_core_reads_an_ask_record_as_the_factory_does` also asserts that `answers` agrees with `factory.py`'s `read_patch_ask()` `gate` on each ask fixture. That pin guards the copied reading from drifting.
7. **R7. A landing marks its live step in its own row, whichever step it is.**
   - The current row is the landing round numbered as the track's round. When the track's round is empty (the base never moved), it is the newest landing row. With neither, a row `L<round, else 1>` holds the live cell alone.
   - The live cell sits in the landing track's order:
     - before the gate cell for `ship`, `rebase`, `stacking`, `waiting` and `resolving`;
     - between the gate and reviews cells for `acceptance`;
     - after arbitrate for `close`;
     - in place of the gate, reviews or arbitrate cell for those steps.
   - The live step `patching` leaves the gate cell as recorded.
   - A stop is marked the same way, as `stopped: <step>`.

   Check: R7 and R8 share one new test, `test_a_landing_marks_its_live_step_and_keeps_red_for_you`. It is parametrized over every key of `board.LAND_AT`, with and without a stop, and with an empty track round. Each case asserts exactly one live or stop cell on the current row, in its place, and the gate cell kept for `patch`.
8. **R8. Red is kept for what needs the person.** A stopped patch round's end cell, and a landing's `stopped: <step>` cell, are drawn in the stop tone only while both of these hold:
   - it is the newest patch round (for a patch round's stop);
   - the card's column is `needs-you`.

   Otherwise the cell is drawn in the changes tone, still reading `stopped`. The page reads the column as given and decides none. Check: the same new test, over newest or not × `needs-you` or another column. It asserts the tone class, never a colour.
9. **R9. Every orange cell says in words what sent work back.**
   - `reviews <n> · <k> asked for changes`, where `<k>` is how many reviewers said CHANGES.
   - `arbiter kept <k>`.
   - `✗ gate`.
   - `stopped`.

   A reviews or arbitrate cell that ran keeps its `✓`. Check: cases R2a, R3b, R5a, R5b and R9a. The browser test `test_a_round_that_sent_work_back_reads_amber` changes only the texts it expects for the fixture's B1. Its colour assertions stay as they are, and none is added.
10. **R10. A landing card's foot says how long the landing has taken.**
    - `board.py` gives a card whose track is a landing's a `land_clock` field, `{since, elapsed}`.
    - `since` is the earliest `since` in `runs/land-times.jsonl` (`run_records.land_sinces()`, the mark close times a landing from). Failing that, it is `runs/land-step.md`'s `SINCE:`. No other card gets one.
    - The foot reads `landing <dur>` beside `run <dur>`.
    - Its hover says it counts from the landing's first step, stops and restarts included. The cost's hover says it includes the landing's agent sessions.

    Check, for the clock: new portable test `test_a_landing_card_carries_its_landing_clock`. It covers land-times rows, a land-step record alone, and a build card, which gets none. Check, for the foot: the existing `test_a_cards_foot_says_opened_run_cost_and_quiet`, extended with a landing card's `landing <dur>`.
11. **R11. The lines under the rows say each thing once and name no command.**
    - The track's wait is on the `→ now:` line alone. On a `wait` step it reads `→ now: landing L1 · waiting to stack on 140`. Otherwise the wait follows the step's label, as in `· waiting on #12`.
    - Where the card's proposal line is shown, the pull request it waits on is said only there.
    - A card with a wait (the track's, or a machine wait) never says `running`.
    - The line `running unattended: train --run takes each step` is gone. The `→ now:` line ends `· unattended` only from the track's `unattended`, the run lock's reading (167 R11).

    Checks:
    - The existing `test_a_landings_notes_say_its_place_wait_and_moves` is extended. The wait moves from its note onto the `→ now:` line, and a waiting card's text holds no `running`. A card whose proposal and wait both name #12 holds `#12` once.
    - The existing `test_the_page_says_unattended_only_from_the_lock` is extended to the `→ now:` line's `· unattended`.
    - The removed line is the `checks.md` section `## The card names no command the person doesn't run`. It fails while `scripts/board.html` or `scripts/board.py` holds `train --run takes each step`.
12. **R12. The drawer's rounds table has a row for each patch round.**
    - `P<k>` rows sit between the `B<n>` and `L<n>` rows. Each has its gate (`PASS`, `FAIL`, `–`), each reviewer's verdict and an arbiter `–`.
    - Whenever a patch round exists, an `end` column says `done`, `stopped: <why>`, `set aside: <why>` or `running`, with `–` on B and L rows.
    - Every `FAIL` cell carries the changes tone.

    Check: the existing `test_the_drawer_shows_a_rounds_table`, extended with two patch rounds, one stopped. It asserts the rows' order, the `end` column's words and `FAIL`'s tone class.
13. **R13. The card stays readable at the narrowest column and at phone width.**
    - A fixture change, `tests/fixtures/board/changes/019-draft-pins`, is mid-landing. It has two build rounds, a stopped patch round and a done one, and two landing rounds, one of them a failed gate the done patch round answered.
    - `build.sh` vouches its patch records (`build/patch-*.ask.md`, `.done.md`, `.stop.md`, `.aside.md`) as it vouches gate records.
    - At 1101×900 (five columns, the narrowest a column gets) and at 390×844, no step cell of that card extends past its card's right edge, and the page doesn't scroll sideways.

    Check: new browser test `test_the_card_fits_at_its_narrowest_and_on_a_phone`. It asserts geometry alone.
14. **R14. The docs say what the card now draws.** `docs/REFERENCE.md`'s board paragraphs describe each of R1–R12, and `board.py`'s module docstring and `_gate_as_recorded()`'s no longer say otherwise. Check: the `checks.md` section `## REFERENCE.md says what the card draws`. It greps REFERENCE.md for `✗ gate`, `then P<k>` and `landing <dur>`, and fails on `train --run takes each step` there.

## Design

All drawing stays in `scripts/board.html`. The server gains two facts, each read from records the ledger vouches for.

**Cells.** `stepCell()` gains two states in `STEP_WORDS`: `failed` (`✗ `) and `skipped` (no prefix). Two CSS rules go with them: `.step.failed` in the existing changes tokens and `.step.skipped` in muted text with no chip. A third rule, `.step.stopped.changes`, draws an orange stop. Each uses the colour tokens the page already has. `stepCell()` takes an optional `aria-label` beside its title.

**Row helpers.** One helper, `gateCell(r, landing)`, gives every row's gate cell: `✓ gate`, `✗ gate` (with `, then P<k>` from `r.answered`), `gate –`, or nothing on a landing row with no record. `reviewsCell(r)` gives `reviews <n>`, with ` · <k> asked for changes` in the changes tone, or nothing with no reply. `arbiterCell(r)` gives `✓ arbitrate`, or `✓ arbiter kept <k>` in the changes tone, or nothing with no `verified`.

**Which row gets which cells.**
- `pastRow()` builds finished build and landing rows from these helpers, leaving out what returns nothing (R2, R3).
- `patchRow()` uses the same helpers, plus `no review` in `skipped` and `set aside` (R4). Its stop's tone comes from `c.column` and whether it is the newest row (R8).
- In `roundRows()`, the round under way keeps the server's track. Each step it calls `done` at `arbitrate` or `rework` is checked against `r.verified` and `c.built` (R1). A gate step that isn't live is drawn by `gateCell()`, so a recorded FAIL reads `✗ gate` whatever label `_gate_as_recorded()` gave it.

**The live landing cell (R7).** The page finds the current landing row by `land.round`, or the newest row when `land.round` is null. It places the live cell by that step's index in `p.steps`, which is already in `LAND_TRACK` order, so the page keeps no copy of the track. `p.step === "patch"` leaves the gate cell as drawn.

**Under the rows (R11).** `progressNotes(p, c)` now takes the card:
- The wait moves onto the `→ now:` line, and the separate wait line and the unattended line go.
- `· running` is left off whenever `p.wait` or `c.machine_wait` is set, or the step is `wait`.
- `· unattended` comes from `p.unattended` alone.

**Foot (R10).** `footEnd()` draws `landing <dur>` from `c.land_clock` and adds the landing's sessions to the cost's title. `board.py` sets `entry["land_clock"]` beside `entry["run"]`, only when the card's progress is a landing's. It reads `run_records.land_sinces()` over `runs/land-times.jsonl`, else `_since()` of the land-step record's `since`, timed against the same `now` as the run clock.

**The answered gate (R6)** is computed in `scripts/run_records.py`, the pure reader both scripts load, so the page never parses a path.
- A new `patch_ask_gate(text)` reads the ask record's `GATE:` line with the existing `PATCH_GATE_RE`, as `read_patch_ask()` does.
- `patch_round_rows()` keeps it as `answers` when its file is this folder's own `build/land-<n>.gate.md`.
- `card_reading()` sets each landing round's `answered` to the newest done patch round whose `answers` names that round at its last attempt. The last attempt is counted by `read_gate_attempts()` on the vouched text `gate_of()` already reads.

An answer from another change's folder is never matched. That is the train case where the red is the tip's, and matching it would say which change was at fault.

**The rounds table (R12).** `roundsTable()` adds the `P<k>` rows and the `end` column whenever `c.patch_rounds` has any. It puts the `changes` class on each `FAIL` cell.

**The fixture (R13).** `019-draft-pins` is built as the other factory fixtures are, and `build.sh`'s vouching loop widens from `build/*.gate.md` to the patch records. It is also the UI review's fixture, so its name stays neutral.

**Kinds the rules must meet** (*A new rule blind to a kind already there*):
- Patch round states: `running`, `done`, `stopped` and `aside`. A paired upper round's done record is `GATE: tip`, with no round gate, so no gate cell.
- Every `LAND_AT` step, `eject` and `stop` among them.
- Build tracks: `paused`, `parked`, `fix`, `direct`, mend and answer tracks, and the spec track, which draws no rows.
- A landing round with a folder and no replies.
- An unvouched landing gate, which gets no cell and stays `unvouched` in the drawer's file notes.

## Contracts touched

- **The board writes nothing and serves `127.0.0.1` alone** (AGENTS.md, *The board*). The server only gains reads of files it already reads. No write, route or host changes.
- **Columns come from `column()`, and "needs you" is `/sdlc:status`'s own.** The page reads `c.column` to choose red or orange and decides nothing itself. `column()`, `needs_of()`, `yours()` and `next_action()` are untouched, and no column moves.
- **Every node is built with `textContent`.** Every new cell goes through `h()`, which appends text nodes, and the `aria-label` is set as an attribute.
- **A record is a verdict only while the ledger vouches for it.** `answered` reads only vouched ask, done and gate records. No pass is read from `runs/land-times.jsonl`. `gate –` stays for a build round with no vouched gate.
- **Red is kept for what needs the person; a state is said in words, never by colour alone.** R8 narrows red to its rule, and R5 and R9 put words in each orange cell. This changes what 568 recorded for the gate alone: a failed gate is orange with no tick, while reviews and arbitrate cells that sent work back keep their tick.
- **`run_records.py` is pure and loaded by both scripts.** `patch_ask_gate()` reads text alone. `answers` is a key added to rows `factory.py` doesn't read, and the existing ask-record pin keeps the copy in step. A new function gets its name in `tests/test_modules.py`'s list of `run_records` names if that list must hold every one.
- **Nothing about a project or a workspace.** The fixture and the test data use neutral draft names.
- **The scripts run on Windows.** No new subprocess, the server test is marked `portable`, and `build.sh` stays POSIX `sh`.
- No `defaults/`, `guide/`, template, config key or skill changes, so no `sdlc.py record` is needed and nothing is `breaking`.

## Alternatives rejected

- **Fixing the ticks in `_progress()` and `_open_ended()`.** A test pins the server's track, and the collapsed pill and the `→ now:` line read the live step from it. The page already holds the records to check a tick against.
- **Reusing `.step.done.changes` for a failed gate.** The `done` state prints `✓`, so a failed gate would read as passed in words.
- **`gate FAIL` in orange**, the entry's first wording. It was replaced by the person's `✗ gate`: the counterpart of `✓ gate`, shorter, so rows wrap less, and different in mark as well as colour. The drawer's table keeps `FAIL`, where the word is the cell's whole content.
- **A new test for each requirement.** Most of them change cells that existing round-row, patch-row, foot, notes and table tests already draw, so those tests take the new cases and no near-copy is kept beside them. What only a revert could break (the removed `train --run` line, the docs) is a `checks.md` section, not a suite test every later run pays for.
- **Asserting exact hover and `aria-label` words, or new background colours.** Either would break on a rewording or a palette change that breaks nothing a person reads. The table asserts the cell text and its tone class, and the tests assert that a failed cell carries a hover and a label.
- **A test that no cell other than the failed gate starts with `✗`.** No code path draws `✗` but the `failed` state, so the test would only pin the absence of code nobody wrote.
- **Folding finished rounds into one line.** Only 9 of the last 150 closed changes had more than three rows.
- **Naming the change at fault for a red landing gate.** The gate tests the whole stack, and the records can't always tell. For the same reason, an answer on another change's folder is never matched (R6).
- **Sorting patch and landing rows by time.** The person's call was to look again if the card still confuses after this change.
- **Showing a later pass from `runs/land-times.jsonl`.** Nothing vouches for that file.
- **The subtraction: dropping the round rows for the `→ now:` line alone.** The rows say what ran in earlier rounds. This change removes every cell that never ran instead.
- **The live landing step on the `→ now:` line alone, or no row before a step finishes.** The person's list puts it in its row, and a landing at `ship` would otherwise be marked in no row.
- **Timing the landing from when this landing began.** Close's lead time counts from the earliest landing step, and a board figure that disagreed would be a second measure of one thing.
- **Answering the gate question in the page.** The page would have to parse ask-record paths and count gate attempts, which `run_records.py` already reads, vouched.
- **Dropping `unattended` with the `train --run` line.** 167 R11 has the page tell a live loop from the lock, so the word moves onto the `→ now:` line.

## Verification

- `./check.sh` passes.
- `uv run --group dev pytest tests/test_board.py -q -n auto --dist worksteal` passes, with `node` on the path. It includes:
  - the table's cases in `test_a_cards_rounds_are_one_block_of_rows`;
  - the extended tests named in R4, R10, R11 and R12;
  - the new tests for R6, R7 with R8, and R10's clock.
- `SDLC_BROWSER=required uv run --group dev pytest tests/test_board_browser.py -q` passes, R13's test and the amber test's new texts among them. Install Chromium first, where it's missing, with `uv run --group dev playwright install --only-shell chromium`.
- `uv run --group dev pytest tests/test_modules.py -q -k ask_record` passes.
- The `checks.md` sections `## The card names no command the person doesn't run` and `## REFERENCE.md says what the card draws` exit 0, run through `factory.py accept` at the landing.
- The person's, not a requirement's:
  - Ship's UI pass over the fixture board, at its prompt.
  - A look at a real landing card with `uv run --quiet --script scripts/sdlc.py board` at the narrowest column and on a phone. That look is also what judges whether the hover and the label read well.

## Boundaries

- **Always:** draw a cell only from a record the card already carries; tick only what the ledger vouches for; build every node with `h()`; keep patch and landing rows in their order; keep the steps still to come on a running build or patch row.
- **Asks first:** any change to `column()`, `needs_of()`, `yours()`, `next_action()` or `/sdlc:status`'s wording; a word for an orange cell other than R9's, if R13's test can't pass with them; any change to the track `_progress()` gives.
- **Never:** move a card between columns; name which change caused a red landing gate; read a pass from `runs/land-times.jsonl`; edit `plugins/factory/`; take in the landing gate's mixed typical times, or any nit not asked for.

