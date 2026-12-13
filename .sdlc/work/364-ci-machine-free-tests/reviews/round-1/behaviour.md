VERDICT: PASS

## Notes

- **checks.md:** the change has none, so there is nothing to predict. It is Tier 1, and the two tests are the proof of the outcome.
- **End-to-end path:** I ran the two named tests on macOS and both passed. I also ran them in a scratch copy of the working tree with `TMPDIR=/tmp` and pytest's temp directory under `/tmp`, and both passed there too.
- **The tests still catch breakage:** I broke one thing at a time in the scratch copy, and the matching test failed each time.
  - With heredoc splitting turned off in `plugins/factory/scripts/evidence.py`, the evidence test failed.
  - With the `ui` and `ux` reviewers sharing one screenshot folder in `factory.py`, the UI test failed (`ui` exited 1).
  - With the pinned `[machine] slots` line removed and the core count still at 1, the 20-second barrier broke, so the pin is what lets the two reviews meet.
- **Reading the mutation runs:** `mutate.sh` exits 0 because its last step restores the mutated file. The result of each of those runs is the `1 failed` in its output, not the exit code.
- **Other tests in the two files:** a search for `/tmp`, `gettempdir`, `usable_cores`, `Barrier` and `cpu_count` found only the lines this change writes, plus the existing barrier.
- **The suite:** `.sdlc/work/364-ci-machine-free-tests/build/round-1.gate.md` records PASS with `Scope: round`. The landing's gate runs the whole suite.
- **Not verified: Linux CI.** Neither Linux itself nor main's CI was run, so "Main's CI is green again on Linux" can only be confirmed after the landing pushes. `gh` isn't installed in this shell, so I couldn't check the current CI log for any other Linux failure.

## Evidence

$ uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run tests/test_factory_ui.py::test_the_ui_and_ux_reviews_of_a_round_run_at_once
$ cd /tmp/beh364.MlJYpK/repo && TMPDIR=/tmp uv run --quiet --group dev pytest -q -p no:cacheprovider --basetemp=/tmp/beh364.MlJYpK/bt tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run tests/test_factory_ui.py::test_the_ui_and_ux_reviews_of_a_round_run_at_once
$ sh /tmp/beh364.MlJYpK/mutate.sh plugins/factory/scripts/evidence.py 'if not m or "\n" in m.group(0)' 'if True or "\n" in m.group(0)' tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run
$ sh /tmp/beh364.MlJYpK/mutate.sh plugins/factory/scripts/factory.py 'where = _reports(root) / "shots" / folder.name / label / role' 'where = _reports(root) / "shots" / folder.name / label' tests/test_factory_ui.py::test_the_ui_and_ux_reviews_of_a_round_run_at_once
$ sh /tmp/beh364.MlJYpK/mutate.sh tests/test_factory_ui.py '_on_main(root, toml + f"\n[machine]\nslots = {slots}\n")' '_on_main(root, toml)' tests/test_factory_ui.py::test_the_ui_and_ux_reviews_of_a_round_run_at_once
