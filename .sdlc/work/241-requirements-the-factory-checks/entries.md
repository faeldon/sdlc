# 241-requirements-the-factory-checks — entries

## [2026-12-04-5] [idea] Stop a run when an agent edits decisions.md or spec.md

Left undone by 241-requirements-the-factory-checks, carried forward when it landed: pre-existing: plugins/factory/scripts/factory.py:1107: the run never checks the builder's own edits under `.sdlc/work/` (`decisions.md`, `spec.md`), so a builder could write a person's `→ decided:` answer itself. Snapshotting the hashes of `decisions.md` and `spec.md` before each agent run, and treating an agent's change to either as a stop, would close it.
See .sdlc/work/241-requirements-the-factory-checks/notes.md in its commit.
Raised 2026-12-04.

## [2026-12-04-6] [nit] `requirement_items()`'s docstring says an item ends at a heading, but the loop stops only at a blank line or a new item, so a `#` line with no blank line before it is read as part of the item

Raised by the security review of 241-requirements-the-factory-checks, round 1: plugins/factory/scripts/factory.py:1986: `requirement_items()`'s docstring says an item ends at a heading, but the loop stops only at a blank line or a new item, so a `#` line with no blank line before it is read as part of the item

Theme: robustness
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: med
Raised by: 241-requirements-the-factory-checks (contract)
