---
id: 611
slug: untold-pipes-never-pass
kind: plan
created: 2026-12-26
updated: 2026-12-26
---

# 611 — An untold piped run never passes a red producer, and command-run's capture edges close · plan

> Written after reading `evidence.py` (`_run_in()`, `_expected_run()`, `staged_calls()`,
> `READING_RE`, `_wrong()`), `factory.py` (`cmd_command_run()`, `staged_script()`,
> `tool_command()`, `_note_unstaged()`, `_claude()`) and the 607 tests in
> `tests/test_evidence_record.py` and `tests/test_machine.py`.

## Files to change

- `plugins/factory/scripts/evidence.py`: `_expected_run()` stops at the latest call holding the
  citation (R1); `_run_in()`'s row loop marks a row spanning an unpiped-failing `|` before
  `_final_start()` untold and piped (R3); `staged_calls()` pairs a key's lines with its runs by
  position, hook-refused calls left out (R6, R7); `READING_RE` reads every option word of `set`
  up to its command's end, and `shopt … verbose` (R8); the module docstring's reading 1 and *A
  pipe's stage exits*, and the three functions' docstrings (R9).
- `plugins/factory/scripts/factory.py`: `cmd_command_run()` builds its capture through a new
  `_capture_for()` (scratch file beside the stage file, `tool_command()` read only once a
  capture was added, R4) and, in a `finally` around the run, appends one line per captured run
  through a new `_note_staged()`, reusing `_note_unstaged()` for the key alone (R5); `_claude()`
  removes any `<stage file>.*` scratch left beside the stage file (R5); docstrings (R9).
- `tests/test_evidence_record.py`: new tests for R1, R2, R3, R6, R7; R8's cases added to
  `test_alias_or_set_v_keeps_a_capture_off`; the three old-rule assertions in
  `test_the_latest_run_wins_whole_or_part`, the told row in
  `test_a_row_is_told_only_when_each_of_its_commands_is` and the `later` case in
  `test_stage_lines_go_to_the_calls_they_belong_to` rewritten to the new rules.
- `tests/test_machine.py`: `test_a_word_shlex_cant_split_runs_as_handed` (R4) and
  `test_every_captured_run_leaves_one_stage_line` (R5), both over bash and zsh;
  `test_no_stage_file_is_left_after_a_session` also asserts no scratch file is left.
- `.sdlc/work/611-untold-pipes-never-pass/checks.md` (new): R9's docstring check.
- `plugins/factory/README.md`: *Per-command slots*' sentence on the stage file says one line per
  captured run and the scratch file removed with it (found while building).

As built, three departures from the lines above:

- `cmd_command_run()` keeps its run inline, in a `try` whose `finally` calls `_note_staged()`,
  rather than moving it into a helper: `tests/test_modules.py`'s `SHARED_CHILDREN` names
  `cmd_command_run` as the function holding the agent's child process.
- `test_a_cited_part_has_no_better_exit_than_the_call_s` held a fourth old-rule assertion the
  spec didn't list (a whole green `./check.sh`, then `./check.sh | tail`, passing). It is R1's
  own case, so it flips to the piped refusal, with the reverse order still passing.
- R5's test runs `exit 3; echo a | cat` for "an `exit` stopped it before its capture": the spec's
  `echo a | cat; exit 3` ends in a one-stage pipeline, so no capture follows it and it writes no
  line (asserted too). The Bash tool's `eval … && pwd -P` is an `&&` list, where zsh and bash 4
  and later ignore errexit, so `set -e; echo a | false` writes its real stage exits `0 1` there,
  and its key alone only under macOS's bash 3.2: the test takes either for that one call, since
  both are exactly one line.

Reused, not re-derived: `_final_start()`, `_piped()` (pipefail included), `_wrong()`'s existing
branches and constants for every refusal, `STAGE_LINE_RE`, `_agrees()`, `_refused()`,
`_hook_refused()`, `stage_key()`, `_note_unstaged()`.

## Work order

1. **Latest call judges (R1, R2).** Tests first, then `_expected_run()` returns the latest call's
   untold run instead of walking on. Old assertions in `test_the_latest_run_wins_whole_or_part`
   flip to the new words.
2. **A pipe before the final one (R3).** Test first, then the row check in `_run_in()`; flip the
   `told` row in `test_a_row_is_told_only_when_each_of_its_commands_is`.
3. **Pairing by position (R6, R7).** Tests first, then `staged_calls()` rewritten; the `later`
   case changes.
4. **Verbose (R8).** Cases first, then `READING_RE`.
5. **command-run's capture (R4, R5).** Tests in `test_machine.py` first, then `_capture_for()`,
   `_note_staged()`, the `finally`, and `_claude()`'s scratch sweep.
6. **Docstrings and `checks.md` (R9).**

Each step stands alone: 1–4 are pure readers, 5 is the writer, which the reader of step 3
already tolerates (it never sees fewer lines than runs from the new writer).

## Tests

- R1: `test_a_later_untold_run_is_the_one_judged` (both cases, `mend_causes` → `part-run`), and
  the rewritten `test_the_latest_run_wins_whole_or_part`.
- R2: `test_a_later_told_green_still_clears_an_earlier_run`.
- R3: `test_a_pipe_before_the_final_one_is_never_judged_by_its_last_stage`, and the flipped row in
  `test_a_row_is_told_only_when_each_of_its_commands_is`.
- R4: `test_a_word_shlex_cant_split_runs_as_handed` (bash, zsh).
- R5: `test_every_captured_run_leaves_one_stage_line` (bash, zsh),
  `test_no_stage_file_is_left_after_a_session` (no scratch), `test_a_staged_command_behaves_as_it_would`
  unchanged.
- R6: `test_a_run_with_no_stage_line_never_takes_the_next`, and the changed `later` case.
- R7: `test_a_hook_refused_call_leaves_its_reruns_line`.
- R8: `test_alias_or_set_v_keeps_a_capture_off`'s new held and kept lists.
- R9: `checks.md`, *The judge's docstrings say the new rules*.

## Rollback

`git revert` undoes it all. Nothing is written outside the repo but the per-run scratch files in
the git common dir, each removed by `command-run` on its way out and by `_claude()` when the
session ends; one a killed process left behind is an empty or one-line file of no effect, which
`rm "$(git rev-parse --git-common-dir)"/sdlc-factory-command-stages-*.txt.*` removes.
Records already written are never rewritten; after a revert they are judged by the old rules.
