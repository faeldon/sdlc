VERDICT: PASS

No doc is made false by this diff, and I found nothing a reader would need that no doc says.

## Notes
- NIT: plugins/factory/README.md:1117-1119: the new sentence breaks the paragraph's line wrap, with one long line and a short one before it. {docs S low}
- Done well:
  - The README's patch-round paragraph, the resolver agent's new "split" case, the `train-resolve.md` prompt section and the README's resolver sentence all state the same rule: the resolver may edit the files that moved lines went to, and `resolve --continue` refuses any other file.
  - The README's `build/patch-<k>.fixes` description still holds after the gate-count check moved ahead of the fixes check.
- Read: `intent.md`, the diff of the README, `resolver.md` and `train-resolve.md`, and the `patch_round.py` diff. I also grepped AGENTS.md, README.md, `docs/REFERENCE.md`, `docs/CONTRIBUTING.md` and the factory README for the changed behaviours and found no stale claim. I did not read the `landing.py` and `factory.py` diffs line by line.
