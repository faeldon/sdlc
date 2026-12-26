# Notes

> What the build noticed and left out of this change.

## Left for later

- [x] `register_github._post_once()` (triage's verdict comment) keeps its own `sending` skip, → nit: 2026-12-26-23
  `there()`, which reads `verdicts(home)`, a read of its own, not `plan()`'s view. 587 looked only
  at `_Run.once()`; whether `there()` can ever find what a lagging listing hides is unchecked.
