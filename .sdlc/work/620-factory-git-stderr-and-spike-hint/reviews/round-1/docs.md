VERDICT: PASS

No doc says anything false after this diff, and the diff adds nothing a reader needs that isn't already documented.

## Notes
- The diff changes how `_git_call()` handles git's stderr, which no doc describes. It also trims the build skill's `description` and extends its `argument-hint`.
- The `--without-spike` flag was already documented in `plugins/factory/README.md` (lines 66 and 207), `docs/REFERENCE.md` (line 1422) and the skill's `seed.md`. The new hint matches them.
- The description trim changes "the builder plans and implements it" to "implements it". That fits the architecture's rule that a factory build's plan is the builder's choice, so I raised no CHANGE.
- NIT: plugins/factory/skills/build/SKILL.md:3: the description now says "once per change", which is tighter and drops no rule. {docs S low}
- Done well:
  - The `_git_call()` docstring records why stderr is dropped and points to 617.
  - The hint wording matches the intent's text exactly.
- I read `intent.md`, the diff and a grep of the docs for `--without-spike` and for stderr or `capture_output`. I did not read AGENTS.md, README.md, CONTRIBUTING.md or REFERENCE.md in full, so a stray mention of `_git_call()`'s decoding in them would not have shown up. Neither grep matched anything about it.
