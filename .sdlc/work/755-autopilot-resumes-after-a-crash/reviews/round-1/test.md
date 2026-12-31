VERDICT: PASS

I'm finishing the review. I read the diff, the tests and both checks, and I didn't run any check or the whole suite.

- **R1 to R3:** Each state has a test that can fail. `none` also covers a call outside git. `ended` compares the state file's bytes before and after. `running` holds the real run lock.
- **R4:** The test holds `factory._busy` in process. It stands in `run_step` so any step raises. It covers a held change, which doesn't block, and a dead busy file, which doesn't stop `--run` or `--resume`, and which the probe leaves in place.
- **R5:** `Popen` is stood in. The test asserts the argv, cwd, stdin, stderr and detach flags. It checks that both loop markers are absent from the env even when this process has them, and that nothing waits on the process. It also runs from a worktree and covers the `OSError` exit 1. The portable flag-by-platform test is there too.
- **R6 to R9:** These are covered. `loop.log` gets two stamped lines, keeps the earlier content and leaves `git status` clean. The state bytes are unchanged by `--resume`. A cancel file waiting at loop start ends the run, and `--begin` clears a stale one. `resume` is shape-checked with `shlex.split`.
- **R10:** The test scans every skill's `allowed-tools`, every bash block and `ALLOW_RULES`.
- **R11 and R12 (the `checks.md` sections):** I matched each grep pattern by eye against the skill, README, FEATURES and the `autopilot.py` docstring. Every pattern has its text. The patterns tolerate a rewrap (`-z` with `[[:space:]]+`), and the "could resume a begun" check passes because that phrase is gone.
- **Reader of agent replies:** The change adds none.
- **Gate:** `build/round-1.gate.md` is `Verdict: PASS`, `Scope: round`, exit 0, tree unchanged.

## Notes

- NIT: tests/test_autopilot.py: R1 asserts the `autopilot --resume --run` clash only by `SystemExit`. That is enough, and the parser enforces it. {tests S low}
