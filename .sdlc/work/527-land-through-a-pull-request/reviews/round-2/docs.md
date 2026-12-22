VERDICT: PASS

## Notes

Both round 1 changes are done:
- **`Landing` lines:** `docs/REFERENCE.md` now gives the exception for a change with a pull request, and points to *Landing through a pull request*.
- **Deploy record:** `docs/REFERENCE.md` (the deploy paragraphs) and `AGENTS.md` now say the record is written by the close that finds the pull request merged, and that this run pushes nothing.

I found nothing the rework made false in the four named docs.

The three round 1 nits are still true. They are repeated word for word below, so their line numbers are the old ones. The current lines are 1628, 2817 (with the other mention at 400) and 368.

- NIT: docs/REFERENCE.md:1611: "`/sdlc:close` renders it a last time … before it removes the folder" doesn't hold through a pull request: the folder leaves in the proposed `Close` commit, and the archive runs after the merge {docs S low}
- NIT: docs/REFERENCE.md:2800: "Lead time runs … to the close" could say that it ends at the proposal for a change landed through a pull request, which is only said at line 385 {docs S low}
- NIT: docs/REFERENCE.md:364: "Close asks again only when…" names a re-ship and a changed deploy or cleanup, but `--unrecorded` and a drop also always ask {docs S low}

**Done well:** The new text on `--approved` and on work merged without matches `_agreed()`, `_covered()` and `_unmerged()`. The status wording in `docs/REFERENCE.md` matches what `proposal_said()` prints, including the case where auto-merge is off. `docs/CONTRIBUTING.md` lists the new sixth lifecycle table with its reader and test.

**What I read:**
- My round 1 review, `decisions.md` and the round 2 build report. I did not re-read `intent.md`, `spec.md` or `plan.md` this round.
- The diffs of `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`, read by diff and targeted section rather than end to end.
- `skills/close/SKILL.md`, `skills/close/pull-request.md` and the `skills/status/SKILL.md` diff.
- The pull request paths in `scripts/closing.py`, `proposal_said()` and `_close_line()` in `scripts/sdlc.py`, and parts of the `scripts/trackers/github.py` diff.

I ran only `ls`, `git status`, `git diff`, `grep`, `sed` and `cat`.
