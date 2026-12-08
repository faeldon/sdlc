I built 318, all three fixes, and left everything uncommitted. All 265 tests in the files I touched pass, and ruff is clean. I didn't run the full suite; the gate does that next.

**Plan.** I wrote `plan.md` before the code, since the change touches more than a couple of files. The build followed it, so it didn't need updating.

**Slices built, each test first:**

1. **A path through a symlink is now marked by its leading part.** In `_through_links()` (in `factory.py` and in the copy in `factory_records.py`), the code now tries the path's leading parts, shortest first. The first one that resolves to the main checkout, or to somewhere inside it, becomes `<path-to-clone>`. The rest of the path is kept as written. So when the checkout is reached through a link, `.venv/bin/python` reads the same as a direct citation of it, even though `.venv` points outside the checkout.
   - I went a little wider than the Approach on purpose. Matching "inside it" as well as "the checkout itself" keeps today's result for a link into a subfolder.
   - A leading part is skipped when `..` comes after it, so a path that leaves the checkout through `..` still reads as today.
   - New test `test_a_linked_path_to_an_in_checkout_symlink_is_marked` (in `tests/test_hand_gate.py`) checks both copies. It failed first for the expected reason: the linked path came back unmarked.
2. **A park's `NOTE` lines drop control characters.** Both copies of `read_park()` (`parking.py` and `factory_records.py`) now strip them from notes, as they already did for the resource and holder; docstrings updated. I added a note with control characters to the 299 test record in `tests/test_modules.py` and asserted both readers drop them. It failed first, then passed; the tests that check both readers read a record alike still pass.
3. **A two-line tampered note stays unvouched.** New test `test_a_two_line_note_with_one_line_deleted_stays_unvouched` (in `tests/test_evidence_record.py`): two replies' lines go into `runs/unrecorded`, one is deleted by hand, and a third reply's run is recorded. The note must stay unvouched. It passes on the current code. To prove it catches the gap, I loosened the condition to `bool(old)`: the new test failed while the older tampered-note test still passed. Then I restored `evidence.py`, and `git diff` shows it unchanged.

**Named test runs:**
- `test_hand_gate.py`, `test_evidence_record.py`, `test_modules.py`, `test_factory_park.py`, `test_nothing_local.py`: 265 passed.
- ruff check on the changed files, and `ruff format --check .`: clean.
- The earlier runs of single tests (the red ones, and the run with the loosened condition) are reported above but not cited below, since they were superseded or meant to fail.

**`notes.md`:** nothing left there.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_hand_gate.py tests/test_evidence_record.py tests/test_modules.py tests/test_factory_park.py tests/test_nothing_local.py
$ uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/factory_records.py plugins/factory/scripts/parking.py tests/test_hand_gate.py tests/test_evidence_record.py tests/test_modules.py && uv run --group dev ruff format --check .
