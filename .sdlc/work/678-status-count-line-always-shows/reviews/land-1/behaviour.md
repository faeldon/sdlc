VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- The intent is Tier 1. Its Approach has two parts, and the diff does both.
  - `■ Next up` now prints whenever `nxt["in_progress"]` is nonzero.
  - `r["id"] or r["title"]` became `r["id"]` in `seed_command()` and `_next_themes()`, and 675's test no longer injects an id-less entry.
- I did not re-trace whether every register reader yields an id. The Approach makes that the builder's check before dropping the fallbacks, and the code review covers it.
- The gate record `build/round-1.gate.md` is `GATE: PASS` (`./check.sh --round --remote`, `Scope: round`). I did not run the suite again.

## Evidence
- I ran only the tests this change's findings rest on: `pytest tests/test_next_up.py -k "in_progress_with_nothing or every_open_entry or how_many_seeds"`. All 4 passed.
  - The new test `test_status_counts_a_seed_in_progress_with_nothing_else_to_put_forward` checks two things. With an empty register there is no "Next up" section. With one seed held by an open change, `status` prints `■ Next up: 0` followed by `Not started: 0 · In progress: 1`.
  - The reworked 675 test uses entries that all have ids.
- For the end-to-end path, I ran `scripts/sdlc.py status` in the worktree. It printed `■ Next up: 3`, `Not started: 6 · In progress: 5` and `Ready to build: 2`. The count line is there and the existing sections are unchanged.
