# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2fc5ed91-012c-4c8d-9741-6ccb3f2d45f2
Task: land-review

### Call 1

Command:
    cat .sdlc/work/473-*/intent.md; ls .sdlc/work/473-*/ .sdlc/work/473-*/build; git diff --stat fe7dd9c544e7888af2d1245408309499d44b6667...HEAD
Exit: 0
Output:
     .../runs/machine-waits.jsonl                       |  40 +
     .../473-unsplit-citation-says-why/runs/owed.md     |   5 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   5 +
     .../473-unsplit-citation-says-why/runs/step.md     |   6 +
     plugins/factory/agents/builder.md                  |  10 +-
     plugins/factory/agents/resolver.md                 |  10 +-
     plugins/factory/agents/reviewer-behaviour.md       |   8 +-
     plugins/factory/prompts/mend.md                    |   2 +-
     plugins/factory/scripts/evidence.py                |  85 ++-
     tests/prompts/land-mend-evidence.txt               |   2 +-
     tests/prompts/land-reask-evidence.txt              |   2 +-
     tests/prompts/mend-behaviour.txt                   |   2 +-
     tests/prompts/mend-builder.txt                     |   2 +-
     tests/prompts/patch-mend-builder.txt               |   2 +-
     tests/prompts/reask-builder.txt                    |   2 +-
     tests/test_evidence_record.py                      |  77 ++
     38 files changed, 1642 insertions(+), 31 deletions(-)

### Call 2

Command:
    git diff fe7dd9c...HEAD -- plugins/factory/scripts/evidence.py tests/test_evidence_record.py; cat .sdlc/work/473-*/checks.md 2>&1 | head
Exit: 0
Output:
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
    (eval):1: no matches found: .sdlc/work/473-*/checks.md

### Call 3

Command:
    uv run --group dev pytest -q -n 2 tests/test_evidence_record.py -k "kept_whole or other_citations or evidence_prompts" 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 1.39s

