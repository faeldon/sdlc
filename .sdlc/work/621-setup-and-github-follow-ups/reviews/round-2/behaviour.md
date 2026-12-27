VERDICT: PASS

Both changes kept from last round were made. The tests for them pass, and the checks.md reading below was done on a file that doesn't exist.

## Notes
- `checks.md` does not exist in the change folder (`bat` reported "No such file"), so there are no acceptance checks to read.
- Kept change 1 (`cmd_readiness()`): done. `git.base` is now `missing` and required only when `not base`, which covers `unset` and `refused`. A base that is set but absent is `ok` and not required. The new tests are `test_a_set_base_branch_that_isn_t_here_is_not_setup_s_to_ask` and `test_a_repo_with_no_commits_and_its_base_set_is_complete`.
- Kept change 2 (CONTRIBUTING.md wrap): done. The `land_facts` bullet at lines 604–609 is now at most 98 columns. "A `base` the host doesn't have yet…" and "`pr-check --setup`" are re-wrapped as asked. The only lines over 100 columns in the file are other bullets and table rows (the reload table and the `./check.sh` lines), not the `land_facts` bullet.
- Gate: `build/round-2.gate.md` is the script's record. I did not rerun it.

## Evidence
The spec has no separate end-to-end command, so I ran the closest path, `cmd_readiness()` through the tests that drive it.

- **Code read:** `scripts/sdlc.py` `cmd_readiness()` at line 15579 and the lines after it. The `git.base` item reads `missing` and required only when the base is empty. A set base returns `ok`, with the refusal text as detail if there is one.
- **Tests run:** `uv run --group dev pytest tests/test_readiness.py tests/test_register_github.py -q -n 2` (`SDLC_CPUS=2`). 115 passed in 56s. They cover the readiness cases above, the `drafts.md` asks-for-base test (`test_setup_asks_for_a_base_branch_unset_or_refused`), and the register's stop-and-resend tests.
- **Docs:** I measured the line lengths of CONTRIBUTING.md lines 600–620 with `awk`.
