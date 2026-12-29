DECISION: READY

**Why:** All five reviewers' round-1 verdicts are `VERDICT: PASS`, with no open CHANGE. The four findings are nits about wrapping and wording, none of them blocking. Every requirement R1–R16 has a test or a `checks.md` check that was shown to fail when the code was broken. R4's ranking tests pass, apart from the two split points covered by D1. The builder's two person steps are looks at the live repo. The spec's R6 and R15 tests already cover the same numbers and output, so neither stands in for a test.

**Open items:** none.

**Decisions to confirm:**
- SETTLED: D1: R14 puts the new line first under `■ Next up`, so the two tests that find their lines by position needed a new split point. R4's real aim was an unchanged ranking, and every ranking assertion in those tests is untouched (build/round-1.md, spec R4 and R14).
- SETTLED: D2: it is the behaviour reviewer's note on D1, and it found nothing wrong with the edit (reviews/round-1/behaviour.md). It settles with D1 and carries no separate choice.

**What the person should see at the landing:**
- SHOWN: `status` hides the whole `■ Next up` section when every open entry is being built and no nit is open, so the new `Not started` line doesn't show then. It is carried as a seed in `notes.md`. — it is a gap in the very line this change adds.
- SHOWN: `status --all` words a draft-held waiting seed as `waits on <ids>`, while the board says `held by`. That is what R15 specifies (F2, minor). — the two surfaces word the same row differently.
- SHOWN: F1, F3 and F4 are minor docs nits about `docs/REFERENCE.md` (an over-long line near 1540, and a paragraph near 1570 that would read better after the next one). They are not filed or fixed.

**For the person at ship:**
- Look first at `_next_themes()` and `next_up()` in `scripts/sdlc.py`, then at `seedRow` and `shows` in `scripts/board.html`.
- No published interface is newly approved. `status --json`'s `next_up` gains `not_started` and `in_progress` next to its existing keys, as spec R5 and the intent's constraint set out. `startable` is kept.

- IMPACT: minor — `status --json` gains `next_up.not_started` and `in_progress`, and the board gains the Not started, In progress and All filters. The Seeds button now counts waiting seeds, and nothing is removed from `status --json`.

- UNDONE: `status` prints its `■ Next up` section only when there are ranked items, themes, finished milestones or warnings. If every open idea and bug is being built and no nit is open, it prints nothing, so the `Not started: 0 · In progress: N` line never shows, though the board's drawer still lists the held rows under In progress. A small follow-up could print the section whenever `in_progress` is non-zero. → seed: Print status's Next up section whenever seeds are in progress
- UNDONE: No register heading the parser reads (`ENTRY_RE`) can give an entry with no id. R2's test injects one through `inbox_entries` to pin the `rule != "nits"` filter in `_next_themes()`. If id-less entries are gone for good, the `r["id"] or r["title"]` fallbacks in `seed_command()` and `_next_themes()` could go too. → seed: Drop the id-less entry fallbacks in seed_command and _next_themes
