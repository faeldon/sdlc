VERDICT: PASS

## Notes

- The change has no `checks.md`, so there are no acceptance checks to read.
- The spec and intent name no single end-to-end command. I ran the closest path, the named tests that exercise the change. Together they cover ship staging only the change's own files and refusing unclaimed untracked paths. They also cover `--add`, preflight listing untracked paths, and the landing committing the build's new file while leaving a stray. For the escalation fix, they cover a backticked look line being read as a reason and an ESCALATE with no readable reason being a stop. All 20 tests passed.
- The gate record for round 1 reads `GATE: PASS` (`./check.sh`, exit 0). I did not run the gate or the whole suite myself.
- I did not run the other tests in those files or any other part of the suite.

## Evidence

$ cat .sdlc/work/246-own-files-and-readable-escalations/build/round-1.gate.md
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py::test_ship_stages_an_untracked_file_only_when_added tests/test_sdlc.py::test_ship_refuses_an_untracked_file_nothing_claims_before_any_write tests/test_sdlc.py::test_an_added_path_that_is_not_an_unclaimed_untracked_file_refuses tests/test_sdlc.py::test_ship_adds_named_paths_only tests/test_preflight.py::test_preflight_lists_untracked_paths_outside_the_change tests/test_skills.py::test_ship_skill_names_untracked_and_add tests/test_land.py::test_land_commits_the_builds_new_file_and_leaves_a_stray tests/test_land.py::test_land_without_a_snapshot_refuses_an_untracked_path tests/test_factory_decisions.py::test_a_backticked_look_line_is_a_reason tests/test_factory_decisions.py::test_a_backticked_escalated_default_is_weighed tests/test_factory_loop.py::test_an_escalate_with_no_reason_it_reads_is_a_stop tests/test_factory_loop.py::test_an_escalate_with_one_look_reason_is_done
