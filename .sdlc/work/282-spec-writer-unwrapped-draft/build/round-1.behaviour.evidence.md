# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8a260eaf-f082-4ba9-8d74-5c51d0f9d88a
Task: review

### Call 1

Command:
    cd .sdlc/work/282-spec-writer-unwrapped-draft && ls . build 2>/dev/null; cat intent.md; cat checks.md; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD origin/main 2>/dev/null || echo HEAD~1)
Exit: 0
Output:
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
    3a0763a File 2026-12-04-59, 2026-12-04-60
    485df65 Close 268-train-retries-index-lock
    15be73a A landing train waits out git's lock instead of calling it a refusal
     plugins/factory/agents/spec-writer.md | 10 ++++++----
     tests/test_factory_agent.py           |  9 +++++++++
     2 files changed, 15 insertions(+), 4 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/282-spec-writer-unwrapped-draft && git diff HEAD~0 --stat; git status --short; git diff; git diff 3a0763a -- plugins tests | head -60
Exit: 0
Output:
    diff --git a/tests/test_factory_agent.py b/tests/test_factory_agent.py
    index 700cccc..07fd2b8 100644
    --- a/tests/test_factory_agent.py
    +++ b/tests/test_factory_agent.py
    @@ -867,6 +867,15 @@ def test_split_draft_wrapped_edges(reply, expected) -> None:
         assert factory.split_draft(reply) == expected


    +def test_the_spec_writer_is_told_not_to_wrap_its_draft() -> None:
    +    """282: a wrapped draft is one shape away from a cut one, so the spec-writer's brief says to
    +    return the spec and its questions unwrapped, with at most a preamble line before the spec."""
    +    brief = (FACTORY_PY.parent.parent / "agents" / "spec-writer.md").read_text(encoding="utf-8")
    +    returned = " ".join(brief.split("## What you return", 1)[1].split())
    +    assert "never wrap the spec, or the questions, in a code fence" in returned
    +    assert "nothing before its opening `---` but an optional preamble line" in returned
    +
    +
     def test_the_spec_draft_is_written_whole_to_runs(tmp_path, capsys, claude, monkeypatch) -> None:
         """105 R1: the draft and its questions go to `runs/`, byte for byte; spec.md is untouched and
         the JSON names the files, never carrying the draft itself."""

### Call 3

Command:
    uv run --group dev pytest tests/test_factory_agent.py::test_the_spec_writer_is_told_not_to_wrap_its_draft -q -p no:cacheprovider -n0
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 0.06s

### Call 4

Command:
    cat .sdlc/work/282-spec-writer-unwrapped-draft/build/round-1.gate.md | head -12
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: 5759811ed8d403b4
    Exit: 0
    Seconds: 365.6
    Waited: 2221.4
    Tree: unchanged

