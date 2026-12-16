ACCEPT: PASS

## Attempt 1

Held: The build skill says what an answer after the decision does: `span() { awk '/^ - \*\*`decide`\*\*:/{on=1} /^ - \*\*`direct`\*\*:/{on=0} on' plugins/factory/skills/build/SKILL.md | tr -s '[:space:]' ' '; } span | grep -qF 'An answer after the decision.' && span | grep -qF '`decided` refuses once `decision.md` is in' && span | grep -qF '`/sdlc-factory:decide <NNN>` records and asks that line after handback' && span | grep -qF 'an ESCALATE goes back to build instead'` isn't read-only: `(` outside single quotes
Build: c075231184d8cfb9
By: precheck

- held: The build skill says what an answer after the decision does: `span() { awk '/^ - \*\*`decide`\*\*:/{on=1} /^ - \*\*`direct`\*\*:/{on=0} on' plugins/factory/skills/build/SKILL.md | tr -s '[:space:]' ' '; } span | grep -qF 'An answer after the decision.' && span | grep -qF '`decided` refuses once `decision.md` is in' && span | grep -qF '`/sdlc-factory:decide <NNN>` records and asks that line after handback' && span | grep -qF 'an ESCALATE goes back to build instead'` isn't read-only: `(` outside single quotes

## Attempt 2

Verdict: PASS
Build: c075231184d8cfb9

- The build skill says what an answer after the decision does: exit 0, passed
    (no output)
- The factory README says what an answer after the decision does: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 4d8b570a1dc93bb3
By: train

- The build skill says what an answer after the decision does: exit 0, passed
    (no output)
- The factory README says what an answer after the decision does: exit 0, passed
    (no output)
