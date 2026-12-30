# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6214ee59-b934-4009-b879-37796c329b90
Task: review

### Call 1

Command:
    cd .sdlc/work/683-train-begin-syncs-the-base && ls -R . | head -50 && cat intent.md && cat build/round-1.gate.md | head -30; cat checks.md; cat decisions.md 2>/dev/null | head -20
Exit: 0
Stages: 1 0
Output:
    grep -qzE '`train[[:space:]]+--begin`[[:space:]]+runs[[:space:]]+`sdlc\.py[[:space:]]+pull-base`[[:space:]]+before[[:space:]]+pr-check' docs/REFERENCE.md
    grep -qzE 'pulls[[:space:]]+it[[:space:]]+first[[:space:]]+through[[:space:]]+`sdlc\.py[[:space:]]+pull-base`' plugins/factory/README.md
    grep -qzE 'alone[[:space:]]+at[[:space:]]+a[[:space:]]+train.s[[:space:]]+begin' plugins/factory/README.md
    grep -qzE '`pull-base`[[:space:]]+alone,[[:space:]]+which[[:space:]]+a[[:space:]]+factory[[:space:]]+train.s[[:space:]]+begin[[:space:]]+runs' AGENTS.md
    grep -qzE 'begin.s[[:space:]]+own[[:space:]]+first' plugins/factory/skills/land/SKILL.md
    grep -qzE 'A[[:space:]]+refusal[[:space:]]+carries[[:space:]]+`pull`[[:space:]]+too' plugins/factory/skills/land/SKILL.md
    grep -qzE 'only[[:space:]]+behind[[:space:]]+the[[:space:]]+remote.s[[:space:]]+is[[:space:]]+no[[:space:]]+refusal' plugins/factory/skills/land/pr.md
    grep -czE 'brought[[:space:]]+to[[:space:]]+the[[:space:]]+remote.s[[:space:]]+with' plugins/factory/skills/land/pr.md | grep -qx 0
    grep -czE 'met`\.[[:space:]]+The[[:space:]]+train[[:space:]]+commits' docs/REFERENCE.md | grep -qx 0
    grep -czE 'way[[:space:]]+on\.[[:space:]]+The[[:space:]]+question[[:space:]]+says[[:space:]]+the[[:space:]]+batch' plugins/factory/README.md | grep -qx 0
    ```

    ## Survey's hint shows a bare path

    R13: the survey skill's `argument-hint` shows a bare path beside `--paths`; only an edit of the
    skill's frontmatter could undo it.

    ```sh
    grep -qzE 'argument-hint:[[:space:]]+"[^"]*--paths[[:space:]]+<path>…\][[:space:]]+\[<path>…\]"' skills/survey/SKILL.md
    ```

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/683-train-begin-syncs-the-base && git status --short | head; grep -n "^R[0-9]*\|^- \*\*R" .sdlc/work/683-*/spec.md | head -30; uv run --quiet --script scripts/sdlc.py pull-base --help 2>&1 | head -20; grep -n "pull-base\|pull_base" plugins/factory/scripts/train.py plugins/factory/scripts/landing.py | head -30
Exit: 0
Stages: 0 0
Output:
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/land/SKILL.md
     M plugins/factory/skills/land/pr.md
     M scripts/closing.py
     M scripts/sdlc.py
     M skills/survey/SKILL.md
    109:- **Removing the `base branch` line from `pr-check`** (the subtraction). A base that is ahead or diverged must still refuse. Setup's landing question and `land --close` also read the line.
    112:- **Reusing `sync`.** It mirrors a change to its issue: another job, and another command's contract.
    120:Run, from the change's worktree:
    usage: sdlc.py pull-base [-h]

    options:
      -h, --help  show this help message and exit
    plugins/factory/scripts/train.py:963:    """Begin's own pull of the base (683): `sdlc.py pull-base`'s report as its `pull` entry,
    plugins/factory/scripts/train.py:966:    where `[release] remote` isn't a remote here, as `pull-base` then pulls nothing."""
    plugins/factory/scripts/train.py:967:    _, out, said = factory._sdlc(["pull-base"], main)
    plugins/factory/scripts/train.py:970:    why = (out or {}).get("why") or f"sdlc.py pull-base couldn't be read: {said.strip()[-300:]}"
    plugins/factory/scripts/landing.py:53:which land-check lets through and begin pulls first by `sdlc.py pull-base` (683), and `land
    plugins/factory/scripts/landing.py:1394:            text += f"; pull-base: {' '.join(str(pull['line']).split())}"

### Call 3

Command:
    sed -n 114,140p .sdlc/work/683-*/spec.md; grep -n "pull" tests/*.py plugins/factory/tests/*.py 2>/dev/null | grep -i "def test.*pull\|begin" | head -20
Exit: 0
Stages: 1 1 0
Output:
    ## Verification

    Run, from the change's worktree:

    ```bash
    uv run --group dev pytest tests/test_base_pull.py tests/test_land_pr.py tests/test_pull_request.py tests/test_autopilot.py tests/test_train_lifecycle.py tests/test_retro.py -q -n auto --dist worksteal
    ./check.sh
    ```

    Healthy: every test passes, `./check.sh` ends green, and `sdlc.py drift` reports nothing. Then each section of `checks.md` through `sdlc.py accept`.

    Only a person runs these:
    - The skills' cases for `plugins/factory/skills/land/` (`sdlc.py run-cases`), a paid run, since the land skill's text changes.
    - On a host whose base branch has `land = "pr"`, with a teammate's commit on the remote's base: `/sdlc-factory:land`. Healthy means:
      - the question doesn't refuse, and its preview says the base is behind and begin pulls it;
      - after the yes, begin reports `pulled   <base> to <remote>'s: …` and the train begins;
      - with the main checkout dirty instead, begin refuses on `base branch` with the pull's `left` line beside it.

    (eval):1: no matches found: plugins/factory/tests/*.py

### Call 4

Command:
    uv run --group dev pytest tests/test_base_pull.py tests/test_land_pr.py tests/test_train_lifecycle.py -q -n ${SDLC_CPUS:-2} --dist worksteal 2>&1 | tail -8
    T=$(mktemp -d); cd $T && git init -q -b main up && cd up && git config user.email a@b && git config user.name a && echo 1>f && git add f && git commit -qm one && cd .. && git clone -q up w && cd up && echo 2>>f && git commit -qam two && cd ../w && git config user.email a@b && git config user.name a && mkdir -p .sdlc && S=<path-to-clone>/.claude/worktrees/683-train-begin-syncs-the-base/scripts/sdlc.py; uv run --quiet --script $S pull-base 2>&1 | tail -5; git log --oneline | head -3; echo dirty>>f; (cd ../up && echo 3>>f && git commit -qam three); uv run --quiet --script $S pull-base 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 62%]
    ............................................                             [100%]
    116 passed in 115.90s (0:01:55)

    On branch main
    nothing to commit, working tree clean
    <home>/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/bin/python3.12: can't open file '<tmp>/tmp.VVkqJeG5MK/up/pull-base': [Errno 2] No such file or directory
    9f69aad one

    <home>/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/bin/python3.12: can't open file '<tmp>/tmp.VVkqJeG5MK/up/pull-base': [Errno 2] No such file or directory
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/683-train-begin-syncs-the-base

### Call 5

Command:
    S=<path-to-clone>/.claude/worktrees/683-train-begin-syncs-the-base/scripts/sdlc.py
    T=$(mktemp -d); cd $T && git init -q -b main up && cd up && git config user.email a@b && git config user.name a && echo 1 >f && git add f && git commit -qm one && cd .. && git clone -q up w && cd w && git config user.email a@b && git config user.name a && cd ../up && echo 2 >g && git add g && git commit -qm two && cd ../w
    uv run --quiet --script $S pull-base 2>&1 | tail -5; git log --oneline | head -3
    (cd ../up && echo 3 >h && git add h && git commit -qm three); echo dirty >> f
    uv run --quiet --script $S pull-base 2>&1 | tail -5; git log --oneline | head -2
Exit: 0
Output:
        "why": null,
        "command": null
      },
      "line": "  pulled   main to origin's: 1 commit(s), a66f7a5..d1e467e"
    }
    d1e467e two
    a66f7a5 one
        "why": "the main checkout has uncommitted changes to tracked files",
        "command": null
      },
      "line": "  left     main as it is: the main checkout has uncommitted changes to tracked files"
    }
    d1e467e two
    a66f7a5 one
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/683-train-begin-syncs-the-base

