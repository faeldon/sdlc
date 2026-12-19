All of change 465 (R1–R17) is built and left uncommitted. I reran every command the report cites, this time without pipes, and all of them passed: the full gate (7,128 passed, 69 skipped, lint, format and plugin validation clean), the named tests and the three acceptance checks. `HEAD` is unchanged, I never edited the register, and `git status` shows the change folder `.sdlc/work/465-…/` as untracked.

## What was built

1. **Reading the approver's new lines (R1, R4, R5, R14):**
   - `- SHOWN:` lines are read from the current `decision.md` only.
   - Each look reads its indented `- RISK:` line: any case, backticks unwrapped, deeper lines joined. `decisions` files it under the look's ledger line, and `read_ledger()` gives each line a `risk`.
   - An ESCALATE whose only reasons are SHOWN lines counts as having no reason, and the approver is asked again once.
   - A look with no risk the script reads is a `no-reason` mend. A new `risk` part of `mend.md` tells the approver the exact line to add.
   - Core has its own copies of these readers in `factory_records.py`, and `test_modules.py` checks they match the factory's.
2. **The reconsider section becomes a restart choice (R9):** it is filed as `(approver round R, blocking): reconsider the approach — …` with two options, `restart` and `keep as built`.
   - It only counts while it names the newest round, it is never an unbuilt answer, and a restart turns it into history.
   - Answered `restart`, `ask` says `next: restart`, `status` and the board say `restart it: /sdlc-factory:build NNN`, and no patch round is offered.
   - An old reconsider look answered `seen` still clears it.
3. **Asking a look (R6, R11):** `ask` gives each look its `risk` and three `choices`. `needs_of()` now says `decide D<n>`, and the board's `acknowledge` branch is gone.
4. **A look's fix (R8):** a current look answered `fix: …` counts as unbuilt, in both the factory and core, until a done patch round's report has `- BUILT: D<n>`.
5. **The landing (R2, R3, R7, R10):**
   - The question and shown text carry `Shown at landing:` and `Looks filed:`, with two new question clauses and a new `shown` signal, which goes right after `person` in `SIGNAL_KINDS`.
   - Looks answered `file as …` are held in the change's `entries.md`, once per change and `D<n>`. A bad bug answer is held as a seed saying why.
   - The commit message lists the filings and the shown notes.
   - The approver's `- PERSON:` lines become landing steps.
6. **Autopilot (R12):** it refuses to answer a look or a reconsider line, holds a change with an open look, and lands SHOWN notes as its own call (`by=autopilot`).
7. **Retrospective (R13):** the look marks are now `seen`, `checked`, `accepted`, `filed`, `fixed`, `open` and `autopilot`.
8. **Prompts and docs (R15–R17):** `approver.md`, the decide and land skills, `docs/REFERENCE.md` and the factory README, including its `[autopilot.debt_weights] look` comment. `checks.md` holds the three acceptance checks.

## Tests

New tests, one or more per requirement, as listed in `plan.md`'s Tests section. Each new behaviour test failed before its code went in, for the reason I expected. In particular, `unbuilt_answers()` skipped looks before R8, and core's `shown_items` copy was missing before R1.

- **test_factory_decisions.py:** `test_shown_lines_read_in_every_shape`, `test_an_escalate_of_shown_notes_alone_is_no_reason`, `test_a_look_risk_reads_in_every_shape`, `test_a_look_without_its_risk_is_mended`, `test_ask_gives_each_look_its_risk_and_choices`, `test_reconsider_is_filed_as_a_restart_choice`, `test_an_old_reconsider_line_is_history_after_a_restart`, `test_a_look_answered_fix_is_built_by_a_patch_round`.
- **test_board.py:** `test_a_ready_with_shown_notes_is_ready`, `test_a_reconsider_look_from_before_still_clears`, `test_an_open_look_needs_a_decision`, `test_a_restart_the_person_chose_names_its_build`.
- **test_land.py:** `test_shown_notes_are_asked_shown_and_committed`, `test_a_shown_note_keeps_the_batch_from_passing_itself`, `test_a_look_answered_file_is_held_for_close_once`, `test_a_bad_bug_answer_is_held_as_a_seed_saying_why`, `test_an_approvers_person_step_is_a_landing_step`.
- **test_autopilot.py:** `test_autopilot_holds_an_open_look_and_never_answers_one`, `test_autopilot_lands_shown_notes_as_its_own`.
- **test_retro.py:** `test_look_marks_old_and_new_are_counted`.
- **test_modules.py:** `test_unbuilt_copies_agree_on_a_look_fix`, `test_look_readers_are_the_factorys`, `test_look_seen_is_the_old_decide_answer`.
- **test_prompts.py:** a new golden case, `mend-risk`. I re-recorded `mend-reason.txt` because the prompt's wording changed.

I also updated existing tests and pins to the new wording: `acknowledge D<n>` is now `decide D<n>`, a cleared look shows `D2: seen` rather than `D2: acknowledged: seen`, the decide pins in `test_skills.py` changed, and fixtures now carry RISK lines.

## Test runs

- `test_autopilot.py` and `test_land.py`: 416 passed.
- `test_prompts.py`, `test_suite_shape.py` and the retro look test: 109 passed.
- Ruff format and check: clean.
- `sdlc.py accept 465`: all three checks passed.
- The first full gate had 3 failures: a recorded prompt copy, a mend part no golden case sent, and an unused fixture. All three are fixed, and the second full gate was green.

## Changes to `plan.md`

I added an **"As built"** paragraph covering where the build departs from the plan:
- `shown_items()` lives in `landing.py` and `no_risk_text()` in `run_state.py`, because of the module-line rule.
- `is_reconsider()` also needs the text to start `reconsider the approach`, so an approver's other blocking lines aren't read as one. Core's copy is `approver_line()`.
- New helpers: `look_filings`, `look_mark`, `held_looks`, `LOOK_BUG_RE` and `LOOK_CHOICES`.
- `needs_of()` treats an unfiled reconsider section as it treats an unfiled look.
- `SIGNAL_KINDS` takes `shown` right after `person`.

## notes.md

Nothing left for later. I raised no decisions.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py tests/test_land.py
$ uv run --group dev pytest -q -p no:randomly tests/test_prompts.py tests/test_suite_shape.py tests/test_retro.py::test_look_marks_old_and_new_are_counted
$ uv run --group dev ruff format scripts plugins/factory/scripts tests && uv run --group dev ruff check scripts plugins/factory/scripts tests
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 465
$ uv run --quiet --script scripts/sdlc.py accept 465
```
