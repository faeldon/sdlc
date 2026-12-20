---
id: 483
slug: slow-gate-step-done-is-not-unbuilt
tier: 1
impact: patch
stage: shipped
created: 2026-12-20
opened: 2026-12-19T23:44Z
updated: 2026-12-20
shipped: 2026-12-20
idea: 2026-12-20-6
depends_on:
serves: [O3]
origin: host
closes: [482]
fixes: [2026-12-20-6]
---

# 483 — A slow-gate step answered done is never an answer the build doesn't follow

## Problem

A builder's `- PERSON: [before build] <step>` is filed by `decisions` as a blocking ledger line, `Before the slow gate: <step>` (`BEFORE_BUILD_TEXT` in `plugins/factory/scripts/factory.py`), with the options `done` and `not needed`. It asks the person to do something outside the code before the slow gate runs; it never asks the builder to build anything.

`unbuilt_answers()` (456) doesn't know that. It counts every decided blocking line whose answer is neither the kept default nor `confirmed` as a changed answer, unbuilt until a later builder round or a done patch round writes `- BUILT:` for it. So once the person answers the step `done`, `ask <NNN> --answered` says `rebuild` and lists the line under `unbuilt` with `why: changed`, the landing shows an `unbuilt` signal for it, and `start <NNN> --for build` offers a patch round. The only way on is a patch round whose builder has nothing to build and writes `- BUILT:` lines for steps the person already did. Core's copy, `unbuilt()` in `scripts/factory_records.py`, reads it the same way, so `status` and the board put the change under Needs you for it too. Found in another repo, filed as #482.

## Outcome

- A `Before the slow gate:` line answered `done` or `not needed` is never in `unbuilt_answers()`, nor in `factory_records.py`'s `unbuilt()`: `ask --answered` names what the other lines call for (`ship` when nothing else is open), the landing shows no `unbuilt` signal for it, `start --for build` offers no patch round for it, and `status` and the board don't hold the change in Needs you for it.
- A `Before the slow gate:` line answered in the person's own words (neither option) is still a changed answer, built as a direction, and cleared by a `- BUILT:` line as now.
- Every other line reads as it does today.
- A test of each case, in `factory.py` and in core's copy, each failing on today's code, and `tests/test_modules.py`'s pin between the two still holds.

## Adds or removes

It adds no command, key or record: one case in the rule both copies share. Removing the line's blocking kind instead would lose the stop the slow gate needs before it runs.

## Approach

In `unbuilt_answers()`, skip a line whose text starts with `BEFORE_BUILD_TEXT` and whose answer, version dropped, is exactly `done` or `not needed` (the two options `decisions` files it with; read them from where it builds them rather than writing them twice). Make the same case in `factory_records.py`'s `unbuilt()`, with its own copy of the prefix and options pinned to `factory.py`'s by `tests/test_modules.py`, as its other copies are. Add tests beside 456's in `tests/test_factory_decisions.py` (done, not needed, the person's own words, and a plain blocking line answered `done`, which stays changed) and run the pinned fixtures through both copies. A README sentence in the factory's *Before the slow gate* paragraph says such a line is never an answer the build doesn't follow.
