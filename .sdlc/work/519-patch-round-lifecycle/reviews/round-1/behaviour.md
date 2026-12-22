VERDICT: PASS

## Notes

**End-to-end path.** The spec's path is `land-check` and `status` while a patch round runs. I ran both real CLIs on a scratch repo. The patch round records were written by the scratch script through the factory's own vouching, so no builder session ran.

| Change state | `land-check` | `status` |
| --- | --- | --- |
| At `test`, no round | clear | |
| At `test`, round running | not clear; the wait signal, kind `unbuilt`, also in the question | |
| At `test`, round stopped | the `stopped` signal, in its existing words | |
| Landed, no round | clear | `→ /sdlc-factory:land 001` |
| Put back, round running | the wait signal | the wait on the Landing line |
| Put back, round done with no review | `changed since its last review: patched.txt` | `→ /sdlc-factory:land 001` |

This matches R1, R5 and R7. In the scratch fixture, `status` listed the `test`-stage change under Needs you as `decision intent`. The spec makes no claim about that line.

**Suite.** The gate record for round 1 is PASS with `Scope: round`. I also ran the spec's first three test selections, and they passed: 28, then 13, then 41 with 19 skipped. I did not run the fourth selection or `./check.sh`.

**`checks.md`, "The docs name a running patch round": I expect it to pass.** I read it and did not run it. I looked for its phrases in the factory README and the land skill and found them, allowing for line wraps. The `REFERENCE.md` and `CONTRIBUTING.md` phrases are in the diff as quoted. The check only reads files, so it leaves the tree unchanged.

**Not run.**
- The spec's manual mutation, adding a `paused` state to the declaration, because it needs a file edit. `test_every_reader_has_a_cell_for_every_state` covers the same logic with a sample declaration, and the builder reports having run the mutation.
- The person's step with a real patch round in progress.

## Evidence

```
$ uv run --group dev pytest -q tests/test_patch_lifecycle.py tests/test_patch_round.py
$ uv run --group dev pytest -q tests/test_land.py -k "kept or patch or unbuilt or unreviewed"
$ uv run --group dev pytest -q tests/test_board.py -k "put_back or patching"
$ mkdir /tmp/bc519.ul3XOH/again
$ uv run --group dev python /tmp/bc519.ul3XOH/e2e.py /tmp/bc519.ul3XOH/again
```
