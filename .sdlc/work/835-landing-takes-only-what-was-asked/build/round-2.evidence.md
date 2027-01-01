# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5869ab94-6bdc-46c4-a365-fd83f4a95c28
Task: rework

### Call 1

Command:
    sed -n 44,55p plugins/factory/README.md; sed -n 638,648p docs/REFERENCE.md
Exit: 0
Output:
    autopilot, which asks no one. So is `train --begin --by person` or `--by auto` in an agent's
    session, whatever its `--way`: a landing begins on your answer or a batch's own approval, never an
    agent's. `train --begin --by person` also refuses a change the last recorded question didn't ask
    about, naming each, or any change when no record reads, and moves nothing: ask again with
    `/sdlc-factory:land`; a part of the batch, as `leave one out` leaves, still begins. The difference is only a way to read the terms: the yes approves
    them whole.

    Or skip `/sdlc:intent`: `/sdlc-factory:build <register id> …` opens one seed, or a group of them
    (ideas, bugs and a theme's nits) as one change, as `/sdlc:intent <id> <id>` does, and builds it
    once the changes are on the base. The recommendation approves nothing, and is never in the
    details. On `yes, land directly` the train records `way: direct` and closes each change, but one the marshal adds, through `sdlc.py close NNN
    --way direct` with the key close's `--check` printed: each `Close` pushed to the remote's base
    before anything here moves, with no pull request and no `wait` between changes, and `Sdlc-LandedVia:
    way=direct` on each. `train --begin --way direct` refuses `--by auto` or `autopilot`, a base
    landing here, a question that didn't offer it for every change named, and an offer pr-check no
    longer makes; in an agent's session `train --begin --by person` or `--by auto` is refused whatever
    its way (688). It never falls back to proposing: an offer gone, another deploy or cleanup, or a fold stops
    the train for `/sdlc:close NNN`. A push refused, or a race lost for the base, stops it with nothing
    landed and `git pull --ff-only` as the way on; the next run counts the move and gates again. A
    close stopped past its push is finished by the next run, and `train --stop` and `--eject` leave it

### Call 2

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/README.md"); s=p.read_text()
    old='''agent's. `train --begin --by person` also refuses a change the last recorded question didn't ask
    about, naming each, or any change when no record reads, and moves nothing: ask again with
    `/sdlc-factory:land`; a part of the batch, as `leave one out` leaves, still begins. The difference is only a way to read the terms: the yes approves
    them whole.
    '''
    new='''agent's. The difference is only a way to read the terms: the yes approves them whole. `train
    --begin --by person` also refuses a change the last recorded question didn't ask about, naming
    each, or every change when no record reads, and moves nothing: ask again with
    `/sdlc-factory:land`; a part of the batch, as `leave one out` leaves, still begins.
    '''
    assert old in s; s=s.replace(old,new); p.write_text(s)
    p=Path("docs/REFERENCE.md"); s=p.read_text()
    old='''longer makes; in an agent's session `train --begin --by person` or `--by auto` is refused whatever
    its way (688). It never'''
    new='''longer makes; in an agent's session `train --begin --by person` or `--by auto` is refused whatever
    its way (688). `train --begin --by person` refuses each change the last recorded landing question
    didn't ask about, or every change when no record reads (835): it moves nothing, and a part of the
    batch still begins, as `leave one out` leaves. It never'''
    assert old in s; s=s.replace(old,new); p.write_text(s)
    EOF
    sed -n 46,53p plugins/factory/README.md | awk '{print length}'; uv run --group dev pytest -q -n 4 tests/test_defaults.py tests/test_feature_map.py tests/test_nothing_local.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    95
    92
    98
    92
    94
    77
    83
    0
    156 passed in 2.04s

