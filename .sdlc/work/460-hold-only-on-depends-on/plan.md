---
id: 460
slug: hold-only-on-depends-on
kind: plan
created: 2026-12-19
updated: 2026-12-19
---

# 460 — A change holds for another only on depends_on, and a same-code overlap is a signal · plan

> Written after reading `plugins/factory/scripts/holding.py` (`waits_on()`, `held_question()`,
> `release_state()`, `cmd_hold()`), `tests/test_holding.py`, the factory README's hold
> paragraphs and `runs/held.md` row, and the build skill's *What the change waits on*, *A hold
> whose yes approved the run* and *With a `hold`*.

## Files to change

- `plugins/factory/scripts/holding.py`: change `waits_on()`'s `hold` expression to
  `depends_on` or `unread` alone; add `same_code(wait)`; change the wording in `held_question()`
  through `_overlaps(ws, closed)` (built as a module-level helper next to `wait_text()`, not the
  spec's inner `where()`, so both of the question's clauses share it). The helper splits `ws`
  into the same-code and other overlaps. With no same code it gives today's words. With only
  same code it gives `in the same code as <change>'s <symbols>`. With both it names each group
  with its own words, so an overlap that isn't the same code is still worded `not in the same
  code` (R6). Also make `release_state()`'s `new` read only waits whose `hold` is true, and
  rewrite the docstrings (module, `waits_on()`, `held_question()`, `release_state()`) and
  `cmd_hold()`'s `seen` comment. The measure (`overlap_of()`, `wait_text()`, `wait_lines()`)
  stays as it is.
- `tests/test_holding.py`: rewrite the 302 R6, R8 and edge-case tests and the two `SEEN:` tests.
  Flip `hold` to `False` in the R3 measure tests. Add
  `test_a_same_code_overlap_asks_yes_first_and_says_so`. Add three `RELEASE_CASES` and an
  `unread` assertion.
- `plugins/factory/README.md`: the hold paragraph (about lines 45–54), the released-hold
  sentence (about line 69) and the `runs/held.md` row.
- `plugins/factory/skills/build/SKILL.md`: *What the change waits on*, *A hold whose yes
  approved the run*, *With a `hold`*. No bash block changes, so no `allowed-tools` rule moves.
- `.sdlc/work/460-hold-only-on-depends-on/checks.md` (new): *The hold rule where it is read*
  (R10).
- Untouched on purpose: `autopilot.py`, since autopilot never reads `waits_on()` (spec, Design);
  `factory.py`, whose `SEEN_RE` comment still holds; and `factory_records.py`.

## Work order

1. **The rule (R1, R2, R3).** First rewrite the `waits_on()` tests so they expect `hold: false`
   for the same code, `true` for `depends_on` and unread, and `false` for a deleted path. They
   should fail. Then change the one expression and the `waits_on()` docstring. Run the tests by
   name.
2. **The question's words (R4, R5, R6).** Write the new R4 test and rewrite the mixed-wait test.
   They should fail on the words. Then add `same_code()` and `where()` in `held_question()`,
   and update its docstring. R5's test passes unedited.
3. **The release (R7, R8, R9).** Add the three `RELEASE_CASES` and the unread assertion, and
   rewrite the two `SEEN:` tests. The new-edits and same-code cases should fail on `starts`.
   Then filter `new` by `hold`. Update `release_state()`'s docstring and `cmd_hold()`'s comment.
4. **Where the rule is read (R10).** Rewrite the module docstring, the README and the build
   skill. Write `checks.md` and run its block. Run the `test_holding.py` doc pins and
   `tests/test_modules.py`.
5. Run `ruff check` and `ruff format --check` on the touched files, and the whole of
   `tests/test_holding.py`.

## Tests

- R1: `test_a_hold_is_offered_only_for_depends_on` (rewritten).
- R2: `test_an_unread_path_holds_and_a_deleted_one_is_measured` (rewritten).
- R3: `test_an_edits_wait_carries_its_overlap`, `test_the_diff_is_read_against_the_fork_in_its_old_lines`
  and `test_a_users_diff_config_changes_no_hunk`, with `hold` now `False`;
  `test_each_wait_is_shown_with_its_measure` unedited.
- R4: `test_a_same_code_overlap_asks_yes_first_and_says_so` (new).
- R5: `test_a_small_overlap_asks_yes_first_and_takes_the_hold_typed`, unedited.
- R6: `test_a_mixed_wait_holds_only_on_depends_on` (rewritten).
- R7, R8: `RELEASE_CASES` (`new edits wait` now starts, plus `new same-code wait` and
  `new depends_on wait`), and an `unread` assertion on `release_state()` in the same test.
- R9: `test_seen_names_every_overlap_the_yes_saw` and
  `test_a_mixed_wait_releases_once_the_holding_change_closes` (both rewritten);
  `test_an_approving_hold_records_its_run_and_is_vouched` unedited.
- R10: the `checks.md` section; `test_the_hold_rule_is_stated_where_it_is_read`,
  `test_the_holding_docstring_holds_the_rules` and `test_the_docs_point_to_the_holding_module`
  still pass.

## Rollback

`git revert` undoes everything. Nothing is written outside the repo, and no record changes shape.
A `runs/held.md` written under this change carries `SEEN:` lines that may now list same-code
overlaps. After a revert, those changes read as weighed, the same as before, so such a hold
releases while they are still open. That is the behaviour this change brought in, and it does
no harm.
