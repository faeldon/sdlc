VERDICT: PASS

Every requirement in the intent has code. The gate record at `build/round-1.gate.md` is green.

- `check.sh` and `round-check.sh` pass `--dist worksteal`, and CI's Linux job does too. The Windows job is unchanged.
- The pinned command lines in `test_check_sh_takes_the_share` and the two round-check tests match the new flag.
- `pytest-xdist` rises to `>=3.2`, and `uv.lock` records the same specifier.
- The docs and `retro.test_times` quote the new line.
- The two changes only a revert could undo (the CI line and the dependency floor) have `checks.md` checks. I read them and did not run them.

The third outcome, the wall-time comparison at `-n auto`, is left to the person, as the builder's report says. The figures from the intent are recorded in `notes.md`, with the rerun as an open line.

## Notes
- DECISION: [default] Switch `retro.test_times` too: the builder's D1 stands, and I agree. Each test's own time barely depends on the scheduler.
- NIT: docs/CONTRIBUTING.md:91: the new sentence makes a line well past 100 characters, while the paragraph around it wraps {style S low}
- Done well: the command-line tests were updated first and watched failing. The suite tests and the `checks.md` checks are split by what could fail them.
- I ran no tests or commands. I read the diff, `checks.md` and the gate record.
