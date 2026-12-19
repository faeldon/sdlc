# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f8f7bb4b-74c7-4ec9-a54b-e57ad82d84f3
Task: review

### Call 1

Command:
    cd .sdlc/work/478-agent-park-loose-ends && ls . build; cat intent.md | head -80; cat build/round-1.gate.md | head -30
Exit: 75
Output:
    478-agent-park-loose-ends: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 2

Command:
    git log --oneline -3; git diff --stat $(git merge-base HEAD main)..HEAD | tail -15
Exit: 0
Output:
    4339791b File 2026-12-19-36
    ed293950 Close 473-unsplit-citation-says-why
    90403783 A citation inside a call the evidence check can't split says so, and what to run instead

### Call 3

Command:
    ls .sdlc/work/478-agent-park-loose-ends .sdlc/work/478-agent-park-loose-ends/build
Exit: 0
Output:
    .sdlc/work/478-agent-park-loose-ends:
    build
    intent.md
    plan.md
    runs

    .sdlc/work/478-agent-park-loose-ends/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 4

Command:
    git diff HEAD -- plugins/factory/scripts | head -200
Exit: 0
Output:
    +    `rnd` leaves a park another reviewer of that round wrote, its `ROLE:` not `role` (478): that
    +    reviewer's own session removes it, or `verdicts --record` once it is stale."""
         path = folder / factory.PARKED
         try:
    -        park = read_park(path.read_text(encoding="utf-8"))
    +        text = path.read_text(encoding="utf-8")
         except (OSError, UnicodeDecodeError):
             return
    -    if park is not None and park["step"] == "agent":
    -        path.unlink(missing_ok=True)
    +    park = read_park(text)
    +    if park is None or park["step"] != "agent":
    +        return
    +    owner = next((m.group(1) for m in map(factory.ROLE_RE.match, text.splitlines()) if m), None)
    +    if task == "review" and owner and owner != role and park["round"] == rnd:
    +        return
    +    path.unlink(missing_ok=True)


     def _pause(seconds: float) -> None:

### Call 5

Command:
    uv run --group dev pytest tests/test_autopilot.py::test_a_parked_build_step_takes_no_snapshot tests/test_factory_park.py::test_a_sibling_reviewer_leaves_the_park_and_it_counts_on -q -n 1
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....                                                                     [100%]
    4 passed in 33.92s

