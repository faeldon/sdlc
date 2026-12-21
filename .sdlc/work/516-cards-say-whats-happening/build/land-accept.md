ACCEPT: PASS

## Attempt 1

Held: The docs name the handover: `has() { tr -s '[:space:]' ' ' < "$1" | grep -qF -- "$2" || { echo "$1 lacks: $2"; return 1; }; }; for f in docs/REFERENCE.md AGENTS.md plugins/factory/README.md skills/close/SKILL.md; do has "$f" land_deploy_handover || exit 1; done; has docs/REFERENCE.md 'land_deploy_handover = [77]' && has docs/REFERENCE.md '- `waiting`: it exited with a code' && has docs/REFERENCE.md '`deploy · waiting on you`' && has AGENTS.md '`waiting` on an exit' && has plugins/factory/README.md '`waiting` on you' && has skills/close/SKILL.md '`deploy.state` `waiting`'` isn't read-only: `(` outside single quotes
Build: e31c8cbf61765e35
By: precheck

- held: The docs name the handover: `has() { tr -s '[:space:]' ' ' < "$1" | grep -qF -- "$2" || { echo "$1 lacks: $2"; return 1; }; }; for f in docs/REFERENCE.md AGENTS.md plugins/factory/README.md skills/close/SKILL.md; do has "$f" land_deploy_handover || exit 1; done; has docs/REFERENCE.md 'land_deploy_handover = [77]' && has docs/REFERENCE.md '- `waiting`: it exited with a code' && has docs/REFERENCE.md '`deploy · waiting on you`' && has AGENTS.md '`waiting` on an exit' && has plugins/factory/README.md '`waiting` on you' && has skills/close/SKILL.md '`deploy.state` `waiting`'` isn't read-only: `(` outside single quotes

## Attempt 2

Verdict: PASS
Build: e31c8cbf61765e35

- The docs name the handover: exit 0, passed
    (no output)
- The supervisor reads a handover as the person's: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 5e1324c62a7433cf
By: train

- The docs name the handover: exit 0, passed
    (no output)
- The supervisor reads a handover as the person's: exit 0, passed
    (no output)

## Attempt 4

Verdict: PASS
Build: 210211f1c14d3134

- The docs name the handover: exit 0, passed
    (no output)
- The supervisor reads a handover as the person's: exit 0, passed
    (no output)

## Attempt 5

Verdict: PASS
Build: 0081dac73d782743
By: train

- The docs name the handover: exit 0, passed
    (no output)
- The supervisor reads a handover as the person's: exit 0, passed
    (no output)
