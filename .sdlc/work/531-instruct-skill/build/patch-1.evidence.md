# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3b741b8a-c3bc-46ed-9a76-9529f8321896
Task: patch

### Call 1

Command:
    cat .sdlc/work/531-instruct-skill/decisions.md; ls .sdlc/work/531-instruct-skill .sdlc/work/531-instruct-skill/build; grep -n 'waits_on"\] and fresh' -B12 -A12 plugins/factory/scripts/factory.py; sed -n 1,40p plugins/factory/skills/build/hold.md; grep -rn "offers it\|question offers\|holds that rank" plugins/factory docs AGENTS.md | cut -c1-200
Exit: 0
Output:
    the run the hold approved`, show the change and the run as Step 1 does, and go to Step 3 as after a
    plugins/factory/README.md:23:`/sdlc:intent`'s question offers `yes, for the factory` beside `yes, by hand`. That answer creates
    plugins/factory/README.md:955:where the name would go. When your words need clarifying, the question offers a clarified text
    plugins/factory/README.md:1025:at `test`, `/sdlc-factory:decide` offers it if you want to answer first, `seen` or your words, and
    plugins/factory/README.md:1241:                                decisions.md, written vouched; the next build offers it as a
    plugins/factory/README.md:1528:never retires, files or edits it, and never offers it again; the register and the direction doc
    plugins/factory/agents/autopilot-planner.md:66:  it, and no later wave offers it again.
    plugins/factory/scripts/patch_round.py:4:by the person's yes to the build skill's question: `start` offers it (`patch_offer()`, its question
    plugins/factory/scripts/autopilot.py:1737:    `seeds` with its kind and reason, so no later wave offers it (R9). A left seed is the
    plugins/factory/skills/instruct/SKILL.md:64:  holds that rank, say which. No other line is moved.
    plugins/factory/skills/instruct/SKILL.md:80:- **A run that must wait** is a hold, `hold`: `/sdlc-factory:build <NNN>`, whose question offers it.
    plugins/factory/skills/build/seed.md:84:nit, go straight to S4: its question offers the hold first, which opens the change with no spec,
    plugins/factory/skills/build/seed.md:99:Tier 2 asked with no spec draft, whose question offers the hold alone), and refusals (no draft, a
    plugins/factory/skills/build/answers.md:31:change should become Tier 2 (an agent offers it as `upgrade to Tier 2`), write their answer
    plugins/factory/skills/build/answers.md:38:requirement the factory can't check goes to Verification (a builder offers it as `move R<n>
    plugins/factory/skills/build/answers.md:45:gains a requirement (a builder offers it as `add a requirement: <the requirement>`, for a
    plugins/factory/skills/build/answers.md:52:Tier 2 requirement takes new words or no longer binds (a builder offers it as `change R<n> to:
    plugins/factory/skills/build/SKILL.md:375:`fable.offered`,** the question offers `yes, on Fable` as well: first, after `Recommended:` and its
    docs/REFERENCE.md:437:decide whether its question offers `yes, for the factory` beside `yes, by hand`. It is not a
    docs/REFERENCE.md:2761:as ship's question offers: never a revise), or `unprompted`, one `Sdlc-Extra: <stage>

### Call 2

Command:
    grep -n "def test_instruct_names_the_step_that_acts" -A12 tests/test_skills.py; grep -n "needs a hold" -B2 -A4 plugins/factory/README.md
Exit: 0
Output:
    3186:def test_instruct_names_the_step_that_acts() -> None:
    3187-    """531 R9: the ledger never acts, so a hold, a direction or a seed's wait is recorded first,
    3188-    by its own step, which the skill names and never runs."""
    3189-    before, _ = _instruct_around_the_wait()
    3190-    parts = [" ".join(p.split()) for p in re.split(r"(?m)^## ", before)]
    3191-    [part] = [p for p in parts if all(w in p for w in ("`hold`", "`tell`", "`After:`"))]
    3192-    assert "recorded first" in part and "The ledger line alone stops nothing" in part
    3193-
    3194-
    3195-def test_only_the_instruct_skill_says_how_an_instruction_is_recorded() -> None:
    3196-    """531 R10: no other skill, side files included, runs `instruct` but to list, or names a file
    3197-    it reads; build's *Words about the queue* has the skill read whole and followed in place."""
    3198-    form = re.compile(r"instruct --(?!list\b)[a-z]+")
    944-behind its own question; with no words it lists the open lines and writes nothing. You can also just
    945-tell the supervisor in plain words: it follows the same rules, and asks the same question, in its
    946:own session. An instruction that needs a hold or a direction has that recorded first, by its own
    947-step.
    948-
    949-On your yes the skill writes your words, free form and of any length, to
    950-`.sdlc/reports/instruction.md` in the main checkout, the how-to-check words to

### Call 3

Command:
    python3 - <<'EOF'
    p='tests/test_skills.py'
    s=open(p,encoding='utf-8').read()
    a='''    assert "recorded first" in part and "The ledger line alone stops nothing" in part

    '''
    assert s.count(a)==1
    s=s.replace(a,'''    assert "recorded first" in part and "The ledger line alone stops nothing" in part
        # D1: `start` offers a hold only on a change that already waits, before any builder.
        hold = part.split("- **A run that must wait**", 1)[1].split(" - **", 1)[0]
        assert "offers one only when the change already waits on another" in hold
        assert "no builder has started" in hold
        assert "Otherwise record the line, and say that it stops nothing" in hold


    def test_instruct_says_which_line_holds_a_rank() -> None:
        """531 D2: a rank another open line holds is said for a re-rank as for a new line, so two
        lines never share one without the person hearing it."""
        before, _ = _instruct_around_the_wait()
        flat = " ".join(before.split())
        new, change = flat.split("**For a new line**", 1)[1].split("**For a change to a line**", 1)
        assert "When another open line holds that rank, say which" in new
        assert "When another open line holds the new rank, say which" in change.split(" ## ", 1)[0]

    ''')
    open(p,'w',encoding='utf-8').write(s)
    EOF
    uv run --quiet --group dev pytest -q tests/test_skills.py -k "names_the_step_that_acts or which_line_holds" 2>&1 | grep -E "^(FAILED|E  +(Asser|assert)|[0-9]+ )" | cut -c1-200
Exit: 0
Output:
    E       AssertionError: assert 'offers one only when the change already waits on another' in ' is a hold, `hold`: `/sdlc-factory:build <NNN>`, whose question offers it.'
    E       AssertionError: assert 'When another open line holds the new rank, say which' in ', only its rank, its how-to-check words and its name can change, and the last two can be replaced but not remo
    FAILED tests/test_skills.py::test_instruct_names_the_step_that_acts - Asserti...
    FAILED tests/test_skills.py::test_instruct_says_which_line_holds_a_rank - Ass...
    2 failed, 589 deselected in 0.56s

### Call 4

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p,encoding='utf-8').read()
    a='''own session. An instruction that needs a hold or a direction has that recorded first, by its own
    step.
    '''
    assert s.count(a)==1
    s=s.replace(a,'''own session. An instruction that needs a hold or a direction has that recorded first, by its own
    step. The build question offers a hold only when the change already waits on another and no builder
    has started on it; otherwise the line is recorded alone, and stops nothing.
    ''')
    open(p,'w',encoding='utf-8').write(s)
    EOF
    uv run --quiet --group dev pytest -q tests/test_skills.py -k "instruct or which_line_holds"; grep -n "D1\|hold" .sdlc/work/531-instruct-skill/plan.md; cat .sdlc/work/531-instruct-skill/build/patch-1.ask.md | head -30
Exit: 0
Output:
    ...........................                                              [100%]
    27 passed, 564 deselected in 0.31s
    ANSWER: D1
    ANSWER: D2
    BASE-TREE: fb886b0668fda15aee33df3e2766e271d22ba027
    UNTRACKED: plugins/factory/skills/instruct/SKILL.md

### Call 5

Command:
    python3 - <<'EOF'
    p='.sdlc/work/531-instruct-skill/plan.md'
    s=open(p,encoding='utf-8').read()
    def r(a,b):
        global s
        assert s.count(a)==1,a
        s=s.replace(a,b)
    r('''## Work order
    ''','''**Patch round 1, on the person's answers:**

    - D1: the skill's hold bullet says the build question offers a hold only when the change already
      waits on another and no builder has started, and otherwise to record the line and say it stops
      nothing. This departs from the spec's Design (*A hold or a direction*), whose sentence stays as
      approved. The factory README says the same.
    - D2: a re-rank says which open line already holds the new rank, as a new line does.

    ## Work order
    ''')
    r('''- R9: `test_instruct_names_the_step_that_acts`.
    ''','''- R9: `test_instruct_names_the_step_that_acts`, which also pins D1.
    - D2: `test_instruct_says_which_line_holds_a_rank`.
    ''')
    open(p,'w',encoding='utf-8').write(s)
    EOF
    sed -n 71,92p plugins/factory/skills/instruct/SKILL.md
Exit: 0
Output:
    line isn't moved. For anything else, offer to close the line and record a new one, each behind its
    own question.

    ## An effect that belongs to another step

    The ledger records and reminds. The ledger line alone stops nothing, so when an instruction's
    effect belongs to one of these, name the step, and have it recorded first:

    - **A run that must wait** is a hold, `hold`: `/sdlc-factory:build <NNN>`, whose question offers one
      only when the change already waits on another (its `depends_on:`, or an overlap) and no builder
      has started on it. Otherwise record the line, and say that it stops nothing.
    - **Words for a change being built** are a direction, `tell`, given in the session building it.
    - **A seed that waits on another** is an `After:` line in the register, which `/sdlc:idea` or
      `/sdlc:bug` writes.

    This skill runs none of them. In a session running the build skill, that skill records the hold or
    the direction by its own rules (its `hold.md` and `words.md`), and then this one asks its question.
    In any other session, name the step and stop, until the person says it is done or asks for the line
    alone. When no step carries the effect (*hold 431 until we've read 430's design*), record the line
    as it is.

### Call 6

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_nothing_local.py
Exit: 0
Output:
    ........................................................................ [ 10%]
    ........................................................................ [ 21%]
    ........................................................................ [ 32%]
    ........................................................................ [ 43%]
    ........................................................................ [ 54%]
    ........................................................................ [ 65%]
    ........................................................................ [ 76%]
    ........................................................................ [ 87%]
    ........................................................................ [ 98%]
    .........                                                                [100%]
    657 passed in 16.32s

### Call 7

Command:
    uv run --group dev ruff check tests/test_skills.py && uv run --group dev ruff format --check tests/test_skills.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted

### Call 8

Command:
    ! grep -rn "whose question offers it" plugins/factory docs AGENTS.md README.md
Exit: 0
Output:
    (Bash completed with no output)

