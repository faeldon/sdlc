ACCEPT: PASS

## Attempt 1

Held: The docs name the wide room: `for f in plugins/factory/README.md plugins/factory/MACHINE.md docs/REFERENCE.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF 'wide room' || exit 1; done && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'agents 6 of 6, small commands 9 of 17' && tr -s '[:space:]' ' ' < plugins/factory/MACHINE.md | grep -qF 'agents <used> of <size>' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'agents <n> of <n>' && ! tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'Agents together never hold more than the pool less'` isn't read-only: `<` outside single quotes
Build: 943a21aeb7c82c8f
By: precheck

- held: The docs name the wide room: `for f in plugins/factory/README.md plugins/factory/MACHINE.md docs/REFERENCE.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF 'wide room' || exit 1; done && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'agents 6 of 6, small commands 9 of 17' && tr -s '[:space:]' ' ' < plugins/factory/MACHINE.md | grep -qF 'agents <used> of <size>' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'agents <n> of <n>' && ! tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'Agents together never hold more than the pool less'` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: 943a21aeb7c82c8f

- The docs name the wide room: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 463bd540fd844814
By: train

- The docs name the wide room: exit 0, passed
    (no output)
