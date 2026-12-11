I've addressed both kept changes and both nits. Only `tests/test_folder_ignores.py` and plan.md changed; the code is as it was. All 15 tests in the file pass and ruff is clean.

- **KEPT, R9 checks the files actually in the folder:** I added `test_ship_refuses_an_ignored_plugin_file_no_probe_names`. It writes `build/round-2.md`, which no probe names, and ignores only `round-2.md`. It asserts that ship exits 1, that the error names the path, `.gitignore:1 \`round-2.md\`` and `Not stamping.`, and that nothing is staged. To check it, I made `_ours` always return False for one run: the test failed, as it should.
- **KEPT, R10 with a non-dotted host file:** `test_ship_ignores_a_hidden_ignored_file` now also ignores and writes a top-level `Thumbs.db`. It asserts ship still exits 0 and doesn't stage it. With `_ours` accepting every non-dotted path for one run, the test failed, as it should. After both checks I restored `_ours` to its original form.
- **Nit, R11:** the `nowhere` case in `test_folder_ignores_names_the_rule` now passes an `errors` list and asserts the real `folder_ignores()` fills it with git's words.
- **Nit, R3:** the probe test now asserts that `notes.md`, `FINDINGS`, `ENTRIES`, `CHECKS` and every entry of `factory_records.RECORD_PROBES` are in `PROBE_PATHS`.

**plan.md:** the R9 line in the Tests section now names the new test, for the files in the folder, beside the one for the probes.

**notes.md:** nothing left.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_folder_ignores.py
$ uv run --group dev ruff check tests/test_folder_ignores.py scripts && uv run --group dev ruff format --check tests/test_folder_ignores.py scripts
