I built your direction: an issue is no longer re-read once GitHub's list shows it as the direct read does, and the full gate is green.

**What changed in `fresh()`.** It still reads each issue a write touched in the last five minutes directly. Each time, it now compares that read with GitHub's list:
- **They agree:** the list shows the issue exactly as read, or the issue is closed and the list (open issues only) leaves it out. The issue comes off the list of recently written issues (`wrote`), so later reads stop fetching it.
- **The list still lags:** the issue stays on and is read again next time, so an entry just written still shows at once.
- **Written again since the read:** an issue written again while `fresh()` was reading it stays on. Recorded times now go to the microsecond, so a second write in the same second can't be mistaken for the one already checked.

In practice, a write's own closing read usually finds the list caught up, and the next read makes the same calls to GitHub it did before this change. This also settles the review's dropped C1, about one big move costing many issue reads for five minutes.

`fresh()`'s docstring, the module docstring and `docs/REFERENCE.md` now say an issue is read directly until the list shows it as read. I re-wrapped that REFERENCE.md paragraph; a script confirmed no other word changed.

**Tests added** in `tests/test_register_github.py`:
- `test_an_issue_the_listing_agrees_with_is_read_no_more`: after filing an entry, editing one, retiring an idea or retiring a nit, the next `fresh()` reads no issue and `wrote` is empty.
- `test_an_issue_the_listing_lags_is_read_until_it_agrees`: while the list lags, each read fetches the issue again; once it catches up, that read is the last, and the entry is still there.
- `test_a_write_made_during_a_read_stays_to_read`: a write landing during `fresh()`'s direct read keeps the issue in `wrote`.

The first two failed on the previous code, on their assertions (five failures).

**Broken runs** (each made with Edit, then put back with Edit):
- **Dropping by number alone, ignoring the time:** the write-during-a-read test went red (`'1' in {}`).
- **Agreeing only when the list holds an identical copy:** the retired-idea case went red (2 issue reads, 1 expected). The retired nit doesn't hit this branch, because its theme's issue stays open.
- **Treating every read as agreeing:** the lag test and every "shows at once" test went red.

The three first-round tests that went red on the first full gate passed again once I removed a fixture the new test never used.

## Evidence

- `pytest -k "agrees"` before the code: 5 failed, on assertions.
- `pytest -k "agrees or at_once or can_t_be_read_keeps or nothing_written_lately or failed_read_keeps or post_is_read or just_opened or nothing_in_dispute"` after it: 21 passed.
- `pytest -q -n 1 tests/test_register_github.py`: 190 passed.
- `ruff check scripts tests -q` and `ruff format --check` on the touched files: clean.
- First `factory.py check 783`: red on one failure, `test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses`, because my new test took `capsys` and never used it. I dropped the argument; that test and the new one: 2 passed.
- Second `factory.py check 783`: "✔ Validation passed". It warned again that the remote gate mirror's GitHub Actions budget runs out today, 2026-12-31, before the month resets; raising it by $5 would carry it through.
