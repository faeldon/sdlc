VERDICT: PASS

I found no doc the diff makes false, and nothing it adds needs a doc that isn't already there.

- **Lock paragraph:** the new text in `docs/REFERENCE.md` (~1364–1372) matches the code in `sdlc.py` and `closing.py`.
  - **Locking:** `new` and `checkout` lock the worktree, with a reason that names the change and says close or drop removes it. A lock that can't be set is said on stderr and stops nothing.
  - **Removal:** close and drop unlock only a lock whose reason opens with `sdlc change`, and lock it again when git refuses the removal.
  - **Gone folder:** a worktree whose folder is gone needs `git worktree unlock` before `git worktree prune`. `checkout`'s advice now says this too.
- **Other removal paths:** the only other `git worktree remove` is in `factory.py`'s `_spike_remove_tree`. It acts on a spike's checkout, not a change's worktree, so the lock paragraph doesn't apply to it.
- **Other docs:** nothing in `AGENTS.md`, `README.md` or `CONTRIBUTING.md` describes worktree removal, the register copy's `KeyError`, `_git_z` or a train's `checks.md` hash. Nothing in them is stale.
- **Skills:** `skills/close/SKILL.md` and `skills/drop/SKILL.md` mention `git worktree remove` only as what close does and why it can refuse. That is still true.

## Notes
- NIT: docs/REFERENCE.md:1368: the lock paragraph runs long and sits inside the `cleanupPeriodDays` caveat; a short sentence break would read better. {docs S low}
- Done well: the doc says who unlocks (close and drop), what they never touch (a lock you set), and the manual-removal and prune recipe, in one place. The code's reason string matches the doc's claim.
- Read: `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` (searched for worktree lock, prune and remove), `docs/REFERENCE.md`, `intent.md`, and the diffs of `sdlc.py`, `closing.py` and `factory.py` (the `_git_call` change). I did not read the `train.py`, `register_github.py` or test diffs closely, because no doc names what they changed.
