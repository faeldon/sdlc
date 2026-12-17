# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0bd8412c-298e-43dc-a916-d8b2a21e68d2
Task: review

### Call 1

Command:
    cd .sdlc/work/427-green-slow-gate-reused-past-a-landing-fix && ls -R . && cat intent.md spec.md checks.md decisions.md build/round-2.gate.md 2>/dev/null
Exit: 1
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/427-green-slow-gate-reused-past-a-landing-fix/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    git log --oneline -15 && git status --short && git diff main...HEAD --stat
Exit: 0
Output:
    3ad16418 Retire 2026-12-10-6
    3cc8fadf Retire 2026-11-10-2
    2f1c57e7 Retire 2026-10-26-13
    8c40df03 File 2026-12-17-20
    6e97022d Close 424-powershell-fixture-captured-and-refusals-read-by-marker
    7fbade87 The PowerShell stream fixture is a real capture, and a harness refusal is read by its marker
    2b33df48 Close 425-rule-matcher-drift-said-and-heredoc-bodies-scanned
    03834732 A newer claude's rule matching is flagged before it's trusted, and the guard scans a quoted heredoc line by line
    42006ecf Close 422-landing-robustness-undo-first-ignored-digest-checks-proof
    249eaa0e The train records its undo before it moves a branch, ignored files never move a build's digest, and the arbiter counts a checks.md proof
    83ace86d Close 421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits
    3e5dd208 An unrun reply is guarded and shown as unrun, and reading a held change keeps its hold while it waits
    6f0a2d24 Close 423-stopping-nits-carried-powershell-writes-counted-nits-read-once
    1e57ace6 A nit that predicts a stop is carried, PowerShell's file writes are counted, and open-seed reads the nits once
    2b2b7a08 Close 420-scratch-repos-never-gc-and-git-failures-say-why
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M tests/test_train.py
    ?? .sdlc/work/427-green-slow-gate-reused-past-a-landing-fix/

### Call 3

Command:
    git diff; cat .sdlc/work/427-green-slow-gate-reused-past-a-landing-fix/build/round-2.md
Exit: 0
Output:
    - `test_a_rerun_commit_that_lands_clears_the_trains_refusal`
    - `test_a_refused_commit_whose_stray_is_removed_commits`
    - `test_a_refusal_with_nothing_changed_stays_an_eject_naming_it`

    Lint didn't flag the duplicate name.

    **Fix:** I renamed mine to `_build_failed` and changed its one use, in `test_an_earlier_build_the_reuse_cant_take_runs_it_in_full`. Nothing else changed: `landing.py`, the docs, `plan.md` and `notes.md` are as they were.

    **Tests run by name:** the four that failed plus all 13 of this change's tests, 17 passed. Lint and format checks on the test file are clean.

    No new decisions. D1 from round 1 still stands.

    - UNTESTABLE: none

    ## Evidence

    ```
    $ uv run --group dev pytest -q -n 1 tests/test_train.py -k "sed_backup_is_named or rerun_commit_that_lands_clears or refused_commit_whose_stray or refusal_with_nothing_changed or docs_only_fix_reuses or green_build_cant_cover or no_reuse_wi
    $ uv run --group dev ruff check tests/test_train.py && uv run --group dev ruff format --check tests/test_train.py
    ```

### Call 4

Command:
    uv run --group dev pytest -v -p no:cacheprovider -n 1 tests/test_train.py -k "docs_only_fix_reuses or green_build_cant_cover or no_reuse_without or reuse_cant_take or stack_matches_only or says_a_build_was_reused"
Exit: 0
Output:
    tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[changed-batch]
    [gw0] [ 38%] PASSED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[changed-batch]
    tests/test_train.py::test_no_reuse_without_a_valid_build_when[when-unset]
    [gw0] [ 46%] PASSED tests/test_train.py::test_no_reuse_without_a_valid_build_when[when-unset]
    tests/test_train.py::test_no_reuse_without_a_valid_build_when[bad-regex]
    [gw0] [ 53%] PASSED tests/test_train.py::test_no_reuse_without_a_valid_build_when[bad-regex]
    tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[unvouched]
    [gw0] [ 61%] PASSED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[unvouched]
    tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[failed]
    [gw0] [ 69%] PASSED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[failed]
    tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[other-command]
    [gw0] [ 76%] PASSED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[other-command]
    tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[itself-reused]
    [gw0] [ 84%] PASSED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[itself-reused]
    tests/test_train.py::test_a_stack_matches_only_the_same_changes_in_the_same_order
    [gw0] [ 92%] PASSED tests/test_train.py::test_a_stack_matches_only_the_same_changes_in_the_same_order
    tests/test_train.py::test_train_run_says_a_build_was_reused
    [gw0] [100%] PASSED tests/test_train.py::test_train_run_says_a_build_was_reused

    ============================= 13 passed in 54.59s ==============================

