VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:2074: "the next one through a pull request replaces the commit release left there" follows a list that includes "somebody else pushed to the branch". In that case the next proposal stops instead, as the bullet below and R11 say. Adding "with nothing pushed on top of it" would fix it. {docs S low}
- NIT: docs/REFERENCE.md:2078: nothing here says that a failed proposal now removes a new file `after_bump` staged, so the rerun makes it again. Only `skills/release/pull-request.md` says so. A clause after "A file only your disk has" would cover it. The line at 1926, "a new untracked file it makes is listed", still holds. {docs S low}

**Both test changes kept last round are in the diff.** I checked them by reading the tests, not by running them:
- `test_a_commit_somebody_pushed_is_never_deleted` now asserts that the ref still names release's own commit, that the next proposal is refused with "never overwrites", and that the teammate's commit stays on the branch.
- `test_the_ref_keeps_the_commit_that_is_on_the_branch` is new and covers the case where the branch is at `commit` and `pushed` is older.

**The rework made no doc false.** It changes which commits the leftover refusal lists, so that release's own commits and the base branch's are left out. REFERENCE.md's "A commit on `sdlc-release` that release didn't push is listed and never overwritten" matches that.

**Done well:** REFERENCE.md names each reason the branch stays and says the kept ref works in this clone only. The `closing.py` docstrings describe both the new deletion and the kept ref.

**What I read:**
- The change's `intent.md`, `spec.md`, `build/round-2.md`, `reviews/round-1/docs.md` and `verified.md`.
- The diff of `AGENTS.md`, `docs/REFERENCE.md`, `scripts/`, `skills/release/` and `tests/test_release_pull_request.py`.
- `docs/REFERENCE.md` lines around 2055–2095.

I did not reopen `plan.md`, `README.md` or `docs/CONTRIBUTING.md` this round, since round 1 passed them and the rework gives no reason to.

I ran only `ls`, `cat`, `sed`, `git status` and `git diff`, with no tests and no gate. My first diff command exited 75 because the machine's slots stayed short, and it succeeded on the retry.
