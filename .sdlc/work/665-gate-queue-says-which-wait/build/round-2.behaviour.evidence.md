# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4ee3ab33-f2e9-4c05-85e8-c978714f593a
Task: review

### Call 1

Command:
    git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) | tail -15; grep -n "Gate queue\|gate · " docs/REFERENCE.md | head -20; ls .sdlc/work/665-gate-queue-says-which-wait .sdlc/work/665-gate-queue-says-which-wait/build; cat .sdlc/work/665-gate-queue-says-which-wait/checks.md
Exit: 0
Output:
    ## The docs name each kind of wait

    R16: the machine's doc, the reference and the factory README name the kinds of wait, `deciding`
    and the fallback step; only a deliberate edit of the docs could drop them.

    ```sh
    grep -qF 'cores booked' plugins/factory/MACHINE.md
    grep -qF 'behind' plugins/factory/MACHINE.md
    grep -qF 'deciding' plugins/factory/MACHINE.md
    grep -qF 'fallback' plugins/factory/MACHINE.md
    grep -qF 'cores booked' docs/REFERENCE.md
    grep -qF 'behind' docs/REFERENCE.md
    grep -qF 'deciding' docs/REFERENCE.md
    grep -qF 'fallback' docs/REFERENCE.md
    grep -qF 'cores booked' plugins/factory/README.md
    grep -qF 'behind' plugins/factory/README.md
    grep -qF 'deciding' plugins/factory/README.md
    grep -qF 'fallback' plugins/factory/README.md
    ```

### Call 2

Command:
    sed -n 2028,2040p docs/REFERENCE.md; grep -n "Gate queue" plugins/factory/MACHINE.md | head; cat .sdlc/work/665-gate-queue-says-which-wait/build/round-2.gate.md | head -20
Exit: 0
Stages: 0 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round
    Scope: round
    Worktree: 580336fa2f367f0c0aa26e82382573d01b1f3f92
    Changed: 594400d19e276e43ba3262cd7e32b413a71ff0c7a1436a33782a70750493d071
    Fallback: the gate mirror's .github/workflows/gate.yml differs from this tree's: see docs/CONTRIBUTING.md, *The round gate off this machine*
    Build: d861b2a5e52db908
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 357.5
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:retro

### Call 3

Command:
    for f in plugins/factory/MACHINE.md docs/REFERENCE.md plugins/factory/README.md; do echo $f; for w in 'cores booked' behind deciding fallback; do echo "$w: $(grep -cF "$w" $f)"; done; done; sed -n 1995,2000p docs/REFERENCE.md
Exit: 0
Output:
    cores booked: 1
    behind: 8
    deciding: 1
    fallback: 2
    docs/REFERENCE.md
    cores booked: 1
    behind: 35
    deciding: 2
    fallback: 3
    plugins/factory/README.md
    cores booked: 1
    behind: 28
    deciding: 3
    fallback: 4
    behind any landing's gate. It prints its place after its waiting line (`NNN-slug: place 2 in line
    for 7 gate slots (normal; 0 open changes wait on it; waited 12s)`), and `/sdlc:status` lists the
    whole line under `Gate queue`, each step's kind, weight and step with it (`round check`, the
    `fallback` after a remote, `hand gate` …), `urgent (marked)` or `urgent (aged)` for an urgent one,
    and which wait it is: `deciding` before its first check, then the kind of wait with who holds it
    up, such as `gates' turn held by 657's round check`, `behind 661 in line`, `memory pressure (whose

