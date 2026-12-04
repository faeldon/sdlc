---
id: 241
slug: requirements-the-factory-checks
tier: 2
impact: minor
stage: shipped
created: 2026-12-04
opened: 2026-12-04T00:13Z
updated: 2026-12-04
shipped: 2026-12-04
idea:
depends_on:
serves: [O6]
origin: host
---

# 241 — A factory requirement is only what the factory can check unattended

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The spec-writer's prompt (`plugins/factory/agents/spec-writer.md:38`) asks for requirements each
"independently checkable", and the build skill's draft check reads it the same way. A requirement
only a person can check passes both: a paid eval run, a manual pass, "review checks it". In the
factory such a requirement can never be proven. The builder marks it `- UNTESTABLE: R<n>`
(`agents/builder.md:190`), the run is exhausted and can only end ESCALATE, and a restart repeats
it, since no agent may edit an approved spec.

Seen in a host: a factory change's spec put a paid eval run in a requirement while its own
Verification said that run was the person's. Two full runs escalated on it before a person
rewrote the requirement by hand. A second requirement in the same spec had the same shape
("checked by review", no test).

## Outcome

- The spec-writer's prompt says a requirement names a check the factory runs itself (a test, a
  command, a file the gate checks), and anything paid, by hand or the person's goes in
  Verification. The build skill's draft check sends back a draft that breaks it, as it does a
  missing **Contracts touched** line.
- A builder that finds a requirement untestable in round 1 raises a blocking decision ("move R<n>
  to Verification?") instead of finishing toward ESCALATE. The answer reaches the spec through a
  step the person approves, never through an agent editing the approved spec.
- `guide/process.md` gets a slot, with its prompt in `defaults/`, asking what the factory can't run
  in this repo (paid evals, deploys, manual QA). Each host answers it in its process doc, and the
  spec-writer reads that answer.
- Core `/sdlc:spec` gets the same Requirements-versus-Verification line, so a spec written by hand
  reads the same.
- **Moves O6:** a factory run never escalates twice on a requirement it could never prove; the
  spec draft, or round 1, puts that question to the person.

## Affected

- `plugins/factory/agents/spec-writer.md`, `plugins/factory/agents/builder.md`.
- `plugins/factory/skills/build/SKILL.md`: the draft check, and the new blocking decision.
- `plugins/factory/scripts/factory.py`, if `verdicts` or `decisions` must turn an untestable
  requirement in round 1 into a blocking decision.
- `guide/process.md`, `defaults/` (the process doc's prompt), and `.sdlc/setup.json` through
  `sdlc.py record`.
- `skills/spec/SKILL.md` and `templates/spec.md`'s note.
- Read by every host's factory runs and spec drafts, and, through `drift`, every host's next setup.

## Constraints

- The plugin hard-codes no list of what can't be run, and `vet` gets no keyword refusal.
- No agent edits an approved spec: moving a requirement to Verification takes the person's yes.
- The guide's new slot asks; its prompt sits in `defaults/`, `.sdlc/SDLC.md` holds only this repo's
  answer, and `drift` stays clean.
- A `templates/` or `defaults/` change is irreversible here, so the change ships with its
  `How to recover:` line.
- Today's `UNTESTABLE` handling after round 1 (exhausted, ESCALATE) still holds for a requirement
  that becomes untestable later.

## Open questions

- ~~Is the round-1 decision raised by the builder (a blocking `- DECISION:` line), or by the script
  when it sees an `UNTESTABLE` line in round 1's report?~~ Resolved: the builder, as a blocking
  decision, which pauses before the gate (spec R7).
- ~~On a yes to "move R<n> to Verification", how does the spec change: a factory step like
  `write-spec` with the person's words, or the supervisor editing it behind its own question?~~
  Resolved: `factory.py move`, a fixed script edit on the person's answer (spec R8–R14).
- ~~Does the draft check also cover a Tier 1 change's Approach, which the factory's builder builds
  to?~~ Resolved: no; the factory never drafts an Approach.
- ~~Where does this repo answer the new slot ("`run-cases` is paid and never a requirement")?~~
  Resolved: `.sdlc/SDLC.md`, under Stage 4's *Checks only a person runs* (spec R4).
