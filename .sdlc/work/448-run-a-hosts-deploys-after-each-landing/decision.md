DECISION: ESCALATE

**Why:** Every requirement R1–R20 has code and a test, and the round-1 gate is green. All seven reviewers returned PASS. Two things still need a person. The batch-wide deploy trust gap in D3 contradicts the intent's "no deploy runs without the landing's yes naming it". The security reviewer's Medium finding, that a `pending` record can't tell "stopped before the deploy" from "died during it", is unfixed and sits in neither `notes.md` nor `findings.md`. The builder's person-only steps below are also still open.

**Open items:**
- security: Medium. `pending` conflates "stopped before the deploy" with "killed mid-deploy" (`scripts/closing.py` `_step_deploy`, `deploy_line()`). Its advice to rerun `/sdlc:close NNN` can't work once the worktree and branch are gone.
- security: Low. With `at is None`, `_deploy_plan()` fills the command from the change's own config and shows it as owed.
- code, test, docs, ux: nits only (F1, F2, F4–F6, F8, the UX card styling and `uv run` prefix). The one that matters is F1: if close dies between the `Close` commit and `_write_deploy_record`, the deploy is silently skipped.

**Decisions to confirm:**
- SETTLED: D1: The spec's R9 guards the merge ("checked again under `_main_lock()` before the merge"), and its Design says a rerun runs the deploy only while the entry is `pending`. Refusing a merged change's rerun would strand it without a `Close` commit.
- SETTLED: D2: The spec says only when the deploy runs, not what a skipping rerun reports. Reporting `ran: false` changes no behaviour, and the test reviewer notes it has no direct assertion (F5, below).
- D3 and D4 are findings in `decisions.md`, not defaults. D3 is raised as a look below. D4 is info only (no screenshot of the deploy card).

**Every other reason I escalate for:**
- ESCALATED: look: `scripts/closing.py: _close_preview()` / `plugins/factory/scripts/landing.py: base_deploy()` — D3. Close reads `land_deploy` from the base branch just before each change's merge. The landing's question, its `deploy` signal and autopilot's preview read it once, at `land-check` or `--begin`. An earlier change in a train can add or edit `land_deploy`, so a later close runs a command no question named. The batch can even approve itself as `by=auto`. This is the same trust model `close_cleanup` already has, but a deploy reaches outside the repo. The person should decide whether to accept it or to add the security reviewer's fix: compare each change's `land_deploy` at its tip with the base, and hold that change under autopilot.
- ESCALATED: look: `scripts/closing.py: _step_deploy()` — The security reviewer's Medium finding on `pending` vs. a killed mid-deploy is unfixed. A second run of a deploy that may have partly run is an effect outside the repo. The person should decide whether to add a `running` state.
- ESCALATED: look: scratch-host landing — This is the person-only check from the spec's Verification. In a scratch host with `land_deploy = "./deploy.sh {id}"`, where the script prints `SDLC-OWED: <a command>` and exits 3, land two changes with `/sdlc-factory:land`. Confirm four things:
  - The question names the deploy.
  - The train stops after the first close.
  - `status` and the board show the deploy.
  - The next close is refused until `sdlc.py deployed <NNN>`. Then land the second.

  I judge that no repo test is stood in for here. `tests/test_deploy.py` and `tests/test_train.py` cover each piece separately. Only the real end-to-end run is the person's.
- ESCALATED: look: `skills/close/SKILL.md` and `plugins/factory/scripts/landing.py: land_question()` — Read the two questions as worded, to judge that the deploy clause reads plainly. I judged this from the files only.

**For the person at ship:**
- Start with `scripts/closing.py`: `_step_deploy()`, `_deploy_plan()`, `_write_deploy_record()` and the R9 refusal in `_step_merge()`.
- Next, `landing.py: _deploy_stop()` and `land_question()`, then `autopilot.py: preview_question()`, `deploy_stop` and `autopilot_answer()`.
- Published interfaces:
  - The new `[commands] land_deploy` key, the `SDLC-OWED:` line contract, and `sdlc.py deployed`. All are named in the approved spec's Requirements (R1, R4, R10) and Contracts touched.
  - The `deploy` keys in close's report, `status --json` and the board's `/state.json`. These are covered by R2, R11 and R13.

**Impact:**
- IMPACT: minor — a host can newly set `[commands] land_deploy` to run its deploy after each landing. With the key unset, nothing changes.

**Undone items:**
- UNDONE: In the plugin's own repo, a close that hands off after its merge (`_handoff()`, "merged") runs the child under the parent's hold of `_main_lock()`, so the child's push, cleanup and now its deploy run while the lock is held, up to `DEPLOY_TIMEOUT`. That was already so for the push and the cleanup; a host's close never hands off. Letting the parent's hold go once the child has made its `Close` commit would need the child to say so. → seed: Let a handing-off close release the parent's `_main_lock()` once the child has made its `Close` commit
- UNDONE: pre-existing: scripts/closing.py:1330: `close_cleanup`/`close_cleanup_runs`, read per change from the base branch before that change's merge, can be set by an earlier change in the same train or autopilot run, and the later close then runs it with no question naming the new command. Any key a later close runs from the landed config has the same gap. → seed: Make a train's questions name host commands that an earlier change in the batch sets (close_cleanup, land_deploy)
- UNDONE: pre-existing: [context] docs/REFERENCE.md:978: *Needs you* is described without the deploy entries. I'm unsure it counts as stale, since REFERENCE.md:172 already covers them. Check whether the *Needs you* paragraph is meant to list every kind of entry. → nit: docs/REFERENCE.md: Check whether the Needs you paragraph should list the deploy entries {docs S low}
