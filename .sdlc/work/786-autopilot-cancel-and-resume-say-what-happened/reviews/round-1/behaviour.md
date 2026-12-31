VERDICT: PASS

## Notes
- Check "Step 0 names --resume as the other way on for a stopped run": I expect it to pass. SKILL.md line 90 reads "Offer both ways on for a stopped run", and the `grep -z` pattern allows the whitespace and line breaks.
- Check "The skill recommends an allow rule naming resume.command exactly": I expect it to pass. SKILL.md line 224 onward reads "recommend an allow rule of / their own naming `resume.command` exactly", which matches the pattern across the line break.
- The spec calls for a `portable` test that starts a real child. I didn't confirm it separately. The gate record covers it.
- I couldn't run anything on Windows. The breakaway flag and its fallback were reviewed in the code and ran only through the tests' stand-in for `Popen`.

## Evidence
- I read the gate record `build/round-1.gate.md`: PASS, `Scope: round`, exit 0. I did not run the gate again.
- I read the full diff against the base commit and compared it with the Approach.
  - **Cancel:** `--cancel` writes the cancel file first. It then calls `cancel_after_probe()`, which tries the lock every 0.1 s for at most 2 s, and the wait and slice are constants the tests can set. If it gets the lock, it reads the state again under the lock. It ends the run through `end_stopped()`, or, if the run ended meanwhile, removes the file and says so. If it never gets the lock, it answers `cancelling`.
  - **Resume and run:** `resume()` keeps its first read for `none` alone. It reads the state again under the lock, and a waiting cancel file ends the run before `still_working()` is asked. `--run` does the same.
  - **Failed start:** `start_loop()` appends a "the loop wasn't started" line to `loop.log` and re-raises the `OSError`.
  - **Windows:** `_detached()` adds `CREATE_BREAKAWAY_FROM_JOB`, and `_start_detached()` retries once without it. When it does, the `resumed` answer's `said` adds that the loop may end with the task. Other systems are unchanged.
  - **Constraints:** the output keys and `state` values are unchanged. I added only the optional `said`, and the `ended` state for a cancel that lost its race.
- I ran the autopilot tests that match cancel, resume, breakaway, detached or start (`pytest tests/test_autopilot.py -k ...`, 2 workers). 30 passed.
