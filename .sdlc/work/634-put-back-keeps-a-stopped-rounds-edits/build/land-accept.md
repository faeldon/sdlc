ACCEPT: PASS

## Attempt 1

Held: A put-back's account names a stopped round's edits: `tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'A running or stopped round'"'"'s edits, and anything else uncommitted outside the change'"'"'s folder, come back uncommitted on that commit, never committed' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'the refusal names each path for you to keep or discard' && ! grep -qF 'a change whose round left edits is never put back' tests/test_train.py` isn't read-only: `<` outside single quotes
Build: e1ab7bf34c9bbf18
By: precheck

- held: A put-back's account names a stopped round's edits: `tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'A running or stopped round'"'"'s edits, and anything else uncommitted outside the change'"'"'s folder, come back uncommitted on that commit, never committed' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'the refusal names each path for you to keep or discard' && ! grep -qF 'a change whose round left edits is never put back' tests/test_train.py` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: 63dc67a998afa1db

- A put-back's account names a stopped round's edits: exit 0, passed, 0.0s
    (no output)

## Attempt 3

Verdict: PASS
Build: 4b2c60b4720d2b29
By: train

- A put-back's account names a stopped round's edits: exit 0, passed, 0.0s
    (no output)
