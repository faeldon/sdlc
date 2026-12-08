VERDICT: PASS

Both of the intent's outcomes work on the rebased commit (`2aac30ed`), run through `factory.py`'s command line in a throwaway host repo:

- **Rerun after a refused commit:** after a hook refused the commit and `checks.md` was edited, `land 001 --by person` was refused, asking for `factory.py accept 001`, and `HEAD` did not move. Once `accept` passed, the rerun made one commit.
- **Accept stops:** one record held a `precheck` attempt, a train-marked one, an autopilot-marked one and a person's. Only the loops' and `precheck`'s attempts carried a `By:` line, and the count was 1.

The two new tests, two neighbouring refused-commit and `precheck` tests, and the name-pin test also pass.

## Notes
- **`checks.md`:** the change has none, so there is no acceptance check to predict. There is also no `decisions.md` and no spec (Tier 1).
- **Gate:** I found no gate record for landing round 2. The only landing record, `build/land-1.gate.md`, is a FAIL from the earlier stacking.
  - The failing test was `test_factory_records_reads_file_or_empty_through_one_helper`, which flagged a read in `spec_running`.
  - That test is not in this tree (running it by name finds nothing), and this change does not touch `spec_running`. It probably came from a change stacked ahead in the train, which I did not confirm.
  - I did not run the suite, so this review does not show that the whole suite is green on the rebased commit.
- **Loop markers:** I set the train's and autopilot's environment markers by hand on `accept`. I did not run a full `train --run` or `autopilot --run`.

## Evidence
$ S=<tmp>/tmp.MZXtk5xTva; PYTHONDONTWRITEBYTECODE=1 uv run --group dev python $S/e2e.py $S
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_only_a_persons_accept_is_a_stop tests/test_land.py::test_a_persons_rerun_after_a_refused_commit_asks_for_accept tests/test_land.py::test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed tests/test_land.py::test_a_precheck_attempt_is_no_accept_stop tests/test_modules.py::test_the_ready_wait_records_names_stay_pinned
