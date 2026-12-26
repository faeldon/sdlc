# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c81e5e24-aa6d-42cf-be45-a583bbebd241
Task: review

### Call 1

Command:
    cd .sdlc/work/590-retro-reads-the-issue-register && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150; cat build/round-1.gate.md | head -30; cat checks.md
Exit: 0
Output:
        its output went to the session that ran the check
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## The docs name the issue register's history

    R21: the docs say how the retrospective reads the register span by span, the drops through a pull
    request and the `Sdlc-Seeds` line; only an edit undoing that prose could fail it.

    ```sh
    ref=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) && agents=$(tr -s '[:space:]' ' ' < AGENTS.md) && printf '%s' "$ref" | grep -qF '**Where the register was.**' && printf '%s' "$ref" | grep -qF 'window splits into spans' && printf '%s' "$ref"
    ```

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/590-retro-reads-the-issue-register && sed -n 150,400p .sdlc/work/590-retro-reads-the-issue-register/spec.md; git status --short | head -30
Exit: 0
Output:
     M AGENTS.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/register_github.py
     M scripts/retro.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M tests/conftest.py
     M tests/round_gate.py
     M tests/test_archive.py
     M tests/test_bugs.py
     M tests/test_modules.py
     M tests/test_record_pull_request.py
     M tests/test_register_github.py
     M tests/test_retro.py
     M tests/test_retro_hosts.py
     M tests/test_stage_lifecycle.py
    ?? .sdlc/work/590-retro-reads-the-issue-register/
    ?? tests/issue_history.py

### Call 3

Command:
    uv run --quiet --script scripts/sdlc.py retro > /tmp/retro590.json 2>/tmp/retro590.err; echo exit $?; tail -5 /tmp/retro590.err; python3 - <<'E'
    import json
    d=json.load(open('/tmp/retro590.json'))
    print(json.dumps(d.get('register'),indent=1)[:1500])
    print(d.get('bugs'))
    E
    for p in 'Where the register was' 'window splits into spans' 'reads the drops back from their closed GitHub issues' 'sdlc:dropped reached=' 'Sdlc-Seeds'; do echo "$p: $(tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF "$p")"; done
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -oF 'beside `Sdlc-Counted`' | head -1
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -oF '`switched`, the date of the first commit in the window that put the register on issues'|head -1
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -oF '<!-- sdlc:dropped reached=<stage> proposed=<I ids or -> -->'|head -1
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -oF '`Sdlc-Seeds: <ids>` line'|head -1
    tr -s '[:space:]' ' ' < AGENTS.md | grep -oF 'reads a drop made through a pull request back from its closed issue'|head -1
    tr -s '[:space:]' ' ' < AGENTS.md | grep -oF 'drops through a pull request back from their issues'|head -1
Exit: 0
Output:
    Command did not complete within its 420s timeout and was moved to the background (ID: bfrig4im4). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-590-retro-reads-the-issue-regist

### Call 4

Command:
    R=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md); A=$(tr -s '[:space:]' ' ' < AGENTS.md)
    for p in '**Where the register was.**' 'window splits into spans' '`switched`, the date of the first commit in the window that put the register on issues' 'reads the drops back from their closed GitHub issues' '<!-- sdlc:dropped reached=<stage> proposed=<I ids or -> -->' '`Sdlc-Seeds: <ids>` line' 'beside `Sdlc-Counted`'; do printf '%s' "$R" | grep -qF -- "$p" && echo ok || echo "MISSING $p"; done
    for p in 'reads a drop made through a pull request back from its closed issue' 'drops through a pull request back from their issues'; do printf '%s' "$A" | grep -qF -- "$p" && echo ok || echo "MISSING $p"; done
Exit: 0
Output:
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok

### Call 5

Command:
    SDLC_CPUS=${SDLC_CPUS:-2}; timeout 400 uv run --group dev pytest tests/test_retro.py tests/test_bugs.py tests/test_register_github.py tests/test_archive.py -q -n $SDLC_CPUS --dist worksteal -k "issue or switch or drop or seed or unreadable or pipeline or hosts or history or readonly or read_only" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 45%]
    ........................................................................ [ 91%]
    ..............                                                           [100%]
    158 passed in 121.12s (0:02:01)

### Call 6

Command:
    head -c 600 /tmp/retro590.err; python3 - <<'E'
    import json
    d=json.load(open('/tmp/retro590.json'))
    print(json.dumps(d.get('register'),indent=1)[:1500])
    print(d.get('bugs'))
    E
Exit: 0
Output:
      }
     ],
     "switched": null,
     "filed": {
      "bug": 7,
      "idea": 46,
      "nit": 21
     },
     "retired": {
      "idea": {
       "superseded": 5,
       "duplicate": 1
      },
      "nit": {
       "duplicate": 2
      }
     },
     "unmeasured": {}
    }
    {'reported': {'high': 3, 'med': 5}, 'fixed': {'high': 1, 'med': 5}, 'retired': {}, 'triaged': {}, 'days_to_fix': {'median': 0, 'max': 1}, 'open': [{'id': '2026-12-24-10', 'title': "A tracked name that isn't UTF-8 stops a release partway", '

