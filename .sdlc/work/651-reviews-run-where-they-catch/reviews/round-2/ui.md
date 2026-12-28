VERDICT: PASS

The screenshots show the board page. This change doesn't alter its look, so there's nothing to raise about styling or layout.

## Notes
- I read `index-1280x800.png` and `index-390x844.png` for round 2.
  - **1280px:** the header, status pills, machine strip and cards align and read well.
  - **390px:** the pills wrap and the cards stack, with no overflow or sideways scroll.
- The round's changes are in the factory scripts, the README and the tests. The only board code that moved is `scripts/board.py`'s review-step reading. I found nothing in the styling to flag.
- I also checked the four points kept from last round, though they sit outside UI review:
  - **`record_ui_left_out()`:** it now calls `_unvouched_refusal()` on the existing record before merging, so an unvouched record is refused rather than merged.
  - **`left_out_of()`:** it keeps only roles in `UI_REVIEWERS`.
  - **`shots_left_out()`:** it requires that `shots()` took the round's set in this call (`taken` is true). It also requires every PNG to match the base hash in the vouched `build/base-shots.md`.
  - **README:** it has the `round-<N>.left-out.md` entry (line 1413), and the stale "test reviewer stays out of a Tier 1's light rounds" line is gone.
- I didn't read the new tests, so I can't say whether they cover each forgery.
- What it does well: the base-set hashes are vouched in the change folder instead of trusted from a worktree the builder can write to.
