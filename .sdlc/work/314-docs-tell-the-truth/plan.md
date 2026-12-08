---
id: 314
slug: docs-tell-the-truth
kind: plan
created: 2026-12-08
updated: 2026-12-08
---

# 314 — Seven docs that say something false about the factory are made true · plan

> Written by the builder after reading the code each sentence describes, on the base branch at
> `c7f40854`.

## Files to change

What the code does, read before each edit:

- `factory.py`'s host commands: `_run_check()` (the gate's `[commands] check`, `check`, and
  `gate --land --build`'s `[commands] build`) runs with `child_env(jobs)`, so `SDLC_CPUS` is set to
  the share; `_run_setup()` (`open-seed`'s `[commands] worktree_setup`) and `shots()` (`[ui] serve`,
  `[ui] shoot`) run with `child_env()`, no `jobs`, so `SDLC_CPUS` is left as the factory's own
  environment has it, never set.
- `verdicts` reads `runs/unrecorded` through `evidence_problems()` → `unrecorded()`
  (`evidence.py`), vouched in the records ledger.
- `factory.py accept` runs a factory change's checks at its landing through `sdlc.py accept`.
- The builder's `## Evidence` cites `$ ` lines only; `agent` writes each command's exit and output
  tail to `build/*.evidence.md` from the session's stream (`evidence.py`).
- `.sdlc/function-heat.py`'s `FILES` holds eight scripts.

Edits:

- `plugins/factory/scripts/landing.py`: docstring only; `_run_check()` is the one function for
  the check and the build, beside `_run_setup()` and `shots()`.
- `plugins/factory/README.md`: the host-command sentence names `shots` beside `open-seed`.
- `docs/REFERENCE.md`, *The machine's share*: names the setup and the UI commands as run without a
  share set.
- `.sdlc/config.toml`: the `retro.indicators` comment says "the scripts `function-heat.py` lists".
- `AGENTS.md`: `verdicts`' state files add the vouched `runs/unrecorded` (`evidence_problems()`).
- `templates/checks.md` and its quote in `plugins/factory/agents/builder.md` (pinned equal by
  `tests/test_defaults.py`): the landing that reruns the checks is `/sdlc:ship`, or
  `/sdlc-factory:land`'s `factory.py accept` for a factory change.
- `.sdlc/setup.json`: `sdlc.py record` — it hashes `templates/checks.md`, so drift would report it.
- `skills/ship/factory.md`: `## Evidence` cites commands; their exits and output are in
  `build/*.evidence.md`.

## Work order

1. The three host-command lists (landing.py, README, REFERENCE.md), read against AGENTS.md's.
2. The comment, AGENTS.md's `verdicts` list, ship's factory brief.
3. The template and the builder's quote, then `sdlc.py record` and `sdlc.py drift`.
4. The tests that pin any of these texts by name, then the gate.

## Tests

Text only, so no new test: `tests/test_defaults.py` (the template's shape and the builder's
quote), `tests/test_skills.py` (ship's side file), `tests/test_modules.py` (landing.py's
docstring), and `sdlc.py drift` for the setup record. The fixed wording is held by acceptance
checks in `checks.md`.

## Rollback

`git revert` undoes all of it. A host that copied the new `checks.md` note keeps it; the note is
the host's after setup, and harmless.
