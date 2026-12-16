# Plan

> Tier 1, written because the Approach touches five files. What the build changes, in what order,
> and which test or check proves each outcome.

## Files to change

- `scripts/guard.py`: `decide()`'s `deny` reason only, extended with the mention case after the
  words it has now; its module docstring's `deny` bullet says the same. No decision changes.
- `tests/test_guard.py`: `test_a_step_outside_its_skill_is_denied` pins the new words.
- `docs/REFERENCE.md`: the audit named `check` at lines 721, 743, 759, 769, 773, 815, 825, 879
  and 1371 becomes `vet` (the intent's line numbers were from an older copy; these are the same
  mentions). `factory.py check` (2210, 2308) and `[commands] check` stay. The guard's "Outside it"
  bullet (~574) gains the mention case.
- `plugins/factory/README.md`: the landing's risk-signal list (~221) adds `behind` and a person's
  step; the config block moves `mode` and the commented `gate_jobs` above `[light]`, their comment
  saying "kept above `[light]`".
- `templates/checks.md`: the `>` note says a factory landing runs checks `precheck` passed only
  as stacked, and the rest before the commit and again as stacked. Shape unchanged.
- `plugins/factory/agents/builder.md`: carries the template's text verbatim
  (`test_the_factory_builder_starts_checks_from_the_same_text_as_the_template`), so its copy of
  the note changes with it. Found while building; not in the intent's file list.
- `plugins/factory/agents/spec-writer.md`: "naming the test or check that would fail without it".

## Work order

1. Guard wording: red test, then the reason.
2. The docs edits, each one slice of its own, with `checks.md` sections for each.

## Tests

- Guard outcome: `tests/test_guard.py::test_a_step_outside_its_skill_is_denied` (the reason keeps
  "ask the person" and adds the reword advice).
- Every doc outcome is revert-only, so each is a `checks.md` section, not a suite test.
- `tests/test_defaults.py` keeps the template's shape.

## Rollback

`git revert` undoes all of it: nothing is written outside the repo.
