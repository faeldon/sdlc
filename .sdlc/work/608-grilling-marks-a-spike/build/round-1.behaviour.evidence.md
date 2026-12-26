# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 67d59070-63f4-4381-8be0-8ee17089f054
Task: review

### Call 1

Command:
    cd .sdlc/work/608-grilling-marks-a-spike && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150
Exit: 0
Stages: 0 0
Output:
    - **Let the spec-writer, or the skill, find unsettled questions in the prose.** That is what happens now: a guess, raised again. The intent asks for a fact the script reads.
    - **Match a spike to the question it answers by its words.** Findings are free prose. Position, inside one seed's notes, already gives the order, since the spike only appends.
    - **Compare a spike's date with the date the line was filed** (the intent's third recommendation). A line carries no filing date. Position gives the same order with nothing added to the line.
    - **Read marks only under a `## Still open` heading.** A model varies headings. The tag at a bullet's start, outside a fence, is narrow enough, and a false mark costs one `go on`.
    - **The subtraction: drop the *Still open* recommendations, or let the spec-writer try things itself.** The recommendations are what the person reads at filing. The spec-writer has no `Bash` or `Write`, by design (agents that judge don't wr
    - **Spike an unfiled idea with `/sdlc-factory:spike`.** The spike takes a register id and appends to the filed notes. Making it work before filing is a change to the spike of its own, so the feasibility case stops the filing instead (R10).
    - **Have autopilot hold a seed with an unanswered mark.** Autopilot may not read the notes, and it never runs a spike. That would be a change to autopilot's own contract.

    ## Verification

    - `./check.sh`: ruff, the format check, pytest and `claude plugin validate --strict`, all green. That includes `tests/test_factory_seed.py`, `tests/test_factory_spike.py`, `tests/test_skills.py` and `test_nothing_else_names_the_notes`.
    - `uv run --group dev pytest -q tests/test_factory_seed.py -k "spike or marks"`: the new tests for R2–R8 pass.
    - `uv run --group dev pytest -q -m portable`: the reader's tests pass on the Windows job's selection.
    - `factory.py accept` on the change: each *checks.md* section exits 0.
    - The person's, by hand:
      1. Grill an idea with a question that only trying settles, and see the tagged line in the filing preview.
      2. Run `/sdlc-factory:build <id>` and see the offer, with no seed folder made.
      3. Run `/sdlc-factory:spike <id>` in a second session.
      4. Run `/sdlc-factory:build <id>` again and see the question's `⚠ ` line naming the spike's day.
    - The person's: `sdlc.py run-cases`, a paid run, if a skill case for idea or build is added or changed.

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/608-grilling-marks-a-spike && cat .sdlc/work/608-grilling-marks-a-spike/checks.md; head -30 .sdlc/work/608-grilling-marks-a-spike/build/round-1.gate.md; cat .sdlc/work/608-grilling-marks-a-spike/decisions.md | head -20; git status --short | head -20
Exit: 0
Stages: 0 0
Output:
    Last 80 lines of its output:

        its output went to the session that ran the check
    # Decisions

    - [ ] D1 (builder round 1, default): Leave `--without-spike` out of the build skill's `argument-hint`, named only in `seed.md` and the docs? Going ahead with that unless told otherwise.
      - OPTION: leave it out — the skill stays under its byte budget; someone reading the hint won't see the flag
      - OPTION: name it and cut ~60 bytes elsewhere in `SKILL.md` — the flag is visible; this means editing unrelated skill prose in this change
      - WHY: the spec doesn't ask for the hint, and a cut elsewhere is outside this change's scope
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/seed.md
     M scripts/run_records.py
     M skills/idea/SKILL.md
     M skills/idea/grill.md
     M tests/test_factory_seed.py
     M tests/test_factory_spike.py
    ?? .sdlc/work/608-grilling-marks-a-spike/

### Call 3

Command:
    git diff -U0 skills plugins/factory/skills docs plugins/factory/README.md scripts/run_records.py | grep '^[+-]' | head -150; grep -n "reads two fixed shapes" plugins/factory/scripts/factory.py scripts/run_records.py
Exit: 0
Output:
    +recommendation and is marked in the round with what would settle it, so the person can still
    +decide it there:
    +
    +```
    +3. (needs a spike: <what would settle it>) <decision>? Recommend <answer>: <why, one line>.
    +```
    +
    +- **A decision that needs a spike, whose answer decides whether the idea is worth filing at
    +  all:** the grilling stops there, and nothing is filed. Say so, naming the decision and what
    +  would settle it: the person settles it by trying, in a session of their own, then runs
    +  `/sdlc:idea` again with what that showed. A spike on a filed seed, `/sdlc-factory:spike <id>`,
    +  is there only with the factory enabled, and only once the seed is filed.
    -  person's.
    +  person's; one only trying could settle keeps its mark, the bullet opening with `(needs a
    +  spike: <what would settle it>)`, as Step 3's template shows. One the person decided in a round
    +  is decided, with no mark. The mark is only a line in the notes, which the WAIT approves with
    +  the rest; with the factory enabled, `/sdlc-factory:build <id>` offers the spike before its
    +  spec.
    plugins/factory/scripts/factory.py:12909:# them, and reads two fixed shapes in them, a spike mark and a spike's heading (`spike_marks()`,
    scripts/run_records.py:3834:# factory script reads two fixed shapes in them, a spike mark and a spike's heading (608), and

### Call 4

Command:
    timeout 600 uv run --group dev pytest -q -n 2 tests/test_factory_seed.py tests/test_factory_spike.py -k "spike or marks" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..............................................................           [100%]
    62 passed in 11.59s

