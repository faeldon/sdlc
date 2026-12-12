Both round-2 items are fixed: the kept code change and the nit. All 69 tests in `tests/test_round_tests.py` pass. `docs/REFERENCE.md` still picks 19 files and none of the five landing tests.

**Kept change:**
- **code, a local or loop variable passed to a helper read as scratch:** When a function passes a name it assigns itself (a local, a loop variable, an alias), `_arguments()` now reads that name as whatever the function assigns it. A loop variable reads as the loop's source, and a name the function was itself passed is still traced back through its callers. The guard against endless repeats is scoped to each calling function, so one function's `d` can't block another's.

  Three new `WIDE_LISTERS` cases: `test_list_passed_local.py` (`d = ROOT / "skills"; _all(d)`), `test_list_passed_loop.py` (`for d in (ROOT / "skills").iterdir(): _md(d)`), and `test_list_passed_alias.py` (`r = ROOT; _all(r)`). The folder is `skills` rather than `skills/ship`: a test whose text contains "ship" is picked by that folder name anyway, so the case would pass without the fix. I didn't rerun the round-1 code against them; that they fail there rests on the reviewer's check of these three shapes.

**Nit:**
- **test, no `sorted(...)` case:** Added `test_list_sorted.py` to `WIDE_LISTERS` (`for d in sorted((ROOT / "skills").iterdir())`). A one-off probe confirmed `lists()` returns False for it once `WRAPPERS` is emptied, so this case now guards that set.

**Other updates:** `plan.md`'s Round 1 section now covers locals and loop variables. `notes.md` is unchanged and keeps its two open lines (`README.md`'s file name; parameters not read across modules). The R12 figure is still 27 under D1, and no new decisions.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n auto tests/test_round_tests.py
$ uv run --quiet --group dev ruff check .sdlc/round-tests.py tests/test_round_tests.py && uv run --quiet --group dev ruff format --check .sdlc/round-tests.py tests/test_round_tests.py
$ SDLC_CHANGED=docs/REFERENCE.md SDLC_FORK=$(git merge-base main HEAD) uv run --quiet --script .sdlc/round-tests.py
