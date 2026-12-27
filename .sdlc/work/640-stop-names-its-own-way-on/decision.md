DECISION: READY

**Why:** Round 2 is all `VERDICT: PASS`. The README fix kept from round 1 was made, and the `caller` and `head` defaults nit was too. The reviewers report that both callers, `--eject` and `--stop`, now get their own way on. A stop never names `train --eject`. Nothing moves when a put-back refuses, and the tests assert HEAD is unchanged. The round 2 gate shows `GATE: PASS`. No spec exists, since this is Tier 1, so the intent is the reference.

**Open items:** None. Every round-2 reviewer passed. The remaining nits are minor: resume.md line wrapping, an awkward README phrase, and the unquoted worktree path in the printed command.

**Decisions to confirm**
- SETTLED: D1: the intent's Constraints say no put-back wording may name a command that can't run in that state. Round 2's `_rounds_way_on` follows the default. It names the `reset --keep` by hand for both callers, then `train --eject` again and `/sdlc-factory:build` for an eject. The behaviour and docs reviewers confirmed this against the README. The wording is a rule of the printed text only, and nothing a put-back does changes.

**SHOWN**
- SHOWN: the patch-rounds refusal names a reset by hand and the build advice. It does not name "the round to change", which the intent's Approach first suggested. D1 records the reason: editing the worktree doesn't change the diff the put-back carries, so the eject would refuse again.
- SHOWN: D2 is an agent's finding, not a call. Under `--eject`, a left-edits refusal's way on has little left to do after a manual reset. The intent asks for that ending, so it was not raised as a change.

**For the person at ship:** Look first at `_left_way_on`, `_rounds_way_on`, `_put_back` and `_round_diffs` in `plugins/factory/scripts/train.py`. `train.py` is a sensitive path. Then read the put-back paragraph in `plugins/factory/README.md` (lines about 360–370) and the sentence in `plugins/factory/skills/land/resume.md`. No published interface is touched.

- IMPACT: patch — only the wording of the refusal and problem text that `train --eject` and `train --stop` print changes. Behaviour is unchanged.

- UNDONE: pre-existing: plugins/factory/scripts/train.py:1030: the `undo` text `git -C {tree} reset --keep {head}` doesn't quote the worktree path either, so a pasted command breaks when the path contains spaces. Quote it the same way as the nit above. → nit: plugins/factory/scripts/train.py: quote the worktree path in the printed `undo` and way-on commands {robustness S low}
