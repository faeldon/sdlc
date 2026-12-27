# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9daafa33-a214-413e-bbbe-2513c72f577f
Task: review

### Call 1

Command:
    cd .sdlc/work/603-setup-asks-about-pr-landing && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150; cat build/round-1.gate.md | head -30; cat decisions.md 2>/dev/null | head -30
Exit: 0
Stages: 0 0
Output:
    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 1ef4264b6f8d8338995ade40726be4926ec7b59a
    Changed: 7e60cfdd59bb61eb511a4e95c2eb303bdabe848010edb5fd68209df962e0e538
    Build: 77333c7b5852fe0d
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 474.8s, ended 2026-12-26T23:00:13Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    # Decisions

    - [ ] D1 (builder round 1, finding): Read live on this repo, `pr-check --setup` got every fact with no `why` (`requires_pr` false, `protected` false, `organisation` true), so the field names and error messages the fake copies match GitHub.

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/603-setup-asks-about-pr-landing && cat .sdlc/work/603-setup-asks-about-pr-landing/checks.md; git status --short | head; git diff --stat $(git merge-base HEAD origin/main 2>/dev/null || echo HEAD~1) | tail -20
Exit: 0
Output:
     M scripts/trackers/github.py
     M skills/setup/SKILL.md
     M skills/setup/drafts.md
     AGENTS.md                     |   4 +-
     README.md                     |   3 +
     docs/CONTRIBUTING.md          |   9 +-
     docs/PROCESS.md               |   2 +-
     docs/REFERENCE.md             |  27 ++++--
     scripts/closing.py            |  91 ++++++++++++++++++-
     scripts/sdlc.py               |  52 +++++++++--
     scripts/trackers/github.py    |  85 ++++++++++++++++-
     skills/setup/SKILL.md         |  19 ++--
     skills/setup/drafts.md        |  22 +++++
     tests/conftest.py             |  40 ++++++++
     tests/test_modules.py         |   2 +
     tests/test_pull_request.py    | 207 ++++++++++++++++++++++++++++++++++++++++++
     tests/test_readiness.py       |  45 +++++++++
     tests/test_setup_lifecycle.py |  33 +++++++
     tests/test_skills.py          |  11 ++-
     16 files changed, 612 insertions(+), 40 deletions(-)

### Call 3

Command:
    uv run --quiet --script scripts/sdlc.py readiness 2>&1 | tail -30; echo EXIT $?; uv run --quiet --script scripts/sdlc.py pr-check --setup 2>&1 | tail -60; echo EXIT ${pipestatus[1]}; git diff skills/setup/drafts.md skills/setup/SKILL.md
Exit: 0
Output:
    +`capped`. Propose `recommend`, with `recommend_why`; when it is null, propose no answer and say
    +`no recommendation: <recommend_why>`. When the answer is `pr` and `pr-check` exited 1, say each
    +`unmet` prerequisite with its `do` now, before Step 4, and draft no `land` line for it: the item
    +stays `not chosen`, and a later setup asks again. On an update whose register is still a file, the
    +way on it names is `/sdlc:setup register`, then `/sdlc:setup`.
    +
     **Then the `ask` rule, when this run drafts `.claude/settings.json` and `readiness`'s
     `ask.present` is false**: ask "Should Claude Code ask before every `sdlc.py new`, which opens a
     change and, with a tracker, its public issue, even inside `/sdlc:intent`? (no / yes)". Propose
    @@ -145,6 +163,10 @@ title: it says what the plugin reads from the doc, which whoever edits it later
       isn't `main`: the branch Step 2 was given, or the one `config` detected (`git.base_source` is
       `detected` and `git.base` isn't `main`), so a later change to `origin/HEAD` never moves it.
       Include `[git] attribution` when Step 2 asked: `true` for on, `false` for off. Include
    +  `[git] land` whenever Step 2 asked it and `pr-check` didn't refuse the answer: `"local"` or
    +  `"pr"`, with a comment saying it was asked at setup, so it is asked once. With `"pr"` on a first
    +  setup whose `assumed` names `register.backend`, also `[register] backend = "issues"`: the
    +  register starts on issues, with nothing to move. Include
       `[review] sensitive` and `[review] irreversible` when Step 2's answer named any, and
       `[retro] indicators` when Step 2's answer gave a command.
     - **The process doc** (`docs.process`, `.sdlc/SDLC.md` by default): start from `defaults.process`,

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py readiness 2>&1 | grep -n -B2 -A3 '"land"\|"complete"'; grep -n 'land\|target' .sdlc/config.toml; git diff scripts/sdlc.py | grep '^[+-]' | head -120
Exit: 0
Stages: 0 0 0
Output:
    +                "missing",
    +                "not chosen: setup asks whether changes land through pull requests",
    +            )
    +        else:
    +            land = cfg["git"]["land"]
    +            how = "through pull requests on GitHub" if land == "pr" else "on the base branch here"
    +            item("land", "ok", f"{land}: changes land {how}")
    -    """Whether `drift()` found anything setup would draft from: the one rule `readiness`'s
    -    `complete` and `setup_nudge()` share, so setup never says complete while status sends the
    -    person to it."""
    +    """Whether `drift()` found anything setup would draft from: with `land_unchosen()`, the rule
    +    `readiness`'s `complete` and `setup_nudge()` share, so setup never says complete while status
    +    sends the person to it."""
    -    `drift_pending()`. None when the repo isn't set up, the record is current (one file read, no
    -    drift), or an older record's drift is clean, which is where setup would stop at `complete`.
    +    `drift_pending()` or the landing question still unasked (`land_unchosen()`, 603). None when
    +    the repo isn't set up, the record is current (one file read, no drift), or an older record has
    +    neither, which is where setup would stop at `complete`.
    -        return line if drift_pending(drift(root)) else None
    +        return line if land_unchosen(root) or drift_pending(drift(root)) else None

### Call 5

Command:
    grep -c 'pr-check' skills/setup/SKILL.md; wc -l skills/setup/SKILL.md; for p in "To switch,\*\* answer" "the register moves first" "asks the landing question once, whether" ; do tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -oF "$p" | head -1; done; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -oF "answer \`pr\` to \`/sdlc:setup\`'s landing question"; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -oF 'the register moves first: `/sdlc:setup register`, then `/sdlc:setup` asks again'; tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -oF '`land_facts(base, since, timeout)`: the evidence setup'"'"'s landing question shows'; tr -s '[:space:]' ' ' < README.md | grep -oF 'Tracked on GitHub, it also asks whether changes land through pull requests'; tr -s '[:space:]' ' ' < AGENTS.md | grep -oF 'share one rule, `drift_pending()` or `land_unchosen()`'; tr -s '[:space:]' ' ' < skills/setup/SKILL.md | grep -oF "Nothing below applies but Step 6's refresh commit, for \`uncommitted\`"; grep -c "scripts/sdlc.py pr-check --setup \*)'" skills/setup/SKILL.md
Exit: 0
Output:
    1
         149 skills/setup/SKILL.md
    the register moves first
    asks the landing question once, whether
    answer `pr` to `/sdlc:setup`'s landing question
    the register moves first: `/sdlc:setup register`, then `/sdlc:setup` asks again
    `land_facts(base, since, timeout)`: the evidence setup's landing question shows
    Tracked on GitHub, it also asks whether changes land through pull requests
    share one rule, `drift_pending()` or `land_unchosen()`
    Nothing below applies but Step 6's refresh commit, for `uncommitted`
    1

