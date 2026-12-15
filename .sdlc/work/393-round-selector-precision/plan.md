---
id: 393
slug: round-selector-precision
kind: plan
created: 2026-12-15
updated: 2026-12-15
---

# 393 — Narrow the round-test selector to the scripts, commands and helpers a test actually uses · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `.sdlc/round-tests.py`: every rule below; the module docstring (R13).
- `tests/test_round_tests.py`: the new R1–R8 tests, R10's caps, R13's words; the unmapped-path
  parameters lose `tests/factory_helpers.py` (now a helper, R7) and gain `tests/sub/helper.py`.
- `.sdlc/work/393-round-selector-precision/notes.md` (new): the replay table (R14), and what's
  left for later.
- `.sdlc/work/393-round-selector-precision/checks.md` (new): `## The replay is recorded` (R14).
- Not touched: `round-check.sh`, `.sdlc/round-corpus.py` and its JSON, `CALLER_DEPTH`,
  `HUB_READERS`, `KNOWN_MISSES`, every existing cap.

Reused rather than re-derived: `references()` (each definition's own and read names),
`_strings()` (an argv's strings), `_scoped_calls()` and `_arguments()`/`_foreign_spellings()`/
`_foreign_callee()` (what a caller passes a helper), `_helper_scopes()`, `_bound_modules()`'s
reading of a top-level `X = F()` binding, `_names()` (whole-word naming), `_reach()`'s fixed
point. `starts_script()` stays today's yes/no, so `starters` (R11) is exactly today's set: a test
it says starts a script but whose script the new reading can't place starts *any* script.

## Work order

1. **Helpers (R7, R8).** `kind()` gives `helper` for a top-level `tests/<name>.py` that is neither
   `test_*.py`, `conftest.py` nor `__init__.py`. `select()` hands each to `_helper_readers()`: the
   closure of tests' helpers naming a member as a whole word (an import names it), then the test
   files naming any member's stem or file name, and `ALWAYS`; `[WHOLE]` when a test file or helper
   won't parse, `conftest.py` names a member, or the helper won't parse on either side.
2. **Per-script reach (R2) and entries (R1).** `_owned_index(graph)`: each name's readers as
   `(file, name)` pairs, its fan-in, its definers; cached on the texts. `_bounded_owned()` walks it
   as `_bounded()` walks names (same depth and hub rule, its names' projection the same), from the
   changed names placed in their own script (`select()`) or every definer (`select_names()`).
   `commands()` becomes `{script: {definition: command}}`. Entries: `{script: {"main" | "all" |
   command names}}`.
3. **Which script a test starts (R1, R3, R4).** `_strings(…, starting=True)` reads `X.__file__` as
   the script `X`'s assigned loader call reads to (its arguments, through names bound to calls),
   and a script's own-path constant (`_self_paths()`, now `{name: scripts}`) as its script; any
   other as `ANY_SCRIPT`. `LOST_SCRIPT` becomes `--script <any script>`, so a real `--script` flag
   is told from a lost join. `_argv_reading()` maps each starting call to `{script: commands}`: a
   word that is (or ends in) a tracked script names it; `--script`, an untracked script path or the
   marker with none named is any script.
4. **Which command (R6).** The command position: the next word in the same string, else the argv
   element after the script's, a starred literal's first element, a name's values read so; empty,
   unreadable or a `-` flag is any command. A tests' helper that starts a script directly is read
   per test file with the values that file passes it (`_arguments(tree, foreign)`); a helper that
   only reads one, or is read without a call, is any script, any command.
5. **Carried changes (R5).** Each changed script with a code change (`select()`), or each script
   defining a changed name (`select_names()`): every graph script's definitions whose code (not a
   docstring) holds its file name as a whole word, but for a binding loader (`X = F()` at the
   top level, which the name graph already follows through `X.<name>`), reached unboundedly; a
   module-level non-definition holding it makes that script `all`.
6. **Selection.** `starters` keeps today's set; otherwise a test file runs for a reached entry when
   it starts that script (or any) and the entry is `main`/`all`, its command set is any, or meets
   the reached commands. `run & argv_strings()` stays.
7. **Docstring (R13), caps (R10).** Measured as built.
8. **Replay (R14).** A scratch script outside the repo, run against each of the last 20 `Close`
   commits' landed trees in a scratch worktree, before (the base's selector) and after (this one);
   timings from one `--durations=0` run. Table, totals and commands into `notes.md`. As built,
   the changed paths are the landed diff less the change folders (`--no-renames`, `.sdlc/work/`
   left out), as `factory.py`'s `_changed_with_fork()` tells a round's gate: with the folder in,
   its `.md` files' text readers picked nearly every test on both sides, which no round sees.

## Tests

- R1 `test_a_test_starting_one_script_skips_anothers_entry`; R2 that test and
  `test_a_name_two_scripts_define_reaches_both`.
- R3 `test_a_test_that_runs_a_script_whole_follows_every_script` (unchanged),
  `test_an_unknown_script_start_still_follows_every_script`.
- R4 `test_an_own_path_attribute_names_its_script`.
- R5 `test_a_script_starting_another_carries_its_change`.
- R6 `test_a_test_running_another_command_is_skipped`,
  `test_a_helper_runner_reads_its_callers_command`, `test_an_unread_command_runs_on_any_command`.
- R7 `test_a_changed_helper_picks_its_importers`; R8 `test_an_unmapped_path_runs_everything`'s
  parameters, `test_a_helper_it_cant_follow_widens`.
- R9 `test_a_window_failure_is_picked`, `test_the_known_misses_are_bounded`, unchanged. As
  built, `KNOWN_MISSES` loses 343's `tests/test_adoption.py`, which step 5 now picks
  (`metrics.py`'s change carries into `guard.py`'s `main()`); no entry is added.
- R10 `test_the_selection_on_this_repo_is_bounded`'s new rows, and
  `test_a_helper_change_on_this_repo_is_bounded`.
- R11 `test_a_process_starting_test_waits_for_an_entry_point`,
  `test_a_bound_module_still_widens_on_doubt`, `test_a_missing_input_runs_everything`, unchanged;
  `test_a_retro_leaf_skips_the_landing_tests` unchanged, which pins step 5's loader exception.
- R12 `test_select_names_runs_no_process`, `test_a_second_selection_parses_nothing`,
  `test_the_cache_follows_an_edited_file`, unchanged.
- R13 `test_the_docstring_states_the_bounded_rules`, three more words.
- R14 the `checks.md` section `## The replay is recorded`.

## Rollback

`git revert` undoes all of it: the selector writes nothing and only this repo's round gate reads
it. The replay's scratch worktrees live under the git common dir and are removed after it runs
(`git worktree remove --force <path>` for any left behind).
