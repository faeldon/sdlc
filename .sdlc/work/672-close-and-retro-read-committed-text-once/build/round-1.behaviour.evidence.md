# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 51c4ee1b-42aa-435d-9429-58dd495755b1
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/672-close-and-retro-read-committed-text-once/.sdlc/work/672-close-and-retro-read-committed-text-once && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null; cat build/round-1.gate.md | head -30; cat checks.md 2>/dev/null; git log --oneline -5; git diff --stat $(git merge-base HEAD main)..HEAD | tail -20
Exit: 0
Output:
    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    Close and the retrospective ask git for the same committed text many times in one command. Counted
    in the test run measured on 2026-12-29 (575,352 child processes, about 10 ms each):

    - **Close** (`scripts/closing.py`, 72,485 processes a run). The register is read twice in a row:
      `register_plan()` reads it, then the plan it calls reads it again (2,562 of
      `register_file.py:read`'s 5,964). A change's `intent.md` is read from its branch up to ten times
      in one close, one file per process. `_step_delete_branch` asks `rev-parse --verify` one ref at a
      time (2,450). `_pr_register` plans twice.
    - **The retrospective's records** (`scripts/retro.py`, 26,712). Every record and doc blob is its
      own `git show` (7,124), most of them for paths the commit doesn't hold, because readers are
      handed a per-file `show(rel)`.
    - **The history walk.** `closed_changes()` starts three git processes per landed change (8,321,
      with `_change_base` 4,443 beside it), and `_release_of` runs `git tag --contains` per change.
    ...
    </persisted-output>

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/672-close-and-retro-read-committed-text-once && cat .sdlc/work/672-*/spec.md | head -120; head -30 .sdlc/work/672-*/build/round-1.gate.md; ls .sdlc/work/672-*/checks.md; git status --short | head; git diff --stat $(git merge-base HEAD main) | tail -15
Exit: 0
Output:
     M scripts/closing.py
     M scripts/retro.py
     M scripts/sdlc.py
     M tests/test_archive.py
     M tests/test_register_lands.py
     M tests/test_release.py
     M tests/test_retro.py
     M tests/test_retro_hosts.py
     M tests/test_train.py
    ?? .sdlc/work/672-close-and-retro-read-committed-text-once/
     scripts/closing.py           | 248 ++++++++++++++++++++++--------------
     scripts/retro.py             |  91 ++++++++++++--
     scripts/sdlc.py              | 192 ++++++++++++++++++++++------
     tests/test_archive.py        | 143 +++++++++++++++++++++
     tests/test_register_lands.py |  85 ++++++++++++-
     tests/test_release.py        | 139 ++++++++++++++++++++
     tests/test_retro.py          | 292 ++++++++++++++++++++++++++++++++++++++++++-
     tests/test_retro_hosts.py    |   3 +-
     tests/test_train.py          |   4 +-
     9 files changed, 1038 insertions(+), 159 deletions(-)

### Call 3

Command:
    git diff -U0 tests | grep -E '^\+def test_' | sed 's/(.*//;s/+def //' | tr '\n' ' '; echo; grep -n "GIT_PER_CHANGE =" tests/test_retro.py; git diff -U0 tests/test_retro.py | grep GIT_PER
Exit: 0
Stages: 0 0
Output:
    test_delete_branch_lists_its_refs_in_one_reading test_close_reads_its_intent_and_entries_once_after_the_merge test_close_s_own_moments_stay_their_own_reads test_the_kept_reads_change_no_byte_of_the_close_commit test_register_plan_reads_the_
    8854:GIT_PER_CHANGE = 16
    -GIT_PER_CHANGE = 42
    +GIT_PER_CHANGE = 16

### Call 4

Command:
    SDLC_CPUS=2 timeout 800 uv run --group dev pytest -q -n 2 tests/test_archive.py -k "delete_branch_lists or reads_its_intent or own_moments or no_byte" tests/test_register_lands.py -k "reads_the_register_once or read_then_planned or plans_once or delete_branch_lists or reads_its_intent or own_moments or no_byte" tests/test_release.py tests/test_retro.py -k "reads_the_register_once or read_then_planned or plans_once or delete_branch_lists or reads_its_intent or own_moments or no_byte or walk_ or read_record or placed_by or batch or git_reads_grow or repeats_no_kept or memo_changes" 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..............................                                           [100%]
    30 passed in 13.98s

### Call 5

Command:
    python3 -I - <<'E'
    import importlib.util,subprocess,sys
    sys.path.insert(0,"scripts")
    s=importlib.util.spec_from_file_location("sdlc","scripts/sdlc.py");m=importlib.util.module_from_spec(s)
    try:
        s.loader.exec_module(m)
    except Exception as e: print("load",e)
    from pathlib import Path
    r=Path(".")
    specs=["HEAD:AGENTS.md","HEAD:nope","HEAD:scripts","nosuch:x","HEAD:LICENSE"]
    b=m._blobs(r,specs)
    for sp in specs:
        print(sp, b[sp]==m._git(r,"show",sp) if sp in b else "absent")
    E
Exit: 1
Output:
    load No module named 'frontmatter'
    Traceback (most recent call last):
      File "<stdin>", line 10, in <module>
    AttributeError: module 'sdlc' has no attribute '_blobs'

### Call 6

Command:
    cat > /tmp/blobcheck.py <<'E'
    import importlib.util,sys
    from pathlib import Path
    sys.path.insert(0,"scripts")
    s=importlib.util.spec_from_file_location("sdlc","scripts/sdlc.py");m=importlib.util.module_from_spec(s)
    sys.modules["sdlc"]=m
    s.loader.exec_module(m)
    r=Path(".")
    specs=["HEAD:AGENTS.md","HEAD:nope","HEAD:scripts","nosuch:x","HEAD:LICENSE"]
    b=m._blobs(r,specs)
    for sp in specs:
        print(sp, b[sp]==m._git(r,"show",sp))
    print(m._blobs(r,[]))
    E
    uv run --group dev python /tmp/blobcheck.py 2>&1 | tail -10
Exit: 0
Stages: 0 0
Output:
    HEAD:AGENTS.md True
    HEAD:nope True
    HEAD:scripts True
    nosuch:x True
    HEAD:LICENSE True
    {}

