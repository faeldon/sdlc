---
id: 498
slug: bare-number-citations-match
tier: 1
impact: patch
stage: shipped
created: 2026-12-20
opened: 2026-12-20T10:09Z
updated: 2026-12-20
shipped: 2026-12-20
idea: 2026-12-20-34
depends_on:
serves: [O6, O3]
origin: self
---

# 498 — Read a reply through `_own_folder()` before `_placeholders()` so a bare-number folder citation matches its record

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Left undone by 490-never-ran-stops-split-and-cut, carried forward when it landed: the evidence
judge, `evidence_problems()` in `plugins/factory/scripts/evidence.py`, reads a reply's citations
through `factory._placeholders()` alone (`cited_commands(factory._placeholders(text, root))`),
while the evidence record is written through `factory._own_folder()` and then `_placeholders()`
(`run = factory._placeholders(factory._own_folder(told, folder.name), root)`). So a builder or
behaviour check that cites its change's own folder by its bare number, `ls .sdlc/work/NNN/build`,
cites one text while the record holds the same call as `ls .sdlc/work/NNN-slug/build`. The
citation of exactly what ran is refused as never ran, and the change stops for a mend it didn't
need. 490's builder found it while building that change's R3 test, and left it out because it
changes what the judge matches.

## Outcome

A reply that cites a command on its own change's folder by the bare number (`work/NNN`,
`work/NNN/…`, `work/NNN*`) matches the record of that command, and passes the evidence check as
the same citation spelled `work/NNN-slug` does. A citation of another change's number, or of a
command that never ran, is still refused as before. A test in the evidence tests shows both: it
fails on today's code and passes after.

## Adds or removes

It adds nothing: it removes a mismatch, by reading the reply through the same two steps, in the
same order, that the record is written through. No new rule, field or refusal.

## Approach

In `evidence_problems()`, read the reply as the record is written:
`cited_commands(factory._placeholders(factory._own_folder(text, folder.name), root))`, so the
judge and the writer apply `_own_folder()` and `_placeholders()` in one order. Check the module's
other places that read a reply's text against the record (the printed-output and `_cloned()`
matches) and give each the same order where it compares a citation with a recorded call. Update
the module docstring's *Paths (300)* paragraph to say a reply is read through `_own_folder()`
then `_placeholders()`, as the record was written. Add a test beside the evidence judge's
existing citation tests: a record holding `ls .sdlc/work/NNN-slug/build` and a reply citing
`ls .sdlc/work/NNN/build` gives no problem; a reply citing another change's bare number, or a
command not in the record, still does.
