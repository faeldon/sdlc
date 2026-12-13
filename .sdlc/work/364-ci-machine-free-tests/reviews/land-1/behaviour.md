VERDICT: PASS

## Notes

- **checks.md:** the change has none, so there is nothing to predict. It is Tier 1, and the two tests are the proof of the outcome.
- **End-to-end path:** both named tests passed on macOS on the rebased tip. They also passed in a scratch clone of that tip with `TMPDIR=/tmp` and pytest's temp directory under `/tmp`.
- **The tests still catch breakage:** in the scratch clone I broke one thing at a time, and the matching test failed each time.
  - With heredoc splitting turned off in `plugins/factory/scripts/evidence.py`, the evidence test failed.
  - With the `ui` and `ux` reviewers sharing one screenshot folder in `factory.py`, the UI test failed (`ui` exited 1).
  - With the `[machine] slots` pin removed and the core count still at 1, the barrier broke after its timeout.
- **Reading those runs:** each of the three `mutate.sh` runs exits 1 because its test failed, which is the expected result.
- **Scratch clone:** I made it with `git clone` of the worktree into a `mktemp` directory under `/tmp`, wrote `mutate.sh` there and removed the directory afterwards. The script replaces one string, runs one test and restores the file.
- **The suite:** `.sdlc/work/364-ci-machine-free-tests/build/round-1.gate.md` records PASS with `Scope: round`. I did not run the whole suite; the landing's gate does.
- **Not verified:** neither Linux itself nor main's CI was run, so "Main's CI is green again on Linux" can only be confirmed after the landing pushes.

## Evidence

$ cd <path-to-clone> && uv run --group dev pytest -v tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run tests/test_factory_ui.py::test_the_ui_and_ux_reviews_of_a_round_run_at_once
$ cd /tmp/beh364land.m4I3Ux/repo && TMPDIR=/tmp uv run --quiet --group dev pytest -q -p no:cacheprovider --basetemp=/tmp/beh364land.m4I3Ux/bt tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run tests/test_factory_ui.py::test_the_ui_and_ux_reviews_of_a_round_run_at_once
$ S=/tmp/beh364land.m4I3Ux; sh $S/scripts/mutate.sh $S/repo plugins/factory/scripts/evidence.py 'if not m or "\n" in m.group(0)' 'if True or "\n" in m.group(0)' tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run
$ S=/tmp/beh364land.m4I3Ux; sh $S/scripts/mutate.sh $S/repo plugins/factory/scripts/factory.py 'where = _reports(root) / "shots" / folder.name / label / role' 'where = _reports(root) / "shots" / folder.name / label' tests/test_factory_ui.py::test_the_ui_and_ux_reviews_of_a_round_run_at_once
$ S=/tmp/beh364land.m4I3Ux; sh $S/scripts/mutate.sh $S/repo tests/test_factory_ui.py '_on_main(root, toml + f"\n[machine]\nslots = {slots}\n")' '_on_main(root, toml)' tests/test_factory_ui.py::test_the_ui_and_ux_reviews_of_a_round_run_at_once
