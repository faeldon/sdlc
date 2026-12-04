VERDICT: PASS

The change does what the intent says on the three subjects it names. The five recover-related tests in `tests/test_land.py` pass when run on their own.

## Notes
- **Multi-line item:** `read_recover()` keeps an item's indented lines, and `land_parts`, `land_shown` and `land_message` carry them. `test_a_recover_item_keeps_the_steps_under_it` shows them whole in `recover`, the preview and the commit's `How to recover:`.
- **Brace list and glob with a note:** `recover_subjects()` splits on commas outside `{…}` and `(…)`, expands braces and drops a trailing note. The test asserts both forms cover their paths.
- **Unreadable item:** a `- RECOVER:` line that doesn't read is refused quoting the approver's line. A subject that covers nothing is refused quoting that subject. The refusal now lists every uncovered path, not the first five.
- **One-line items:** they read as before; the approver's `RECOVER` line now names the shapes it reads.
- **`checks.md`:** the change has none, so there is nothing to read or run.
- **Not run:** the end-to-end landing in a host. The spec names no other path, so I ran the change's own landing tests.
- **Gate:** the record `build/round-1.gate.md` is PASS with exit 0.

## Evidence
$ cd <path-to-clone>/.claude/worktrees/242-recover-items-as-written && head -8 .sdlc/work/242-recover-items-as-written/build/round-1.gate.md
GATE: PASS

## Attempt 1

Verdict: PASS
Command: ./check.sh
Build: 5125d74465e50d1f
Exit: 0
exit: 0

$ uv run --group dev pytest tests/test_land.py -q -k "recover"
.....                                                                    [100%]
5 passed, 101 deselected in 53.89s
exit: 0

$ git diff $(git merge-base HEAD main) -- plugins tests
(diff of `approver.md`, `factory.py`, `landing.py` and `tests/test_land.py`, read)
exit: 0

$ cat .sdlc/work/242-recover-items-as-written/checks.md
(file does not exist: `[bat error] 'checks.md': No such file or directory`)
exit: 1
