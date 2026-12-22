DECISION: READY

**Why**
R1–R13 each have code and a test that would fail without it, R15 has its `checks.md` section, and all seven round 2 reviews are `VERDICT: PASS`. Round 1's one CHANGE, an ignored file that could land unseen, is fixed; the security and behaviour reviewers confirmed it. What remains is minor. The round gate passed (`./check.sh --round`, round scope).

**Open items**
- None: no CHANGE is unresolved.

**Decisions to confirm**
- None: there is no blocking line or open default. D1 is a security finding for the person's information, and the landing shows it.

**What the person should see at the landing**
- SHOWN: the round 2 fix also changes what a landing commits: an untracked file the base ignores now stays in the worktree, at a first landing and at an amend, and is no longer refused as a stray — the spec said nothing that commits would change; `plan.md` explains the departure, and the round 2 reviews passed it.

**For the person at ship**
- Look first at `plugins/factory/scripts/landing.py`, which is `[review] sensitive`:
  - `_patch_item()` and `_amend_patch()`, for the ignored-file filter. Neither the landing question nor `land`'s output names a file it leaves behind.
  - `unbuilt_signals()`, for the running round's signal and the kept lines that now wait for a `done` round.
- `patch_kept()` now offers the lines of every stopped round that no `done` round has named.
- These published changes are all in the approved spec:
  - the running-round signal (R1) and the later clearing of kept lines (R3, *Contracts touched*);
  - the new signal on a put-back change's unreviewed patch (R5);
  - `status`'s Landing line (R7) and `PATCH_LIFECYCLE` (R9);
  - the land skill's Step 1 (R15).
- No screenshot shows a patching card, so the board's wording was checked by tests and code reading only.

- IMPACT: patch — a change being patched can no longer land as if it were done, and `status` says to wait; nobody has to do anything differently.

- UNDONE: `skills/status/SKILL.md` still says a put-back change's Landing line is always `→ /sdlc-factory:land NNN`; while a patch round runs it is now the wait for that round. Left out: the spec names the land skill's prose alone, and an edit there puts `/sdlc:status`'s paid cases in scope. → nit: skills/status/SKILL.md: the status skill should say a put-back change's Landing line is a wait while its patch round runs {docs S med}
