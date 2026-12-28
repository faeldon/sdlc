VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:83: the paragraph's line now runs well past the wrapped width after the rewrite {docs S low}.
- Done well:
  - The factory README's hold paragraph (line 78) and its `runs/held.md` entry (line 1412) now agree with the code. The new `KINDS:` line comes after `SINCE:` in `holding.py`, as the README says.
  - `skills/build/SKILL.md` and `hold.md` match the new recommendation (`yes` first) and the narrower hold set.
  - The `depends_on:` guidance in the `intent` skill and the intent-writer agent now says the same thing.
- Read: AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md (grepped for held.md, overlap and hold wording). Also read the diff of the factory README, the build skill and `hold.md`, `holding.py` (only the lines naming `KINDS` and `SINCE`), `run_records.py`, `skills/intent/SKILL.md` and the intent-writer agent. I ran no commands that check what a doc claims.
- None of the four named docs mentions the hold recommendation or `held.md`'s lines, so none goes stale. Nothing in the diff needs adding to them.
