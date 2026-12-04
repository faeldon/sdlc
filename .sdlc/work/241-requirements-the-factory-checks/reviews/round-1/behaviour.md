VERDICT: PASS

## Notes
The spec names no command a person would run for the end to end path. The closest path is `factory.py move` and its `verdicts` step. The change's own tests exercise it, and I ran them: `move`, `untestable` and the defaults answer tests, 30 passed. The gate record shows `GATE: PASS` for round 1 (`Exit: 0`).

I read each check in `checks.md` and did not run it. I compared its patterns with the files by grep, which is a read. I expect every check to pass:
- **R1:** `spec-writer.md` lines 43–47 hold "names a check", "the factory runs with no person present", the "goes in **Verification**, as the person's" wording, *Checks only a person runs*, and `docs.process`. I expect a pass.
- **R2:** Both skills hold "If one of those four is missing, send it back once" and "belongs in **Verification**". `prompts/spec.md` holds "Draft it again with all four." I expect a pass.
- **R6:** `skills/spec/SKILL.md` lines 98–100 and `templates/spec.md` line 13 carry the wording. The template line starts `> A requirement names a check that runs with no person present`. I expect a pass.
- **R7:** `builder.md` lines 195–207 hold the paragraph "In the round you were started for, a Tier 2 requirement asks first", the first-option wording, both OPTION examples, and a line ending "write no". I expect a pass.
- **R14:** The build `SKILL.md` has "An answer that moves a requirement", the `move` step bullet, the `move <NNN> && uv run` command, and "edited by `move` on your answer". I expect a pass.
- **R18:** `README.md` has `move R<n> to Verification`, the `| \`move\` | \`build\` |` row, and "A requirement no run can prove is asked, in round 1". I expect a pass.

D1 in `decisions.md` is an open default from the builder: it places a second moved line right under the first. It does not block this review.

## Evidence
$ cat .sdlc/work/241-requirements-the-factory-checks/build/round-1.gate.md | head -8
GATE: PASS

## Attempt 1

Verdict: PASS
Command: ./check.sh
Build: 15f6590bfeaec382
Exit: 0
exit: 0

$ uv run --group dev pytest -q tests/test_factory_loop.py -k "move or untestable" tests/test_defaults.py -k "checks_only or move or untestable or answers" | tail -8
30 passed, 207 deselected in 82.53s (0:01:22)
exit: 0

$ grep -n (the patterns from each checks.md section, run over the same files; reads only)
spec-writer.md:43-47, build/SKILL.md:187, spec/SKILL.md:77, prompts/spec.md:22, skills/spec/SKILL.md:98-100, templates/spec.md:13, builder.md:195-207, build/SKILL.md:414-428, README.md:262-264,328,355 all matched
exit: 0
