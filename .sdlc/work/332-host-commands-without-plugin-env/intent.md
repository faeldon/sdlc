---
id: 332
slug: host-commands-without-plugin-env
tier: 2
impact: patch
stage: shipped
created: 2026-12-11
opened: 2026-12-11T01:16Z
updated: 2026-12-11
shipped: 2026-12-11
idea: 2026-12-11-1
depends_on: []
serves: [O1, O6]
origin: self
closes: [331]
fixes: [2026-12-11-1]
---

# 332 — A host's commands run in the person's environment, not the plugin's own

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Bug 2026-12-11-1, from issue #331. `sdlc.py` and `factory.py` both run under `uv run --script`,
which puts the script's own environment's `bin` (on Windows, `Scripts`) directory first on `PATH`
and sets `VIRTUAL_ENV`. Every host command they start inherits both. In the factory,
`child_env()` (`plugins/factory/scripts/factory.py`) copies `os.environ` and drops only the loops'
markers and `ROUND_ENV`, so the gate's `[commands] check` and `build`, the worktree setup, `[ui]
serve` and `shoot`, and the agent sessions all get the plugin's environment; `UNSET_FOR_SDLC` drops
`VIRTUAL_ENV` for calls to `sdlc.py` only, and never touches `PATH`. In core, `sdlc.py` passes
`os.environ` on to the host commands it runs: `accept`'s checks, the host's cases `scope` and
`run`, `close_cleanup`, and release's `after_bump` and `prepare`.

So a host whose check calls a bare `python` gets the plugin's interpreter, with none of the host's
packages: on a Windows host the first factory gate failed in 0.8 s with `No module named pytest`
from an interpreter under uv's cache, on a build nothing was wrong with. `verdicts` then names
`fix`, which resumes the builder (a paid run, and one of the round's two fixes) for a failure it
can't fix, and a third red gate stops the change. Every gate of every change on such a host fails
this way. It is not Windows-only: any host command that calls a bare `python` or `python3` meets
the plugin's interpreter first. This repo never sees it because its own check runs
`uv run --group dev`.

The workaround is a host naming its interpreter in every command, or shipping by hand.

## Outcome

- Every host command either script starts runs without the plugin's own environment: no
  `VIRTUAL_ENV` it set, and no `PATH` entry inside the environment the running script was started
  in, so a bare `python` resolves as it does in the person's shell. Everything else in the
  environment, the person's own `PATH` order and any `VIRTUAL_ENV` the person had set before the
  plugin ran included, reaches the command as before.
- One rule does it, named once in each script (with `factory.py`'s copy pinned to `sdlc.py`'s, as
  the scripts' other shared helpers are), and every place either script starts a host command or
  an agent session uses it; a test fails if one doesn't.
- A test runs a host command from a script started the way `uv run --script` starts it, on POSIX
  and on Windows path shapes, and shows `python` resolving outside the plugin's environment; it
  fails without the change.
- A gate whose check fails because of the environment it was given, rather than the build, is not
  sent to the builder as a red build it can fix, or, where the script can't tell the two apart,
  the gate's record says plainly which interpreter ran the check, so a person sees it at once.
- This repo's own gate, cases and landing behave exactly as today.
- **Moves O1:** a host whose commands call a bare `python` gets from setup to a factory-built
  closed change without rewriting its commands around the plugin.
- **Moves O6:** a factory run on such a host stops its person only for what needs them, not for a
  gate the plugin itself broke.

## Affected

- **Area:** how both scripts start host commands and agent sessions
- **Files & components:** `plugins/factory/scripts/factory.py` (`child_env()`, `_run_check()`,
  `UNSET_FOR_SDLC`, `verdicts`' reading of a red gate, `start`), `scripts/sdlc.py` (`accept`, the
  cases' `scope` and `run`, `close_cleanup`, `after_bump`, `prepare`, and any other place it runs a
  host command), `scripts/closing.py` and the modules bound to `sdlc.py` that run host commands,
  `tests/`
- **Downstream:** every host's gate, checks, cases, setup, UI review, cleanup and release commands;
  every agent session the factory starts
- **Contracts:** "The scripts run on Windows" (`tests/test_windows.py`: no `shell=True` but
  `_sh()`, `encoding=` on every text-mode run); `child_env()` as the one environment for host
  commands and agent sessions (293), and the loop markers it keeps out; "Logic a permission rule
  must cover goes in the script"; copies of shared helpers pinned by tests; the read-only list's
  rule that `preflight` and `land-check` run a host's `[cases] scope` unprompted

## Constraints

- Nothing but the plugin's own environment is taken out: a person's `PATH`, their own virtualenv
  (set before the plugin ran), and every other variable reach the command untouched.
- No host command is started a new way (no `shell=True`, no new interpreter), and no host command
  runs that didn't before.
- An agent session still finds `uv` and the plugin's scripts as it does today.

## Open questions

- ~~How does a script tell its own environment's entries on `PATH` from the person's?~~ Resolved:
  by `sys.prefix` against `sys.base_prefix`, dropping `VIRTUAL_ENV` only when it names that
  environment; a person's own venv keeps its `PATH` entry, though `uv` has already overwritten its
  `VIRTUAL_ENV` (spec R1, accepted at the yes).
- ~~Can the gate tell an environment failure from a red build without guessing?~~ Resolved: no;
  `verdicts` is unchanged, and each gate attempt records the `Python:` its check found (spec R9).
- ~~Should `start` warn when the check's first word resolves inside the plugin's environment?~~
  Resolved: no, moot once the environment is stripped (spec, Design).
