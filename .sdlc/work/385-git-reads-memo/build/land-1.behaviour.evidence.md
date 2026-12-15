# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9802cf7a-8b60-488e-ab74-8b422bb52a46
Task: land-review

### Call 1

Command:
    ls .sdlc/work/385-git-reads-memo .sdlc/work/385-git-reads-memo/build .sdlc/work/385-git-reads-memo/reviews; git diff --stat 475228b5a1b0fb28a11a962478d2a9421e09db2f...HEAD; echo SDLC_CPUS=$SDLC_CPUS
Exit: 0
Output:
     .sdlc/work/385-git-reads-memo/runs/spec-draft.md   |  90 ++++
     .../work/385-git-reads-memo/runs/spec-questions.md |  14 +
     .../385-git-reads-memo/runs/spec-writer.sessions   |   1 +
     .sdlc/work/385-git-reads-memo/runs/step.md         |   6 +
     .sdlc/work/385-git-reads-memo/spec.md              |  90 ++++
     plugins/factory/scripts/autopilot.py               |  25 +-
     plugins/factory/scripts/factory.py                 | 122 ++++--
     plugins/factory/scripts/holding.py                 |   4 +-
     plugins/factory/scripts/landing.py                 |  35 +-
     plugins/factory/scripts/parking.py                 |   4 +-
     scripts/sdlc.py                                    |  76 ++--
     tests/factory_helpers.py                           |   7 +-
     tests/in_process.py                                |  32 +-
     tests/test_autopilot.py                            |  24 ++
     tests/test_git_reads.py                            | 464 +++++++++++++++++++++
     tests/test_land.py                                 |  13 +-
     tests/test_round_tests.py                          |   4 +-
     tests/test_train.py                                | 118 +++++-
     61 files changed, 3508 insertions(+), 103 deletions(-)
    SDLC_CPUS=1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/385-git-reads-memo/.sdlc/work/385-git-reads-memo; cat intent.md spec.md checks.md decisions.md; cat build/land-1.gate.md | head -40; tail -30 build/land-1.gate.md; cat reviews/round-1/behaviour.md reviews/round-2/behaviour.md
Exit: 0
Output:
    subprocesses, 99% of them `git`; system CPU (3,010 s) is nearly double user CPU (1,583 s), the cost
    of forking the test process for each one. Most of them ask a question the same command has already
    asked: `_all_checkouts()` runs `worktree list --porcelain` 26k times, `_base()` `rev-parse --verify
    <base>` 15k, `_slot_dir()` `rev-parse --git-common-dir` 14.5k (an answer that never changes for a
    checkout), `_rebase_branch()` under `change_dirs()` 12k, and `_base_factory()` reads
    `<base>:.sdlc/factory.toml` afresh for each of its seven readers (`_mode`, `_land`, `_ui`, `_park`,
    `_gate_jobs`, `_machine`, `_load_config`), 9k. `factory.py`'s `git_memo()` already keeps git's
    read-only answers for a span and empties them on a write, but only `factory.py:803` and `:6543`
    open it, and `sdlc.py` has nothing like it beyond `_TRUNKS` and `_MAIN_ROOTS`. Two tests,
    `test_a_train_of_three_lands_as_three_closes` and `test_the_step_memos_change_no_step`, run
    3,161 git commands between them, 22 of their 24.5 s; the slowest tests take 14–16 s alone and
    38 s under the parallel run's contention. A real factory run pays the same cost on every step.

    ## Outcome

    - A factory command asks git each read-only question once while nothing has written, and a
      `sdlc.py` command reads its change folders, its base and its common dir once.
    - A whole-suite `-n auto` run, measured as the 2026-12-15 baseline was, starts markedly fewer git
    ...
    </persisted-output>

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/385-git-reads-memo && git diff 475228b5a1b0fb28a11a962478d2a9421e09db2f...HEAD -- plugins scripts tests/in_process.py; head -30 .sdlc/work/385-git-reads-memo/build/land-1.gate.md; grep -n "Scope\|passed\|failed" .sdlc/work/385-git-reads-memo/build/land-1.gate.md
Exit: 0
Output:
         """One command of `factory.py`, as a subprocess under the run's env: its `argv`, exit
    -    (`code`), JSON (`out`) and stderr (`said`). The one place the loop starts a process."""
    +    (`code`), JSON (`out`) and stderr (`said`). The one place the loop starts a process; the memo
    +    is emptied before it starts (385 R2), though the loop runs with none (`git_memo_off()`)."""
    +    factory._git_forget()
         done = subprocess.run(
             [sys.executable, str(factory.FACTORY_SCRIPT), *argv], cwd=cwd, env=_env(main),
             capture_output=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
    @@ -1346,11 +1350,9 @@ def pushed(main: Path, name: str) -> bool:
                     if ln.split(" ", 1)[-1] == f"{factory.CLOSE_PREFIX}{name}"), None)  # fmt: skip
         if not sha:
             return False
    -    done = subprocess.run(
    -        ["git", "-C", str(main), "merge-base", "--is-ancestor", sha, upstream],
    -        capture_output=True, encoding="utf-8", env=factory.git_env(),
    -    )  # fmt: skip
    -    return done.returncode == 0
    +    # Its exit alone answers, read through the factory's one git runner (385 R2).
    ...
    </persisted-output>

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/385-git-reads-memo && cat .sdlc/work/385-git-reads-memo/notes.md; grep -nE "subprocess\.(run|Popen|call|check_call|check_output)|os\.system|os\.popen|os\.spawn|time\.sleep|\.wait\(|\.join\(\)|flock\(|locking\(" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:11513:        proc.wait(timeout=STOP_GRACE)
    plugins/factory/scripts/factory.py:11516:    proc.wait()
    plugins/factory/scripts/factory.py:11597:def _up(proc: subprocess.Popen, host: str, port: int, timeout: float) -> tuple[str | None, bool]:
    plugins/factory/scripts/factory.py:11612:        time.sleep(0.2)
    plugins/factory/scripts/factory.py:11623:) -> tuple[subprocess.Popen | None, int | None]:
    plugins/factory/scripts/factory.py:11657:            proc = subprocess.Popen(
    plugins/factory/scripts/factory.py:11712:                    done = subprocess.run(
    plugins/factory/scripts/holding.py:680:    time.sleep(max(0.0, seconds))
    plugins/factory/scripts/landing.py:903:        out = subprocess.run(
    plugins/factory/scripts/landing.py:951:def _kill_group(proc: subprocess.Popen) -> None:
    plugins/factory/scripts/landing.py:957:            subprocess.run(
    plugins/factory/scripts/landing.py:1031:            proc = subprocess.Popen(
    plugins/factory/scripts/landing.py:2192:    `subprocess.run` raises."""
    plugins/factory/scripts/landing.py:2196:        return subprocess.run(
    plugins/factory/scripts/landing.py:2199:    return subprocess.run(
    plugins/factory/scripts/landing.py:3759:    done = subprocess.run(
    plugins/factory/scripts/landing.py:3782:            proc = subprocess.Popen(
    plugins/factory/scripts/landing.py:3788:            code = proc.wait()
    plugins/factory/scripts/landing.py:3937:            time.sleep(LOCK_WAIT)
    plugins/factory/scripts/parking.py:269:    time.sleep(max(0.0, seconds))

### Call 5

Command:
    mktemp -d
Exit: 0
Output:
    <tmp>/tmp.mtKE1VYzOv

### Call 6

Command:
    S=<tmp>/tmp.mtKE1VYzOv
    S=$(cd $S && pwd -P)
    mkdir -p $S/base $S/bin
    W=<path-to-clone>/.claude/worktrees/385-git-reads-memo
    git -C $W archive 475228b5a1b0fb28a11a962478d2a9421e09db2f scripts plugins templates defaults guide .claude-plugin | tar -x -C $S/base
    cat > $S/bin/git <<EOF
    #!/bin/sh
    echo "\$*" >> "\${GITLOG:-/dev/null}"
    exec $(command -v git) "\$@"
    EOF
    chmod +x $S/bin/git
    cat > $S/compare.sh <<'EOF'
    #!/bin/sh
    # usage: compare.sh <scratch> <change-checkout>
    S=$1; W=$2; export PYTHONDONTWRITEBYTECODE=1
    R=$S/repo; rm -rf "$R"; mkdir -p "$R"; cd "$R" || exit 1
    git init -q -b main .; git config user.email t@example.com; git config user.name t
    mkdir -p .sdlc; printf '[git]\nbase = "main"\n' > .sdlc/config.toml
    printf '.claude/\n' > .gitignore
    git add -A; git commit -qm init
    for n in 001-reopen-drafts 002-sort-drafts 003-tag-drafts; do
      git worktree add -q -b change/$n .claude/worktrees/$n main 2>/dev/null
      d=.claude/worktrees/$n/.sdlc/work/$n; mkdir -p $d
      printf -- '---\nid: %s\nslug: %s\ntier: 1\nstage: intent\n---\n\n# %s\n\n## Problem\n\nx\n' "${n%%-*}" "${n#*-}" "${n%%-*}" > $d/intent.md
      git -C .claude/worktrees/$n add -A; git -C .claude/worktrees/$n commit -qm "intent $n"
    done
    # leave 003 stopped mid-rebase (detached HEAD)
    echo base > clash.txt; git add clash.txt; git commit -qm base-clash
    ( cd .claude/worktrees/003-tag-drafts && echo mine > clash.txt && git add clash.txt && git commit -qm mine && git rebase main >/dev/null 2>&1 )
    git -C .claude/worktrees/003-tag-drafts status | head -1
    run() { # label script-root script args...
      side=$1; root=$2; script=$3; shift 3
      GITLOG=$S/$side.log; export GITLOG; : > "$GITLOG"
      PATH=$S/bin:$PATH uv run --quiet --script "$root/$script" "$@" > $S/$side.out 2>&1
      echo "$?" > $S/$side.code
    }
    for c in "F config" "F verdicts 001" "F verdicts 003" "S config" "S status" "S status --json" "S vet 001"; do
      set -- $c; k=$1; shift
      if [ $k = F ]; then p=plugins/factory/scripts/factory.py; else p=scripts/sdlc.py; fi
      run base "$S/base" $p "$@"; run new "$W" $p "$@"
      sed "s#$S/base#PLUGIN#g" $S/base.out > $S/a; sed "s#$W#PLUGIN#g" $S/new.out > $S/b
      if cmp -s $S/a $S/b; then same=same; else same=DIFFERS; fi
      echo "$p $*: exit $(cat $S/base.code)->$(cat $S/new.code), git $(wc -l < $S/base.log | tr -d ' ')->$(wc -l < $S/new.log | tr -d ' '), output $same ($(wc -l < $S/b | tr -d ' ') lines)"
      [ $same = DIFFERS ] && diff $S/a $S/b
    done
    for f in status; do PATH=$S/bin:$PATH uv run --quiet --script "$W/scripts/sdlc.py" $f; done
    EOF
    echo ok $S
Exit: 0
Output:
    ok <tmp>/tmp.mtKE1VYzOv

### Call 7

Command:
    sh <tmp>/tmp.mtKE1VYzOv/compare.sh <tmp>/tmp.mtKE1VYzOv <path-to-clone>/.claude/worktrees/385-git-reads-memo
Exit: 0
Output:
    scripts/sdlc.py vet 001: exit 2->2, git 0->0, output same (4 lines)
    <tmp>/tmp.mtKE1VYzOv/repo/.sdlc/work — 0 open, 0 total   today: 2026-12-15

    ■ Planned: 0

    ■ Designing: 0

    ■ Building: 0

    ■ Ready: 0

    ■ Landing: 0

    ■ Setup: no record of the plugin version that set this repo up (now 1.15.0)  /sdlc:setup

    ■ Problems: 0
        none ✅

    ■ Needs you: 0
        nothing

### Call 8

Command:
    R=<tmp>/tmp.mtKE1VYzOv/repo; git -C $R worktree list; find $R/.claude -name intent.md; cat $R/../new.out | head -30
Exit: 0
Output:
    <tmp>/tmp.mtKE1VYzOv/repo                                      39732f5 [main]
    <tmp>/tmp.mtKE1VYzOv/repo/.claude/worktrees/001-reopen-drafts  c615fbe [change/001-reopen-drafts]
    <tmp>/tmp.mtKE1VYzOv/repo/.claude/worktrees/002-sort-drafts    7dba19d [change/002-sort-drafts]
    <tmp>/tmp.mtKE1VYzOv/repo/.claude/worktrees/003-tag-drafts     91af9b2 (detached HEAD)
    <tmp>/tmp.mtKE1VYzOv/repo/.claude/worktrees/003-tag-drafts/.sdlc/work/003-tag-drafts/intent.md
    <tmp>/tmp.mtKE1VYzOv/repo/.claude/worktrees/002-sort-drafts/.sdlc/work/002-sort-drafts/intent.md
    <tmp>/tmp.mtKE1VYzOv/repo/.claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts/intent.md
    usage: sdlc.py [-h]
                   {status,new,vet,ship,next,undone,bugs,inbox-commit,intake,closes,preflight,mark-triaged,needs-info,next-entry,nits,groups,checks,findings,accept,gate,cases,run-cases,drop,upgrade,base,resolve,close,sync,lookup,config,readines
                   ...
    sdlc.py: error: unrecognized arguments: 001

### Call 9

Command:
    cd <tmp>/tmp.mtKE1VYzOv && sed -i '' -e 's#-b change/\$n #-b $n #' -e 's#"S vet 001"#"S vet" "S next"#' compare.sh && sh ./compare.sh "$PWD" <path-to-clone>/.claude/worktrees/385-git-reads-memo
Exit: 0
Output:
        ⚠  .claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts: missing created:
        ⚠  .claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts: missing updated:
        ⚠  .claude/worktrees/002-sort-drafts/.sdlc/work/002-sort-drafts: stage must be one of plan|spike|design|build|test|ship|shipped|dropped, got 'intent'
        ⚠  .claude/worktrees/002-sort-drafts/.sdlc/work/002-sort-drafts: missing created:
        ⚠  .claude/worktrees/002-sort-drafts/.sdlc/work/002-sort-drafts: missing updated:
        ⚠  .claude/worktrees/003-tag-drafts/.sdlc/work/003-tag-drafts: stage must be one of plan|spike|design|build|test|ship|shipped|dropped, got 'intent'
        ⚠  .claude/worktrees/003-tag-drafts/.sdlc/work/003-tag-drafts: missing created:
        ⚠  .claude/worktrees/003-tag-drafts/.sdlc/work/003-tag-drafts: missing updated:

    ■ Needs you: 3
        001  T1 ?           ?  reopen-drafts                intent  · behind main by 1: /sdlc:ship brings it up to date  · touched 0m ago
                                  001
                                  needs you: fix: stage must be one of plan|spike|design|build|test|ship|shipped|dropped, got 'intent', fix: missing created:, fix: missing updated:
        002  T1 ?           ?  sort-drafts                  intent  · behind main by 1: /sdlc:ship brings it up to date  · touched 0m ago
                                  002
                                  needs you: fix: stage must be one of plan|spike|design|build|test|ship|shipped|dropped, got 'intent', fix: missing created:, fix: missing updated:
        003  T1 ?           ?  tag-drafts                   intent  · behind main by 1: /sdlc:ship brings it up to date  · touched 0m ago
                                  003
                                  needs you: fix: stage must be one of plan|spike|design|build|test|ship|shipped|dropped, got 'intent', fix: missing created:, fix: missing updated:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/385-git-reads-memo

### Call 10

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_git_reads.py tests/test_train.py::test_the_loops_run_with_no_memo tests/test_train.py::test_a_read_after_a_child_is_gits tests/test_autopilot.py::test_the_autopilot_loop_runs_with_no_memo tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call tests/test_train.py::test_a_driven_train_of_two_starts_few_git_processes tests/test_train.py::test_the_memo_changes_no_reading tests/test_land.py::test_every_module_cache_is_reset_or_named
Exit: 0
Output:
    ................                                                         [100%]
    16 passed in 57.13s

### Call 11

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_the_step_memos_change_no_step --durations=1
Exit: 0
Output:
    .                                                                        [100%]
    ============================= slowest 1 durations ==============================
    12.00s call     tests/test_train.py::test_the_step_memos_change_no_step
    1 passed in 12.12s

### Call 12

Command:
    sh <tmp>/tmp.mtKE1VYzOv/compare.sh <tmp>/tmp.mtKE1VYzOv <path-to-clone>/.claude/worktrees/385-git-reads-memo
Exit: 0
Output:
        ⚠  .claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts: stage must be one of plan|spike|design|build|test|ship|shipped|dropped, got 'intent'
        ⚠  .claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts: missing created:
        ⚠  .claude/worktrees/001-reopen-drafts/.sdlc/work/001-reopen-drafts: missing updated:
        ⚠  .claude/worktrees/002-sort-drafts/.sdlc/work/002-sort-drafts: stage must be one of plan|spike|design|build|test|ship|shipped|dropped, got 'intent'
        ⚠  .claude/worktrees/002-sort-drafts/.sdlc/work/002-sort-drafts: missing created:
        ⚠  .claude/worktrees/002-sort-drafts/.sdlc/work/002-sort-drafts: missing updated:
        ⚠  .claude/worktrees/003-tag-drafts/.sdlc/work/003-tag-drafts: stage must be one of plan|spike|design|build|test|ship|shipped|dropped, got 'intent'
        ⚠  .claude/worktrees/003-tag-drafts/.sdlc/work/003-tag-drafts: missing created:
        ⚠  .claude/worktrees/003-tag-drafts/.sdlc/work/003-tag-drafts: missing updated:

    ■ Needs you: 3
        001  T1 ?           ?  reopen-drafts                intent  · behind main by 1: /sdlc:ship brings it up to date  · touched 0m ago
                                  001
                                  needs you: fix: stage must be one of plan|spike|design|build|test|ship|shipped|dropped, got 'intent', fix: missing created:, fix: missing updated:
        002  T1 ?           ?  sort-drafts                  intent  · behind main by 1: /sdlc:ship brings it up to date  · touched 0m ago
                                  002
                                  needs you: fix: stage must be one of plan|spike|design|build|test|ship|shipped|dropped, got 'intent', fix: missing created:, fix: missing updated:
        003  T1 ?           ?  tag-drafts                   intent  · behind main by 1: /sdlc:ship brings it up to date  · touched 0m ago
                                  003
                                  needs you: fix: stage must be one of plan|spike|design|build|test|ship|shipped|dropped, got 'intent', fix: missing created:, fix: missing updated:

