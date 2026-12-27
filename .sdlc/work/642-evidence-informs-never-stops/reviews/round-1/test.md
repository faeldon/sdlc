VERDICT: PASS

Every requirement has a test that fails without it, and no test can pass vacuously.

- R1: `tests/test_evidence_record.py::test_a_builder_report_is_never_stopped_for_its_citations` is parametrized over all eight former causes. Each case builds a vouched record that holds one call that started and gave an exit. It asserts there are no problems, no builder `mend` or `reask`, and no problem for `build/round-1.md`.
- R2: `tests/test_patch_round.py::test_a_patch_report_is_never_stopped_for_its_citations` runs the same eight cases and expects `gate`.
- R3: `test_a_builder_report_whose_session_ran_nothing_stops` covers three shapes of a run that never started a call: an empty record, only refused or backgrounded calls, and two runs with nothing started. Each is `stop` with `way: mend` and cause `no-evidence`. It also checks that a later empty run still passes on an earlier run's call. The patch-round twin is `test_a_patch_report_whose_session_ran_nothing_is_mended`.
- R4: the no-record, unvouched and `runs/unrecorded` tests are kept. The expected words now say "no command it cites can be checked", and a directory where the record goes is covered too.
- R5: the behaviour-check tests are kept. Decision D1 records that only the builder halves of two tests changed, and I agree with it.
- R6: `test_a_mending_session_records_no_replaced_line` asserts the run headers are `Task:` alone and that "Replaced:" never appears. `test_a_replaced_line_changes_no_call_read` shows an old record with a `Replaced:` line reads back call for call.
- R7: `test_a_ran_nothing_mend_writes_no_citation_record` asserts `runs/mend-causes` holds `no-evidence` alone and that no `runs/never-ran.jsonl` exists.
- R8: the old retro autonomy tests are untouched. The factory-agent cause test now skips the past-only causes, and the cause-name pin is kept.
- R9: `test_autonomy_counts_read_the_findings_that_rest_on_a_record` counts a CHANGE line naming `build/round-1.evidence.md`. It leaves out a line naming another path, `verified.md`, and the builder's report, and a change with none counts 0. The sum test checks `{count: 2, changes: 1, n: 2}` and the spurious-stops line.
- R10 to R13: these are covered by `checks.md`, and the greps are sound. Each fails if the prompts or docs regress, and none touches the tree. They match whitespace-squeezed text, so a rewrap won't break them. `evidence.py` is 870 lines, under the 1,200 cap.

The gate record (`build/round-1.gate.md`) is `GATE: PASS` for `./check.sh --round --remote`, with `Scope: round`. It doesn't show a test count in the tail I read. I ran only named tests, in the foreground, with `-n 1`: the evidence-record tests matching "citations", "ran_nothing", "without_a_record" or "behaviour", the patch ran-nothing test, and the retro tests matching "record", "citations" or "behaviour". The selection gave 93 passed.

## Notes

- The deleted `tests/fixtures/evidence-327-behaviour.*` has no remaining reference in `tests`, `scripts` or `plugins`.
- The `checks.md` sections I expect to pass at `factory.py accept` are "No prompt asks for a citation", "The reviewers and the approver read the record", "The citation judge is gone" and "The docs drop the citation judge". I did not run any of them.
- NIT: tests/test_evidence_record.py:803: the R1 test asserts that `build/round-1.md` has no problem line, but it doesn't check that `runs/mend-causes` is untouched. This is covered elsewhere. {tests S low}
