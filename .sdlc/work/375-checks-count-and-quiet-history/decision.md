I've read the change's records and reviews and checked the edits in the code. I'm writing the decision now, including what to do with the three arbiter notes.

DECISION: READY

**Why:** All three outcomes are built. The history floor has two tests, and the two prompt wordings have `checks.md` sections that the reviewers read but did not run. Round 2 is all `VERDICT: PASS`, the round-scoped gate passed, and the one kept change from round 1 (`docs/REFERENCE.md:319`) was made. D1 is a tuning number that you can confirm at the landing.

**Open items**
- No CHANGE is unresolved.
- Two nits, not filed because `findings.md` weighs them as minor:
  - A long, unwrapped line at `plugins/factory/agents/reviewer-code.md:71` (code).
  - The `reviewer-code` row at `plugins/factory/README.md:681` could say it never runs `checks.md` (docs).

**Decisions to confirm**
- CONFIRM: D1: the build set `HISTORY_MIN_WALL` to 2.0 s. The intent left the number to the build, and there was no wall-time history to measure it from. Your yes is enough because it only decides which short blocks teach the machine measure, which is never a verdict.

**For the person at ship**
- Look first at `_use_end()` in `plugins/factory/scripts/factory.py`. A block under 2.0 s now adds no history row but still records its use. A step that always finishes faster than that keeps its fixed weight.
- Then read the new exemption in `reviewer-code.md` (Correctness pass and verdict rule) and in `approver.md` (both places). It loosens what those two roles ask for, only as far as the intent and `guide/review.md` allow.
- If you change D1's number, change it in the constant, its test, the factory README and `docs/REFERENCE.md`.
- `plugins/factory/agents/arbiter.md:56` still has no exemption. It is outside this intent's Outcome, though the title says "every factory role", so it is filed below.

- IMPACT: patch — the factory asks for fewer needless rounds and escalations, and short failed blocks no longer drag down a step's fit weight; nobody has to do anything differently.

- UNDONE: pre-existing: plugins/factory/agents/arbiter.md:56: the arbiter keeps a change when "a requirement it names really has no code or no test", with no exemption for one that only a revert could fail and that `checks.md` proves. It could still keep a "no test" finding for such a requirement. Add the same clause the code reviewer and approver now carry. The intent's title says "every factory role", but its Outcome names only those two, so I've filed this instead of sending it back. → nit: plugins/factory/agents/arbiter.md: Let the arbiter count a checks.md check as a requirement's proof, as the code reviewer and approver do {robustness S med}
- UNDONE: pre-existing: plugins/factory/agents/arbiter.md:56: the arbiter keeps a change when a requirement "really has no code or no test", with no exemption for one that a `checks.md` check proves. It could still keep a request for a suite test that `guide/review.md` doesn't ask for. The intent's Outcome names only `reviewer-code.md` and `approver.md`, but its title says "every factory role". → dropped: the same arbiter.md:56 fault as the first item, which is filed as a nit
- UNDONE: pre-existing: plugins/factory/agents/arbiter.md:56: the arbiter keeps a change when a requirement "really has no code or no test", with no exemption for one a `checks.md` check proves. It could still keep a request for a suite test that `guide/review.md` doesn't ask for. → dropped: the same arbiter.md:56 fault as the first item, which is filed as a nit
