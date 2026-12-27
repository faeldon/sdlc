VERDICT: PASS

- FINDING: The reworded docs still call `agent` "the one place" the factory runs `claude`, then list seed-spec and autopilot as included. `AGENTS.md`, the README and `landing.py` all do this. The outcome asked for "`agent` and `seed-spec` are where it runs one". A cleaner wording would drop "the one place" or say "the places". This stops nothing.

## Notes
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- The spec names no end-to-end command beyond `unseen_cases()`'s behaviour. I ran the closest path, the new test plus the neighbouring landing tests, and did not run the whole suite. The gate record `build/round-1.gate.md` holds that: it shows PASS on attempt 1, and attempt 2 also shows `Exit: 0`. I did not read to the end of the record.
- The diff matches the Approach:
  - `unseen_cases()` builds `seen` from `block_items()`, keeping only the `Skills' cases` head.
  - It compares each result line bare of its `  - `, so it matches the items.
  - A missing record or entry leaves every result unseen.
- The `AGENTS.md` diff is mostly a reflow of the one paragraph, with the content change in its first lines.

## Evidence
I read the working-tree diff against HEAD: `landing.py`, `AGENTS.md`, the factory README and `tests/test_land.py`.

I ran `uv run --group dev pytest -q -n 2 tests/test_land.py -k "unseen or cases_result_is_seen or cases_unseen or single_line_land"`. It gave 2 passed in 0.37s. The new test `test_a_cases_result_is_seen_only_under_its_own_head` covers four cases:
- The same words under a `Shown at landing:` head are reported unseen.
- The same words under the `Skills' cases` head are reported seen.
- No record leaves the result unseen.
- An empty record leaves the result unseen.

I didn't check that the test fails against the old code, since the old code isn't checked out here. By the diff it should fail, because the old code compared whole lines against everything in the block.
