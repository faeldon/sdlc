DECISION: READY

**Why:** All seven round-1 reviewers returned `VERDICT: PASS`, and the gate record is `GATE: PASS` (`./check.sh`, exit 0). Each of R1–R9 has a test the reviewers say fails without it. The build matches the spec: the board makes one `next_up()` call, the seed-folder readers sit in `factory_records.py` under the factory's names, and the read-only and `/file` guarantees are pinned by extended tests. Nothing in the reviews suggests the spec was wrong.

**Open items:** none.
- Minor nits from the reviewers don't block:
  - code: a comment on `paintSeeds()` in `board.html`.
  - docs: a dangling line wrap in `docs/REFERENCE.md`.
  - ui/ux: an `h5` "waiting" label with no hint.
  - test: a loosened render-key regex, already covered by the exact-key test.
- `notes.md` and `decisions.md` don't exist, so there are no unticked items or open defaults.

**Decisions to confirm:** none.

**For the person at ship:**
- The two checks only a person can run are unrun, as the spec's Verification says. They are the live board with the count button opening the drawer, and the Tier 2 `/sdlc-factory:build` card with `seed --discard`.
- The behaviour reviewer didn't run the browser test, so it is unconfirmed here.
- The screenshots don't show the open register drawer. The ui and ux reviewers judged that view from the code alone, so check it in a live board.
- Look first at `scripts/board.py` (`register()`, `state()`), `scripts/factory_records.py` (`seed_draft()`, `seed_drafts()`) and the new `next_up()` fields in `scripts/sdlc.py`.
- No published interface needs the person's approval beyond what the spec's *Contracts touched* names. That section lists no new route, write or permission. The `status --json` items gain additive fields, and autopilot doesn't read them.
- Known limit, stated in the spec: a `--revise` or `--recheck` resumes the same session id, so the card reads `waits` over the old draft while it runs.

- IMPACT: minor — the board newly shows the register count with a seeds view, and seed drafts in progress as cards in Designing. Nothing existing changes, and `status`'s printed text is byte-identical.

**Undone items:** none, since `notes.md` has no unticked lines.
