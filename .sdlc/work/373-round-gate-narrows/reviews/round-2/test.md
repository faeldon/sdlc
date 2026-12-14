VERDICT: PASS

## Notes

**Kept test items:** the rework made all six.
- **`<parent>/<name>` string:** `test_factory_suffix.py` is picked only through the `endswith` branch.
- **`select()` using `helper_listers()`:** `test_md_docs.py` against `docs/guide.md` names neither the file nor its folder.
- **`reads_source()` overflow marker:** the new assertion reads against `scripts/unnamed.py`, which no string in the test names.
- **`_folders()` overflow marker:** the test now asserts `"**" in folders`.
- **Land records and gone definitions:** `test_the_corpus_reads_land_records_and_drops_gone_definitions` covers both.
- **`checks.md` token:** it now greps `tracked path shares`, which HEAD's docstring lacks (my own grep found 0 matches).

**Kept code items:** both have tests that depend on the fix.
- **R7, shared parameter name:** the three same-name shapes are in `WIDE_LISTERS` and are also checked through `lists()` directly.
- **R4, reading through a helper:** `test_via_readme_helper.py` never says `README.md`, so only `helper_path_readers()` can pick it.

**Gate:** `build/round-2.gate.md` says `GATE: PASS`. Attempt 1 ran `./round-check.sh` with `Scope: round`, `Exit: 0`, build `a6558bbdf552190f`. The recorded tail holds only `claude plugin validate` output, ending `✔ Validation passed`, so it gives no test count.

**`checks.md`, `## The selector states its narrowed rules`:** I expect it to pass on this build and fail against HEAD, and it leaves the tree unchanged. I did not run it.

**What I ran:** no pytest, so I have no test count. I ran one in-memory probe with `uv run --quiet --group dev python -B -`. It stubbed out the transitive step in `helper_path_readers()`, and the pick on this checkout did not change for the five paths I tried.

- NIT: tests/test_round_tests.py: `_shared_name_read()`'s `joinpath` and `Path(...)` forms are untested; only the `/` join is exercised {tests S low}
- NIT: tests/test_round_tests.py: no corpus case reads a change folder under the old `work/`, which R9 names {tests S low}
- NIT: tests/test_round_tests.py: `helper_path_readers()`'s transitive step has no test; every case calls the reading helper directly, so add a helper that reads through another helper {tests S low}
