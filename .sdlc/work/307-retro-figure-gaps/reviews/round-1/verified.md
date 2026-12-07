- KEPT: test: C1: scripts/retro.py:3031: `_exits()` returns True for a nested `def` or class statement that holds a `return` or `raise`, so every later read is labelled `branch`, against R16's "nested definitions aside". No test in tests/test_surface.py reads a key after such a definition and ahead of a real exit.
- KEPT: docs: C2: docs/REFERENCE.md:1930: the `hand` sentence is wrong for a `/sdlc:spec` spec the factory then built, which gets no drift despite `spec_hash:` and does get the run's fields. The same wording in the `scripts/metrics.py` docstring (line 32) needs the same correction.

## Notes

I ran only `git status`, `git diff` and reads of the code, spec and notes. I ran no tests and did not run the gate.

- **C1:** this follows from the code. `_exits()` filters `_SCOPES` only out of child nodes, never the statement it starts on, and a `FunctionDef`'s body statements are its direct children. `block()` therefore stops after the `def`. In the `KINDS_SCANNED` fixture, the only read after `nested()` also follows `if args.y: return None`, so the test can't catch this. The fix is for `_exits()` to return False when `stmt` is itself in `_SCOPES`.
- **C2:** for that case, `spec_counts()` returns a dict because `decision.md` exists, with `draft: None` and `writer: False`. `_spec_trailer()` and `spec_view()` call `hand_spec_counts()` only on None. `spec_line()` then writes `model=hand` with no drift, plus `untestable`, `escalations` and `restarts`.
  - R8 limits the fallback to `spec_counts()` returning None, so the code matches the spec and correcting the wording is enough.
  - Extending the fallback, as `notes.md` suggests, would go beyond R8. It would also need to keep the run's decision fields rather than replace the dict.
