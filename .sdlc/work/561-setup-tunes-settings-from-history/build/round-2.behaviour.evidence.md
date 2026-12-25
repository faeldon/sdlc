# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ea4fdccf-ce58-4ddc-a1b0-4a160f9309c5
Task: review

### Call 1

Command:
    sed -n 35,75p skills/setup/tune.md && cat .sdlc/work/561-*/checks.md | head -60 && ls .sdlc/work/561-*/build/
Exit: 0
Output:
    flat=$(tr -s '[:space:]' ' ' < skills/setup/tune.md)
    printf '%s' "$flat" | grep -qF 'With nothing worth changing, say so and stop' &&
    printf '%s' "$flat" | grep -qF 'ask nothing and write nothing'
    ```

    ## Seeds are filed before the config is written

    R18: the order is prose in the skill, which only an edit of it changes. `tests/test_tune.py` proves
    why it matters.

    ```sh
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

### Call 2

Command:
    flat=$(tr -s '[:space:]' ' ' < skills/setup/tune.md); for s in 'changes done faster, without weakening review' 'A config edit that works on its own' "A seed for a change to this repo's code" 'any config key that needs that code' 'A gap in the plugin itself' '/sdlc:bug' "A key naming a command the base branch doesn't have yet goes only in the seed for that code" "never in this run's config edits" 'starts `lightens review:` and says what is no longer checked' "here and in the question's preview" 'With nothing worth changing, say so and stop' 'ask nothing and write nothing'; do printf '%s' "$flat" | grep -qF -- "$s" && echo ok || echo MISSING "$s"; done; sed -n '/## Seeds are filed/,$p' .sdlc/work/561-*/checks.md; tail -5 .sdlc/work/561-*/build/round-2.gate.md; git status --short | head
Exit: 0
Output:
    grep -qF -- '- **`tune`**' docs/FEATURES.md &&
    grep -F 'setup["/sdlc:setup' docs/PROCESS.md | grep -qF 'tune, next-entry, inbox-commit' &&
    grep -qF '/sdlc:setup tune' README.md && grep -qF '`tune.md`' docs/CONTRIBUTING.md &&
    grep -qF '/sdlc:setup tune' AGENTS.md
    ```
        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
     M .claude/settings.json
     M AGENTS.md
     M README.md
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M evals/fixtures/product/change/.claude/settings.json
     M evals/fixtures/set-up/change/.claude/settings.json
     M scripts/retro.py

### Call 3

Command:
    tr -s '[:space:]' ' ' < skills/setup/tune.md | grep -qF 'Seeds first, while nothing else is uncommitted' && echo a; sed -n '/^## Step 5/,/^## Step 6/p' skills/setup/SKILL.md | tr -s '[:space:]' ' ' | grep -qF 'they are committed before the config is written' && echo b; grep -qF 'sdlc.py tune' docs/REFERENCE.md && grep -qF '/sdlc:setup tune' docs/REFERENCE.md && grep -qF -- '- **`tune`**' docs/FEATURES.md && grep -F 'setup["/sdlc:setup' docs/PROCESS.md | grep -qF 'tune, next-entry, inbox-commit' && grep -qF '/sdlc:setup tune' README.md && grep -qF '`tune.md`' docs/CONTRIBUTING.md && grep -qF '/sdlc:setup tune' AGENTS.md && echo c; uv run --quiet --script scripts/sdlc.py tune 2>&1 | head -5; head -5 .sdlc/work/561-*/build/round-2.gate.md
Exit: 0
Output:
    a
    b
    c
    {"window": {"changes": 30, "of": 30, "factory": 29, "by_hand": 1, "first": "532-pr-landing-hardening", "last": "565-remote-round-gate"},
    "keys": [
    {"key": "commands.check", "value": "./check.sh", "default": null, "set": true, "guards_review": true, "figures": [{"figure": "round gate, seconds", "value": {"median": 448.2, "p85": 614.8}, "n": 55, "of": "attempts"}, {"figure": "round gate
    {"key": "commands.round_check", "value": "./check.sh --round --remote", "default": null, "set": true, "guards_review": true, "figures": [{"figure": "round check, seconds", "value": {"median": 448.2, "p85": 614.8}, "n": 55, "of": "attempts"}
    {"key": "commands.land_rest", "value": null, "default": null, "set": false, "guards_review": true, "figures": [{"figure": "landings by how they were gated", "value": {"full": 19, "reused": 0, "rest": 1, "train": 8, "none": 0, "unknown": 0},
    GATE: PASS

    ## Attempt 1

    Verdict: PASS

