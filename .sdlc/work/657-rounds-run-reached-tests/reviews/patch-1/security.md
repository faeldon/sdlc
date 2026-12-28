VERDICT: PASS

## Notes

This round fixes the security finding I raised in round 1 (F2) as I asked, and I found nothing new that blocks it.

**What the change protects against.** The untrusted input is a file at `tests/remote_gate_impact.json` in the worktree, which a build agent or anything else in the checkout can write. Before this round, `git add -A` put such a file into the scratch commit whenever `carry_impact()` didn't carry its own. The runner's `carried()` then let it narrow a round to fewer tests, with no local check behind it. That is a tampering risk: the gate passes while running less than it should.

**Whether the fix closes it:**
- **Every path that carries nothing now removes the file.** `carried` is True only when `update-index --add` exits 0. On every other path, `update-index --force-remove -- tests/remote_gate_impact.json` runs on the temporary index. Those paths are: no usable map, a step that raised, `hash-object` failing, and the add failing. The one exception, `Interrupted`, is re-raised and makes no commit. The removal also drops the file when it is tracked in `HEAD`, which `.gitignore` alone would not do.
- **A removal that fails stops the remote round.** It raises `Fallback`, which sends the round back to the local gate. That is the safe side.
- **The other modes stay out of reach.** In `--full` and bisect runs, `carry_impact` isn't called and the file isn't removed. The runner can't use it there, though: `dispatch()` sends `changed` only in round mode (`remote_gate.py:1167`), so `_changed_of()` is None and `carried()` returns None. A bisect also passes `ids`, which skips `carried()` altogether. So a planted file can't narrow a landing or a bisect.
- **The `.gitignore` entry adds a second layer.** `git add -A` no longer stages the path at all.

**The tests.** `test_a_planted_impact_file_never_reaches_the_runner` checks that a planted file stays out of the pushed tree in two cases: when no map is usable and when the carry fails. It also checks that the worktree's file is left in place. The builder showed both cases failing with the removal turned off. `test_the_impact_path_is_ignored` checks the `.gitignore` line.

**What I ran and read.**
- I ran `pytest tests/test_remote_gate.py -k "planted or impact_path_is_ignored or failed_impact_carry or carries_the_impact"`: 6 passed.
- I read `scratch_commit()`, `carried()`, `shard_command()` and `dispatch()` to trace which modes the file can reach.
- The gate record `build/patch-1.gate.md` is `GATE: PASS` for `./check.sh --round --remote`.

**Left as it was.** The file a successful carry writes is built locally from `impact_gate.ruling()`, as in round 1. This round didn't change that, and I don't raise it again.
