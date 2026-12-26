VERDICT: PASS

## Notes

**The change kept last round is done.** `panel_reading()` now works out which of the base branch's floor reviewers are missing from `before`. `before` is the run's light panel, read from the change's own config. If any are missing, every skip is refused with `REFUSED_UNFLOORED`, and `why` names the missing reviewers. When none are missing, a skip can only remove a reviewer that is skippable on the base branch and is in `before`. So the reviewers left always include the whole base floor, and `_depth_keys()` won't take an empty floor. That means the change's config plus a builder's skip can no longer empty the panel. The same holds on the second depth reading in `_rounds_at_depth()`: that branch reuses the same `panel`, or reads it again through the same function. For a resolved conflict, `land_verdict()` still puts the skipped reviewers back (`unskipped()`).

**The test asked for is there.** `test_a_change_that_drops_the_base_floor_can_skip_no_reviewer` sets the change's `[light] reviewers = ["behaviour"]` and a `behaviour` skip. It expects `behaviour` to stay in the reviewers, no skip to stand, and the refusal's fixed why. I ran it alone in the foreground and it passed.

**Other routes I checked.**
- The floor, the skippable set and `skip_part()` (what the prompt tells the builder) all come from `base_config()`, never from the change's config.
- `record_panel()` is called only from `agent --task build`, and its record is vouched before it is written.
- If a panel record is unvouched, unread or missing, the run reviews the whole light panel.

**Low.** `landing.skipped_reviewers()` builds the landing question's `Review:` line from `runs/step.md`'s `SKIPPED:` lines, and the ledger doesn't vouch for that file. A builder could edit those lines to hide a skip from the person or make one up, until the next `verdicts --record` writes the file over. It is display only: which reviewers ran is decided from the vouched panel record. One fix is to read the line from `panel_reading()` at landing rather than from `step.md`.

- NIT: plugins/factory/scripts/factory.py:5518: `RECORD_GLOBS` doesn't list `build/round-*.panel.md`, so `forged_records()` won't flag a tampered panel record at land. A tampered one already reads as none, so the run is never lightened by it {robustness S low}
- NIT: plugins/factory/scripts/landing.py:503: a skip reason goes onto the landing question's `Review:` line with no length limit, so a very long reason could push the rest of the block down {robustness S low}

Both nits are still true. `RECORD_GLOBS` is now at factory.py:5529 and still has no panel glob. The `Review:` line is now at landing.py:891 and still has no length limit.

**What I checked.** I read the diffs of `factory.py`, `landing.py`, `run_state.py` and the new test, and `light_reviewers()` and `_depth_keys()` to check the floor reasoning. The round-2 gate record says PASS (`check.sh --round --remote`, scope round). The only thing I ran was the one named test.
