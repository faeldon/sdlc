VERDICT: PASS

## Notes

The end-to-end path does what the spec says.

**Older retrospective.** I ran the change's script on a scratch clone of this repo, with `[retro]` removed and `archive.target` set to `none`, against the 2026-12-11 retrospective:
- `follow_through.intents` is `None`.
- `missing` holds one line: "the retrospective of 2026-12-11 didn't record its intent titles".
- The report's sentence ends "intents unread".

**Recorded proposals.** In the same clone I added `I1`–`I3` under `## Proposed intents` and committed that as a retrospective.
- `status --json` listed all three under `direction.intents`.
- An open change naming `I1` on `proposed:` scored it `done`, with that change.
- `I2` stayed `carried`.
- A change that only shared `I3`'s title left it `carried`, with `same_title`.
- The report said `intents 1 of 3`.

**Changes kept last round.** The rework made all six:
- **R5's verdict order:** `test_a_change_naming_a_proposal_outranks_the_doc_and_a_drop` covers it.
- **Open change at `stage: dropped` (D2):** the same test covers it.
- **`I` lines with no heading (R8):** there is a new case for it.
- **`intents <d> of <n>` wording (R9):** `test_the_report_counts_the_proposed_intents` asserts it.
- **The intent skill's stop (R12):** the test now asserts "name it and stop" in its sentence.
- **Docs wording:** `docs/REFERENCE.md` and `templates/direction.md` now say a proposal stays open until a retrospective strikes it.

**Tests and drift.** The reworked tests I named, with `tests/test_defaults.py`, gave 140 passed, and `drift` reports nothing under `breaking`, `refresh` or `report`. `build/round-2.gate.md` records a pass with `Scope: round`, so the whole suite is left to the landing's gate.

**checks.md.** The change has none, so there is nothing to predict.

**Not run.** I didn't run the `/sdlc:retro` or `/sdlc:intent I<n>` skills, which need a model session and a person's yes. The spec leaves those to the person, along with `run-cases`. I also didn't repeat round 1's closed, dropped, struck and vanished round trip, because the rework changed no script.

D1 and D2 are already in `decisions.md` as defaults, so I haven't raised them again.

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_retro.py::test_a_change_naming_a_proposal_outranks_the_doc_and_a_drop tests/test_retro.py::test_an_older_retrospective_s_intents_are_unmeasured_once tests/test_retro.py::test_the_report_counts_the_proposed_intents tests/test_retro.py::test_the_report_shows_the_value_figures_in_its_window tests/test_retro.py::test_follow_through_scores_the_proposed_intents tests/test_retro.py::test_the_templates_example_parses_to_its_ids tests/test_retro.py::test_the_template_itself_holds_no_items tests/test_retro.py::test_reference_describes_every_follow_through_kind tests/test_skills.py::test_intent_skill_writes_proposed tests/test_defaults.py

$ uv run --quiet --script scripts/sdlc.py drift

$ bash <tmp>/tmp.cp9gTHrnaK/e2e.sh
