VERDICT: PASS

The round's three edits are accurate. They are prose only: an `AGENTS.md` paragraph, one parenthesis in the factory README's *Mechanism* list, and `landing.py`'s module docstring. The spec names no end-to-end command for them, so the closest path was reading the code the new wording describes.

## Notes
- `checks.md` doesn't exist in this change folder, so there are no acceptance checks to read.
- I ran no tests. The gate record for this round, `build/patch-1.gate.md`, reads `GATE: PASS` (`./check.sh --round --remote`, `Scope: round`, exit 0).

## Evidence
I read the diff against a5cce61b and the builder's report. All three passages now say the same thing: `factory.py` runs a `claude` session only through `_claude()`, reached from `agent`, which calls `cmd_seed_spec()` for a seed's spec draft and `cmd_autopilot_agent()` for autopilot's sessions.

I grepped `factory.py` to check that claim:
- `agent`'s dispatch calls `cmd_autopilot_agent()` at line 12375 and `cmd_seed_spec()` at line 12382.
- `_claude()` has three callers: the main path at line 12234, `cmd_autopilot_agent` at line 12473 and `cmd_seed_spec` at line 14358.
- Both named functions exist, so the new wording is true. The old "the one place" wording was the part that wasn't.

`landing.py` still parses as valid Python (`ast.parse` printed `ok`).
