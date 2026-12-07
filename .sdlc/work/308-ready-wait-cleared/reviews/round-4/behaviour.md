VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/landing.py:558: a change that is shipped but not committed shows its checks as `passed` even when the latest vouched accept attempt is `FAIL`. After a passed `precheck` and a refused commit, I edited `checks.md` to a failing command and ran `factory.py accept 001`, which recorded `FAIL`. `land-check` still showed `passed: true`, no signals and `clear: true`, and `land 001 --by auto` committed with `Sdlc-Landed: by=auto`. R12 says a `FAIL` record shows unpassed. Fix: have the `_shipped_uncommitted()` branch also require the latest attempt to be `PASS` (`_accept_state(where, folder, settled=True) == "PASS"`), and add a test where a failed `accept` after the refused commit leaves the checks unpassed and `auto` refused.

## Notes

**The two changes kept last round are both made:**
- **Failed `auto` commit:** a direct `land --by auto` refused on the hook. Its rerun then committed with `Sdlc-Landed: by=auto`.
- **README signal list:** it now reads "acceptance checks not already passed on the build as it stands".

**Also checked:**
- **Unvouched record:** a hand-edited `build/land-accept.md` showed the check unpassed, raised "acceptance checks to run: 1", and `auto` was refused.
- **Same fault with a held record:** with only a held attempt, and `intent.md` set to `stage: shipped` by hand, `land-check` also showed the check as `passed` and `clear: true`, though it never ran. The settled-`PASS` condition above should cover this too; include it in the test.
- **Code changed after the refused commit:** when `README.md` changed and `accept` failed, `auto` was refused only because of "changed since its last review". The question still said the checks had passed.
- **Under a train:** after a refused commit, a second `train --run` stopped at `eject` even with the hook removed, although the first stop said to fix it and rerun. The rework did not touch that code and I did not compare it with the base, so I raise nothing on it.

**`checks.md`:** the change has none, so there is no check to predict.

**Suite:** the round's gate record, `build/round-4.gate.md`, is green, and I did not run the suite again. The named tests for the rework pass (10 passed). The rest of the end-to-end path (the split at close, the train log, the retrospective's shares) was not touched by this rework, so I did not run it again.

## Evidence

$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev python /tmp/behaviour308r4.8Z9xN3/e2e.py "$PWD" /tmp/behaviour308r4.8Z9xN3
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev python /tmp/behaviour308r4.8Z9xN3/fail_after.py "$PWD" /tmp/behaviour308r4.8Z9xN3
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev python /tmp/behaviour308r4.8Z9xN3/fail_checks.py "$PWD" /tmp/behaviour308r4.8Z9xN3
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider -n 4 tests/test_land.py::test_an_auto_landing_with_passed_checks_commits_on_rerun tests/test_land.py::test_an_unvouched_pass_is_not_passed tests/test_land.py::test_a_failed_held_or_stale_precheck_lands_as_today tests/test_land.py::test_land_question_says_checks_passed tests/test_land.py::test_checks_passed_on_the_build_as_it_stands_are_no_signal tests/test_land.py::test_a_pass_recorded_at_build_is_current_at_test
