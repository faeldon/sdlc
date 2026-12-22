VERDICT: PASS

Every requirement, R1 to R15, has a test or check that would fail without the change. I found no test that can't fail, and the gate is green.

## Notes

- NIT: tests/test_surface.py:481: R13 says the skill is classed `outside`, but this only checks that a class is one of the three, so `inside` or `supervised` would pass; assert `SKILL_RUNS["sdlc-factory:instruct"] == "outside"` {tests S low}
- NIT: tests/test_skills.py:3178: R10's `instruct --…` pattern searches the raw text, so an inline form wrapped between `instruct` and its flag in a skill's prose would slip through; search the text with its whitespace collapsed {tests S low}

**Well covered**
- R2, R5 and R7 compare exact lists (tools, questions, command forms), so both an extra entry and a missing one fail.
- R6 has a prose test on Step 3, plus a behaviour test that empty files set no field and cause no refusal, for both `instruct` and `instruct --set`. The builder reports that the behaviour test was green when written, because the script already behaved that way, and that it went red when `--set` was made to take an empty name.
- R12's two board tests assert both the new heading and the `aria-label`.
- R15: the diff only appends to `tests/test_supervisor.py` and doesn't touch `tests/test_status.py`.

**`checks.md`, *The docs name the skill and the panel* (R14)**
I didn't run it. From reading it, I expect it to pass on this tree and to fail without the change: the `/sdlc-factory:instruct` greps and the `AGENTS.md` list pattern need the new text. It only reads files, and it joins lines first, so a rewrap won't break it. The `### How to check` heading it cuts from is in `orienting.md`.

**The run**
- **Gate:** `build/round-1.gate.md` records `./check.sh --round` (Scope: round) with `Verdict: PASS`, `Exit: 0` and `Tree: unchanged`. The last 80 lines it keeps show only plugin validation, so I have no test count from it.
- **Mine:** `uv run --group dev pytest -q -n 1 tests/test_skills.py -k instruct` gave `26 passed`.
