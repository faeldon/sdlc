---
id: 430
slug: ask-what-a-change-could-remove
kind: plan
created: 2026-12-17
updated: 2026-12-17
---

# 430 — The loop asks what a change could remove, not only what it adds · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/indicators.py`: three pure helpers, `repeat_runs()` (R6), `rework_chains()` (R7) and
  `bullet_leads()` / `prompt_keys()` (R8), taking lists and `doc_units()` output, no `sdlc.py`.
- `scripts/retro.py`: `REPEAT_LEAST`, `REPEAT_DAYS` and the hotspot cut-off constants;
  `_subtraction()` built in `report_figures()` from its `changes`, `rows`, `rework` and `since`
  (start as `_workarounds()` takes it: `since`, else `sdlc._adoption_commit()`), the rules read by
  `sdlc._git(home, "show", f"{ref}:{path}")` alone; `retro()`'s `simplicity.subtraction`; two
  `UNMEASURED` entries (R9); `INSIGHT_DATA["Simplicity"]` gains `simplicity.subtraction`, and
  `_simplicity_text()` takes it as a third, optional argument, rendered after the overrides line
  (R10). `_is_record()` and `indicators.is_test` are reused for what is left out.
- `templates/intent.md`: `## Adds or removes` after `## Outcome`, one prompt (R1).
- `templates/spec.md`: the *Alternatives rejected* prompt's subtraction clause (R4).
- `guide/process.md`: `#### What a change could remove instead` under *Stage 1 — Plan*, after
  *Push-backs at Stage 1* (R5).
- `skills/intent/SKILL.md`: **Adds or removes** among the interviewed sections (R3).
- `plugins/factory/agents/intent-writer.md`, `plugins/factory/skills/build/SKILL.md` (its S2):
  the section in the draft (R3).
- `plugins/factory/agents/spec-writer.md`: the **Alternatives rejected** bullet's clause (R4).
- `skills/retro/SKILL.md`: Step 0's `simplicity.subtraction` line and the Process pass's
  paragraph after the workarounds (R11).
- `docs/REFERENCE.md`: the intent's optional section, and `simplicity.subtraction` beside
  `simplicity.workarounds` (R13). `docs/FEATURES.md`: a `subtraction` line under *The retro's
  figures* (R13).
- `.sdlc/setup.json`: rewritten by `scripts/sdlc.py record` after the template edits (R12).
- `tests/test_retro.py`: the R6–R10 tests the spec names.
- `.sdlc/work/430-ask-what-a-change-could-remove/checks.md` (new): the R1–R5, R11 and R13 checks.

## Work order

1. Repeats (R6): `indicators.repeat_runs()`, `retro._subtraction()`'s `repeats` and
   `retro()`'s `simplicity.subtraction`, with the four R6 tests red first.
2. Chains (R7): `indicators.rework_chains()` over `f["rework"]`, with its two tests.
3. Rules (R8): the leads and prompts at each end, with the three R8 tests.
4. Unmeasured, insight and report (R9, R10), with their three tests.
5. The prose: templates, guide, skills, agents, docs (R1, R3–R5, R11, R13); `checks.md`; then
   `sdlc.py record` (R12), and `drift` and the defaults tests. As built: the user-only guard
   refuses `record` to the builder (a `/sdlc:setup` step), so `.sdlc/setup.json` waits on the
   person's run of it, raised as a blocking decision; until then
   `test_this_repos_setup_record_is_current` is red on the guide's `guide-changed` drift.

## Tests

- R1, R3, R4, R5, R11, R13: `checks.md` sections, as the spec names them.
- R2: `tests/test_evals.py` unchanged, and `checks.md`'s *Nothing reads the new section*.
- R6: `test_a_file_three_changes_patch_within_a_week_is_a_repeat`,
  `test_three_patches_a_month_apart_are_no_repeat`, `test_a_file_most_changes_touch_is_never_a_repeat`,
  `test_a_test_or_a_record_is_never_a_repeat`.
- R7: `test_a_reworks_chain_of_two_links_is_a_repeat`, `test_a_rework_question_is_never_a_chain`.
- R8: `test_rules_at_each_end_name_what_was_added_and_removed`,
  `test_a_host_counts_its_own_rules_never_the_plugins`,
  `test_with_no_start_the_rules_are_counted_at_the_tip_alone`.
- R9: `test_the_rules_behind_stops_are_unmeasured`.
- R10: `test_the_simplicity_question_is_given_the_subtraction_figures`,
  `test_the_report_shows_the_subtraction_figures`.
- R12, R14: the gate (`./check.sh`, through the factory's `check`), `sdlc.py drift`,
  `tests/test_defaults.py`.

## Rollback

`git revert` covers it all. It doesn't reach a host's copy of the templates: a host that ran setup
after the release keeps the new intent prompt until a later change and setup's refresh take it
out. Nothing is written outside the repo.
