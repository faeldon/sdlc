
**Resolved**

- **Does `checkout` work in local mode?** Yes. The branch itself shows whether it was proposed, so the `[git] land` key isn't read (R21).
- **Which skill offers it?** `/sdlc:status`, with an `■ On the remote` line that gives the command. There is no new skill. The line reads local refs only, so a branch shows after a `git fetch`; `checkout` itself asks the remote.
- **What does the new worktree's `.sdlc/last-id` hold?** The branch's own copy, not the higher of the two. Writing the higher one would leave the worktree dirty, and close refuses that. It is raised to the change's own number only when it is missing or lower (R19).

**Where the spec departs from the intent**

- **The local branch doesn't track the remote's.** With an upstream set, close's final `git branch -d` would refuse after GitHub's rebase merge, and a `git pull` would delete the change's folder. This rests on git's documented behaviour; I ran nothing.
- **"No folder" isn't always a refusal.** The remote tip of every change in review is its `Close` commit, which has no folder. `checkout` steps back one commit and refuses only if the folder is missing there too.
- **"Writing nothing" allows one fetch.** Checking the folder needs the branch fetched, so a refusal can leave new objects and a moved remote-tracking ref, and nothing else.

**For you to decide**

1. **May `checkout` write the proposal record?** Today only close writes it. Without this, close on the second machine refuses every change in review, so a no means rethinking the design. Approving the spec approves it.
2. **Should close propose a change whose branch was pushed by hand?** I read "a close that proposes" as refreshing the pull request that already exists.
   - **Leave it (as drafted):** with `land = "pr"`, close still refuses such a branch until someone deletes it from the remote, as it does now.
   - **Allow it:** close would accept the branch when the local one already holds all its commits. That loosens a safety rule for every change, so I'd make it a separate change.

No nits were offered and there were no design notes, so neither was taken in.
