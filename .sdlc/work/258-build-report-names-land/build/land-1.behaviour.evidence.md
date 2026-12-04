# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f58685b0-c436-4158-97af-a00970a073e2
Task: land-review

### Call 1

Command:
    cd .sdlc/work/258-build-report-names-land && ls; cat intent.md | head -80; cat build/round-*.gate.md | tail -20; cat decisions.md 2>/dev/null | head -30; cd - >/dev/null; git diff --stat 3e96709f134adb2d2415d92846502a5efddebbd9...HEAD
Exit: 0
Output:
     .../reviews/round-2/behaviour.md                   |  32 ++
     .../reviews/round-2/code.md                        |   9 +
     .../reviews/round-2/docs.md                        |  12 +
     .../reviews/round-2/verified.md                    |   6 +
     .../runs/approver.sessions                         |   1 +
     .../runs/arbiter.sessions                          |   2 +
     .../258-build-report-names-land/runs/autopilot.md  |   6 +
     .../runs/builder.sessions                          |   1 +
     .../258-build-report-names-land/runs/costs.jsonl   |  14 +
     .../258-build-report-names-land/runs/land-step.md  |   7 +
     .../runs/land-times.jsonl                          |   1 +
     .sdlc/work/258-build-report-names-land/runs/mended |   3 +
     .../runs/reviewer-behaviour.sessions               |   3 +
     .../runs/reviewer-code.sessions                    |   2 +
     .../runs/reviewer-docs.sessions                    |   2 +
     .../work/258-build-report-names-land/runs/step.md  |   6 +
     plugins/factory/README.md                          |   6 +-
     plugins/factory/skills/build/SKILL.md              |  22 +-
     tests/test_skills.py                               |  15 +
     39 files changed, 1369 insertions(+), 11 deletions(-)

### Call 2

Command:
    git diff 3e96709f134adb2d2415d92846502a5efddebbd9...HEAD -- plugins tests; ls .sdlc/work/258-build-report-names-land/checks.md 2>&1; grep -n "^## Step 4" -A3 plugins/factory/skills/build/SKILL.md | head
Exit: 0
Output:
    +
    +
    +def test_the_build_report_names_land_before_ship() -> None:
    +    """258: a change the factory built lands with `/sdlc-factory:land`; build's overview and its
    +    Step 4 report name it first, and `/sdlc:ship` only after it, for what land refuses."""
    +    build = frontmatter.load(BY_ID["sdlc-factory:build"]).content
    +    step4 = " ".join(build.split("## Step 4")[1].split("\n## ")[0].split())
    +    overview = " ".join(
    +        build.split("**It ends before anything is committed.**")[1].split("\n\n")[0].split()
    +    )
    +    report = step4.split("When the person asks what's ready")[0]
    +    for name, text in (("step 4", step4), ("report", report), ("overview", overview)):
    +        assert "/sdlc-factory:land" in text, name
    +        first = text.index("/sdlc-factory:land")
    +        assert "/sdlc:ship" not in text[:first], name
    ls: .sdlc/work/258-build-report-names-land/checks.md: No such file or directory
    534:## Step 4 — Report it ready to land
    535-
    536-Say `NNN-slug is ready to land (READY|ESCALATE)`, leading with ESCALATE when that is the decision,
    537-and report: the depth it ran at and why, the rounds it took, each round's gate attempts and their

### Call 3

Command:
    uv run --group dev pytest tests/test_skills.py -q -k "land or step_4 or build" 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...............................................                          [100%]
    47 passed, 460 deselected in 2.39s

## Run 2

Session: 526775e4-1188-4999-b5e3-d1780e5f24de
Task: land-mend

### Call 1

Command:
    cat .sdlc/work/258-build-report-names-land/build/round-2.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/258-build-report-names-land/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    git diff --stat 3e96709f134adb2d2415d92846502a5efddebbd9...HEAD
Exit: 0
Output:
     .../reviews/round-2/behaviour.md                   |  32 ++
     .../reviews/round-2/code.md                        |   9 +
     .../reviews/round-2/docs.md                        |  12 +
     .../reviews/round-2/verified.md                    |   6 +
     .../runs/approver.sessions                         |   1 +
     .../runs/arbiter.sessions                          |   2 +
     .../258-build-report-names-land/runs/autopilot.md  |   6 +
     .../runs/builder.sessions                          |   1 +
     .../258-build-report-names-land/runs/costs.jsonl   |  14 +
     .../258-build-report-names-land/runs/land-step.md  |   7 +
     .../runs/land-times.jsonl                          |   1 +
     .sdlc/work/258-build-report-names-land/runs/mended |   3 +
     .../runs/reviewer-behaviour.sessions               |   3 +
     .../runs/reviewer-code.sessions                    |   2 +
     .../runs/reviewer-docs.sessions                    |   2 +
     .../work/258-build-report-names-land/runs/step.md  |   6 +
     plugins/factory/README.md                          |   6 +-
     plugins/factory/skills/build/SKILL.md              |  22 +-
     tests/test_skills.py                               |  15 +
     39 files changed, 1369 insertions(+), 11 deletions(-)

### Call 3

Command:
    cat .sdlc/work/258-build-report-names-land/spec.md .sdlc/work/258-build-report-names-land/checks.md 2>&1 | head -150
Exit: 0
Output:
    [31m[bat error][0m: '.sdlc/work/258-build-report-names-land/spec.md': No such file or directory (os error 2)
    [31m[bat error][0m: '.sdlc/work/258-build-report-names-land/checks.md': No such file or directory (os error 2)

### Call 4

Command:
    cat .sdlc/work/258-build-report-names-land/intent.md; git diff 3e96709f134adb2d2415d92846502a5efddebbd9...HEAD -- plugins tests
Exit: 0
Output:
    +++ b/tests/test_skills.py
    @@ -2603,3 +2603,18 @@ def test_ship_marks_every_step() -> None:
         skill = (ROOT / "skills" / "ship" / "SKILL.md").read_text(encoding="utf-8")
         plain = [m.group(0) for m in SHIP_STEP_RE.finditer(skill) if m.group(1) == "preflight"]
         assert sum(c.split("--shipping")[0].strip().endswith("<NNN>") for c in plain) >= 2, plain
    +
    +
    +def test_the_build_report_names_land_before_ship() -> None:
    +    """258: a change the factory built lands with `/sdlc-factory:land`; build's overview and its
    +    Step 4 report name it first, and `/sdlc:ship` only after it, for what land refuses."""
    +    build = frontmatter.load(BY_ID["sdlc-factory:build"]).content
    +    step4 = " ".join(build.split("## Step 4")[1].split("\n## ")[0].split())
    +    overview = " ".join(
    +        build.split("**It ends before anything is committed.**")[1].split("\n\n")[0].split()
    +    )
    +    report = step4.split("When the person asks what's ready")[0]
    +    for name, text in (("step 4", step4), ("report", report), ("overview", overview)):
    +        assert "/sdlc-factory:land" in text, name
    +        first = text.index("/sdlc-factory:land")
    +        assert "/sdlc:ship" not in text[:first], name

### Call 5

Command:
    uv run --group dev pytest tests/test_skills.py::test_the_build_report_names_land_before_ship -q
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 0.42s

