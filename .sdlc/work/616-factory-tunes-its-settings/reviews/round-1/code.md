I'm finishing the review. I read the spec, `tuning.py`, the `factory.py`, `run_records.py` and `retro.py` diffs, the skill and `checks.md`. I didn't run any tests. I only read the round-1 gate record, which shows PASS.

VERDICT: PASS

## Notes

- Requirements R1 to R20 each have code and a test, or a `checks.md` check for the prose rules (R17 and R20).
  - `tests/test_factory_tune.py` has a test named for each requirement in R1, R3 to R14 and R16. Its tests also include `test_tune_lists_every_key_once` (R2) and `test_tune_flags_go_with_commit` (R14).
  - The skill's frontmatter and `allowed-tools` match R15.
  - `spend_rows()` gains an `effort` field, which is additive, and `retro.py` registers the skill as `outside`.
- `closes()` returns newest first and keeps the newest commit for a repeated name, so `[:TUNE_WINDOW]` takes the newest 30.
- `_row()` returns an unmeasured row instead of a 0 whenever `n` is 0 or the value is None. A measured empty dict, such as ejections with none, stays a real zero, as R4 asks.
- `cmd_tune --commit` refuses in an agent's session and under autopilot before it runs anything. `--check` and `--approved` without `--commit` are a usage error.
- The skill's `--commit --check` is the only write-adjacent call before the WAIT, and it writes nothing.
- Spec points I could only partly check:
  - R6: the spec's "never with those counted as 0" rule shows up in the code as `dropped: None` and a share over `seen` runs only.
  - R6: the rows run on real reply shapes only through the shared `run_records` readers, which this change doesn't narrow, so the real-replies rule doesn't apply.
  - R2: I didn't read the test that checks the key list against the constants.
- NIT: plugins/factory/scripts/tuning.py:76: the new comments above `TUNE_WINDOW`, `TUNE_FEW` and `LIGHTENS_REVIEW` restate what the constants' names and the module docstring already say. Removing them would leave the docstring as the single place. {style S low}
- NIT: plugins/factory/scripts/tuning.py:186: `_read_change` makes one `git show` per record file for each of up to 30 changes. That is the same cost as `retro._records_at()`, so it is acceptable, but a single `git cat-file --batch` read would be faster if `tune` gets slow. {robustness M low}
- Done well:
  - Keeping the figures in a bound module with a docstring that sets the rules.
  - No record is parsed outside `run_records`.
  - The `few` and `unmeasured` handling is consistent.
  - The skill keeps its WAIT and its pull-request side file separate.
