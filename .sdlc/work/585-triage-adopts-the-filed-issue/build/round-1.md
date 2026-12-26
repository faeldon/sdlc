I built all of 585 (R1–R14) and left it uncommitted. The full gate passed: the remote run did ruff, the format check, the whole suite and `claude plugin validate --strict`. The four acceptance checks pass, `vet --strict` reports nothing, and the 26 new or changed test cases pass by name.

## Slices built

1. **Adopting on write (R1–R3).** The GitHub tracker has a new read-only call, `issue(number)`. In `register_github.py`, `_Run.holder()` now calls a new `_Run.filed()` before it would open an issue. When `adoptable()` says the entry's first `Issue:` number can be adopted, it labels that issue under `adopt:<id>:<N>`, then `post()` puts the entry comment on it. Any other number opens its own issue as before. A number GitHub can't read fails the write and opens nothing.
2. **Reading it back (R4).** When an issue's body has no seed marker, `view()` takes the seed's id from the first entry comment a member wrote. A seed-labelled idea or bug issue with neither is a `problems()` line naming its number.
3. **Telling it (R5, R12).** For an issue that holds its own entry, `recorded_issues()` gives R5's comment and `"label": False`, and a split seed says "on this issue". `mark_issues()` passes the flag to the tracker's `mark(label=)`, and a later full pass skips an issue already told.
4. **Never offered again (R6).** This test passed before any new code: the seed label from slice 1 is what keeps the issue out of intake. Removing the intake skip shows the test can fail.
5. **A change taking it (R7).** `adopt()` now accepts any issue `view()` reads as the seed's. For an issue someone filed it writes the change's marker, then `<!-- sdlc:filed -->` alone on a line, then the filer's body.
6. **Keeping the filer's text (R8, R13).** On the issues register, `_tracker_change()` sets `keep_from`. The tracker's `_kept()` and `_body()` make `sync()` and `archive()` rewrite only the text above the mark, and `sync()` skips the retitle.
7. **Giving it back (R9).** `return_body()` and `give_back()` give back the text below the mark byte for byte. An adopted issue that was already given back keeps its own body, so close's `_archive_seed()` still recognises it.
8. **`closes:` (R10).** `open-seed` and autopilot's `opened_intent()` leave the change's own number off `closes:`. Open-seed writes the line blank when nothing is left; `opened_intent()` writes no line. The intent skill's sentence now says the same.
9. **The landing's signal (R11).** `_closes_report()` adds `filed: [N]`, or `filed_unread` when the register can't be read. The landing turns either into its `issue` signal, so the change never lands `Sdlc-Landed: by=auto`.
10. **Words (R14).** The triage skill (opening, Step 4 question, Step 5 notes), REFERENCE.md, CONTRIBUTING.md, the factory README, and the `register_github.py` docstring.

## Proving each test can fail

Every break below was made with Edit, the named test went red on its assertion, the code was restored, and the test went green again.

- **R1:** `filed()` made to return early. `test_an_idea_filed_from_an_issue_is_held_on_it` failed on the `issue create` call.
- **R2:**
  - The state and label check in `adoptable()` disabled: the closed, change and landed cases failed.
  - The marked-comment check disabled: the holds-an-entry case failed.
- **R3:** The adopt step's `landed()` made never true. `test_an_adoption_stopped_part_way_finishes_once` failed on the issues it compares.
- **R4:**
  - The entry-comment fallback commented out: `test_an_adopted_issue_is_read_as_its_seed` failed.
  - The problem line disabled: both `test_a_seed_label_with_no_entry_is_a_problem` cases failed.
  - The first test first went red on a KeyError, so I rewrote it to use `.get()`.
- **R5:**
  - `mark()` made to always add `triaged`: `test_triage_tells_an_adopted_issue_once` failed on #10's labels.
  - The pass-over reverted: the same test failed on the second pass's views.
- **R6:** Intake's seed-label skip removed. `test_intake_never_offers_an_adopted_issue` failed with #10 offered.
- **R7:** The splice made to drop the mark line. `test_a_change_takes_an_adopted_issue` failed.
- **R8:** `_body()` made to return only the rendered body. `test_sync_and_close_keep_the_filed_text` failed. Its first red was a ValueError, so I reworded it to use `partition()`.
- **R9:** `_given_body()` made to ignore the filed text. `test_a_dropped_change_gives_the_filed_issue_back` failed at the sync step.
- **R10:** The filter disabled in open-seed and in `opened_intent()`. All three cases failed (`[1, 15]`, `[1]` and `None` where the right value was expected).
- **R11:**
  - `filed` never set: `test_preflight_names_a_filed_own_issue` failed.
  - The `filed` branch disabled: `test_a_filed_own_issue_is_an_issue_signal[closes0]` failed.
  - The `filed_unread` branch disabled: `[closes1]` failed.
- **R12:** `mark()` made to never add `triaged`. `test_the_file_register_still_labels_triaged` failed.
- **R13:** The retitle guard removed. `test_sync_keeps_a_filed_issue_s_title` failed on the `--title` edit.
- **R10's intent sentence and R14:** proved by the checks.md sections `intent-leaves-its-own-issue-off-closes`, `triage-says-it-adopts`, `reference-names-the-filed-issue` and `contributing-names-the-tracker-calls`. All four pass.

## Tests run

- Every new or changed test by name: 26 passed. These include `test_triage_on_issues`, whose separate-issue assertion is now R5's.
- `test_register_github`, `test_intake` and `test_archive` whole: 264 passed.
- The register, intake, register-lands, stage-lifecycle, upstream and preflight files: 240 passed.
- The repo's invariant tests (skills, modules, windows, nothing_local, output_checks, feature_map, defaults, factory_docs): 1458 passed, one failed. That failure was `test_modules`, because core now calls two new functions in `register_github.py`. I added `return_body`, `filed_by_someone` and `FILED_MARK` to its list of allowed names, and the file then passed (204).

## Changes to plan.md and the docs

- **plan.md** now has an "As built" note:
  - adoption lives in `_Run.filed()` and `adoptable()`;
  - `adoptable()` also refuses an issue holding a retired, moved or notes mark;
  - the new helpers are `filed_text()`, `_given_body()` and `filed_by_someone()`;
  - the tracker has a `_body()` helper;
  - `opened_intent()` does its own filtering;
  - the extra files touched are `test_modules.py`, the factory README and the module docstring.
- **Docs that restate what changed:** I searched for wording about filing an idea or a bug, the `triaged` label, the tracker calls and the `issue` signal, and found no other place in `docs/`, `skills/` or `README.md` needing a change. I fixed:
  - REFERENCE's `mark-triaged` sentence;
  - the intent skill's note on `--seed`;
  - the factory README's line about autopilot's issue seed, which named only `closes:` and now also names `filed`.

## notes.md

- [ ] On Windows, the tracker's text-mode stdin would turn a filer's `\r\n` into `\r\r\n`, so the byte-for-byte guarantee breaks on that platform. Sending stdin as bytes in `_gh()` would fix it.

- FINDING: R7 and R8 keep the filer's body byte for byte only off Windows. The tracker's `_gh()` writes stdin in text mode, which on Windows turns every `\n` into `\r\n`, and bodies written in GitHub's web form already end lines with `\r\n`. Before this change no body the tracker sent held a filer's text, so nothing showed it. It is logged in notes.md.
- DECISION: [default: spec] An issue holding any comment the register marked (entry, retired, moved or notes) can't be adopted, not only one holding an entry. Going ahead with that unless told otherwise.
  - OPTION: any register mark: no write ever lands on an issue the register already wrote on; a stray mark sends that entry to an issue of its own
  - OPTION: entry marks only: the spec's words exactly; a retired or moved mark left on an untagged issue could be adopted beside it
  - WHY: an issue the register already wrote on isn't plainly "someone filed it", and refusing it costs only a separate issue
- PERSON: run the spec's Verification steps 1–4 on a test repo with `[register] backend = "issues"`, a second account and a teammate's clone: no second issue opens, the teammate's triage doesn't offer the issue, the body sits below `<!-- sdlc:filed -->` with the filer's title, and landing closes it. The maintainer runs this.

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 585
$ uv run --quiet --script scripts/sdlc.py accept 585
$ uv run --quiet --script scripts/sdlc.py vet --strict
$ uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_an_idea_filed_from_an_issue_is_held_on_it tests/test_register_github.py::test_an_entry_whose_issue_cant_be_adopted_opens_its_own tests/test_register_github.py::test_an_adoption_stopped_part_way_finishes_once tests/test_register_github.py::test_an_adopted_issue_is_read_as_its_seed tests/test_register_github.py::test_a_seed_label_with_no_entry_is_a_problem tests/test_register_github.py::test_triage_tells_an_adopted_issue_once tests/test_register_github.py::test_triage_on_issues tests/test_register_github.py::test_a_change_takes_an_adopted_issue tests/test_register_github.py::test_sync_keeps_a_filed_issue_s_title tests/test_register_github.py::test_a_dropped_change_gives_the_filed_issue_back tests/test_register_github.py::test_preflight_names_a_filed_own_issue tests/test_archive.py::test_sync_and_close_keep_the_filed_text tests/test_archive.py::test_the_file_register_still_labels_triaged tests/test_intake.py::test_intake_never_offers_an_adopted_issue tests/test_factory_seed.py::test_open_seed_leaves_the_taken_issue_off_closes tests/test_autopilot.py::test_opened_intent_leaves_its_own_issue_off_closes tests/test_land.py::test_a_filed_own_issue_is_an_issue_signal
```
