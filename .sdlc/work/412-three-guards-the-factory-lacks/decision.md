DECISION: READY

**Why**
- All three guards are built and tested: the nit re-check at `open-seed`, the removed-direction stop, and the register stop in `verdicts`.
- All three round-1 reviewers returned PASS, and the gate record is green.
- Nothing in the reviews suggests the spec was wrong. Only nits remain, and no default is open.
- D1 is ticked as decided and applies to builder sessions, not the gate.

**Open items**
- None. The reviewers' NITs are about docstrings and docs:
  - A stale `_seed_nits()` mention in the `cmd_open_seed()` docstring, and an orphaned word in its rewrap (code reviewer).
  - The factory README's `open-seed` line doesn't say a nit is re-checked at the yes (docs reviewer).
  - The AGENTS.md `verdicts` paragraph doesn't say `run_state.py` now reads git for the register (docs reviewer).

**Decisions to confirm**
- None. D1 is ticked (`→ decided: seen`), and there are no open defaults.

**For the person at ship**
- Look first at `plugins/factory/scripts/run_state.py: register_problems()`, which compares the checkout against `merge-base <base> HEAD`. Then look at `session_edits()` and `person_rows()` in `factory.py`, and at `beyond_refusals()`, which `open-seed` and `start` now share.
- The ledger's person's-write rows gain an `id` key. Old readers ignore it, so `git revert` is safe.
- The change touches no published interface, so none needs prior approval.

- IMPACT: patch — the factory refuses three bad states earlier, and nothing a host or user calls or configures has changed.

**Each undone item's disposition**
- UNDONE: `open-seed` reads `sdlc.py nits` twice when the group holds a nit and the drafts also take one in beyond the group: once in `_group_closed()` and once in `beyond_refusals()`. One reading could serve both. → nit: plugins/factory/scripts/factory.py: read `sdlc.py nits` once in `open-seed` {factory S low}
- UNDONE: If the person removes a direction by hand in the same session it was told in, the stop reads it as the agent's: nothing records a write by hand. They clear it as they would any `runs/edited.md` stop. → dropped: a known limit the stop's own words cover. The person clears it like any `runs/edited.md` stop, and no write by hand is recorded to tell it apart.
