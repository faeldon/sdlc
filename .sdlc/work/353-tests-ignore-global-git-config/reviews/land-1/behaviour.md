VERDICT: CHANGES

- CHANGE: tests/test_train.py:299: with `commit.gpgsign=true` in the global config, `test_the_handoff_passes_the_hold_and_the_child_takes_no_lock` fails (`git … commit -m 'ship 001-reopen'` exits 128), though it passes without that config. Its `monkeypatch.undo()` also removes the autouse fixture's `GIT_CONFIG_GLOBAL` and `GIT_CONFIG_NOSYSTEM`, so the rest of the test reads the person's git config. The intent says every test reads none and the suite passes with signing on. Scope the patch with `with monkeypatch.context() as patched:` instead, or keep the isolation somewhere `undo()` can't remove it. The other `monkeypatch.undo()` calls drop the isolation the same way: `tests/test_train.py:1895`, `tests/test_land.py:4630`, `tests/test_host_cases.py:623`, `tests/test_evidence_record.py:471` and `tests/test_holding.py:393` and `:1078`.

## Notes

- **End-to-end path:** I ran named tests with a stand-in `HOME`, XDG config and system config that sign every commit with a `gpg` that doesn't exist. Your real `~/.gitconfig` was not edited.
  - `tests/test_suite_shape.py`, all of `tests/test_adoption.py`, the lock test the intent names and two of the tests that call `undo()` passed (28 passed).
  - In a second run of five tests that call `undo()`, the handoff test failed and the other four passed. I infer that nothing after their `undo()` needs a commit or a global setting.
  - The handoff test passes without the stand-in config, so the config causes the failure.
- **The whole suite:** I didn't rerun it. `build/land-1.gate.md` records PASS for `./check.sh`, exit 0. That run evidently had no signing config that reached this test, so it doesn't show the outcome the intent asks for.
- **Other failures:** I didn't run every test with the stand-in config, so there may be others.
- **checks.md:** the change folder has none, so there is nothing to predict.
- **Already recorded:** git's default global ignore and attributes files are still read (F1 in `findings.md`). I haven't raised it again.
- **Windows:** I couldn't run the `portable` tests there.
- **Scratch:** the stand-in config is left in `/tmp/b353r.O8mNVx`.

## Evidence

$ grep -n 'monkeypatch.undo' tests/*.py

$ S=$(mktemp -d /tmp/b353r.XXXXXX) && mkdir -p "$S/home/<name>/git" && printf '[commit]\n\tgpgsign = true\n[gpg]\n\tprogram = /nonexistent/gpg\n' > "$S/home/.gitconfig" && cp "$S/home/.gitconfig" "$S/home/<name>/git/config" && cp "$S/home/.gitconfig" "$S/system" && echo "$S"

$ UV_CACHE_DIR="$(uv cache dir)" UV_PYTHON_INSTALL_DIR="$(uv python dir)" HOME=/tmp/b353r.O8mNVx/home XDG_CONFIG_HOME=/tmp/b353r.O8mNVx/home/.config GIT_CONFIG_SYSTEM=/tmp/b353r.O8mNVx/system uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_the_handoff_passes_the_hold_and_the_child_takes_no_lock tests/test_train.py::test_resolve_continue_reads_rebase_head_once tests/test_land.py::test_a_fix_list_that_cant_be_vouched_is_never_written tests/test_host_cases.py::test_a_timed_out_scope_on_windows_kills_the_tree tests/test_holding.py::test_hold_wait_returns_at_its_bound_still_waiting

$ UV_CACHE_DIR="$(uv cache dir)" UV_PYTHON_INSTALL_DIR="$(uv python dir)" HOME=/tmp/b353r.O8mNVx/home XDG_CONFIG_HOME=/tmp/b353r.O8mNVx/home/.config GIT_CONFIG_SYSTEM=/tmp/b353r.O8mNVx/system uv run --group dev pytest -q -p no:cacheprovider tests/test_suite_shape.py tests/test_adoption.py tests/test_train.py::test_the_lock_is_reentrant_in_a_thread_and_exclusive_across_threads tests/test_evidence_record.py::test_a_failed_record_files_the_reply_and_is_named tests/test_holding.py::test_nothing_waiting_leaves_the_question_as_it_was

$ uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_the_handoff_passes_the_hold_and_the_child_takes_no_lock
