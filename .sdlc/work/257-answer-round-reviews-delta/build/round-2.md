I added tests for both kept changes and the nit. I reran every cited command just now, each on its own and unpiped, and all passed. Only test files changed this round, and the work is still uncommitted on HEAD `ada30d5`.

- **KEPT (test, the `ui`/`ux` rule): done.** `test_the_ui_reviewers_join_an_answer_round_by_its_delta` in `tests/test_factory_loop.py` sets `[ui]` on the base branch (`paths = ["web/"]`) and runs two cases:
  - The answer changes `web/page.html`: `missing` holds `ui` and `ux`.
  - The answer changes `src/b.py`: `missing` holds neither.
  - In both cases the round is narrowed and `security` is left out.
  - Round 1 touches `web/index.html` in both cases. Without it, round 1 would have run before the UI reviewers joined and would read as unsettled, which is correct but would hide the rule under test.
- **KEPT (test, round N-1 before `first`): done.** `test_an_answer_round_starting_a_restart_reviews_in_full` covers this. After a restart, a `decided` writes the restart's own round 4 with a vouched record. Round 3 comes before the run's `first` (4), so `verdicts` gives every reviewer, and the why is `round 3 isn't a settled round of this run`.
- **Nit (unvouched record before an append): done.** `test_an_answer_added_to_an_unvouched_record_records_nothing` in `tests/test_factory_agent.py` removes the record's line from the records ledger, then answers D2. `agent` returns `answered: false` and leaves the record as it was.

**Tests actually catch the bugs.** In the previous session I temporarily removed the UI branch and the `n - 1 < first` check from `answer_round()`. The `on-ui-paths` case and the restart test both failed, and I then restored the file from the copy made just before. That run isn't cited below because it was piped. The nit's test passed on its first run, since the code already handled that case.

**Results:**
- The three new tests (four cases): 4 passed.
- Both touched test files: 240 passed.
- `ruff check` and `ruff format --check` are clean.
- I didn't do a full suite run, since only tests changed and the gate runs the whole suite on this round.

`plan.md` is unchanged, and nothing was added to `notes.md`.

## Evidence

$ uv run --group dev pytest -q tests/test_factory_loop.py tests/test_factory_agent.py -k "ui_reviewers_join_an_answer or starting_a_restart or unvouched_record"
$ uv run --group dev pytest -q -n 4 tests/test_factory_loop.py tests/test_factory_agent.py
$ uv run --group dev ruff check tests plugins
$ uv run --group dev ruff format --check tests plugins
