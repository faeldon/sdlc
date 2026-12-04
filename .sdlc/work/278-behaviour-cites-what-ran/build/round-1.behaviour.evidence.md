# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 79b037d5-315e-4d6e-8168-51c159719604
Task: review

### Call 1

Command:
    cat .sdlc/work/278-behaviour-cites-what-ran/intent.md; ls .sdlc/work/278-behaviour-cites-what-ran .sdlc/work/278-behaviour-cites-what-ran/build; cat .sdlc/work/278-behaviour-cites-what-ran/build/round-1.gate.md | head -30; cat .sdlc/work/278-behaviour-cites-what-ran/checks.md; git diff --stat $(git merge-base HEAD main) HEAD
Exit: 0
Output:
    Last 80 lines of its output:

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
    [31m[bat error][0m: '.sdlc/work/278-behaviour-cites-what-ran/checks.md': No such file or directory (os error 2)

### Call 2

Command:
    git diff main...HEAD -- plugins tests | head -300
Exit: 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    git status --short; git diff HEAD -- plugins tests | head -300
Exit: 0
Output:
    +    assert (
    +        "A file you read with the Read tool is no command: name it in prose, never as a `$ ` line"
    +        in text
    +    )
    +    gate, evidence = text.index("## What you're given"), text.index("End with `## Evidence`")
    +    assert text.count("Read tool is no command") == 2, "said at the gate record and at Evidence"
    +    assert text.index("Read tool is no command") < text.index("## What to run"), gate
    +    assert text.rindex("Read tool is no command") > evidence
    diff --git a/tests/test_factory_depth.py b/tests/test_factory_depth.py
    index 324cb69..13a0f13 100644
    --- a/tests/test_factory_depth.py
    +++ b/tests/test_factory_depth.py
    @@ -429,7 +429,7 @@ def test_no_agent_prompt_lets_a_read_leave_its_exit_off() -> None:
                 assert "exactly as you ran it" in text, path.name
         assert owing == ["builder.md", "resolver.md", "reviewer-behaviour.md"], owing
         behaviour = " ".join((FACTORY / "agents" / "reviewer-behaviour.md").read_text("utf-8").split())
    -    assert "round-N.gate.md`, as you cite any command" in behaviour
    +    assert "round-N.gate.md` in a shell and cite it as you ran it" in behaviour
         mend = (FACTORY / "prompts" / "mend.md").read_text(encoding="utf-8")
         assert "exactly as you ran it" in mend

### Call 4

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_depth.py -k "file_read or cites_only or lets_a_read or parted or says_how" 2>&1 | tail -5; grep -rn "gate.md" plugins/factory/prompts plugins/factory/scripts/factory.py | grep -i "behav\|read" | head
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....                                                                     [100%]
    4 passed, 95 deselected in 32.43s
    plugins/factory/prompts/fix.md:10:The gate failed on round ${round}: read ${rel}/build/round-${round}.gate.md, fix what it shows, then report.

