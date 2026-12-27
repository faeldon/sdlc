VERDICT: PASS

D2 is done as the person decided. `_set_aside()` now passes `--literal-pathspecs` on all four git calls: `ls-tree`, `checkout` and both `rm --cached` calls. It goes before the subcommand, as a global git option must. This matches how `landing._stage()` and `closing.py` already do it.

I did not run any tests. The builder's record reports 281 passed across the aside, pair, literal-path and lifecycle tests.

## Notes
- The new test `test_setting_aside_reads_each_path_literally` can fail without the fix. It puts back an edit to `app/[id]/page.tsx` and removes an added `app/*.tsx`. It also checks the index, since the bug showed up as staged deletions of untouched files. The builder reports it went red with `LITERAL` taken off the `rm --cached` call.
- The change is small, and the constant's comment points to D2, which sets the requirement.
- The builder wrapped the `ls-tree` and `rm` calls by hand instead of using `# fmt: skip`, which reads better.
