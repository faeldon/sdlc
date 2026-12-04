# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5a6d02d1-77c1-4e28-89e1-d8fa00bf88ca
Task: review

### Call 1

Command:
    cd .sdlc/work/246-own-files-and-readable-escalations && ls && cat intent.md && cat spec.md 2>/dev/null | head -80; cat build/round-1.gate.md | head -20; cat checks.md
Exit: 1
Output:
    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: 9e514612b604f159
    Exit: 0
    Seconds: 276.3
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
    [31m[bat error][0m: 'checks.md': No such file or directory (os error 2)

### Call 2

Command:
    cd .sdlc/work/246-own-files-and-readable-escalations && sed -n 80,200p spec.md; ls build; cd ../../..; git status --short | head
Exit: 0
Output:
    No invariant has to change.

    ## Alternatives rejected

    - **Leave an unclaimed untracked file out silently in a ship by hand.** A new test or module the
      person wrote would miss the commit unseen: the gate runs in the worktree, where the file still
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
     M docs/REFERENCE.md
     M plugins/factory/prompts/mend.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/land/SKILL.md
     M scripts/factory_records.py
     M scripts/sdlc.py
     M skills/ship/SKILL.md
     M skills/ship/behaviour.md

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py::test_ship_stages_an_untracked_file_only_when_added tests/test_sdlc.py::test_ship_refuses_an_untracked_file_nothing_claims_before_any_write tests/test_sdlc.py::test_an_added_path_that_is_not_an_unclaimed_untracked_file_refuses tests/test_sdlc.py::test_ship_adds_named_paths_only tests/test_preflight.py::test_preflight_lists_untracked_paths_outside_the_change tests/test_skills.py::test_ship_skill_names_untracked_and_add tests/test_land.py::test_land_commits_the_builds_new_file_and_leaves_a_stray tests/test_land.py::test_land_without_a_snapshot_refuses_an_untracked_path tests/test_factory_decisions.py::test_a_backticked_look_line_is_a_reason tests/test_factory_decisions.py::test_a_backticked_escalated_default_is_weighed tests/test_factory_loop.py::test_an_escalate_with_no_reason_it_reads_is_a_stop tests/test_factory_loop.py::test_an_escalate_with_one_look_reason_is_done 2>&1 | tail -15
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....................                                                     [100%]
    20 passed in 48.42s

### Call 4

Command:
    S=$(mktemp -d) && cd $S && git init -q -b main && git config user.email a@b.c && git config user.name t && echo x>a && git add a && git commit -qm init && P=<path-to-clone>/.claude/worktrees/246-own-files-and-readable-escalations/scripts/sdlc.py && uv run --quiet --script $P preflight --help 2>&1 | head -5; uv run --quiet --script $P ship --help 2>&1 | head -15
Exit: 0
Output:
                             [--bugs] [--closing N] [--split N] [--shipping]
                             id

    positional arguments:
    usage: sdlc.py ship [-h] [--leave PATH] [--add PATH] [--fixed IDS]
                        [--through ID]
                        id

    positional arguments:
      id            the 3-digit id, e.g. 001

    options:
      -h, --help    show this help message and exit
      --leave PATH  a path not to stage, to commit apart; repeatable
      --add PATH    an untracked file outside the change's folder to stage with
                    it; repeatable
      --fixed IDS   the findings a yes approved fixing, `F2,F4`: each must read
                    fixed
      --through ID  the highest finding id the question was asked over
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/246-own-files-and-readable-escalations

## Run 2

Session: 0ce1cf91-3ff6-42f3-9fd6-3714e9216658
Task: mend

### Call 1

Command:
    cat .sdlc/work/246-own-files-and-readable-escalations/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/246-own-files-and-readable-escalations/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py::test_ship_stages_an_untracked_file_only_when_added tests/test_sdlc.py::test_ship_refuses_an_untracked_file_nothing_claims_before_any_write tests/test_sdlc.py::test_an_added_path_that_is_not_an_unclaimed_untracked_file_refuses tests/test_sdlc.py::test_ship_adds_named_paths_only tests/test_preflight.py::test_preflight_lists_untracked_paths_outside_the_change tests/test_skills.py::test_ship_skill_names_untracked_and_add tests/test_land.py::test_land_commits_the_builds_new_file_and_leaves_a_stray tests/test_land.py::test_land_without_a_snapshot_refuses_an_untracked_path tests/test_factory_decisions.py::test_a_backticked_look_line_is_a_reason tests/test_factory_decisions.py::test_a_backticked_escalated_default_is_weighed tests/test_factory_loop.py::test_an_escalate_with_no_reason_it_reads_is_a_stop tests/test_factory_loop.py::test_an_escalate_with_one_look_reason_is_done
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....................                                                     [100%]
    20 passed in 13.72s

### Call 3

Command:
    ls .sdlc/work/246-own-files-and-readable-escalations; cat .sdlc/work/246-own-files-and-readable-escalations/checks.md 2>/dev/null
Exit: 1
Output:
    build
    decisions.md
    intent.md
    notes.md
    plan.md
    reviews
    runs
    spec.md

