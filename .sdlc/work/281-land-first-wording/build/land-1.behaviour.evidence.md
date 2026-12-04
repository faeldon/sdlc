# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3c75b353-c6a9-458a-bb68-c3ee01bcbe84
Task: land-review

### Call 1

Command:
    git diff 575b71d2fdb918590b23bf50ad5d0516a71eb2a2...HEAD --stat && cat .sdlc/work/281-land-first-wording/intent.md && cat .sdlc/work/281-land-first-wording/build/land-1.md | head -50; ls .sdlc/work/281-land-first-wording/ .sdlc/work/281-land-first-wording/build
Exit: 0
Output:
    $ uv run --group dev pytest -q tests/test_skills.py
    .sdlc/work/281-land-first-wording/:
    build
    decision.md
    entries.md
    findings.md
    intent.md
    notes.md
    plan.md
    reviews
    runs

    .sdlc/work/281-land-first-wording/build:
    land-1.evidence.md
    land-1.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 2

Command:
    git diff 575b71d2fdb918590b23bf50ad5d0516a71eb2a2...HEAD -- README.md plugins skills tests; grep -n "<<<<<<<\|>>>>>>>" plugins/factory/skills/land/SKILL.md; head -5 plugins/factory/skills/land/SKILL.md; uv run --group dev pytest -q tests/test_skills.py 2>&1 | tail -3
Exit: 0
Output:
    +    ]
    +    for path in paths:
    +        text = " ".join(path.read_text(encoding="utf-8").split())
    +        found = SHIP_HAND_OFF_RE.findall(text)
    +        assert not found, f"{path.relative_to(ROOT)}: {found}"
    +    build = frontmatter.load(BY_ID["sdlc-factory:build"])["description"]
    +    readme = " ".join((ROOT / "README.md").read_text(encoding="utf-8").split())
    +    bullet = readme.split("**The factory** (`sdlc-factory`).")[1].split(" - **")[0]
    +    for name, text in (("build's description", build), ("README's factory bullet", bullet)):
    +        land = text.index("/sdlc-factory:land")
    +        assert "/sdlc:ship" in text[land:], name
    +        assert "/sdlc:ship" not in text[:land], name
    ---
    name: land
    description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed or the one the person gives, its acceptance checks and skills' cases run, its undone notes carried or
    argument-hint: "[NNN… — the ready changes to land; every one when none is named]"
    allowed-tools:
    ........................................................................ [ 99%]
    .....                                                                    [100%]
    509 passed in 1.10s

