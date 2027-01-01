VERDICT: PASS

## Notes

- **checks.md, "The records docs say the reuse rule":** I expect it to pass. It is a set of `grep -qz` lines that look for the reuse-rule wording in `docs/REFERENCE.md`, `docs/FEATURES.md` and `docs/CONTRIBUTING.md`. I did run its `sh` block once by mistake, when I should only have read it. It is greps only and exited 0, so it wrote nothing. The landing still runs it through `accept`.
- **Gate:** `build/round-1.gate.md` records PASS for `./check.sh --round --remote`, `Scope: round`. I did not rerun the gate or the suite.
- **Not run:** `/sdlc:retro` and `/sdlc:survey`. Their failure figures (R11) are covered by the new tests in the gate's record, not by anything I ran. The host-repo, no-factory query (R5) I did not run as a separate scratch repo. The queries below ran on this repo's own history, which is also hand-built changes.

## Evidence

I ran the worktree's uncommitted `scripts/sdlc.py` against a `--no-hardlinks` clone of the repo in a temp directory. The shared git directory therefore never got the records file.

- **First query:** `records 'select stage, count(*), sum(stops) from stage group by stage'` printed the stage rows in 1.55 s. The stages included `design` 55/149, `intent` 595/961, `ship` 592/1066 and `test` 8/0. The file's `stage` table has 1727 rows.
- **Second query:** the same query took 0.17 s and returned the same rows. A third query with nothing changed also printed `"rebuilt": false`.
- **Tables:** the output lists `stage` 1727, `review` 697, `finding` 3005 and `fixed_bug` 245, alongside the five tables 811 shipped. `--schema` prints 9 `CREATE TABLE` statements.
- **Join query:** the R5 join of `finding` to `fixed_bug` on `introducer` returned rows, for example `035-honest-review-findings`, `important`, `fixed`. The bug column was null where no bug was matched.
- **Invalidation:** I first committed on a side branch, not the base branch, and it correctly stayed `"rebuilt": false`. After `git commit --allow-empty` on `main`, the next query printed `"rebuilt": true`, and the one after printed `"rebuilt": false`.

This matches what the spec's Verification section describes.
