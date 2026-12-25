# Decisions

- [x] R1 (person, revise): In PR mode, a drop needs no pull request: drop R21–R23. Close records the drop on its closed issue alone (not planned, with its reason), keeps the branch's tip under `refs/sdlc/dropped/<NNN-slug>`, then removes the worktree and branch. The retrospective counts PR-mode drops once 2026-12-24-20 reads issue events. `.sdlc/REVIEW.md`'s dropped-branch rule stays as it is.
- [x] R2 (person, revise): the intent was edited: the title, a Problem line, the Outcome and Adds or removes now say the retrospective and setup go through a pull request, and a drop in PR mode records on its issue with its tip kept under refs/sdlc/dropped/<NNN-slug>, with no commit.
- [x] D1 (builder round 1, blocking): Free the machine's memory so this build can be tested? Recommend restarting the Mac, then resuming this build. → decided: wait and resume later
  - OPTION: restart the Mac, then resume — clears `fseventsd`'s memory; interrupts every other build and session on the machine
  - OPTION: wait and resume later — interrupts nothing; `fseventsd` was still growing, so commands may be refused again
  - WHY: the last reading shows 41.0 GB wanted on a 34.4 GB machine, and `fseventsd` is the largest process outside the factory
- [x] D2 (builder round 1, finding): This round has no test evidence. Don't treat it as ready for review, even if the gate passes, because the broken-run proofs are also missing. → decided: seen at landing
- [x] D3 (builder round 1, finding): commands are still refused at times when the machine's slots run short. Three calls in this session each waited five minutes and exited 75, so the next round may be slowed again. D1, "wait and resume later", still stands, and I'm not raising it again. → decided: seen at landing
- [x] D4 (builder round 1, finding): `.sdlc/work/554-retro-setup-drop-through-pr/` is untracked on this branch; `HEAD` is `Close 550…`. The gate counted it under `Untracked: 4`, and the landing's commit must take it in. → decided: seen at landing
- [x] D5 (builder round 2, finding): the change folder `.sdlc/work/554-retro-setup-drop-through-pr/` is untracked on the branch (HEAD is `c94c4dee`, Close 550). The landing needs it staged with the change. → decided: seen at landing
