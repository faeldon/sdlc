
Resolved:
- **How a `→ nit:` line carries its paths, cost and value.** The reviewers' weights form plus the bug's paths form: `→ nit: <path>[, …]: <title> {<theme> <cost> <value>}`. A theme is required, because `nit_entries()` reports a nit with no `Theme:` as a problem. Anything that can't be filed falls back to a seed, with the reason shown (R1, R2).
- **Where the seed path offers nits, and how the build's question shows the ones taken.** Both, split as the hand path splits them:
  - A Tier 1's intent gets the offer from `seed`'s new `offered_nits`, and the supervisor puts the ones it takes on the Approach's line.
  - A Tier 2's spec-writer gets the offer in its prompt, from the intent's paths. A change's own spec draft, outside the seed path, is offered them the same way.
  - The seed's question names every nit taken beyond the group, and `start` refuses one another change claims (R10–R14).

Proposed, for the person to confirm:
- **Does an approver's nit count toward the cap of 5?** The draft says no (R6): an undone note is one entry whatever its kind, so capping only turns it back into a seed. Answer yes instead and every approver nit past the cap is carried as a seed; R6 inverts.

Left for the person:
- **Should an approver's nit say who raised it beyond the change?** The draft writes a bare `Raised by: <change>`, since the approver runs no review pass and `NIT_RAISED_RE` allows it bare. Writing `(approver)` would keep every nit's line the same shape. The catch is that it would put a word outside `FINDING_PASSES` where a pass goes, and anything that later reads that field as a pass would miscount it.
- **Should autopilot take offered nits?** The draft leaves them out of autopilot's spec prompt (R10), leaving that to seed 2026-11-21-47. Allowing it would let nits ride along unseen, with only the landing's question as anyone's view of them.
- **Open nit 2026-12-14-3** (`plugins/factory/agents/spec-writer.md`: "each naming the test that would fail without it") is on a file this change edits. The intent doesn't name it, so the draft doesn't take it in. Say so to take it in as one more requirement on the Requirements' `Nits taken in:` line.
