# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4ca7c58b-9c59-49f3-a0bf-81d155f6d730
Task: land-review

### Call 1

Command:
    git diff 463bd540fd844814ccb76363416e4b5ef599f0e8...HEAD --stat && cat .sdlc/work/608-grilling-marks-a-spike/intent.md && ls .sdlc/work/608-grilling-marks-a-spike .sdlc/work/608-grilling-marks-a-spike/build
Exit: 0
Output:
    decisions.md
    entries.md
    findings.md
    intent.md
    notes.md
    plan.md
    reviews
    runs
    spec.md

    .sdlc/work/608-grilling-marks-a-spike/build:
    land-1.gate.md
    land-2.gate.md
    land-accept.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/608-grilling-marks-a-spike/.sdlc/work/608-grilling-marks-a-spike && cat checks.md build/land-2.gate.md | head -120; cat reviews/round-1/behaviour.md | head -50; git status --short | head
Exit: 0
Stages: 0 0
Output:
    `uv run --group dev pytest -q -n 2 tests/test_factory_seed.py tests/test_factory_spike.py -k "spike or marks"`

    All 62 tests passed. They cover the spec's R2–R8 requirements: the reader pinned to the idea skill's template, the shapes a model writes, `seed`'s `spikes`, the offer writing nothing, `--without-spike` and the other ways on, the GitHub-issu

    I also read the diff against the spec's R1, R9, R10 and R11. The prose edits are all in place:

    - the template bullet in `skills/idea/SKILL.md`;
    - the rule, the feasibility stop and the filing note in `skills/idea/grill.md`;
    - the `spike_offer` paragraph in `plugins/factory/skills/build/seed.md`;
    - the notes paragraph and build row in `docs/REFERENCE.md`;
    - the seed paragraph and spike bullet in `plugins/factory/README.md`;
    - the two rewritten comments above `SEED_NOTES` and `FILED_NOTES`.
     M build/land-accept.md
     M runs/land-step.md
     M runs/land-times.jsonl
     M runs/machine-use.jsonl
     M runs/reviewer-behaviour.sessions
     M runs/session-start.jsonl
    ?? build/land-2.gate.md

### Call 3

Command:
    git diff 463bd540fd844814ccb76363416e4b5ef599f0e8...HEAD -- plugins/factory/scripts/factory.py skills plugins/factory/skills scripts
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: auto mode reviewed this call without its leading cd, and the shell has moved since, so the review does not cover what would run. This is not a judgment)
Output:
    The server-side auto mode classifier gave no verdict for Bash: auto mode reviewed this call without its leading cd, and the shell has moved since, so the review does not cover what would run. This is not a judgment that the action is unsafe

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/608-grilling-marks-a-spike && git diff 463bd540fd844814ccb76363416e4b5ef599f0e8...HEAD -- plugins/factory/scripts/factory.py skills plugins/factory/skills scripts
Exit: 0
Output:
    +  all:** the grilling stops there, and nothing is filed. Say so, naming the decision and what
    +  would settle it: the person settles it by trying, in a session of their own, then runs
    +  `/sdlc:idea` again with what that showed. A spike on a filed seed, `/sdlc-factory:spike <id>`,
    +  is there only with the factory enabled, and only once the seed is filed.

     A grilling that shows the idea describes something already broken stops there: it is a bug, and
     `/sdlc:bug` files it, as Step 1 says. One that shows an open entry already covers it goes back to
    @@ -79,7 +93,11 @@ approves. Step 3's row for a grilling keeps three kinds of line apart:
     - each decision the person settled, as theirs, a bare yes to a recommendation included;
     - each fact an agent looked up, as looked up, with its path;
     - each decision still open, its recommendation written as a recommendation, never as the
    -  person's.
    +  person's; one only trying could settle keeps its mark, the bullet opening with `(needs a
    +  spike: <what would settle it>)`, as Step 3's template shows. One the person decided in a round
    +  is decided, with no mark. The mark is only a line in the notes, which the WAIT approves with
    +  the rest; with the factory enabled, `/sdlc-factory:build <id>` offers the spike before its
    +  spec.

     When the settled tree shows several things that could each be built and landed alone, Step 3
     recommends the split, saying why.

### Call 5

Command:
    SDLC_CPUS=${SDLC_CPUS:-2} uv run --group dev pytest -q -n 2 tests/test_factory_seed.py tests/test_factory_spike.py -k "spike or marks" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..............................................................           [100%]
    62 passed in 13.37s

