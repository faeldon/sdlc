DECISION: ESCALATE

**Why:** Round 2 passed on every reviewer, and the round-2 gate (`./check.sh --round --remote`) is green. I found no open CHANGE, Critical or High finding. The one open default, D1, is marked `REASON: policy`. It raises the train's git-call bound in `tests/test_train.py`, so I may not settle it, and the diff touches sensitive paths, so it can't be a CONFIRM.

**Open items:** none. Both round-2 reviews I checked in detail, docs and UI, raised no CHANGE, and the others returned PASS with no CHANGE lines.

**Decisions to confirm:**
- ESCALATED: D1: Raising `TRAIN_GIT_BOUND` from 515 to 532 is a policy call about how tight the regression guard is. Only the person can choose between the exact count (532, no headroom) and the earlier 10% margin (585).
  - OPTION: 532 — the measured count exactly, so the next added git call shows at once; but no headroom.
  - OPTION: 585 (532 plus 10%) — keeps the margin earlier bounds had; a small regression could slip in unnoticed.
  - OPTION: keep 515 and cut further — holds the old bound, but costs more rework of the base-config reading.
  - WHY: the base branch sat exactly at 515, and the cuts described in `notes.md` (*The train's git bound*) brought this change from 563 to 532, so the builder chose the exact count.

**SHOWN:**
- SHOWN: `register_github.copy_only()` is now a context manager held by `board.state()`, so a board reading no longer leaves GitHub reads refused in later tests — it fixes a flake in the remote gate.
- SHOWN: Bug retirements on issues carry no `Sdlc-Retired:` trailer, so retro counts none — the spec left this open for the person.

**For the person at ship:**
- Look first at `scripts/register_github.py` and `scripts/closing.py`, then at `scripts/trackers/github.py` and `plugins/factory/scripts/autopilot.py`.
- Check the `[register] backend` config key and the issue-comment trust rule (only an owner, member or collaborator's comment is read). Approval for these is in the spec's *Contracts touched*, which I didn't re-read.

- IMPACT: minor — a host can newly keep its register on GitHub issues by setting `[register] backend`. A host that doesn't set it sees no change.

- UNDONE: R8's `_Run.once()` skips a `done` write and looks for a `sending` one on GitHub, but neither is what the rerun tests rest on: the fresh read in `plan()` already shows a landed holder or comment (so it is `skipped`), and the tracker's label, link and close calls compare first. With either skip broken, `test_a_stopped_filing_reruns_once` and `test_a_stopped_retirement_reruns_once` stay green; with the record's `resumed` read broken, both fail. A test whose listing lags a write (GitHub's search index does) would prove the two skips; or they could go, if the fresh read is judged enough. → seed: Prove or drop `_Run.once()`'s two skips with a lagging-listing test
- UNDONE: Bug retirements on issues carry no `Sdlc-Retired:` trailer (no commit), so retro counts none until 2026-12-24-20 reads issue history: the spec left this open for the person. → seed: Count bug retirements on issues in retro once it reads issue history
