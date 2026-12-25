# 565-remote-round-gate — entries

Retire 2026-12-24-13: taken in by 565-remote-round-gate

## [2026-12-25-14] [nit] The privacy check goes to `GH_HOST` when it is set, but the push always goes to github.com.

Raised by the security review of 565-remote-round-gate, round 2: tests/remote_gate.py:333: The privacy check goes to `GH_HOST` when it is set, but the push always goes to github.com. Pin the call with `--hostname github.com` so the check and the push name the same host

Theme: robustness
Paths: tests/remote_gate.py
Cost: S
Value: med
Raised by: 565-remote-round-gate (contract)
