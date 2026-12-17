---
id: 410
slug: say-one-thing-about-each-small-reading
kind: plan
created: 2026-12-17
updated: 2026-12-17
---

# 410 — A missing serves: line, the tracker's refusal and a command written message-first each read one way · plan

> Written by the builder after reading `serves_errors()`, `load_change()`, `analyze()`,
> `needs_of()`, `column()`, `serving_clause()`, the GitHub tracker's `claim()` and metrics'
> `COMMAND_RE` with its two readers (`read_events()`, `guard.active_skill()`).

## Files to change

- `scripts/sdlc.py`: `serves_errors()` returns `[]` for a missing line with a product doc, its
  `stage` parameter dropped with its one call site in `load_change()`; its docstring and the
  comment in `analyze()` say what the code now does (R1, R7).
- `scripts/retro.py`: the product pass's docstring stops calling `unlinked` "from before the doc"
  (R7). No code change: `unlinked` and `none` stay apart (R5).
- `plugins/factory/scripts/factory.py`: `serving_clause()`'s docstring says no line reads as
  `none`. No code change (R4).
- `scripts/trackers/github.py`: the refusal's tail names `` `[archive] target` `` (R8).
- `scripts/metrics.py`: `COMMAND_RE` accepts an optional leading `<command-message>` block, the
  pattern `guard.py`'s `MESSAGE_RE` uses (R9). `_words()` is reused unchanged.
- `docs/REFERENCE.md`, `skills/setup/SKILL.md` (Step 6), `skills/setup/drafts.md`: the retired
  sentences reworded (R7).
- `tests/test_sdlc.py`: the missing-line row expects no error (R1); a new `needs_of()`/`column()`
  test (R3); the own-branch test rewritten on `serves: [O9]` (R6).
- `tests/test_factory_seed.py`: `serving_clause("")` asserted beside `none` (R4).
- `tests/test_archive.py`: the refusal test asserts the new key and no `ids =` (R8).
- `tests/test_metrics.py`: a message-first command counts as a command, not a stop (R9).
- `.sdlc/work/410-…/checks.md` (new): *Docs read a missing serves: line as no problem* (R7).

## Work order

1. **serves: missing reads as no problem.** Change the parametrized row and the own-branch test,
   add the `needs_of()`/`column()` test, see them red; change `serves_errors()`; green. R2's rows
   and R5's retro assertion run unchanged beside them.
2. **The question's words.** Add the `serving_clause("")` assertion (green already: R4 pins what
   the code does), and the docstring.
3. **The tracker's words.** Add R8's assertions, red; change the string; green.
4. **Message-first commands.** Add R9's test, red; widen `COMMAND_RE`; green; run
   `tests/test_guard.py` unchanged.
5. **Docs.** Write `checks.md`, see it fail; reword the docs and docstrings; it passes.

## Tests

- R1: `test_with_a_product_doc_every_open_change_says_what_it_serves`, `(None, "plan", None)`.
- R2: that test's other rows and `test_serves_with_no_product_doc_is_an_error`, unchanged.
- R3: `test_a_missing_serves_line_is_no_need_at_build` (new).
- R4: `serving_clause("", OUTCOMES) == "serving no outcome"` in `tests/test_factory_seed.py`.
- R5: `tests/test_retro.py`'s `unlinked`/`none` assertion, unchanged.
- R6: `test_a_change_owes_serves_only_once_its_own_branch_has_the_product_doc`, rewritten.
- R7: `checks.md`, *Docs read a missing serves: line as no problem*.
- R8: `test_an_issue_number_a_local_folder_holds_is_refused`, two assertions added.
- R9: `test_a_slash_command_written_message_first_is_a_command` (new); `tests/test_guard.py`.

## Rollback

`git revert` undoes all of it. Nothing is written outside the repo: no host's intent is edited, no
trailer's format changes, and the tracker's refusal refuses the same calls.
