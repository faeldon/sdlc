# 419-a-reviewer-that-could-not-run-is-asked-again — entries

## [2026-12-17-15] [idea] Watch runs/unrun for deletion like runs/unrecorded

Left undone by 419-a-reviewer-that-could-not-run-is-asked-again, carried forward when it landed: `runs/unrun` isn't in `WATCHED`: a builder or resolver session that deletes it would let an unrun reply's verdict read, where `runs/unrecorded` is guarded against that edit. A builder only runs after the unrun stop is mended, so the window is narrow; adding it is one entry in `WATCHED` and the landing's own-records list, left out as beyond the spec.
See .sdlc/work/419-a-reviewer-that-could-not-run-is-asked-again/notes.md in its commit.
Raised 2026-12-17.

## [2026-12-17-16] [idea] Show an unrun reviewer reply as unrun in the board and status round counts

Left undone by 419-a-reviewer-that-could-not-run-is-asked-again, carried forward when it landed: The board's and `status`'s round counts (`factory_records.card_reading()`) still show an unrun PASS as PASS until it is mended (the spec's out-of-scope line).
See .sdlc/work/419-a-reviewer-that-could-not-run-is-asked-again/notes.md in its commit.
Raised 2026-12-17.

## [2026-12-17-17] [nit] a `runs/unrun` deleted after the ledger vouched for it reads as no note; read it as `UNRUN_FORGED` as an edit is

Raised by the security review of 419-a-reviewer-that-could-not-run-is-asked-again, round 1: plugins/factory/scripts/factory.py:2482: a `runs/unrun` deleted after the ledger vouched for it reads as no note; read it as `UNRUN_FORGED` as an edit is

Theme: robustness
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: med
Raised by: 419-a-reviewer-that-could-not-run-is-asked-again (contract)
