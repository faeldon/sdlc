I resolved the one conflict in `docs/CONTRIBUTING.md`, the `skills/<name>/SKILL.md` row of the *Layout* table. I ran no tests. This is a one-line doc merge, and I didn't read the specs or diffs, only the conflicted lines.

**What each side had:**
- **561 (HEAD):** setup's branch files are `drafts.md`, unless `readiness` says `complete`, and `tune.md`, with the argument `tune`.
- **570:** it reworded the sentence to say a branch file is read when its branch applies. The script can say so, or the person can, as with idea's `grill.md` once the grilling it offers is taken.

**What I kept:** I kept 570's wording and put 561's `tune.md` clause inside the "when the script says so" list. The merged row names both `tune.md` and `grill.md`. No conflict marker is left.

I noticed nothing else to flag.

## Evidence

```
! git grep -n '^<<<<<<<\|^>>>>>>>' -- docs/CONTRIBUTING.md
```
