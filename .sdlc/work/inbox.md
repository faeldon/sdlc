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

## [2026-12-19-2] [idea] Factory agents' effort by rule, and Fable only on the person's word

Choose each factory agent's effort by rule, and put a change on Fable only when the person says so. Today every role's model is fixed ([models]) and factory.py never passes --effort, so every session runs at its model's default (medium on Opus 5.5 and Sonnet 5.5). Add an [effort] table on the base branch, by role and case: the spec-writer, the security reviewer, and the builder of a Tier 2 change touching [review] sensitive at high, the rest at the default, never max. A session's effort is set when it starts and kept for the run, since changing it on a resumed session clears its cache. Fable runs the spec-writer and builder only on the person's word: /sdlc-factory:build NNN --model fable, an instruction recorded by a person-only command, or yes, on Fable on a restart's question. The script recommends that answer when the approver wrote ## Reconsider the approach, the rounds ran out, the run stopped as stuck or untestable, or it is a second restart, and offers it without recommending it otherwise. Fable starts only with a new session. The run's question names each role's model and effort and that Fable draws on the plan's Fable share or usage credits, costs.jsonl records model and effort, and autopilot never picks Fable. Every factory session also gets CLAUDE_CODE_DISABLE_WORKFLOWS=1, so a person's ultracode setting can't fan out agents the factory doesn't see or count.
Theme: factory
Raised 2026-12-19.

## [2026-12-19-3] [nit] `CLOSE_HIDDEN` leaves out category `Cc`.

Raised by the security review of 453-close-values-escape-hidden-characters-and-the-copy-test-tells-failure, round 1: plugins/factory/scripts/landing.py:957: `CLOSE_HIDDEN` leaves out category `Cc`. `json.dumps(..., ensure_ascii=False)` escapes only characters below U+0020, so DEL (U+007F) and the C1 controls (U+0080–U+009F) still reach the question raw. U+0085 (NEL) is a line break to Python's `str.splitlines()` (`"a\x85b".splitlines() == ['a', 'b']`), the same break the change closes for Zl and Zp. U+009B is an 8-bit CSI to terminals that act on C1 controls. The fix is to add `"Cc"` to `CLOSE_HIDDEN` and a `\x85` case to `test_a_close_value_escapes_hidden_characters`. A plain value still renders byte for byte, because `json.dumps` has already escaped every Cc below U+0020

Theme: robustness
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: med
Raised by: 453-close-values-escape-hidden-characters-and-the-copy-test-tells-failure (contract)
