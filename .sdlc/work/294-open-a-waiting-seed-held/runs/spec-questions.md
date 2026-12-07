
Resolved from the code:

- **Is a seed whose `After:` seeds are open changes refused today?** No. `next_up()` reads it as
  `ready` (`idea` rule), pinned by `test_a_seed_whose_after_seed_is_being_built_is_ready_but_not_yet_in_series`,
  and `seed` accepts it. -46 is `ready` now, with 293 open. What's missing is the wait on
  `depends_on:` and the no-spec hold. The refusal reported for -46 fits the time -45 was still a
  seed draft and no change had taken it. That case stays kept back (Outcome bullet 2), now with a
  reason (R6).
- **Does `/sdlc:intent <id>` read status's list?** No. It skims the register and checks nothing.
  R11 gives it `next_up.seeds`.
- **What does a Tier 2 seed do today when it waits?** It drafts its spec (S3), and `open-seed`
  writes it and moves it to `stage: design`. R9 and R10 make it hold at `plan` with no spec.
- **Does `status --json` cap its items?** No. Only the text view stops at `NEXT_SHOWN`.

Left for you:

1. **`/sdlc:intent <id>` on a waiting or taken seed.** Today it opens it without a word. The spec
   makes it name the reason and stop (R11), so both paths keep a waiting seed back alike. The other
   choice is to name the wait and carry on, which keeps today's freedom but lets a seed open ahead
   of its `After:` seed.
2. **The batch path (`groups`).** It still neither writes `After:` waits nor refuses a waiting
   seed. Leaving it alone keeps this change to the two paths the intent names; taking it in would
   add an `after_changes` field to each group and a refusal there.
3. **`draft the spec now` in the hold-only question.** It lets you build at once after all, at the
   cost of the spec run. Dropping it leaves the hold as the only answer that goes anywhere: the
   person would have to edit the intent's `depends_on:` to build now.
4. **R2, a dropped `After:` holder.** It makes the seed wait again rather than hold on a change
   that will never land. Without R2, the hold would release at once, and the seed would be built
   before its `After:` seed. That is a small behaviour change to `status` for a dropped change
   waiting on close.
5. **The board's seed card for a hold-only Tier 2 draft.** Between `start` and `open-seed` it reads
   `undrafted`, since no spec draft exists. It is left as is because the window lasts only one
   question. Making it read `waits` would mean `factory_records.seed_draft()` reading `shown`.
