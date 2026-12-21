## Build report: 513 autopilot-takes-scoped-seeds, round 1

The change is built. All of R1–R17 are in, and the full gate passed on its second run: 7627 passed, 69 skipped, and both plugins validate. The first full run had two reds, both caused by this change, and both are fixed (see Tests). Everything is uncommitted; I made no commit and never touched the register.

### What was built, by slice
1. **Who gets in (R1, R2, R4).** `candidates()` now lets in a `decide` seed when `--seeds` names it. Inside a run, it also has to be in `state["ranking"]`. A theme goal's scope now holds the theme's seeds of both groups, so a named unranked seed in the theme isn't dropped.
2. **The order (R3).** `candidates(..., ranking=)` puts the ranked seeds first, in ranking order, then the remaining ready seeds in `next_up`'s order. `plan_wave()` passes the run's ranking.
3. **The ranking file (R5, R6).** `RANKING_FILE` is `.sdlc/reports/autopilot-ranking.md`. `read_ranking()` reads every shape the spec lists. It reports each of the eight problems in one line that says how to fix it.
4. **The preview and question (R7–R9).** The preview output gains `ranking`. `shown` gets the ranking block right after the goal and alternatives, replacing the "First candidates" list. There is no question while a needed ranking is missing or has problems. With a ranking, the question gains the spec's clause and ends `(yes / change the ranking / no)`; without one, it is unchanged.
5. **Begin (R10, R11).** I added a `--ranking SHA` flag and a new `begin_ranking()` function. On success, the ranking's lines go into the state, are printed, and the file is removed.
6. **The planner (R12, R13).** The brief heads its candidates "in the order the person approved", and each line carries its priority, its source and its why. `read_plan(ordered=True)` refuses WAVE lines that break the order, naming the pair.
7. **The run and summary (R14, R15).** `summary()` returns `ranking`, and `summary.md` gets a `## Ranking` section.
8. **Skill and docs (R16, R17).** Updated: the skill's Steps 1–3, the planner agent doc, the `wave` prompt, the factory README's *Autopilot* section, AGENTS.md (now "Nine", plus the *Autopilot* paragraph), and `checks.md` with the three acceptance checks.

### Where I went beyond or changed the plan
- **Two extra refusals in `--begin`.** It refuses a `--ranking` that isn't a sha256. It also refuses when the file holds a ranking but no `--ranking` was passed, because the person approved that order at the yes and starting without it would silently drop it.
- **The preview also asks nothing when a ranking has problems even if none was needed.** Otherwise the person could approve a question that doesn't mention a broken ranking which `--begin` would then refuse.
- **`begin_ranking()` sits beside `begin_goal()`**, not inside `begin_refusals()`, because it needs the resolved goal. plan.md now says so.

### Tests
- **New:**
  - `test_an_unnamed_unranked_seed_stays_out`
  - `test_a_run_takes_an_unranked_seed_only_from_its_ranking`
  - `test_a_ranking_orders_the_candidates`
  - `test_a_theme_goal_keeps_a_named_unranked_seed`
  - `test_the_ranking_reads_in_several_shapes` (7 shapes)
  - `test_each_ranking_problem_says_how_to_fix_it` (8 problems)
  - `test_the_preview_shows_the_ranking`
  - `test_the_preview_asks_nothing_without_a_needed_ranking`
  - `test_the_question_offers_a_change_of_ranking`
  - `test_begin_fixes_the_ranking_and_removes_its_file`
  - `test_the_wave_brief_gives_the_approved_order`
  - `test_the_planner_keeps_the_approved_order`
  - `test_a_ranked_run_leaves_the_register_as_it_was` (a full in-process loop)
  - `test_the_summary_lists_the_ranking`
  - `test_the_skill_drafts_the_ranking_the_script_reads`
  - six new rows in `test_autopilot_begin_refusals`
- **Changed on purpose:**
  - R1's named case in `test_candidates_are_the_ready_group_within_bounds`.
  - R4's wider theme scope in `test_a_goal_only_narrows_the_candidates` (`theme:tabs`) and `test_autopilot_begin_writes_the_state_once`; the latter also asserts there is no `ranking` key.
  - `test_autopilot_preview_writes_nothing` gains a case with a ranking file present.
- **Re-recorded:** `tests/prompts/autopilot-wave.txt`, since the prompt changed; the diff is only the added sentence.
- **First full gate:** the stale prompt copy and one AGENTS.md line over 100 columns. Both are fixed, and the second full gate is the green run.
- **Not seen red first:** I wrote the R3 sort before its test, and R12–R13 were never run red first because the machine had no free slots then. The broken runs below cover all three.

### Prove it can fail: what I broke, and which test went red on its assertion
- R1: let an unnamed `decide` seed through → `test_an_unnamed_unranked_seed_stays_out`.
- R2: dropped the in-run ranking check → `test_a_run_takes_an_unranked_seed_only_from_its_ranking`.
- R3: turned the ranking sort off → `test_a_ranking_orders_the_candidates`.
- R4: limited the theme scope to `ready` seeds again → `test_a_theme_goal_keeps_a_named_unranked_seed`.
- R5: stopped stripping backticks from a seed → `test_the_ranking_reads_in_several_shapes[backticks]`.
- R6: dropped the "left out" problem → `test_each_ranking_problem_says_how_to_fix_it[left out]`.
- R7: inverted the ranking block's condition in `shown` → `test_the_preview_shows_the_ranking`.
- R8: made the question depend on the goal alone → `test_the_preview_asks_nothing_without_a_needed_ranking`.
- R9: emptied the question's order clause → `test_the_question_offers_a_change_of_ranking`.
- R10: disabled the changed-hash refusal → `test_autopilot_begin_refusals[a changed ranking-…]`.
- R11: skipped removing the file → `test_begin_fixes_the_ranking_and_removes_its_file`.
- R12: inverted the per-line priority and why → `test_the_wave_brief_gives_the_approved_order`. My first break, the heading, failed on an `IndexError`, so I made the test assert the heading before it splits on it.
- R13: disabled the order check → `test_the_planner_keeps_the_approved_order`.
- R14: made `--begin` append `Priority: high` to the register → `test_a_ranked_run_leaves_the_register_as_it_was`.
- R15: fed the summary an empty ranking → `test_the_summary_lists_the_ranking`.
- R16: removed `--ranking <ranking.hash>` from Step 3's command → `test_the_skill_drafts_the_ranking_the_script_reads`. As first written the test passed, because the prose also says it, so I tightened it to check the `--begin` command line.
- R17: proved by the `checks.md` checks; no broken run is needed.

Every break was put back with Edit. The green runs that follow (the six-file run and the full gate) came after all the restores.

### notes.md
- [ ] The ranking file stays out of git only through the `.gitignore` that factory steps write in `.sdlc/reports/`. `--preview` is pinned to write nothing, so it can't create one.

### Decisions and findings
- FINDING: on a host where no factory step has run yet, `.sdlc/reports/` has no `.gitignore`. The ranking file would then show as untracked in the main checkout until `--begin` removes it. AGENTS.md, the README and the skill say it is "ignored by the `.gitignore` any factory step leaves there", rather than claiming it never dirties a checkout.
- DECISION: [default: spec] (open question 3) A priority only sets the order and is passed to the planner; nothing in the script acts on `low`. Going ahead with the order alone unless told otherwise.
  - OPTION: order alone — one rule, and `low` seeds already come last; a `low` seed may still open while a `high` one waits
  - OPTION: `low` only if there is room — closer to "only if there is room"; a second script rule, plus a requirement and a test
  - WHY: the spec's Design leaves it to the person and builds the order alone

- UNTESTABLE: none
- PERSON: run `/sdlc-factory:autopilot` with `--seeds` naming two or more unranked ideas and a goal. Check four things, then answer `no`: the first preview asks nothing; the write of the ranking file asks for permission; `shown` holds the ranking right after the goal; and `change the ranking` approves nothing and comes back changed. The maintainer.

## Evidence

```
$ cd <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds && uv run --group dev pytest -q -n 4 tests/test_autopilot.py tests/test_skills.py tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py tests/test_factory_seed.py
$ cd <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds && uv run --group dev pytest -q tests/test_prompts.py tests/test_feature_map.py
$ cd <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds && uv run --group dev ruff format --check . && uv run --group dev ruff check .
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 513
$ f=plugins/factory/agents/autopilot-planner.md && tr -s '[:space:]' ' ' < "$f" | grep -qF 'in the order the person approved' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'only with a WAITS or LEAVE line saying why' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'out of the approved order'
$ tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'and the named `decide` seeds' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '.sdlc/reports/autopilot-ranking.md' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '`--begin --ranking <hash>`' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'out of the approved order'
$ tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '**Writes before a WAIT.** Nine, each a named exception' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "And autopilot's ranking, \`.sdlc/reports/autopilot-ranking.md\`" && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'outside the nine above'
$ cd <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds && ! git grep -n -i -e "Writes before a WAIT\.\*\* Eight" -e "outside the eight above" -- AGENTS.md docs README.md plugins/factory/README.md
$ cd <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds && ! tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF "in \`next_up\`'s order; a seed whose"
$ cd <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds && ! git grep -n "a theme's, its ready seeds" -- plugins/factory/scripts/autopilot.py
```
