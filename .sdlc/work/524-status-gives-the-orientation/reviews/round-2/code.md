VERDICT: PASS

## Notes

Both changes kept from the last round were made:

- **Just-ready factory changes:** `skills/status/SKILL.md` now exempts a landing under pick 2, "the side file's among them", from the in-flight rule, in both Step 1 and the order of picks. `factory.md` says the same ("though it was touched a moment ago"), and the `checks.md` section *The order of picks* requires all three wordings. A host without the factory sees no new factory name.
- **AGENTS.md check:** *The docs* now joins and squeezes `AGENTS.md` before the grep, so a rewrap can't break it.

The new sentence in `docs/REFERENCE.md` about when an in-flight change still gets a step is consistent with those rules as far as the code goes. Whether the docs are accurate is the docs reviewer's call.

**Done well:** the exemption is worded around the pick rather than around the factory, so the skill stays neutral for a host that doesn't have it.

**What I ran:** only reads (`git status`, `git diff`, `cat`, `grep`). I ran no tests and no `checks.md` section. The round's gate record (`build/round-2.gate.md`, `Scope: round`) is PASS.
