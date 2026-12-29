---
id: 675
slug: seed-filters-say-where-each-seed-is
kind: spec
created: 2026-12-29
updated: 2026-12-29
---

# 675 — The board's seed filters say where each seed has got to · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

R1. `next_up()` returns `not_started`: the number of open register entries that no seed draft and no holding change holds. Open entries are ideas and bugs whose state is `ready` or `waiting`, and nits of any cost. "Holds" means the same `holds` map that `taken_by` reads, plus the ideas and bugs whose state is `building`. A waiting seed counts. A new test, `test_not_started_counts_waiting_seeds_and_leaves_out_held_ones` in `tests/test_next_up.py`, fails otherwise. It builds the register `test_startable_leaves_out_taken_and_waiting_seeds` builds and asserts 8 before the draft and the two changes, and 5 after: Share drafts, Saving twice, Merge drafts (waiting), and nits 005 and 006.

R2. Every open entry is a row of `next_up()`'s `all`, in exactly one of two sets: not started (`taken_by` is None) or in progress (`taken_by` names what holds it). `next_up()` also returns `in_progress`, and `not_started + in_progress` equals the number of rows. A new test, `test_every_open_entry_is_not_started_or_in_progress`, fails if any entry is missing, listed twice, or in both sets. Its register has one entry of each kind:
- a ready idea
- a waiting seed
- a waiting seed a draft holds
- an idea an open change's `idea:` names
- an idea a shipped, unclosed change names
- an idea tagged `[building]`
- a nit taken in by `Nits taken in:`
- a nit on a change's `fixes:` line
- an idea with no id

R3. Each row's fields say where the entry has got to:
- A waiting row in a group's `waiting` carries `taken_by`, and `waits_on`: the ids of its `After:` seeds still open, or the quoted title for one with no id.
- Each idea or bug a change holds is a row in its theme group's new `held` list, with `taken_by` set to the change's folder name (`NNN-slug`), or `tagged [building]` for the legacy tag.
- A theme whose only entries are held gets a group after the themes `themes` orders.

`test_every_open_entry_is_not_started_or_in_progress` asserts every row's `taken_by` and `waits_on`.

R4. The ranking doesn't change. `items` (their order, `rule`, `label`, `group` and `command`), `themes` (their counts and order), `seeds` and `startable` stay as they are. The check is that these tests pass without being edited: `test_startable_leaves_out_taken_and_waiting_seeds`, `test_a_taken_row_says_what_holds_it`, the Ready to build / Needs a decision printing tests in `tests/test_next_up.py`, and `test_a_shipped_change_holds_its_seeds_until_close` and `test_a_dropped_change_frees_its_seed` in `tests/test_sdlc.py`.

R5. `status --json`'s `next_up` gains `not_started` and `in_progress` next to its four existing keys, and both equal what `next_up()` returns. The key-set assertion in `tests/test_next_up.py` gets the two new keys, and a test asserting both values fails without them.

R6. The board's `register()` sets `count` to `next_up()`'s `not_started`, and nothing else computes it. `test_the_register_is_status_s_ranking` asserts `reg["count"] == found["not_started"]`. The fixture's waiting seed is now counted, so the expected count is 5 where it was 4. A new test, `test_a_waiting_seed_counts_while_the_rest_are_held`, copies the register as it stood on 2026-12-29: seed B has `After: A`, a draft holds A, and an open change or a draft holds every other entry. It asserts `count == 1`, with B the one Not started row.

R7. The drawer has exactly three filters, in this order: `Not started`, `In progress`, `All`. It opens on `Not started`. Each pill shows its count, the Not started count equals `reg.count`, and the first two add up to the third. The node test that replaces `test_the_drawer_opens_on_what_nothing_has_taken` fails otherwise. No `Ready to build` or `Needs a decision` pill is left.

R8. A waiting row sits in its theme's group, under both Not started and All. In place of a command it says `waits on <ids>` and has no copy button. The drawer has no `Waiting` section (`.seed-waiting`). A node test, `test_a_waiting_row_sits_in_its_theme_and_says_what_it_waits_on`, fails otherwise.

R9. Under In progress and All, each held row says `held by <what>`: `seed <lead>'s draft`, a change's `NNN-slug`, or `tagged [building]`. It has no copy button. Under In progress no theme shows its "as one change" command. A node test fails otherwise.

R10. A Not started row with `group` `decide` and no `Priority:` line carries an `unranked` tag. That is the rule `_groom_unranked()` uses for `unranked`. No other row carries the tag. A node test fails if a ranked row, a `priority low` row, a nit or a held row carries it.

R11. The Seeds button shows `reg.count`, and its accessible name is `<n> seeds not started` (`1 seed not started`). `test_the_register_count_opens_the_seeds_view` in `tests/test_board_browser.py` asserts `4 seeds not started` and `Not started 4` on the fixture, which counts the waiting seed it used to leave out.

R12. The filter the person picks stays picked when a poll repaints the drawer and when the drawer is closed and reopened, and focus stays where it was. `test_the_filter_picked_holds_across_polls_and_reopens` and `test_the_seeds_drawer_filters_from_the_left` are rewritten for the keys `not-started`, `in-progress` and `all`, and fail otherwise.

R13. Empty states:
- Under Not started, when every open entry is held, the drawer says `nothing left to start: In progress shows what holds each open seed`.
- Under In progress, when nothing is held, it says `nothing in progress`.
- With an empty register, it says `no open seeds` under any filter.

`test_not_taken_says_nothing_is_free_when_every_seed_is_held` is rewritten as `test_the_empty_filters_say_why` and fails otherwise.

R14. `status` prints `    Not started: <n> · In progress: <m>` as the first line under `■ Next up`, from `next_up()`. Its `Ready to build` and `Needs a decision` lines stay as they are. A new test in `tests/test_next_up.py` fails if the line is missing or its numbers differ from `next_up()`'s.

R15. `status --all` lists each waiting seed, under its `N waiting on earlier seeds` line, as `      <id> <title> — waits on <ids>`. It prints a theme's heading only when the theme has a line under it. A new test, `test_status_all_names_each_waiting_seed`, fails otherwise. Its register has one seed waiting on another that a draft holds, and one waiting on a seed that is free.

R16. The docs describe the new filters and count. `docs/REFERENCE.md`'s Seeds passage names the three filters, the count's rule and the `unranked` tag, and no longer names `Not taken`, the `Waiting` section or `next_up.startable` as the button's count. Its Next up passage and `skills/status/SKILL.md` mention the `Not started` line and `status --all`'s waiting seeds. `register()`'s docstring describes `count` as `not_started`. The check is the `checks.md` section `## The docs name the new filters and count`: an `sh` block that greps these files for the new words, finds none of the old ones, and exits 0.

## Design

**One count, made once.** `next_up()` already builds `holds`: each id a seed draft holds, mapped to the draft, and each nit an open change takes in, mapped to the change. It also builds `states`, where `building` means a holding change names the entry or the entry is tagged `[building]`. It then hands `_next_themes()` the ranked `items`, the ready and waiting seeds, the nits and `holds`. This change makes three edits to `_next_themes()`:

- Its waiting rows get `taken_by` from `holds`. They also get `waits_on`, worked out in `next_up()` from `e["after"]` limited to `open_titles`, each title mapped to its seed's id (a quoted title where the seed has none).
- Its rows get a new `held` list: the `building` ideas and bugs, each with `taken_by` set to `holder[title]` or `tagged [building]`, and the same fields as a waiting row. A theme that only held rows carry gets a group after the ordered themes. `themes` itself isn't touched, so status's `Themes:` counts stay as they are.
- Its rows of `items` are filtered by `rule != "nits"`, no longer by `id`. Today an idea with no id is ranked but missing from `all`, so it couldn't be counted in either set.

`next_up()` then counts both numbers over the finished `all`:
- `not_started`: rows in `items` and `waiting` whose `taken_by` is None.
- `in_progress`: the rest, plus every `held` row.

Both numbers come from the same rows the drawer filters, so they can't disagree with it. `startable`, `items` and the ranking code above it don't change.

**The board.** `register()` sets `"count": found["not_started"]`. Its nit-group reshaping and `next` stay as they are. In `board.html`, each group's rows are its `items`, then its `waiting` (marked as waiting by `waits_on`), then its `held`. `SEED_FILTERS` becomes `[["not-started", "Not started"], ["in-progress", "In progress"], ["all", "All"]]`, and `seedFilter` starts on `not-started`. `shows(r, key)` returns true for `all`, `!r.taken_by` for `not-started`, and `Boolean(r.taken_by)` for `in-progress`. Each pill's count stays a sum over the rows, so Not started's equals `reg.count` by construction. R7's test checks that. `seedRow` ends a row in one of three ways:
- `held by <taken_by>` when the row is held
- `waits on <ids>` when it is waiting and free
- the copyable command otherwise

It adds an `unranked` tag, in the `meta` line, when `group === "decide"` and there is no `priority`. The `.seed-waiting` section and its CSS go. Each theme's "as one change" line is drawn unless the filter is `in-progress`. The button's label uses `plural(reg.count, "seed")` followed by ` not started`. Every node is still built through `h()`, never from markup.

**`status`.** The text printer adds the `Not started · In progress` line before the ready and decide groups, and leaves those groups as they are. Under `--all` it prints each group's `waiting` rows after the waiting count, the way it already prints `building` after the being-built count. It skips a heading whose group has no `items` and no `command`, so a theme that only waiting or held rows carry no longer prints a bare heading. `--json` adds the two numbers.

**Edge cases.**
- A waiting seed that a draft holds is In progress and says what holds it. It never says `waits on`, because nobody should start it.
- A seed whose `After:` seed a change takes is `ready` today (`open_titles` leaves it out), so it stays a free row with a command.
- An `After:` title that can never be met (`unmet`) is never in `open_titles`, so a seed waiting only on it isn't waiting. It is already warned about.
- A dropped change isn't in `holding`, so it holds nothing.
- Seeds in an `After:` loop are waiting, Not started and counted, and the loop warning names them.

## Contracts touched

- **The board writes nothing and builds every node with `textContent`** (AGENTS.md, *The board*). The new tag, the `waits on` line and the empty-state text are text nodes made through `h()`, and nothing is written.
- **The register is `next_up()` reshaped, never re-ranked** (`register()`, 287). The count and the new fields come from `next_up()`. `board.py` only sets the nits' group, as it already does.
- **`status` and the board never disagree** (the intent's constraint, 455, 661). The one number is `next_up()`'s `not_started`, read by the board's `register()`, `status`'s text line and `status --json`. The drawer's pill counts sum the same rows.
- **The ranking doesn't change** (`NEXT_RULES`, `READY_RULES`, 450). Nothing above the `_next_themes()` call changes, and R4 pins it with tests that stay as they are. Autopilot's `candidates()` reads `items` and `group` only, and `_groom_unranked()` reads `group == "decide"`. Neither changes.
- **What can start now stays readable.** `startable`, each item's `command` and `seeds`' standings stay in `status --json`.
- **`[ui]` paths** (`.sdlc/factory.toml`): `scripts/board.html`, `scripts/board.py` and `tests/fixtures/board/` are touched, so ship's ui and ux passes join. No change to the fixture is needed: its waiting seed now counts, and the In progress rows are made in `tests/test_board.py`.
- **Skills** (`tests/test_skills.py`): `skills/status/SKILL.md` changes prose only. The headings `**\`Ready to build\`**`, `**\`Needs a decision\`**` and step 10's wording, which the tests pin, stay as they are. No command or rule is added.
- **A doc's claim the change made false** (`.sdlc/REVIEW.md`). REFERENCE.md's Seeds passage, its Next up passage, the status skill and `register()`'s docstring all name the count or the filters, and R16 covers each. AGENTS.md's *The board* doesn't name the filters, so it isn't edited.
- **Windows** (`tests/test_windows.py`): no new subprocess or file write.

No invariant needs to change.

## Alternatives rejected

- **Only removing the two ranking filters.** It is the smaller change, but a waiting seed would still be counted nowhere, and that is what the person asked to have fixed (the intent's *Adds or removes*).
- **Renaming `status`'s `Ready to build` and `Needs a decision` groups to the board's words** (the notes' proposal). Those groups answer whether someone has weighed a seed, which is the ranking, not where the seed has got to. The status skill's step 10 reads the two headings, `_groom_unranked()` reads the `decide` group, and autopilot holds back seeds outside the `ready` group. The intent's constraint keeps the ranking as it is. `status` gets the board's count, in the board's words, as a separate line.
- **Replacing `startable` with the new count.** No plugin code would read `startable` after this change, but `status --json` documents it as what can start now, and a host's script may read it. Keeping it costs nothing.
- **Computing the count in `board.py` or in the page.** That would put the rule in two places, which is how today's mismatch between the button and `status` began.
- **Keeping a draft-held seed under Not started until its change opens.** The intent's Outcome defines Not started as "no seed draft and no open change holds" the entry, and a draft already offers no command for it (306, 661).
- **Keeping the `Waiting` section under All, or adding a fourth `Waiting` filter.** Not started has to show waiting rows, so a separate section would list them twice. A fourth filter would bring back the overlap this change removes.
- **Making `■ Next up: N` the not-started count.** That header counts the ranked lines printed under it, and the lines include rows a draft holds. Giving it another number would make the header and the list disagree. The new line carries the count instead.

## Verification

- `./check.sh`: ruff, the format check, `pytest --static`, the suite and `claude plugin validate --strict` all pass. The healthy end is the plugin validate's success line and a pytest summary with no failures or errors.
- `uv run --group dev pytest -q tests/test_next_up.py tests/test_board.py tests/test_sdlc.py -k "not_started or in_progress or waiting or register or drawer or filter or startable or shipped or dropped"`: all pass, and the tests R4 names pass without being edited.
- `uv run --group dev pytest -q -m browser tests/test_board_browser.py`: the drawer's filters, the count and the reopen pass in Chromium.
- `factory.py accept` on the change's `checks.md`: `## The docs name the new filters and count` exits 0.
- **The person's:**
  - Open the board on this repo. The Seeds button's number equals `sdlc.py status`'s `Not started` number, and `status --json`'s `next_up.not_started`. With the register as it stood on 2026-12-29 (one waiting seed, the rest held), it reads 1.
  - `sdlc.py status --all` names each waiting seed and what it waits on.
  - Ship's ui and ux passes on the drawer, for the three pills, the `unranked` tag, a waiting row and a held row.

