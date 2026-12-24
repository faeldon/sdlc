# Build report: 552, round 1

The supervisor's prose is cut below both ceilings, with every listed guard, condition and command still in place. Everything is uncommitted and `HEAD` hasn't moved. For this reply I reran every cited command on its own and unpiped; the change itself is the same as in my first reply.

| | Before | After | Ceiling |
|---|---|---|---|
| `orienting.md` | 12,509 bytes | 2,521 | 6,000 |
| Build skill, eight files | 96,029 | 57,870 | 62,500 |
| Its `SKILL.md` alone | 50,976 | 31,387 | 31,500 (was 51,000) |

## Slices built

1. **Guard tests first.** The guard and command tests were written from the base text and passed on it before anything was cut.
2. **`orienting.md`** is now the goal, the reads, the update and what only the session knows. The factory README and `docs/FEATURES.md` describe it as it now stands.
3. **`SKILL.md`**: the overview and Steps 0, 1, 3 and 4 are cut in place. Step 2 (the WAIT) and the frontmatter are identical to the base.
4. **The seven side files** are cut in place, with none renamed or merged.
5. **The ceilings, `checks.md` and `plan.md`** are written, and the plan records the final sizes.

## Requirements, and how each was shown to fail

I made the breaks in a scratch copy, since removed, rather than with edits in the worktree. Each test failed on its assertion, then passed once the text was restored.

- **R1:** I put back the base `orienting.md`, and `test_the_supervisor_s_prose_stays_under_its_budgets` went red at 12,509 bytes.
- **R2:** I put back the base `seed.md`, and the same test went red at 62,972 bytes.
- **R3:** I put back the base `SKILL.md`, and `test_the_factory_build_and_land_skills_stay_under_their_budgets` went red at 50,976 bytes.
- **R4:** I removed "Never run a reask `start` didn't show.", and `test_the_build_skill_keeps_its_guards` went red, naming `rerun.md` and the words.
- **R5:** I changed the `snapshot` command, and `test_the_build_skill_runs_the_same_commands` went red.
- **R6:** I reworded the `patch-round.md` condition, and the guards test went red.
- **R7 to R11** are proved by the five sections of `checks.md`, all passing under `sdlc.py accept`. R7 also relies on the gate.

## Test runs

- **Full run:** I ran the whole suite once, before the last edit to the skill. 9,086 tests passed and one failed, `test_every_key_has_a_reader`. The build skill was the only place naming `commands.round_check`, and I had cut it.
- **Fix:** the `gate` step names that key again. I haven't rerun the full suite since.
- **Final tree:** 1,575 tests pass across the spec's listed test files and the affected ones, including the one that failed. Ruff and both plugin validations pass too.

There is no `notes.md`; nothing was left over.

## For the person

- PERSON: start a second session with `claude --plugin-dir` on this worktree and run `/sdlc-factory:build` on a small change up to its question, then answer `no`, the maintainer
- PERSON: after a context summary in that session, check that the shorter `orienting.md` is printed whole and the next update has the three parts of `/sdlc:status`'s layout, the maintainer

- DECISION: [default: spec] Compare the two diff-based checks with `"$SDLC_BASE"` instead of the `git diff --merge-base main` the spec's Verification names? Going ahead with `"$SDLC_BASE"` unless told otherwise.
  - OPTION: `"$SDLC_BASE"` — stays correct when a landing train stacks this change on another; `$` is off the read-only list, so `precheck` holds the checks and the landing runs them
  - OPTION: `git diff --merge-base main` — `precheck` can run that comparison unattended, though the other checks would need rewriting without `$` too; it can fail as stacked, because it takes in the change below
  - WHY: `docs/REFERENCE.md` says a check that compares with where the change began names `"$SDLC_BASE"`, and a false failure in a train costs more than a held check

## Evidence

```
$ uv run --group dev pytest -q tests/test_surface.py tests/test_skills.py tests/test_feature_map.py
$ uv run --group dev pytest -q tests/test_skills.py tests/test_supervisor.py tests/test_factory_docs.py tests/test_factory_seed.py tests/test_holding.py tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_prompts.py tests/test_surface.py tests/test_stage_lifecycle.py tests/test_feature_map.py tests/test_nothing_local.py
$ uv run --group dev python /tmp/breaks.py . /tmp/552-breaks/copy
$ uv run --quiet --script scripts/sdlc.py accept 552
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
$ claude plugin validate --strict .
$ claude plugin validate --strict plugins/factory
$ git grep -n "orienting.md" -- docs AGENTS.md README.md plugins/factory/README.md plugins/factory/hooks
$ ! git grep -n "one change or several" -- docs plugins/factory/README.md plugins/factory/prompts
```
