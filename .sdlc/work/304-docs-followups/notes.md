# Notes

> What the build left for later: follow-ups noticed on the way, each an unticked line.

## Follow-ups

- [x] `plugins/factory/agents/builder.md` still quotes `templates/checks.md`'s note, which says → seed: 2026-12-08-3
  `/sdlc:ship` reruns the checks; a factory change's checks are rerun by `/sdlc-factory:land`'s
  `factory.py accept`. The note is the template's own text, so a rewording belongs in the
  template (and the builder's copy beside it), not here.
- [x] `tests/test_skills.py` reads the build skill's quoted question by dropping its `>` markers → dropped: only two tests in one file need it, so a helper is not worth a change of its own
  in two tests; a shared helper would serve any other test that reads a wrapped `>` quote.
