---
id: 336
slug: round-selector-reach
kind: plan
created: 2026-12-11
updated: 2026-12-11
---

# 336 — A round gate on a shared script runs the tests that change can reach, not most of the suite · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `.sdlc/round-tests.py`: new `CALLER_DEPTH`, `HUB_READERS`; new `_bounded()` beside the
  unbounded `_reach()` (kept for `runners()`; `callers()`, left with no user, is removed in
  round 2); new `reach(root, names)` giving
  the bounded set from one parse of `_graph_files()` (as built, after D1: rule (e) reads the
  bounded reach, so the full one isn't computed); new `argv_strings(text)`; new `select_names(root, names,
  starters_always=False)` holding the name-following half of `select()`; `select()` keeps the
  git half (`changed_names()`, the loose-script file-name rule, text paths) and calls
  `select_names()`, passing whether any changed script is loose, has no top-level `main()`, or
  no longer defines a changed name (`_entry_known()`, round 2: a deleted `@command` is read by
  nothing, so the graph can't tell);
  the module docstring states the new rules. `callers()`, `commands()`, `_reach()`,
  `starts_script()`, `runners()` reused unchanged.
- `tests/test_round_tests.py`: the R1, R3, R4, R5, R6, R8, R9 tests; R2's renamed test; the
  corpus as data (`CORPUS`, `KNOWN_MISSES`).
- `.sdlc/work/336-round-selector-reach/notes.md` (new): the before/after table, hubs, corpus.
- Untouched: `round-check.sh`, `scripts/`, `plugins/factory/`, `.sdlc/config.toml`, `SDLC.md`.

## Work order

1. **Bounded reach (R1, R2).** Tests on the scratch repo first (three-hop caller not picked; a
   hub's reader at hop 1 not followed; a changed hub's direct caller picked), then
   `_bounded()`/`reach()`, and swap `callers()` for the bounded set in `select()`'s code-name
   rule. Rename R2's test.
2. **Argv quotes (R3).** Tests (non-argv positions not picked; `run_script(root, "tidy")` and
   `argv = ["tidy"]` picked), then `argv_strings()` and the quoted rule on it, over the bounded
   reach's commands.
3. **`select_names()` and R4.** Tests (process-starting test not picked for a change no command
   or `main` reaches in a `main`-holding script; picked when a `@command` reaches it), then
   `select_names()` and `select()` calling it with the loose/no-`main` flag.
4. **R8, R9.** The no-process test and the docstring test; the docstring.
5. **R5.** (As built: the caps couldn't be met at depth 2 under R4 as worded; D1 moved R4 to
   the bounded reach and set the caps to its counts, 21, 13, 24, 8, 61, 38. The bound test
   leaves out `tests/test_round_tests.py` itself, which names all six as its data.) Measure the six definitions on `ROOT`, tune `CALLER_DEPTH`/`HUB_READERS` only if
   needed (recorded in `decisions.md`), write the bound test.
6. **R6.** Extract the corpus once by git reads (gate records with `Verdict: FAIL` in 321–335,
   their failing test files, each change's landed definitions via `changed_names()` against
   the landed commit's parent in a throwaway worktree outside the repo), commit it as data;
   the parametrized test and the `KNOWN_MISSES` test.
7. notes.md table.

## Tests

- R1: `test_a_caller_past_caller_depth_is_not_followed`, `test_a_hub_reached_is_taken_but_not_followed`,
  `test_a_changed_hub_still_takes_its_direct_callers`.
- R2: existing `test_a_changed_function_selects_its_tests_and_its_callers_tests`, renamed
  `test_a_caller_through_a_chain_is_found_within_caller_depth`.
- R3: `test_a_quoted_command_counts_only_in_an_argv_position`, plus the existing `main(["tidy"])`.
- R4 (D1: on the bounded reach): `test_a_process_starting_test_waits_for_an_entry_point`, with a
  command three hops up; existing R11e tests unchanged.
- R5: `test_the_selection_on_this_repo_is_bounded` (parametrized over the six).
- R6: `test_a_window_failure_is_picked` (parametrized over `CORPUS`), `test_the_known_misses_are_bounded`.
- R7: the listed existing tests, unchanged.
- R8: `test_select_names_runs_no_process`; `tests/test_windows.py` as is.
- R9: `test_the_docstring_states_the_bounded_rules`.

## Rollback

`git revert` of the change's commit restores the old selector whole. Nothing is written outside
the repo: the corpus extraction's throwaway worktree is removed after use and nothing in it is
kept. A round gate missing a test only defers its failure to the landing tip's full `check`.
