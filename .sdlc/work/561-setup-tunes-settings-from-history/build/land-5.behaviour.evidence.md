# Evidence: reviews/land-5/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cb96bb12-4ae7-4b6d-9e57-5e7a319a3963
Task: land-review

### Call 1

Command:
    ls .sdlc/work/561-*/ .sdlc/work/561-*/build && git diff --stat 05ff55fab3e91037ab71ae3dd547057b39fa43ea...HEAD | tail -30 && cat .sdlc/work/561-*/build/land-5.md | head -60
Exit: 0
Output:
     tests/test_skills.py                               |    9 +-
     tests/test_tune.py                                 |  604 ++++
     102 files changed, 8447 insertions(+), 64 deletions(-)
    I resolved `AGENTS.md`, the only conflicted file, and the two agents_md tests in `tests/test_feature_map.py` pass.

    **What I kept from each side**
    - **Main, with 582 stacked on it:** I kept main's version of the "Updates" paragraph in full. It is the condensed text that names `REGISTER_CACHE` and the five writes. 582's diff doesn't touch `AGENTS.md`, so nothing of 582's was involved.
    - **561:** Its only real change to this paragraph was the added `/sdlc:setup tune` reads `sdlc.py tune` (`retro.tune()`) sentence. I appended that sentence to main's paragraph, before `REFERENCE.md, *After an update*.`
    - **What 561 changed that I dropped:** Its other lines in that block only reflowed the old long text, which main had rewritten. I dropped them.

    **Where it falls short:** Nothing from either spec was left out.

    **Noticed and left alone:** Line 12 of `AGENTS.md` is 103 columns. It isn't in the Architecture section. Neither change touched it, and the 100-column test passes.

    ## Evidence

    ```
    $ ! git grep -nE '^(<<<<<<<|>>>>>>>)' -- AGENTS.md
    $ uv run --group dev pytest -q tests/test_feature_map.py -k agents_md
    ```

### Call 2

Command:
    cat .sdlc/work/561-*/intent.md; cat .sdlc/work/561-*/checks.md
Exit: 0
Output:
    R18: the order is prose in the skill, which only an edit of it changes. `tests/test_tune.py` proves
    why it matters.

    ```sh
    tr -s '[:space:]' ' ' < skills/setup/tune.md | grep -qF 'Seeds first, while nothing else is uncommitted' &&
    sed -n '/^## Step 5/,/^## Step 6/p' skills/setup/SKILL.md | tr -s '[:space:]' ' ' |
      grep -qF 'they are committed before the config is written'
    ```

    ## The docs name tune

    R19: each doc's passage goes only when someone removes it.

    ```sh
    grep -qF 'sdlc.py tune' docs/REFERENCE.md && grep -qF '/sdlc:setup tune' docs/REFERENCE.md &&
    grep -qF -- '- **`tune`**' docs/FEATURES.md &&
    grep -F 'setup["/sdlc:setup' docs/PROCESS.md | grep -qF 'tune, next-entry, inbox-commit' &&
    grep -qF '/sdlc:setup tune' README.md && grep -qF '`tune.md`' docs/CONTRIBUTING.md &&
    grep -qF '/sdlc:setup tune' AGENTS.md
    ```

### Call 3

Command:
    cat .sdlc/work/561-*/build/land-5.gate.md 2>/dev/null | head; ls .sdlc/work/561-*/build | grep land-5; uv run --quiet --script scripts/sdlc.py tune 2>&1 | head -50; echo EXIT $?; uv run --group dev pytest -q tests/test_tune.py -n 2 2>&1 | tail -4
Exit: 0
Output:
    {"key": "release.after_bump", "value": "uv lock", "default": null, "set": true, "guards_review": false, "figures": []},
    {"key": "release.prepare", "value": null, "default": null, "set": false, "guards_review": false, "figures": []},
    {"key": "release.remote", "value": "origin", "default": "origin", "set": false, "guards_review": false, "figures": []},
    {"key": "release.publish", "value": null, "default": null, "set": false, "guards_review": false, "figures": []},
    {"key": "release.deprecations", "value": ".sdlc/deprecations.toml", "default": ".sdlc/deprecations.toml", "set": false, "guards_review": false, "figures": []},
    {"key": "release.due_after_changes", "value": 5, "default": 5, "set": false, "guards_review": false, "figures": []},
    {"key": "release.due_after_days", "value": 14, "default": 14, "set": false, "guards_review": false, "figures": []},
    {"key": "release.unit", "value": [], "default": [], "set": false, "guards_review": false, "figures": []},
    {"key": "retro.after_releases", "value": 2, "default": 2, "set": false, "guards_review": false, "figures": []},
    {"key": "retro.evidence", "value": ["uv run --quiet --script .sdlc/evidence.py"], "default": [], "set": true, "guards_review": false, "figures": [{"figure": "what it printed", "value": null, "n": 0, "unmeasured": "a retrospective runs it, a
    {"key": "retro.indicators", "value": ["uv run --quiet --script .sdlc/function-heat.py", "uv run --quiet --script .sdlc/comment-health.py"], "default": [], "set": true, "guards_review": false, "figures": [{"figure": "the last retrospective's
    {"key": "retro.test_times", "value": ["f=$(mktemp); uv run --group dev pytest -q -n auto --dist worksteal --junitxml=\"$f\" >/dev/null 2>&1; cat \"$f\"; rm -f \"$f\""], "default": [], "set": true, "guards_review": false, "figures": [{"figur
    {"key": "retro.test_paths", "value": ["tests/"], "default": [], "set": true, "guards_review": false, "figures": []},
    {"key": "retro.doc_paths", "value": [], "default": [], "set": false, "guards_review": false, "figures": []},
    {"key": "metrics.transcripts", "value": true, "default": true, "set": false, "guards_review": false, "figures": []},
    EXIT 0
    bringing up nodes...

    .............                                                            [100%]
    13 passed in 4.54s

### Call 4

Command:
    f=$(tr -s '[:space:]' ' ' < skills/setup/tune.md); for s in 'changes done faster, without weakening review' 'A config edit that works on its own' "A seed for a change to this repo's code" 'any config key that needs that code' 'A gap in the plugin itself' '/sdlc:bug' "A key naming a command the base branch doesn't have yet goes only in the seed for that code" "never in this run's config edits" 'starts `lightens review:` and says what is no longer checked' "here and in the question's preview" 'With nothing worth changing, say so and stop' 'ask nothing and write nothing' 'Seeds first, while nothing else is uncommitted'; do printf '%s' "$f" | grep -qF -- "$s" && echo ok || echo MISSING "$s"; done; sed -n '/^## Step 5/,/^## Step 6/p' skills/setup/SKILL.md | tr -s '[:space:]' ' ' | grep -qF 'they are committed before the config is written' && echo ok5; grep -qF 'sdlc.py tune' docs/REFERENCE.md && grep -qF '/sdlc:setup tune' docs/REFERENCE.md && grep -qF -- '- **`tune`**' docs/FEATURES.md && grep -F 'setup["/sdlc:setup' docs/PROCESS.md | grep -qF 'tune, next-entry, inbox-commit' && grep -qF '/sdlc:setup tune' README.md && grep -qF '`tune.md`' docs/CONTRIBUTING.md && grep -qF '/sdlc:setup tune' AGENTS.md && echo ok19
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
    ok
    ok
    ok
    ok
    ok5
    ok19

