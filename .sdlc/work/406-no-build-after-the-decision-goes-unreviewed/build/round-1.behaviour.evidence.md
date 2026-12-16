# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b36b00cc-f58c-47fc-bcf2-ce7740ad8ed0
Task: review

### Call 1

Command:
    cd .sdlc/work/406-no-build-after-the-decision-goes-unreviewed && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat decisions.md 2>/dev/null | head -30
Exit: 0
Output:
    > it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
    > and a check passes when its one `sh` block exits 0 and leaves the working tree as it
    > found it. `sdlc.py` reads each section's name and that block, nothing else.

    ## The build skill says what an answer after the decision does

    The paragraph is prose in a skill (406 R9): only an edit that takes it out could fail this.

    ```sh
    span() { awk '/^   - \*\*`decide`\*\*:/{on=1} /^   - \*\*`direct`\*\*:/{on=0} on' plugins/factory/skills/build/SKILL.md | tr -s '[:space:]' ' '; }
    span | grep -qF 'An answer after the decision.' && span | grep -qF '`decided` refuses once `decision.md` is in' && span | grep -qF '`/sdlc-factory:decide <NNN>` asks that line'
    ```

    ## The factory README says what an answer after the decision does

    Both sentences are prose in the README (406 R10): only an edit that takes them out could fail this.

    ```sh
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'A default you answer after the approver'"'"'s decision never resumes the builder' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'A builder report written after
    ```

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/406-no-build-after-the-decision-goes-unreviewed && cat .sdlc/work/406-no-build-after-the-decision-goes-unreviewed/build/round-1.gate.md | head -20; git status --short | head; export SDLC_CPUS=2; uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_decisions.py tests/test_factory_loop.py -k "decision_is_in or after_a_restart or build_after_the_decision or 369" 2>&1 | tail -8
Exit: 0
Output:
    Seconds: 466.7
    Waited: 30.1
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M tests/test_factory_decisions.py
     M tests/test_factory_loop.py
    ?? .sdlc/work/406-no-build-after-the-decision-goes-unreviewed/
    ............                                                             [100%]
    12 passed, 299 deselected in 4.02s

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/406-no-build-after-the-decision-goes-unreviewed && S=plugins/factory/skills/build/SKILL.md; span() { awk '/^   - \*\*`decide`\*\*:/{on=1} /^   - \*\*`direct`\*\*:/{on=0} on' $S | tr -s '[:space:]' ' '; }; span | grep -c 'An answer after the decision.'; span | grep -cF '`decided` refuses once `decision.md` is in'; span | grep -cF '`/sdlc-factory:decide <NNN>` asks that line'; for p in "A default you answer after the approver's decision never resumes the builder" "A builder report written after the approver's decision is a \`stop\` too" 'its way out is `/sdlc:ship <NNN>`'; do tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF "$p"; done
Exit: 0
Output:
    1
    1
    1
    1
    1
    1

## Run 2

Session: f09ab2f6-9dc6-4c1d-be6c-a5067075d601
Task: mend
Replaced: ffc6695769a00c4b

### Call 1

Command:
    ls .sdlc/work/406-no-build-after-the-decision-goes-unreviewed .sdlc/work/406-no-build-after-the-decision-goes-unreviewed/build; cat .sdlc/work/406-no-build-after-the-decision-goes-unreviewed/intent.md | head -80
Exit: 75
Output:
    406-no-build-after-the-decision-goes-unreviewed: the machine's slots stayed short for 300.9s, so the command didn't run

### Call 2

Command:
    cat .sdlc/work/406-no-build-after-the-decision-goes-unreviewed/build/round-1.gate.md | head -20; cat .sdlc/work/406-no-build-after-the-decision-goes-unreviewed/checks.md 2>/dev/null
Exit: 75
Output:
    406-no-build-after-the-decision-goes-unreviewed: the machine's slots stayed short for 301.1s, so the command didn't run

### Call 3

Command:
    export SDLC_CPUS=2; uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_decisions.py tests/test_factory_loop.py -k "decision_is_in or after_a_restart or build_after_the_decision or 369"
Exit: 0
Output:
    ............                                                             [100%]
    12 passed, 299 deselected in 3.88s

### Call 4

Command:
    S=plugins/factory/skills/build/SKILL.md; span() { awk '/^ - \*\*`decide`\*\*:/{on=1} /^ - \*\*`direct`\*\*:/{on=0} on' $S | tr -s '[:space:]' ' '; }; span | grep -c 'An answer after the decision.'; span | grep -cF '`decided` refuses once `decision.md` is in'; span | grep -cF '`/sdlc-factory:decide <NNN>` asks that line'; for p in "A default you answer after the approver's decision never resumes the builder" "A builder report written after the approver's decision is a \`stop\` too" 'its way out is `/sdlc:ship <NNN>`'; do tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF "$p"; done
Exit: 75
Output:
    406-no-build-after-the-decision-goes-unreviewed: the machine's slots stayed short for 300.6s, so the command didn't run

### Call 5

Command:
    S=plugins/factory/skills/build/SKILL.md; span() { awk '/^ - \*\*`decide`\*\*:/{on=1} /^ - \*\*`direct`\*\*:/{on=0} on' $S | tr -s '[:space:]' ' '; }; span | grep -c 'An answer after the decision.'; span | grep -cF '`decided` refuses once `decision.md` is in'; span | grep -cF '`/sdlc-factory:decide <NNN>` asks that line'; for p in "A default you answer after the approver's decision never resumes the builder" "A builder report written after the approver's decision is a \`stop\` too" 'its way out is `/sdlc:ship <NNN>`'; do tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF "$p"; done
Exit: 0
Output:
    0
    0
    0
    1
    1
    1

### Call 6

Command:
    grep -n 'decided` refuses\|An answer after the decision\|decide <NNN>` asks that line' plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    721:     **An answer after the decision.** Once the reading holds a `decision` (at `precheck`,
    724:     gate or reviewer on it, so `decided` refuses once `decision.md` is in. Tell the person that
    725:     `/sdlc-factory:decide <NNN>` asks that line once the change is at `stage: test`.

### Call 7

Command:
    grep -n '`decide`\*\*\|`direct`\*\*' plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    704:   - **`decide`**: a blocking decision is waiting (`pending`). Ask the person with
    748:   - **`direct`**: the builder has a direction of the person's it hasn't been sent (`directing`'s

### Call 8

Command:
    S=plugins/factory/skills/build/SKILL.md; span() { awk '/^   - \*\*`decide`\*\*:/{on=1} /^   - \*\*`direct`\*\*:/{on=0} on' $S | tr -s '[:space:]' ' '; }; span | grep -c 'An answer after the decision.'; span | grep -cF '`decided` refuses once `decision.md` is in'; span | grep -cF '`/sdlc-factory:decide <NNN>` asks that line'
Exit: 0
Output:
    1
    1
    1

### Call 9

Command:
    ls .sdlc/work/406-no-build-after-the-decision-goes-unreviewed/
Exit: 0
Output:
    build
    checks.md
    intent.md
    plan.md
    reviews
    runs
    spec.md

