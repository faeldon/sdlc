VERDICT: PASS

No `checks.md` exists for this change, so there were no acceptance checks to read.

## Notes
- The spec names no command for a change that is mid-build, and no change is at `stage: build` in this repo. I ran the closest path, which is `factory.py sweep` plus the change's own sweep tests.
- The gate record `build/land-1.gate.md` is PASS (`./check.sh --remote`, exit 0). I didn't run the gate or the whole suite.
- I read the diff against each Outcome point:
  - `live_sessions()` makes one `claude agents --json` call per sweep, with a 15 second timeout, `child_env()` and `encoding="utf-8"`, and without `shell=True`.
  - It returns None with a `why` for a missing binary, a timeout, a non-zero exit, invalid JSON, a non-array, or a row without a string `sessionId`. Each of those gives null with a `why`, never `none`.
  - It reads only `sessionId` and `status`, so no `cwd` or `name` is printed.
  - `change_session()` matches on the newest id in each `runs/*.sessions` file, never on `cwd`.
  - `disagreement()` fires on a lock held with no session listed, or on a busy session with no lock. `stalled` is unchanged.
- The build skill's sweep paragraph now tells the supervisor to report a `disagree` line to the person and take no step on it. AGENTS.md and the README were updated as the intent asked.

## Evidence
- I ran `factory.py sweep` in the worktree. It printed `{"changes": []}`, since this change is `stage: shipped`. With a fake `claude` on `PATH` printing invalid JSON it printed the same, so the empty case doesn't touch the listing.
- I ran `tests/test_factory_sweep.py` with 2 workers. All 32 tests passed (7.9 seconds). Per the intent, they cover a listed session, none, a non-array, a missing binary, a row from another worktree with a matching `cwd` and a different id, the disagree cases, and one call however many changes there are.
- The real `claude agents --json` on this machine returned a JSON list of 6 rows. Their keys include `sessionId` and `status`, and the real output also carries `cwd` and `name`, which the reader ignores. The real shape matches what the reader expects.
