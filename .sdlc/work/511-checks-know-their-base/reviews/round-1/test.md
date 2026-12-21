VERDICT: CHANGES

- CHANGE: .sdlc/work/511-checks-know-their-base/checks.md: All three checks grep multi-word phrases as one line of a prose file. Examples are `'names `"$SDLC_BASE"`, quoted, and never `git merge'`, `'compares against the index instead and passes silently'`, `'command, as listed, with each line of the part'` and `'`warnings` naming it, and only then run `sdlc.py accept'`. A rewrap of `builder.md`, `REFERENCE.md` or `ship/SKILL.md` breaks the check while the text is still there. Grep short tokens instead: `SDLC_BASE` with `--quiet "$SDLC_BASE"`, `accept --base`, `variable is unset`, and `warnings` in the ship step. Or join the file's lines and squeeze its spaces before the grep.

## Notes
- **R1–R3:** `tests/test_acceptance.py` covers them. The R1 test sets an inherited `SDLC_BASE=bogus` and asserts that the file and the JSON's `base` both hold the merge base, which differs from `HEAD~1`. The R2 test renames the trunk branch and asserts the check sees `unset`, `base` is null and a plain check passes. The R3 test passes an ancestor commit, then a non-ancestor and a non-commit. It asserts the refusal and that no check ran.
- **R4:** `test_accept_base_is_the_trains_on_only_while_settled` has the five parametrized cases the spec lists.
- **R5:** `test_a_check_on_sdlc_base_passes_as_stacked` expects both changes to land, with change 2's accept run twice (two attempts in `land-accept.md`). `test_a_check_on_merge_base_fails_as_stacked` expects change 2 ejected with `acceptance checks failed`. That test would fail if the stacked accept got the merge base instead of `on`.
- **R6:** `test_merge_base_checks_are_warned_never_refused` covers the word-boundary case (`no-merge-base-here` gets no warning), `checks` exit 0, `accept`, `vet`, `preflight` and the empty-warnings case.
- **R7:** `test_a_merge_base_check_is_warned_at_the_landing` covers the details, the `checks` signal kind and the unchanged plain change.
- **R8:** `test_the_approver_is_told_of_merge_base_checks_only_when_warned` covers no part for a missing `checks.md`, no warning, and a failed call. The new `approve-checks-base` case sits in `CASES` with its `tests/prompts` file. The existing approve prompts are checked word for word by the same mechanism, but I didn't run it.
- **R12:** The gate record `build/round-1.gate.md` shows PASS. Command `./check.sh --round`, exit 0, Scope: round.
- **Checks I expect to pass once reworded:** the three checks in `checks.md` look sound. Each fails without its edit and writes nothing to the tree. I didn't run them.
- **Test commands:** I ran no tests myself.
