I've rerun both test commands without a pipe, and both pass. The fix is in place: `status`'s Next up now leaves out the cheap (cost-S) nits that an open change or a seed draft already takes in. A theme whose cheap nits are all taken gets no line, and a theme with some taken counts only the rest. I didn't run the full suite; the gate runs it on this round. Nothing is committed.

**What changed.** In `next_up()` in `scripts/sdlc.py`, the `nits` rule now drops any nit whose id is in `taken_ids` before it builds the theme lines. `taken_ids` is the set the theme groups and the `startable` count already use. Untaken nits keep the same title and command, and `startable`, the theme groups and the `being built` count are unchanged. No `plan.md`: this is a Tier 1 change touching two files.

**Test added.** `tests/test_next_up.py::test_the_nits_lines_leave_out_the_nits_an_open_change_takes` sets up an open change, `009-tidy`, whose `Nits taken in:` line takes two nits:
- **[style]:** its only cheap nit is taken, so its line is gone.
- **[tests]:** one of its two cheap nits is taken, so it shows `[tests] 1 open, cost S`.
- **[robustness]:** nothing takes its nit, so it shows as before, command included.

It checks `next_up()`'s items and also `status --json`'s `next_up.items`.

**Proof it can fail.** Before the fix, the test failed on its assertion: it got `[style] 1 open` and `[tests] 2 open`. With the fix in, I removed the `taken_ids` filter again with an Edit, and the test failed on the same assertion. I put the filter back and it passed.

**Tests run.** The new test passes (1 test). It also passes with the rest of `tests/test_next_up.py`, `tests/test_nits.py` and the board's nits register test: 64 passed. Ruff check and format are clean on both files.

**Docs.** No doc restates the count. `docs/REFERENCE.md` around line 941 describes the nits line's command, and it is still true. It doesn't mention that taken nits are left out, but I didn't add that because the intent says no other file changes. Nothing went into `notes.md`.

No decisions raised. UNTESTABLE: none.

## Evidence

```
$ uv run --group dev pytest -q tests/test_next_up.py::test_the_nits_lines_leave_out_the_nits_an_open_change_takes
$ uv run --group dev pytest -q tests/test_next_up.py tests/test_nits.py tests/test_board.py::test_the_register_gives_nits_the_ready_group
$ uv run --group dev ruff check scripts/sdlc.py tests/test_next_up.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_next_up.py
$ git grep -n "pay down" -- README.md docs skills
```
