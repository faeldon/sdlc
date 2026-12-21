VERDICT: PASS

Every requirement from R1 to R10 has a test or a `checks.md` section that would fail without it.

- **R1:** `test_one_reader_lists_the_untracked_paths_outside_a_change` builds the five files the spec names. It asserts both exemptions: the own folder gives `new.txt`, `002-other/notes.md` and `debug.log`, and `.sdlc/work` gives `new.txt` and `debug.log`. The symlink case moved into it.
- **R2:** `test_the_gate_counts_untracked_paths_as_the_landing_reads_them` puts `new.txt`, `.sdlc/last-id` and a file in another change's folder in the tree. It first asserts git reports `.sdlc/last-id` as `??`, then asserts the attempt records `Untracked: 1`. The count is unchanged by design, so the test pins the behaviour and would not fail on a revert of the command alone.
- **R3:** The five existing landing tests are untouched. The rewritten `test_ship_args_and_the_fix_share_one_untracked_list` asserts `--add` is the reader's list minus `_base_ignored()` and `--leave` is the ignored paths. That is exact, and it can fail.
- **R4:** `untracked_outside` and `_status_entries` are in `LANDING_NAMES`. The deletions are covered by `checks.md` `## The copied readers are gone`.
- **R5 to R8:** The tests are repointed at the new names. `test_both_park_caps_cut_a_record_alike` and the `shown_items` equality line are removed, which is right since one definition compared with itself proves nothing. `test_the_landings_resolutions_are_the_ones_sdlc_reads` stays because `sdlc.py` is still a separate reader.
- **R9:** `KEPT_APART` is down to the five listed pairs with the sharper reasons. `test_no_record_reader_is_defined_twice` fails on a merged pair still listed or a copy left behind.
- **R10:** `checks.md` `## No doc names a removed reader` covers it.

## Notes

I did not run either `checks.md` section. I read both:
- **`## The copied readers are gone`:** it guards with `test -d plugins/factory/scripts`, so a missing directory can't make it pass by finding nothing. I expect it to exit 0 and leave the tree unchanged.
- **`## No doc names a removed reader`:** it has the same `test -d docs` guard. I expect it to exit 0 and leave the tree unchanged. Its `factory\.py`?.s `?_terms\(` pattern is broader than the spec's, so it also catches the backtick form.

Neither check greps a multi-word phrase, so a rewrap can't break them.

The gate record is `build/round-1.gate.md`: `GATE: PASS`, `Scope: round`, exit 0, 398 s. Its output tail holds only the `claude plugin validate` lines and carries no test count.

I ran the named tests in the foreground:
`uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_one_reader_lists_the_untracked_paths_outside_a_change tests/test_factory_gate.py::test_the_gate_counts_untracked_paths_as_the_landing_reads_them tests/test_modules.py::test_no_record_reader_is_defined_twice`
This gave 3 passed.
