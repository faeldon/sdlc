# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c8723e2d-b853-4913-a8b8-acff47518303
Task: rework

### Call 1

Command:
    sed -n 56,76p plugins/factory/README.md
Exit: 0
Output:
                    builder plans and builds, in its own session                    in order      (WAIT)
                    reviewers, in rounds, at the diff's depth                       (WAIT)
                    arbiter weighs what they ask for; builder reworks what it keeps
                    approver: READY or ESCALATE → "ready to ship"
    ```

    - **`/sdlc-factory:build NNN`**, the **supervisor** (Tier 2 at `stage: plan` or `design`, Tier 1
      at `stage: plan`): your own session, usually a long-running one in the main checkout, which you
      hand one change at a time, as many as you like. Every agent runs as a session of its own in the
      change's worktree (`claude -p --agent`), in the background, so the supervisor answers you at once
      and takes the next change while the first builds. For a Tier 2 at `plan`, the `spec-writer`
      drafts `spec.md` first; you read it, and the one approval covers the spec and the run, showing
      the agents, each one's model, the round limit, the permission mode the agents run in and the most
      agent runs it can take. Then the change runs unattended, except to ask you about a blocking
      decision (naming the change), and stops at `stage: test` with everything **uncommitted**, and
      the supervisor says it's ready to ship. Ask it what's ready, and it lists every such change in
      the order to ship them, a change after what it `depends_on`, with the others that touch the same
      paths. The supervisor never ships: you land them.
    - **`/sdlc-factory:decide NNN`**, on one change at `stage: test`: its open decisions and assumed
      defaults, one at a time, each with its background, the default, the alternatives the agent

### Call 2

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    for a,b in [('READY or ESCALATE → "ready to ship"','READY or ESCALATE → "ready to land"'),
     ("the supervisor says it's ready to ship.","the supervisor says it's ready to land."),
     ("the order to ship them, a change","the order to land them, a change")]:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    git diff plugins/factory/README.md | grep '^[-+]'
Exit: 0
Output:
    --- a/plugins/factory/README.md
    +++ b/plugins/factory/README.md
    -                approver: READY or ESCALATE → "ready to ship"
    +                approver: READY or ESCALATE → "ready to land"
    -  the supervisor says it's ready to ship. Ask it what's ready, and it lists every such change in
    -  the order to ship them, a change after what it `depends_on`, with the others that touch the same
    +  the supervisor says it's ready to land. Ask it what's ready, and it lists every such change in
    +  the order to land them, a change after what it `depends_on`, with the others that touch the same

### Call 3

Command:
    python3 - <<'EOF'
    p='.sdlc/work/258-build-report-names-land/notes.md'
    s=open(p).read()
    s=s.replace("`plugins/factory/README.md` (lines 60, 72), ","`plugins/factory/README.md` line 752 (its \"changes ready to ship\", which names `ready`'s own help text in `factory.py`), ")
    open(p,'w').write(s)
    EOF
    grep -ln 'factory/README\|"README.md"' tests/*.py
Exit: 0
Output:
    tests/test_nothing_local.py
    tests/test_indicators.py
    tests/test_prompts.py
    tests/test_next_up.py
    tests/test_preflight.py
    tests/test_retro.py
    tests/test_ship_marker.py
    tests/test_retro_hosts.py
    tests/test_readiness.py
    tests/test_setup_lifecycle.py
    tests/test_resolve.py
    tests/test_release.py
    tests/test_update.py
    tests/test_risk.py
    tests/test_sdlc.py
    tests/test_skills.py
    tests/test_windows.py
    tests/test_train.py
    tests/test_work_folder.py
    tests/test_surface.py

### Call 4

Command:
    uv run --group dev pytest -q tests/test_factory_docs.py tests/test_feature_map.py tests/test_skills.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 13%]
    ........................................................................ [ 26%]
    ........................................................................ [ 39%]
    ........................................................................ [ 53%]
    ........................................................................ [ 66%]
    ........................................................................ [ 79%]
    ........................................................................ [ 92%]
    ......................................                                   [100%]
    542 passed in 35.94s

