# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b8f7a22d-2259-4da5-9bd8-e0d80719c021
Task: review

### Call 1

Command:
    cd .sdlc/work/651-reviews-run-where-they-catch && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150 && cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
    grep -Ezq "the[[:space:]]+run's[[:space:]]+full-depth[[:space:]]+reviewers[[:space:]]+read[[:space:]]+its[[:space:]]+diff" plugins/factory/README.md plugins/factory/scripts/tuning.py && false
    grep -Ezq "the[[:space:]]+test[[:space:]]+reviewer[[:space:]]+at[[:space:]]+Tier[[:space:]]+2" plugins/factory/README.md plugins/factory/scripts/tuning.py && false
    grep -Ezq "screenshots[[:space:]]+match[[:space:]]+the[[:space:]]+base's" plugins/factory/README.md
    ```
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Worktree: c80b19e800cad32cfbbe6645fa688007a1c34cab
    Build: 8d590b12e6bb8996
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 554.8s, ended 2026-12-28T06:21:39Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && for p in "Tier[[:space:]]+2's[[:space:]]+add[[:space:]]+the[[:space:]]+test[[:space:]]+reviewer[[:space:]]+too" 'and[[:space:]]+"test"[[:space:]]+for[[:space:]]+a[[:space:]]+Tier[[:space:]]+2' "the[[:space:]]+run's[[:space:]]+full-depth[[:space:]]+reviewers[[:space:]]+read[[:space:]]+its[[:space:]]+diff" "the[[:space:]]+test[[:space:]]+reviewer[[:space:]]+at[[:space:]]+Tier[[:space:]]+2"; do echo "== $p"; grep -Ezc "$p" plugins/factory/README.md plugins/factory/scripts/tuning.py; done; grep -Ezc "screenshots[[:space:]]+match[[:space:]]+the[[:space:]]+base's" plugins/factory/README.md; git status --short | head; sed -n 150,400p .sdlc/work/651-reviews-run-where-they-catch/spec.md | head -60; echo $SDLC_CPUS
Exit: 0
Output:
    `REVIEWERS`. `patch_verdicts()` keeps `patch_review_due()` for whether a round is reviewed. When it
    is due, the roles are `raised_roles()`, or `cfg["reviewers"]` when that is empty. `_train_verdicts()`
    passes `raised_roles()` to `train_round_reviewers()`, which keeps the docs join and drops the by-path,
    red and due additions. Both kinds first check R7: `_patch_diff()`'s paths are empty, or the ask's
    `cause` is `gate` with no kept line. Then `roles` is `[]` and `review.why` says which. `patch_reviews()`
    and `patch_kept()` are unchanged: a stopped round's replies are read for whatever roles wrote them.

    **The light depth.** `light_reviewers()` drops `{"test"} if tier == 2`. `depth()`'s `beyond` leaves
    `test` out of the comparison (R11), as its docstring already promises for a Tier 2's own test
    reviewer. `tier` stays a parameter because R11 and callers read it. A run approved before this lands
    but not yet started hashes `light` in its digest (`RUN_KEYS`), so `start` asks for it again, as for
    any change to the base branch's config. A run under way reads the new panel at its next `verdicts`
    and expects fewer replies, never more.

    **The UI reviewers.** In `agent --task build`, for the first round of the change's first run, before
    the builder's session and under the same `shots` hold a UI review takes, `shots()` is called with the
    label `base` into a folder outside the `<label>/<role>/` shape. The guard uses
    `holding.named_paths()` over `[ui] paths`, `_changed_paths()` empty outside the change folders, and
    no base record already there. In `agent --task review` for `ui` or `ux` at a build round, after
    1

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && CPU=${SDLC_CPUS:-2}; uv run --group dev pytest -q -n $CPU tests/test_land.py::test_a_clean_full_depth_landing_runs_no_behaviour_review tests/test_land.py::test_the_landing_behaviour_review_still_runs_when tests/test_patch_round.py::test_a_patch_round_is_reviewed_by_the_roles_it_answers tests/test_patch_round.py::test_a_train_round_is_reviewed_by_its_kept_roles tests/test_patch_round.py::test_an_empty_or_gate_fault_patch_round_is_not_reviewed tests/test_factory_depth.py tests/test_factory_ui.py 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 54%]
    .............................................................            [100%]
    133 passed in 43.83s

