DECISION: ESCALATE

**Why:** All five round-1 reviews are `VERDICT: PASS`, with no Critical or High findings open, and the gate record passes. The build departs from the intent's Approach in one place, how a resumed `stale` stops. The ledger tags D3's version of that call as scope, so I can't settle D3. The diff also touches `landing.py`, `closing.py` and `tests/remote_gate.py`, which are sensitive paths.

**Open items:** none. The four nits (F1–F4) are all `minor`, below the factory's filing bar, and none asks for a change.

**Decisions to confirm:**
- SETTLED: D1: `_pr_first()`'s docstring and R16 say a stop is never written on a change that is `proposing`, and `stop()` writes nothing while `_close_stopped()` amends the branch under close's proposal record. The refusal names `/sdlc:close NNN`, and the code review (`reviews/round-1/code.md`) agreed.
- ESCALATED: D3: it is the same call as D1, but the ledger tags it scope. The build departs from the intent's Approach, which names `_close_stopped()`, and the choice decides whether a stop leaves a `runs/land-step.md` record. Only the person can settle that, and the answer should cover D1 as well.
  - OPTION: `stop()` (the default) — writes nothing in the worktree, so it respects R16, but leaves no `land-step.md` record of why.
  - OPTION: `_close_stopped()` — leaves a record, but moves the branch under close's proposal record and writes into a change already handed to close.
  - WHY: a stop that writes into a change already handed to close breaks R16, and the refusal text carries the reason.

D2 is a `finding` line, not a decision. It is shown below.

**What the person should see at the landing:**
- SHOWN: D2: the round-1 remote gate ran no steps, probably because GitHub Actions minutes ran out, so `check` fell back to a local run. The local run passed (`build/round-1.gate.md`).
- SHOWN: `landing.py: _pr_propose()` now goes on to `close --approved` after a resumed `stale` only when `close --check` reports `unfinished`. Any other stale stops with a refusal that names `/sdlc:close NNN`.
- SHOWN: `tests/remote_gate.py: keep_times()` now prunes the shared times file to the running tree's suite. A gate on a branch missing a test file can drop a time another branch still splits by. Security flagged this as F2, a minor nit.

**For the person at ship:** look first at `plugins/factory/scripts/landing.py: _pr_propose()` and the one new boolean, `unfinished`, in `scripts/closing.py: _close_pr()`'s report. No published interface changed beyond that report key, which the factory reads. The docs (CONTRIBUTING, REFERENCE, `pull-request.md`) were updated with the code.

- IMPACT: patch — three robustness fixes (`check_seconds()` returns `None` on odd job shapes, a resumed `stale` stops instead of going on, `keep_times()` prunes dropped files). Nothing new for anyone to do or use.

**Undone items:** there is no `notes.md`, so there is nothing to dispose of.
