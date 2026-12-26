VERDICT: PASS

No findings. Both real cases match history, and each requirement has code and a test that would fail without it.

## Notes
- Round 1 requirements, walked against the diff:
  - 586's skip line, copied as written (backticks and closing stop kept), reads as `("behaviour", <its reason>)`. It is checked against `d048a465^`.
  - 590's prose mention reads as `([], None)`: no skip and no problem. Its text is also copied from history.
  - Other real skip lines: `git grep` finds only 586's, and the same text appears in `f833adf2`.
  - Invented edge cases (bad separator, reviewer named twice, `none`, fenced line) are kept, and `test_a_report_s_skip_lines_are_read_in_every_shape_a_model_writes` keeps the backtick and ` — ` / ` - ` shapes.
- The old invented bare-reviewer `:` line was dropped from that test, because 586's real line tests the same shape. This follows the spec's "drop one only where a real case now tests the same shape".
- `skipped_reviews()` is unchanged, as the spec asked, and no real line misreads.
- Both real cases carry the change number they came from in a comment and in the case id.
- I read the gate record, `build/round-1.gate.md`, and it is `PASS`. I ran `pytest tests/test_run_records.py -k "skip or real_builder"`: 9 passed. I did not run the gate.
- D1 in `decisions.md` is the builder's open report that the remote gate fails an unrelated autopilot test. It is not about this diff, and I raised nothing on it.
- NIT: tests/test_run_records.py:60: the 590 case's pair-less expected value `[]` is easy to misread as "no case". Say in the id or comment that `([], None)` is the whole expectation. {tests S low}
