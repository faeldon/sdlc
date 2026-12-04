# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f6cfed81-a778-4db6-b5c6-22fa2fb41271
Task: review

### Call 1

Command:
    cd .sdlc/work/276-stop-on-agent-ledger-edit && ls && cat intent.md && cat spec.md 2>/dev/null | head -80 && cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -20; git status --short | head
Exit: 0
Output:
    Seconds: 285.6
    Waited: 2874.4
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
     M ../../../AGENTS.md
     M ../../../plugins/factory/README.md
     M ../../../plugins/factory/scripts/factory.py
     M ../../../plugins/factory/scripts/landing.py
     M ../../../plugins/factory/scripts/run_state.py
     M ../../../tests/test_factory_loop.py
    ?? ./
    ?? ../../../tests/test_factory_edits.py

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/276-stop-on-agent-ledger-edit && git diff plugins/factory/scripts | head -400; uv run --group dev pytest tests/test_factory_edits.py -q 2>&1 | tail -8
Exit: 0
Output:
     changed (`reworked()`) and a round only answers wrote (`answer_round()`) are `factory.py`'s, since
     it reads them too. It decides from the rounds alone, reading no state file but `runs/mended`,
    -the vouched `runs/parked.md` and the vouched answered records (`build/round-<N>.answered.md`),
    +the vouched `runs/parked.md`, the vouched `runs/edited.md` (an agent's edit of `decisions.md` or
    +`spec.md`, a stop) and the vouched answered records (`build/round-<N>.answered.md`),
     and the clock only for a park, as `now`, which its caller may give (222 R7); it writes nothing,
     and runs no process but the `git` calls `factory._git` makes for it: never `claude`, never a
     host's command.
    @@ -240,6 +241,8 @@ def loop_state(
         for role in [r for r in mendable if (r, built if r == "builder" else rnd) in done]:
             del mendable[role]
         every = {p for found in mendable.values() for p in found}
    +    # An agent's edit of the person's ledger or the spec: the person's to restore, never mended.
    +    problems += factory.edit_problems(root, folder)
         if moved:
             problems.append(f"HEAD moved from {head} to {tip}: no agent may commit")
         if last and last["round"] > built:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......                                                                   [100%]
    6 passed in 37.41s

### Call 3

Command:
    grep -n "decisions.md" plugins/factory/agents/builder.md plugins/factory/agents/resolver.md | head -20
Exit: 0
Output:
    plugins/factory/agents/builder.md:119:  works, report what is done, and raise it. The person answers it in `decisions.md`, and you're
    plugins/factory/agents/builder.md:128:already answered in `.sdlc/work/NNN-slug/decisions.md` (a ticked line, `→ decided: ...`) is settled:
    plugins/factory/agents/builder.md:183:A default a reviewer or the approver raised (a ledger line in `decisions.md` whose source isn't

## Run 2

Session: ab632dd4-e815-43f8-a076-97078d50d59a
Task: mend

### Call 1

Command:
    cat .sdlc/work/276-stop-on-agent-ledger-edit/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/276-stop-on-agent-ledger-edit/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    ls .sdlc/work/276-stop-on-agent-ledger-edit; git diff --stat $(git merge-base HEAD main) HEAD
Exit: 0
Output:
    build
    decisions.md
    intent.md
    plan.md
    reviews
    runs

### Call 3

Command:
    git diff --stat main...HEAD; git status --short | head
Exit: 0
Output:
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M tests/test_factory_loop.py
    ?? .sdlc/work/276-stop-on-agent-ledger-edit/
    ?? tests/test_factory_edits.py

### Call 4

Command:
    uv run --group dev pytest tests/test_factory_edits.py -q -p no:cacheprovider
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......                                                                   [100%]
    6 passed in 7.06s

### Call 5

Command:
    git diff plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py plugins/factory/scripts/landing.py
Exit: 0
Output:
    +++ b/plugins/factory/scripts/run_state.py
    @@ -9,7 +9,8 @@ an ESCALATE with no reason the script reads (`unreasoned()`), and the gate as it
     (`_gate_state()`, `read_gate()`) and the park in front of it (`_park_state()`). What a round
     changed (`reworked()`) and a round only answers wrote (`answer_round()`) are `factory.py`'s, since
     it reads them too. It decides from the rounds alone, reading no state file but `runs/mended`,
    -the vouched `runs/parked.md` and the vouched answered records (`build/round-<N>.answered.md`),
    +the vouched `runs/parked.md`, the vouched `runs/edited.md` (an agent's edit of `decisions.md` or
    +`spec.md`, a stop) and the vouched answered records (`build/round-<N>.answered.md`),
     and the clock only for a park, as `now`, which its caller may give (222 R7); it writes nothing,
     and runs no process but the `git` calls `factory._git` makes for it: never `claude`, never a
     host's command.
    @@ -240,6 +241,8 @@ def loop_state(
         for role in [r for r in mendable if (r, built if r == "builder" else rnd) in done]:
             del mendable[role]
         every = {p for found in mendable.values() for p in found}
    +    # An agent's edit of the person's ledger or the spec: the person's to restore, never mended.
    +    problems += factory.edit_problems(root, folder)
         if moved:
             problems.append(f"HEAD moved from {head} to {tip}: no agent may commit")
         if last and last["round"] > built:

### Call 6

Command:
    grep -n "^def test" tests/test_factory_edits.py
Exit: 0
Output:
    37:def test_a_builder_session_that_edits_the_ledger_stops_the_run(tmp_path, capsys, monkeypatch):
    60:def test_a_builder_session_that_writes_the_spec_stops_the_run(tmp_path, capsys, monkeypatch):
    76:def test_a_reviewer_is_not_watched(tmp_path, capsys, monkeypatch):
    92:def test_the_script_s_own_writes_never_trip_the_next_session(tmp_path, capsys, monkeypatch):
    111:def test_a_session_cannot_clear_the_stop(tmp_path, capsys, monkeypatch):
    139:def test_a_landing_stops_on_an_agent_s_edit(tmp_path, capsys):

