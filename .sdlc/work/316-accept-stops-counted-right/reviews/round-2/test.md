VERDICT: PASS

## Notes

- **Kept change:** it was made. `docs/REFERENCE.md` now says, word for word and after the `By: autopilot` clause, that a loop's attempt recorded before its `By:` line existed can't be told from a person's, and is counted.
- **Scope of the rework:** it touches only `docs/REFERENCE.md`. No requirement or test coverage changes from round 1, and the added sentence needs no test of its own.
- **Gate:** `build/round-2.gate.md` records `GATE: PASS` for `./check.sh` (exit 0, tree unchanged). Its saved output tail has no test count.
- **Checks:** there is no `checks.md` to judge.
- **Tests run:** none this round, since no claim here depends on one.

- NIT: docs/REFERENCE.md:1674: the rewrap left the line starting "resolved conflicts (`landing`)" far longer than the lines around it; wrap it before "`depth`:" or reflow the paragraph {style S low}
