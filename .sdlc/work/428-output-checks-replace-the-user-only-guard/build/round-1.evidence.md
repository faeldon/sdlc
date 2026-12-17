# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2dc33db7-7e6e-4304-8e00-f0dbf4873af2
Task: build

### Call 1

Command:
    ls .sdlc/work/428-output-checks-replace-the-user-only-guard/ && cat .sdlc/work/428-output-checks-replace-the-user-only-guard/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ```sh
    test ! -e scripts/guard.py && test ! -e tests/test_guard.py && ! grep -q PreToolUse hooks/hooks.json && ! git grep -n -e 'guard\.py' -e 'user-only guard' -- ':!.sdlc/work' ':!.sdlc/retros'
    ```

    ## Consent and output checks documented

    R11: each doc carries its new sentence; only a revert of the docs could fail it.

    ```sh
    tr -s '[:space:]' ' ' < guide/process.md | grep -qF "A plain request is the person's consent to the step it names" && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '**Output checks.** A plain request is your consent' && tr -s '[:spac
    ```
    ---
    id: 428
    slug: output-checks-replace-the-user-only-guard
    tier: 2
    impact:
    stage: build
    created: 2026-12-17
    ...
    </persisted-output>

### Call 2

Command:
    git status --short && git log --oneline -5 && ls -R .sdlc/work/428-output-checks-replace-the-user-only-guard/runs
Exit: 0
Output:
     M tests/test_ship_rounds.py
     M tests/test_skills.py
     M tests/test_train.py
     M tests/test_windows.py
    ?? .sdlc/work/428-output-checks-replace-the-user-only-guard/
    ?? tests/fixtures/output-checks/
    ?? tests/intents.py
    ?? tests/test_output_checks.py
    3ad16418 Retire 2026-12-10-6
    3cc8fadf Retire 2026-11-10-2
    2f1c57e7 Retire 2026-10-26-13
    8c40df03 File 2026-12-17-20
    6e97022d Close 424-powershell-fixture-captured-and-refusals-read-by-marker
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/428-output-checks-replace-the-user-only-guard/.sdlc/work/428-output-checks-replace-the-user-only-guard && cat intent.md spec.md && cat runs/builder.sessions && tail -5 runs/costs.jsonl
Exit: 0
Output:
    - **Check only at ship.** By then `sync` has already put the gap on the issue and the board, which is how #236 surfaced. Checking at `sync`, the first publishing step, catches it where it was written.
    - **Make `vet` the only check.** It is advisory and nothing calls it on the hand path. It reports the gaps (R7) beside the refusals, not instead of them.
    - **Put the gaps in `load_change()`'s `errors`.** That would add noise to `status`, the board and every issue render for a change still being drafted. The gaps belong to the steps that publish.
    - **Strict "no line starting with `<`" in an intent.** Prose can wrap onto a line starting with `<`. Matching the template's own prompt lines verbatim is exact.
    - **Require every template section.** Autopilot's and the factory's intents carry only Problem, Outcome and (Tier 1) Approach. Requiring Affected, Constraints or Open questions would refuse what the factory writes today, which breaks the in
    - **Detect a hand-run stage from edits to the artifacts.** An edit can't say whether it happened in a skill, and the factory's agents edit too. The step's own shell call, tagged with the active skill, is the event that tells them apart.

    ## Verification

    The gate runs `./check.sh`. Healthy output is ruff and the format check clean, pytest green with `tests/test_output_checks.py`, the updated `tests/test_metrics.py`, `tests/test_retro.py`, `tests/test_skills.py` and `tests/test_feature_map.p

    The person's checks, which no gate runs:
    - **`ask` rule.** In a scratch host on the current Claude Code, with the `ask` rule written by setup, run `/sdlc:intent` to its yes. Claude Code asks once before `sdlc.py new`, and no other step prompts.
    - **A by-hand intent.** In a session with no skill started, ask the model in plain words to open a change. With a product doc present and `serves:` left out of the intent, `sdlc.py sync` refuses, naming `serves:` and `/sdlc:intent` Step 1.
    - **No hook.** `claude --plugin-dir <path-to-clone>` starts with the update hook alone, and a shell call that mentions `sdlc.py ship` in a commit message runs with no refusal.
    - **Skill cases.** `skills/setup/drafts.md` changes, so ship's `Skill evals:` line needs `sdlc.py run-cases` for the setup cases. It is a paid run and the person's to start, recorded as ran or skipped with the reason.

    3e5c8594-7c6b-471b-b5f0-28723aa09116
    2dc33db7-7e6e-4304-8e00-f0dbf4873af2
    {"session": "a74c6cf5-b639-458d-a81f-dedc65e4c9ab", "role": "spec-writer", "model": "opus", "cost_usd": 2.838345, "duration_ms": 379140, "turns": 69, "in": 98, "out": 38617, "cache_create": 145540, "cache_read": 4506465, "started": "2026-12

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/428-output-checks-replace-the-user-only-guard && cat .sdlc/work/428-output-checks-replace-the-user-only-guard/plan.md; ls .sdlc/work/428-output-checks-replace-the-user-only-guard/; git diff --stat | tail -3
Exit: 0
Output:
    - R2's spec-writer fixture is a neutral spec in the spec-writer's shape
      (`tests/fixtures/output-checks/spec-writer-spec.md`), not this change's own spec, which names
      the guard and would fail **No guard left**.
    - The eval fixtures' four intents gain `origin: self`, the line `/sdlc:intent` writes today.

    ## Rollback

    `git revert` restores the guard and removes the checks. Nothing is written outside the repo by the
    change itself. A host whose setup wrote the `ask` rule keeps it in `.claude/settings.json` after a
    revert; `/sdlc:uninstall` (or deleting the one `permissions.ask` line) removes it. `Close` commits
    already carrying `Sdlc-ByHand` keep it; an older reader ignores the unknown key
    (`parse_trailers()` stores any key).
    checks.md
    intent.md
    plan.md
    runs
    spec.md
     tests/test_train.py                                |   8 +-
     tests/test_windows.py                              |   1 -
     44 files changed, 903 insertions(+), 1459 deletions(-)

### Call 5

Command:
    cd ~/.claude/projects/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-428-output-checks-replace-the-user-only-guard/ && ls -la | head; f=3e5c8594-7c6b-471b-b5f0-28723aa09116.jsonl; wc -l $f; python3 -c "
    import json,sys
    lines=[json.loads(l) for l in open('$f')]
    out=[]
    for e in lines:
        m=e.get('message') or {}
        if e.get('type')=='assistant':
            for c in m.get('content',[]):
                if c.get('type')=='text': out.append('TEXT: '+c['text'][:600])
                elif c.get('type')=='tool_use': out.append('TOOL: '+json.dumps(c.get('input'))[:300])
    print('\n'.join(out[-40:]))
    "
Exit: 0
Output:
    TOOL: {"replace_all": false, "file_path": "<path-to-clone>/.claude/worktrees/428-output-checks-replace-the-user-only-guard/scripts/metrics.py", "old_string": "            # The skill the person last started (`_starte
    TOOL: {"command": "grep -n \"Departures from the spec\" .sdlc/work/428-*/plan.md; git status --short | head -80", "description": "Confirm plan edit and list changed files"}
    TEXT: The plan edit applied. Running the full gate now.
    TOOL: {"command": "uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 428 > /tmp/check428.log 2>&1; echo \"exit $?\"; grep -E \"^(FAILED|ERROR)|passed|failed\" /tmp/check428.log | tail -
    TOOL: {"command": "grep -nE \"^(E  |>  )\" /tmp/check428.log | grep -v test_defaults | head -60; grep -n \"_ test_close_is_a_sequence\" -A60 /tmp/check428.log | grep -E \"^[0-9]+-E\" | head -20", "description": "Show assertion details of fa
    TOOL: {"command": "grep -n 'k != \"by_way\"' tests/test_bugs.py; grep -n \"def test_retro_counts_no_bugs_as_nothing\" -A40 tests/test_bugs.py | grep -n \"by_way\" ; grep -n \"spec.md\\\").read_text() == \\\"# 008\" -B25 tests/test_factory_a
    TOOL: {"command": "git diff tests/factory_helpers.py; sed -n 920,945p tests/test_bugs.py; sed -n 750,790p tests/test_bugs.py", "description": "Inspect helper diff and failing test bodies"}
    TEXT: Both fixes are expectation updates for new data: the window's new `by_hand` split, and the helper's spec now holding a requirement.
    TOOL: {"command": "python3 - <<'EOF'\nfrom pathlib import Path\np=Path('tests/test_bugs.py'); t=p.read_text()\nold='''    assert {k: v for k, v in rate[\"window\"].items() if k != \"by_way\"} == {'''\nassert t.count(old)==1\nt=t.replace(old
    TOOL: {"command": "sed -n 624,730p scripts/closing.py", "description": "Read measure_change"}
    TOOL: {"command": "python3 - <<'EOF'\nfrom pathlib import Path\nimport textwrap\np=Path('scripts/closing.py'); t=p.read_text()\nold='''        # The stages a step ran outside its skill (428), `Sdlc-ByHand`.\n        summary[\"by_hand\"] = s
    TEXT: Six quotes slipped in, and the docstring is still six lines. Fixing both:
    TOOL: {"command": "python3 - <<'EOF'\nfrom pathlib import Path\np=Path('scripts/closing.py'); t=p.read_text()\ni=t.index('    \"\"\"\"\"\"What a change cost'); j=t.index('trailer line.\"\"\"',i)+len('trailer line.\"\"\"')\nnew='''    \"\"\"
    TOOL: {"command": "uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py tests/test_bugs.py tests/test_factory_agent.py", "description": "Rerun the three failing test files", "timeout": 900000}
    TEXT: That leaves the setup-record drift test. Retrying `record`, since earlier the installed guard refused it:
    TOOL: {"command": "uv run --quiet --script scripts/sdlc.py record", "description": "Refresh this repo's setup record"}
    TEXT: Refused again; I won't route around it. Now the named runs for evidence, one per call.
    TOOL: {"command": "uv run --group dev pytest -q -p no:cacheprovider tests/test_output_checks.py tests/test_metrics.py tests/test_retro.py tests/test_readiness.py tests/test_setup_lifecycle.py", "description": "Run the new and changed featur
    TOOL: {"command": "uv run --group dev pytest -q -p no:cacheprovider tests/test_archive.py tests/test_skills.py tests/test_windows.py tests/test_feature_map.py", "description": "Run close, skills, windows and feature-map tests", "timeout": 9
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/428-output-checks-replace-the-user-only-guard

### Call 6

Command:
    cd ~/.claude/projects/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-428-output-checks-replace-the-user-only-guard/ && python3 -c "
    import json
    lines=[json.loads(l) for l in open('3e5c8594-7c6b-471b-b5f0-28723aa09116.jsonl')]
    out=[]
    for e in lines:
        m=e.get('message') or {}
        if e.get('type')=='user' and isinstance(m.get('content'),list):
            for c in m['content']:
                if c.get('type')=='tool_result':
                    cc=c.get('content'); 
                    if isinstance(cc,list): cc=' '.join(x.get('text','') for x in cc)
                    out.append('RESULT: '+str(cc)[-700:])
    for o in out[-6:]: print(o); print('---')
    "
Exit: 75
Output:
    428-output-checks-replace-the-user-only-guard: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 7

Command:
    cd ~/.claude/projects/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-428-output-checks-replace-the-user-only-guard/ && python3 -c "
    import json
    lines=[json.loads(l) for l in open('3e5c8594-7c6b-471b-b5f0-28723aa09116.jsonl')]
    out=[]
    for e in lines:
        m=e.get('message') or {}
        if e.get('type')=='user' and isinstance(m.get('content'),list):
            for c in m['content']:
                if c.get('type')=='tool_result':
                    cc=c.get('content'); 
                    if isinstance(cc,list): cc=' '.join(x.get('text','') for x in cc)
                    out.append('RESULT: '+str(cc)[-700:])
    for o in out[-6:]: print(o); print('---')
    "
Exit: 0
Output:
    ........................................................................ [ 58%]
    ........................................................................ [ 77%]
    ........................................................................ [ 97%]
    ...........                                                              [100%]
    371 passed in 75.58s (0:01:15)
    ---
    RESULT: PreToolUse:Bash hook error: `sdlc.py record` is a step of /sdlc:setup, a skill only the person starts. Ask the person to start /sdlc:setup themselves; never run a skill's steps by hand. If the call only mentions the step (a message,
    ---
    RESULT: ..................... [ 28%]
    ........................................................................ [ 37%]
    ........................................................................ [ 47%]
    ........................................................................ [ 56%]
    ........................................................................ [ 66%]
    ........................................................................ [ 75%]
    ........................................................................ [ 85%]
    ........................................................................ [ 94%]
    ........................................                                 [100%]
    760 passed in 262.32s (0:04:22)
    ---
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/428-output-checks-replace-the-user-only-guard

### Call 8

Command:
    sed -n 340,380p tests/test_defaults.py; uv run --quiet --script scripts/sdlc.py drift 2>&1 | head -20
Exit: 0
Output:
    {
      "base": "manifest",
      "version": {
        "manifest": "1.14.1",
        "plugin": "1.15.0"
      },
      "breaking": [],
      "refresh": [],
      "report": [
        {
          "what": "doc",
          "where": ".sdlc/SDLC.md",
          "class": "guide-changed",
          "guide": "<path-to-clone>/.claude/worktrees/428-output-checks-replace-the-user-only-guard/guide/process.md",
          "detail": "the plugin's process.md changed since 1.14.1: read it"
        }
      ],
      "docs": {
        "process": {
          "path": ".sdlc/SDLC.md",

### Call 9

Command:
    uv run --quiet --script scripts/sdlc.py record
Exit: none (PreToolUse:Bash hook error: `sdlc.py record` is a step of /sdlc:setup, a skill only the person starts. Ask the person to start /sdlc:setup themselves; never run a skill's steps by hand. If the call only mentions the step (a message, a searc)
Output:
    PreToolUse:Bash hook error: `sdlc.py record` is a step of /sdlc:setup, a skill only the person starts. Ask the person to start /sdlc:setup themselves; never run a skill's steps by hand. If the call only mentions the step (a message, a searc

### Call 10

Command:
    grep -n "def artifact_gaps\|^GAP_STEPS\|def entry_problems\|^ASK_RULES\|artifact_gaps(" scripts/sdlc.py scripts/closing.py | head -20; grep -n "def by_hand\|STEP_RUN_RE =\|ByHand" scripts/metrics.py | head; grep -n "by_hand" scripts/retro.py | head; grep -n "ask" skills/setup/drafts.md | head -5; grep -n "^def test" tests/test_output_checks.py | wc -l; cat hooks/hooks.json
Exit: 75
Output:
    428-output-checks-replace-the-user-only-guard: the machine's slots stayed short for 300.7s, so the command didn't run

### Call 11

Command:
    grep -n "def artifact_gaps\|^GAP_STEPS\|def entry_problems\|^ASK_RULES\|artifact_gaps(" scripts/sdlc.py scripts/closing.py | head -20; grep -n "def by_hand\|STEP_RUN_RE =\|ByHand" scripts/metrics.py | head; grep -n "by_hand" scripts/retro.py | head; grep -n "ask" skills/setup/drafts.md | head -5; grep -n "^def test" tests/test_output_checks.py | wc -l; cat hooks/hooks.json
Exit: 75
Output:
    428-output-checks-replace-the-user-only-guard: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 12

Command:
    grep -n "def artifact_gaps\|^GAP_STEPS\|def entry_problems\|^ASK_RULES\|artifact_gaps(" scripts/sdlc.py scripts/closing.py | head -20; grep -n "def by_hand\|STEP_RUN_RE =\|ByHand" scripts/metrics.py | head; grep -n "by_hand" scripts/retro.py | head; grep -n "ask" skills/setup/drafts.md | head -5; grep -n "^def test" tests/test_output_checks.py | wc -l; cat hooks/hooks.json
Exit: 0
Output:
    84:**Then the `ask` rule, when this run drafts `.claude/settings.json` and `readiness`'s
    85:`ask.present` is false**: ask "Should Claude Code ask before every `sdlc.py new`, which opens a
          25
    {
      "description": "One hook. At a session's start, says once when a newer sdlc release is out than this repo runs, else when this repo's setup has something to draft: advisory, it updates nothing, checks the network at most once a day, and p
      "hooks": {
        "SessionStart": [
          {
            "matcher": "startup",
            "hooks": [
              {
                "type": "command",
                "command": "uv run --quiet --script \"${CLAUDE_PLUGIN_ROOT}\"/scripts/sdlc.py update --hook",
                "timeout": 30
              }
            ]
          }
        ]
      }
    }

### Call 13

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    405 files already formatted

### Call 14

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n "${SDLC_CPUS:-2}" tests/test_output_checks.py tests/test_metrics.py tests/test_retro.py tests/test_bugs.py tests/test_readiness.py tests/test_setup_lifecycle.py tests/test_skills.py tests/test_windows.py tests/test_feature_map.py tests/test_modules.py
Exit: 75
Output:
    428-output-checks-replace-the-user-only-guard: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 15

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n "${SDLC_CPUS:-2}" tests/test_output_checks.py tests/test_metrics.py tests/test_retro.py tests/test_bugs.py tests/test_readiness.py tests/test_setup_lifecycle.py tests/test_skills.py tests/test_windows.py tests/test_feature_map.py tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [ 28%]
    ........................................................................ [ 32%]
    ........................................................................ [ 36%]
    ........................................................................ [ 40%]
    ........................................................................ [ 44%]
    ........................................................................ [ 48%]
    ........................................................................ [ 53%]
    ........................................................................ [ 57%]
    ........................................................................ [ 61%]
    ........................................................................ [ 65%]
    ........................................................................ [ 69%]
    ........................................................................ [ 73%]
    ........................................................................ [ 77%]
    ........................................................................ [ 81%]
    ........................................................................ [ 85%]
    ........................................................................ [ 89%]
    ........................................................................ [ 93%]
    ........................................................................ [ 97%]
    ....................................                                     [100%]
    1764 passed in 344.81s (0:05:44)

### Call 16

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n "${SDLC_CPUS:-2}" tests/test_archive.py tests/test_register_lands.py tests/test_cleanup.py tests/test_ship_ledger.py tests/test_adoption.py tests/test_factory_agent.py tests/test_evals.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 15%]
    ........................................................................ [ 30%]
    ........................................................................ [ 45%]
    ........................................................................ [ 60%]
    ........................................................................ [ 75%]
    ........................................................................ [ 91%]
    ..........................................                               [100%]
    474 passed in 286.97s (0:04:46)

### Call 17

Command:
    test ! -e scripts/guard.py && test ! -e tests/test_guard.py && ! grep -q PreToolUse hooks/hooks.json && ! git grep -n -e 'guard\.py' -e 'user-only guard' -- ':!.sdlc/work' ':!.sdlc/retros'
Exit: 0
Output:
    (Bash completed with no output)

### Call 18

Command:
    tr -s '[:space:]' ' ' < guide/process.md | grep -qF "A plain request is the person's consent to the step it names" && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '**Output checks.** A plain request is your consent' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'The plugin ships one hook' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '**Output checks: `artifact_gaps()`.**' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "The plugin's one hook is in" && grep -qF '**`output checks`**' docs/FEATURES.md && grep -qF '**`Sdlc-ByHand`**' docs/FEATURES.md && ! grep -q 'scripts/guard.py' docs/CONTRIBUTING.md && tr -s '[:space:]' ' ' < skills/setup/drafts.md | grep -qF 'the script checks what each step publishes or commits'
Exit: 0
Output:
    (Bash completed with no output)

### Call 19

Command:
    ! uv run --group dev pytest -q -p no:cacheprovider tests/test_defaults.py::test_this_repos_setup_record_is_current
Exit: 0
Output:
            found = sdlc.drift(ROOT)
            assert found["base"] == "manifest", f".sdlc/setup.json is missing or won't parse: run {RECORD}"
            lines, needs_record = _drift_lines(found)
            advice = (
                f"; for each `record` line, bring .sdlc/ in step with defaults/, then run {RECORD} from "
                "this checkout"
                if needs_record
                else ""
            )
    >       assert not lines, (
                "this repo's setup has drifted from defaults/" + advice + "\n  " + "\n  ".join(lines)
            )
    E       AssertionError: this repo's setup has drifted from defaults/
    E           .sdlc/SDLC.md (guide-changed): the plugin's process.md changed since 1.14.1: read it
    E       assert not [".sdlc/SDLC.md (guide-changed): the plugin's process.md changed since 1.14.1: read it"]

    tests/test_defaults.py:370: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_defaults.py::test_this_repos_setup_record_is_current - Asse...
    1 failed in 0.10s

