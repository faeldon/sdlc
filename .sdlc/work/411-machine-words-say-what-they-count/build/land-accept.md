ACCEPT: PASS

## Attempt 1

Held: The README qualifies the free turn by the default gate_jobs: `tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'so under the default `gate_jobs` a gate on its fixed weight never starts ahead of it'` isn't read-only: `<` outside single quotes
Build: ea713aa3e179411f
By: precheck

- held: The README qualifies the free turn by the default gate_jobs: `tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'so under the default `gate_jobs` a gate on its fixed weight never starts ahead of it'` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: ea713aa3e179411f

- The README qualifies the free turn by the default gate_jobs: exit 0, passed
    (no output)
- The reference names the Machine split as slots: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 551b5d3e1d7940f9
By: train

- The README qualifies the free turn by the default gate_jobs: exit 0, passed
    (no output)
- The reference names the Machine split as slots: exit 0, passed
    (no output)
