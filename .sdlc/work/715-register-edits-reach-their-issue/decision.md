DECISION: READY

**Why:** Round 2 is all `VERDICT: PASS`. It changed only one sentence in `docs/REFERENCE.md`, and that sentence now matches what `_Run.retitle()` does. Round 2's gate is `GATE: PASS`, and the behaviour reviewer ran the 95 register tests, which passed. Nothing Critical or High is open, and the reviewers raised no disagreement. The two remaining nits are minor, and D2 and D3 are findings that are already shown.

## Open items
- docs reviewer, NIT: `docs/CONTRIBUTING.md:634` shows `edit_holder(number, add, remove, body, title)` without saying all five arguments are optional. The next line does say body and title are optional.
- code reviewer, NIT: `scripts/register_github.py:489-494`: `SETS` and `_supersede()` split keys on `:`, so a target containing a colon would break silently.

## Decisions to confirm
- SETTLED: D1: The spec's Constraints say an issue's owner comes from the entry and the `sdlc` label, "never by the body alone". The seed marker can only stop a rewrite and never cause one. Security's round 2 review traced `retitle()` and found the boundary held by the entry filter, the `adopt:` record and the change label. Its trace also showed the marker able to rule an issue out but never in.

## What the person should see at the landing
- SHOWN: D2: Before this change, an entry whose holder had closed and then came back was posted on the closed issue. It dropped out of the register while `inbox-commit` exited 0. `_forget_holder()` fixes it, and the reach goes beyond the intent's two faults.
- SHOWN: D3: `_post_once()` has the same skip-for-good fault for design notes and triage verdicts. It is outside this change's files and is carried as a seed below.

## PERSON
- PERSON: With the register on GitHub issues, retitle one seed and retag its kind through `/sdlc:idea`. Then confirm the issue's title and body changed on GitHub (the person who owns the register).

## For the person at ship
- Look first at `scripts/register_github.py`: `_Run.once()`, `_supersede()`, `retitle()` and `_forget_holder()`.
- Then look at `scripts/trackers/github.py: edit_holder()`, which now takes `title`.
- No published interface needs the person's approval beyond what the intent's *Contracts* section names. That section lists the register module's own rule that a write is recorded before it is sent and never sent twice.

- IMPACT: patch — an edit to a register entry now reaches its GitHub issue's title and body, and setting an entry back to an earlier value is written again. Nobody holding the previous release has to do anything differently.

- UNDONE: `_post_once()` keeps the same fault this change fixes for entries: a seed's design notes (`notes:<id>:<digest>`) or a triage verdict (`verdict:<number>:<digest>`) set back to text an earlier run posted is skipped as `done`, so the newest on GitHub stays the replaced one. The same rule (`_supersede()` on its `done`) would fix it; left out as outside this change's entries. → seed: Supersede earlier records in `_post_once()` so notes and verdicts set back to old text are posted again
- UNDONE: Without this change, an entry crossing back into a holder an earlier run opened and that has since closed (a nit's theme issue emptied, a seed's own issue closed by a retag into `[nit]`) was posted on the closed issue, and dropped out of the register with the run exiting 0. `_forget_holder()` fixes it; no repo is known to have hit it. → dropped: this change already fixes it with `_forget_holder()`, and no repo is known to have hit it.
