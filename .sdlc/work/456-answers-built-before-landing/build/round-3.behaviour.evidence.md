# Evidence: reviews/round-3/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 291c70cd-8f4e-4f81-ae4b-6c0f330eab5a
Task: review

### Call 1

Command:
    ls .sdlc/work/456-answers-built-before-landing .sdlc/work/456-answers-built-before-landing/build | head -50; cat .sdlc/work/456-answers-built-before-landing/intent.md | head -60
Exit: 0
Output:
    refuses at `stage: test`, so `rebuild` means a whole new run through `restart` for an ESCALATE, or
    `/sdlc:ship` by hand for a READY. The light way that does exist is inside the landing: a `yes,
    with a change` sends the person's words to the builder in the train (`land-fix --ask`, `agent
    --task land-fix`, `land-fix --commit`, `cmd_land_fix()`), gated at the tip and reviewed in a
    `land-<n>` round (`land_verdict()`). A landing review that keeps a change ejects it, and its next
    landing offers the kept lines as the fix (`kept_at_landing()`, one try by `_fix_tried()`); a
    put-back carries the fix in `runs/land-fix-carried` (`LAND_FIX_CARRIED`, `carried_fix()`). So code
    is written after the approver decided, inside a step whose question is about landing.

    ## Outcome

    - A change at `stage: test` with an answer its build doesn't follow (an answer departing from the
      default, or a kept reviewer's or approver's default, with no builder round past its raised round
      saying `- BUILT: D<n>`) is under Needs you on the board and in `status`, ESCALATE or READY alike:
      `factory_records.reading()` gives an `unbuilt` list by a pinned copy of `ask`'s rule, `needs_of()`
      names it, `answered()` turns false, and the card's row reads "Answers not built · build it
      first", its hover naming the lines.
    - `land_signals()` gives an `unbuilt` signal, a new kind in `SIGNAL_KINDS` that autopilot's risk
      budget weighs, so a landing with one never approves itself.
    - The builder writes `- BUILT: D<n>` for every answer a round builds, not only for other roles'

### Call 2

Command:
    cat .sdlc/work/456-answers-built-before-landing/build/round-3.gate.md | head -30
Exit: 0
Output:
    Seconds: 469.1
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update

### Call 3

Command:
    cat .sdlc/work/456-answers-built-before-landing/checks.md; sed -n 60,140p .sdlc/work/456-answers-built-before-landing/intent.md; cat .sdlc/work/456-answers-built-before-landing/build/round-3.directed.md; git status --short | head
Exit: 0
Output:
      default, or fixed?~~ Resolved: a base branch key, `.sdlc/factory.toml` `[patch] review_lines`,
      default 200, 0 meaning always, besides any `[review] sensitive` path (spec R13).
    - ~~Is the new round a task of `/sdlc-factory:build NNN` at `stage: test`, or a skill of its own?~~
      Resolved: a mode of `/sdlc-factory:build NNN`, the patch round (spec R9, R24).
    - ~~How does a run from before the `- BUILT: D<n>` rule read: its changed answers counted unbuilt,
      or trusted as built?~~ Resolved: answers a builder was sent during the build read built by their
      vouched directed record; answers given at decide after the decision read unbuilt (spec R2).
    - ~~Does the round's own gate replace the train's tip gate for that change, or stand beside it?~~
      Resolved: it stands beside it; the train still gates the tip with `[commands] check` (spec R12).
    DIRECTED: R1
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
     M plugins/factory/prompts/decided.md
     D plugins/factory/prompts/land-fix.md
     M plugins/factory/prompts/land-review.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py

### Call 4

Command:
    grep -n "unbuilt" tests/test_autopilot.py | head -20; grep -n "def unbuilt_signals" -A30 plugins/factory/scripts/landing.py | head -50
Exit: 0
Output:
    1225-    asks = factory.patch_asks(root, folder)
    1226-    if kept := kept_at_landing(folder):
    1227-        named = {k["round"] for ask in asks.values() for k in ask["kept"]}
    1228-        if f"land-{kept['round']}" not in named:
    1229-            out.append(f"the landing review kept {len(kept['lines'])} change(s) in "
    1230-                       f"land-{kept['round']}: {build} builds them")  # fmt: skip
    1231-    if carried := carried_fix(root, folder):
    1232-        done = [
    1233-            k for k in asks if factory.vouched(root, folder, factory.patch_path(folder, k, "done"))
    1234-        ]
    1235-        if not any(carried["ask"] in asks[k]["directions"] for k in done):
    1236-            out.append(f"a fix asked at an earlier landing is carried, {carried['ask']}: {build} "
    1237-                       "builds it")  # fmt: skip
    1238-    state = factory.patch_state(root, folder)
    1239-    if state and state["state"] == "stopped":
    1240-        out.append(f"patch round {state['round']} stopped: {state['why']}: {build} again")
    1241-    return out
    1242-
    1243-
    1244-def land_signals(

### Call 5

Command:
    uv run --group dev pytest tests/test_autopilot.py::test_autopilot_holds_a_change_with_an_unbuilt_signal tests/test_modules.py -q -n "${SDLC_CPUS:-2}" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 45%]
    ........................................................................ [ 91%]
    ..............                                                           [100%]
    158 passed in 60.93s (0:01:00)

### Call 6

Command:
    grep -c "BUILT: D<n>" plugins/factory/agents/builder.md; grep -c "patch round" AGENTS.md docs/REFERENCE.md plugins/factory/README.md; ls plugins/factory/prompts | grep -c land-fix
Exit: 0
Output:
    1
    AGENTS.md:1
    docs/REFERENCE.md:4
    plugins/factory/README.md:19
    0

