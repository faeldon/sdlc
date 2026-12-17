I built all three landing follow-ups and the resolver rule, and the full gate passes: 6385 tests passed, 76 skipped, ruff clean, plugin validation passed.

An earlier builder session hit its 3-hour limit after writing `plan.md`, the code, the tests and the docs, but before reporting. I reviewed what it left against the plan and kept it as it was. My own changes this session: one line of `plan.md`, plus the runs below. **I didn't re-show each new test failing before its fix.** That red run belongs to the earlier session, and nothing it cited survives into this report.

## Slices
1. **Gate output the base ignores no longer counts as unreviewed.** A new `landing._unlanded()` helper finds paths that can never land: they're outside the change's tracked diff against where it left the base, and the base's committed ignore rules ignore them (405's `_base_ignored()`). `land_unreviewed()` and `cmd_snapshot()` both leave those paths out. A tracked path always counts, and a path the base doesn't ignore counts as before.
2. **A retried `land-fix --commit` keeps its "Fixed while landing" paragraph.** Before the amend, it now writes a list of the fixed paths, `build/land-<n>.fixed`, recorded in the records ledger first, and that list goes into the same amend. A rerun that finds nothing changed reads the list from `HEAD`. If the ledger confirms it, the rerun adds the paragraph (only once, because `_say_fixed()` already skips a paragraph that's there) and reports the paths as `fixed`, not `already_made`. With no list, it takes the already-made path as before.
3. **A change past `[land] behind` is brought up to date when the train begins.** I moved `cmd_fresh()`'s base/resolve/abort steps into `factory.fresh_branch()`, so the move's rules stay in one place. `_train_begin()` runs it for each far-behind change before writing the train's state.
   - A change git can't bring up to date is aborted by `fresh`'s own rule, never given to the resolver. It is left out of the train, recorded as ejected on a `refusal`, and the other changes begin. If every change is refused, `train --begin` refuses.
   - The `behind` signal, the `behind` key on `land-check`'s entry, and a clause in the landing's question all say this will happen, so the yes covers it.
   - On the intent's open question, I chose `train --begin` (after the yes) over `land-check`, because `land-check` must stay a read-only reading. `plan.md` gives the reasoning.
4. **Resolver rule:** `resolver.md` now says a side that deletes lines is a deletion to keep, never "keep both". An acceptance check in `checks.md` pins it.

Docs updated: the land skill, the factory README and `docs/REFERENCE.md`. `test_modules.py` registers `_unlanded` as a landing name.

## Tests added (`tests/test_land.py`)
- `test_a_path_the_base_ignores_is_never_unreviewed`: ignored gate output isn't unreviewed and isn't in the snapshot, a plain new file still counts, and the ignored file counts once it is tracked.
- `test_a_retried_fix_commit_says_the_fix_once`: with `_say_fixed` failing after the amend, the rerun adds the paragraph once and reports the fix as made; a third run leaves the commit as it was.
- `test_a_far_behind_change_is_brought_up_to_date_before_its_first_stack`: the question names it, `train --begin` puts the change on main's tip with its work carried over, and the next step is `commit`.
- `test_a_far_behind_change_git_cant_bring_up_is_left_out_as_it_was`: a real conflict is refused with no train written; alongside another change, the conflicting one is ejected on a `refusal`, its worktree unmoved, and the other is committed.
- `test_a_far_behind_change_signals_behind` now asserts the new wording.

Named runs: 8 passed for the landing tests above with their neighbours, 144 in `test_modules.py`, and 8 for `fresh` in `test_factory_gate.py` and `test_factory_decisions.py`, which cover the refactor.

## `plan.md`
`fresh_branch` now shows its real signature, `(root, name, base)`, and what it returns.

## `notes.md`
One open line: `_tree_hashes()` still counts base-ignored paths in its other two readers, the gate's before/after compare and `accept_build()`'s digest. Neither is the review staleness this change was for.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_land.py -k "far_behind or base_ignores_is_never_unreviewed or retried_fix_commit or landing_fix_is_said or behind_bound or hand_edit_after_the_approver" tests/test_modules.py
$ uv run --group dev pytest -q tests/test_modules.py
$ uv run --group dev pytest -q tests/test_factory_gate.py tests/test_factory_decisions.py -k fresh
$ uv run --group dev ruff check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_modules.py
$ tr -s '[:space:]' ' ' < plugins/factory/agents/resolver.md | grep -qF 'A side that deletes lines is a deletion to keep, never "keep both".'
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 415
```
