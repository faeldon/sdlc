# Decisions

- [x] D1 (builder round 1, default): Count only the mends `causes` already counts (build and landing mends, not a reask's line) in `never_ran`'s roles, shapes and `unshaped`? Going ahead with that unless told otherwise. → settled by the approver: R12 and R1 read never-run mends from the `runs/mend-causes` lines, as `autonomy_counts()` does. The spec's R12 says `roles` come from those lines. `test_autonomy_counts_split_never_ran` pins the counts.
  - OPTION: counted mends only — matches `causes` and `roles`, so `mends` and `by_shape` cover the same stops; a reask's refused citations go uncounted
  - OPTION: every line in the file — no citation left out; `by_shape` then covers stops that `mends` doesn't
  - WHY: `autonomy_counts()` already says "a reask counts in neither", and R12 reads its never-run mends from those lines
  - REASON: spec
- [x] D2 (builder round 1, default): Write `by shape, over 0 citations: none` when every never-run mend is unshaped? Going ahead unless told otherwise. → settled by the approver: R13 gives the clause as `by shape, over <n> citations: …` and adds it whenever the window has a never-run mend, so an all-`unshaped` window reads `none`. `test_autonomy_text_names_never_ran` and `test_retro_autonomy_splits_never_ran` cover it.
  - OPTION: `none` — R13's clause shape holds, and the line still reads
  - OPTION: drop the shape clause when it is empty — shorter, but the line's shape depends on the data
  - WHY: R13 gives the clause's form and adds it whenever the window has a never-run mend
  - REASON: spec
- [x] D3 (builder round 1, finding): The judge reads a reply through `_placeholders()` but the evidence record is written through `_own_folder()` first. So a citation of the change's own folder by its bare number, `ls .sdlc/work/NNN/build`, is read as `work/<NNN>/…` while the record holds `work/NNN-slug/…`, and a citation of exactly what ran is refused as never ran. Reading the reply through `_own_folder()` first would fix it. It changes what the judge matches, so it is in `notes.md`, not this change. → decided: seen at landing
