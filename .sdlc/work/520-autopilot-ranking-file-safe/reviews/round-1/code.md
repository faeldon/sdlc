VERDICT: PASS

I found no Critical or Required problems. Tier 1 has no numbered requirements, so I checked the diff against the intent's Outcome and Constraints:

- **Ignored before it's written:** `preview()` calls the existing `factory._reports(main)` when `ranking["needed"]` or `bounds["seeds"]` is set. It writes only `.sdlc/reports/.gitignore`, never the ranking. A refused goal returns before the call. Three tests cover it: the only-write test (both cases), the `git status` test, and the existing writes-nothing pin for a preview that needs no ranking.
- **Bounds before the ranking:** `Bounds:`, the budgets, the guards and `own_line()` now come before the ranking block. The block is capped at 20 seeds plus a "more" line naming the file. By my count `shown` is at most 37 lines with three alternative goals.
- **What the yes approves:** the cap changes only the view. The hash, `ranking.lines`, the question wording and what `--begin` fixes still cover the whole ranking, and the 30-seed test checks this.
- **Contract:** the *Writes before a WAIT* entry in `AGENTS.md` now includes the `.gitignore` write. No new command, permission rule or dependency is needed.

## Notes

- D1 (the cap of 20) is an open default that's already in `decisions.md`, so I'm not raising it again. It meets the intent's aim that the bounds always fit.
- The 40-line figure counts lines of text. A very long `- seeds: …` line (30 ids) could still wrap on screen. I don't know whether the dialog counts wrapped rows; trying it in a real dialog would settle that. That line isn't new in this change.
- **Done well:** the change reuses `_reports()` instead of writing a second ignore file. The long-ranking test goes through `--begin` and also checks that exactly 20 seeds show no "more" line.
- **What I ran:** `git status`, `git diff`, greps and file reads. I ran no tests. The gate record for round 1 shows `./check.sh --round` passed (exit 0, tree unchanged).

- NIT: plugins/factory/skills/autopilot/SKILL.md:92: the Step 1 heading still says "(writes only the ranking)", but `--preview` can now also write `.sdlc/reports/.gitignore` {docs S low}
