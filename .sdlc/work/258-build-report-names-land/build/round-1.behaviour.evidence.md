# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 734a1005-3e54-4c8e-bbe1-f5b3501526ca
Task: review

### Call 1

Command:
    cd .sdlc/work/258-build-report-names-land && ls . build; cat intent.md; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main)..HEAD
Exit: 0
Output:
          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
    ada30d5 File 2026-12-04-31
    5b06617 File 2026-12-04-29, 2026-12-04-30
    4f994f6 Update 2026-12-04-10, 2026-12-04-12, 2026-12-04-13, 2026-12-04-14, 2026-12-04-15, 2026-12-04-16, 2026-12-04-17

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/258-build-report-names-land && git status --short | head; git diff HEAD --stat; git diff HEAD -- plugins tests | head -150
Exit: 0
Output:
    +++ b/tests/test_skills.py
    @@ -2559,3 +2559,18 @@ def test_ship_marks_every_step() -> None:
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

### Call 3

Command:
    uv run --group dev pytest tests/test_skills.py::test_the_build_report_names_land_before_ship -q -p no:xdist 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 0.10s

### Call 4

Command:
    cat .sdlc/work/258-build-report-names-land/build/round-1.gate.md | head -12
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: da1f1c43c6ae574f
    Exit: 0
    Seconds: 367.0
    Waited: 697.1
    Tree: unchanged

