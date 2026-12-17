# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5e1af28f-4b35-4734-bb41-14399ba6923b
Task: review

### Call 1

Command:
    cd .sdlc/work/417-machine-sharing-explained && ls -R . | head -50 && cat intent.md && cat checks.md 2>/dev/null; git log --oneline -3; git diff --stat $(git merge-base HEAD main)..HEAD | tail -20
Exit: 0
Output:
    > it. `sdlc.py` reads each section's name and that block, nothing else.

    ## MACHINE.md exists and both contract docs link to it

    Only removing the file or a link could fail this.

    ```sh
    test -f plugins/factory/MACHINE.md && grep -q '](MACHINE.md)' plugins/factory/README.md && grep -q '](../plugins/factory/MACHINE.md)' docs/REFERENCE.md
    ```

    ## Every function and constant MACHINE.md names exists in the code

    Only a rename in the code, or a revert of a name here, could fail this.

    ```sh
    for f in $(grep -o '`[A-Za-z_][A-Za-z0-9_]*()`' plugins/factory/MACHINE.md | tr -d '`()' | sort -u); do grep -q "def $f(" plugins/factory/scripts/factory.py scripts/sdlc.py || { echo "missing: $f()"; exit 1; }; done && for c in SLOT_WAIT CO
    ```
    355f91bc File 2026-12-17-4
    317d1296 Retire 2026-12-17-3
    52c23a8e Close 407-train-reading-asks-git-less

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/417-machine-sharing-explained && git status --short | head; ls plugins/factory/MACHINE.md; wc -l plugins/factory/MACHINE.md; cat .sdlc/work/417-machine-sharing-explained/build/round-1.gate.md | head -20
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: 45f52339741b6c8b
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 431.8
    Waited: 416.9
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish

### Call 3

Command:
    git diff docs/REFERENCE.md plugins/factory/README.md
Exit: 75
Output:
    417-machine-sharing-explained: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 4

Command:
    git diff docs/REFERENCE.md plugins/factory/README.md
Exit: 75
Output:
    417-machine-sharing-explained: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 5

Command:
    grep -n "^SLOT_WAIT\|^COMMAND_WAIT\|def cpu_reading\|def fit_weight\|def usable_cores\|def _waiting_cores\|def _cpu_busy\|def take_plan\|def measured_cores\|def queue_order\|def step_weight\|def machine_slots" plugins/factory/scripts/factory.py; grep -n "^CAUSE_WORDS\|def machine_use\|def gate_queue" scripts/sdlc.py; grep -n "waiting for\|stayed short" plugins/factory/scripts/factory.py | head -20
Exit: 75
Output:
    417-machine-sharing-explained: the machine's slots stayed short for 301.1s, so the command didn't run

### Call 6

Command:
    git diff docs/REFERENCE.md plugins/factory/README.md
Exit: 0
Output:
    +machine budget*; [`plugins/factory/MACHINE.md`](../plugins/factory/MACHINE.md) explains the
    +model, the waits and the board's strip for a newcomer). Unset, the pool is the usable cores. A gate and an acceptance run weigh three
     quarters of the pool (divided by `gate_jobs` when the base branch still sets it, a key now
     deprecated), an agent one slot, a UI reviewer two. Agents hold per command by default: an
     agent's slot is taken by each Bash call its session runs, for as long as that call runs, never by
    diff --git a/plugins/factory/README.md b/plugins/factory/README.md
    index 95310226..6a113666 100644
    --- a/plugins/factory/README.md
    +++ b/plugins/factory/README.md
    @@ -315,7 +315,9 @@ spec.
       carrying a default or the landing's `issue` signal. The ledger protects against an agent's Edit
       and Write tools, which work in the change's worktree; it does not protect against a shell
       command that can reach the git common dir, which could append to the ledger itself.
    -- **One machine budget.** Every heavy step the factory starts, from every worktree, takes a weight
    +- **One machine budget.** New to how parallel changes share the machine? [MACHINE.md](MACHINE.md)
    +  explains the model, how to read the board's strip and the waits, and the tuning; the bullets
    +  here state the rules. Every heavy step the factory starts, from every worktree, takes a weight
       from one pool of machine slots, the base branch's `[machine] slots` (unset, the usable cores),
       before it starts: a gate (a build round's, a landing's, with or without `--build`) and a `check`
       three quarters of the pool, divided by `gate_jobs` when the base branch still sets it (one gate on

### Call 7

Command:
    grep -n "^SLOT_WAIT\|^COMMAND_WAIT\|def cpu_reading\|def fit_weight\|def usable_cores\|def _waiting_cores\|def _cpu_busy\|def take_plan\|def measured_cores\|def queue_order\|def step_weight\|def machine_slots" plugins/factory/scripts/factory.py; grep -n "^CAUSE_WORDS\|def machine_use\|def gate_queue" scripts/sdlc.py; grep -n "waiting for\|stayed short" plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    6187:def measured_cores(rows: list, step: str, level: str) -> float | None:
    6205:def fit_weight(cores: float, slots: int, fixed: int) -> int:
    6327:def cpu_reading() -> dict | None:
    7866:COMMAND_WAIT = 5 * 60
    3872:def gate_queue(home: Path) -> list[dict]:
    3890:def machine_use(home: Path, trunk: str | None = None) -> dict:
    6526:CAUSE_WORDS = {"slots": "slots full", "memory": "memory pressure", "cpu": "cores busy",
    3345:    and say which blocking ones are still waiting for the person. The ledger is the one place a
    4027:    - `decide`: a blocking decision in `decisions.md` is waiting for the person (`pending`).
    5291:    may wait for. A fit gate ahead waiting for cores (`turn` False, `cause` `cpu`) also keeps a
    5858:    else it lets them go, says `cpu` and its cores on its ticket and `waiting for cores` once, and
    5860:    the pool it never waits on cores (R7) but behind a step ahead of it in line waiting for them,
    5949:                    print(f"{change}: waiting for memory (the machine reports memory pressure)",
    5975:                # A step waiting for cores ahead in line is owed them first: its declared cores
    5980:                    # no step ahead waiting for cores: the first of those has none ahead of it,
    5995:                        print(f"{change}: waiting for cores ({busy:.1f} of {usable_cores()} in "
    6010:                    print(f"{change}: waiting for {what} ({_use_text(kind, free, slots, jobs)})",
    6075:    step ahead in line waiting for cores (`_waiting_cores()`)."""
    8233:    return f"no agent session ran: {e}, so {what} stayed short past the wait"
    8318:        print(f"{change}: {what} stayed short for {e.waited:g}s, so the command didn't run",

