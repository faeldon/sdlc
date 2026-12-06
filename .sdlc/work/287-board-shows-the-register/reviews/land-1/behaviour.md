VERDICT: PASS

The register and seed-card tests pass on the rebased tree. I found nothing to change.

## Notes
- **Gate:** the gate record for this round, `build/land-1.gate.md`, is green. It shows `GATE: PASS` from `./check.sh`, exit 0. I didn't run the gate again.
- **Rebase:** the only conflict was in `tests/test_board.py`. Both sides only added tests at the end of the file, and `build/land-1.md` says it kept both sets. The 265 test (`test_a_direct_step_sits_at_rework`) and the 287 register and seed-draft block are both present and pass.
- **End-to-end path:** the spec's path is the board's `/state.json` and page showing the register count, grouped seeds with the recommended one marked, and seed-draft cards. I ran the board tests that exercise those. The tests matching `seed`, `register` or `direct_step` gave 6 passed. I didn't start a live board server.
- **A second run:** one earlier command was moved to the background by the 120s timeout, and it later finished with exit 0. It ran `tests/test_board.py` and `tests/test_modules.py` with `-k "seed or register or direct_step or board"`. I'm not citing it.
- **checks.md:** this change has none, so there is nothing to read or run.

## Evidence
$ uv run --group dev pytest -q tests/test_board.py -k "seed or register or direct_step"
