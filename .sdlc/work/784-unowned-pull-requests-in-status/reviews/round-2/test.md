VERDICT: PASS

Round 1's one kept change (the `docs/REFERENCE.md` paragraph) is done, and R1 is covered by tests that name its shape.

- **Kept change, done.** The `■ Pull requests no change owns` paragraph (REFERENCE.md ~1868–1885) now matches `_unowned_step()`. A stopped pull request is the person's only when a bot wrote it (`fix or close it on GitHub`). A fork's or anyone else's then reads `waits on its author`. Otherwise a bot's and a fork's are the person's (`/sdlc:review-pr N`, then `merge it on GitHub` or `update its branch on GitHub`). Anyone else's reads `waits on review`, `waits on its author to merge it` or `waits on its author`.
- **R1 (the person's direction).** `_owned_branch()` matches the branch against the set of changes that actually exist, so a branch only named like a change is listed. `tests/test_pr_reading.py` adds a `HOTFIX = "120-hotfix"` case and `test_a_branch_whose_number_is_another_change_s_is_none_on_the_remote`. I read both in the diff; I did not run them.
- **Gate.** `round-2.gate.md` is `GATE: PASS` for `./check.sh --round --remote` (Scope: round, exit 0). It does not show a test count; I did not look for one beyond that.

## Notes
- Checks in `checks.md`: I did not read them this round, and I ran nothing.
- Round 1 raised no nits, and I raise none this round.
