VERDICT: PASS

## Notes

All the changes kept from round 1 were made in the reworked paths.

- **Half-set table (R2):** `test_a_half_set_table_runs_nothing` now builds each half by dropping whole lines and runs for both scope-only and run-only. It checks with `tomllib` that the table parses, so it can now fail on the half-set rule.
- **Inconclusive host run:** `test_an_inconclusive_host_run_is_shown_signalled_and_approved_as_shown` asserts the part, the signal, the shown line and the question clause. It also asserts that a record without `inconclusive` gets neither the flag nor the clause.
- **Unread scope shown:** the nit handed to the builder is done, in `test_an_unread_scope_is_shown_before_the_yes`.
- **Docs and skill text:** the `docs/REFERENCE.md`, ship `SKILL.md` and land `SKILL.md` edits were made, including `unread` in Step 1, in the `cases` fields and in the later bullet.

**Gate:** `build/round-2.gate.md` says `GATE: PASS` (`./check.sh`, exit 0, tree unchanged). I saw no pytest count in the record.

**Run by me:** `uv run --group dev pytest -q` on these three named tests, 4 passed:
- `tests/test_host_cases.py::test_a_half_set_table_runs_nothing`
- `tests/test_land.py::test_an_inconclusive_host_run_is_shown_signalled_and_approved_as_shown`
- `tests/test_land.py::test_an_unread_scope_is_shown_before_the_yes`

**Checks:** the change has no `checks.md`.

The three nits from round 1 are still true:

- NIT: tests/test_host_cases.py: `BAD_SCOPES` has no case for a non-finite `cap_usd` (`Infinity`, `NaN`) or a `skills` that isn't a list of names, though `_host_scope()` has a branch for each {tests S low}
- NIT: tests/test_host_cases.py: no host repo path holds a space, so dropping `shlex.quote` in `_fill()` for `{out}` would pass every test {tests S low}
- NIT: tests/test_surface.py: `assert not listed or not {...} - names` repeats the assertion on the line above it {tests S low}
