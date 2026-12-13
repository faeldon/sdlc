---
id: 364
slug: ci-machine-free-tests
tier: 1
impact: none
stage: shipped
created: 2026-12-13
opened: 2026-12-13T15:08Z
updated: 2026-12-14
shipped: 2026-12-14
idea: 2026-12-13-26
depends_on:
serves: [O6]
origin: self
fixes: [2026-12-13-26]
---

# 364 — Make the two Linux-only test failures pass on any machine

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

CI on main has been red on Linux since 352, because two tests depend on the machine they run on;
macOS passes both, so the local gate never sees it, and every landing pushes onto red.

- `tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run` writes
  its probe to `/tmp/probe.py` and expects the evidence record to show `python3 /tmp/probe.py`. On
  the Linux runner the test's own temp dir is under `/tmp`, so `_placeholders()` redacts the path
  to `<tmp>/probe.py` and the assertion fails. On macOS the temp dir is under `/private/var`, so
  `/tmp` is left alone. Red since 352.
- `tests/test_factory_ui.py::test_the_ui_and_ux_reviews_of_a_round_run_at_once` waits on a
  `threading.Barrier(2, timeout=20)` for the two UI reviews to run together. Since 355 each UI
  reviewer holds 2 machine slots, and the test doesn't pin `[machine] slots`, so on the runner's
  fewer cores the pool can't hold both, the second waits, and the barrier breaks. Red since 355.

## Outcome

- Both tests pass on CI's Linux runner and on macOS, and still fail when the behaviour they guard
  breaks.
- Main's CI is green again on Linux.

## Approach

- In `tests/test_evidence_record.py`, take the probe's path out of `/tmp`: write it under a path
  `_placeholders()` never redacts on either platform (one built from the test's own fixed,
  neutral directory, not the machine's temp dir), and expect exactly that path in the record.
  Don't weaken the assertion to accept either form: the test checks the cited command is recorded
  as run, word for word.
- In `tests/test_factory_ui.py`, pin `[machine] slots` in the base branch's config the test writes
  (`_on_main`), high enough for both UI reviewers' weight at once, so the barrier's meeting no
  longer rests on the machine's core count. Read `step_weight()` for the ui-agent's weight rather
  than writing the number twice, if the test can reach it.
- Look for any other test in those two files that leans on `/tmp` or the default slot count the
  same way, and fix it the same way; touch no code outside `tests/`.
- Verify with `./check.sh` locally. The Linux run itself is the CI's, after the landing pushes.
