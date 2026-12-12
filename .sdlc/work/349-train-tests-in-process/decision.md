DECISION: ESCALATE

**Why:** The review rounds ran out with one change still kept: the R10 check in `checks.md` can fail a stacked landing because of other changes' edits. No reviewer reports a fault in the tests or docs the change delivers, and round 2's gate passed at round scope.

**Open items**
- `checks.md` R10 check diffs from `git merge-base main HEAD`, so a train that stacks this change on an earlier script or plugin edit fails it and stops at "ship it by hand" (raised by: test, round 2).

**Decisions to confirm**
- SETTLED: D1: the code settles it: `cmd_land()` opens `git_memo()` (`landing.py:1746`) and calls `_sdlc` inside it, so refusing there would refuse every `land` step; the real `_sdlc` empties the memo (`factory.py:7669`), as the stand-in does (`tests/in_process.py:191`), and `plan.md` records the departure from R5.
- SETTLED: D2: the code settles it: the extra names are the `factory = None` and `sdlc = None` bindings in the bound modules, and `RETIRED_KEYS` (`scripts/sdlc.py:11043`), an empty table that is only read, so none is a cache to reset.

**Reasons to escalate**
- ESCALATED: look: `.sdlc/work/349-train-tests-in-process/checks.md`: R10 check — it diffs from `main`'s tip on a train-stacked commit, so an earlier change's edit under `scripts/` or `plugins/` fails it; remove the section or give it this change's own base before landing.

## Reconsider the approach
Remove the R10 section from `checks.md` instead of building another round: it limits what this build could touch, not a behaviour a later revert would break, and both rounds' reviewers already found R10 met. Round 1 asked for R10 and R11 checks that could fail on uncommitted work, and round 2 found that the form chosen for R10 fails once stacked. The spec, the plan and the test design don't need to change.

If you keep the check, the test reviewer's replacement base is in `notes.md`. Nobody has checked that it passes the read-only command list. As it stands, the check should pass if this change lands with nothing stacked below it that edits those paths.

**For the person at ship**
- **Timing is the outcome still unproven.** The builder's profile puts about 10s of an 11s train test in `git` calls, so "at most half the test time" may be missed. Run both Verification measurements before treating the intent as met.
- **Look first at** `tests/in_process.py`, then `REAL_PROCESS_TESTS` and the autouse fixtures in the two test files.
- **`main` has moved on** with script and test changes. The landing's full gate is the first run of this change on top of them; a new module-level cache there would fail `test_every_module_cache_is_reset_or_named`.
- **Windows:** the two parity tests are newly marked `portable` and haven't run on Windows.
- **Published interfaces:** none touched.

- IMPACT: none — only tests, a pytest marker and contributor docs change; no script or host-facing behaviour does

- UNDONE: A train test's remaining time is git: profiled alone, `test_a_green_train_of_three_gates_once` made about 1,150 `git` calls (≈10s of its ≈11s), after this change took `uv`'s launches out. The Verification's "at most half" may need fewer git calls per step, which R10 keeps out of this change: a seed for the factory's scripts, if the person's measurement falls short. → seed: Fewer git calls per train step, if the test-time target is missed
- UNDONE: test: .sdlc/work/349-train-tests-in-process/checks.md: the R10 check ("No plugin script or adoption test changes") diffs from `git merge-base main HEAD`. That fails for reasons outside this change when a landing train stacks it on an earlier change. There `main` hasn't moved, so the merge base is main's tip and the diff includes every earlier stacked change's commits. One edit under `scripts/` or `plugins/` among them fails the rerun, and the landing stops with "ship it by hand". Diff from this change's own base instead: the parent of the first commit in `main..HEAD` that touches `.sdlc/work/349-train-tests-in-process`, or `HEAD` when there is none yet. For example: `first=$(git log --reverse --format=%H main..HEAD -- .sdlc/work/349-train-tests-in-process | head -n 1); base=${first:+$first^}; test -z "$(git diff --name-only "${base:-HEAD}" -- scripts plugins tests/test_adoption.py tests/uv_run.py)"`. → dropped: the fault is only in this change's own check, which no later change reruns, so nothing is left to do once it lands
