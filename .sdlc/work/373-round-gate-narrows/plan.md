---
id: 373
slug: round-gate-narrows
kind: plan
created: 2026-12-14
updated: 2026-12-14
---

# 373 — Make a round gate run what its round changed, and measure what it misses · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `.sdlc/round-tests.py`: R1 in `_touched()`/`changed_names()` and `_stripped()`'s module
  docstring; R4 `_shared_name_read()` and the shared-name set in `select()`; R5–R7 in
  `_arguments()` (an env of the names a passed value reads, and calls into a helper module),
  `_scoped_calls()` (merges the env, appending), `_starts()` (rebuilt on `_scoped_calls()`, so it
  reads parameters), a new `helper_params` product used by `runners()` and a new
  `helper_listers()` for the text loop; R8 `_joined(sides, sep, lost)`, `_strings()`,
  `_folders()`, `reads_source()`; R12 `functools.lru_cache` on `_parse`, `spans`, `references`,
  `code_names`, `argv_strings`, and a text-keyed cache for the whole-root products; R14 the
  module docstring.
- `.sdlc/round-corpus.py` (new): the corpus drawn from history, git reads alone (R9, R11).
- `.sdlc/round-corpus.json` (new): its output on this repo (R10).
- `tests/test_round_tests.py`: the new tests below; `CORPUS` read from the JSON, the hand list
  removed; `("command_parts", …)` in the caps; `test_a_loose_comment_is_no_module_change` loses
  its module-docstring assertions, which R1 reverses and its own test now holds.
- `tests/test_windows.py`: `.sdlc/round-corpus.py` in `SCRIPTS` (R15).
- `.sdlc/work/373-round-gate-narrows/checks.md` (new): R14's grep.
- `.sdlc/work/373-round-gate-narrows/notes.md` (new): D1's measurements, the caps before and
  after, the durations before and after.

Reused, not re-derived: `_touched()`, `HUNK_RE`, `kind()`, `spans()`, `_folders()`, `_exact()`,
`_assigned()`, `_reach()`, `_scoped_calls()`; the corpus script loads the selector by path for
`_touched()`, `HUNK_RE`, `kind()` and `_graph_files()`. Its base branch reading copies
`.sdlc/function-heat.py`'s `base_branch()` (`[git] base`, else `main`, else `origin/HEAD`'s).

## Work order

1. **D1 recorded** (measured before any edit): `notes.md` holds each replay's count and the rule
   that fired.
2. **R8**, `_joined()`'s marker: test, then the `lost` argument, `_strings()`, `_folders()`,
   `reads_source()`.
3. **R1**, a module docstring is prose: test, then `_touched()` reads a line in a module
   docstring (body[0], an `Expr` of a `str` constant) as `comment`, and `changed_names()` turns
   that back into `loose` when the module's non-definition code (`_module_code()`, docstring
   removed) differs between sides. The old loose-comment test's docstring lines move here.
4. **R2 and R3's new cap**: the evidence-leaf test and `("command_parts", 8)` (measured 8 today,
   below `evidence_problems`' 21); a pin, green from the start.
5. **R6**: `_starts()` rebuilt on `_scoped_calls()`, so a test file's own function's parameter
   reads what the file passes it.
6. **R7**: `_arguments()`'s `expand()` returns an env of each name the passed value reads, resolved
   in the caller (its locals, its own parameters, its module), and `_scoped_calls()` appends it
   to the callee's names; the four shapes join `WIDE_LISTERS`.
7. **R5**: `_arguments()` takes the helper modules' functions; `helper_params(root)` gathers what
   every test file passes each helper function; `runners()` reads `_starts()` of a helper with
   those parameters, and `helper_listers(root, path)` names the helper functions whose listings,
   read with those parameters, hold `path`, to a fixed point through the helpers' readers, which
   the text loop adds to the tests reading one.
8. **R4**: one `git ls-files` in `select()`; a non-top-level text path whose file name another
   tracked path has is matched by `_shared_name_read()` instead of its bare name. A top-level path
   keeps the bare name (its readers join it onto the checkout's root, which R4's rule doesn't
   count), which only widens.
9. **R12, R13**: the caches, then the two tests; `test_select_names_runs_no_process` still holds.
10. **R9, R11, R15**: `.sdlc/round-corpus.py` and its tests on a scratch history, its attempt split
    pinned to `read_gate_file()`, then `SCRIPTS`.
11. **R10**: draw `.sdlc/round-corpus.json`, read it into `CORPUS`, set `KNOWN_MISSES` from what
    the selector misses, each with its reason; stop and ask if they pass a fifth.
12. **R14 and R3**: the docstring and `checks.md`; measure every cap with all of it in, and the
    durations, into `notes.md`; stop and ask if a cap would rise.

### As built, where it departs

- R12's whole-root products are keyed on the texts they read alone, never the root's path: the
  result depends on nothing else, and the spec's point (no path, time or git call) holds. Beyond
  the products the spec names, the set of process-starting tests (`_starting()`), and
  `_assigned()` and `_arguments()` on a cached tree's node, are cached too: without them a repeat
  selection still took 2–6 s re-walking cached trees.
- `_starts()` is now a filter over `_scoped_calls()`, and `_scoped_calls()` over a new
  `_scoped_nodes()`, which R4's `_shared_name_read()` walks.
- R1 adds a fifth value to `changed_names()`, whether the module docstring was touched, so a live
  docstring read (`reads_live_doc()`) makes it loose again; `_touched()` gains a fourth.
- `test_a_loose_comment_is_no_module_change` lost its two module-docstring assertions, which R1
  reverses; `test_a_module_docstring_edit_is_prose` holds both shapes now, read the other way.
- R10's known misses are three of 24; `PROSE_CAP` is 28, not 27 (a decision in the report).
- Round 2, by the person's direction (R1 in `decisions.md`): `kind()` reads a non-Python file in
  a folder under `tests/` as `text`, so a fixture or a recorded prompt runs its readers, not the
  suite; `test_a_test_fixture_is_read_as_a_text_path`, and `test_an_unmapped_path_runs_everything`
  now lists `tests/fixtures/a.py` and `tests/data.txt` in its place.

- Round 2's rework (`reviews/round-1/verified.md`): a name a passed value reads is given to the
  callee under a caller-qualified name (`d@test_it`, `_renamed()`), so a callee's own parameter
  of the same name never hides it; R4 also picks a test reading a tests' helper's function that
  reads the shared-name file by its path (`helper_path_readers()`), as `_upgraded()` reads the
  templates; `_helper_trees()` is gone.

## Tests

All in `tests/test_round_tests.py` unless named.

- R1: `test_a_module_docstring_edit_is_prose`.
- R2: `test_an_evidence_leaf_picks_the_evidence_readers`.
- R3: `test_the_selection_on_this_repo_is_bounded` with `command_parts`; `PROSE_CAP` unchanged.
- R4: `test_a_shared_file_name_matches_by_its_path`, `test_the_factory_readme_picks_its_readers`.
- R5: `test_a_helper_parameter_is_read_from_its_callers`.
- R6: `test_a_starting_parameter_is_read_from_its_callers`.
- R7: `test_a_listing_it_cant_read_fully_widens` with four new `WIDE_LISTERS`.
- R8: `test_a_joined_overflow_still_names_a_script`.
- R9: `test_the_corpus_is_read_from_gate_records`.
- R10: `test_a_window_failure_is_picked` over the JSON, `test_the_known_misses_are_bounded`.
- R11: `test_the_corpus_reads_gate_records_as_the_factory_does`.
- R12: `test_a_second_selection_parses_nothing`.
- R13: `test_the_cache_follows_an_edited_file`.
- R14: `checks.md`, `## The selector states its narrowed rules`.
- R15: `tests/test_windows.py`'s existing per-script tests, over the new `SCRIPTS` entry.

## Rollback

`git revert` undoes all of it: the selector, the corpus script and its JSON, the tests. Nothing is
written outside the repo, and the landing's gate runs `./check.sh` in full throughout, so a round
picked too narrowly while this was in costs a later red, never a landing.
