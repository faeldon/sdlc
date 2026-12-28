VERDICT: PASS

No Critical or Required findings. The patch does what R1 in `decisions.md` asks.

- **Removal on every no-carry path:** `carry_impact()` in `tests/remote_gate.py` now tracks whether the carry happened. Only a successful `update-index --add` counts. On every other path it runs `update-index --force-remove` on the temp index. A planted file at `IMPACT_PATH` can therefore no longer reach the runner when there is no usable map, a step raises, `hash-object` fails, or the add fails.
- **Carry success:** the `--cacheinfo` add replaces whatever `git add -A` staged at that path.
- **Failed removal:** a failed removal raises `Fallback`, so the gate takes the 75 path. It doesn't push a tree that may still hold the file. The builder's report says this was its own choice and the person's direction didn't cover it. It is the safe side, and the docstring says it.
- **Interrupts:** the `Interrupted` re-raise is unchanged.
- **`.gitignore`:** it now names the path. A test pins the line.

## Notes
- **Done well:** the new test covers both cases R1 names, no usable map and a failed carry. It also checks that the worktree's own file is left alone. The builder showed each case failing before the fix and with the removal skipped.
- **Not run:** I read the gate record and the builder's evidence but ran no tests of my own. The builder's report says it ran `tests/test_remote_gate.py` (136 passed) and ruff clean.
- **Gap, not a finding:** I read the diff for the `Interrupted`-during-removal case and found nothing wrong. No test covers a failing removal, which is the `Fallback` branch. It is a small branch, so I raised no finding.
- NIT: tests/test_remote_gate.py:931: no test makes `update-index --force-remove` fail, so the new `Fallback` branch is untested {tests S low}
