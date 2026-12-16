---
id: 403
slug: bash-timeouts-test-ignores-the-runner
tier: 1
impact: none
stage: shipped
created: 2026-12-16
opened: 2026-12-16T12:20Z
updated: 2026-12-16
shipped: 2026-12-16
idea:
depends_on:
serves: none
origin: self
---

# 403 — The sessions' bash-timeouts test ignores the runner's own timeout variables

## Problem

`tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` checks the Bash
timeouts a per-command agent session is told: the host's own `BASH_DEFAULT_TIMEOUT_MS` and
`BASH_MAX_TIMEOUT_MS` (or the tool's defaults) plus `COMMAND_WAIT`. It sets the host's values with
`monkeypatch.setenv` for the case that names them, but never clears them for the cases that don't:
its `{}` case (no host values) and its `{"BASH_DEFAULT_TIMEOUT_MS": "x"}` case (an unreadable
one). Run from inside a Claude Code session that sets either variable, as every factory builder's
full test run is, those two cases read the session's own values and fail. The gate passes, since
it runs outside a session, but each builder sees two failures that aren't its own, and eight
changes in a row filed the same nit about it: 2026-12-15-2, 2026-12-15-4, 2026-12-15-15,
2026-12-16-6, 2026-12-16-9, 2026-12-16-10, 2026-12-16-11 and 2026-12-16-14.

Two more nits sit on the same file, each a missing case that would let a wrong condition pass:
2026-12-14-29 (no synthetic capture where `plain` runs under `default`, or doesn't run under
`bypassPermissions`, so dropping either condition from `rules_finding()` fails no test) and
2026-12-14-30 (every hold-with-a-Bash-rule test runs at exactly `RULES_MATCH_FROM`, so `==` in
place of `>=` would pass).

## Outcome

- The bash-timeouts test removes both variables with `monkeypatch.delenv(..., raising=False)`
  before setting the case's own, so all three cases pass with either variable set in the runner's
  environment, and a test proves it by running the cases with both set to other values.
- A synthetic capture for each of `rules_finding()`'s two `plain` conditions expects None, so
  dropping either fails a test.
- A case with a `claude` newer than `RULES_MATCH_FROM` and an `allow` rule expects the holds to
  stay on, so `==` in place of `>=` fails a test.
- The ten nits are retired by this change's landing.
- `./check.sh` passes.

## Affected

- **Area:** the test suite only.
- **Files & components:** `tests/test_machine.py`.
- **Downstream:** every factory builder's own full test run, which stops reporting two failures
  that aren't its own.
- **Contracts:** none; no plugin code changes.

## Constraints

- No change to `factory.py`: the code is right, the test reads the runner's environment.
- The new cases exercise the existing code paths; none loosens an assertion.

## Open questions

None.

## Approach

In `test_a_sessions_bash_timeouts_make_room_for_the_wait`, `monkeypatch.delenv` both
`BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS` (with `raising=False`) before the loop that
sets the case's host values, and add a case or a second test that sets both in the environment
first and expects the same answers. Beside the existing `rules_finding()` captures, add the two
captures 2026-12-14-29 names, each expecting None, and beside the `RULES_MATCH_FROM` tests add one
with a newer version and an `allow` rule, as 2026-12-14-30 names.

Nits taken in: 2026-12-15-2, 2026-12-15-4, 2026-12-15-15, 2026-12-16-6, 2026-12-16-9, 2026-12-16-10, 2026-12-16-11, 2026-12-16-14, 2026-12-14-29, 2026-12-14-30.
