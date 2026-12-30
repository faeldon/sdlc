# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4fe94126-2846-444d-98b9-b15b3699cd84
Task: review

### Call 1

Command:
    cd .sdlc/work/681-early-stages-start-from-the-remote-base && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; cat decisions.md 2>/dev/null | head -30
Exit: 0
Stages: 0 0
Output:
    - `sdlc.py new` branches from the local base, and `sdlc.py base` and `sdlc.py resolve` bring a
      change up to date with it (`behind_trunk(main, branch, trunk)` in `cmd_base()`), all from local
      refs. The factory's `fresh`, `open-seed` and a train's bring-up call those commands, and
      `factory.py` runs no network git call of its own.
    - So a clone that hasn't fetched builds, gates and reviews a change on a stale base, and learns of
      it only at the landing: a pull-request close rebases it there, a local close's push is refused,
      and a train under `land = "pr"` refuses to begin until someone pulls by hand.

    The person's requirement, from the design discussion of 2026-12-30: as teammates' changes merge on
    the remote, each of their own parallel changes should pick that up at every stage that starts
    from the base, "just basically a git pull", so that they don't "do a lot of change locally and
    then only get blocked at the landing stage because my current version is not in sync with the
    remote repository".

    ## Outcome

    - `sdlc.py new`, `sdlc.py base` and `sdlc.py resolve` (its start) first sync the local base with
    ...
    </persisted-output>

### Call 2

Command:
    sed -n 1,200p spec.md | cut -c1-400; echo ======; cat checks.md; echo =====; head -30 build/round-1.gate.md; cat decisions.md | head
Exit: 0
Output:
    Scope: round
    Worktree: 28b25ecb526255d8c88401b2bd41eb4d685659a8
    Untracked: 1
    Changed: dc30cda7990dbef7bf76720045ad6bed770c96feef7b71c35eb43f1b6facca0c
    Build: b14d7e23b88bf69e
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 526.4s, ended 2026-12-30T00:39:04Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    # Decisions

    - [ ] D1 (builder round 1, default): Raise two skill budgets for the pull's every-run text? Going ahead with the raise unless told otherwise.
      - OPTION: raise them — ship's SKILL.md from 488 to 491 lines, build's from 31,800 to 31,900 bytes, each with its reason noted in `tests/test_skills.py` as 210, 245, 254, 629 and 651 did; costs about 100 bytes and 3 lines read on every run
      - OPTION: trim other prose in those skills to fit — no growth; edits text this change doesn't own
      - WHY: R20 and the spec's Design need Step 0 and `fresh`'s paragraph to say it, and build had only 26 bytes of headroom.
      - REASON: policy

### Call 3

Command:
    W=$PWD; cd <path-to-clone>/.claude/worktrees/681-early-stages-start-from-the-remote-base; W=$PWD; T=$(mktemp -d); cd $T
    git init -q --bare o.git -b main; git clone -q o.git a 2>&1; cd a; git config user.email a@b; git config user.name a
    mkdir -p .sdlc; printf '[git]\nbase="main"\n' > .sdlc/config.toml; echo x>f; git add -A; git commit -qm init; git push -q origin main
    cd $T; git clone -q o.git b; cd b; git config user.email a@b; git config user.name a; echo y>g; git add g; git commit -qm two; echo z>h; git add h; git commit -qm three; git push -q origin main
    cd $T/a; git rev-parse --short HEAD
    uv run --quiet --script $W/scripts/sdlc.py new demo-thing --worktree 2>&1 | tail -15; echo exit $?
    git rev-parse --short main origin/main
    echo ---; git remote set-url origin /nonexistent; uv run --quiet --script $W/scripts/sdlc.py new other-thing --worktree 2>&1 | tail -8
    echo $T
Exit: 0
Output:
    warning: You appear to have cloned an empty repository.
    ac18695
      pulled   main to origin's: 2 commit(s), ac18695..0fa1990
      created  worktree <tmp>/tmp.ySD9ONvI5b/a/.claude/worktrees/001-demo-thing  (branch 001-demo-thing, from main, main checkout <tmp>/tmp.yS
      created  <tmp>/tmp.ySD9ONvI5b/a/.claude/worktrees/001-demo-thing/.sdlc/work/001-demo-thing/intent.md  (plugin template)

    ■ 001-demo-thing — tier 1, stage: plan
        next: fill in <tmp>/tmp.ySD9ONvI5b/a/.claude/worktrees/001-demo-thing/.sdlc/work/001-demo-thing/intent.md (Problem → Outcome → Approach)
    exit 0
    fatal: Needed a single revision
    ---
      left     main as it is: couldn't fetch main from origin: fatal: '/nonexistent' does not appear to be a git repository fatal: Could not read from remote repository. Please make sure you have the correct access rights and the repository exi
      created  worktree <tmp>/tmp.ySD9ONvI5b/a/.claude/worktrees/002-other-thing  (branch 002-other-thing, from main, main checkout <tmp>/tmp.
      created  <tmp>/tmp.ySD9ONvI5b/a/.claude/worktrees/002-other-thing/.sdlc/work/002-other-thing/intent.md  (plugin template)

    ■ 002-other-thing — tier 1, stage: plan
        next: fill in <tmp>/tmp.ySD9ONvI5b/a/.claude/worktrees/002-other-thing/.sdlc/work/002-other-thing/intent.md (Problem → Outcome → Approach)
    <tmp>/tmp.ySD9ONvI5b
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/681-early-stages-start-from-the-remote-base

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/681-early-stages-start-from-the-remote-base; git status --short | head; for p in 'Eleven' 'closing.pull_base()' 'outside the eleven above'; do grep -c "$p" AGENTS.md; done; grep -n "Starting from the remote" docs/REFERENCE.md | head -3; grep -n 'Its `pull`:' skills/ship/SKILL.md | head -2
Exit: 0
Output:
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/build/seed.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/closing.py
     M scripts/sdlc.py
    1
    1
    1
    337:**Starting from the remote's base.** Before `new --worktree` branches a change, and before `base`
    77:dir, like the CI cache, never in a checkout, and not one of those writes. Its `pull`: `pulled`,

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/681-early-stages-start-from-the-remote-base; T=<tmp>/tmp.ySD9ONvI5b; cd $T/a; git remote set-url origin $T/o.git; git rev-parse --short main; (cd $T/b; echo q>i; git add i; git commit -qm four; git push -q origin main); cd .claude/worktrees/001-demo-thing; git config user.email a@b; git config user.name a; git add -A; git commit -qm w; uv run --quiet --script <path-to-clone>/.claude/worktrees/681-early-stages-start-from-the-remote-base/scripts/sdlc.py base 2>&1 | tail -20; git -C $T/a rev-parse --short main
Exit: 0
Output:
      "behind": 1,
      "action": "rebased",
      "from": "614c548011c2d8fe807166de88d5492f731e2d95",
      "to": "b532ad143009a5a0dfd4237c906e3f67a4894a61",
      "undo": "git -C <tmp>/tmp.ySD9ONvI5b/a/.claude/worktrees/001-demo-thing reset --keep 614c548011c2d8fe807166de88d5492f731e2d95",
      "reason": null,
      "resolvable": false,
      "pull": {
        "remote": "origin",
        "branch": "main",
        "state": "pulled",
        "from": "0fa1990b8ac0c0741977c81f0c4a929f6ced69f6",
        "to": "de78fbc4163e1e22e95b74586ae09b3ffec5df3f",
        "commits": 1,
        "why": null,
        "command": null
      }
    }
    de78fbc
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/681-early-stages-start-from-the-remote-base

