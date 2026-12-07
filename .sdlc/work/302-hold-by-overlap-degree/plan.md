---
id: 302
slug: hold-by-overlap-degree
kind: plan
created: 2026-12-07
updated: 2026-12-07
---

# 302 — Offer a hold only when an open change's overlap is more than a shared file · plan

> Written by the builder after reading `factory.py`'s *what a build waits on (291)* section,
> `held_question()`, `build_preview()`, `seed_preview()`, `cmd_start()`, `cmd_seed_start()` and
> 291's tests in `tests/test_factory.py` and `tests/test_factory_seed.py`.

## Files to change

- `plugins/factory/scripts/factory.py`. In the 291 section, add `named_symbols()`, `symbol_spans()`,
  `_hunks()` (it reads the `@@` headers of `git diff -U0`) and `overlap_of()` (one shared path's
  measure). `waits_on()` gains `hold` and `overlap` on each wait, and its docstring states the
  rule. `wait_text()` is new beside `wait_lines()`, which now uses it. `held_question()` splits the
  waits into those that hold and those that don't, and gives `hold.first`.
  - Reused: `named_paths()` (a span it takes as a path is never a symbol), `_tracked()`,
    `_sensitive()` with `risk_paths()`, and `_git()` / `_git_z()`. `_git_z()` reads a file's
    text at the fork unstripped (one field, since text holds no NUL), where `_git()`'s strip
    would shift line numbers. `_listed()` is reused too.
  - Built beyond the first draft of this plan: `DATA_SUFFIXES` (TOML, YAML and JSON files have
    no spans, as the spec's edge cases say; R3's "any other file" would have made their
    top-level keys spans), and `_string_after()`, a per-line scan that skips one-line strings
    and `#` comments. A plain toggle on `'''` lost every span after this repo's own `'''` inside
    a one-line string.
- `tests/test_factory.py`: R1 to R9 and R11's new tests. 291's whole-entry comparisons now
  compare `change` and `why`, and its `hold ==` comparisons gain `first: True` (R10).
- `tests/test_factory_seed.py`: one whole-entry `waits ==` comparison now compares `change` and
  `why` (R10).
- `plugins/factory/skills/build/SKILL.md`: rewrites the *What the change waits on* and *With a
  `hold`* paragraphs (R11).
- `plugins/factory/README.md`: rewrites the paragraph on waits (R11).

## Work order

1. **Symbols, pure** (R2, R3). Add `named_symbols()` and `symbol_spans()` with their portable
   tests. Nothing calls them yet.
2. **The measure on each wait** (R1, R4, R5, R6). `waits_on()` measures each shared path through
   `overlap_of()` and sets `hold`. Tests: `test_an_edits_wait_carries_its_overlap`,
   `test_a_named_function_the_open_change_edits_is_touched`, `test_a_rewrap_is_layout_only` and
   `test_a_hold_is_offered_only_for_the_same_code`. 291's comparisons are narrowed to `change`
   and `why`.
3. **The wording** (R7). Add `wait_text()`, and switch `wait_lines()` and the clause to it.
   Test: `test_each_wait_is_shown_with_its_measure`.
4. **The question** (R8, R9). `held_question()` holds on the holding waits only, or, when none
   hold, gives the `yes`-first form with the hold typed. `hold.first` is added, and 291's `hold ==`
   comparisons gain it. Tests: `test_a_mixed_wait_holds_only_on_the_same_code` and
   `test_a_small_overlap_asks_yes_first_and_takes_the_hold_typed`.
5. **The docs** (R11). Update the docstring, the skill and the README. Test:
   `test_the_hold_rule_is_stated_where_it_is_read`.

## Tests

- R1: `test_an_edits_wait_carries_its_overlap`.
- R2: `test_named_symbols_reads_spans_and_never_a_path` (portable).
- R3: `test_symbol_spans_cover_defs_assignments_and_sections` (portable).
- R4: `test_a_named_function_the_open_change_edits_is_touched`.
- R5: `test_a_rewrap_is_layout_only`.
- R6: `test_a_hold_is_offered_only_for_the_same_code`. It covers the evidence.py case, the
  run_state.py case, the rewrap, the same function edited, and `depends_on` alone.
- R7: `test_each_wait_is_shown_with_its_measure`, with 291's `test_the_preview_names_each_wait`
  unchanged.
- R8: `test_a_mixed_wait_holds_only_on_the_same_code`.
- R9: `test_a_small_overlap_asks_yes_first_and_takes_the_hold_typed`, in its change form and its
  seed form.
- R10: 291's tests and the train's run by name: `tests/test_factory.py`,
  `tests/test_factory_seed.py` and `tests/test_train.py`.
- R11: `test_the_hold_rule_is_stated_where_it_is_read`.
- Added in rework round 1:
  - R3: `test_a_heading_matches_a_section_or_a_whole_word` (portable), and a JS `function`
    case in the spans test.
  - R4: `test_a_hunk_is_read_at_its_old_lines` (portable),
    `test_the_diff_is_read_against_the_fork_in_its_old_lines` (a committed edit, lines shifted
    above, a pure insertion) and `test_a_users_diff_config_changes_no_hunk`.
  - The edge cases: `test_a_deleted_or_unread_path_holds`.
  - R2: wrapped italics, and italics holding code, in the `named_symbols` test.
  - R6: an edit to a named `.md` section holds.

## Rollback

`git revert` undoes all of it. `start` writes nothing new (the seed form's `shown` keeps its
keys), and `hold` and `runs/held.md` are unchanged, so no data, record or published thing outlives
a revert.
