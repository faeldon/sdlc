---
id: 465
slug: escalate-carries-only-choices
kind: spec
created: 2026-12-19
updated: 2026-12-19
---

# 465 — An approver's ESCALATE carries only choices: information moves to the landing's yes, and each actionable look shows its risk and offers what to do · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

These facts were checked in the code. They shape the requirements.

- The approver writes looks as `- ESCALATED: look: <target> — <why>` lines. Both `escalation_reasons()` (`factory.py`) and its copy `reasons()` (`scripts/factory_records.py`) read them. `cmd_decisions()` files each one as `(approver round <R>, look)`, and `reconsider_look()` files the `## Reconsider the approach` section as one more look.
- `/sdlc-factory:decide` answers a look with `seen` or with words of the person's own.
- Today autopilot answers every look `seen` (`autopilot_answer()`, `LOOK_SEEN`). It lands an ESCALATE unless the approver asks to reconsider the approach or gives a `gate` reason (`hold_causes()`).
- A `- CONFIRM:` default is ticked by the landing's `_dispose()` (`landing.py`) on the person's or autopilot's yes.
- The landing holds undone notes in the change's `entries.md`, and close files them into the register.
- A patch round (456) builds the answers that `unbuilt_answers()` returns, and only those.
- `LEDGER_RE`'s four kinds stay as they are. This change adds no ledger kind.

R1. `factory.py` reads each `- SHOWN: <what> — <why it is worth seeing>` line of the current `decision.md` (`shown_items()`), and never an archived `decision-<n>.md`. It reads them in order, each once, on a READY or an ESCALATE. It reads them at any indent, unwrapped from one pair of backticks (`unwrapped()`), with lines indented deeper under one joined to it with single spaces (`question_lines()`). A SHOWN line is never a `gate` or `look` reason and never a ledger line. `test_shown_lines_read_in_every_shape` (tests/test_factory_decisions.py) fails if a shape is missed, an archive's line is read, or `decisions` files one.

R2. A READY whose `decision.md` holds SHOWN lines stays in Ready. `needs_of()` adds nothing for them, and `column()` gives `ready`, in `status` and on the board alike. `test_a_ready_with_shown_notes_is_ready` (tests/test_board.py) fails if the change is under Needs you.

R3. The landing shows SHOWN lines, and its yes records them as seen:
- `land_parts()` gives each change's `shown`.
- `land_shown()` lists them under `Shown at landing:`.
- `land_question()` adds the clause `its approver's notes seen as shown`, only when some change in the batch has one.
- `land_signals()` adds a `shown` signal (`notes to see at landing: <n>`). A batch holding one therefore never passes itself under `--by auto`.
- `land_message()` writes a `Shown at landing:` paragraph from `decision.md`'s lines. A rerun's message is the same, and the commit's `Sdlc-Landed: by=` line says whose yes covered them.

`test_shown_notes_are_asked_shown_and_committed` and `test_a_shown_note_keeps_the_batch_from_passing_itself` (tests/test_land.py) fail if any of these parts is missing.

R4. Information is no reason to escalate. An ESCALATE whose only reasons are SHOWN lines is `NO_REASON` (`run_state.unreasoned()`), and the approver mends it once under the `no-reason` cause. `prompts/mend.md`'s `reason` part says that a `- SHOWN:` line goes on a READY. `test_an_escalate_of_shown_notes_alone_is_no_reason` (tests/test_factory_decisions.py) fails otherwise.

R5. Each actionable look carries its risk. The risk is the line indented under the `- ESCALATED: look:` line, `- RISK: <critical|high|medium|low>: <what breaks if it is wrong>`:
- The word may be in any case. Backticks are unwrapped. Deeper lines are joined.
- `decisions` files the risk as an indented `  - RISK:` line under the look's ledger line. `read_ledger()` gives each line `risk`, either `{"severity", "breaks"}` or None.
- A current look on an ESCALATE with no readable risk is a `no-reason` mend stop. The problem text gives the exact form, so the mend can fix it in one try.

`test_a_look_risk_reads_in_every_shape` and `test_a_look_without_its_risk_is_mended` (tests/test_factory_decisions.py) fail otherwise.

R6. `factory.py ask` gives each open `look` item two more fields:
- `risk`: the line's risk, or null for a look filed before risk lines.
- `choices`: three fixed choices, each with what it records. `accept as built` records `accepted as built`. `file it` records `file as seed: <title>` or `file as bug: <severity>: <path>[, <path>…]: <title>`. `fix it` records `fix: <words>`.

`seen` is offered no more. `test_ask_gives_each_look_its_risk_and_choices` (tests/test_factory_decisions.py) fails otherwise.

R7. The landing files what the person asked to file. At the landing's yes (`--by person` or `--by autopilot`), `_dispose()` holds each look line that the person answered `file as …` in the change's `entries.md`, current or not, and never in the register:
- A seed is held as an `[idea]` entry.
- A bug is held as a `[bug]` entry with `Severity:` and `Paths:`.
- A bug whose severity isn't a word of the process doc's Bugs section, or which names no paths, is held as a seed that says why. It is never refused and never lost.
- A filing that doesn't read as either form is held as a seed titled by the look's target.
- Each look is held once, found again on a rerun by its change and `D<n>`. Its id comes from the same `next-entry` call as the undone notes.
- `land_parts()` lists the filings as `filed`. `land_shown()` puts them under `Looks filed:`, the question words a clause for them, and the commit's `Carried forward:` names each filing with its entry id.

`test_a_look_answered_file_is_held_for_close_once` and `test_a_bad_bug_answer_is_held_as_a_seed_saying_why` (tests/test_land.py) fail otherwise.

R8. A current look answered `fix: <words>` is an answer the build doesn't follow yet. `unbuilt_answers()` treats it as `changed` until a `done` patch round's report holds `- BUILT: D<n>`. Until then, `ask --answered` says `rebuild`, `patch_offer()` offers the patch round on the ESCALATE, and core's copy, `factory_records.unbuilt()`, gives `build answers D<n>`. A look answered `accepted as built`, a filing, `seen`, or words from before this change is never unbuilt. A look made history by a restart is never unbuilt either. `test_a_look_answered_fix_is_built_by_a_patch_round` (tests/test_factory_decisions.py) and `test_unbuilt_copies_agree_on_a_look_fix` (tests/test_modules.py) fail otherwise.

R9. A `## Reconsider the approach` section becomes a restart's choice, never a look:
- `decisions` files it as `(approver round <R>, blocking): reconsider the approach — <its first sentence>`, with two options: `restart` first, then `keep as built`.
- The line is current only while it names the newest round and the current decision holds the section, as a look line is today. A restart therefore leaves it as history, never pending.
- It is never an unbuilt answer.
- When answered anything but `keep as built`, `ask --answered` gives `next: restart` and `then: /sdlc-factory:build NNN`. Then `needs_of()` gives `restart it: /sdlc-factory:build NNN`, and `patch_offer()` offers no patch round.
- When answered `keep as built`, it needs nothing more, and a patch round may be offered for other answers.
- A reconsider look line from before this change, answered `seen`, still clears the section.

`test_reconsider_is_filed_as_a_restart_choice`, `test_an_old_reconsider_line_is_history_after_a_restart` (tests/test_factory_decisions.py) and `test_a_reconsider_look_from_before_still_clears` (tests/test_board.py) fail otherwise.

R10. The approver may write `- PERSON: <step>` lines in the current `decision.md`. `person_steps()` reads them after the builder's steps, each step once by its text, with a `[before build]` mark dropped. The landing shows them under `Person's steps`, its `person` signal fires, and autopilot holds the change as it does for a builder's step. `person_lines()`, and so the before-build raises, never read `decision.md`. `test_an_approvers_person_step_is_a_landing_step` (tests/test_land.py) fails otherwise.

R11. `needs_of()` asks the person to decide each open current look: `decide D<n>`, no longer `acknowledge D<n>`. `decide_step()` and the board's `next_action()` therefore name `/sdlc-factory:decide NNN` for it through the same `decide ` path as a blocking line. `test_an_open_look_needs_a_decision` (tests/test_board.py) fails otherwise.

R12. Autopilot never answers a look and never lands a change with an open one:
- `autopilot_answer()` refuses a look (`AUTOPILOT_LOOKS`).
- `hold_causes()` holds a change with an open current look (`a look only the person answers: D<n>`) before `finish()` answers anything.
- `autopilot_answer()` also refuses the reconsider line (R9).
- A change it lands with SHOWN lines carries `Sdlc-Landed: by=autopilot`, and the `shown` signal counts in its change risk.

`test_autopilot_holds_an_open_look_and_never_answers_one` and `test_autopilot_lands_shown_notes_as_its_own` (tests/test_autopilot.py) fail otherwise.

R13. Old ledgers still read. A look line answered `seen`, or answered with other words, in a ledger written before this change is still cleared by `reading()` and `read_ledger()`. `autonomy_counts()` counts look marks as follows:
- Old answers: `seen` and `checked`.
- New answers: `accepted`, `filed` and `fixed`.
- Lines answered by autopilot: `autopilot`.

`asked` sums every mark but `open` and `autopilot`. `test_look_marks_old_and_new_are_counted` (tests/test_retro.py) fails otherwise.

R14. Core's copies of `SHOWN_RE`, `RISK_RE`, the look answer forms, the reconsider line's currency and `reasons()` are the factory's. A test pins each copy in `factory_records.py`. `test_modules.py`'s copy tests fail if one differs.

R15. `plugins/factory/agents/approver.md` gives the new rule:
- A look that only informs goes on a READY as a `- SHOWN:` line and never makes it ESCALATE.
- An open finding of any severity is never a SHOWN line.
- Each look carries its `- RISK:` line.
- A person-only check is a `- PERSON:` line.
- `## Reconsider the approach` asks for a restart.
- What escalates today still escalates.

`checks.md` section `## The approver's prompt gives the new rule` fails without it.

R16. `plugins/factory/skills/decide/SKILL.md` asks a look with its risk and its three choices, and offers no `seen`. It asks the reconsider line as `restart` or `keep as built`, showing the whole section, and names `restart` among the `next` values. `checks.md` section `## Decide offers choices, never seen` fails without it.

R17. Four documents state the new rule:
- `plugins/factory/skills/land/SKILL.md` says what `Shown at landing:` and `Looks filed:` are.
- `docs/REFERENCE.md` says the same, plus `decide D<n>` for a look, the reconsider restart and the retrospective's new look marks.
- `plugins/factory/README.md` describes decide and autopilot's answers.
- Its `[autopilot.debt_weights] look` comment says no call of autopilot's carries the weight any more.

Updating the existing prompt pins in `tests/test_skills.py` is part of this. `checks.md` section `## The docs say what a look and a shown note are` fails without it.

## Design

**What the approver writes, by kind.** `decision.md` gains two line shapes, and the look's meaning narrows:

- `- SHOWN: <what> — <why>`, on either decision: information for the landing. It needs no answer and has no ledger line. `decision.md` itself is its record until the landing's commit says it was seen.
- `- ESCALATED: look: <target> — <why>` with `  - RISK: <severity>: <what breaks if it is wrong>` under it: an actionable look. The kinds that must escalate are unchanged: an open Critical or High finding, a disagreement, a departure from the spec, a requirement with no test or check, a destructive operation, a secret, or a published interface the person hasn't approved. The approver may escalate any other actionable item the same way, such as an open Medium finding. The severity words are fixed at `critical`, `high`, `medium` and `low`: the finding's own word where it is one of these, else the approver's judgement.
- `- PERSON: <step>`: a check only the person runs, which the builder's reports didn't name.
- `## Reconsider the approach`: unchanged in `decision.md`, filed now as a blocking line whose options are a restart or keeping the build.

**Reading.** `factory.py` gets `shown_items()`, `look_risk()` (read straight after each reason line in `escalation_reasons()`), and the reconsider line's currency, which generalises `look_current()` to approver-sourced lines. `escalation_reasons()` and its copy `reasons()` give the reconsider section as kind `reconsider` rather than `look`. `look_current()` and `reading()` accept a legacy look line for it, so old ledgers read (R13). `run_state.unreasoned()` adds two problems on an ESCALATE: SHOWN lines alone, and a current look with no risk. Both stay under the `no-reason` mend, so `MEND_CAUSE_NAMES` is unchanged.

**Filing.** `cmd_decisions()` keeps filing looks once a round, now with their `RISK` sub-line. It files the reconsider section as a blocking line with fixed `- OPTION:` lines, where the `- WHY:` line points to the section in `decision.md`. A look's answer is one of these:

- `accepted as built` (`LOOK_ACCEPTED`)
- `file as seed: <title>` or `file as bug: <severity>: <paths>: <title>` (`LOOK_FILE_RE`)
- `fix: <words>` (`LOOK_FIX_RE`)

decide's Step 3 `Edit` writes these, as it writes every answer today. Any other answer reads as accepted, the way a legacy `seen` or a person's own words do.

**Deciding.** `cmd_ask()` adds `risk` and `choices` to look items, and `restart` to `next`. The decide skill's three look answers fit `AskUserQuestion`'s two to four. `file it` and `fix it` then ask for their words as text, before the WAIT, as `change it` does today.

**Building a fix.** `unbuilt_answers()` and `factory_records.unbuilt()` include a current look answered `fix:`. The patch round (456) then builds it from the look's text and the person's words through `patch_offer()`'s `answers`, with no new step. `patch_offer()`'s ESCALATE check counts the reconsider line as answered only when it says `keep as built`.

**Landing.** `land_parts()` gains `shown` and `filed`, and `land_shown()`, `land_question()` and `land_message()` print them. `land_signals()` adds the `shown` signal. `_dispose()` holds the filings in `entries.md` beside the undone notes. Close files them inside the `Close` commit, as it files every held entry. `escalation_lines()` shows each look by its answer.

**Core.** `needs_of()` changes `acknowledge D<n>` to `decide D<n>` and adds `restart it: …`. `answered()` and `column()` are untouched: they read `needs_of()`. `decide_step()` drops its `acknowledge ` prefix. The board's `next_action()` already handles `decide `, so its `acknowledge` branch goes.

**Autopilot.** `hold_causes()` holds an open current look, and `autopilot_answer()` refuses one. SHOWN lines reach autopilot's landing as a signal it may land, weighed in change risk. `[autopilot.debt_weights] look` stays readable but unused.

**Edge cases.**
- A restart archives `decision.md`. The old look and reconsider lines then become history: never pending, never unbuilt.
- A look answered `file as …` and then restarted is still held at the landing (R7). The person asked for the filing, and a later run doesn't cancel it.
- A change at `stage: test` when this lands has a `decision.md` with no RISK lines. Its looks still read, with risk null, and nothing reruns `verdicts` on it.
- A READY carrying a look line: unchanged, an existing edge this change doesn't touch.

**Boundaries.**
- *Always:* every look is answered by the person alone. Every filing goes through `entries.md` and close. Every old ledger still reads.
- *Asks first:* nothing new. decide's one WAIT and the landing's one question cover every write.
- *Never:* an automatic tick of a look or a SHOWN note under `--by auto`, a register edit on the change's branch, a new ledger kind, a new mend cause, or a change to what escalates for a risk.

## Contracts touched

- **Core reads a factory run only through `factory_records.py`'s pinned copies.** The new regexes, the look answer forms, the reconsider currency, `reasons()`, `reading()`, `unbuilt()` and `autonomy_counts()` change in both places, and `tests/test_modules.py` pins each (R14). `LEDGER_RE` itself is unchanged.
- **`needs_of()` is the one rule for the board and `status`.** The look and reconsider needs change only there (R11, R9).
- **Only the person's answer approves, and autopilot's calls are its own.** decide records only answers the person chose or typed. Autopilot answers no look at all (stricter than today), and its landing of SHOWN notes is marked `Sdlc-Landed: by=autopilot`, never `person`. `Sdlc-Landed` keeps its three values.
- **Writes before a WAIT.** None is added: decide edits only after its WAIT, and `_dispose()` writes only after the landing's yes.
- **Every writing skill has one WAIT, asked in a dialog with a preview.** decide's WAIT and its preview of each answer are unchanged. The landing's preview is `land-check`'s `shown`, which now holds the SHOWN notes and the filings, so the yes approves what it shows.
- **The register is committed only by `inbox-commit` and close.** Filings are held in the change's `entries.md` and filed by close in its `Close` commit (R7).
- **`[review] sensitive`.** This repo lists `plugins/factory/scripts/landing.py` and `autopilot.py` as sensitive, so the change gets the deep review. Its approver may not CONFIRM a default (`no_confirm_why()`), and autopilot holds it as code its own run runs.
- **Agents that judge have no Write.** The approver's tools are unchanged; it only writes more line shapes into its reply.
- **A reader of what an agent writes, built for one shape** (`.sdlc/REVIEW.md`). SHOWN, RISK and PERSON are each read with backticks unwrapped, at any indent and across continuation lines, with tests in several shapes (R1, R5). The one refusal, a look with no risk, words its fix.
- **A state an off-path end leaves that no step clears** (`.sdlc/REVIEW.md`). A restart, a patch round and a drop each leave the new lines cleared or history (R8, R9, R12).

No policy invariant has to change.

## Alternatives rejected

- **A `shown` ledger kind ticked at the landing**, the way a CONFIRM default is ticked. This adds a fifth kind to `LEDGER_RE` in two pinned copies, and every ledger reader would have to pass it over: decide's items, `needs_of()`, the retrospective, `patch_offer()`, `escalation_lines()`. A reader from before the change would also call the open line garbled. `decision.md` is already committed with the change, and the commit's `Shown at landing:` paragraph with its `Sdlc-Landed: by=` line records the yes, so the ledger line adds nothing.
- **Filing from decide at once.** decide has only `Edit` and the read-only `ask`. An immediate filing would need a register commit on the base branch from decide's session, and its id from `next-entry`, both new permissions. The landing already holds dispositions in `entries.md` for close, and its question shows the filing once more before anything is written.
- **"Fix it" as a restart.** A restart archives the decision and reruns every round from the spec, which is far more than one look's fix. The patch round (456) exists to build a person's answer on the change's branch without touching the decision, so a look's fix reuses it. The restart stays the reconsider section's answer.
- **The subtraction: removing looks altogether**, with every approver reason becoming a SHOWN note or a blocking `- DECISION:` line. A blocking line is a question whose answer the build must follow, so `accept as built` would read as an unbuilt answer. The risk kinds the intent keeps (an open Critical or High finding, a secret, a destructive operation, an unapproved interface) need a person's choice before landing, which a SHOWN note can't force.
- **Reading a look with no risk leniently** (risk "not given") instead of mending it. The Outcome asks every actionable look to say what breaks and how badly. A fix that takes one try with a worded refusal costs one mend, and the leniency would let a look reach the person without its risk.
- **Offering the reconsider section the same three choices as a look.** Neither filing it nor fixing it answers "the approach should change". Its real answer was a restart both times, so it gets `restart` and `keep as built`.
- **Autopilot answering an actionable look `accepted as built`**, today's `seen` under a new name. The intent rules this out: an actionable look is the person's choice.
- **Using the reviewers' own severity words for RISK.** They differ by reviewer (code: Critical and Required; security: Critical, High, Medium, Low and Info). One fixed set of four reads the same on every look, and the finding's own word is used when it is one of them.

## Verification

- `./check.sh`, from the change's worktree. Healthy output: ruff and `ruff format --check` clean, pytest passing with a non-zero test count and no failures, and `claude plugin validate --strict` passing.
- `uv run --group dev pytest -q -n auto --dist worksteal tests/test_factory_decisions.py tests/test_land.py tests/test_autopilot.py tests/test_board.py tests/test_modules.py tests/test_retro.py tests/test_skills.py`. Healthy output: every named requirement test (R1 to R14) is collected and passes.
- `uv run --quiet --script plugins/factory/scripts/factory.py accept NNN`, or `sdlc.py accept NNN` by hand. Healthy output: each `checks.md` section (R15 to R17) exits 0.
- `sdlc.py drift` reports nothing: neither `defaults/` nor `guide/` changes.
- **The person's, never a requirement's check:**
  - A real factory run on a small Tier 2 change, which is paid. Read the approver's `decision.md` for SHOWN and RISK lines, then answer a look in `/sdlc-factory:decide` and see its three choices and its risk.
  - Land a READY with a SHOWN note and see it under `Shown at landing:` in the question's preview and in the commit.
  - Run ship's behaviour check, and `sdlc.py run-cases` if `[cases]` puts any case in scope (the process doc's *Checks only a person runs*).

