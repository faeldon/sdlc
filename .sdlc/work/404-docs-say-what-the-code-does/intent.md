---
id: 404
slug: docs-say-what-the-code-does
tier: 1
impact: patch
stage: shipped
created: 2026-12-16
opened: 2026-12-16T12:23Z
updated: 2026-12-16
shipped: 2026-12-16
idea: [2026-12-14-4, 2026-12-14-6, 2026-12-13-15, 2026-12-08-37]
depends_on:
serves: [O1]
origin: self
fixes: [2026-12-14-4, 2026-12-14-6, 2026-12-13-15, 2026-12-08-37]
---

# 404 — Six docs that say something the code no longer does

## Problem

Reviews of earlier changes found six places where a doc, a template note or an agent brief says
something false or misleading. Each was out of its change's scope, so each was filed and left:

- **`docs/REFERENCE.md` still calls the audit `check` (2026-12-14-4).** Lines around 658–659, 680,
  696, 706, 710, 752, 762, 816 and 1303 name the change-folder and register audit `sdlc.py check`,
  although line 577 says it was renamed `sdlc.py vet` with no alias. The `[commands] check`
  mentions are right and stay.
- **The factory README's risk-signal list leaves out two signals (2026-12-14-6).**
  `plugins/factory/README.md` near line 209 lists the landing's signals without `behind` or a
  person's step, though its own `[land] behind` and person's-step passages say both are signals.
- **The factory README's config block files `mode` under `[light]` (2026-12-13-15).** Near line
  759, `mode = "auto"` (and the commented `gate_jobs`) sit under the `[light]` header, so a host
  that copies the block sets `light.mode`, an unknown key, and its mode is ignored.
- **The `checks.md` template's note says the landing always reruns the checks before it commits
  (2026-12-08-37).** `templates/checks.md` doesn't say that a factory landing skips that run for
  checks its `precheck` already passed, nor that it runs them again as stacked.
- **The spec-writer's brief contradicts itself (nit 2026-12-14-3).**
  `plugins/factory/agents/spec-writer.md` near line 41 opens a bullet with "each naming the test
  that would fail without it", which a sentence below contradicts for revert-only requirements
  proved by a check.
- **The guard's refusal gives the wrong advice for a mention (nit 2026-12-15-21).** When the
  user-only guard denies a call (`scripts/guard.py`, its `deny` reason, and `docs/REFERENCE.md`
  near line 574), it tells the model to ask the person to start the owning skill. That is right for
  a real run of a step, but a call that only mentions the step in command position (a message, a
  grep pattern) needs rewording, not a skill.

## Outcome

- `docs/REFERENCE.md` names the audit `sdlc.py vet` everywhere it means the audit, and `[commands]
  check` where it means the host's check.
- The factory README's risk-signal list names `behind` and a person's step; its config block puts
  `mode` (and the commented `gate_jobs`) above `[light]`, under the table they belong to.
- `templates/checks.md`'s note says a factory landing runs checks `precheck` passed only as
  stacked, and the rest before the commit and again as stacked.
- The spec-writer's bullet says "the test or check that would fail without it".
- The guard's deny reason, and REFERENCE.md's account of it, say: to run the step, ask the person
  to start the skill; if the call only mentions the step, reword it so the step's name isn't in
  command position. The guard's tests pin the new words.
- `./check.sh` passes.
- **Moves O1:** a host reading the reference, the README or a template while setting up is told
  what the plugin actually does.

## Affected

- **Area:** docs, one template note, one agent brief, and the guard's refusal text.
- **Files & components:** `docs/REFERENCE.md`, `plugins/factory/README.md`, `templates/checks.md`,
  `plugins/factory/agents/spec-writer.md`, `scripts/guard.py` (the deny reason's wording only),
  and the tests that pin any of these words.
- **Downstream:** hosts reading the docs; the spec-writer; any model the guard refuses.
- **Contracts:** `templates/` keeps the shipped docs' one shape (`tests/test_defaults.py`); the
  guard decides exactly as it does now, and only its words change.

## Constraints

- No behaviour changes: the guard denies, asks and stays silent on the same calls as today.
- `templates/checks.md` keeps its shape: one title, the `>` note, sections.

## Open questions

None.

## Approach

Edit each doc at the lines named: `check` to `vet` where REFERENCE.md means the audit; add the two
signals to the README's list and move `mode` and the commented `gate_jobs` above `[light]` in its
config block; extend the checks template's note with the precheck and as-stacked runs; reword the
spec-writer's bullet. In `scripts/guard.py`, extend the deny reason with the mention case, keep
everything before it, and update REFERENCE.md's guard bullet and the guard tests that read the
wording.

Nits taken in: 2026-12-14-3, 2026-12-15-21.
