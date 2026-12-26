# 587-pin-what-no-test-proves — entries

Retire 2026-12-24-26: taken in by 587-pin-what-no-test-proves

## [2026-12-26-23] [nit] check whether `_post_once()`'s `there()` skip is reachable, and remove it if not

Left undone by 587-pin-what-no-test-proves, filed as a nit when it landed: `register_github._post_once()` (triage's verdict comment) keeps its own `sending` skip, `there()`, which reads `verdicts(home)`, a read of its own, not `plan()`'s view. 587 looked only at `_Run.once()`; whether `there()` can ever find what a lagging listing hides is unchecked.
See .sdlc/work/587-pin-what-no-test-proves/notes.md in its commit.

Theme: robustness
Paths: scripts/register_github.py
Cost: S
Value: low
Raised by: 587-pin-what-no-test-proves
