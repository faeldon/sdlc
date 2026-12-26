VERDICT: PASS

## Notes

- **checks.md, "The judge's docstrings say the new rules":** I expect it to pass. The three old phrases are gone from `evidence.py`. I ran its grep chain as plain text, not through `accept`, and it exited 0. That is a read-only grep, not the check itself.
- **Gate:** `build/round-1.gate.md` records PASS for attempts 1 and 2 (`./check.sh --round --remote`). I did not rerun it.
- **Not run:** I ran no shell-level `command-run` call of my own. For R4 to R7, R4 (the unsplittable eval word) and R5 (one stage line per run) rest on the named tests alone. R6 (pairing by position), R7 (hook-refused call) and R8 (verbose) also have `test_evidence_record.py` tests.

## Evidence

I ran only the named tests the spec's requirements rest on. I did not run the whole suite or the gate.

- **R1 and R3 (judge):** `tests/test_evidence_record.py -k "later_untold or later_told or pipe_before_the_final or latest_run_wins or told_only_when"` gave 5 passed. They cover:
  - a later untold run being the one judged;
  - a later told green still clearing an earlier run (R2);
  - a pipe before the final one never being judged by its last stage;
  - the rewritten latest-run-wins assertions;
  - the flipped assertion in `test_a_row_is_told_only_when_each_of_its_commands_is`.
- **R4 to R8 (`command-run` capture and pairing):** `tests/test_machine.py -k "shlex_cant or every_captured_run or no_stage_file or hook_refused_call or no_stage_line or verbose or alias_or_set"` gave 10 passed. They cover:
  - a word shlex can't split running as handed;
  - one stage line per captured run;
  - no scratch file left after a session;
  - a hook-refused call leaving its rerun's line;
  - a run with no stage line never taking the next one;
  - the verbose lists for `set` and `shopt`.
- **Second pass:** a run of the same tests across both files gave 8 passed.
- **R9:** the grep chain from checks.md found none of the three old phrases and exited 0.
