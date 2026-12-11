VERDICT: PASS

## Notes

- NIT: .sdlc/round-tests.py:33: in the module docstring, `(starts_script())` now follows "or that won't parse", so it reads as if it describes parsing. Move it after "starts a script as a process" {docs S low}
- NIT: .sdlc/round-tests.py:521: `select_names()`'s docstring says `starters` means "a changed script with a module-level change, or no `main()`", but `select()` now also sets it for a deleted definition or a script that won't parse (`_entry_known()`). Add those two cases to the parenthesis {docs S low}

**Kept changes, all made:**
- **Module-level change:** the entry-point test now writes `"import os\n" + ENTRY` to `entry.py` and expects `tests/test_whole.py`. This covers both the code and test reviewers' lines.
- **`args=`:** `ARGV` now has `tests/test_args_kw.py`, which holds the name only as `go(args=["tidy"])`. This covers both lines too.

**Nits handed to the builder, both made:**
- **Deleted command:** `_entry_known()` now widens when a changed name is no longer defined in its script, and the entry-point test has a case that removes `cli_go`. A deleted script, or one that won't parse, widens the same way.
- **`callers()`:** it's gone, and a search of the selector, `tests/` and `round-check.sh` finds no remaining use.

**Done well:** the deleted-command case first asserts that the removal actually changed `ENTRY`, so it can't pass on a replacement that matched nothing. The new boundary test, with exactly `HUB_READERS` readers, is built from the constant.

**Checked:**
- `build/round-2.gate.md` is PASS on `./round-check.sh`, with round scope.
- I ran `pytest tests/test_round_tests.py -k "waits_for_an_entry_point or argv_position or exactly_hub_readers"`: 3 passed.
- I didn't rerun the builder's mutations. From reading the code, each new case depends on the branch it is meant to cover.
