VERDICT: PASS

## Notes
The gate record is green: `GATE: PASS`, exit 0. The new tests for R8–R16 and the `tests/test_defaults.py` tests pass when run by name. Part of the diff I read directly. The spec-writer, build and spec skills, builder, README, core spec skill and template text all contain the wording the checks look for.

Checks in `checks.md`, read and not run:
- **R1**: expected to pass. `spec-writer.md` contains "names a check", "with no person present", "it goes in **Verification**, as the person's", "Checks only a person runs" and `docs.process`.
- **R2**: expected to pass. Both skills contain "If one of those four is missing, send it back once" and "belongs in **Verification**". `prompts/spec.md` contains "Draft it again with all four."
- **R6**: expected to pass. The core skill and the template note carry the line.
- **R7**: expected to pass. `builder.md` has the paragraph, both example options and "write no" at the end of a line.
- **R14**: expected to pass. The build skill has the move-answer paragraph, the `move` step, the `move <NNN> && … agent` command line and "edited by `move` on your answer".
- **R18**: expected to pass. The README has `move R<n> to Verification`, the `| \`move\` | \`build\` |` row and the round-1 bullet.

There is no end-to-end command beyond the tests. The new `move` step is exercised only by `test_move_edits_the_spec_exactly` and the other new tests, which I ran by name.

## Evidence
$ head -8 .sdlc/work/241-requirements-the-factory-checks/build/round-1.gate.md
GATE: PASS

## Attempt 1

Verdict: PASS
Command: ./check.sh
Build: 15f6590bfeaec382
Exit: 0
exit: 0

$ cat .sdlc/work/241-requirements-the-factory-checks/checks.md
(the six `## ` sections R1, R2, R6, R7, R14 and R18, read and not run)
exit: 0

$ uv run --group dev pytest -q tests/test_factory_loop.py -k "move or untestable or decided_waits" tests/test_autopilot.py::test_autopilot_never_moves_a_requirement tests/test_defaults.py -q 2>&1 | tail -8
...................                                                      [100%]
exit: 0

$ git diff 1cec140b03876c13726154474682cebbb132e483...HEAD -- plugins/factory/agents plugins/factory/prompts plugins/factory/skills plugins/factory/README.md skills templates | grep '^+'
(the added lines in the factory agents, prompt, skills and README, and in the core spec skill and template)
exit: 0
