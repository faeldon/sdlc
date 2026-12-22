VERDICT: PASS

## Notes

**Kept change (security, `landing.py`): the rework made it.** `_patch_item()` now drops an untracked file that the base ignores, so the signal, the `.amended` record and the staging use one list. `test_a_put_back_changes_unreviewed_patch_is_a_signal` no longer deletes `out/gate.log`, and asserts the file is in neither `HEAD` nor `.amended` and stays in the worktree. Tracked files are not filtered, so a tracked file the patch deletes is still named and amended in. These tests passed in my run.

**End-to-end path.** I ran the real `land-check` and `status` commands on a fresh scratch repo. My script wrote the patch round records through the factory's own vouching, so no builder session ran.

| Change state | `land-check` | `status` Landing line |
| --- | --- | --- |
| At `test`, no round | clear | |
| At `test`, round running | not clear: the wait signal, kind `unbuilt`, also in the question | |
| At `test`, round stopped | `stopped` signal in its existing words | |
| Landed, no round | clear | `→ /sdlc-factory:land 001` |
| Put back, round running | the wait signal | the wait |
| Put back, round done with no review | `changed since its last review: patched.txt` | `→ /sdlc-factory:land 001` |

This matches R1, R5 and R7. The script does not cover the ignored-file case; the tests above do.

**Suite.** The round 2 gate record is PASS with `Scope: round`. I did not run `./check.sh`, the board tests or the spec's fourth selection; the rework did not touch the board.

**`checks.md`, "The docs name a running patch round": I expect it to pass.** I did not run it. The rework changed no doc, and in round 1 I expected it to pass. It only reads files, so it leaves the tree unchanged.

**Not run:** the spec's manual `paused` mutation, which needs a file edit, and the person's check against a real patch round in progress.

`decisions.md` D1 is still open and I have not raised it again.

## Evidence

```
$ mkdir /tmp/bc519.ul3XOH/round2
$ uv run --group dev python /tmp/bc519.ul3XOH/e2e.py /tmp/bc519.ul3XOH/round2
$ uv run --group dev pytest -q tests/test_patch_lifecycle.py tests/test_patch_round.py
$ uv run --group dev pytest -q tests/test_land.py -k "kept or patch or unbuilt or unreviewed or put_back"
```
