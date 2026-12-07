- KEPT: test: C1: tests/test_archive.py: no test fails if `with_hand_spec()` (scripts/sdlc.py) loses its `counts.get("writer")` guard. Add a close case with a spec-writer draft and costs row plus a differing `mark-spec` text, and assert the `Sdlc-Spec` line keeps the spec-writer's model and the drift measured against its draft.

## Notes

I ran `git status`, `git diff --stat`, greps and reads of the code, tests, spec and decisions. I ran no tests and did not run the gate.

- **The gap is real, by reading the code.** Without the guard, `hand_spec_counts()` still returns None when there is no `spec_hash:`, so `counts` comes back unchanged. None of the spec-writer cases I read sets that line: `test_close_writes_the_spec_line` and `test_history_gives_what_close_would_have`. The cases that do set it are all hand specs.
- **It is a requirement, not taste.** R8 limits the fallback to changes with no spec-writer draft, and D1's decision is "fall back whenever `spec_counts()` has no writer". The code does this, but nothing tests the exclusion.
- **The failure would be wider than drift.** The hand dict sets `writer: False`, so without the guard `model` would also turn into `hand`. The new test should assert the whole line, including `model=`.
- **Making the two texts differ:** change one requirement in the spec-writer's draft and a different one in the marked text, so that `drift_ids` shows which text was measured.
