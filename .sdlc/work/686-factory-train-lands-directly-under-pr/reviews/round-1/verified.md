Both branches of `_direct_resume()` are untested, and the function's code shows each one does what the change says it does. Keep.

- KEPT: test: C1: tests/test_land_direct_train.py: `_direct_resume()`'s "no record" branch (mark cleared, step goes on as a first direct close) and its unreadable branch (mark kept, refusal naming `/sdlc:close <NNN>`) have no test. Only the "record found" case is covered.

## Notes
- I ran nothing. I read `_direct_resume()` at `landing.py:4120-4140` and the test file's `def test_` list.
- The only test that reaches `_direct_resume` is `test_a_direct_close_stopped_after_its_push_is_finished_on_rerun` (line 519), the "record found" case. `test_a_direct_close_the_train_never_heard_finish_is_recorded_landed` (line 600) is a different path, where close's `Close` is found on the base. No test mentions "no record" or the unreadable reading.
- Deleting either branch would leave the suite green.
