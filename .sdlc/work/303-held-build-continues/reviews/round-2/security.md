VERDICT: PASS

## Notes

I found no Critical or High findings in round 2's rework. The rework adds two trust boundaries: the new `SEEN:` line in `runs/held.md`, and `hold --wait` now running while the held change can disappear underneath it.

**STRIDE on the rework:**
- **Tampering: a forged `SEEN:` line.** `SEEN:` makes a release ignore more waits, so anyone who could write it could pass a release past a wait. That doesn't work:
  - `cmd_hold` computes `SEEN:` itself from `waits_on()`. The skill never passes it in, so nothing from a command line can inject it.
  - The line is part of the approving body that `_vouch()` hashes before the file is written. If someone adds or widens `SEEN:` in a worktree, the content hash no longer matches, so `vouched()` fails and `release_state()` refuses.
  - `held_record()` only splits the text into ids, which are then compared with `names_change()`. Nothing evaluates it.
- **Elevation: a release starting a run the person didn't see.** `release_state()` still requires all of these, and every failure is a named `why`:
  - a vouched record that hasn't been released yet;
  - no id it waits on still open;
  - the base-branch run digest, gate and `sensitive` list unchanged;
  - `(tier, stage)` still in `HOLDS`;
  - no restart, upgrade or reask under way.
- **Denial of service: `hold --wait` after the change is dropped and closed.** It now stops when there is no record, and also on `OSError` or `UnicodeDecodeError` reading the intent. When `intent.md` is gone it prints `released: null` and doesn't call `_start_out()`, so it no longer runs git from a deleted directory. The loop is still bounded by `HOLD_WAIT`.
- **Autopilot.** `cmd_hold` still refuses every form before it branches.
- **The landing (`landing.py`, sensitive).** `released_by()` still only reads. The `land --close` call now catches `Exception` and reports `released_problem`, so a bad tree belonging to another change can no longer fail a close that has already landed. That fixes my round-1 nit, so I'm not raising it again.

**Low findings (not blocking):**
- **What `SEEN:` records versus what the question showed.** `SEEN:` is computed when `hold` runs, not when `start` asked the question. If another change starts overlapping in the seconds between the question and the answer, it goes into `SEEN:` without the person having seen it. That change still has to land through the train, and the run digest and gate still apply. This is a small gap against D3, not something exploitable. A fix would be to have `start` report its overlap ids, and have `hold` refuse when its `seen` differs from them, as it already does for `--run`.
- **Replaying a pre-release text (from round 1, still true).** The ledger vouches by content hash, and nothing in the rework changes that.
- **The `--release` / `fresh` race (from round 1).** Unchanged, and still only seconds wide.

**Nits:**
- NIT: plugins/factory/scripts/factory.py:2234: an approving record's content-hash vouch outlives `--release`, so restoring the pre-release text re-arms it while the change is still at a HOLDS stage; consider refusing a release once a session started after SINCE {robustness M low}
- NIT: plugins/factory/skills/build/SKILL.md:757: one line runs far past the file's wrap width {style S low}

The over-long line is now line 430 of `SKILL.md` (the `hold.plain … typed, holds without approving the run` line), at about 200 characters.

**The other reviewers' changes kept last round, as far as security reaches:**
- The fixes I could see were made:
  - `SEEN:` is recorded and left out of `new`.
  - `hold_wait()` stops on `record is None` before reading the intent, and handles a missing folder.
  - `released_by()` now catches every exception.
- I didn't re-review the test and UX items. They belong to those reviewers.

**Done well:**
- `SEEN:` is computed by the script and covered by the same vouch as `APPROVES:` and `RUN:`, so it can't widen what a release ignores without breaking the vouch.
- A record that differs in any field, `seen` included, is rewritten and vouched again rather than patched.

**What I checked:**
- Read `held_record()`, `release_state()`, `hold_wait()` and `cmd_hold()`, plus `released_by()` and its call site in `land --close`.
- Read the rework's diff of the build skill, my round-1 review and `decisions.md` (D2–D6 are open defaults, and I'm raising no decision).
- Read the round-2 gate record: attempt 1 had 1 failure (4,936 passed), and attempt 2 passed with exit 0 and `claude plugin validate --strict` green. I didn't run the gate myself.
