- KEPT: test: C1: tests/test_modules.py:693: nothing tests that `_serve` and `shots` call `child_env()` with no `jobs` (R9, and the UI half of R10); `_given_child_env` accepts any arguments, so assert no arguments for `_run_setup`, `_serve` and `shots`, and `jobs` for `_run_check` and `_claude`

## Notes

- **The code is right today:** `_serve` and `shots` call `child_env()` bare, and `_run_check` and `_claude` pass `gate_jobs`. The gap is only in the tests.
- **Why it's a gap:** `_given_child_env` checks the function name and ignores the arguments. `tests/test_factory_ui.py` never mentions `SDLC_CPUS` or `child_env`. The share tests I found by search cover `_run_check`, the agent session, `_run_setup` and `child_env` itself, not the two UI commands.
- **Against dropping it:** the spec's own Check lines for R9 and R10 don't ask for this assertion, and the tests they name exist as far as I read. I kept it because R10 states the behaviour for the UI commands and nothing would catch it breaking. The fix is a small test-only edit that changes no spec text.
- **What I ran:** read-only `git status`, `git diff` and `grep`, and read the spec, parts of the plan and the round 1 gate record (PASS, `./check.sh` exit 0). The part of the record I read doesn't show a test count. I ran no tests, and I didn't try the `child_env(2)` mutation; the conclusion comes from reading the test.
