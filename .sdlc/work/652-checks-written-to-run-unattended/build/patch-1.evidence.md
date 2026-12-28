# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 31880fa5-c992-45f9-a2b6-8eb56e3ccd82
Task: patch

### Call 1

Command:
    cat .sdlc/work/652-checks-written-to-run-unattended/build/land-1.gate.md | grep -vE "remote-gate-time" | tail -60; ls .sdlc/work/652-checks-written-to-run-unattended/build/
Exit: 0
Output:
        tests/test_skills.py:1903: AssertionError
        =========================== short test summary info ============================
        FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets - AssertionError: sdlc-factory:build's SKILL.md is 31716 bytes, past its 31700
        assert 31716 <= 31700
        1 failed in 13.76s
        ##[error]Process completed with exit code 1.
        The remote gate's failures:
        FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets - AssertionError: sdlc-factory:build's SKILL.md is 31716 bytes, past its 31700
        Remote gate red (red at gate (4): pytest): run 52220592756
        check.sh --failed: running pytest alone, on the 1 test id attempt 1 of the red gate names
    land-1.gate.md
    land-accept.md
    patch-1.ask.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md

### Call 2

Command:
    wc -c plugins/factory/skills/build/SKILL.md; grep -n "fix\`\*\*" -A2 plugins/factory/skills/build/SKILL.md; cat .sdlc/work/652-checks-written-to-run-unattended/build/patch-1.ask.md | head -30
Exit: 0
Stages: 0 0
Output:
       31716 plugins/factory/skills/build/SKILL.md
    365:   - **`fix`**: a red gate, or checks off the read-only list; the builder is sent its record
    366-     or the off-list checks.
    367-
    OPENED-BY: train 2026-12-28T03:54:35Z
    CAUSE: gate
    GATE: 652-checks-written-to-run-unattended/build/land-1.gate.md attempt 1
    TERMS: irreversible: templates/checks.md
    BASE-TREE: be421c18e6a169d466dcc1ac160f9e7bc0fa91fb

### Call 3

Command:
    wc -c plugins/factory/skills/build/SKILL.md; awk 'length($0)>100{print FILENAME": "FNR": "length($0)}' plugins/factory/skills/build/SKILL.md | head; uv run --group dev pytest -q tests/test_skills.py 2>&1 | tail -1; uv run --quiet --script scripts/sdlc.py accept 652 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], [(c['name'], c['passed']) for c in d['checks']])"
Exit: 0
Stages: 0 0
Output:
       31696 plugins/factory/skills/build/SKILL.md
    plugins/factory/skills/build/SKILL.md: 3: 1175
    plugins/factory/skills/build/SKILL.md: 4: 270
    plugins/factory/skills/build/SKILL.md: 199: 118
    plugins/factory/skills/build/SKILL.md: 262: 169
    plugins/factory/skills/build/SKILL.md: 263: 114
    plugins/factory/skills/build/SKILL.md: 273: 101
    plugins/factory/skills/build/SKILL.md: 288: 104
    plugins/factory/skills/build/SKILL.md: 345: 107
    plugins/factory/skills/build/SKILL.md: 365: 101
    plugins/factory/skills/build/SKILL.md: 382: 114
    709 passed in 15.54s
    True [('The builder is told its checks must pass the read-only list', True), ('The docs name the off-list tell and no tr shape', True)]

