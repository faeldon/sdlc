I've built all 13 requirements, test first, and left the work uncommitted. The full gate (`factory.py check 341`) passed 5,505 tests and failed one: `tests/test_adoption.py::test_with_no_tracker_a_change_runs_where_gh_doesnt_exist`. It fails alone too, when close makes its commit. This machine's global git config sets `commit.gpgsign = true`, and the test's PATH holds only `git`, `uv` and `python3`, so git can't find `gpg`. Nothing this change touches is on that path. I logged it in `notes.md` as an unticked fix for the test rather than working around it here.

## Slices built
1. **Parsing (R1, R2).** `ITEM_RE` and `ITEM_KINDS` now read `- I<n>. <title>` lines as proposed intents, with the struck forms goals have. `direction_items()` reads them and `next_ids` gains `I`. `direction_open()` lists the open ones under a new `intents` key, which `status --json` carries, and never under `goals`. `_uncited()` skips them.
2. **The commit's refusal (R3).** `cmd_retro_commit()` now checks `I` ids too, so a new doc can't drop an open one.
3. **The link (R4).** `load_change()` and `_change_record()` both read an intent's `proposed:` line as text; it is `[]` when absent.
4. **Scoring (R5–R9).** A new `_intent_follow()` scores each `I` open at the last retrospective by the first verdict that holds: a change names it (`done`), only a dropped change names it (`dropped`), struck Done (`done`), struck Dropped or Revised (`dropped`), gone (`vanished`), else `carried`.
   - A change whose title matches but doesn't name the proposal is listed under `same_title` and never counted.
   - `NO_INTENTS` is gone, and `n` and `share` now count intents.
   - A retrospective whose doc has neither the `## Proposed intents` heading nor an `I` line gives `intents: null` and one line in `missing`.
   - The report's sentence now reads `seeds a of b, milestones c of d and intents e of f` (or `intents unread`).
5. **Template (R10).** `templates/direction.md` gains a `## Proposed intents` section after *Milestones* and an `- I1.` line in its example. `sdlc.py record` then updated `.sdlc/setup.json` (the template's hash, and its version from 1.13.0 to 1.14.1).
6. **Skills (R11, R12).** The retro skill's Steps 0, 3, 4, 5 and 7 now record, carry, strike, number, preview and report the titles. The intent skill takes an `I<n>` argument, stops on one that isn't open, and shows and writes `proposed: [I<n>]`.
7. **Docs (R13).** REFERENCE.md (the `follow_through` paragraph and the ids paragraph) and RETRO-SCORECARD.md are updated, and FEATURES.md has a new `proposed:` entry.

## Tests
Added, one per requirement in the spec: `test_direction_items_read_proposed_intents`, `test_proposed_intents_leave_goals_and_milestones_alone`, `test_retro_commit_refuses_dropping_an_open_proposed_intent` (3 cases), `test_change_records_read_proposed`, `test_follow_through_scores_the_proposed_intents`, `test_a_matching_title_is_a_question_not_a_count`, `test_follow_through_counts_intents_in_its_share`, `test_an_older_retrospective_s_intents_are_unmeasured_once` (2 cases), `test_retro_skill_records_intent_titles`, `test_intent_skill_writes_proposed` and `test_reference_describes_every_follow_through_kind`. Each failed for the expected reason before its code was written.

Updated: the seeds follow-through test (its intent assertion flipped), the report-wording test, and the two template tests. Three tests changed only because two outputs gained a key: `next_ids` now has `I` (`test_statuses_reasons_successors_and_next_ids`, `test_a_doc_without_ids_or_no_doc_is_a_first_retrospective`), and `status --json`'s `direction` now has `intents` (`test_goals_come_from_the_real_status_json`).

Named runs: 21 passed; `test_skills.py`, `test_defaults.py` and `test_feature_map.py` 658 passed; ruff check and format clean; `drift` reports nothing.

## plan.md
Written before any code. A new *As built* section adds:
- An open change at `stage: dropped` that close hasn't recorded yet counts as dropped.
- Each intent row also carries its `title`.
- `load_change` is called without reading the project or product doc.
- What `record` changed, and the three updated tests.

## notes.md
- [ ] The adoption tests that narrow PATH should run git with signing off.

- DECISION: [default] Add no `TEMPLATE_READS["direction.md"]` entry for `## Proposed intents`, as the spec proposes. Going ahead unless told otherwise.
  - OPTION: no entry — a host's own direction template without the heading isn't misread: its titles just read as unmeasured; no `breaking` setup nudge for an optional section
  - OPTION: add the entry — follows AGENTS.md's rule as written; every host that overrides the direction template gets a `breaking` nudge
  - WHY: the spec's Contracts section reasons it the way `retro.md`'s optional pillar sections are treated, and none of them is listed
- DECISION: [default] Count an open change at `stage: dropped` that names a proposal as `dropped`, beside the closed drops `dropped_changes()` gives. Going ahead unless told otherwise.
  - OPTION: dropped — a drop not yet recorded by close reads as what it is
  - OPTION: done — the spec's wording counts any open change; that would credit work that was abandoned
  - WHY: an abandoned change shouldn't score a proposal as done

## Evidence

$ uv run --group dev pytest -q tests/test_retro.py::test_direction_items_read_proposed_intents tests/test_next_up.py::test_proposed_intents_leave_goals_and_milestones_alone tests/test_retro.py::test_retro_commit_refuses_dropping_an_open_proposed_intent tests/test_sdlc.py::test_change_records_read_proposed tests/test_retro.py::test_follow_through_scores_the_proposed_intents tests/test_retro.py::test_a_matching_title_is_a_question_not_a_count tests/test_retro.py::test_follow_through_counts_intents_in_its_share tests/test_retro.py::test_an_older_retrospective_s_intents_are_unmeasured_once tests/test_retro.py::test_follow_through_scores_the_last_retrospective_s_seeds tests/test_retro.py::test_the_report_shows_the_value_figures_in_its_window tests/test_retro.py::test_the_templates_example_parses_to_its_ids tests/test_retro.py::test_the_template_itself_holds_no_items tests/test_skills.py::test_retro_skill_records_intent_titles tests/test_skills.py::test_intent_skill_writes_proposed tests/test_retro.py::test_reference_describes_every_follow_through_kind tests/test_retro.py::test_statuses_reasons_successors_and_next_ids tests/test_retro.py::test_a_doc_without_ids_or_no_doc_is_a_first_retrospective tests/test_autopilot.py::test_goals_come_from_the_real_status_json
$ uv run --group dev pytest -q -n 4 tests/test_skills.py tests/test_defaults.py tests/test_feature_map.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py drift
$ ! git grep -n "NO_INTENTS" -- scripts
