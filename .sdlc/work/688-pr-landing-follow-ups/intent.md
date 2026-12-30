---
id: 688
slug: pr-landing-follow-ups
tier: 1
impact: patch
stage: shipped
created: 2026-12-30
opened: 2026-12-30T11:49Z
updated: 2026-12-30
shipped: 2026-12-30
idea: [2026-12-30-14, 2026-12-30-34, 2026-12-30-35]
depends_on:
serves: [O6]
origin: self
---

# 688 — An agent never begins a train, and a red pull request links each failing check

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

686 and 708 landed with six small things left undone around landing through a pull request:

- `train --begin --by person` with no `--way` isn't refused in an agent's session
  (`AGENT_SESSION_ENV`), so an agent could begin a landing as the person. 686 refuses only
  `--way direct` there (`way_refusal()`), and `land-check --asking` is refused too
  (`asking_refusal()`).
- When a named check goes red on a pull request, the `Scope: pr` FAIL gives every failing check the
  same link, `<pr url>/checks`. GitHub gives each check its own, but `check_runs()` keeps only its
  word, so the patch round's builder has to find the failing job's log.
- `landing._pr_red()` moves the change back to `live` before it writes that FAIL, and no test kills
  the train between the two writes.
- The test of a merge past a named check covers `FAILURE` and `missing`, never `unknown`.
- The test of a red check asserts `lint: failing, ` and not the link after it, so a broken or
  missing link would pass.
- `docs/REFERENCE.md`'s `[git] pr_checks` section doesn't tell a host that the pull request's own
  workflow is what runs its gate, so a change could weaken it: by editing the workflow, or by
  reporting a check of the same name from somewhere else.

## Outcome

- `train --begin` by the person or by a self-approving batch is refused in an agent's session,
  whatever its `--way`, before the base is pulled or any state is written.
- A red pull-request attempt gives each failing check its own link where GitHub gives a usable one,
  and the pull request's checks page where it doesn't.
- Tests fail if a train killed between `_pr_red()`'s two writes loses the red, if a merged pull
  request with an `unknown` check is finished, or if a failing check's link is missing.
- The `pr_checks` section tells a host to pin each required check's source in its ruleset, and to
  list its workflow files as `[review] sensitive`.
- **Moves O6:** the refusals hold the landing to a person's answer or a batch's own approval, never
  an agent's; stops above target don't rise.

## Adds or removes

Adds one refusal, which replaces `way_refusal()`'s own check for an agent's session, and one
optional field to what a tracker's `proposal()` returns. The rest is tests and a doc paragraph.
Nothing underneath can be removed to do the job: the refusal has to stand where a train begins, and
the link has to come from GitHub's answer, which only the tracker reads.

## Affected

- **Area:** the factory's landing through a pull request
- **Files & components:** `plugins/factory/scripts/train.py`, `plugins/factory/scripts/landing.py`,
  `scripts/closing.py`, `scripts/trackers/github.py`, `docs/CONTRIBUTING.md` (*Writing a tracker*),
  `docs/REFERENCE.md`, `tests/test_land_pr.py`, `tests/test_archive.py`, and the tests that begin a
  train
- **Downstream:** hosts that set `[git] pr_checks`, and any host's own tracker, which works
  unchanged without the new field
- **Contracts:** core never calls `gh`, and a tracker never reads `.sdlc/`; the factory reaches
  close's reading only through `sdlc.py close --check`; a gate record is a verdict only as the
  script wrote it (`vouched()`)

## Constraints

- A link comes from whoever reported the check. It goes into a vouched gate record that an agent
  reads, so it must never add a line there or carry anything but a plain address.
- `check_runs`, `pr_checks` and `pr_gate` keep their names, shapes and meanings.
- `--by autopilot` stays decided by `by_refusal()` alone.
- The suite still passes when a factory agent runs it with `AGENT_SESSION_ENV` set.
- Nothing about a workspace, and no host, is named (`tests/test_nothing_local.py`).

## Open questions

- ~~Does a train killed between `_pr_red()`'s two writes lose the red, as 2026-12-30-34 says?~~
  Resolved: no. Tried in a throwaway copy: the next run goes back to close, reads the same red
  check, writes the FAIL and names the patch, with no push and no gate run. Only when the base
  moved in between is the change proposed again before the red is found. So no fix is built, only
  the test that holds it there.
- ~~Is a self-approving batch (`--by auto`) refused too?~~ Resolved: yes. It approves itself for the
  person's session, never for an agent's.

## Approach

**The refusal.** `_train_begin()` refuses `--by person` and `--by auto` when `AGENT_SESSION_ENV` is
set, right after `by_refusal()`, naming the variable as the other refusals do. `way_refusal()`'s own
check for it goes, and its docstring, `docs/REFERENCE.md`'s sentence on `--way direct` and the
factory README follow. Tests that begin a train as the person or a batch clear the variable in the
helpers they share; a test of the refusal sets it itself, with and without `--way`, and asserts that
no `pull-base` ran and no train state was written.

**The links.** `scripts/trackers/github.py` gives `proposal()` a new optional `check_links`: each
failing check's address by its name, a check run's `detailsUrl` or a commit status's `targetUrl`,
from the first failing entry of that name. It keeps only an `https://` address with no whitespace or
control character, of at most 500 characters, and leaves any other out. `closing.py` reports the
named checks' links beside `pr_checks` in `close --check` as `pr_check_links`, only while the head
is the commit close pushed. `landing._pr_red_attempt()` writes a check's own link, else
`<pr url>/checks` as now, and checks the address by the same rule before writing it, since a host's
tracker may not. `docs/CONTRIBUTING.md`'s `proposal()` entry names the field as optional.

**The tests.** In `tests/test_land_pr.py`: `unknown` joins the parametrized merge past a named
check, from a merged pull request whose head isn't the commit close pushed; the red-check test
asserts the whole line, for a check with its own link and for one without; a new test kills the
train between `_pr_red()`'s two writes, and asserts that the next run records the FAIL, names the
patch and pushes nothing. In `tests/test_archive.py`: `check_links` for a check run, a commit
status, a passing check, and an address with a newline, another scheme or no value.

**The docs.** The `pr_checks` section in `docs/REFERENCE.md` gains a short paragraph: the pull
request's own workflow runs the gate, so pin each required check to the app that reports it in the
ruleset, and list `.github/workflows/` under `[review] sensitive`. It says the plugin checks neither.

Nits taken in: 2026-12-30-36, 2026-12-30-37, 2026-12-30-38.
