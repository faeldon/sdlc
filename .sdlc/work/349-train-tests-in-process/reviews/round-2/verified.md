- KEPT: test: C1: .sdlc/work/349-train-tests-in-process/checks.md: the R10 check diffs from `git merge-base main HEAD`, so on a train-stacked commit it also sees earlier changes' edits under `scripts/` or `plugins/` and fails for work that isn't this change's; diff from this change's own base instead

## Notes

**Why I kept it**
- The R10 section of `checks.md` runs `git diff --name-only "$(git merge-base main HEAD)"` over `scripts`, `plugins`, `tests/test_adoption.py` and `tests/uv_run.py`.
- A train reruns the checks on each change's commit as stacked, before `main` moves (`land_verdict()` and `_accept_state()` in `plugins/factory/scripts/landing.py`; `accept_build()` in `factory.py` keys a committed change to its commit, so an earlier `PASS` isn't reused).
- The merge base is then `main`'s tip, so the diff includes every change stacked earlier. Many changes edit `scripts/` or `plugins/`, and `accept == "FAIL"` stops the landing with "ship it by hand".
- It is listed in `untouched`, but `checks.md` is this change's own new, untracked file (under `.sdlc/work/349-train-tests-in-process/`), so it isn't a pre-existing problem.

**For the rework**
- The suggested base (the parent of the first `main..HEAD` commit touching this change's folder, else `HEAD`) works for both cases: before the commit and after stacking.
- R11 uses the same merge base. It only fails if an earlier stacked change removes or renames a test in `tests/test_train.py` or `tests/test_land.py`. No change was asked for there, but the same base would fix it too.
- I didn't check whether the new command passes `read_only_command()`, which decides whether the build's precheck can run it unattended. Running it through that function would settle it.

**What I ran**
I only read files and ran `git status`, `git log` and `git merge-base`. I ran no tests and none of the `checks.md` commands, so the stacked-train failure comes from reading the code, not from reproducing it. The round 2 gate record shows attempt 2 `PASS` (`Scope: round`).
