VERDICT: PASS

## Notes

I found no Critical or High findings in round 3. The round adds one new write: D5's `spend_hold()`. `cmd_start()` now calls it on a held build that doesn't start, before the question is asked, and `hold --release` uses the same function.

**STRIDE on the rework:**
- **Elevation: does the new write ever give approval?** No. It only appends `RELEASED: <stamp>` to `runs/held.md`, so it can only take approval away. It runs only when all of these hold:
  - the purpose is `build`;
  - `(tier, stage)` is in `HOLDS`;
  - `held_approves()` is true;
  - `released.starts` is false;
  - `start` refused nothing;
  - autopilot is not running.

  It is vouched before it is written. If the vouch fails, it raises `OSError` and writes nothing, and `cmd_start` then turns that into a refusal, so no question is asked over a yes it couldn't spend.
- **Tampering:** a forged or edited record that `start` spends gets vouched again with `RELEASED:` on it, so it is spent all the same. That approves nothing new. `release_state()` still checks every condition: the vouch, unspent, no open wait, a new wait not in `HELD:`/`SEEN:`, the run digest (factory config, gate and `sensitive` list), `HOLDS`, and no restart, upgrade or reask.
- **Denial of service:** anyone who can run `/sdlc-factory:build NNN` while the hold waits can spend the yes. The builder report says so. It costs only a re-answer, never an unapproved run, so I raise no decision.
- **The landing (`landing.py`, sensitive):** `released_by()` still only reads, through `release_state()`. The `land --close` call still catches every exception.
- **Writes before a WAIT:** `start`'s spend is a write before the build WAIT that the AGENTS.md list of seven exceptions doesn't name. It decides nothing and only removes approval, so it is not a security issue. Whether the map should name it is for the docs reviewer.

**Low (from earlier rounds, unchanged):**
- `SEEN:` is computed when `hold` runs, not when the question was asked, so it has a gap of seconds against D3.
- The `--release`/`fresh` race is seconds wide.

**Nits:**
- NIT: plugins/factory/scripts/factory.py:2234: an approving record's content-hash vouch outlives `--release`, so restoring the pre-release text re-arms it while the change is still at a HOLDS stage; consider refusing a release once a session started after SINCE {robustness M low}
- NIT: plugins/factory/skills/build/SKILL.md:757: one line runs far past the file's wrap width {style S low}

Both nits are still true, and `spend_hold()` reuses the same content-hash vouch. The over-long line in the second nit is now line 446 (the `hold.plain … typed, holds without approving the run` line, about 170 characters).

**The changes kept last round:** the one listed is the test reviewer's `_run_fields()` assertion. Within what security covers, the rework added a base-branch gate and a `cmd_hold` acceptance before the sensitive list changes. Whether that is complete is the test reviewer's call.

**Done well:** D5 reuses the existing `RELEASED:` line, so no reader changes and `factory_records.py`'s pinned copy still holds. The new write fails closed.

**What I checked:**
- Read `release_state()`, `cmd_start()`, the `released` gating in `_start_out()`, `spend_hold()` and `hold_release()`.
- Read the round-3 builder report, my round-2 review and the round-3 gate record: GATE PASS, exit 0, `claude plugin validate --strict` green. I didn't run the gate.
