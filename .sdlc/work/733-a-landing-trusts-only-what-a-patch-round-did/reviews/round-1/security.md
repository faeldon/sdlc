I've finished reading the change and its helpers. I found nothing Critical or High, so this is a pass.

VERDICT: PASS

- FINDING: The intent's constraint "Whatever can't be told apart is refused or reviewed again, never let through" still has one gap, and the Approach chose it. `_patch_wrote()` (`landing.py`) counts a round that stopped or was set aside as having written every path its own ask record doesn't list. Say a person drops a private file after that round stops and before the next round opens. The next round's ask lists the file and the stopped round's ask doesn't, so the landing commits it as the stopped round's work. This is the leak O2 names, made smaller rather than closed. Only the person can decide whether the narrower window is enough, or whether a stopped round should also leave a snapshot of what it wrote.

## Notes

**Trust boundaries the change touches.** There are three: what the worktree holds (untracked files from the builder, a person or anything else), the records the ledger vouches for, and the commit at `HEAD`.

- **Tampering with the records.** Every record the new logic reads is vouched before use:
  - `_patch_strays()` reads ask records through `factory.patch_asks()` and done rounds through `done_patches()`.
  - `_patch_wrote()` reads a round's snapshot only after `factory.vouched()` passes.
  - `_amended_in_head()` checks the vouch before it reads git.
  - A builder can't add a path to an ask record or a snapshot to get a stray accepted without the record's hash breaking.
- **Spoofing a review.** A person's round now goes through `review_build()` and `record_review_build()`, which tie each reply to the build it read and to its own hash. A builder that rewrites a reply, or edits code after one, can no longer have it count as `REVIEWED: yes`. This removes the review gap the intent describes.
- **The `.amended` check.** `_amended_in_head()` runs `git cat-file blob <REBASE_HEAD|HEAD>:<rel>` as an argv list, with no shell. The path is built from the folder, not from anything untrusted, so nothing can be injected. When git fails, the round counts as not amended, which is the safe direction: the next landing tries the amend again, and `_amend_patch()` adds its paragraph only once. A record forged into a commit still needs a vouched record on disk with the same text.
- **Destructive operations.** The change adds no delete, overwrite, push or publish. Strays are refused by name and left in place, as before.

**Medium.** The stopped-round gap in the FINDING above. One fix within this design: have `patch-verdicts --record` write a vouched snapshot on `stop` and `aside` too, so `_patch_wrote()` can read a snapshot for every round, not only done ones.

**Low.** A file a person adds after a round opens and before it ends still reads as that round's own work. You can't tell it apart from the builder's files without more records. This was already true before the change, and the change doesn't touch it.

**What is done well.**
- Every new path that can't decide fails closed: an unreadable `HEAD` counts as not amended, and a path no record vouches for is refused.
- The refusal wording is unchanged.
- `_stage()` still uses literal pathspecs.

**What I checked.**
- The diffs of `landing.py`, `patch_round.py`, `factory.py` and the factory README.
- The helpers they call: `factory._git_call`, `_rebasing`, `patch_asks`, `patch_state`, `done_patches` and `landing.patch_snapshot`.
- The intent, the build report and the gate record: a round-scope PASS of `./check.sh --round --remote`, attempt 1, exit 0.

I didn't run the gate or any tests.
