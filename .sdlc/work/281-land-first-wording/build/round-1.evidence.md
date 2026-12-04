# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7de3f672-b5e4-465a-9a17-bdef4de39103
Task: build

### Call 1

Command:
    ls .sdlc/work/281-land-first-wording && cat .sdlc/work/281-land-first-wording/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Moves O6:** a factory change is always pointed at the landing that takes it.

    ## Approach

    - Reword each place; keep each skill's description over 80 characters and saying when not to use
      it.
    - One test that scans those files for the old hand-off wording.

    ## Constraints

    - The skills' frontmatter rules (`tests/test_skills.py`) hold.
    - `ready`'s command name and output are unchanged; only its help text.

    ## Open questions

    - None.
    ?? .sdlc/work/281-land-first-wording/
    dca251e Close 276-stop-on-agent-ledger-edit
    78227d5 A factory run stops when an agent edits decisions.md or spec.md
    191b1c4 Close 274-decision-records-version

### Call 2

Command:
    sed -n 1,12p plugins/factory/skills/build/SKILL.md; echo ---; sed -n 740,760p plugins/factory/README.md; echo ---; sed -n 35,55p plugins/factory/skills/decide/SKILL.md; echo ---; sed -n 160,180p README.md; echo ---; grep -n -i "ready to ship\|ready for the person to ship\|to ship" plugins/factory/scripts/factory.py plugins/factory/README.md plugins/factory/skills/*/SKILL.md README.md | head -50
Exit: 0
Output:
      checks, review depth, ship and close stay the ones a change built by hand meets. One approval per
      change starts a run, under a supervisor (your own session) that takes several changes at once
      and tells you each one's ready to ship; you land them, one at a time with `/sdlc:ship` or as a
      batch with `/sdlc-factory:land`, and nothing an agent does is committed. See
      [`plugins/factory/README.md`](plugins/factory/README.md).
    - **Factory and manual, change by change.** Installing the factory changes nothing for the
      changes you build by hand: every change starts with `/sdlc:intent`, and the command you run
      next decides how it's built. You can mix them in one project, and switch partway through:

      | Step | By hand | With the factory |
      |---|---|---|
      | Spec (Tier 2) | `/sdlc:spec` | drafted inside `/sdlc-factory:build`, approved at its WAIT |
    ---
    plugins/factory/README.md:836:`agent` runs first); the changes ready to ship and their order (`ready`); the landing's batch, its
    plugins/factory/skills/build/SKILL.md:3:description: Add one change to the factory's supervisor, this session — the spec-writer drafts a Tier 2's spec first, and after one approval the builder plans and implements it in its own session in t
    README.md:171:  and tells you each one's ready to ship; you land them, one at a time with `/sdlc:ship` or as a
    plugins/factory/skills/decide/SKILL.md:45:  this again once the run reports the change ready to ship. At `plan`, the change hasn't been
    plugins/factory/skills/land/SKILL.md:3:description: Land a batch of factory changes that are ready to ship as one train — each one shipped with the impact its approver proposed, its acceptance checks and skills' cases run, its undone notes
    plugins/factory/scripts/factory.py:7432:    """The changes ready to ship: each open worktree's change at `stage: test` with a decision,
    plugins/factory/scripts/factory.py:7442:    "the changes ready to ship, in the order to ship them",

### Call 3

Command:
    grep -n "sdlc:ship\|ready to\|to ship" plugins/factory/README.md plugins/factory/skills/*/SKILL.md plugins/factory/skills/*/*.md plugins/factory/agents/*.md plugins/factory/prompts/* 2>/dev/null | grep -v "^plugins/factory/skills/land/SKILL.md:3" ; sed -n 7425,7450p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def cmd_ready(root: Path) -> int:
        """The changes ready to ship: each open worktree's change at `stage: test` with a decision,
        its `depends_on:`, what its agent runs cost (`run_cost()`), and the other ready changes its
        diff shares a path with, ordered so a change comes after what it depends on. Read-only: the
        person ships, each from its own worktree, or `/sdlc-factory:land` lands them as a batch, in
        this order."""
        return emit({"ready": [{k: v for k, v in r.items() if k != "paths"} for r in ready(root)]})


    @command(
        "ready",
        "the changes ready to ship, in the order to ship them",
    )
    def cli_ready(root: Path, args) -> int:
        return cmd_ready(root)


    def ready(root: Path) -> list[dict]:
        """`cmd_ready`'s list, each change with its changed `paths` too."""
        base = _base(root)

### Call 4

Command:
    sed -n 44,90p plugins/factory/README.md; echo ----; sed -n 830,840p plugins/factory/README.md; echo ---; sed -n 148,162p plugins/factory/skills/decide/SKILL.md; echo ---; sed -n 46,56p plugins/factory/skills/build/SKILL.md; sed -n 655,685p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    When the person asks what's ready, read it:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py ready
    ```

    Show each change in its order, a change after what it `depends_on`, with its decision, its
    `cost`'s `usd` (the same API-equivalent figure) and the others it `overlaps` (changes touching
    the same paths, which ship more easily one after the other), and how to land them:
    `/sdlc-factory:land`, from the main checkout, takes them as one batch in
    this order; only a change it refuses (its `excluded`, such as an irreversible path with no
    `- RECOVER:` line) is shipped by hand, `cd <worktree> && claude`, then `/sdlc:ship NNN`. Never
    start either yourself.

    ## Out of scope

    - Committing, pushing, merging, shipping, or approving a change: `/sdlc-factory:land`, or
      `/sdlc:ship` and `/sdlc:close`, the person's steps, when they choose.
    - Building, reviewing or editing code in this session: every agent runs in its own.
    - Editing a review, verification or decision an agent returned, or writing one when an agent

### Call 5

Command:
    sed -n 180,200p README.md; grep -n "ready to ship\|ready for the person to ship" -r --include=*.md --include=*.py . | grep -v "^./.sdlc/work\|^./.claude" | head -30; grep -n "def test_.*description\|def test_build\|ready to\|land first\|258" tests/test_skills.py | head -30
Exit: 0
Output:
      beside its own review). Each change keeps its own worktree, so factory and hand-built changes
      run side by side, numbered from the same sequence (the tracker's issues, or the local counter).
      Each is measured by how it was actually built (`Sdlc-Mode: factory` or `manual` on its `Close`
      commit), so retrospectives can set the two ways side by side.

      With the factory enabled for the repo, `/sdlc:intent`'s question offers both ways as its yes:
      `yes, by hand` (plan mode for a Tier 1, `/sdlc:spec` for a Tier 2, the session moving into the
      change's worktree) or `yes, for the factory`, which creates the same change but starts no plan
      mode and leaves the session in the main checkout, ready for `/sdlc-factory:build NNN`.

    ## Updating

    An install is a copy pinned to the version in the plugin's manifest, so it changes only when a
    release bumps that version. When one is out, a new session says so once, in one line, and
    `/sdlc:status` repeats it:
    (eval):1: no matches found: --include=*.md
    968:def test_the_land_description_names_what_a_landing_runs() -> None:
    2334:def test_build_names_every_ui_key_start_gives() -> None:
    2343:def test_build_brings_the_change_up_to_date_before_its_spec_writer() -> None:
    2610:    """258: a change the factory built lands with `/sdlc-factory:land`; build's overview and its

### Call 6

Command:
    sed -n 2600,2650p tests/test_skills.py; grep -rn "ready to ship\|ready for the person to ship" README.md docs plugins scripts skills 2>/dev/null | head
Exit: 0
Output:
        """258: a change the factory built lands with `/sdlc-factory:land`; build's overview and its
        Step 4 report name it first, and `/sdlc:ship` only after it, for what land refuses."""
        build = frontmatter.load(BY_ID["sdlc-factory:build"]).content
        step4 = " ".join(build.split("## Step 4")[1].split("\n## ")[0].split())
        overview = " ".join(
            build.split("**It ends before anything is committed.**")[1].split("\n\n")[0].split()
        )
        report = step4.split("When the person asks what's ready")[0]
        for name, text in (("step 4", step4), ("report", report), ("overview", overview)):
            assert "/sdlc-factory:land" in text, name
            first = text.index("/sdlc-factory:land")
            assert "/sdlc:ship" not in text[:first], name
    README.md:171:  and tells you each one's ready to ship; you land them, one at a time with `/sdlc:ship` or as a
    plugins/factory/README.md:836:`agent` runs first); the changes ready to ship and their order (`ready`); the landing's batch, its
    plugins/factory/scripts/factory.py:7432:    """The changes ready to ship: each open worktree's change at `stage: test` with a decision,
    plugins/factory/scripts/factory.py:7442:    "the changes ready to ship, in the order to ship them",
    plugins/factory/skills/land/SKILL.md:3:description: Land a batch of factory changes that are ready to ship as one train — each one shipped with the impact its approver proposed, its acceptance checks and skills' cases run, its undone notes
    plugins/factory/skills/decide/SKILL.md:45:  this again once the run reports the change ready to ship. At `plan`, the change hasn't been
    plugins/factory/skills/build/SKILL.md:3:description: Add one change to the factory's supervisor, this session — the spec-writer drafts a Tier 2's spec first, and after one approval the builder plans and implements it in its own session in t
    skills/status/SKILL.md:63:above. An escalated change it leaves out has had every question answered and is ready to ship.

### Call 7

Command:
    sed -n 55,66p skills/status/SKILL.md; grep -n "^def test_.*description\|BY_ID =\|^ROOT\|^FACTORY" tests/test_skills.py | head
Exit: 0
Output:
    board's columns by the same rule, so a change is under the heading its card is in. `Landing` holds
    the shipped or dropped changes waiting on close, each a `→ /sdlc:close NNN` line, and a factory
    landing in flight.

    **`■ Needs you` is the last section**, the board's sixth state: each change waiting on the person,
    its line and under it a `needs you:` line saying what it waits for (`decide D2, confirm 3
    defaults`, `stopped: fix its cause and rerun`, `approve its spec`, `read the escalation`, `fix: …`),
    or `nothing`. It is the answer to "what needs me?": quote it, never re-derive it from the lines
    above. An escalated change it leaves out has had every question answered and is ready to ship.

    **`■ Next up` is what comes after the open changes**, so you never need `.sdlc/work/inbox.md`, the nits
    register or the direction doc to answer "what's next". The script collects candidates from them
    19:ROOT = Path(__file__).resolve().parents[1]
    20:FACTORY = ROOT / "plugins" / "factory"
    37:BY_ID = {_id(s): s for s in SKILLS}
    968:def test_the_land_description_names_what_a_landing_runs() -> None:

### Call 8

Command:
    sed -n 1,40p tests/test_skills.py && sed -n 2620,2640p tests/test_skills.py
Exit: 0
Output:
    SCRIPTS = {"sdlc": "sdlc.py", "sdlc-factory": "factory.py"}
    SKILLS = sorted((ROOT / "skills").glob("*/SKILL.md")) + sorted(
        (FACTORY / "skills").glob("*/SKILL.md")
    )


    def _plugin(skill: Path) -> str:
        return "sdlc-factory" if skill.is_relative_to(FACTORY) else "sdlc"


    def _id(skill: Path) -> str:
        return f"{_plugin(skill)}:{skill.parent.name}"


    BY_ID = {_id(s): s for s in SKILLS}


    def _side_files(skill: Path) -> list[Path]:
            first = text.index("/sdlc-factory:land")
            assert "/sdlc:ship" not in text[:first], name

### Call 9

Command:
    uv run --group dev pytest tests/test_skills.py::test_no_factory_hand_off_says_ready_to_ship -q 2>&1 | tail -5
Exit: 0
Output:
    tests/test_skills.py:2644: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_no_factory_hand_off_says_ready_to_ship - As...
    1 failed in 1.02s

### Call 10

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def sub(p, old, new):
        f = Path(p); t = f.read_text(encoding="utf-8")
        assert t.count(old) == 1, (p, old)
        f.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
    sub("plugins/factory/skills/build/SKILL.md",
        "ends uncommitted at stage test, ready for the person to ship.",
        "ends uncommitted at stage test, ready for the person to land with /sdlc-factory:land.")
    sub("plugins/factory/skills/build/SKILL.md",
        "Not for committing or shipping (/sdlc:ship, which the person runs),",
        "Not for committing or landing (/sdlc-factory:land, which the person runs, or /sdlc:ship by hand only for a change land refuses),")
    sub("plugins/factory/skills/land/SKILL.md",
        "Land a batch of factory changes that are ready to ship as one train",
        "Land a batch of factory changes that are ready to land as one train")
    sub("plugins/factory/skills/decide/SKILL.md",
        "this again once the run reports the change ready to ship.",
        "this again once the run reports the change ready to land.")
    sub("plugins/factory/skills/decide/SKILL.md",
        "- `ship`: every answer kept what was built. `/sdlc-factory:land`, or `/sdlc:ship NNN` from its\n  worktree.",
        "- `ship`: every answer kept what was built. `/sdlc-factory:land`, from the main checkout;\n  `/sdlc:ship NNN` from its worktree only for a change land refuses.")
    sub("skills/status/SKILL.md",
        "has had every question answered and is ready to ship.",
        "has had every question answered and is ready to land.")
    sub("plugins/factory/README.md",
        "the changes ready to ship and their order (`ready`)",
        "the changes ready to land and their order (`ready`)")
    sub("plugins/factory/scripts/factory.py",
        '"the changes ready to ship, in the order to ship them",',
        '"the changes ready to land, in the order to land them",')
    sub("plugins/factory/scripts/factory.py",
        '''    """The changes ready to ship: each open worktree's change at `stage: test` with a decision,''',
        '''    """The changes ready to land: each open worktree's change at `stage: test` with a decision,''')
    sub("plugins/factory/scripts/factory.py",
        """Read-only: the
        person ships, each from its own worktree, or `/sdlc-factory:land` lands them as a batch, in
        this order.""",
        """Read-only:
        `/sdlc-factory:land` lands them as a batch, in this order, and the person ships by hand, from
        its own worktree, only a change land refuses.""")
    sub("README.md",
        """and tells you each one's ready to ship; you land them, one at a time with `/sdlc:ship` or as a
      batch with `/sdlc-factory:land`, and nothing an agent does is committed.""",
        """and tells you each one's ready to land; you land them with `/sdlc-factory:land`, one or a
      batch at once, and ship by hand with `/sdlc:ship` only a change it refuses. Nothing an agent
      does is committed.""")
    EOF
    sed -n 7430,7440p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def cmd_ready(root: Path) -> int:
        """The changes ready to land: each open worktree's change at `stage: test` with a decision,
        its `depends_on:`, what its agent runs cost (`run_cost()`), and the other ready changes its
        diff shares a path with, ordered so a change comes after what it depends on. Read-only:
        `/sdlc-factory:land` lands them as a batch, in this order, and the person ships by hand, from
        its own worktree, only a change land refuses."""
        return emit({"ready": [{k: v for k, v in r.items() if k != "paths"} for r in ready(root)]})


    @command(

### Call 11

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def sub(p, old, new):
        f = Path(p); t = f.read_text(encoding="utf-8")
        assert t.count(old) == 1, (p, old)
        f.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
    p = "plugins/factory/README.md"
    sub(p, """  `/sdlc-factory:spec`'s for a spec alone), and the run leaves everything uncommitted.
      `/sdlc:ship` reviews it as it would any change, with its own gate and acceptance checks, its
      WAIT and its one commit, and `/sdlc:close` lands it. Or `/sdlc-factory:land` runs ship's and
      close's own code for a batch of ready changes, behind one approval that approves itself only
      when no change in it carries a risk signal, the factory's rounds standing in for ship's review.
    """, """  `/sdlc-factory:spec`'s for a spec alone), and the run leaves everything uncommitted.
      `/sdlc-factory:land` runs ship's and close's own code for one ready change or a batch, behind
      one approval that approves itself only when no change in it carries a risk signal, the
      factory's rounds standing in for ship's review. A change it refuses is shipped by hand:
      `/sdlc:ship` reviews it as it would any change, with its own gate and acceptance checks, its
      WAIT and its one commit, and `/sdlc:close` lands it.
    """)
    sub(p, """/sdlc:intent ── /sdlc-factory:build, the supervisor ──────────────────────────── /sdlc:ship ── /sdlc:close
      a person      spec-writer drafts a Tier 2's spec                              a person,     a person
      writes why    one WAIT: the spec and the run                                  when ready,   lands it
                    builder plans and builds, in its own session                    in order      (WAIT)
                    reviewers, in rounds, at the diff's depth                       (WAIT)
    """, """/sdlc:intent ── /sdlc-factory:build, the supervisor ──────────────────────────── /sdlc-factory:land
      a person      spec-writer drafts a Tier 2's spec                              a person, when ready:
      writes why    one WAIT: the spec and the run                                  ship's and close's code,
                    builder plans and builds, in its own session                    in order (one WAIT);
                    reviewers, in rounds, at the diff's depth                       /sdlc:ship by hand only
                                                                                    for what it refuses
    """)
    EOF
    sed -n 64,73p plugins/factory/README.md; uv run --group dev pytest tests/test_skills.py -q -k "hand_off or land_before_ship or description" 2>&1 | tail -3
Exit: 0
Output:
    ```
    /sdlc:intent ── /sdlc-factory:build, the supervisor ──────────────────────────── /sdlc-factory:land
      a person      spec-writer drafts a Tier 2's spec                              a person, when ready:
      writes why    one WAIT: the spec and the run                                  ship's and close's code,
                    builder plans and builds, in its own session                    in order (one WAIT);
                    reviewers, in rounds, at the diff's depth                       /sdlc:ship by hand only
                                                                                    for what it refuses
                    arbiter weighs what they ask for; builder reworks what it keeps
                    approver: READY or ESCALATE → "ready to land"
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed, 505 deselected in 0.11s

### Call 12

Command:
    grep -rln "ready to ship\|order to ship\|sdlc:ship ── /sdlc:close" tests plugins/factory/tests 2>/dev/null; ls plugins/factory/tests 2>/dev/null | head -3
Exit: 0
Output:
    tests/test_board.py
    tests/test_sdlc.py
    tests/test_skills.py

### Call 13

Command:
    grep -n "ready to ship\|order to ship\|sdlc:ship ── /sdlc:close" tests/test_board.py tests/test_sdlc.py
Exit: 0
Output:
    tests/test_sdlc.py:2399:    """A change in a real repo, ready to ship, whose `idea:` is `idea`, beside `ideas`, which the
    tests/test_board.py:90:    hand, a factory run ready to ship, and a factory run with a reply that isn't a review."""

### Call 14

Command:
    uv run --group dev pytest tests/test_skills.py -q -n auto
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 14%]
    ........................................................................ [ 28%]
    ........................................................................ [ 42%]
    ........................................................................ [ 56%]
    ........................................................................ [ 70%]
    ........................................................................ [ 85%]
    ........................................................................ [ 99%]
    ....                                                                     [100%]
    508 passed in 11.93s

### Call 15

Command:
    uv run --group dev ruff check tests/test_skills.py plugins/factory/scripts/factory.py && uv run --group dev ruff format --check tests/test_skills.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted

### Call 16

Command:
    uv run --group dev pytest tests/test_feature_map.py tests/test_nothing_local.py tests/test_defaults.py -q -n auto
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 48%]
    ........................................................................ [ 97%]
    ...                                                                      [100%]
    147 passed in 1.81s

### Call 17

Command:
    uv run --group dev pytest tests/test_skills.py::test_no_factory_hand_off_says_ready_to_ship tests/test_skills.py::test_the_build_report_names_land_before_ship -q && git status --short
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 0.07s
     M README.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/decide/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M skills/status/SKILL.md
     M tests/test_skills.py
    ?? .sdlc/work/281-land-first-wording/

