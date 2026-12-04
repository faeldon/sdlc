---
id: 274
slug: decision-records-version
tier: 2
impact: minor
stage: shipped
created: 2026-12-04
opened: 2026-12-04T11:00Z
updated: 2026-12-04
shipped: 2026-12-04
idea: 2026-12-04-14
depends_on:
serves: [O6]
origin: host
---

# 274 — A decision approving an artifact records the version approved

## Problem

"When a person approves an artifact a build depends on (a design, a board, a document kept
outside the repo), the ledger records only that they approved it, not which version. A builder
then built from a version from before the person's last two changes, and no reviewer could tell,
since nothing said which version was the approved one." Seen in a host. `decisions.md`'s
`→ decided:` lines hold the answer's words only.

## Outcome

- A decided line can carry the version approved: `→ decided: approved @ <version>`.
- The builder is handed the version with the decision, and its report names the version it
  built from.
- A reviewer flags a build whose report names another version than the one approved.
- What a version is, and how a build names the one it used, stays the host's: the plugin only
  carries and compares the text.
- Tests: a decided line with `@ <version>` reaches the builder's prompt; a report naming another
  version gets a reviewer's CHANGE.
- **Moves O6:** a build follows what the person approved, and a mismatch is caught before the
  landing.

## Constraints

- `decisions.md`'s line format is read by `factory_records.py`'s pinned copies and by `decide`:
  an added `@ <version>` must read as today for every reader that doesn't know it.
- `decide`'s WAIT records the person's words only; a version is something they give.

## Open questions

- ~~Where does the version come from: typed by the person in `decide`, or offered from the
  artifact's own record?~~ Resolved: typed by the person, in `decide` or build's dialog (spec Design).
- ~~Which reviewer compares it: code, behaviour, or the approver?~~ Resolved: the script compares
  (`version_mismatches()`), and one reviewer, `code` when present, raises the CHANGE (spec R6, R7).
