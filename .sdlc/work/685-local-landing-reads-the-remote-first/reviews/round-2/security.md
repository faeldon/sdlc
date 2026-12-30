I've checked both items from round 1 and found nothing new at High or above, so I'm passing it.

VERDICT: PASS

## Notes

**This round's rework.** Round 1 kept one change and handed the builder one nit. Both were made.

- **The missing `behind` (docs, docs/REFERENCE.md:~357):** done. The paragraph's state list now reads `current`, `ahead`, `behind` under `--check` alone, `pulled` in the run alone, `diverged`, `left`, `unreadable` or `absent`. That matches spec R2 and what the close and release skills branch on.
- **The nit at scripts/closing.py:2594:** done. `landing_pull()` now takes the tip only from the `ls-remote` line whose ref is exactly `refs/heads/<base>` (`w[1:] == [f"refs/heads/{trunk}"]`).
  - A remote can't plant a branch such as `refs/heads/a/refs/heads/main` to have its commit read as the base's tip.
  - An empty line splits to `[]` and is skipped without an index error.
  - When no line names the base exactly, the state is `absent`, as before.
  - The new test `tests/test_base_pull.py::test_the_landing_reads_the_base_branch_by_its_full_name` builds exactly that remote and asserts `current` with the real tip. The builder's record shows it failed before the fix (`'behind' == 'current'`).

**Trust boundary looked at again.** The remote's `ls-remote` output is now parsed more strictly, and none of the round-1 points changed:
- No new subprocess or network path.
- The remote name is still checked by `remote get-url` before `ls-remote` sees it.
- `--check` still returns before `pull_base()`, so it writes nothing.
- Nothing is forced.

**Already true before this change, not raised again as a CHANGE.** Round 1 filed `_remote_tip()` and `_base_line()` for taking the first line of a tail-matched `ls-remote`. This round left them alone, and they aren't part of this change.

**Carried from round 1 (Medium, not blocking, not reworked).** On a local close, the deploy and cleanup commands named in `close --check`'s question come from the base's config before the pull. The run reads them after the pull, so a commit pushed to the remote's base in between could change those commands under a yes given for the old ones. Round 1's notes give a fix: refuse when the commands change across the pull, or have `--check` read them at the remote's tip. It's worth a follow-up, and it's still not High, since anyone who can push to the base can already run code through ship's gate.

**What I checked and ran.**
- Read the round-2 build record, `decisions.md` (D1–D3 are still open defaults; I raise nothing against them) and round 2's gate record (`GATE: PASS`, `./check.sh --round --remote`, Scope: round).
- Read the REFERENCE.md diff, `landing_pull()` in full as it now stands, and the new test.
- Ran nothing beyond reading files and `git diff`.
