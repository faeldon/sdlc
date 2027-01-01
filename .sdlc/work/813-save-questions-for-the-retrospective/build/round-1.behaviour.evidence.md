# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e29b0985-866f-459e-8a60-436dd667e363
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/813-save-questions-for-the-retrospective/.sdlc/work/813-save-questions-for-the-retrospective && ls; cat intent.md; cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; cat decisions.md 2>/dev/null | head -30; git diff --stat 7326be7ee3334a7ecf4f4ba4e75825d5a940e354 HEAD
Exit: 0
Output:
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
    - A question that fails, is refused or takes too long says why in its place. The retrospective
      carries on.
    ...
    </persisted-output>

### Call 2

Command:
    sed -n 30,200p intent.md | head -40; echo ======SPEC; cat spec.md | head -150; echo =====CHECKS; cat checks.md; echo ====; head -20 build/round-1.gate.md; git diff --stat 7326be7ee3334a7ecf4f4ba4e75825d5a940e354 HEAD | tail -20
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 45f5dfc26e00b4e134d8706be56d4266201c4ebb
    Untracked: 4
    Changed: ae92f1c6b40b813eac1d99a8dd9a493183e3e46d6466626678a50288558320f3
    Weighed: round_check 495.0s here, round_remote 63.3s overhead, so remote
    Remote: round_remote
    Build: 8d729435625d51aa
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 399.3
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/813-save-questions-for-the-retrospective && git status --short | head; ls questions .sdlc/questions; (uv run --quiet --script scripts/sdlc.py retro 2>&1 | python3 -c "
    import sys,json
    t=sys.stdin.read()
    try:
      d=json.loads(t)
      print(d.keys()); print(json.dumps(d.get('questions'),indent=1)[:3500]); print(d.get('problems'))
    except Exception as e: print('ERR',e,t[:1500])
    ")
Exit: 0
Output:
       [
        "intent",
        3,
        2,
        30,
        0
       ],
       [
        "ship",
        3,
        3,
        2,
        0
       ]
      ],
      "more": 0,
      "why": null
     }
    ]
    []

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/813-save-questions-for-the-retrospective && head -3 questions/bugs-past-review.sql; grep -oiE ' AS [a-z_]+' questions/bugs-past-review.sql; head -1 .sdlc/questions/code-review-trial.sql; grep -rIl --exclude-dir=.sdlc --exclude-dir=.git --exclude-dir=.venv --exclude-dir=__pycache__ -e code-review-trial . ; grep -n 'questions' skills/retro/SKILL.md | head; grep -n 'Your own questions' docs/REFERENCE.md; grep -n 'saved questions read' docs/REFERENCE.md; grep -n 'questions/' docs/CONTRIBUTING.md | head
Exit: 0
Stages: 0 0
Output:
     AS fixed
     AS traced
     AS reviewed
     AS left_unfixed
     AS traced
     AS on_file
     AS left_one
    -- How the /code-review trial is going: each change in the window with a /code-review session, its sessions and the dollars they cost, beside the code reviewer's dollars on the same change
    24:asks the slower questions: is the process spending effort where a script would do, is the
    68:  `rework_questions`: lines an earlier change in the window wrote that a later one replaced,
    69:  found by blame with no declared link (`files`, `lines`): questions for this retrospective, an
    210:- `questions`: each saved question answered on this repo's change records, the plugin's and the
    211:  repo's own `.sdlc/questions/*.sql`, in name order: its `name`, `asks` (what it answers),
    231:  - `extra`, the stops beyond approvals and questions, across the window, by kind: `after_gate`
    306:   impacts per release. Ask about each of `rework_questions` that holds more than a line or two:
    544:Ask it with `AskUserQuestion`: both questions in one `AskUserQuestion` call, the approval first and
    3798:### Your own questions: `.sdlc/questions/`
    3741:deleting it loses nothing. `/sdlc:retro`'s failure figures and its saved questions read the same
    52:| `questions/` | at once: read in place at each retrospective | nothing |
    593:| `questions/` | the saved questions the plugin ships, one `<name>.sql` each: a `-- ` line saying what it answers, then one query on the change records, which `sdlc.py retro` runs and the report shows under `## Questions`; read in place

### Call 5

Command:
    grep -qzE -- '-[[:space:]]+`questions`:[[:space:]]+each[[:space:]]+saved[[:space:]]+question' skills/retro/SKILL.md && echo c3a; grep -qF '`.sdlc/questions/*.sql`' skills/retro/SKILL.md && echo c3b; grep -qzE '###[[:space:]]+Your[[:space:]]+own[[:space:]]+questions:[[:space:]]+`\.sdlc/questions/`' docs/REFERENCE.md && echo c4a; grep -qzE 'failure[[:space:]]+figures[[:space:]]+and[[:space:]]+its[[:space:]]+saved[[:space:]]+questions[[:space:]]+read' docs/REFERENCE.md && echo c4b; grep -qzE '\|[[:space:]]+`questions/`[[:space:]]+\|[[:space:]]+the[[:space:]]+saved[[:space:]]+questions[[:space:]]+the[[:space:]]+plugin[[:space:]]+ships' docs/CONTRIBUTING.md && echo c4c;grep -qzE '\|[[:space:]]+`questions/`[[:space:]]+\|[[:space:]]+at[[:space:]]+once:[[:space:]]+read[[:space:]]+in[[:space:]]+place' docs/CONTRIBUTING.md && echo c4d
    # repo question via a scratch clone of HEAD plus the file committed
    d=$(mktemp -d) && git archive HEAD | tar -x -C "$d" && ls $d/.sdlc/questions 2>&1 | head -3; git ls-files .sdlc/questions; cat .sdlc/questions/code-review-trial.sql
Exit: 0
Output:
    c3a
    c3b
    c4a
    c4b
    c4c
    c4d
    ls: <tmp>/tmp.srwYIMaBVB/.sdlc/questions: No such file or directory
    -- How the /code-review trial is going: each change in the window with a /code-review session, its sessions and the dollars they cost, beside the code reviewer's dollars on the same change
    SELECT
      change,
      SUM(role = 'code-review') AS trial_sessions,
      ROUND(SUM(CASE WHEN role = 'code-review' THEN usd END), 2) AS trial_usd,
      ROUND(SUM(CASE WHEN role = 'code' THEN usd END), 2) AS code_reviewer_usd
    FROM session
    WHERE change IN (SELECT value FROM json_each(:window))
    GROUP BY change
    HAVING SUM(role = 'code-review') > 0
    ORDER BY change

