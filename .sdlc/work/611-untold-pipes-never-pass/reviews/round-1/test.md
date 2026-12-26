VERDICT: PASS

Every requirement has a test that fails on today's code, and the gate is green.

## Notes

- **R1:** `test_a_later_untold_run_is_the_one_judged` covers the later untold pipe, the later masked run, the `! ` form and a later call with no exit. All of them check the `part-run` cause or the refusal words. `test_the_latest_run_wins_whole_or_part` and `test_a_cited_part_has_no_better_exit_than_the_call_s` have the old-rule assertions flipped.
- **R2:** `test_a_later_told_green_still_clears_an_earlier_run` runs red and untold earlier runs against whole, told-part and stage-exit `[0, 0]` later runs. It also checks that a later red run still fails.
- **R3:** `test_a_pipe_before_the_final_one_is_never_judged_by_its_last_stage` covers both the with-stages and no-stages cases, `part-run`, pipefail, the whole-call case and a row ending in the final pipeline. The `told` row in `test_a_row_is_told_only_when_each_of_its_commands_is` is flipped.
- **R4 and R5:** the machine tests run in both bash and zsh. They check that the output and exit pass through and no scratch file is left behind. R5's test accepts either stage line for the errexit call, because bash 3.2 and zsh/bash 4+ differ. That follows `decisions.md` D1 and is sound.
- **R6 and R7:** the tests use a key-alone line, swapped lines, a hook-refused call and the "fewer lines than runs" case.
- **R8:** both the held and kept lists are extended, including the `-v` of a later command.
- **R9:** the `checks.md` section is sound. It would fail only on a revert, and I confirmed the grep chain exits 0 on the current tree. I did not run the check through `accept`.
- **Gate:** the record shows `Verdict: PASS` for `./check.sh --round --remote` with `Scope: round`, on attempts 1 and 2. I did not rerun the suite. I ran only the named tests in the foreground: 9 passed in `tests/test_evidence_record.py` and 7 passed in `tests/test_machine.py`.
- **Real replies:** the change narrows readers of agent-written stage lines and calls. The R6 and R7 tests build their shapes from the stream's call forms and stage-line formats already in the suite, not from invented ones. I raise no finding on that.
