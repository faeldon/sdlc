DECISION: READY

**Why:** Both round 2 code and security reviews, and the test, docs and behaviour reviews, are `VERDICT: PASS`. All eight changes kept from round 1 are made, each has a test, and the round 2 gate is green (`Scope: round`). What is left is low-value nits and one documented limit on SSH host aliases, and neither open default needs you.

**Open items**
- None. No CHANGE is unresolved.

**Decisions to confirm**
- SETTLED: D1: `plan.md` (*Where this departs from the spec's design*) explains leaving `_base_tree()` unshared, since `plugins/factory/scripts/landing.py` holds a copy of it that tests pin. `scripts/pull_review.py:162` builds its own tree the same way, no requirement asks for sharing, and no reviewer in either round objected.
- SETTLED: D2: spec R14 requires the question to warn when an approval may merge, which a post made after auto-merge came on would not have done. Security round 1 raised this as important (C4/F6), round 2 verified the refusal in `_moved()` (`scripts/pull_review.py:551`), and the `auto-merge` test case covers it. It only adds a refusal and a re-ask.

**What the person should see at the landing**
- SHOWN: `--post` refuses under every verdict, not only approval, when auto-merge came on or the base branch changed since the reading — this is two checks beyond spec R19's three, recorded in `plan.md`.
- SHOWN: nothing was tried against real GitHub, only the suite's fake `gh` — whether the real API accepts the payload and puts comments on the right lines rests on your own steps.

**For the person at ship**
- Look first at `scripts/trackers/github.py`, the sensitive path: `pull()` (the fetch flags that keep refs unmoved), `review()` (the one write to GitHub) and `_remote_of()`.
- Then look at `scripts/pull_review.py`: `_moved()`, `review_post()` and `_inert()`.
- Published interfaces you already approved with the spec (*Contracts touched*):
  - `/sdlc:review-pr` posts a review on a teammate's pull request after your yes, which changes "the plugin never merges or approves".
  - *Writes before a WAIT* goes from nine to ten.
  - The skill's `review-pr *` rule covers `--post`, and the guard is the rendered key.
- The low nits are recorded as `minor` in `findings.md`. The one you might meet is that `**Where**:` (colon outside the bold) puts a finding in the review body instead of on its line (`scripts/pull_review.py:90`).

- IMPACT: minor — a new `/sdlc:review-pr` skill drafts and, on your yes, posts a review of a teammate's pull request; existing behaviour and config keys are unchanged.

- UNDONE: A remote whose URL uses an SSH host alias (`git@github-work:o/r.git`) isn't known as GitHub's, so `review-pr` refuses there with "no remote of this checkout points at o/r". Read from `_remote_of()`'s pattern, not tried on a real one. → seed: review-pr refuses a remote that uses an SSH host alias
