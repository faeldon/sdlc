# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 471e8712-cf96-42a6-935e-284cc1028df2
Task: rework

### Call 1

Command:
    sed -n 692,720p docs/REFERENCE.md
Exit: 0
Output:
    mend replies or runs past the agent's 3-hour timeout. A factory run parked on a host resource
    (`runs/parked.md`, the factory's `[park]`, above) stays under Building with a `⏸ parked on
    <resource>, held by <holder>;` line and, under it, its next retry and its deadline.

    `status` groups the open changes by the board's columns (below), in its order, by the same rule
    (`column()` in `sdlc.py`, which the board calls): `■ Planned`, `■ Designing`, `■ Building`, `■ Ready`
    and `■ Landing`, each with its count, and one with nothing under it printed alone. `Landing` lists
    each shipped or dropped change waiting on close, a stopped rebase's included, on a `→ /sdlc:close
    NNN` line, and a factory landing in flight on its change's line.

    `status` ends with `■ Needs you`, the board's sixth column: each change waiting on the person, its
    line, and under it a `needs you:` line saying what it waits for, or `nothing` when none is. The
    texts are the board's (below), read by the same rules: `fix:` and
    each problem, at any stage; at `build`, a stop's way on in plain words (`stopped: fix its cause and
    rerun`, `stopped: rerun to ask an agent again`, `stopped: review an agent's commit`, or `stopped:
    read runs/stopped.md` for a record that won't read, `stopped: free what it waits on and rerun`
    for a park past its deadline, and `stopped: mending the <role> since HH:MM with no reply: rerun
    /sdlc-factory:build NNN if no session runs it` for a mend past the agent's timeout), `parked past its deadline: free <resource>` for a park past its
    deadline that no stop has recorded yet, and `decide D<n>` for each unticked blocking decision; for an ESCALATE at `test`, `decide D<n>`, `confirm N defaults`, `reconsider the
    approach` (its `decision.md` holds that section), `acknowledge D<n>` for each `look` the approver

### Call 2

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md"); s = p.read_text()
    reps = [
    ('''of `quiet`, with each problem on a `⚠` line and the step that moves it on, ship it by hand or rerun
    `/sdlc-factory:build NNN`, on a `→` line under its title. A `mend` stop its supervisor is
    mending (`agent --task mend` has recorded it in `runs/step.md`) reads `mending` instead, with no
    `⚠` lines and `→ the factory is mending the <role>: wait for it`, and stays off Needs you until the
    mend replies or runs past the agent's 3-hour timeout.''',
    '''of `quiet`, with each problem on a `⚠` line and the step that moves it on, ship it by hand or rerun
    `/sdlc-factory:build NNN`, on a `→` line under its title; once a role's reply has used its mend and
    its fresh session too, the only step is `/sdlc:ship NNN`. A `mend` or `reask` stop its supervisor
    is answering (`agent --task mend` or `--task reask` has recorded it in `runs/step.md` as a mend)
    reads `mending` instead, with no `⚠` lines and, for either, `→ the factory is mending the <role>:
    wait for it`, and stays off Needs you until the agent replies or runs past its 3-hour timeout.'''),
    ('''rerun`, `stopped: rerun to ask an agent again`, `stopped: review an agent's commit`, or `stopped:''',
    '''rerun`, `stopped: rerun to ask an agent again` for a mend whose reply still has to be read,
    `stopped: rerun to ask an agent afresh` once that mend is used, the rerun whose yes starts one
    fresh paid session of the role, `stopped: ship it by hand` once that is used too, `stopped:
    review an agent's commit`, or `stopped:'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    sed -n 692,722p docs/REFERENCE.md
Exit: 0
Output:
    (`runs/parked.md`, the factory's `[park]`, above) stays under Building with a `⏸ parked on
    <resource>, held by <holder>;` line and, under it, its next retry and its deadline.

    `status` groups the open changes by the board's columns (below), in its order, by the same rule
    (`column()` in `sdlc.py`, which the board calls): `■ Planned`, `■ Designing`, `■ Building`, `■ Ready`
    and `■ Landing`, each with its count, and one with nothing under it printed alone. `Landing` lists
    each shipped or dropped change waiting on close, a stopped rebase's included, on a `→ /sdlc:close
    NNN` line, and a factory landing in flight on its change's line.

    `status` ends with `■ Needs you`, the board's sixth column: each change waiting on the person, its
    line, and under it a `needs you:` line saying what it waits for, or `nothing` when none is. The
    texts are the board's (below), read by the same rules: `fix:` and
    each problem, at any stage; at `build`, a stop's way on in plain words (`stopped: fix its cause and
    rerun`, `stopped: rerun to ask an agent again` for a mend whose reply still has to be read,
    `stopped: rerun to ask an agent afresh` once that mend is used, the rerun whose yes starts one
    fresh paid session of the role, `stopped: ship it by hand` once that is used too, `stopped:
    review an agent's commit`, or `stopped:
    read runs/stopped.md` for a record that won't read, `stopped: free what it waits on and rerun`
    for a park past its deadline, and `stopped: mending the <role> since HH:MM with no reply: rerun
    /sdlc-factory:build NNN if no session runs it` for a mend past the agent's timeout), `parked past its deadline: free <resource>` for a park past its

### Call 3

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md"); s = p.read_text()
    a = "/sdlc-factory:build NNN if no session runs it` for a mend past the agent's timeout)"
    assert s.count(a) == 1
    p.write_text(s.replace(a, "/sdlc-factory:build NNN if no session runs it` for a mend or a reask past the agent's timeout)"))
    EOF
    grep -ln "REFERENCE.md" tests/*.py | tr '\n' ' '
Exit: 0
Output:
    tests/test_defaults.py tests/test_factory_docs.py tests/test_findings.py tests/test_feature_map.py tests/test_nits.py tests/test_retro.py tests/test_skills.py tests/test_update.py tests/test_release.py

### Call 4

Command:
    uv run --group dev pytest -q -n 4 tests/test_defaults.py tests/test_factory_docs.py tests/test_findings.py tests/test_feature_map.py tests/test_nits.py tests/test_retro.py tests/test_skills.py tests/test_update.py tests/test_release.py tests/test_nothing_local.py
Exit: 0
Output:
    bringing up nodes...

    ........................................................................ [  6%]
    ........................................................................ [ 12%]
    ........................................................................ [ 18%]
    ........................................................................ [ 24%]
    ........................................................................ [ 30%]
    ........................................................................ [ 36%]
    ........................................................................ [ 43%]
    ........................................................................ [ 49%]
    ........................................................................ [ 55%]
    ........................................................................ [ 61%]
    ........................................................................ [ 67%]
    ........................................................................ [ 73%]
    ........................................................................ [ 80%]
    ........................................................................ [ 86%]
    ........................................................................ [ 92%]
    ........................................................................ [ 98%]
    ................                                                         [100%]
    1168 passed in 67.49s (0:01:07)

