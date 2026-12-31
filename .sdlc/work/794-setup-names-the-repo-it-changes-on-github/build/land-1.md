I resolved the one conflict in `docs/CONTRIBUTING.md`, in the tracker interface's list of what the repo-settings reading returns. No conflict markers are left.

- **From 794:** the settings dict now reads `{rebase, squash, merge, auto_merge, delete_branch, repo, signed_in, why}`. I kept 794's sentence saying `repo` is the `owner/name` whose settings these are, read in the same call, with the `(794)` pointer.
- **From 795's side (HEAD):** I kept the `open_proposals` bullet whole, since it is the newer text on the base side. It covers forks, the optional `fork`, `author`, `bot`, `draft`, `review_required` and `auto_method` keys, and the two callers. 794's diff left that bullet as it was, so the older "fork's left out" wording of the 794 side is dropped.

The two changes edited different parts of this passage, so nothing else needed combining. I added no new behaviour.

I noticed nothing else to flag.

## Evidence

- `grep -n` for conflict markers showed one block, at lines 679–703.
- After a small Python edit that replaced that block, `grep -c '^<<<<<<<\|^>>>>>>>'` returned 0.
- I read the merged lines 676–698 and checked them by eye.
- I ran no tests because the change is documentation only.
- I did not read the two changes' specs or diffs with `git show`. I worked from the conflict text alone.
