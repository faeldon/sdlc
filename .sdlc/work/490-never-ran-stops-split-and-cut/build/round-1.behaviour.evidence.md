# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 50a736e9-4c9c-4c40-96d3-a11583bb5987
Task: review

### Call 1

Command:
    cd .sdlc/work/490-never-ran-stops-split-and-cut && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -150
Exit: 0
Output:
    **The prompt (R11).** The behaviour check already says "cite only a command you ran in a shell, written exactly as you ran it". Yet 31 of its 40 refusals were commands it never ran in any form, often a recipe written for the person who read

    **The figures (R12, R13).**
    - `autonomy_counts()` reads `NEVER_RAN` through `show()`, next to `MEND_CAUSES`. `roles` comes from the `MEND_CAUSES` lines that name `never-run`, so the split by role counts history from 290 on. Only the split by shape starts with this cha
    - `_autonomy()` in `scripts/retro.py` adds them up with `Counter`s as it does `causes` and `roles`.
    - `_stops_by()` adds the clause.
    - `_stop_order()` orders both splits, with the shapes in `NEVER_RAN_SHAPES` order and then by count.

    ## Contracts touched

    - **The evidence check judges a citation only against the session's own record, never the reply's `exit:` lines (244, 292).** R8 still reads only the vouched record's calls, through `lookup()`.

      **Said loudly:** R8 loosens exact-text matching for one shape. A cited `&&` chain that never ran as one call passes when each of its commands ran and passed. The intent's Outcome asks for this ("the check reads what it did run"), and no c
    - **A citation the session didn't run is still refused (the intent's Constraint).** R9 pins it.
    - **A record is vouched and never edited.** The evidence record isn't touched. `runs/never-ran.jsonl` isn't a verdict input, so it is left unvouched like `runs/mend-causes`, and R4 pins that nothing reads it but the retrospective.
    - **The core's copies of a run's records live in `scripts/factory_records.py` alone, pinned (`tests/test_modules.py`).** R7.
    - **`evidence.py` runs no process, and reaches only the ledger, `_placeholders()` and `_own_folder()` in `factory.py`.** The classifier is pure. R3 goes through the same two functions the evidence record already uses.
    - **No transcript outside the change's records is read.** Every input is the change's own evidence record and reply.
    - **Always Tier 2: a file the plugin writes, its meaning changed.** `runs/mend-causes` keeps its format and meaning. The new file and the new retro field are additive.
    - **The scripts run on Windows.** The new file is opened with `encoding="utf-8", newline="\n"`, and the new code imports nothing platform-only.

### Call 2

Command:
    git log --oneline -5; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) HEAD | tail -20
Exit: 0
Output:
    7af3030c File 2026-12-20-31
    28d25bd9 Close 487-put-back-changes-and-quiet-notices
    f6b6bed0 A put-back change names its landing, notices are said once where they hold, and the train's git bound is remeasured
    f458baca Close 485-supervisor-keeps-the-person-oriented
    44d4ed3f The supervisor keeps the person oriented: where things stand and what's next, led by the person's ranked instructions

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/490-never-ran-stops-split-and-cut && cat .sdlc/work/490-*/checks.md; head -30 .sdlc/work/490-*/build/round-1.gate.md; git status --short | head -30
Exit: 0
Output:
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
     M docs/REFERENCE.md
     M docs/RETRO-SCORECARD.md
     M plugins/factory/README.md
     M plugins/factory/agents/reviewer-behaviour.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M scripts/factory_records.py
     M scripts/retro.py
     M tests/test_evidence_record.py
     M tests/test_factory_agent.py
     M tests/test_modules.py
     M tests/test_retro.py
    ?? .sdlc/work/490-never-ran-stops-split-and-cut/

### Call 4

Command:
    f=plugins/factory/agents/reviewer-behaviour.md
    for s in '`## Evidence` holds only calls this session made, each copied from the call as it was sent' 'never a command composed for the person, such as a `cd <path-to-clone> && …` line, a script you didn' 'or a pipe or a flag added after the run' 'A command for the person to try goes under `## Notes`, with no `$ `'; do tr -s '[:space:]' ' ' < "$f" | grep -cF "$s"; done
    for p in '`never_ran`:docs/REFERENCE.md' '`by_shape`:docs/REFERENCE.md' '`unshaped`:docs/REFERENCE.md' 'runs/never-ran.jsonl:docs/RETRO-SCORECARD.md' 'runs/never-ran.jsonl:plugins/factory/README.md' 'A chain read as its commands (490 R8):plugins/factory/scripts/evidence.py' 'Never-ran shapes (490 R1, R6):plugins/factory/scripts/evidence.py'; do grep -cF "${p%%:*}" "${p#*:}"; done
Exit: 0
Output:
    1
    1
    1
    1
    1
    1
    1
    1
    1
    1
    1

### Call 5

Command:
    uv run --group dev pytest tests/test_evidence_record.py tests/test_modules.py tests/test_retro.py -q -n 1 -k "never or chain or shape or shared or spurious" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...............................................................          [100%]
    63 passed in 17.50s

### Call 6

Command:
    uv run --group dev pytest tests/test_factory_agent.py -q -n 1 -k "never or mend_causes" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .........                                                                [100%]
    9 passed in 4.63s

### Call 7

Command:
    grep -n "def never_ran_findings\|def _never_ran_shape\|def _judged\|NEVER_RAN" plugins/factory/scripts/evidence.py plugins/factory/scripts/factory.py scripts/factory_records.py | head -30; grep -n "never_ran" scripts/retro.py | head
Exit: 0
Output:
    plugins/factory/scripts/evidence.py:1338:# `NEVER_RAN_SHAPES`, in its order, pinned by `tests/test_evidence_record.py`.
    plugins/factory/scripts/evidence.py:1354:def _never_ran_shape(calls: list[dict], key: str, own: str, name: str, inside: bool) -> str:
    plugins/factory/scripts/evidence.py:1380:def _judged(root: Path, folder: Path, reply: Path, role: str) -> list[dict]:
    plugins/factory/scripts/evidence.py:1517:            words = (f"{CITED_NEVER_RAN} on its own: it ran inside `{whole}`, {CITED_UNSPLIT} "
    plugins/factory/scripts/evidence.py:1525:            words = f"{CITED_NEVER_RAN}{ran}"
    plugins/factory/scripts/factory.py:10134:# of `NEVER_RAN_SHAPES` (`evidence.never_ran_findings()`). Appended by `agent` alone, beside its
    plugins/factory/scripts/factory.py:10137:NEVER_RAN = Path("runs") / "never-ran.jsonl"
    plugins/factory/scripts/factory.py:10138:NEVER_RAN_SHAPES = ("inside", "pipe", "chain", "cd", "alike", "unseen")
    plugins/factory/scripts/factory.py:11885:# a more specific marker comes before one it holds (`READ_NOT_RUN` before `CITED_NEVER_RAN`).
    plugins/factory/scripts/factory.py:11894:    (evidence.CITED_COPIED, "copied"), (evidence.CITED_NEVER_RAN, "never-run"),
    plugins/factory/scripts/factory.py:12568:            with (folder / NEVER_RAN).open("a", encoding="utf-8", newline="\n") as f:
    scripts/factory_records.py:78:# `shape` one of `NEVER_RAN_SHAPES`.
    scripts/factory_records.py:79:NEVER_RAN = Path("runs") / "never-ran.jsonl"
    scripts/factory_records.py:80:NEVER_RAN_SHAPES = ("inside", "pipe", "chain", "cd", "alike", "unseen")
    scripts/factory_records.py:1778:    in `runs/never-ran.jsonl` by `shapes`, a name not in `NEVER_RAN_SHAPES` as `other`, a line
    scripts/factory_records.py:1896:    for line in (show(NEVER_RAN.as_posix()) or "").splitlines():
    scripts/factory_records.py:1904:        shapes[shape if shape in NEVER_RAN_SHAPES else "other"] += 1
    1239:        never = c.get("never_ran") or {}
    1303:            "never_ran": {
    3216:    never = stops.get("never_ran") or {}

