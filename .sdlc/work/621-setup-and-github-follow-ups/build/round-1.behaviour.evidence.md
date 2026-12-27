# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e2c12d9f-526c-4b77-8f50-ebd56c644bd4
Task: review

### Call 1

Command:
    cd .sdlc/work/621-setup-and-github-follow-ups && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150
Exit: 0
Stages: 1 0
Output:
    ## Approach

    **2026-12-27-3.** In `_authors()`, follow GitHub's paging (`page=<n>`, or the `Link` header's
    `next` through `gh api --paginate` read page by page) up to `LAND_PAGES` pages, stopping as soon as
    `enough` distinct authors are seen or a page comes back short of `LAND_PAGE` (the window has
    ended). `capped` is true only when it stopped at the cap on a full page with fewer than `enough`
    authors. `land_facts()` takes `enough: int = 2` and passes it on; `closing._land_facts()` passes
    `LAND_TEAM`. Update the docstrings, CONTRIBUTING.md's interface line and `land_advice()`'s
    "full page" wording.

    **2026-12-27-5.** In `skills/setup/drafts.md`'s Step 2, ask for the base branch when
    `git.base_source` is `unset` or starts with `refused: `, saying the refusal's reason first; Step
    3's `[git] base` line already writes the answer. Check `cmd_readiness()` reports a refused base as
    `missing` (add it if not), and pin both with tests.

    **2026-12-26-50.** In `post_verdict()`, `there()` compares `verdicts(home).get(number)` with this
    call's `verdict`, `ref` and `why`; in `post_notes()`, it compares the entry's notes as
    `view()` parses them with this call's text, keeping whatever the notes reader can give (the text,
    or its digest if the reader keeps only that). Add the stop-and-rerun tests.

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/621-setup-and-github-follow-ups && cat .sdlc/work/621-setup-and-github-follow-ups/build/round-1.gate.md | head -30; git status --short | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main) | tail -20; ls .sdlc/work/621-setup-and-github-follow-ups/checks.md
Exit: 1
Output:
     M tests/conftest.py
     M tests/test_pull_request.py
     M tests/test_readiness.py
     M tests/test_register_github.py
    ?? .sdlc/work/621-setup-and-github-follow-ups/
    9de967e1 Close 618-no-base-read-as-an-option
    e259392b No base branch or spike base reaches git as an option
    74c3d66b Close 617-release-paths-stay-literal
     docs/CONTRIBUTING.md          | 12 +++++-----
     scripts/closing.py            |  4 ++--
     scripts/register_github.py    | 22 ++++++++++++++---
     scripts/sdlc.py               |  7 ++++++
     scripts/trackers/github.py    | 52 +++++++++++++++++++++++-----------------
     skills/setup/drafts.md        |  8 ++++---
     tests/conftest.py             |  6 +++--
     tests/test_pull_request.py    | 55 ++++++++++++++++++++++++++++++++++++++++---
     tests/test_readiness.py       | 35 +++++++++++++++++++++++++++
     tests/test_register_github.py | 43 +++++++++++++++++++++++++++++++++
     10 files changed, 204 insertions(+), 40 deletions(-)
    (eval):1: no matches found: .sdlc/work/621-setup-and-github-follow-ups/checks.md

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/621-setup-and-github-follow-ups && git diff -- scripts skills | head -250
Exit: 0
Stages: 0 0
Output:
       still set github, and say that `/sdlc:intent` refuses until `gh auth login` has run. Never leave
       it local in its place: a repo that later moves to GitHub would hand out a number twice.
    -- **The base branch** (`git.base`), only when `config` gives it as null (`git.base_source` is
    -  `unset`: no `main`, and `origin/HEAD` names no local branch): which branch every change starts
    +- **The base branch** (`git.base`), only when `config` gives it as null: `git.base_source` is
    +  `unset` (no `main`, and `origin/HEAD` names no local branch), or `refused: <why>` (the
    +  `[git] base` set can't be used), and then say its why first: which branch every change starts
       from and lands on. Every change refuses to start until it is set.
     - **Evidence** (`retro.evidence`), only when a product doc is being drafted: commands that print
       what users did with the product, as counts and summaries, for the retrospective's product pass.
    @@ -161,7 +162,8 @@ title: it says what the plugin reads from the doc, which whoever edits it later
     - **`.sdlc/config.toml`**: only the keys that differ from their defaults, each with a comment
       saying why. Include `[archive] target`, either way. Include `[git] base` when the base branch
       isn't `main`: the branch Step 2 was given, or the one `config` detected (`git.base_source` is
    -  `detected` and `git.base` isn't `main`), so a later change to `origin/HEAD` never moves it.
    +  `detected` and `git.base` isn't `main`), so a later change to `origin/HEAD` never moves it. A
    +  refused `[git] base` line is always replaced with Step 2's answer, `main` included.
       Include `[git] attribution` when Step 2 asked: `true` for on, `false` for off. Include
       `[git] land` whenever Step 2 asked it and `pr-check` didn't refuse the answer: `"local"` or
       `"pr"`, with a comment saying it was asked at setup, so it is asked once. With `"pr"` on a first

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/621-setup-and-github-follow-ups && SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_pull_request.py tests/test_readiness.py tests/test_register_github.py 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 44%]
    ........................................................................ [ 55%]
    ...s.................................................................... [ 66%]
    ........................................................................ [ 77%]
    ........................................................................ [ 88%]
    ........................................................................ [ 99%]
    ..                                                                       [100%]
    649 passed, 1 skipped in 184.95s (0:03:04)

### Call 5

Command:
    d=$(mktemp -d) && cd $d && git init -q -b main . && git commit -q --allow-empty -m x && mkdir .sdlc && printf '[git]\nbase = "--upload-pack=x"\n' > .sdlc/config.toml && uv run --quiet --script <path-to-clone>/.claude/worktrees/621-setup-and-github-follow-ups/scripts/sdlc.py readiness 2>&1 | grep -iE "git.base|complete"; uv run --quiet --script <path-to-clone>/.claude/worktrees/621-setup-and-github-follow-ups/scripts/sdlc.py config 2>&1 | grep -i base
Exit: 0
Output:
      "complete": false,
          "name": "git.base",
          "detail": "git.base '--upload-pack=x' begins with '-', which git would read as an option; set [git] base in .sdlc/config.toml to a branch's name",
        "base": null,
        "base_source": "refused: '--upload-pack=x' begins with '-', which git would read as an option"
        "git.base '--upload-pack=x' begins with '-', which git would read as an option; set [git] base in .sdlc/config.toml to a branch's name"
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/621-setup-and-github-follow-ups

