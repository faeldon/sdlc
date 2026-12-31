An entry just written to the register on GitHub issues now shows in the local copy straight away, even when GitHub's issue list hasn't caught up. The full gate passed through the factory's `check` (the remote gate ran it). Everything is left uncommitted, and nothing is committed or in the register.

One thing to know first: I changed an existing test from change 737, `test_a_run_with_nothing_in_dispute_reads_no_issue`. It counted every direct issue read and failed (6 reads where it expected 0). Those reads are the one-per-issue-written read this change's intent asks for. The test now turns the new record off, so it still checks what it was for: a clean write's own checks read no issue. I also reworded the matching sentence in `docs/REFERENCE.md`, from "A run with nothing in dispute reads no issue more" to "With nothing in dispute, a run's checks read no issue more".

## Slices built

1. **Remember what was written.** The cached copy gains `wrote`: each issue number a register write touched, with the time. A new `_touched()` records it in `_Run.once()` (the issue written and any issue just opened, and also a write found already landed), `adopt()`, `give_back()` and `_post_once()`. `_wrote()` reads it back, dropping entries older than five minutes, a non-numeric key or a bad time. A damaged or missing `wrote` counts as empty. If the copy can't be saved, the write still goes on.
2. **Read those issues directly.** `fresh()` lists the issues as before, then reads each issue in `wrote` directly, and that reading replaces the list's. A closed one is kept with its state, which `view()` already skips. One that can't be read keeps what the list said. `wrote` survives every save of the copy, including the one after a failed list.
3. **Two things beyond the Approach:**
   - `give_back()` now re-reads GitHub after its edit, as `adopt()` already did. Recording the issue alone wouldn't help, because readers keep using the copy for five minutes.
   - An issue read directly joins the copy only if the list already had it or it carries a register label. Otherwise a verdict posted on an outside issue would have put that issue into the copy.
4. **Docs.** The module docstring says what `wrote` holds. `docs/REFERENCE.md` says an entry just written shows at once. To fix lines my words pushed past 100 columns I re-wrapped two paragraphs there; a script confirmed no other word changed.

## Tests added

All in `tests/test_register_github.py`, using the fake `gh`'s lagging list. I added one failure mode to `tests/fake_gh.py`, `FAKE_GH_FAIL=view`, for an issue that can't be read directly.

- `test_a_filed_entry_is_read_at_once`: an idea, a nit on its theme's existing issue, and a nit on a new issue are each in `inbox_entries()` and `read()` right after filing, and still there after a second `fresh()`.
- `test_an_edit_shows_its_new_text_at_once` and `test_a_retired_entry_is_gone_at_once`: the same for an edit and a retirement.
- `test_a_taken_seed_shows_its_change_at_once`: an adopted seed's issue has the change's labels in the copy.
- `test_a_seed_given_back_shows_as_the_seed_at_once`: after a give-back, the copy has no change label and no change marker.
- `test_an_issue_that_can_t_be_read_keeps_the_listing`: the write succeeds and the copy keeps the list's text.
- `test_nothing_written_lately_reads_no_issue`: four cases (no `wrote`, an old one, a damaged one, a damaged time); none reads an issue directly, by the fake's call log.
- `test_a_failed_read_keeps_what_was_written`: `wrote` survives a failed list.
- `test_a_post_is_read_directly_and_a_strangers_issue_left_out`: notes just posted are read directly; a verdict's outside issue stays out of the copy.
- `test_an_issue_just_opened_is_in_the_copy`: a filing stopped after its issue opened leaves that issue in the copy.

The first five (seven cases) failed on the old code, on their assertions.

## Prove it can fail

For each item, I broke the code with Edit, ran the named tests, saw them fail on their assertions, and put the code back with Edit.

- **Recording in `_Run.once()`:** removed the `_touched` call. The three filing cases, the edit, the retirement and `failed_read_keeps` went red.
- **Recording the issue just opened:** recorded only `number`. `test_an_issue_just_opened_is_in_the_copy` went red (`assert 4 in [1, 2, 3]`).
- **Recording in `adopt()`:** removed it. `test_a_taken_seed_shows_its_change_at_once` went red.
- **`give_back()` recording and re-reading:** removed both. `test_a_seed_given_back_shows_as_the_seed_at_once` went red. Its record on its own isn't proved separately, because the adopt just before it already recorded the same issue.
- **Recording in `_post_once()`:** removed it. `test_a_post_is_read_directly_and_a_strangers_issue_left_out` went red (`'' == 'Notes.\n'`).
- **Direct reads in `fresh()`:** made the replacement do nothing. Eight tests went red; only the give-back one, which runs without the lag, stayed green.
- **A failed direct read keeps the list's issue:** dropped the issue instead. `test_an_issue_that_can_t_be_read_keeps_the_listing` went red.
- **`wrote` kept through a failed list:** saved `{}` there. `test_a_failed_read_keeps_what_was_written` went red.
- **Old numbers dropped:** removed the age limit. The `old` case of `test_nothing_written_lately_reads_no_issue` went red (one issue read where it expected none).
- **Damaged numbers dropped:** removed the digit check. The `a damaged time` case went red with a `ValueError`, which is the crash the check prevents.
- **Outside issues kept out:** removed the label condition. The post test went red (`11 not in [1, 2, 3, 11]`).

No `- UNTESTABLE:` or `- PERSON:` lines: every requirement has a test, and no step needs a person. Nothing is left in `notes.md`; there is no `plan.md` and no `checks.md`.

`register_github.py` is on this repo's `[review] sensitive` list, so the full review panel runs and I wrote no `- SKIP REVIEW:` line.

## Evidence

- `uv run --group dev pytest -q tests/test_register_github.py -k "at_once or can_t_be_read_keeps or nothing_written_lately"` before the code: 7 failed, 5 passed, all failures on assertions. After the code: 12 passed.
- `uv run --group dev pytest -q -n 1 tests/test_register_github.py tests/test_modules.py`: 424 passed, 1 failed (the 737 test above). After scoping it, that test passed.
- `uv run --group dev pytest -q -n 1 tests/test_register_edits.py tests/test_register_lands.py tests/test_register_move.py tests/test_board.py`: 829 passed, 87 skipped.
- Each broken run above went red as described, and the named tests went green again once the code was put back (16 passed for the new tests plus the 737 one).
- `uv run --group dev ruff check scripts tests -q`: clean, after fixing two long lines; ruff format fixed the test file.
- `git grep` for "no issue more", "every five minutes", `REGISTER_EVERY`, `sdlc-register.json` and `comment-edit` across README.md, `docs/`, `scripts/` and `plugins/`: only the REFERENCE.md sentence above needed changing.
- `factory.py check 783`: ran the full gate, ending "✔ Validation passed". It also warned that the remote gate mirror's GitHub Actions budget runs out about today, 2026-12-31, before the month resets, and that raising it by $4 would carry it through. A second run said the code had already passed and ran nothing.
