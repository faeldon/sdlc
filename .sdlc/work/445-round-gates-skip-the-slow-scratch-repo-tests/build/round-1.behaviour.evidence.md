# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: dcc409ac-6dea-486d-ac5f-073d69a32d59
Task: review

### Call 1

Command:
    cd .sdlc/work/445-round-gates-skip-the-slow-scratch-repo-tests && ls . build reviews 2>/dev/null; cat intent.md; cat checks.md 2>/dev/null; git log --oneline -3; git diff --stat $(git merge-base HEAD main)..HEAD | tail -15
Exit: 0
Output:
    ## The repo's round_check is check.sh's round mode

    Outcome 1: a key in this repo's config, which only removing it could undo.

    ```sh
    grep -qx 'round_check = "./check.sh --round"' .sdlc/config.toml
    ```

    ## check.sh passes the round flag to its one pytest step

    Outcome 1 and the one list of steps: the round mode is a flag on the gate's own pytest line, never
    a second list, which only rewriting the line could undo.

    ```sh
    test "$(grep -c 'pytest -q' check.sh)" = 1 && grep -q 'pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal ${round\[@\]+"${round\[@\]}"}$' check.sh
    ```
    549dc34f File 2026-12-18-15
    24bd114d File 2026-12-18-14
    51ad3f6d Close 443-sweep-prompt-assertions-and-two-nits

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/445-round-gates-skip-the-slow-scratch-repo-tests && git status --short | head -20; cat check.sh; grep -n round_check .sdlc/config.toml; cat .sdlc/work/445-*/build/round-1.gate.md | head -20; ls tests | grep -i round
Exit: 0
Output:
    Verdict: PASS
    Command: ./check.sh
    Build: 67895f2a701f9110
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 459.3
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
    round_gate.py
    test_round_gate.py
    test_ship_rounds.py

### Call 3

Command:
    cat tests/round_gate.py | head -80; SDLC_CHANGED="docs/x.md" uv run --quiet --group dev pytest -q --collect-only --round tests/test_train.py tests/test_land.py tests/test_retro.py 2>&1 | tail -4
Exit: 0
Output:
            return []
        paths = set(changed.splitlines())
        return sorted(path for path, triggers in TRIGGERS.items() if paths.isdisjoint(triggers))


    def deselect(items: list, changed: str | None, root: Path) -> tuple[list, list]:
        """`items` split into those a round keeps and those it leaves out, each in its order: a test
        is left out when it takes `tmp_path` and its file, relative to `root`, is `left_out()`."""
        out = set(left_out(changed))
        kept, dropped = [], []
        for item in items:
            path = Path(item.path)
            rel = path.relative_to(root).as_posix() if path.is_relative_to(root) else None
            gone = rel in out and "tmp_path" in item.fixturenames
            (dropped if gone else kept).append(item)
        return kept, dropped
    tests/test_retro.py::test_memory_dominates_when_it_held_the_more
    tests/test_retro.py::test_retro_commit_never_opens_the_memo

    156/965 tests collected (809 deselected) in 0.28s

### Call 4

Command:
    SDLC_CHANGED="scripts/retro.py" uv run --quiet --group dev pytest -q --collect-only --round tests/test_train.py tests/test_land.py tests/test_retro.py 2>&1 | tail -4; uv run --quiet --group dev pytest -q --collect-only --round tests/test_train.py tests/test_land.py tests/test_retro.py 2>&1 | tail -3
Exit: 0
Output:
    tests/test_retro.py::test_overlaps_are_unmeasured_in_a_host
    tests/test_retro.py::test_each_wrap_is_listed_with_its_presence

    442/965 tests collected (523 deselected) in 0.23s
    tests/test_retro.py::test_each_wrap_is_listed_with_its_presence

    965 tests collected in 0.24s

### Call 5

Command:
    uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_round_gate.py tests/test_prompt_paths.py tests/test_hand_gate.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 69%]
    ...............................                                          [100%]
    103 passed in 37.94s

