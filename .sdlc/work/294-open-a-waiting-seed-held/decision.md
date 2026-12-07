DECISION: READY

**Why**
All eleven requirements are built, and each has the test the spec names. The round 2 gate is green, and the code, test, docs and behaviour reviewers all passed after the five changes kept from round 1 were made. The two paid manual steps don't stand in for any test the repo could run.

**Open items**
- None. No CHANGE is unresolved, there is no `notes.md`, and the remaining nits are marked minor in `findings.md`.

**Decisions to confirm**
- SETTLED: D1: the code answers it, and the line's premise is wrong for real runs. `status` and the board pass `next_up()` only `analyze()`'s `open` list, which leaves out dropped changes. A seed held only by a dropped change therefore reads `ready`, not `building`, as the behaviour check saw in both rounds. Seeds that come after it wait, as R2 requires, and `test_open_seed_says_why_a_seed_is_no_longer_open` covers that path. Nothing about the seed's own placement differs from before this change.

**For the person at ship**
- **Look first:** `next_up()` and `_standings()` in `scripts/sdlc.py`, then `cmd_seed_start()` and `_shown_refusals()` in `plugins/factory/scripts/factory.py`.
- **Published interfaces, built as the spec describes them:**
  - `status --json` gains `next_up.seeds` (R1, R4, and *Contracts touched*).
  - `factory.py seed` gains `depends_on` (R5).
  - The hold-only question and its four answers are new (R9, and *Contracts touched*).
- **A change in behaviour:** `/sdlc:intent <id>` now stops on a seed that is `waiting` or `building` (R11).
- **Refusal wording:** `not_open()` lists only the `After:` seeds still in the register. R6's "by title once it has left the register" reads as if departed ones were listed too, but the spec's Design says a departed seed is no wait.
- **Board quirk (docs nit):** a hold-only seed waiting for your yes shows as "a Tier 2 has no spec draft yet".
- **Your two manual steps:** run `sdlc.py run-cases` for `build` and `intent` (paid), and do one real `/sdlc-factory:build <id>` on a seed whose `After:` seed is an open change.

- IMPACT: minor — a seed that follows an open change can now be opened and held on it, and `status --json` reports each seed's standing.
