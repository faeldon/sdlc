# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 906a949c-8a6c-4767-bc01-49e6e92ebb48
Task: review

### Call 1

Command:
    cd .sdlc/work/616-factory-tunes-its-settings && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150 && cat build/round-1.gate.md | head -30; cat checks.md; cat decisions.md 2>/dev/null | head -30
Exit: 0
Stages: 0 0
Output:
    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    `.sdlc/factory.toml` holds the settings that decide how a factory run spends time and money: the
    machine's slots, the reviewers and rounds at full and light depth, which roles run on which model
    at which effort, the light depth's threshold, `max_runs`, and the autopilot's bounds. Each was set
    by hand, once, and is changed only when someone notices something. The factory's own records
    already hold what would show whether a setting is right: each run's cost and time by role, how
    often each reviewer's `CHANGE` lines the arbiter kept or dropped, rounds per change, machine waits
    by cause, red round gates, and mends by cause.

    `/sdlc:setup tune` (561) puts each core config key beside the repo's own figures and proposes
    edits behind one approval, but it never edits `.sdlc/factory.toml`, and `sdlc` can't read the
    factory's settings or most of its records. Nothing does the same for the factory. So a reviewer
    whose findings the arbiter almost always drops keeps running every round, a role on a costly model
    ...
    </persisted-output>

### Call 2

Command:
    sed -n 1,200p spec.md | cut -c1-400; echo ====; head -30 build/round-1.gate.md; echo ====; cat checks.md; echo ===; cat decisions.md | head -30
Exit: 0
Output:
    updated: 2026-12-26
    ---

    # 616 — The factory tunes its own settings from what its runs show · spec

    > Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
    > list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
    > A requirement names a check that runs with no person present; one only a person runs goes in
    > Verification.

    ## Requirements

    R1. `factory.py tune`, run from any checkout, reads the main checkout (`main_checkout()`) and prints one JSON object with the parts `window`, `keys`, `overall`, `max_runs` and `warnings`, a key or an `overall` row a line, as `sdlc.py tune`'

    R2. `keys` holds every key `.sdlc/factory.toml` takes, once each, in a fixed order: the top-level keys of `DEFAULTS` and the keys of its tables, dotted (`light.rounds`, `land.probe`, `park.deadline`, `ui.serve` …); `models.<role>` for each

    R3. `guards_review` is true exactly for the keys in `LIGHTENS_REVIEW` (Design, *Which keys can lighten a review*): `reviewers`, `rounds`, `light.reviewers`, `light.rounds`, every `models.*` and `effort.*`, `patch.review_lines`, `land.auto`,

    ...
    </persisted-output>

### Call 3

Command:
    head -c 1500 build/round-1.gate.md; echo ====; cat checks.md | cut -c1-600; echo ===; grep -n '^R[0-9]*\.' spec.md | cut -c1-260; git -C ../.. status --short | head -20; ls ../../plugins/factory/scripts
Exit: 1
Output:
    78:R21. `./check.sh` passes.
     M function-heat.py
     M ../AGENTS.md
     M ../docs/CONTRIBUTING.md
     M ../docs/FEATURES.md
     M ../docs/PROCESS.md
     M ../plugins/factory/MACHINE.md
     M ../plugins/factory/README.md
     M ../plugins/factory/scripts/factory.py
     M ../scripts/retro.py
     M ../scripts/run_records.py
     M ../tests/test_modules.py
     M ../tests/test_retro.py
     M ../tests/test_skills.py
     M ../tests/test_windows.py
    ?? work/616-factory-tunes-its-settings/
    ?? ../plugins/factory/scripts/tuning.py
    ?? ../plugins/factory/skills/tune/
    ?? ../tests/test_factory_tune.py
    ls: ../../plugins/factory/scripts: No such file or directory

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/616-factory-tunes-its-settings && uv run --quiet --script plugins/factory/scripts/factory.py tune > /tmp/tune616.json 2>/tmp/tune616.err; echo exit $?; head -c 500 /tmp/tune616.err; python3 -c "
    import json;d=json.load(open('/tmp/tune616.json'));print(list(d));print(d['window']);ks=d['keys'];print(len(ks));print([k.get('key') for k in ks][:60]);print(d['overall'][:3] if isinstance(d['overall'],list) else d['overall']);print(d['max_runs']);print(d['warnings'])"; git status --short | head -30 | wc -l; sed -n 44,46p .sdlc/work/616-factory-tunes-its-settings/spec.md | cut -c1-900
Exit: 0
Stages: 0 0
Output:
    exit 0
    ['window', 'keys', 'overall', 'max_runs', 'warnings']
    {'changes': 30, 'of': 30, 'factory': 29, 'by_hand': 1, 'first': '600-remote-fallback-says-why', 'last': '604-marshal-adds-ready-changes'}
    72
    ['reviewers', 'rounds', 'light.reviewers', 'light.rounds', 'models.spec-writer', 'models.builder', 'models.code', 'models.security', 'models.test', 'models.behaviour', 'models.ui', 'models.ux', 'models.docs', 'models.arbiter', 'models.appro
    [{'figure': 'red round gates per build', 'value': {'red': 0, 'builds': 35, 'rate': 0.0}, 'n': 29, 'of': 'changes'}, {'figure': 'mends by cause and by role', 'value': {'mends': 13, 'causes': {'part-run': 12, 'red-run': 3}, 'roles': {'builder
    35
    []
          18
    R14. `factory.py tune --commit [--check] [--approved <key>]` runs, through `_sdlc(…, pinned=True)` from the main checkout, the `sdlc.py` of the factory's own version: `setup-commit [--check] [--approved <key>] .sdlc/factory.toml`. No other

    R15. `plugins/factory/skills/tune/SKILL.md` is a writing skill under the plugin's invariants:

### Call 5

Command:
    git status --short | wc -l; SDLC_FACTORY_AGENT_SESSION=1 uv run --quiet --script plugins/factory/scripts/factory.py tune --commit; echo exit $?; uv run --quiet --script plugins/factory/scripts/factory.py tune --commit --check | head -c 600; echo exit $?; python3 -c "
    import json;d=json.load(open('/tmp/tune616.json'))
    for k in d['keys']:
      if k['key'] in('reviewers','models.builder','light.rounds'): print(json.dumps(k)[:700])"
    grep -n '^## ' .sdlc/work/616-factory-tunes-its-settings/checks.md
Exit: 0
Output:
          18
    {
      "refusals": [
        "tune --commit is the person's write, never an agent's: SDLC_FACTORY_AGENT_SESSION is set"
      ]
    }
    exit 1
    {
      "refusals": [
        "tune --commit is the person's write, never an agent's: SDLC_FACTORY_AGENT_SESSION is set"
      ]
    }
    exit 0
    {"key": "reviewers", "value": ["code", "security", "test", "behaviour"], "default": ["code", "security", "test", "behaviour"], "set": false, "guards_review": true, "figures": [{"figure": "code: CHANGE lines asked for, dropped and kept", "va
    {"key": "light.rounds", "value": 2, "default": 2, "set": false, "guards_review": true, "figures": [{"figure": "review rounds per change", "value": {"median": 1, "p85": 1}, "n": 11, "of": "changes"}, {"figure": "changes that reached the roun
    {"key": "models.builder", "value": "opus", "default": "opus", "set": false, "guards_review": true, "figures": [{"figure": "spend per change on opus", "value": {"usd": {"median": 3.72, "p85": 14.08}, "minutes": {"median": 45.52, "p85": 98.33
    12:## The tune skill holds its rules
    21:## The docs name the factory's tune

### Call 6

Command:
    python3 - <<'E'
    import re
    t=open('.sdlc/work/616-factory-tunes-its-settings/checks.md').read()
    for b in re.findall(r"```sh\n(.*?)```",t,re.S):
        phr=re.findall(r"grep -qF '((?:[^']|'\"'\"')*)'",b)
        fw=re.findall(r"for w in (.*?); do",b)
        print(len(b),len(phr),fw[:1] and fw[0][:80])
    E
    ls plugins/factory/skills/tune; tail -c 600 .sdlc/work/616-factory-tunes-its-settings/checks.md
Exit: 0
Output:
    956 0 'Each proposal cites its figure and `n`' 'Nothing is proposed from a `few` row,
    987 7 []
    pr.md
    SKILL.md
    up-commit`' && printf '%s' "$a" | grep -qF '`machine_pool.py`, `tuning.py` and `run_state.py` are each loaded by path' && printf '%s' "$r" | grep -qF '### Tuning the settings' && printf '%s' "$r" | sed -n 's/.*### Tuning the settings\(.*\)#
    ```

### Call 7

Command:
    python3 - <<'E'
    import re,shlex
    t=open('.sdlc/work/616-factory-tunes-its-settings/checks.md').read()
    bs=re.findall(r"```sh\n(.*?)```",t,re.S)
    s=re.sub(r'\s+',' ',open('plugins/factory/skills/tune/SKILL.md').read());p=re.sub(r'\s+',' ',open('plugins/factory/skills/tune/pr.md').read())
    words=re.findall(r"'((?:[^']|'\"'\"')*)'",bs[0].split('for w in')[1].split('; do')[0])
    print(bs[0].split('; do')[1][:250])
    for w in words: print(w in s, w in p, w[:50])
    a=re.sub(r'\s+',' ',open('AGENTS.md').read());r=re.sub(r'\s+',' ',open('plugins/factory/README.md').read());m=re.sub(r'\s+',' ',open('plugins/factory/MACHINE.md').read())
    for needle,txt in [("`instruct`, `spike` and `tune`) have exactly one heading containing `WAIT`",a),("but for `tune --commit`, which commits `.sdlc/factory.toml` alone through `sdlc`'s own `setup-commit`",a),("`machine_pool.py`, `tuning.py` and `run_state.py` are each loaded by path",a),("### Tuning the settings",r),("`/sdlc-factory:tune` puts `[machine] slots`",m)]: print(needle in txt)
    x=re.search(r'### Tuning the settings(.*)## Autopilot',r)
    print(bool(x) and all(k in x.group(1) for k in ['`/sdlc-factory:tune`','`factory.py tune`','--commit`']))
    E
Exit: 0
Output:
     printf '%s' "$t" | grep -qF -- "$w" || { echo "SKILL.md lacks: $w"; exit 1; }
    True False Each proposal cites its figure and `n`
    True False Nothing is proposed from a `few` row, or from a ke
    True False starts `lightens review:`
    True False each proposal that lightens a review starting `lig
    True False An edit to `.sdlc/factory.toml`
    True False printed as a `/sdlc:idea …` line the person types
    True False printed as a `/sdlc:bug …` line naming nothing abo
    True False With no edit to propose, print any seed and bug li
    True False as `pr.md` says
    True
    True
    True
    True
    True
    True

