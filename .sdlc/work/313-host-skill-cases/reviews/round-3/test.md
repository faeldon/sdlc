VERDICT: PASS

## Notes

**Kept change:** the rework made it. `_run_host_cases()` now puts `run-cases`' own `run:` last on an inconclusive note, even when the host's note has its own `run:`. A pass or a failed case still keeps the host's note as R12 says, and `test_a_hosts_note_naming_its_run_keeps_it` covers the passing case.

**New test:** `test_an_inconclusive_note_naming_its_run_still_reaches_run_cases_folder` would fail without the fix, because its exact assertion on `out["note"]` needs the appended `run:`. It also writes the note into `findings.md` and checks that the landing's `_cases_part()` reports `inconclusive: true` with `run-cases`' folder.

**Gate:** `build/round-3.gate.md` says `GATE: PASS` (`./check.sh`, exit 0, tree unchanged). The part of the record I read shows no pytest count.

**Run by me:** `uv run --group dev pytest -q tests/test_host_cases.py::test_an_inconclusive_note_naming_its_run_still_reaches_run_cases_folder`, 1 passed.

**Checks:** the change has no `checks.md`.

The three nits from round 2 are still true:

- NIT: tests/test_host_cases.py: `BAD_SCOPES` has no case for a non-finite `cap_usd` (`Infinity`, `NaN`) or a `skills` that isn't a list of names, though `_host_scope()` has a branch for each {tests S low}
- NIT: tests/test_host_cases.py: no host repo path holds a space, so dropping `shlex.quote` in `_fill()` for `{out}` would pass every test {tests S low}
- NIT: tests/test_surface.py: `assert not listed or not {...} - names` repeats the assertion on the line above it {tests S low}
