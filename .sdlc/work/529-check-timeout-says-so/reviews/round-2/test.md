VERDICT: PASS

## Notes

- **Kept change, done:** *The skills name a timeout* in `checks.md` now joins each file's lines and squeezes its spaces before grepping `timed out and at what limit` and `Timed out: <name>`, so a rewrap can't break it.
- **Nit, done:** `test_a_rebased_change_runs_its_checks_again_before_its_review` in `tests/test_land.py` now compares the whole `problems` list with the exact sentence, `: ship it by hand` included. Dropping that suffix would fail it, so R11's real-failure wording is pinned. It sits in `test_land.py` rather than at `tests/test_train.py:1469`, which covers the point just as well.
- **Coverage:** the only code path this round touched is that assertion. The mapping of requirements to tests from round 1 stands, and its one gap (R11) is now closed.
- **`checks.md`** (read, not run):
  - *The limit is documented*: I expect it to pass on this build and fail if the prose is reverted. Its multi-word greps now join lines first. The remaining one-line grep, `^timeout = 300 .*1 to 1800`, targets a config line in a code block. It only reads files.
  - *The skills name a timeout*: I expect it to pass on this build and fail if the prose is reverted. It only reads files.
- **Run:** I ran no tests, since no finding rests on one. `build/round-2.gate.md` records `./check.sh --round` with `Verdict: PASS`, `Exit: 0`, `Scope: round` and `Tree: unchanged`. The last 80 lines it keeps are plugin validation output, so no test count is recorded there.
