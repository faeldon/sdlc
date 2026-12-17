---
id: 430
slug: ask-what-a-change-could-remove
kind: spec
created: 2026-12-17
updated: 2026-12-17
---

# 430 — The loop asks what a change could remove, not only what it adds · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Assumptions checked in the code. Nothing in `sdlc.py` reads an intent's sections except `Problem`, `Outcome` and `Open questions` (`TEMPLATE_READS["intent.md"]["headings"]`, `scripts/sdlc.py`). Each block of a host's process doc with the same heading path as a guide block replaces that guide block, so this repo's own `#### Push-backs at Stage 1` in `.sdlc/SDLC.md` already replaces the guide's block of that name. The retrospective already has a `simplicity` block (`simplicity.workarounds`, `_workarounds()`), the Simplicity insight's data (`INSIGHT_DATA["Simplicity"]`) and a report section (`_simplicity_text()`). `scripts/indicators.py` is pure, and is where the retrospective keeps its counting helpers. The factory's intent drafts (`agents/intent-writer.md` and the build skill's S2) write only `## Problem`, `## Outcome` and, at Tier 1, `## Approach`.

1. R1. `templates/intent.md` has a `## Adds or removes` section after `## Outcome`, with one prompt. It asks what the change adds or patches (a rule, a field, a check, a refusal, a special case), whether removing or changing something underneath would do the job instead, and, when it wouldn't, why not. A change that adds nothing says so in one line. Check: the `checks.md` section *The intent template asks what could go*, which greps the heading and the prompt's words "removing or changing something underneath".
2. R2. Nothing reads the new section, and nothing requires it. `TEMPLATE_READS["intent.md"]` is unchanged, and an intent written before the section, or under a host's override without it, passes `vet --strict` exactly as it does today. Checks: `tests/test_evals.py`, which builds every fixture (none has the section) and runs `vet --strict` on it, and the `checks.md` section *Nothing reads the new section*, which asserts that `TEMPLATE_READS["intent.md"]["headings"]` is still `("Problem", "Outcome", "Open questions")`.
3. R3. Every intent drafter fills the section. `skills/intent/SKILL.md` lists **Adds or removes** among the sections it interviews for. `plugins/factory/agents/intent-writer.md` returns the section in its draft. The factory build skill's S2 names it among the sections it writes. Check: the `checks.md` section *Every intent drafter fills it*, which greps each of the three files for `Adds or removes`.
4. R4. `templates/spec.md`'s *Alternatives rejected* prompt says that, when the intent names an addition, the section weighs the subtraction (removing or changing what's underneath) and says why it wasn't chosen. `plugins/factory/agents/spec-writer.md`'s **Alternatives rejected** bullet says the same. Check: the `checks.md` section *The spec weighs the subtraction*, which greps both files for the clause.
5. R5. `guide/process.md` states the principle once, in a block of its own under *Stage 1 — Plan*: `#### What a change could remove instead`. The block says that a rule, field, check, refusal or special case adds a stop that nothing counts against its value, that the intent's *Adds or removes* asks the question, that the spec weighs the answer, that the retrospective counts the result, and that a repo names its own hotspots here. It sits outside *Push-backs at Stage 1*, so this repo's own answer in that block doesn't shadow it. `defaults/SDLC.md` gets no new prompt. Checks: the `checks.md` section *The guide states it once*, which greps the heading in `guide/process.md`, checks that no `.sdlc/SDLC.md` or `defaults/SDLC.md` block has that key, and checks that the phrase appears in the guide exactly once. Also `tests/test_defaults.py`'s `test_every_prompt_sits_in_a_guide_slot` and `test_this_repos_answers_are_guide_keys`, which keep passing unchanged.
6. R6. `retro` reports `simplicity.subtraction.repeats`: each path that 3 or more of the window's closed changes touched with close dates no more than 7 days apart (`REPEAT_LEAST`, `REPEAT_DAYS`), with that run's changes and its span in days. The count leaves out:
   - records (`_is_record()`), the register and `.sdlc/setup.json`;
   - tests (`indicators.is_test`);
   - once the window has 6 or more changes, any path touched by more than a third of them, since that is `architecture.hotspots`' job.

   Each row is `{path, changes, days}`. The block carries `count` and `n` (the window's closed changes), and `count` is null with a `missing_because` when `n` is below `REPEAT_LEAST`. Tests, in `tests/test_retro.py`:
   - `test_a_file_three_changes_patch_within_a_week_is_a_repeat` fails if the row is missing;
   - `test_three_patches_a_month_apart_are_no_repeat` fails if it appears;
   - `test_a_file_most_changes_touch_is_never_a_repeat`;
   - `test_a_test_or_a_record_is_never_a_repeat`.
7. R7. `simplicity.subtraction.chains` lists each run of declared rework of two or more links (C `reworks` B, which `reworks` A) from `retro`'s `rework` links, each as the ordered change names. Blame's questions are never counted. Test: `test_a_reworks_chain_of_two_links_is_a_repeat`, and `test_a_rework_question_is_never_a_chain`.
8. R8. `simplicity.subtraction.rules` gives one row per kind of rule. Each row is `{kind, at_start, at_end, added, removed}`: the counts at the window's start (the last retrospective's commit, else the adoption commit, `sdlc._adoption_commit()`) and at the base branch's tip, and the lead of each item added or removed by name. It is read by `git show` alone, so it stays read-only. The kinds:
   - `review_bullets`: the `- **lead**` blocks (`sdlc.doc_units()`) of the review doc (`docs.review`);
   - `host_rules`: those of the policy doc (`docs.policy`) and the process doc (`docs.process`);
   - `required_fields`: the `<…>` prompts in the change templates the repo holds (`.sdlc/templates/{intent,spec,plan}.md`).

   In the plugin's own repo alone (`sdlc._own_repo()`), `review_bullets` and `host_rules` also count `guide/review.md` and `guide/process.md`, and `required_fields` counts `templates/`. A file missing at one end counts as 0 there. With no start commit, `at_start` is null with its reason. Tests:
   - `test_rules_at_each_end_name_what_was_added_and_removed` fails if a bullet added in the window isn't named in `added`;
   - `test_a_host_counts_its_own_rules_never_the_plugins`;
   - `test_with_no_start_the_rules_are_counted_at_the_tip_alone`.
9. R9. No record says which rule caused which stop, and `start`'s refusals are worded inline with no record of which one fired. So `UNMEASURED` gains two entries, each with its why: "the rule behind each stop" and "`start`'s refusals". Neither is ever counted as 0 or `unused`. Test: `test_the_rules_behind_stops_are_unmeasured`, which asserts that both entries are in `retro()`'s `unmeasured`.
10. R10. The Simplicity insight is given the new figures: `INSIGHT_DATA["Simplicity"]` names `simplicity.subtraction`. The report's `## Simplicity` shows the repeats, the chains and the rules table, each count beside its `n`. Tests: `test_the_simplicity_question_is_given_the_subtraction_figures`, which checks `insight_bundles()`, and `test_the_report_shows_the_subtraction_figures`, which checks `render_report()`. An override of `templates/retro.md` renders as before, since the figures go into the existing Simplicity section and add no new placeholder.
11. R11. `skills/retro/SKILL.md`'s Process pass gets one paragraph after the workarounds:
    - each `repeats` row or `chains` run is a finding whose disposition is a seed titled `Rethink <path or chain>`, citing the changes;
    - each `rules` kind whose `added` outnumbers its `removed` is a finding that names each added item and asks whether it earns its stops, read beside `metrics`' stops and `extra`, never as proof of cause;
    - an item the figures show nobody needed is proposed for removal as a seed.

    The Step 0 list describes `simplicity.subtraction`. Check: the `checks.md` section *The retrospective asks what to remove*, which greps `SKILL.md` for `simplicity.subtraction` and `Rethink`.
12. R12. `.sdlc/setup.json` matches what the change ships: `scripts/sdlc.py record` is run from the change's checkout after the template edits. Check: `./check.sh`, whose gate fails while `sdlc.py drift` reports anything here.
13. R13. `docs/REFERENCE.md` documents the intent template's new section (it is optional, and nothing reads it) and `simplicity.subtraction`, next to `simplicity.workarounds`. `docs/FEATURES.md` names the figure where it lists the retrospective's Simplicity figures. Check: the `checks.md` section *The reference names it*, which greps REFERENCE.md for `Adds or removes` and `simplicity.subtraction`, and `tests/test_feature_map.py`, unchanged and passing.
14. R14. `./check.sh` passes: ruff, the formatter check, the whole suite and `claude plugin validate --strict`.

## Design

**The intent's prompt.** This is a template section, not a field. `## Adds or removes` sits between `## Outcome` and `## Affected` in `templates/intent.md`, with one `<…>` prompt. The script never reads it: `TEMPLATE_READS` is unchanged, so `drift` doesn't classify it as `breaking`, and a host's override without the section is still complete. An unfilled section's prompt line counts toward `is_unfilled()`'s two-`<`-line rule, just as every other section's does. That is the existing "fill it" signal, and no new refusal comes with it.

**Who fills the prompt:**
- `/sdlc:intent`'s interview gains one bullet, **Adds or removes**: "what this adds or patches; would removing or changing something underneath do it instead; if nothing is added, say so in a line."
- The intent-writer's *What you return* gains `## Adds or removes` beside Problem and Outcome.
- The build skill's S2 sentence listing the sections it writes gains the section.

None of them refuses a draft without the section. The build skill's `start` checks nits only, so no factory code changes.

**The spec's weighing.** One clause is added to the *Alternatives rejected* prompt in `templates/spec.md` and to the spec-writer's **Alternatives rejected** bullet: "when the intent names an addition, weigh the subtraction (removing or changing what's underneath) and say why it wasn't chosen." `/sdlc:spec` reads the template's prompt as it already does, so its skill text needs no edit.

**The principle, stated once.** A new `#### What a change could remove instead` block goes in `guide/process.md` under *Stage 1 — Plan*, after *Push-backs at Stage 1*. A separate heading keeps it from being shadowed: this repo's `.sdlc/SDLC.md` already answers *Push-backs at Stage 1*, and that answer replaces the guide's block of the same name. A host adds its own hotspots under the new heading's path, which `_under_guide()` already places, without restating the principle. `defaults/SDLC.md` stays as it is, so setup asks no new question. The guide carries no `<…>` prompt, as `test_every_prompt_sits_in_a_guide_slot` requires.

**The retrospective's figures.**
- Two pure helpers go in `scripts/indicators.py`:
  - `repeat_runs(touched, least, days, skip)` takes `[(change, close_date, paths)]` in close order and returns, per path, the longest run of `least` or more changes spanning `days` or fewer;
  - `bullet_leads(text)` returns the `- **lead**` keys of `doc_units()` output, passed in so `indicators.py` stays free of `sdlc.py`. A prompt counter (`PROMPT_RE` lines) goes beside it.
- `retro.py` gains `_subtraction(home, cfg, since, changes, rows, rework)`, built from figures `report_figures()` already computes. Each change's file list comes from `f["rows"]`, the declared links from `f["rework"]`, and the window's start from the same `since` / `_adoption_commit()` that `_workarounds()` uses. Each end is read with `sdlc._git(home, "show", f"{ref}:{path}")`.
- `retro()` sets `"simplicity": {"workarounds": …, "subtraction": …}`.
- `INSIGHT_DATA["Simplicity"]` adds the path. `_simplicity_text()` renders it after the overrides line, before the own-repo surface lines.
- Edge cases follow the existing rule that a count is null over none, with a `missing_because`:
  - a window under `REPEAT_LEAST` changes gives `repeats.count` null;
  - a doc absent at one end counts 0 there, and is named in the row's `missing_at`;
  - no start commit gives `at_start` null.
- The register, `setup.json` and change folders are left out by the `_is_record()` that `_workarounds()` already uses.

**What it never does.** It adds no refusal, no required field, no new config key and no new command. `retro` stays read-only but for its report, and it runs no host command it didn't already run.

## Contracts touched

- **One shape for the shipped docs** (`tests/test_defaults.py`). The new intent section is a `##` with its prompt inside it. The spec template's prompt stays inside its `##`. The guide's new block is a `####` under a `###`, so no heading level is skipped, and the guide holds no prompt. No `---` rules are added.
- **This repo's process docs hold only its answers.** `.sdlc/SDLC.md` is not edited. The new guide block has no counterpart there, so nothing is restated, and `test_this_repos_answers_are_guide_keys` holds.
- **`defaults/` or `guide/` edits run `record`.** `templates/` changes, so `scripts/sdlc.py record` is run from the change's own checkout and `.sdlc/setup.json` is committed with it (R12). `defaults/` is untouched.
- **`[review] irreversible` covers `templates/`.** A host that already ran setup doesn't get the new prompt until its setup refreshes, and a revert never reaches a host's copied override. Ship's `How to recover:` is a fix forward: a later change that edits the template, followed by setup's refresh.
- **Setup's `breaking`** applies only when the script reads a new template heading. It reads none here (R2), so `TEMPLATE_READS` doesn't change.
- **Retrospectives.** `retro` stays read-only but for its report, and reads git alone for the new figures. An item no record could show is `unmeasured`, never `unused` (R9). The plugin's own files are counted only in the plugin's own repo, as `_growth()` already does (R8). Nothing goes into `hosts`.
- **Modules loaded by path.** `indicators.py` stays pure: its new helpers take text and lists, with no subprocess and no import of `sdlc.py`. `retro.py` calls `sdlc.<name>` through its binding.
- **The scripts run on Windows.** Paths compared with git's output are git's POSIX strings on both sides (the rows and the `show` paths), and nothing new writes a file.
- **Skills.** The `retro` and `intent` skills gain prose only: no new bash command, so no new `Bash(...)` rule, and no new config key read. The WAITs are unchanged.

## Alternatives rejected

- **A refusal or required field when the section is empty.** The intent rules it out ("no new required field and no new refusal"), and it would be exactly the kind of addition this change asks the loop to question.
- **Putting the prompt inside `## Problem` or `## Affected`.** Problem must stay free of solutions ("a problem, not a solution in disguise"). Affected is not written by the factory's drafts, so a bullet there would leave them a half-section.
- **Stating the principle under *Push-backs at Stage 1*.** This repo's own answer to that block replaces the guide's, so the principle would never be read here.
- **A new prompt in `defaults/SDLC.md`** asking each host for its hotspots. Every host would face a new setup question and a `drift` entry for an optional answer. A host can already add a block under the guide's heading.
- **Grouping repeat patches by the seeds' `Theme:`.** Themes name an area (`retro`, `factory`), so every change in an area would make a "run". Grouping by function from diff hunk headers was rejected too: git's default funcname guess often names a constant rather than the function.
- **Counting `start`'s refusals from `factory.py`'s text** (the `refusals"].append(` call sites). That is a count of code shape, not of rules, and no record says which refusal fired. Making them countable would mean naming each refusal in a registry first: a design change of its own, which a seed can propose.
- **Tests in the suite pinning the template's and the brief's wording**, as the intent's Outcome asks. A sentence like that breaks only through a deliberate revert, so the process doc's *Acceptance* sends it to `checks.md`. See the questions below.

## Verification

- `./check.sh`: ruff and the formatter are clean, pytest reports the new `tests/test_retro.py` tests passing with no failures and nothing collected as zero, and `claude plugin validate --strict` passes.
- `uv run --quiet --script scripts/sdlc.py drift`, from the change's checkout, reports nothing.
- `uv run --quiet --script scripts/sdlc.py vet --strict` reports no problem on any open change.
- Each `checks.md` section exits 0 (ship's `accept`, or the factory's `precheck` and `accept`).
- `uv run --quiet --script scripts/sdlc.py retro | python -c 'import json,sys; print(json.load(sys.stdin)["simplicity"]["subtraction"])'` prints `repeats`, `chains` and `rules`, each count beside its `n`. In this repo, `rules` includes the guide's bullets.
- The person's own: `sdlc.py run-cases` for the `intent` and `retro` skills' cases, which is a paid run. Then, at the next `/sdlc:retro`, read whether the Process pass's `Rethink` seeds name runs the person recognises, such as the user-only guard's.

