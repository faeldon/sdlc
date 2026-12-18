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

## [2026-12-19-2] [idea] Factory agents' effort by rule, and Fable only on the person's word

Choose each factory agent's effort by rule, and put a change on Fable only when the person says so. Today every role's model is fixed ([models]) and factory.py never passes --effort, so every session runs at its model's default (medium on Opus 5.5 and Sonnet 5.5). Add an [effort] table on the base branch, by role and case: the spec-writer, the security reviewer, and the builder of a Tier 2 change touching [review] sensitive at high, the rest at the default, never max. A session's effort is set when it starts and kept for the run, since changing it on a resumed session clears its cache. Fable runs the spec-writer and builder only on the person's word: /sdlc-factory:build NNN --model fable, an instruction recorded by a person-only command, or yes, on Fable on a restart's question. The script recommends that answer when the approver wrote ## Reconsider the approach, the rounds ran out, the run stopped as stuck or untestable, or it is a second restart, and offers it without recommending it otherwise. Fable starts only with a new session. The run's question names each role's model and effort and that Fable draws on the plan's Fable share or usage credits, costs.jsonl records model and effort, and autopilot never picks Fable. Every factory session also gets CLAUDE_CODE_DISABLE_WORKFLOWS=1, so a person's ultracode setting can't fan out agents the factory doesn't see or count.
Theme: factory
Raised 2026-12-19.
