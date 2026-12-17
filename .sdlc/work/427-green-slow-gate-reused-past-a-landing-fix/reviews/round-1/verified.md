- KEPT: code: C1: tests/test_train.py: add a reordered or same-count different-stack case, since nothing fails if the identity and order check in `_stack_matches()` is deleted
- KEPT: code: C2: tests/test_train.py: add a test that an unvouched earlier `build/land-<k>.build.md` is not reused and the build runs
- KEPT: code: C3: tests/test_train.py: add full-run tests for `build_when` unset and for an invalid regex, each with a docs-only fix
- KEPT: test: C4: tests/test_train.py: add a case where the earlier `land-1.build.md` is forged or edited, and assert `build` is named with no `Reused:` attempt
- KEPT: test: C5: tests/test_train.py: add a test with the same base and commit count but the two changes swapped, asserting no reuse
- KEPT: test: C6: tests/test_train.py: add tests for both `build_when` unset and `build_when = "("` after a green build and a docs-only fix
- KEPT: test: C7: tests/test_train.py: add a case where the only earlier attempt on a matching stack is a vouched FAIL, and assert the build runs
- KEPT: test: C8: tests/test_train.py: add a test that `_run_steps()` prints `train: build reused from …` on stderr for a reading with `reused`

## Notes

I read `intent.md` (Tier 1, no `checks.md`), the diff, `build_due()`, `_train_build()`, `_read_builds()` and the new tests. I grepped the tests for reuse coverage and read the head of `build/round-1.gate.md` (PASS on `./check.sh`). I ran no tests. My first shell call didn't run because the machine's slots stayed short, and the retry did.

- **C1 and C5** are one gap. The only batch test adds a change, so the `rev-list --count` check refuses it before the per-folder check runs. One reordered test answers both.
- **C2 and C4** are one gap. `_read_builds()` checks only the current round's record for forgery, so an earlier round's record is guarded only by the `vouched()` call in `_reusable_build()`. One test answers both.
- **C3 and C6** are one gap. `build_due()` returns True when `build_when` is unset or invalid, so only the guards in `_reusable_build()` stop a reuse, and neither is tested. One parametrized test answers both.
- **C7** has no existing coverage. The harness's first build always passes, and a red build on the same stacked commit stops before `_reusable_build()` is reached.
- **C8**: the reading's `reused` key is asserted, but the stderr line in `_run_steps()` is not, and the README promises that the loop's output says so.
