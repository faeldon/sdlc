# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: fe0f1bbc-220b-4642-83a7-0f26e6c7555d
Task: review

### Call 1

Command:
    cd .sdlc/work/664-remote-check-takes-no-slot && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150 && cat build/round-1.gate.md | head -40
Exit: 0
Stages: 0 0
Output:
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
          ❯ agents: sdlc:reviewer
          ❯ agents: sdlc:security
          ❯ agents: sdlc:ui
          ❯ agents: sdlc:ux

        Hosts not read for: hooks (1), skills (18)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/664-remote-check-takes-no-slot. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/664-remote-check-takes-no-slot && git diff $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) --stat | tail -15; git diff $(git merge-base HEAD main) -- plugins/factory/scripts | head -300
Exit: 0
Output:
    -git common dir (never the core's `sdlc.lock`), held on an open descriptor the OS frees however
    -the step ends (`_machine()`, `machine_slots()`).
    +each command it runs but a slot-free read, `slot_free()`, or a remote check, 664) holds a share
    +of one pool, the base branch's `[machine] slots` (else the usable cores), each slot a lock on a
    +file of its own in the git common dir (never the core's `sdlc.lock`), held on an open descriptor
    +the OS frees however the step ends (`_machine()`, `machine_slots()`).

     **Weights.** A step's fixed weight is the plugin's alone, a pure function of the pool
     (`step_weight()`): a gate and an accept `GATE_SHARE` of it, an agent 1, a UI reviewer 2, each
    @@ -867,8 +867,8 @@ def measured_cores(rows: list, step: str, level: str, size: str | None = None) -
         percentile by nearest rank; None with fewer than `HISTORY_MIN`. Pure. An agent's command of a
         `size` (566) reads only rows of that size, but a `suite` also reads the rows with none, the
         ones written before commands had sizes, so it keeps their conservative measure. No other
    -    size's rows enter a `suite`'s: a `remote` one's (577), a check run off this machine, never
    -    pull the local suite's measure down."""
    +    size's rows enter a `suite`'s: the `remote` rows held commands wrote before they ran unheld
    +    (577, 664), checks run off this machine, never pull the local suite's measure down."""
         sizes = {size, None} if size in (None, "suite") else {size}
         found = []
         for row in rows:

### Call 3

Command:
    git diff $(git merge-base HEAD main) -- tests | head -200; grep -n "remote" plugins/factory/scripts/machine_pool.py | head -30
Exit: 0
Output:
    +    if held:
    +        [hold] = seen
    +        assert (hold["step"], hold["admitted"]) == ("command", "fit"), hold
    +        assert _history(root)[-1]["size"] == "suite"
    +        assert told == "1" and use.exists()
    +    else:
    +        assert seen == [], "a remote command held or queued for the pool"
    +        assert len(_history(root)) == 6, "a remote command wrote a history row"
    +        assert told == "" and not use.exists()


     # ---------------------------------------------------------------- a remote runs when it pays (575)
    4:each command it runs but a slot-free read, `slot_free()`, or a remote check, 664) holds a share
    17:exception is an agent's `small` command where the base branch's round gates run remotely first
    85:    open where its round gates run remotely first (598 R7). A change can't give its own steps more
    104:    return machine_of(slots or usable_cores(), factory._round_remote(root)), warnings
    110:    the base branch's round gates run remotely first (`factory._round_remote()`), never from the
    340:    `seconds` and `scope`, a remote's `remote` and `overhead`)."""
    558:    With `wide`, an agent's `small` command on a remote-first base branch (`command_hold()`), its
    870:    size's rows enter a `suite`'s: the `remote` rows held commands wrote before they ran unheld

### Call 4

Command:
    uv run --group dev pytest -q -n 2 tests/test_machine.py -k "remote_command_runs_unheld or measured_cores_keeps_remote or takes_the_wide_room or command_kind_reads" tests/test_factory_gate.py::test_a_checks_fallback_holds_the_gates_cores 2>&1 | tail -8; grep -n '"remote"' plugins/factory/scripts/factory.py | sed -n 1,40p
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..............                                                           [100%]
    14 passed in 2.98s
    7431:HISTORY_FIELDS = ("seconds", "scope", "remote", "overhead")
    7665:                        {"scope": "round", "remote": "round_remote"})  # fmt: skip
    7906:            note = {"text": text, "remote": remote_key, "at": _utc_now()}
    7949:        and row.get("remote") == remote and (o := _history_figure(row.get("overhead"))) is not None
    7986:    way = "here" if here else "remote"
    8035:                row.get("remote")
    8040:            if row.get("remote"):
    8042:                _keep_remote_warning(root, row["remote"], warning, exit_text == "timeout")
    8179:                taught = {"scope": scope, "remote": remote_key}
    8290:        out["remote"] = decided
    11124:            found = "remote"
    11128:            found = "remote"
    11182:        if size in (None, "remote"):

