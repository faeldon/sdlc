VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- The spec's end-to-end path is a release where a tracked file is named `*`, plus the other cases in the Outcome. The new tests cover each case, so I ran them as the closest path.
- I did not confirm that each new test fails on the old code. I didn't revert the change, because I can't write to the tree.
- I did not run the whole suite. The gate record `build/round-1.gate.md` shows `GATE: PASS`, `Scope: round`, exit 0.
- `factory.py`'s `_git_call()` was left alone, as the intent's open question allows. It isn't on a release path.

## Evidence
I read the uncommitted diff against the five Outcome points:
- **Literal pathspecs:** `--literal-pathspecs` is now on the release's `add` in `commit()`, on `_put_back()`'s `reset`, `ls-tree` and `checkout`, and on the proposed release's index build (`read-tree`, `add -f`, `write-tree`). `_release_unready()`'s `ls-tree` has it too.
- **`_release_unready()`:** it now reads its `ls-tree` through `sdlc._git_paths()` and drops the hand split.
- **`_git()`:** stderr goes to `DEVNULL`, so git's error text is never decoded. Stdout still decodes strictly, and the memo logic is unchanged.
- **`_handoff()`:** both prints now go through `sdlc._json_text()`.

I ran `pytest -n 2 -k "literal or surrogate or glob or non_utf8 or handoff"` on `tests/test_release.py`, `tests/test_release_pull_request.py` and `tests/test_train.py`. All 6 selected tests passed in 1.41s:
- `test_git_answers_none_when_its_error_names_a_path_that_isn_t_utf_8`
- `test_a_committed_name_that_isn_t_utf_8_is_never_unready`
- `test_a_file_named_as_a_glob_is_released_alone`
- `test_putting_back_a_file_named_as_a_glob_leaves_the_rest`
- `test_a_file_named_as_a_glob_is_proposed_alone`
- `test_the_handoff_prints_a_child_s_escaped_name_as_it_was_printed`

Together they cover the local release, the proposed release, `_put_back()`, `_release_unready()`, `_git()` and `_handoff()`.
