DECISION: READY

**Why:** Every round-2 review is `VERDICT: PASS`. The one change kept from round 1, the empty-state wording under Not taken, was made and is pinned by a test. The round gate (`./check.sh --round --remote`) passed. What is left is documentation-wording nits, which `findings.md` records as minor, and two limits written in `notes.md`.

## Open items
- None. The docs reviewer's wording nits (F2–F4 in `findings.md`) are minor and below the filing bar.

## Decisions to confirm
- SETTLED: D1: The intent's Outcome has the drawer open on Not taken and keep the picked filter "as today". Its Approach makes Not taken the default. Round 2's builder report confirms that code was built and left alone. The open question is answered by the spec, and the choice is local to the board's UI.

## What the person should see at the landing
- SHOWN: The Not taken pill's count is the Seeds button's `startable`, read from `next_up()`'s `taken_ids`. It is not a second count. The change also adds a `taken_by` field to the rows in `next_up()`'s `all`, so a held row says what holds it and shows no copy button.
- SHOWN: When every open seed is held, Not taken says "nothing free to start: All shows what holds each open seed". An empty register still says "no open seeds".

## For the person at ship
- Start with `scripts/board.html` (`SEED_FILTERS`, `seedsView()`, `seedRow()`), then `next_up()` in `scripts/sdlc.py` and `register()` in `scripts/board.py`.
- The change touches no published interface beyond the board's page. `status --all`'s text is unchanged. `docs/REFERENCE.md` was updated for the drawer.

- IMPACT: patch — the board's seeds drawer is clearer: it opens on the seeds nothing has taken, and a held seed says what holds it. Nothing anyone must do differently.

## Each undone item's disposition
- UNDONE: The drawer's Next up box (`register()`'s `next`, `next_up()`'s `items[0]`) can still name a ready idea or bug a seed draft holds: `items` leaves out only taken nits (the `nits` rule), not a draft's ideas. Out of this change's scope; a later one could skip taken ids in `items` too. → seed: Next up box skips seeds a draft holds
- UNDONE: `startable` counts a register entry with no id, which no row of `all` lists (`_next_themes()` keeps only rows with an id), so on a register holding such an entry the button and Not taken could differ by it. Legacy only; ids are given to every entry today. → dropped: legacy only, since every entry gets an id today, so no later run would stop on it.
