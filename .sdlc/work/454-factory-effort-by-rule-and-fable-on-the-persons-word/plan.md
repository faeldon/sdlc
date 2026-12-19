---
id: 454
slug: factory-effort-by-rule-and-fable-on-the-persons-word
kind: plan
created: 2026-12-19
updated: 2026-12-19
---

# 454 — Factory agents' effort by rule, and Fable only on the person's word · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/factory.py`:
  - config: `EFFORT_LEVELS`, `EFFORT_KEYS`, `EFFORT_DEFAULTS` beside `FIXED_MODELS`; `DEFAULTS["effort"]`;
    `_effort()` read from `_base_factory()` the way `_models()` reads `[models]`, and the base-branch
    warning in `_load_config()`.
  - `effort_for()` (R3), with the sensitive case read from `_changed_paths()` and
    `holding.named_paths()` over `holding.change_texts()`, through `risk_paths()`.
  - Fable: `FABLE`, `FABLE_ROLES`, `FABLE_SPEND`, `is_fable()`, `FABLE_RECORD` (`runs/fable.md`),
    `run_first()` (the first round of the run a round belongs to, from `read_restarts()`),
    `fable_recorded()` (a vouched `FABLE: <first>` line), `run_model()` (a new session's model and
    `model_from`), `run_models()` (`models_at` and `efforts_at` for `start`, the seed form and
    `_run_fields()`), `fable_reasons()` (R10), `cmd_fable` with its `@command` (R11).
  - Sessions: `SESSION_STARTS` (`runs/session-start.jsonl`), `record_session_start()` (vouched, the
    whole file), `session_start()` (the vouched row for a session); `cmd_agent`,
    `cmd_seed_spec` and `cmd_autopilot_agent` each pass `--effort` and record the row; a resume
    takes the row's model and effort. `RESOLVE_RECORDS` and `SEED_MOVES` gain the file.
  - `record_cost()` gains `effort` and `model_from` (R6).
  - `child_env()`: `CLAUDE_CODE_DISABLE_WORKFLOWS=1`, no `CLAUDE_CODE_EFFORT_LEVEL` (R7).
  - `start`: `--model fable`, its refusals, `fable`, `efforts_at`; `build_question()`'s restart
    form with `yes, on Fable`; `run_clauses()`'s Fable clause; `build_preview()`'s model-and-effort
    lines and its `Fable:` line; `cmd_seed_start` the same (R8, R9, R10).
  - `RUN_KEYS` gains `efforts_at` and `fable`; `_run_fields(root, tier, folder=None, fable=False)`
    (R12).
  - `agent` refuses a Fable session under autopilot (R13).
- `plugins/factory/scripts/run_state.py`: `loop_state()` gives `ran_out` (R10).
- `plugins/factory/scripts/holding.py`: each `_run_fields()` call passes the change's folder (R12).
- `plugins/factory/scripts/autopilot.py`: `begin_refusals()` refuses a `[models]` Fable role (R13).
- `plugins/factory/skills/build/SKILL.md`: `argument-hint`, Step 0's `--model fable`, Step 2's
  Fable clause and `yes, on Fable`, Step 3's `fable` first, its `allowed-tools` rule (R14).
- `plugins/factory/README.md`: `[effort]`, Fable's three ways and spend, the two records, the env
  var, the hold digest's change (R15). `AGENTS.md`: autopilot never starts a session on Fable.
- Tests: `tests/test_factory_agent.py` (R1–R6, R8, R11), `tests/test_factory_depth.py` (R9, R10),
  `tests/test_holding.py` (R12), `tests/test_autopilot.py` (R7, R13); the existing cost-row and
  preview tests updated for the new fields.
- `.sdlc/work/454-…/checks.md` (new): R14's and R15's acceptance checks.

### As built: what differs from the spec's Design

- **No row is added to an unvouched `session-start.jsonl` or `fable.md`.** Each writer asks
  `_unvouched_refusal()` first, the gate records' rule, because vouching the whole file at each
  append would otherwise vouch an agent's edit made since the last append. `agent` refuses a new
  session on such a file, naming it, and `fable` refuses to append.
- **`open-seed` vouches the moved `session-start.jsonl` again under the change's name**, when it
  was vouched in the seed's folder. Without that, the rule above would refuse the change's first
  new session after a Tier 2 seed opened (raised as a default decision).
- **A start row the ledger can't take is left out, not a stop.** With no git common dir, or a
  locked ledger, the session still runs; its resume then falls back to R5's no-row case.
- **Autopilot's planner and intent-writer write start rows too**, in the run's report folder,
  vouched under the run's id, so every new session has one.
- **`session-start.jsonl` and `fable.md` stay out of `RECORD_GLOBS`**, so the landing's
  unvouched-record check (`landing.py`) is unchanged, as the spec's "no edit to the landing's code"
  asks. Both are read only through `vouched()`.
- `start`'s `fable` is None unless `--model fable` was given or a restart offers it. A run whose
  record already names Fable shows it in `models_at` and the question, with `fable` None.

## Work order

1. **Effort config** (R1, R2): constants, `_effort()`, the warning. Tests first.
2. **`effort_for()`** (R3), pure but for its git reads.
3. **Every session's flag and its start row** (R4, R5, R6): `cmd_agent`, `cmd_seed_spec`,
   `cmd_autopilot_agent`; `record_cost()`'s fields; a resume keeps its row.
4. **`child_env()`** (R7).
5. **Fable's record and model** (R11 then R8): `run_first()`, `fable_recorded()`, `run_model()`,
   `cmd_fable`; `start --model fable` and its refusals; `models_at`/`efforts_at` from
   `run_models()`.
6. **The question and preview** (R9), then the restart's offer (R10) with `ran_out`.
7. **The hold digest** (R12).
8. **Autopilot** (R13).
9. **The skill, docs and checks** (R14, R15).

## Tests

- R1 `test_effort_is_the_base_branchs_and_checked`; R2
  `test_effort_defaults_put_depth_where_misses_cost_and_never_max`; R3
  `test_the_builder_of_a_sensitive_tier_two_gets_its_case_effort` (five cases); R4
  `test_every_session_the_factory_starts_gets_its_effort`; R5
  `test_a_resumed_session_keeps_its_model_and_effort`, `test_a_landing_fix_resumes_the_builder_as_it_started`;
  R6 `test_each_cost_row_names_its_effort_and_whose_model`; R8
  `test_start_with_model_fable_names_it_and_refuses_a_resumed_builder`; R11
  `test_fable_is_recorded_only_by_the_person_and_reaches_only_its_runs_new_builder` — all in
  `tests/test_factory_agent.py`.
- R7 `test_child_env_disables_workflows_and_drops_the_persons_effort`, R13
  `test_autopilot_never_runs_fable` (`tests/test_autopilot.py`).
- R9 `test_the_build_preview_names_each_roles_model_and_effort`,
  `test_the_build_question_names_fable_and_what_it_spends`; R10
  `test_a_restart_recommends_fable_only_for_its_reasons` (`tests/test_factory_depth.py`).
- R12 `test_an_approving_hold_on_fable_releases_its_run` (`tests/test_holding.py`).
- R14, R15: `checks.md`, plus `tests/test_skills.py`'s rule checks.
- Beside them: R4's resolver flag in `tests/test_train.py`
  (`test_a_train_conflict_goes_to_the_resolver_with_every_change`), the seed spec-writer's flag and
  resume in `tests/test_factory_seed.py`
  (`test_seed_spec_runs_in_the_main_checkout_and_files_in_the_seed_folder`), autopilot's sessions
  in `test_autopilots_sessions_get_their_effort`, R5's landing fix in `tests/test_land.py`, the
  restart's own Fable round in `test_a_restart_on_fable_records_the_new_runs_first_round`, and the
  seed form's `--model fable` in `test_seed_start_takes_model_fable_as_start_does`.

## Rollback

`git revert` undoes it all. It writes two new records in a change's `runs/`
(`session-start.jsonl`, `fable.md`) and two new keys in `costs.jsonl` rows; after a revert they
are ignored (no reader). An approving hold recorded while this was live has a digest with
`efforts_at` and `fable`, so after a revert it asks again once, as it does on landing; nothing to
undo by hand.
