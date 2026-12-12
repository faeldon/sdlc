# Notes

- [x] A train test's remaining time is git: profiled alone, `test_a_green_train_of_three_gates_once` → seed: 2026-12-13-1
  made about 1,150 `git` calls (≈10s of its ≈11s), after this change took `uv`'s launches out.
  The Verification's "at most half" may need fewer git calls per step, which R10 keeps out of
  this change: a seed for the factory's scripts, if the person's measurement falls short.

- [x] test: .sdlc/work/349-train-tests-in-process/checks.md: the R10 check ("No plugin script or adoption test changes") diffs from `git merge-base main HEAD`. That fails for reasons outside this change when a landing train stacks it on an earlier change. There `main` hasn't moved, so the merge base is main's tip and the diff includes every earlier stacked change's commits. One edit under `scripts/` or `plugins/` among them fails the rerun, and the landing stops with "ship it by hand". Diff from this change's own base instead: the parent of the first commit in `main..HEAD` that touches `.sdlc/work/349-train-tests-in-process`, or `HEAD` when there is none yet. For example: `first=$(git log --reverse --format=%H main..HEAD -- .sdlc/work/349-train-tests-in-process | head -n 1); base=${first:+$first^}; test -z "$(git diff --name-only "${base:-HEAD}" -- scripts plugins tests/test_adoption.py tests/uv_run.py)"`. → dropped: the fault is only in this change's own check, which no later change reruns, so nothing is left to do once it lands
