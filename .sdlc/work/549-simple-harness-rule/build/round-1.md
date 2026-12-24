The simple-harness principles are now in the product doc, and AGENTS.md and the review doc point at them. I didn't run the full suite; that is left to the round's gate.

## Built

This is a Tier 1 change, so the Approach is the spec. I wrote a short `plan.md` because it touches three docs. The build followed that plan.

1. **`.sdlc/PRODUCT.md`:** `## Principles` sits after `## Problem` and holds the four principles. `## Bets` gains one. Both use the words of the retrospective's draft.
2. **`AGENTS.md`:** `## Design rule` sits between `## Commands` and `## Architecture`. It points at the Principles and doesn't restate them. `## Architecture` is untouched, at its 400-line cap.
3. **`.sdlc/REVIEW.md`:** `## Pass 3 — Cost and simplification` holds the one class, with how it shows in this repo.
4. **`intent.md`:** I added `proposed: [I1]` to the frontmatter. The Outcome relies on that line, but it was missing (decision below).

## Proof

Only a revert could undo any of this, so I added five checks in `checks.md` and no suite tests. How each was seen to fail:

- **Principles and bet, the AGENTS.md rule, the review class, the `proposed:` line:** these four checks were red before their edits and green after. I didn't break them again afterwards.
- **Outcome lines unchanged:** green from the start, so I reworded O2's title. "Every outcome line is unchanged" went red, and I restored the title.

After the last edit all five checks pass. `test_defaults.py`, `test_feature_map.py` and `test_nothing_local.py` give 152 passed, including the Architecture cap and the checks that the review doc holds only answers.

No text in `docs/` or `README.md` counts the review passes or names Pass 3, so nothing there needed updating.

## Left in `notes.md`

`docs/CONTRIBUTING.md`'s *Design philosophy* section doesn't point at the Principles. I left it alone because the Approach names three docs.

- DECISION: [default: spec] Add `proposed: [I1]` to the intent's frontmatter? Going ahead with it unless told otherwise.
  - OPTION: add it — the next retrospective scores I1 done, as the Outcome says; it edits the approved intent by one line
  - OPTION: leave it out — the approved intent stays as it was; I1 is carried as open, and that Outcome isn't met
  - WHY: the Outcome names "this change's `proposed:` line", the design notes give it as `proposed: [I1]`, and `scripts/retro.py` scores a proposal from that line

- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --script scripts/sdlc.py accept 549
$ uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_defaults.py tests/test_feature_map.py tests/test_nothing_local.py
$ ! git grep -nE "Pass 3|three passes|two passes" -- docs README.md
```
