I resolved the one conflict in `docs/CONTRIBUTING.md`, the `skills/<name>/SKILL.md` row of the Layout table. I ran no tests, because the change is one line of prose and no test reads it.

**What I kept**
- **From 570:** the wording that a branch file is read "only when its branch applies". This covers two cases: when the script says so, and "on the person's word (idea's `grill.md`, once the grilling it offers is taken)". `skills/idea/grill.md` exists, so the row describes it correctly.
- **From the earlier changes (568, 571, 573):** setup's side file is `drafts.md` alone, "unless `readiness` says `complete`". Those changes didn't touch this row.

**What I dropped**
- 570's side of the conflict also said "and its `tune.md`, with the argument `tune`". 570's own diff doesn't add that phrase; it only added the `grill.md` clause. `skills/setup/` has no `tune.md` (only `drafts.md`, `pull-request.md` and `SKILL.md`). I left the phrase out so the row doesn't name a file that doesn't exist. Nothing in 570's spec is left short by this.

No conflict markers remain.

I noticed nothing else to flag.

## Evidence

```
$ grep -c -E '^(<<<<<<<|=======|>>>>>>>)' docs/CONTRIBUTING.md
```
This printed 0, so no markers are left. It exits 1 because there were no matches.

```
$ ls skills/idea skills/setup
```
This listing shows `grill.md` under `idea` and no `tune.md` under `setup`.
