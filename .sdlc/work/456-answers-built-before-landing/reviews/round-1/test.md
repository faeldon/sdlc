VERDICT: CHANGES

- CHANGE: tests/test_land.py: R7 names `test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself`, and it doesn't exist. No test in `test_land.py` or `test_patch_round.py` reaches the first and fourth bullets of `unbuilt_signals()` in `landing.py`.
  - Nothing asserts that an answer from `unbuilt_answers()` gives the signal `answers the build doesn't follow: D<n>: …`.
  - Nothing asserts that a `stopped` newest patch round gives `patch round <k> stopped: <why>: … again`.
  - Nothing asserts `clear` is false through `land-check` for either, or that a `done` patch round that built the answer clears it.
  - Add the named test. It should write an unbuilt answer and call `cmd_land_check` for `clear is False`, `signal_kinds == ["unbuilt"]` and the signal's text. Then it should add a vouched `patch-<k>.done.md` whose report says `- BUILT: D<n>` and assert the signal is gone. It should also cover a stopped patch round.
  - The autopilot every-kind test reaches the `unbuilt` kind only through the kept-landing-lines path, so deleting the answers and stopped-round halves leaves it green.

## Notes
- Gate: `build/round-1.gate.md` is `GATE: PASS`, attempt 1, `Scope: round`, exit 0, 496.2 s. I ran no suite. I only checked by grep that each test the spec names exists.
- Every other named test exists: R1–R6, R9–R16, R17–R19, R21, R22, R23, R25 and R26 (`test_fable_records_the_round_start_reads`).
- `checks.md` has five sections. I read them and did not run them.
  - `## The board shows the row` greps `board.html` for `c.unbuilt_row` and `unbuilt_hover`. It should pass, and it fails if those draw lines are reverted.
  - `## The builder is told to write BUILT for every answer` greps `-F` for the exact BUILT lines in `builder.md`, `decided.md` and `patch.md`. It is sound. The fixed strings are phrases of several words, but they sit on one line of a template, not in rewrapped prose.
  - `## The landing's fix path is gone` counts name matches across the scripts and skills and expects 0. It can fail, and it leaves the tree unchanged. The spec asked it to run `train --begin --fix 1=R1` and expect argparse's refusal. The builder swapped that for a grep on `"--fix"` so `precheck` could run it. That is acceptable, but it proves the string is gone, not that the refusal happens.
  - `## AGENTS.md names the patch round` and `## The skills and docs name the patch round` are short-token greps that should pass. The skills one uses plain `grep -q` phrases of two to four words, such as `it never asks for`, on one line of prose. A rewrap could break them while the text is still there. That is a minor robustness risk, not a finding.
- The builder's report says R23's autopilot test, R17's unreviewed-patch test and the R4–R6 tests were written after their code and never seen red. I did not check that they can fail.
- NIT: .sdlc/work/456-answers-built-before-landing/checks.md:26: the R20 check greps for names and doesn't run the `--fix` refusal the spec asked for. Run it once the read-only list allows it, or say in the section why it greps {tests S low}
- NIT: .sdlc/work/456-answers-built-before-landing/checks.md:42: the multi-word `grep -q` phrases in `SKILL.md`, the README and REFERENCE.md break on a rewrap. Grep a short token instead {tests S low}
