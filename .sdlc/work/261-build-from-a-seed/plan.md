---
id: 261
slug: build-from-a-seed
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 261 — Build from a seed in one answer: the intent, a Tier 2's spec and the run behind one yes · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/factory.py`: the seed path, in a section of its own after `agent`:
  - `seed_folder()`, `main_checkout()`, `entry_text()` (a copy of autopilot's `seed_text()`,
    which stays as it is), `template_file()` beside `_intent_template()`;
  - `cmd_seed()` (R1, R2, R12; `--discard`), registered as `seed`;
  - `seed_spec_prompt()` and `cmd_seed_spec()` (R3), reached from `cli_agent` when the id is a
    register id; reuses `_claude()`, `holds()`, `_placeholders()`, `_file_draft()`,
    `record_cost()`, `purpose_of()`, `model_for()`, `read_revision()`, `prompt_refusal()`;
  - `run_clauses()`, cut out of `build_question()` unchanged, so `seed_question()` (R4) shares
    them; `seed_preview()` (R4) over `build_preview()` and `_preview_cut()`; `cmd_seed_start()`
    (R4, R5), reached from `cli_start` when the id is a register id;
  - `seeded_intent()` and `seeded_spec()` (R7, R8), setting frontmatter lines in place as
    autopilot's `opened_intent()` does, with no `opened_by:`; `NNN_HEADING_RE` and
    `CREATED_RE` copied from `autopilot.py` and pinned by a test;
  - `cmd_open_seed()` (R7–R11), registered as `open-seed`; runs `sdlc.py`'s `status --json`,
    `new` and `sync` through `_sdlc()`, `record_closes()` as `start` does;
  - `HELP_ORDER` and the module docstring name `seed` and `open-seed` and what each writes.
- `plugins/factory/prompts/spec.md`: a new `## seed` part; `PROMPT_PARTS["spec"]` names it.
- `plugins/factory/skills/build/SKILL.md`: argument-hint, description, two `Bash(...)` rules,
  a seed-path section before the WAIT (drafting, the spec-writer, `start`, the answers and
  `seed --discard`), and `open-seed` in Step 3 after the WAIT (R14).
- `plugins/factory/README.md`: command list, file list (R16).
- `AGENTS.md`: *Writes before a WAIT*, six → seven, naming the seed draft folder (R16).
- `docs/PROCESS.md`: the `/sdlc-factory:build` node's commands (R16); `docs/FEATURES.md` if
  `tests/test_feature_map.py` asks for the new commands.
- `tests/test_factory_seed.py` (new): every test R1–R16 names.
- `tests/test_prompts.py` and `tests/prompts/spec-seed.txt` (new): the golden case for the new
  part, which `test_every_prompt_part_is_rendered` demands.

## Work order

1. **`seed` and `--discard`** (R1, R2, R12): the folder, `entry.md`, the JSON, every refusal.
   Tests run the real `sdlc.py` through `_sdlc()` in a scratch host (`needs_uv`).
2. **The seed's spec-writer** (R3): `agent <id> --task spec` with a `_claude()` stand-in; the
   scaffold against `sdlc.render_template()`; `--revise`, `--recheck`; refusals. The new prompt
   part and its golden copy.
3. **`start` in the seed form** (R4, R5, R13): `run_clauses()` cut out with the existing
   `build_question` tests green; `seed_question()`, `seed_preview()`, `shown`.
4. **`open-seed`** (R7–R11, then R6 end to end): `seeded_intent()`/`seeded_spec()` as pure
   functions first, then the command over the real `sdlc.py new` with local numbering; the
   rerun after a stop; `write-spec` on the moved draft; the GitHub-target scratch host with the
   fake `gh` for R6.
5. **The skill and docs** (R14, R15, R16): skill text, README, AGENTS.md, PROCESS.md, then
   `tests/test_skills.py`, `tests/test_feature_map.py` and the two new doc/skill tests.

## Tests

All in `tests/test_factory_seed.py` unless named otherwise.

- R1: `test_seed_prepares_a_private_folder_and_nothing_else`.
- R2: `test_seed_refuses_each_case_writing_nothing` (parametrized: unknown, taken, bad Issue,
  worktree, off base, work ignored, worktree_setup, batch).
- R3: `test_seed_spec_runs_in_the_main_checkout_and_files_in_the_seed_folder`,
  `test_seed_spec_scaffold_matches_render_template`, plus its refusals and revise/recheck in the
  first; `tests/test_prompts.py`'s `spec-seed` case.
- R4: `test_seed_question_names_tier_serving_origin_issue_and_spend`,
  `test_seed_question_offers_two_to_four_answers`.
- R5: `test_seed_start_writes_only_shown`.
- R6: `test_nothing_public_before_the_yes`.
- R7: `test_open_seed_writes_the_approved_intent`, `test_open_seed_refuses_a_draft_changed_since_shown`.
- R8: `test_seeded_spec_differs_from_the_shown_draft_only_in_frontmatter_and_number`.
- R9: `test_seed_spend_is_counted_in_the_change`.
- R10: `test_open_seed_reports_head_and_removes_the_seed_folder_last`.
- R11: `test_open_seed_rerun_never_runs_new_twice`.
- R12: `test_discard_removes_only_the_seed_folder`.
- R13: `test_start_by_number_has_no_seed_clause`; the existing `tests/test_factory_*.py`.
- R14: `test_build_skill_opens_a_seed_behind_its_one_wait`; `tests/test_skills.py`.
- R15: the existing intent factory-form test, untouched.
- R16: `test_seed_commands_are_documented`; `tests/test_feature_map.py`.
- Copies pinned: `test_seed_copies_are_autopilots` (`NNN_HEADING_RE`, `CREATED_RE`,
  `entry_text` against `seed_text`).

## Where the build departed from this plan

- The skill's seed section sits after Step 1, not before Step 0, with a pointer above Step 0:
  `test_build_brings_the_change_up_to_date_before_its_spec_writer` wants `fresh <NNN>` before the
  skill's first `--task spec`, and the section still precedes the one WAIT, as R14's test needs.
- `seed_question()` adds `, and run the factory on it: the builder plans and builds it` before
  `run_clauses()`, so the question says the yes starts a build (raised as a default decision).
- `_reports()`'s `.sdlc/reports/.gitignore` is the one file the seed path writes outside the
  seed's folder, on a host's first use; the R1 test excepts it by name (raised as a default).
- `opened` holds the issue `new` opened on a second line, so a rerun still reports it.

## Rollback

`git revert` undoes the code, the skill and the docs. Outside the tree: a seed folder under
`.sdlc/reports/seeds/<id>/` (ignored; `seed <id> --discard` or deleting it) and, once a yes ran
`open-seed`, the change it opened (its worktree, branch and, with GitHub numbering, its issue),
which `/sdlc:drop` undoes as for any change. No data format changes.
