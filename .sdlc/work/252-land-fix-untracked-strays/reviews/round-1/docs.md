VERDICT: PASS

The diff changes only `cmd_land_fix()`'s internals. It adds a `FIX_STRAYS` refusal and a `build/land-<k>.untracked` side file. No doc I was given describes `land-fix --commit`'s amend rule or its refusals, so none of them says anything false.

I grepped `README.md`, `docs/`, `AGENTS.md` and `plugins/factory/README.md` for `land-fix` and `.untracked`. The only hit was `plugins/factory/README.md:755`, a bare mention of the command in a list of landing commands, and it still holds.

## Notes
- The new `build/land-<k>.untracked` file and the stray refusal are explained in `cmd_land_fix()`'s updated docstring. I judged that enough, since no doc names the other `build/land-*` files at this level of detail.
- Done well: the docstring states the rule, the file and the refusal in one place.
- I read the `intent.md` and the diff, and grepped the four named docs plus `plugins/factory/README.md`. I did not read `spec.md` or `plan.md`, because the change is Tier 1. I ran no gate.
