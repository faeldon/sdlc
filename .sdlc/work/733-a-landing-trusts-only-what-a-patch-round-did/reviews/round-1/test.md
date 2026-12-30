VERDICT: PASS

Every requirement in the Outcome has a test that drives the real command, and I found nothing that blocks it.

- **Refused amend (R1):** `test_a_refused_amend_is_made_by_the_next_landing` runs four cases: `land` and `land --patched`, each with a refusing hook and with a held `index.lock`.
  - The first try leaves `build/patch-1.amended` behind, and the test asserts that.
  - `patch_unamended()` then reads `[1]`.
  - The second landing makes the amend. The commit holds the patch and exactly one `Patched (patch-1)` paragraph, and the worktree is clean.
  - On the old code, `patch_unamended()` would be empty after the failed try, so these cases fail there.
- **Stray before a round opened (R2):** `test_a_stray_there_as_a_patch_round_opened_is_refused` covers a stray there before the first round and one dropped between two rounds. It asserts the exact refusal text, naming `scratch.txt`, and that `stage: test` is unchanged.
- **Files earlier rounds wrote (R3):** `test_a_file_an_earlier_patch_round_wrote_lands` covers an earlier round that ended `done` and one that ended `stop`. Both land the file.
- **Edit after a review (R4):** `test_a_persons_round_reviews_again_only_after_an_edit` checks both halves.
  - With no edit, the round is `done` and no review is asked twice.
  - After an edit, the next step is `gate` and then `review` again on the new build.
  - `tests/test_patch_round.py` gets a `_replied()` helper that writes the `.build` mark the way `cmd_agent` does. The older tests that wrote bare reply files now use it.
- **Gate:** `build/round-1.gate.md` is `GATE: PASS`, Scope: round, `./check.sh --round --remote`, exit 0.
- **Tests I ran:** I ran the named tests only, not the suite. The four groups in `tests/test_land.py` gave 8 passed, and the new test in `tests/test_patch_round.py` gave 1 passed.

## Notes
- NIT: plugins/factory/scripts/patch_round.py:1119: `_amended_in_head()` reads `REBASE_HEAD` while a rebase is stopped. That goes beyond the spec and no test covers it; a short test of a conflicted rebase would pin it. {tests S low}
- NIT: tests/test_land.py: the `lock` case of the refused-amend test doesn't check the refusal text; it only checks `code == 1`. {tests S low}

There is no `checks.md` for this change, so no acceptance checks to review.
