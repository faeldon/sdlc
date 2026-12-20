I built the change: `tell --clarified` and `instruct --clarified` record the supervisor's clearer wording once the person approves it, and keep the person's own words beside it. The prompts, the build skill and the docs now describe it, and the full gate passed (7435 passed, 69 skipped, ruff clean, both manifests valid). I've rerun the three test commands you named unpiped, and all three pass.

## Slices built

1. **`tell --clarified` for a direction** (R1, R3). The approved text comes from `runs/tell.md` and the person's words from `runs/tell-from.md`. It writes the `R<n>` line with `  - CLARIFIED FROM: <their words>` under it, all covered by one person's-write row. It removes both files and reports `words` and `clarified_from`; a plain `tell` reports `clarified_from: null`. It refuses a from-file that is missing, empty, over one line or the same as the approved text, and a plain `tell` while the from-file still holds words.
2. **`tell --to D<n> --clarified`** (R2). The sub-line goes last in the finding's indented lines, after any OPTION, WHY, REASON or RISK line.
3. **A clarified `tell` while a builder session runs** (R4) is read as the person's write: no stop.
4. **No ledger reader sees the sub-line** (R5). This needed a test only; no reader had to change.
5. **`instruct --clarified`** (R6). The row's `words` is the approved text and `clarified_from` holds the person's words from `.sdlc/reports/instruction-from.md`. The same refusals apply, and the command line refuses `--clarified` with `--list`, `--close`, `--hook` or `--set`.
6. **`clarified_from` in every instruction reader** (R7): both copies of `read_instructions()` and `instruction_state()`, `open_instructions()` and `sdlc.instructions()`.
7. **`status` prints `clarified from:`** under a line's words, above its how-to-check line (R8).
8. **The agents' prompts** (R9): `common.direction` and the directed parts of `review.md`, `arbitrate.md` and `approve.md` no longer say "in their own words". The four golden prompt files are regenerated.
9. **The skill, orienting and docs** (R10–R12): the build skill, `orienting.md`, `builder.md`, the factory README, REFERENCE and FEATURES, plus `checks.md` with three sections.

## Tests added, and each requirement's broken run

- R1: `test_tell_records_a_clarified_direction_with_the_persons_words`. I removed the sub-line from the direction's write; it went red on its line assertion, as did the R4 test.
- R2: `test_tell_answers_a_finding_with_a_clarified_text`. I put the sub-line straight under the ticked line instead of last; it went red on the placement assertion.
- R3: `test_tell_refuses_a_clarified_write_it_cannot_record`, 7 cases. I made a plain `tell` ignore a from-file holding words; the `left from file` case went red on `assert code == 1`.
- R4: `test_a_clarified_tell_mid_session_is_the_persons_write`. I made the person's-write row cover the text without the sub-line; the session stopped and the test went red on `assert code == 0`.
- R5: `test_a_clarified_sub_line_is_read_by_no_ledger_reader`, in `tests/test_modules.py`, through both modules. I made `sub_lines()` take an unknown indented line as an option; it went red on the with/without comparison.
- R6: `test_instruct_records_a_clarified_line_with_the_persons_words`, plus 5 new cases in `test_instruct_refuses_and_writes_nothing`. I wrote `clarified_from: None` on the row; it went red on the row assertion.
- R7: a new `INSTRUCTION_TEXTS` case, plus assertions in `test_status_lists_the_open_instructions`, `test_the_state_lists_the_persons_open_instructions` and the R6 test (`--list`). I removed the `clarified_from` check from the records copy; the pin went red on the two readers' comparison.
- R8: `test_status_shows_a_clarified_instructions_own_words`. I printed how-to-check before clarified-from; it went red on the line-order assertion.
- R9: `test_the_direction_part_names_a_clarified_line` and the four golden prompts. I put the old words back in `review.md`; the new test and `review-directed` both went red on their assertions.
- R10, R11, R12 are proved by the `checks.md` sections, so they need no broken run. All three pass through `sdlc.py accept 497`.

Every broken edit was put back with Edit, and each test was green again before I moved on.

## Existing tests I updated

- `test_no_flag_takes_the_persons_words`: its flag list gains `--clarified`.
- `test_the_forms_that_take_no_line_refuse_its_flags`: 4 new `--clarified` cases.
- `test_list_prints_open_lines_and_writes_nothing`: its key set gains `clarified_from`.

## Named runs

- The `tell` tests: 14 passed.
- `tests/test_supervisor.py`: 48 passed.
- `tests/test_status.py`: 8 passed.
- `tests/test_factory_docs.py` and `tests/test_skills.py`: 611 passed.
- `sdlc.py accept 497`: 3 of 3 passed.

My first focused run had 2 failures, and I fixed both. A rewrap had split "never edits `spec.md`" across two lines, which a pinned phrase test reads. And the skill named a bare `tell-from.md`, which the side-file test reads as a pointer to a file; it now says `runs/tell-from.md`.

## `plan.md` and `notes.md`

`plan.md` is written, and the build followed it. `notes.md` holds two unticked lines:
- `tell`'s check for a clashing `R` id searches the whole ledger, so words that name the next id followed by ` (` make the next `tell` refuse. This was already true of a direction's own text; a `CLARIFIED FROM:` line makes it a little likelier.
- One line in `builder.md` is a few characters over 100. Nothing lints Markdown width.

The `git grep` cited below found no doc still restating the old wording. The only hit for "removes both files" is the skill's new line about `tell`, which is correct.

- PERSON: in a live supervisor session with a change building, give a loose direction that points at something shown only in chat. Check that the dialog previews the exact two lines, that the record option writes the `R<n>` line with its `CLARIFIED FROM:` line under it, and that dismissing records nothing. The maintainer, at ship.

## Evidence

```
$ uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "tell" tests/test_factory_edits.py
$ uv run --group dev pytest -q -p no:randomly tests/test_supervisor.py
$ uv run --group dev pytest -q -p no:randomly tests/test_status.py
$ uv run --group dev pytest -q -p no:randomly tests/test_factory_docs.py tests/test_skills.py
$ uv run --quiet --script scripts/sdlc.py accept 497
$ ! git grep -n -e "with no words or words over" -e "in their own words:" -e "\"rank\", \"check\"}" -- README.md docs plugins/factory
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 497
```
