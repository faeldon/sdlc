ACCEPT: PASS

## Attempt 1

Held: Docs name directions, findings and the amendment: `tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- '--to direction' && \ tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- '- FINDING:' && \ tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- 'add a requirement:' && \ tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- 'factory.py amend' && \ tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- 'a finding no person has seen' && \ tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- 'a requirement only the person adds' && \ tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- '--to direction' && \ tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- '- FINDING:' && \ tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- 'add a requirement:' && \ tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- 'factory.py amend' && \ tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- 'a finding no person has seen' && \ tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- 'a requirement only the person adds' && \ tr -s '[:space:]' ' ' < AGENTS.md | grep -qF -- '`amend`, the second fixed edit' && \ tr -s '[:space:]' ' ' < AGENTS.md | grep -qF -- "\`tell\` is the person's write"` isn't read-only: `<` outside single quotes
Build: 6359eda084f56c0a
By: precheck

- held: Docs name directions, findings and the amendment: `tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- '--to direction' && \ tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- '- FINDING:' && \ tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- 'add a requirement:' && \ tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- 'factory.py amend' && \ tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- 'a finding no person has seen' && \ tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- 'a requirement only the person adds' && \ tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- '--to direction' && \ tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- '- FINDING:' && \ tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- 'add a requirement:' && \ tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- 'factory.py amend' && \ tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- 'a finding no person has seen' && \ tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF -- 'a requirement only the person adds' && \ tr -s '[:space:]' ' ' < AGENTS.md | grep -qF -- '`amend`, the second fixed edit' && \ tr -s '[:space:]' ' ' < AGENTS.md | grep -qF -- "\`tell\` is the person's write"` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: 6359eda084f56c0a

- Docs name directions, findings and the amendment: exit 0, passed
    (no output)
- REFERENCE drops the redundant version clause: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: d0f62138ed3fd41d
By: train

- Docs name directions, findings and the amendment: exit 0, passed
    (no output)
- REFERENCE drops the redundant version clause: exit 0, passed
    (no output)
