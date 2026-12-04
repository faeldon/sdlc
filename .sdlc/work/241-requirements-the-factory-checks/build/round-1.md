I built all 18 requirements of change 241, test first, and left everything uncommitted (`HEAD` is still `f9a93fd`). The full gate passes: 4219 tests passed, 29 skipped, ruff clean, plugin validation passed, and drift reports nothing.

**Slices built**
1. **Reading the person's answer (R8).** `MOVE_ANSWER_RE` and `move_answers(ledger, by="person")` in `factory.py`. It returns only blocking lines the person ticked with a `move R<n> to Verification` answer.
2. **`verdicts` (R9, R10, R16, R17).** `requirement_items()` reads `## Requirements`. `loop_state()` names a new `move` step after `decide` and before any upgrade, build, gate or review, with `moving: {decision, requirement}`. A move the spec doesn't hold, or holds twice, stops the run with way `rerun`. `early_stop()` ignores an `- UNTESTABLE:` line for a requirement the spec shows as moved. `move` is now in `STEPS`, `PAUSES` (in both files) and the README's states table.
3. **`factory.py move` (R11, R12).** `move_spec()` replaces the requirement in place with the fixed "Moved to Verification by D<k>" line and adds one line at the end of `## Verification`. It refuses, writing nothing, for an answer autopilot gave, a Tier 1 change, or a spec with no `## Verification`. A second run is refused because `verdicts` no longer names `move`.
4. **`decided` waits for the move (R13).** It is refused while `verdicts` names `move`.
5. **Autopilot (R15).** `autopilot_answer()` refuses a first option that is a move, and `build_step()` holds a `move` step. Both give the reason `AUTOPILOT_MOVES`.
6. **The build skill and README (R14, R18).** The build skill records a move answer and gets a `move` step and its `allowed-tools` rule. The README covers it in the stop-early bullet, a new round-1 bullet, the table row and *Decisions that are yours*.
7. **The writing rule (R1, R2, R6, R7).** Updated the spec-writer, both skills' draft checks, the `recheck` prompt ("all four"), core `/sdlc:spec`, the `templates/spec.md` note, and the builder's round-1 paragraph with its example.
8. **The guide slot (R3, R4, R5).** Added a *Checks only a person runs* block to `guide/process.md`, its prompt to `defaults/SDLC.md`, and this repo's answer to `.sdlc/SDLC.md`, then reran `sdlc.py record`.

I also added `move` to the factory map in `AGENTS.md`, beside `upgrade`, so the map stays true.

**Tests added** (all in `tests/test_factory_loop.py` unless named):
- `test_only_the_persons_answer_moves_a_requirement` (R8), eight cases.
- `test_a_decided_move_names_the_move_step` (R9).
- `test_a_move_the_spec_cannot_place_stops` (R10).
- `test_move_edits_the_spec_exactly` (R11), byte for byte, including a requirement that runs over two lines and a list-marked, bold one.
- `test_move_refuses_and_writes_nothing` (R12).
- `test_decided_waits_for_the_move` (R13).
- `test_an_untestable_line_for_a_moved_requirement_stops_nothing` (R16, R17).
- `test_autopilot_never_moves_a_requirement` in `tests/test_autopilot.py` (R15).
- `test_the_process_guide_has_a_slot_for_checks_only_a_person_runs` in `tests/test_defaults.py` (R3).
- `tests/prompts/spec-recheck.txt` now holds the four-item recheck text.
- `checks.md` has six acceptance checks, for R1, R2, R6, R7, R14 and R18; all exit 0.

**Changes to `plan.md`:** The spec put `moved_requirements()` in `factory.py`, but the module-boundary test refuses a function only `run_state.py` calls, so that logic now sits inside `early_stop()`. For the same reason `move_answers()` gained a `by` argument, and `cmd_move()` uses it to name an answer autopilot gave. `AGENTS.md` and the recheck prompt file are now in the file list. `notes.md`: nothing left in it.

- DECISION: [default] Where `move` writes its line, and how it treats bold, in two cases the spec's text doesn't settle. Going ahead with both unless told otherwise.
  - OPTION: as built — a second move's line goes right under the first, with no blank line between, so the moved lines read as one list; a bold `**R2.**` keeps its closing `**` with the number, so the bold stays closed.
  - OPTION: a blank line before every moved line, as the Design says literally — consecutive moves end up separated by blank lines.
  - WHY: the Design's "after a blank line" reads as separating the moved lines from the Verification text above, not from each other.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_factory_loop.py -k "move or moved"   (before the code)
15 failed, 1 passed, 92 deselected in 2.14s
exit: 1

$ uv run --group dev pytest -q tests/test_autopilot.py -k "never_moves or never_upgrades"   (before the code)
FAILED tests/test_autopilot.py::test_autopilot_never_moves_a_requirement - AttributeError: ... no attribute 'AUTOPILOT_MOVES'
1 failed, 1 passed, 78 deselected in 1.42s
exit: 1

$ uv run --group dev pytest -q tests/test_defaults.py -k person_runs   (before the guide block)
FAILED tests/test_defaults.py::test_the_process_guide_has_a_slot_for_checks_only_a_person_runs
1 failed, 128 deselected in 0.08s
exit: 1

$ uv run --group dev pytest -q tests/test_factory_loop.py -k "move or moved or untestable"
18 passed, 90 deselected in 5.87s
exit: 0

$ uv run --group dev pytest -q tests/test_prompts.py
73 passed in 12.06s
exit: 0

$ uv run --quiet --script scripts/sdlc.py record
  wrote  .sdlc/setup.json  (plugin 1.12.0, 3 doc(s))
exit: 0

$ uv run --group dev pytest -q tests/test_defaults.py
129 passed in 0.45s
exit: 0

$ uv run --quiet --script scripts/sdlc.py drift   (summarised with python3 -c)
{'base': 'manifest', 'version': {'manifest': '1.12.0', 'plugin': '1.12.0'}, 'breaking': [], 'refresh': [], 'report': []}
[('process', []), ('review', []), ('product', [])]
exit: 0

$ python3 - (runs each `sh` block of checks.md)
0 R1: the spec-writer keeps checks only a person runs out of its requirements
0 R2: the draft check has a fourth item, and the recheck says all four
0 R6: core /sdlc:spec and the spec template say the same
0 R7: the builder asks, in its first round, to move an untestable requirement
0 R14: the build skill records a move answer and runs the move step
0 R18: the factory README describes the round-1 decision and the move step
exit: 0

$ uv run --group dev pytest -q -n 4 tests/test_feature_map.py tests/test_skills.py tests/test_factory_docs.py tests/test_surface.py tests/test_factory_park.py tests/test_modules.py
638 passed in 17.90s
exit: 0

$ set -o pipefail; uv run --group dev pytest -q tests/test_factory_loop.py tests/test_autopilot.py tests/test_defaults.py -k "move or moved or untestable or person_runs or prompt_sits or this_repos_answers" 2>&1 | tail -1
28 passed, 289 deselected in 23.10s
exit: 0

$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 241
All checks passed!
350 files already formatted
4219 passed, 29 skipped in 341.19s (0:05:41)
✔ Validation passed
exit: 0

$ git log --oneline -1
f9a93fd Close 239-subprocess-gates-skip-memory
exit: 0
