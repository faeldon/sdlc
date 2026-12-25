# 575-remote-runs-when-it-pays — entries

## [2026-12-26-1] [nit] move the subtraction (and a non-dict step) inside the `try`/guard so a malformed `jobs` entry gives None rather than an exception after the verdict

Raised by the security review of 575-remote-runs-when-it-pays, round 1: tests/remote_gate.py:331: move the subtraction (and a non-dict step) inside the `try`/guard so a malformed `jobs` entry gives None rather than an exception after the verdict

Theme: robustness
Paths: tests/remote_gate.py
Cost: S
Value: med
Raised by: 575-remote-runs-when-it-pays (contract)
