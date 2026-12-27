I made all six fixes and each has a test that failed on the old code and passes now. The whole check ran green at the end (ruff, the full suite, plugin validate). Nothing is committed, and no decision is needed from you.

**What changed**
- **Release paths are read literally.** The release used to hand each file name to git as a pattern, so a tracked file named `*` that `after_bump` changed could pull other files into the release commit. Six git calls now take `--literal-pathspecs`:
  - the local release's `git add` in `commit()` (`scripts/sdlc.py`);
  - `_put_back()`'s `reset`, `ls-tree` and `checkout` (`scripts/sdlc.py`);
  - the proposed release's forced `add` in its own index (`scripts/closing.py`);
  - `_release_unready()`'s `ls-tree` (`scripts/closing.py`).
- **`_release_unready()`** now reads that list through `_git_paths()` instead of the strict `_git()` and a split by hand (nit 2026-12-26-46).
- **`_git()`** no longer keeps git's stderr. It sends stderr to `DEVNULL` rather than reading it leniently, since it never read it anyway. Stdout is still decoded strictly in text mode, so a successful answer (Windows newline handling included) and the memo are unchanged. I didn't capture bytes as the Approach also allowed, because bytes mode would have dropped the newline handling.
- **`_handoff()`** prints both its reports through `sdlc._json_text()`.

**Tests added, each broken on purpose to show it can fail**
- **Local release** (`tests/test_release.py::test_a_file_named_as_a_glob_is_released_alone`): a tracked `*`, plus an untracked `notes.txt` and an ignored `secret.env` beside it. With the literal flag removed from `commit()`'s `add`, the commit also took `notes.txt`. On this path a plain `git add` skips ignored files, so the untracked file is what leaks.
- **Proposed release** (`tests/test_release_pull_request.py::test_a_file_named_as_a_glob_is_proposed_alone`): with the flag removed from the forced `add`, the proposed commit took `secret.env`.
- **`_put_back()`** (`test_putting_back_a_file_named_as_a_glob_leaves_the_rest`): with the flag removed from its `reset`, it also unstaged an unrelated staged `pkg.json`.
- **`_release_unready()`** (`test_a_committed_name_that_isn_t_utf_8_is_never_unready`): putting back the old `_git()` read raised `UnicodeDecodeError` on a committed name that isn't UTF-8.
- **`_git()`** (`test_git_answers_none_when_its_error_names_a_path_that_isn_t_utf_8`): with stderr captured again, `ls-files --error-unmatch` on such a name raised `UnicodeDecodeError` instead of answering None.
- **`_handoff()`** (`tests/test_train.py::test_the_handoff_prints_a_child_s_escaped_name_as_it_was_printed`, marked portable): going back to `json.dumps` raised `UnicodeEncodeError` on the lone surrogate.

Every broken line was put back with Edit and the six tests run green again. The literal flag on `_release_unready()`'s `ls-tree` has no failing run of its own, because git matches a name exactly before treating it as a pattern, so that list's answer can't differ.

**Tests run**
- `tests/test_release.py`, `tests/test_release_pull_request.py`, `tests/test_train.py`: 663 passed, 6 skipped.
- The six new tests by name plus `tests/test_windows.py`: 383 passed.

**Left out:** the intent's open question, `factory.py`'s `_git_call()`, which decodes stderr strictly the same way. No release path uses it, so it's an unticked line in `notes.md`.

**Docs:** the diff adds no count, list or command, so no doc restates anything it changes.

- UNTESTABLE: none

No `SKIP REVIEW` line: `scripts/closing.py` is a `[review] sensitive` path, so the full panel runs.

## Evidence

```
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" tests/test_release.py tests/test_release_pull_request.py tests/test_train.py
$ uv run --group dev ruff check scripts tests
$ uv run --group dev ruff format --check scripts tests
$ uv run --group dev pytest -q tests/test_release.py::test_putting_back_a_file_named_as_a_glob_leaves_the_rest tests/test_release.py::test_a_committed_name_that_isn_t_utf_8_is_never_unready tests/test_release.py::test_git_answers_none_when_its_error_names_a_path_that_isn_t_utf_8 tests/test_release.py::test_a_file_named_as_a_glob_is_released_alone tests/test_release_pull_request.py::test_a_file_named_as_a_glob_is_proposed_alone tests/test_train.py::test_the_handoff_prints_a_child_s_escaped_name_as_it_was_printed tests/test_windows.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 617
```
