# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c8723e2d-b853-4913-a8b8-acff47518303
Task: build

### Call 1

Command:
    cd .sdlc/work/258-build-report-names-land && ls && cat intent.md spec.md plan.md; ls -R . 
Exit: 0
Output:
    - **Other mentions of ship stay as they are.** These are:
      - the conflict path for a refused `fresh` (around line 159);
      - "ship's or land's" at line 133;
      - the note about running a check under a prompt (around line 232);
      - the Out of scope list.

      In each of these, ship is the right reference or is already named beside land.

    In `tests/test_skills.py`, add one test. It reads the build skill's Step 4 section, from its `## Step 4` heading to the next `## ` heading, with whitespace collapsed. It asserts that `/sdlc-factory:land` appears there, and that wherever `/s

    Held change 250-person-steps-at-landing also edits this `SKILL.md`, but only the builder's `PERSON` line, not these paragraphs. So this change does not depend on it.
    [31m[bat error][0m: 'spec.md': No such file or directory (os error 2)
    [31m[bat error][0m: 'plan.md': No such file or directory (os error 2)
    intent.md
    runs

    ./runs:
    autopilot.md
    builder.sessions
    step.md

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/258-build-report-names-land && F=plugins/factory/skills/build/SKILL.md && grep -n 'ship\|^## \|land' $F | head -80
Exit: 0
Output:
    137:show them and stop.** `start` also gives `base`, the branch the change lands on, and `behind`, how many of
    153:confirm-before-writing, as ship's `base` is: it moves only the change's own branch, never stashes,
    157:the base they had and landing rebases and gates it again; or `refused`, with the worktree as it
    159:with `/sdlc:ship` from the worktree, or `sdlc.py resolve`, never an agent before the run's yes.
    163:## Step 1 — Show it
    232:without running it, which `/sdlc:ship` does under a prompt.
    234:## Step 2 — WAIT for explicit approval
    268:ship's `findings.md` is: it writes only the change's own uncommitted folder, holds only the
    278:## Step 3 — Run it
    479:   - **`approve`**: first carry what's unresolved into the notes, so `/sdlc:ship` must give each a
    519:     (`way`: `ship` after a commit, `mend` for evidence the script can't accept or an answer not
    530:## Step 4 — Report it ready to ship
    532:Say `NNN-slug is ready to ship (READY|ESCALATE)`, leading with ESCALATE when that is the decision,
    541:to the landing, which the landing's yes confirms as shown, or `decide` takes first); what `carry` added to `notes.md`, the files changed (`git diff --stat` in its worktree), and
    555:the same paths, which ship more easily one after the other), and how to land them:
    556:`/sdlc-factory:land`, from the main checkout, takes them as one batch in
    557:this order, or `cd <worktree> && claude`, then `/sdlc:ship NNN`, one at a time. Never start either
    560:## Out of scope
    562:- Committing, pushing, merging, shipping, or approving a change: `/sdlc-factory:land`, or
    563:  `/sdlc:ship` and `/sdlc:close`, the person's steps, when they choose.

### Call 3

Command:
    F=plugins/factory/skills/build/SKILL.md && sed -n 44,72p $F; echo ----; sed -n 526,565p $F; grep -n 'RECOVER' $F plugins/factory/skills/land/SKILL.md | head; grep -n 'def _section\|def section\|factory.*build.*SKILL\|^def test_.*build' tests/test_skills.py | head -20
Exit: 0
Output:
    `/sdlc-factory:land`, from the main checkout, takes them as one batch in
    this order, or `cd <worktree> && claude`, then `/sdlc:ship NNN`, one at a time. Never start either
    yourself.

    ## Out of scope

    - Committing, pushing, merging, shipping, or approving a change: `/sdlc-factory:land`, or
      `/sdlc:ship` and `/sdlc:close`, the person's steps, when they choose.
    - Building, reviewing or editing code in this session: every agent runs in its own.
    - Editing a review, verification or decision an agent returned, or writing one when an agent
    plugins/factory/skills/land/SKILL.md:75:`/sdlc:ship` can land, and why (an irreversible path with no `- RECOVER:` line in `decision.md`,
    1599:def test_the_build_verifies_before_rework_and_states_its_depths() -> None:
    1628:def test_the_script_gates_each_build_before_any_reviewer() -> None:
    1657:def test_the_builder_leaves_the_whole_suite_to_the_gate() -> None:
    1749:def test_no_agent_but_the_builder_runs_checks() -> None:
    1921:def test_the_build_session_brings_the_persons_decisions_to_them() -> None:
    1996:    "plugins/factory/skills/build/SKILL.md",
    2289:def test_build_names_every_ui_key_start_gives() -> None:
    2298:def test_build_brings_the_change_up_to_date_before_its_spec_writer() -> None:
    2312:def test_the_build_skill_handles_every_step_verdicts_names() -> None:

### Call 4

Command:
    sed -n 1595,1630p tests/test_skills.py; sed -n 70,80p plugins/factory/skills/land/SKILL.md; grep -n '^FACTORY\|^ROOT\|^FACTORY_SKILLS\|^def _read\|^def skill' tests/test_skills.py | head
Exit: 0
Output:
        approver = (FACTORY / "agents" / "approver.md").read_text(encoding="utf-8")
        assert "## Reconsider the approach" in approver and "verified.md" in approver


    def test_the_script_gates_each_build_before_any_reviewer() -> None:
        """073: `verdicts` names `gate` before `review`; the script runs it, a red one is the builder's
        `fix`, and the one question names the gate the person's yes lets run, or that there is none.
    `dropped` reason or, for a `pre-existing:` item, the `bug` its approver proposed, with its
    `shown` line), `assumed` (each assumed decision, by `id`), `recover` (the `How to recover:`
    lines its commit will carry) and `nits` (each agent nit `carry` recorded to file, at most five a
    change, with its `title`, `text`, `theme`, `paths`, `cost`, `value`, `pass`, `role`, `round` and
    `shown` line), each empty when it has none; `excluded`, the changes only
    `/sdlc:ship` can land, and why (an irreversible path with no `- RECOVER:` line in `decision.md`,
    or a bug proposed on a severity that isn't the process doc's, with no paths, or on an item that
    isn't `pre-existing:`); `over_limit`, those past `batch`; `question`, the batch's question, worded
    by the script; `shown`, what that question calls `as shown`, rendered by the script for the dialog
    (each change by its title, then its acceptance checks, cases, undone notes with their dispositions, assumed
    decisions, `How to recover:` lines and agents' nits to file); and `clear`, true when no change in the batch has a
    19:ROOT = Path(__file__).resolve().parents[1]
    20:FACTORY = ROOT / "plugins" / "factory"

### Call 5

Command:
    cat >> tests/test_skills.py <<'EOF'


    def test_the_build_report_names_land_before_ship() -> None:
        """258: a change the factory built lands with `/sdlc-factory:land`; build's overview and its
        Step 4 report name it first, and `/sdlc:ship` only after it, for what land refuses."""
        build = frontmatter.load(BY_ID["sdlc-factory:build"]).content
        step4 = " ".join(build.split("## Step 4")[1].split("\n## ")[0].split())
        overview = " ".join(
            build.split("**It ends before anything is committed.**")[1].split("\n\n")[0].split()
        )
        for name, text in (("step 4", step4), ("overview", overview)):
            assert "/sdlc-factory:land" in text, name
            first = text.index("/sdlc-factory:land")
            assert "/sdlc:ship" not in text[:first], name
    EOF
    uv run --group dev pytest -q tests/test_skills.py::test_the_build_report_names_land_before_ship
Exit: 1
Output:
    =================================== FAILURES ===================================
    _________________ test_the_build_report_names_land_before_ship _________________

        def test_the_build_report_names_land_before_ship() -> None:
            """258: a change the factory built lands with `/sdlc-factory:land`; build's overview and its
            Step 4 report name it first, and `/sdlc:ship` only after it, for what land refuses."""
            build = frontmatter.load(BY_ID["sdlc-factory:build"]).content
            step4 = " ".join(build.split("## Step 4")[1].split("\n## ")[0].split())
            overview = " ".join(
                build.split("**It ends before anything is committed.**")[1].split("\n\n")[0].split()
            )
            for name, text in (("step 4", step4), ("overview", overview)):
    >           assert "/sdlc-factory:land" in text, name
    E           AssertionError: overview
    E           assert '/sdlc-factory:land' in 'Each change stays uncommitted in its worktree at `stage: test`, with every review and the decision in its folder, and...er they choose; the supervisor never does. No agent commits, pushes or merge

    tests/test_skills.py:2573: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_build_report_names_land_before_ship - A...
    1 failed in 0.48s

### Call 6

Command:
    python3 - <<'EOF'
    p='tests/test_skills.py'
    s=open(p).read()
    s=s.replace('''    for name, text in (("step 4", step4), ("overview", overview)):''','''    report = step4.split("When the person asks what's ready")[0]
        for name, text in (("step 4", step4), ("report", report), ("overview", overview)):''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_skills.py::test_the_build_report_names_land_before_ship 2>&1 | grep -E 'AssertionError|passed|failed'
Exit: 0
Output:
    E           AssertionError: report
    tests/test_skills.py:2574: AssertionError
    1 failed in 1.56s

### Call 7

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/build/SKILL.md'
    s=open(p).read()
    reps=[
    ('''`stage: test`, with every review and the decision in its folder, and the supervisor says it is
    ready to ship. The person ships it with `/sdlc:ship`, from that worktree, in the order they
    choose; the supervisor never does.''',
    '''`stage: test`, with every review and the decision in its folder, and the supervisor says it is
    ready to land. The person lands it with `/sdlc-factory:land NNN`, from the main checkout, in the
    order they choose; `/sdlc:ship`, from the change's worktree, is only for a change land refuses
    (an irreversible path with no `- RECOVER:` line in `decision.md`). The supervisor never lands or
    ships anything.'''),
    ('''it escalates, and with it the change. `/sdlc:ship` shows them all, and''',
    '''it escalates, and with it the change. The landing's question shows them all, and'''),
    ('''## Step 4 — Report it ready to ship

    Say `NNN-slug is ready to ship (READY|ESCALATE)`''',
    '''## Step 4 — Report it ready to land

    Say `NNN-slug is ready to land (READY|ESCALATE)`'''),
    ('''where the spend went, not a bill), with `unknown` runs said when there are any. Say plainly that
    nothing is committed. Then go on''',
    '''where the spend went, not a bill), with `unknown` runs said when there are any. Say plainly that
    nothing is committed, and end by naming the next step: `/sdlc-factory:land <NNN>`, from the main
    checkout, an ESCALATE included, whose signals its one question shows; `/sdlc:ship <NNN>`, from the
    change's worktree, only for a change land refuses (an irreversible path with no `- RECOVER:` line
    in `decision.md`). Then go on'''),
    ('''`/sdlc-factory:land`, from the main checkout, takes them as one batch in
    this order, or `cd <worktree> && claude`, then `/sdlc:ship NNN`, one at a time. Never start either
    yourself.''',
    '''`/sdlc-factory:land`, from the main checkout, takes them as one batch in
    this order; only a change it refuses (its `excluded`, such as an irreversible path with no
    `- RECOVER:` line) is shipped by hand, `cd <worktree> && claude`, then `/sdlc:ship NNN`. Never
    start either yourself.'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a[:40]
        s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    grep -rn 'ready to ship\|Report it ready' plugins/factory tests docs README.md evals 2>/dev/null | grep -v '^plugins/factory/skills/build/SKILL.md:3:'
Exit: 0
Output:
    plugins/factory/README.md:60:                approver: READY or ESCALATE → "ready to ship"
    plugins/factory/README.md:72:  the supervisor says it's ready to ship. Ask it what's ready, and it lists every such change in
    plugins/factory/README.md:752:`agent` runs first); the changes ready to ship and their order (`ready`); the landing's batch, its
    plugins/factory/scripts/factory.py:6713:    """The changes ready to ship: each open worktree's change at `stage: test` with a decision,
    plugins/factory/scripts/factory.py:6723:    "the changes ready to ship, in the order to ship them",
    plugins/factory/skills/decide/SKILL.md:45:  this again once the run reports the change ready to ship. At `plan`, the change hasn't been
    plugins/factory/skills/build/SKILL.md:532:## Step 4 — Report it ready to land
    plugins/factory/skills/land/SKILL.md:3:description: Land a batch of factory changes that are ready to ship as one train — each one shipped with the impact its approver proposed, its acceptance checks and skills' cases run, its undone notes
    tests/test_sdlc.py:2399:    """A change in a real repo, ready to ship, whose `idea:` is `idea`, beside `ideas`, which the
    tests/test_board.py:90:    hand, a factory run ready to ship, and a factory run with a reply that isn't a review."""
    README.md:171:  and tells you each one's ready to ship; you land them, one at a time with `/sdlc:ship` or as a

### Call 8

Command:
    uv run --group dev pytest -q tests/test_skills.py 2>&1 | tail -3; uv run --group dev ruff check tests/test_skills.py && uv run --group dev ruff format --check tests/test_skills.py
Exit: 0
Output:
    ........................................................................ [ 99%]
    .                                                                        [100%]
    505 passed in 3.12s
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted

### Call 9

Command:
    cat > .sdlc/work/258-build-report-names-land/notes.md <<'EOF'
    # Notes

    - [ ] Other places still say a factory change is "ready to ship" with ship as the hand-off, left out because the intent's Approach confines the change to build's four paragraphs: the build skill's own `description` (line 3: "ready for the person to ship", "Not for committing or shipping (/sdlc:ship, which the person runs)"), `plugins/factory/README.md` (lines 60, 72), `plugins/factory/skills/decide/SKILL.md` (line 45) and the root `README.md` (line 171).
    EOF
    uv run --group dev pytest -q tests/test_skills.py::test_the_build_report_names_land_before_ship
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 0.26s

### Call 10

Command:
    git status --short; git diff --stat
Exit: 0
Output:
     M plugins/factory/skills/build/SKILL.md
     M tests/test_skills.py
    ?? .sdlc/work/258-build-report-names-land/
     plugins/factory/skills/build/SKILL.md | 22 ++++++++++++++--------
     tests/test_skills.py                  | 15 +++++++++++++++
     2 files changed, 29 insertions(+), 8 deletions(-)

## Run 2

Session: c8723e2d-b853-4913-a8b8-acff47518303
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q tests/test_skills.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 14%]
    ........................................................................ [ 28%]
    ........................................................................ [ 42%]
    ........................................................................ [ 57%]
    ........................................................................ [ 71%]
    ........................................................................ [ 85%]
    ........................................................................ [ 99%]
    .                                                                        [100%]
    505 passed in 1.07s

### Call 2

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_the_build_report_names_land_before_ship
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 0.05s

### Call 3

Command:
    uv run --group dev ruff check tests/test_skills.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!

### Call 4

Command:
    uv run --group dev ruff format --check tests/test_skills.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted

