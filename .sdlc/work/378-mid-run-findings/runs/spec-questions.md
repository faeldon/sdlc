
Resolved:
- **Where a direction written mid-session comes from (intent Q1).** It goes through a script command, `tell`, which leaves a person's-write row in the records ledger. `session_edits()` accepts a ledger change that chains through those rows from the session's own `before`. An agent's `Edit` before or after a `tell` breaks the chain and still stops the change. An inbox can't work with parallel reviewers. "Append-only direction lines" is what an agent could forge. Re-vouching the whole text would launder an earlier agent edit. The remaining gap: an agent deliberately running `tell` with the marker unset. That is stated as a guard against accidents, like autopilot's marker.
- **A finding's shape and who raises it (intent Q2).** Its own `- FINDING:` line, from any reply `raised_decisions()` reads (builder, reviewers, behaviour check, arbiter), filed as ledger kind `finding`. The supervisor reports it at once, `needs_of()` shows it, it stops nothing, autopilot holds on it, and the person clears it with `tell --to D<n>` at build or `decide` at test.
- **Does the amendment add or edit, and what do reviewers read (intent Q3).** It adds one requirement and never edits one. Reviewers read `spec.md` as it stands, so the next round checks it.
- **Board edits.** None: the need reaches the card through `needs_of()` and `card_reading()`.

Nits:
- Taken: 2026-12-14-28 (`docs/REFERENCE.md`, which this change edits) as R18.
- Taken: 2026-12-10-14 (`tests/test_factory_agent.py`, where R4's test goes) as R19.
- Left, because this design doesn't edit their paths:
  - 2026-12-08-34 (`scripts/board.py`)
  - 2026-12-08-36 (`tests/test_factory.py`: R4 adds one small `child_env` test there; say if you want this nit taken in alongside it)
  - 2026-12-13-3 (`tests/test_land.py`)
  - 2026-12-13-9 (`tests/conftest.py`)
  - 2026-12-13-18 (`tests/test_gate_queue.py`)
  - 2026-12-14-29 and 2026-12-14-30 (`tests/test_machine.py`)

Left for you:
- **A second fixed edit of an approved spec.** `amend` beside `move` changes what AGENTS.md says only `move` does. Yes keeps the outcome as the intent wrote it. No means a scope direction stays a blocking decision, then a restart with a respecified spec.
- **Should an open finding block the landing?** As drafted, it puts the card in Needs you, holds autopilot, and is cleared by `decide`, but `/sdlc-factory:land` and ship don't refuse it, which keeps `landing.py` (sensitive) out of this change. Making land refuse it would add a `landing.py` edit and a land-check signal.
- **Should `decisions` rewriting the ledger while a parallel reviewer of the same change runs** (an existing risk, not this change's) be traced the same way? As drafted, no: only `tell` writes person's-write rows.
- **Names.** `tell`, `amend`, `- FINDING:` and `add a requirement:` are proposals; any rename is a text change only.
