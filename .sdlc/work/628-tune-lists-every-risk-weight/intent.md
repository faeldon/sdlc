---
id: 628
slug: tune-lists-every-risk-weight
tier: 1
impact: patch
stage: shipped
created: 2026-12-27
opened: 2026-12-27T05:45Z
updated: 2026-12-27
shipped: 2026-12-27
idea: 2026-12-27-16
depends_on:
serves: [O4]
origin: self
---

# 628 — The factory's tune lists every risk weight autopilot reads

## Problem

`factory.py tune` (616) lists every key `.sdlc/factory.toml` takes, so a person tuning the factory
sees each setting with its value, its default and whether the file sets it. For
`[autopilot.risk_weights]` it lists only `RISK_WEIGHTS`' five keys, as 616's R2 says. But
`autopilot_config()` takes a weight for every landing signal kind in `landing.SIGNAL_KINDS` (26 of
them, each `run_records.RISK_OTHER` unless `RISK_WEIGHTS` sets it) and for the `pushed` and `stacked`
factors (`RISK_FACTORS`). A host that sets `autopilot.risk_weights.deploy`, or `stacked`, sees no
line for it in `tune`, and the person reading tune's report can't tell the key exists or what its
default is. 616's builder noted it undone when 616 landed.

## Outcome

- `factory.py tune`'s `keys` holds `autopilot.risk_weights.<k>` once for every key
  `autopilot_config()` accepts in that table, signal kinds and factors included, each with the
  value it resolves, its default and `set`, in a fixed order.
- The list of risk keys and their defaults comes from one place that both `autopilot_config()` and
  `tune` read, so a signal kind added to the landing appears in `tune` with no edit to `tuning.py`.
- `test_tune_lists_every_key_once` builds its expected risk keys from that same place, and fails on a
  signal kind or factor missing from `tune`, or listed twice; a retired key (`RETIRED_RISK`) is never
  listed.
- Every listed `autopilot.risk_weights.*` key keeps `guards_review: true`, as R3's wildcard already
  says.

## Adds or removes

It adds no setting and no command: it widens a list `tune` already prints to the keys autopilot
already reads. It removes the second, shorter copy of the risk keys `tuning.py` keeps today by
reading autopilot's own.

## Affected

- **Area:** the factory's tune.
- **Files & components:** `plugins/factory/scripts/autopilot.py` (the defaults `autopilot_config()`
  builds for `risk_weights`), `plugins/factory/scripts/tuning.py` (`_keys()`'s autopilot branch),
  `tests/test_factory_tune.py`, and `plugins/factory/README.md` where it describes tune's keys or
  `[autopilot.risk_weights]`.
- **Downstream:** `/sdlc-factory:tune`'s report, which shows more rows; its WAIT and what its yes
  writes are unchanged.
- **Contracts:** tune never writes `.sdlc/config.toml`, and `tune --commit` writes only
  `.sdlc/factory.toml` through `setup-commit` (616); `autopilot.py` stays loaded by path and bound
  to `factory.py`'s names.

## Constraints

- No default changes: each key's default is exactly what `autopilot_config()` resolves with no
  `[autopilot.risk_weights]` table.
- The order is fixed and pinned by the test, so a report diff between two runs shows only what
  changed.
- `RETIRED_RISK`'s keys stay unlisted, and their retirement warning stays `autopilot_config()`'s.

## Approach

In `autopilot.py`, a function or constant gives the default risk weights as `autopilot_config()`
builds them today: every `landing.SIGNAL_KINDS` kind at `run_records.RISK_OTHER`, `RISK_WEIGHTS`
over them, then `RISK_FACTORS`, in that order. `autopilot_config()` uses it in place of its inline
`base_risk` and `{**base_risk, **RISK_FACTORS}`, so the accepted kinds and the defaults are one
dict. `tuning._keys()`'s autopilot branch lists `autopilot.risk_weights.<k>` over that dict, in its
order, rather than over `RISK_WEIGHTS`. `test_tune_lists_every_key_once` builds its expected names
from the same dict, and a new test fails if a `SIGNAL_KINDS` kind or a `RISK_FACTORS` factor is
missing from `tune`'s keys, if any key's `default` differs from what `autopilot_config()` resolves
for an empty table, or if a `RETIRED_RISK` key is listed. The README's line on
`[autopilot.risk_weights]` says tune lists every kind it weighs.
