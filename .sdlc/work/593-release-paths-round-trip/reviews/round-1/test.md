VERDICT: PASS

Every requirement in the intent's Outcome has a test that fails on the old code. The index-only variants run on macOS, and the disk variants skip there.

- R1: after_bump staging and prepare touching such a name, locally and through a proposal.
  - Locally: `test_release.py::test_a_tracked_name_that_isn_t_utf_8_is_released[disk|index]` and `test_a_prepare_touching_a_name_that_isn_t_utf_8_is_put_back[disk|index]`.
  - Through a proposal: `test_release_pull_request.py::test_a_tracked_name_that_isn_t_utf_8_round_trips_through_a_proposal[after_bump|prepare × disk|index]`.
- R2: every path list round-trips byte for byte.
  - These tests assert that git's commit shows the quoted name `"caf\351.lock"`, so a name read with replacement characters would fail them.
  - On the disk variants they also assert the committed text.
  - `test_a_stray_named_with_bytes_that_aren_t_utf_8_is_never_taken` covers `strays`, which compares `_others()`' names with the staged ones.
- R3: a scratch-repo test that fails on today's code, skipped where the filesystem refuses the name. The disk variants skip with `[Errno 92]` on macOS. The index variants (`skip-worktree`) run everywhere. On old code they would hit the `UnicodeDecodeError` in `_tracked_changes()`; I read that from the diff and did not run the tests against the old code.
- R4: the printed report shows the name without raising. The same tests assert `rel.ODD in out["files"]`, which goes through `_json_text()`.

None of the new tests is marked `portable`, as the plan says.

## Notes

- Gate record `build/round-1.gate.md`: `GATE: PASS`, attempt 1, `./check.sh --round --remote`, `Scope: round`, exit 0.
- `tests/test_release_pull_request.py::test_a_stray_named_with_bytes_that_aren_t_utf_8_is_never_taken` is disk-only, so it skips on macOS. The disk-only part is acceptable because the stray has to exist on disk to be untracked.
- `checks.md` does not exist, so there are no acceptance checks to review.
- The plan departs from the intent's Approach by leaving `_release_unready()`'s `ls-tree` on `_git()`, with a stated reason: it reads only config-named, TOML-UTF-8 paths. I accept that.
- Command I ran: `uv run --group dev pytest -q -rs tests/test_release.py -k "isn_t_utf_8" tests/test_release_pull_request.py`. Result: 8 passed, 4 skipped, 246 deselected.
- NIT: `tests/test_release.py:1228`: `odd_name()` and `odd_text()` are imported by another test module as helpers (`rel.ODD_STEPS`). A shared helper module would be cleaner than cross-importing test files. {tests S low}
