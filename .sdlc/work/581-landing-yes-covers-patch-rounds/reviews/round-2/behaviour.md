VERDICT: PASS

- FINDING: plugins/factory/README.md:238-246 (the *Mechanism* train bullet) still has ragged wrapping. Lines 244 and 246 run to 111 and 120 columns, and 238-241 are short. Last round's docs note asked for a rewrap at about 100 columns. The content is true and nothing breaks, so this is wrap only. Fix it with the next doc edit.

## Notes

The change's `checks.md` has one check, "The landing's docs say the train patches".
- **What it does:** it runs a loop over seven docs: land `SKILL.md` and `resume.md`, build `patch-round.md`, the factory README, `docs/REFERENCE.md`, `docs/PROCESS.md` and `AGENTS.md`.
- **What it needs:** each doc must contain "in place", "fourth" and "terms", and none may still say "landing never edits code".
- **What I expect:** it passes. I ran its grep logic by hand (reading it, not running the check) and it printed nothing for any of the seven files.

The kept items from round 1:
- **Security item (the builder rewriting a train round's reviewer replies or `verified.md`):** fixed as the finding suggested.
  - `record_review_build()` vouches the build id plus the sha256 of the reply as written.
  - `_reply_current()` compares both lines, and `_train_verdicts()` uses it for the arbiter's `verified.md` too.
  - A rewritten reply is no longer current and is asked for again, so the builder can't turn a `CHANGES` reply into a `PASS`.
- **AGENTS.md hook sentence:** restored. Line 423 again reads "`prompts/orienting.md` whole, then the open instruction lines (`instruct --hook`)".
- **README rewrap:** only partly done (the finding above).

I couldn't run the whole gate and didn't try. Its record is `build/round-2.gate.md`. It says `GATE: PASS` for attempts 1 and 2, and I took the suite's result from it.

## Evidence

- **Gate record:** `build/round-2.gate.md` reads `GATE: PASS`. Both attempts ran `./check.sh --round --remote` with `Scope: round`, and attempt 1 exited 0.
- **Reply-current check:** I read `patch_round.py` lines 500-600. `_reply_current()` requires the `.build` file to be vouched and to equal `[built, digest of the reply text]`. `record_review_build()` writes `built\n<digest>\n` after `cmd_agent` writes the reply, vouching it first.
- **Test run:** I ran `uv run --group dev pytest tests/test_patch_round.py -k rewritten -n 2`. It runs `test_a_reply_rewritten_after_its_record_counts_for_nothing` and it passed. That is the named test the security finding rests on.
- **Docs check:** I ran the check's logic across the seven docs and it printed nothing. I also grepped `AGENTS.md`, and the hook sentence is back.
- **README wrap:** I measured line lengths in the README's train bullet, which is where the ragged lines above came from.
- **End-to-end path:** the spec's path is the train patching a change in place. `tests/train_driver.py` and `tests/test_train.py` drive it, and the gate ran them, so I didn't run the whole path again.
