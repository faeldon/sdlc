---
id: 457
slug: one-action-row-and-drawer-head
kind: spec
created: 2026-12-19
updated: 2026-12-19
---

# 457 — One action row on a card that waits on the person, and a drawer head that follows the card · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-19-14

Assumptions checked in the code: 455 and 456 have landed on this branch. The page's `svgEl()`, `icon()`, `ICONS`, `sizeLine()`, `footEnd()`, `copyable()` and `roundsTable()` exist in `scripts/board.html`. `board.py` already sets `unbuilt_row`, `unbuilt_hover`, `needs`, `answered`, `land_stop`, `stalled`, `next` and `column` on every card in `_entry()`. The page's `// ---- cards` section runs under node in `tests/test_board.py` (`_run_cards()`, `needs_node`). The drawer's code outside that section runs only under Playwright (`tests/test_board_browser.py`, `browser`), which skips without Chromium.

R1. `board.py` gains `yours(entry)`, a pure function that reads only fields `_entry()` has already set and opens no file. `_entry()` calls it once, after `next` and `column`, and stores the result as the card's `yours` field. `yours` is None unless the card's column is `needs-you`, `stalled` or `ready`. In those three columns it is `{state, icon, words, path, why, detail, problems, command}`. A test in `tests/test_board.py` builds card dicts for every column fails if a card in Planned, Designing, Building (a mend under way and a running patch round included) or Landing carries a row, or if a card in any of the three carries none: `test_the_row_shows_only_while_the_card_waits_on_you`.

R2. The row's state is the first rule below that holds. Its icon and words come from that rule:

  - **Stopped landing** (`land_stop` set): icon `stop`. Words: `Landing stopped at <after> · fix it, then land again`, with `a step` when the record names none.
  - **Open escalation** (`stage: test`, decision `ESCALATE`, and `needs` holds an escalation need: `decide`, `confirm`, `reconsider`, `acknowledge`, `gate it green` or `read the escalation`): icon `flag`. Words: `Escalated · ` followed by those needs joined by ` · `. Its `decide D<n>` needs read as one `answer D2, D3`; the rest keep `needs_of()`'s words.
  - **Answers not built** (`unbuilt_row` set and `needs` holds `build answers …`): icon `wrench`. Words: `UNBUILT_ROW`, `Answers not built · build it first`.
  - **Answered escalation** (column `ready` and `answered`): icon `flag-check`. Words: `Escalated, answered · land it`.
  - **Approved** (column `ready`, mode `factory`, decision `READY`): icon `check`. Words: `Approved · land it`.
  - **Stalled** (column `stalled`): no icon. Words: `Stalled at <step> since <HH:MM> UTC`, from `stalled`.
  - **Ready by hand** (column `ready`, mode `manual`): no icon. Words: `Ready · ship it`.
  - **Any other need** (column `needs-you`): no icon. Words: `needs_of()`'s needs joined by ` · `, with every `fix:` need counted as one `fix its N problems`, put first.

  A parametrised test covers each state from dict fixtures, including the 456 fixtures `_unbuilt_ready` and `_escalated` read through `_cards(repo)`. It fails if a state's icon or words differ: `test_each_state_has_its_row`.

R3. When a card has needs the row's words don't cover (two needs at once), the row keeps the first state in R2's order. It adds ` · N more`, where N counts the `needs_of()` entries its words don't name. Example: an escalation with `decide D2`, `gate it green` and `read finding D5` reads `Escalated · answer D2 · gate it green · 1 more`. `detail` still lists every need. The "any other need" state never adds `more`, because its words already hold every need. Check: `test_two_needs_keep_the_first_state_and_count_the_rest`.

R4. `path` is None unless the card is a factory run at `stage: test` with a decision and no `land_stop`. Then it is `detour` when the decision is `ESCALATE` (open or answered) or `unbuilt` names an answer, and `straight` otherwise. A READY whose defaults are assumed (carried to the landing's yes) is `straight`, and so is a READY with an open finding. A stopped landing, a change built by hand, a stop at `build` and a stalled card have no path. Check: `test_the_path_badge_reads_the_happy_path_or_a_detour`.

R5. `why` is one plain sentence for the row's hover. It comes from a fixed text per state, with no line break, and ends with a full stop. Two examples:
  - Approved: `The approver called it READY with nothing escalated and every answer built.`
  - Answers not built: `You answered after its build, and those answers aren't built yet.`

  456's per-answer lines (`unbuilt_hover`) leave the hover. They move to `detail`, and the `unbuilt_row` and `unbuilt_hover` fields stay as they are. Check: `test_the_rows_hover_is_one_sentence`. 456's `test_the_card_names_its_unbuilt_answers` still passes unchanged.

R6. `detail` holds:
  - every need in `needs_of()`'s words, the `fix:` ones left out;
  - each pending decision as `D<n>: <text>`;
  - each `unbuilt_hover` line;
  - for a stalled card, its `stalled at` line.

  `problems` holds the card's own problems, then its stop's (`stopped.problems`), then a landing track's (`progress.problems` when `kind` is `land`). These are the same three lists the card folds today. `command` is `next`, except on a stalled card, where it is `stalled.command`. Check: `test_yours_carries_the_detail_problems_and_command`.

R7. `status --json` gains no `yours` field. `sdlc.py` is not edited, and `needs_of()`, `column()`, `answered()` and `next_action()`'s returns are unchanged. Check: `test_status_json_carries_no_board_fields` is extended to name `yours`. Every existing test of `needs`, `column`, `answered` and `next` in `tests/test_board.py` passes unchanged.

R8. The page's `actionRow(c)`, in the `// ---- cards` section, builds the row from `c.yours` alone:
  - the state's icon through `icon()` (none when `icon` is null);
  - one left-aligned words span that wraps;
  - the path badge at the right end, through `icon()` as `arrow-straight` or `arrow-detour`, labelled `happy path` or `detour` (none when `path` is null).

  The row's class carries the card's column (`yours needs-you`, `yours stalled` or `yours ready`), coloured as the stripe. Its `title` is `why`, and it carries `data-yours`. New `ICONS` entries (`flag`, `flag-check`, `wrench`, `stop`, `check`, `arrow-straight`, `arrow-detour`, `github`) are fixed strings. `card()` puts the row under the title, outside `.card-body`, so a collapsed card shows it too. A node test fails if a row's text, classes, icon labels or `title` differ, or if a card with `yours` null draws one: `test_a_card_draws_its_action_row`.

R9. The card loses:
  - the `needs you:` line;
  - every `.flag` line (a pending decision, `the approver escalated it to you`, 456's unbuilt row);
  - the stalled line;
  - the `next:` line in its foot;
  - the problems fold;
  - the `escalated: answered` badge.

  The stopped-early reasons fold (283) stays. `decisionWord()` goes, since no caller is left. The CSS of the removed lines goes with them. Checks:
  - `test_a_needs_card_names_what_it_needs` is rewritten as `test_a_card_says_what_it_needs_once`. It fails if `card()`'s body holds any of those strings, or if the page holds `innerHTML`, `outerHTML` or `insertAdjacentHTML`.
  - `test_no_card_shows_the_decision_pill` is updated to fail if `decisionWord` appears anywhere in the page.
  - The browser tests `test_a_stop_is_one_line_and_its_problems_fold`, `test_an_open_fold_stays_open_across_a_poll` and `test_a_cards_problems_fold_under_it` are rewritten so the card's one red text is its row's words. Its problems are reached in the drawer's Yours section, and no `details.fold[data-fold="<change>"]` remains under a card.

R10. A collapsed card's pill no longer repeats the row. It shows the card's live step, else its first badge, else nothing. Check: `test_cards_collapse_and_expand` (browser) asserts that `006-draft-purge`'s row is visible while collapsed and its pill doesn't start with `stopped: `.

R11. A click on a card's row opens the drawer with focus on its Yours section. `yoursSection(c)`, in the cards section, builds it:
  - a `Yours` heading;
  - `detail`, one line each;
  - `problems`, each through `problemLine()`;
  - `command` through `copyable()`, with the copy icon after it.

  The section replaces `#d-needs`'s needs and `next:` lines, and the rounds table stays after it. A card with `yours` null, and the register's view, show no section. A click elsewhere on the card still focuses `#d-close`. Checks: a node test of `yoursSection()` (`test_the_yours_section_holds_the_whole_need`) and a browser test that clicks `006-draft-purge`'s `[data-yours]` and finds focus in the Yours section (`test_the_row_opens_the_drawer_at_yours`).

R12. The Copy handler listens on the drawer. A `[data-copy]` in the Yours section copies its command and says `Copied` or `Copy failed`, and the register's copy buttons behave as before. Checks: a browser test copies the Yours command and reads it back from the clipboard (`test_the_yours_command_copies`). The two existing register copy tests pass unchanged.

R13. The drawer's head comes from `drawerHead(c)`, in the cards section, in this order:
  1. the number with neutral lowercase pills: `factory` or `by hand`, and the card's column as its `COLUMNS` label in lowercase (`needs you`);
  2. the title;
  3. `actionRow(c)`, only when `c.yours` is set;
  4. `sizeLine(c)` and `footEnd(c)`.

  The head holds no decision word, no `T<n>` or `stage:` text outside the size line, and no round count. The node test `test_the_drawer_head_follows_the_card` fails on any of those. `test_the_change_drawer_groups_its_files` (browser) is updated: it no longer looks for `stage: build`, `2 rounds` or `next:`, and still checks the file groups.

R14. Beside Raw, in Raw's style, a link opens the issue in a new tab (`target="_blank"`, `rel="noopener noreferrer"`). It holds the `github` icon and reads `GitHub issue #<n>`, with `<n>` the id as an integer (`#14`, never `#014`). It shows only when `issue` is set. Check: a node test of the head's issue link for ids `014` and `1205`, and for `issue` null: `test_the_drawer_links_its_github_issue`.

R15. `dur()` reads a duration of 24 hours or more in days and hours: 751h 12m reads `31d 7h`, and a whole day reads `1d 0h`. Under a day it reads as today (`45s`, `12m`, `2h 5m`). A node test in `tests/test_board.py` fails on any other output: `test_a_long_duration_reads_in_days` (nit 2026-12-19-14).

R16. The docs say what the board now shows:
  - In `docs/REFERENCE.md`'s board paragraph, the action row, its states and path badge, the Yours section and the drawer head replace the card's `needs you:` and `next:` lines, the problems fold, the `escalated: answered` badge and the old drawer head. Its `■ Needs you` text for `/sdlc:status` stays.
  - `docs/FEATURES.md`'s `card` and `drawer` entries say the same.
  - `next_action()`'s docstring no longer says it follows the card's `needs you:` line.

  Only a deliberate revert breaks this, so its check is a `## Docs name the action row` section of the change's `checks.md`. That section greps `docs/REFERENCE.md` for `Yours` and `action row`, finds no `escalated: answered`, and finds no card `next:` line.

## Design

**One computation, in `board.py`.** `yours(entry)` sits beside `unbuilt_row()` and `next_action()`, which it reads. Like them, it is pure: it takes the card dict `_entry()` built and returns the row, and it reads no file and no clock. `_entry()` calls it last, after `entry["next"]` and `entry["column"]`, so it reads the same `needs` (from `sdlc.needs_of()`), `answered` (from `sdlc.answered()`), `land_stop`, `unbuilt`/`unbuilt_row`, `stalled`, `pending`, `problems`, `stopped` and `progress` the column was decided from. The card and the drawer both read `c.yours`, so they can't disagree. The page decides nothing about state any more: today `card()` counts problems, filters `fix:` needs and decides which flag to draw, and that logic moves into `yours()`, where portable tests reach it without node.

**The states**, in R2's order, are a short table in `board.py`: state, icon name, words builder and `why` sentence. The order puts the stopped landing first, since it is the step the person must take before any other. The open escalation and the unbuilt answers come next, since both block the landing. The two ways a factory change reaches Ready follow, then Stalled, a hand-built Ready, and last whatever else `needs_of()` names (a stop at `build`, a pending decision at `build`, ship's question, an idle landing loop, a stopped patch round, an open finding on a READY, a spec to approve, problems). That last state keeps `needs_of()`'s own words, so no need ever goes unsaid. A need a named state's words don't cover is counted as ` · N more` (R3) and listed in full in the Yours section.

**The path badge** reads only the decision, `answered`/`ESCALATE` and `unbuilt` (R4). This is the intent's constraint: no new reading of a run's records. An earlier `decision-<n>.md` from a restart is not read, so a run that escalated, was sent back and then came out READY shows the straight arrow. Defaults carried to the landing's yes (`assumed` on a READY) raise no need and change nothing here.

**The page.** In the `// ---- cards` section, so the node harness runs them:
- `actionRow(c)` builds the row with `h()` and `icon()`.
- `yoursSection(c)` builds the drawer's section.
- `drawerHead(c)` builds the head's parts.

`card()` drops its `flags`, `needs`, stalled line, `next:` line, problems fold and the answered badge. It puts `actionRow(c)` between the title and `sizeLine(c)`, outside `.card-body`, so a collapsed card keeps it. The collapsed pill then drops needs and stall, which the row already says. The row is a `div` with `data-yours`, never a button, because the card is already a `<button>` and holds no other (450 R8). The board's click handler checks `e.target.closest("[data-yours]")` before `.card`, and opens the drawer with focus on `#d-yours` (`tabindex="-1"`). A keyboard user opens the card as before, and the Yours section is the first block under the head.

`openDrawer()` only places what `drawerHead(c)` and `yoursSection(c)` return: the number and pills in `#d-meta`, the title in `#d-title`, the row with the size line and foot under it, and the issue link in `#d-links` with Raw's class. `#d-needs` becomes `#d-yours`, followed by the rounds table (455 R20). `openSeeds()` empties it as it emptied `#d-needs`. The issue number is `parseInt(c.id, 10)`. `issue` already ends with that integer (`_issue_base()` plus `int(rec['id'])`), and no new field is needed. The Copy branch moves out of `#d-doc`'s listener into one on `#drawer`, so the Yours section and the register's view share it, with its feedback unchanged (455 R27).

`dur()` (R15) gains a day unit above 24 hours: `${d}d ${h}h`, dropping minutes as hours drop seconds. `age()` is untouched.

**Edge cases.**
- A card whose `intent.md` won't read: its problems put it in Needs you, the row reads `fix its N problems`, and Yours lists them.
- A mend under way, a running patch round, a landing in flight or a ship under way short of its question: the column is not one of the three, so there is no row.
- Ship at its question: Needs you, `answer ship's question`.
- A train with no loop running: Needs you, with `needs_of()`'s own words.
- A hand-built card with a red gate stays in Building, so no row. Its `gate red` badge stays.

**Boundaries.** The change always derives the row from fields `_entry()` already read, and builds every node with `h()`/`svgEl()`. It would ask first before changing `needs_of()`, `column()`, `answered()`, `next_action()`'s commands or `status`'s output, and none of those is in this change. It never writes, adds a route, reads a new record, fetches anything (the GitHub mark is a fixed inline path), or renders the generic tracker button, which waits for a tracker that gives the board a link.

## Contracts touched

- **The board writes nothing and serves `127.0.0.1` alone** (AGENTS.md, *The board*). No route, write or lock is added. `yours()` reads the card dict only.
- **Every node is built with `textContent`, never from a string of HTML** (AGENTS.md; `board.html`'s header comment). The row, section, head and link are built by `h()`, and their icons by `icon()`/`svgEl()` from fixed `ICONS` strings. R9's rewritten test keeps the check that the page holds no HTML sink.
- **`column()`, `needs_of()` and `answered()` are the one rule the board and `status` share** (AGENTS.md, *The board*). They are read and not changed, and `sdlc.py` is not edited (R7). `status` prints `needs_of()`'s words as it does today.
- **The board's fields are its own** (450 R14, `test_status_json_carries_no_board_fields`). `yours` lives in `board.py` and never reaches `status --json`.
- **Modules loaded by path** (AGENTS.md). `board.py` reaches `sdlc.py` only as `sdlc.<name>`, and `yours()` calls nothing of `sdlc`'s, so a test's stand-in still reaches every reader.
- **Nothing about a project** (`tests/test_nothing_local.py`). The test fixtures use the existing neutral cards (`reopen-drafts`, `draft-purge`).
- **A doc's claim the change made false** (`.sdlc/REVIEW.md`). These docs describe the lines this change removes, and R16 rewrites them:
  - REFERENCE.md lines naming the card's `needs you:`/`next:` lines, the `escalated: answered` badge, the problems fold and the drawer head (around its *The board* paragraph);
  - FEATURES.md's `card` and `drawer` entries;
  - `next_action()`'s docstring.
- **A state an off-path end leaves that no step clears** (`.sdlc/REVIEW.md`). The row is computed on every request from the files, never stamped. An answered escalation, a patch round that built the answers and a landing rerun past its stop each change the fields the row reads, and R2's fixtures take each of those ways.

No invariant needs to change.

## Alternatives rejected

- **Putting `yours` in `sdlc.py` beside `needs_of()`, so `status` could print it.** Its inputs include `next_action()` and `unbuilt_row()`, which are the board's, and its words carry icons and a badge that a terminal line has no use for. `status` already prints `needs_of()`'s words and `decide_step()`'s command. Moving it would add a board field to `status --json`, which 450 R14 keeps out. If `status` should later say the same words, the function moves whole, with one place to edit.
- **Computing the row in the page from `needs` and `answered`.** That is what `card()` does today, and it is how the card and the drawer drifted apart. It also keeps the state logic where only node or Chromium can test it.
- **Making the row its own button.** A button can't sit inside the card's button (450 R8). A second focusable node beside the card, like the chevron, would add a tab stop to every waiting card. Click delegation on `data-yours`, with the Yours section first under the drawer's head, gives the same result.
- **Only removing the four lines (the subtraction).** The intent weighs this in its *Adds or removes*: the person still needs the command, and the happy-path or detour reading exists nowhere. Removing the lines alone would leave the command only in `/state.json`.
- **Shortening the `next:` line instead.** The command is read rarely and copied when it is. A copy button in the drawer serves that, and a shorter line still says the card's need in a second place.
- **Reading earlier `decision-<n>.md` files, so a READY after a restart counts as a detour.** That is a new reading of a run's records, which the intent's constraints rule out. The badge says how this decision reached Ready.
- **Letting the collapsed pill echo the row's words.** The row stays visible when collapsed, so the pill would say the need twice.
- **Retiring 456's `unbuilt_row`/`unbuilt_hover` fields.** `yours()` reads them and 456's tests pin them. Retiring them would gain no reader.

## Verification

- `uv run --group dev pytest -q tests/test_board.py -n auto --dist worksteal`. Healthy: all pass, with the new tests (`test_the_row_shows_only_while_the_card_waits_on_you`, `test_each_state_has_its_row`, `test_two_needs_keep_the_first_state_and_count_the_rest`, `test_the_path_badge_reads_the_happy_path_or_a_detour`, `test_the_rows_hover_is_one_sentence`, `test_yours_carries_the_detail_problems_and_command`, `test_a_card_draws_its_action_row`, `test_a_card_says_what_it_needs_once`, `test_the_yours_section_holds_the_whole_need`, `test_the_drawer_head_follows_the_card`, `test_the_drawer_links_its_github_issue`, `test_a_long_duration_reads_in_days`) collected. With node missing, the `needs_node` ones skip, saying so under `-rs`.
- `uv run --group dev pytest -q -m browser tests/test_board_browser.py`, after `uv run --group dev playwright install --only-shell chromium` if it isn't there. Healthy: every browser test passes (the rewritten fold, collapse and drawer tests, `test_the_row_opens_the_drawer_at_yours` and `test_the_yours_command_copies`), none skipped.
- `./check.sh`. Healthy: ruff, the format check, the whole suite and `claude plugin validate --strict` all green, `sdlc.py drift` silent (no `defaults/` or `guide/` edit).
- `uv run --quiet --script scripts/sdlc.py accept 457` runs `checks.md`'s `## Docs name the action row`. Healthy: exit 0.
- The person's: run `sdlc.py board` on a repo with a waiting card of each kind and compare against the design canvas "Board redesign from the review". Look at the row's colour per column, the icons, the wrap of long words, the badge at the right end and the drawer head. Ship's UI pass (`sdlc:ui`, `sdlc:ux`) runs only at the person's prompt.

