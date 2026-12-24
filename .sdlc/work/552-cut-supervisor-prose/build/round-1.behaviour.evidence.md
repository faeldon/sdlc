# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: dce898a6-e2d0-4fec-aa50-11298fff840d
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose; D=.sdlc/work/552-cut-supervisor-prose; ls -R $D; cat $D/intent.md; git log --oneline -8; git diff --stat main...HEAD; git status --short
Exit: 0
Output:
    26742d96 The evidence check matches a citation by what ran, not by how it is worded
    6ccce588 File 2026-12-24-17, 2026-12-24-18, 2026-12-24-19, 2026-12-24-20, 2026-12-24-21, 2026-12-24-22, 2026-12-24-23, 2026-12-24-24; Retire 2026-12-23-10, 2026-12-23-11
    ace80718 Retire 2026-12-24-16
    3749eacf Retire 2026-12-24-15
    c73c3fc5 Close 551-unrecorded-commit-mid-check-test
    087ee39b A commit made while `--unrecorded`'s checks run is pinned by a test
    8cc31508 Close 547-closing-list-markers-and-board-alias
     M docs/FEATURES.md
     M plugins/factory/README.md
     M plugins/factory/prompts/orienting.md
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/build/answers.md
     M plugins/factory/skills/build/hold.md
     M plugins/factory/skills/build/park.md
     M plugins/factory/skills/build/patch-round.md
     M plugins/factory/skills/build/rerun.md
     M plugins/factory/skills/build/seed.md
     M plugins/factory/skills/build/words.md
     M tests/test_skills.py
    ?? .sdlc/work/552-cut-supervisor-prose/

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose/.sdlc/work/552-cut-supervisor-prose; cat spec.md checks.md decisions.md build/round-1.gate.md build/round-1.md
Exit: 0
Output:
    - DECISION: [default: spec] Compare the two diff-based checks with `"$SDLC_BASE"` instead of the `git diff --merge-base main` the spec's Verification names? Going ahead with `"$SDLC_BASE"` unless told otherwise.
      - OPTION: `"$SDLC_BASE"` — stays correct when a landing train stacks this change on another; `$` is off the read-only list, so `precheck` holds the checks and the landing runs them
      - OPTION: `git diff --merge-base main` — `precheck` can run that comparison unattended, though the other checks would need rewriting without `$` too; it can fail as stacked, because it takes in the change below
      - WHY: `docs/REFERENCE.md` says a check that compares with where the change began names `"$SDLC_BASE"`, and a false failure in a train costs more than a held check

    ## Evidence

    ```
    $ uv run --group dev pytest -q tests/test_surface.py tests/test_skills.py tests/test_feature_map.py
    $ uv run --group dev pytest -q tests/test_skills.py tests/test_supervisor.py tests/test_factory_docs.py tests/test_factory_seed.py tests/test_holding.py tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_prompts.py tests/
    $ uv run --group dev python /tmp/breaks.py . /tmp/552-breaks/copy
    $ uv run --quiet --script scripts/sdlc.py accept 552
    $ uv run --group dev ruff check .
    $ uv run --group dev ruff format --check .
    $ claude plugin validate --strict .
    $ claude plugin validate --strict plugins/factory
    $ git grep -n "orienting.md" -- docs AGENTS.md README.md plugins/factory/README.md plugins/factory/hooks
    $ ! git grep -n "one change or several" -- docs plugins/factory/README.md plugins/factory/prompts
    ```

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose; git diff HEAD -- plugins/factory/prompts plugins/factory/skills docs plugins/factory/README.md tests
Exit: 0
Output:
    <persisted-output>
    Output too large (136.9KB). Full output saved to: <home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-552-cut-supervisor-prose/dce898a6-e2d0-4fec-aa50-11298fff840d/tool-results/bba6bmn32.txt

    Preview (first 2KB):
    diff --git a/docs/FEATURES.md b/docs/FEATURES.md
    index 06b9ceb4..0ca268f4 100644
    --- a/docs/FEATURES.md
    +++ b/docs/FEATURES.md
    @@ -83,7 +83,7 @@ graph LR
     - **`parked`**: a factory change waiting on a host resource its check said is held (the base branch's `[park] exit`), with what is held, by whom, its next retry and a deadline the host can't move; past the deadline it stops for the person.
     - **`tell`**: the person's words written into a running factory change's `decisions.md` while it builds, by `factory.py tell`: a direction (`- [x] R<n> (person, direction): …`), or their answer to a finding an agent raised (`- FINDING:`).
    ...
    </persisted-output>

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose; wc -c plugins/factory/prompts/orienting.md plugins/factory/skills/build/*.md; git merge-base main HEAD; git rev-parse main; git ls-files --others --exclude-standard -- tests scripts plugins skills | head; grep -n "def cmd_instruct" -A40 plugins/factory/scripts/factory.py | grep -n -i -E "hook|orienting" 
Exit: 0
Output:
        3859 plugins/factory/skills/build/hold.md
        1291 plugins/factory/skills/build/park.md
        2446 plugins/factory/skills/build/patch-round.md
        3321 plugins/factory/skills/build/rerun.md
        6895 plugins/factory/skills/build/seed.md
       31387 plugins/factory/skills/build/SKILL.md
        4355 plugins/factory/skills/build/words.md
       60391 total
    c94c4dee61767cdb9587839debd86ea5ade43c61
    ccb47a13123e05c956b475f5c84ea46d585cb91f
    85:7815:def cmd_instruct_hook(root: Path) -> int:
    86:7816-    """`instruct --hook` (485 R12, 508 R13), the factory's `SessionStart` hook after a context
    88:7818-    (`AGENT_SESSION_ENV`) nothing. Else a line naming `orienting.md` by its path in the running
    96:7826-    path = PROMPTS_DIR / "orienting.md"
    116:7846-    except Exception as e:  # noqa: BLE001 - a hook never fails the session it starts
    161:7891-        arg("--hook", action="store_true", help="after a context summary: point the session "
    162:7892-            "back to prompts/orienting.md and the open lines, writing nothing"),
    172:7902-    alone = args.list or args.close or args.hook
    179:7909-    if args.hook:
    180:7910-        return cmd_instruct_hook(root)

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose; sed -n 7815,7852p plugins/factory/scripts/factory.py; cat plugins/factory/prompts/orienting.md; git diff HEAD -- docs plugins/factory/README.md tests | cut -c1-900
Exit: 0
Output:
    +    "open-seed <id>",
    +    "tell <NNN> --to direction",
    +    "tell <NNN> --to direction --clarified",
    +    "tell <NNN> --to <D>",
    +    "instruct --list",
    +}
    +
    +
    +def test_the_build_skill_runs_the_same_commands() -> None:
    +    """552 R5: a cut to the build skill's prose drops no command it runs and adds none."""
    +    commands = _block_commands(_skill_text(BY_ID["sdlc-factory:build"]))
    +    script = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py '
    +    assert [c for c in commands if not c.startswith(script)] == []
    +    ran = {c.removeprefix(script) for c in commands}
    +    assert ran == BUILD_COMMANDS, ran ^ BUILD_COMMANDS
    +
    +
     def test_ship_skill_names_untracked_and_add() -> None:
         """246 R6: Step 0 asks about each path `preflight`'s `untracked` part names, and Step 6 turns
         the answers into `--add` and `--leave`; no sentence still says ship stages everything the

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose; git diff HEAD -- plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    -spec, the builder plans and implements, the script runs the repo's gate on each build before any
    -reviewer sees it, specialist reviewers check the work in rounds, an arbiter
    -weighs each change they ask for against the code, the builder reworks what it keeps, and the
    -approver recommends. One approval starts it; after that it runs without the person until it
    -reaches a decision, runs out of rounds, or hits a problem.
    +Stages 2 to 4 of the change loop, run by the factory's agents. One approval starts a change; after
    +that it runs without the person until it reaches a decision of theirs, runs out of rounds, or hits a
    +problem. The builder's `plan.md` is accepted by approving this run: nobody reads it first.

     **This session is the supervisor.** It is the person's own session, usually a long-running one in
     the main checkout, and each `/sdlc-factory:build NNN` adds one change to it. It never builds,
     reviews or edits code: every agent runs as a session of its own in the change's worktree, started
     by `factory.py agent` with `run_in_background`, which files the agent's reply in the change's
    -folder. So the supervisor never waits on an agent. It replies to the person in the turn they
    -asked (`070: spec-writer started`), takes their next request, a second change included, and picks
    -each change up again when its agent's command exits. Every message and every question it puts to
    -the person names the change it is about.
    +folder. So the supervisor never waits on an agent: it replies in the turn the person asked
    ...
    </persisted-output>

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose; uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" "tests/test_skills.py::test_the_supervisor_s_prose_stays_under_its_budgets" "tests/test_skills.py::test_the_build_skill_keeps_its_guards" "tests/test_skills.py::test_the_build_skill_runs_the_same_commands" "tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets" tests/test_supervisor.py 2>&1 | tail -15; uv run --quiet --script plugins/factory/scripts/factory.py instruct --hook
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .....................................................................    [100%]
    69 passed in 30.14s

### Call 8

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose; grep -n "^AGENT_SESSION_ENV" plugins/factory/scripts/factory.py; grep -n "def build_preview\|def build_question\|def build_short" plugins/factory/scripts/*.py
Exit: 75
Output:
    552-cut-supervisor-prose: the machine's slots stayed short for 303.1s, so the command didn't run

### Call 9

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose; grep -n "^AGENT_SESSION_ENV" plugins/factory/scripts/factory.py; grep -n "def build_preview\|def build_question\|def build_short" plugins/factory/scripts/*.py
Exit: 0
Output:
    5519:AGENT_SESSION_ENV = "SDLC_FACTORY_AGENT_SESSION"
    plugins/factory/scripts/factory.py:2163:def build_question(start: dict, check: str | None, sensitive: list[str]) -> str:
    plugins/factory/scripts/factory.py:2261:def build_preview(
    plugins/factory/scripts/factory.py:2419:def build_short(start: dict, check: str | None) -> tuple[str, list[str]]:

### Call 10

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose; sed -n 2163,2420p plugins/factory/scripts/factory.py
Exit: 0
Output:
        pool = [*shown, *(t for t in held if t not in own)]
        dialog, typed = dialog_answers(pool, own)
        return {"details": details, "question": short_question(opening, eye, dialog, typed),
                "typed": typed}  # fmt: skip


    NO_GATE_EYE = "No gate configured: nothing checks a build before its reviewers read it."


    def run_eye(start: dict, check: str | None) -> list[str]:
        """The `⚠ ` lines a build's or a seed's run gives (499 R4): no gate configured, then each
        role on Fable with what Fable spends."""
        eye = [] if check else [NO_GATE_EYE]
        if on := on_fable(start):
            eye.append(f"{_listed([role_name(r) for r in on])} on Fable ({FABLE_SPEND}).")
        return eye


    def build_short(start: dict, check: str | None) -> tuple[str, list[str]]:
        """The build gate's short form (499 R2, R4), from the `start` output `build_question()` reads:

### Call 11

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose; env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script plugins/factory/scripts/factory.py instruct --hook
Exit: 0
Output:
    plugin's root is the folder above the `scripts/` it names): Step 3 of `skills/status/SKILL.md`, and
    `skills/status/factory.md` beside it. Read both at the session's first update, and again after a
    context summary. They hold the order of picks, and *Landing now, or waiting*, which says whether a
    ready change lands now or waits for others.

    ## What only this session knows

    - A background task this session started is an item too, in progress until it ends, blocked once it
      waits or stalls.
    - A design conversation waiting on the person's word is one of their next steps. What it settles is
      written to the seed's `notes.md`, or proposed through `/sdlc:idea`, as soon as it is settled, so a
      context summary can't lose it.
    - A ranked instruction orders the items within a pick, and never lifts one to a higher pick.
    - Anything read outside the scripts says where and when it was read.
    - A command only the person can run carries `!` before it, as they'd type it.
    - A version note or the `■ Setup` line is said once a session.

    Your open instructions, ranked first:
    - S4 #1: Build pull-request support in full
      Build pull-request support in full: the register on GitHub issues and its migration (2026-12-24-17 to 2026-12-24-21), the retrospective, setup and drop through a pull request (2026-12-24-22), the switch from solo (2026-12-24-23), the fact

### Call 12

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose; grep -rnE "orienting|Landing now|One change or several|order of picks|Words about the queue|Noise to filter" plugins/factory/skills plugins/factory/scripts plugins/factory/prompts plugins/factory/README.md skills/status README.md docs/REFERENCE.md docs/PROCESS.md | cut -c1-260
Exit: 0
Output:
    plugins/factory/skills/build/words.md:62:## Words about the queue
    plugins/factory/skills/land/SKILL.md:67:wait, and the update after the train ends, are the factory's `prompts/orienting.md`
    plugins/factory/skills/land/SKILL.md:68:(`${CLAUDE_PLUGIN_ROOT}/prompts/orienting.md`): `Read` it at this session's first landing; the
    plugins/factory/skills/build/SKILL.md:77:**Keep the person oriented.** `Read` the factory's `prompts/orienting.md`
    plugins/factory/skills/build/SKILL.md:78:(`${CLAUDE_PLUGIN_ROOT}/prompts/orienting.md`) at this session's first build; after a context
    plugins/factory/scripts/factory.py:7818:    (`AGENT_SESSION_ENV`) nothing. Else a line naming `orienting.md` by its path in the running
    plugins/factory/scripts/factory.py:7826:    path = PROMPTS_DIR / "orienting.md"
    plugins/factory/scripts/factory.py:7892:            "back to prompts/orienting.md and the open lines, writing nothing"),
    plugins/factory/scripts/factory.py:8268:SESSION_PROMPTS = ("orienting",)
    plugins/factory/prompts/orienting.md:34:context summary. They hold the order of picks, and *Landing now, or waiting*, which says whether a
    skills/status/SKILL.md:137:the steps from Step 3's order of picks: unpushed work, a `priority high` line, a due release, retro,
    skills/status/SKILL.md:230:**The order of picks** sets the steps' order. Take every pick that applies, not only the first: one
    skills/status/factory.md:4:> factory's changes need. `SKILL.md`'s Step 3 keeps the layout and the order of picks; this fills
    skills/status/factory.md:33:## Landing now, or waiting
    plugins/factory/README.md:977:**The supervisor keeps you oriented.** `plugins/factory/prompts/orienting.md` is the first prompt a
    plugins/factory/README.md:982:layout of `/sdlc:status`'s report, which defines it and the order of picks: your ranked
    plugins/factory/README.md:1061:session starts. One file is the session's own, never sent: `orienting.md`, the supervisor's
    docs/REFERENCE.md:2942:  context summary: it prints `prompts/orienting.md` whole, then the open lines, into the

### Call 13

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose; sed -n '/^## Step 2/,/^## Step 3/p' plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    out or refused is a no. If the tool is unavailable or refused, ask the same text, answers in
    parentheses, right after what the preview holds, and stop.

    **Do nothing more for this change until the person says yes.** Approval is for this run only.
    `revise a requirement` takes their words to the spec-writer, and the question is asked again on its
    new draft. Words never go in a command line: write them at the end of the change's `decisions.md`
    (`Write` it with a `# Decisions` heading first when it doesn't exist) as a ticked line,
    `- [x] R<n> (person, revise): <their words, as they gave them>`, `<n>` one past the highest `R`
    there. It is the one write before this WAIT, by a named exception to confirm-before-writing, as
    ship's `findings.md` is: it writes only the change's own uncommitted folder, holds only the
    person's words, and decides nothing. Then, in the background:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task spec --revise <R1>
    ```

    Changing the reviewers or rounds is an edit to `.sdlc/factory.toml`, and `start` run again for
    its new `question`.

    ## Step 3 — Run it

### Call 14

Command:
    cd <path-to-clone>/.claude/worktrees/552-cut-supervisor-prose; sed -n 60,72p plugins/factory/skills/land/SKILL.md; sed -n 30,50p skills/status/factory.md
Exit: 0
Output:
    A line with no rank is a standing instruction: apply it to every step it bears on, and name it only
    when it changes one ("not landing 012 yet: S3").

    ## Landing now, or waiting

    A factory change under Ready lands with `/sdlc-factory:land NNN`, a step under pick 2, after a deploy
    and before a close, though it was touched a moment ago. Several that are ready are one step,
    `/sdlc-factory:land 012 014`, unless one should go alone. Say land now or wait, and why, weighing:

    - **What waits on it**: a change or a seed held for it, a bug it fixes, a ranked instruction it moves.
      Each says land it now.
    - **What is in flight**: another change nearly ready may land with it in one train. One with an open
      question, a stop or a red gate may be hours away, and isn't worth waiting for.
    - **An open deploy**: nothing else closes until it is done, so that step comes first.
    - **A train under way**: a second can't begin. While its loop is running, wait for it.
    - **The machine**: a landing's gate on a full machine, or behind a long gate queue, waits its turn.

    It is a recommendation: the landing asks its own question, and the person decides there.

    ## A train with no loop

