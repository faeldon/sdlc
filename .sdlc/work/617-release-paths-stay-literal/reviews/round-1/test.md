VERDICT: PASS

Every requirement has a test that fails on the old code, and each of the six new tests passes with the change in place.

## Notes
- **R1, the glob-named file in a release (local and proposed).** `test_a_file_named_as_a_glob_is_released_alone` covers the local release. It asserts the commit holds only `*`, `pkg.json` and `pyproject.toml`, with the untracked `notes.txt` and the ignored `secret.env` left out. `test_a_file_named_as_a_glob_is_proposed_alone` covers the proposed release's forced `add` in its own index, and checks that `secret.env` is left out. `test_putting_back_a_file_named_as_a_glob_leaves_the_rest` covers `_put_back()`.
- **R2, `_release_unready()` on a non-UTF-8 name.** `test_a_committed_name_that_isn_t_utf_8_is_never_unready` covers it.
- **R3, `_git()` on a git error naming a non-UTF-8 path.** `test_git_answers_none_when_its_error_names_a_path_that_isn_t_utf_8` covers it, and also asserts that a successful call still returns its output.
- **R4, `_handoff()` on a child report holding a `\udcXX` escape.** `test_the_handoff_prints_a_child_s_escaped_name_as_it_was_printed` covers it. It checks the escape is printed and that the printed JSON reads back as the same name. It is marked `portable`.
- **Tests run.** I ran `pytest -k "glob or isn_t_utf_8 or escaped_name"` on `tests/test_release.py`, `tests/test_release_pull_request.py` and `tests/test_train.py`: 14 passed, 4 skipped, which are other tests those names matched.
- **Do the tests fail without the change?** I reverted the `scripts/` diff, reran the same tests, then restored it. All six new tests failed. The hand-off test failed with `UnicodeEncodeError` at `closing.py:1125`. The change is restored and the tree is as I found it.
- **Gate.** `build/round-1.gate.md` is `GATE: PASS` (`./check.sh --round --remote`, Scope: round, exit 0). I didn't run the gate.
- **`checks.md`.** There is none, and none is needed: every test above is a real test of behaviour.
- **Left out of scope.** The spec's open question on `factory.py`'s `_git_call()` isn't on a release path, so the change doesn't touch it.
