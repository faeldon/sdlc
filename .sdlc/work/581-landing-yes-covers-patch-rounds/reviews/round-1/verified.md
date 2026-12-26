- KEPT: security: C1: plugins/factory/scripts/patch_round.py:528: In a train round, `_reply_current()` checks only the vouched `<role>.build`, and `read_verified()` reads `verified.md` unvouched. `watched_texts()` guards only `WATCHED`, which doesn't cover `reviews/`, so the `patch-fix` builder can rewrite a reply or `verified.md` after the reviewers have written them. A flake leaves the build id unchanged, so the rewritten reply still counts.
- KEPT: docs: C2: AGENTS.md:417-425: The diff deleted the hook's description. `factory.py` still prints `prompts/orienting.md` (around line 8362), and `HEAD` has the sentence, so the deletion is a stale revert. Restore it and keep the new 581 sentence.
- KEPT: docs: C3: plugins/factory/README.md:237: The train bullet's `patches in place a change the gate found at fault…` line and the put-back sentence (`--eject` refuses) are over-long, with a hard line break lost. This is wrap only, so rewrap both at about 100 columns.

## Notes
I read `_train_verdicts()`, `_reply_current()`, `record_review_build()` and the `patch-fix` and `patch-arbitrate` prompt code in `patch_round.py`. I read `watched_texts()` in `factory.py`, and the `AGENTS.md` and `README.md` diffs. I ran no tests or gate.

- **C1:** I did not trace the flake path end to end through the `gate` prompt part. The unguarded `reviews/` and the unvouched `verified.md` are confirmed in the code.
- **C3:** Some long lines in the README diff are table rows, which are fine. Only the two prose lines need rewrapping.
