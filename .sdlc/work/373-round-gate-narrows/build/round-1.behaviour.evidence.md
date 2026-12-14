# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3bb5d25d-36a0-4a22-a30a-a6a973f0bb89
Task: review

### Call 1

Command:
    cd .sdlc/work/373-round-gate-narrows && ls -R . && cat intent.md spec.md decisions.md checks.md build/round-1.gate.md
Exit: 0
Output:
    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    A factory round's gate runs `[commands] round_check` (`./round-check.sh`), which asks
    `.sdlc/round-tests.py` for the tests the round's changed definitions reach, so a round costs a
    slice of the suite and the landing's gate alone runs all of `./check.sh`. In practice the slice is
    nearly the whole suite. Every round gate of the last four factory changes said `Scope: round` and
    still took 451–830 s: 370's 766 and 747, 371's 723–804 across four attempts, 372's 711, 830 and
    785. Their full landing gates took 794, 811 and 828 s. A round gate saves almost nothing over the
    landing's, and a change runs one to three of them, more after a red, so most of a factory
    change's wall time is gate.

    The selector's reach is what widens it. When 352 changed `command_parts()` in
    `plugins/factory/scripts/evidence.py`, `.sdlc/round-tests.py` picked nearly every test file
    (adoption, autopilot, board, ...): its caller walk (`reach()`, `_bounded()`, `CALLER_DEPTH = 2`,
    ...
    </persisted-output>

### Call 2

Command:
    git log --oneline main..HEAD; git diff main...HEAD --stat; git status --short
Exit: 0
Output:
     M .sdlc/round-tests.py
     M tests/test_round_tests.py
     M tests/test_windows.py
    ?? .sdlc/round-corpus.json
    ?? .sdlc/round-corpus.py
    ?? .sdlc/work/373-round-gate-narrows/

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/373-round-gate-narrows && git diff && cat .sdlc/round-corpus.py && head -c 3000 .sdlc/round-corpus.json && cat round-check.sh && echo "CPUS=$SDLC_CPUS"
Exit: 0
Output:
    -- A path no rule maps runs everything: the project's files (`WIDEN`), anything under `tests/`
    -  that isn't a `tests/test_*.py`, and Python outside the scripts' folders.
    +- A path no rule maps runs everything: the project's files (`WIDEN`), Python under `tests/`
    +  that isn't a `tests/test_*.py` and any other file at `tests/`'s top level, and Python outside
    +  the scripts' folders.
     - A script is a `.py` under `SCRIPT_DIRS`. Its top-level definitions (functions, classes,
       constants) whose lines `git diff -U0 $SDLC_FORK` touches, on either side, are changed; a
       definition owns the comment lines directly above it, and a blank line counts nowhere. Each
    @@ -33,7 +34,9 @@ reads what a test starts, and a start it can't read is left to the other rules.
     - A changed line outside every definition, a script that won't parse, or one git doesn't track,
       runs the tests naming the script's file name or its stem. A comment line outside every
       statement is no change, but for the `#!` line and the PEP 723 block (`_inert()`); it runs the
    -  tests `reads_doc()` picks, as a prose-only definition does.
    +  tests `reads_doc()` picks, as a prose-only definition does. So does a line of the module
    +  docstring while the module's own code (what defines nothing, its docstring removed) is the same
    +  on both sides, unless a script reads a live docstring: then it is a module-level change.
     - Any change to a script runs the tests reading it as a file (`reads_source()`): `read_text`,
       `read_bytes` or `open` on a path naming it, or such a read in a file that lists a checkout
    ...
    </persisted-output>

### Call 4

Command:
    grep -n "def main" -A45 .sdlc/round-tests.py; grep -n "^ROOT\|parents\[" .sdlc/round-tests.py; cat round-check.sh; git log --first-parent main --format='%h %s' | grep -E "Close (352|370|371|372)-"; echo "CPUS=$SDLC_CPUS"; wc -l .sdlc/round-corpus.json; cat .sdlc/work/373-round-gate-narrows/notes.md
Exit: 0
Output:
    `uv run --group dev pytest -q tests/test_round_tests.py --durations=12 -p no:randomly`, one
    process: 79 passed in 27.1 s (was 69 in 91.8 s). The first whole-checkout test pays the parse
    (6.6 s); after it, each cap 0.2–0.5 s, the prose-only ones 1.5–1.7 s, the reference and README
    edits under 1 s.

    ## Left for later

    - [ ] `FAILING_RE` in `.sdlc/round-corpus.py` takes every `tests/test_*.py` a failed tail names,
      so a path in an assertion's message (349's `test_land.py`, a parameter of `test_windows.py`) is
      a case too; reading only `FAILED tests/...` and `tests/...:<line>:` lines would be exact.

    ## Round 2: the fixture rule (the person's R1)

    `kind()` now reads a non-Python file in a folder under `tests/` (every fixture and recorded
    prompt this repo has) as a text path: the tests naming its path, its file name or a folder below
    `tests/`, or listing it. Python under `tests/`, and any file at `tests/`'s top level, still run
    everything. Replayed at their landed commits: 371 picks 66 (was `tests/`), its three real
    failures (`test_factory_depth.py`, `test_factory_seed.py`, `test_windows.py`) among them; 372
    picks 67 (was `tests/`). One prompt alone picks 16, `tests/fixtures/close-output.json` alone 23.
    What remains of 371's and 372's picks is their script changes' reach.

### Call 5

Command:
    uv run --quiet --script .sdlc/round-corpus.py | diff - .sdlc/round-corpus.json
Exit: 0
Output:
    round-corpus: dropped 0: test file gone
    round-corpus: dropped 0: definitions gone

### Call 6

Command:
    S=$(mktemp -d) && echo "$S" && git clone -q --no-checkout <path-to-clone>/.claude/worktrees/373-round-gate-narrows "$S/c" && W="$PWD" && cd "$S/c" && for h in c02ef28b 46f743f3 1358bf70 4b8ad63d; do git checkout -q $h^1; n=$(git log -1 --format=%h); echo "== $h landed $n"; SDLC_FORK=HEAD^ SDLC_CHANGED="$(git diff --name-only HEAD^ HEAD -- . ':(exclude).sdlc/work')" uv run --quiet --script "$W/.sdlc/round-tests.py" > "$S/$h.txt"; wc -l < "$S/$h.txt"; head -3 "$S/$h.txt"; ls tests/test_*.py | wc -l; done
Exit: 0
Output:
          74
    == 46f743f3 landed e0c17982
          56
    tests/test_acceptance.py
    tests/test_adoption.py
    tests/test_archive.py
          75
    == 1358bf70 landed f8de5461
          66
    tests/test_acceptance.py
    tests/test_adoption.py
    tests/test_archive.py
          75
    == 4b8ad63d landed c3b5c6e2
          67
    tests/test_acceptance.py
    tests/test_adoption.py
    tests/test_archive.py
          75
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/373-round-gate-narrows

### Call 7

Command:
    uv run --group dev pytest -q -n 1 tests/test_round_tests.py tests/test_windows.py -p no:randomly --durations=8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 19%]
    ........................................................................ [ 39%]
    ........................................................................ [ 59%]
    ........................................................................ [ 79%]
    ........................................................................ [ 99%]
    ..                                                                       [100%]
    ============================= slowest 8 durations ==============================
    5.61s call     tests/test_round_tests.py::test_a_window_failure_is_picked[322-test_land]
    1.58s call     tests/test_round_tests.py::test_a_docstring_edit_on_this_repo_is_bounded
    1.44s call     tests/test_round_tests.py::test_a_factory_script_scan_runs_on_its_change
    1.35s call     tests/test_round_tests.py::test_select_names_runs_no_process
    1.17s call     tests/test_windows.py::test_the_landing_probe_s_copies_are_sdlc_s
    0.85s call     tests/test_round_tests.py::test_the_factory_readme_picks_its_readers
    0.83s call     tests/test_windows.py::test_the_copies_of_host_env_are_sdlc_s
    0.74s call     tests/test_round_tests.py::test_a_guide_edit_on_this_repo_runs_the_feature_map
    362 passed in 41.14s

### Call 8

Command:
    S=<tmp>/tmp.VHEB7IsYD4; grep -E "test_factory_depth|test_factory_seed|test_windows" "$S/1358bf70.txt"; cat > "$S/probe.py" <<'EOF'
    import importlib.util, subprocess, sys
    from pathlib import Path
    root = Path.cwd()
    spec = importlib.util.spec_from_file_location("r", root / ".sdlc/round-tests.py")
    r = importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
    paths = subprocess.run(["git", "ls-files", "tests"], capture_output=True, encoding="utf-8").stdout.split("\n")
    paths = [p for p in paths if p and not p.endswith(".py")]
    res = {}
    for p in paths:
        res[p] = r.select(root, [p], "HEAD")
    print(len(paths), "non-python paths under tests/")
    print("whole:", [p for p, v in res.items() if v == ["tests/"]])
    ns = sorted((len(v), p) for p, v in res.items())
    print("fewest:", ns[:6]); print("most:", ns[-4:])
    for p in ["README.md", "plugins/factory/README.md", "docs/REFERENCE.md"]:
        print(p, len(r.select(root, [p], "HEAD")))
    print("this change:", r.select(root, [".sdlc/round-tests.py"], "HEAD"))
    EOF
    uv run --quiet --script "$S/probe.py"; git status --short
Exit: 0
Output:
    tests/test_factory_depth.py
    tests/test_factory_seed.py
    tests/test_windows.py
    172 non-python paths under tests/
    whole: []
    fewest: [(16, 'tests/prompts/approve-autopilot.txt'), (16, 'tests/prompts/approve-defaults-bare.txt'), (16, 'tests/prompts/approve-defaults-closes.txt'), (16, 'tests/prompts/approve-defaults-sensitive.txt'), (16, 'tests/prompts/approve-defa
    most: [(66, 'tests/fixtures/board/changes/012-draft-publish/build/round-1.md'), (66, 'tests/fixtures/board/changes/013-draft-rename/build/round-1.md'), (66, 'tests/fixtures/board/changes/014-draft-notify/build/round-1.md'), (66, 'tests/fixt
    README.md 53
    plugins/factory/README.md 36
    docs/REFERENCE.md 21
    this change: ['tests/']
     M .sdlc/round-tests.py
     M tests/test_round_tests.py
     M tests/test_windows.py
    ?? .sdlc/round-corpus.json
    ?? .sdlc/round-corpus.py
    ?? .sdlc/work/373-round-gate-narrows/

### Call 9

Command:
    uv run --quiet --script .sdlc/round-corpus.py > <tmp>/tmp.VHEB7IsYD4/corpus.json && diff <tmp>/tmp.VHEB7IsYD4/corpus.json .sdlc/round-corpus.json
Exit: 0
Output:
    round-corpus: dropped 0: test file gone
    round-corpus: dropped 0: definitions gone

### Call 10

Command:
    uv run --quiet --script <tmp>/tmp.VHEB7IsYD4/probe.py
Exit: 0
Output:
    172 non-python paths under tests/
    whole: []
    fewest: [(16, 'tests/prompts/approve-autopilot.txt'), (16, 'tests/prompts/approve-defaults-bare.txt'), (16, 'tests/prompts/approve-defaults-closes.txt'), (16, 'tests/prompts/approve-defaults-sensitive.txt'), (16, 'tests/prompts/approve-defa
    most: [(66, 'tests/fixtures/board/changes/012-draft-publish/build/round-1.md'), (66, 'tests/fixtures/board/changes/013-draft-rename/build/round-1.md'), (66, 'tests/fixtures/board/changes/014-draft-notify/build/round-1.md'), (66, 'tests/fixt
    README.md 53
    plugins/factory/README.md 36
    docs/REFERENCE.md 21
    this change: ['tests/']

### Call 11

Command:
    cat > <tmp>/tmp.VHEB7IsYD4/replay.sh <<'EOF'
    set -euo pipefail
    W="$PWD"
    S=<tmp>/tmp.VHEB7IsYD4
    cd "$S/c"
    for h in c02ef28b 46f743f3 1358bf70 4b8ad63d; do
      git checkout -q "$h^1"
      SDLC_FORK=HEAD^ SDLC_CHANGED="$(git diff --name-only HEAD^ HEAD -- . ':(exclude).sdlc/work')" uv run --quiet --script "$W/.sdlc/round-tests.py" > "$S/$h.txt"
      echo "$h picked $(wc -l < "$S/$h.txt") $(head -1 "$S/$h.txt")"
    done
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 12

Command:
    bash <tmp>/tmp.VHEB7IsYD4/replay.sh
Exit: 0
Output:
    c02ef28b picked       26 tests/test_autopilot.py
    46f743f3 picked       56 tests/test_acceptance.py
    1358bf70 picked       66 tests/test_acceptance.py
    4b8ad63d picked       67 tests/test_acceptance.py

