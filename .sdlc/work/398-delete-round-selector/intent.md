---
id: 398
slug: delete-round-selector
tier: 1
impact: none
stage: shipped
created: 2026-12-16
opened: 2026-12-16T03:06Z
updated: 2026-12-16
shipped: 2026-12-16
idea: [2026-12-16-7, 2026-12-16-5]
depends_on:
serves: none
origin: self
---

# 398 — Delete this repo's round-test selector and run the whole suite in a build round

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

This repo gates a factory build round with `./round-check.sh` (`[commands] round_check` in
`.sdlc/config.toml`), which runs the test files `.sdlc/round-tests.py` picks for the round's
changed paths. The selector is 1,414 lines, its corpus tooling (`.sdlc/round-corpus.py`,
`.sdlc/round-corpus.json`) 250 more, and `tests/test_round_tests.py` 1,641 lines (66 tests, 105
collected items): about 3,300 lines whose one job is to make a round cheaper than the whole gate.

It no longer does. From the gate records in history, each `Command: ./round-check.sh`, `Scope:
round`, beside the landing's `./check.sh` on the same change:

| Change | Round gate | Landing gate |
|---|---|---|
| 388 | 602.3 s | (landed with 392) |
| 392 | 647.4 s | 616.0 s |
| 396 | 415.0 s | 461.4 s |

A round already costs what the whole gate costs, because most diffs touch a shared script and the
selector then picks nearly everything. 393 refined its rules and gained 0.1%, and was dropped.
After 396 the whole suite takes 431 s and 424 s at 7 workers (measured on the base branch on
2026-12-16, 6,406 passed), under what the selector's own rounds took on 388 and 392.

It also costs upkeep beyond its size. 396's builder met a `KeyError` in its `_passed_arguments()`
on an ordinary call through a helper module (`in_process._Guarded(...)`) and had to write its test
another way to get a round gated (2026-12-16-5). Deleting the selector makes that seed moot, and
nit 2026-12-14-26, on the corpus script, with it.

One thing about the deletion itself. A round's gate takes its command from the base branch's
config and runs it in the change's worktree (`_base_command()` and `_round_command()` in
`plugins/factory/scripts/factory.py`). Until this change lands the base still names
`./round-check.sh`, so every round of this change runs that file from its own worktree. With the
file deleted the gate is `Verdict: FAIL`, exit 127, the builder is sent back twice and the third
red stops the change; with the file kept as it is and the selector gone it fails at the selector
call. Both were run on scratch repos on 2026-12-16. So this change cannot remove
`round-check.sh`: it leaves it as a hand-off to `./check.sh`, and a later change deletes it once
no base names it.

## Outcome

- `.sdlc/round-tests.py`, `.sdlc/round-corpus.py`, `.sdlc/round-corpus.json` and
  `tests/test_round_tests.py` are gone.
- `round-check.sh` is still there, mode 100755, and does one thing whatever its environment holds:
  it changes to its own folder and `exec`s `./check.sh`. Its header says it is a stand-in that
  stays only until no base branch names it. This change's own round gate, which runs it, is green.
- `.sdlc/config.toml`'s `[commands]` holds `check` alone: no `round_check` line and no comment
  about one. Once this lands, a round's gate on any change is `./check.sh` at full scope
  (`_round_command()` returns `check` when the base names no `round_check`).
- `[review] sensitive` lists neither `round-check.sh` nor `.sdlc/round-tests.py`, its comment no
  longer names the round check or its selector, and it still lists `check.sh`. A test still pins
  that `check.sh` is on the list: `tests/test_round_tests.py`'s last test was the only one that
  did.
- `tests/test_windows.py`'s script list no longer names the two deleted scripts.
- `.sdlc/SDLC.md`'s block on the gate says a factory build round's gate is `./check.sh`, as the
  landing's is. `tests/test_defaults.py` passes and `sdlc.py drift` reports nothing, with no
  `sdlc.py record` run.
- `./check.sh` passes.
- `notes.md` records a round gate's seconds before (the three in the table above) and after: the
  seconds the whole gate took on this change, from the builder's own `factory.py check` run. It
  says that this change's own round gates are still recorded as `Scope: round` with `Command:
  ./round-check.sh` though they run the whole gate. It also holds one unticked item: delete
  `round-check.sh`, in a change built after this one lands.

## Affected

- **Area:** this repo's own gate for a factory build round, and the tests and process doc that
  describe it. Nothing a host installs.
- **Files & components:** deleted: `.sdlc/round-tests.py`, `.sdlc/round-corpus.py`,
  `.sdlc/round-corpus.json`, `tests/test_round_tests.py`. Edited: `round-check.sh`,
  `.sdlc/config.toml`, `.sdlc/SDLC.md`, `tests/test_windows.py`, and
  `tests/test_factory_depth.py` for the `check.sh` pin.
- **Downstream:** every factory build round in this repo, from the landing on: it runs the whole
  suite, about 430 s of tests at a gate's share of the machine. No host: the plugin's
  `commands.round_check` key, and everything a host sees of it, is untouched. One open change,
  386-cheap-tests, edits none of these files.
- **Contracts:** none. `[review] sensitive` is read from the base branch, so this change is
  itself reviewed at the full depth for touching `round-check.sh` and `.sdlc/round-tests.py`.

## Constraints

- The plugin's feature stays word for word: `commands.round_check` in `scripts/sdlc.py`'s
  `CONFIG_KEYS`, its reading in `plugins/factory/scripts/` (`factory.py`, `holding.py`),
  `.sdlc/setup.json`, `AGENTS.md`, `docs/`, the factory's README, agents and skills, and every
  test that sets a `round_check` on a scratch repo or uses `./round-check.sh` as a sample string
  (`tests/test_factory_gate.py`, `tests/test_holding.py`, `tests/test_modules.py`,
  `tests/test_evidence_record.py` and its fixtures, `tests/test_config_resolution.py`,
  `tests/test_hand_gate.py`, `tests/test_retro.py`, `tests/test_skills.py`).
- `round-check.sh` is not deleted and keeps its executable bit. A round gate that is red because
  the file is missing or not executable can be fixed only by putting it back.
- `check.sh`, `.github/workflows/`, `.sdlc/factory.toml` and the register are not edited.
- `.sdlc/DIRECTION.md` is not edited: its milestone M24 names the selector as its approach, and
  the next retrospective revises it.
- No retrospective report under `.sdlc/retros/` is edited: they are history.

## Open questions

None.

## Approach

Delete the four files. Reduce `round-check.sh` to its shebang, a header that says what it now is
and why it stays, `set -euo pipefail`, the `cd` to its own folder and `exec ./check.sh`: no test
of `SDLC_CHANGED` or `SDLC_FORK`, no ruff of its own, no selector call. In `.sdlc/config.toml`,
remove the `round_check` line with its two comment lines and the two `sensitive` entries, and
reword and rewrap the `[review]` comment, whose second line names "the round check and its
selector". In `.sdlc/SDLC.md`, rewrite the two sentences under *The gate and the slow gate* that
describe `./round-check.sh` and the selector's picks, keeping the block this repo's own answer
under the guide's heading. In `tests/test_windows.py`, take the two scripts out of the list. Move
the assertion that `check.sh` is on this repo's `[review] sensitive` into
`tests/test_factory_depth.py`, beside its test of this repo's own list.

Run `./check.sh` for the whole suite; the trial deletion on 2026-12-16 broke only the seven
`tests/test_windows.py` tests that open the two deleted scripts. Take the before figures for
`notes.md` from the table above, and the after figure from a `factory.py check` run on the
finished build.

Nits taken in: 2026-12-14-26.
