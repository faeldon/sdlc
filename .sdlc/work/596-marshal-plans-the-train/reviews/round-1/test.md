VERDICT: PASS

I mapped every requirement to a named test and the tests exist. The gate record is green: `./check.sh --round --remote`, scope `round`, exit 0. I ran the marshal, fault, ruling, failure and plan tests in `tests/test_train.py`, plus the R23 patch-gate test and the R17 landing-question test. All 31 passed. I did not run `checks.md` or the whole suite.

## Notes

- **Coverage.** R1–R24 each have a named test in `tests/test_train.py`, `test_patch_round.py`, `test_land.py`, `test_metrics.py` or `test_retro.py`. Every test name the spec lists exists exactly once.
- **Tests that can fail.**
  - `test_a_patch_gate_may_run_round_remote` loops over `round_check` and `check`. It asserts the remote ran only for the round scope, and that the remote's answer stood in for the round check.
  - `test_with_no_marshal_reply_the_train_lands_as_today` uses a fake `claude` that exits 1. It also compares the landed and ejected sets against a pre-marshal state (`_strip_marshal`), so a train that stops or lands a different order fails.
  - `test_a_ruling_reads_in_the_shapes_agents_write` has six shapes that should read and four that shouldn't.
- **Reader of agent-written text.** The ruling reader covers backticks, bold, indentation, lowercase keywords, numbers or folder names, and a trailing period. It is tested on shapes written by hand, not copied from real replies, but `marshal.md` fixes the reply's shape, so I left it as is.
- **`checks.md`** has three sections, which I read and did not run.
  - `marshal-goal` collapses whitespace and greps short sentences from the agent file.
  - `marshal-docs` collapses whitespace first, so a rewrap won't break it. It spans the README, Step 3, Step 4 and `resume.md`.
  - `round-diffs-cite-d1` checks the docstring text and that "(581 R15)" is gone.

  I expect all three to pass now and fail on a revert.
- **Command run:** `uv run --group dev pytest -q -n $SDLC_CPUS` on the tests named above: 31 passed.
