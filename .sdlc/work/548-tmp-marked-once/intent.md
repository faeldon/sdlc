---
id: 548
slug: tmp-marked-once
tier: 1
impact: patch
stage: shipped
created: 2026-12-24
opened: 2026-12-24T08:00Z
updated: 2026-12-24
shipped: 2026-12-24
idea: 2026-12-24-8
depends_on:
serves: [O6]
origin: self
fixes: [2026-12-24-8]
---

# 548 — A temp path is marked once, so a scratch move reads as one on Linux

## Problem

CI's Linux job has been red on `main` since a08be7b (`Close 544-failed-scratch-move-stays-home`):
`tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing`
fails, the only failure of 8938, while the Windows job and the landing's gate on a Mac pass.

`run_records._marked()` (`scripts/run_records.py`) writes the temp folder as `<tmp>`, `<home>` and
the checkout as `<path-to-clone>`, each only as a whole path. But a path that directly follows a
mark already written still matches: with the temp folder at `/tmp`, the text `<tmp>/tmp.a1/host`
becomes `<tmp><tmp>.a1/host`. It happens wherever a text is marked twice, or a temp folder has two
spellings: on a Mac with `TMPDIR=/tmp`, `/private/tmp/tmp.XYZ` is marked through `/private/tmp`
and again through `/tmp`. 544's `_scratch()` in `plugins/factory/scripts/evidence.py` then sees no
`<tmp>/` path, and a behaviour reviewer's citation led by a `cd` home is refused as never run, on
exactly the `mktemp -d` shape (`/tmp/tmp.XXXX`) 544 was built for. The whole-path rule dates from
148-gate-records-redact-tmp; nothing leaned on it until 544. The landing's gate never sees it,
since this Mac's temp folder is under `/var/folders`.

Seen with: `TMPDIR=/tmp uv run --group dev pytest -q
tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing`.

## Outcome

- Marking a text that already holds a mark leaves that mark's path as it is: with the temp folder
  at `/tmp`, `<tmp>/tmp.a1/host` stays `<tmp>/tmp.a1/host`, and `/tmp/tmp.a1/host` marked twice
  reads `<tmp>/tmp.a1/host` both times; with a temp folder spelled `/private/tmp` and `/tmp`,
  `/private/tmp/tmp.a1` reads `<tmp>/tmp.a1`. A test for each, which fails without the change, and
  runs whatever the machine's own temp folder is.
- 544's test passes with `TMPDIR=/tmp` as well as without it, and CI's Linux job is green.
- Every path `_marked()` marks today it still marks: a path at a line's start, after a space, a
  quote, `=` or a redirect's `>`, and none inside a longer one (`/var/tmp`, `/tmpfoo`), as the
  existing tests show.
- **Moves O6:** a factory change on a Linux host is no longer stopped, its mend and reask spent,
  on a scratch-repo step its session ran.

## Adds or removes

It adds one condition to the whole-path rule, never marking right after a mark, rather than a
second rule beside it; nothing underneath would do it instead, since the marks are text the record
keeps.

## Approach

In `_marked()`, add negative lookbehinds for each mark's closing text, so a path that directly
follows `<path-to-clone>`, `<home>` or `<tmp>` is part of a marked path and never marked again; a
`>` that isn't a mark's (a redirect, `echo x >/tmp/f`) still lets the path after it be marked.
Tests in `tests/test_evidence_record.py` (or beside `_marked()`'s own tests) mark with the temp
folder patched to `/tmp` and to a `/private/tmp` with a `/tmp` link, so they fail on any machine
without the fix, and 544's test is made independent of the machine's temp folder by the same
patch.
