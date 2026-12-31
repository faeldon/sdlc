---
id: 755
slug: autopilot-resumes-after-a-crash
kind: plan
created: 2026-12-31
updated: 2026-12-31
---

# 755 — An interrupted autopilot run picks itself back up · plan

> The builder's plan for this change, kept short: the spec's *Design* says the rest.

## Files to change

- `plugins/factory/scripts/autopilot.py`: `still_working()`, `_detached()`, `start_loop()`,
  `resume()`, `resume_hint()` and their constants; `--run` checks `still_working()`; `_run_loop()`
  keeps a cancel file it finds; `--begin` removes one and prints `resume`; the docstring.
- `plugins/factory/scripts/factory.py`: the `--resume` flag in `autopilot`'s exclusive group.
- `plugins/factory/skills/autopilot/SKILL.md`: Step 3's lines on a scheduled task (R11).
- `plugins/factory/README.md`: *Autopilot* and *Why autopilot runs here, not on a schedule* (R12).
- `docs/FEATURES.md`: the `/sdlc-factory:autopilot` entry (R12).
- `tests/test_autopilot.py`: the tests R1–R10 name.
- `tests/test_modules.py`: `start_loop` joins `OWN_ENV`, a loop's own `factory.py` child.
- `.sdlc/work/755-autopilot-resumes-after-a-crash/checks.md`: R11's and R12's checks.

## Work order

1. The tests R1–R10 name, red; then `resume()` and the guard, green.
2. The cancel read at start and `--begin`'s removal (R8); `--begin`'s `resume` (R9).
3. The skill, the README, FEATURES.md and the docstring; `checks.md`.

## Tests

R1–R10 by the tests the spec names, in `tests/test_autopilot.py`; R11 and R12 by `checks.md`.

## Rollback

`git revert` of the change's commit. A Desktop scheduled task the person set up from the skill's
lines is theirs, outside the repo: after a revert its `--resume` is refused by argparse (exit 2);
delete the task in the app. `loop.log` files are in ignored report folders and can stay.
