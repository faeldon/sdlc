Change 675 is built and left uncommitted in its worktree. The full gate passed (`factory.py check 675`, exit 0) and the acceptance check passes. One test edit goes against the spec's R4; it's the decision below.

## Slices built

1. **The count, in `next_up()`** (`scripts/sdlc.py`). It now returns `not_started` and `in_progress`, both counted over the rows of `all`.
   - Waiting rows now carry `taken_by` and `waits_on`: each open `After:` seed by its id, or its title in quotes when it has none.
   - Each group has a new `held` list: the ideas and bugs a change holds, each saying which change, or `tagged [building]`.
   - A theme that only held entries carry gets a group after the ranked themes. `themes` itself is untouched.
   - Rows of `items` are now picked by `rule != "nits"` rather than by having an id.
   - `startable`, `items` and the ranking don't change.
2. **`status`**. A new first line under `■ Next up`, `Not started: n · In progress: m`. `--all` names each waiting seed as `<id> <title> — waits on <ids>`, and skips a theme heading that would have nothing under it. `--json` gains the two numbers.
3. **The board** (`board.py`, `board.html`).
   - `count` is now `not_started`.
   - Three filters: `Not started` (where the drawer opens), `In progress`, `All`.
   - A waiting row sits in its theme's group and says `waits on …` with no copy button. A held row says `held by …`. The `Waiting` section is gone.
   - A row nobody has ranked gets an `unranked` tag.
   - Under In progress, no theme offers its "as one change" command.
   - The empty states say why the list is empty.
   - The button reads `<n> seeds not started`.
   - When a poll repaints the drawer, focus goes back to the filter pill that had it.
4. **Docs**. `docs/REFERENCE.md` (the Seeds, Next up, `status --json` and header passages) and `skills/status/SKILL.md`. `checks.md` holds R16's acceptance check, which the read-only list accepts (`off_list_checks()` returned `[]`).

## Prove it can fail
For each requirement I broke the code with Edit, ran the test by name, saw it fail on its assertion, restored the code with Edit, and reran it green.
- **R1:** counted `not_started` without the waiting rows. `test_not_started_counts_waiting_seeds_and_leaves_out_held_ones` failed with `7 == 8`.
- **R2:** set every group's `held` to `[]`. `test_every_open_entry_is_not_started_or_in_progress` failed on its row map.
- **R3:** dropped the quoted-title fallback in `waits`. The same test failed: `None` where it expected `'"Loose idea"'`.
- **R4:** no break needed; its named tests pass. But see the decision: two of them had to be edited.
- **R5:** removed `not_started` from `--json`. The first run failed with a KeyError, so I changed the test to use `.get`; it then failed on its assertion, `(None, 1) == (2, 1)`.
- **R6:** set `count` back to `startable`. `test_a_waiting_seed_counts_while_the_rest_are_held` failed with `0 == 1`.
- **R7:** made Not started leave out waiting rows. `test_the_drawer_opens_on_what_has_not_started` failed on the pill counts.
- **R8:** removed the `waits on` line. `test_a_waiting_row_sits_in_its_theme_and_says_what_it_waits_on` failed.
- **R9:** showed the theme's command under In progress. `test_a_held_row_says_what_holds_it_under_in_progress_and_all` failed.
- **R10:** dropped the no-priority condition. `test_an_unranked_row_says_so` failed because the `priority low` row got the tag.
- **R11:** put the old `open seed` label back. `test_the_count_opens_the_seeds_view_and_drafts_lead_designing` failed on its assertion. The browser test went red too, but on its wait for the new label (a timeout), not its assertion.
- **R12:** removed the refocus in `paintSeeds()`. `test_the_filter_picked_holds_across_polls_and_reopens` failed: focus was `None`.
- **R13:** swapped which filter says `nothing in progress`. `test_the_empty_filters_say_why` failed.
- **R14:** printed `startable` in the new line. `test_status_says_how_many_seeds_are_not_started` failed.
- **R15:** dropped `— waits on …` from the line. `test_status_all_names_each_waiting_seed` failed.
- **R16:** this is the `checks.md` check. I put `next_up.startable` back in REFERENCE.md and `sdlc.py accept 675` failed (exit 1), then passed once I restored it.

## Things to know
- R2's test feeds in an entry with no id by wrapping `inbox_entries`, because no heading the parser reads can produce one today.
- I also updated the existing tests that pinned old counts or words: count 4→5 and 3→4 on the fixtures (the waiting seed now counts), the `1 seed not started` label, `test_the_register_leaves_out_a_shipped_changes_seed`, the theme-heading test (rewritten for the new filters), and the empty `next_up()` dict. In the browser tests, the old Seeds count of 3 is now 4.
- REFERENCE.md's header passage said the Seeds button counts "the seeds you could start". That is no longer true, so it now says "the seeds not started".
- There is no `plan.md` content; the scaffold is left as it was.
- `notes.md` has two follow-ups:
  - `status` still hides the whole Next up section when every entry is being built and no nit is open, so the new line never shows then.
  - The id-less fallbacks may now be dead code.

- DECISION: [default: spec] R14 puts `Not started · In progress` first under `■ Next up`, but R4 says the Ready to build / Needs a decision printing tests pass unedited. Two of them (`test_status_prints_ten_then_counts_the_rest`, `test_status_splits_next_up_into_ready_then_decide`) find their lines by position. I changed only where each one splits the output, to just after the new line; every ranking assertion is unchanged. Going ahead with that unless told otherwise.
  - OPTION: edit the two split points — R14 holds as written, the ranking checks are unchanged, and the tests now also pin where the line goes; R4's "unedited" doesn't hold for these two
  - OPTION: print the line after the Themes block instead — both tests stay unedited; R14's "first line" doesn't hold, and the count sits below ten ranked lines
  - WHY: R4 is there to keep the ranking unchanged, and it still is; R14 is the specific instruction on where the line goes.

- UNTESTABLE: none
- PERSON: open the board on this repo and check the Seeds button's number equals `sdlc.py status`'s `Not started` number and `status --json`'s `next_up.not_started` (with the register as it stood on 2026-12-29, it reads 1), the maintainer
- PERSON: run `sdlc.py status --all` and check it names each waiting seed and what it waits on, the maintainer

## Evidence

- `uv run --group dev pytest -q tests/test_next_up.py`: 55 passed.
- The named `test_next_up.py` and `test_board.py` tests for 675 and the ones R4 names: 24 passed.
- `tests/test_sdlc.py -k "shipped_change_holds_its_seeds_until_close or dropped_change_frees_its_seed or next_up or Next"`: 10 passed.
- The other test files that read `next_up()` (`test_git_reads`, `test_inbox`, `test_register_github`, `test_status`, `test_register_move`, `test_autopilot`, `test_bugs`, `test_groom`, `test_factory_seed`, `test_folder_ignores`): 667 passed.
- `pytest -n 1 tests/test_board.py`: 677 passed, 4 failed. The four were old count and label expectations; after updating them, `-k` on those four passed (5 selected).
- `pytest -m browser tests/test_board_browser.py -k "register_count_opens or filters_from_the_left or header_reads"`: 3 passed in Chromium.
- `ruff check` and `ruff format --check` on the changed Python files: clean.
- `sdlc.py accept 675`: passed, no warnings. `off_list_checks()` on the change: `[]`.
- `factory.py check 675`: green, recorded at 2026-12-29T14:49:53Z; a rerun exited 0 with "already passed an earlier check… nothing ran".
- Docs search: `git grep -n "Not taken\|startable\|Ready to build\|Needs a decision\|waiting on earlier\|Waiting\b"` and `git grep -n "Seeds button\|seed filter\|Not taken\|startable\|open seeds\b"` over `docs`, `README.md`, `skills`, `plugins/factory/README.md`, `plugins/factory/skills`, `.sdlc/PRODUCT.md` and `AGENTS.md`. Each hit is now in line; `docs/FEATURES.md` and `docs/PROCESS.md` don't name the filters.
