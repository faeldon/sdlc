VERDICT: PASS

The change kept last round is made. After a refused commit, editing `checks.md` without running `accept` now shows the checks unpassed, `land-check` is not `clear`, and `land 001 --by auto` refuses with `acceptance checks to run: 1`. No `Sdlc-Landed` commit is made.

I ran this in scratch repos, calling the factory's own `precheck`, `accept`, `land-check` and `land` functions. A commit hook refused the first landing each time.

| After the refused commit | Checks shown | `auto` rerun |
|---|---|---|
| nothing edited | passed | commits `by=auto` |
| nothing edited, build includes a deleted, a renamed and a new file | passed | commits `by=auto` |
| `checks.md` edited to `false` | unpassed | refused |
| a section appended to `checks.md` | unpassed | refused |
| `README.md` edited | unpassed | refused |
| a new file staged | unpassed | refused |
| checks edited to fail, `accept` records `FAIL` | unpassed | refused |
| checks edited, `accept` records `PASS` | passed | commits `by=auto` |

- PREEXISTING: plugins/factory/scripts/landing.py:1630: `_land_readiness()` asks for `accept` only at `stage: test`. So `land --by person` on a change shipped with its commit refused would commit even with its checks unpassed. This change leaves that condition as it was, and `auto` is refused by the signal. I found this by reading the code and did not run the `--by person` case.

## Notes

- **`checks.md`:** this change's folder has none, so there are no acceptance checks to predict.
- **Named tests:** the ones for the rework passed, along with those for `precheck`, the landing question, the failed, held and stale cases, the verdicts step and close's wait split (13 passed).
- **Whole suite:** I did not run it. `build/round-6.gate.md` records `./check.sh` as PASS for this round.
- **Not run:** a real factory build, a train or a close with agents, since each needs paid sessions.
- **Scratch script:** it lives in a temporary directory, imports the helpers in `tests/test_land.py`, and builds its repos in temporary directories.

## Evidence

$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.M6UzmQZMo9/e2e.py
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed tests/test_land.py::test_a_fail_after_a_refused_commit_leaves_the_checks_unpassed tests/test_land.py::test_an_auto_landing_with_passed_checks_commits_on_rerun tests/test_land.py::test_a_landing_whose_commit_failed_commits_on_rerun tests/test_land.py::test_a_pass_recorded_at_build_is_current_at_test tests/test_land.py::test_a_failed_held_or_stale_precheck_lands_as_today tests/test_land.py::test_land_question_says_checks_passed tests/test_land.py::test_precheck_runs_read_only_checks_and_marks_no_landing tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait tests/test_factory_loop.py::test_verdicts_names_precheck_before_handback
