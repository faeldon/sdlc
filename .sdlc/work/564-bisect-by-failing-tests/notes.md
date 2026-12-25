# Notes

- [x] The reviewer and arbiter prompts (`plugins/factory/agents/*.md`) say "a landing round always → seed: 2026-12-25-12
  runs `check`". It still holds for what covers a change, the tip's `check`, but a change under a
  bisected tip now holds `Scope: bisect` attempts in its own `build/land-<n>.gate.md`. A landing
  reviewer reading that record could take one for the landing's gate; a clause naming the bisect
  attempt would close that. Left out: the spec doesn't name the prompts, and each is pinned.
- [x] `gate --land` with a full-scope reusable round gate, run by hand rather than by the train, → dropped: this is the intended behaviour. R4 gives the reuse rules priority, a hand run falls back to the safe `check`, and the train never reaches the case.
  runs `check` and never `bisect_check` (`_gate_step()`'s `found["scope"] != "full"` guard): the
  train reuses that gate itself, so it never names such a gate. Kept so both callers ask the same
  reuse rules first.
