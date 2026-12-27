VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- The intent is Tier 1 and names no end-to-end command. I ran the closest paths, which are the change's own tests for the local release, the proposed release, `_release_unready()`, `_git()` and `_handoff()`.
- The gate record `build/round-1.gate.md` is PASS with `Scope: round`. I did not run the gate or the whole suite again.
- I did not run the new tests against the old code, so I can't confirm the intent's claim that each fails on today's code. Comparing the diff with the old lines suggests they would, but that is a reading, not a run.
- I found no PREEXISTING failure.
- `factory.py`'s `_git_call()` was left alone. The intent's open question says it stays out unless the build finds it on a release path, and the diff doesn't touch it.

## Evidence
I read the intent and the full diff from `077f01f`. It does what the Approach says.
- **Pathspecs:** `commit()`'s `add`, `_put_back()`'s `reset`, `ls-tree` and `checkout`, and the proposed release's `add -f` (which gets `--literal-pathspecs` in its `_git_bytes` call) all pass the flag. `_release_unready()` now reads `ls-tree` through `_git_paths()` with the same flag.
- **`_git()`:** it sends stderr to DEVNULL, so a git error naming a non-UTF-8 path can't raise a decode error. Stdout still decodes strictly, and the memo logic is unchanged.
- **`_handoff()`:** both reports now print through `sdlc._json_text()`.

I ran the six new tests, one per outcome, in the foreground, with xdist off. All six passed in 2.8s.
- `test_git_answers_none_when_its_error_names_a_path_that_isn_t_utf_8`
- `test_a_committed_name_that_isn_t_utf_8_is_never_unready`
- `test_a_file_named_as_a_glob_is_released_alone`: a release with a tracked `*` file stages `*`, `pkg.json` and `pyproject.toml`, and leaves the untracked and ignored files out.
- `test_putting_back_a_file_named_as_a_glob_leaves_the_rest`
- `test_a_file_named_as_a_glob_is_proposed_alone` (in `test_release_pull_request.py`): the proposed commit holds only `*` and `pkg.json`, not the ignored `secret.env`.
- `test_the_handoff_prints_a_child_s_escaped_name_as_it_was_printed`: the printed output keeps the `\udcXX` escape and reads back as the same name.
