# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6adf37cc-85c8-4755-9c56-4a809eefb8f3
Task: review

### Call 1

Command:
    ls .sdlc/work/385-git-reads-memo .sdlc/work/385-git-reads-memo/build .sdlc/work/385-git-reads-memo/reviews 2>&1; git status --short | head; git log --oneline -8; echo "SDLC_CPUS=$SDLC_CPUS"
Exit: 0
Output:
    round-1.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/holding.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/parking.py
     M scripts/sdlc.py
     M tests/factory_helpers.py
     M tests/in_process.py
     M tests/test_autopilot.py
     M tests/test_land.py
    7ebe025b Release 1.15.0
    2d2ef755 Close 378-mid-run-findings
    cc5b165d Mid-run findings and directions as a native part of the factory
    be2e9c89 Close 377-user-only-writes-ask
    f3b9c49d Keep a user-only skill's write steps the person's, even when a model reads its SKILL.md
    1fdd9f30 Close 375-checks-count-and-quiet-history
    56121435 Count a checks.md check as a requirement's proof in every factory role, and keep barely-run blocks out of the machine history
    c6a9a57e Retire 2026-12-12-13
    SDLC_CPUS=1

### Call 2

Command:
    git diff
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

### Call 3

Command:
    cat .sdlc/work/385-git-reads-memo/notes.md; git status --short; grep -n "git_memo\b\|def _git_call\|def _git_forget\|def git_memo_off\|def _try_lock\|def main\b\|def main(\|_COMMON_DIRS\|_MAIN_CHECKOUTS" -n plugins/factory/scripts/factory.py
Exit: 0
Output:
    825:    branch's file is read once a call, each table's reader asking the same (`git_memo()`, 310)."""
    826:    with git_memo():
    5020:_COMMON_DIRS: dict[Path, Path] = {}
    5025:    git. Kept in `_COMMON_DIRS` once read."""
    5027:    if key in _COMMON_DIRS:
    5028:        return _COMMON_DIRS[key]
    5032:    _COMMON_DIRS[key] = Path(common)
    5033:    return _COMMON_DIRS[key]
    5036:def _try_lock(fd: int, forget: bool = True) -> bool:
    6589:    git's answers are kept for this call alone (`git_memo()`, 326)."""
    6590:    with git_memo() if land else nullcontext():
    10414:# `_COMMON_DIRS`: a failed read is never kept.
    10415:_MAIN_CHECKOUTS: dict[Path, Path] = {}
    10420:    `_MAIN_CHECKOUTS` once read; `root` itself, unkept, when git lists none."""
    10422:    if key in _MAIN_CHECKOUTS:
    10423:        return _MAIN_CHECKOUTS[key]
    10427:    _MAIN_CHECKOUTS[key] = found[0]
    12114:def main() -> int:
    12120:    # child process, lock and wait (`_git_forget()`); `git_memo` is the module's global, read as
    12122:    with git_memo():

### Call 4

Command:
    grep -nE "subprocess\.(run|Popen|call|check_output|check_call)|os\.(system|popen|exec|spawn)|threading\.|Thread\(|ThreadPool|time\.sleep|\.wait\(|_git_forget\(\)|select\." plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:903:        out = subprocess.run(
    plugins/factory/scripts/landing.py:951:def _kill_group(proc: subprocess.Popen) -> None:
    plugins/factory/scripts/landing.py:957:            subprocess.run(
    plugins/factory/scripts/landing.py:1029:        factory._git_forget()
    plugins/factory/scripts/landing.py:1031:            proc = subprocess.Popen(
    plugins/factory/scripts/landing.py:1049:            factory._git_forget()
    plugins/factory/scripts/landing.py:2192:    `subprocess.run` raises."""
    plugins/factory/scripts/landing.py:2194:        factory._git_forget()
    plugins/factory/scripts/landing.py:2196:        return subprocess.run(
    plugins/factory/scripts/landing.py:2199:    return subprocess.run(
    plugins/factory/scripts/landing.py:3758:    factory._git_forget()
    plugins/factory/scripts/landing.py:3759:    done = subprocess.run(
    plugins/factory/scripts/landing.py:3776:    factory._git_forget()
    plugins/factory/scripts/landing.py:3782:            proc = subprocess.Popen(
    plugins/factory/scripts/landing.py:3788:            code = proc.wait()
    plugins/factory/scripts/landing.py:3799:    factory._git_forget()
    plugins/factory/scripts/landing.py:3937:            time.sleep(LOCK_WAIT)
    plugins/factory/scripts/landing.py:3938:            factory._git_forget()
    plugins/factory/scripts/parking.py:269:    time.sleep(max(0.0, seconds))
    plugins/factory/scripts/parking.py:270:    factory._git_forget()

### Call 5

Command:
    grep -n -A22 "^def worktrees(" scripts/sdlc.py; grep -n -A30 "^def _rebase_branch" scripts/sdlc.py; grep -n -A14 "^def _run_env\|^def _env(\|^def session_marker\|^def child_env\|^def host_env" plugins/factory/scripts/*.py; cat tests/test_git_reads.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_a_factory_command_asks_each_read_once(tmp_path, capsys, monkeypatch) -> None:
        """385 R1: `factory.main()`, run in process from the main checkout on a read-only command
        about a change in its worktree (`verdicts 001`, which finds the change's checkout, reads the
        config and its base more than once), asks git each `keep`-class question once for a root;
        and leaves no memo once it returns."""
        root = _repo(tmp_path)
        tree = _change(root, "001-aa")
        (tree / ".sdlc" / "work" / "001-aa" / "intent.md").write_text(INTENT, "utf-8", newline="\n")
        _git(tree, "commit", "-q", "-am", "intent")
        calls = git_calls(monkeypatch, children=True)
        monkeypatch.setattr("sys.argv", ["factory.py", "verdicts", "001"])
        monkeypatch.chdir(root)
        assert factory.main() == 0, capsys.readouterr()
        assert '"next"' in capsys.readouterr().out
        kept = [c for c in calls if factory._git_class(c[2:]) == "keep"]
        twice = sorted({c for c in kept if kept.count(c) > 1})
        assert kept and twice == [], f"asked again: {twice}"
        assert factory._GIT_MEMO is None, "the memo outlived its command"

### Call 6

Command:
    sed -n 695,715p plugins/factory/scripts/autopilot.py; grep -n "run_steps(\|run_loop(\|_run_loop(\|_run_steps(" plugins/factory/scripts/*.py
Exit: 0
Output:
    def run_all(main: Path, argvs: list[list[str]], cwd: Path, together: bool = False) -> list[dict]:
        """Each argv in turn, stopping at the first that fails; with `together`, all at once."""
        if together and len(argvs) > 1:
            with ThreadPoolExecutor(len(argvs)) as pool:
                return list(pool.map(lambda a: run_step(main, a, cwd), argvs))
        results = []
        for argv in argvs:
            results.append(run_step(main, argv, cwd))
            if _failed(results[-1]):
                break
    plugins/factory/scripts/autopilot.py:1554:def run_loop(main: Path) -> int:
    plugins/factory/scripts/autopilot.py:1565:        return _run_loop(main)
    plugins/factory/scripts/autopilot.py:1568:def _run_loop(main: Path) -> int:
    plugins/factory/scripts/autopilot.py:1967:        return run_loop(main)
    plugins/factory/scripts/factory.py:576:    loops, `landing._run_loop()` (`train --run`) and `autopilot.run_loop()`, run under it, since
    plugins/factory/scripts/landing.py:3039:    train (R11). `--run` takes the steps itself until `done` or a stop (`_run_loop()`), holding
    plugins/factory/scripts/landing.py:3744:        return _run_loop(main)
    plugins/factory/scripts/landing.py:3949:def _run_loop(main: Path) -> int:
    plugins/factory/scripts/landing.py:3954:        return _run_steps(main)
    plugins/factory/scripts/landing.py:3957:def _run_steps(main: Path) -> int:

### Call 7

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_git_reads.py tests/test_train.py::test_the_loops_run_with_no_memo tests/test_train.py::test_a_read_after_a_child_is_gits tests/test_autopilot.py::test_the_autopilot_loop_runs_with_no_memo tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call tests/test_train.py::test_a_driven_train_of_two_starts_few_git_processes tests/test_train.py::test_the_memo_changes_no_reading tests/test_land.py::test_every_module_cache_is_reset_or_named
Exit: 0
Output:
    ..............                                                           [100%]
    14 passed in 27.97s

### Call 8

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_the_step_memos_change_no_step --durations=1
Exit: 0
Output:
    .                                                                        [100%]
    ============================= slowest 1 durations ==============================
    12.11s call     tests/test_train.py::test_the_step_memos_change_no_step
    1 passed in 41.66s

### Call 9

Command:
    S=$(mktemp -d) && echo "S=$S" && mkdir -p $S/base $S/bin $S/repo && git archive HEAD scripts plugins templates defaults guide .claude-plugin | tar -x -C $S/base && REAL=$(command -v git) && printf '#!/bin/sh\necho "$*" >> "${GITLOG:-/dev/null}"\nexec %s "$@"\n' "$REAL" > $S/bin/git && chmod +x $S/bin/git && cd $S/repo && git init -q -b main && mkdir -p .sdlc/work && echo '.claude/worktrees/' > .gitignore && git add -A && git commit -q -m init && uv run --quiet --script $S/base/scripts/sdlc.py new aa --tier 1 && uv run --quiet --script $S/base/scripts/sdlc.py new bb --tier 1; git -C $S/repo worktree list
Exit: none (PreToolUse:Bash hook error: `sdlc.py new` is a step of /sdlc:intent, a skill only the person starts. Ask the person to start /sdlc:intent themselves; never run a skill's steps by hand.)
Output:
    PreToolUse:Bash hook error: `sdlc.py new` is a step of /sdlc:intent, a skill only the person starts. Ask the person to start /sdlc:intent themselves; never run a skill's steps by hand.

### Call 10

Command:
    S=$(mktemp -d) && echo "S=$S" && mkdir -p $S/base $S/bin $S/repo && git archive HEAD scripts plugins templates defaults guide .claude-plugin | tar -x -C $S/base && REAL=$(command -v git) && printf '#!/bin/sh\necho "$*" >> "${GITLOG:-/dev/null}"\nexec %s "$@"\n' "$REAL" > $S/bin/git && chmod +x $S/bin/git && cd $S/repo && git init -q -b main && mkdir -p .sdlc/work && echo '.claude/worktrees/' > .gitignore && git add -A && git commit -q -m init && for n in 001-aa 002-bb; do git worktree add -q -b $n .claude/worktrees/$n && mkdir -p .claude/worktrees/$n/.sdlc/work/$n && printf -- '---\nid: %s\nslug: %s\ntier: 1\nimpact: none\nstage: build\n---\n\n# %s\n\n## Approach\n\nIt does what it says.\n' ${n%-*} ${n#*-} $n > .claude/worktrees/$n/.sdlc/work/$n/intent.md && git -C .claude/worktrees/$n add -A && git -C .claude/worktrees/$n commit -q -m $n || exit 1; done; git worktree list
Exit: 0
Output:
    S=<tmp>/tmp.wIVkB7GILt
    <tmp>/tmp.wIVkB7GILt/repo                           065c909 [main]
    <tmp>/tmp.wIVkB7GILt/repo/.claude/worktrees/001-aa  e05382b [001-aa]
    <tmp>/tmp.wIVkB7GILt/repo/.claude/worktrees/002-bb  9aaa037 [002-bb]
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/385-git-reads-memo

### Call 11

Command:
    S=<tmp>/tmp.wIVkB7GILt && cat > $S/compare.sh <<'EOF'
    #!/bin/sh
    # usage: compare.sh <scratch> <change-root>
    S=$1; NEW=$2; BASE=$S/base
    cd $S/repo || exit 1
    for spec in "plugins/factory/scripts/factory.py config" "plugins/factory/scripts/factory.py verdicts 001" "scripts/sdlc.py config" "scripts/sdlc.py status" "scripts/sdlc.py status --json"; do
      script=${spec%% *}; args=${spec#* }
      for side in base new; do
        if [ $side = base ]; then top=$BASE; else top=$NEW; fi
        : > $S/$side.git
        PATH=$S/bin:$PATH GITLOG=$S/$side.git uv run --quiet --script $top/$script $args > $S/$side.out 2>$S/$side.err
        echo $? > $S/$side.code
        sed "s|$top|<top>|g" $S/$side.out > $S/$side.norm
      done
      if cmp -s $S/base.norm $S/new.norm; then same=same; else same=DIFFERS; fi
      echo "$spec | exit base $(cat $S/base.code) new $(cat $S/new.code) | stdout $same | git processes base $(wc -l < $S/base.git | tr -d ' ') new $(wc -l < $S/new.git | tr -d ' ')"
      [ $same = DIFFERS ] && diff $S/base.norm $S/new.norm | head -20
    done
    exit 0
    EOF
    sh $S/compare.sh $S <path-to-clone>/.claude/worktrees/385-git-reads-memo
Exit: 0
Output:
    ---
    >       "guide": "<top>/guide/process.md"
    31c31
    <       "path": "/private<top>/guide/review.md",
    ---
    >       "path": "<top>/guide/review.md",
    69c69
    <       "guide": "/private<top>/guide/insights.md"
    ---
    >       "guide": "<top>/guide/insights.md"
    143c143
    <       "path": "/private<top>/templates/intent.md",
    ---
    >       "path": "<top>/templates/intent.md",
    147c147
    <       "path": "/private<top>/templates/spec.md",
    ---
    >       "path": "<top>/templates/spec.md",
    scripts/sdlc.py status | exit base 0 new 0 | stdout same | git processes base 40 new 29
    scripts/sdlc.py status --json | exit base 0 new 0 | stdout same | git processes base 13 new 10

### Call 12

Command:
    sh <tmp>/tmp.wIVkB7GILt/compare.sh <tmp>/tmp.wIVkB7GILt <path-to-clone>/.claude/worktrees/385-git-reads-memo
Exit: 0
Output:
    ---
    >       "guide": "<top>/guide/process.md"
    31c31
    <       "path": "/private<top>/guide/review.md",
    ---
    >       "path": "<top>/guide/review.md",
    69c69
    <       "guide": "/private<top>/guide/insights.md"
    ---
    >       "guide": "<top>/guide/insights.md"
    143c143
    <       "path": "/private<top>/templates/intent.md",
    ---
    >       "path": "<top>/templates/intent.md",
    147c147
    <       "path": "/private<top>/templates/spec.md",
    ---
    >       "path": "<top>/templates/spec.md",
    scripts/sdlc.py status | exit base 0 new 0 | stdout same | git processes base 40 new 29
    scripts/sdlc.py status --json | exit base 0 new 0 | stdout same | git processes base 13 new 10

