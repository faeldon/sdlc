DECISION: READY

**Why:** All five round-1 reviews pass with no Critical or High finding and no requested change, and the round gate (`./check.sh --round`) is green. Each outcome in the intent has a test the builder saw fail with its part of the change broken, and the behaviour reviewer ran preview, ranking and `--begin` end to end with 30 seeds. The code in `preview()` matches the intent's Approach and Constraints, and `shown` comes to at most 37 lines.

**Open items**
- None: no reviewer raised a CHANGE. The three nits are already dispositioned in `findings.md`.

**Decisions to confirm**
- SETTLED: D1: the intent's Outcome asks for a fixed cap that shows a typical run whole while every bounds, budget and guard line stays within 40 lines. `preview()` with `RANKING_SHOWN = 20` gives at most 37 lines with three alternative goals, `test_a_long_ranking_never_hides_the_bounds` pins the cap and the line positions, and it changes only the view, not the hash or what `--begin` fixes.

**What the person should see at the landing**
- SHOWN: the 40-line fit is counted in lines of text, and the long `seeds:`, budget and guard lines can wrap in a narrow dialog — they sit above the ranking, but nobody checked whether the dialog's cut counts wrapped rows.

**For the person at ship**
- Look first at `preview()` in `plugins/factory/scripts/autopilot.py`, a sensitive path. It has the new conditional `factory._reports(main)` call and the reordered `shown`, with `ranking_block()` applying the cap.
- The published interface touched is the *Writes before a WAIT* contract: `--preview` may now write `.sdlc/reports/.gitignore`. You approved it in `intent.md`, under *Affected* (Contracts), *Constraints* and *Approach*, and `AGENTS.md` now says so.
- `findings.md` F2 (the security reviewer's nit) is recorded, not fixed: the "… more" line doesn't say how many of the cut seeds were judged in scope by the supervisor rather than named by you.
- The change has no `notes.md`, so there are no undone items to dispose of.

- IMPACT: patch — autopilot's preview now leaves the ranking file ignored and shows the bounds ahead of a capped ranking; nobody has to do anything differently.
