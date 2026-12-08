---
id: 313
slug: host-skill-cases
tier: 2
impact: minor
stage: shipped
created: 2026-12-08
opened: 2026-12-07T21:54Z
updated: 2026-12-08
shipped: 2026-12-08
idea: 2026-12-08-6
depends_on: [303, 308]
serves: [O6]
origin: host
---

# 313 — A host declares its own skills' cases, and ship and the landing run them

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The skills' cases exist only in the plugin's own repo. `_cases_report()` in `scripts/sdlc.py`
returns `{"available": False}` unless `_own_repo()` is true and `evals/` exists, so in any host
`preflight`'s `cases` part, `run-cases` and the factory's landing (`land-check`'s `cases`,
`factory.py cases`) say nothing. A host whose own skills have an eval suite has to run it by hand,
outside ship and the landing, and its result never reaches `findings.md`'s `Skill evals:` note or
the landing's question.

A host has already written a runner for its suite and put a `[cases]` table in its
`.sdlc/config.toml`, proposing two keys (2026-12-08-6, from a host):

- `scope`: a command, offline and free, `{base}` filled in, printing JSON
  `{skills, cases: [{name, suite, allowance}], cap_usd}`: what the diff calls for, and the ceiling.
- `run`: a command, `{base}` and `{out}` filled in, writing into run-cases' own folder. Its last
  printed line is the `Skill evals: ran, X of N; failed: …; environment: …` note. It exits 1 on a
  failed or inconclusive case, and 2 when `{out}` is reused.

Today `sdlc.py config` warns `unknown section [cases]` on that table (`_apply_config()`), and
nothing reads it.

## Outcome

- A host's `[cases]` `scope` and `run`, read from the base branch's config, are what `cases`,
  `preflight`'s `cases` part and `run-cases` use in a host: `scope` gives the cases a change's diff
  calls for and the cap, `run` runs them into a fresh folder under `.sdlc/reports/`, and its last
  printed line is the note `findings.md` takes.
- The factory's landing shows and runs a host's cases as it does the plugin's own: in scope, capped,
  run before the question behind the harness's prompt, a failed or skipped case a signal.
- `sdlc.py config` no longer warns about `[cases]`; with no `[cases]` a host reads exactly as today.
- In the plugin's own repo nothing changes: its `evals/` suite still runs through `claude plugin
  eval`.
- `run` is never pre-approved, as `run-cases` isn't: each run is a paid call behind the person's
  prompt.
- **Moves O6:** a factory-built change in a host with its own skills lands with those skills
  checked, so it escapes no more often than one shipped by hand with its cases run.

## Affected

- **Area:** the skills' cases (`scripts/sdlc.py`), config, ship's cases branch, the factory's
  landing
- **Files & components:** `scripts/sdlc.py` (`CONFIG_KEYS`, `_cases_report()`, `cmd_run_cases()`,
  `cmd_cases()`), `plugins/factory/scripts/landing.py` (`_cases_part()`), `skills/ship/cases.md`,
  `docs/REFERENCE.md`, `defaults/config.toml`, tests
- **Downstream:** hosts that set `[cases]`; ship's and the landing's questions; findings.md's
  `Skill evals:` note, which `cases_note()` writes today and a host's `run` would write
- **Contracts:** a new config section (additive: unset keeps today's behaviour); a host command run
  only behind a prompt, never in `ALLOW_RULES` or `READ_ONLY`; `_config_at()` reading it from the
  base branch, so a change can't set its own; the `Skill evals:` note's shape, which ship reads

## Constraints

- No host command runs unasked: `scope` may run where `preflight` and `land-check` do only if it
  is offline and free by contract, and `run` only behind the harness's prompt.
- The plugin's own repo keeps its suite and its reruns as they are.
- A host's `run` output is trusted for its note line only; a line that isn't a `Skill evals:` note is
  a skip with why, never a pass.

## Open questions

- Should `scope` run unprompted inside `preflight` and `land-check` (it is offline and free by the
  host's contract), or only behind a prompt, with the plugin computing nothing until it has?
- ~~Is the `cap_usd` a host's `scope` prints a ceiling sdlc enforces, or one only shown?~~
  Resolved: only shown; sdlc has nothing to enforce it with (spec, *The cap*).
- ~~Do the key names stay `scope` and `run`, as the host proposed?~~ Resolved: yes (spec R1).
