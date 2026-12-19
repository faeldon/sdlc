---
id: 475
slug: retire-gate-jobs
tier: 2
impact: major
stage: shipped
created: 2026-12-19
opened: 2026-12-19T15:56Z
updated: 2026-12-20
shipped: 2026-12-20
idea: 2026-12-19-36
depends_on:
serves: none
origin: self
---

# 475 — The factory stops reading `gate_jobs`, so the next release can be cut

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

**`/sdlc:release` refuses the next release while the factory still reads the deprecated
`gate_jobs` key (2026-12-19-36).** 357 replaced the top-level `gate_jobs` of `.sdlc/factory.toml`
with `[machine] slots` and registered the old key as the shim `gate-jobs` in
`.sdlc/deprecations.toml`, `remove_in = "1.16.0"`. The unreleased batch since 1.15.0 holds 428's
major, so the next version is 2.0.0, past 1.16.0, and `release --check` refuses: `shim gate-jobs is
due by 2.0.0: remove it first (plugins/factory/scripts/factory.py _gate_jobs, _machine;
scripts/sdlc.py _machine_at; its test: tests/test_machine.py::test_gate_jobs_is_deprecated_but_still_read)`.
Any version after 1.15.0 reaches 1.16.0, so no `--version` gets round it.

Three readers still take the key from the base branch's `factory.toml`: `_gate_jobs()` in
`plugins/factory/scripts/factory.py`, which `_machine()` passes on as `machine_of(slots, gate_jobs)`
and warns of through `_gate_jobs_warning()` and `DEPRECATED_KEYS`; `config`'s check that a
checkout's own `gate_jobs` differs from the base branch's; and `_machine_at()` in
`scripts/sdlc.py`, the hand gate's copy (`GATE_JOBS_DEFAULT`). The number they read divides a
gate's fixed weight and sets how many gate turns the pool has (`step_weight()`, `gate_turns()`,
`slot_range()`, `slot_pick()`, `take_plan()`, in `factory.py` and in core's pinned copies in
`scripts/factory_records.py`). The docs still describe it as a live, deprecated key
(`docs/REFERENCE.md`, *The machine's share* and setup's drift; `plugins/factory/README.md`, the
machine budget and the sample `factory.toml`).

## Outcome

- No code reads `gate_jobs` from any `factory.toml`: the pool's gate count is the default it has
  always defaulted to, one, whatever a host's file says, for the factory and for the hand gate
  alike.
- A host whose base branch still sets `gate_jobs` is told the key is no longer read and that
  `[machine] slots` replaces it, by `factory.py config` and by setup's drift (core's
  `FACTORY_KEYS` entry stays, so drift reports it as `breaking` from this release on, as its
  comment says), never left wondering why a value it set does nothing.
- `.sdlc/deprecations.toml` holds no `gate-jobs` shim, and `sdlc.py release --check` on `main`
  no longer refuses for it.
- `tests/test_machine.py::test_gate_jobs_is_deprecated_but_still_read` is gone, replaced by tests
  that a set `gate_jobs` changes neither the factory's nor the hand gate's machine budget and is
  reported as no longer read; the pinned copies in `factory_records.py` still match `factory.py`.
- `docs/REFERENCE.md` and `plugins/factory/README.md` say the key was removed and what replaces
  it, and describe the pool without it.

## Adds or removes

Removes: the three readers, `_gate_jobs()`, `_gate_jobs_warning()`, the `gate_jobs` entry of
`DEFAULTS` and of `DEPRECATED_KEYS`, the shim's `.sdlc/deprecations.toml` entry and its test. Adds
only the one warning a host still setting the key needs. Whether the `gate_jobs` parameter of the
slot functions goes too, or stays fixed at one so the slot code (and its pinned copies) is
untouched, is the spec's call; bug 2026-12-19-31 is about to change the same slot-taking code.

## Affected

- **Area:** the factory's machine budget and config reading, core's hand gate, setup's drift, the
  release's shim list.
- **Files & components:** `plugins/factory/scripts/factory.py` (`DEFAULTS`, `DEPRECATED_KEYS`,
  `_gate_jobs()`, `_machine()`, `_gate_jobs_warning()`, `machine_of()`, `config`'s checkout check),
  `scripts/sdlc.py` (`_machine_at()`, `GATE_JOBS_DEFAULT`, `FACTORY_KEYS`' comment),
  `scripts/factory_records.py` (only if the slot functions' parameter goes),
  `.sdlc/deprecations.toml`, `tests/test_machine.py` and the other tests that pass `gate_jobs`,
  `docs/REFERENCE.md`, `plugins/factory/README.md`.
- **Downstream:** every host running the factory: one whose base branch sets `gate_jobs` to
  anything but 1 gets a different gate weight and turn count from this release, and must be told.
  The lock and hold files a slot takes keep their names, so a process of the older version still
  shares the pool.
- **Contracts:** the deprecation contract (`.sdlc/deprecations.toml`, `RETIRED_KEYS`/`FACTORY_KEYS`,
  setup's `breaking`), the pinned copies between `factory.py` and `factory_records.py`, the hand
  gate's reading the base branch's config alone.

## Constraints

- The pool, the slots' lock files and the gate queue keep working across a mixed-version machine:
  a process of 1.15.0 and one of this release share slots by the same names.
- A change can still not give its own gate more room: whatever replaces the readers reads the base
  branch's config alone.
- Setup's drift keeps proposing the one-line removal for a host still setting the key.
- No other deprecated key or shim is touched.

## Open questions

- ~~Does the `gate_jobs` parameter leave `step_weight()`, `gate_turns()`, `slot_range()`,
  `slot_pick()` and `take_plan()` (and their copies), or stay at a fixed one so this change stays
  out of the slot code 2026-12-19-31 will change?~~ Resolved: it stays, fixed at one through
  `machine_of(slots)` and `_machine_at()`; `factory_records.py` is untouched (spec, Design).
- ~~Is a host's leftover `gate_jobs` line a plain `unknown key gate_jobs` in `config`'s warnings, or
  a warning of its own naming `[machine] slots`, as the deprecation's did?~~ Resolved: a warning of
  its own, driven by `REMOVED_KEYS`, and no `unknown key` beside it (spec R3).
