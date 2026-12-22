VERDICT: PASS

## Notes

All four kept changes were made:

- **`--unit` naming another release:** `test_another_unit_is_asked_again` covers it.
- **Tagging only what the base holds:** `test_no_tag_names_a_commit_the_base_doesn_t_hold` covers both refusals, in three cases.
- **`AGENTS.md`:** the sentence now names a release's pull request.
- **`docs/REFERENCE.md`:** the unit-tag exception is added.

Both nits handed to the builder are also done. A refused real run lists no `(--check)` steps, and `status` leaves what a waiting release carries out of `■ Release due`.

- NIT: [correctness] scripts/closing.py:`_release_landed`: if the person decides a squashed or merge-committed result is not the release (they revert it, say), every later run stays refused. The message gives only the tag route. Say how to drop the record. {robustness S low}
- NIT: [correctness] scripts/closing.py:446: the new stray-file refusal also catches the release's own leftovers. If `after_bump` creates and stages a new file, and it, `prepare` or the commit then fails, the file is put back as untracked. The next run refuses it as "here untracked before the release" until someone removes it by hand; `tests/test_release_pull_request.py:322` does exactly that. When putting the files back through a pull request, delete the files the command created (tracked changes now, neither in `HEAD` nor in the untracked set from before it ran), or have the failure message say to remove them. {robustness S med}

**Done well:** the new tests for tagging only what the base holds cover a merge commit's second parent as well as a base that was put back. Each asserts that no tag was made, the local base didn't move and the record was kept. Adding the base branch to the approval key means a changed `git.base` is asked about again.

**What I ran:** I read the diff, the new release tests, `checks.md`, `build/round-2.gate.md` (`./check.sh --round`, PASS, exit 0, round scope) and the round 1 review. I ran `tests/test_release_pull_request.py` and `tests/test_release_lifecycle.py`: 117 passed. I didn't run the `checks.md` section. The leftover-file nit comes from reading the code and that test; I didn't reproduce it separately.
