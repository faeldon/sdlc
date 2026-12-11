---
id: 336
slug: round-selector-reach
tier: 2
impact: none
stage: shipped
created: 2026-12-11
opened: 2026-12-11T11:29Z
updated: 2026-12-11
shipped: 2026-12-11
idea: 2026-12-11-5
depends_on: []
serves: [O5, O3]
origin: self
---

# 336 — A round gate on a shared script runs the tests that change can reach, not most of the suite

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Seed 2026-12-11-5, from the retrospective of 2026-12-11: a factory build round's gate runs at a
median 383 seconds (n=92) against M24's 160, and the round check (321) at 317 (n=15). For a change
to `scripts/sdlc.py` or `plugins/factory/scripts/factory.py`, `.sdlc/round-tests.py` still selects
most of the 74 test files.

Measured on today's `main`, by the selector's own functions, for one changed definition at a time:

| Changed | callers | named directly | via callers | quoted commands | picked, with rule (e) |
|---|---|---|---|---|---|
| `evidence_problems` | 64 | 4 | 27 | 32 | 42 |
| `queue_order` | 20 | 1 | 35 | 51 | 57 |
| `cmd_ready` | 2 | 3 | 2 | 10 | 24 |
| `render_issue` | 8 | 1 | 6 | 18 | 29 |
| `folder_ignores` | 35 | 1 | 47 | 59 | 63 |
| `_resolve_trunk` | 218 | 0 | 61 | 68 | 68 |

Three rules widen it, not only the caller graph the seed named:

- **The caller fixed point (rule b)** reaches 64 definitions from `evidence_problems` and 218 from
  `_resolve_trunk`, since nearly every command reaches the config, the trunk or the git helpers.
- **Quoted command names** run every test holding a reached command's name in quotes. Common words
  (`"ready"`, `"status"`, `"config"`, `"new"`) appear in most test files as plain strings, so
  `cmd_ready`, with 2 callers, picks 10 test files by quote alone, and `queue_order` 51.
- **Rule (e)** runs the 17 test files that start a script as a process on any script change, so no
  script change picks fewer than 17.

Rule (b) exists because a test that calls `cmd_status` tests every definition `cmd_status`
reaches. Cutting the reach risks a round gate that passes a change the landing tip's full check
then fails, which costs an ejection and a fix. The landing still runs the full check, so a miss is
caught before `main`, at a higher price.

## Outcome

- A round gate for a change to one definition in a shared script picks a set its spec bounds and
  the change measures: the table above rerun after the change, beside before, for the same
  definitions and a sample of the window's real round diffs (`build/round-*.files` of 321–335).
- The selector's misses are measured, not assumed. Of those real rounds, how many would the
  narrowed selector have passed where the full check failed, using the window's gate records? A
  miss rate the spec bounds is a requirement, not a hope.
- The landing tip's gate still runs the full `check`, unchanged.
- Every existing `tests/test_round_tests.py` case that isn't about the widened rules passes
  unchanged; one that is changes only with the spec's reason.
- **Moves O5:** a factory round costs less machine time on this repo, and M24's round median
  falls toward 160 seconds.
- **Moves O3:** a faster round means a change waits less between the builder and its reviewers.

## Affected

- **Area:** this repo's factory round gate
- **Files & components:** `.sdlc/round-tests.py` (`select()`, `callers()`, `_reach()`,
  `commands()`, `starts_script()`), `round-check.sh` only if its contract moves,
  `tests/test_round_tests.py`
- **Downstream:** every factory build round's gate in this repo; the landing's gate is untouched;
  no host runs this file
- **Contracts:** `[commands] round_check` (321): the round gate checks what the round changed and
  the landing still runs `check`; the selector widens on doubt and any error prints `tests/`; it
  runs nothing but `git` and writes nothing

## Constraints

- An error still prints `tests/`, and a path no rule maps still runs everything.
- The selector stays this repo's own file under `.sdlc/`: nothing in `scripts/` or the plugin's
  contract with hosts changes.
- No `ALWAYS` set grows to hide a cut.

## Open questions

- ~~Which narrowing loses the least: a depth limit on the caller graph, stopping at a set of hub definitions (config, trunk, git helpers) every command reads, matching quoted command names only in an argv or a `main([...])` call rather than anywhere in a test's text, or a mix?~~ Resolved: a mix: depth 2, a hub stop by measured fan-in, quoted names only in argv positions (spec R1, R3).
- ~~Can the window's real rounds be replayed against the narrowed selector cheaply enough to measure its misses, and what miss rate is acceptable when the landing's full check catches each one?~~ Resolved: partly: the landed diffs stand in for the rounds' trees, kept as test data; at most a fifth missed (spec R6).
- ~~Should rule (e)'s 17 process-starting tests run only when the changed definition is reachable from a command, rather than on any script change?~~ Resolved: yes, where the code can tell: only when main() or a command reaches the change (spec R4).
