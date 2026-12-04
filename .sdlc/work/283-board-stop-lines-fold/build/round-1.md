On a stopped-early card, nothing is red any more, and a card's unreadable-file problems now fold under it like a stop's. The change is built and left uncommitted. The board tests, the browser tests, ruff and `sdlc.py vet` all pass.

## Slices built (Tier 1, with `plan.md` since it touches more than a couple of files)

1. **Stopped-early reasons.** In `scripts/board.html`, a new `earlyReasons(p)` gives each reason in plain words. `progressRow()` now draws them as a grey `state` line instead of a red `flag`:
   - **One reason:** `stopped early: <reason>`, in full, with no fold.
   - **More than one:** `stopped early, for the approver: N reasons`, plus a fold under the card (`N reasons it stopped early`) that opens to each reason.

   `fold()` now takes a key, a summary and its items, so one card can hold both folds. The early fold's key is `<change> early`, so a poll keeps it open.
2. **A card's own problems.** `c.problems` are no longer one red `flag` each. They go into the card's problem fold beside a stop's or a landing's. A problem always puts the card under Needs you, and `needs_of()` (unchanged) words each one as `fix: <problem>`. Left alone, the red `needs you:` line would repeat every problem in full, so the page draws those entries as one counted `fix its N problems`.

`column()`, `needs_of()` and `board.py` are unchanged, and every node is still built with `h()` / `textContent`.

## Fixture
- **New `014-draft-notify`:** a factory run at `approve`, round 2, with one `- STUCK:` and one `- UNTESTABLE:`. It sits in Building with two reasons to fold.
- **New `011-draft-preview/findings.md`:** an `## Evidence` `$` line with a long chained command and no `exit:`. Card 011 now has two problems, one of them long with a code span that gets cut.

## Tests added or changed, and what they prove
- **`test_board_browser.py::test_a_stop_early_is_a_state_line_and_folds`** (new): 014 has no red line. Its state line counts 2 reasons, and its fold opens to both in full without opening the drawer. A single reason through `progressRow()` gives one line in full.
- **`test_board_browser.py::test_a_cards_problems_fold_under_it`** (new): 011 has no `flag`. Its only red line is `needs you: fix its 2 problems`, and its fold says `2 problems` and opens to each problem in full, with the long command cut to its first words.
- **`test_board.py::test_an_early_stop_shows_on_the_card`**: now checks the early lines use `state`, never `flag`.
- **`test_board.py::test_a_needs_card_names_what_it_needs`**: now checks the counted `fix` need.
- **`test_board.py::test_the_board_fixture_shows_every_card_state`**: now asserts the fixture holds the stopped-early card and the long problems.

Both new browser tests failed first for the expected reason: 2 red `.flag`s on each card. `test_an_early_stop_shows_on_the_card` also failed before the code changed.

## Runs
- The board, browser, UI-fixture, evals and nothing-local test files under xdist: 455 passed, 29 skipped. Some browser tests may skip under xdist, so I ran the next command on its own.
- `tests/test_board_browser.py` alone: 6 passed.
- ruff check and format on both test files are clean, and `sdlc.py vet` reports 0 problems.

## Plan and notes
- `plan.md` now also lists the counted `fix` need on the `needs you:` line, the `REFERENCE.md` edit and the updated needs test.
- I also updated `docs/REFERENCE.md`'s board paragraph to describe the early-stop line and both folds.
- Nothing was left in `notes.md`.

- DECISION: [default] With a single stopped-early reason, draw one grey line in full and no fold (the intent's open question). Going ahead with that unless told otherwise.
  - OPTION: one line, no fold — the reason is readable at a glance; a fold holding one item hides it for nothing
  - OPTION: always fold — the same shape whatever the count; one extra click to read a single reason
  - WHY: the intent's Outcome folds "when more than one"
- DECISION: [default] Draw the `needs you:` line's `fix: <problem>` needs as one `fix its N problems` on the board page, leaving `needs_of()` and `status` unchanged. Going ahead unless told otherwise.
  - OPTION: count them on the page — the long text isn't repeated in red; the full text is one click away in the fold
  - OPTION: keep the needs line as `needs_of()` words it — no page rewording; each problem shows twice, in full and in red, which is the noise this change set out to stop
  - WHY: the Outcome's "one line naming how many"; the constraint keeps `needs_of()` unchanged, not the page's drawing of it

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n auto tests/test_board.py tests/test_board_browser.py tests/test_factory_ui.py tests/test_evals.py tests/test_nothing_local.py
$ uv run --group dev pytest -q tests/test_board_browser.py
$ uv run --group dev ruff check tests/test_board.py tests/test_board_browser.py && uv run --group dev ruff format --check tests/test_board.py tests/test_board_browser.py
$ uv run --quiet --script scripts/sdlc.py vet
