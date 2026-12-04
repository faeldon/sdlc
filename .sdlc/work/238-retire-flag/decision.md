DECISION: READY

**Why**
Round 2 is all `VERDICT: PASS` with no Critical or Required findings, and the gate was green at attempt 1. Every Outcome item in the intent is in place and tested, and D2's `--retag` is built as the person decided. The only open items are two NITs and the D3 and D4 defaults, which the person can weigh at the landing.

**Open items**
- NIT (code reviewer): `tests/test_skills.py:353` pins only the first half of the shared description wording, so the tails can drift apart between the skills.
- NIT (code reviewer): `skills/bug/SKILL.md:44` has one line well past the wrap width.

**Decisions to confirm**
- CONFIRM: D3: When `--retag` turns a `[bug]` into an `[idea]`, the build drops `Severity:` and `Introduced by:` and keeps `Paths:` and `Theme:`. That is a loss of recorded data, so only the person's yes at the landing can settle it, and a yes is enough because it is one retag rule they can weigh from the question.
- CONFIRM: D4: `--retag` refuses a `[nit]`, as today's Retag text does for anything but bug↔idea. Allowing a nit to be retagged would widen the scope, so it stays the person's call, and a yes at the landing confirms the narrower build.

**For the person at ship**
- Look first at `skills/bug/SKILL.md`, in the argument-order paragraph and the new `--retag` Step 2 bullet.
- Then look at the matching `--retire` text in `skills/idea/SKILL.md` and at the two new tests in `tests/test_skills.py`.
- No published interface is touched beyond the skill arguments the intent names. `sdlc.py` is unchanged.

- IMPACT: minor — someone holding the previous release can newly use `--retire` on `/sdlc:idea` and `/sdlc:bug`, and `--retag` on `/sdlc:bug`. Bare ids and free text behave as before.

**Undone items**
`notes.md` does not exist for this change, so there are no `- [ ]` items to dispose of.
