# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9e872809-b7ac-42c1-90ed-71baf35198f5
Task: review

### Call 1

Command:
    cd .sdlc/work/618-no-base-read-as-an-option && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 527.7s, ended 2026-12-26T23:01:33Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: eecee5aaa96c3a01ba8326e746f0a34711919426
    Changed: 0a8892a478840bfe5a91b032b5f4025ddd8d749c07661cf7599fce7746c3dc85
    Build: 7025d271db101204
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 540.3s, ended 2026-12-26T23:20:49Z

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/618-no-base-read-as-an-option && git diff --stat $(git merge-base HEAD origin/HEAD 2>/dev/null || echo main)..HEAD | tail -10; git diff $(git merge-base HEAD main)..HEAD -- scripts plugins | head -200
Exit: 0
Output:
     .sdlc/work/inbox.md | 4 ++--
     1 file changed, 2 insertions(+), 2 deletions(-)

### Call 3

Command:
    git status --short | head; git diff HEAD -- scripts plugins | head -250
Exit: 0
Stages: 0 0
Output:
    @@ -10397,7 +10425,8 @@ def unreleased(home: Path, cfg: dict, open_ids: list[str] | None = None, read: b
             _unit_plan(out, out["changes"], rel, reg["shims"])
             return out

    -    shared = ([trunk_refusal(home, trunk)] if not trunk else []) + unit_problems(cfg)
    +    based = [trunk_refusal(home, trunk, cfg["git"]["base_source"])] if not trunk else []
    +    shared = based + unit_problems(cfg)
         shared += reg["problems"]
         heads = [_unit_head(home, cfg, u) | {"name": u["name"], "paths": u["paths"]} for u in units]
         sinces = [h["since"] for h in heads]
    @@ -17553,7 +17582,8 @@ def cli_status(root: Path, home: Path, args) -> int:
         # but `vet --strict` refuses on any problem, and a repo whose `main` has no commit yet has
         # none to name.
         if not a["trunk"]:
    -        a["problems"].append({"dir": "git.base", "detail": trunk_refusal(home, None)})
    +        detail = trunk_refusal(home, None, cfg["git"]["base_source"])
    +        a["problems"].append({"dir": "git.base", "detail": detail})
         # And a red CI on its tip, read through the tracker at most once in `CI_EVERY`.
         if ci := ci_reading.ci_problem(
             ci_reading.base_ci(home, cfg, ci_reading.CI_EVERY), cfg["release"]["remote"]

### Call 4

Command:
    d=$(mktemp -d) && cd $d && git init -q -b main && git commit -q --allow-empty -m i && mkdir -p .sdlc && printf '[git]\nbase = "--output=%s/pwn"\n' $d > .sdlc/config.toml && S=<path-to-clone>/.claude/worktrees/618-no-base-read-as-an-option/scripts/sdlc.py; uv run --quiet --script $S config 2>&1 | grep -i -A2 'base' | head -15; uv run --quiet --script $S status 2>&1 | head -8; ls $d; printf '[git]\nbase = "ma in"\n' > .sdlc/config.toml; uv run --quiet --script $S config 2>&1 | grep -i warn -A3|head; printf '[git]\nbase = "main"\n' > .sdlc/config.toml; uv run --quiet --script $S config 2>&1 | grep -i '"base' ; printf '' > .sdlc/config.toml; uv run --quiet --script $S config | grep -i '"base'
Exit: 0
Output:
        "attribution": null,
        "push": [],
    --
    <tmp>/tmp.qYczZmEaRz/.sdlc/work — 0 open, 0 total   today: 2026-12-27

    ■ Planned: 0

    ■ Designing: 0

    ■ Building: 0

      "warnings": [
        "docs.process: .sdlc/SDLC.md doesn't exist",
        "docs.policy: CLAUDE.md doesn't exist",
        "git.base 'ma in' isn't a branch name git accepts (check-ref-format); set [git] base in .sdlc/config.toml to a branch's name"
        "base": "main",
        "base_source": "config"
        "base": "main",
        "base_source": "detected"
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/618-no-base-read-as-an-option

### Call 5

Command:
    git diff HEAD -- tests | grep '^+def test' ; git diff HEAD -- docs | head -30
Exit: 0
Stages: 0 0
Output:
    diff --git a/docs/REFERENCE.md b/docs/REFERENCE.md
    index 1fe7fa37..64ad99e6 100644
    --- a/docs/REFERENCE.md
    +++ b/docs/REFERENCE.md
    @@ -327,9 +327,12 @@ say `main`, they mean this branch.
     It is never the branch the checkout happens to be on, `init.defaultBranch`, or what GitHub
     reports, since the first two describe one machine rather than the repo and the third is a network
     call. `config` prints the answer as `git.base`, with `git.base_source` saying which way it came:
    -`config`, `detected` or `unset`. `/sdlc:setup` writes `base` when the branch it detects isn't
    -`main`, so a later change to `origin/HEAD` can't move it, and asks for it when nothing is
    -detected.
    +`config`, `detected` or `unset`, or `refused: <why>` when `base` is set to a value git would read
    +as an option (one starting with `-`) or that `git check-ref-format --branch` doesn't give back
    +unchanged. A refused value is never replaced by the detected one: `config` warns, and every
    +command that needs the base branch refuses, until it is fixed. `/sdlc:setup` writes `base` when
    +the branch it detects isn't `main`, so a later change to `origin/HEAD` can't move it, and asks for
    +it when nothing is detected.

     **`git.attribution`** is the host's answer to whether a session's commits and pull requests name
     the agent (the harness's `Co-Authored-By:` line and "Generated with" footer; the commits

### Call 6

Command:
    d=$(mktemp -d) && cd $d && git init -q -b main && git commit -q --allow-empty -m i && mkdir -p .sdlc && printf '[git]\nbase = "--output=%s/pwn"\n' $d > .sdlc/config.toml && S=<path-to-clone>/.claude/worktrees/618-no-base-read-as-an-option/scripts/sdlc.py; uv run --quiet --script $S config | grep -E 'git.base|base_source'; uv run --quiet --script $S status 2>&1 | grep -i 'git.base'; ls -A $d
Exit: 0
Output:
        "base_source": "refused: '--output=<tmp>/tmp.cyCYFTxyY9/pwn' begins with '-', which git would read as an option"
        "git.base '--output=<tmp>/tmp.cyCYFTxyY9/pwn' begins with '-', which git would read as an option; set [git] base in .sdlc/config.toml to a branch's name"
        ⚠  git.base: git.base '--output=<tmp>/tmp.cyCYFTxyY9/pwn' begins with '-', which git would read as an option; set [git] base in .sdlc/config.toml to a branch's name
    .git
    .sdlc
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/618-no-base-read-as-an-option

