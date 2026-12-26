DECISION: ESCALATE

## Why
Round 2 is all `VERDICT: PASS`, and the round-1 security gap is fixed and tested. D6 is a scope default, so it can't be settled by me. Two other things also need the person. One is the pre-existing leak where a change reads its own review panel. The other is the steps the builder left for the person. Neither is a test the repo could run in place of a test.

## Open items
None. Every round-2 reviewer passed.

## Decisions to confirm
- SETTLED: D1: spec R15 reads `skipped` from step.md. The panel that reviewed is what counts, and round 2's reviewers passed it.
- SETTLED: D2: spec R4 says every skip that doesn't stand gets a fixed refusal reason. Refusing a skip of a reviewer outside the light panel follows from that, and round 2's reviewers passed it.
- SETTLED: D3: an unreadable line already runs the panel whole, so reading `none` or `n/a` as no line adds no risk. Spec R1 and `skipped_reviews()` cover it, and round 2 passed.
- SETTLED: D4: the build preview is the text the yes approves (spec, *A skill's WAIT, what it approves*). Naming the skippable reviewers there shows more, not less.
- SETTLED: D5: the landing reads the vouched step.md, which `plan.md` explains. The recompute broke `TRAIN_GIT_BOUND`, a limit already in the repo, and a green gate covers this.
- ESCALATED: D6: this is a scope default. It shortens the build SKILL.md intro to fit the pinned 31,500-byte budget, which now stands at 31,499. Only the person can say whether to shorten the prose or raise the budget.
- SETTLED: D7: the spec's floor rule (R4 and the line "a change can't lighten its own review") bounds what a skip can remove. Refusing every skip when the change's own panel lacks a base-floor reviewer only tightens that. Round 2's security review passed it, and the new test fails without the fix.

## Every other reason you escalate for
- ESCALATED: look: plugins/factory/scripts/factory.py:1066 — a change reads `[light]` and `reviewers` from its own `.sdlc/factory.toml`, so it can already narrow its own review panel. This is the pre-existing fault in `notes.md`. It cuts across the spec's rule that a change can't lighten its own review, and I won't let it land unseen.
  - RISK: medium: a change can shrink its own review panel, though round 2's floor refusal stops a skip from emptying it.
- ESCALATED: look: the builder's two steps for the person, the board's review step and the hover reasons — nothing here shows the board text is covered by a repo test, so I can't tell whether they stand in for a test the repo could run. If a test could pin `reviews k/n, builder skipped …`, add it; otherwise the maintainer checks it on the next light run.
  - RISK: low: the board's review step could read wrongly and nobody would see it.

## What the person should see at the landing
- SHOWN: the `Review:` line on the landing reads step.md, not a recomputation — D5 shows why.
- SHOWN: the digest change makes every earlier build approval ask again.

## PERSON
- PERSON: on the next light run whose builder skips a reviewer, check that the board's review step reads `reviews k/n, builder skipped …` with the reasons on hover — the maintainer.

## For the person at ship
Look first at `panel_reading()` in `plugins/factory/scripts/factory.py`, then at `landing.py`'s `Review:` line. The change touches no published interface the person hasn't approved.

- IMPACT: minor — a factory builder can now narrow a light run's review panel within a floor, which is new for anyone holding the previous release.

## Undone items
- UNDONE: `scripts/retro.py`: read each closed change's `pipeline_counts()` once per retrospective and hand it to both `_pipeline()` and the escape rate's `by_panel`, instead of reading it in each. → nit: scripts/retro.py: read pipeline_counts() once per retrospective {retro S low}
- UNDONE: `tests/test_run_records.py`: the `skipped_reviews()` cases are shapes the builder invented, since no real `- SKIP REVIEW:` reply exists yet; once the first light runs have them, add a few from a change folder's `build/` (round 1's code nit). → seed: add real `- SKIP REVIEW:` replies to the skipped_reviews() cases
- UNDONE: pre-existing: plugins/factory/scripts/factory.py:1066: `[light]` and the top-level `reviewers` are read from the change's own `.sdlc/factory.toml`. `[models]`, `[mode]`, `[ui]` and others are read from the base branch, with a warning when the checkout differs. So a change can already narrow its own review panel at either depth (for example `reviewers = ["code"]`), against the rule that a change can't lighten its own review. It belongs in its own change: read `reviewers` and `[light]` from the base branch the way the other tables are. → seed: read `reviewers` and `[light]` from the base branch in factory.py
