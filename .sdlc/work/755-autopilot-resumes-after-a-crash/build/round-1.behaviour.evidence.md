# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bb047487-7cef-4bee-a658-dfcecaed612f
Task: review

### Call 1

Command:
    cd .sdlc/work/755-autopilot-resumes-after-a-crash && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -120; cat build/round-1.gate.md | head -30; cat checks.md
Exit: 0
Output:
    grep -qzE 'missed[[:space:]]+run[[:space:]]+is[[:space:]]+made[[:space:]]+up[[:space:]]+once' plugins/factory/skills/autopilot/SKILL.md
    grep -qzE 'stops[[:space:]]+the[[:space:]]+run[[:space:]]+for[[:space:]]+good' plugins/factory/skills/autopilot/SKILL.md
    grep -qzE 'task[[:space:]]+can[[:space:]]+be[[:space:]]+deleted' plugins/factory/skills/autopilot/SKILL.md
    ```

    ## The docs name the resume

    R12: the factory README, `docs/FEATURES.md` and `autopilot.py`'s docstring each name `--resume` and
    what it brings; only a revert of those lines could remove them.

    ```sh
    grep -qzE '[*][*]Resuming[[:space:]]+after[[:space:]]+a[[:space:]]+crash[*][*][[:space:]]+[(]755[)]' plugins/factory/README.md
    grep -qF '`loop.log`' plugins/factory/README.md
    grep -qzE 'read[[:space:]]+between[[:space:]]+steps[[:space:]]+and[[:space:]]+as[[:space:]]+a[[:space:]]+loop[[:space:]]+starts' plugins/factory/README.md
    grep -qzE 'a[[:space:]]+local[[:space:]]+timer[[:space:]]+now[[:space:]]+resumes' plugins/factory/README.md
    grep -qzE "machine's[[:space:]]+own[[:space:]]+scheduler" plugins/factory/README.md
    grep -czE 'it[[:space:]]+could[[:space:]]+resume[[:space:]]+a[[:space:]]+begun' plugins/factory/README.md | grep -qx 0
    grep -qzE 'factory[.]py[[:space:]]+autopilot[[:space:]]+--resume' docs/FEATURES.md
    grep -qzE '`--resume`[[:space:]]+[(]`resume[(][)]`, 755[)]' plugins/factory/scripts/autopilot.py
    ```

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/755-autopilot-resumes-after-a-crash && git diff --stat 6b13a098f5 HEAD | tail -15; grep -n "resume" plugins/factory/skills/autopilot/SKILL.md | head -20; grep -n "resume" plugins/factory/scripts/autopilot.py | head -60
Exit: 0
Stages: 0 0
Output:
    78:# What a scheduled task is told, with `--begin`'s `resume.command` in it (755 R9).
    1574:    begins, and `resume_train()` before a train it left runs again (729 D3)."""
    1675:def resume_train(main: Path, state: dict) -> dict:
    2055:            found.append(("train", lambda: resume_train(main, state_copy(state))))
    2219:# ---------------------------------------------------------------- a run resumed (755)
    2235:    """`Popen`'s arguments that let the loop outlive whatever ran `--resume`: a new session on
    2268:def resume(main: Path) -> int:
    2269:    """`autopilot --resume` (755): carry on a run whose loop's process ended, or say in one line
    2270:    why not and exit 0: `none` to resume, read before the lock's probe so that answer writes
    2274:    itself, and of two resumes at once the second's loop is refused `UNDER_WAY`."""
    2290:    return factory.emit({"state": "resumed", "id": state["id"], "log": log,
    2294:def resume_hint(main: Path) -> dict:
    2295:    """What a scheduled task runs to resume the run (R9): the command, built here since no skill
    2299:    command = f"uv run --quiet --script {script} autopilot --resume"
    2640:        refusals.append("an autopilot run is under way: --run resumes it, or --cancel ends it")
    2649:    """`autopilot --preview|--begin|--run|--cancel|--summary|--resume`: the one WAIT's words, the
    2651:    loop started again after a crash (`resume()`, 755).
    2688:                             "resume": resume_hint(main)})  # fmt: skip
    2689:    if mode == "resume":
    2690:        return resume(main)

### Call 3

Command:
    sed -n 2219,2310p plugins/factory/scripts/autopilot.py; sed -n 2625,2700p plugins/factory/scripts/autopilot.py; sed -n 205,230p plugins/factory/skills/autopilot/SKILL.md
Exit: 0
Output:
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --run
    ```

    Say that autopilot is running, its bounds, that `/sdlc-factory:autopilot` again shows where it
    stands and offers to stop it, and that its summary will be at
    `.sdlc/reports/autopilot/<id>/summary.md`.

    Then tell them, in a few lines built from `--begin`'s `resume`, how to have the run resume by
    itself if its loop's process ends (this session closed, the machine restarted): a local scheduled
    task in Claude Desktop, run every `resume.every`, in the folder `resume.folder`, with
    `resume.prompt` pasted as printed. Say what the task needs: the app running, the computer awake,
    and permission to run that one command, granted by the task's permission mode or an allow rule of
    their own, since the plugin proposes none. Say that a missed run is made up once, and a tick with
    nothing to resume changes nothing; that `--cancel` (this skill again) stops the run for good; and
    that the task can be deleted once the run ends. These lines approve nothing, and this session
    never runs `resume.command` itself.

    When the loop exits, read its JSON (`reason`, `goal`,
    `ranking`, `landed`, `proposed`, `in_flight`, `held`, `left`, `calls`, `debt`, `risk`,
    `register`, `usd`, `hours`, `summary`) and report it: why it ended, the goal, the ranking it ran

### Call 4

Command:
    grep -n "def _run_loop" -A30 plugins/factory/scripts/autopilot.py | grep -n -i cancel; grep -n "still_working" plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    2:2085-    # A cancel file found here is this run's (755 R8): `--begin` and `end_run()` remove any other.
    6:2089-    state["cancel"] = False
    9:2092-    told = False  # `train --cancel` sent to the train in flight
    29:2112-            ends = cancelled(main) or state.get("code_changed") or state.get("deploy_stop")
    30:2113-            if ends and not state["cancel"]:
    31:2114-                state["cancel"] = True
    12:(`still_working()`, which `--run` checks too). This repo lists the file in `[review] sensitive`
    2222:def still_working(main: Path, state: dict) -> list[str]:
    2248:    runs `still_working()` again under it. The log's path; `OSError` when it can't start."""
    2283:        if names := still_working(main, state):
    2716:        if names := still_working(main, state):

### Call 5

Command:
    sed -n 2700,2740p plugins/factory/scripts/autopilot.py; t=$(mktemp -d) && cd $t && git init -q && git commit -q --allow-empty -m i && uv run --quiet --script <path-to-clone>/.claude/worktrees/755-autopilot-resumes-after-a-crash/plugins/factory/scripts/factory.py autopilot --resume; echo exit $?; git status --porcelain
Exit: 0
Output:
            with autopilot_lock(main) as held:
                return factory.emit({"running": not held, **summary(main, state)})
        with autopilot_lock(main) as held:
            if not held:
                return factory.emit({"refusals": [UNDER_WAY]}, 1)
            if state is None:
                return factory.emit({"refusals": ["no autopilot run: --begin it first"]}, 1)
            if state.get("ended"):
                # An ended run, a cancelled one included, is never run again (729 D5): its bounds were
                # approved for it alone, and a train it left is the person's, never its own to land.
                return factory.emit({"refusals": [ENDED_RUN]}, 1)
            if names := still_working(main, state):
                return factory.emit({"refusals": [f"{STILL_WORKING}: {', '.join(names)}"]}, 1)
            return run_loop(main)
    {
      "state": "none",
      "said": "no autopilot run to resume: a run is begun only behind the skill's question"
    }
    exit 0
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/755-autopilot-resumes-after-a-crash

### Call 6

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "resume or cancel_waiting or begin_clears or still_working or detach or timer or grants_resume or no_loop_starts" -n 2 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    .................                                                        [100%]
    17 passed in 1.35s

