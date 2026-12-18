# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-10-24-6] [idea] Landing changes through pull requests, for teams

Close lands a change by fast-forwarding `main` locally, and only publish pushes. A team that
reviews through pull requests would want ship to push the branch and open a PR (its body carrying
`Closes #N`), close to wait for the merge on GitHub and then fast-forward from the remote, and the
PR's review to stand alongside ship's. An opt-in way of landing, not a default, and an exception
to "only publish pushes" made on purpose. It builds on the issue closing when its `Close` commit
reaches the remote. Raised 2026-10-24.
Theme: landing
Priority: low

## [2026-11-21-33] [idea] Autopilot levels 2–4: releases, retrospectives, direction

Beyond building (level 1): level 2 plans and cuts releases and files new seeds from what the
retrospective finds; level 3 runs the retrospectives themselves; level 4 proposes direction from
strategy, which only the person holds today. Hypothetical for now: context for how level 1's run
record, budget and summary should be built so later levels can reuse them.
After: 2026-11-21-32
Theme: factory
Priority: low
Raised 2026-11-21.

## [2026-12-18-24] [nit] the Copy assertion accepts either `Copied` or `Copy failed`, so it can't tell the failure branch from the success branch.

Raised by the test review of 450-board-redesign, round 1: tests/test_board_browser.py:541: the Copy assertion accepts either `Copied` or `Copy failed`, so it can't tell the failure branch from the success branch. R10's "failed copy says so" has no test that forces a rejected `writeText`.

Theme: tests
Paths: tests/test_board_browser.py
Cost: S
Value: med
Raised by: 450-board-redesign (correctness)

## [2026-12-19-1] [nit] `_close_value()` lets Unicode format and separator characters through into the WAIT's text; escape categories Cf, Zl and Zp

Raised by the security review of 452-train-questions-name-the-host-commands-a-batch-sets, round 1: plugins/factory/scripts/landing.py:956: `_close_value()` lets Unicode format and separator characters through into the WAIT's text; escape categories Cf, Zl and Zp

Theme: robustness
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: med
Raised by: 452-train-questions-name-the-host-commands-a-batch-sets (contract)
