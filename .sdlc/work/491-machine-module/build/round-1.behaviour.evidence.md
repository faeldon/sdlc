# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a5284a1c-13f2-44fa-a775-6be8a2fb5b93
Task: review

### Call 1

Command:
    cd .sdlc/work/491-machine-module && ls . build; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Output:
    Build: e038deebf6a88406
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 373.9
    Waited: 25.1
    Tree: unchanged

    Last 80 lines of its output:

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

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/491-machine-module && git status --short | head -30; ls plugins/factory/scripts; wc -l plugins/factory/scripts/factory.py plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_suite_shape.py
     M tests/test_train.py
     M tests/test_unrun.py
     M tests/test_windows.py
    ?? .sdlc/work/491-machine-module/
    ?? plugins/factory/scripts/machine_pool.py
    __pycache__
    autopilot.py
    evidence.py
    factory.py
    holding.py
    landing.py
    machine_pool.py
    parking.py
    run_state.py
       14382 plugins/factory/scripts/factory.py
        1328 plugins/factory/scripts/machine_pool.py
       15710 total

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/491-machine-module && uv run --group dev pytest tests/test_modules.py tests/test_windows.py tests/test_function_heat.py tests/test_round_gate.py -q -n 2 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 28%]
    ........................................................................ [ 42%]
    ........................................................................ [ 56%]
    ........................................................................ [ 70%]
    ........................................................................ [ 84%]
    ........................................................................ [ 99%]
    .....                                                                    [100%]
    509 passed in 48.47s

### Call 4

Command:
    grep -n "scripts/" plugins/factory/MACHINE.md | head; git diff --stat -- scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/landing.py | cat; git diff -- plugins/factory/scripts/landing.py | head -40
Exit: 0
Output:
    72:`plugins/factory/scripts/machine_pool.py`.
    98:**The board's Machine strip** (from `machine_use()` and `gate_queue()` in `scripts/sdlc.py`,
    99:drawn by `scripts/board.html`) is one row under the page's header, in three parts. The first,
     plugins/factory/scripts/landing.py |  2 +-
     scripts/factory_records.py         | 25 +++++++++++++------------
     scripts/sdlc.py                    | 32 ++++++++++++++++----------------
     3 files changed, 30 insertions(+), 29 deletions(-)
    diff --git a/plugins/factory/scripts/landing.py b/plugins/factory/scripts/landing.py
    index f24a9a4b..701e831d 100644
    --- a/plugins/factory/scripts/landing.py
    +++ b/plugins/factory/scripts/landing.py
    @@ -2113,7 +2113,7 @@ def cmd_precheck(root: Path, ident: str) -> int:
         # the wait, a refusal with no attempt recorded (R8), only the wait's own row (359 R10).
         machine = factory.load_config(root)[0]["machine"]
         try:
    -        with factory.machine_slots(
    +        with factory.machine_pool.machine_slots(
                 root, machine, folder.name, "accept", "normal", step="precheck", record=folder
             ):
                 since = factory._utc_now()

### Call 5

Command:
    grep -n -E "factory\.py\`'s \`[a-z_]+\(\)" scripts/sdlc.py scripts/factory_records.py | head -20; grep -c "factory.py" plugins/factory/MACHINE.md; grep -n "factory\.py" plugins/factory/MACHINE.md | head
Exit: 0
Output:
    scripts/sdlc.py:1078:    """Whether `git tag <rest>` only lists: a copy of `factory.py`'s `_tag_lists()` (438)."""
    scripts/sdlc.py:4285:    """`factory.py`'s `_unlock()`: let go of a slot or ticket lock on `fd`, which stays open, so a
    scripts/sdlc.py:4564:    never sees half of it, as `factory.py`'s `_record_write()` does; raises OSError."""
    scripts/sdlc.py:4901:    gate's `path` in change `folder`, under the ledger's lock, as `factory.py`'s `_vouch()` does
    scripts/sdlc.py:5415:    `factory.py`'s `read_cases_note()` reads findings.md's line the same way, pinned by a test
    scripts/sdlc.py:10438:    the one call `seed` takes again (306). This is a copy of `factory.py`'s `cmd_seed()` refusals
    scripts/sdlc.py:11348:    unset, or not a list of text, is its `CONFIG_KEYS` default. `factory.py`'s `_docs_at()` reads
    scripts/sdlc.py:11368:    lies outside `tests/`. `factory.py`'s `docs_review()` is the same rule, with (d), an earlier
    scripts/factory_records.py:151:# A reply or a decision with no answer `opening()` reads, worded as `factory.py`'s `_no_verdict()`
    scripts/factory_records.py:235:# each factory command writes as it ends (`factory.py`'s `_record_owed()`), never read by the loop;
    scripts/factory_records.py:275:# A fix the person asked for at landing, round <n>, as `factory.py`'s `land_ask_path()` places it,
    scripts/factory_records.py:548:    `factory.py`'s `read_owed()`, pinned."""
    scripts/factory_records.py:662:    """The train state's `order` from its `text`, exactly when `factory.py`'s `read_train()` would
    scripts/factory_records.py:800:    """The newest round built or reviewed: a copy of `factory.py`'s `newest_round()` (and its
    scripts/factory_records.py:821:    """A decision's `gate` and `look` reasons, as `factory.py`'s `escalation_reasons()` reads them
    scripts/factory_records.py:888:    """A decision's `- SHOWN:` notes (465 R1), as `factory.py`'s `shown_items()` reads them from
    scripts/factory_records.py:1062:    """The ids a vouched directed or answered record names: `factory.py`'s `directed_ids()` and
    2
    21:`factory.py check`, a `precheck` and an `accept` weigh a large share of the pool. An agent weighs
    80:   `factory.py urgent`, or a `normal` step that has waited long enough), then `normal`;

### Call 6

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py --help 2>&1 | head -8
Exit: 0
Output:
    usage: factory.py [-h]
                      {config,start,seed,open-seed,fresh,verdicts,decisions,ask,carry,defuse,snapshot,gate,check,park,shots,write-spec,stage,hold,urgent,restart,upgrade,move,precheck,agent,sdlc-path,land-check,land,resolve,train,land-verdicts,a
                      ...

    The sdlc-factory layer's mechanism.

    positional arguments:
      {config,start,seed,open-seed,fresh,verdicts,decisions,ask,carry,defuse,snapshot,gate,check,park,shots,write-spec,stage,hold,urgent,restart,upgrade,move,precheck,agent,sdlc-path,land-check,land,resolve,train,land-verdicts,accept,cases,read

### Call 7

Command:
    uv run --group dev pytest tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py -q -n 2 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 81%]
    ........................................................................ [ 93%]
    ...........................................                              [100%]
    619 passed in 66.34s (0:01:06)

