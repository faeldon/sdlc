DECISION: ESCALATE

**Why:** All requirements are built and tested by the reviewers' account, every round 2 review is PASS, and the round-scope gate passed. Two defaults are yours to decide (a wider tracker interface, and keeping a ref that only deleting would remove). Four open nits also describe a later run or command that refuses or loses commits, and none of them is in `notes.md`.

**Open items** (no unresolved CHANGE; these are the open nits behind the looks below):
- A stale `pushed` value gets a correct rebase merge refused (code, F25).
- The "another deploy or cleanup" refusal repeats when run again by hand (code, F26).
- The command the drop refusal prints can discard newer commits (security, F27).
- `--unrecorded` can stop part way and leave the branch and record behind (security, F28).

**Decisions to confirm** (no blocking decision is unticked):
- SETTLED: D2: the spec's Design, *Boundaries*, says to show the PR's text before it is sent, and R22 allows `asks: false` only when an earlier yes covers the run, which it can't for newly shipped content; `_covered()` in `scripts/closing.py` does this.
- ESCALATED: D3: `owns()` and `closing()` widen the published tracker interface (now in `docs/CONTRIBUTING.md`) beyond the `propose` and `proposal` that the intent and R4 name, so only you can approve it.
- ESCALATED: D4: it decides whether close deletes the only ref still holding a squashed change's artifacts, and a choice about a destructive operation is yours.
- SETTLED: D6: R15 and the Design already say the person merges it when auto-merge is refused, and `proposal_said()` keeps R26's `waiting on review` and adds that step, which the round 2 UX review confirms.

**Other reasons to escalate**
- ESCALATED: look: `scripts/closing.py: _merged_shape()` and `_propose()` (F25) — if a refresh stops after its push but before `pushed` is saved, and GitHub merges before the rerun, a correct rebase merge is refused as having the wrong head; this cuts against R14 and R18.
  - RISK: medium: the only way on is `--unrecorded`, which says release, retro and metrics won't count a change they will count.
- ESCALATED: look: `scripts/closing.py: _close_dropped()`, the `landed` message (F27) — it says to `git reset --keep` the proposed commit, which also drops commits shipped after it.
  - RISK: medium: following the printed command and closing again leaves no ref holding the newer work (the security reviewer reproduced it).
- ESCALATED: look: `scripts/closing.py: _step_delete_branch()` under `--unrecorded` (F28) — after a refresh stopped between rebase and record, then a squash merge, it fails with the worktree already gone, and a rerun doesn't finish.
  - RISK: low: nothing is lost, but the branch and the proposal record stay until removed by hand.
- ESCALATED: look: `scripts/closing.py: _finish()`, the "another deploy or cleanup" refusal (F26) — it says only "close again", which refuses again when run by hand without `--approved`.
  - RISK: low: a person running the script by hand loops until they find `close NNN --check`; the skill passes the flag.

**What you should see at the landing**
- SHOWN: `close` gained `--approved <key>`, and `--check` prints `approves`, neither named in the spec — it is how a deploy or cleanup no yes named is kept from running, and a hand close of a merged change can now refuse without it.
- SHOWN: nothing has run against real GitHub — auto-merge, rebase merge and the refusal on an unprotected branch rest on a fake `gh` until your eight-step trial.
- SHOWN: the screenshots show no proposed change and no open drawer — the board's new card line and "Pull request" button were reviewed from the code only.

**For the person at ship**
- Look first at `scripts/closing.py`: `_push_change()` (the one forced push), `_unmerged()`, `_finish()`, `_agreed()` and `_covered()`.
- The approved spec's *Contracts touched* names three rule changes: the second, leased push; one yes covering a later close run; and dropping a shipped change whose PR never merged. Its R4, R26 and R29 cover `propose`/`proposal`, the status wording and `pr-check`.
- D7 is a finding to read: a proposed change holding register entries can't be dropped until they are filed, and filing them commits to the local base branch.

- IMPACT: minor — a host can opt in to landing through a pull request, and with `land` unset close behaves as before.

**Undone items**
- UNDONE: The pull request's body is the intent, and GitHub reads its closing keywords there as in a commit: an intent whose prose says "fixes #12" closes that issue on the merge, whatever its `closes:` line says. Quoting such words in the body would stop it. → nit: scripts/closing.py: Quote closing keywords in the intent's prose in the PR body {robustness M med}
- UNDONE: `sdlc.py pr-check` is a command a person runs. `/sdlc:setup` could offer it, and could say `[git] land` exists, once somebody has switched a repo with it. → seed: Offer pr-check and `[git] land` in setup
- UNDONE: The branch a change was proposed on stays on the remote after the merge unless the repo deletes merged branches itself. `pr-check` could advise that setting too. → nit: scripts/closing.py: Have pr-check advise deleting merged branches {robustness S low}
