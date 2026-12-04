---
id: 280
slug: evidence-cleanup
tier: 1
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T13:04Z
updated: 2026-12-05
shipped: 2026-12-05
idea: [2026-12-04-20, 2026-12-04-21, 2026-12-04-22]
depends_on:
serves: [O6]
origin: self
---

# 280 — The evidence check reads only the session's record: no old-rules fallback, a missing record named, a narrower redaction

## Problem

Three follow-ups 244-evidence-from-transcript left undone:

- "Retire `read_evidence()`, `is_read()` and the fallback once no run in flight predates 244."
  (2026-12-04-20)
- "The agent being checked can force the old-rules fallback for its own reply: a directory at its
  record's path, or an edit to an earlier run's section, makes the next write fail, and then a
  typed `exit: 0` passes again … `land` catches an edited record but not a missing one. Record a
  failed write under `runs/` and have `evidence_problems()` name the missing record."
  (2026-12-04-21)
- "The credential redaction errs wide: a line such as `max_tokens: 4096` in a call's output is
  redacted too." (2026-12-04-22)

While the fallback stands, a reply can be judged on its own typed `exit:` lines, which is what 244
set out to end.

## Outcome

- `read_evidence()`, `is_read()` and the old-rules fallback are gone; a reply with no record the
  script can trust is a stop naming the missing record, never judged on its own lines.
- A failed write of a session's record is recorded under `runs/`, and `evidence_problems()` names
  it.
- The redaction no longer redacts a key such as `max_tokens` or `num_tokens`; it still redacts a
  token, secret or password value.
- Tests for each: a missing record stops; a failed write is named; `max_tokens: 4096` survives and
  `api_key: sk-…` doesn't.
- **Moves O6:** evidence is judged only on what the session ran.

## Approach

- In `plugins/factory/scripts/factory.py`, remove the fallback path and its helpers, and make
  `evidence_problems()` name a missing or unwritable record.
- Record a failed record write in `runs/` where `agent` writes it.
- Narrow the redaction pattern to value-shaped secrets and known secret key names.
- Tests in `tests/test_evidence_record.py`.

## Constraints

- No run in flight may depend on the fallback: every open change was built after 244.
- 263's citation reading stays as it is.

## Open questions

- Is any open change's record from before 244? (The builder checks the worktrees before
  removing the fallback.)
