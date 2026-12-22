---
id: 522
slug: handover-is-a-close-key
kind: plan
created: 2026-12-22
updated: 2026-12-22
---

# 522 — A change that sets `land_deploy_handover` is a `commands` signal at its landing · plan

> Tier 1: the intent's Approach is the spec. This plan exists because it touches several files.

## Files to change

- `plugins/factory/scripts/landing.py`: the key in `CLOSE_KEYS`, after `land_deploy`, and the
  comment above it. `close_keys_set()` and `_close_value()` are reused as they are.
- `tests/test_land.py`: the signal's test, beside 452's, on its `_sets()` and `_config()` helpers.
- `tests/test_modules.py`: `test_close_keys_are_config_keys` counts eight keys.
- `plugins/factory/skills/land/SKILL.md` (Step 1), `plugins/factory/README.md` and
  `docs/REFERENCE.md`: the key in each list. The autopilot skill lists no close keys: unchanged.

## Work order

1. The tests, red; the key and its comment; green; the key taken out again to see them fail.
2. The three docs' lists, then a search for any other that restates them.

## Tests

- Setting, changing and removing the key each give one `commands` signal naming it with its base
  and landed values, and the batch isn't clear; a change that edits another key and leaves this
  one as it forked gets none: `test_a_change_that_sets_the_handover_codes_carries_a_signal`.
- The key is one `sdlc.py` reads: `test_close_keys_are_config_keys`.
- Autopilot holds any change with a `commands` signal: already proved in `tests/test_autopilot.py`.

## Rollback

`git revert` undoes all of it: nothing is written outside the repo.
