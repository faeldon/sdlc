# 584-spike-on-a-seed — entries

## [2026-12-26-20] [nit] `_spike_row()` puts the last 200 characters of the `sdlc.py` output into `why` when `branch-figures` fails.

Raised by the code review of 584-spike-on-a-seed, round 1: plugins/factory/scripts/factory.py:14190: `_spike_row()` puts the last 200 characters of the `sdlc.py` output into `why` when `branch-figures` fails. R12 says a row holds names and numbers only. That text could carry a path or a stack-trace fragment. A fixed phrase such as "branch-figures failed" would keep the row clean.

Theme: robustness
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: med
Raised by: 584-spike-on-a-seed (correctness)

## [2026-12-26-21] [nit] rebuild the branch and worktree from the seed id rather than reading them back from `state.json`

Raised by the security review of 584-spike-on-a-seed, round 1: plugins/factory/scripts/factory.py:14347: rebuild the branch and worktree from the seed id rather than reading them back from `state.json`

Theme: robustness
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: med
Raised by: 584-spike-on-a-seed (contract)

## [2026-12-26-22] [nit] the no-path check leaves out `why`, the one free-text field in the row

Raised by the security review of 584-spike-on-a-seed, round 1: tests/test_factory_spike.py:561: the no-path check leaves out `why`, the one free-text field in the row

Theme: tests
Paths: tests/test_factory_spike.py
Cost: S
Value: med
Raised by: 584-spike-on-a-seed (contract)
