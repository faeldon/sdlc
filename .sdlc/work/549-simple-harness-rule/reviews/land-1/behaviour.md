VERDICT: PASS

## Notes

This is a prose-only Tier 1 change. Outside `.sdlc/work/`, the rebased diff adds 31 lines across `.sdlc/PRODUCT.md`, `.sdlc/REVIEW.md` and `AGENTS.md`.

**End-to-end path.** The Approach names `./check.sh`. The gate record `build/land-1.gate.md` shows the full command passing on this landing build (exit 0, tree unchanged), so I did not run it again. I ran the three test files these docs rest on (review-doc shape, the Architecture line cap, nothing local), and 152 passed.

**Against the intent's Outcome.** `## Principles` follows `## Problem` with four principles, and the new bet is under `## Bets`. No outcome line is edited. `## Design rule` sits before `## Architecture`. `## Pass 3 — Cost and simplification` holds the one class, under the same heading the guide uses.

I did not run `sdlc.py retro`, which writes a report. That `product.items` reads the same, and that I1 is scored done, rest on the diff leaving every `- O<n>.` line alone and on `intent.md` holding `proposed: [I1]`.

**Checks, read and not run.** I expect each to pass:
- **The product doc holds the four principles and their bet:** the section has four bold bullets with the four lead phrases, and the bet line starts `- Removing a prescription`.
- **Every outcome line is unchanged:** the diff adds nothing between `## Outcomes` and `## Bets`.
- **AGENTS.md points at the principles from its own section:** `## Design rule` is the heading before `## Architecture`, and it names `.sdlc/PRODUCT.md` and `Principles`.
- **The review's cost pass holds the class:** Pass 3 has one bold bullet with the class text.
- **The intent names the proposed intent it opens:** `intent.md` has `proposed: [I1]`.

## Evidence

```
$ git diff 5b5d1b360ec460835a71005f0d7725eb10f7e5c2...HEAD -- .sdlc/PRODUCT.md .sdlc/REVIEW.md AGENTS.md
$ git diff 5b5d1b360ec460835a71005f0d7725eb10f7e5c2...HEAD --stat -- . ':!.sdlc/work'
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_defaults.py tests/test_feature_map.py tests/test_nothing_local.py
$ grep -n -B14 -A3 'Two apply everywhere\|^## Pass' .sdlc/REVIEW.md guide/review.md
```
