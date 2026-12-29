VERDICT: PASS

Every requirement R1–R16 has code, and each has a test or the `checks.md` docs check that would fail without it. The gate record (`build/round-1.gate.md`) is green, and I ran no tests of my own.

I did not review `.sdlc/work/675-seed-filters-say-where-each-seed-is/build/round-1.evidence.md` against the report.

## Notes
- DECISION D1 (the builder's default) is open. It edits the two split points in `test_status_prints_ten_then_counts_the_rest` and `test_status_splits_next_up_into_ready_then_decide`, so R4's "unedited" doesn't hold for them. I agree with the default: R4 exists to pin the ranking, and the ranking assertions are unchanged.
- NIT: docs/REFERENCE.md:1540: the edited line runs past the doc's wrap width, so the paragraph is badly wrapped. {style S low}
- NIT: scripts/sdlc.py (`print_status`, `--all` waiting lines): a waiting seed that a draft holds prints `waits on <ids>` in `status --all`. This matches R15's wording and its test register. The board says `held by` for the same row, so the two surfaces word it differently. {docs S low}
- Done well:
  - One count, `not_started`, is built from the same rows the drawer filters, so the button, `status` and `--json` can't disagree.
  - `startable`, the ranking and the `items` order are untouched.
  - The drawer builds every new node through `h()`, and `paintSeeds` now restores filter-pill focus after a poll.
