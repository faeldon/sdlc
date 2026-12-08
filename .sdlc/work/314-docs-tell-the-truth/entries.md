# 314-docs-tell-the-truth — entries

Retire 2026-12-07-38: taken in by 314-docs-tell-the-truth

## [2026-12-08-13] [bug] _run_check()'s docstring says it is the only place a host's command runs

Found by the review of 314-docs-tell-the-truth.
pre-existing: [correctness] plugins/factory/scripts/factory.py:5528: `_run_check()`'s docstring still calls it "the one place this script runs a host's command". `_run_setup()` and `shots()` in the same script also run host commands. It should say it is the one function for the check and the build.

Severity: low
Paths: plugins/factory/scripts/factory.py

## [2026-12-08-14] [idea] Say in the process guide who reruns a factory change's checks, if it should

Left undone by 314-docs-tell-the-truth, carried forward when it landed: pre-existing: guide/process.md:292: says `/sdlc:ship` reruns a change's `checks.md` check before it commits, and leaves out the factory landing's `factory.py accept`
See .sdlc/work/314-docs-tell-the-truth/notes.md in its commit.
Raised 2026-12-08.

## [2026-12-08-15] [bug] the checks.md entry leaves out the factory landing's rerun

Found by the review of 314-docs-tell-the-truth.
pre-existing: [context] docs/FEATURES.md:166: the `checks.md` entry says each block is one "ship reruns before it commits". A factory change's checks are rerun by `factory.py accept` at its landing, which is the case the change adds to `templates/checks.md`'s note.

Severity: low
Paths: docs/FEATURES.md

## [2026-12-08-16] [nit] reword `_run_check()`'s docstring the way `landing.py`'s now reads ("the one function that runs a host's check and build"), so all the host-command lists agree

Raised by the security review of 314-docs-tell-the-truth, round 1: plugins/factory/scripts/factory.py:5528: reword `_run_check()`'s docstring the way `landing.py`'s now reads ("the one function that runs a host's check and build"), so all the host-command lists agree

Theme: docs
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: med
Raised by: 314-docs-tell-the-truth (contract)
