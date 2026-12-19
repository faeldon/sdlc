VERDICT: PASS

The change kept last round is done. `tests/test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself` now exists. It covers both bullets that were missing:
- **First bullet:** an undecided build answer `D1` gives the `unbuilt` signal naming the id and the patch round. A later round's `- BUILT: D1` line clears it.
- **Fourth bullet:** a vouched stopped patch round gives `patch round 1 stopped: red: …`.

The other two bullets are covered as well. The kept landing lines are in `test_land_check_signals_or_excludes_a_kept_change`, and the carried fix is in `tests/test_patch_round.py:516`, where the "carried" signal is asserted.

The gate's record, `build/round-2.gate.md`, shows `GATE: PASS` on attempt 1 (`./check.sh --round`, exit 0). I ran `tests/test_land.py -k "unbuilt_answer_is_a_signal or kept_change or carried_fix"` with `SDLC_CPUS=2`, and all 5 tests passed.

## Notes
- NIT: .sdlc/work/456-answers-built-before-landing/checks.md:26: the R20 check greps for names and doesn't run the `--fix` refusal the spec asked for. Run it once the read-only list allows it, or say in the section why it greps {tests S low}
- NIT: .sdlc/work/456-answers-built-before-landing/checks.md:42: the multi-word `grep -q` phrases in `SKILL.md`, the README and REFERENCE.md break on a rewrap. Grep a short token instead {tests S low}
- **Checks in `checks.md`** (read, not run):
  - `## The board shows the row`: I expect it to pass. It greps short tokens in `board.html`.
  - `## The builder is told to write BUILT for every answer`: I expect it to pass. It uses `grep -qF` on fixed phrases, which a rewrap could break.
  - `## The landing's fix path is gone`: I expect it to pass. It leaves the tree unchanged.
  - `## AGENTS.md names the patch round`: I expect it to pass.
  - `## The skills and docs name the patch round`: I expect it to pass, though the multi-word phrases are fragile (the second nit).
