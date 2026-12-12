I've addressed all six kept changes and both nits. The reworked tests pass by name (142, `tests/test_defaults.py` included), and ruff and `drift` are clean. I didn't rerun the full suite this round; the gate runs it.

## Kept changes
- **R5's verdict order (`tests/test_retro.py:3416`):** new test `test_a_change_naming_a_proposal_outranks_the_doc_and_a_drop`. Each case expects `done` with the change that named the proposal:
  - `I1` is named by both closed change 001 and dropped change 002.
  - `I2` is named by a closed change, and the doc now strikes it `Dropped`.
  - `I3` is named by a closed change and is gone from the doc.

  Swapping the `if by` and `elif gave_up` branches, or checking the doc's state first, now fails.
- **Open change at `stage: dropped` (D2):** `_open_change` takes a `stage`. The same test adds `005-given-up` at `stage: dropped` naming `I4`, and asserts `dropped` with that change.
- **`I` lines with no heading (R8):** a third case in `test_an_older_retrospective_s_intents_are_unmeasured_once`, a doc of just `- I1. Keep drafts`. It asserts one row, `n` 1, and no "intent titles" line in `missing`.
- **R9's counts:** new `test_the_report_counts_the_proposed_intents`, whose last retrospective recorded two proposals. It asserts `… seeds 0 of 0, milestones 0 of 0 and intents 1 of 2.` in the Value text. The first version was pasted into the middle of the existing report test and took that test's last lines; I moved them back, and both tests pass.
- **The intent skill's stop (R12):** `test_intent_skill_writes_proposed` now asserts the whole sentence, "On an `I<n>` id that isn't open there (struck, gone, or never written), name it and stop".
- **REFERENCE.md and the template wording:** both now say `/sdlc:intent I1` opens a proposal and writes `proposed: [I1]`, but the line stays open until a retrospective strikes it (`Done: <change>` once follow-through scores it done, else `Dropped:` or `Revised →`). Until then `status --json` lists it and `retro-commit` refuses a doc that drops it. `sdlc.py record` was rerun after the template edit, so `.sdlc/setup.json` matches.

## Nits
- **`scripts/retro.py:664` stage filters:** covered by the `005-given-up` case above. Removing either filter now fails.
- **`same_title` filter:** `I5` is named on `proposed:` by `006-same-title`, which also has its title. The test asserts no row has `same_title`, so dropping the filter fails.

`plan.md`'s Tests section names the two new tests. `notes.md` is unchanged: its one open line, the gpg failure in `test_adoption.py`, still stands.

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_retro.py::test_a_change_naming_a_proposal_outranks_the_doc_and_a_drop tests/test_retro.py::test_an_older_retrospective_s_intents_are_unmeasured_once tests/test_retro.py::test_the_report_counts_the_proposed_intents tests/test_retro.py::test_the_report_shows_the_value_figures_in_its_window tests/test_retro.py::test_follow_through_scores_the_proposed_intents tests/test_retro.py::test_a_matching_title_is_a_question_not_a_count tests/test_retro.py::test_follow_through_counts_intents_in_its_share tests/test_retro.py::test_reference_describes_every_follow_through_kind tests/test_retro.py::test_the_template_itself_holds_no_items tests/test_retro.py::test_the_templates_example_parses_to_its_ids tests/test_skills.py::test_intent_skill_writes_proposed tests/test_defaults.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py drift
