VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:1100: it says `Landing` lists each shipped or dropped change waiting on close on a `→ /sdlc:close NNN` line (or `→ /sdlc-factory:land NNN`). A shipped change with a recorded pull request now prints `→ <what it waits on>  <url>` instead (`_close_line()`), often `waiting on review` with no command. Add that exception after the `/sdlc-factory:land` one, pointing to *Landing through a pull request*.
- CHANGE: [context] docs/REFERENCE.md:171: it says the deploy record is `deploying` "from the `Close` commit, written under the same lock". Through a pull request, the `Close` commit is made when the change is proposed, and the record is written only after the merge, by a later close's `record landing` step (`_step_record_landing()`). Say so here, and at line 160 say that "after the push (or the nudge)" means after GitHub's merge there, since that run pushes nothing. AGENTS.md:175-176 ("from the `Close` commit, under the same lock") needs the same qualification.

## Notes

- NIT: docs/REFERENCE.md:1611: "`/sdlc:close` renders it a last time … before it removes the folder" doesn't hold through a pull request: the folder leaves in the proposed `Close` commit, and the archive runs after the merge {docs S low}
- NIT: docs/REFERENCE.md:2800: "Lead time runs … to the close" could say that it ends at the proposal for a change landed through a pull request, which is only said at line 385 {docs S low}
- NIT: docs/REFERENCE.md:364: "Close asks again only when…" names a re-ship and a changed deploy or cleanup, but `--unrecorded` and a drop also always ask {docs S low}

**Done well:** The new REFERENCE section gives the flow, the lease, what GitHub must keep, the switch checklist and the limits in one place. The prerequisite list matches what `cmd_pr_check()` checks. CONTRIBUTING's four new tracker methods match `trackers/github.py`'s shapes, including `signed_in`. The AGENTS.md push rule now describes both pushes.

**What I read:** `intent.md` in part, and `spec.md`, `plan.md` and `decisions.md`. I read the diffs of the four named docs, `docs/PROCESS.md`, `docs/FEATURES.md`, `guide/process.md`, the factory README, the close, drop, land and autopilot skills, and the new `pull-request.md`. I read parts of the code diffs for `sdlc.py`, `retro.py`, `board.py`, `board.html`, `metrics.py`, the GitHub tracker and `landing.py`/`autopilot.py`, and `cmd_pr_check()` and the finishing steps in `closing.py`. I read the four named docs by targeted section and search, not end to end. I ran only `git diff`, `git status`, `grep`, `sed`, `cat` and `ls`.
