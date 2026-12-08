VERDICT: CHANGES

- CHANGE: .sdlc/work/312-split-sdlc-py/checks.md: the R13 check passes without the change. If `scripts/sdlc.py` has no diff, `git diff --numstat` prints nothing, so awk's only rule never runs and it exits 0. Decide in `END` so that empty input fails, e.g. `awk '{ n = $2 - $1 } END { exit !(n >= 600) }'`.

## Notes

- NIT: tests/test_windows.py:354: the docstring of `test_every_core_module_is_a_windows_script` says the glob test above would miss a module's absence, but that test asserts `found - set(SCRIPTS)` is empty, so correct or drop that clause {tests S low}

**Requirement coverage**

| Requirement | What proves it |
|---|---|
| R1–R3 | `test_the_named_code_lives_in_its_module[updates\|ci_reading\|upstream]`; for R1 also `test_the_update_check_lives_in_updates` |
| R4 | `test_the_default_branch_is_still_a_common_name`. It can fail: with `DEFAULT_TRUNK` swapped in memory, `main` appeared among the names to cut |
| R5 | the loaded-by-path, bound-live and read-nothing-while-loading tests, each extended to the three modules |
| R6 | `test_the_line_between_script_and_module_holds`, with the three new `PAIRS` entries and the new siblings for `closing` |
| R7 | the three behaviour suites. The diff-equivalence comparison, with the pattern adapted for BSD `sed`, printed nothing |
| R8 | my scan of the test diff found no removed top-level `def test_` and no added skip or xfail |
| R9 | `test_every_core_module_is_a_windows_script` |
| R10 | the extended `CORE` lists, and `test_the_source_guards_reach_the_new_modules`, which plants a bad line for each guard |
| R11 | the three docstring tests |
| R12 | `test_the_docs_point_to_the_new_modules` |
| R13, R14 | `checks.md` |

**Checks in `checks.md`** (read, not run)
- **R13:** I expect it to pass on the build as it stands, since the notes report 742 net deletions. It also passes with no diff at all, which is the CHANGE above.
- **R14:** I expect it to pass. It would fail on a tracked edit to any listed path and leaves the tree unchanged.

**The run**
- The gate record says `GATE: PASS`, `./check.sh`, exit 0, tree unchanged. Its last 80 lines hold only plugin validation output, so it shows no test count.
- I ran `uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py -k "default_branch or docs_point or docstring or lives_in or bound_live or loaded_by_path or read_nothing or line_between"`: 50 passed, 72 deselected.
