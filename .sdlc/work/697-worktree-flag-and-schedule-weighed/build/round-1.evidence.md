# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5c0ee2a3-6a02-4fb7-ac94-c35289a5fa76
Task: build

### Call 1

Command:
    ls .sdlc/work/697-worktree-flag-and-schedule-weighed/ && cat .sdlc/work/697-worktree-flag-and-schedule-weighed/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    **To settle and file through `notes.md` where the code confirms it:**

    - `sdlc.py new` makes a change's worktree inside `.claude/worktrees/` with `git worktree add`, takes no
      lock, and so sits where the sweep looks. The docs limit the sweep to worktrees Claude made. If that
      limit goes by the folder, a change proposed through a pull request, clean and pushed, holds no work
      by its rule, and could be removed after `cleanupPeriodDays`. Unknown: say what would settle it.
    - `sdlc.py` never reads `.worktreeinclude`, so a host that already has one must say the same again in
      `commands.worktree_setup`.

    **The verdicts expected** are `keep` for both. If the evidence supports `wrap` somewhere, say so and
    set that marker instead.

    **Steps:** read both sides; write the evaluation; set the two markers; write the two paragraphs, the
    factory's beside *Why the loop is a script of the factory's own*; put the gaps in `notes.md`; add a
    `checks.md` section for each marker and each verdict; run `./check.sh`.
    ?? .sdlc/work/
    75dc1e74 Close 726-change-pr-and-direct-landing-in-their-own-module
    2fed9a82 A change's pull request and direct landing have a module of their own
    4f682e4c Close 693-defaults-confirmed-not-asked

### Call 2

Command:
    grep -n "unevaluated\|overlap" docs/FEATURES.md | head -40; git log --oneline --all -- '.sdlc/work/698-*/evaluation.md' '.sdlc/work/624-*/evaluation.md' | head
Exit: 0
Stages: 0 0
Output:
    13:An entry a Claude Code built-in overlaps carries an overlap marker just before `Specified:`:
    15:`command` or `agent`, the state `unevaluated`, `keep` or `wrap`. `sdlc.py retro`'s `harness`
    17:`unevaluated` one the snapshot shows (`docs/REFERENCE.md`, *Retrospectives*).
    83:- **`worktree`**: the checkout a change is worked in, at `.claude/worktrees/NNN-slug`, so the main checkout stays clean. Overlaps: `flag:--worktree` (unevaluated). Specified: `guide/process.md`. Depends on: `change`.
    99:- **`/sdlc:ship`**: runs the gate, reviews the diff in its passes, writes `findings.md`, and commits the change with its folder. Overlaps: `command:code-review` (keep), `command:ship` (unevaluated), `command:steward` (unevaluated). Speci
    100:- **`/sdlc:close`**: lands a shipped change on the base branch, mirrors it to the tracker, removes its folder in a `Close` commit with its measured trailers, and cleans up. Overlaps: `command:ship` (unevaluated), `command:steward` (unev
    102:- **`/sdlc:status`**: reports the person's ranked instructions, where every open change stands and their next steps, numbered, each with its command; with the factory enabled, its side file `factory.md` adds when to land and what overla
    125:- **`/sdlc-factory:land`**: lands a batch of ready changes as one train: each shipped and closed in order, the gate run at the tip. Overlaps: `command:ship` (unevaluated), `command:steward` (unevaluated). Specified: `plugins/factory/ski
    126:- **`/sdlc-factory:autopilot`**: runs the factory from seed to landing while the person is away, behind one approval of the run's goal (from the direction doc, a register theme, or the person's own) and bounds: it plans the register's s
    252:- **`overlap marker`**: an entry's clause here in the grammar this map's introduction gives, naming a Claude Code built-in that overlaps it and whether it was evaluated (`unevaluated`, `keep`, `wrap`); in the plugin's own repo the retro
    ed5c7fc5 Close 698-workflow-tool-weighed
    3da16305 Claude Code's Workflow tool is weighed against the factory and its spike
    60709a67 Close 624-agent-sessions-weighed
    c14a8c9c factory.py agent is weighed against Claude Code's background sessions

### Call 3

Command:
    sed -n 1,25p docs/FEATURES.md; git show 3da16305 --stat; git show 3da16305:.sdlc/work/698-workflow-tool-weighed/evaluation.md; git show 3da16305:.sdlc/work/698-workflow-tool-weighed/checks.md; git show 3da16305:.sdlc/work/698-workflow-tool-weighed/notes.md
Exit: 0
Output:
    ```sh
    grep -qzE '##[[:space:]]+Verdict:[[:space:]]+the[[:space:]]+factory.s[[:space:]]+loop[[:space:]]+\*\*Keep\.\*\*' .sdlc/work/698-workflow-tool-weighed/evaluation.md
    ```

    ## The evaluation ends the spike's half with a keep verdict

    The change's own evaluation; only rewriting its verdict could fail this.

    ```sh
    grep -qzE '##[[:space:]]+Verdict:[[:space:]]+the[[:space:]]+spike[[:space:]]+\*\*Keep\.\*\*' .sdlc/work/698-workflow-tool-weighed/evaluation.md
    ```
    # Notes

    > Seeds the evaluation proposes, each an unticked line for the landing to file.

    ## Seeds

    - [x] [bug] A spike's recorded cost misses every agent a workflow started in its session: `metrics.branch_figures()` (and `read_events()`, for a change's own sessions) reads `<session>/subagents/agent-*.jsonl` by `toolUseId` alone, while a
    - [x] [idea] Run the paid comparison in `evaluation.md`'s *Cost*: one review round by `factory.py agent` beside the same reviewers started from one workflow at the change's worktree, replies held to a shape with a verdict field, comparing t
    - [x] [bug] `tests/test_hand_gate.py::test_a_hand_gate_gives_up_after_its_wait_and_records_nothing` failed on the remote gate of 2026-12-30 (run 52745261164: `assert 'up to 0.5 seconds' in ''`) on this change's prose-only diff, and passed h

### Call 4

Command:
    git show 3da16305 -- plugins/factory/README.md docs/FEATURES.md | head -60; grep -n "worktree" docs/REFERENCE.md | head -60
Exit: 0
Stages: 0 0
Output:
    1763:newest file its worktree has changed. One untouched for a day is `quiet`, and `/sdlc:status`
    1953:hand moves on from its `stage:` line by what it has touched: to Building once its branch or worktree
    1968:A change whose worktree is stopped mid-rebase (by `resolve`, or a landing) keeps its card, shipped
    2151:git common dir, outside every worktree, and the factory reads a green hand gate only while a line
    2154:protects against an agent's Edit and Write tools, which work in the change's worktree, not against
    2335:`.claude/worktrees/` belongs in `.gitignore`, and `.sdlc/work/` must not be in it: `sdlc.py new`
    2349:is named for, and makes the worktree at `.claude/worktrees/NNN-slug`, where every later step finds
    2350:it as one `new` made. Then it runs the base branch's `commands.worktree_setup`, and says so when that
    2351:goes wrong, leaving the worktree. It asks nothing, since it only makes a local worktree: it never
    2359:- **The local branch has no upstream,** on purpose: a `git pull` in the worktree would bring in the
    2364:its number is another open change's, when something else is at the worktree's path, and when you have
    2381:  runs. `checkout` says so when it makes such a worktree, with the command that takes the branch off
    2386:`/sdlc:intent` settles a change's number before its folder, worktree and branch exist, all named
    2395:  committed. `new` writes it in the change's own worktree, so it reaches `main` with the change's
    2397:  the counter, the folders in `.sdlc/work/` and the open change worktrees, claimed under a lock
    2398:  (`sdlc.lock` in the repo's git dir, which every worktree shares and `git status` never shows). A
    2404:  no number: the worktree keeps its branch's own counter, raised to the change's number only where
    2948:worktree, so a command only a batch runs is unmeasured even when `/sdlc:intent` was recorded. A
    3577:tip, `{checkout}` the change's worktree and `{base}` its merge base, each quoted, within 60
    3957:by the factory or not, when its intent has a `spec_hash:` line. `/sdlc:spec` runs `sdlc.py mark-spec <NNN>` from the change's worktree after its yes,

### Call 5

Command:
    sed -n 1338,1370p docs/REFERENCE.md; echo ----; sed -n 2330,2410p docs/REFERENCE.md
Exit: 0
Output:
      `/sdlc:intent` opens for it, labelled `sdlc`. GitHub hands each number out once, so two people
      or two machines can never collide. Issues and pull requests share the sequence, so numbers run
      `142`, `157`, `1203` rather than one after another. Never a local number instead when GitHub
      can't be reached: `new` refuses.
    - **From a counter**, otherwise: `.sdlc/last-id` holds the last number handed out, and is
      committed. `new` writes it in the change's own worktree, so it reaches `main` with the change's
      commit. Until then `main`'s counter trails what is open, so a number is one past the highest of
      the counter, the folders in `.sdlc/work/` and the open change worktrees, claimed under a lock
      (`sdlc.lock` in the repo's git dir, which every worktree shares and `git status` never shows). A
      change removed by hand before it reaches `main` frees its number; one dropped with `/sdlc:drop`
      keeps it, since its `Drop` commit brings the counter to `main`. A fresh clone carries on from the
      committed counter. Two changes open at once both edit it; the second to close rebases and keeps
      the higher number. This only numbers safely on one machine: two machines that take the same
      number offline write the same line, which merges without a conflict. `sdlc.py checkout` takes
      no number: the worktree keeps its branch's own counter, raised to the change's number only where
      it is missing or lower, for `/sdlc:ship` to commit.

    The tracker decides: GitHub numbers its changes, and every other target (`none`, the default, and
    `command`) numbers them from the counter. An issue whose number a local folder already holds is
    refused. IDs are at least three digits.

### Call 6

Command:
    grep -n "^def cmd_new\|^def _add_worktree\|^def _worktree_highest\|^def cmd_checkout\|worktreeinclude\|EnterWorktree\|ExitWorktree" scripts/*.py plugins/factory/scripts/*.py | head -30; grep -rn "EnterWorktree\|ExitWorktree" skills plugins/factory/skills | head -30
Exit: 0
Stages: 0 0
Output:
    skills/close/pull-request.md:93:After `yes, land it directly`, call `ExitWorktree` first, since the run removes the worktree, and give
    skills/close/SKILL.md:8:  - ExitWorktree
    skills/close/SKILL.md:179:   `ExitWorktree` with `action: "keep"` first, so the session is back in the main checkout before
    skills/close/SKILL.md:181:   answers `No-op: there is no active EnterWorktree session`, the session came in by `cd` or
    skills/close/SKILL.md:194:     inside it (a session that came in by `cd`, which `ExitWorktree` can't bring back). Say so;
    skills/close/SKILL.md:260:- `--force`, `git branch -D`, `ExitWorktree` with `remove`.
    skills/drop/SKILL.md:9:  - ExitWorktree
    skills/drop/SKILL.md:114:3. If this session is in the change's worktree, call `ExitWorktree` with `action: "keep"`, so the
    skills/drop/SKILL.md:117:   EnterWorktree session`, the session came in by `cd` or started there: go on to 4, where exit 3
    skills/drop/SKILL.md:145:- `git push`, `--force`, `git branch -D`, `ExitWorktree` with `remove`.
    skills/intent/batch.md:74:Never `EnterWorktree`. **A refusal from `new` stops the run there:** the changes made so far are
    skills/intent/SKILL.md:12:  - EnterWorktree
    skills/intent/SKILL.md:329:worktree before `EnterWorktree` does, which would leave close nothing to exit. With none
    skills/intent/SKILL.md:335:always does, never to a path `config` named from here. Otherwise, `EnterWorktree` with `path` set to the worktree path `new` printed. If
    skills/intent/SKILL.md:397:worktree, so the next action happens here. Only if `EnterWorktree` didn't move it, the next action
    plugins/factory/skills/spike/SKILL.md:9:  - EnterWorktree
    plugins/factory/skills/spike/SKILL.md:10:  - ExitWorktree
    plugins/factory/skills/spike/SKILL.md:69:Then `EnterWorktree` with `path` set to the printed `worktree`. Read the seed's notes when they
    plugins/factory/skills/spike/SKILL.md:99:Then `ExitWorktree` with `action: "keep"`, so this session is back in the main checkout, and
    plugins/factory/skills/spike/SKILL.md:129:- `not yet, keep working`: `EnterWorktree` with the same `path`, and go back to Step 2.

### Call 7

Command:
    sed -n 3312,3340p scripts/sdlc.py; echo ----; sed -n 3410,3640p scripts/sdlc.py
Exit: 0
Output:
        # checkout `new` ran in.
        if mode == "local":
            _write_state(tree or here, LAST_ID, f"{nid}\n")

        heading = title or slug.replace("-", " ")
        stamp = date.today().isoformat()
        for artifact in wanted:
            text, origin = render_template(home, artifact, nid, slug, stamp, heading)
            if artifact == "intent.md":
                text = text.replace("tier: 1", f"tier: {tier}", 1)
                text = _with_opened(text, datetime.now(UTC).strftime(OPENED_FORMAT))
            (dest / artifact).write_text(text, encoding="utf-8", newline="\n")
            print(f"  created  {dest / artifact}  ({origin} template)")

        print(f"\n■ {name} — tier {tier}, stage: plan")
        print(
            f"    next: fill in {dest}/intent.md "
            f"({'Problem → Outcome → Approach' if tier == 1 else 'Problem → Outcome, then /sdlc:spec'})"
        )
        return 0

### Call 8

Command:
    grep -n "def _step_remove_worktree\|def pull_base\|def landing_pull" scripts/*.py; grep -n "worktree_setup" scripts/sdlc.py skills/intent/SKILL.md plugins/factory/scripts/factory.py | head -20; grep -rn "worktree.*lock\|\"lock\"" scripts/sdlc.py scripts/closing.py | head
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:3929:            return f"  ran      worktree_setup: {filled}"
    scripts/sdlc.py:3930:    return f"  ⚠  worktree_setup went wrong, so run it again: {filled} ({ended})"
    scripts/sdlc.py:3941:    both under `_main_lock()` (`_make_checkout()`). The base branch's `commands.worktree_setup`,
    scripts/sdlc.py:3970:    setup = base["commands"]["worktree_setup"] if base else None
    scripts/sdlc.py:3974:        print(_run_worktree_setup(home, setup, tree))
    scripts/sdlc.py:3976:        print("  no commands.worktree_setup is configured, so nothing was run in it")
    scripts/sdlc.py:15998:    "worktree_setup": ("setup", "bootstrap", "install", "init"),
    skills/intent/SKILL.md:325:`commands.worktree_setup`, run it from the **main checkout** next, in a subshell, `(<command>)`,
    plugins/factory/scripts/factory.py:14453:    """`[commands] worktree_setup` as the base branch holds it (`_base_command()`): what `start`
    plugins/factory/scripts/factory.py:14456:    return _base_command(main, base, "worktree_setup") if base else None
    plugins/factory/scripts/factory.py:14590:    `commands.worktree_setup` is named, never run. The register is never edited. Its `offered_nits`
    plugins/factory/scripts/factory.py:14722:        worktree_setup=_base_setup(main), depends_on=group_depends(ids, seeds),
    plugins/factory/scripts/factory.py:15128:    (`ids`) and the base branch's `commands.worktree_setup`. Its one write is `shown`, in the seed
    plugins/factory/scripts/factory.py:15227:    setup = out["worktree_setup"] = _base_setup(main)
    plugins/factory/scripts/factory.py:15308:    `entry.md` holds, the base branch's `commands.worktree_setup` and the design notes (added,
    scripts/closing.py:142:    return common / "sdlc.lock" if common else sdlc.main_root(home) / ".sdlc" / "lock"
    scripts/sdlc.py:5445:    for step in ("json", "fd", "lock"):
    scripts/sdlc.py:5452:            elif step == "lock":
    scripts/sdlc.py:8897:    refusing with what the worktree shows (`_blocking()`) when git won't; when the rebase is done,
    scripts/sdlc.py:13643:    "jsx", "html", "css", "lock", "cfg", "ini", "sql", "go", "rs", "rb", "java", "kt", "swift",

### Call 9

Command:
    sed -n 1994,2040p scripts/closing.py; echo ----; sed -n 2421,2445p scripts/closing.py; echo ----; sed -n 3904,3980p scripts/sdlc.py; echo ---; sed -n 315,340p skills/intent/SKILL.md
Exit: 0
Output:
    It prints the folder's path, the worktree's and the main checkout's, and the issue's URL when it
    opened one, or took the seed's. A `pulled`, `ahead` or `left` line is the pull of `git.base`
    from the remote's it made first, the base moved only forward: relay it as it is. If it refuses because GitHub can't be reached, stop and say so: it never falls back to
    a local number, which could later collide with an issue's. If `config` named a
    `commands.worktree_setup`, run it from the **main checkout** next, in a subshell, `(<command>)`,
    with `{worktree}` replaced by the worktree's path and `{main}` by the main checkout's — a
    worktree lacks every gitignored thing the repo's tools need, and that command is the repo's own
    account of what those are. The subshell keeps a `cd` in it from moving this session into the
    worktree before `EnterWorktree` does, which would leave close nothing to exit. With none
    configured, skip it and say so.

    Then move **this session** into the worktree, so the human never has to start another. Unless the
    answer was `yes, for the factory`: then the session stays in the checkout it started in, where
    the factory's supervisor runs, and every step below writes to the paths `new` printed, as it
    always does, never to a path `config` named from here. Otherwise, `EnterWorktree` with `path` set to the worktree path `new` printed. If
    the tool isn't available or refuses, carry on from here and say so in Step 6, which then names
    the fallback.

    Then `Edit` the scaffolded `intent.md` at the folder path `new` printed, inside the worktree, to
    replace the template body with the approved draft. Keep the frontmatter the tool stamped, and add

### Call 10

Command:
    sed -n 1,120p plugins/factory/scripts/autopilot.py; grep -n "^def \|^[A-Z_]* = " plugins/factory/scripts/autopilot.py | head -120
Exit: 0
Stages: 0 0
Output:
    1092:def contract_lines(folder: Path) -> list[str]:
    1107:def plan_wave(main: Path, state: dict, items: list[dict], room: int) -> dict:
    1133:def read_plan(
    1214:def out_of_order(wave: list[str], ids: list[str]) -> tuple[str, str] | None:
    1227:def cited_paths(main: Path, text: str) -> list[str]:
    1245:def goal_lines(goal: dict | None) -> list[str]:
    1258:PLANNER_BY = {"named": "named by the person", "judged": "judged in scope by the supervisor"}
    1261:def wave_brief(state: dict, found: list[dict], room: int, problem: str | None) -> str:
    1286:def write_brief(main: Path, state: dict, name: str, text: str) -> Path:
    1293:def seed_text(main: Path, seed: str) -> str:
    1308:def open_seed(
    1389:def _slug(text: str) -> str:
    1395:OUTCOME_ID_RE = re.compile(r"\bO\d+\b")
    1396:GOAL_REF_RE = re.compile(r"\bG\d+\b")
    1398:NNN_HEADING_RE = re.compile(r"^# NNN\b", re.M)
    1399:ORIGIN_LINE_RE = re.compile(r"^Origin:\s*(\S+)", re.M)
    1402:def seed_origin(main: Path, seed: str) -> str:
    1409:def intent_serves(
    1432:def opened_intent(
    1471:def open_wave(main: Path, state: dict, items: list[dict], room: int) -> dict:

### Call 11

Command:
    sed -n 163,182p plugins/factory/scripts/autopilot.py; sed -n 265,300p plugins/factory/scripts/autopilot.py; sed -n 727,832p plugins/factory/scripts/autopilot.py; sed -n 1042,1092p plugins/factory/scripts/autopilot.py; grep -n "^def \|^[A-Z_]* = " plugins/factory/scripts/autopilot.py | sed -n 120,250p
Exit: 0
Stages: 0 0
Output:
    1857:def starts(main: Path, state: dict, running: dict, items: list[dict]) -> list[tuple[str, object]]:
    1899:def state_copy(state: dict) -> dict:
    1903:def cancelled(main: Path) -> bool:
    1908:def run_loop(main: Path) -> int:
    1922:def _run_loop(main: Path) -> int:
    1973:def end_reason(state: dict) -> str:
    1985:def hand_back(main: Path, state: dict) -> None:
    2008:def end_run(main: Path, state: dict) -> int:
    2026:def register_moved(main: Path, state: dict) -> dict | None:
    2042:def summary(main: Path, state: dict) -> dict:
    2072:def plan_lines(plans: list[dict]) -> list[str]:
    2089:def write_summary(main: Path, state: dict) -> Path:
    2177:DEPLOY_STOPPED = "a landing's deploy stopped the run"
    2180:def preview_question(
    2220:LOCAL_LANDS = "lands the rest in batches as by=autopilot"
    2224:PR_LANDS = (
    2230:def own_line(main: Path) -> str:
    2239:def preview(main: Path, bounds: dict, goal_arg: str | None = None) -> dict:
    2324:def begin_refusals(main: Path, bounds: dict, cfg: dict) -> list[str]:
    2356:def cmd_autopilot(

### Call 12

Command:
    sed -n 1908,2026p plugins/factory/scripts/autopilot.py; sed -n 2239,2420p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
                                 "goal": fixed, **({"ranking": ranked} if ranked else {})})  # fmt: skip
        if mode == "cancel":
            where = factory._slot_dir(main)
            with autopilot_lock(main) as held:
                if held or where is None:
                    return factory.emit({"refusals": ["no autopilot --run is under way"]}, 1)
            (where / AUTOPILOT_CANCEL).write_text("cancel\n", encoding="utf-8", newline="\n")
            return factory.emit({"state": "cancelling", "after": "the steps in flight"})
        state = read_state(main)
        if mode == "summary":
            if state is None:
                return factory.emit({"refusals": ["no autopilot run to summarise"]}, 1)
            with autopilot_lock(main) as held:
                return factory.emit({"running": not held, **summary(main, state)})
        with autopilot_lock(main) as held:
            if not held:
                return factory.emit({"refusals": [UNDER_WAY]}, 1)
            if state is None:
                return factory.emit({"refusals": ["no autopilot run: --begin it first"]}, 1)
            return run_loop(main)

### Call 13

Command:
    cd <path-to-clone> && ls .sdlc/reports/autopilot/ 2>&1; for d in .sdlc/reports/autopilot/*/; do echo "== $d"; ls $d; head -40 $d/summary.md 2>/dev/null; done
Exit: 0
Output:
    - Wave 1, Ship's re-review loop has no end but the person stopping it: 2026-12-04-10 at tier 2 (opens beside 12. It touches core `skills/ship/SKILL.md` and `preflight`/`ship_question()` in `scripts/sdlc.py`, which no other seed in this wave
    - Wave 1, The landing's commit picks up the wrong content: opens nothing
    - Wave 1, The build skill sends a factory change to ship instead of land: opens nothing
    - Wave 2, Landing a factory change can commit the wrong thing or leave a record that fails the next gate: 2026-12-04-26 at tier 1 (still true: `cmd_land_fix()` in `plugins/factory/scripts/landing.py` takes every path `_dirty()` lists outsid
    - Wave 2, The person's control over a factory run and its landing: opens nothing
    - Wave 2, The supervisor sends a factory change to ship by hand: opens nothing
    - Wave 3, A landing's stop record fails the next gate: 2026-12-04-27 at tier 1 (first, and the only one this wave: the fix belongs where `runs/land-step.md`'s `- PROBLEM:` lines are written, in `_land_step_text()`/`_record_land()` (plugins/
    - Wave 3, The landing makes the person ship by hand: opens nothing
    - Wave 3, A finished build stalls or loses the person's direction: opens nothing
    - Wave 4, Each answer the person gives costs a whole round at full review depth: 2026-12-04-15 at tier 2 (the only seed here that no in-flight change is editing. It changes how `factory.py` picks a round's reviewers and what diff they get,
    - Wave 4, A person's answer or direction doesn't reach the build, or is raised again: opens nothing
    - Wave 4, A finished change is left stalled or steered to the wrong landing: opens nothing
    - Wave 4, The landing records the wrong impact or drops what it should record: opens nothing
    - Wave 5, The factory's build report steers the person to ship by hand instead of to the landing: 2026-11-22-52 at tier 1 (still true: `plugins/factory/skills/build/SKILL.md` still says "The person ships it with `/sdlc:ship`, from that work
    - Wave 5, An answered decision or a person's later direction never reaches the build: opens nothing
    - Wave 5, A finished build is left at `stage: build`: opens nothing
    - Wave 5, The landing records something other than what the person judged: opens nothing
    - Waits: 2026-12-04-13: needs `plugins/factory/scripts/factory.py`, `plugins/factory/scripts/run_state.py` and `plugins/factory/agents/builder.md`. 257-answer-round-reviews-delta (building) changes how a round after a person's answer runs,
    - Waits: 2026-12-04-14: the decided-line format and how a decision is handed to the builder and reviewers are in `plugins/factory/scripts/factory.py` and the agent prompts. 257 (building) is changing the same answered-decision round there.
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/697-worktree-flag-and-schedule-weighed

### Call 14

Command:
    cd <path-to-clone> && ls .sdlc/reports/autopilot/*/intents .sdlc/reports/autopilot/*/runs; sed -n '/^## Landed/,$p' .sdlc/reports/autopilot/20261204T074031Z/summary.md
Exit: 0
Output:
    - 250-person-steps-at-landing spec (spec): spec.md copied unseen → write-spec --by autopilot
    - 251-ship-rereview-reads-fixes spec (spec): spec.md copied unseen → write-spec --by autopilot
    - 256-land-step-placeholders 2026-12-04-27 (intent): intent opened from seed 2026-12-04-27 → tier 1
    - 257-answer-round-reviews-delta 2026-12-04-15 (intent): intent opened from seed 2026-12-04-15 → tier 2
    - 257-answer-round-reviews-delta spec (spec): spec.md copied unseen → write-spec --by autopilot
    - 258-build-report-names-land 2026-11-22-52 (intent): intent opened from seed 2026-11-22-52 → tier 1

    ## Budgets

    - Review debt: 12 of 40, by kind {"intent": 6, "spec": 6}
    - Change risk: 0 of 30, by change {}

    ## Risks to weigh

    - nothing landed

    ## Fixing a call

    A call you disagree with is fixed forward: a revert of the landed change, or a new seed through /sdlc:idea. Autopilot never edits a landed change.
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/697-worktree-flag-and-schedule-weighed

### Call 15

Command:
    grep -n "^## \|^### \|Why the loop is a script\|Why .* own\*\*" plugins/factory/README.md | sed -n 1,200p | grep -n -i "autopilot\|why\|^.*## " | head -60; grep -n "\-\-run\|run_in_background\|resume\|asleep\|machine\|laptop" plugins/factory/skills/autopilot/SKILL.md | head -30
Exit: 0
Stages: 0 0
Output:
    4:1077:### The patch round
    5:1139:## Decisions that are yours
    6:1335:## The agents
    7:1366:**Why each agent is a `claude -p` of the factory's own** (624). Claude Code's background sessions
    8:1383:**Why the loop is a script of the factory's own** (698). Claude Code's `Workflow` tool, a script
    9:1438:### Each agent's effort, and Fable on your word
    10:1470:## What it leaves in the change's folder
    11:1749:## Configuration: `.sdlc/factory.toml`
    12:1892:### Tuning the settings
    13:1914:## Autopilot
    14:2060:### Why these defaults
    15:2098:## Mechanism
    16:2274:### What sdlc reads and writes of the factory's
    17:2350:## License
    11:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --run)'
    28:**The script is the scheduler, never this session.** `factory.py autopilot --run` holds the queue,
    30:so a closed terminal or a compacted session loses nothing and a rerun resumes it. Each judgment
    192:true`, when `land.auto` is off there, while a `train --run` or another autopilot runs, with no
    197:start the loop with `run_in_background`, and end the turn:
    200:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --run

### Call 16

Command:
    sed -n 1366,1400p plugins/factory/README.md; echo ====; sed -n 1914,2098p plugins/factory/README.md; sed -n 20,40p plugins/factory/skills/autopilot/SKILL.md; sed -n 185,215p plugins/factory/skills/autopilot/SKILL.md
Exit: 0
Output:
    refuses, show its refusals and stop.** Otherwise it writes the run's state in the git common dir,
    the ranking's lines in it as `ranking`, removes the ranking's file, and prints the run's `id`. Then
    start the loop with `run_in_background`, and end the turn:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --run
    ```

    Say that autopilot is running, its bounds, that `/sdlc-factory:autopilot` again shows where it
    stands and offers to stop it, and that its summary will be at
    `.sdlc/reports/autopilot/<id>/summary.md`. When the loop exits, read its JSON (`reason`, `goal`,
    `ranking`, `landed`, `proposed`, `in_flight`, `held`, `left`, `calls`, `debt`, `risk`,
    `register`, `usd`, `hours`, `summary`) and report it: why it ended, the goal, the ranking it ran
    under, what landed, each change `proposed` with its pull request (the train left under way, and
    `/sdlc-factory:land` finishing each once GitHub merges it), what is held and why, each seed left
    for the person as already fixed or wrong, each budget against its limit, whether the register grew
    faster than the run drained it, and where the summary and `escalations.md` are. Say plainly that every call in them was autopilot's, for the person to
    review, and that a call they disagree with is fixed forward.

    ## Out of scope

### Call 17

Command:
    ls .claude/; cat .claude/settings.json 2>/dev/null | head -40; cat .worktreeinclude 2>/dev/null; grep -rn "worktreeinclude\|cleanupPeriodDays" --include=*.py --include=*.md . | grep -v "^./.sdlc/work" | head; grep -n "worktree_setup" .sdlc/config.toml
Exit: 0
Output:
          "Bash(uv run --quiet --script */scripts/sdlc.py findings *)",
          "Bash(uv run --quiet --script */scripts/sdlc.py groups *)",
          "Bash(uv run --quiet --script */scripts/sdlc.py tune *)",
          "Bash(uv run --quiet --script */scripts/sdlc.py groom *)"
        ]
      },
      "attribution": {
        "commit": "",
        "pr": "",
        "sessionUrl": false
      },
      "enabledPlugins": {
        "sdlc@sdlc": true,
        "sdlc-factory@sdlc": true
      }
    }
    .sdlc/work/697-worktree-flag-and-schedule-weighed/intent.md:91:  `cleanupPeriodDays`, unless they hold uncommitted or unpushed work. Its list of what it leaves alone
    .sdlc/work/697-worktree-flag-and-schedule-weighed/intent.md:93:- `.worktreeinclude` copies chosen gitignored files into a worktree Claude makes.
    .sdlc/work/697-worktree-flag-and-schedule-weighed/intent.md:133:  by its rule, and could be removed after `cleanupPeriodDays`. Unknown: say what would settle it.
    .sdlc/work/697-worktree-flag-and-schedule-weighed/intent.md:134:- `sdlc.py` never reads `.worktreeinclude`, so a host that already has one must say the same again in

### Call 18

Command:
    sed -n '/^\[git\]/,/^\[/p' .sdlc/config.toml; grep -n "autopilot" -A8 .sdlc/factory.toml | head -20; grep -n "PROPOSED_REF =\|def _propose\b" scripts/*.py | head; grep -n "trusted only on the machine\|records ledger" plugins/factory/README.md | head -5
Exit: 0
Stages: 0 0
Output:
    7-# is this plugin's one front end, so a factory change to it gets the UI and UX reviewers, judging
    8-# screenshots of the board as that change built it; and the approver runs on sonnet for one
    9-# window (the comment above [models]).
    --
    11:[autopilot]
    12-# M25, from the retrospective of 2026-11-22: one bounded run, read beside the supervised factory's.
    13-enabled = true
    14-
    15-[ui]
    16-# The board over a scratch repo built from the fixture's copy, with a change in every state a card
    17-# can show, served by this checkout's own scripts/sdlc.py (tests/fixtures/board/serve.sh).
    18-serve = "sh tests/fixtures/board/serve.sh {fixture} {port}"
    19-fixture = "tests/fixtures/board/changes"
    scripts/land_change.py:782:def _propose(c: sdlc.closing._Close) -> int:
    scripts/sdlc.py:5969:PROPOSED_REF = "refs/sdlc/proposed/"
    887:  Once it ends, the script adds one row to the records ledger: its verdict by the gate's own
    926:  report's hash, vouched by the records ledger), and adds to it for each answer after. Such a
    995:  vouched for in the records ledger: each command, its exit, its pipe's stage exits when recorded,
    1209:records ledger, from the ledger's text it read to the text it wrote. So a direction you give while
    1380:when it has one. The guards around the call (the records ledger, the `HEAD` stop, the machine's

### Call 19

Command:
    cd <path-to-clone> && claude --version; ls .sdlc/reports/ | grep harness; f=$(ls .sdlc/reports/harness-*.json | tail -1); echo $f; grep -o '"--worktree"\|"schedule"\|"/schedule"\|"loop"' $f | sort | uniq -c
Exit: 0
Output:
    2.1.352 (Claude Code)
    harness-2026-12-27.json
    harness-audit-2026-12-07.md
    .sdlc/reports/harness-2026-12-27.json
       1 "--worktree"
       1 "loop"
       1 "schedule"
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/697-worktree-flag-and-schedule-weighed

### Call 20

Command:
    grep -n "def _make_checkout" -A30 scripts/sdlc.py | grep -n "worktree\|lock"; grep -rn '"--lock"\|worktree", "lock' scripts plugins/factory/scripts | head
Exit: 0
Stages: 1 0
Output:
    4:3873-    """Make change `name`'s worktree at `commit`: (path, what git said though it was made, or
    5:3874-    None) or (None, why). Under `_main_lock()`, where what another session may have done since is
    7:3876-    worktree can't be made, so no worktree stands that close would refuse for want of it. The branch
    19:3888-    tree, why = _add_worktree(home, name, commit, there)
    21:3890-        # A host's `post-checkout` hook that fails has git fail with the worktree standing.
    25:3894-            return None, f"git worktree add failed: {why}" + (f". {left}" if left else "")

### Call 21

Command:
    grep -n '"new"' plugins/factory/scripts/factory.py | head -5; sed -i '' 's/Overlaps: `flag:--worktree` (unevaluated)/Overlaps: `flag:--worktree` (keep)/; s/Overlaps: `command:schedule` (unevaluated)/Overlaps: `command:schedule` (keep)/' docs/FEATURES.md 2>/dev/null; git diff --stat
Exit: 0
Output:
    15462:        argv = ["new", meta.get("slug") or "", "--tier", meta.get("tier") or "", "--title"]
     docs/FEATURES.md | 4 ++--
     1 file changed, 2 insertions(+), 2 deletions(-)

### Call 22

Command:
    git status --short; git diff docs/FEATURES.md | grep '^[-+]' | cut -c1-200
Exit: 0
Stages: 0 0 0
Output:
     M docs/FEATURES.md
    ?? .sdlc/work/
    --- a/docs/FEATURES.md
    +++ b/docs/FEATURES.md
    -- **`worktree`**: the checkout a change is worked in, at `.claude/worktrees/NNN-slug`, so the main checkout stays clean. Overlaps: `flag:--worktree` (unevaluated). Specified: `guide/process.md`. Depe
    +- **`worktree`**: the checkout a change is worked in, at `.claude/worktrees/NNN-slug`, so the main checkout stays clean. Overlaps: `flag:--worktree` (keep). Specified: `guide/process.md`. Depends on:
    -- **`/sdlc-factory:autopilot`**: runs the factory from seed to landing while the person is away, behind one approval of the run's goal (from the direction doc, a register theme, or the person's own)
    +- **`/sdlc-factory:autopilot`**: runs the factory from seed to landing while the person is away, behind one approval of the run's goal (from the direction doc, a register theme, or the person's own)

### Call 23

Command:
    awk '/^```sh/{f=1;next}/^```/{f=0}f' .sdlc/work/697-*/checks.md > /tmp/697-checks.txt; n=0; while IFS= read -r c; do n=$((n+1)); sh -ec "$c" && echo "check $n: pass" || echo "check $n: FAIL"; done < /tmp/697-checks.txt
Exit: 0
Output:
    check 1: pass
    check 2: pass
    check 3: pass
    check 4: pass
    check 5: pass
    check 6: pass
    check 7: pass

### Call 24

Command:
    grep -n "flag:--worktree\` (keep)\|command:schedule\` (keep)" docs/FEATURES.md | cut -c1-12
Exit: 0
Stages: 0 0
Output:
    83:- **`work
    126:- **`/sd

### Call 25

Command:
    n=0; while IFS= read -r c; do n=$((n+1)); sh -ec "$c" && echo "check $n: pass" || echo "check $n: FAIL"; done < /tmp/697-checks.txt
Exit: 0
Output:
    check 1: FAIL
    check 2: FAIL
    check 3: FAIL
    check 4: FAIL
    check 5: FAIL
    check 6: FAIL
    check 7: FAIL

### Call 26

Command:
    n=0; while IFS= read -r c; do n=$((n+1)); sh -ec "$c" && echo "check $n: pass" || echo "check $n: FAIL"; done < /tmp/697-checks.txt; git diff --stat; git grep -n "unevaluated" -- docs README.md plugins/factory/README.md | grep -v "^docs/FEATURES.md:\(99\|100\|119\|125\):" | cut -c1-220; git grep -n "flag:--worktree\|command:schedule" | cut -c1-160
Exit: 0
Output:
    check 3: pass
    check 4: pass
    check 5: pass
    check 6: pass
    check 7: pass
     docs/FEATURES.md          |  4 ++--
     docs/REFERENCE.md         | 15 ++++++++++++++-
     plugins/factory/README.md | 14 ++++++++++++++
     3 files changed, 30 insertions(+), 3 deletions(-)
    docs/FEATURES.md:15:`command` or `agent`, the state `unevaluated`, `keep` or `wrap`. `sdlc.py retro`'s `harness`
    docs/FEATURES.md:17:`unevaluated` one the snapshot shows (`docs/REFERENCE.md`, *Retrospectives*).
    docs/FEATURES.md:252:- **`overlap marker`**: an entry's clause here in the grammar this map's introduction gives, naming a Claude Code built-in that overlaps it and whether it was evaluated (`unevaluated`, `keep`, `wrap`
    docs/REFERENCE.md:3405:`Specified:` (kind `cli`, `flag`, `tool`, `command` or `agent`; state `unevaluated`, `keep` or
    docs/REFERENCE.md:3407:no such kind), and `propose: "Evaluate <kind>:<name> against <feature>"` for each `unevaluated`
    docs/FEATURES.md:83:- **`worktree`**: the checkout a change is worked in, at `.claude/worktrees/NNN-slug`, so the main checkout stays clean. Overlaps: `flag:--w
    docs/FEATURES.md:126:- **`/sdlc-factory:autopilot`**: runs the factory from seed to landing while the person is away, behind one approval of the run's goal (fro
    tests/test_feature_map.py:134:    good = line.format("`flag:--worktree` (wrap), `agent:Explore` (keep)")
    tests/test_retro.py:9411:- **`worktree`**: a checkout. Overlaps: `flag:--worktree` (wrap). Specified: `guide/process.md`. Depends on: nothing.
    tests/test_retro.py:9585:    assert rows["flag:--worktree"]["present"] is False
    tests/test_retro.py:9621:    assert h["wraps"] == [{"feature": "worktree", "built_in": "flag:--worktree", "present": True,

### Call 27

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 697 2>&1 | tail -25
Exit: 0
Stages: 0 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/697-worktree-flag-and-schedule-weighed/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it run

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 28

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 697 2>&1 | grep -E "passed|failed|error|ruff|files? (already|would)|Check:|green|red" | head -20
Exit: 0
Stages: 0 0 0
Output:
    697-worktree-flag-and-schedule-weighed: this code already passed an earlier check (2026-12-30T16:32:48Z), which the round's snapshot takes as its gate; nothing ran

