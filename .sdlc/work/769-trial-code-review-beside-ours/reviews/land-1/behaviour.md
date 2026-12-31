VERDICT: PASS

No CHANGE items. I raised no DECISION, FINDING or PREEXISTING lines.

## Notes

I read each `checks.md` section and ran only the plain greps in them, none of the `sh` blocks. I expect all three to pass.

- **Nothing acts on the trial's result:** I expect a pass.
  - `trial.result(` is called once in `factory.py` and in no other `.py` file.
  - The call sits inside `cmd_trial`. `trial.py` has no non-definition `result(` call.
  - One grep appeared to fail on its own, because my shell wraps `grep` with ugrep. With `/usr/bin/grep` it prints `def cmd_trial(` and exits 0.
  - `build/land-accept.md` shows this section passed in all three recorded attempts.
- **The trial is on here:** I expect a pass. `[trial]` sets `code-review = true`. The comment says the trial ends "after 30 counted changes or $150". It also says "The person decides what stays". The header names `[models] and [trial]`.
- **The trial's docs:** I expect a pass. All seven greps exited 0. They cover the README bullet, the commented key and the `lives in scripts/trial.py` text, the CONTRIBUTING row, and the two FEATURES entries.

I ran no paid `/code-review` session and did not run the suite. The gate record `build/land-1.gate.md` says `GATE: PASS` for `./check.sh --remote`. I ran no test by name, because no finding of mine rests on one.

## Evidence

I ran `factory.py trial` (the spec's R16 path), `trial --json`, `trial --sample` and `config` in the worktree.

- **`trial`:** it exits 0 and prints the report:
  - The identity is `2f7acd26179d966a`, with 0 of 30 counted and $0.00 of $150 spent.
  - There are per-reviewer lines for `code` and `code-review`, plus an arbiter line, left-out and failed lists, and claude versions.
  - It prints the blind-by-limits caveat.
  - It prints `Result: none while the trial runs`, which is what R17 requires for a trial that has not reached 30 changes.
- **`trial --json`:** it returns the same fields as structured data.
- **`trial --sample`:** it prints "0 findings", which is right with no counted changes.
- **`config`:** it warns that `trial` "is read from the base branch's .sdlc/factory.toml: this checkout's [trial] applies once it lands". That matches R1.

No counted change exists yet, so the report is all zeros. The paths that need real `/code-review` output rest on `tests/test_trial.py` and the gate record, not on my run. Those are the retry, the scratch-write check, the blind arbiter, the marks and the result rule. The change adds no `/code-review` fixtures to the shipped code, only to the tests.
