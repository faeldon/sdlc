# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0707ddc1-ddbc-4902-a5ff-10cf67ac589b
Task: review

### Call 1

Command:
    cd .sdlc/work/275-landing-question-sets-impact && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -20
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: 0a2d2b58467b0648
    Exit: 0
    Seconds: 413.9
    Waited: 289.8
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/275-landing-question-sets-impact && sed -n 80,200p .sdlc/work/275-landing-question-sets-impact/spec.md; uv run --group dev pytest -q -k "impact" tests/test_land.py tests/test_train.py tests/test_metrics.py 2>&1 | tail -15
Exit: 0
Output:
    ## Verification

    - `uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_metrics.py tests/test_skills.py`
      should be all green, with the R1–R9 tests among them.
    - `./check.sh` should exit 0: ruff, format check, the full pytest run and
      `claude plugin validate --strict` all clean.
    - `rg -n "yes, with a fix" plugins/ README.md` should print nothing.
    - **The person's check (unattended runs can't do it):** in a host or scratch repo with two ready
      factory changes, one whose approver proposed `major`:
      1. Run `/sdlc-factory:land`.
      2. Check the dialog's preview shows `Impact: major (its approver's)`.
      3. Answer `yes, with a change` with `<NNN> as minor`.
      4. After the train lands, check that the change's commit (`git log --format=%B -1 <its commit>`)
         ends `Sdlc-Landed: by=person impact=minor proposed=major`, and that its `intent.md` reads
         `impact: minor`.
      5. Check the other change's commit has no `impact=` and carries its approver's impact.
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...............                                                          [100%]
    15 passed, 518 deselected in 48.70s

### Call 3

Command:
    rg -n "yes, with a fix" plugins/ README.md; uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_metrics.py tests/test_skills.py -n auto 2>&1 | tail -5
Exit: 0
Output:
    Command did not complete within its 120s timeout and was moved to the background (ID: bmkkyygn5). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-275-landing-question-sets-impact

### Call 4

Command:
    rg -n "yes, with a fix" plugins/ README.md; echo rg=$?; for i in $(seq 50); do test -s /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-275-landing-question-sets-impact/0707ddc1-ddbc-4902-a5ff-10cf67ac589b/tasks/bmkkyygn5.output && break; sleep 2; done; cat /private/tmp/claude-501/*/*/tasks/bmkkyygn5.output | tail -5
Exit: 0
Output:
    rg=1

### Call 5

Command:
    for i in $(seq 55); do test -s /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-275-landing-question-sets-impact/0707ddc1-ddbc-4902-a5ff-10cf67ac589b/tasks/bmkkyygn5.output && break; sleep 2; done; tail -5 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-275-landing-question-sets-impact/0707ddc1-ddbc-4902-a5ff-10cf67ac589b/tasks/bmkkyygn5.output
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    F=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-275-landing-question-sets-impact/0707ddc1-ddbc-4902-a5ff-10cf67ac589b/tasks/bmkkyygn5.output; for i in $(seq 55); do test -s $F && break; sleep 2; done; tail -5 $F
Exit: 0
Output:
    ........................................................................ [ 96%]
    ..........................s.....                                         [100%]
    1039 passed, 1 skipped in 425.45s (0:07:05)

    [exited with code 0]

## Run 2

Session: 953d163d-3516-4ffe-a848-130a100fbb14
Task: mend

### Call 1

Command:
    cat .sdlc/work/275-landing-question-sets-impact/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/275-landing-question-sets-impact/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    ls .sdlc/work/275-landing-question-sets-impact; git log --oneline -3; git diff --stat $(git merge-base HEAD origin/HEAD 2>/dev/null || echo HEAD~1) HEAD
Exit: 0
Output:
    build
    intent.md
    plan.md
    reviews
    runs
    spec.md
    3a0763a File 2026-12-04-59, 2026-12-04-60
    485df65 Close 268-train-retries-index-lock
    15be73a A landing train waits out git's lock instead of calling it a refusal

### Call 3

Command:
    git status --short | head -30; ls .sdlc/work/275-landing-question-sets-impact/build; ls .sdlc/work/275-landing-question-sets-impact/checks.md
Exit: 1
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M scripts/metrics.py
     M tests/test_land.py
     M tests/test_metrics.py
     M tests/test_train.py
    ?? .sdlc/work/275-landing-question-sets-impact/
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    ls: .sdlc/work/275-landing-question-sets-impact/checks.md: No such file or directory

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py tests/test_train.py tests/test_metrics.py -k "impact or yes_with or question or shown or landed" 2>&1 | tail -15
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...............................................                          [100%]
    47 passed, 486 deselected in 163.99s (0:02:43)

### Call 5

Command:
    rg -n "yes, with a fix" plugins/ README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py tests/test_train.py tests/test_metrics.py -k "impact or yes_with or question or shown or landed"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...............................................                          [100%]
    47 passed, 486 deselected in 87.01s (0:01:27)

