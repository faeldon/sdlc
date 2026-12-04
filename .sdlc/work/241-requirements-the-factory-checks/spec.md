---
id: 241
slug: requirements-the-factory-checks
kind: spec
created: 2026-12-04
updated: 2026-12-04
---

# 241 — A factory requirement is only what the factory can check unattended · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.

## Requirements

Each requirement below names a check the gate or the landing runs: a pytest test in `./check.sh`, or a `## ` section of this change's `checks.md`, which `/sdlc:ship` and the factory's landing rerun. "Acceptance check" means the second. None of them rests on a paid run or a manual pass.

**Writing the spec**

R1. `plugins/factory/agents/spec-writer.md`'s **Requirements are the point** bullet says three things. First, each requirement names a check the factory runs with no person present: a test, a command, a `checks.md` section, or a file the gate checks. Second, a paid run, a deploy, a manual pass, or "review checks it" is never a requirement's check. It goes in **Verification** as the person's. Third, the bullet tells the writer to read the repo's process doc block *Checks only a person runs* for what that means in this repo. *What you're given* lists that process doc (`docs.process` in `.sdlc/config.toml`, else the plugin's process guide). Proved by an acceptance check that greps both places.

R2. The draft check in `plugins/factory/skills/build/SKILL.md` Step 1 and in `plugins/factory/skills/spec/SKILL.md` Step 1 gains a fourth item. A requirement whose only check is one R1 sends to Verification sends the draft back once with `--recheck`, the same way a missing **Contracts touched** line does. The `recheck` part of `plugins/factory/prompts/spec.md` names all four items and says "with all four". Proved by an acceptance check on both skills and the prompt part. `tests/test_prompts.py`'s rendering of the `spec` task stays green after its expected text is updated.

R3. `guide/process.md` gains a `#### Checks only a person runs` block under `### Stage 4 — Test`, right after `#### The gate and the slow gate`. It states the rule in prose and asks nothing. `defaults/SDLC.md` gains the same heading at the same path, holding one `<…>` prompt. The prompt asks what can't run unattended here (paid runs, deploys, manual QA), each with who runs it. Proved by two tests:
- `test_every_prompt_sits_in_a_guide_slot` (already in `tests/test_defaults.py`), which still passes.
- A new test, `test_the_process_guide_has_a_slot_for_checks_only_a_person_runs`, which fails if the key `## Running the stages > ### Stage 4 — Test > #### Checks only a person runs` is missing from either file's `doc_units()`.

R4. `.sdlc/SDLC.md` answers that slot for this repo. `sdlc.py run-cases` (the skills' cases) is a paid model call and the person's, never a requirement. So are ship's behaviour check and UI passes when they run at the person's prompt. Proved by `test_this_repos_answers_are_guide_keys` and `test_this_repos_answers_restate_no_guide_block`, which fail on a stray or restated block.

R5. `.sdlc/setup.json` is rewritten by `scripts/sdlc.py record` from this change's checkout. `sdlc.py drift` then reports nothing, and the gate fails while it reports anything (the existing drift check in `./check.sh`).

R6. Core `skills/spec/SKILL.md` Step 3's **Requirements** bullet gets the same line as R1. A requirement names a check that runs with no person present, and what only a person can run goes in Verification, as the process doc's *Checks only a person runs* lists. `templates/spec.md`'s `>` note says the same in one sentence. The `tests/test_defaults.py` shape tests stay green, and an acceptance check greps both files.

**Round 1 asks instead of escalating**

R7. `plugins/factory/agents/builder.md` covers a Tier 2 requirement that no test the repo can run could show, found while building the round the builder was started for (its `build` task, not a rework or fix). The builder raises a blocking decision whose first option is `move R<n> to Verification` and whose second is `keep R<n>`. It stops where the tree still works. It writes no `- UNTESTABLE:` line for that requirement. A Tier 1 change, or any later round, keeps today's `- UNTESTABLE: R<n>: <why>` line. Proved by an acceptance check on the new paragraph and its example.

R8. `factory.py` gains `MOVE_ANSWER_RE` (`^move (R\d+) to verification\b`, case-insensitive) and `move_answers(ledger)`. The function returns each blocking ledger line ticked with the person's `→ decided:` answer matching it. Lines decided by autopilot, open lines, defaults and superseded lines are never returned. A test, `test_only_the_persons_answer_moves_a_requirement`, fails if any of those is returned.

R9. `verdicts` (`run_state.loop_state()`) names a new step, `move`, for a Tier 2 change with no decision, no pending blocking line, and a `move_answers()` line whose requirement still stands unmoved in `spec.md`'s `## Requirements`. It comes before every build, gate and review step, and its `moving` field names the decision and the requirement. Three things carry the step:
- `move` is added to `STEPS` and `PAUSES` in `factory.py`.
- `PAUSES` is also updated in its copy in `scripts/factory_records.py`, pinned by `tests/test_modules.py`.
- The factory README's states table gets a `move` row.

Proved by `test_a_decided_move_names_the_move_step` in `tests/test_factory_loop.py`, plus the existing copy pin.

R10. `verdicts` stops with way `rerun` in two cases. The first is a `move_answers()` line whose requirement `spec.md`'s `## Requirements` doesn't hold, neither unmoved nor moved. The second is one that the spec holds twice. The problem names the decision and says to edit `spec.md` by hand, then rerun. Proved by `test_a_move_the_spec_cannot_place_stops`.

R11. `factory.py move <NNN>` is refused unless `verdicts` names `move`. When allowed, it edits `spec.md` exactly as the Design's *The edit* says, writing with `encoding="utf-8"` and `newline="\n"`, and changes nothing else in the file. A second run after the move is refused, because `verdicts` no longer names `move`, and writes nothing. Proved by `test_move_edits_the_spec_exactly`, which compares a fixture spec byte for byte before and after, including a requirement whose text runs over continuation lines.

R12. `move` writes nothing and refuses in three cases: the line was decided by autopilot, the change is Tier 1, or `spec.md` has no `## Verification` heading. Proved by `test_move_refuses_and_writes_nothing`.

R13. `factory.py agent --task decided` is refused while `verdicts` names `move`, as it already is for `upgrade`. So the builder is resumed only once the spec says what it builds to. Proved by `test_decided_waits_for_the_move`.

R14. `plugins/factory/skills/build/SKILL.md` changes in three ways:
- The `decide` step says that for a `move R<n> to Verification` answer, the supervisor records it, runs no `decided` yet, and goes back to `verdicts`.
- A new `move` step runs `factory.py move <NNN>`, then `agent <NNN> --task decided --decision <D>`. A refusal is a stop, reported.
- Step 1's list of the files the run writes names `spec.md`, edited by `move` on your answer.

The skill's `allowed-tools` gains `'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py move *)'`. Proved by `tests/test_skills.py`, which fails on a command without a rule or a rule nothing runs, plus an acceptance check on the step.

R15. Autopilot never answers a move. `autopilot_answer()` refuses a blocking line whose first option matches `MOVE_ANSWER_RE`, with the reason `AUTOPILOT_MOVES` ("moving a requirement to Verification is the person's"). `autopilot.py`'s `build_step()` holds a `move` step with that same reason. Proved by `test_autopilot_never_moves_a_requirement`.

R16. `run_state.early_stop()` ignores a `- UNTESTABLE:` line whose requirement `spec.md` shows as moved. A builder that also writes one doesn't escalate a run the person already settled. Proved by `test_an_untestable_line_for_a_moved_requirement_stops_nothing`.

R17. Today's handling stands for every other `- UNTESTABLE:` line: a later round's line, a Tier 1's, or one for a requirement that wasn't moved. The run still goes to the approver, `exhausted`, to ESCALATE. `test_an_untestable_requirement_escalates_after_its_round` and `test_an_empty_untestable_answer_is_no_requirement` pass unchanged.

R18. `plugins/factory/README.md` describes the round-1 decision and `move` in three places: the **Stop early** bullet, the states table (R9) and *Decisions that are yours*. No sentence there still says that every untestable requirement escalates. Proved by an acceptance check that greps for `move R<n> to Verification` and for the `move` row.

## Design

**Writing the spec: a rule the writer follows, a host's list it reads (R1–R6).** The rule is prose in three places a spec is written from: the factory's spec-writer, the factory skills' draft check, and core `/sdlc:spec` with its template note. The rule is general: a requirement names a check that runs unattended. Which checks can't run unattended is the host's own answer, in its process doc's new *Checks only a person runs* block, so the plugin hard-codes no list. The draft check is the supervisor's judgment, like the three checks it already makes, and goes back once through the existing `--recheck`. `vet` gets nothing.

The guide's block is the general rule, written as a statement. The prompt lives in `defaults/SDLC.md`. This repo's answer lives in `.sdlc/SDLC.md`. A host sees the new block as `added` at its next setup through `drift`, and fills it or leaves the guide's text in force.

**Round 1: the builder asks (R7).** The builder already raises blocking decisions, and `verdicts` already names `decide` before any gate or review while one is pending (`loop_state()`'s `elif out["pending"]` comes before the build and gate branches). A decision raised in round 1 therefore pauses the run before it spends a gate or a review round. The intent wants the question before the run spends anything, which is why the builder raises it rather than the script (see Alternatives rejected).

The decision's shape is fixed in `builder.md`:

```
- DECISION: [blocking] Move R3 to Verification? No test the repo can run shows <why>. Recommend move R3 to Verification.
  - OPTION: move R3 to Verification — the person checks it at ship; the factory builds the rest
  - OPTION: keep R3 — the run goes on, and ends ESCALATE on it
  - WHY: <why no test can show it>
```

**The answer reaches the spec through the script (R8–R14).** The person answers in the build skill's `decide` dialog, and the supervisor writes `→ decided: move R3 to Verification` into `decisions.md`. That answer is the person's yes. `move_answers()` reads it the way `upgrade_answer()` reads `upgrade to Tier 2`: blocking, ticked, `decided_by == "person"`. `verdicts` then names `move`, and the supervisor runs `factory.py move`. That command makes one mechanical edit, with no model involved. Then the supervisor resumes the builder with `decided`. No agent ever writes `spec.md`.

*Finding the requirement.* The item for `R<n>` in `## Requirements` is the line whose first token is `R<n>.`. Before that token there may be a list marker (`\d+\.`, `-` or `*`) and `**`. The item runs on over the lines after it until a blank line, a line that starts another item (list marker or `R\d+\.`), or a heading. An item whose text starts `Moved to Verification by D` is moved. Moved or unmoved, exactly one item must match, or R10's stop applies.

*The edit.* The item is replaced in place by its own prefix (marker and `R<n>.`) followed by ` Moved to Verification by D<k>: the person checks it, not the factory.` Numbering is kept, so `R<n>` in `plan.md` and in test names still points at the same thing. One line is added at the end of the `## Verification` section, before the next `## ` heading or the end of the file, after a blank line:

`- R<n> (moved by D<k>), the person's to check: <the item's original text, its lines joined by single spaces, its prefix dropped>`

The record of the move is the spec itself. "Moved" is read from the spec, so `move` writes no record file, and a rerun finds nothing left to do. `verdicts` already reads `spec.md` (the `written` field on an upgraded run), and `decisions.md` through `read_ledger()`. It reads no new state file.

**Later rounds and Tier 1 (R16, R17).** Two cases differ from today. A builder that writes `- UNTESTABLE: R3` beside or after its move decision is ignored for R3 once the spec shows R3 moved. Anything else is today's path: `early_stop()` reads the line once its round is reviewed, and the run goes to the approver `exhausted`.

Tier 1 has no numbered requirements to move. Its builder writes `- UNTESTABLE:` as now, and `move` refuses it.

**Autopilot (R15).** Autopilot answers a blocking line with its first option. Without R15 it would take `move R<n> to Verification` and weaken an approved spec on its own. `autopilot_answer()` refuses that answer, the same way it refuses `upgrade to Tier 2`. The change then holds for the person. `build_step()` also holds a `move` step, in case one ever appears with no person's answer behind it. `move` itself refuses a line decided by autopilot (R12).

**Reused, not re-derived:** `read_ledger()`, `upgrade_answer()`'s shape, `loop_state()`'s step order and its `upgrade` refusal in `agent` (the `state["next"] in ("upgrade", "spec")` check), `--recheck`, `doc_units()`, `sdlc.py record`.

## Contracts touched

- **No agent edits an approved spec; only the builder and resolver edit, and no agent commits** (AGENTS.md, *The factory*). The edit is made by `factory.py move`, a script, only on a line decided by the person, with fixed text. No model writes `spec.md` after the person's yes. Nothing is committed.
- **Writes before a WAIT** (AGENTS.md lists six). `move` runs after the build skill's WAIT has approved the run, and only on the person's answer in the `decide` dialog. It is not a seventh write before a WAIT. Step 1's file list names it (R14), so what the run's yes approves includes that it may happen.
- **A skill's WAIT step** (`.sdlc/SDLC.md`, *Always Tier 2*). The build WAIT's question is unchanged. Only its "files the run will write" list grows by one line. The `decide` dialog is not a WAIT and stays one `AskUserQuestion`.
- **Narrow `allowed-tools`** (`tests/test_skills.py`). The new command gets one exact `Bash(...)` rule, and the bash block holds a plain `&&` chain.
- **The factory never imports `sdlc.py`; core's copies of a run's records live in `factory_records.py`, pinned** (`tests/test_modules.py`). `PAUSES` gains `move` in both files in the same change. `STEPS` and the README table bound every step, and the table gets the row.
- **`verdicts` decides from the rounds alone and reads no state file but `runs/mended` and the vouched `runs/parked.md`.** The `move` step reads `spec.md` and `decisions.md`. Both are the change's artifacts, which `loop_state()` already reads, not run state. No new state file is added.
- **Autopilot never upgrades a change, and its calls are always its own** (AGENTS.md, *The factory*). R15 adds a move to what autopilot leaves to the person. `--by autopilot` gains no new command.
- **This repo's process docs hold only its answers; the guide asks nothing; every prompt sits in a guide slot** (`tests/test_defaults.py`). The guide's block is a statement, the prompt is in `defaults/`, and `.sdlc/SDLC.md` holds only this repo's answer.
- **A change that edits `defaults/` or `guide/` runs `sdlc.py record`** (R5), so `drift` stays clean.
- **One shape for the shipped docs** (`tests/test_defaults.py`). The new prompt sits inside a `####` section, and `templates/spec.md`'s note stays a `>` note.
- **`[review] irreversible` (`defaults/`, `templates/`).** This change touches both, so it ships with a `How to recover:` line: *Revert the commit and rerun `sdlc.py record`. A host that already took the new process-doc block keeps it as its own text, which no reader requires; its next setup reports it as the host's and proposes nothing.*
- **`breaking` in `drift`.** No config key is renamed or dropped, and the script reads no new template heading. `TEMPLATE_READS` and `RETIRED_KEYS` are unchanged. The new block is additive.
- **The scripts run on Windows.** `move` writes with `encoding="utf-8"` and `newline="\n"`, and shows paths with `as_posix()`.
- **Nothing about a project.** The intent's host story is not named anywhere in the diff. Test fixtures use neutral requirements.

## Alternatives rejected

- **The script raises the decision when it sees `- UNTESTABLE:` in round 1.** The script reads that line only once its round is reviewed (`early_stop()`), so a full gate and review round would be spent first. The script would also have to write a ledger line no agent raised, a new kind of author in `decisions.md`. The builder already has the blocking-decision path, and it pauses before the gate.
- **Re-drafting the spec with the spec-writer and asking the build WAIT again, as an upgrade does.** The person would see the whole new spec, but it costs a model run and a second full approval to move one line, and the draft could change text the person didn't ask about. A fixed mechanical edit shows exactly what the answer meant, and keeps a model from touching the approved prose. This is the trade-off left open below.
- **The supervisor edits `spec.md` with `Edit` behind its own question.** The supervisor is a model following prose. Its edit is a model's edit, and a second write question in the build skill blurs its one WAIT.
- **Leaving `spec.md` alone and letting the ledger line stand for the move.** The test reviewer and the approver read the spec's requirements, so they would still ask for a test for R<n>. The intent asks for the answer to reach the spec.
- **A keyword refusal in `vet`, or a built-in list of things that can't run.** The intent's constraints rule both out. What can't run unattended is the host's answer.
- **Covering a Tier 1's Approach in the draft check.** The factory never drafts an Approach (`/sdlc:intent` does, with the person), so there is no draft to check. A Tier 1's untestable line still escalates, and its fix is the existing `upgrade to Tier 2`.

## Verification

```bash
./check.sh
```

Healthy output: ruff and the format check clean, pytest all passed with no failures or errors (the new tests named in R3, R8–R13, R15 and R16 among them), and `claude plugin validate --strict` passing. The drift check inside the gate reports nothing (R5).

```bash
uv run --group dev pytest -q tests/test_factory_loop.py tests/test_defaults.py tests/test_skills.py tests/test_modules.py tests/test_prompts.py tests/test_autopilot.py
```

These are the files this change touches, all passing.

```bash
uv run --quiet --script scripts/sdlc.py drift
```

Healthy output: nothing to refresh and nothing breaking.

`/sdlc:ship` reruns this change's `checks.md` (R1, R2, R6, R7, R14, R18), and each section exits 0.

Nothing here is paid or manual. No requirement rests on `run-cases`. The person may choose to watch one factory build that raises a move decision, but no requirement depends on it.

