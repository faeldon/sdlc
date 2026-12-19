ACCEPT: PASS

## Attempt 1

Held: The docs state the several-steps form: `tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'each line one step' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'One such line is one step' && grep -qF 'deploy_command' docs/REFERENCE.md && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'the last 20 non-empty lines' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'its last lines `SDLC-OWED:' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'the train state (`TRAIN_STATE`), for a landed change'` isn't read-only: `<` outside single quotes
Build: 719ead295953ec89
By: precheck

- held: The docs state the several-steps form: `tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'each line one step' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'One such line is one step' && grep -qF 'deploy_command' docs/REFERENCE.md && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'the last 20 non-empty lines' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'its last lines `SDLC-OWED:' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'the train state (`TRAIN_STATE`), for a landed change'` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: 719ead295953ec89

- The skills show every owed step: exit 0, passed
    (no output)
- The docs state the several-steps form: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 8ca6e05e4c7249af
By: train

- The skills show every owed step: exit 0, passed
    (no output)
- The docs state the several-steps form: exit 0, passed
    (no output)
