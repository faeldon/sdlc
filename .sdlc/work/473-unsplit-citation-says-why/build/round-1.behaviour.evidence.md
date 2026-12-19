# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b20ee15c-38b4-4106-9228-6a2b6724daf7
Task: review

### Call 1

Command:
    cd .sdlc/work/473-unsplit-citation-says-why && ls . build; cat intent.md; cat checks.md; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main) HEAD | tail -10
Exit: 75
Output:
    473-unsplit-citation-says-why: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 2

Command:
    cd .sdlc/work/473-unsplit-citation-says-why && ls . build; cat intent.md; cat checks.md; head -30 build/round-1.gate.md; git log --oneline -3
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
    789974b5 File 2026-12-19-30
    998d9f9e Close 467-fewer-files-per-test
    8e8f1855 Each test writes fewer files: an empty git template for every repo the suite makes, and a shared template repo only where it pays

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/473-unsplit-citation-says-why && git status --short; git diff HEAD --stat; grep -n "CITED_UNSPLIT\|def command_parts\|def whole_reason\|def evidence_problems" -r plugins/factory/scripts/evidence.py plugins/factory/scripts/*.py | head -30
Exit: 0
Output:
     tests/prompts/land-mend-evidence.txt         |  2 +-
     tests/prompts/land-reask-evidence.txt        |  2 +-
     tests/prompts/mend-behaviour.txt             |  2 +-
     tests/prompts/mend-builder.txt               |  2 +-
     tests/prompts/patch-mend-builder.txt         |  2 +-
     tests/prompts/reask-builder.txt              |  2 +-
     tests/test_evidence_record.py                | 77 +++++++++++++++++++++++++
     12 files changed, 173 insertions(+), 31 deletions(-)
    plugins/factory/scripts/evidence.py:121:(`CITED_UNSPLIT`): it names that call, the reason, and to run the command on its own. Only the
    plugins/factory/scripts/evidence.py:705:# Why `command_parts()` kept a call whole (473), named by `CITED_UNSPLIT`'s refusal.
    plugins/factory/scripts/evidence.py:716:def command_parts(command: str) -> list[tuple[str, str]]:
    plugins/factory/scripts/evidence.py:971:CITED_UNSPLIT = "which the script can't split into its commands"
    plugins/factory/scripts/evidence.py:1100:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    plugins/factory/scripts/evidence.py:1206:                            f"`{whole}`, {CITED_UNSPLIT} ({inside[1]}): run it on its own and "
    plugins/factory/scripts/evidence.py:121:(`CITED_UNSPLIT`): it names that call, the reason, and to run the command on its own. Only the
    plugins/factory/scripts/evidence.py:705:# Why `command_parts()` kept a call whole (473), named by `CITED_UNSPLIT`'s refusal.
    plugins/factory/scripts/evidence.py:716:def command_parts(command: str) -> list[tuple[str, str]]:
    plugins/factory/scripts/evidence.py:971:CITED_UNSPLIT = "which the script can't split into its commands"
    plugins/factory/scripts/evidence.py:1100:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    plugins/factory/scripts/evidence.py:1206:                            f"`{whole}`, {CITED_UNSPLIT} ({inside[1]}): run it on its own and "

### Call 4

Command:
    git diff HEAD -- plugins/factory/scripts/evidence.py tests/test_evidence_record.py
Exit: 0
Output:
    +    kept = _call(UNSPLIT[0][0], 0)
    +    assert _parted(tmp_path, "cat other.md", [kept], "behaviour") == [
    +        f"reviews/round-1/behaviour.md: `cat other.md`: the session never ran it; {ev.READ_NOT_RUN}"
    +    ]
    +    for piece in ("run pytest -q t", "q t.py"):
    +        found = _parted(tmp_path, piece, [kept])
    +        assert len(found) == 1 and ev.CITED_UNSPLIT not in found[0], (piece, found)
    +        assert ev.CITED_NEVER_RAN in found[0], (piece, found)
    +    found = _parted(tmp_path, "ls", [_call(f"{PYTEST} 2>&1 | tail -5", 0)])
    +    assert found == ["build/round-1.md: `ls`: the session never ran it"], found
    +
    +
    +def test_the_evidence_prompts_say_never_inside_a_substitution() -> None:
    +    """473: the builder's, the behaviour check's and the resolver's prompts and the evidence mend
    +    each say to run a command they will cite never inside a substitution, subshell or background
    +    job."""
    +    said = "never inside a substitution, a subshell or a background job"
    +    for path in (*(AGENTS / n for n in ("builder.md", "reviewer-behaviour.md", "resolver.md")),
    +                 AGENTS.parent / "prompts" / "mend.md"):  # fmt: skip
    +        assert said in " ".join(path.read_text(encoding="utf-8").split()), path.name

### Call 5

Command:
    SDLC_CPUS=2 uv run --group dev pytest tests/test_evidence_record.py -q -n 2 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...

    ........................................................................ [ 78%]
    ....................                                                     [100%]
    92 passed in 32.33s

