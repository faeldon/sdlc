VERDICT: PASS

The spec names no end-to-end command, so I ran the closest path: the three new tests, the only tests this change adds. All 27 test cases passed (the star-run test is parametrized).

## Notes
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- The gate record `build/round-1.gate.md` is green, with `Scope: round` and exit 0. I did not run the gate again.
- Removing `_Run.once()`'s `landed` skip matches the intent's alternative: drop the skips if `plan()`'s fresh read already covers them. The `register_github.py` docstring and `once()` docstring record the reason, as the intent asks.
  - Every filing and posting step reads the fresh view before it writes. Every other `once()` caller already passed `lambda: None`, so removing the skip changes nothing for them.
- The new lagging-listing test says openly that the write whose answer was lost can't be shown by the record or by a lagging listing. That is a stated limit of the test, not a failure of the spec.
- I did not mutate the code to confirm each new test fails when its guarded behaviour breaks. I only ran them on the current code.

## Evidence
- I ran `uv run --group dev pytest -q` on three tests:
  - `tests/test_register_github.py::test_a_lagging_listing_reruns_no_landed_write` (the filing and retirement cases)
  - `tests/test_pull_request.py::test_prose_with_no_pair_is_sent_as_it_is`, which includes the new `"Fix:\n" + "* " * 40 + "x"` case
  - `tests/test_train.py::test_a_remote_round_gate_taken_before_the_report_runs_land_rest`
- The result was `27 passed in 18.48s`.
- The diff matches the intent's three items.
  - **Digest test:** `test_train.py` takes the remote round gate before `round-1.md` exists, writes the report and reviews, then lands with `land_rest`. It asserts that the `Changed:` digest matches and that `land_rest` ran instead of `check`. It also asserts that `.sdlc/work/` is in neither path list.
  - **Lagging-listing test:** `conftest.py` gains `FAKE_GH_LAG`, a listing that stays at its first reading. The test stops each write in turn, reruns, and asserts that no earlier landed write is sent again.
  - **Star-run case:** the `defused()` call runs in a child process killed after 30 seconds, so a regression fails the case instead of hanging the gate.
