---
id: 540
slug: fenced-prompts-arent-a-scaffold
kind: plan
created: 2026-12-23
updated: 2026-12-23
---

# 540 — A written spec whose fenced example holds `<…>` lines reads as written · plan

> A Tier 1 change, planned because its Approach touches more than a couple of files.

## Files to change

- `scripts/sdlc.py`: `is_unfilled()` counts `PROMPT_RE` lines outside fences, toggled by the
  existing `FENCE_RE` as `open_items()` does. `checks.md` is the exception: all its lines count.
- `plugins/factory/scripts/factory.py`: `_scaffold()` reads fences the same way, with the
  module's existing `FENCE_RE`, and the comment above it says so.
- `tests/test_sdlc.py`: fenced prompts, prompts on both sides, and `checks.md`.
- `tests/test_factory_agent.py`: the pin covers `FENCE_RE` and fenced texts.
- `AGENTS.md`: the scaffold sentence, reworded with no added line.
- `docs/REFERENCE.md`: *Templates* states the same rule for hosts.

Two departures from the intent's Approach:

- `templates/checks.md` holds two prompts, one of them inside its `sh` fence. Counting only
  outside fences would read the untouched template as written, against the intent's constraint and
  `tests/test_acceptance.py`. There the fence is the check itself, not an example, so
  `is_unfilled()` keeps counting it, for `acceptance()`, `status` and the board alike.
- `factory.py` already has a `FENCE_RE`, the same pattern, so `_scaffold()` uses it rather than
  a second one beside `PROMPT_RE`.

## Work order

1. `is_unfilled()`: its tests red, then the code, then the existing template tests.
2. `_scaffold()`: the pin extended and red, then the code.
3. `AGENTS.md` and `docs/REFERENCE.md`.

## Tests

- A fenced example reads as written, and two prompts outside a fence still read as a scaffold:
  `tests/test_sdlc.py`.
- Every template and default still reads as it did: `tests/test_defaults.py`,
  `tests/test_acceptance.py`, `tests/test_retro.py`, unchanged; `checks.md` by name in
  `tests/test_sdlc.py`.
- The factory's copy agrees with `sdlc.py`'s: `tests/test_factory_agent.py`.

## Rollback

`git revert` covers it all: no data is written and nothing is published.
