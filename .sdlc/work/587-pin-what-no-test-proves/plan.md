# 587 — Plan

> Tier 1 with an Approach over three test files and one script, so a plan: what changes, in what
> order, and which test proves which part of the Approach.

## Files to change

- `tests/test_train.py`: `_ready()` gains `reported=False`, leaving out the build report, the
  snapshot and the reviews, so a `check` can run before the report exists, as a builder's does;
  one new test drives that change through a train.
- `tests/conftest.py`: the fake `gh` gains `FAKE_GH_LAG`: while it is set, `issue list` answers
  from the issues as they stood at the first listing made under it, as a search index that hasn't
  caught up with any write since.
- `tests/test_register_github.py`: one new test, a filing and a retirement each stopped after
  every write in turn and rerun under a lagging listing.
- `tests/test_pull_request.py`: the star run in `test_prose_with_no_pair_is_sent_as_it_is`, every
  case run in a child Python under a time limit.
- `scripts/register_github.py`: `_Run.once()` loses its `sending` skip and the three `landed()`
  readers it called (see *Decisions*); the module docstring says so.

Reused: `factory.cmd_check()`, `factory.cmd_snapshot()` (its `take_check()`),
`train.land_rest_for()`, `drive_train()`, `_landed_gate_text()`, `factory.changed_digest()`;
`_commit()`, `_edit()`, `_writes()` and `_holders()` in the register tests.

## Work order

1. **The star run.** The case and the bound; proved by putting `*` back in `[-+]`.
2. **The lagging listing.** The fake's lag, then the test; proved by removing each skip in turn.
   The `done` skip makes it fail; the `sending` skip can't (its `landed()` reads the same view
   `plan()` read, and each caller has already returned when that view holds what it looks for),
   so it goes, with the existing rerun tests still green.
3. **The digest.** `_ready(reported=False)`, then the test; proved by letting
   `_changed_with_fork()` take in the change folders.

## Tests

- Approach 1 (the digest): `test_a_remote_round_gate_taken_before_the_report_runs_land_rest`.
- Approach 2 (the skips): `test_a_lagging_listing_reruns_no_landed_write`.
- Approach 3 (the star run): `test_prose_with_no_pair_is_sent_as_it_is`'s new case.

## Rollback

Nothing outside the repo: tests and one dead branch removed. `git revert` undoes all of it.

## Decisions

- The `sending` skip goes and the `done` skip stays: raised as a `[default]` decision in the
  round's report.
