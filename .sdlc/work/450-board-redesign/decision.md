DECISION: READY

**Why:** Every round-1 reviewer returned PASS. Nothing is open above a nit. The round gate was green and the full gate passed (6886 tests). The 15 browser tests ran in Chromium and passed, and the `## Board docs` check passes now and fails against the base's docs. R1–R16 each map to a named test or check, and the two nits left are minor. The two steps the builder left for the person, the visual look and the 449 `board.html` carry-over, are not tests the repo could run, so neither stands in for one.

**Open items:**
- F2, test: the Copy assertion accepts either `Copied` or `Copy failed`, so no test forces a rejected `writeText`. It is recorded as a nit.
- F1, code: `inColumn` in `render()` duplicates the column filter. It is minor.
- F3 and F4, docs: two `docs/REFERENCE.md` paragraphs are hard to scan. Both are minor.
- ui, dark theme and the drawers: the UI reviewer saw no dark theme or drawers, which is the person's look.
- ui, focus outlines: `.card:focus-visible` and `.switch:focus-visible` show focus only as a border-colour change.

**Decisions to confirm:**
- CONFIRM: D1: the footer clock reads `run 2h 14m`, not the spec's literal bare `dur(run.elapsed)`. A label on a duration is cosmetic, no test pins the bare form, and a yes at the landing is enough to accept the wording.
- SETTLED: D2: R8 says the collapsed pill is "the first of these the card has" (needs, live step, first badge, in that order). A card with none of them gets an empty line, as `notes.md` and the build report record.
- SETTLED: D3: R8 doesn't move the gate-ran text. It stays in the top row after the badges, as before, so the gate badge never claims more than the gate ran.

**For the person at ship:**
- Serve `tests/fixtures/board/serve.sh` and look at it in light and dark, collapsed and expanded, at desktop and phone width. Check the seeds drawer's three filters and Copy, and the change drawer's folded rounds. Then record what it showed in `notes.md`.
- Check the card CSS in `scripts/board.html` (the collapsed pill, `.card-wrap`, `:focus-visible`), since only the builder's screenshots exercised it.
- Check that the `cpu` reading goes in `machineLine()`. Whichever of 448, 449 and 450 lands second carries the other's `board.html` lines over.
- No published interface needs the person's approval. `status --json`, `column()` and `needs_of()` are untouched, and the board still writes nothing and binds `127.0.0.1`. The spec's *Contracts touched* names the new `/state.json` fields (`run`, `file_notes`) and the nit rows' `group`, which are reads only.

- IMPACT: minor — the board gains an attention band, a Machine strip, collapsible cards, a theme switch, a run clock, and a seeds drawer with filters and Copy. Nothing anyone must do differently.

**Undone items:** `notes.md` has no unticked `- [ ]` lines, so there are none to dispose of.
