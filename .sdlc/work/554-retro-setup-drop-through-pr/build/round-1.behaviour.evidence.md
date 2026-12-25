# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d1173e8e-98a9-4796-952c-377968b1ca34
Task: review

### Call 1

Command:
    cd .sdlc/work/554-retro-setup-drop-through-pr && ls; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md; cat build/round-1.gate.md | head -30; git log --oneline -5; git diff --stat $(git merge-base HEAD main)..HEAD | tail -15
Exit: 0
Output:
    Tree: unchanged

    Last 80 lines of its output:


        tests/test_stage_lifecycle.py:976: AssertionError
        ______________________ test_every_fixed_term_has_an_entry ______________________
        [gw4] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/554-retro-setup-drop-through-pr/.venv/bin/python

            def test_every_fixed_term_has_an_entry() -> None:
                """R11: a stage, tier, impact, nit cost or value, review pass, skill, board column or trailer
                the code fixes, with no entry in the feature map, fails here."""
                entries = _entries()
                assert {"stage: build", "Tier 0", "/sdlc-factory:build", "Needs you", "Sdlc-Skill"} <= (
                    _fixed_terms()
    c94c4dee Close 550-evidence-citations-by-what-ran
    26742d96 The evidence check matches a citation by what ran, not by how it is worded
    6ccce588 File 2026-12-24-17, 2026-12-24-18, 2026-12-24-19, 2026-12-24-20, 2026-12-24-21, 2026-12-24-22, 2026-12-24-23, 2026-12-24-24; Retire 2026-12-23-10, 2026-12-23-11
    ace80718 Retire 2026-12-24-16
    3749eacf Retire 2026-12-24-15

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/554-retro-setup-drop-through-pr; ls .sdlc/work/554-retro-setup-drop-through-pr/build; grep -nE '^(GATE|## Attempt|Verdict|Scope)' .sdlc/work/554-retro-setup-drop-through-pr/build/round-1.gate.md; git status --short | head -30; sed -n 80,200p .sdlc/work/554-retro-setup-drop-through-pr/spec.md
Exit: 0
Output:
    `_commands_key()` and the tracker's `propose()` and `proposal()`.

    | Kind | Entry point | What it supplies |
    |---|---|---|
    | retro | `cmd_retro_commit()` | the changed paths and report, the subject, `Sdlc-Counted` |
    | setup | `cmd_setup_commit()` | the named paths that differ, the subject |

    One run refuses what it must, reads the pull request, fetches the base branch, works out the state
    and then proposes, replays, waits or finishes. The release's own functions don't change.

    ### Making the commit

    Every refusal the command has today still runs first. The commit is then built from the checkout's
    files in an index of its own on `HEAD`, as `_release_commit()` does. The ref and the record are
    written, the insights and experience drafts removed, and the files put back. If the remote's base is
    ahead of `HEAD`, the same run replays the commit before it pushes, so a retrospective drafted over an
    hour isn't refused for a teammate's landing.

    A setup replays by git's three-way merge of its one commit. A retrospective does too, but for the
    register, where two appends at the end of the file always conflict as text, so it goes by entry

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/554-retro-setup-drop-through-pr; uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_record_pull_request.py tests/test_record_lifecycle.py 2>&1 | tail -8
    awk '/^### Landing through a pull request/{p=1; print; next} /^### /{p=0} p' docs/REFERENCE.md | awk '/^\*\*Its limits:\*\*/{p=1; next} p' | tr -s '[:space:]' ' ' | head -c 1500; echo
    awk '/^### Landing through a pull request/{p=1; print; next} /^### /{p=0} p' docs/REFERENCE.md | grep -oF -e Sdlc-Counted -e sdlc-records.json -e sdlc-retro- -e sdlc-setup- -e refs/sdlc/dropped/ | sort -u
    grep -n -iE 'retro|setup|drop' scripts/sdlc.py | grep -i 'pr_check\|def cmd_pr_check' | head
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 36%]
    ........................................................................ [ 72%]
    .......................................................                  [100%]
    199 passed in 227.83s (0:03:47)
     - **Commits only the local base branch has stop it.** `/sdlc:idea`, `/sdlc:bug` and `/sdlc:triage` still commit there, and no pull request carries them. Close and release list them: `/sdlc:publish` pushes them where the remote takes a push
    refs/sdlc/dropped/
    Sdlc-Counted
    sdlc-records.json
    sdlc-retro-
    sdlc-setup-

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/554-retro-setup-drop-through-pr; grep -n "def cmd_pr_check" -A60 scripts/sdlc.py | grep -iE 'retro|setup|drop|warn|print|prereq' | head -20
Exit: 75
Output:
    554-retro-setup-drop-through-pr: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/554-retro-setup-drop-through-pr; grep -n "def cmd_pr_check" -A60 scripts/sdlc.py | grep -iE 'retro|setup|drop|warn|prereq' | head -20
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/554-retro-setup-drop-through-pr; grep -n "pr.check\|pr_check" scripts/*.py | head; git diff HEAD --stat -- scripts/sdlc.py | tail -1
Exit: 0
Output:
    scripts/closing.py:14:`cmd_pr_check()` says what a repo needs first. A release through one (534) is here for the same
    scripts/closing.py:486:    R3), each from its record: `checks`, `precheck`'s rows on the branch
    scripts/closing.py:5343:    """One line of `pr-check`: `met`, `unmet` or, when it can't be told, `unknown`, with what to do
    scripts/closing.py:5377:def cmd_pr_check(root: Path) -> int:
    scripts/metrics.py:155:ready, `factory.py precheck`), `wait_asked` (a dialog naming the change), `wait_train` (a train
    scripts/metrics.py:1815:USE_STEPS = ("gate", "build", "check", "precheck", "accept", "agent")
    scripts/retro.py:1620:WAIT_STEPS = ("gate", "build", "check", "precheck", "accept", "agent")
    scripts/run_records.py:293:# and the busy lock each `agent`, `gate`, `check` and `precheck` holds in the git common dir for its
    scripts/run_records.py:301:# change, `gate`, `check` and `precheck` (`BUSY_STEPS`) holds a lock of its own, named for the
    scripts/run_records.py:324:# What a ready change waited on, for close's split of `ready_wait` (308): `precheck`'s rows in the
     1 file changed, 187 insertions(+), 25 deletions(-)

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/554-retro-setup-drop-through-pr; sed -n 5377,5440p scripts/closing.py | grep -niE 'retro|setup|drop'
Exit: 0
Output:
    47:    off = f"turn it off {settings}: no release or retro counts a change merged that way"

### Call 8

Command:
    cd <path-to-clone>/.claude/worktrees/554-retro-setup-drop-through-pr; sed -n 5405,5430p scripts/closing.py; git diff HEAD -- scripts/closing.py | grep -n "no release or retro" 
Exit: 0
Output:
            _found("rebase merging", allows.get("rebase"),
                   'turn on "Allow rebase merging" in the repo\'s settings on GitHub'
                   if allows.get("rebase") is False else unread),
            _found("git", bool(ours) and tuple(map(int, ours.groups())) >= GIT_NEEDED,
                   f"update git to {needed} or later"),
            base,
            _found("closes", not part, "finish each change part way through a close: "
                   + ", ".join(f"/sdlc:close {n.split('-')[0]}" for n in part)),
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

