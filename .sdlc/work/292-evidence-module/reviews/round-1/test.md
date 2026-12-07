VERDICT: PASS

- PREEXISTING: tests/test_windows.py:24: `SCRIPTS` lists neither `plugins/factory/scripts/run_state.py` nor `autopilot.py`, so its subprocess-encoding, `shell=True`, LF-write and one-platform-import checks never read them.

## Notes

- NIT: tests/test_modules.py:394: the R10 test's lookbehind `(?<![\w.])` skips a qualified name, so a doc naming `evidence.command_parts()` would pass; exclude only `\w` {tests S low}

**Requirements and the tests that prove them**

| Requirement | Test | Fails without it? |
|---|---|---|
| R1 | `test_the_named_code_lives_in_its_module[evidence]`, `test_the_evidence_lives_in_evidence` | Yes. The set has 52 names and matches the module's top-level names, apart from the `factory` binding. |
| R2 | The `[evidence]` cases for loaded-by-path, read-nothing-while-loading and never-loads-`sdlc.py`, plus the new line in `test_the_modules_are_bound_live` | Yes |
| R3 | `test_the_line_between_script_and_module_holds[evidence]` | Yes |
| R4 | `test_evidence_reaches_only_its_named_factory_names` | Yes. It requires exactly the four names. |
| R5 | `tests/test_evidence_record.py` and the other test files that use moved names | The diff changes only references and ruff's rewraps: no assertion, expected string or test name. |
| R6 | `test_the_mend_markers_are_the_evidence_wordings` | Yes, a copied wording would be a different object. |
| R7 | `test_the_exit_rule_is_one_rule`, `test_every_shared_name_is_the_factorys` | Yes |
| R8 | The `[evidence.py]` cases in `test_windows.py`, and its top-level-import loop | Yes |
| R9 | `test_the_evidence_docstring_holds_the_rules` | Yes, if any of the seven tokens is dropped. |
| R10 | `test_the_docs_point_to_the_evidence_module` | Yes for bare names; see the nit. |
| R11 | The diff removes, skips and renames no test. | See the count note below. |

**The move itself**
- I compared the syntax trees against `HEAD`. The only moved definition that differs, beyond the `factory.` prefixes, is `_note_unrecorded`, which the plan records as a rewrap.
- In `factory.py`, only `_Names`, `finding_section` and `on_paths` changed among existing definitions, and `_load_evidence` and `evidence` are new.
- A search of `plugins/`, `tests/` and `scripts/` found no remaining `factory.<moved name>` read or patch.

**Gate and runs**
- The gate record says `GATE: PASS`, exit 0. Its last 80 lines hold only plugin validation output, so I could not confirm the test count from it. The 4826 passed and 30 skipped figure is the builder's report.
- `uv run --group dev pytest -q tests/test_modules.py -k "evidence or bound_live or exit_rule or shared_name"`: 12 passed, 69 deselected.
- `uv run --group dev pytest -q tests/test_evidence_record.py::test_the_mend_markers_are_the_evidence_wordings`: 1 passed.

The change has no `checks.md`. The open defaults D1 and D2 in `decisions.md` don't affect test coverage.
