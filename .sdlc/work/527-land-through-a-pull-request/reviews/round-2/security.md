VERDICT: PASS

## Notes

Both changes I asked for in round 1 are done, and I found no new Critical or High finding.

**Kept changes, checked**
- **Lost commits: done.** `_unmerged()` compares the branch with the commit close last pushed. It refuses in `--check`, before the run's first write, and again right before the branch moves, `--unrecorded` included. It lists the commits and gives commands that keep them. Comparing with `pushed` rather than the record's `commit` is right, because a stopped refresh moves `commit` past what merged.
- **Uncovered commands: done.** `_finish()` runs only commands that match the key passed in `--approved` or the record's `approved`. With neither, it refuses any deploy or cleanup. Waiting and refreshing record nothing new without a matching key, and the key survives the handoff to the merged script. The fetch-in-between case is tested for both the deploy and the cleanup.

**Medium and Low**
- NIT: scripts/closing.py:3024: when a dropped change turns out to have merged, the refusal says to run `git reset --keep <the proposed commit>`; if the change was shipped again before the drop, that also discards the newer commits, and the next close removes the branch, so no ref holds them (reproduced); name the drop commit's parent instead, so `_unmerged()` still sees them {robustness S med}
- NIT: scripts/closing.py:1816: `--unrecorded` after a refresh that stopped between its rebase and its record, then a squash, fails at `delete branch` with the worktree already gone, and a rerun finds no worktree, so the branch and the record stay (reproduced; nothing is lost); the `update-ref` expects the record's `commit`, so use the tip read at `verify` as the old value {robustness S med}
- NIT: scripts/closing.py:2532: the intent's prose goes into the PR body as written, so "fixes #12" there closes that issue on merge, which `owns()` guards against only for the change's own number; the builder's `notes.md` has this open {robustness M med}

The first of these is Medium, not High. It needs a second ship, then a drop, then a merge of the older version, and a person running the printed command. The message was already there in round 1, so the rework didn't cause it.

**Last round's nits, both done**
- Auto-merge now sends `expectedHeadOid` with the commit close pushed.
- A drop reads the pull request again when it finds none open to withdraw, and refuses if it merged.

**Done well**
- The preview now names the files the change itself deletes from the main checkout, ahead of the pull request's text, so a long body can't cut them off.
- The board shows the pull request link only for an `https://` URL, and builds it as a node, never as HTML.
- `gh` and `git` still get their arguments as lists with no shell. The one forced push still names its exact lease.

**What I checked and ran**
- I read the spec, decisions, round 1 review and round 2 build report.
- I read the pull-request half of `closing.py`, the diffs of `sdlc.py`, `github.py`, `run_records.py`, `board.py`, `board.html` and the close skill, and `pull-request.md`. I read only parts of the tests and docs.
- The gate record is `GATE: PASS` (`./check.sh --round`, exit 0). I didn't rerun it.
- I ran the tests for the kept changes in `tests/test_pull_request.py` by name: 19 passed.
- I ran three throwaway probes on the change's own fixtures, from a temporary directory I then removed. They gave the first two nits above. `git status` is the same before and after.
- Nothing here was exercised against GitHub itself. The spec leaves that to the person's trial.
