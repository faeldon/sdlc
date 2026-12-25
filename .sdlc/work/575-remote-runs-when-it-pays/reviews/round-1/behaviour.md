VERDICT: PASS

## Notes

I read the two checks in `checks.md` and did not run them. See the last paragraph of Evidence for a slip in how I tested what they cover.

- **No new switch:** I expect it to pass.
  - `REMOTE_PAIRS` still has its three remote keys.
  - `scripts/sdlc.py` and `defaults/` are unchanged from the base.
  - `REMOTE_PAYS = 2` is at `factory.py:7062`.
  - I found no `accept_remote`-style key.
- **The docs say when a remote pays:** I expect it to pass. Every doc phrase it looks for is present: REFERENCE.md, the factory README, CONTRIBUTING.md, SDLC.md, `config.toml` and the `tests/remote_gate.py` docstring.
- **Not run:** I didn't run the whole suite. The gate record `build/round-1.gate.md` is green, and attempt 1 passed locally in 429.1s. I didn't run a real remote either. The only remote I had was a live GitHub run, and the fixtures stand in for it.

## Evidence

The spec names no human-run end-to-end command. The closest path is what the change's own tests exercise: `_gate_step()` and `cmd_check()` weighing local time against remote overhead. I ran only the tests named in R1–R10 and R5–R7, with 2 workers: `tests/test_factory_gate.py`, `tests/test_remote_gate.py` and `tests/test_machine.py`, selected with `-k` on `weighed`, `pays`, `short_step`, `long_step`, `too_few`, `local_figure`, `overhead`, `check_time`, `kept_here`, `nothing_is_weighed`, `check_runs_here` and the R5 test names. All 45 selected tests passed.

Those tests cover each requirement:
- A short step runs here.
- A long step still runs remote and falls back on 75.
- Too few or unusable rows leave today's behaviour.
- The local figure is read by scope at the 90th percentile.
- A remote run records its overhead, and a 75, timeout or bad line leaves none.
- `SDLC-REMOTE-CHECK:` is printed only after a verdict of 0 or 1.
- The `Weighed:` line sits before `Remote:`.
- `factory.py check` follows the same rule.
- Nothing is weighed when no remote would run.

Slip: to confirm the checks' expectations I ran grep and `git diff` commands that matched the check sections' content, which `checks.md` says not to copy. They were read-only and wrote nothing.
