---
id: 645
slug: bisect-names-remote-failures
tier: 1
impact: none
stage: shipped
created: 2026-12-28
opened: 2026-12-28T01:45Z
updated: 2026-12-28
shipped: 2026-12-28
idea: 2026-12-28-6
depends_on:
serves: [O5]
origin: self
---

# 645 — A red tip gate's bisect names its failing tests from a remote run

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

When a landing train's tip gate is red, the train bisects: each prefix runs this repo's
`bisect_remote`/`bisect_check` (`./check.sh --failed [--remote]`), which runs only the failed test
ids when `tests/failed_gate.py`'s `named()` can read them from the red record, and the whole suite
otherwise. `named()` reads one pytest summary (`N failed`) and expects exactly `N` distinct `FAILED`
ids in the record's 80-line tail. A tip gated remotely (`land_remote`, `./check.sh --remote`) splits
pytest across four shards, and `RemoteGate.report_red()` (`tests/remote_gate.py`) prints the failed
steps' lines and then `summary()`, "The remote gate's failures:", every shard's `FAILED` lines
once, while the tail keeps at most one shard's own summary. So the count never matches, `named()`
refuses, and every prefix reruns the whole suite remotely.

Measured on the landing records of the newest ~90 closes (2026-12-28): a bisect took 5–112 s when
the ids were named (558, 597, 620, 561, 568) and 305–1,482 s when not (581, 585, 590, 594, 598).
599's land-1, for one: 20 `FAILED` ids under "The remote gate's failures:", a tail summary reading
`1 failed, 2556 passed`, and a bisect of 1,481.6 s.

## Outcome

- A red remote attempt whose tail holds the remote gate's failures block (`The remote gate's
  failures:`, then its `FAILED` lines, ending at `Remote gate red (…): run <n>`), naming at least
  one `FAILED` id and no `ERROR`, ruff finding, `Would reformat:` line or `... and <k> more`, is
  named: `named()` returns those ids, in order, once each, whatever the per-shard summaries say.
- Every other tail is read as today: a local run's summary and count rules are unchanged, and a
  remote block that is cut (`... and <k> more`), names an error, a lint or format finding, or no
  `FAILED` line names none, so the whole check runs.
- `./check.sh --failed --remote` then runs those ids on the runners (`remote_gate.py run
  --failed`), and its fallback, `./check.sh --failed`, runs them locally, as for a local record.
- Tests in `tests/test_failed_gate.py` fail when the block is ignored: a recorded remote tail (the
  shape of 599's land-1) names its ids; a cut block, an `ERROR` line in it, and a block with a ruff
  finding each name none.

## Adds or removes

Adds one reading to `named()`: the remote gate's own failures block, which `summary()` already
prints for this purpose. Nothing underneath would do instead: changing the remote's output to a
single pytest summary would need the shards' counts summed across runners, and the tail would still
be cut at 80 lines before the shards' own lines end, while the block sits last, beside the run's
number.

## Affected

- **Area:** this repo's own gate helpers under `tests/`; nothing the plugin ships to a host.
- **Files & components:** `tests/failed_gate.py` (`named()`, perhaps a constant shared with
  `tests/remote_gate.py`), `tests/test_failed_gate.py`; `tests/remote_gate.py` only if the block's
  header or end line becomes a shared constant.
- **Downstream:** the factory's landing bisect in this repo (`bisect_check`, `bisect_remote`), and
  `conftest.py`'s `--failed`, which imports `named()`. No host reads these files.
- **Contracts:** none: `[commands] bisect_check` and `bisect_remote` keep their meaning, and a
  record `named()` can't read still runs the whole check.

## Constraints

- Never name fewer ids than failed: a block cut by `SUMMARY_MAX` (`... and <k> more`), or one with
  an `ERROR` (a collection or fixture error the ids don't cover), names none.
- A local record's reading is unchanged, test for test.
- Standard library alone; it writes nothing (the module's docstring).

## Open questions

- Should a named `--failed --remote` run locally instead when the ids are few, to skip the runner's
  start-up (~80 s and more a step)? The seed's notes suggest it for ids that are all static, but no
  static set exists yet (2026-12-28-7 adds one), and a test that fails only on the runner (576's
  shard-coverage test) would pass locally and wrongly clear a prefix. Recommended: leave it out of
  this change; take it up with 2026-12-28-7's static set.

## Approach

In `named()`, after reading the tail, look for the remote gate's failures block: the line `The
remote gate's failures:` (shared with `remote_gate.summary()` as one constant, or matched as its
literal text), then lines up to `Remote gate red (` or the tail's end. When the block is there,
read its `FAILED <id>` lines with `FAILED_RE` (cut at ` - `), deduplicated in order; refuse when
it holds an `ERROR`/`ERROR:` line, a ruff finding (`path:line:col: CODE`), a `Would reformat:` line
or a `... and <k> more` line, or no `FAILED` line, each with its own reason; otherwise return the
ids with a reason naming the remote's block. With no block, the reading is today's. Tests in
`tests/test_failed_gate.py`: a tail shaped as 599's land-1 attempt 1 (shard lines, one shard's
`1 failed` summary, then the block of 20 ids and the `Remote gate red` line) names the 20; the cut,
`ERROR` and ruff variants name none; the existing local cases still pass.
