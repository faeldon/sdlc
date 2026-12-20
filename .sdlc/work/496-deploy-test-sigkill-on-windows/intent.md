---
id: 496
slug: deploy-test-sigkill-on-windows
tier: 1
impact: none
stage: shipped
created: 2026-12-20
opened: 2026-12-20T09:39Z
updated: 2026-12-20
shipped: 2026-12-20
idea: 2026-12-20-35
depends_on:
serves: [O3]
origin: self
fixes: [2026-12-20-35]
---

# 496 — The deploy test's posix case passes on Windows, and CI's Windows job is green again

## Problem

`tests/test_deploy.py::test_the_deploy_starts_in_a_group_of_its_own` is marked `portable`, so
CI's Windows job runs it, in both of its cases. Its `posix` case patches `os.name` to `posix` and
`os.killpg` to a recorder, then runs `closing._run_deploy()` into its timeout path, where
`_kill_group()` (`scripts/sdlc.py:5666`) reads `signal.SIGKILL`. Windows has no `SIGKILL`, so the
case raises `AttributeError: module 'signal' has no attribute 'SIGKILL'` before `killpg` is
reached. CI's Windows job has been red on main since 6de9fb2 (run 50605182056: 1 failed, 2248
passed). The deploy code is right on Windows, which takes the `taskkill` path; only the test is
wrong. It came in with 488-deploy-reports-facts-only, which added the test (bug 2026-12-20-35).

While CI on main stays red, every landing carries the "CI on main is red" signal, so no batch is
clear and every landing stops for the person's yes, and a real red from a later change would
hide behind this one.

## Outcome

- `uv run --group dev pytest -q -m portable` passes on CI's Windows job, both cases of the test
  included, and CI's run on main is green on both jobs.
- The `posix` case still checks what it checked: the deploy's group is killed through `killpg`,
  with no `taskkill`, and what the deploy said before the kill is kept.
- On Linux and macOS the test runs and passes as before.

## Adds or removes

It patches one more attribute in one test, and adds nothing to the scripts. The alternative,
skipping the `posix` case off POSIX, would drop the one check of the POSIX path that CI's Windows
job runs, and changing `_kill_group()` to read `SIGKILL` defensively would change shipped code to
suit a test, so neither does the job as well.

## Affected

- **Area:** tests
- **Files & components:** `tests/test_deploy.py`
- **Downstream:** CI's Windows job, and the landing's CI signal, which reads the base branch's CI
- **Contracts:** the scripts run on Windows (`tests/test_windows.py`): untouched, since no script
  changes

## Constraints

- No change to `scripts/sdlc.py` or `scripts/closing.py`.
- The test stays `portable`, with both cases.

## Open questions

None.

## Approach

In `test_the_deploy_starts_in_a_group_of_its_own`, beside the `killpg` patch, also patch
`signal.SIGKILL` with `raising=False` (a stand-in value, such as `9`), so the `posix` case reaches
the recorder on a platform without it. `_kill_group()` imports `signal` inside the function, so
patching the module's attribute reaches it, and `monkeypatch.undo()` puts it back (removes it on
Windows). Assert, in the `posix` case, that the recorded signal is that value, so the test still
says which signal is sent. Prove it can fail on macOS by removing `SIGKILL` from `signal` in a
throwaway run with the patch left out (`monkeypatch.delattr(signal, "SIGKILL")`), which must raise
as Windows does; with the patch in, it passes.
