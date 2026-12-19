---
id: 454
slug: factory-effort-by-rule-and-fable-on-the-persons-word
kind: spec
created: 2026-12-19
updated: 2026-12-19
---

# 454 — Factory agents' effort by rule, and Fable only on the person's word · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

1. **R1. `[effort]` comes from the base branch alone and is checked.** `load_config()` returns `cfg["effort"]`: the plugin's defaults (`EFFORT_DEFAULTS`) with the base branch's `[effort]` table laid over them. These keys are valid: every role in `ROLES`, autopilot's `autopilot-planner` and `intent-writer`, and the two case keys `sensitive-builder` and `fable`. Each value is one of `EFFORT_LEVELS`: `low`, `medium`, `high`, `xhigh`, `max` or `default`. An unknown key or a bad value gives a warning and leaves the default in place. If a change's own `[effort]` differs from the base branch's, the warning says `effort is read from the base branch's .sdlc/factory.toml`, the same way `[models]` does today. Check: `test_effort_is_the_base_branchs_and_checked` (tests/test_factory_agent.py) fails if a change's own table takes effect or a bad value is accepted.
2. **R2. The defaults raise effort where misses cost most, and never default to `max`.** `spec-writer`, `security`, `sensitive-builder` and `fable` default to `high`. Every other key defaults to `medium`. Check: `test_effort_defaults_put_depth_where_misses_cost_and_never_max` asserts each default and fails if any default is `max`.
3. **R3. One function decides each session's effort.** `effort_for(root, folder, role, cfg, tier, model)` decides in this order:
   - A session on Fable gets `cfg["effort"]["fable"]`.
   - The builder of a Tier 2 change gets `sensitive-builder` when the change touches the base branch's `[review] sensitive`. "Touches" means its diff as it stands, or the tracked paths its intent and spec name (`holding.named_paths()` over `holding.change_texts()`, where a named directory stands for every tracked path under it), matched by `risk_paths()`.
   - Everything else gets the role's own key.

   Check: `test_the_builder_of_a_sensitive_tier_two_gets_its_case_effort`, parametrized over five cases: a Tier 1 change touching a sensitive path, a Tier 2 touching none, a Tier 2 whose spec names a sensitive path, a Tier 2 whose diff touches one, and no sensitive list at all.
4. **R4. Every new session gets its effort as a flag.** All five session starts get `--effort <level>` from `effort_for()`: `cmd_agent` (the train's resolver included), `cmd_seed_spec` and `cmd_autopilot_agent` (planner and intent-writer). A value of `default` adds no flag. Check: `test_every_session_the_factory_starts_gets_its_effort` reads the fake `claude`'s argv for each path, and for a role set to `default`.
5. **R5. A resumed session keeps the model and effort it started with.** Before `claude` runs, a new session's `session`, `role`, `model`, `effort` and `model_from` are appended as one row of `runs/session-start.jsonl`, vouched by the records ledger (`_vouch()`, the whole file at each append). A `--resume` passes the model and effort from that session's vouched row, whatever `[models]`, `[effort]`, the diff or `runs/fable.md` now say. This covers the landing's `resolve` and `land-fix`. A session with no vouched row (one started before this change, or a row an agent edited) resumes as it does today: `model_for()`'s model and no `--effort`. Checks:
   - `test_a_resumed_session_keeps_its_model_and_effort`: start a builder, change the base branch's `[models]` and `[effort]`, run `fix`, and the argv is unchanged. An edited row is ignored.
   - `test_a_landing_fix_resumes_the_builder_as_it_started`.
6. **R6. `runs/costs.jsonl` records effort and whose choice the model was.** Every row `record_cost()` writes gets two new fields:
   - `effort`: the level passed, or `null` when no flag was passed.
   - `model_from`: `person` when the model is Fable by the person's word (R8, R10, R11), `config` otherwise.

   Check: `test_each_cost_row_names_its_effort_and_whose_model`.
7. **R7. No session can fan out workflows or inherit the person's effort.** `child_env()` sets `CLAUDE_CODE_DISABLE_WORKFLOWS=1` and leaves out `CLAUDE_CODE_EFFORT_LEVEL`, even when the supervisor's environment holds them. Check: `test_child_env_disables_workflows_and_drops_the_persons_effort` (tests/test_autopilot.py, beside the other `child_env` tests).
8. **R8. `start --for build --model fable` names Fable for the builder, or refuses.** `start` gives a `fable` object: `chosen`, `round` (the first round of the run it approves, `newest_round() + 1`), `roles` (`["builder"]`), `offered`, `recommended`, `why` and `preview`. It also shows `models_at` and `efforts_at` with the builder on Fable at both depths. `start` refuses, writing nothing:
   - under autopilot;
   - with `--for spec`;
   - when the run's next builder session would be resumed rather than new (a change at `stage: build`, an `upgraded` run, a `reask`), saying `Fable starts only with a new session`.

   The seed form (`cmd_seed_start`) takes the flag the same way. Check: `test_start_with_model_fable_names_it_and_refuses_a_resumed_builder` (tests/test_factory_agent.py).
9. **R9. The question and preview name the models, effort and Fable's spend.** `start` gives `efforts_at` (`{level: {role: effort}}`) beside `models_at`. `build_preview()`'s `Models, <level>:` lines name each role's model and effort (`builder opus high`).
   - When any role at the full depth runs on Fable, by the person's word or by the base branch's `[models]`, `run_clauses()` adds a clause naming each such role and `FABLE_SPEND` (Fable draws on your plan's Fable share, then on usage credits, which a headless session spends without asking), and the preview adds a `Fable:` line. This applies to the change form and the seed form.
   - With no role on Fable there is neither the clause nor the line.

   Checks (tests/test_factory_depth.py): `test_the_build_preview_names_each_roles_model_and_effort` and `test_the_build_question_names_fable_and_what_it_spends`.
10. **R10. The restart question offers Fable and recommends it only for stated reasons.** In the `restart` form, `start`'s question offers `yes, on Fable`, and `fable.preview` is the preview that answer carries. The answer comes first, with the reasons named in the question (`fable.recommended` true, `fable.why`), when any of these holds:
    - the archived decision has `## Reconsider the approach`;
    - the run's rounds ran out (`run_state.loop_state()`'s new `ran_out`: the round-limit reading before `stuck` and `untestable` are folded into `exhausted`);
    - the run stopped as stuck or untestable;
    - a restart record already exists, so this would be a second restart.

    Otherwise the answer comes second, with no recommendation. It is never offered when the base branch's `[models]` already puts the builder on Fable. Check: `test_a_restart_recommends_fable_only_for_its_reasons`, parametrized over each reason and over none.
11. **R11. Only the person's command records Fable, and it reaches only that run's new builder sessions.** `factory.py fable <NNN>` appends `FABLE: <round>` to `runs/fable.md`, vouched, and writes nothing else. It refuses, writing nothing:
    - inside an agent's session (`_agent_refusal()`);
    - under autopilot;
    - wherever R8's `start` would refuse.

    A new builder session (a build, or a builder's reask) runs on Fable only when a vouched line names the first round of the run it belongs to. That first round is the newest of 1 and the restart rounds at or before the session's round. An unvouched line, or another run's line, leaves the builder on its configured model. Check: `test_fable_is_recorded_only_by_the_person_and_reaches_only_its_runs_new_builder`. It includes a restart answered with plain `yes` after a Fable run: that builder runs on `opus`.
12. **R12. An approving hold covers the run as shown, Fable and effort included.** `RUN_KEYS` gains `efforts_at` and `fable`. `_run_fields()` takes the change's or seed's folder and reads both as `start` does. So an approving hold on a Fable run starts with no question once its waits close. Check: `test_an_approving_hold_on_fable_releases_its_run` (tests/test_holding.py).
13. **R13. Autopilot never runs Fable.** Under autopilot, `agent` refuses to start or resume any session whose model is Fable, as a problem naming the role. `autopilot --begin` refuses while the base branch's `[models]` names Fable for any role (`begin_refusals()`). Check: `test_autopilot_never_runs_fable` (tests/test_autopilot.py).
14. **R14. The build skill carries the flag and records the choice after the yes.**
    - Its `argument-hint` and Step 0 take `--model fable`.
    - Step 2 describes the Fable clause and the restart's `yes, on Fable` answer. That answer, or a typed `yes, on Fable, <words>`, is a yes, never direction words.
    - Step 3 runs `factory.py fable <NNN>` first after a yes that named Fable, before `restart`, `write-spec`, `stage` or `hold`.
    - `allowed-tools` holds `Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fable *)`.

    Check: tests/test_skills.py's existing rule checks (every command has a rule, every rule is used), plus the `checks.md` section `## The build skill takes --model fable and records it after the yes`.
15. **R15. The docs say it.** `plugins/factory/README.md` documents `[effort]`, its keys and defaults, the three ways to Fable and what Fable spends, `runs/session-start.jsonl`, `runs/fable.md`, and `CLAUDE_CODE_DISABLE_WORKFLOWS`. In AGENTS.md, the factory paragraph's list of what autopilot never does includes starting a session on Fable. Check: `checks.md` section `## The docs name effort and Fable`.

## Design

**Assumptions, checked in the code.**
- Every factory session starts in one of three places, and all go through `_claude()`, which builds its environment from `child_env()`: `cmd_agent` (which runs the resolver too, `task train-resolve`), `cmd_seed_spec` and `cmd_autopilot_agent`.
- The installed `claude` takes `--effort` with `low, medium, high, xhigh, max` and `--model fable` (tests/fixtures/harness-help.txt).
- `model_for()` stays pure and per role, and its tests stay as they are.
- A restart's first build is a new builder session. Every later builder task (`RESUMES`) resumes it, as do `resolve` and `land-fix` at the landing.

**Effort.**
- `_effort()` reads `_base_factory(root)["effort"]` the way `_models()` reads `[models]`.
- `EFFORT_DEFAULTS` sits beside `FIXED_MODELS`. `DEFAULTS` gains `"effort": {}`, so the key is no longer `unknown`.
- `effort_for()` (R3) computes the sensitive case once per call, from `_changed_paths()` and `holding.named_paths(holding._tracked(root, base), holding.change_texts(folder))`. Only the builder of a Tier 2 change asks.
- `start` and `_run_fields()` build `efforts_at` the way they build `models_at`.
- In each session start, the argv gains `--effort <e>` unless `e == "default"`. The value of `default` is the opt-out for a host whose model takes no effort.

**What a session started with (R5).**
- A new session's row goes to `runs/session-start.jsonl` at the moment its id goes to `runs/<agent>.sessions`. Both happen after every refusal and before `_claude()`.
- On `--resume`, `session_start(root, folder, session)` returns the vouched row or None.
- The `.sessions` files stay one id a line, because core's readers `split()` them.
- `SEED_MOVES` gains the new file. After `open-seed` it no longer vouches, because the folder's name changed. No step resumes a seed's spec-writer after `open-seed`, since `write-spec` refuses once `spec.md` is written.

**Fable.**
- `FABLE = "fable"`, and `is_fable(model)` is true for the alias or any full name holding `fable`. `FABLE_ROLES = ("builder",)`.
- `run_model(root, folder, role, cfg, tier, level, rnd, resumed)` decides the model:
  - a resumed session takes its R5 row;
  - a new builder session takes `fable` when `runs/fable.md` vouches a line for its run's first round (R11);
  - anything else takes `model_for()`.
- `start` uses the same rule for `models_at`, so a reask or rerun inside a Fable run shows Fable in its question.
- `--model fable` (`choices=["fable"]`) changes only what `start` shows. The record is written after the yes, by `fable`. That command is the person-only "instruction" the intent names: it is refused in an agent's session and under autopilot.
- On a restart, `start` adds `fable` with `offered` true. `fable_reasons()` reads:
  - `restart_state()`'s `reconsider`;
  - `run_state.loop_state()`'s `ran_out`, `stuck` and `untestable`;
  - `read_restarts()`, for an earlier restart.
- `build_question()`'s restart form then ends `(yes, on Fable / yes / change the reviewers or rounds / no)` when recommended, and `(yes / yes, on Fable / change the reviewers or rounds / no)` otherwise. That is four answers, inside `AskUserQuestion`'s limit. `fable.preview` is `build_preview()` with the builder on Fable.
- The skill's Step 3 runs `fable`, then `restart`. `fable` reads the change while it is still at `stage: test`, as `start` did.

**Hold digest (R12).** `run_digest()` adds `efforts_at` and `fable` to the hashed row. A hold approved before this lands no longer matches, so its next `start` asks again once and starts nothing on its own. That is the safe direction.

**Autopilot (R13).** Autopilot never runs `start`, `restart` or `fable`, so its only possible route to Fable is `[models]`. `begin_refusals()` checks for that before its one WAIT. `agent` refuses a Fable session under `autopilot_running()` as a backstop, for example a change a person put on Fable that a loop later touches.

**Environment (R7).** `child_env()` sets the variable and drops `CLAUDE_CODE_EFFORT_LEVEL`. Every session and host command gets both, which is harmless for a host command. The flag, not the person's environment, then sets a session's effort.

**Edge cases.**
- An `[effort]` value of `max` is allowed, but only when set on purpose.
- Fable chosen when the base branch's `[models]` already names it: `start` reports `chosen` and nothing changes.
- A restart record without a Fable line: the new run is on the configured model.
- A `fable` run twice for the same round appends nothing new; it is read as one line.

### Boundaries

- **Always:** every new session gets its effort from the base branch's rule. A resumed session keeps what it started with. Every question for a run with Fable in it names Fable and what it spends.
- **Asks first:** any Fable session, through the build question's yes (`--model fable`, or a run whose record names Fable) or the restart's `yes, on Fable`.
- **Never:**
  - Fable under autopilot.
  - Fable by switching a resumed session.
  - A spec-writer on Fable by the person's word (see the questions below).
  - `max` by default.
  - The person's words on a command line.
  - Any edit to the landing's code.

## Contracts touched

- **Exactly one WAIT, the script's question and preview, 2–4 answers, each yes option carrying its preview** (AGENTS.md, *Invariants*, Skills). The build skill keeps its one WAIT. The question and both previews stay the script's (`build_question()`, `run_clauses()`, `build_preview()`), and the restart form stays at four answers. `yes, on Fable` carries `fable.preview`.
- **`factory.py agent` is the one place the factory runs `claude`, and `child_env()` builds every session's environment.** Both still hold: the flags go into the three existing argv builders, and the environment change goes into `child_env()` itself.
- **Writes before a WAIT.** No new one. `start` still writes only what it wrote before. `fable` runs after the yes.
- **Records read as verdicts only while vouched; agents that edit are watched.** The builder has `Write`, so both new records are vouched, and an unvouched one is read as absent. An agent can't put itself on Fable or change a resumed session's effort.
- **Autopilot's calls are its own, and it never acts on what the person didn't say.** It gains one more "never" (R13, R15). `autopilot.py` is on `[review] sensitive`, so this change gets the deep review.
- **Base-branch-only config.** `[effort]` follows `mode`, `[models]` and `[machine]`: a change can't raise its own agents' effort.
- **Narrow `allowed-tools`.** One new rule, for a command that writes only in the change's folder, and only after the yes.
- **Setup's drift.** `FACTORY_KEYS` lists only keys being dropped, so a new key needs no entry there. No `defaults/` or `templates/` file changes, so `sdlc.py record` is not owed.
- **Windows.** Every new write passes `newline="\n"`, and no new subprocess is added.
- **What a host already has.** `costs.jsonl` only gains keys, and its readers ignore unknown ones. One existing meaning does change: **an approving hold's `RUN:` digest**. A hold recorded before this lands asks again once instead of starting by itself (R12). Holds are short-lived, but this is a change to a record a host already has. It is named here and in the README rather than shimmed.

## Alternatives rejected

- **Fable as a change's own setting** (an intent frontmatter key, or a `[models]` entry on the change's branch): an author or an agent could set it without any question naming it, and the base-branch rule exists to prevent exactly that.
- **The instruction as a supervisor-ledger line** (`instruct --points model:NNN/fable`): the ledger "never acts and decides nothing", so a line in it that started paid sessions would break that rule. The instruction is the `fable` record the yes writes.
- **The sensitive builder as a fixed rule in the script with no key:** a host that finds `high` too dear for its sensitive paths could not lower it. The case is a key with a script-fixed test.
- **No `--effort` flag for "the model's default":** the person's `CLAUDE_CODE_EFFORT_LEVEL` or settings would still reach the session unshown, which is the problem the intent names. Explicit `medium` is the default of the models the factory names, and `default` stays an opt-out.
- **Switching a resumed session to Fable or a new effort:** it clears the session's cache, and the intent forbids it.
- **Subtraction: dropping `[models]`'s ability to name Fable:** a host's committed config would change meaning, and the base branch's `[models]` is already the person's own decision, shown in every preview. Instead, R9 names it in the question and R13 keeps it from autopilot.
- **Under autopilot, quietly running a `[models]` Fable role on its default model:** the run would differ from the config the person reads. Refusing at `--begin` says so before the one WAIT.
- **Setting `CLAUDE_CODE_DISABLE_WORKFLOWS` only in `_claude()`:** narrower, but `child_env()` is the place the intent and AGENTS.md name for every session's environment, and the variable is harmless to a host command.
- **A `--max-budget-usd` cap on Fable sessions:** the intent asks for consent, not a cap. A cap would end a build part way, a stop no step clears.

## Verification

- `./check.sh` should report: ruff clean, the formatter check clean, pytest passing with more tests than before and none skipped that weren't skipped before, and `claude plugin validate --strict` passing.
- `uv run --group dev pytest -q -n auto --dist worksteal tests/test_factory_agent.py tests/test_factory_depth.py tests/test_holding.py tests/test_autopilot.py tests/test_skills.py` should pass, including every test R1–R14 name.
- `uv run --quiet --script plugins/factory/scripts/factory.py config` in this repo should show an `effort` table with R2's defaults and no warning about it.
- `factory.py accept` on the change's `checks.md` should exit 0 for R14's and R15's sections.
- **The person's checks** (paid, behind their prompt, never a requirement's check):
  1. Run `/sdlc-factory:build <a throwaway Tier 1> --model fable`. The question should name Fable and its spend, and the preview `builder fable high`. After the run, `runs/costs.jsonl`'s builder rows should read `"model": "fable", "effort": "high", "model_from": "person"`, and the transcript's assistant entries should carry a Fable model id.
  2. Run one session with `--model haiku --effort medium`, as a host with `[models] code = "haiku"` would. It should run, not refuse the flag. If it refuses, the default for such a role should be `default`.
  3. With an ultracode setting on, a factory session's stream should show no workflow agents.

