---
id: 250
slug: person-steps-at-landing
kind: spec
created: 2026-12-04
updated: 2026-12-04
---

# 250 — person steps at landing · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Assumptions, each checked in the code:
- `early_stop()` in `plugins/factory/scripts/run_state.py` reads `- UNTESTABLE:` lines only from the last round's `build/round-<N>.md`.
- `loop_state()` sends a run to `rework` only when nothing is `stuck` or `untestable` (`run_state.py`, the `kept and not stuck and not untestable` branch).
- `land_signals()` and `SIGNAL_KINDS` decide `clear` in `cmd_land_check()`.
- Autopilot's `land_batch()` (`plugins/factory/scripts/autopilot.py`) lands every batch change it doesn't hold, and today it holds only on the `cases` kind.
- The landing's WAIT has four answers (`land_question()`).

1. R1. `factory.py` has `PERSON_RE`, the builder report's `- PERSON: <what, who runs it>` line, shaped like `UNTESTABLE_RE`. An empty answer (`none`, `n/a`, `na`, in any case, with or without a period) never matches. `test_an_empty_person_answer_is_no_step` (in `tests/test_factory_loop.py`) fails if `- PERSON: none.` is read as a step or `- PERSON: R3: upload the logo, the person` is not.
2. R2. `factory.person_steps(folder)` returns each distinct `- PERSON:` text, with its whitespace collapsed, in round order and then line order. It reads it from the builder reports `build/round-<N>.md` of the current run only: N at or past the run's first round, the newer of the newest restart's round and the upgrade's round, found with `read_restarts()` and `read_upgrade()` as `_rounds_at_depth()` finds them. It never reads `round-<N>.gate.md`, `.restart.md`, `.upgraded.md` or `land-*.md`. `test_person_steps_read_the_run_s_builder_reports` fails if a line from a round before a restart, a line from a gate or landing file, or a step repeated across two rounds shows up twice or at all.
3. R3. A round whose builder report holds a `- PERSON:` line, whose arbiter kept changes, with rounds left, gets `verdicts` `next: rework`, `exhausted: false`, `untestable: []`. `test_a_person_step_still_reworks` fails if a `- PERSON:` line sends the run to `approve` early.
4. R4. `verdicts` (`loop_state()`) prints `person`, the list `person_steps()` gives. A run that reaches `approve` with nothing kept has `exhausted` as it would without the line. `test_verdicts_lists_person_steps` fails if `person` is missing, or if a person's step alone makes `exhausted` true.
5. R5. `- UNTESTABLE:` keeps its meaning. Every existing test of it in `tests/test_factory_loop.py` passes unchanged (`test_an_untestable_requirement_escalates_after_its_round`, `test_an_empty_untestable_answer_is_no_requirement`, `test_an_untestable_line_for_a_moved_requirement_stops_nothing`). `test_an_untestable_line_still_stops_beside_a_person_step` fails if a report holding both lines reworks instead of stopping early on the `UNTESTABLE`.
6. R6. The approver is told about the steps in a new `## person` part of `plugins/factory/prompts/approve.md`, declared in `PROMPT_PARTS` with the placeholder `person`. `cmd_agent`'s approve task sends it only when `state["person"]` is not empty. A person's step alone never sends the `untestable` or `next-step` part. The golden case `approve-person` in `tests/test_prompts.py`, with its recorded copy `tests/prompts/approve-person.txt`, makes `test_every_prompt_matches_its_recorded_copy` and `test_every_prompt_part_is_rendered` fail if the part is missing or worded differently.
7. R7. `land_parts()` gains `person`, the list `person_steps(folder)` gives, empty when there are none, so `land-check` prints `person` on each batch entry. `test_land_check_carries_person_steps` (in `tests/test_land.py`) fails if a change whose builder report names a step has an empty `person`.
8. R8. `SIGNAL_KINDS` holds `person`, placed right after `checks`. `land_signals()` adds one `person` signal, `person's steps to run or confirm: <n>`, when `land_parts()`'s `person` is not empty, so `clear` is false and the WAIT never approves itself over the batch. `test_every_signal_has_a_kind` (in `tests/test_autopilot.py`) is updated to reach `person`. `test_a_person_step_keeps_the_batch_from_clearing` (in `tests/test_land.py`) fails if a batch whose only signal is a person's step comes back `clear: true`.
9. R9. `land_shown()` lists a change's steps under `  Person's steps:`, right after its acceptance checks. `land_question()` adds the clause `its person's steps run or confirmed by you as shown` right after the checks' clause, only when some change in the batch has one. The four answers stay `(yes / yes, with a fix / leave one out / no)`. `test_the_landing_question_names_person_steps` (in `tests/test_land.py`) fails if the clause is missing when a change has a step, present when none has, or if the answers change.
10. R10. A person's step is never an acceptance check. It is not in `land_parts()`'s `checks`, not in `_checks_now()`, not in the `acceptance checks to run` signal's count, and has no `command`. `RUN_STEPS` is unchanged. `test_a_person_step_is_never_an_acceptance_check` (in `tests/test_land.py`) fails if a change with a step and no `checks.md` shows any check, or if the train loop's step set grows.
11. R11. Autopilot's `land_batch()` holds a change whose `land-check` `signal_kinds` include `person`, with the reason `a person's step is in it: only the person runs or confirms it`, and never passes it to `train --begin`. `test_autopilot_holds_a_change_with_a_person_step` (in `tests/test_autopilot.py`) fails if that change is begun or landed.
12. R12. The docs name the line and its rule:
    - `plugins/factory/agents/builder.md` says when to write `- PERSON:` and when `- UNTESTABLE:`, that in a Tier 2's first round a numbered requirement still asks `move`/`keep` first, and that a person's step never stands in for a test the builder chose not to write.
    - `plugins/factory/skills/build/SKILL.md`'s `approve` step says the approver is told of person's steps.
    - `plugins/factory/skills/land/SKILL.md` lists `person` among `land-check`'s parts, among what Step 1 shows, and among the signals.
    - `plugins/factory/README.md` describes the line beside `UNTESTABLE` and in the landing.

    `test_the_person_line_is_documented` (in `tests/test_factory_loop.py`) fails if `builder.md`, the factory README or the land skill doesn't name `- PERSON:` / `person`.

## Design

**The line.** A builder report gets `- PERSON: <what, who runs it>`, e.g. `- PERSON: R4: run the paid eval suite and check it passes, the maintainer`, or `- PERSON: upload the signed logo to the bucket, the person landing it`. It names an action a person takes, or a thing they confirm, at the landing. Naming a requirement is optional, because a Tier 1 change has no `R<n>`. `PERSON_RE` sits beside `UNTESTABLE_RE` in `factory.py` with the same empty-answer lookahead.

**Builder's rule** (`agents/builder.md`):
- In a Tier 2's first `build` round, a numbered requirement no test can show still asks `move R<n> to Verification` / `keep R<n>` first, as 241 has it.
- Everywhere else, the builder writes `- PERSON:` when a person can do or confirm the requirement at the landing, and `- UNTESTABLE:` when no one can show it before it lands.
- A step that is no requirement at all (an upload, a value typed in by hand) is `- PERSON:` in any round.
- A person's step never stands in for a test the repo could run.

**Reading the steps: `factory.person_steps(folder)`.** It lives in `factory.py` because both `run_state.py` (through `loop_state()`) and `landing.py` call it, which is the module rule `tests/test_modules.py` holds.
- It finds the run's first round as `_rounds_at_depth()` does, from `read_restarts()` and `read_upgrade()`, so it needs no config.
- It reads `build/round-<N>.md` for N from that round to `build_round(folder)`.
- It dedupes by collapsed whitespace and keeps the order.
- An earlier run's steps (before a restart or an upgrade) are dropped, because that run's code was sent back. A gate fix's report is appended to its round's report, so it is read too. A landing fix's `land-*.md` is not a builder round's report.
- No copy is written anywhere: the reports are committed in the change's folder, which `land-check` reads from the change's worktree.

**The loop.** `early_stop()` is untouched: it reads only `UNTESTABLE_RE`, so a `- PERSON:` line feeds neither `untestable` nor `exhausted`, and the `rework` branch fires as it would without it. `loop_state()` adds `out["person"] = factory.person_steps(folder)`. `cmd_agent`'s approve task appends `prompt_part("approve", "person", person="; ".join(steps))` after the `stuck`/`untestable` parts and before `weigh_text()`. Proposed wording, one line:

> The builder names these as steps for a person at the landing, never an agent's: ${person}. Judge the rest of the change as if each is done there; if one stands in for a test the repo could run, ESCALATE and say so.

The records `stop_text()`, `step_text()` and `early_lines()` stay as they are: a person's step is not an early stop.

**The landing** (`landing.py`):
- `land_parts()` returns `"person": factory.person_steps(folder)`.
- `land_signals()` adds `("person", f"person's steps to run or confirm: {n}")` right after the `checks` signal, in `SIGNAL_KINDS`'s order.
- `land_shown()` lists `Person's steps` right after `Acceptance checks`.
- `land_question()` adds its clause right after the checks' clause.
- `cmd_land_check()` needs no change of its own: `**land_parts(...)` carries `person` into each entry, and the signal makes `clear` false.
- The person runs or confirms each step before answering. `yes` approves them as shown. `leave one out` covers a step they couldn't do, and the change stays at `stage: test` for a later landing.
- Neither the train loop, `accept`, `checks_clearance()` nor any agent ever reads `person`.

**Autopilot.** `land_batch()` already holds a change whose signal kinds include `cases` because it never runs unattended. `person` joins that test with its own reason. The change keeps its place `held` for the person, as any hold does. `hold_causes()` is not changed, so AGENTS.md's list of autopilot's holds stays accurate: this hold, like the `cases` one, happens at the landing. `[autopilot.risk_weights]` needs no new default, because a held change is never weighed.

**Edge cases.**
- A report with both lines stops early on the `UNTESTABLE`, as today (R5).
- A `- PERSON:` line inside a fenced example in a report is read as `UNTESTABLE` lines are today: line by line, with no fence rule. This stays consistent and the builder writes no fences around these lines.
- A change landed by hand through `/sdlc:ship` (an excluded one) doesn't show the steps. The person is present there, and the reports are in the folder.

**Boundaries.**
- Always: the script alone reads the steps from the round files, and the landing's question and `shown` text, worded by `landing.py`, show them.
- Ask first: nothing new. The landing's existing WAIT is the yes.
- Never: no agent runs a step, the train loop doesn't run them, they are not added to `checks.md`, they are not counted as a passed acceptance check, autopilot never approves them, and no fifth answer is added to the WAIT.

## Contracts touched

- **Landing's WAIT approves itself only when no change carries a signal** (AGENTS.md, The factory). `person` is a new `SIGNAL_KINDS` entry that `land_signals()` adds, so `clear` is false and `Sdlc-Landed: by=auto` never covers a step (R8).
- **The literal question comes from `land_question()`** (land skill; AGENTS.md, Ship). The clause is added there; the skill only shows what the script prints (R9).
- **Writing skills: one WAIT, 2–4 answers in an `AskUserQuestion`** (`tests/test_skills.py`). The four answers are unchanged, and `leave one out` covers a step the person couldn't do (R9).
- **No agent but the builder runs `checks.md`** (`test_no_agent_but_the_builder_runs_checks`). Steps never enter `checks.md`; the builder only names them (R10).
- **Train `--run` takes only `RUN_STEPS`.** Unchanged (R10).
- **Autopilot never approves on the person's behalf; its calls are its own.** `land_batch()` holds the change (R11). This change touches `factory.py`, `landing.py` and `autopilot.py`, which are the running plugin's own code (`own_paths()`) and `[review] sensitive`. So autopilot will hold this change itself for the person, and ship's deep review applies.
- **`verdicts` decides from the rounds alone.** `person_steps()` reads builder reports, `read_restarts()` and `read_upgrade()`, which are round files; no new state file.
- **Module placement** (`tests/test_modules.py`). `person_steps()` and `PERSON_RE` live in `factory.py`, which both `run_state.py` and `landing.py` read as `factory.<name>`. `scripts/factory_records.py` gets no copy, because core never reads the line, so no pinned copy is added.
- **Prompts are files, not prose in the script** (`tests/test_prompts.py`). The approver's wording is in `prompts/approve.md`, declared in `PROMPT_PARTS`, with a golden copy (R6).
- **Windows rules.** Only reads are added (`read_text(encoding="utf-8")`), and no subprocess.
- **Metrics.** `Sdlc-Spec`'s `untestable` counts only `UNTESTABLE_RE` (`factory_records.py`), so a step named `- PERSON:` no longer counts as untestable. That is the intended reading. The trailer format is unchanged.

No invariant needs to change.

## Alternatives rejected

- **A copy of the steps in the change's folder** (`person.md`, or a section beside `checks.md`). That would be a second record to keep in step with the reports, and a file beside `checks.md` invites an agent or `accept` to run it. The reports are already committed, and `person_steps()` reads them directly.
- **Steps written into `checks.md`.** `accept` and the train loop run every check there. A step is a person's, so it would be run unattended or fail the landing.
- **A fourth (fifth) answer, "couldn't do a step".** The WAIT allows at most four answers, and `leave one out` already does this.
- **Refusing (mending) a `- PERSON:` line that names no requirement or no who.** Tier 1 changes have no `R<n>`, and whether a sentence names a "who" is a judgment the script can't make. Only an empty answer is filtered, as `UNTESTABLE` does. The person reads every step in the landing dialog anyway.
- **Reading only the newest builder report.** A rework report doesn't repeat what round 1 named, so a step would vanish. Reading every round of the run, deduplicated, keeps it.
- **Holding the change in `hold_causes()`.** That would hold it before `stage: test`, so it never reaches the landing's dialog. Holding it in `land_batch()` beside `cases` keeps it ready for the person's landing.
- **Telling the approver nothing.** It might then ESCALATE on a requirement it can't see tested, which is the failure the intent describes.

## Verification

- `./check.sh` passes: ruff, the format check, the whole suite (the new tests R1–R12 included, and the unchanged `UNTESTABLE` tests), and `claude plugin validate --strict`.
- `uv run --group dev pytest -q tests/test_factory_loop.py tests/test_land.py tests/test_prompts.py tests/test_autopilot.py -n auto` passes.
- The person's: on a scratch host, build one Tier 1 change whose builder report carries a `- PERSON:` line, and run `/sdlc-factory:land`. The dialog should not approve itself, the preview should list `Person's steps:` under the change, and the question should name `its person's steps run or confirmed by you as shown`. This is a paid factory run, so it is never a requirement's check.
- The person's: this change touches the running plugin's own code, so autopilot holds it. Land it by hand after reading the diff.

