VERDICT: PASS

On a plain-numbered spec, the move, change, drop and add edits now do what the intent says, after the rebase too. I found nothing to fix.

## Notes

- **End to end:** the change has no `spec.md` (Tier 1), and the intent names no command for a person to run. The closest path is `requirement_items()` and the edit functions on real specs, plus the change's own `verdicts` and `instruct --set --clear` tests.
- **Specs in history:** my script read 280 `spec.md` versions.
  - All 257 with `R<n>` items read exactly as they did at the rebase base.
  - 22 plain-numbered ones now read as requirements. Every move, change, drop and add on their open items kept the ids right.
- **One disagreement with close's measuring:** on a version of the 048 spec, the factory reads `R1` to `R14`, while `metrics.requirements()` reads only `R7`, taken from a wrapped line. The factory's reading is the right one. The `metrics.py` side is code this change didn't touch, already answered as D1 and listed for filing in `decision.md`.
- **Sample edits:** a changed, dropped or moved item keeps its number. An added one is `4.` with id `R4`.
- **`instruct`:** `--help` shows `--clear {check,name}`. I didn't run `--set` itself, since it is the person's write and refuses an agent's session. The tests cover it.
- **Tests:** the named runs passed, 102 and then 137.
- **`checks.md`:** the change folder has none.
- **Gate:** I didn't rerun it. I read `build/round-1.gate.md` and the head of `build/patch-1.gate.md`, both PASS with `Scope: round`. I saw no separate gate record for this landing round in `build/`.

## Evidence

```
$ cd <path-to-clone>/.claude/worktrees/539-plain-numbered-requirements && uv run --group dev python "${TMPDIR:-/tmp}/beh539l1/e2e.py" "${TMPDIR:-/tmp}/beh539l1"
$ uv run --group dev pytest -q -n 2 tests/test_factory_loop.py -k "plain or wrapped or amend or rewrite or move or unread" tests/test_supervisor.py
$ uv run --group dev pytest -q -n 2 tests/test_supervisor.py tests/test_skills.py -k "clear or set or instruct or forms or flag"
$ uv run --quiet --script plugins/factory/scripts/factory.py instruct --help
```
