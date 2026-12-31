VERDICT: PASS

## Notes

The change does what the intent says, and I found nothing blocking.

**Outcome by outcome:**
- **An entry just filed shows at once.** `_Run.once()` records each issue written, including one just opened, through `_touched()`. The write path already ends with `fresh()` (register_github.py:1140), which now reads those issues directly in place of the listing. Covered by `test_a_filed_entry_is_read_at_once` (an idea, a nit on its theme's issue, a nit on a new issue).
- **Edits, retirements and taken or given-back seeds.** Covered by `test_an_edit_shows_its_new_text_at_once`, `test_a_retired_entry_is_gone_at_once`, `test_a_taken_seed_shows_its_change_at_once` and `test_a_seed_given_back_shows_as_the_seed_at_once`.
  - A retired issue read directly comes in with state `CLOSED`, and `view()` skips it.
  - Other readers of the copy are not hurt by closed issues in it: `entries_of()` only gets more history, and `ids_used()` doesn't read the copy at all.
- **A later read inside the window doesn't bring the old state back.** Each test calls `fresh()` a second time and checks again.
- **An issue that can't be read fails no write.** Covered by `test_an_issue_that_can_t_be_read_keeps_the_listing`, using the new `FAKE_GH_FAIL=view`.
- **With nothing written lately, no extra calls.** `test_nothing_written_lately_reads_no_issue` checks four cases (no `wrote`, an old one, a damaged one, a damaged time) against the fake's call log.
- **`wrote` survives a failed list read.** Covered by `test_a_failed_read_keeps_what_was_written`.
- **Constraints.**
  - No new file, config key or command.
  - `copy_only()` still keeps the board's readings off GitHub, because `_holders()` returns the copy before it would call `fresh()`.
  - A copy from an older version reads as having no `wrote`. An older version reading the new copy just ignores the extra key.

**Two things the builder added beyond the Approach, both justified:**
- `give_back()` now refreshes the copy after its edit, as `adopt()` already did. Recording the issue alone would not have reached readers, who keep using the copy for five minutes.
- An issue read directly is kept out of the copy unless the listing had it or it carries a register label. Without this, posting a verdict on someone else's issue would have put that issue in the copy. `test_a_post_is_read_directly_and_a_strangers_issue_left_out` covers it.

**The edited 737 test is fine.** Stubbing out `_wrote` keeps `test_a_run_with_nothing_in_dispute_reads_no_issue` checking what it was for: a clean run's own checks read no issue. The REFERENCE.md sentence was reworded to match.

**Cost.** A write that touches many issues (moving a whole register to issues, say) makes the `fresh()` that ends it read each of them directly, one `gh issue view` each. Repeat reads within five minutes do the same, but readers that only show use the young copy and don't trigger them. This is the "one read per issue just written" the intent accepts, so it isn't a finding.

**Done well:**
- `fresh()` reloads `wrote` just before it saves, so an issue `_touched()` records while a read is running isn't lost.
- `_wrote()` rejects a damaged entry (a key that isn't a number, a time that isn't a time) instead of crashing on it.
- The build report's break-it-and-watch-it-fail list covers every recording site.

- NIT: [correctness] scripts/trackers/github.py:1105: `issue()`'s docstring says "The register reads it three ways", but `fresh()` now reads it a fourth way, for each issue written in the last `REGISTER_EVERY` seconds (783). Add that one to the list {docs S med}
- NIT: [correctness] tests/test_register_github.py:2902: `test_a_seed_given_back_shows_as_the_seed_at_once` runs without `FAKE_GH_LAG`, so it shows that `give_back()` now refreshes the copy, but not that its `_touched()` call does anything. The builder said so. Running it with the lag would show the issue is read directly after a give-back {tests S low}

**What I ran:** the change's named tests on one worker: `uv run --group dev pytest -q -p no:xdist tests/test_register_github.py -k "at_once or can_t_be_read_keeps or nothing_written_lately or failed_read_keeps or strangers_issue or just_opened or nothing_in_dispute"`, 16 passed. I read the gate record `build/round-1.gate.md` (PASS, Scope: round) and ran nothing else.
