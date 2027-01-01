# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b82a42bf-61af-47fe-a4d8-ed177a0bf0cb
Task: review

### Call 1

Command:
    cd .sdlc/work/833-base-branch-missing-or-asked-twice && ls && cat intent.md && cat spec.md 2>/dev/null | head -80 && cat checks.md 2>/dev/null; ls build; git log --oneline -5; git diff --stat be3896a149964c74d9a07a42b27c0bcdb47c153e HEAD
Exit: 0
Output:
    - a base branch made during the command is found;
    - `_docs_lists_at()` for a missing branch, a branch with no config, and one with a config that won't
      parse;
    - a worktree naming its own `docs.product` still gets it;
    - the number of git processes `preflight` starts from a worktree;
    - the board gives the new base after a rename, with no restart.

    Turned down, as the design notes say: a second reader of the config for the docs keys, keeping the
    cache between the tests' in-process calls, and naming the base in every test repo.
    base-shots.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md
    be3896a14 Close 813-save-questions-for-the-retrospective
    4de9d7f14 A repo saves its own questions, and the retrospective answers them
    85bb37a62 Close 814-one-reading-of-who-made-each-edit
    05637d5a5 One module says which patch round made each edit
    474d5c8e1 Close 820-landing-tests-check-one-answer-directly

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/833-base-branch-missing-or-asked-twice && head -20 .sdlc/work/833-base-branch-missing-or-asked-twice/build/round-1.gate.md; git status --short | head; git diff --stat be3896a14 | tail -12
    d=$(mktemp -d) && r=$(mktemp -d) && cd $r && git init -q -b feature . && git config user.email a@b && git config user.name n && echo x>f && git add f && git commit -qm x && for c in "retro" "retro --report" "retro --insights"; do uv run --quiet --script <path-to-clone>/.claude/worktrees/833-base-branch-missing-or-asked-twice/scripts/sdlc.py $c >/tmp/o.txt 2>/tmp/e.txt; echo "$c exit $?"; tail -3 /tmp/e.txt; done
Exit: 0
Output:
     M tests/test_retro.py
    ?? .sdlc/work/
     scripts/board.py                |   5 +-
     scripts/retro.py                |   4 +-
     scripts/sdlc.py                 |  37 +++++++++++----
     tests/test_board.py             |  15 ++++++
     tests/test_config_resolution.py | 100 ++++++++++++++++++++++++++++++++++++++++
     tests/test_preflight.py         |  85 ++++++++++++++++++++++++++++++++++
     tests/test_retro.py             |  31 +++++++++++++
     7 files changed, 265 insertions(+), 12 deletions(-)
    retro exit 0
    retro --report exit 2
                   {status,new,checkout,vet,ship,next,undone,bugs,entries,inbox-commit,intake,closes,preflight,mark-triaged,needs-info,next-entry,nits,groups,checks,findings,accept,gate,cases,run-cases,drop,upgrade,base,pull-base,resolve,close,
                   ...
    sdlc.py: error: argument cmd: invalid choice: 'retro --report' (choose from status, new, checkout, vet, ship, next, undone, bugs, entries, inbox-commit, intake, closes, preflight, mark-triaged, needs-info, next-entry, nits, groups, checks,
    retro --insights exit 2
                   {status,new,checkout,vet,ship,next,undone,bugs,entries,inbox-commit,intake,closes,preflight,mark-triaged,needs-info,next-entry,nits,groups,checks,findings,accept,gate,cases,run-cases,drop,upgrade,base,pull-base,resolve,close,
                   ...
    sdlc.py: error: argument cmd: invalid choice: 'retro --insights' (choose from status, new, checkout, vet, ship, next, undone, bugs, entries, inbox-commit, intake, closes, preflight, mark-triaged, needs-info, next-entry, nits, groups, checks
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/833-base-branch-missing-or-asked-twice

### Call 3

Command:
    W=$PWD; o=$(mktemp -d); git archive be3896a14 | tar -x -C $o; r=$(mktemp -d); cd $r && git init -q -b feature . && git config user.email a@b && git config user.name n && echo x>f && git add f && git commit -qm x
    for s in $o $W; do echo "== $s"; for a in "" "--report" "--insights"; do uv run --quiet --script $s/scripts/sdlc.py retro $a >/tmp/o.txt 2>/tmp/e.txt; echo "retro $a exit $?"; tail -2 /tmp/e.txt; done; done
    uv run --quiet --script $W/scripts/sdlc.py retro --report 2>&1 | grep -i -m5 -E "workaround|null|reason"
Exit: 0
Output:
    == <tmp>/tmp.GiK96YxLRp
    retro  exit 1
                   ^^^^^^^^^^^
    TypeError: expected str, bytes or os.PathLike object, not NoneType
    retro --report exit 1
                   ^^^^^^^^^^^
    TypeError: expected str, bytes or os.PathLike object, not NoneType
    retro --insights exit 1
                   ^^^^^^^^^^^
    TypeError: expected str, bytes or os.PathLike object, not NoneType
    == <path-to-clone>/.claude/worktrees/833-base-branch-missing-or-asked-twice
    retro  exit 0
    retro --report exit 0
    retro --insights exit 0
    - Unmeasured signals: findings caught at ship vs. found later; a test a newer one repeats; a test that passes for the wrong reason; an approver's settled call the person overturned; a factory stop that cleared with nothing changed; a change
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/833-base-branch-missing-or-asked-twice

### Call 4

Command:
    uv run --quiet --script $PWD/scripts/sdlc.py retro --help >/dev/null; cd $(mktemp -d) && git init -q -b feature . && git config user.email a@b && git config user.name n && echo x>f && git add f && git commit -qm x && uv run --quiet --script <path-to-clone>/.claude/worktrees/833-base-branch-missing-or-asked-twice/scripts/sdlc.py retro --json 2>&1 | grep -i -B1 -A3 workaround | head -20; cd <path-to-clone>/.claude/worktrees/833-base-branch-missing-or-asked-twice && uv run --group dev pytest -q -n 2 tests/test_retro.py -k "base" 2>&1 | tail -3
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed in 4.17s

