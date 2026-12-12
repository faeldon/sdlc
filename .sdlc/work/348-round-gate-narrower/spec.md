---
id: 348
slug: round-gate-narrower
kind: spec
created: 2026-12-12
updated: 2026-12-12
---

# 348 — The round gate runs only the tests a change can reach · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

All the new tests are in `tests/test_round_tests.py`. The scratch-repo tests use its `repo` fixture. The "this repo" tests call the selector on `ROOT` with no git call, like `test_the_selection_on_this_repo_is_bounded`.

**Doc paths (rule "any other path")**

R1. A changed text path is matched by its full path, by its file name, and by folder names below the top level only. The top-level folder never counts as a word. For a path under `plugins/factory/`, that prefix is removed first, so its next folder counts as the top level.
- `test_a_top_level_folder_name_selects_nothing` fails if a scratch test with `WHERE = "docs"` (a string) or `# the docs reviewer` (a comment) is selected by a change to `docs/other.md`.
- The same test fails if `plugins/factory/README.md` selects a test that only says `factory`.

R2. A folder name below the top level still counts as a word.
- `test_a_skill_folder_name_still_selects` fails if a change to `skills/ship/SKILL.md` stops selecting a scratch test holding `skill("ship")`.

R3. A test that lists a folder still runs when a changed path is one of the files that listing returns. A listing is `glob`, `rglob`, `iterdir`, `os.listdir`, `os.scandir` or `os.walk`.
- The folder is read from the test's code the way rule (e) reads an argv: through the names its scope, the module and the tests' helpers assign, joined by `/`, `Path(...)` or `joinpath()`.
- A folder built on a name assigned from `__file__` (`ROOT`, `FACTORY`) is in the checkout. With no folder parts after that, it is the checkout's root.
- A folder built on a parameter or a value it can't read (`tmp_path`) is a scratch folder and reads no checkout path. This matches rule (e)'s "an argv it can't read starts nothing".
- A pattern it can't read matches every file.
- `test_a_folder_listing_selects_the_files_it_lists` fails if `(ROOT / "docs").glob("*.md")` isn't selected by `docs/other.md`, or if `(ROOT / "docs").glob("*.html")` or `tmp_path.rglob("*.md")` is.

R4. On this repo, `select(ROOT, ["docs/REFERENCE.md"], <any fork>)` picks only files that are in `ALWAYS`, name `docs/REFERENCE.md` or `REFERENCE.md`, or list it under R3.
- `test_a_reference_edit_on_this_repo_is_bounded` fails on any other file.
- It also asserts that none of `test_train.py`, `test_land.py`, `test_archive.py`, `test_factory_loop.py` and `test_autopilot.py` is picked unless it names `REFERENCE.md`.

**Loaded modules (rule e)**

R5. A script with no top-level `main()` and no top-level `if __name__ …` block counts as *bound* when another file in the call graph has a top-level `<name> = <loader>()`, and `<loader>` is a top-level function there whose body holds the script's file name as a string constant.
- In this repo that covers `retro.py`, `closing.py`, `updates.py`, `ci_reading.py`, `upstream.py`, `metrics.py` and `factory_records.py` (bound by `sdlc.py`), `indicators.py` (bound by `retro.py`), and `evidence.py`, `landing.py`, `run_state.py`, `parking.py`, `holding.py` and `autopilot.py` (bound by `factory.py`).
- For a bound script, `_entry_known()` is true when every changed definition still exists. The bounded reach then decides whether the tests that start a process run, as it already does for `sdlc.py`.
- `board.py` (loaded lazily, never bound to a name) and the trackers (loaded through an f-string) are not bound, so they widen as today.
- `test_a_bound_module_waits_for_its_reach` fails if, in a scratch repo, editing a leaf function of a module bound by `scripts/app.py` selects a test that starts a process, or if editing a function that a command reaches stops selecting it.
- `test_this_repos_bound_modules` fails if the list above changes.

R6. On this repo, a change to a `retro.py` definition that no command or `main()` reaches within `CALLER_DEPTH` picks neither `test_train.py` nor `test_land.py`. The plan names the definition, a leaf such as `_spec_band`, after checking its reach.
- `test_a_retro_leaf_skips_the_landing_tests` fails if either is picked.
- A definition `cmd_retro` reaches still picks the tests that start a process. The same test checks this with one of its readers.

R7. A deleted definition, a module-level code change, or a script that won't parse still widens as today. `test_a_bound_module_still_widens_on_doubt` fails if deleting a bound module's function, or breaking its syntax, stops selecting the tests that start a process.

**Docstrings and comments (rule b)**

R8. A touched definition is *prose-only* when its AST, with every docstring inside it removed (its own, and those of nested functions and classes) and positions ignored, is the same on both sides. Comments and formatting are not in the AST, so an edit that changes only those is prose-only too.
- A prose-only definition selects `ALWAYS`, the tests naming it as a whole word, and the tests that read docstrings or source (R9).
- It selects no caller reached through the graph and does not by itself trigger the process-starting tests.
- `test_a_docstring_edit_skips_the_callers` fails if editing `helper`'s docstring, or a comment inside its body, selects `tests/test_caller.py`.
- `test_a_docstring_and_code_edit_is_code` fails if a docstring edit plus a code edit in the same definition stops selecting it.

R9. The tests that read docstrings or source:
- tests whose code (never a comment or docstring) reads a `__doc__` attribute or calls `getdoc`, `getsource`, `getsourcelines`, `getcomments` or `get_docstring`;
- tests whose code calls `read_text`, `read_bytes` or `open` on a path naming the changed script's file. The path is read as in R3; `<module>.__file__` names every script.

`test_a_docstring_reader_still_runs` fails if a scratch test asserting on `app.helper.__doc__` stops being selected by a docstring edit to `helper`.

R10. A changed line outside every definition that is a comment line on its side no longer counts as a module-level change.
- A module docstring, or any other change outside a definition, still does.
- `test_a_loose_comment_is_no_module_change` fails if a comment-only edit between two definitions selects `tests/test_by_file.py` or the tests that start a process.
- The same test fails if a module docstring edit stops selecting them.

R11. Widen on doubt: a definition is never prose-only while any graph file's code reads a live docstring (`__doc__` or `inspect.getdoc`). In that case, R8 falls back to today's rule. `ast.get_docstring` over parsed text doesn't count; `.sdlc/comment-health.py` uses it to read files as data.
- `test_a_live_docstring_read_disables_prose` fails if a scratch script reading `helper.__doc__` still leaves `helper`'s callers' tests unselected.
- `test_this_repos_scripts_read_no_docstring` fails if this repo stops qualifying.

R12. On this repo, a prose-only change to `factory.py`'s `cmd_verdicts` picks at most 20 test files, `ALWAYS` included, against 51 of 73 today (327's figure).
- `test_a_docstring_edit_on_this_repo_is_bounded` fails above the cap.
- The plan measures the real count and pins it as the cap if lower.
- `select_names()` takes the prose-only names as a separate argument and still runs no process (`test_select_names_runs_no_process` extended).

**Shape**

R13. `main()` still prints `tests/` on any error or missing input, and `WIDEN` is unchanged. The existing `test_an_unmapped_path_runs_everything`, `test_a_missing_input_runs_everything` and `test_main_prints_the_selection_one_a_line` pass unchanged.

R14. The module docstring describes the three narrowed rules. `test_the_docstring_states_the_bounded_rules` is extended to assert it names `prose-only`, `bound`, and a folder listing (`glob`). The old R11f test, which asserted a parent-folder match on `docs`, is rewritten to R1–R3's rules.

## Design

Everything is in `.sdlc/round-tests.py`. Nothing outside it changes but its tests.

**Doc paths.** In `select()`, the text-path loop's list of needles becomes `[path, pure.name, *inner]`, where `inner` is the folder parts after the first, once a leading `plugins/factory/` is removed. A second check, `lists(text, path, helpers)`, adds the tests whose code lists a folder holding the path (R3). It walks each scope the way `_starts()` does, taking its scope's names through `_assigned()` and the helpers' shared names from `runners()`. For each listing call it reads the receiver through `_strings()`, and the pattern from the call's first argument.

To tell a checkout path from a scratch one, a receiver counts as rooted in the checkout when the names it's read through come from `__file__`. This is the same test `self_paths()` makes, extended to accept `.parent`/`.parents` for this purpose. The folder string is matched against the changed path's folder from the end, so `ROOT / "agents"` matches `agents/` and also `plugins/factory/agents/`, which only widens. The pattern is matched with `PurePosixPath.match` against the path relative to that folder: `glob` relative, `rglob` and `os.walk` at any depth, the others direct children only. All of it is stdlib.

**Bound modules.** `bound_modules(root)` reads each graph file's top-level `Assign` of a bare call to a top-level function, and keeps it when that function's body holds a constant ending in `<stem>.py` for a script with no `main()` and no `__main__` block. `_entry_known(file, changed)` gains a `bound` argument: for a bound script it skips the `main` test and keeps `changed <= defined`.

The graph already follows `retro.<name>` and `landing.<name>`: `references()` takes the attributes of chains rooted at a module-level name, and `retro`/`landing` are module-level in their loaders. So the bounded reach from a bound module's definition reaches the loader's commands exactly as far as `sdlc.py`'s own definitions do. This answers the intent's second question: the reach was rule (e)'s "no top-level `main()`" clause, true of `retro.py` on every change, not the name graph and not a hub.

**Prose-only.** `changed_names()` returns three things: code names, prose names, and loose. For each touched definition it compares `ast.dump(_stripped(node), include_attributes=False)` on both sides, where `_stripped` drops the first string `Expr` of every function and class body inside the node. It is prose-only only when both sides parse, both define it, and the dumps are equal. In `_touched()`, a non-blank line outside every definition whose text starts with `#` doesn't set `loose`.

`select()` passes code names on as today. Prose names go to `select_names(root, names, starters, prose=…)`, which adds `ALWAYS`, the tests naming a prose name as a word, and `doc_readers()` (R9). `doc_readers()` is computed only when `prose` is non-empty, and the R11 guard (`reads_live_doc(root)`, over the graph files) folds prose back into the code names when it trips.

**Docs.** The module docstring's bullets for rule (b), rule (e) and "any other path" are rewritten. `.sdlc/SDLC.md`'s *The gate and the slow gate* stays as it is: it says the selector picks "from the names the diff changed and their callers" and that "any doubt runs every test", which is still true.

## Contracts touched

- **Nothing shipped to a host.** `.sdlc/round-tests.py`, `round-check.sh` and their tests are this repo's own. A host's `round_check` is untouched, so there's no `drift`, `record`, `RETIRED_KEYS` or `TEMPLATE_READS` entry.
- **`WIDEN` and `[review] sensitive`.** `.sdlc/round-tests.py` is in both, so this change's own rounds run the whole suite and ship gives it the deep review. `WIDEN` itself doesn't change (R13).
- **The landing's gate** stays `./check.sh` in full. A miss here costs a landing round, never `main` (intent, Constraints).
- **The scripts run on Windows.** The selector gains no subprocess and no platform module. It keeps `encoding="utf-8", errors="replace"` on every read, and every path compared is POSIX (`PurePosixPath`). The selector is not under `scripts/`, but it follows the rules anyway.
- **Script dependencies.** There are none new: `ast`, `fnmatch`/`PurePosixPath` and `symtable` are stdlib, and the PEP 723 block stays `dependencies = []`. "The selector runs nothing but `git`" stays true, and `test_select_names_runs_no_process` pins it.
- **Nothing about a project or a workspace.** Scratch-repo data uses neutral names (`app.py`, `helper`, `ship`), and no path to the author's machine appears.

No invariant changes.

## Alternatives rejected

- **Drop the parent-folder match for every path.** Tests reach a skill by its folder's name (`skill("ship")`, `p.parent.name`) without naming `SKILL.md`, so that would drop tests the diff can affect, which the constraint forbids. Only the top level names nothing.
- **Keep a hand list of folders that count.** It drifts the day a folder is added. The rule "top level never, deeper always, listings by what they list" comes from the path and the test's code.
- **Count a folder name only as a string constant in code.** It still picks `test_archive.py` and `test_autopilot.py` on a docs edit (`"docs/CONTRIBUTING.md"`, `{"docs": …}` config keys) and misses nothing R3 doesn't catch.
- **Name the loaded modules in a list, or exempt `retro.py`.** That's a list by hand. R5 reads the loaders this repo already writes the same way.
- **Lower `CALLER_DEPTH` or `HUB_READERS`.** Neither was the cause on a `retro.py` change, and both would narrow what a real code change reaches.
- **Treat a docstring-only edit as no change (`ALWAYS` alone).** `test_holding.py`, `test_factory_loop.py` and `test_host_cases.py` assert on function docstrings, so they must still run (R9).
- **Compare token streams to skip comments.** The AST comparison also ignores formatting and handles docstrings in one step, and ruff still runs on every changed file in `round-check.sh`.
- **More gate slots, or marking the train tests slow and skipping them in rounds.** That treats the cost and hides coverage a change that reaches the train needs.

## Verification

Unattended, which plan.md's Tests section implements:

- `uv run --group dev pytest tests/test_round_tests.py -q`: every test passes, R1–R14's new tests included.
- `./check.sh`: green. Ruff, the formatter check, the full suite and both `claude plugin validate --strict`.
- `SDLC_CHANGED=docs/REFERENCE.md SDLC_FORK=$(git merge-base main HEAD) uv run --quiet --script .sdlc/round-tests.py`: prints `ALWAYS` plus only files naming `REFERENCE.md` or listing it. None of `test_train.py`, `test_land.py`, `test_archive.py`, `test_factory_loop.py` or `test_autopilot.py` appears unless it names `REFERENCE.md`.
- The plan records the R12 count for `cmd_verdicts` and the R6 definition's picks as the figures the intent asked for, next to today's 51 of 73.

The person's, after landing: the next factory rounds on a `retro.py` or docs change in this repo show a gate attempt well under the 20–22 minutes 341–344 took, in its `build/round-<N>.gate.md`.

