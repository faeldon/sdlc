VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change (Tier 1), so there are no acceptance checks to read.
- The intent's Approach names no end-to-end command. The closest path is the tests' own, which drive the real `land`, `land --patched` and `agent` commands against scratch repos.
- I didn't run the test that ends with a stray file in the worktree, and I didn't check that each new test fails on the old code. Checking that would have meant setting the code aside, which I'm not allowed to do. I didn't run the full suite either. The gate record covers it.

## Evidence
- The gate record `build/round-1.gate.md` shows `GATE: PASS` for attempt 1. It ran `./check.sh --round --remote` with `Scope: round` and exit 0. I didn't run the gate again.
- I ran `tests/test_land.py`, `tests/test_patch_round.py` and `tests/test_patch_lifecycle.py`, filtered with `-k "patch or amend or stray or review"`, with 2 workers (`SDLC_CPUS=2`). 120 passed.
- I then ran the four tests this change added by name. 9 passed, because some are parametrized.
  - `test_a_refused_amend_is_made_by_the_next_landing` covers the first Outcome item. A refused amend is made by the next landing.
  - `test_a_stray_there_as_a_patch_round_opened_is_refused` covers the second item. It is parametrized `when`, which matches the "before the first round" and "between two rounds" cases.
  - `test_a_file_an_earlier_patch_round_wrote_lands` covers the third item. It is parametrized `first`, which matches the "an earlier round wrote it" and "a stopped round wrote it" cases.
  - `test_a_persons_round_reviews_again_only_after_an_edit` covers the fourth item. A reviewer's reply is asked for again only after an edit.
- The diff touches `patch_round.py`, `landing.py`, `factory.py`, the factory README and the tests, as the intent's Affected section says.
