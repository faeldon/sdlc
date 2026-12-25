# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5a00678c-dbc0-4b7f-99ee-84fc9a35094f
Task: review

### Call 1

Command:
    ls .sdlc/work/560-*/ .sdlc/work/560-*/build 2>&1 | head -30; cat .sdlc/work/560-*/intent.md; cat .sdlc/work/560-*/checks.md; git log --oneline -3; git diff --stat $(git merge-base HEAD main) | tail -15
Exit: 0
Output:
    R10: only rewriting one of the four pages could drop the term.

    ```sh
    grep -q slot-free plugins/factory/README.md && grep -q slot-free plugins/factory/MACHINE.md && grep -q slot-free docs/REFERENCE.md && grep -q slot-free docs/FEATURES.md
    ```
    ccb47a13 File 2026-12-24-27, 2026-12-24-28, 2026-12-24-29, 2026-12-24-30
    55ddb6e0 Close 556-task-box-closing-reference
    066cc788 A closing keyword before a task-list box still has its reference quoted
     docs/FEATURES.md                        |   2 +-
     docs/REFERENCE.md                       |  18 +-
     plugins/factory/MACHINE.md              |   9 +-
     plugins/factory/README.md               |  22 ++-
     plugins/factory/scripts/factory.py      | 142 ++++++++++----
     plugins/factory/scripts/machine_pool.py |   7 +-
     scripts/run_records.py                  |  11 +-
     tests/test_machine.py                   | 317 +++++++++++++++++++++++++++++++-
     tests/test_modules.py                   |   5 +
     tests/test_train.py                     |   2 +
     10 files changed, 473 insertions(+), 62 deletions(-)

### Call 2

Command:
    head -20 .sdlc/work/560-*/build/round-1.gate.md; for f in plugins/factory/README.md plugins/factory/MACHINE.md docs/REFERENCE.md docs/FEATURES.md; do grep -c slot-free $f; done; grep -n "R[0-9]*[:.]" .sdlc/work/560-*/spec.md | head -20; D=$(mktemp -d); cd $D; git init -q .; echo hi>a.txt; F=<path-to-clone>/.claude/worktrees/560-read-only-commands-hold-no-slot/plugins/factory/scripts/factory.py; uv run --quiet --script $F command-run --help 2>&1 | head -20
Exit: 0
Output:
    76:R9. **The acceptance checks' list doesn't change.** `landing.py` isn't edited. `sed -n 1p README.md`
    80:R10. **The docs say it.** A `checks.md` section runs `grep -q slot-free` on each of
    104:5. A `sed` or `ls` part is judged by R3. Any other part is quoted again with `shlex.join()` and
    usage: factory.py command-run [-h] --root ROOT --change CHANGE
                                  [--level {land,normal}] [--record RECORD]
                                  [--log LOG]
                                  command [command ...]

    positional arguments:
      command               the script Claude Code hands its shell prefix

    options:
      -h, --help            show this help message and exit
      --root ROOT           the session's checkout
      --change CHANGE       the change or step the session is for
      --level {land,normal}
      --record RECORD       the change folder its wait and use are recorded in
      --log LOG             the session's log of its Bash calls, which the audit
                            reads
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/560-read-only-commands-hold-no-slot

### Call 3

Command:
    grep -n "^Verdict\|^## Attempt\|^Scope" .sdlc/work/560-*/build/round-1.gate.md; D=$(mktemp -d); cd $D; git init -q .; echo hi>a.txt; F=<path-to-clone>/.claude/worktrees/560-read-only-commands-hold-no-slot/plugins/factory/scripts/factory.py; uv run --quiet --script $F command-run --root $D --change 560 --log $D/log -- sh -c 'cat a.txt; echo err >&2; exit 0' ; echo "exit $?"; uv run --quiet --script $F command-run --root $D --change 560 --log $D/log -- 'cat a.txt | wc -c'; echo "exit $?"; uv run --quiet --script $F command-run --root $D --change 560 --log $D/log -- 'cat /etc/hosts | head -1'; echo "exit $?"; cat $D/log
Exit: 1
Output:
    3:## Attempt 1
    5:Verdict: FAIL
    7:Scope: round
    100:## Attempt 2
    102:Verdict: PASS
    104:Scope: round
    hi
    err
    exit 0
           3
    exit 0
    ##
    exit 0
    [31m[bat error][0m: '<tmp>/tmp.SgbFxcyEHv/log': No such file or directory (os error 2)

### Call 4

Command:
    grep -n "log" plugins/factory/scripts/factory.py | grep -in "def cmd_command_run\|args.log\|COMMAND_LOG" | head; ls -d /var/folders/77/*/T/tmp.SgbFxcyEHv/* 2>&1
Exit: 0
Output:
    20:8644:        log = plan["where"] / COMMAND_LOG.format(key)
    24:8751:COMMAND_LOG = "sdlc-factory-command-log-{}.txt"
    43:9375:    log = Path(args.log) if args.log else None
    <tmp>/tmp.SgbFxcyEHv/a.txt

### Call 5

Command:
    sed -n 9365,9420p plugins/factory/scripts/factory.py
Exit: 0
Output:
        if role == "autopilot-planner":
            return any(re.match(r"^\s*(- WAVE:|NONE\s*$)", line) for line in lines)
        return evidence.EVIDENCE in [line.strip() for line in lines]


    # A reviewer's first line saying what couldn't run for the machine's room (419 R15): no verdict,
    # and believed only beside a refusal its session's stream shows (`unrun_reply()`).
    UNRUN_RE = re.compile(r"^\s*UNRUN:")


    def unrun_said(reply: str) -> bool:
        """Whether a reply's first line that isn't blank opens `UNRUN:` (419 R13)."""
        first = next((line for line in reply.splitlines() if line.strip()), "")
        return bool(UNRUN_RE.match(first))


    def _refused_for_room(call: dict) -> bool:
        """Whether a shell call exited `COMMAND_BUSY_EXIT` with `command-run`'s line (`ROOM_RE`):
        refused for the machine's slots or memory, never run. A 75 of the command's own isn't."""
        return call.get("exit") == COMMAND_BUSY_EXIT and bool(ROOM_RE.search(call.get("output") or ""))

### Call 6

Command:
    grep -n "def cmd_command_run" plugins/factory/scripts/factory.py; awk '/def cmd_command_run/{f=1} f{print NR": "$0} /^def /&&f&&!/cmd_command_run/{exit}' plugins/factory/scripts/factory.py | grep -n "log\|_note\|append" | head -20
Exit: 0
Output:
    9309:def cmd_command_run(
    3:9311:     log: Path | None = None,
    6:9314:     (`BASH_TOOL_RE`) is noted in the session's `log`. A slot-free read (`slot_free()`, 560) then
    15:9323:     if bash and log is not None:
    16:9324:         with suppress(OSError), log.open("a", encoding="utf-8", newline="\n") as f:
    62:9370:     arg("--log", help="the session's log of its Bash calls, which the audit reads"),

### Call 7

Command:
    sed -n 9318,9332p plugins/factory/scripts/factory.py; grep -n "^BASH_TOOL_RE" plugins/factory/scripts/factory.py
Exit: 0
Output:
        `MACHINE_HELD` its weight, and exits with its exit (`128 + n` for a signal). Nothing of the
        wait is printed (R6). Past `COMMAND_WAIT` the command never runs: one line on stderr, and
        `COMMAND_BUSY_EXIT` (R7). A script that is no Bash call runs unheld and unnoted
        (`_run_unheld()`)."""
        bash = BASH_TOOL_RE.search(command) is not None
        if bash and log is not None:
            with suppress(OSError), log.open("a", encoding="utf-8", newline="\n") as f:
                f.write(f"{_utc_now()}\n")
        if not bash or slot_free(command, root, Path()):
            try:
                return _run_unheld(command)
            except OSError as e:
                print(f"{change}: the command couldn't be run: {e}", file=sys.stderr, flush=True)
                return 127
        machine = load_config(root)[0]["machine"]
    8765:BASH_TOOL_RE = re.compile(r"\beval .* (?:< /dev/null )?&& pwd -P >\| \S+\s*$", re.S)

### Call 8

Command:
    cd /tmp && D=$(mktemp -d) && cd $D && git init -q . && echo hi>a.txt && F=<path-to-clone>/.claude/worktrees/560-read-only-commands-hold-no-slot/plugins/factory/scripts/factory.py; for c in "cat a.txt" "cat a.txt | wc -c" "cat /etc/hosts | head -1"; do uv run --quiet --script $F command-run --root $D --change 560 --log $D/log -- "eval '$c' < /dev/null && pwd -P >| $D/cwd"; echo "exit $?"; done; wc -l $D/log
Exit: 0
Output:
    hi
    exit 0
           3
    exit 0
    ##
    exit 0
           3 <tmp>/tmp.cf89e6DfOH/log
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/560-read-only-commands-hold-no-slot

## Run 2

Session: f7d5e955-6fa9-4fb4-ba3e-b2a9656cdb70
Task: mend
Replaced: e3b0c44298fc1c14

### Call 1

Command:
    ls .sdlc/work/560-read-only-commands-hold-no-slot .sdlc/work/560-read-only-commands-hold-no-slot/build .sdlc/work/560-read-only-commands-hold-no-slot/reviews/round-1 2>&1; cat .sdlc/work/560-read-only-commands-hold-no-slot/intent.md; cat .sdlc/work/560-read-only-commands-hold-no-slot/checks.md; cat .sdlc/work/560-read-only-commands-hold-no-slot/build/round-1.gate.md | head -30; git diff --stat $(git merge-base HEAD main) HEAD | tail -15
Exit: 0
Output:
    Exit: 1
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 682.8
    Waited: 2204.5
    Tree: unchanged

    Last 80 lines of its output:

        ........................................................................ [ 54%]
        ........................................................................ [ 55%]
        ........................................................................ [ 56%]
        ........................................................................ [ 57%]
        ........................................................................ [ 57%]
        .........................s.............................................. [ 58%]
        ........................................................................ [ 59%]
        ........................................................................ [ 60%]
        .......................................................................s [ 61%]
        ............................s...................s.......s........s...... [ 61%]
        .s........s............................s...................s............ [ 62%]
        ................s....................................................... [ 63%]

### Call 2

Command:
    sed -n 30,80p .sdlc/work/560-read-only-commands-hold-no-slot/build/round-1.gate.md | cut -c1-200; grep -n "^## Attempt\|^Verdict\|^GATE" .sdlc/work/560-read-only-commands-hold-no-slot/build/round-1.gate.md; grep -n "^## \|^- R\|^R[0-9]" .sdlc/work/560-read-only-commands-hold-no-slot/spec.md | head -40; cat .sdlc/work/560-read-only-commands-hold-no-slot/reviews/round-1/behaviour.md | head -30
Exit: 0
Output:
    160:## Alternatives rejected
    180:## Verification
    VERDICT: PASS

    The change does what the spec says on the path I ran. `command-run` ran Bash-shaped calls, with the same output and exit, and logged each one. Checks.md should pass.

    ## Notes
    - **Gate:** the gate record `build/round-1.gate.md` shows attempt 1 FAIL and attempt 2 PASS (`Scope: round`, overall `GATE: PASS`). I did not rerun the gate or the suite.
    - **`## The docs say what a slot-free read is`:** I expect this to pass. `slot-free` appears in `plugins/factory/README.md` (5 times), `MACHINE.md` (2), `docs/REFERENCE.md` (4) and `docs/FEATURES.md` (1). The check runs `grep -q` on all fou
    - **Not run:** I did not test a full pool, so I did not see a read run unheld while every slot was taken. I also did not test a held command, such as `cat a.txt | wc -c` with a slot free, or one that waits and exits 75. The gate's tests in

    ## Evidence
    - `$ factory.py command-run --root $D --change 560 --log $D/log -- sh -c 'cat a.txt; echo err >&2; exit 0'`
      - This script is not Bash-tool shaped, so it ran unheld and unlogged, as the docstring says.
      - It printed `hi` and `err` and exited 0.
    - Three Bash-shaped calls, each `command-run ... -- "eval '<cmd>' < /dev/null && pwd -P >| $D/cwd"`:
      - `cat a.txt` printed `hi` and exited 0.
      - `cat a.txt | wc -c` printed `3` and exited 0.
      - `cat /etc/hosts | head -1` printed `##` and exited 0. It names a path outside the checkout, so it should hold its slot. The slot was free, so it ran.
      - `wc -l $D/log` showed 3 lines, one per call, so the log noted all of them.

### Call 3

Command:
    F=plugins/factory/scripts/factory.py; D=$(mktemp -d); echo hi > $D/a.txt; cd $D && git init -q . 2>&1; cd - >/dev/null
    for c in "cat a.txt" "cat a.txt | wc -c" "cat /etc/hosts | head -1"; do echo "## $c"; (cd $D && uv run --quiet --script $OLDPWD/$F command-run --root $D --change 560 --log $D/log -- "eval '$c' < /dev/null && pwd -P >| $D/cwd"; echo "exit $?"); done; wc -l $D/log; grep -c slot-free plugins/factory/README.md plugins/factory/MACHINE.md docs/REFERENCE.md docs/FEATURES.md
Exit: 0
Output:
    ## cat a.txt
    hi
    exit 0
    ## cat a.txt | wc -c
           3
    exit 0
    ## cat /etc/hosts | head -1
    ##
    exit 0
           3 <tmp>/tmp.KzVRsk89uY/log
    plugins/factory/README.md:5
    plugins/factory/MACHINE.md:2
    docs/REFERENCE.md:4
    docs/FEATURES.md:1

