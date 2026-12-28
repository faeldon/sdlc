---
id: 662
slug: checkout-v7-setup-uv-v10
tier: 1
impact: none
stage: shipped
created: 2026-12-28
opened: 2026-12-28T09:55Z
updated: 2026-12-28
shipped: 2026-12-28
idea: 2026-12-28-32
depends_on:
serves: [O5]
origin: self
---

# 662 — Take Dependabot's checkout v7.0.1 and setup-uv v10.4.2 bumps in both workflows

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

- **Moves O5:** CI keeps running on supported action releases (node24), with the uv cache no larger
  than today.

## Problem

Dependabot has two pull requests open on the workflows' pinned actions: `actions/checkout` v4.4.0 →
v7.0.1 (#223) and `astral-sh/setup-uv` v6.8.0 → v10.4.2 (#346). Both were checked on 2026-12-28
against the upstream release notes and how `.github/workflows/check.yml` and `gate.yml` use them: no
breaking change reaches this repo, and each pinned SHA is its upstream tag's commit. But #223 was
opened before `gate.yml` existed, so it leaves `gate.yml`'s checkout on v4.4.0, while `gate.yml`'s
own comment says each action there is pinned to the commit `check.yml` pins it to. And from
setup-uv v9 `prune-cache` defaults to false, so the saved uv caches would grow. Merging the pull
requests on GitHub would skip the review this repo gives `.github/workflows/` (a `[review]
sensitive` path).

## Outcome

- Every `actions/checkout` pin in both workflows is `3d3c42e5aac5ba805825da76410c181273ba90b1 #
  v7.0.1`, and every `astral-sh/setup-uv` pin is `36300bab3f61b84e19f32b6bd26b7897f3c7e951 #
  v10.4.2`; no old SHA is left in either file.
- Each setup-uv step sets `prune-cache: true`.
- `tests/test_ci.py` fails when `check.yml` and `gate.yml` pin the same action to different
  commits, the rule `gate.yml`'s comment states.
- `./check.sh` passes; Dependabot closes #223 and #346 once main has the versions.

## Adds or removes

Changes six pins, adds `prune-cache: true` to three steps, and one test that pins the rule
`gate.yml`'s comment already states. Nothing underneath would do instead: the pins are the
versions.

## Affected

- **Area:** CI.
- **Files & components:** `.github/workflows/check.yml`, `.github/workflows/gate.yml`,
  `tests/test_ci.py`; `tests/test_remote_gate.py`'s `STEP_NAMES` fixture names the old SHAs
  (nothing matches on them), updated so it reads as the runs now do.
- **Downstream:** GitHub Actions on push (check.yml); the remote round gate, which refuses a mirror
  whose `gate.yml` differs from this tree's and falls back to the local gate until the mirror's
  main gets the new copy (docs/CONTRIBUTING.md, *The round gate off this machine*).
- **Contracts:** every action is pinned to a full commit SHA with a `# v<tag>` comment
  (`tests/test_ci.py`); the workflows hold `permissions: contents: read`.

## Constraints

- Pins stay full SHAs with their `# v<tag>` comments; no floating tag.
- `gate.yml`'s inputs reach its steps through the environment alone, as now.
- `persist-credentials: false` stays on `gate.yml`'s checkout.

## Open questions

None.

## Approach

Replace each `actions/checkout@11d5960a… # v4.4.0` with `actions/checkout@3d3c42e5… # v7.0.1` and
each `astral-sh/setup-uv@d0cc045d… # v6.8.0` with `astral-sh/setup-uv@36300bab… # v10.4.2` in
`check.yml` (two jobs) and `gate.yml`; give each setup-uv step `with: prune-cache: true` (gate.yml's
keeps `enable-cache: true`). Add a test to `tests/test_ci.py` that reads every `uses:` line of both
workflows and fails when one action is pinned to two commits, and update `STEP_NAMES` in
`tests/test_remote_gate.py` to the new SHAs. The person copies the new `gate.yml` to the gate
mirror's main after landing.
