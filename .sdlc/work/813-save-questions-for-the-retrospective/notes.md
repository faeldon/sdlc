# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

## Found while building

- `records`' guard (`_authorize()`) refuses `SQLITE_RECURSIVE`, so a `WITH RECURSIVE` query is
  "not authorized" there. The spec's R5 test names a recursive CTE that never ends, which the
  question guard as written would refuse before any time limit. The question guard allows it
  (a default the builder raised); `records` is unchanged, as R4 says.
- A backup from a connection with an open write transaction loops for ever (Python's `backup()`
  retries while the source is busy). The in-memory build `_records_conn()` leaves one open, so
  `questions_reading()` commits it first.
- `retro()` held a local `questions` already, blame's `rework_questions`; the saved questions'
  answer is `saved` there.
- R11 lists four read-back headers; `EXPERIENCE_HEAD` is read back too (`_last_experience()`), so
  it is refused as well (a default the builder raised).
- A blob is kept as `<n> bytes` in the JSON as in the report, since JSON holds no bytes.
- `questions/` isn't in `landing_reach()`: like `guide/`, it reaches open sessions at once and
  asks nothing of anyone. CONTRIBUTING's table says so.

## Left undone

- [x] `sdlc.py retro` in a repo with no base branch raises `TypeError` in `_workarounds()` → seed: 2027-01-01-21
  (`_log_blocks()` hands git a `None` revision), before any question is read; it did before this
  change. R2's no-base case is tested on `_saved_questions()` and `_questions()` for that reason.
