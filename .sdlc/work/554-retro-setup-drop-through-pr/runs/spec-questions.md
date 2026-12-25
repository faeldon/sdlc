
**What this revision changed**

- The edited intent and the spec now agree on a drop, so that disagreement is gone. The design didn't need to change.
- One addition: R22's test now also fails if a rerun posts to the issue twice, from the intent's rule that a rerun records nothing twice.

**Resolved**

- **Does a drop need a pull request?** No, as you decided and the intent now says.
- **One branch per kind or per run?** Per run, so teammates' branches never collide.
- **Should a waiting retrospective block a second one on the same machine?** Yes, as a release does. Closing its pull request frees it, and its text is kept.
- **How does the next window treat a teammate's open one?** It ignores it until it merges, but `retro-commit --check` lists it, so you can choose to wait.

**Left for you**

1. **Will you add drops to 2026-12-24-20?** Its text still covers only register events (filed, retired, fixed, escaped), so as written it wouldn't count PR-mode drops.
2. **Do you approve the three `AGENTS.md` contract changes?** They are the wider forced push, `setup-commit` pushing its own branch, and a PR-mode drop with no `Drop` commit.
3. **Should the spec's heading follow the intent's new title?** It still has the old one, because I was told to keep the scaffold's heading as it is.

**What a drop without a pull request costs**

- **Its measured numbers are recorded nowhere.** Time, tokens and stops go on the `Drop` commit today. 2026-12-24-20 could count these drops and their reasons, but not their cost.
- **Its code stays only in the clone that dropped it.** The folder and the reason are on the issue for everyone.
- **Other clones can't tell it was dropped.** There, `vet` says a `reworks:` line naming it names no change, and `status` lists its branch if it was ever pushed, until somebody deletes it.

**Where the spec still differs from the intent**

- **"Each has a record in the git common dir".** That Outcome line now follows the drop's, so it reads as covering a drop too. I took it to mean the retrospective and setup only: a drop finishes in one run, and its issue and ref are its record.
- **The window's start.** The intent makes the merged commit the boundary. Taken alone, that would skip every change that landed while the retrospective waited, so R18 adds a line saying how far it counted.
- **`pr-check`'s warning.** The intent says it warns about these three today. It doesn't name them: it only lists commits the remote lacks, whatever they are. R27 just keeps it that way.
- **A repo's first setup still commits locally**, because the key is read from a config the base branch doesn't have yet. On a protected base, that first commit still needs pushing by hand.

**Worth knowing at review:** `.sdlc/REVIEW.md`'s dropped-branch rule names the `Drop` commit, so a reviewer may flag a PR-mode drop for having none. *Contracts touched* gives the answer.

**Design notes:** the notes haven't changed and still give all three commands a pull request. The intent wins, so I took that for the retrospective and setup and not for a drop. Their register plans (issues as the register, the dropped per-developer branch, the switch from solo) belong to other seeds, so none was taken here. The notes name no images or files. No nits were offered or named.
