VERDICT: PASS

Every requirement R1–R18 has a test or an acceptance check that fails without it. I found no test that can't fail.

## Notes

**Gate.** `build/round-1.gate.md` reads `GATE: PASS`, with `./check.sh` exiting 0 and the tree unchanged. I did not run the suite or any check myself. The record has no pytest pass line to quote, only the plugin validation's `✔ Validation passed`.

**Coverage by requirement:**
- **R3:** `test_the_process_guide_has_a_slot_for_checks_only_a_person_runs` checks the key in both `guide/process.md` and `defaults/SDLC.md`. It also asserts the default holds a prompt.
- **R4, R5:** `test_this_repos_answers_are_guide_keys`, `test_this_repos_answers_restate_no_guide_block`, and the drift check inside the gate.
- **R8:** `test_only_the_persons_answer_moves_a_requirement`, parametrized over person, any-case, open, default, autopilot, superseded, keep and other. Each negative case would fail if it were returned.
- **R9:** `test_a_decided_move_names_the_move_step` checks the `moving` field, that `move` is in `STEPS` and `PAUSES`, the moved spec, and Tier 1.
- **R10:** `test_a_move_the_spec_cannot_place_stops` covers the missing and twice-held cases.
- **R11:** `test_move_edits_the_spec_exactly` compares bytes, covers a continuation-line item and a list-marked, bolded item, and checks a second run is refused and writes nothing.
- **R12:** `test_move_refuses_and_writes_nothing` covers autopilot, no `## Verification`, and Tier 1, each with spec bytes unchanged.
- **R13:** `test_decided_waits_for_the_move` asserts no `claude` call before the move and one after.
- **R15:** `test_autopilot_never_moves_a_requirement` covers both the `autopilot_answer()` refusal and the `build_step()` hold.
- **R16, R17:** `test_an_untestable_line_for_a_moved_requirement_stops_nothing` also covers the standing-requirement case. The two existing R17 tests are untouched.
- **R2:** the prompt rendering fixture `tests/prompts/spec-recheck.txt` is updated.
- **R9 copy pin, R14:** `tests/test_modules.py` and `tests/test_skills.py` are existing and unchanged. The gate covers them, and `allowed-tools` gained the `move *` rule.

**Checks in `checks.md`.** I read each one and compared its greps with the diff.
- **R1, R2, R6, R7, R14, R18:** each looks for text that appears in the diff, and none changes the tree. Each should exit 0 as written.
- **R7's `grep -q 'write no$'`:** it depends on a line break falling after "write no". It matches the builder.md text now, but a reflow would break it.

- NIT: .sdlc/work/241-requirements-the-factory-checks/checks.md: R7's `write no$` pins a line wrap, so any reflow of the paragraph fails the check; match `no \`- UNTESTABLE:\`` across lines or drop that grep {tests S low}

**Commands run:** none. I read the gate record and the diff only.
