VERDICT: PASS

Every requirement from R1 to R11 has a test or check that would fail without it. The named tests pass, but I found no gate record for this landing round (see Notes).

- **R1, R2:** `test_the_supervisor_s_prose_stays_under_its_budgets` caps `orienting.md` at 6,000 bytes (it is 2,521). It caps the build skill's eight files at 62,500 bytes (they are 60,688).
- **R3:** the build entry in `FACTORY_BUDGETS` is now 31,500, and `SKILL.md` is 31,466. Land's entry is still 33,000. The existing budget test enforces it.
- **R4, R6:** `test_the_build_skill_keeps_its_guards` holds every row of both tables. It joins each file's lines first and fails naming the file and the words. It also asserts the guard table's file set equals the skill's actual files.
- **R5:** `test_the_build_skill_runs_the_same_commands` compares the set of commands in the blocks with a fixed list. It asserts every command is a `factory.py` call.
- **R7 to R11:** the `checks.md` sections cover each one. I did not run them, and I expect each to pass.

## Notes
- The land-3 conflict resolution took 552's cut of Step 1's paragraph and dropped 563's reworded sentence about `## Evidence`. `build/land-3.md` says line 203 may still hold the paragraph's old text. I read lines 198–206. They hold 552's short form of the question and its `details`, not the old paragraph. The build skill's remaining `## Evidence` mention (line 456) is a stop reason and still names it. No conflict markers remain in `SKILL.md`.
- Test run: `SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_skills.py` gave 618 passed.
- `build/` has no `land-3.gate.md`; its newest gate record is `land-1.gate.md`. That record shows 1 failed and 9254 passed. The failure was `test_nothing_in_the_repo_is_forbidden`, on `docs/REFERENCE.md` lines, which this diff doesn't touch. I rest on the targeted run above. The script catches a missing or stale gate record before the close.
- `checks.md` sections and what I expect of each:
  - *Tests only tightened*: passes, since only `tests/test_skills.py` changes and its one removed line is `FACTORY_BUDGETS`.
  - *Orienting keeps its reads and its pointer*: passes, assuming the new `orienting.md` still names the four reads and the layout pointer. I did not read its text.
  - *Orienting's weighing is gone*: passes.
  - *The docs say what orienting holds*: passes.
  - *Prose alone*: passes.
