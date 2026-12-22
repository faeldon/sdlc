# Decisions

- [x] D1 (builder round 1, default): How many seeds does the ranking block show before the "… more" line? Going ahead with 20 unless told otherwise. → settled by the approver: the intent's Outcome asks for a fixed cap that shows a typical run whole while every bounds, budget and guard line stays within 40 lines. `preview()` with `RANKING_SHOWN = 20` gives at most 37 lines with three alternative goals, `test_a_long_ranking_never_hides_the_bounds` pins the cap and the line positions, and it changes only the view, not the hash or what `--begin` fixes.
  - OPTION: 20 — the whole of `shown` is at most 37 lines, so it fits the dialog's 40; a longer ranking's tail is read in the file
  - OPTION: 10 — a shorter dialog, matching the first-candidates list; an ordinary run of a dozen seeds would be cut
  - WHY: the intent left the number open, asking for one that shows a typical run whole while the bounds always fit
  - REASON: spec
