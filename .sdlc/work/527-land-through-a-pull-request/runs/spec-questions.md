
**To confirm before you approve**

1. **Where the `Close` commit sits.** The intent says close makes it "on the change's own branch". I put it on the branch that is pushed and leave your local branch at the change's commit. The PR is the same either way. Putting it on the local branch too would make `status`, drop, ship and the archive lose the change while it waits, and each would need its own fix.
2. **One yes covers later runs.** The intent says the person answers close once. So a later `/sdlc:close NNN` doesn't ask again unless the deploy or cleanup command changed, the merge had the wrong shape, or it's a drop. The alternative is to ask on every run, which is simpler but adds a stop to each change.
3. **A first run also rebases.** The intent describes this only for an open PR. I applied it to the first run too, so a teammate's merge doesn't force you to ship again. The rebased code isn't gated again locally; the PR's checks cover it.
4. **Wait for 523.** R27 uses its tables, which haven't landed. The intent's `depends_on:` is empty, so add 523 there or hold the build.

**Open questions resolved**

- **How do status and the board read the PR's state?** From a record in the git common dir that close writes, as the deploy record works.
- **What about a merge with the wrong shape?** Close refuses to call it landed and explains. `close NNN --unrecorded` then finishes the tidying. The flag is new: without it, nothing would ever clear that state.
- **What if auto-merge is refused?** The PR stays open. Close reports GitHub's reason and says to merge by rebase on GitHub. Close can't tell that a check will never pass, so it only reports the checks' state.
- **Do the states fit 523's tables?** Yes, as one more table in the same shape. 523's stage table also needs one new row, for dropping a shipped change.
- **How is the real trial written?** As eight steps in Verification, marked as yours.

**Problems found in the code that shaped the design**

- `gh pr merge --auto` merges immediately when nothing blocks the PR, which would break "the plugin never merges". The spec uses GitHub's own mutation instead. I know this behaviour but didn't check it here; step 7 of the trial does.
- GitHub can merge a PR cleanly onto a base that moved. The merged tree then differs from the branch's, so the intent's plain "trees are equal" test would refuse a good landing. R18 compares against a replay instead, which needs git 2.40.
- `drop` refuses shipped changes today, so offering `/sdlc:drop` for a closed PR needed a change to it.
- The notes' trailer name, `Sdlc-Landed-Via`, wouldn't be read back, because the parser takes letters only. It is `Sdlc-LandedVia`.
- Two teammates can give different entries the same register id on the same day. R11 renumbers on the `Close` commit.

**A limit you should know about**

On a protected `main`, any local commit there (an idea, a bug, a drop) blocks the next PR landing from that clone until the housekeeping phase exists. The notes accept this. I added a way to set such commits aside on a branch, but those entries then leave the register for a while. You may want that phase to follow soon after this one.

**Design notes**

Every decision in the notes is a requirement, a rejected alternative or listed as out of scope, with the changes named above. The notes and the intent disagree nowhere else that I found. The notes name no image or file I couldn't read.

**Nits**

None were offered or named in the intent, so none are taken in.
