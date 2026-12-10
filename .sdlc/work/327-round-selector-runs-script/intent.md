---
id: 327
slug: round-selector-runs-script
tier: 1
impact: none
stage: shipped
created: 2026-12-10
opened: 2026-12-10T07:22Z
updated: 2026-12-10
shipped: 2026-12-10
idea: 2026-12-08-35
depends_on: []
serves: [O5]
origin: self
---

# 327 — The round gate runs a script's process tests only when a test really starts one

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

321 gave factory build rounds a fast gate: `round-check.sh` runs only the tests
`.sdlc/round-tests.py` picks for the round's diff. Its rule (e) says a test that runs a script as a
process runs on any script change, and it decides that by text: any `tests/test_*.py` whose text
holds `uv_run` or `--script` (`RUNS_WHOLE`, line 288). Twenty test files match. Several match only
because a docstring, an assertion about a skill's literal, or an expected `Bash(...)` rule says
`--script` (`test_feature_map.py`, `test_defaults.py`, `test_evidence_record.py`,
`test_readiness.py`, `test_skills.py`), and they never start a process.

So any change to `scripts/sdlc.py` or `plugins/factory/scripts/factory.py`, even a docstring,
selects nearly the whole suite. On 2026-12-08 every round gate of 323, 325 and 326 took 326 to
402 s at round scope, no faster than the full `./check.sh`, so 321's target (a round gate under
60 s on this repo) isn't met for the changes the factory builds most. The seed carried forward from
321's notes: "Reading the test's code for a subprocess call would narrow it".

## Outcome

- Rule (e) selects a test file on a script change only when its code starts a script as a
  process: it imports `tests/uv_run.py` (`uv_script`), or a call in it (or in a helper module under
  `tests/` it imports and calls) runs a subprocess whose arguments name `--script` or a path under
  the scripts' folders. Text in a docstring, a comment, an assertion's expected string or a
  `Bash(...)` rule no longer selects it.
- A test file `ast` can't parse still counts as running a script: any doubt widens, as every rule
  of the selector does.
- `tests/test_round_tests.py` proves each side: a test file holding `--script` only in a docstring
  and in an asserted string is not picked on a script change; one importing `uv_run`, one calling
  `subprocess.run([... "--script" ...])`, and one calling a `tests/` helper that does, each are;
  one that won't parse is.
- The change's notes give rule (e)'s count of files before and after on this repo (20 today), and
  the files a docstring-only change to `factory.py` selects in all, before and after.
- **Moves O5:** a factory round on the shared scripts gates on the tests its diff can reach, so
  each round costs less time and less machine.

## Approach

Change only rule (e) in `.sdlc/round-tests.py` and its tests; the full `./check.sh`, the landing
tip's gate and CI are untouched, so nothing reaches `main` less checked than today.

Replace the text match (`RUNS_WHOLE`) with a reading of each test file's syntax tree: a file runs a
script when it imports `uv_run` (any form), or holds a call to `subprocess.run`, `Popen`,
`check_output`, `check_call` or `call` (attribute or imported name) whose positional or `args`
argument, read as a list, tuple or f-string of constants, holds `"--script"` or a string naming a
path under `SCRIPT_DIRS`. Extend it one step through the tests' own helper modules (`tests/*.py`
that aren't `test_*.py`, such as `factory_helpers.py` and `train_driver.py`): a helper function
that starts a script the same way marks every test file that calls it, reusing the caller reading
the selector already has for the tests' helpers where it fits. A file that fails to parse is kept,
as running a script. Keep the module's docstring bullet on rule (e) true to the new rule.

Update `test_a_test_that_runs_a_script_whole_follows_every_script` and add the cases the Outcome
lists, in the selector's own scratch-repo fixture. Measure the counts the Outcome asks for by
running the selector on this repo with `SDLC_CHANGED` and `SDLC_FORK` set, and write them in the
change's `notes.md`.

Out of scope: skipping a docstring-only or comment-only diff to a script altogether, and any other
rule of the selector. Either can be a seed of its own once this one's count is known.

## Open questions

- None.
