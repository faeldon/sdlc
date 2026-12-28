# Decisions

- [x] D1 (builder round 1, default): Leave `check.yml`'s Linux job without `SDLC_BROWSER: required` in this change? The Approach doesn't include it. Going ahead without it unless told otherwise. → settled by the approver: The intent's Approach leaves out `check.yml`. A missing `required` setting there only means a browser test skips quietly in CI, which is how it behaves today. A failed install there already fails its own step, and CONTRIBUTING.md's wording stays true.
  - OPTION: leave it out — the change stays within its Approach and `check.yml`'s review; a failed install there already fails its own step, so only a launch that breaks some other way skips quietly
  - OPTION: add it — one line, closes the same quiet skip in CI and makes CONTRIBUTING's "they always run there" strictly true
  - WHY: the intent left it as an open question, not part of the Approach
  - REASON: scope
- [x] D2 (builder round 1, default): Leave out a starting weight for the ~20 s install on shard 1? Going ahead without it unless told otherwise. → settled by the approver: The Approach asks for no starting weight. `split()` knows only test seconds, so the 20 s weight is a guessed constant. The intent said to add it only if it was one line, and the builder left it out.
  - OPTION: leave it out — `split()` knows only test seconds, and adding a guessed constant is configuration nobody measured
  - OPTION: add ~20 s to shard 1's starting load — better balance, since shard 1 also runs ruff; one more number to keep true
  - WHY: the Approach doesn't ask for it, and the measured times will show whether shard 1 is the slow one
  - REASON: scope
