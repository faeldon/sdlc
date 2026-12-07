DECISION: READY

**Why**
All five changes kept from round 1 were made, all five round 2 reviewers passed, and the round 2 gate (`./check.sh`) is green. By the reviewers' account R1–R14 are built and tested. What is left is minor, with one narrow gap in the R4 fix that you should know about; the diff and `plan.md` both show the exception that causes it.

**Open items**
No CHANGE is unresolved. These are non-blocking notes from the last round:
- **Gap in the R4 fix** (code nit; security Medium; also noted by behaviour): if a hand edit deletes only other replies' lines from `runs/unrecorded`, the remaining reply's next recorded run vouches the note again, and the deleted stop is lost. R4's wording ("never read as no failed write") doesn't hold in that case.
- **Untested guard** (test): no case deletes one line of a two-line note and then records a third reply, so loosening `bool(old) and not lines` would still pass.
- **Symlink mode** (test, round 1 and 2): the `120000` case covers only our side.
- **Grep wording** (security): "grep (ugrep)" still names ugrep. This is the wording R13 specifies.
- **Stale docs** (docs): `run_state.py:13` and `factory.py:3556` don't name `runs/unrecorded`, and `agents/approver.md:140` doesn't mention the 256-path cap.

**Decisions to confirm**
None. The change has no `decisions.md`.

**For the person at ship**
- **Look first at `plugins/factory/scripts/evidence.py`, `_note_unrecorded()` (lines 196–224).** The `(bool(old) and not lines)` exception is the gap above. Reaching it takes at least two failed record writes and an edit outside a builder or resolver session, since `WATCHED` stops those.
- **Then `plugins/factory/scripts/landing.py`**, a sensitive path: the fix's vouched untracked list, `_replay()`'s symlink refusal and the single `git status` read.
- **Contracts the spec's *Contracts touched* names:** `build/land-<k>.untracked` and `runs/unrecorded` join the records ledger, and `runs/unrecorded` joins `WATCHED`. The spec lists the `WATCHED` addition (R6) under *Left for the person* as going a step past the intent.
- **Changes already in flight:** an older, unvouched copy of either file will stop or be refused until it is removed. The spec says this too, and it is worth a line in the release notes.
- **Live check after landing:** the wrapped `- RECOVER:` line on a real train is still yours to confirm.

**Release impact**
- IMPACT: patch — fixes and hardening in the factory's landing, with no new command or config key and nothing a user has to do differently in normal use

**Undone items**
- UNDONE: pre-existing: [context] AGENTS.md:369: the list of state files `verdicts` reads ("reads no state file but …") leaves out `runs/unrecorded`. `run_state.py` already read it through `evidence_problems()` before this change. → seed: AGENTS.md's list of state files `verdicts` reads leaves out runs/unrecorded
