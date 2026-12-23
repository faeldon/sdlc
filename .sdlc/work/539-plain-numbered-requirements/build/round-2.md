Both kept changes are fixed. The six test files I ran pass; I did not run the whole suite.

## Kept changes

- **C1, words that opened with an id emptied the spec.** Fixed.
  - One shared pattern (`REQ_LABEL`) now decides which `<n>.` lines count as `R<n>` items, and is also what an edit removes from the front of the person's words. So no words an edit writes can stop the list being read.
  - An id that is part of the sentence stays, as in `R2 (the list) reads…`, `**R2 (the list)** reads…`, `R1 (save) also…`, `R2** …` and `R2.5 is…`. A bare label such as `R2.`, `R2)` or `**R2**:` is removed.
  - The new test runs nine such openings through both a change and an add, and checks the ids and each edited item's full text.
- **C2, wrapped lines of prose counted as items.** Fixed.
  - An indented line with no list marker, under a plain item, is now that item's own text. It no longer decides how the section is read.
  - As the arbiter warned, an indented `R1.` also cut its item short. That is fixed too, and the test checks the full text, a move and a change.
  - An indented `R1.` before any `<n>.` item still counts as an `R<n>` item, so specs written that way read as they do today.

I also fixed one related fault. On a plain spec, an added item's number now follows the highest item. Before, a wrapped line opening `R30 says` would have made the next item 31.

## Broken runs

I broke each rule, saw its tests fail on an assertion, then restored the code:

- **Wrapped lines deciding the section again:** all four cases of `test_a_wrapped_line_opening_with_an_id_is_its_items_own` went red.
- **`(` and unclosed bold counting on a `<n>.` line:** six cases of `test_no_words_an_edit_writes_unread_a_plain_list` went red.
- **Labels no longer removed:** that test's other three cases, the four labelled cases of `test_change_keeps_a_plain_number`, and `test_amend_adds_a_plain_number_to_a_plain_list` went red.
- **Indented `R<n>.` ending an item again:** the `R1. Then.` case went red.
- **Indented ids before the list ignored:** both indented cases of `test_a_plain_list_beside_an_id_is_no_requirement` went red.
- **Added item's number:** I didn't break this one separately. Its new assertion failed before the fix (`R31` instead of `R4`).

## Left as they are

- **Unindented wrapped lines:** one opening `R1) …` still makes a plain spec read as empty, so the run stops for a hand edit, as it does today. It can't be told apart from a real `R1)` item.
- **Close's own count:** the review says `metrics.requirements()` still reads the items past an indented wrapped line. That holds for `R1 (…)`, but for `R1)` and `R1.` it returns a single `R1`. I left `metrics.py` alone and put it in `notes.md`.

`plan.md` now describes both rules.

- FINDING: `metrics.requirements()` counts an indented wrapped line opening `R1.` or `R1)` as an item, so close would record `requirements=1` for a plain-numbered spec that holds one. This was there before this change and affects only the recorded number.

## Evidence

```
$ uv run --group dev pytest -q -n 4 tests/test_factory_loop.py tests/test_supervisor.py tests/test_skills.py tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
```
