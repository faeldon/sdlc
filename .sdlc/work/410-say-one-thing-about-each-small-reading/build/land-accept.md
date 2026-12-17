ACCEPT: PASS

## Attempt 1

Held: Docs read a missing serves: line as no problem: `! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'reports a missing line' && ! tr -s '[:space:]' ' ' < skills/setup/SKILL.md | grep -qF 'for a missing `serves:` line' && ! tr -s '[:space:]' ' ' < skills/setup/drafts.md | grep -qF 'every open change needs a `serves:` line' && ! grep -qF 'owes no `serves:` line' scripts/sdlc.py && ! grep -qF 'serves: missing' scripts/sdlc.py && ! tr -s '[:space:]' ' ' < scripts/retro.py | grep -qF '(`unlinked`, from before the doc)' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'with no line reads as serving no outcome' && tr -s '[:space:]' ' ' < skills/setup/drafts.md | grep -qF 'with none reads as serving no outcome'` isn't read-only: `<` outside single quotes
Build: 01a81fea4a0d3e9d
By: precheck

- held: Docs read a missing serves: line as no problem: `! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'reports a missing line' && ! tr -s '[:space:]' ' ' < skills/setup/SKILL.md | grep -qF 'for a missing `serves:` line' && ! tr -s '[:space:]' ' ' < skills/setup/drafts.md | grep -qF 'every open change needs a `serves:` line' && ! grep -qF 'owes no `serves:` line' scripts/sdlc.py && ! grep -qF 'serves: missing' scripts/sdlc.py && ! tr -s '[:space:]' ' ' < scripts/retro.py | grep -qF '(`unlinked`, from before the doc)' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'with no line reads as serving no outcome' && tr -s '[:space:]' ' ' < skills/setup/drafts.md | grep -qF 'with none reads as serving no outcome'` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: 01a81fea4a0d3e9d

- Docs read a missing serves: line as no problem: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 581294e68940d955

- Docs read a missing serves: line as no problem: exit 0, passed
    (no output)
