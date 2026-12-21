ACCEPT: PASS

## Attempt 1

Held: The handback mark is documented: `grep -qF '`wait_depends`' scripts/metrics.py && grep -qF '`wait_handed`' scripts/metrics.py && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'rows, and a handback row, {"mark": "handback"' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'rows and its handback row, which close reads'` isn't read-only: `<` outside single quotes
Build: 7b226afa292d8bde
By: precheck

- held: The handback mark is documented: `grep -qF '`wait_depends`' scripts/metrics.py && grep -qF '`wait_handed`' scripts/metrics.py && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'rows, and a handback row, {"mark": "handback"' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'rows and its handback row, which close reads'` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: 7b226afa292d8bde

- The handback mark is documented: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 6b4b74e2fb1a139a
By: train

- The handback mark is documented: exit 0, passed
    (no output)
