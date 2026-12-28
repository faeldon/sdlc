# Notes

- [x] The drawer's Next up box (`register()`'s `next`, `next_up()`'s `items[0]`) can still name a → seed: 2026-12-28-36
  ready idea or bug a seed draft holds: `items` leaves out only taken nits (the `nits` rule), not a
  draft's ideas. Out of this change's scope; a later one could skip taken ids in `items` too.
- [x] `startable` counts a register entry with no id, which no row of `all` lists (`_next_themes()` → dropped: legacy only, since every entry gets an id today, so no later run would stop on it.
  keeps only rows with an id), so on a register holding such an entry the button and Not taken
  could differ by it. Legacy only; ids are given to every entry today.
