---
id: 479
slug: findings-never-hold-a-change
kind: plan
created: 2026-12-20
updated: 2026-12-20
---

# 479 — An informational finding never holds a change in Needs you; the landing lists it and its yes records it as seen · plan

> Written after reading `needs_of()`, `decide_step()` (`scripts/sdlc.py`), `land_parts()`,
> `land_shown()`, `land_question()`, `land_message()`, `_dispose()`, `_land_step()`,
> `train_names()` and `cmd_train()`'s `--begin` (`plugins/factory/scripts/landing.py`), and
> `read_ledger()`/`LEDGER_RE`/`DECIDED` (`factory.py`).

## Files to change

- `scripts/sdlc.py`: `needs_of()` loses its `findings` list and the closing
  `needs += findings`, and its docstring the findings clause; `decide_step()`'s `asks` loses
  `"read finding "`, its docstring "or a finding to read".
- `scripts/factory_records.py`: `reading()`'s docstring "378 R9" → "378 R7" (no code change).
- `plugins/factory/scripts/landing.py`:
  - `land_parts()`: a `findings` part, the ledger's open `finding` lines as `{id, by, text}`
    (reuses the `ledger` it already reads). `cmd_land_check()` spreads `land_parts()` into each
    batch entry already (`**land_parts(...)`), so no passthrough edit.
  - `land_shown()`: `Findings to read:` after `Shown at landing:`, before `Looks filed:`.
  - `land_question()`: `its agents' findings read as shown` after the approver's-notes clause.
  - `SEEN_AT_LANDING` (new constant) and `_see_findings(root, folder)` (new): reads the change's
    train entry through `train_names()`, as `persons_impact()` does, and ticks each open finding
    whose id the entry's `findings` names, by line, as `_dispose()` ticks an assumed default.
  - `_land_step()`: calls `_see_findings()` in the `stage == "test"` branch, after `_dispose()`,
    before `sdlc.py ship`, under `by == "person"` alone.
  - `land_message()`: `Findings seen:` paragraph after `Shown at landing:`, from the ledger's
    finding lines answered exactly `seen at landing` by the person.
  - `cmd_train()`'s `--begin`: records `findings` (open finding ids) beside `checks_sha`.
- Docs: `docs/REFERENCE.md` (`■ Needs you` list, the board's Needs-you list, *Findings*),
  `plugins/factory/README.md` (*A finding reaches you at once*),
  `plugins/factory/skills/land/SKILL.md` (land-check paragraph, Step 1, the WAIT's fullest
  form), `plugins/factory/skills/build/SKILL.md` (*Findings* paragraph).
- `.sdlc/work/479-findings-never-hold-a-change/checks.md` (new): R11's section.
- Tests:
  - `tests/test_sdlc.py`: `test_an_open_finding_is_a_need_at_build_and_test` replaced by
    `test_an_open_finding_is_never_a_need` (R1); new
    `test_decide_step_never_names_decide_for_findings_alone` (R4).
  - `tests/test_board.py`: new `test_a_finding_alone_never_holds_a_card` (R2); line 2110 edited
    (R3); `test_two_needs_keep_the_first_state_and_count_the_rest` re-fixtured so its needs hold
    no finding but still count a third need (a stopped patch round in the finding's place);
    `test_the_card_names_its_unbuilt_answers`, found by the full run, whose "decision still to
    make" was an open finding on a READY: it now asserts the finding leaves the next step
    `/sdlc-factory:build NNN builds them, then /sdlc-factory:land` (R4), since a READY has no
    other decide step.
  - `tests/test_land.py`: new `test_land_parts_lists_only_open_findings` (R5),
    `test_findings_are_listed_and_named_in_the_question` (R6),
    `test_land_by_person_ticks_only_the_findings_its_yes_saw` (R8),
    `test_the_commit_lists_the_findings_seen_at_landing` (R9).
  - `tests/test_train.py`: new `test_train_begin_records_the_findings_its_yes_saw` (R7).

## Work order

1. **Core: findings leave the column rule** (R1–R4). Tests first in `test_sdlc.py` and
   `test_board.py`, red against today's `needs_of()`; then the two edits in `sdlc.py`; then the
   board's existing tests that named `read finding` edited. Stops with the board and `status`
   right and nothing in the factory touched.
2. **The landing shows them** (R5, R6). `land_parts()`'s part, `land_shown()`'s block and
   `land_question()`'s clause, tested on `land_parts()` over a ledger and on the pure
   `land_shown()`/`land_question()`. Showing alone ticks nothing, so the tree works.
3. **`--begin` records, `land --by person` ticks, the commit lists** (R7, R8, R9). The train
   key first (its test), then `_see_findings()` and its call in `_land_step()`, then
   `land_message()`'s paragraph, each tested through a real train in a scratch repo.
4. **Docs and the acceptance check** (R11), and the unchanged guards' tests run by name (R10).

## Tests

- R1: `test_an_open_finding_is_never_a_need` (`tests/test_sdlc.py`, portable), each case's
  needs equal the same record's with `findings: []`.
- R2: `test_a_finding_alone_never_holds_a_card` (`tests/test_board.py`), READY at `test` →
  `ready`/`[]`/`approved` and `■ Ready`; `build` → `building`; ESCALATE all ticked + open finding
  → answered, Ready.
- R3: `test_an_escalation_on_answered_lines_is_ready`, line 2110 → `["read the escalation"]`.
- R4: `test_decide_step_never_names_decide_for_findings_alone` (`tests/test_sdlc.py`).
- R5: `test_land_parts_lists_only_open_findings` (`tests/test_land.py`).
- R6: `test_findings_are_listed_and_named_in_the_question`, plus the unchanged
  `test_the_landing_question_names_only_what_the_batch_holds`.
- R7: `test_train_begin_records_the_findings_its_yes_saw` (`tests/test_train.py`).
- R8: `test_land_by_person_ticks_only_the_findings_its_yes_saw` (`tests/test_land.py`).
- R9: `test_the_commit_lists_the_findings_seen_at_landing` (`tests/test_land.py`).
- R10: the named guards' tests, run unedited.
- R11: `checks.md`, `## Findings never hold a change, in the docs`.

## Rollback

`git revert` undoes it all. Outside the tree: a train state begun under this change holds a
`findings` key, which the reverted code never reads (harmless). Ledger lines already ticked
`→ decided: seen at landing` in landed changes stay ticked, which is a true record of the yes;
nothing to undo.
