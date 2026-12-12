---
id: 344
slug: rework-spend-by-cause
kind: plan
created: 2026-12-12
updated: 2026-12-12
---

# 344 — A factory change's rework spend is split by what sent the build back · plan

> Written by the builder after reading `scripts/factory_records.py` (`spend_rows()`, `KEPT_RE`,
> `REVIEWERS`), `scripts/retro.py` (`_cost()`, `_coverage()`, `_cost_text()`,
> `_coverage_lines()`, `INSIGHT_DATA`, `insight_bundles()`), `factory.py`'s `ROUND_PURPOSE`,
> `TASK_PURPOSE` and `purpose_of()`, and the cost tests in `tests/test_retro.py` and the pins in
> `tests/test_modules.py`.

## Files to change

- `scripts/factory_records.py`: `spend_rows()` gains `task` and `round` on each row (additive);
  new `ROUND_PURPOSE` (copied from `factory.py`, same name), `REWORK_CAUSES` (core's own) and
  `rework_causes(show, rows)`; a docstring paragraph stating the sharing rule. Reuses `KEPT_RE`,
  `VERIFIED`, `REVIEWERS` and `_json_rows()`; `fractions.Fraction` for exact weights.
- `scripts/retro.py`: `_cost()` calls `fr.rework_causes()` per change with the `show` it already
  has, and adds `waste["rework_causes"]` (with `_coverage()`); `_cost_text()` gains the
  `Rework by cause:` line; `_coverage_lines()` gains the `rework by cause` line. No new insight
  path: `"cost"` is already in the Cost pillar's `INSIGHT_DATA`.
- `tests/test_retro.py` (tests): R1–R10, R12.
- `tests/test_modules.py` (tests): the new names join `RECORD_NAMES` (R11).
- `docs/REFERENCE.md`: the *Retrospectives* `cost` paragraph names `waste.rework_causes`, its
  causes, the sharing rule and the missing reasons.
- `docs/RETRO-SCORECARD.md`: *waste share*'s status notes rework split by cause.

## Work order

1. **The split of one run (R1, R2, R4, R5, R6).** `spend_rows()` rows carry `task`/`round`;
   `rework_causes()` for `rework`, `decided` and `direct` rows and the largest-remainder split;
   unit tests over `_run({...})` folders (portable, no git). `RECORD_NAMES` gains the names.
2. **Follower rounds (R3).** `build`/`review`/`arbitrate` rows in the `rework` part take round
   R−1's sending map; unit test.
3. **Retro's block (R7, R8, R12).** `_cost()` sums causes over the weighed changes, with `n`,
   coverage and `missing_because`; a scratch-repo test, plus the with/without `verified.md` test.
4. **The report and bundle (R9, R10).** `_cost_text()` and `_coverage_lines()`; a
   `retro_report` test and an `insight_bundles` test.
5. **Docs.** REFERENCE.md and RETRO-SCORECARD.md.

Where the build fills in what the spec's design leaves open (all additive):

- Each entry `rework_causes()` returns also carries `why`, the reason its share is `unattributed`
  (None when it has none). Only the module reads `verified.md`, and retro needs that reason for
  `missing_because`. The reasons are the module's `REWORK_MISSING` tuple, in the spec's priority
  order, and it joins `RECORD_NAMES`. A rework row whose task is none of the six, or whose round
  has no sender, gives `no round sent it back`.
- `waste.rework_causes` nests the per-cause figures under `causes`, beside `n`, `coverage` and
  `missing_because`, so a cause's name never sits among those keys. `n` is the weighed changes
  with a rework run, all of whose dollars the block covers, `unattributed` included.
- A run with no dollars puts `0.0` under each cause it shares, so it still counts in `runs`.
- `ROUND_PURPOSE` joins the names `test_every_shared_name_is_the_factorys` must find shared.

## Tests

- R1: `test_a_rework_run_is_shared_by_its_kept_lines`: two `code` KEPT, one `test` KEPT, one
  `security` DROPPED; $0.90 → code 0.60, test 0.30, no security.
- R2: `test_an_answer_or_direction_run_counts_wholly_under_its_cause`.
- R3: `test_a_later_rounds_review_is_shared_by_the_runs_that_sent_it_back`.
- R4: `test_rework_with_no_arbiter_record_is_unattributed` (no `reviews/` folder, no error;
  also no task/round, unknown task, no sender, KEPT role outside `REVIEWERS` → `other`).
- R5: `test_shares_add_to_the_runs_cost_by_largest_remainder` ($0.10 three ways, minutes too,
  `usd` None).
- R6: `test_only_the_rework_part_is_split` (dropped change, rerun of a rework).
- R7, R12: `test_retro_splits_rework_spend_by_cause` (scratch repo; `_state` unchanged; sums equal
  `parts.rework`; `rounds`, `changes`, `n`, coverage; empty window gives no causes and `n` 0).
- R8: existing cost tests unedited, and `test_rework_causes_change_no_other_cost_figure`.
- After round 1's review: `test_rework_causes_count_rounds_sent_back_and_add_up_exactly` (R7: a
  three-way split adds up to the part at six places, `rounds` 3 over `changes` 2, no round for a
  share sent back by none, a change `waste` leaves out moves nothing),
  `test_a_first_rounds_answer_sends_the_next_round_back` (R3: a `build`-part sender, a later
  round's `build` follower), `test_the_leftover_goes_to_the_largest_remainder` (R5) and
  `test_other_and_unattributed_print_last_whatever_they_cost` (R9).
- `test_the_report_greys_a_thin_headline` gains the `rework by cause` coverage line R9 adds.
- R9: `test_the_report_shows_rework_by_cause`.
- R10: `test_the_cost_bundle_carries_rework_causes`.
- R11: `tests/test_modules.py` as is, with the names added.

## Rollback

`git revert` undoes it all: nothing is written outside the repo, `costs.jsonl` is unchanged, and
no trailer or record gains a field. A retrospective report committed while this was in carries a
`Rework by cause:` line; it stays as history and needs no undo.
