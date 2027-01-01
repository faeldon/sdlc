VERDICT: PASS

Last round's kept change asked for two things: the words say to remove the file before the next round opens, and a round that opens with such a file refuses or asks first. The rework made the first and not the second. It does not break the end-to-end path. The original failure came from following the words inside the round that showed them. The words now say "before the next patch round opens", and `patch-round.md` says "this round opened with it there, so it can't add it back itself". The behaviour matches the spec's outcome for the person who follows the words as written.

- FINDING: A round that opens with such a file there still records it in `UNTRACKED:` and does not refuse or ask. A person who ignores the new words and removes the file inside that round still gets `land` refusing "there before patch round N opened". The rework handles this with wording and a test (`test_a_file_there_before_a_round_removed_inside_the_next_is_refused_again`). It does not add a guard.

## Notes
The change folder has no `checks.md`, so there are no acceptance checks to read.

## Evidence
- **Gate record:** I read `build/round-2.gate.md`. It is `GATE: PASS` for `./check.sh --round --remote`, Scope: round, exit 0. I did not run the gate again.
- **Diff:** I read the diff against 3dcb5903 for `landing.py`, `round_edits.py` and `patch-round.md`.
- **Tests:** I ran the named tests in `tests/test_land_base.py` with `SDLC_CPUS=2` and `-n 2`: 11 passed. They covered the before-a-round case, the unreadable round tree, the first-landing and later-edit cases, and the test that follows the words and lands the change with the file as the round left it.
- **Coverage gap:** The rework's tests pin both outcomes. The first follows the words, removing the file before round 2 opens, and the change lands. The second removes the file inside the next round and is refused again.
