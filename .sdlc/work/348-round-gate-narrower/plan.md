---
id: 348
slug: round-gate-narrower
kind: plan
created: 2026-12-12
updated: 2026-12-12
---

# 348 — The round gate runs only the tests a change can reach · plan

> Written after reading `.sdlc/round-tests.py`, its tests, the loaders in `scripts/sdlc.py`,
> `scripts/retro.py` and `plugins/factory/scripts/factory.py`, and every folder listing in
> `tests/`. Read by the build and by review.

## Files to change

- `.sdlc/round-tests.py`: the three narrowings and the module docstring (R1–R14).
  - Doc paths: `select()`'s needles become `[path, name, *inner]` (`_inner()`, the folder parts
    below the top level once `plugins/factory/` is removed); new `lists(text, path, shared)`
    with `_folders()` (a receiver's folder, or None for a scratch one), `_pattern()` and
    `_glob_match()` (stdlib `fnmatchcase` per segment, `**` any depth) (R1–R3).
  - Bound modules: new `bound_modules(root)`; `_entry_known(file, changed, bound=False)` (R5–R7).
  - Prose-only: `_stripped()`, `changed_names()` returns `(code, prose, loose)`, `_touched()`
    skips a loose comment line (R10), new `doc_readers()` (R9) and `reads_live_doc()` (R11),
    `select_names(root, names, starters, prose=…, files=…)` (R8, R12).
  - Shared: `_scoped_calls()`, every call in a file with the names its scopes assign, used by
    `lists()` and `doc_readers()`; `shared_assigned()`, the helpers' module-level names, split out
    of `runners()` so both read them without computing the starters.
- `tests/test_round_tests.py`: the new tests R1–R14 name; `test_a_text_path_selects_the_tests_naming_it`
  rewritten to R1–R3 (its `docs` folder match is now a top-level name); the docstring test
  extended (R14); `test_select_names_runs_no_process` extended with `prose` (R12).
- `.sdlc/SDLC.md`: unchanged. Its *The gate and the slow gate* says the selector picks from the
  names the diff changed and their callers and that any doubt runs every test, still true.

Reused rather than re-derived: `_assigned()`, `_own()`, `_strings()` (argv reading, now also
the read path of R9), `spans()`, `_parse()`, `_graph_files()`, `self_paths()` (via `SELF_KEY`),
`WORD_RE`, `_names()`.

## Work order

1. **Doc paths (R1, R2, R4 for needles).** Red: rewrite the old R11f test, add
   `test_a_top_level_folder_name_selects_nothing` and `test_a_skill_folder_name_still_selects`.
   Green: `_inner()` in `select()`'s text loop.
2. **Folder listings (R3, R4).** Red: `test_a_folder_listing_selects_the_files_it_lists`,
   `test_a_reference_edit_on_this_repo_is_bounded`. Green: `lists()` and its readers, called from
   the text loop.
3. **Bound modules (R5–R7).** Red: `test_a_bound_module_waits_for_its_reach`,
   `test_this_repos_bound_modules`, `test_a_retro_leaf_skips_the_landing_tests`,
   `test_a_bound_module_still_widens_on_doubt`. Green: `bound_modules()`, `_entry_known()`'s
   `bound`.
4. **Loose comments (R10).** Red: `test_a_loose_comment_is_no_module_change`. Green: `_touched()`
   skips a comment line outside every definition, but for a `#!` line or one inside a PEP 723
   `# /// script` block, which still widen: they change how the script runs.
5. **Prose-only (R8, R9, R11, R12).** Red: `test_a_docstring_edit_skips_the_callers`,
   `test_a_docstring_and_code_edit_is_code`, `test_a_docstring_reader_still_runs`,
   `test_a_live_docstring_read_disables_prose`, `test_this_repos_scripts_read_no_docstring`,
   `test_a_docstring_edit_on_this_repo_is_bounded`, the no-process test extended. Green:
   `_stripped()`, the three-way `changed_names()`, `doc_readers()`, `reads_live_doc()`,
   `select_names()`'s `prose`. Starters now follow from code names alone: a diff whose
   definitions are all prose-only, or that touches nothing, no longer trips `_entry_known()`.
6. **Docstring (R13, R14).** Rewrite rule (b), rule (e) and "any other path" in the module
   docstring; extend `test_the_docstring_states_the_bounded_rules`.

## Tests

| Req | Test |
| --- | --- |
| R1 | `test_a_top_level_folder_name_selects_nothing` |
| R2 | `test_a_skill_folder_name_still_selects` |
| R3 | `test_a_folder_listing_selects_the_files_it_lists` |
| R4 | `test_a_reference_edit_on_this_repo_is_bounded` |
| R5 | `test_a_bound_module_waits_for_its_reach`, `test_this_repos_bound_modules` |
| R6 | `test_a_retro_leaf_skips_the_landing_tests` (leaf `_spec_band`; reader `_lean_out`, which `cmd_retro` reads and `cli_retro` reads it: two hops) |
| R7 | `test_a_bound_module_still_widens_on_doubt` |
| R8 | `test_a_docstring_edit_skips_the_callers`, `test_a_docstring_and_code_edit_is_code` |
| R9 | `test_a_docstring_reader_still_runs` |
| R10 | `test_a_loose_comment_is_no_module_change` |
| R11 | `test_a_live_docstring_read_disables_prose`, `test_this_repos_scripts_read_no_docstring` |
| R12 | `test_a_docstring_edit_on_this_repo_is_bounded`, `test_select_names_runs_no_process` |
| R13 | the existing `test_an_unmapped_path_runs_everything`, `test_a_missing_input_runs_everything`, `test_main_prints_the_selection_one_a_line`, unchanged |
| R14 | `test_the_docstring_states_the_bounded_rules` |

Figures measured on this checkout before the change (74 test files): `docs/REFERENCE.md` selects
45; `_spec_band` in `retro.py` selects 22 (with `test_train.py` and `test_land.py`, through rule
(e)'s no-`main()` clause), 7 without the process-starting tests; `cmd_verdicts` through
`select_names` selects 34. After the change: see *Figures after*, below.

## Figures after

Measured on this checkout as built (74 test files):

- `docs/REFERENCE.md`: 19, down from 45. None of `test_train.py`, `test_land.py`,
  `test_archive.py`, `test_factory_loop.py` or `test_autopilot.py`. One file is picked by a
  listing alone: `test_board.py`, whose `(ROOT / top).rglob("*")` reads every doc.
- `retro.py`'s `_spec_band` (R6's leaf): 14, down from 22, with neither landing test: `ALWAYS`,
  `test_retro.py`, this change's own test file, which names it, and since round 1 the tests that
  read every script through a listing. `_lean_out`, which `cmd_retro` reads, still picks both
  landing tests, through `cli_retro`.
- `factory.py`'s `cmd_verdicts` prose-only (R12): 27 after round 1 (22 in round 0), `ALWAYS`
  included and `test_round_tests.py` not counted. As a code change it picks 35 on this
  checkout (327 measured 51 of 73).
- `guide/review.md`: 11, `test_feature_map.py` among them (round 1).

**Departure from the spec: R12's cap.** The spec caps the prose-only figure at 20. R9's rules
picked 22 in round 0, each for a reason R9 names, and round 1's source readers through a
listing (below) raise it to 27. The build pins `PROSE_CAP = 27`, under the `[default]` decision
D1.

**Round 1.** The review found the narrowing dropped tests a change can affect; each fix widens:

- A module function's parameter reads as what the module's calls pass it (`_arguments()`,
  a caller's own parameter passed on read through its callers, and, since round 2, a name the
  calling function assigns, a local or a loop's name, read as what it assigns), so `_prose_files(root)` called
  as `_prose(ROOT)` lists the checkout; `tmp_path` stays scratch.
- A folder part it can't read is `**`, any folders under the parts before it (`_exact()`); a
  tuple, list or set of folders is each; a name a listing binds (`for d in X.iterdir()`) is any
  folder under `X`. Folders are placed by depth: a test's own `__file__` is `tests/<file>`, so
  `ROOT` is the root exactly, and a module's `__file__` is `**/<file>` (`_up()`).
- `reads_source()`: a test reading a script as a file, by a path naming it or through a
  listing holding it, runs on any change to that script; `reads_doc()` adds it to R9, and a
  loose comment now runs the `reads_doc()` tests too.

**As built beyond the design.** A `#!` line and the PEP 723 `# /// script` block stay
module-level changes under R10 (`_inert()`), since they change how a script runs. A `#` line
inside a statement that isn't a definition (an `if __name__` block, a module docstring) still
widens, since it may be in a string. A changed script with no code-changed definition (all
prose-only, or a loose comment alone) no longer trips `_entry_known()`, which R8 and R10
require.

## Rollback

`git revert` of the change's commit undoes all of it: the selector is read in place by
`round-check.sh`, writes nothing and publishes nothing. Nothing outside the repo changes.
