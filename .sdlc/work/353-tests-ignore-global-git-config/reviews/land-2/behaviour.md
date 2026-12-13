VERDICT: PASS

## Notes

- **The requested fix:** all seven tests that call `monkeypatch.undo()` pass with a signing config in force, including `test_the_handoff_passes_the_hold_and_the_child_takes_no_lock`. The fix is in `tests/conftest.py`: the isolation and the author identity are now set once per session, where a test's own `undo()` can't remove them. I found no module-scoped or wider fixture that could run git before it.
- **End-to-end path:** I ran named tests with a stand-in `HOME`, XDG config, system config and `GIT_CONFIG_GLOBAL`. Each asked to sign with a `gpg` that doesn't exist and set an unusual `init.defaultBranch` and `core.hooksPath`. All passed: 7, then 54, then 177. Your real git config was not edited.
- **The whole suite:** I didn't rerun it. `build/land-2.gate.md` records PASS for `./check.sh`, exit 0, on build `d5600b762135c958`. `build/land-2.md` says the builder's own gate run never started, but this later record covers it. I don't know whether that run had signing on, and I ran only the files above with the stand-in config.
- **checks.md:** the change folder has none, so there is nothing to predict.
- **Already recorded:** git's default global ignore and attributes files are still read (F1 in `findings.md`, filed as 2026-12-13-9). I haven't raised it again.
- **Windows:** I couldn't run the `portable` tests there.
- **Scratch:** the stand-in config is left in `/tmp/b353r2.drRySy`.

## Evidence

$ S=$(mktemp -d /tmp/b353r2.XXXXXX) && mkdir -p "$S/home/<name>/git" && printf '[commit]\n\tgpgsign = true\n[gpg]\n\tprogram = /nonexistent/gpg\n[init]\n\tdefaultBranch = weird\n[core]\n\thooksPath = /nonexistent/hooks\n' > "$S/home/.gitconfig" && cp "$S/home/.gitconfig" "$S/home/<name>/git/config" && cp "$S/home/.gitconfig" "$S/system" && echo "$S"

$ UV_CACHE_DIR="$(uv cache dir)" UV_PYTHON_INSTALL_DIR="$(uv python dir)" HOME=/tmp/b353r2.drRySy/home XDG_CONFIG_HOME=/tmp/b353r2.drRySy/home/.config GIT_CONFIG_SYSTEM=/tmp/b353r2.drRySy/system GIT_CONFIG_GLOBAL=/tmp/b353r2.drRySy/home/.gitconfig uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_the_handoff_passes_the_hold_and_the_child_takes_no_lock tests/test_train.py::test_resolve_continue_reads_rebase_head_once tests/test_land.py::test_a_fix_list_that_cant_be_vouched_is_never_written tests/test_host_cases.py::test_a_timed_out_scope_on_windows_kills_the_tree tests/test_evidence_record.py::test_a_failed_record_files_the_reply_and_is_named tests/test_holding.py::test_nothing_waiting_leaves_the_question_as_it_was tests/test_holding.py::test_a_stop_that_asks_spends_the_yes

$ UV_CACHE_DIR="$(uv cache dir)" UV_PYTHON_INSTALL_DIR="$(uv python dir)" HOME=/tmp/b353r2.drRySy/home XDG_CONFIG_HOME=/tmp/b353r2.drRySy/home/.config GIT_CONFIG_SYSTEM=/tmp/b353r2.drRySy/system GIT_CONFIG_GLOBAL=/tmp/b353r2.drRySy/home/.gitconfig uv run --group dev pytest -q -p no:cacheprovider tests/test_suite_shape.py tests/test_adoption.py tests/test_train.py::test_the_lock_is_reentrant_in_a_thread_and_exclusive_across_threads tests/test_function_heat.py tests/test_comment_health.py

$ UV_CACHE_DIR="$(uv cache dir)" UV_PYTHON_INSTALL_DIR="$(uv python dir)" HOME=/tmp/b353r2.drRySy/home XDG_CONFIG_HOME=/tmp/b353r2.drRySy/home/.config GIT_CONFIG_SYSTEM=/tmp/b353r2.drRySy/system GIT_CONFIG_GLOBAL=/tmp/b353r2.drRySy/home/.gitconfig uv run --group dev pytest -q -p no:cacheprovider -n 2 tests/test_hand_gate.py tests/test_evals.py tests/test_surface.py tests/test_resolve.py
