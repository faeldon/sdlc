VERDICT: PASS

## Notes

Both kept changes were made, and so were both nits handed to the builder.

- **`cd` to the main checkout:** `_stayed()` now compares a recorded `cd` with the session's own marked path only. The bare `<path-to-clone>` is accepted only on the citation side. The real-worktree test refuses both call shapes from round 1.
- **Symlinked checkout:** `_through_links()` resolves the paths found in the text, so it no longer depends on `root` holding the link. The test uses the resolved root that `repo_root()` returns, and both copies agree.
- **`cd` after `{`, `then`, `do` or `else`:** `CD_MOVES_RE` now matches these, and the new cases are tested.
- **My round 1 nit about `_linked_main()`:** it no longer applies, because the function is gone.

- NIT: [correctness] plugins/factory/scripts/factory.py:4384: `_through_links()` drops a trailing `/`, because `Path.resolve()` removes it. `<link>/repo/dir/` becomes `<path-to-clone>/dir`, while the direct path stays `<path-to-clone>/dir/`, so a citation through the link wouldn't match a direct run written with the slash. Keep the slash when `m[0]` ends in one, in both copies {robustness S low}

**Done well:** the symlink test first asserts that git gives the resolved root, then runs both copies with that root and with a linked one. This covers the case round 1's test missed.

**What I ran:**
- I read `build/round-2.gate.md`, which records a PASS. I did not run the gate.
- I ran four named tests in the foreground, and all passed:
  - `test_a_main_checkout_through_a_symlink_is_marked`
  - `test_the_placeholders_are_the_factorys`
  - `test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied`
  - `test_a_cd_elsewhere_still_has_to_have_run`
- I searched for `_linked_main` and found no references left.

The trailing-slash nit comes from reading the code and from how `pathlib` behaves; I did not run a case for it.
