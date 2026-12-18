---
id: 005
slug: draft-sharing
kind: plan
created: 2026-11-11
updated: 2026-11-11
---

# 005 — Share drafts · plan

> How the build goes, written after reading the code.

## Files to change

- `src/share.py` (new): the share link and its expiry.
- `src/drafts.py`: a draft's share button.
- `tests/test_share.py` (new): a link opens the draft, and expires.

## Work order

1. The link, then the button.

## Tests

- R1: `tests/test_share.py`.

## Rollback

`git revert` undoes all of it.
