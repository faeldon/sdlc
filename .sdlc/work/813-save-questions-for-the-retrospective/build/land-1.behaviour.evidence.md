# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 354a6fe5-ecc6-429f-83c1-5a08817ad9e2
Task: land-review

### Call 1

Command:
    ls .sdlc/work/813-save-questions-for-the-retrospective/ && cat .sdlc/work/813-save-questions-for-the-retrospective/intent.md && cat .sdlc/work/813-save-questions-for-the-retrospective/spec.md 2>/dev/null; cat .sdlc/work/813-save-questions-for-the-retrospective/checks.md 2>/dev/null; git diff --stat 85bb37a624cdc4ea2366d1622b7ce67492e80268...HEAD
Exit: 0
Output:
    retrospective's report.

    So a repo with a question of its own has two ways to have it answered at each retrospective, and
    both are heavy. It can write a script and name it in `retro.indicators`, which has to dig the
    numbers out of git again. Or, in this repo, it becomes plugin code that every host then carries.
    How the code reviewer's trial is going is one such question: each run and its cost are already in
    the records' `session` table.

    The person asked for it this way: "we can provide hooks for customization in questions that we need
    for our own retrospectives, but primarily, we want the host to take advantage of this database as
    well for their own retrospective."

    ## Outcome

    - A repo commits a question once, as a name, a line saying what it answers, and one query. Every
      `/sdlc:retro` after that runs it and gives the answer, and the committed report shows it.
    - A repo that writes none still gets a few questions from the plugin that suit any repo, built by
      hand or by the factory. It can change any of them or turn it off.
    ...
    </persisted-output>

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/813-save-questions-for-the-retrospective/.sdlc/work/813-save-questions-for-the-retrospective/ && sed -n 30,80p intent.md; cat spec.md | head -120; cat checks.md; ls build; tail -30 build/round-*.gate.md | tail -40
Exit: 0
Stages: 0 0
Output:
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: hooks (1), skills (9)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/813-save-questions-for-the-retrospective/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/813-save-questions-for-the-retrospective && head -20 .sdlc/work/813-save-questions-for-the-retrospective/build/land-1.gate.md; ls questions .sdlc/questions; git status --short | head; uv run --quiet --script scripts/sdlc.py retro 2>&1 | python3 -c "
    import sys,json
    t=sys.stdin.read()
    try:
      d=json.loads(t)
      for q in d['questions']: print(q['name'],q['source'],q['state'],q['columns'],q['rows'][:2],q['more'],q['why'])
      print(d.get('problems'))
    except Exception as e: print(e,t[:1500])
    "
Exit: 0
Stages: 0 0
Output:
          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
    .sdlc/questions:
    code-review-trial.sql

    questions:
    bugs-past-review.sql
    stops-by-stage.sql
     M .sdlc/work/813-save-questions-for-the-retrospective/build/land-accept.md
     M .sdlc/work/813-save-questions-for-the-retrospective/runs/land-step.md
     M .sdlc/work/813-save-questions-for-the-retrospective/runs/machine-use.jsonl
     M .sdlc/work/813-save-questions-for-the-retrospective/runs/reviewer-behaviour.sessions
     M .sdlc/work/813-save-questions-for-the-retrospective/runs/session-start.jsonl
    ?? .sdlc/work/813-save-questions-for-the-retrospective/build/land-1.gate.md
    ?? .sdlc/work/813-save-questions-for-the-retrospective/runs/land-times.jsonl
    bugs-past-review plugin ok ['severity', 'fixed', 'traced', 'reviewed', 'left_unfixed'] [] 0 None
    stops-by-stage plugin ok ['stage', 'measured', 'stops', 'response_minutes', 'away_minutes'] [['intent', 3, 2, 30, 0], ['ship', 3, 3, 2, 0]] 0 None
    []

### Call 4

Command:
    grep -rIl --exclude-dir=.sdlc --exclude-dir=.git --exclude-dir=.venv --exclude-dir=__pycache__ -e code-review-trial . | head; head -1 questions/bugs-past-review.sql; grep -c 'Your own questions' docs/REFERENCE.md; grep -c 'saved question' skills/retro/SKILL.md; head -1 .sdlc/questions/code-review-trial.sql
Exit: 0
Output:
    -- Per severity, the bugs the window's changes fixed: how many trace to a closed change, how many of those had that change's review on file, and how many of those reviews left a finding unfixed
    1
    1
    -- How the /code-review trial is going: each change in the window with a /code-review session, its sessions and the dollars they cost, beside the code reviewer's dollars on the same change

