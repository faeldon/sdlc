ACCEPT: PASS

## Attempt 1

Held: Autopilot's checks are said to run after --begin: `! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "autopilot's, before its train" && ! tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF 'and autopilot before its' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "autopilot's, after its train begins" && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'is checks still due before the commit'` isn't read-only: `<` outside single quotes
Build: 97769544d17dcd9a
By: precheck

- held: Autopilot's checks are said to run after --begin: `! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "autopilot's, before its train" && ! tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF 'and autopilot before its' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "autopilot's, after its train begins" && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'is checks still due before the commit'` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: 97769544d17dcd9a

- Autopilot's checks are said to run after --begin: exit 0, passed, 0.1s
    (no output)

## Attempt 3

Verdict: PASS
Build: 6422661b017ca06d
By: train

- Autopilot's checks are said to run after --begin: exit 0, passed, 0.1s
    (no output)
