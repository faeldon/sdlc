I've built the three narrowings in `.sdlc/round-tests.py`. One part misses the spec: a docstring-only edit to `cmd_verdicts` picks 22 test files, not the 20 R12 allows. I set the cap at 22 and raised that as a default decision below. Everything is uncommitted.

On this checkout (74 test files):

| Change | Before | Now |
| --- | --- | --- |
| `docs/REFERENCE.md` | 45 files | 19 files, none of the five landing tests |
| `retro.py`'s `_spec_band` (a function no command reaches) | 22 | 8, with neither `test_train.py` nor `test_land.py` |
| `factory.py`'s `cmd_verdicts`, docstring only | 35 if treated as code (327 measured 51 of 73) | 22 |

`_lean_out`, which `cmd_retro` reads, still picks both landing tests.

**Slices built** (each test seen failing first, except the R7 test, which passes on the old code too because R7 only requires that nothing widened stops widening):
1. **Doc paths (R1, R2).** A text path matches its full path, its file name, and folder names below the top level. A leading `plugins/factory/` is removed first, so the folder after it is the top level.
2. **Folder listings (R3, R4).** New `lists()`: a test that lists a checkout folder (`glob`, `rglob`, `iterdir`, `glob.glob`, `os.listdir`, `os.scandir`, `os.walk`) runs when its listing would return the changed file. A folder built on `tmp_path` or a parameter counts as scratch and lists nothing. A pattern it can't read matches every file. `test_board.py` is the one file picked by a listing alone; its `rglob` reads every doc.
3. **Bound modules (R5–R7).** New `bound_modules()`. `_entry_known()` now treats a module bound by a loader like a script with `main()`. The bound set is the 14 modules the spec lists; `board.py` and the trackers are not bound.
4. **Loose comments (R10).** A comment line outside every statement no longer counts as a module-level change. Two additions beyond the spec, both of which widen: the `#!` line and the PEP 723 `# /// script` block still count, since they change how a script runs. A `#` line inside a statement that isn't a definition still counts too, since it may be inside a string.
5. **Docstring-only edits (R8, R9, R11, R12).** `changed_names()` now returns `(code, prose, loose)`, comparing each definition's AST with its docstrings stripped. A docstring-only edit runs `ALWAYS`, the tests naming the definition, and tests that read docstrings or the changed script's source (new `reads_doc()`). It follows no caller and doesn't trigger the tests that start a script. If any script reads a live docstring (`reads_live_doc()`), nothing counts as docstring-only. `select_names()` takes the new `prose=` and `files=` arguments.
6. **Docstring (R14).** The module docstring describes all three rules.

**Tests added** in `tests/test_round_tests.py`:
- R1, R2: `test_a_top_level_folder_name_selects_nothing`, `test_a_skill_folder_name_still_selects`, and the old R11f test rewritten.
- R3, R4: `test_a_folder_listing_selects_the_files_it_lists`, `test_a_reference_edit_on_this_repo_is_bounded`.
- R5–R7: `test_a_bound_module_waits_for_its_reach`, `test_this_repos_bound_modules`, `test_a_retro_leaf_skips_the_landing_tests`, `test_a_bound_module_still_widens_on_doubt`.
- R8–R12: `test_a_docstring_edit_skips_the_callers`, `test_a_docstring_and_code_edit_is_code`, `test_a_docstring_reader_still_runs`, `test_a_live_docstring_read_disables_prose`, `test_this_repos_scripts_read_no_docstring`, `test_a_docstring_edit_on_this_repo_is_bounded`, and `test_select_names_runs_no_process` extended.
- R10: `test_a_loose_comment_is_no_module_change`.
- R14: `test_the_docstring_states_the_bounded_rules` extended.
- R13's three existing tests pass unchanged.

**Tests run:** `tests/test_round_tests.py` 63 passed; the five always-run files 529 passed; ruff check and format are clean. I didn't run the full suite; `.sdlc/round-tests.py` is in `WIDEN`, so the gate runs all of it on this change anyway.

**`plan.md`:** written before the code. I've since added the figures above, the R12 departure, and the additions beyond the spec.

**`notes.md`:** two open lines:
- `plugins/factory/README.md` still picks 53 files, because its file name matches the core README's.
- A test that reads source only through a helper taking the path as a parameter isn't seen as a reader.

- DECISION: [default] R12's cap: keep it at the measured 22 rather than the spec's 20? Going ahead with 22 (`PROSE_CAP`) unless told otherwise.
  - OPTION: cap at 22 — every file is picked for a reason R9 names (6 `ALWAYS`, 3 naming `cmd_verdicts`, 8 reading a docstring or source, 5 reading `factory.py`'s text or bytes); still well under 35 as a code change and 51 in 327
  - OPTION: narrow R9 to reach 20, e.g. count a `__doc__` read only when it is on the changed script's own module — drops `test_metrics.py` (`metrics.__doc__`) and `test_host_cases.py` (`sdlc.…__doc__`); deciding which module a chain belongs to is a new guess, and a wrong one misses a real reader
  - WHY: the spec says to pin the measured count if it is lower; it came out higher, and reaching 20 would mean changing R9 itself

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n auto tests/test_round_tests.py
$ uv run --quiet --group dev ruff check .sdlc/round-tests.py tests/test_round_tests.py && uv run --quiet --group dev ruff format --check .sdlc/round-tests.py tests/test_round_tests.py
$ uv run --group dev pytest -q -n auto tests/test_windows.py tests/test_suite_shape.py tests/test_nothing_local.py tests/test_modules.py tests/test_defaults.py
$ SDLC_CHANGED=docs/REFERENCE.md SDLC_FORK=$(git merge-base main HEAD) uv run --quiet --script .sdlc/round-tests.py
