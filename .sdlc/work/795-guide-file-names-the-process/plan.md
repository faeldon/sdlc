---
id: 795
slug: guide-file-names-the-process
kind: plan
created: 2026-12-31
updated: 2026-12-31
---

# 795 — Setup's guide file says changes go through the process · plan

> The builder's plan for this change, kept short: what it touched, in the order it was built.

## Files to change

- `scripts/sdlc.py`: `[docs] guide_passage` (a bool key), `_policy_doc()` split out of
  `_resolve_docs()`, `GUIDE_PASSAGE`, `guide_passage()`, `passage_unasked()`, the `passage`
  readiness item, the nudge's rule, `setup_writable()`'s target, uninstall's mentions.
- `tests/test_readiness.py`: R1 to R7.
- `tests/test_setup_lifecycle.py`: R8 to R10; the `repo` fixture's guide gains the passage.
- `evals/fixtures/set-up/change/AGENTS.md`: the passage (R11).
- `skills/setup/drafts.md`: Step 2's question, Step 3's draft (R12).
- `skills/uninstall/SKILL.md`: `mentions` names the passage's lines.
- `docs/REFERENCE.md`: the `[docs]` example, *The guide passage*, the nudge paragraphs, uninstall
  (R13).
- `AGENTS.md`: the passage (R14).
- `docs/FEATURES.md`: the `guide passage` entry (R15).
- `README.md`: setup's list says it offers the passage.
- `.sdlc/setup.json`: `record` rerun for the new key.

## Work order

1. `guide_passage()` and the key, tests first (R1 to R6).
2. The readiness item and the fixture (R7, R11).
3. The nudge, uninstall, `setup_writable()` (R8 to R10).
4. The prose and its checks (R12 to R15).

## Tests

R1 to R11 by the named tests; R12 to R15 by `checks.md`.

## Rollback

`git revert` of the change's commit covers it all. A host that took the passage keeps it in its
guide, and one that said no keeps `guide_passage = false`, which the reverted plugin then warns
about as an unknown key until it is removed.
