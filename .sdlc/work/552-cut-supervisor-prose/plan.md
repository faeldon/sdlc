---
id: 552
slug: cut-supervisor-prose
kind: plan
created: 2026-12-24
updated: 2026-12-24
---

# 552 — The supervisor's prose is cut to a goal and the facts the scripts print · plan

> Written by the factory's builder after reading the code; the reviewers check the build against it.

## Files to change

- `plugins/factory/prompts/orienting.md`: rewritten to the spec's four parts, at most 6,000 bytes
  (12,509 at the base). Built: 2,521.
- `plugins/factory/skills/build/SKILL.md`: the overview and Steps 0, 1, 3 and 4 cut in place. The
  frontmatter and Step 2 aren't touched. Built: 31,466 bytes, from 50,976; the eight files together
  58,167, from 96,029.
- `plugins/factory/skills/build/{answers,hold,park,patch-round,rerun,seed,words}.md`: cut in place.
- `tests/test_skills.py`: three new tests and one changed line, the `FACTORY_BUDGETS` one (31,500).
- `plugins/factory/README.md`, *The supervisor keeps you oriented*, and `docs/FEATURES.md`, the
  `orienting` entry: say what the file now holds.
- `.sdlc/work/552-cut-supervisor-prose/checks.md` (new): the five acceptance checks.

Reused: `_block_commands()` (`sdlc.bash_commands`), `_side_files()`, `BY_ID` and `FACTORY` in
`tests/test_skills.py`.

What the existing tests pin in the build skill, found by reading them, and so kept beside the spec's
tables: the raw text of the `[ui]` summary and `docs`'s "which joins on its own" line (they match
unjoined text), the `factory.*` keys, `behind`, `undo` and `held` in Step 1, a bullet for each step
`loop_state()` names, the `→ superseded by D<m>` line, `/sdlc-factory:land` named before
`/sdlc:ship`, `worktree_setup` only after the WAIT, and the phrases `tests/test_holding.py`,
`tests/test_factory_docs.py` and `tests/test_factory_seed.py` look for in the side files. The full run found one more: the skill is the only reader
`tests/test_surface.py` finds of `commands.round_check`, so the `gate` step names it.

## Work order

1. **The nets.** `test_the_build_skill_keeps_its_guards` (R4, R6) and
   `test_the_build_skill_runs_the_same_commands` (R5), written from the base's text and green on it
   before anything is cut. Then the budgets test and the lowered `SKILL.md` ceiling, red on it.
2. **`orienting.md`**, then the two docs that describe it.
3. **`SKILL.md`**, section by section, Step 2 left alone.
4. **The side files**, one at a time.
5. **The ceilings and `checks.md`.** `FACTORY_BUDGETS`'s build entry is set to the size reached,
   rounded up to 500, and the sizes go in the new test's docstring.

After each file: the spec's list of test files, by name.

## Tests

- R1, R2: `test_the_supervisor_s_prose_stays_under_its_budgets`.
- R3: `test_the_factory_build_and_land_skills_stay_under_their_budgets`, its ceiling lowered.
- R4, R6: `test_the_build_skill_keeps_its_guards`.
- R5: `test_the_build_skill_runs_the_same_commands`.
- R7: the gate, and the `checks.md` section *Tests only tightened*.
- R8: `checks.md`, *Orienting keeps its reads and its pointer*.
- R9: `checks.md`, *Orienting's weighing is gone*.
- R10: `checks.md`, *The docs say what orienting holds*.
- R11: `checks.md`, *Prose alone*.

*Tests only tightened* and *Prose alone* compare with `"$SDLC_BASE"`, not the `--merge-base main`
the spec's Verification names: the merge base takes in the change below once a train stacks this
one, so the check could fail as stacked. The cost is that `precheck` holds the checks for the landing
instead of running them, since `$` is off the read-only list.

## Rollback

`git revert <sha>` covers all of it: prose, one test file and two docs. Nothing is written outside
the repo. A session already running keeps the text it read until it reads the skill again.
