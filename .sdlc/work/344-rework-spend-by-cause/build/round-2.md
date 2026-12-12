I addressed all seven KEPT findings from round 1: two code fixes in `scripts/retro.py` and five new tests. The named tests below pass; I didn't rerun the full suite, which the gate runs next. Your evidence check rejected one command because my earlier run of it was chained after a file edit, so I ran it again on its own: 18 passed.

- **code, retro.py:921 (rounding).** Each cause's dollars now keep six places, the same as each share, so the causes add up to `waste.parts.rework.usd`. `_rework_text()` rounds to four places only for the printed line. `test_rework_causes_count_rounds_sent_back_and_add_up_exactly` failed on the old code (0.5333 where 0.533334 was expected) and passes now.
- **code, retro.py:924 (`rounds`).** `rounds` now counts only shares with a round sent back (`sent` is not None). In the same test, change 003's only rework run has no sender, and it gives `unattributed` `rounds` 0 with `runs` 1. That was red before the fix.
- **test, R3 senders outside the `rework` part.** `test_a_first_rounds_answer_sends_the_next_round_back` has a first-round `decided` run with purpose `build`. It asserts that round 2's review and round 2's `build` follower both go wholly to `answer`, with `sent` 1. It passes on the current code because the code already does this. It would fail if `senders` were limited to `rework`-part rows.
- **test, R7 `rounds` vs `changes`.** In `_rework_more`, `code` has two rounds sent back in 001 and one in 002, and the test asserts `rounds` 3 and `changes` 2.
- **test, R9 order.** `test_other_and_unattributed_print_last_whatever_they_cost` renders a block where `other` ($3.00) and `unattributed` ($5.03) cost the most, and asserts they print last. The same test checks the 4-place display rounding, and it was red before that change.
- **test, R5 largest remainder.** `test_the_leftover_goes_to_the_largest_remainder` splits $0.10 over one `code` line and two `test` lines, and gets `code` 0.033333 and `test` 0.066667. It passes on the current code. It would fail under a rule that only broke ties by order.
- **test, R7 same changes as `waste`.** Change 004 in `_rework_more` has a row with no purpose and a $0.50 rework run with a `code` KEPT line. The test asserts the rework part and the causes leave it out: `n` 3, `code` `changes` 2, and the sums match `parts.rework`.

`docs/REFERENCE.md` now says `usd` keeps six places and that a share no round sent back counts in no round. `plan.md`'s Tests section lists the new tests. Nothing was added to `notes.md`, and I raised no new decisions this round.

**Test runs**
- rework, cost, waste and coverage tests in `tests/test_retro.py`: 26 passed.
- the portable new tests: 5 passed.
- ruff check and format on `scripts/retro.py` and `tests/test_retro.py`: clean.
- the feature-map and nothing-local tests: 18 passed.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n auto tests/test_retro.py -k "rework or cost or waste or bundle or report_s_sections or largest_remainder or greys_a_thin_headline or coverage"
$ uv run --group dev pytest -q -m portable tests/test_retro.py -k "first_rounds_answer or leftover_goes or print_last_whatever or kept_lines or largest_remainder"
$ uv run --group dev ruff check scripts/retro.py tests/test_retro.py && uv run --group dev ruff format --check scripts/retro.py tests/test_retro.py
$ uv run --group dev pytest -q -n auto tests/test_feature_map.py tests/test_nothing_local.py
