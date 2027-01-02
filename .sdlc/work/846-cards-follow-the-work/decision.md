DECISION: READY

**Why:** Every requirement is built. Round 2 is all `VERDICT: PASS`, and the gate passed. Round 1's one important finding (F1, an unreadable register hiding every seed draft) is fixed, with a test shown to fail without the fix. The open findings are minor nits the factory filed below its bar. `notes.md` does not exist, so nothing is left undone.

**Open items**
- F3/F6 (code): `status`'s ready list reads `patch` only for a put-back change. The reviewer wasn't sure the mismatch with the board can happen. It is minor.
- F4 (code): a non-opened folder with empty `ids` is now passed over when `drafts` is given. It is minor.
- F5/F8 (docs): the `next_up.drafts` sentence in REFERENCE.md runs past the wrap width. It is minor.
- F7 (test): `unread` is inferred from the "can't be read:" text prefix, and only the `OSError` case pins it. It is minor.

**Decisions to confirm**
- R1 is ticked, the person's own answer, and the build follows it. In-flight landings stay under Landing.
- D4 is a `finding` line, so it is information only.
- SETTLED: D2: The spec's R8 names exactly one new state, `fixed`, with a words-only row. `board.html`'s icon set has no label that says "fixed", and the reviewers (ui, ux) passed round 2 with it as built. Nothing is mislabelled, and no scope, policy or cost is decided.
- CONFIRM: D1: The build keeps today's `→ /sdlc-factory:land NNN` line in `status` for a put-back change whose landing is in flight, because R6 says "Landing, as today" and R7 names no other line. The board's next step is checked not to be the bare landing command. This wording is a small policy choice, so the person's yes at the landing is enough.
- CONFIRM: D3: The build keeps today's refusal rule in `_other_folders()` for a seed folder `open-seed` has already opened, even with `drafts` given. R12 says the `drafts` rule covers a folder whose lead has gone and doesn't say how to treat an opened folder. The build keeps the stricter rule. This is a refusal-policy choice, so the person's yes at the landing is enough.

**What the person should see at the landing**
- SHOWN: `status` still prints `→ /sdlc-factory:land NNN` for a change a train is landing (D1). The board words it as a wait.
- SHOWN: REFERENCE.md's *The board* no longer says Ready is "nothing committed". It now names the `Fixed in patch round 1 · land it` state and how retired and taken seeds read in a seed draft.
- SHOWN: `PATCH-ROUNDS:` is a new line in `runs/land-step.md`, and `status --json`'s `next_up` gains `drafts`. Both are additive, and older readers skip them.
- UNCHECKED: The round-2 gate's output tail was not kept in the record (it reads only "its output went to the session that ran the check"), and the builder says it didn't save the first run's pytest counts. The round's gate is the builder's earlier green `check` run on the same code. That passing run is the one named in the build report.

**For the person at ship**
- Start with `scripts/sdlc.py`: `land_fix()`, `needs_of()`, `column()`, `next_up()`, and the reordered ready-list reading in `cli_status()`.
- Then look at `run_records.seed_drafts()`, `scripts/board.html`'s gone-seed line, and `plugins/factory/scripts/factory.py`: `_record_land()` and `_other_folders()`.
- No published interface needs the person's approval beyond what the spec's *Contracts touched* names.

- IMPACT: patch — The board and `status` place a change correctly after a stopped landing and a patch round, and a retired seed's draft leaves the board. Nothing anyone holding the previous release has to do changes.
