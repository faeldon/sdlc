VERDICT: PASS

I found no Critical or Required issues. I read the diff and the tests. I did not run any tests myself. I relied on the gate record, `build/round-1.gate.md`, which shows `GATE: PASS` for `./check.sh --round --remote`.

## Notes
- **Correctness:**
  - `next_up()` now builds one `holds` map (id → what holds it). `taken_ids` is that map's key set, so the Seeds button's `startable` and each row's `taken_by` come from the same reading.
  - A nit taken in by an open change is covered both by its `Nits taken in:` line and by a `fixes:` line.
  - `_next_themes` copies each row before setting `taken_by`, so the shared `items` aren't mutated.
- **Not taken filter:** `shows(r, "free")` is `!r.taken_by`. Waiting seeds appear only under All, so they never count as free.
- **Held rows:** a taken row shows `held by <taken_by>` and no copy button.
- **Decision D1:** the filter opens as Not taken and is kept across polls and reopens. This is a `[default]` decision and nobody has answered it. I read it as consistent with the intent.
- **Tests:**
  - `test_a_taken_row_says_what_holds_it` pins `taken_by` for both ways a nit is taken, for a draft-held seed, and for free rows. It also checks that the free rows equal `startable`.
  - `test_the_drawer_opens_on_what_nothing_has_taken` checks that the button count equals the Not taken pill count, that taken rows are absent from Not taken, and that under All they show who holds them and have no copy button.
  - `test_the_filter_picked_holds_across_polls_and_reopens` covers the filter being kept.
- **Contract:** the board still builds its nodes with `h()` and `textContent`, and `status`'s printed text is unchanged.
- **Comments:** the added comments are short and point to 661.
- **Done well:** the change reuses `taken_ids` for both the button and the drawer, so there is no second definition of "taken".
