VERDICT: PASS

## Notes

Round 4 is a narrow rework. It makes the one kept change and fixes last round's `SEEN:` nit. I found no Critical or High finding.

**The kept change is done.** `AGENTS.md` now says "Eight". The new sentence about the factory's `start --for build` writing `RELEASED:` to the change's `runs/held.md` before the build question comes before "Never a stash". It says the write is vouched, only takes the earlier yes away, and never runs under autopilot (`cmd_start()`, `spend_hold()`). Line 260 reads "outside the eight above".

**The `SEEN:` filter (`factory.py` `cmd_hold()`, about line 5751).**
- **Trust boundary:** the hold's answer becomes a vouched record that later lets a build start with no second question. If `SEEN:` were too wide, a wait the person never weighed would be skipped at release. That would be elevation of privilege: a yes spent on a run it didn't approve.
- **What the rework does:** it narrows `SEEN:` to the waits whose `hold` is false, leaving out the ids already in `HELD:`.
  - Anything that blocks the hold, including a change in the same code that opens while the dialog is up, stays out of `SEEN:`. So it still blocks `release_state()` ("a new wait the yes didn't weigh").
  - This makes the control stricter, never looser.
- **What I checked:**
  - The vouch is still written before the record (`_vouch()` before `write_text`), and a failed vouch still refuses and writes nothing.
  - The autopilot refusal still comes first in `cmd_hold()`, ahead of every form.
  - `release_state()` still requires the vouch, no `RELEASED:`, every id closed, an unchanged run digest and a `HOLDS` stage.
  - I ran `pytest tests/test_factory.py -k "seen or mixed"`: 3 passed, including the new `test_seen_names_only_what_the_train_absorbs`. I didn't run the full gate: `build/round-4.gate.md` records it as PASS.

**Nits from round 3, still true:**
- NIT: plugins/factory/scripts/factory.py:2234: an approving record's content-hash vouch outlives `--release`, so restoring the pre-release text re-arms it while the change is still at a HOLDS stage; consider refusing a release once a session started after SINCE {robustness M low}
- NIT: plugins/factory/skills/build/SKILL.md:757: one line runs far past the file's wrap width {style S low}

**Line numbers have moved since round 3:**
- The `vouched()` check is now in `release_state()` at line 2267. It is still keyed on the record's content, with nothing tied to `RELEASED:`.
- The longest prose line this change adds to `SKILL.md` is now line 446, at 169 characters.

**What is done well:** the rework was proven red first (it failed with `SEEN: 289, 291` before the fix). The docstring and `plan.md` were updated with the code. Nothing outside the reworked paths changed.
