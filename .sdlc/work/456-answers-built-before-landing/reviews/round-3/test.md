VERDICT: PASS

Round 3 added R27 (autopilot holds a change with an `unbuilt` signal) and R28 (a `BUILT` line after the raise in its own round counts as built). Both came from the person's answers D8 and D9. Each has a test that can fail, and each test passes.

- **R27:** `tests/test_autopilot.py::test_autopilot_holds_a_change_with_an_unbuilt_signal` checks three things:
  - the held reason word for word;
  - that the held change's number is left out of `train --begin`;
  - that the other change in the batch lands.
- **R28:** `tests/test_factory_decisions.py::test_a_built_line_after_the_raise_in_its_own_round_counts` is built on its own fixture. The builder reports it failed before the fix. It covers these shapes:
  - a `BUILT` line after the raise counts;
  - one before the raise doesn't count;
  - one inside a fence doesn't count;
  - a report with no raising line doesn't count;
  - a line raised by another role doesn't count.
- **Core's copy:** `tests/test_modules.py::test_core_reads_unbuilt_answers_as_the_factory_does` also runs the R28 fixture, with and without the records ledger.
- **Settled points:** the missing `test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself` now exists, as round 2 asked. I didn't raise those points again.
- **Gate:** `build/round-3.gate.md` reads `GATE: PASS`. Attempt 1 ran `./check.sh --round` with `Scope: round`, exit 0, in 469.1 seconds. The builder's report quotes a full check of 7019 tests passing with 85 skipped.

## Notes
- NIT: .sdlc/work/456-answers-built-before-landing/checks.md:26: the R20 check greps for names and doesn't run the `--fix` refusal the spec asked for. Run it once the read-only list allows it, or say in the section why it greps {tests S low}
- NIT: .sdlc/work/456-answers-built-before-landing/checks.md:42: the multi-word `grep -q` phrases in `SKILL.md`, the README and REFERENCE.md break on a rewrap. Grep a short token instead {tests S low}
- **Checks in `checks.md`** (read, not run). Each section passes without the change only if the tree has none of the change's text, so each can fail:
  - `## The board shows the row`: I expect it to pass. It greps the short tokens `c.unbuilt_row` and `unbuilt_hover` in `board.html`.
  - `## The builder is told to write BUILT for every answer`: I expect it to pass. It uses `grep -qF` on fixed phrases, which a rewrap could break.
  - `## The landing's fix path is gone`: I expect it to pass. It checks that `land-fix.md` is gone and counts the old names, expecting 0.
  - `## AGENTS.md names the patch round`: I expect it to pass.
  - `## The skills and docs name the patch round`: I expect it to pass. Its multi-word phrases are fragile, which is the second nit above.
- **Run:** with `SDLC_CPUS=2` I ran the four tests named above: `tests/test_factory_decisions.py::test_a_built_line_after_the_raise_in_its_own_round_counts`, `tests/test_modules.py::test_core_reads_unbuilt_answers_as_the_factory_does`, `tests/test_autopilot.py::test_autopilot_holds_a_change_with_an_unbuilt_signal` and `tests/test_autopilot.py::test_a_retired_risk_weight_is_a_warning`. All 4 passed.
