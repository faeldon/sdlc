# 268-train-retries-index-lock — entries

## [2026-12-04-58] [nit] `_met_lock` excludes a gate's or accept's output, and no test pins that.

Raised by the test review of 268-train-retries-index-lock, round 1: tests/test_train.py:1: `_met_lock` excludes a gate's or accept's output, and no test pins that. A red gate whose output mentions `index.lock` should stay a single try. Its `problem` branch is also untested; only `refusals` and `said` are exercised.

Theme: tests
Paths: tests/test_train.py
Cost: S
Value: med
Raised by: 268-train-retries-index-lock (correctness)
