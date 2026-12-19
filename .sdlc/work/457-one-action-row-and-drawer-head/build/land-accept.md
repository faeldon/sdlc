ACCEPT: PASS

## Attempt 1

Held: Docs name the action row: `tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'Yours section' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'action row' && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'escalated: answered' && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '`next:` line' && grep -qF 'action row' docs/FEATURES.md && grep -qF 'Yours section' docs/FEATURES.md && ! tr -s '[:space:]' ' ' < scripts/board.py | grep -qF "card's \`needs you:\` line"` isn't read-only: `<` outside single quotes
Build: fa3f274a61864eab
By: precheck

- held: Docs name the action row: `tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'Yours section' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'action row' && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'escalated: answered' && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '`next:` line' && grep -qF 'action row' docs/FEATURES.md && grep -qF 'Yours section' docs/FEATURES.md && ! tr -s '[:space:]' ' ' < scripts/board.py | grep -qF "card's \`needs you:\` line"` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: fa3f274a61864eab

- Docs name the action row: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: dd81fe5636b706ad
By: train

- Docs name the action row: exit 0, passed
    (no output)
