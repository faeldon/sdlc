DECISION: READY

**Why**
- All five reviewers returned PASS in round 1, and the gate record shows `./check.sh` passing.
- The three Outcome bullets and the resolver rule are built. The reviewers found a test for each that would fail without the change.
- The resolver rule has a `checks.md` check instead of a test.
- The open question was settled on `train --begin`, after the yes, with the question naming the move. That fits the intent's constraints.
- No Critical or High finding is open, and `decisions.md` has no open defaults.

**Open items**
- Medium, from the security reviewer: `landing.py: _bring_up_behind()` discards the undo that `fresh_branch()` returns. The train's `pre` is taken after the move, so an ejection or `--stop` returns to the moved commit. A change moved earlier in the loop has no recorded way back except the reflog.
- Low, from the security reviewer: `train --begin` takes no lock between `read_train()` and `write_train()`. That gap was there before this change, and the new `fresh` calls widen it. `sdlc.py base` and `resolve` refuse a worktree that is already mid-rebase, which limits the harm.
- Nits, all small:
  - code: a leftover `.fixed` marker in `HEAD` skips `_not_already_made()` within the same landing round.
  - test: the retry test stubs `_say_fixed` with a lambda that returns a refusal. That models a failure, not a process death.
  - docs: the `[land] behind` sentence in the README is too long.
- I did not escalate the Medium finding. It is not Critical or High, and the person at the landing can weigh it.

**Decisions to confirm**
- None. `decisions.md` has no open lines.

**For the person at ship**
- Look first at `plugins/factory/scripts/landing.py`. It is on `[review] sensitive`.
  - `_bring_up_behind()` and `train --begin` now move a far-behind branch before the first stack. Under `--by auto` or autopilot no person sees that move.
  - `_unlanded()` and the `land-fix` marker handling are the other two changes there.
- Then look at `factory.py: fresh_branch()`, which lifts `cmd_fresh()`'s tail into a shared function.
- The intent's *Contracts* section approves `fresh`'s rules and says the landing's question must name the up-to-date move. The question does name it, through `BEHIND_SAID`. The change adds no new published interface.

- IMPACT: patch — a far-behind change is now brought up to date once and a retried fix keeps its paragraph. Ignored gate output no longer holds a landing. Nothing anyone receives needs doing differently.

**Undone items**
- UNDONE: `factory._tree_hashes()` still counts a path the base ignores in its two other readers: the gate's before/after compare (whether the gate changed the tree) and the build's identity digest for acceptance (`accept_build()`). Neither is the review staleness this change was for, but a gate's ignored output written between the build gate and the landing could still move the digest; filter them through `landing._unlanded()` if a landing is ever seen held on it. → nit: plugins/factory/scripts/factory.py, plugins/factory/scripts/landing.py: filter the gate compare and the acceptance digest through `_unlanded()` {robustness S low}
