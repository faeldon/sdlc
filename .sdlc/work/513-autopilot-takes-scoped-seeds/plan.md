---
id: 513
slug: autopilot-takes-scoped-seeds
kind: plan
created: 2026-12-21
updated: 2026-12-21
---

# 513 — Autopilot takes unranked seeds the person scoped in, under a ranking they approve · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/autopilot.py`: `candidates()` gains `ranking`, lets a named `decide`
  seed in (inside a run only when `state["ranking"]` names it) and sorts by the ranking;
  `goal_scope()` lists a theme's seeds of either group; new `RANKING_FILE`, `RANK_NUMBER_RE`,
  `RANK_BULLET_RE`, `read_ranking()`, `unranked()`, `preview_ranking()`, `ranking_warnings()`,
  `ranking_lines()` (the shown wording, shared by the preview and the summary); `preview()`
  builds `ranking`, its `shown` block and the null question; `preview_question()` gains
  `ranked`; a new `begin_ranking()`, beside `begin_goal()` rather than inside `begin_refusals()`,
  since it needs the goal `begin_goal()` resolves, holds the ranking refusals (R10's four, plus
  a `--ranking` that isn't a sha256 and a file holding a ranking passed no `--ranking`, which
  would drop an order the yes approved); `cmd_autopilot()` gains `ranking=` (last keyword), fixes
  the lines into the state and unlinks the file; `plan_wave()` and `read_plan()` gain the order
  check (`ordered`, through a new `out_of_order()`); `wave_brief()` the approved-order heading;
  `summary()` and `write_summary()` the ranking.
- `plugins/factory/prompts/autopilot.md`: the `wave` part says the approved order binds the WAVE
  lines; `tests/prompts/autopilot-wave.txt` re-recorded to match. Reuses `PLAN_SEP_RE`, `SEED_ID_RE`,
  `factory.FENCE_RE`, `factory._sha`'s hashing (`hashlib.sha256` of the bytes), `status_read()`,
  `_placeholders()` through `write_summary()`.
- `plugins/factory/scripts/factory.py`: `cli_autopilot` gains `arg("--ranking", metavar="SHA")`,
  passed as `ranking=`.
- `plugins/factory/skills/autopilot/SKILL.md`: Step 1 drafts and writes the ranking, Step 2's
  third answer, Step 3's `--ranking <ranking.hash>` and `ranking` in the JSON it reports.
- `plugins/factory/agents/autopilot-planner.md`: the approved order and the WAITS/LEAVE rule.
- `plugins/factory/README.md`: *Autopilot*'s *What it takes* and *How it plans*.
- `AGENTS.md`: *Writes before a WAIT* says Nine and names the ranking file; the *Updates*
  paragraph's "outside the eight above" becomes nine.
- `tests/test_autopilot.py`: the new tests of R1–R16; `test_candidates_are_the_ready_group_within_bounds`
  changes on purpose (R1), and so do the expectations a theme's wider scope moves (R4):
  `test_a_goal_only_narrows_the_candidates`' `theme:tabs` scope and
  `test_autopilot_begin_writes_the_state_once`'s `theme:drafts` scope.
- `.sdlc/work/513-autopilot-takes-scoped-seeds/checks.md` (new): R17's three checks.

## Work order

1. **The pool** (R1, R2, R4): `candidates()`'s `decide` rule and `goal_scope()`'s theme. Tests
   first, then the code; the two changed expectations of R4.
2. **The order** (R3): `candidates()`'s `ranking` sort, and every caller passing it
   (`plan_wave()` `state.get("ranking")`; the preview passes a valid file's lines).
3. **The file** (R5, R6): `RANKING_FILE`, `read_ranking(main, found)` → `(lines, problems, hash)`.
4. **The preview and question** (R7, R8, R9): `ranking` in the output, the `shown` block, the
   null question, the question's clause and third answer.
5. **Begin** (R10, R11): the CLI flag, the refusals, the state's `ranking`, the unlink.
6. **The planner** (R12, R13): `wave_brief()`'s heading and lines, `read_plan(ordered=)`.
7. **The run and summary** (R14, R15): a ranked run in process leaving `inbox.md` as it was; the
   summary's `ranking` and `## Ranking`.
8. **The skill and docs** (R16, R17): SKILL.md, the planner doc, the README, AGENTS.md, and
   `checks.md`.

## Tests

- R1: `test_candidates_are_the_ready_group_within_bounds` (changed), `test_an_unnamed_unranked_seed_stays_out`.
- R2: `test_a_run_takes_an_unranked_seed_only_from_its_ranking`.
- R3: `test_a_ranking_orders_the_candidates`.
- R4: `test_a_theme_goal_keeps_a_named_unranked_seed`.
- R5: `test_the_ranking_reads_in_several_shapes`.
- R6: `test_each_ranking_problem_says_how_to_fix_it` (parametrized over the eight problems).
- R7: `test_the_preview_shows_the_ranking`; `test_autopilot_preview_writes_nothing` gains a
  ranking-file case.
- R8: `test_the_preview_asks_nothing_without_a_needed_ranking`.
- R9: `test_the_question_offers_a_change_of_ranking`; `test_the_skill_quotes_the_preview_question`
  unchanged.
- R10: four new rows in `test_autopilot_begin_refusals`.
- R11: `test_begin_fixes_the_ranking_and_removes_its_file`.
- R12: `test_the_wave_brief_gives_the_approved_order`.
- R13: `test_the_planner_keeps_the_approved_order`.
- R14: `test_a_ranked_run_leaves_the_register_as_it_was`.
- R15: `test_the_summary_lists_the_ranking`.
- R16: `test_the_skill_drafts_the_ranking_the_script_reads`; `test_autopilot_grants_no_other_skills_writes`
  unchanged.
- R17: `checks.md`'s `planner-reads-the-ranking`, `readme-autopilot-takes-named-seeds`,
  `agents-md-ninth-write`.

## Rollback

`git revert` undoes it all. Outside the repo: a run begun under this change has `ranking` in its
state in the git common dir, which the older code ignores (it reads only the keys it knows), and a
ranking file left in a main checkout's `.sdlc/reports/` is ignored and harmless; `rm
.sdlc/reports/autopilot-ranking.md` removes it.
