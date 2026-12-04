# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e39fbd7d-e84b-40b9-932a-5f25bbfc582f
Task: review

### Call 1

Command:
    cd .sdlc/work/264-mend-spent-way-on && ls . build reviews 2>/dev/null; cat intent.md; cat build/round-1.gate.md | head -30; cat checks.md 2>/dev/null; cat decisions.md 2>/dev/null | head -30
Exit: 0
Output:
    Tree: unchanged

    Last 80 lines of its output:

        ........................................................................ [ 29%]
        ........................................................................ [ 31%]
        ........................................................................ [ 32%]
        ........................................................................ [ 34%]
        ........................................................................ [ 35%]
        ........................................................................ [ 37%]
        ........................................................................ [ 38%]
        ........................................................................ [ 40%]
        ........................................................................ [ 42%]
        ........................................................................ [ 43%]
        ........F............................................................... [ 45%]
        ........................................................................ [ 46%]
        ........................................................................ [ 48%]
        ........................................................................ [ 49%]
        ........................................................................ [ 51%]
        ........................................................................ [ 52%]

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/264-mend-spent-way-on && grep -n "^## Attempt\|^Verdict\|^GATE" .sdlc/work/264-mend-spent-way-on/build/round-1.gate.md; cat .sdlc/work/264-mend-spent-way-on/spec.md | head -120; git status --short | head -20
Exit: 0
Output:
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/fixtures/board/changes/006-draft-purge/runs/stopped.md
     M tests/fixtures/board/changes/013-draft-rename/runs/stopped.md
     M tests/test_board.py
     M tests/test_factory_agent.py
     M tests/test_factory_decisions.py
     M tests/test_factory_docs.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_prompts.py
     M tests/test_sdlc.py
     M tests/test_skills.py

### Call 3

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_agent.py tests/test_land.py tests/test_train.py tests/test_factory_loop.py tests/test_modules.py -k "reask or mend or stop_text or hand" 2>&1 | tail -8; uv run --group dev pytest -q tests/test_factory_agent.py::test_a_spent_mend_beside_another_cause_stays_rerun tests/test_factory_loop.py::test_stop_text_writes_every_way 2>&1 | tail -4
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ....................................................                     [100%]
    52 passed in 90.40s (0:01:30)
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 2.51s

### Call 4

Command:
    sed -n 120,200p .sdlc/work/264-mend-spent-way-on/spec.md
Exit: 0
Output:
      checks. It tells the builder to read its round's report and the worktree as it stands, run what
      the report's claims rest on, and give the report again with its `## Evidence`. It never says to
      build anything new.

    The session is new (`uuid4`, `--session-id`) and is never appended to `runs/<agent>.sessions`. The
    reply target, `_record_mend()`/`_unrecord_mend()`, the evidence record and the `runs/mended` line
    follow the mend's path in `cmd_agent()`.

    **What the person sees.**
    - `stop_text()` already writes `STOPPED:`, `NEXT:` and the `WAYS_WHY` sentence for any key, so the
      new keys need only their entries.
    - `factory_records.read_stop()` reads them once `STOPPED_RE` (both copies) lists them.
    - `status` and the board get their words from `FACTORY_STOP_NEEDS` and the `NEXT:` line.
    - `mend_running()` accepts `way` `reask`, so a reask in flight within the agent's timeout reads as
      mending. The board needs no code beyond what `needs_of()` and the record give it.
    - `WAYS_WHY["reask"]` says the reply still won't read after its mend, that a rerun of
      `/sdlc-factory:build` asks the role once more in a fresh session (a paid run, behind its
      question), and that `/sdlc:ship` is the other way.
    - `WAYS_WHY["hand"]` says the mend and the fresh session were both used, no rerun can change the
      reply, and ship by hand reviews the change afresh.

### Call 5

Command:
    uv run --group dev pytest -q -n 4 tests/test_skills.py tests/test_factory_docs.py tests/test_sdlc.py tests/test_board.py tests/test_prompts.py tests/test_factory_decisions.py -k "reask or way or needs or stop or mend or start" 2>&1 | tail -5; cat .sdlc/work/264-mend-spent-way-on/decisions.md 2>&1 | head -3
Exit: 0
Output:
    ........................................................................ [ 44%]
    s.............................................s......................... [ 89%]
    .................                                                        [100%]
    159 passed, 2 skipped in 21.61s
    [31m[bat error][0m: '.sdlc/work/264-mend-spent-way-on/decisions.md': No such file or directory (os error 2)

## Run 2

Session: 0b03c9a3-8041-4929-915e-afd9692d5d8d
Task: mend

### Call 1

Command:
    cat .sdlc/work/264-mend-spent-way-on/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/264-mend-spent-way-on/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    ls .sdlc/work/264-mend-spent-way-on; git log --oneline -3; git diff --stat $(git merge-base HEAD main)..HEAD
Exit: 0
Output:
    build
    intent.md
    notes.md
    plan.md
    reviews
    runs
    spec.md
    3a0763a File 2026-12-04-59, 2026-12-04-60
    485df65 Close 268-train-retries-index-lock
    15be73a A landing train waits out git's lock instead of calling it a refusal

### Call 3

Command:
    git status --short | head -30; ls .sdlc/work/264-mend-spent-way-on/build .sdlc/work/264-mend-spent-way-on/runs; ls .sdlc/work/264-mend-spent-way-on/checks.md
Exit: 1
Output:
    round-1.gate.md
    round-1.md

    .sdlc/work/264-mend-spent-way-on/runs:
    builder.sessions
    costs.jsonl
    mended
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    reviewer-ui.sessions
    reviewer-ux.sessions
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md
    stopped.md
    ls: .sdlc/work/264-mend-spent-way-on/checks.md: No such file or directory

### Call 4

Command:
    uv run --group dev pytest -q -n auto tests/test_factory_agent.py tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_factory_park.py tests/test_land.py tests/test_train.py -k "reask or spent or mixed or stop_text or mend_and_reask or readme" 2>&1 | tail -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ...................................................                      [100%]
    51 passed in 11.32s

### Call 5

Command:
    uv run --group dev pytest -q -n auto tests/test_factory_agent.py tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_factory_park.py tests/test_land.py tests/test_train.py tests/test_sdlc.py tests/test_board.py tests/test_modules.py tests/test_skills.py tests/test_factory_docs.py tests/test_prompts.py -k "reask or spent or mixed or stop_text or mend_and_reask or readme or needs or card or every_way or stopped_re or prompt_part"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ............................................s....s...................... [ 21%]
    ............s..s.s....s.sss........s.........s....................s..... [ 42%]
    ....................s...s...ss.s..s...........ss.ss..s....ss.....s...... [ 64%]
    ..s......s..s........................................................... [ 85%]
    ................................................                         [100%]
    307 passed, 29 skipped in 28.79s

