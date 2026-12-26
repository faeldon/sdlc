VERDICT: PASS

I found no doc that this change's diff makes false. The rebase left `AGENTS.md`, `docs/PROCESS.md`, `docs/REFERENCE.md` and `plugins/factory/README.md` agreeing with each other and with the code I checked.

- The train patches in place, up to 3 rounds a change. A fourth round, a loop or a changed term stops it with `cause` `patch`. Autopilot's train never patches. These points read the same in all four docs.
- `train --patch`, `land --patched` and `OPENED-BY: train` are in `plugins/factory/scripts/train.py` and `plugins/factory/scripts/patch_round.py`. The README and REFERENCE name them correctly.
- `plugins/factory/README.md` and `docs/REFERENCE.md` both add the `patch` cause to the ejection list. `docs/PROCESS.md` adds `train --patch` to the patch-round diagram.
- Round 1's two kept doc changes, the `AGENTS.md` hook sentence and the README rewraps, were already fixed and accepted in round 2.

## Notes
- NIT: AGENTS.md:~301-313: the diff reflows the whole "skills' cases" paragraph, which holds no 581 content. The text is unchanged, but the reflow makes the diff harder to read {docs S low}
- NIT: docs/REFERENCE.md:~1733 and ~2860: the rewraps leave short ragged lines, such as a lone `` `bisections`, `` {docs S low}
- NIT: plugins/factory/README.md:~259-261 and ~319: the rewraps leave short ragged lines {docs S low}

The patch-round step table in `plugins/factory/README.md` adds the `check` and `arbitrate` rows with their timeouts. It says clearly that these are a train's round alone, so a reader can tell the train's round from a person's.

I read the full diff of `AGENTS.md`, `docs/PROCESS.md`, `docs/REFERENCE.md` and `plugins/factory/README.md`, plus the intent, the round-2 docs review and a few greps on `train.py` and `patch_round.py`. `docs/CONTRIBUTING.md` has no hunk in this diff, and its patch references (the lifecycle table and the module list) still hold. I did not re-verify every behavioural claim, such as the loop-detection details, against the code.
