---
id: 653
slug: chromium-on-the-browser-shard
tier: 1
impact: none
stage: shipped
created: 2026-12-28
opened: 2026-12-28T03:19Z
updated: 2026-12-28
shipped: 2026-12-28
idea: 2026-12-28-16
depends_on:
serves: [O5, O6]
origin: self
---

# 653 — Only the shard that runs the browser tests installs Chromium

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Every shard of the remote gate installs Chromium (`.github/workflows/gate.yml:63-66`, `playwright
install --with-deps --only-shell chromium`, `timeout-minutes: 4`, no shard guard, matrix
`shard: [1, 2, 3, 4]`), though only `tests/test_board_browser.py` needs it: the one file holding
`pytest.mark.browser` (21 tests, all starting a server). Over the mirror's last 60 gate runs the
install took a median 16 s and a mean 21.5 s a shard, 7 of 239 over a minute and one up to 239 s;
600 recorded 504 s. So three shards spend about a billed minute a run between them for nothing,
about 3.6% of a run's 29.8 billed minutes, and each install is a chance to stall: 1 run in the 60
fell back whole because one shard's install failed (`verdict()`, `tests/remote_gate.py:426-428`,
reads any step not `success` as the remote's fault).

Where the browser tests land is chance: `split()` (`tests/remote_gate.py:265-287`) deals files by
weight with no pinning. And when Chromium is missing, the `chromium` fixture
(`tests/test_board_browser.py:63-79`) skips all 21 tests, on a runner as on a laptop, so a runner
that lost its browser gates green on tests that never ran.

## Outcome

- `split()` puts every file in a `BROWSER_FILES` list (`tests/test_board_browser.py`) on shard 1,
  whatever the times, the light set or the order, and deals the rest as today; inputs without the
  file split exactly as before.
- `gate.yml` installs Chromium on shard 1 alone, guarded in the shell (`if [ "$SHARD" = 1 ]; then …;
  fi`, as the ruff steps already are at `gate.yml:70-73`), keeping its own 4-minute timeout: a YAML
  `if:` would leave a `skipped` step that `verdict()` reads as a fallback on every run.
- On a runner a browser test without Chromium fails instead of skipping: `shard_command()` sets
  `SDLC_BROWSER=required` in every shard's pytest env, and under it the fixture calls `pytest.fail`
  where it now skips. Unset, it skips as today, so `./check.sh` on a machine without Chromium stays
  green.
- Tests fail without each: every file holding `pytest.mark.browser` is in `BROWSER_FILES` (so a
  browser test added elsewhere fails the suite, not the runner); the file rides shard 1 for any
  input; the workflow's install step is shell-guarded with no `if:` key; the fixture fails under
  `required` and skips without it; every shard's env carries `required`. The existing
  install-timeout test (`tests/test_remote_gate.py:1002-1008`) still passes.

## Adds or removes

Removes three of four Chromium installs a run. Adds a pin of one file to one shard and the
`required` fail, which closes a hollow green that exists today. Nothing underneath does the pin:
the split knows only test seconds, and the browser need is a fact about one file.

## Affected

- **Area:** this repo's own remote gate: the workflow and its harness.
- **Files & components:** `.github/workflows/gate.yml`, `tests/remote_gate.py` (`split()`,
  `shard_command()`), `tests/test_board_browser.py` (the `chromium` fixture),
  `tests/test_remote_gate.py` (`STEP_NAMES`, the workflow and split tests), `docs/CONTRIBUTING.md`
  (the shard and browser paragraphs, around lines 178-198).
- **Downstream:** every remote gate, round and landing. The mirror runs its own `main`'s
  `gate.yml`: until the person copies this one there (CONTRIBUTING.md, *the step to update the
  mirror*), `check_workflow()` sees the copies differ and every remote gate falls back to local,
  this change's own and every open worktree's that still holds the old file.
- **Contracts:** `[review] sensitive` names `.github/workflows/` and `tests/remote_gate.py`, so the
  landing asks. No host-facing contract: none of it ships to a host.

## Constraints

- No hollow green: a browser test never skips on a runner, and a browser file that lands off shard
  1 fails the suite's own pin test before any runner sees it.
- Every step of every job still concludes `success` on a green run.
- `./check.sh` on a machine without Chromium stays green, as CONTRIBUTING.md says.

## Open questions

- Set `SDLC_BROWSER: required` in `check.yml`'s Linux job too? Recommended, not decided: yes; one
  line, it saves nothing but closes the same hollow green in CI and makes CONTRIBUTING.md's "they
  always run there" true.
- Count the install's ~20 s as shard 1's starting weight, so the split rebalances? Recommended,
  not decided: yes, if it is one line in `split()`; shard 1 also runs ruff.

## Approach

Test first. In `tests/remote_gate.py`, add `BROWSER_FILES = ("tests/test_board_browser.py",)` and
`BROWSER_SHARD = 1`; `split()` seats those files on that shard before dealing the rest greedily, and
`shard_command()` puts `SDLC_BROWSER=required` in `run_env`. The fixture fails rather than skips
under it, same reason text. In `gate.yml`, name the step `playwright install` and wrap its `run` in
the shell guard, with a comment saying why not `if:`; update `STEP_NAMES` and the workflow test.
Then CONTRIBUTING.md's two paragraphs. The change's own remote gates fall back to local until the
mirror's `gate.yml` is updated at its landing; say so in the report, and name a by-hand
`./check.sh --remote` from the base branch after that update as the proof it runs.
