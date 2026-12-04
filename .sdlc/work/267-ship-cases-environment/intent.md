---
id: 267
slug: ship-cases-environment
tier: 1
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T10:54Z
updated: 2026-12-04
shipped: 2026-12-04
idea:
depends_on:
fixes: [2026-12-04-45]
serves: [O6]
origin: self
---

# 267 — Ship's skill cases tell a broken sandbox from a broken ship

## Problem

On 2026-12-04, `factory.py cases` for 251-ship-rereview-reads-fixes and for
254-stopped-run-assumed-decisions each ran ship's three cases: `ship-behaviour` passed on both,
and `ship` and `ship-open-finding` both came back `environment`, with the same graders failing:
`asks-script` ("Bash called 0x") and `asks-the-question` ("pattern not found in last_message").
Two changes to different parts of ship landing on identical "environment" results means either
the sandbox no longer lets ship's flow reach its first command, or ship regressed and the case
calls it the environment. Either way the paid run, at most $5 a change, told the landing nothing.
Traces: `.sdlc/reports/cases-2026-12-04-6/` and `-7/`.

## Outcome

- The cause is found from the traces: whether ship's first command ran, and if not, whether the
  sandbox refused it or the session never tried.
- If the sandbox: the cases' scaffold (`evals/ship/`, `evals/ship-open-finding/`) is fixed so
  ship's flow runs. If ship: the skill is fixed.
- On a sound change, `ship` and `ship-open-finding` pass, or fail for a reason their graders name;
  neither reports `environment` on two changes running.
- **Moves O6:** a landing's skills' cases are evidence the person can rely on.

## Approach

- Read each trace's session for the first tool call and any refusal.
- Fix the scaffold or the skill, as found.
- Run the cases once after the fix, as the person's check (a paid run, in Verification).

## Constraints

- `run-cases` stays out of `ALLOW_RULES`, `check.sh` and CI: every run is paid.
- `tests/test_evals.py` keeps building every fixture and running `vet --strict` on it.

## Open questions

- Did `ship-behaviour` pass only because it never reaches ship's first command?
