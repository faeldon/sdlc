ACCEPT: PASS

## Attempt 1

Held: The SHARED_CHILDREN comment names a step's share of the machine's slots: `tr -s '[:space:]' ' ' < tests/test_modules.py | grep -qF "with a step's share of \`[machine] slots\` (one argument)" && ! grep -qF 'the share of `gate_jobs`' tests/test_modules.py` isn't read-only: `<` outside single quotes
Build: 5bcb26cb3fa822fc
By: precheck

- held: The SHARED_CHILDREN comment names a step's share of the machine's slots: `tr -s '[:space:]' ' ' < tests/test_modules.py | grep -qF "with a step's share of \`[machine] slots\` (one argument)" && ! grep -qF 'the share of `gate_jobs`' tests/test_modules.py` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: 5bcb26cb3fa822fc

- The SHARED_CHILDREN comment names a step's share of the machine's slots: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: b713e47b5be689b1
By: train

- The SHARED_CHILDREN comment names a step's share of the machine's slots: exit 0, passed
    (no output)
