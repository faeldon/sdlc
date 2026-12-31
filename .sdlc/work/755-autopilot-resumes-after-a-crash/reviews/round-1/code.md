VERDICT: PASS

## Notes

- NIT: plugins/factory/scripts/autopilot.py:2276: `resume()` reads the state before it probes the lock and doesn't read it again once it holds the lock. If a loop starts and ends the run between those two moments, `--resume` reports `resumed` for a run that has already ended. The child it starts is then refused `ENDED_RUN`, and that lands in `loop.log`. That is harmless, but the `said` line is wrong. Reading the state again inside the `with` would close the gap and still keep R1's `none` answer from writing anything. {robustness S low}
- NIT: plugins/factory/scripts/autopilot.py:2296: `resume_hint()` puts `FACTORY_SCRIPT`'s absolute path into the command. When the plugin is installed from the marketplace, that path is a versioned cache folder. After `claude plugin update`, the run ends anyway because `code_changed()` sees the new code. But if the old folder is removed, the task's later ticks fail on a missing file instead of answering `ended`. The skill's line telling the person to delete the task once the run ends covers this in practice. {robustness M low}
- NIT: plugins/factory/README.md:2030: the reworded *Each pass of the loop reads the off switch* paragraph now has a line well past the file's wrap width ("…resume is starting still ends the run; `--begin` removes one left from before), the clock, …"). Re-wrapping the paragraph fixes it. {docs S low}
- The new behaviour matches the spec:
  - **R4:** the guard looks up busy locks by the same key `_busy()` files them under, the change's folder name. `busy_live()` only opens the lock files to read them, so a dead busy file blocks nothing and is left in place. The test checks both.
  - **R8:** with the delete taken out of `_run_loop()`, a cancel file waiting at start ends the run. The first pass sets `state["cancel"]` before `starts()`, and `parked` needs no cancel, so the run goes straight to `end_run()`.
  - **Leftover cancel files:** each place one can be written is cleared by `end_run()` or by `--begin`.
- **Markers in the env:** `take_markers()` already removes both loop markers from `os.environ` in a real process, so `start_loop()` filtering them out again is only belt and braces. It is the part the in-process test can check, and it does no harm.
- **The builder's departure** (answering `none` before the lock probe) is explained, and R1's "writes nothing" needs it.
- **Evidence:** the record agrees with the report. Its two `Exit: 1` calls are a `grep -c` that counted 0 and the E501 that was then fixed.
- **Done well:**
  - The tests are tight. The `Popen` stand-in raises if anything waits on the process, R7 and R2 compare the state file's bytes, and the R4 test covers a live lock, a held change and a dead file in one test.
  - `_detached()` is a small helper, separate from `_own_group()`, with a docstring saying why.
  - The new constants keep the `said` wording in one place.
- **What I ran:**
  - The named tests: `uv run --group dev pytest -q tests/test_autopilot.py -k "resume or detach or cancel_waiting or begin_clears or still_works or timer_runs"`. 17 passed.
  - Not run: the gate (its round-1 record is PASS) and the `checks.md` sections (`accept` runs those at the landing).
