VERDICT: PASS

## Notes

I walked each Outcome item against the diff. All of them are done and tested. I did not run the gate or any test. I took the gate's record, `build/round-1.gate.md`, as green.

- **Literal pathspecs:** `--literal-pathspecs` is now on these calls:
  - `_put_back()`'s `reset`, `ls-tree` and `checkout`
  - the local release's `add` in `commit()`
  - the proposed release's index build (`read-tree`, `add -f`, `write-tree`)
  - `_release_unready()`'s `ls-tree`
- **Tests for the glob-named file:** `test_a_file_named_as_a_glob_is_released_alone` covers the local path. `test_a_file_named_as_a_glob_is_proposed_alone` covers the proposed path. Each puts an ignored file next to a tracked file named `*` and checks that only the `*` file is committed. `test_putting_back_a_file_named_as_a_glob_leaves_the_rest` covers `_put_back()`.
- **`_release_unready()`:** it now reads through `sdlc._git_paths()`, so the hand split on `\0` is gone. `test_a_committed_name_that_isn_t_utf_8_is_never_unready` covers a non-UTF-8 name.
- **`_git()`:** stderr now goes to `DEVNULL`. stdout's strict decode and the memo are unchanged, as the Constraints require. `test_git_answers_none_when_its_error_names_a_path_that_isn_t_utf_8` covers it.
- **`_handoff()`:** both reports now print through `sdlc._json_text()`. `test_the_handoff_prints_a_child_s_escaped_name_as_it_was_printed` covers it and reads the output back as the same name.
- **Done well:** the flag is added only where a name list is handed to git, so calls that rely on real pathspecs are untouched, as the Constraints ask. The new tests set up their own stray and ignored files, so they test the leak itself. They don't just check that a flag is present.
- **Comments:** the only comment the diff adds is the `(617)` pointer in `_git()`'s docstring, which is allowed.
- **Open question:** the intent asks whether `factory.py`'s `_git_call()` should change too. This diff leaves it alone, which matches the intent's default of leaving it out unless it sits on a release path.
