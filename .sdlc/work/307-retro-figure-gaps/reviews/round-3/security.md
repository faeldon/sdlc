VERDICT: PASS

No Critical or High findings in this round's rework.

## Notes

**Trust boundaries the rework touches.** There are four places where outside data comes in, and none of them can be used to do harm:

- **`spec_hash:` in a branch's `intent.md`.** This value is written by the change's own author and read at close and in the retrospective (`hand_spec_counts()`, scripts/sdlc.py:2498). It must match `OBJECT_ID_RE` (40 or 64 lowercase hex characters, anchored at both ends) before git sees it. So it can't be read as a git option or a revision expression, and it reaches git as an argument list with no shell.
  - A hostile value could name some other blob in the repo, which `cat-file blob` would read as the "draft".
  - That text only feeds `metrics.spec_line()`, which writes counts and requirement ids (`drift`, `drift_reqs`, `drift_ids=R<n>,…`) and never the blob's text. So nothing can leak through the `Sdlc-Spec` trailer.
  - The worst a lying author can do is skew their own change's drift figure. That is tampering with a self-reported metric, not with anything protected.
- **`mark-spec` (scripts/sdlc.py:2533).**
  - It refuses to run on the base branch, from another change's checkout, on anything but Tier 2, at a stage that is already over, and on a spec that is missing or still the scaffold.
  - The path given to `hash-object` is built from the branch name, which has to match `DIR_RE` and `names_change()`, and comes after `--`.
  - It writes to `intent.md` with `newline="\n"`, changing only the frontmatter line.
  - The only other write is an unreferenced blob, which stays local.
- **Autopilot's notes log (`runs/autopilot.md`) in factory_records.py.** It is parsed with an anchored regex into a dictionary of counts (`stood`, `overturned`, `unread`). This module stays pure: no subprocess, no import of sdlc.py.
- **closing.py `_spec_trailer`.** The new `with_hand_spec()` call runs inside the existing `try`, so a failure only drops the line (`spec=failed`) and never fails the close.

**Searches I ran on the diff.** I found no new `subprocess`, `shell=True`, `_sh(`, `eval` or `exec`, and nothing that deletes files. The only git calls added are the four read-only ones in `hand_spec_counts()` and the two in `mark-spec`. No secrets or new dependencies appear anywhere in the diff.

**Gate.** `build/round-3.gate.md` shows `./check.sh` passed (exit 0, tree unchanged). I didn't run the gate myself.

**Round 2 nit.** `mark-spec` still hashes `spec.md` without checking whether it's a symlink, so the nit stands:

- NIT: scripts/sdlc.py:2575: `git hash-object -w` follows a `spec.md` that is a symlink, so it stores the target's content as a local, unreferenced blob. It's harmless, since the blob is never pushed and its text never leaves the counts, but `mark-spec` could refuse a symlinked `spec.md` {robustness S low}

**What's done well.** The object id is checked before it reaches git. The draft text never leaves the drift counts. If git has pruned the blob, close reports no known drift instead of reporting zero drift.
