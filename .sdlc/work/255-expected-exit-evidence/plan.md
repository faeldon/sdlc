# 255 — Plan

> Tier 1, but the Approach reaches four files, so a plan.

## Files to change

- `plugins/factory/scripts/factory.py`: `evidence_problems()` reads a leading `! ` on a cited
  command. Reuses `_command_key()`, `_part_run()`, `_part_exit()` and the `last` map as they
  are; a small helper, `_expected_run()`, finds the last run of the citation either way it was
  run (negated whole, bare whole, negated part, bare part) and whether its exit is flipped.
- `plugins/factory/agents/builder.md`, `resolver.md`: one sentence each in the `## Evidence`
  instructions, with the `! git grep …` example.
- `plugins/factory/README.md`: *Shown, not said* says the `! ` rule beside the part rule (added
  during the build: the README states the exit rule, and would have been out of date).
- `tests/test_evidence_record.py`: the new tests.
- Nits taken in, all in `factory.py`: reflow `cmd_ask()`'s docstring (2026-11-22-12); compute
  each role's later nit paths once in the nit pass (2026-11-22-29); `requirement_items()` ends an
  item at a heading line, as its docstring says (2026-12-04-6).

## Work order

1. **A negated citation run bare.** `! cmd` cited, `cmd` run whole: passes on a non-zero exit,
   fails on 0 ("exited 0, where `!` expects a non-zero exit"), no exit still fails, never run
   still fails. A citation run negated is judged as now (its own exit 0).
2. **A negated citation run as a part.** `! cmd` cited, `cmd` a part of a call (e.g. after `cd
   x;`): flipped exit of the part where `_part_exit()` tells it, "doesn't tell" otherwise.
3. **The briefs**, with the prompt test extended to require the `!` sentence in both.
4. **Nits**, each with a test where behaviour changes (the heading one); the docstring and the
   refactor are covered by the existing tests.

## Tests

- `test_a_negated_citation_expects_a_non_zero_exit`: slice 1 (the intent's third outcome: an
  expected exit passes, a match fails, an unrun one fails).
- `test_a_negated_citation_of_a_part`: slice 2.
- `test_the_evidence_prompts_ask_for_citations` extended: slice 3.
- `test_a_requirement_ends_at_a_heading`: nit 2026-12-04-6.

## Rollback

Nothing outside git: `git revert` undoes it all.
