# Evidence: build/land-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d8fe04ae-1448-457a-8e74-5797c0707ce8
Task: train-resolve

### Call 1

Command:
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' scripts/sdlc.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 2

Command:
    grep -n '^<<<<<<<\|^=======$\|^>>>>>>>\|^|||||||' scripts/sdlc.py | head; git status --short | head
Exit: 0
Output:
    A  .sdlc/work/254-stopped-run-assumed-decisions/build/land-1.behaviour.evidence.md
    A  .sdlc/work/254-stopped-run-assumed-decisions/build/land-1.evidence.md
    A  .sdlc/work/254-stopped-run-assumed-decisions/build/land-1.md
    A  .sdlc/work/254-stopped-run-assumed-decisions/build/round-1.behaviour.evidence.md
    A  .sdlc/work/254-stopped-run-assumed-decisions/build/round-1.evidence.md
    A  .sdlc/work/254-stopped-run-assumed-decisions/build/round-1.files
    A  .sdlc/work/254-stopped-run-assumed-decisions/build/round-1.gate.md
    A  .sdlc/work/254-stopped-run-assumed-decisions/build/round-1.md
    A  .sdlc/work/254-stopped-run-assumed-decisions/decision.md
    A  .sdlc/work/254-stopped-run-assumed-decisions/findings.md

### Call 3

Command:
    git status --short | grep -v '^A  .sdlc/work'; git diff --name-only --diff-filter=U; grep -c 'cmd_ship\|confirmed' scripts/sdlc.py; git diff HEAD --stat -- scripts/sdlc.py
Exit: 0
Output:
    AM .sdlc/work/254-stopped-run-assumed-decisions/runs/land-step.md
    AM .sdlc/work/254-stopped-run-assumed-decisions/runs/land-times.jsonl
    AM .sdlc/work/254-stopped-run-assumed-decisions/runs/resolver.sessions
    M  AGENTS.md
    M  docs/REFERENCE.md
    M  scripts/factory_records.py
    UU scripts/sdlc.py
    M  skills/ship/SKILL.md
    A  skills/ship/assumed.md
    M  skills/ship/factory.md
    M  tests/test_archive.py
    M  tests/test_modules.py
    M  tests/test_preflight.py
    A  tests/test_ship_ledger.py
    M  tests/test_skills.py
    scripts/sdlc.py
    33
     scripts/sdlc.py | 179 +++++++++++++++++++++++++++++++++++++++++++++++++-------
     1 file changed, 159 insertions(+), 20 deletions(-)

### Call 4

Command:
    grep -n '<<<<<<<\|>>>>>>>' scripts/sdlc.py | head; git ls-files -u scripts/sdlc.py
Exit: 0
Output:
    100644 ccfa4dec2cd1d5426b6ef48a762267c0204fb19b 1	scripts/sdlc.py
    100644 2796d85807d5bcb85a492b319c201327c9b7b8de 2	scripts/sdlc.py
    100644 b2f17806ce1cd124a299420cd4b831c7d145a52a 3	scripts/sdlc.py

### Call 5

Command:
    git diff 2796d858 -- scripts/sdlc.py | head -400 | grep '^[+-]' | grep -v '^+++\|^---' | head -300
Exit: 0
Output:
    +        ship_preview(
    +            f"{work_rel(root)}/{path.name}", found["entries"], rows, assumed, set(changed or [])
    +        )
    +    )
    +    arg(
    +        "--changed", action="append", default=[], metavar="D<n>",
    +        help="an open default the person changed; repeatable, with --question or --preview",
    +    ),
    -        return cmd_ship_preview(root, args.id)
    +        return cmd_ship_preview(root, args.id, args.changed)
    -            root, args.id, args.context, args.nits, args.closing, args.split, args.bugs
    +            root,
    +            args.id,
    +            args.context,
    +            args.nits,
    +            args.closing,
    +            args.split,
    +            args.bugs,
    +            args.changed,
    +    given += ["--changed"] if args.changed else []

### Call 6

Command:
    git diff 2796d858 -- scripts/sdlc.py | grep -c '^-[^-]'; git diff 2796d858 -- scripts/sdlc.py | grep '^-[^-]' | head -60; python3 -c "import ast;ast.parse(open('scripts/sdlc.py').read())"
Exit: 0
Output:
    -    surprise asks again."""
    -    return cmd_ship(root, args.id, args.leave, fixed, args.through, args.add)
    -    and the context docs its diff could have made wrong, each part as its own command gives it,
    -    for name in ("nits", "checks", "findings"):
    -    that ran and those skipped (`passes`, each applying pass's note line, `_passes_said()`), how to
    -    recover what a revert can't undo, the context update shown, the
    -                      closing: list[int], split: list[int], bugs: bool = False) -> int:  # fmt: skip
    -    what its diff touches, CI on the base's tip (`base_ci()`) and the review rounds in its ship
    -    marker (`review_rounds_of()`), which the script reads itself so the skill can't leave a
    -    sensitive path, a red base, a recommended fix or a round out. Writes no artifact, only the CI
    -    cache."""
    -def ship_preview(folder: str, findings: list[dict], rows: list[tuple[str, str, str | None]]) -> str:
    -    disposition, every path the diff touches (`<status> <path>`, a rename `R <old> → <new>`), and
    -    the stamp line for change `folder`, cut to `PREVIEW_LINES` (ship shows all of it above). The
    -    commit message comes before it, in the skill: the message is the model's, never the script's."""
    -def cmd_ship_preview(root: Path, ident: str) -> int:
    -    read as its question does. Writes nothing."""
    -    print(ship_preview(f"{work_rel(root)}/{path.name}", found["entries"], rows))
    -        return cmd_ship_preview(root, args.id)
    -            root, args.id, args.context, args.nits, args.closing, args.split, args.bugs

### Call 7

Command:
    uv run --group dev pytest -q -n auto tests/test_preflight.py tests/test_ship_ledger.py tests/test_archive.py tests/test_modules.py tests/test_skills.py 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 51%]
    ........................................................................ [ 59%]
    ........................................................................ [ 68%]
    ........................................................................ [ 76%]
    ........................................................................ [ 85%]
    ........................................................................ [ 93%]
    ....................................................                     [100%]
    844 passed in 36.06s

