# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

## Built

R15's `by_panel` reads each window change's records through `run_records.pipeline_counts()`, as
`_pipeline()` already does for the same changes, so a retrospective now reads them twice. Fine for
a window's few dozen changes; left as it is rather than threading one reading through both.

- [x] `scripts/retro.py`: read each closed change's `pipeline_counts()` once per retrospective → nit: 2026-12-26-12
  and hand it to both `_pipeline()` and the escape rate's `by_panel`, instead of reading it in
  each.
- [x] `tests/test_run_records.py`: the `skipped_reviews()` cases are shapes the builder → seed: 2026-12-26-13
  invented, since no real `- SKIP REVIEW:` reply exists yet; once the first light runs have
  them, add a few from a change folder's `build/` (round 1's code nit).

- [x] Built in patch round 1, as the person answered D8: `_base_panel()` reads `reviewers` and
  `[light]` from the base branch, warning when this checkout's differ. pre-existing: plugins/factory/scripts/factory.py:1066: `[light]` and the top-level `reviewers` are read from the change's own `.sdlc/factory.toml`. `[models]`, `[mode]`, `[ui]` and others are read from the base branch, with a warning when the checkout differs. So a change can already narrow its own review panel at either depth (for example `reviewers = ["code"]`), against the rule that a change can't lighten its own review. It belongs in its own change: read `reviewers` and `[light]` from the base branch the way the other tables are.
