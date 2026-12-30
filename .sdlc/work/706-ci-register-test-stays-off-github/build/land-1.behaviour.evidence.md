# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f6f2b7e0-c6d6-4e63-8b76-23c74d91e76e
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/706-ci-register-test-stays-off-github; git diff e6999be423373ff3d760f49a1fe9e803dd179589...HEAD --stat; cat .sdlc/work/706-*/intent.md; ls .sdlc/work/706-*/ .sdlc/work/706-*/build; cat .sdlc/work/706-*/checks.md
Exit: 1
Output:
    issues it reads nothing from GitHub: it skips with a reason saying entries are checked when they
    are filed (`inbox-commit`'s `entry_problems()`), or asserts only what can be read offline. Look for
    any other test that reads this repo's live register the same way and treat it alike. Prove it by
    running the test with `gh` off `PATH` and `GH_TOKEN` unset.
    .sdlc/work/706-ci-register-test-stays-off-github/:
    build
    decision.md
    findings.md
    intent.md
    reviews
    runs

    .sdlc/work/706-ci-register-test-stays-off-github/build:
    land-1.gate.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md
    (eval):1: no matches found: .sdlc/work/706-*/checks.md

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/706-ci-register-test-stays-off-github; git diff e6999be423373ff3d760f49a1fe9e803dd179589...HEAD -- tests/test_nits.py; cat .sdlc/work/706-*/build/round-1.gate.md .sdlc/work/706-*/build/land-1.gate.md; grep -rn "nit_entries\|inbox_entries\|register_of" tests/*.py | grep -n "ROOT" | head
Exit: 0
Stages: 0 0 0
Output:
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: hooks (1), skills (9)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/706-ci-register-test-stays-off-github/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    20:tests/test_nits.py:209:    nits, problems = sdlc.nit_entries(ROOT)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/706-ci-register-test-stays-off-github; mkdir -p /tmp/nogh && for t in uv git python3; do ln -sf "$(command -v $t)" /tmp/nogh/$t; done; env -u GH_TOKEN -u GITHUB_TOKEN PATH=/tmp/nogh:/usr/bin:/bin uv run --group dev pytest tests/test_nits.py -q -rs 2>&1 | tail -8; PATH=/tmp/nogh:/usr/bin:/bin command -v gh; grep -n "register" -A3 .sdlc/config.toml | head
Exit: 0
Output:
    .........s....                                                           [100%]
    =========================== short test summary info ============================
    SKIPPED [1] tests/test_nits.py:205: the register is on GitHub issues, which the suite never reads: inbox-commit's entry_problems() checks each entry as it is filed
    13 passed, 1 skipped in 1.96s
    60:# lock, the register's own code (which close files through) and the factory's landing are where a
    61-# mistake costs a host's work or history.
    62-sensitive = [
    63-  ".claude-plugin/",
    --
    70:  "scripts/register_file.py",
    71:  "scripts/register_github.py",
    72-  "plugins/factory/scripts/landing.py",
    73-  "plugins/factory/scripts/autopilot.py",
    74-  "plugins/factory/scripts/train.py",

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/706-ci-register-test-stays-off-github; grep -nE "(inbox_entries|nit_entries|register_of|entries\()\(?(ROOT|REPO)" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_findings.py:137:    found = sdlc.findings_entries(ROOT / "templates")
    tests/test_nits.py:209:    nits, problems = sdlc.nit_entries(ROOT)

