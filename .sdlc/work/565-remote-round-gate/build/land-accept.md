ACCEPT: PASS

## Attempt 1

Held: The round gate runs remote and the landing runs in full: `grep -qxF 'round_check = "./check.sh --round --remote"' .sdlc/config.toml && ! grep -qE '^[[:space:]]*land_rest[[:space:]]*=' .sdlc/config.toml && grep -q 'tests/remote_gate.py' .sdlc/config.toml` isn't read-only: `!` isn't a read-only program the list names
Build: 05952d9d60b85bc9
By: precheck

- held: The round gate runs remote and the landing runs in full: `grep -qxF 'round_check = "./check.sh --round --remote"' .sdlc/config.toml && ! grep -qE '^[[:space:]]*land_rest[[:space:]]*=' .sdlc/config.toml && grep -q 'tests/remote_gate.py' .sdlc/config.toml` isn't read-only: `!` isn't a read-only program the list names

## Attempt 2

Verdict: PASS
Build: b255536b119004cd

- The round gate runs remote and the landing runs in full: exit 0, passed
    (no output)
- The docs say where the round gate runs: exit 0, passed
    (no output)
- Design philosophy points at the Principles: exit 0, passed
    (no output)
- Nothing in the plugin changes: exit 0, passed
    (no output)
- The remote gate's helper gets the deep review: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 8eefa7ca6426e0f2

- The round gate runs remote and the landing runs in full: exit 0, passed
    (no output)
- The docs say where the round gate runs: exit 0, passed
    (no output)
- Design philosophy points at the Principles: exit 0, passed
    (no output)
- Nothing in the plugin changes: exit 0, passed
    (no output)
- The remote gate's helper gets the deep review: exit 0, passed
    (no output)
