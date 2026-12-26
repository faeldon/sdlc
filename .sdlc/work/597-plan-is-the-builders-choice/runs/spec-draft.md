---
id: 597
slug: plan-is-the-builders-choice
kind: spec
created: 2026-12-26
updated: 2026-12-26
---

# 597 — A factory build's plan.md is the builder's choice · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

R1. `run_records.built_by(folder)` is the one reading of whether a change's build is the
    factory's: `"factory"` when `runs/builder.sessions` is a file in the folder, else `"hand"`. It
    never raises: a folder that can't be read is `"hand"`. A folder holding only a seed's spec
    records (`runs/spec-writer.sessions`, `runs/session-start.jsonl`) is `"hand"`.
    `test_built_by_reads_the_builder_session` (`tests/test_run_records.py`, or the module's
    existing test file) fails if a spec-writer session alone reads as `"factory"`, or a builder
    session as `"hand"`.
R2. `STAGE_LIFECYCLE` declares who owes the plan in a key of its own, `owes_plan_by: ("hand",)`,
    next to `owes_plan`. `run_records.plan_owed(folder, stage, shipping)` is the one function that
    decides whether a Tier 2 owes `plan.md`: `stage` in `owes_plan` (or `shipping`) and
    `built_by(folder)` in `owes_plan_by`. `artifact_gaps()` and `vet` both call it, and neither
    reads the stages or the build itself. `test_plan_owed_follows_the_table` fails unless adding
    `"factory"` to `owes_plan_by` with `monkeypatch` makes a factory build's missing plan a gap
    in both `artifact_gaps()` and `vet` again. `tests/test_stage_lifecycle.py` gives the new key
    its place, so its guard tests still pass.
R3. A factory-built Tier 2 (R1) gets no plan gap or problem at `stage: build`, `test` or `ship`,
    or at ship's bar. This holds whether it has no `plan.md` or a `plan.md` still the template.
    `artifact_gaps()` returns no `plan` gap for `sync`, `ship` or `vet`, and `vet --strict`
    reports no `missing artifact` or `unfilled artifact` for `plan.md`.
    `test_a_factory_build_owes_no_plan` (`tests/test_output_checks.py`) covers each stage and
    both the no-file and scaffold cases. It fails on any plan gap.
R4. A hand-built Tier 2 is refused exactly as today. With no `plan.md` it gets the gap
    `no plan.md`, and with the template left it gets `plan.md is still the template`, at
    `stage: build`, `test` and `ship` and at ship's bar, with `vet --strict`'s matching
    problems. A folder holding only a seed's spec records counts as hand-built here.
    `test_a_hand_build_still_owes_its_plan` fails if any of these cases passes. The existing
    `plan.md is still the template` test stays as it is.
R5. `sdlc.py ship` commits a factory-built Tier 2 with no `plan.md`, and refuses a hand-built
    one, naming the plan. `test_ship_commits_a_factory_tier_2_with_no_plan`
    (`tests/test_output_checks.py`'s ship section) fails if the factory change is refused or the
    hand one goes through. A factory landing does the same: a test in `tests/test_land.py` lands
    a Tier 2 factory change whose folder holds no `plan.md`, and fails if the landing stops on a
    gap.
R6. A `plan.md` the builder writes is kept. Ship commits it with the change as today, and
    `status` and the board list it as `plan`. Part of R5's test: the same factory change with a
    filled `plan.md` lands with it in the commit's tree.
R7. `first_build()` and `upgraded_build()` are removed from `scripts/run_records.py`, along with
    the tests that pin them (`tests/test_sdlc.py`'s live-first-build and live-upgraded-build
    cases, the `monkeypatch` case in `tests/test_output_checks.py`, and their names in
    `tests/test_modules.py`). Nothing in `scripts/` or `plugins/` names them. `upgraded()` stays.
    This is a `checks.md` section, *The plan's build-time exceptions are gone*:
    `! git grep -n -e 'first_build' -e 'upgraded_build' -- scripts plugins`.
R8. `sdlc.py upgrade` scaffolds `spec.md` alone (`UPGRADE_SCAFFOLDS`). A `plan.md` already there
    stays and is reported `kept`, and a Tier 1 plan the builder wrote is never written over.
    `sdlc.py new --tier 2` still scaffolds `intent.md`, `spec.md` and `plan.md`.
    `test_upgrade_scaffolds_the_spec_alone` fails if `created` names `plan.md` or a `plan.md`
    already there changes. The existing test that `new` writes every `TIER_ARTIFACTS[tier]` file
    still passes.
R9. `status` (its change line and its `--json` record) and the board's card leave out a factory
    build's `plan.md` while it is still the template: no `plan~`, no `plan`. A hand-built Tier 2's
    scaffold still shows as `plan~` at every stage. `test_status_hides_a_factory_builds_unwritten_plan`
    and a board test in `tests/test_board.py` fail if `plan~` shows for the factory change, or
    stops showing for the hand one.
R10. The builder prompt (`plugins/factory/agents/builder.md`) makes `plan.md` its own choice:
    - *First: the plan (Tier 2)* no longer says "Before any code, write".
    - The rule *When the build departs from `plan.md`, update `plan.md`* is gone.
    - The section says a plan is the builder's to write or not, kept short, under
      `## Files to change` when it names files, since the board reads that heading.
    - It says the reviewers and the approver work from the spec, the diff and the reviews
      either way.
    - The report's "what changed in `plan.md`" applies only when there is a plan.
    - The plan section has fewer words than at `"$SDLC_BASE"`.
    - The upgrade paragraph no longer says to rewrite `plan.md` first.

    The `checks.md` section *The builder's plan is its choice* fails on any of these.
R11. Every agent prompt that reads `plan.md` reads it as optional:
    - `approver.md`, `arbiter.md`, `reviewer-code.md`, `reviewer-docs.md` and `reviewer-test.md`
      say "when there is one".
    - `reviewer-test.md` reads the spec's Verification, and `plan.md`'s Tests section only when
      there is one.
    - The approver's ESCALATE criterion reads "departing from the spec in a way nothing in the
      folder explains", not "a way `plan.md` doesn't explain".
    - Its `How to recover:` lines start from `plan.md`'s Rollback where there is one, else from
      the paths touched and the reviews.

    The run prompts change too:
    - `plugins/factory/prompts/build.md` no longer says "plan.md first".
    - Its upgraded-round line no longer orders a rewrite of `plan.md`.
    - `factory.py`'s two upgrade messages no longer say "rewrites plan.md".

    The `checks.md` section *Agents read plan.md as optional* greps each file. It fails while any
    of them still treats `plan.md` as always there.
R12. The docs say a factory build's plan is the builder's choice, and a hand-built Tier 2 still
    owes one:
    - `AGENTS.md`'s *Tiers and stages*.
    - `docs/REFERENCE.md`'s *Output checks* (no more "but while the factory is still writing it")
      and its `upgrade` paragraph (spec alone).
    - `guide/process.md`'s *Stage 3 — Build* sentence on what `vet` requires.
    - The factory README's *The artifacts*, the build-approval paragraph, the upgrade paragraph
      and the roles table's builder row.
    - `plugins/factory/skills/build/SKILL.md`'s plan sentence.
    - `skills/status/SKILL.md`'s Tier 2 row.
    - `docs/FEATURES.md`'s `plan.md`, `stage: build` and `Tier 2` lines.

    The `checks.md` section *The docs say the plan is the factory builder's choice* greps each
    one. Because `guide/` changes, `.sdlc/setup.json` is re-recorded (`sdlc.py record`), and the
    gate fails while `sdlc.py drift` reports anything.
R13. Close records whether a Tier 2 landed with a plan. `Sdlc-Spec` gains `plan=1` when the
    branch's `plan.md` exists and isn't the template (by `sdlc.py`'s own scaffold rule, never a
    copy of it), and `plan=0` otherwise. `parse_trailers()` reads it back as `spec["plan"]`. An
    older `Sdlc-Spec` with no `plan=` reads as unrecorded, never 0. The retrospective's history
    path (`retro.py`'s `spec_line()` call) writes it the same way.
    `test_the_spec_trailer_records_the_plan` (`tests/test_metrics.py`) and a close test fail if
    the key is missing, inverted, or read as 0 from an old trailer.

## Design

**The reading (R1).** `built_by()` sits in `scripts/run_records.py` beside `builder_started()`,
which already reads `BUILDER_SESSIONS`. Both `sdlc.py` and `factory.py` load that module, and it
stays pure: it reads a file and runs no subprocess. The builder's session file is written when
its session starts (`factory.py agent`, `sessions = folder / "runs" / f"{agent_name(role)}.sessions"`).
It is never removed, and ship commits it with the folder: `tests/test_folder_ignores.py` pins that
ship refuses while `runs/builder.sessions` is ignored. So the reading holds from the builder's
first turn through ship, a train's landing, close, and another machine's checkout.

**The rule (R2).** `STAGE_LIFECYCLE` gains `"owes_plan_by": ("hand",)`, with a line in the
comment above the table. `plan_owed(folder, stage, shipping)` is the one place that combines
`owes_plan`, `owes_plan_by` and `built_by()`. In `artifact_gaps()`, the plan block
(`if at == "ship" or stage in PLAN_REQUIRED_FROM:`) becomes
`if run_records.plan_owed(path, stage, at == "ship"):`, and the `writing` exception goes. In
`vet`, the `("plan.md", PLAN_REQUIRED_FROM)` pair stops going through the shared spec/plan loop's
stage test and asks `plan_owed()`, and the `first_build()`/`upgraded_build()` clause goes.
`PLAN_REQUIRED_FROM` stays, as the stages `plan_owed()` reads. `TIER_ARTIFACTS` is unchanged:
it is what `new` scaffolds and what a hand-built Tier 2 owes.

**Edge cases.**
- *A change opened by hand or by autopilot, then built by the factory.* `new --tier 2`
  scaffolded `plan.md`, and the builder may leave it. Once the builder's session exists, nothing
  is owed. R9 keeps `status` and the board from showing the scaffold, the agents read it as no
  plan (R11), and ship commits it as it stands.
- *A run stopped and shipped by hand.* It has a builder session, so the plan is still not owed:
  the build was the factory's.
- *A seed opened by `open-seed`, its spec drafted, then built by hand.* No builder session, so it
  is `hand` and owes its plan (R4). `open-seed` is unchanged and leaves `new`'s scaffold for plan
  mode to fill.
- *Between the spec's approval moving a Tier 2 to `stage: build` and the builder's session
  starting* (a parked agent, say). The change reads as `hand`, so `vet` reports the plan, as it
  reports the template today: `first_build()` also needed a builder session. The behaviour in
  that window doesn't change.
- *An upgraded run.* The builder raised the upgrade, so its session exists from round 1, and
  `upgrade` no longer scaffolds `plan.md` (R8). A Tier 1 plan the builder wrote is kept.

**Status and the board (R9).** Both build their artifact list from the change's files
(`analyze()`'s `rec["artifacts"]` and `rec["unfilled"]`, and the board's entry from the same
record). A `plan.md` that is still the template and isn't owed under `owes_plan_by` for the
change's build is left out of both. The board's plan hint (`_plan_hint()`) already returns None
without a filled plan, so it needs no change.

**The prompts (R10, R11).** The builder's section shrinks to a few sentences: a plan is the
builder's choice, kept short, and its `## Files to change` names files when it has one. Without
one, the reviewers and the approver work from the spec, the diff and the reviews. `Explore` and
`Plan` sub-agents stay, as reading aids, no longer tied to a plan file. Every other prompt gains
"when there is one". The approver's rollback has a fallback that Tier 1 runs already rely on:
`builder.md` gives a Tier 1 change no `plan.md` unless it touches more than a couple of files,
and those runs already write their `- RECOVER:` lines.

**The trailer (R13).** `_spec_trailer()` (`scripts/closing.py`) and `retro.py`'s history path
already read the branch's files through `show`. Each passes whether `plan.md` is written, by a
text form of `is_unfilled()`'s rule, factored out of it so there is one rule, to
`metrics.spec_line()`. `spec_line()` writes `plan=` when told and leaves it out when not.

**Boundaries.** Always: a hand-built Tier 2 owes its plan as today, and a written plan is
committed and read. Ask first: any change to `TIER_ARTIFACTS`, `new`'s scaffolding, or the hand
path's plan-mode handover (`GAP_STEPS["plan"]`). Never: a new frontmatter field, a third
exception in a check, or an edit to `templates/` or `defaults/`.

## Contracts touched

- **`STAGE_LIFECYCLE` is where guards are declared, never inline** (*Tiers and stages*). The
  rule that a factory build owes no plan is the table's `owes_plan_by`, read by one function.
  `artifact_gaps()` and `vet` hold no list of their own. `tests/test_stage_lifecycle.py`'s
  `NAMED` and guard tests cover the key (R2).
- **Output checks** (`artifact_gaps()`, `GAP_STEPS`, `tests/test_output_checks.py`). `sync`,
  `ship` and `close` refuse what a hand-built change lacks exactly as before (R4). `GAP_STEPS["plan"]`
  still names plan mode, which still supplies it on the hand path. The check gets narrower and
  gains no exception: the two it had are removed (R7).
- **`run_records.py` is pure**: no subprocess and no import of `sdlc.py`. `built_by()` and
  `plan_owed()` read one file's existence and the table.
- **`factory.py` never imports `sdlc.py`.** The factory gains no reader of the plan rule. Its
  only edits are prompt text and two messages.
- **Metrics' trailer contract: extend, never redefine** (*Metrics*). `plan=` is a new key on
  `Sdlc-Spec`, and an old trailer without it reads as unrecorded (R13). Under the process doc's
  *Always Tier 2* this is additive: no existing key changes meaning.
- **`guide/` edits run `sdlc.py record`** (*This repo's process docs hold only its answers*).
  R12 edits `guide/process.md`, so `.sdlc/setup.json` is re-recorded. `.sdlc/SDLC.md` and
  `.sdlc/REVIEW.md` are not touched.
- **`[review] sensitive`.** `scripts/closing.py` (R13's `_spec_trailer()`) is on the list, so
  ship's deep review runs. No `irreversible` path (`templates/`, `defaults/`) is touched.
- **Skills** (`tests/test_skills.py`). The build and status skills change prose only: no command,
  `allowed-tools` rule or WAIT changes.
- **Nothing public names a project** (`tests/test_nothing_local.py`). Test data uses neutral
  slugs.

No invariant needs to change. `AGENTS.md` changes only in its *Tiers and stages* description,
which stops being true otherwise.

## Alternatives rejected

- **Dropping the plan requirement for every Tier 2.** It is simpler, and it is the subtraction
  under this change: `TIER_ARTIFACTS[2]` loses `plan.md` and `owes_plan` goes. But on the hand
  path, plan mode's plan is the person's to read and approve, and the intent leaves that question
  out.
- **`run_mode()` (`runs/` exists) as the reading.** It is already shared by `status` and the board,
  but a seed's spec drafting fills `runs/` before any build (`open-seed`'s `SEED_MOVES`). A
  change whose spec the factory drafted and that a person then built by hand would lose its plan
  requirement, against the intent's first constraint. `run_mode()` is left as it is: changing it
  would move `status`'s "specifying" reading.
- **A frontmatter field (`built_by: factory`).** The intent's constraints rule it out: a person
  could set it by hand.
- **`open-seed` removing `new`'s scaffold** (the intent's first recommendation). Changes opened
  by `/sdlc:intent` or by autopilot get the scaffold from `new` before any build, so readers have
  to read an unfilled scaffold as no plan anyway. Removing it in one path is a step that buys
  little. **A `new --no-plan` flag** has the same cost, and adds a core flag for the factory's
  sake.
- **The factory deleting a leftover scaffold when a build starts.** A `plan.md` with prompts
  left can be one a person started to fill. Readers ignoring it lose nothing.
- **A rollback line added to the builder's report** (the intent's third recommendation). The
  approver doesn't read `build/round-N.md`, and Tier 1 runs already write `How to recover:`
  with no plan. Starting from the paths when there's no Rollback adds nothing to what the
  builder is told.
- **Keeping `first_build()` and `upgraded_build()`.** Once a factory build owes no plan, nothing
  reaches them: a hand-built change has no builder session, and upgrades are the factory's alone.
- **Relying on the retrospective's escapes, rework and stops alone** to see whether dropping the
  plan hurt. They can't tell a change with a plan from one without, so R13 records it.

## Verification

- `./check.sh`: ruff, the format check, pytest and `claude plugin validate --strict`, all green.
  pytest includes the new tests in `tests/test_output_checks.py`, `tests/test_stage_lifecycle.py`,
  `tests/test_metrics.py`, `tests/test_board.py` and `tests/test_land.py`.
- `uv run --group dev pytest -q tests/test_output_checks.py tests/test_stage_lifecycle.py tests/test_sdlc.py`:
  green. These are the fast tests of the rule itself.
- `uv run --quiet --script scripts/sdlc.py vet --strict` in the main checkout exits 0, and
  `sdlc.py drift` reports nothing (after `sdlc.py record`).
- `uv run --quiet --script scripts/sdlc.py accept NNN` from the change's worktree runs the four
  `checks.md` sections: each exits 0.
- The person's, paid: one factory Tier 2 build of a real change (`/sdlc-factory:build`). Healthy:
  the builder writes a `plan.md` or doesn't, the run is never stopped on the plan, `status` and
  the board show no `plan~` for it, and `/sdlc-factory:land` lands it with `Sdlc-Spec: … plan=0`
  or `plan=1` on its `Close` commit.
- The person's, paid: `sdlc.py run-cases` for the factory's build skill, if its cases touch the
  plan's wording.

