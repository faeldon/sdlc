I added the two missing tests. Both fail without the rule they cover and pass with it, and no script needed changing. I didn't run the whole suite; the gate runs it next.

**1. `gate --land` refuses a record the script didn't write.** The new test is `test_gate_land_refuses_a_landing_record_it_didnt_write` in `tests/test_land.py`, next to `test_an_unvouched_pass_is_not_passed`. It sets up a landing round, then writes `build/land-1.gate.md` by hand with no ledger line. It sets the gate's check to `touch <marker>` and runs `cmd_gate(..., land=True)`. It checks four things:
- the exit is 1 and the refusal says "build/land-1.gate.md isn't a record the script wrote";
- the marker file doesn't exist, so the check never ran;
- the record's bytes are unchanged, so nothing was added to it;
- once the record is removed, the gate runs.

To see it fail first, I briefly turned off the refusal near `factory.py:5810` and ran the test. It failed because the check ran: the later refusal, made after the run, still caught the record, but only after running the check. I then restored the line, and `git diff -- plugins scripts` is empty.

**2. The Windows scans now read `Popen`.** In `tests/test_windows.py`:
- A new helper, `_subprocess_calls()`, collects both `subprocess.run` and `subprocess.Popen` calls.
- The encoding scan and the `shell=` scan now use two helpers built on it, `_unencoded_text_calls()` and `_shell_calls()`.
- A new test, `test_a_popen_breaking_a_rule_is_caught`, feeds them some sample code. The two text-mode `Popen` calls with no encoding are flagged, and so is the one with `shell=True`. The `Popen` call with an encoding and the one in binary mode pass.
- That test failed while the helper still read `run` alone, and passed once it read `Popen` too.
- The two existing `Popen` calls (`landing.py:3334` and `factory.py:10142`) are binary mode with no `shell=`, so they already passed and needed no fix.
- The file is already marked `portable` for the whole module, so the new test runs on CI's Windows job too.

The five named tests ran: 120 passed. `ruff check` and `ruff format --check` pass on both files; the first `ruff check` flagged one docstring line over 100 characters, which I shortened. I wrote no `plan.md` (this is Tier 1 and touches two files), no `checks.md` (the suite covers everything), and nothing in `notes.md`.

No decisions raised.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write -q 2>&1 | tail -8
$ uv run --group dev pytest tests/test_windows.py::test_a_popen_breaking_a_rule_is_caught -q 2>&1 | tail -5
$ uv run --group dev pytest tests/test_windows.py -q 2>&1 | tail -3
$ git diff --quiet -- plugins scripts && git status --short
$ uv run --group dev ruff check tests/test_windows.py tests/test_land.py && uv run --group dev ruff format --check tests/test_windows.py tests/test_land.py
$ uv run --group dev pytest -q tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write tests/test_windows.py::test_a_popen_breaking_a_rule_is_caught tests/test_windows.py::test_every_text_subprocess_names_its_encoding tests/test_windows.py::test_no_shell_true_anywhere tests/test_windows.py::test_every_portable_test_names_its_encoding
