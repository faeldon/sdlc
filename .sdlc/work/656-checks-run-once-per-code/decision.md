DECISION: READY

**Why:** All three reviewers returned `VERDICT: PASS` in round 1, and each Outcome item has a test the builder showed can fail. The full gate is green with no edit after it. The three nits are minor and already dispositioned in `findings.md`. There is no `decisions.md`, no `notes.md`, and no open Critical or High finding.

**Open items:** None. The three nits are code review's comment on `build=None` and docs review's two wording notes. Each is marked minor in `findings.md`.

**Decisions to confirm:** None. There are no ledger lines.

- SHOWN: `cmd_open_seed()` has no separate "remove the vouch after the loop" step, unlike the Approach. The file is never moved when the vouch fails, so nothing needs undoing. The behaviour check found no gap. — it is a small departure from the written Approach.
- SHOWN: The builder ran the full gate twice. The first run used the main checkout's `factory.py`, which lacks this change. The second run is the green one. — it explains why two runs appear in the evidence.
- SHOWN: Five existing tests that ran a check twice on unchanged code now edit `README.md` between the runs. They had assumed a rerun, which this change stops. — it changes what those tests assume.

**For the person at ship:**
- Look first at `_passed_already()` and `_check_stale()` in `plugins/factory/scripts/factory.py`, then at the `cmd_open_seed()` reordering.
- The change touches no published interface that needed approval. `builder.md`, the factory README and `docs/REFERENCE.md` were updated to match the new freshness rule.

- IMPACT: patch — a factory builder's `check` now skips code that already passed, and a note edit no longer voids a green check. Nothing anyone holding the previous release must do changes.

There are no unticked `- [ ]` items in `notes.md` (the file doesn't exist), so no `- UNDONE:` lines.
