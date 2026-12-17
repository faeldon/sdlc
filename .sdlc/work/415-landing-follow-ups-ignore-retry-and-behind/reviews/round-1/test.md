VERDICT: PASS

Each of the four outcomes with a test has one that would fail without the change. I ran the four new tests by name, and all four passed. The resolver rule is prose, so it is covered by an acceptance check instead.

## Notes

**Coverage by outcome**
- **Ignored paths not unreviewed:** `test_a_path_the_base_ignores_is_never_unreviewed` covers `land_unreviewed()` and the round snapshot. It also covers the contrasts: a plain untracked file still counts, and a force-added tracked file under the ignored path counts.
- **Retried fix keeps its paragraph:** `test_a_retried_fix_commit_says_the_fix_once` makes `_say_fixed` fail after the amend. The rerun then reports the path as `fixed`, not `already_made`, and adds the paragraph exactly once. A third run leaves the message unchanged, and the tree is clean with one commit ahead of main.
- **Far-behind change brought up to date:** `test_a_far_behind_change_is_brought_up_to_date_before_its_first_stack` checks that the question names the step, that `train --begin` leaves the branch on main's tip with its work carried, and that the first step is `commit`. `test_a_far_behind_change_git_cant_bring_up_is_left_out_as_it_was` covers the conflict case. The change is left out as ejected with cause `refusal`, its HEAD and worktree are unchanged, and the other change begins. When every change is refused, begin refuses and writes no train.
- **Signal wording:** the existing `behind` signal test was updated to use `BEHIND_SAID`.
- **Resolver deletion rule:** the rule is in the diff of `resolver.md`.

**Acceptance check in `checks.md`**
- **Section:** `## The resolver keeps a deletion`. I did not run it.
- **What it does:** it squeezes whitespace with `tr -s` and then greps one fixed string. A rewrap can't break it, and it leaves the tree unchanged.
- **Expectation:** it passes against the current `resolver.md`, whose added bullet starts with that exact sentence. It fails if the rule is removed.

**Gate**
- The gate record `build/round-1.gate.md` says `GATE: PASS` (Attempt 1, `./check.sh`, exit 0). Its tail shows `claude plugin validate --strict` passing. I did not find a test count in it.
- I ran only the named tests: `uv run --group dev pytest -q -k "brought_up_to_date_before or git_cant_bring_up or base_ignores_is_never or retried_fix_commit" tests/test_land.py` gave 4 passed, 267 deselected.

- NIT: tests/test_land.py: the retry test stubs `_say_fixed` with a lambda that returns a refusal string, which models a failure but not a process death after the amend. The `.fixed` marker path is the same either way. {tests S low}
