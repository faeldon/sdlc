DECISION: ESCALATE

**Why:** The build matches the spec, round 2 is all `VERDICT: PASS`, and the gate record is green. Two nits set aside as minor can each leave a later release run stopped, and neither is in `notes.md`. I confirmed both by reading the code, not by running them, and you need to decide whether to accept, file or fix them.

**Open items:** No CHANGE is unresolved. The two round 1 changes from the test reviewer are both made.

**Decisions to confirm:** None. There is no `decisions.md` and no open default.

**Looks**
- ESCALATED: look: `scripts/closing.py: _leave_proposal()`, the commit kept when the branch can't be read (F5, test reviewer) — If the record's `pushed` and `commit` differ, the ref keeps `pushed` although the remote may hold `commit`. The next proposal then refuses release's own commit, which falls short of R9 in that case. It isn't in `notes.md`, so choose: accept it, file it, or send it back.
  - RISK: low: it needs an unrecorded remake and an unreadable remote together; the next proposal stops and names a command to run by hand, and nothing is overwritten.
- ESCALATED: look: `scripts/sdlc.py: _after_bump()`, the `ls-files --others -z` listing (F2, security reviewer) — `_git()` doesn't catch `UnicodeDecodeError`, so one non-UTF-8 file name, even an ignored one, would crash a release through a pull request after its version files are edited. A rerun would then meet uncommitted tracked changes. It isn't in `notes.md`, and the fix is small.
  - RISK: low: it needs a non-UTF-8 name (possible on Linux) in a repo with `after_bump`; the person would have to restore the edited files by hand.

**What you should see at the landing**
- SHOWN: the kept ref `refs/sdlc/proposed/sdlc-release` is local to one clone — if the branch is left, a release proposed from another clone still stops on it, as the spec accepts.

**For the person at ship**
- Look first at `_release_leftover()`, `_leave_proposal()` and `_drop_release_branch()` in `scripts/closing.py`. This is the new remote deletion, leased on the exact commit and run only after a yes that named it, with `git.push` naming release.
- You already approved these in the spec's *Contracts touched*:
  - the edit to AGENTS.md's *Only the named steps push*;
  - the new clause in the release skill's WAIT;
  - the kept ref now outliving a release.
- The scratch GitHub check the builder named is still yours to run. It adds to the bare-remote and fake-`gh` tests and doesn't replace any of them.
- Two docs nits were set aside as minor:
  - F6: `docs/REFERENCE.md` near line 2074 reads as if the next proposal replaces the commit even when someone else pushed on top. It actually stops.
  - F7: the same section doesn't say that a failed proposal now removes a new file `after_bump` staged.

**Release impact**
- IMPACT: patch — a release after a closed pull request no longer leaves a branch that stops the next one, and nobody has to do anything differently.

**Undone items**
- UNDONE: A proposal that replaces a leftover commit, killed between moving `refs/sdlc/proposed/sdlc-release` to its new commit and writing the record (`_make_release()` in `scripts/closing.py`), loses what said the leftover was release's own: the next run refuses it as a commit release didn't push, with the command that removes it. Nothing is lost or overwritten. Writing the record before moving the ref would close it, but a rerun that finds its commit already made would then have to set the ref too. → seed: Keep a leftover commit known as release's own when a proposal is killed before its record is written
