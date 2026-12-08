I resolved both conflicts by keeping both sides in full. `tests/test_land.py` and `tests/test_train.py` pass together (414 passed, 1 skipped), ruff check and format are clean on them, and no conflict markers remain.

311 is first in the train, so the other side of each conflict was `main`, not 315, 319, 320 or 322. In both files, each side had added its own tests at the end of the file.

**`tests/test_land.py`**
- **From `main`:** the whole 313 section (a host's own skills' cases), unchanged.
- **From 311:** its whole "kept change at landing" section with its helpers, unchanged, placed after 313's.

**`tests/test_train.py`**
- **From `main`:** the whole 310 section (one reading asks git once), unchanged.
- **From 311:** its three tests and two helpers, unchanged, placed after 310's.
- **One addition:** I added a `# … a kept change at landing (311)` comment heading, matching the one in `test_land.py`, so 311's tests don't read as part of 310's section.

Neither side's code had to be combined or dropped, so no spec is left short. I didn't run the full suite; the gate does that at the train's tip. I noticed nothing else that needed leaving alone.

## Evidence

$ ! grep -n -E '^(<<<<<<<|=======|>>>>>>>|\|\|\|\|\|\|\|)' tests/test_land.py tests/test_train.py
$ uv run --group dev ruff check tests/test_land.py tests/test_train.py && uv run --group dev ruff format --check tests/test_land.py tests/test_train.py
$ uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_train.py
