# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 022f432f-3786-4e7f-a5ac-ba921c517238
Task: review

### Call 1

Command:
    cd .sdlc/work/595-pr-check-covers-a-switch && ls -R . | head -50; cat intent.md; cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main) HEAD | tail -15
Exit: 0
Output:
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: d96964e65f1bfe67d5af30721c4a0841ac39183f
    Changed: 4305634691ba528353d427fb3340ad6776e4c1823de5f39388ba54b07689ad64
    Remote: round_remote
    Build: 141b35fa8268d261
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    9a073518 Groom the register against the code as it is now
    41dec492 Close 589-register-moves-to-issues
    ad0fb2e4 Move a repo's register to GitHub issues in one approved step

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/595-pr-check-covers-a-switch && git diff $(git merge-base HEAD main) HEAD --stat | tail -12; grep -n "register\|numbers above" scripts/closing.py | grep -n "_found\|def _\|pr_check" | head -30; ls tests | grep -i pr
Exit: 0
Output:
    11:911:def _branch_register_plan(main: Path, branch: str, at: str | None = None) -> dict:
    33:1022:def _register_beside(main: Path, branch: str, register, plan: dict):
    38:1035:def _step_register(c: _Close) -> str | None:
    63:2648:def _pr_register(c: _Close, at: str) -> tuple[dict, dict[str, str]]:
    92:4899:def _replayed_register(
    107:5441:        return _found("numbers above history", None, unread or "GitHub couldn't be read")
    109:5515:        _found("register", cfg["register"]["backend"] == "issues" and not stands,
    in_process.py
    prompts
    test_deprecations.py
    test_land_pr.py
    test_pr_reading.py
    test_preflight.py
    test_prompt_paths.py
    test_prompts.py
    test_proposal_lifecycle.py

### Call 3

Command:
    git status --short | head; sed -n 5380,5560p scripts/closing.py
Exit: 0
Output:
            _found("deploys", not open_, "; ".join(open_)),
        ]  # fmt: skip
        settings = "in the repo's settings on GitHub"
        auto = f'turn on "Allow auto-merge" {settings}, or merge each one by hand (Rebase and merge)'
        off = f"turn it off {settings}: no release or retro counts a change merged that way"
        twice = (
            "if your CI deploys when a pull request merges, unset commands.land_deploy: close runs it"
        )
        ways = {k: None if allows.get(k) is None else not allows[k] for k in ("squash", "merge")}
        delete = f'turn on "Automatically delete head branches" {settings}: close leaves them there'
        deletes = allows.get("delete_branch")
        advice = [
            _found("auto-merge", allows.get("auto_merge"), auto if allows.get("signed_in") else unread),
            _found("squash merging off", ways["squash"], unread if ways["squash"] is None else off),
            _found("merge commits off", ways["merge"], unread if ways["merge"] is None else off),
            _found("merged branches deleted", deletes, unread if deletes is None else delete),
            _found("land_deploy", None if cfg["commands"]["land_deploy"] else True, twice),
        ]
        _emit({"land": cfg["git"]["land"], "prerequisites": required, "advice": advice}, 0)
        return 1 if any(p["state"] == "unmet" for p in required) else 0

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py pr-check 2>&1 | head -60; git diff docs/REFERENCE.md | head -60; grep -n "next_guess" -r scripts | head; uv run --group dev pytest -q -n 2 tests/test_land_pr.py tests/test_pull_request.py -k "pr_check or numbers or register" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    @@ -551,11 +558,6 @@ Then land an ordinary change that sets `land = "pr"`.

     **Its limits:**

    -- **Commits only the local base branch has stop it.** `/sdlc:idea`, `/sdlc:bug` and `/sdlc:triage`
    -  still commit there, and no pull request carries them. Close and release list them:
    -  `/sdlc:publish` pushes them where the remote takes a push; where it doesn't, set them aside with
    -  `git branch <name> <base>`, then `git reset --keep <remote>/<base>`.
    -  Register entries set aside this way are out of the register until you bring them back.
     - **A factory train proposes one change at a time.** Each pull request waits for the one before it
       to merge, so a batch takes as many merges on GitHub as it has changes (*A factory landing*,
       above).
    scripts/closing.py:5439:    guess = found.next_guess() if not unread and hasattr(found, "next_guess") else None
    scripts/sdlc.py:3168:        guess = numbering.next_guess() if numbering else None
    scripts/trackers/github.py:674:    def next_guess(self) -> int | None:
    bringing up nodes...
    bringing up nodes...

    ......................                                                   [100%]
    22 passed in 10.22s

