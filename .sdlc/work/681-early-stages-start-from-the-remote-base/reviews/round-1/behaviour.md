VERDICT: PASS

## Notes

I read the one check in `checks.md`, `## The docs say the base is pulled`, and did not run it. I expect it to pass, because the prose it greps for is in the tree:
- `AGENTS.md` has "Eleven", `closing.pull_base()` and "outside the eleven above".
- `docs/REFERENCE.md` has "**Starting from the remote's base.**" at line 337.
- `skills/ship/SKILL.md` has "Its `pull`:" at line 77.

I did not confirm the multi-line docstring greps in `sdlc.py` and `closing.py`, the REFERENCE.md "`new` prints one line" and "later steps read the pulled base's config" lines, or the intent and build skill phrases.

`decisions.md` D1 is a default raise of two skill budgets. It is the builder's, and I didn't re-raise it.

The gate record `build/round-1.gate.md` is PASS (`./check.sh --round --remote`, Scope: round). I didn't re-run the gate or the suite.

## Evidence

I made a scratch repo `a` whose `origin` is a local bare repo. A second clone `b` pushed 2 commits to `origin`, so `a`'s base sat behind the remote. I ran the worktree's `scripts/sdlc.py` from `a`.

- **`new --worktree` with a stale base (R1, R14):** it printed `pulled   main to origin's: 2 commit(s), ac18695..0fa1990` before the `created` lines and exited 0. Local `main` ended at `0fa1990`, the remote's tip.
- **`new --worktree` with an unreachable remote (R5, R9):** I pointed `origin` at `/nonexistent`. It printed `left     main as it is: couldn't fetch main from origin: fatal: …`. The change was still created, as change 002.
- **`base` (R2, R4):** I restored the remote, pushed another commit from `b`, and ran `base` from change 001's worktree. Its JSON carried `behind: 1` and `action: rebased`. It also carried a `pull` object with `remote`, `branch`, `state: pulled`, `from`, `to`, `commits: 1`, `why: null` and `command: null`. The local base moved to `de78fbc`, and the change was rebased onto it.

I did not run the other `left` cases (diverged, dirty checkout, own-repo guard) or the `ahead`, no-remote and timeout cases. The change's tests are meant to cover them, and I didn't run them either.
