ACCEPT: PASS

## Attempt 1

Held: Close, not ship, takes a seed out of the register in the docs: `! tr -s '[:space:]' ' ' < skills/idea/SKILL.md | grep -n "at ship" && ! tr -s '[:space:]' ' ' < guide/process.md | grep -n "sdlc.py ship. deletes the entry" && tr -s '[:space:]' ' ' < guide/process.md | grep -qF "Close takes the entry out of the register in the change's \`Close\` commit" && tr -s '[:space:]>' ' ' < templates/inbox.md | grep -qF "that change's close removes the entry, in its \`Close\` commit"` isn't read-only: `<` outside single quotes
Build: a54d6bf500d62e00
By: precheck

- held: Close, not ship, takes a seed out of the register in the docs: `! tr -s '[:space:]' ' ' < skills/idea/SKILL.md | grep -n "at ship" && ! tr -s '[:space:]' ' ' < guide/process.md | grep -n "sdlc.py ship. deletes the entry" && tr -s '[:space:]' ' ' < guide/process.md | grep -qF "Close takes the entry out of the register in the change's \`Close\` commit" && tr -s '[:space:]>' ' ' < templates/inbox.md | grep -qF "that change's close removes the entry, in its \`Close\` commit"` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: a54d6bf500d62e00

- Close, not ship, takes a seed out of the register in the docs: exit 0, passed
    (no output)
- Every reviewer and the arbiter name a bisect attempt as the bisect's: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 21164f61cb48f957
By: train

- Close, not ship, takes a seed out of the register in the docs: exit 0, passed
    (no output)
- Every reviewer and the arbiter name a bisect attempt as the bisect's: exit 0, passed
    (no output)
