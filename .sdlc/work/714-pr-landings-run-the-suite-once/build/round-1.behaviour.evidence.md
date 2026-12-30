# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ecadc659-106d-4580-ab02-98d075887e8e
Task: review

### Call 1

Command:
    cd .sdlc/work/714-pr-landings-run-the-suite-once && ls -R . | head -50 && cat intent.md spec.md 2>/dev/null | head -150 && cat build/round-1.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
      4. `gh api "repos/{repo}/commits/{head}/check-runs?filter=latest&per_page=100"`.
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: a466288b609ad94b1aa72acd7d2a9904ba656be5
    Untracked: 1
    Changed: 3643b713ee082420c943dd98e03a52da6cfa785ff2541f4c41eca10840e1ada8
    Build: dbf2d2c7e62c6ce1
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 311.8s, ended 2026-12-30T10:51:07Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/714-pr-landings-run-the-suite-once && cat .sdlc/work/714-*/checks.md; git status --short | head; uv run --quiet --script scripts/sdlc.py config 2>&1 | grep -iE "pr_checks|pr_rest|warn|sensitive|land_remote" | head
Exit: 0
Stages: 0 0 0
Output:
    grep -qzE 'the[[:space:]]+`pr_rest`,[[:space:]]+with[[:space:]]+no[[:space:]]+run[[:space:]]+on[[:space:]]+the[[:space:]]+mirror' .sdlc/SDLC.md
    grep -qzE 'A[[:space:]]+direct[[:space:]]+landing.s[[:space:]]+gate[[:space:]]+is[[:space:]]+the[[:space:]]+whole[[:space:]]+suite' .sdlc/SDLC.md
    grep -qzE 'It[[:space:]]+skips[[:space:]]+its[[:space:]]+suite[[:space:]]+on[[:space:]]+a[[:space:]]+push[[:space:]]+to[[:space:]]+`main`[[:space:]]+that[[:space:]]+GitHub.s[[:space:]]+merge[[:space:]]+of[[:space:]]+a[[:space:]]+tested[[:sp
    grep -qzE 'Every[[:space:]]+other[[:space:]]+push[[:space:]]+runs[[:space:]]+it' docs/CONTRIBUTING.md
    grep -qF '# A direct landing' .sdlc/config.toml
    grep -qzE 'landing.s[[:space:]]+gate,[[:space:]]+tried[[:space:]]+first[[:space:]]+on[[:space:]]+the[[:space:]]+mirror' .sdlc/config.toml
    ```
     M .github/workflows/check.yml
     M .sdlc/SDLC.md
     M .sdlc/config.toml
     M docs/CONTRIBUTING.md
     M tests/test_base_ci.py
     M tests/test_ci.py
    ?? .sdlc/work/
    ?? tests/ci_skip.py
        "land_remote": "./check.sh --remote",
        "pr_rest": "claude plugin validate --strict . && claude plugin validate --strict plugins/factory",
        "sensitive": [
        "pr_checks": [
      "warnings": []

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/714-pr-landings-run-the-suite-once && git diff --stat $(git merge-base HEAD main) | tail -15; ls tests/ci_skip.py; grep -n "scope" -n .github/workflows/check.yml | head -30
Exit: 0
Output:
     .github/workflows/check.yml |  32 +++++-
     .sdlc/SDLC.md               |  31 +++---
     .sdlc/config.toml           |  27 +++--
     docs/CONTRIBUTING.md        |  17 ++-
     tests/test_base_ci.py       |   2 +
     tests/test_ci.py            | 260 +++++++++++++++++++++++++++++++++++++++++++-
     6 files changed, 339 insertions(+), 30 deletions(-)
    tests/ci_skip.py
    6:# (`gh workflow run check.yml --ref <branch>`). On a push to the base branch alone, `scope` asks
    19:# `scope` alone also reads pull requests and check runs, in its own `permissions`.
    24:  scope:
    46:  # itself: nothing `scope` says can skip one on a pull request's branch.
    48:    needs: scope
    49:    if: ${{ !cancelled() && !(github.event_name == 'push' && github.ref == format('refs/heads/{0}', github.event.repository.default_branch) && needs.scope.outputs.skip == 'true') }}
    63:    needs: scope
    64:    if: ${{ !cancelled() && !(github.event_name == 'push' && github.ref == format('refs/heads/{0}', github.event.repository.default_branch) && needs.scope.outputs.skip == 'true') }}

### Call 4

Command:
    git diff -U0 .sdlc/config.toml .sdlc/SDLC.md docs/CONTRIBUTING.md | grep '^[+-]' ; grep -n 'ci_skip\|remote_gate' .sdlc/config.toml; f=$(mktemp); GITHUB_EVENT_NAME=push GITHUB_REF=refs/heads/x GITHUB_SHA=abc GITHUB_REPOSITORY=o/r DEFAULT_BRANCH=main GITHUB_OUTPUT=$f python3 tests/ci_skip.py; echo exit $?; cat $f; f2=$(mktemp); GITHUB_EVENT_NAME=push GITHUB_REF=refs/heads/main GITHUB_SHA=abc GITHUB_REPOSITORY=o/r DEFAULT_BRANCH=main GITHUB_OUTPUT=$f2 PATH=/usr/bin:/bin GH_TOKEN=<redacted> python3 tests/ci_skip.py; echo exit $?; cat $f2
    SDLC_J=${SDLC_CPUS:-2}; uv run --group dev pytest tests/test_ci.py tests/test_base_ci.py -q -n $SDLC_J 2>&1 | tail -5
Exit: 0
Output:
    +head is another commit with that tree, and every `[git] pr_checks` check passed there. Every other
    +push runs it, a direct landing's, a publish's and one the lookup couldn't settle among them, and
    +the push of a pull request's branch is never skipped.
    17:# or a remote that can't run, it exits 75 (tests/remote_gate.py) and the factory runs its local
    66:# remote round gate's helper and CI's skip decision (tests/ci_skip.py) are the gates themselves,
    76:  "tests/remote_gate.py",
    77:  "tests/ci_skip.py",
    skip=false: not a push to the base branch (push refs/heads/x)
    exit 0
    skip=false
    Traceback (most recent call last):
      File "<path-to-clone>/.claude/worktrees/714-pr-landings-run-the-suite-once/tests/ci_skip.py", line 30, in <module>
        import tomllib
    ModuleNotFoundError: No module named 'tomllib'
    exit 1
    bringing up nodes...
    bringing up nodes...

    ..................................................                       [100%]
    50 passed in 2.17s

