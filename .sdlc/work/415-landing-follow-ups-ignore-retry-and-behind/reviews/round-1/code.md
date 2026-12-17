VERDICT: PASS

I read the whole diff against the intent and plan. I did not run the gate or any test. `build/round-1.gate.md` records the gate as PASS (`./check.sh`, exit 0).

All three Outcome bullets and the resolver rule have code.

- **Ignored gate output:** `_unlanded()` is used by both `land_unreviewed()` and `cmd_snapshot()`. A path in the change's tracked diff always counts. It returns an empty set when there is no merge base or a git read fails, so every path counts, as before.
- **Retried fix:** `land-fix --commit` writes a vouched `build/land-<n>.fixed` marker and amends it in with the fix. A rerun reads the marker from `HEAD`, not the worktree. It then runs `_say_fixed()` and reports the paths as `fixed`, not `already_made`.
- **Far-behind change:** `_bring_up_behind()` runs at `train --begin`, before the state is written, through the new `factory.fresh_branch()`. A change git can't settle is recorded as ejected with cause `refusal`. If every change is refused, begin refuses. `BEHIND_SAID` words the signal and the question's clause. This keeps `land-check` read-only and puts the move after the yes, as the plan chose.
- **Resolver rule:** `resolver.md` now says a side that deletes lines is a deletion to keep, never "keep both".

## Notes
- NIT: plugins/factory/scripts/landing.py:2693: a leftover `land-<n>.fixed` marker in `HEAD` skips the `_not_already_made()` check on a later `land-fix --commit` with nothing changed. This only happens within the same landing round `n`, and `_say_fixed()` is idempotent, so the harm is small. Clearing or ignoring the marker once both steps are done would close it. {robustness S low}
- Done well:
  - `fresh_branch()` pulls `cmd_fresh()`'s base/resolve tail into one place, so `fresh`'s rules aren't duplicated.
  - The plan states why `land-check` stays read-only.
  - The marker is vouched before it is written.
- Tests and commands: I ran none. I read the gate record and the diff only.
