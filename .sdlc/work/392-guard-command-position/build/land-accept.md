ACCEPT: PASS

## Attempt 1

Held: The docs say where a step is matched: `tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'Where a step is matched:** where the call would run it' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'Text the call only writes is not a run: a quoted heredoc' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'A PowerShell call is matched on its text' && tr -s '[:space:]' ' ' < scripts/guard.py | grep -qF 'A step is matched where the call would run it' && tr -s '[:space:]' ' ' < scripts/guard.py | grep -qF 'Text the call only writes is not a run: a quoted heredoc, a quoted argument' && tr -s '[:space:]' ' ' < scripts/guard.py | grep -qF 'a literal `eval "…"`' && tr -s '[:space:]' ' ' < scripts/guard.py | grep -qF 'an `eval` or `sh -c` of a built string' && tr -s '[:space:]' ' ' < scripts/guard.py | grep -qF 'A PowerShell call is matched on its text'` isn't read-only: `<` outside single quotes
Build: 5e5d6fb4cda95f9d
By: precheck

- held: The docs say where a step is matched: `tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'Where a step is matched:** where the call would run it' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'Text the call only writes is not a run: a quoted heredoc' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'A PowerShell call is matched on its text' && tr -s '[:space:]' ' ' < scripts/guard.py | grep -qF 'A step is matched where the call would run it' && tr -s '[:space:]' ' ' < scripts/guard.py | grep -qF 'Text the call only writes is not a run: a quoted heredoc, a quoted argument' && tr -s '[:space:]' ' ' < scripts/guard.py | grep -qF 'a literal `eval "…"`' && tr -s '[:space:]' ' ' < scripts/guard.py | grep -qF 'an `eval` or `sh -c` of a built string' && tr -s '[:space:]' ' ' < scripts/guard.py | grep -qF 'A PowerShell call is matched on its text'` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: 5e5d6fb4cda95f9d

- The docs say where a step is matched: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: ce04b9e89cac2e0b
By: train

- The docs say where a step is matched: exit 0, passed
    (no output)
