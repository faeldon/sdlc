VERDICT: PASS

Both kept docs findings are fixed. The README's *Decisions* section, the build skill's `decide` step and the `decided_after_decision()` refusal text now say the same two things:
- **No answer written:** the supervisor writes no answer once `decision.md` is in. An answer already written stays unbuilt, in "the ledger" (README) or `decisions.md` (skill and refusal text). `agent --task decided` refuses.
- **When `decide` asks:** `/sdlc-factory:decide NNN` records and asks the line after handback. An ESCALATE goes back to build instead, with `/sdlc-factory:build NNN`.

## Notes
The spec names no command path beyond the refusal and the docs, so the end-to-end path was the closest one the change's own tests exercise. I ran 4 tests (`decided_after_decision` and "after the decision"), all passed. I did not run the gate; I did not read its record either, so my verdict doesn't rest on it. My first shell attempt exited 75 because the machine's slots stayed short, and I re-ran it.

The 406 acceptance checks in `checks.md` are read, not run:
- **"The build skill says what an answer after the decision does":** I expect it to pass.
  - The `decide` bullet starts at the `   - **`decide`**:` line, which matches exactly once.
  - After whitespace normalising, the bullet holds all four phrases the check greps for: `An answer after the decision.`, `` `decided` refuses once `decision.md` is in ``, `` `/sdlc-factory:decide <NNN>` records and asks that line after handback `` and `an ESCALATE goes back to build instead`.
- **"The factory README says what an answer after the decision does":** I expect it to pass. All four phrases are present, and I grepped the two I wasn't sure of ("A builder report written after the approver's decision is a `stop` too" and "its way out is `/sdlc:ship <NNN>`").

## Evidence
$ cd <path-to-clone>/.claude/worktrees/406-no-build-after-the-decision-goes-unreviewed; grep -n "def decided_after_decision" -A30 plugins/factory/scripts/factory.py; grep -n "after the decision\|decide NNN\|decide <NNN>\|stays in" plugins/factory/README.md plugins/factory/skills/build/SKILL.md

$ cd <path-to-clone>/.claude/worktrees/406-no-build-after-the-decision-goes-unreviewed; sed -n 676,692p plugins/factory/README.md; sed -n 719,732p plugins/factory/skills/build/SKILL.md

$ cd <path-to-clone>/.claude/worktrees/406-no-build-after-the-decision-goes-unreviewed; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -oF "A builder report written after the approver's decision is a \`stop\` too" ; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -oF 'its way out is `/sdlc:ship <NNN>`'; grep -c '^   - \*\*`decide`\*\*:' plugins/factory/skills/build/SKILL.md; uv run --group dev pytest -q -k "decided_after_decision or after_the_decision" plugins tests 2>&1 | tail -5
