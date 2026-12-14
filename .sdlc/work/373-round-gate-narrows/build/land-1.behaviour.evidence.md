# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 76afca97-62db-44bf-8ac9-dca269c2893c
Task: land-review

### Call 1

Command:
    ls .sdlc/work/373-round-gate-narrows .sdlc/work/373-round-gate-narrows/* && git log --oneline 3cbb8aa191e3da4024067c1b77da091029b4c338..HEAD && git diff --stat 3cbb8aa191e3da4024067c1b77da091029b4c338...HEAD && echo $SDLC_CPUS
Exit: 0
Output:
     .../work/373-round-gate-narrows/runs/land-step.md  |    6 +
     .../373-round-gate-narrows/runs/land-times.jsonl   |    1 +
     .../373-round-gate-narrows/runs/machine-use.jsonl  |   20 +
     .../runs/machine-waits.jsonl                       |   11 +
     .sdlc/work/373-round-gate-narrows/runs/mend-causes |    1 +
     .sdlc/work/373-round-gate-narrows/runs/mended      |    1 +
     .../runs/reviewer-behaviour.sessions               |    2 +
     .../runs/reviewer-code.sessions                    |    2 +
     .../runs/reviewer-docs.sessions                    |    2 +
     .../runs/reviewer-security.sessions                |    2 +
     .../runs/reviewer-test.sessions                    |    2 +
     .../work/373-round-gate-narrows/runs/spec-draft.md |  178 +
     .../373-round-gate-narrows/runs/spec-questions.md  |   22 +
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/373-round-gate-narrows/runs/step.md     |    6 +
     .sdlc/work/373-round-gate-narrows/spec.md          |  178 +
     tests/test_round_tests.py                          |  465 ++-
     tests/test_windows.py                              |    1 +
     56 files changed, 7549 insertions(+), 169 deletions(-)
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/373-round-gate-narrows/.sdlc/work/373-round-gate-narrows && cat intent.md spec.md
Exit: 0
Output:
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
    `HUB_READERS = 10`) followed `evidence_problems` up through hubs such as `agent` and `verdicts`,
    which half the factory's tests call. A pure module like `evidence.py` should pick
    `test_evidence*.py` and the factory tests that read evidence, not the suite (2026-12-13-6).
    Rule (e) widens it further: it keeps every process-starting test on any change to a module loaded
    ...
    </persisted-output>

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/373-round-gate-narrows/.sdlc/work/373-round-gate-narrows && cat checks.md decisions.md decision.md build/land-1.gate.md | head -250; cat findings.md reviews/round-2/behaviour.md
Exit: 0
Output:
    | `templates/spec.md` | 16, including `test_factory_depth.py`, `test_factory_loop.py` and `test_factory_decisions.py` |
    | `templates/plan.md` | 16, including the same three |
    | `plugins/factory/README.md` | 36, including `test_factory_docs.py` and `test_factory_depth.py` |
    | `README.md` | 53 |

    ## Notes

    - **`checks.md`, "The selector states its narrowed rules":** I expect it to exit 0. I read it and did not run it. The module docstring in `.sdlc/round-tests.py` holds all four phrases: "module docstring", "another tracked path shares", "acr
    - **Corpus:** the script's output matches the committed `.sdlc/round-corpus.json`, with no cases dropped.
    - **Suite result:** `build/round-2.gate.md` is PASS (`./round-check.sh`, `Scope: round`). I read it and did not rerun it. I ran only `tests/test_round_tests.py` and `tests/test_windows.py`, which gave 363 passed.
    - **Replay method:** I ran this worktree's selector inside a scratch clone checked out at each landed commit, leaving `.sdlc/work/` out of the changed paths.
    - **Not measured:** whether real factory round gates get much shorter than landing gates. The spec leaves that to later rounds.

    ## Evidence

    $ S=<tmp>/tmp.3R0f2s1inh; bash "$S/replay.sh"

    $ S=<tmp>/tmp.3R0f2s1inh; uv run --quiet --script .sdlc/round-corpus.py > "$S/corpus.json" && diff "$S/corpus.json" .sdlc/round-corpus.json

    $ uv run --group dev pytest -q -n 1 tests/test_round_tests.py tests/test_windows.py

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/373-round-gate-narrows; git status --porcelain; cat round-check.sh; cat .sdlc/work/373-round-gate-narrows/build/land-accept.md .sdlc/work/373-round-gate-narrows/runs/land-step.md; grep -n '"""' .sdlc/round-tests.py | head; sed -n '1,90p' .sdlc/round-tests.py; git log --oneline -4 3cbb8aa191e3da4024067c1b77da091029b4c338
Exit: 0
Output:
    It runs nothing but `git`, and writes nothing. What it reads from a file's text is cached
    in-process on that text alone, and what it reads from the whole checkout on every text it read,
    never on a path, a time or a git call, so a second selection on the same tree parses nothing and a
    changed file is read anew. `.sdlc/round-corpus.py` draws the real gate failures it is checked
    against from history.
    """

    from __future__ import annotations

    import ast
    import copy
    import functools
    import os
    import re
    import subprocess
    import symtable
    3cbb8aa1 Close 374-machine-holds-by-default
    fff6b36f Hold machine slots per command by default, and close the gaps the trial would have found
    f74603be File 2026-12-14-25
    5ac910c2 File 2026-12-14-24

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/373-round-gate-narrows; sed -n '/^def main/,$p' .sdlc/round-tests.py; grep -n 'ROOT *=' .sdlc/round-tests.py; git log --first-parent --format='%h %s' main | grep -E ' Close (352|370|371|372|374)-'; git rev-parse --short main; mktemp -d
Exit: 0
Output:
            print(WHOLE)
            return 0
        try:
            picked = select(root, [p for p in changed.split("\n") if p], fork)
        except Exception as e:  # a selector that can't tell runs everything, never less
            print(f"round-tests: {e}; running every test", file=sys.stderr)
            picked = [WHOLE]
        print("\n".join(picked))
        return 0


    if __name__ == "__main__":
        sys.exit(main())
    3cbb8aa1 Close 374-machine-holds-by-default
    4b8ad63d Close 372-record-the-machine
    1358bf70 Close 371-undone-notes-as-nits
    46f743f3 Close 370-gates-share-the-turn
    c02ef28b Close 352-evidence-heredoc-parts
    3cbb8aa1
    <tmp>/tmp.jR1zIBXwfZ

### Call 6

Command:
    S=<tmp>/tmp.jR1zIBXwfZ
    git clone -q --no-hardlinks <path-to-clone>/.claude/worktrees/373-round-gate-narrows "$S/repo"
    cp .sdlc/round-tests.py "$S/round-tests.py"
    cat > "$S/replay.sh" <<'EOF'
    #!/usr/bin/env bash
    set -euo pipefail
    S=$(cd "$(dirname "$0")" && pwd)
    cd "$S/repo"
    for c in c02ef28b 46f743f3 1358bf70 4b8ad63d 3cbb8aa1; do
      git checkout -q --detach $c
      changed=$(git diff --name-only $c^ $c -- . ':!.sdlc/work')
      out=$(SDLC_FORK=$c^ SDLC_CHANGED="$changed" uv run --quiet --script "$S/round-tests.py")
      echo "$c: $(echo "$out" | wc -l | tr -d ' ') of $(ls tests/test_*.py | wc -l | tr -d ' ') test files; first: $(echo "$out" | head -1)"
    done
    git checkout -q --detach d2f84623
    for p in templates/spec.md templates/plan.md plugins/factory/README.md README.md; do
      out=$(SDLC_FORK=HEAD SDLC_CHANGED="$p" uv run --quiet --script "$S/round-tests.py")
      echo "$p: $(echo "$out" | wc -l | tr -d ' ') picked: $(echo "$out" | grep -E 'factory_(depth|loop|decisions|docs)\.py' | tr '\n' ' ')"
    done
    EOF
    bash "$S/replay.sh"
Exit: 0
Output:
    c02ef28b: 6 of 74 test files; first: tests/test_defaults.py
    46f743f3: 6 of 75 test files; first: tests/test_defaults.py
    1358bf70: 6 of 75 test files; first: tests/test_defaults.py
    4b8ad63d: 6 of 75 test files; first: tests/test_defaults.py
    3cbb8aa1: 6 of 75 test files; first: tests/test_defaults.py
    templates/spec.md: 16 picked: tests/test_factory_decisions.py tests/test_factory_depth.py tests/test_factory_loop.py
    templates/plan.md: 16 picked: tests/test_factory_decisions.py tests/test_factory_depth.py tests/test_factory_loop.py
    plugins/factory/README.md: 36 picked: tests/test_factory_depth.py tests/test_factory_docs.py tests/test_factory_loop.py
    README.md: 53 picked: tests/test_factory_decisions.py tests/test_factory_depth.py tests/test_factory_docs.py tests/test_factory_loop.py

### Call 7

Command:
    S=<tmp>/tmp.jR1zIBXwfZ
    sed -i '' 's/^for c in c02ef28b 46f743f3 1358bf70 4b8ad63d 3cbb8aa1; do/for c in c02ef28b^ 46f743f3^ 1358bf70^ 4b8ad63d^ 3cbb8aa1^; do/' "$S/replay.sh"
    bash "$S/replay.sh"
Exit: 0
Output:
    c02ef28b^: 26 of 74 test files; first: tests/test_autopilot.py
    46f743f3^: 56 of 75 test files; first: tests/test_acceptance.py
    1358bf70^: 66 of 75 test files; first: tests/test_acceptance.py
    4b8ad63d^: 67 of 75 test files; first: tests/test_acceptance.py
    3cbb8aa1^: 1 of 75 test files; first: tests/
    templates/spec.md: 16 picked: tests/test_factory_decisions.py tests/test_factory_depth.py tests/test_factory_loop.py
    templates/plan.md: 16 picked: tests/test_factory_decisions.py tests/test_factory_depth.py tests/test_factory_loop.py
    plugins/factory/README.md: 36 picked: tests/test_factory_depth.py tests/test_factory_docs.py tests/test_factory_loop.py
    README.md: 53 picked: tests/test_factory_decisions.py tests/test_factory_depth.py tests/test_factory_docs.py tests/test_factory_loop.py

### Call 8

Command:
    S=<tmp>/tmp.jR1zIBXwfZ; uv run --quiet --script .sdlc/round-corpus.py > "$S/corpus.json" && diff "$S/corpus.json" .sdlc/round-corpus.json
Exit: 0
Output:
    round-corpus: dropped 0: test file gone
    round-corpus: dropped 0: definitions gone

### Call 9

Command:
    uv run --group dev pytest -q -n 1 tests/test_round_tests.py tests/test_windows.py --durations=15
Exit: 0
Output:
    ........................................................................ [ 79%]
    ........................................................................ [ 99%]
    ...                                                                      [100%]
    ============================= slowest 15 durations =============================
    8.06s call     tests/test_round_tests.py::test_a_window_failure_is_picked[322-test_land]
    1.56s call     tests/test_round_tests.py::test_a_docstring_edit_on_this_repo_is_bounded
    1.41s call     tests/test_round_tests.py::test_a_factory_script_scan_runs_on_its_change
    1.34s call     tests/test_round_tests.py::test_select_names_runs_no_process
    1.10s call     tests/test_windows.py::test_the_landing_probe_s_copies_are_sdlc_s
    0.91s call     tests/test_round_tests.py::test_the_factory_readme_picks_its_readers
    0.82s call     tests/test_windows.py::test_the_copies_of_host_env_are_sdlc_s
    0.75s call     tests/test_round_tests.py::test_a_guide_edit_on_this_repo_runs_the_feature_map
    0.64s call     tests/test_round_tests.py::test_a_reference_edit_on_this_repo_is_bounded
    0.45s call     tests/test_round_tests.py::test_a_window_failure_is_picked[342-test_adoption]
    0.44s call     tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_groups.py]
    0.43s call     tests/test_round_tests.py::test_a_retro_leaf_skips_the_landing_tests
    0.42s call     tests/test_round_tests.py::test_a_second_selection_parses_nothing
    0.42s call     tests/test_windows.py::test_status_prints_utf8_under_a_code_page_without_its_marks
    0.41s call     tests/test_windows.py::test_no_script_imports_a_one_platform_module_at_the_top
    363 passed in 43.31s

### Call 10

Command:
    git diff --name-only 3cbb8aa1^^ 3cbb8aa1^; git status --porcelain --untracked-files=no | head
Exit: 0
Output:
    docs/CONTRIBUTING.md
    docs/FEATURES.md
    docs/REFERENCE.md
    plugins/factory/README.md
    plugins/factory/scripts/factory.py
    plugins/factory/skills/build/SKILL.md
    scripts/sdlc.py
    tests/conftest.py
    tests/fixtures/shell-prefix/captured.json
    tests/fixtures/shell-prefix/heredoc.txt
    tests/fixtures/shell-prefix/plain.txt
    tests/fixtures/shell-prefix/redirect.txt
    tests/test_gate_queue.py
    tests/test_hand_gate.py
    tests/test_machine.py
     M .sdlc/work/373-round-gate-narrows/build/land-accept.md
     M .sdlc/work/373-round-gate-narrows/runs/land-step.md
     M .sdlc/work/373-round-gate-narrows/runs/land-times.jsonl
     M .sdlc/work/373-round-gate-narrows/runs/machine-use.jsonl
     M .sdlc/work/373-round-gate-narrows/runs/reviewer-behaviour.sessions

### Call 11

Command:
    bash <tmp>/tmp.jR1zIBXwfZ/replay.sh
Exit: 0
Output:
    c02ef28b^: 26 of 74 test files; first: tests/test_autopilot.py
    46f743f3^: 56 of 75 test files; first: tests/test_acceptance.py
    1358bf70^: 66 of 75 test files; first: tests/test_acceptance.py
    4b8ad63d^: 67 of 75 test files; first: tests/test_acceptance.py
    3cbb8aa1^: 1 of 75 test files; first: tests/
    templates/spec.md: 16 picked: tests/test_factory_decisions.py tests/test_factory_depth.py tests/test_factory_loop.py
    templates/plan.md: 16 picked: tests/test_factory_decisions.py tests/test_factory_depth.py tests/test_factory_loop.py
    plugins/factory/README.md: 36 picked: tests/test_factory_depth.py tests/test_factory_docs.py tests/test_factory_loop.py
    README.md: 53 picked: tests/test_factory_decisions.py tests/test_factory_depth.py tests/test_factory_docs.py tests/test_factory_loop.py

