VERDICT: PASS

I found no Critical or Required problems, and the six new or rewritten tests are not part of this review's evidence. I did not run any test myself. I read the full `landing.py` and skill diffs and the spec, plan, and gate record. I did not read the test diffs.

## Notes

- **Correctness:** R1–R8 each have code in the diff, except R8, which is unchanged behaviour with a pinning test. I did not read the new tests, so whether each fails without its code is unchecked.
  - `register_only()` requires four things before it returns True:
    - `old` is an ancestor of `new`;
    - the tree diff names nothing but the register;
    - each live change's own `on..stacked` commits leave the register alone;
    - git did not fail.
  - A git failure returns False through `_is_ancestor`, the `None` check on `_z_listing`, and `own != []`.
  - In a train, both call sites try `register_only()` before `_train_moved()`.
  - The pre-close path falls through to the existing amend and `rebase --onto`.
  - The race path emits `moved` with `register_only` and exit 0.
  - `moves` is untouched; `register_moves` is read with `.get(…, 0)` for a train begun before this change.
- **Contract:** the code names no `main`. The register path is compared as `as_posix()`. The train only reads diffs that name the register, so it never writes it. No gate or build record is copied or rewritten.
- **Docs and the question:**
  - The new clause is the same text in `land_question()` and in the skill's quoted form.
  - The README, AGENTS.md and REFERENCE.md edits were not read by me; the docs reviewer covers them.
- **Gate:** `round-1.gate.md` shows `GATE: PASS` for `./check.sh`.
- NIT: plugins/factory/scripts/landing.py:829: the `land_question()` docstring wraps awkwardly, with a short line before `and its four answers`. Reflow it. {style S low}
- Done well:
  - One `register_only()` serves both call sites.
  - The criterion is a tree diff, not commit subjects. That handles `Drop` records and commit-plus-revert correctly.
  - Clause (c) sends a change that carries the register back to the conflict path that handles it.
