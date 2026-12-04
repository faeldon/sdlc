# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: dc789160-83a8-4271-a5c3-a209bb2e581d
Task: review

### Call 1

Command:
    cd .sdlc/work/273-direction-reaches-running-build && ls . build reviews 2>/dev/null; cat intent.md; cat checks.md; cat build/round-1.gate.md | head -30
Exit: 0
Output:
    Waited: 1683.8
    Tree: unchanged

    Last 80 lines of its output:

            def test_every_prompt_matches_its_recorded_copy(name, tmp_path, monkeypatch) -> None:
                """164 R2, R3: each task's prompt, and each branch of it, byte for byte the recorded copy."""
                told = _render(name, tmp_path, monkeypatch)
                path = RECORDED / f"{name}.txt"
                if os.environ.get("SDLC_RECORD_PROMPTS"):
                    path.parent.mkdir(exist_ok=True)
                    path.write_text(told, encoding="utf-8", newline="\n")
        >       assert told == path.read_text(encoding="utf-8")
        E       AssertionError: assert 'D1 is decide... a gate slot.' == 'D1 is decide... a gate slot.'
        E
        E         Skipping 34 identical leading characters in diff, use -v to show
        E         -  Continue.
        E         +  Continue. Every other ticked line in decisions.md is settled: build on it, never raise it again.
        E
        E           A full run of the suite, when you want one, is `uv run --quiet --script <factory-script> check 008`: it waits for a gate slot.

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/273-direction-reaches-running-build && grep -n '^## Attempt\|^Verdict\|^GATE' .sdlc/work/273-direction-reaches-running-build/build/round-1.gate.md; grep -n 'R[0-9]*\b' .sdlc/work/273-direction-reaches-running-build/spec.md | head -50; git status --short | head
Exit: 0
Output:
    191:running change*, R10's rule. It gains one `Bash(...)` rule for `--task direct` and a `direct`
    196:**Edge cases.** A direction given at `stage: test` is refused by the skill (R10). Words written
    197:there by hand are picked up by a restart's fresh session, which gets every direction (R2). A
    200:earlier one is the builder's to follow as the later word; the reviewers see both (R8).
    208:  `R` line, from what the person said (R10). The `directed.md` record is the script's, vouched.
    213:  `directed.md` round records, of the same kind, and corrects that sentence to name both (R13).
    218:- **No agent edits an approved spec.** R9 routes a departure to a blocking decision; `move` stays
    225:  `Bash(...)` rule for its one new command, written as it runs. Writing an `R` line after the yes
    228:  Autopilot holds on `direct` through its existing unknown-step hold (R11), so it never acts on a
    237:  the person's words live, beside the `R` lines `revise`, `restart` and `fix` already keep in
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
     M plugins/factory/prompts/approve.md
     M plugins/factory/prompts/arbitrate.md
     M plugins/factory/prompts/common.md
     M plugins/factory/prompts/decided.md
     M plugins/factory/prompts/review.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/run_state.py

### Call 3

Command:
    cat .sdlc/work/273-direction-reaches-running-build/build/round-1.gate.md | sed -n 96,110p; git status --short | tail -n +10; grep -rln "directed\|direction" plugins/factory/tests tests 2>/dev/null | head
Exit: 0
Output:
     M tests/test_factory_agent.py
     M tests/test_factory_decisions.py
     M tests/test_factory_docs.py
     M tests/test_factory_loop.py
     M tests/test_prompts.py
    ?? .sdlc/work/273-direction-reaches-running-build/
    ?? tests/prompts/approve-directed.txt
    ?? tests/prompts/arbitrate-directed.txt
    ?? tests/prompts/direct.txt
    ?? tests/prompts/review-directed.txt
    tests/test_factory_docs.py
    tests/test_inbox.py
    tests/test_metrics.py
    tests/test_factory_agent.py
    tests/test_retro.py
    tests/test_next_up.py
    tests/test_prompts.py
    tests/test_factory_decisions.py
    tests/test_board.py
    tests/test_autopilot.py

### Call 4

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_decisions.py tests/test_factory_agent.py tests/test_factory_loop.py tests/test_prompts.py tests/test_factory_docs.py tests/test_autopilot.py tests/test_board.py 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 59%]
    ...................................s.sssssss...................s........ [ 66%]
    ....................s.........................sssssss.............sssss. [ 73%]
    .......s......s.....s....s...s.......................................... [ 81%]
    ..............................................ss........................ [ 88%]
    ........................................................................ [ 96%]
    .......................................                                  [100%]
    946 passed, 29 skipped in 60.39s (0:01:00)

### Call 5

Command:
    sh -c "grep -q '(person, direction)' plugins/factory/README.md && grep -q '| \`direct\` |' plugins/factory/README.md && grep -q 'build/round-<N>.directed.md' plugins/factory/README.md && grep -q 'build/round-<N>.directed.md\`), and the clock only for a park' AGENTS.md && grep -q 'vouched directed records (\`build/round-<N>.directed.md\`' plugins/factory/scripts/run_state.py"; echo $?
Exit: 0
Output:
    0

