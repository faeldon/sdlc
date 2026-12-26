VERDICT: PASS

I found no CHANGE-level gaps. All sixteen named tests exist and each maps to its requirement. I ran the 53 tests matching them in the foreground (`-k "adopt or filed or taken_issue or own_issue or stopped_part or seed_label or labels_triaged or intake_never"` over `test_register_github.py`, `test_archive.py`, `test_intake.py`, `test_factory_seed.py`, `test_autopilot.py` and `test_land.py`), and all 53 passed. I did not run the whole suite. The gate record `build/round-1.gate.md` is PASS for `./check.sh --round --remote`, Scope: round.

## Notes
- **R1–R3:** `test_an_idea_filed_from_an_issue_is_held_on_it`, `test_an_entry_whose_issue_cant_be_adopted_opens_its_own` (parametrized) and `test_an_adoption_stopped_part_way_finishes_once` cover them. The stop test makes a clean run first and checks that the two writes are an `issue edit` and an `issue comment`. It then fails after each write in turn and reruns. It asserts the final issue state and the write list equal the clean run's, so a second label edit, a second comment or an opened issue would fail it.
- **R4:** `test_an_adopted_issue_is_read_as_its_seed` and `test_a_seed_label_with_no_entry_is_a_problem` (parametrized for no comment and for a non-member's comment) pass. They check `holder_of`, `seed_of` and `problems()`.
- **R5–R9, R11–R13:** each requirement has its named test.
  - R5, R7 and R9 are in `test_register_github.py`.
  - R6 is in `test_intake.py`, R8 and R12 are in `test_archive.py`, and R11's landing test is in `test_land.py`.
  - `test_a_filed_own_issue_is_an_issue_signal` checks both `filed` and `filed_unread`, and checks the signal is absent without them, so it can fail.
  - R13's title test is `test_sync_keeps_a_filed_issue_s_title`.
- **R10:** `test_open_seed_leaves_the_taken_issue_off_closes` and `test_opened_intent_leaves_its_own_issue_off_closes` exist. I judged the `intent-leaves-its-own-issue-off-closes` check as described below.
- **Checks in `checks.md`:** I did not run them.
  - **`intent-leaves-its-own-issue-off-closes`:** it squeezes whitespace first, then greps a fixed phrase. It passes only with the edited sentence and leaves the tree unchanged.
  - **`triage-says-it-adopts`:** it counts three phrases at least three times each, on the whitespace-squeezed text. It fails if any of the three places loses a phrase. It is a long phrase, but the squeeze guards it against rewraps.
  - **`reference-names-the-filed-issue`:** it counts two phrases at least twice each and greps two more. It works the same way and changes no files.
  - **`contributing-names-the-tracker-calls`:** it greps the `issue(number)` line, `close=None, label=True)` and `keep_from`. The `label=True` signature grep is tied to exact formatting, but it is acceptable.
- **No reader of agent-written text is added.** The entry-comment reader reads only comments with the plugin's own marker from a member, and that was an existing reader. `test_a_seed_label_with_no_entry_is_a_problem` covers the refusal.
- **NIT:** `tests/test_register_github.py:1013`: the R4 non-member case is built with a hand-made `_comment`, not a real recorded comment. This is fine here, since the shape is the plugin's own fixed text. {tests S low}
