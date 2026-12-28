VERDICT: PASS

Both security findings kept from round 1 are fixed, and so are both docs findings. I found nothing new.

- **`record_ui_left_out()`:** it now calls `_unvouched_refusal()` on any record already there, and refuses it rather than merging it. `left_out_of()` reads only `UI_REVIEWERS` lines. `test_a_forged_line_for_another_role_is_never_vouched` covers both guards.
- **`shots_left_out()`:** `take_base_shots()` records each base PNG's sha256 in the vouched `build/base-shots.md`, and only when the shooting succeeded.
  - `shots()` now returns `taken: True` only when it shot the set in that call, and `taken: False` for a set reused from disk.
  - A review is left out only when `taken` is true and the round's names and hashes equal the vouched base's. `base_hashes()` is empty unless the ledger vouches for the record.
  - A forged round set or a forged `shots.json` is reused, so `taken` is false and the review runs. Overwritten base PNGs and a rewritten hash record both fail the comparison.
  - `test_forged_shots_never_leave_a_review_out` covers each of these forgeries.
- **Docs:** the README records list now has entries for `round-<N>.left-out.md` and `base-shots.md`. The stale Tier 1 test-reviewer bullet is folded into the 651 bullet.
- **Gate:** `build/round-2.gate.md` reads `GATE: PASS` for `./check.sh`. I ran no tests myself and relied on the builder's evidence and that gate record.

## Notes

- NIT: plugins/factory/scripts/factory.py:~16133: `record_ui_left_out()` reads and then rewrites the shared `build/round-N.left-out.md`. The ui and ux reviewers can run at once, so one line could be lost. The result is safe: the lost role is still expected, so its review reruns and records again. A short comment saying so, or an append, would settle it. {robustness S low}
- NIT: plugins/factory/scripts/landing.py:~712: `land_parts()` now reads `_rounds_at_depth()` even when `root` and `cfg` are None, which it didn't before. Only `trim` needs that reading in that case. {refactor S low}
- Done well:
  - The `taken` flag separates "shot now" from "found on disk", so the trust decision doesn't depend on files the builder can write.
  - The hash record goes through the existing `_vouch()` ledger instead of a new mechanism.
  - The builder's report names a break-and-restore for each new guard.
