VERDICT: PASS

## Notes
- `checks.md` does not exist for this change, so there are no acceptance checks to read.
- The spec names no command a person would run. I ran the nearest path, the change's own scratch-repo tests, which drive `cmd_release` and the proposed-release path through `after_bump` and `prepare`.
- The "disk" variants (a real file with a non-UTF-8 name) skip on this macOS filesystem, which refuses such names. The "index" variants cover the same code paths and ran.
- The gate record `build/round-1.gate.md` is PASS (`./check.sh --round --remote`, Scope: round). I did not rerun it.
- Decisions D1–D3 are answered and settled. I raised none of them again.
- `closing.py` itself changed only in `_emit()`. Its `read-tree`, `add -f` and `strays` paths get their names from `sdlc.py`'s `_git_paths()`. The pull-request tests cover them.

## Evidence
I ran `uv run --group dev pytest -q tests/test_release.py -k isn_t_utf_8 tests/test_release_pull_request.py`. Eight tests passed and four skipped.

- **Local release:** the two index variants of the new local-release tests pass. Their `after_bump` and `prepare` steps work on a tracked file whose name is `caf\xe9.lock`, held in git's index alone.
- **Release through a pull request:** `test_a_tracked_name_that_isn_t_utf_8_round_trips_through_a_proposal` passes for the index variants of both steps.
  - A proposal under the odd name lists it as `"caf\351.lock"` in the pushed branch.
  - A `prepare` that touches it is refused by name, and nothing is pushed.
- **Stray file:** the stray-name test skipped here because it needs a real file on disk.
- **Printed report:** the odd name appears as JSON's `\udcXX` escape through `_json_text()`. Nothing raised, which matches D1's decision.
