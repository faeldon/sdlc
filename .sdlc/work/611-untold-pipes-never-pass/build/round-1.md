I built all nine requirements of the Tier 2 spec, test first, and left them uncommitted. Each new test went red on today's code for the reason the spec gives. The full `check` passed after the last edit. I then reran two citations on their own, without editing anything: the R5 test (2 passed) and `ruff check .` (clean).

## Slices built

1. **The latest call judges (R1, R2).** `_expected_run()` now stops at the latest call that ran the citation, even when that call doesn't tell its exit. An earlier green `pytest -q` no longer passes a later `pytest -q 2>&1 | tail -5`. That pipe is refused with the existing "run it unpiped" words, and a later `X || true` with the existing part-run words. Both give the `part-run` mend cause. Within one call, a place whose exit is told still wins.
2. **A pipe before the final one (R3).** In `_run_in()`, a cited row that spans a `|` before `_final_start()`, with no pipefail on for that pipe, is untold and refused with the pipe's words. That holds whether or not the call recorded stage exits.
3. **Pairing by position (R6, R7).** `staged_calls()` gives the k-th run of a command the k-th stage line of its key, only when that line reads and agrees with the run's exit. Calls that the harness or a hook refused aren't counted as runs. The unused `Counter` import is gone.
4. **Verbose (R8).** `READING_RE` now reads every option word of `set` up to the end of its command, and `shopt … verbose`.
5. **command-run's capture (R4, R5).**
   - `_capture_for()` reads `tool_command()` only once a capture was added, so a word `shlex` can't split runs as handed.
   - The capture writes to a scratch file belonging to that run, beside the stage file.
   - A `finally` in `cmd_command_run()` calls `_note_staged()` on every way out. It appends the run's line, or the key alone, through `_note_unstaged()` (which now takes an optional line).
   - `_claude()` removes any scratch file left behind when it removes the stage file.
6. **Docstrings and `checks.md` (R9).** I updated the module docstring (reading 1 and *A pipe's stage exits*), `_expected_run()`, `_run_in()`, `staged_calls()`, `cmd_command_run()`, `_claude()` and the `STAGE_LINE_RE` and `COMMAND_STAGES` comments.

## Tests, and each requirement's broken run

- **R1:** I made `_expected_run()` walk past an untold latest call. `test_a_later_untold_run_is_the_one_judged` went red on its assertion (`[] == [...run it unpiped]`).
- **R2:** I made the walk start from the earliest call. `test_a_later_told_green_still_clears_an_earlier_run` went red ("its last run exited 1").
- **R3:** I added `and False` to the new pre-final-pipe check. `test_a_pipe_before_the_final_one_is_never_judged_by_its_last_stage` went red (`[] == [...]`).
- **R4:** I called `tool_command()` before the capture check. `test_a_word_shlex_cant_split_runs_as_handed` (bash and zsh) went red with the `ValueError: No closing quotation` that R4 forbids.
- **R5:**
  - I made `_note_staged()` skip the key-alone line. `test_every_captured_run_leaves_one_stage_line` (bash and zsh) went red on its line assertions. I re-proved this after rewording the test.
  - I pointed the `_claude()` sweep at the wrong glob. `test_no_stage_file_is_left_after_a_session` went red, finding the scratch file.
- **R6:** I skipped key-alone lines and padded the list, which is the old bug. `test_a_run_with_no_stage_line_never_takes_the_next` went red (`[[1, 0], None] == [None, [1, 0]]`).
- **R7:** I dropped `_hook_refused` from the run count. `test_a_hook_refused_call_leaves_its_reruns_line` went red (`[None, None] == [None, [1, 0]]`).
- **R8:** I restored the old regex. `test_alias_or_set_v_keeps_a_capture_off` went red on `set -e -v; a | b`.
- **R9:** The `checks.md` check *The judge's docstrings say the new rules* covers it, so it needed no broken run. It exits 0.

Every break was put back with Edit and its test rerun green.

Two tests went red on an unpack (`[found] = …`) rather than an assertion. I rewrote them as explicit assertions and re-proved both.

I also changed four existing tests:
- The three old-rule assertions the spec named in `test_the_latest_run_wins_whole_or_part`.
- The `told` row in `test_a_row_is_told_only_when_each_of_its_commands_is`.
- The `later` case in `test_stage_lines_go_to_the_calls_they_belong_to`.
- An assertion the spec didn't list, in `test_a_cited_part_has_no_better_exit_than_the_call_s`: a green `./check.sh` followed by `./check.sh | tail` passing. That is R1's own case, so it now expects the refusal, and the reverse order still passes.

Named runs:
- Both touched files, `tests/test_evidence_record.py` and `tests/test_machine.py`: 742 passed, 1 failed. The failure was that fourth old-rule assertion, since fixed.
- `tests/test_factory_agent.py`, `tests/test_factory_decisions.py`, `tests/test_modules.py`, `tests/test_unrun.py` and `tests/test_patch_round.py`: 665 passed, 1 failed. The failure was the `SHARED_CHILDREN` invariant, fixed by keeping the run inline.
- The R5 test, rerun on the restored code: 2 passed.

## What changed in `plan.md`

There are three departures, plus a README edit:
- **Run kept inline.** `cmd_command_run()` keeps its run inline under the `try`/`finally`, because `tests/test_modules.py`'s `SHARED_CHILDREN` expects the agent's child process in that function.
- **The fourth old-rule assertion** above.
- **R5's `exit` example.** The spec's `echo a | cat; exit 3` ends in a one-stage pipeline, so it never gets a capture and writes no line. The test asserts that, and uses `exit 3; echo a | cat` for an `exit` that stops a run before its capture.
- **`plugins/factory/README.md`.** Its *Per-command slots* sentence on the stage file now says one line per captured run, and that scratch files are removed with it.

My first full `check` went red on the remote gate (Linux bash): the R5 test expected the key alone for `set -e; echo a | false`. The Bash tool runs `eval … && pwd -P`, and inside an `&&` list zsh and bash 4+ ignore errexit. So the capture runs there and records the real `0 1`; only macOS's bash 3.2 stops before it. For that one call the test now accepts either line, since both are exactly one line, and the second `check` was green.

Nothing is left in `notes.md`.

- FINDING: Nit 2026-12-26-39's "a run that errexit stopped before its capture" happens only under bash 3.2 (macOS's `/bin/bash`). The Bash tool's `eval … && pwd -P` is an `&&` list, where zsh and bash 4+ ignore errexit, so the capture runs and records the true exits. An `exit` before the final pipeline, or a busy refusal, still leaves the key alone everywhere, and R5 covers those.

## Evidence

```
$ uv run --group dev pytest -q tests/test_machine.py -k test_every_captured_run_leaves_one_stage_line
$ uv run --group dev pytest -q tests/test_evidence_record.py::test_a_cited_part_has_no_better_exit_than_the_call_s
$ uv run --group dev ruff check .
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 611
```
