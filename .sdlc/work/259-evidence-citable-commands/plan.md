# 259 — Plan

> Written after reading `evidence_problems()`, `_part_exit()`, the two briefs' `## Evidence`
> paragraphs and `tests/test_evidence_record.py`'s R12 and 249 tests.

## Files to change

- `plugins/factory/agents/builder.md`, `plugins/factory/agents/resolver.md`: one sentence in the
  `## Evidence` paragraph, after "a pipe's exit is its last stage's": run each command you'll
  cite as its own call, or join them with `&&`, never `;`, and cite it exactly as it ran.
- `plugins/factory/scripts/factory.py`, `evidence_problems()`: the chained-part refusal ends
  "run it on its own, or join it with `&&`". No logic changes; `_part_exit()` already passes a
  part of an `&&` run that exited 0.
- `tests/test_evidence_record.py`: the R12 brief test asserts the new sentence for the builder
  and the resolver; the 249 test's exact refusal text gains the `&&` way.

## Work order

One slice: tests first (red on the missing sentence and the old wording), then the three edits.

## Tests

- `test_the_evidence_prompts_ask_for_citations`: both briefs say `&&`, never `;` (Outcome 1).
- `test_a_cited_part_has_no_better_exit_than_the_call_s`: the refusal's full text names
  "or join it with `&&`" (Outcome 2).

## Rollback

Nothing outside git: a revert undoes it.
