DECISION: READY

**Why:** All five reviewers PASS in round 1, and the gate has two green attempts. R1–R14 each have a named test that would fail without them. The two `checks.md` sections cover R15 and R16. Every refusal comes before the first write. Design notes stay local. The config edit is checked by re-parsing it. The two real-GitHub runs the builder named add to the fake-`gh` and bare-remote tests. They don't replace any test the repo could run. No change to the new command's contract departs from the approved spec's *Contracts touched*.

**Open items:** None. The six findings (F1–F6) are all nits, weighed low and below the filing bar. F1 is the duplicate D1/D2 wording.

**Decisions to confirm:** D1 and D2 are `finding` lines. Neither is blocking, and neither is a default. The landing shows them and the person's yes records them as seen. There is no open default.

**What the person should see at the landing:**
- SHOWN: D1 and D2 are one builder finding worded twice. A merged move is finished by reusing the `terms` from the person's one yes, so no second question is asked. A retrospective or setup refresh finishes the same way.
- SHOWN: In pr mode the issues are filed before the pull request merges. If the pull request is closed unmerged, those issues stay on GitHub. Nothing reads them while the base branch says `file`, and the spec accepts this.
- SHOWN: Entry text becomes issue comments as it stands, so an `@login` in an older entry notifies that user when it is filed. `inbox-commit` already does this on issues, and the move only does it in bulk.
- SHOWN: setup's new `register *` rule is a wildcard, like `setup-commit`, `retro-commit` and `inbox-commit`. The key ties a run to what the check showed, and the skill's WAIT enforces the yes.

**PERSON** (named by the builder; the maintainer runs each):
- PERSON: Run one move with `/sdlc:setup register` against a private scratch GitHub repo. Check that the issues and the one commit come out as the preview says.
- PERSON: Do the same with `[git] land = "pr"`, and follow it through the merge to the finishing run.

**For the person at ship:**
- Look first at `scripts/sdlc.py` `cmd_register_move`, `_move_plan` and `_backend_edit`. These are the script's first write to `.sdlc/config.toml`.
- Next look at `closing.py` and `run_records.py`. They hold the pr-mode record branch and the widened `RECORD_BRANCH_RE`, which allows `sdlc-register-<hex7>` only.
- The new `register` command is a published interface. The approved spec's *Contracts touched* covers it, as it covers the `AGENTS.md` policy edit that names the move as the one commit that removes the register file.

- IMPACT: minor — a host can now move its register from the file to GitHub issues with `/sdlc:setup register`. Nothing a current host runs changes.

There is no `notes.md`, so no undone items need a disposition.
