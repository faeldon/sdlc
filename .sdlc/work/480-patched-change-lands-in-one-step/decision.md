DECISION: READY

**Why:** Every requirement (R1–R6) has a test that fails without the change, or a `checks.md` check for R6. All five reviewers passed in round 1, `build/round-1.gate.md` records `GATE: PASS`, and nothing is open at Critical, High or Medium. The reviewers raised four low nits, which `findings.md` records as `minor`. The train's reading is unchanged, as the spec requires.

**Open items:** none. There are no CHANGE lines.

**Decisions to confirm:** none. The change folder has no `decisions.md`, so there are no blocking or default lines.

**What the person should see at the landing**
- SHOWN: `plugins/factory/scripts/landing.py` is a `[review] sensitive` path — the first landing commit now writes a vouched `build/patch-<k>.amended` record and a `Patched (patch-<k>): …` paragraph. `_patch_plan()` reads every round before the first write, so a round that won't read refuses early.
- SHOWN: R6's wording says `grep -n "before its first landing"` prints one line naming `Patched (patch-<k>)`. The README sentence wraps across two lines, so the plain grep finds only the first. The `checks.md` section joins the lines first and is the real check.

**For the person at ship**
- Look first at `_land_step()`'s `stage: test` branch, `_patch_plan()` and `_patch_item()`, and `land_message()` in `landing.py`.
- Then look at the new tests in `tests/test_land.py` and `tests/test_train.py`.
- Then look at the README patch-round paragraph, about line 748.
- No published interface is touched beyond what the spec's *Contracts touched* names. The landing message shape is unchanged, and no config key, command or trailer is added.

- IMPACT: patch — a change whose patch round finishes before its first landing now lands in one `land` call, so an unattended train no longer stops once on it.

There are no unticked `- [ ]` items, because the change folder has no `notes.md`. The four reviewer nits are already dispositioned in `findings.md`.
