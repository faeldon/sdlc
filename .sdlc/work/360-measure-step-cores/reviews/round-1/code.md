I've finished checking and I'm writing up the review now: one test would fail on Windows CI, plus a few small nits.

VERDICT: CHANGES

- CHANGE: tests/test_machine.py:1366: [correctness] `test_no_accounting_writes_no_row_and_the_step_runs` is marked `portable`, but its first half asserts that a row is written before the `resource` stand-in is installed. On Windows `import resource` fails, `_children_usage()` returns None and no row is written, so the assertion fails in CI's Windows job (`pytest -m portable`). R5 requires the test to pass the same way there. Install a fake `resource` for the first half (move `_fake_resource` above it and pass two `_Usage` readings), so the "with accounting, a row" control holds on every platform. Alternatively, drop that control from the portable test.

## Notes

- NIT: plugins/factory/scripts/factory.py:5147: `_use_end()` runs `(record / MACHINE_USE).parent.is_dir()` outside its `try`. A `PermissionError` from that stat, inside `machine_slots()`'s `finally`, would replace the step's exit or exception, against R6. Move the check inside the `try`. {robustness S low}
- NIT: plugins/factory/scripts/factory.py:5757: `cmd_check()`'s docstring still says it "Writes nothing", but in a factory change it now appends a use row on every run. Say it writes only the machine's own records. {docs S med}
- NIT: scripts/factory_records.py:2025: `_number()` accepts `NaN` and `Infinity`, which `json.loads` reads. `use_trailers()`'s `round()` then raises, so a hand-damaged row costs every `Sdlc-Use` line. Require `math.isfinite`. {robustness S low}

- PREEXISTING: plugins/factory/scripts/factory.py:5154: `_append_wait()` goes through `_record_write(append=True)`, which creates `runs/`. A `check` on a change built by hand that waits past the grace therefore marks it as a factory run, and the hand gate then refuses it. The builder also noted this in `notes.md`.

**Done well**
- Measuring sits in one place, `machine_slots()`'s two `yield`s, so every step kind gets it without changing its callers.
- The kinds are never summed into one another.
- The departure about not creating `runs/` is recorded as D1 and has its own test.

**Requirements:** I found code and a test for each of R1–R14. The only fault found in those tests is the Windows one above.

**What I ran**
- `git status`, `git diff` and greps.
- `SDLC_CPUS=1 uv run --group dev pytest -q -n 1 tests/test_machine.py -k "use_row or accounting or measuring or landing_build or resolve_records or failed_or_timed"`: 16 passed, on macOS.

The Windows failure comes from reading the code; I couldn't run it on Windows. I didn't run the gate: its round-1 record is PASS, with `Scope: round`.
