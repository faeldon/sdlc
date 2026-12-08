---
id: 314
slug: docs-tell-the-truth
tier: 1
impact: patch
stage: shipped
created: 2026-12-08
opened: 2026-12-08T00:30Z
updated: 2026-12-08
shipped: 2026-12-08
idea: [2026-12-07-35, 2026-12-07-36, 2026-12-07-37, 2026-12-08-1, 2026-12-08-3, 2026-12-08-5]
depends_on:
serves: [O6]
origin: self
fixes: [2026-12-07-35, 2026-12-07-36, 2026-12-07-37, 2026-12-08-5]
---

# 314 — Seven docs that say something false about the factory are made true

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Reviews of 298, 299, 304 and 305 found seven places where a doc or a comment no longer matches the
code, each left for later:

- `plugins/factory/scripts/landing.py`'s module docstring calls `_run_check()` the only place the
  factory runs a host's command, but `open-seed`'s `_run_setup()` and `shots` run host commands too
  (2026-12-07-35).
- `plugins/factory/README.md` (near line 876) says `gate`, `gate --land --build` and `check` are the
  only places, except `open-seed`'s setup, and leaves out `shots`, which runs `[ui] serve` and
  `[ui] shoot`, as the same file says further down (2026-12-07-36).
- `docs/REFERENCE.md` (near line 228), "Every host command the factory runs (…)", lists only the
  check, `factory.py check` and the build, and says they run with `SDLC_CPUS`; it leaves out
  `worktree_setup`, `[ui] serve` and `[ui] shoot`, which the README says are not given it
  (2026-12-07-37).
- `.sdlc/config.toml`'s `retro.indicators` comment says function heat reads "the four scripts";
  `function-heat.py`'s `FILES` now holds eight (nit 2026-12-07-38).
- `AGENTS.md`'s list of the state files `verdicts` reads ("reads no state file but …") leaves out
  `runs/unrecorded`, which it reads through `evidence_problems()` (2026-12-08-1).
- `templates/checks.md`'s note, quoted in `plugins/factory/agents/builder.md`, says `/sdlc:ship`
  reruns the checks; a factory change's checks are rerun by `/sdlc-factory:land`'s `factory.py
  accept` (2026-12-08-3).
- `skills/ship/factory.md` (line 20) tells ship that a factory run's `## Evidence` holds "each
  command with its output and exit"; the builder and behaviour reviewer write neither, and each
  exit and output is in the reply's evidence record, `build/*.evidence.md` (2026-12-08-5).

A session, an agent or a person reading any of these is told something the code doesn't do.

## Outcome

- Each of the seven says what the code does today, checked against the code as it stands on the
  base branch when the change is built, and each fix names where the rule's detail lives rather
  than restating it.
- The host-command lists in `landing.py`, the factory README and REFERENCE.md agree with each other
  and with `AGENTS.md`'s, which 299 already fixed.
- Nothing but text changes: no code path, no test's assertion, no config value.
- The register's four bugs are recorded as fixed and the nit retired when the change lands.
- **Moves O6:** an agent or person deciding what runs unasked reads a true list.

## Affected

- **Area:** docs and docstrings for the factory, ship's factory brief, one template
- **Files & components:** `plugins/factory/scripts/landing.py` (docstring only),
  `plugins/factory/README.md`, `docs/REFERENCE.md`, `.sdlc/config.toml` (a comment),
  `AGENTS.md`, `templates/checks.md`, `plugins/factory/agents/builder.md`, `skills/ship/factory.md`
- **Downstream:** every session and agent that reads these; a host's copy of `templates/checks.md`
  is the host's after setup, so only new hosts and a host that refreshes it see the new note
- **Contracts:** `templates/` is `[review] irreversible` (its landing needs a `How to recover:`
  line); `landing.py` is `[review] sensitive`, though only its docstring changes; `tests/test_defaults.py`'s
  shape for a template (one `>` note) and `tests/test_skills.py`'s rules for a skill's side file

## Constraints

- Text only: a test that pins a doc's wording is updated with it, never weakened.
- AGENTS.md stays a map: point to the docstring or REFERENCE.md section, don't restate it.

## Open questions

- Does a template note change need `sdlc.py record` (`.sdlc/setup.json`), as a `defaults/` or
  `guide/` change does?

## Approach

Read each of the seven against the code on the base branch, then correct the sentence in place:
`landing.py`'s docstring, the README's and REFERENCE.md's host-command lists (naming `open-seed`'s
`worktree_setup` and `shots`' `[ui] serve` and `[ui] shoot`, and which of them get `SDLC_CPUS`),
the `retro.indicators` comment ("the scripts `function-heat.py` lists"), AGENTS.md's `verdicts`
list (adding `runs/unrecorded`), the `checks.md` template note and the builder's quote of it
(naming the factory's landing beside `/sdlc:ship`), and ship's factory brief (evidence cites the
commands; their output and exits are in `build/*.evidence.md`). Run `sdlc.py record` if the
template change needs it. Run the gate; fix any test that pins the old wording to the new.

Nits taken in: 2026-12-07-38.
