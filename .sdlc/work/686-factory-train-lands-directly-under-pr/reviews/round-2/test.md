VERDICT: PASS

Both branches of `_direct_resume()` that I kept last round now have tests.

- **No record (`landing.py` ~4130):** `test_a_mark_close_has_no_record_of_is_cleared_and_closed_afresh` kills the first direct close after the train writes its mark. The rerun uses the real `close --check`. It asserts that close is called once with `close 001 --way direct --approved`, that the mark is cleared, that the change is recorded as landed, and that `Close 001-aa` is on the remote. With the clear-and-continue branch deleted, the step would fall through to the refusal and exit 1, so the test's `code == 0` check would fail.
- **Unreadable (~4134):** `test_a_mark_whose_check_won_t_read_is_kept` monkeypatches `landing._close_check` to return `(1, None, "no JSON here")`. It asserts exit 1, `way_on == "/sdlc:close 001"`, the check's text in the refusal, no close call, the remote base unchanged, and the mark still `{"commits": 1}`.

A note on the unreadable test: its refusal path is shared with the "state is not direct" case. Deleting only the `shown is None` check would not change the outcome. The test does pin the mark being kept and the refusal text.

## Notes
- Command run: `pytest tests/test_land_direct_train.py -n 2` gave 32 passed.
- I did not open the round-2 gate record, only its tail. That tail shows the `claude plugin validate --strict` output ending in "Validation passed".
- `checks.md`: I did not review it this round.
