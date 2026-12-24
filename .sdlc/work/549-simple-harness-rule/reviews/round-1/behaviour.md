VERDICT: PASS

## Notes

This is a prose-only Tier 1 change. The end-to-end path its Approach names is `./check.sh`, and the gate record `build/round-1.gate.md` is green for this round (`Scope: round`, so it ran the round check, not the whole suite). I also ran the three test files these docs rest on, including the review-doc shape checks and the Architecture line cap: 152 passed.

The diff matches the intent's Outcome:
- `## Principles` sits after `## Problem` with the four principles, and the new bet is under `## Bets`.
- The Outcomes lines are untouched, and none of the new bullets starts with `- O`.
- AGENTS.md has `## Design rule` just before `## Architecture`, pointing at the product doc.
- REVIEW.md has `## Pass 3 — Cost and simplification` with the one class. The heading matches the one in `guide/review.md`.

I did not run `sdlc.py retro`, because it writes a report. The unchanged `product.items` rests on the diff leaving every `- O<n>.` line alone.

I read the checks and did not run them. I expect each to pass:
- **Four principles and their bet:** passes. `## Principles` follows `## Problem`, there are four bold bullets with the four lead phrases, and the bet line starts `- Removing a prescription`.
- **Outcome lines unchanged:** passes. The diff adds nothing between `## Outcomes` and `## Bets`.
- **AGENTS.md points at the principles:** passes. `## Design rule` is the heading before `## Architecture`, and it names `.sdlc/PRODUCT.md` and `Principles`.
- **Cost pass holds the class:** passes. There is one bold bullet, with the class text.
- **Intent names I1:** passes. `intent.md` has `proposed: [I1]`. Decision D1 on that line is still open in `decisions.md`.

The change is uncommitted in the worktree (three modified files), so `git diff main...HEAD` is empty. Several earlier commands exited 75 waiting for a slot and never ran; the ones cited below did run. My first try at the line-cap test named the wrong file (`tests/test_skills.py`). The test is in `tests/test_feature_map.py`, which the passing run covers.

## Evidence

```
$ git status --short; git diff HEAD --stat
$ git diff HEAD -- .sdlc/PRODUCT.md .sdlc/REVIEW.md AGENTS.md
$ uv run --group dev pytest -q tests/test_defaults.py tests/test_feature_map.py tests/test_nothing_local.py
```
