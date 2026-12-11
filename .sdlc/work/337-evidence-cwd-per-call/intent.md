---
id: 337
slug: evidence-cwd-per-call
tier: 2
impact: patch
stage: shipped
created: 2026-12-11
opened: 2026-12-11T11:30Z
updated: 2026-12-11
shipped: 2026-12-11
idea: 2026-12-11-6
depends_on: []
serves: [O3, O6]
origin: self
---

# 337 — The evidence check knows where each call ran, and a reask that ran nothing is named

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Seed 2026-12-11-6, from the retrospective of 2026-12-11: 41 of the window's 54 spurious stops were
"never ran" (`CITED_NEVER_RAN`), 27 of them the behaviour reviewer's and 25 the builder's, and M31
asks for them to go.

327's committed record (`build/round-1.behaviour.evidence.md` in `c8015fc5`) shows one cause. The
behaviour reviewer's first calls in each run were `cd <its checkout>/.sdlc/work/327-… && cat
intent.md …`, reading the change's folder. `evidence._home_calls()` takes a `cd` that leaves the
checkout as moving every later call in that run off home. But the later calls ran at the checkout
root: Call 10, `uv run --quiet --group dev pytest -q tests/test_round_tests.py`, found `tests/` and
passed 30 tests, which it could only do from the root. So the reviewer's citations, each written
`cd <its checkout> && <command>` (which `_home_cd()` reads as `<command>` at home, by 305), were
judged against no home calls at all and refused as never run: the mend got the same refusal, and
the reask after it went to `hand`. The check's model of the working directory (a `cd` in one call
persists into the next) doesn't match how the factory's agent sessions run their shell calls.

A second fault rode on the first: the fresh reask session ran one call, the same `cd … && cat`,
and returned its predecessor's `## Evidence` unchanged, citing commands it never ran. The check
read that as one more never-ran reply, the same words as a reviewer that simply cited wrong, so
nothing told the person, or the run, that the reply was copied.

## Outcome

- A call's working directory in the evidence record is the one it ran in: whether a `cd` in one
  call carries into the next is decided by how the session's shell calls actually run, checked
  against real records, not assumed; 327's committed record, read again, judges every citation its
  behaviour reviewer made of a command run at its checkout as run.
- A test built from 327's real record (redacted as the record is) fails today and passes after the
  change; the existing evidence tests pass unchanged.
- A reply whose `## Evidence` cites commands none of the session's own calls ran, while the reply
  matches an earlier reply of that role, is named as copied, in words of its own, not as never ran.
- The check stays as strict as it is: a command no call ran, a red run and a run with no exit are
  still refused.
- The window's never-ran stops are read again against the change: how many of the 41 this cause
  explains is in the change's notes.
- **Moves O3:** a factory change stops its person less often for a stop that adds nothing.
- **Moves O6:** a reviewer's evidence is judged on what its session did, so its verdict can be
  trusted without a mend or a reask.

## Affected

- **Area:** the factory's evidence record and check
- **Files & components:** `plugins/factory/scripts/evidence.py` (`_home_calls()`, `_home_cd()`,
  `session_calls()`, `evidence_problems()`), `plugins/factory/scripts/factory.py` (the reask and
  mend paths that read a reply), `tests/test_evidence_record.py`, fixtures under `tests/fixtures/`
- **Downstream:** every factory run's builder and behaviour check; the mend, reask and hand ways
  on; the retrospective's spurious-stop counts
- **Contracts:** `evidence_problems()` alone judges a citation against the record `agent` writes
  from the session's own stream; the record's format is vouched and read by every judge; 305's `cd`
  home rule; the evidence module's docstring is its contract

## Constraints

- No citation that names a command the session never ran, ran red or ran with no exit is accepted.
- The record's vouched format doesn't change unless the spec shows it must, and then every reader
  moves with it.
- No real transcript or host path goes into a fixture: records are redacted as `agent` writes them.

## Open questions

- ~~Does a `cd` in one Bash call carry into the next in a factory agent's session (a headless `claude -p`), and is it the same on every platform and Claude Code version the plugin supports? If it varies, what does the record keep to tell?~~ Resolved: the records show a move inside the checkout doesn't carry (327) and one outside needs the reset line (313); the builder surveys every record and escalates on any that disagrees (spec R1, Design).
- ~~Of the window's 41 never-ran stops, how many are this cause, how many the copied reask, and what are the rest?~~ Resolved: the builder's survey, in plan.md's notes (spec Verification).
- ~~How is "matches an earlier reply of that role" decided without making a reply that is honestly the same twice read as copied?~~ Resolved: a digest of the replaced reply's citations in the new run's header, and the session itself ran none of them (spec R6–R8).
