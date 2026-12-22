# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

- [x] Clicking a deploy card on the board opens nothing, and the board then misses a change. `paintDeploy()` in `scripts/board.html` writes to `$("d-needs")`, which 457 renamed `d-yours` in the markup, so it throws. `openDeploy()` has set `open` by then, so the next poll whose state changed throws in `render()` after it stored the new key: the status line says the board isn't answering, and the poll after says `live` over columns that never took the change. Fix: `$("d-needs")` → `$("d-yours")`, and take the `xfail` off `test_the_deploy_drawer_is_built_by_h`, which passes with that one edit. This change's constraint keeps the page as it is. → dropped: the same bug as the `pre-existing:` item, which files it once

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

- [x] pre-existing: scripts/board.html:1940: `paintDeploy()` writes to `$("d-needs")`, but the markup's id is `d-yours` (line 523), so clicking a deploy card throws. This is the same bug as the builder's D2 and the unticked line in `notes.md`, so file it once. The fix is that one word, plus removing the `xfail` on `test_the_deploy_drawer_is_built_by_h`. → bug: 2026-12-22-10
