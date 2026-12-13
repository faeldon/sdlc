ACCEPT: PASS

## Attempt 1

Held: The docs name the machine budget: `grep -qF '[machine] slots' plugins/factory/README.md && grep -qF '[machine] slots' docs/REFERENCE.md && ! grep -q '^gate_jobs' .sdlc/factory.toml` isn't read-only: `!` isn't a read-only program the list names
Build: f5f46dc24d9b9a95
By: precheck

- held: The docs name the machine budget: `grep -qF '[machine] slots' plugins/factory/README.md && grep -qF '[machine] slots' docs/REFERENCE.md && ! grep -q '^gate_jobs' .sdlc/factory.toml` isn't read-only: `!` isn't a read-only program the list names

## Attempt 2

Held: The docs name the machine budget: `grep -qF '[machine] slots' plugins/factory/README.md && grep -qF '[machine] slots' docs/REFERENCE.md && ! grep -q '^gate_jobs' .sdlc/factory.toml` isn't read-only: `!` isn't a read-only program the list names
Build: a6820e37cb56719d
By: precheck

- held: The docs name the machine budget: `grep -qF '[machine] slots' plugins/factory/README.md && grep -qF '[machine] slots' docs/REFERENCE.md && ! grep -q '^gate_jobs' .sdlc/factory.toml` isn't read-only: `!` isn't a read-only program the list names

## Attempt 3

Verdict: PASS
Build: a6820e37cb56719d

- The docs name the machine budget: exit 0, passed
    (no output)

## Attempt 4

Verdict: PASS
Build: 2be5736d91083af5
By: train

- The docs name the machine budget: exit 0, passed
    (no output)
