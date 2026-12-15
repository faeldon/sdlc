# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e61882ac-a80f-44ae-81d9-c1992aff3831
Task: review

### Call 1

Command:
    ls .sdlc/work/385-git-reads-memo .sdlc/work/385-git-reads-memo/* && git log --oneline -6 && git status --short && echo $SDLC_CPUS
Exit: 0
Output:
    2d2ef755 Close 378-mid-run-findings
    cc5b165d Mid-run findings and directions as a native part of the factory
    be2e9c89 Close 377-user-only-writes-ask
    f3b9c49d Keep a user-only skill's write steps the person's, even when a model reads its SKILL.md
    1fdd9f30 Close 375-checks-count-and-quiet-history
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
     M tests/test_round_tests.py
     M tests/test_train.py
    ?? .sdlc/work/385-git-reads-memo/
    ?? tests/test_git_reads.py
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/385-git-reads-memo/.sdlc/work/385-git-reads-memo && cat intent.md spec.md checks.md decisions.md build/round-2.gate.md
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
    cat tests/test_git_reads.py; cat .sdlc/work/385-git-reads-memo/build/round-2.md; ls .sdlc/work/385-git-reads-memo/reviews/round-1; cat .sdlc/work/385-git-reads-memo/reviews/round-1/behaviour.md; cat .sdlc/work/385-git-reads-memo/notes.md
Exit: 0
Output:
    | Train of two, `test ! -f bb.txt`, to `done` | before | after |
    |---|---|---|
    | driven by `drive_train()` (R11's shape) | 593 | 535 |
    | taken by `train --run` | 648 | 569 |

    Where the rest goes: the driver calls each step's `cmd_*` by itself, so `main()`'s memo never
    reaches it; under `train --run` each of the 15 steps is a process of its own, and even a memo that
    nothing ever emptied would save only 91 more reads within those steps (569 → 478). Half the base's
    count, R11's bar, is out of reach for any memo: see the decision raised in this build's report.

    ## Left for later

    - [ ] `closing.py`'s `_lock_path()` and `board.py` read `--git-common-dir` themselves rather than
      through `sdlc.git_common_dir()`; R9 named `sdlc.py` alone. Cheap to route through it.
    - [ ] `test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait`'s first and third
      cases read `BASH_DEFAULT_TIMEOUT_MS`/`BASH_MAX_TIMEOUT_MS` from the environment they run in, so
      they fail inside a factory agent session, which has both raised. They pass with both unset.
      The test should clear them itself.
    - [ ] `STEP_GIT_BOUND` (175) left as it was: the driver's steps don't reach `main()`, so this change
      barely moves that figure.

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/385-git-reads-memo && diff .sdlc/work/385-git-reads-memo/build/round-1.files .sdlc/work/385-git-reads-memo/build/round-2.files
Exit: 0
Output:
    10c10
    < 1dde1742149e530fed360aabe454dff10c0990faab25d89c9937f90fc8601b9a  tests/test_git_reads.py
    ---
    > c9785344286faabae781ebe454a0e5eda945c45d14781d5e313d5ee287dd451e  tests/test_git_reads.py

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/385-git-reads-memo && uv run --group dev pytest -q -p no:cacheprovider tests/test_git_reads.py
Exit: 0
Output:
    .........                                                                [100%]
    9 passed in 31.56s

### Call 6

Command:
    grep -n "_git_forget()\|_stop(proc\|subprocess.Popen\|^def \|^    def " plugins/factory/scripts/landing.py | grep -B6 "git_forget\|Popen" ; grep -n "_stop(\|subprocess.Popen" -A2 plugins/factory/scripts/factory.py
Exit: 0
Output:
    --
    11597:def _up(proc: subprocess.Popen, host: str, port: int, timeout: float) -> tuple[str | None, bool]:
    11598-    """Whether the server `proc` came up on `port`: (None, False) once it answers, else why not and
    11599-    whether the port was lost (`_lost()`, for every way the server ended). A port that answers
    --
    11623:) -> tuple[subprocess.Popen | None, int | None]:
    11624-    """Start `[ui] serve` on a free port and wait until it answers, up to `SERVE_TRIES` times: a
    11625-    port another process took between `_free_port()` and the serve (it already answers, or won't
    --
    11657:            proc = subprocess.Popen(
    11658-                _sh(record["serve"]), cwd=root, stdin=subprocess.DEVNULL, stdout=sink,
    11659-                stderr=subprocess.STDOUT, env=child_env(), **group,
    --
    11667:        _stop(proc)
    11668-        _git_forget()
    11669-        record["problem"] = why
    --
    11730:                _stop(proc)
    11731-                _git_forget()  # the server has ended (385 R2)
    11732-    if record["problem"]:

### Call 7

Command:
    S=$(mktemp -d) && cat > "$S/mutate.py" <<'EOF'
    import shutil, subprocess, sys
    from pathlib import Path

    src, tmp = Path(sys.argv[1]), Path(sys.argv[2])
    dst = tmp / "copy"
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns(".git", ".claude", ".venv", "__pycache__", ".sdlc", ".pytest_cache", ".ruff_cache"))


    def drop(rel, after, index_from_after):
        path = dst / rel
        original = path.read_text(encoding="utf-8")
        lines = original.split("\n")
        start = next(i for i, l in enumerate(lines) if after in l)
        seen = [i for i in range(start, len(lines)) if lines[i].strip().split("  #")[0] in ("_git_forget()", "factory._git_forget()")]
        i = seen[index_from_after]
        indent = lines[i][: len(lines[i]) - len(lines[i].lstrip())]
        lines[i] = indent + "pass"
        path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
        return path, original, i + 1


    cases = [
        ("plugins/factory/scripts/landing.py", "def _run_group(", 1),
        ("plugins/factory/scripts/landing.py", "def run_probe(", 1),
        ("plugins/factory/scripts/factory.py", "def _stop(proc", None),
    ]
    serve = [l for l in (dst / "plugins/factory/scripts/factory.py").read_text(encoding="utf-8").split("\n")]
    stops = [i for i, l in enumerate(serve) if l.strip() == "_stop(proc)"]
    print("stops at", [i + 1 for i in stops])
    todo = [("plugins/factory/scripts/landing.py", "def _run_group(", 1), ("plugins/factory/scripts/landing.py", "def run_probe(", 1)]
    tests = "tests/test_git_reads.py"


    def run(label):
        r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", tests, "-k", "child or popen"], cwd=dst, capture_output=True, encoding="utf-8")
        failed = [l for l in r.stdout.splitlines() if l.startswith("FAILED") or l.startswith("E  ") and "memo" in l]
        print(f"== {label}: exit {r.returncode}")
        print("\n".join(failed[:8]))


    for rel, after, n in todo:
        path, original, line = drop(rel, after, n)
        run(f"{after} forget at line {line} removed")
        path.write_text(original, encoding="utf-8", newline="\n")
    path = dst / "plugins/factory/scripts/factory.py"
    original = path.read_text(encoding="utf-8")
    for i in stops:
        lines = original.split("\n")
        assert lines[i + 1].strip().startswith("_git_forget()")
        lines[i + 1] = lines[i + 1][: len(lines[i + 1]) - len(lines[i + 1].lstrip())] + "pass"
        path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
        run(f"forget after _stop at line {i + 1} removed")
        path.write_text(original, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev python "$S/mutate.py" "$PWD" "$S"
Exit: 0
Output:
    stops at [11667, 11730]
    == def _run_group( forget at line 3799 removed: exit 1
    E       AssertionError: a Popen child the memo isn't emptied after: ['landing.py:_run_group']
    E               AssertionError: the memo's tip
    FAILED tests/test_git_reads.py::test_every_child_process_empties_the_memo - A...
    FAILED tests/test_git_reads.py::test_a_read_after_a_popen_child_ends_is_gits
    == def run_probe( forget at line 1049 removed: exit 1
    E       AssertionError: a Popen child the memo isn't emptied after: ['landing.py:run_probe']
    E               AssertionError: the memo's tip
    FAILED tests/test_git_reads.py::test_every_child_process_empties_the_memo - A...
    FAILED tests/test_git_reads.py::test_a_read_after_a_popen_child_ends_is_gits
    == forget after _stop at line 11667 removed: exit 1
    E       AssertionError: a Popen child the memo isn't emptied after: ['factory.py:_serve']
    FAILED tests/test_git_reads.py::test_every_child_process_empties_the_memo - A...
    == forget after _stop at line 11730 removed: exit 1
    FAILED tests/test_git_reads.py::test_every_child_process_empties_the_memo - A...

### Call 8

Command:
    ls -td "$TMPDIR"tmp.*/mutate.py /tmp/tmp.*/mutate.py 2>/dev/null; echo "$TMPDIR"
Exit: 0
Output:
    (eval):1: no matches found: /tmp/tmp.*/mutate.py
    <tmp>/

### Call 9

Command:
    find "$TMPDIR" /tmp/ -maxdepth 2 -name mutate.py -newer <path-to-clone>/.claude/worktrees/385-git-reads-memo/tests/test_git_reads.py 2>/dev/null
Exit: 0
Output:
    <tmp>/tmp.ukYx0W3w1B/mutate.py

### Call 10

Command:
    mkdir <tmp>/tmp.ukYx0W3w1B/second && uv run --group dev python <tmp>/tmp.ukYx0W3w1B/mutate.py <path-to-clone-placeholder> 2>/dev/null; true
Exit: 1
Output:
    (eval):1: parse error near `>'

### Call 11

Command:
    mkdir -p <tmp>/tmp.ukYx0W3w1B/second
Exit: 0
Output:
    (Bash completed with no output)

### Call 12

Command:
    uv run --group dev python <tmp>/tmp.ukYx0W3w1B/mutate.py "$PWD" <tmp>/tmp.ukYx0W3w1B/second
Exit: 0
Output:
    stops at [11667, 11730]
    == def _run_group( forget at line 3799 removed: exit 1
    E       AssertionError: a Popen child the memo isn't emptied after: ['landing.py:_run_group']
    E               AssertionError: the memo's tip
    FAILED tests/test_git_reads.py::test_every_child_process_empties_the_memo - A...
    FAILED tests/test_git_reads.py::test_a_read_after_a_popen_child_ends_is_gits
    == def run_probe( forget at line 1049 removed: exit 1
    E       AssertionError: a Popen child the memo isn't emptied after: ['landing.py:run_probe']
    E               AssertionError: the memo's tip
    FAILED tests/test_git_reads.py::test_every_child_process_empties_the_memo - A...
    FAILED tests/test_git_reads.py::test_a_read_after_a_popen_child_ends_is_gits
    == forget after _stop at line 11667 removed: exit 1
    E       AssertionError: a Popen child the memo isn't emptied after: ['factory.py:_serve']
    FAILED tests/test_git_reads.py::test_every_child_process_empties_the_memo - A...
    == forget after _stop at line 11730 removed: exit 1
    FAILED tests/test_git_reads.py::test_every_child_process_empties_the_memo - A...

