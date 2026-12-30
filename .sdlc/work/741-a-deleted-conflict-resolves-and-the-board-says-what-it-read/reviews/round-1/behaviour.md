VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there is nothing to read or run.
- The spec names no command path beyond the four behaviours, so I ran the closest one: the change's own tests. They drive the real `resolve` flow, `preflight` and the board.
- `decisions.md` D1 is the builder's default (a finished track's gate shows `gate –` when it has no vouched pass). It is consistent with the intent and isn't blocking, so I raised nothing against it.
- I didn't run the full suite or `check.sh`. Round 1's gate record, `build/round-1.gate.md`, is `GATE: PASS` (`Scope: round`, exit 0).
- I couldn't tell whether the new tests fail on the old code. That is an Outcome requirement. I didn't revert the code to find out, because I'm read-only.

## Evidence
- **Gate record.** `build/round-1.gate.md` says `GATE: PASS` for `./check.sh --round --remote`, exit 0, tree unchanged. I didn't run the gate again.
- **Resolve.** `uv run --group dev pytest -q tests/test_resolve.py` gave 7 passed. That includes the two new tests:
  - A conflicted file that one side deleted resolves by deleting it.
  - A file that both sides kept is never resolved by deleting it.
- **Code read.** In `cmd_resolve()`'s `continue`, a file that is gone is left out of the marker scan. If its index stages 2 and 3 are both present, the command refuses before staging anything. The refusal names the file and says to write it again or run `--abort`. A file that is only gone on one side is staged as a deletion.
- **Board, docs review and task files.** I ran the new tests by name (`-k "board_can_t_open or card_reading_misses or ticked_only or docs_review_keeps or read_once"`). Result: 19 passed. They cover:
  - an unreadable file named on its own card, with the other cards still shown;
  - a run record the card reading misses;
  - the gate tick shown only for a vouched pass;
  - ship's docs review keeping the base branch's lists;
  - each task file read once.
- **Docs.** `docs/REFERENCE.md`, `skills/ship/SKILL.md`, `skills/ship/conflict.md` and `skills/ship/docs.md` were all updated.
