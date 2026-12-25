# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e4ce853e-2418-4c90-b6a0-7d1d8f6fcb2a
Task: review

### Call 1

Command:
    cd .sdlc/work/561-setup-tunes-settings-from-history && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -150; cat checks.md; cat build/round-1.gate.md | head -30; git log --oneline -5; git diff --stat $(git merge-base HEAD main)..HEAD | tail -20
Exit: 0
Output:
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
    ccb47a13 File 2026-12-24-27, 2026-12-24-28, 2026-12-24-29, 2026-12-24-30
    55ddb6e0 Close 556-task-box-closing-reference
    066cc788 A closing keyword before a task-list box still has its reference quoted
    e8f036b6 File 2026-12-24-25
    2b2d95cb Retire 2026-12-23-2

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/561-setup-tunes-settings-from-history && git status --short | head -20; ls skills/setup; before=$(git status --short | md5); uv run --quiet --script scripts/sdlc.py tune > /tmp/tune561.json; echo exit $?; after=$(git status --short | md5); [ "$before" = "$after" ] && echo same; python3 -c "
    import json;d=json.load(open('/tmp/tune561.json'));print(list(d));print(d['window']);
    k={x['key'] if 'key' in x else x.get('name'):x for x in d['keys']};print(len(k))
    for n,x in k.items():
      if n.startswith('commands'): print(n, json.dumps(x)[:700])
    "
Exit: 0
Output:
    drafts.md
    SKILL.md
    tune.md
    exit 0
    same
    ['window', 'keys', 'overall']
    {'changes': 30, 'of': 30, 'factory': 29, 'by_hand': 1, 'first': '522-handover-is-a-close-key', 'last': '557-release-leftover-kept-through-a-kill'}
    56
    commands.check {"key": "commands.check", "value": "./check.sh", "default": null, "set": true, "guards_review": true, "figures": [{"figure": "round gate, seconds", "value": {"median": 423.0, "p85": 535.1}, "n": 54, "of": "attempts"}, {"figur
    commands.round_check {"key": "commands.round_check", "value": "./check.sh --round", "default": null, "set": true, "guards_review": true, "figures": [{"figure": "round check, seconds", "value": {"median": 423.0, "p85": 535.1}, "n": 54, "of":
    commands.land_rest {"key": "commands.land_rest", "value": "./check.sh --rest", "default": null, "set": true, "guards_review": true, "figures": [{"figure": "landings by how they were gated", "value": {"full": 20, "reused": 0, "rest": 1, "tra
    commands.build {"key": "commands.build", "value": null, "default": null, "set": false, "guards_review": true, "figures": [{"figure": "slow gate at a landing, cores used against its share", "value": null, "n": 0, "unmeasured": "no factory ch
    commands.build_when {"key": "commands.build_when", "value": null, "default": null, "set": false, "guards_review": true, "figures": [{"figure": "slow gate at a landing, cores used against its share", "value": null, "n": 0, "unmeasured": "no
    commands.scan {"key": "commands.scan", "value": null, "default": null, "set": false, "guards_review": false, "figures": []}
    commands.worktree_setup {"key": "commands.worktree_setup", "value": null, "default": null, "set": false, "guards_review": false, "figures": []}
    commands.close_list {"key": "commands.close_list", "value": null, "default": null, "set": false, "guards_review": false, "figures": []}
    commands.close_cleanup {"key": "commands.close_cleanup", "value": null, "default": null, "set": false, "guards_review": false, "figures": []}
    commands.close_cleanup_runs {"key": "commands.close_cleanup_runs", "value": false, "default": false, "set": false, "guards_review": false, "figures": []}
    commands.land_deploy {"key": "commands.land_deploy", "value": null, "default": null, "set": false, "guards_review": false, "figures": []}
    commands.land_deploy_handover {"key": "commands.land_deploy_handover", "value": [], "default": [], "set": false, "guards_review": false, "figures": []}

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/561-setup-tunes-settings-from-history && for f in $(awk '/^## /{s=$0} 1' /dev/null); do :; done; python3 - <<'E'
    import re,subprocess,os
    t=open('.sdlc/work/561-setup-tunes-settings-from-history/checks.md').read()
    secs=re.split(r'^## ',t,flags=re.M)[1:]
    for s in secs:
        print(s.split('\n')[0])
    E
    flat=$(tr -s '[:space:]' ' ' < skills/setup/tune.md)
    for said in 'changes done faster, without weakening review' 'A config edit that works on its own' "A seed for a change to this repo's code" 'any config key that needs that code' 'A gap in the plugin itself' '/sdlc:bug' "A key naming a command the base branch doesn't have yet goes only in the seed for that code" "never in this run's config edits" 'starts `lightens review:` and says what is no longer checked' "here and in the question's preview" 'With nothing worth changing, say so and stop' 'ask nothing and write nothing' 'Seeds first, while nothing else is uncommitted'; do printf '%s' "$flat" | grep -qF -- "$said" && echo ok || echo "MISSING: $said"; done
    sed -n '/^## Step 5/,/^## Step 6/p' skills/setup/SKILL.md | tr -s '[:space:]' ' ' | grep -qF 'they are committed before the config is written' && echo ok5 || echo MISS5
    grep -qF 'sdlc.py tune' docs/REFERENCE.md && grep -qF '/sdlc:setup tune' docs/REFERENCE.md && echo r1
    grep -qF -- '- **`tune`**' docs/FEATURES.md && echo f
    grep -F 'setup["/sdlc:setup' docs/PROCESS.md | grep -qF 'tune, next-entry, inbox-commit' && echo p
    grep -qF '/sdlc:setup tune' README.md && echo readme; grep -qF '`tune.md`' docs/CONTRIBUTING.md && echo contrib; grep -qF '/sdlc:setup tune' AGENTS.md && echo agents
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
    r1
    f
    p
    readme
    contrib
    agents

### Call 4

Command:
    uv run --group dev pytest -q tests/test_tune.py -n "${SDLC_CPUS:-2}" 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .............                                                            [100%]
    13 passed in 9.53s

## Run 2

Session: 67e80ddc-439b-47fd-938e-dfcb25801a41
Task: mend
Replaced: e3b0c44298fc1c14

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/561-setup-tunes-settings-from-history/.sdlc/work/561-setup-tunes-settings-from-history && ls -R . | head -50 && cat intent.md && cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; cat decisions.md 2>/dev/null | head -30
Exit: 0
Output:
    Build: ed4f087b286821b7
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 615.2
    Waited: 3001.3
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/561-setup-tunes-settings-from-history && grep -n "^- \*\*R\|^R[0-9]\|^## " .sdlc/work/561-*/spec.md | head -60; uv run --quiet --script scripts/sdlc.py tune 2>&1 | head -80
Exit: 0
Output:
    <persisted-output>
    Output too large (34.8KB). Full output saved to: <home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-561-setup-tunes-settings-from-history/67e80ddc-439b-47fd-938e-dfcb25801a41/tool-results/bpy5jj54k.t

    Preview (first 2KB):
    16:## Requirements
    22:R1. `sdlc.py tune` prints JSON whose `keys` lists every key of `CONFIG_KEYS` not in `RETIRED_KEYS`, once each. Each has its resolved `value` (as `load_config()` gives it), its `default`, and `set`, whether the host's file names it. `test
    24:R2. Every figure is one row in one of two shapes. A measured row has `figure`, `value`, `n` above 0, and `of` (`attempts`, `changes`, `landings` or `rows`). An unmeasured row has `figure`, `value` null, `n` 0 and a non-empty `unmeasured`
    26:R3. The first version's figures are those in the Design's table, under the keys it names or under `overall`. `test_tune_s_figures_are_the_retrospective_s` builds a history holding round, round-check and landing gates, machine waits and u
    28:R4. `commands.check` has the hand gate's seconds and slot waits, from each closed change's `build/gate.md` through `run_records.read_gate_attempts()`. `test_tune_reads_the_hand_gate` fails if a hand-built change's attempts are missing, o
    30:R5. Four figures are always unmeasured, each with its reason: the seconds of a builder's own check runs, the seconds of ship's own run of `check`, the seconds of ship's run of `commands.build`, and slot waits per command. `test_what_no_r
    ...
    </persisted-output>

### Call 3

Command:
    sed -n 16,70p .sdlc/work/561-*/spec.md | cut -c1-600; uv run --quiet --script scripts/sdlc.py tune > /tmp/tune561.json 2>/tmp/tune561.err; echo exit $?; wc -c /tmp/tune561.json; head -c 1500 /tmp/tune561.json; cat /tmp/tune561.err | head
Exit: 0
Output:
    R18. After the yes, the seeds are committed first by `inbox-commit`, then the config edits by `setup-commit`: two commits, neither holding the other's paths. `test_seeds_then_config_make_two_commits` runs both commands in that order in a sc

    **The docs**

    R19. `docs/REFERENCE.md` (*After an update*) describes `tune`'s output and `/sdlc:setup tune`. `docs/FEATURES.md` has a `tune` entry, and `docs/PROCESS.md`'s setup node names the new calls. `README.md`, `docs/CONTRIBUTING.md`'s side-file ro

    Nits taken in: none

    ## Design

    **Where it lives.** `tune(home, cfg)` and `cmd_tune(root)` go in `scripts/retro.py`, beside the figures they reuse. `sdlc.py` registers the command, as it does `retro`, and adds it to `HELP_ORDER` and `READ_ONLY`. `tune()` runs under `_memo

    **The window.** The retrospective counts since the last retrospective, which may be a day ago. Settings are structure, as hotspots are, so `tune` reuses `ARCH_LOOKBACK`. It lists closed changes with `closed_changes(read=False)`, then reads
    exit 0
       31768 /tmp/tune561.json
    {"window": {"changes": 30, "of": 30, "factory": 29, "by_hand": 1, "first": "522-handover-is-a-close-key", "last": "557-release-leftover-kept-through-a-kill"},
    "keys": [
    {"key": "commands.check", "value": "./check.sh", "default": null, "set": true, "guards_review": true, "figures": [{"figure": "round gate, seconds", "value": {"median": 423.0, "p85": 535.1}, "n": 54, "of": "attempts"}, {"figure": "round gate
    {"key": "commands.round_check", "value": "./check.sh --round", "default": null, "set": true, "guards_re

### Call 4

Command:
    python3 -I - <<'E'
    import json
    d=json.load(open('/tmp/tune561.json'))
    bad=0;rows=0
    for k in d['keys']:
        for f in k.get('figures',[]):
            rows+=1
            if f['value'] is None:
                ok=f['n']==0 and f.get('unmeasured')
            else: ok=f['n']>0 and f.get('of')
            if not ok: bad+=1;print('BAD',k['key'],f)
    keys=[k['key'] for k in d['keys']]
    print(rows,bad,len(keys),len(set(keys)),list(d))
    for k in d['keys']:
        if k.get('note'):print(k['key'],k['note'])
    print([k['key'] for k in d['keys'] if k['guards_review']])
    E
    git status --short | head; wc -l skills/setup/tune.md; grep -n "tune" skills/setup/SKILL.md | head; uv run --quiet --script scripts/sdlc.py setup-commit --help 2>&1 | head -3
    uv run --group dev pytest tests/test_tune.py -q -n 2 2>&1 | tail -5
Exit: 0
Output:
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M evals/fixtures/product/change/.claude/settings.json
     M evals/fixtures/set-up/change/.claude/settings.json
     M scripts/retro.py
          69 skills/setup/tune.md
    3:description: Set a repo up for the sdlc plugin, or check that it still is, and after a plugin update refresh what the update changed under it — first asks whether it's a lightweight repo or a product, run by one person or a team, tracked
    4:argument-hint: "[product | project — add that doc | tune — fit the settings to the history | reset <doc | template | all>]"
    22:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py tune *)'
    61:**With the argument `tune`**, complete or not, `Read` `${CLAUDE_PLUGIN_ROOT}/skills/setup/tune.md`
    78:labelled as uncommitted edits already there, which the commit carries too. With seeds (`tune`),
    97:With seeds, do `tune.md`'s *After the yes* first: they are committed before the config is written.
    usage: sdlc.py setup-commit [-h] [--check] [paths ...]

    positional arguments:
    bringing up nodes...
    bringing up nodes...

    .............                                                            [100%]
    13 passed in 13.59s

### Call 5

Command:
    cat skills/setup/tune.md; sed -n 55,100p skills/setup/SKILL.md
Exit: 0
Output:
    > `Write these files and edits, then <commit>: <paths>? (yes / change one / leave one out)`

    Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    an option in that order, labelled as written, `header` the skill's name, and each path with its
    edit's diff, and each seed exactly as it will be appended, as the `preview` of each yes option. A
    preview past 40 lines keeps its approving part and ends "… <k> more lines in <path>", or "… <k>
    more lines, shown above" when no file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes
    typed in Other, approves; dismissed, empty, timed out or refused is a no. If the tool is unavailable
    or refused, ask the same text, answers in parentheses, right after what the preview holds, and stop.

    **Write nothing until the human says yes.** "Change one" means redraft that one and ask again;
    "leave one out" means drop it from the list and ask again. Approval is for this list only.

    ## Step 5 — Write and prove it

    With seeds, do `tune.md`'s *After the yes* first: they are committed before the config is written.
    Write each file, `Edit` each existing one exactly as approved: a `refresh` doc is written as its
    approved `proposed` text, and a `factory` entry's `proposed` is `.sdlc/factory.toml`'s new text,
    its key's one line gone. The script deletes a template override being reset, by its file name in

### Call 6

Command:
    grep -n "colon" skills/setup/tune.md | cat -A | cut -c1-200; grep -rn "Theme:" skills/idea/SKILL.md | head -5; git diff HEAD --stat -- skills | tail -3
Exit: 0
Output:
    53:backticks.·No·line·but·Theme:·starts·with·#·or·with·a·word·and·a·colon.>Theme:·<a·word·the·register·already·uses>␊
    skills/idea/SKILL.md:57:- **Its theme**: a word the register's other entries already use in their `Theme:` lines
    skills/idea/SKILL.md:101:each. From the register you read in Step 0, take every `[idea]` and `[bug]` with no `Theme:` line,
    skills/idea/SKILL.md:105:a word the register's `Theme:` lines already hold, nits' included, the one closest to the entry;
    skills/idea/SKILL.md:107:the entries that share it. This touches a `[bug]` only to add its `Theme:`, the one edit of a bug
    skills/idea/SKILL.md:126:Theme: <theme, unless the person dropped it>
     skills/setup/SKILL.md | 78 +++++++++++++++++++++++++--------------------------
     1 file changed, 39 insertions(+), 39 deletions(-)

### Call 7

Command:
    sed -n 112,132p skills/idea/SKILL.md; sed -n 46,57p skills/setup/tune.md
Exit: 0
Output:
    After: <id, only when it follows another seed>
    Theme: <theme, unless the person dropped it>
    Priority: <high or low, only when the person said so>
    Origin: <host, only when the person's account says it was found in another repo>
    Raised <today's date>.
    ```

    The `Origin: host` line says the idea was found using the plugin in another repo, never which
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py next-entry --count <seeds>
    ```

    ```
    ## [<id>] [idea] <what the code would do, in a few words>

    <The figure and its n, the code to write, and the exact config lines that land with it, in
    backticks. No line but Theme: starts with # or with a word and a colon.>Theme: <a word the register already uses>
    Raised <today's date>.
    ```

    Then go to Step 4 in `SKILL.md`.

