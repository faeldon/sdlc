---
id: 594
slug: landing-scans-every-pushed-file
tier: 1
impact: patch
stage: shipped
created: 2026-12-26
opened: 2026-12-26T04:10Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-26-24
depends_on:
serves: [O6]
origin: self
fixes: [2026-12-26-24]
---

# 594 — The landing's leak scan reads every file it would push

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Bug 2026-12-26-24 (severity high): a private term written outside a change folder can pass a
green landing gate and be pushed.

The repo's own scan, `tests/test_nothing_local.py`, reads its private terms from
`.sdlc/terms.local`. That file is gitignored, so it doesn't exist on GitHub's runner, where the
landing gate now runs first (`[commands] land_remote`, 572). There the test checks only its
generic patterns (`local_patterns()` returns none "as on a fresh clone").

The landing's own scan, `train.leak_lines()` (`plugins/factory/scripts/train.py`, 484 D6), does read
the main checkout's terms (`factory._main_terms()`). But it reads only the change folders close
pushes, never the code and docs the changes edit. A host with its own terms file has the same gap
once its landing gate runs off the machine.

- **Moves O6:** a landing the factory approves itself (`Sdlc-Landed: by=auto`) can't publish a
  private term because the gate that would have caught it ran somewhere the terms aren't.

## Outcome

- At every landing gate, `leak_lines()` also reads each file the landing's stacked tip adds or
  changes against the base branch, outside the change folders, with the same shapes
  (`run_records.DEFUSE` and the main checkout's terms). It runs whatever the gate runs: remote,
  local, reused or `land_rest`.
- A hit there makes the gate red with nothing run, as a hit in a change folder does today. The
  output names `<path>:<line>`, never the text. Its way on says the term is in the change's code or
  docs, which its builder fixes in a patch round. `factory.py defuse` rewrites only change-folder
  records and isn't offered for these.
- A test lands a change whose doc holds a term from a scratch terms file, through a remote landing
  gate stand-in that passes, and the gate is red, naming the file and line. Without the term, it
  lands.
- `./check.sh` passes.

## Adds or removes

It widens one existing scan to the files the landing pushes. Running `tests/test_nothing_local.py`
locally after a remote gate was weighed and set aside: that test is this repo's own, and the plugin
can't name a host's test. `leak_lines()` is the plugin's scan, with the host's own terms file, so
the fix reaches every host.

## Affected

- **Area:** the factory's landing gate.
- **Files & components:**
  - `plugins/factory/scripts/train.py`: `leak_lines()`;
  - `plugins/factory/scripts/factory.py`: `forbidden_lines()` or a sibling for a list of paths,
    `_leak_output()`, and the landing gate's call;
  - the factory README's landing gate text;
  - tests (`tests/test_land*.py`).
- **Downstream:** every host whose landing runs a remote or reused gate.
- **Contracts:**
  - `plugins/factory/scripts/train.py` and `landing.py` are `[review] sensitive`;
  - a record never quotes the matched text (484 D6);
  - Windows: paths compared with git's output use `as_posix()`.

## Constraints

- The scan reads only the files the landing would push: never the whole repo, and never a change
  worktree's untracked files.
- The terms never leave the machine: nothing sends `.sdlc/terms.local` to a runner.
- A file that isn't UTF-8 text is skipped, as `forbidden_lines()` skips one today.

## Open questions

- Does the change-number shape (`work/NNN`) apply to code and docs outside change folders, as
  `tests/test_nothing_local.py` applies it to the whole repo? Recommended: yes, the same shapes
  everywhere, matching the test.

## Approach

In `train.leak_lines()`, after the change folders, list the files the stacked tip changes against
the base branch (`git diff --name-only -z <base>...<tip>`, the paths outside `work_rel()`), and run
the same shapes over each through a `forbidden_lines()` variant that takes a list of paths. Report
each hit as `<path>:<line>`. In `_leak_output()`, word a non-folder hit's way on as a fix in the
change, with no `defuse`. Add the test above, beside 484's leak tests, with a scratch terms file
in the test repo's main checkout.
