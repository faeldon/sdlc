---
id: 529
slug: check-timeout-says-so
kind: plan
created: 2026-12-22
updated: 2026-12-22
---

# 529 — An acceptance check's time limit is the repo's to set, and a check that runs out says it timed out · plan

> Written by the builder after reading the code, before building.

## Files to change

Code:

- `scripts/sdlc.py`: `[checks] timeout` in `CONFIG_KEYS`, `INT_KEYS`, `INT_MIN` and a new `INT_MAX`,
  both bounds checked in `_apply_config()`; `acceptance()` reads the `Timeout:` line (a `timeout` on
  a check only when its line sets one, so its shape is unchanged without); a helper beside it gives
  each check the limit that applies and `timeout_set`, the default from `_config_at()` on the base
  branch; `_checks_report()` and `cmd_accept()` both use it; `cmd_accept()` adds `timed_out` to each
  result and to the report. `CHECK_TIMEOUT` goes: the default lives in `CONFIG_KEYS`.
- `scripts/run_records.py`: `TIMED_OUT_RE`, and `timed_out` in `read_gate_attempts()`.
- `plugins/factory/scripts/factory.py`: `read_gate_file()` gives `timed_out`; `_accept_attempt()`
  words a timed-out check and passes `_write_accept()` the header line; `_sdlc()` takes a `timeout`,
  which `accept_timeout()` works out from `sdlc.py checks`; `land-checks`' `listed()` says a limit.
- `plugins/factory/scripts/landing.py`: `_accept_last()`, the attempt `_accept_state()` reads its
  verdict from; `land_verdict()`'s words and `timed_out`; `_checks_now()`, `checks_clearance()`,
  `land_parts()` and `land_blocks()` carry a check's own limit, by `own_limit()` and `limit_said()`,
  the second read by `factory.py`'s `land-checks` prompt too (named in `LANDING_NAMES`).
- `plugins/factory/scripts/train.py`: the `eject` reading's `timed_out`, and `_run_plan()`'s way on.
- `plugins/factory/scripts/autopilot.py`: `land_batch()` holds a timed-out change, never rerun,
  whether its own `accept` ran out or `precheck`'s record on the same build already says so.

Tests: `tests/test_acceptance.py`, `tests/test_config_resolution.py`, `tests/test_modules.py`,
`tests/test_land.py`, `tests/test_train.py`, `tests/test_autopilot.py`, `tests/test_skills.py`
(`READS_CONFIG`), and the `_sdlc()` stand-ins in `tests/in_process.py` and `tests/test_machine.py`,
which take `timeout`; the second also answers `checks`, which `accept` now asks before it runs.

Docs: `docs/REFERENCE.md`, `templates/checks.md` and its copy in
`plugins/factory/agents/builder.md`, `skills/ship/SKILL.md`, the land skill (`SKILL.md`,
`resume.md`), `plugins/factory/skills/build/SKILL.md`, `plugins/factory/README.md`,
`.sdlc/setup.json` (by `sdlc.py record`).

Reused, not re-derived: `_config_at()` and `main_root()` as `cmd_gate()` reads its command,
`load_config()`'s resolved base as `_accept_base()` does, `_communicate_whole()`, `_write_accept()`,
`accept_build()`.

## Work order

1. **The limit and the state, in core** (R1–R7): key, line, `checks`/`accept`/`preflight` output.
2. **The record** (R8–R10, R14): the shared pattern, both readers, `accept` and `precheck`, the
   outer limit.
3. **The landing** (R11–R13, R15, R16): the train's words and way on, autopilot's hold, a changed
   limit as a changed check, the question.
4. **The words** (R17–R19): docs, skills, template and its copy, `checks.md`, `sdlc.py record`.

## Tests

- R1: `test_config_resolution.py`, default, a good value, both ends and each bad value.
- R2–R7: `test_acceptance.py`; short sleeps against a limit committed on the base, and a stand-in
  for `_communicate_whole()` that records the limit where a real wait would be minutes.
- R8, R10, R14, R16: `test_land.py`; `accept` and `precheck` for real, the whole record's text,
  the limit `_accept_attempt()` passes.
- R9: `test_modules.py`, `timed_out` in the pinned keys and a record whose output imitates the line.
- R11, R12, R15: `test_train.py`; a real two-change train whose second check sleeps past its limit
  only as stacked, both ways on; `checks_clearance()` and the `land-checks` prompt.
- R13: `test_autopilot.py`, `land_batch()`.
- R17, R18: two `checks.md` sections. R18's `READS_CONFIG` part: `test_skills.py`.
- R19: the gate (`sdlc.py drift`).

## Rollback

`git revert` covers the code and docs. It doesn't undo a host's own edits: a `[checks] timeout` in a
host's config would then be an unknown-section warning and a `Timeout:` line plain prose, so the
limit goes back to 300 seconds; remove both by hand. A `Timed out:` line in a record already
committed is read by nothing after a revert and still says `Verdict: FAIL`. A host that copied
`templates/checks.md` into `.sdlc/templates/` keeps the note until it is corrected there; the next
release's note says so.
