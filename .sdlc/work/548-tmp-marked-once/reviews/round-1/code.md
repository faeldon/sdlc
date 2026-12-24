VERDICT: PASS

- NIT: scripts/run_records.py:3088: the lookbehinds cover `<path-to-clone>`, `<home>`, `<tmp>` and `<user>`, but not `<term>` or `DEFUSE`'s `<name>` and `<dir>`, so a second marking of `/home/<name>/tmp/x` or `~/<dir>/tmp/x` with the temp folder at `/tmp` should still give `…<name><tmp>/x`; add those marks' closing text to the list, or narrow the docstring's "nor right after a mark" {robustness S low}

## Notes

**Correctness, outcome by outcome**
- **Marked once:** `_marked()` now has a lookbehind for each of the four marks. `test_a_path_right_after_a_mark_is_not_marked_again` and `test_a_temp_folder_with_two_spellings_is_marked_once` cover it. Both set the temp folder and its resolved form themselves, so the machine's own temp folder doesn't matter.
- **544's test:** it now runs both with this machine's temp folder and with `/tmp`.
- **Paths still marked:** `test_a_redirect_s_path_is_still_marked` covers a line's start, a space, quotes, `=`, `>`, `>>` and the longer paths that must stay unmarked. It guards against over-narrowing, so it isn't expected to fail without the change.
- **CI's Linux job:** I couldn't check that it goes green. Only CI can settle that.
- **The note on the nit:** I read that case from the regex and did not run it. The intent's Approach names only the three path marks, so it doesn't block.

**Contract, readability and cost:** the fix is in the one shared function, which `factory.py`'s `_placeholders()` also calls, so there is no second copy to keep in step. I found no invariant broken and nothing wasteful.

**Done well:** the fix is one small condition on the existing rule. The tests patch `Path.resolve` for `/tmp` alone, so the two-spellings case runs on any machine.

**Gate:** `build/round-1.gate.md` records `./check.sh --round` with exit 0 (scope: round). Its stored tail shows no test count.

**Ran:** with `TMPDIR=/tmp`, `uv run --group dev pytest -q -n 2` on these named tests, 6 passed:
- `test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing` (both parameters)
- `test_a_path_right_after_a_mark_is_not_marked_again`
- `test_a_temp_folder_with_two_spellings_is_marked_once`
- `test_a_redirect_s_path_is_still_marked`
- `test_a_path_is_marked_only_as_a_whole_path`
