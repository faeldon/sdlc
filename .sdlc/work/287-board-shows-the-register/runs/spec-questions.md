
**Resolved from the code:**
- **What counts as "open seeds" for the header.** It's the sum of `next_up()`'s theme counts:
  ready and waiting ideas and bugs no open change builds, plus every open nit. These are exactly
  the rows the view lists, so the count and the view can't disagree (R1, R3).
- **"The one `status` recommends next".** It's `next_up()`'s first item, the top of `status`'s
  *Ready to build*, or of *Needs a decision* when nothing is ready. It may be a theme's nits line
  with no id, so the view also names it at the top.
- **Waiting seeds and a command.** `factory.py seed` refuses an id missing from `status`'s items,
  and a waiting seed is never in them. So a waiting seed is listed with its `After:` titles and no
  command.
- **How to tell a running spec-writer from a waiting draft.** Use `factory_records.specifying()`'s
  rule (the newest session id has no costs row), bounded by `AGENT_TIMEOUT`, so a dead session
  doesn't read as running.
- **When the card goes.** When `opened` appears, which `open-seed` writes as soon as `new` makes
  the change. This is before the folder is removed, so the seed card and the change card never
  show together.
- **The fields the intent lists but `next_up()`'s rows lacked.** Severity, priority and `After:`
  are added to the rows; `status`'s printed output is unchanged.

**Left for you:**
- **Seed card in the Designing column, or a band of its own?** The spec chooses Designing: no new
  layout, and it's where a change whose spec is under way already sits. A band above the columns,
  like autopilot's, would keep the columns for changes only, but it needs its own layout and
  page tests, and it would compete with the autopilot band for the top of the page.
- **Seeds view in the drawer, or replacing the columns?** The spec reuses the existing drawer: it
  slides over the columns, and its focus trap, Escape and phone-width behaviour are already
  tested. Replacing the columns would give the list the full width, but it needs a view toggle and
  a way back, and hides Needs you while open.
- **The resumed spec-writer limit.** During a `--revise` or `--recheck`, the card reads "waits"
  over the old draft. You can accept this for now, or take a follow-up in which
  `factory.py agent --task spec` writes a marker that core reads through a pinned copy. That
  follow-up would touch the factory.
