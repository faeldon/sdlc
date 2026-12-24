# Evidence: reviews/land-4/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 12c439cd-6588-4afe-a64f-5bb58b667dc6
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/553-register-behind-one-interface; ls .sdlc/work/553-*; cat .sdlc/work/553-*/intent.md | head -80; git diff b0ff63e07c6e21037f1ae56f07b0317c9b245b69...HEAD --stat | tail -30; ls .sdlc/work/553-*/build; cat .sdlc/work/553-*/checks.md
Exit: 0
Output:
    R22. A line of this repo's own config, which only an edit to it could remove.

    ```sh
    uv run --quiet --script scripts/sdlc.py config | grep -qF '"scripts/register_file.py"'
    ```

    ## Close deletes a fixed bug's entry

    R23. The old wording said `sdlc.py ship` or `/sdlc:ship` deletes it, in three files.

    ```sh
    for file in docs/REFERENCE.md skills/bug/SKILL.md skills/intent/SKILL.md; do
      text=$(tr -s '[:space:]' ' ' < "$file")
      case "$text" in
        *'ship` deletes'* | *'ship` removes it with the fix'*) echo "$file: old wording"; exit 1 ;;
      esac
      case "$text" in *'`/sdlc:close` deletes'* | *'`/sdlc:close` removes it'*) ;; *) exit 1 ;; esac
    done
    ```

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/553-register-behind-one-interface; ls .sdlc/work/553-*/build | tail -5; head -15 .sdlc/work/553-*/build/land-3.gate.md; ls .sdlc/work/553-*/reviews; git log --oneline -3
    for name in idea bug triage retro; do echo $name $(wc -c < skills/$name/SKILL.md) $(git show b0ff63e07c6e21037f1ae56f07b0317c9b245b69:skills/$name/SKILL.md | wc -c); done
    flat() { tr -s '[:space:]' ' ' < "$1"; }
    for p in 'inbox-commit --from <file>' 'sdlc.py entries [<id>' 'retro-commit --from <file>' '`work.edits`'; do flat docs/REFERENCE.md | grep -qF "$p" && echo ok || echo MISSING $p; done
    grep -c '^Set 2026-10-03-1 Priority: high$' docs/REFERENCE.md
    flat docs/REFERENCE.md | grep -qF 'inbox-commit <id>' && echo OLD
    flat AGENTS.md | grep -qF 'one interface, the backend `register_of()` names' && echo ok
    grep -qF '| `scripts/register_file.py` |' docs/CONTRIBUTING.md && echo ok
    for skill in idea bug triage retro intent; do grep -F "/sdlc:$skill<br/>calls:" docs/PROCESS.md | grep -qE 'calls: [^<]* entries,' && echo ok $skill || echo BAD $skill; done
    uv run --quiet --script scripts/sdlc.py config | grep -qF '"scripts/register_file.py"' && echo ok22
    for file in docs/REFERENCE.md skills/bug/SKILL.md skills/intent/SKILL.md; do text=$(tr -s '[:space:]' ' ' < "$file"); case "$text" in *'ship` deletes'* | *'ship` removes it with the fix'*) echo "$file old";; esac; case "$text" in *'`/sdlc:close` deletes'* | *'`/sdlc:close` removes it'*) echo ok23;; *) echo BAD23 $file;; esac; done
Exit: 0
Output:
    idea 13151 14013
    bug 17981 18466
    triage 13484 13506
    retro 45112 45143
    ok
    ok
    ok
    ok
    1
    ok
    ok
    ok idea
    ok bug
    ok triage
    ok retro
    ok intent
    ok22
    ok23
    ok23
    ok23

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/553-register-behind-one-interface; ls .sdlc/work/553-*/build/ | grep land; ls .sdlc/work/553-*/reviews/land-4 .sdlc/work/553-*/reviews/land-3; uv run --quiet --script scripts/sdlc.py inbox-commit --help 2>&1 | head -30; grep -n "End-to-end\|end to end" -i .sdlc/work/553-*/spec.md | head
Exit: 0
Output:
    land-1.gate.md
    land-2.gate.md
    land-3.gate.md
    land-accept.md
    .sdlc/work/553-register-behind-one-interface/reviews/land-3:

    .sdlc/work/553-register-behind-one-interface/reviews/land-4:
    usage: sdlc.py inbox-commit [-h] [--from FILE] [--reason REASON]
                                [--triaged TRIAGED] [--why WHY] [--notes ID]

    options:
      -h, --help         show this help message and exit
      --from FILE        the edits to make: entries to file, and Update, Set and
                         Retire lines
      --reason REASON    <id>=<word>, for one removed by hand
      --triaged TRIAGED  <N>=<verdict>[:<ref>], for each issue triage closes:
                         resolved|wontfix|not-a-bug|duplicate
      --why WHY          <N>=<one line>, the reason a verdict gives
      --notes ID         an entry this commit files that has design notes: report
                         where to write them

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/553-register-behind-one-interface; timeout 600 uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_register_edits.py tests/test_register_lands.py 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...

    ........................................................................ [ 80%]
    .................                                                        [100%]
    89 passed in 24.58s

## Run 2

Session: 8fcbb32b-ed3f-4206-9ad2-b4893e1ac641
Task: land-mend
Replaced: 1cd170b82a88d4d6

### Call 1

Command:
    uv run --group dev pytest -q -n 2 tests/test_register_edits.py tests/test_register_lands.py 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...

    ........................................................................ [ 80%]
    .................                                                        [100%]
    89 passed in 52.05s

### Call 2

Command:
    uv run --quiet --script scripts/sdlc.py config | grep -qF '"scripts/register_file.py"' && echo matched || echo nomatch
Exit: 0
Output:
    matched

### Call 3

Command:
    for n in idea bug triage retro; do echo $n $(wc -c < skills/$n/SKILL.md) $(git show b0ff63e:skills/$n/SKILL.md | wc -c); done; ls .sdlc/work/553-register-behind-one-interface; grep -n '^## ' .sdlc/work/553-register-behind-one-interface/checks.md
Exit: 0
Output:
    idea 13151 14013
    bug 17981 18466
    triage 13484 13506
    retro 45112 45143
    build
    checks.md
    decision.md
    decisions.md
    entries.md
    findings.md
    intent.md
    notes.md
    plan.md
    reviews
    runs
    spec.md
    12:## The four skills shrank
    25:## The docs name the interface
    44:## The register module gets the deep review
    52:## Close deletes a fixed bug's entry

### Call 4

Command:
    cat .sdlc/work/553-register-behind-one-interface/checks.md; grep -n 'R23' .sdlc/work/553-register-behind-one-interface/spec.md | head
Exit: 0
Output:
    ```sh
    uv run --quiet --script scripts/sdlc.py config | grep -qF '"scripts/register_file.py"'
    ```

    ## Close deletes a fixed bug's entry

    R23. The old wording said `sdlc.py ship` or `/sdlc:ship` deletes it, in three files.

    ```sh
    for file in docs/REFERENCE.md skills/bug/SKILL.md skills/intent/SKILL.md; do
      text=$(tr -s '[:space:]' ' ' < "$file")
      case "$text" in
        *'ship` deletes'* | *'ship` removes it with the fix'*) echo "$file: old wording"; exit 1 ;;
      esac
      case "$text" in *'`/sdlc:close` deletes'* | *'`/sdlc:close` removes it'*) ;; *) exit 1 ;; esac
    done
    ```
    72:R23. (nit 2026-12-24-11) `docs/REFERENCE.md` says `/sdlc:close` deletes a fixed bug's entry in the `Close` commit, not that `sdlc.py ship` does. `skills/bug/SKILL.md` and `skills/intent/SKILL.md`, which this change edits and which make t
    207:Healthy output is every test passing, `./check.sh` exiting 0, and each `checks.md` section (R20 to R23) exiting 0. `tests/test_adoption.py`, inside the gate, still takes a bare repo from `new` to `close`.

### Call 5

Command:
    flat(){ tr -s '[:space:]' ' ' < "$1"; }
    for p in 'inbox-commit --from <file>' 'sdlc.py entries [<id>' 'retro-commit --from <file>' '`work.edits`'; do flat docs/REFERENCE.md | grep -qF -- "$p" && echo ok "$p" || echo MISSING "$p"; done
    grep -c '^Set 2026-10-03-1 Priority: high$' docs/REFERENCE.md
    flat docs/REFERENCE.md | grep -qF 'inbox-commit <id>' && echo BAD-old || echo ok-noold
    flat AGENTS.md | grep -qF 'one interface, the backend `register_of()` names' && echo ok agents
    grep -qF '| `scripts/register_file.py` |' docs/CONTRIBUTING.md && echo ok contrib
    for s in idea bug triage retro intent; do grep -F "/sdlc:$s<br/>calls:" docs/PROCESS.md | grep -qE 'calls: [^<]* entries,' && echo ok $s || echo MISSING $s; done
    for file in docs/REFERENCE.md skills/bug/SKILL.md skills/intent/SKILL.md; do text=$(tr -s '[:space:]' ' ' < "$file")
    case "$text" in *'ship` deletes'* | *'ship` removes it with the fix'*) echo "$file: old";; *) echo "$file: no old";; esac
    case "$text" in *'`/sdlc:close` deletes'* | *'`/sdlc:close` removes it'*) echo "$file: new ok";; *) echo "$file: NEW MISSING";; esac; done
Exit: 0
Output:
    ok inbox-commit --from <file>
    ok sdlc.py entries [<id>
    ok retro-commit --from <file>
    ok `work.edits`
    1
    ok-noold
    ok agents
    ok contrib
    ok idea
    ok bug
    ok triage
    ok retro
    ok intent
    docs/REFERENCE.md: no old
    docs/REFERENCE.md: new ok
    skills/bug/SKILL.md: no old
    skills/bug/SKILL.md: new ok
    skills/intent/SKILL.md: no old
    skills/intent/SKILL.md: new ok

## Run 3

Session: 735af356-3701-45f0-92b2-92ee75619f8d
Task: land-reask
Replaced: 19fce7addd9142d8

### Call 1

Command:
    cd .sdlc/work/553-register-behind-one-interface && ls . reviews 2>/dev/null; grep -n "R23" -A12 spec.md | head -60; grep -n "flatten" -r . | head -20
Exit: 0
Output:
    78-These were checked in the code and are taken as given:
    79-
    80-- `cmd_inbox_commit()` compares the register's working copy with `HEAD` and works out the subject from the difference. It needs no list of operations, so `--from` only has to produce the new text. The rest of that function serves both fo
    81-- Three pieces of code already edit the register's text: `_splice_entries()`, `register_plan()` with `_without_entry()`, and the model's own `Edit`. They share an append rule but not a removal rule.
    82-- The factory's landing never edits the register. It writes the change's `entries.md`, which close files. So the landing reaches the register through close, and moving close onto the interface moves the landing with it.
    83-- `retro-commit` commits the register inside its own commit, without taking `_main_lock()`.
    84-
    --
    207:Healthy output is every test passing, `./check.sh` exiting 0, and each `checks.md` section (R20 to R23) exiting 0. `tests/test_adoption.py`, inside the gate, still takes a bare repo from `new` to `close`.
    208-
    209-For the person, not a requirement's check:
    210-
    211-- `sdlc.py run-cases` for the idea skill, a paid run. Its graders should still see the question asked and nothing written before the yes.
    212-- One idea filed from a change's worktree, in a session started with `claude --plugin-dir` on the change's checkout. The commit should be `File <id>` on the base branch, with both checkouts clean and no permission prompt beyond the ones
    213-- The four skills' token counts in the next retrospective, against the last one's (O7).
    214-
    reviews/land-4/behaviour.md:41:$ grep and flatten checks, by hand, on docs/REFERENCE.md, AGENTS.md, docs/CONTRIBUTING.md, docs/PROCESS.md and the three skills named in R23
    reviews/round-2/behaviour.md:19:  - `AGENTS.md` still has "one interface, the backend `register_of()` names", which the check needs, because the check flattens whitespace and the line wrap doesn't matter.
    runs/never-ran.jsonl:8:{"mend": "behaviour land-4", "reply": "reviews/land-4/behaviour.md", "cited": "grep and flatten checks, by hand, on docs/REFERENCE.md, AGENTS.md, docs/CONTRIBUTING.md, docs/PROCESS.md and the three skills named in R23
    reviews/round-1/test.md:26:- *The docs name the interface*: greps flattened text or single tokens. The wording it looks for is in the diff and `AGENTS.md`.

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/553-register-behind-one-interface && cat .sdlc/work/553-register-behind-one-interface/checks.md; cat .sdlc/work/553-register-behind-one-interface/reviews/land-4/behaviour.md | head -60
Exit: 0
Output:
      I expect the check to exit 0.
    - **R23, close deletes a fixed bug's entry:**
      - None of `docs/REFERENCE.md`, `skills/bug/SKILL.md` and `skills/intent/SKILL.md` has the old `ship` wording.
      - Each has the `/sdlc:close` wording.

      I expect the check to exit 0.

    ## Evidence
    $ uv run --group dev pytest -q -n 2 tests/test_register_edits.py tests/test_register_lands.py
    (89 passed in 52.05s)

    $ uv run --quiet --script scripts/sdlc.py config | grep -qF '"scripts/register_file.py"'
    (matched)

    $ for n in idea bug triage retro; do echo $n $(wc -c < skills/$n/SKILL.md) $(git show b0ff63e:skills/$n/SKILL.md | wc -c); done
    (each skill smaller than at `b0ff63e`; sizes in the table above)

    $ grep and flatten checks, by hand, on docs/REFERENCE.md, AGENTS.md, docs/CONTRIBUTING.md, docs/PROCESS.md and the three skills named in R23
    (every R21 and R23 condition held, as listed in the notes)

### Call 3

Command:
    flat() { tr -s '[:space:]' ' ' < "$1"; }
    flat docs/REFERENCE.md | grep -cF 'inbox-commit --from <file>'
    flat docs/REFERENCE.md | grep -cF 'sdlc.py entries [<id>'
    flat docs/REFERENCE.md | grep -cF 'retro-commit --from <file>'
    flat docs/REFERENCE.md | grep -cF '`work.edits`'
    grep -c '^Set 2026-10-03-1 Priority: high$' docs/REFERENCE.md
    flat docs/REFERENCE.md | grep -cF 'inbox-commit <id>'
    flat AGENTS.md | grep -cF 'one interface, the backend `register_of()` names'
    grep -cF '| `scripts/register_file.py` |' docs/CONTRIBUTING.md
    for skill in idea bug triage retro intent; do grep -F "/sdlc:$skill<br/>calls:" docs/PROCESS.md | grep -cE 'calls: [^<]* entries,'; done
    echo R23
    for file in docs/REFERENCE.md skills/bug/SKILL.md skills/intent/SKILL.md; do
      text=$(tr -s '[:space:]' ' ' < "$file")
      case "$text" in *'ship` deletes'* | *'ship` removes it with the fix'*) echo "$file: old wording";; esac
      case "$text" in *'`/sdlc:close` deletes'* | *'`/sdlc:close` removes it'*) echo "$file ok";; *) echo "$file MISSING";; esac
    done
    for n in idea bug triage retro; do echo $n $(wc -c < skills/$n/SKILL.md) $(git show b0ff63e07c6e:skills/$n/SKILL.md | wc -c); done
    uv run --quiet --script scripts/sdlc.py config | grep -cF '"scripts/register_file.py"'
Exit: 0
Output:
    1
    1
    1
    0
    1
    1
    1
    1
    1
    1
    1
    R23
    docs/REFERENCE.md ok
    skills/bug/SKILL.md ok
    skills/intent/SKILL.md ok
    idea 13151 14013
    bug 17981 18466
    triage 13484 13506
    retro 45112 45143
    1

