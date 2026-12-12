All ten kept changes and the nit are addressed. Every correctness fix makes the selector pick more tests, so the docstring-only edit to `cmd_verdicts` now picks 27 files, up from 22; I raised `PROSE_CAP` to 27 to match D1.

The other figures: `docs/REFERENCE.md` still picks 19 files and none of the five landing tests. `retro.py`'s `_spec_band` picks 14, still without `test_train.py` or `test_land.py`.

**Kept changes:**
- **code, `test_feature_map.py` dropped on guide edits:** A module function's parameter is now read as whatever that module's own calls pass it (new `_arguments()`). If the caller passes its own parameter on, the value is traced back through that caller's callers. So `_prose(ROOT)` → `_prose_files(root)` reads as the checkout, and `tmp_path` stays a scratch folder. New `test_a_guide_edit_on_this_repo_runs_the_feature_map` checks the `guide/review.md` case. `LISTERS` gains `test_list_passed.py`, and `NOT_LISTERS` gains `test_list_passed_scratch.py`.
- **code, listings read too narrowly:**
  - A folder part it can't read now means any folders below the parts before it (new `_exact()`).
  - `_folders()` takes the union of a tuple's, list's or set's elements.
  - A name bound from a listing (`for d in X.iterdir()`) means any folder under `X`.
  - The three shapes go in a new dict, `WIDE_LISTERS`, with its own test, `test_a_listing_it_cant_read_fully_widens`, rather than in `LISTERS`. Your examples need a nested path (`skills/ship/SKILL.md`), and `LISTERS` only checks `docs/other.md`.
  - I also now place folders by depth: a test's own `__file__` is `tests/<file>`, so `ROOT` is the checkout root exactly. A module's `__file__` sits at an unknown depth, so it matches any depth (new `_up()`). Without this, the checkout root matched at any depth, and dropping `rglob`'s `**/` prefix could never fail a test.
- **code, source readers dropped on comment and docstring edits:** New `reads_source()` covers a test that reads files and either names the changed script's path or lists a folder holding it. It now runs on every change to a script: code, docstring-only, or a loose comment. `reads_doc()` includes it. A loose comment also now runs the `reads_doc()` tests: `changed_names()` reports when a comment outside every definition changed. New test: `test_a_script_reader_runs_on_any_change_to_it`. The cap is now 27, as above.
- **test, R14 assertion couldn't fail:** It now asserts `"bound_modules"`.
- **test, R3 branches untested:** `LISTERS` gains cases for `ROOT.rglob("*.md")`, `iterdir`, `os.listdir`, `os.scandir`, `Path(ROOT, "docs")`, `joinpath`, and a `ROOT` imported from `tests/paths.py`. `NOT_LISTERS` gains `ROOT.glob("*.md")`: the root on its own doesn't list `docs/other.md`.
- **test, R8 nested docstrings:** New `test_a_nested_docstring_edit_skips_the_callers` edits a method's docstring and a nested function's. The caller's test is not picked, and a code edit still picks it.
- **test, R9 calls untested:** `DOC_READERS` gains `getsource`, `getsourcelines`, `getcomments`, `get_docstring`, `read_bytes`, and a scan through a listing. `NOT_DOC_READERS` gains a file that names `__doc__` and `getsource` only in its docstring and a comment, and one that lists the scripts without reading them.
- **test, R11 `getdoc` untested:** `test_a_live_docstring_read_disables_prose` now runs for both `__doc__` and `inspect.getdoc(app.helper)`.
- **test, R10 module docstring:** An edit to a `#` line inside a module docstring now asserts `test_by_file.py` is picked.
- **behaviour, the parking comment edit:** `reads_source()` covers it. New `test_a_factory_script_scan_runs_on_its_change` checks it on this repo: `test_factory_agent.py` for `parking.py`, including a docstring-only `park_text` edit, and `test_evidence_record.py` for `factory.py`.
- **nit, R5's `__name__` clause:** A loader-bound script with an `if __name__` block and no `main()` is not in `bound_modules()`. The same script without the block is.

**Tests run:** `tests/test_round_tests.py` 69 passed; the five always-run files 529 passed; ruff check and format are clean.

**`plan.md`:** now has the new figures, the cap at 27 under D1, and a Round 1 section on these fixes.

**`notes.md`:** I replaced the old helper-parameter line. A parameter is now read within its own module, but not when the function lives in a `tests/` helper module and the call is in a test file. Rule (e)'s `_starts()` still reads no parameters at all. The `README.md` line stays open.

- DECISION: [default] R12's cap: keep it at the measured 27 rather than the spec's 20? Going ahead with 27 (`PROSE_CAP`) unless told otherwise. This is D1's figure, updated, not a new call.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n auto tests/test_round_tests.py
$ uv run --quiet --group dev ruff check .sdlc/round-tests.py tests/test_round_tests.py && uv run --quiet --group dev ruff format --check .sdlc/round-tests.py tests/test_round_tests.py
$ uv run --group dev pytest -q -n auto tests/test_windows.py tests/test_suite_shape.py tests/test_nothing_local.py tests/test_modules.py tests/test_defaults.py
$ SDLC_CHANGED=docs/REFERENCE.md SDLC_FORK=$(git merge-base main HEAD) uv run --quiet --script .sdlc/round-tests.py
