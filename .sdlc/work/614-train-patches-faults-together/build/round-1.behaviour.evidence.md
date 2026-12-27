# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c3f86684-4a25-41f4-af3a-a338039dce57
Task: review

### Call 1

Command:
    cd .sdlc/work/614-train-patches-faults-together && ls . build reviews 2>/dev/null; cat intent.md; cat checks.md; cat build/round-1.gate.md | head -40; git log --oneline -5; git diff --stat $(git merge-base HEAD origin/HEAD 2>/dev/null || echo HEAD~1) | tail -15
Exit: 0
Output:
    b8a3eb4e File 2026-12-27-9, 2026-12-27-10
    f3bc440a Close 604-marshal-adds-ready-changes
    21b2abf2 The marshal adds ready changes with no signal to a train under way
    dfa1b839 Close 621-setup-and-github-follow-ups
    9ed84aef Setup reads enough history to advise and offers to fix a refused base, and the GitHub posters resend what they didn't post
     scripts/run_records.py                      |  47 ++-
     tests/in_process.py                         |   1 +
     tests/prompts/marshal-fault.txt             |   2 +-
     tests/test_factory_loop.py                  | 124 ++++++-
     tests/test_land.py                          |   4 +-
     tests/test_modules.py                       |   9 +
     tests/test_patch_lifecycle.py               |  52 ++-
     tests/test_patch_round.py                   |  92 ++++++
     tests/test_prompts.py                       |  18 ++
     tests/test_run_records.py                   |  21 ++
     tests/test_stage_lifecycle.py               |   2 +-
     tests/test_train.py                         | 482 ++++++++++++++++++++++++++-
     tests/test_train_lifecycle.py               |   6 +
     tests/train_driver.py                       |  39 ++-
     30 files changed, 1520 insertions(+), 155 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/614-train-patches-faults-together && grep -n "^R[0-9]*" .sdlc/work/614-train-patches-faults-together/spec.md | cut -c1-160 | head -30; grep -c "paired rounds" plugins/factory/README.md AGENTS.md plugins/factory/skills/land/steps.md plugins/factory/agents/marshal.md; grep -n "landing\` the record printed\|as facts" plugins/factory/skills/build/SKILL.md plugins/factory/skills/build/patch-round.md | cut -c1-200; grep -n "two independent faults" plugins/factory/agents/marshal.md plugins/factory/prompts/marshal.md | cut -c1-220
Exit: 0
Stages: 0 0
Output:
    93:R10. After a pair, a conflict at the upper change's restack goes to `resolve`, as today. The two rounds share no path, so the conflict can only be between th
    97:R11. A pair ends on every way out:
    107:R12. When a train round's `verified.md` won't read (`read_verified()` gives problems), `_train_verdicts()` names `mend` with `mend: ["arbiter"]`, once a rou
    116:R13. `stage <NNN> test` prints `landing` beside `cost`, with three parts:
    125:R14. `patch-verdicts <NNN> --record` prints the same `landing` when it records `done` on a round no train opened. A train round's record prints none.
    129:R15. Gathering these facts runs no process but `git`, writes nothing beyond what `stage` and `patch-verdicts --record` already write, and reaches no network
    133:R16. Autopilot's `near()` moves to `factory.py` as `nearly_ready()`, the one rule for both callers. `autopilot.landing_due()` calls it, with no change in wh
    137:R17. The build skill reports these facts at its two handbacks: Step 4 of `SKILL.md`, and the report in `patch-round.md`. It reports them as facts and leaves
    143:R18. These docs describe the pair, its fallbacks and the two-change `FAULT`:
    151:R19. Every new reader of `EVIDENCE:` lines matches whole lines only, with 596's rule (`_whole_lines()`, `EVIDENCE_MIN`), never a substring test. That covers
    155:R20. `./check.sh` passes.
    207:Reading `runs/step.md`, rather than running `loop_state()` for every worktree, keeps the cost to file reads and one `git diff` per other change. The build s
    plugins/factory/README.md:2
    AGENTS.md:1
    plugins/factory/skills/land/steps.md:0
    plugins/factory/agents/marshal.md:1
    plugins/factory/skills/build/SKILL.md:479:  `stage <NNN> test`'s `cost`, API-equivalent, not a bill, and `landing`, as facts (others ready
    plugins/factory/skills/build/patch-round.md:52:`landing` the record printed, as facts, as Step 4 of `SKILL.md` reports them, the call left to the
    plugins/factory/agents/marshal.md:66:- `RULING: FAULT <change>, <change>`, the same, when the red holds two independent faults: each
    plugins/factory/prompts/marshal.md:14:The train calls you (`${why}`) on ${change}, for the failure ${failure} (call ${call}): `round`, before it opens another patch round on the change; `loop`, as the same change's patch

### Call 3

Command:
    for p in "proving two changes pairs their rounds" 'patch-aside` (`train --aside <NNN>`)'; do tr -s '[:space:]' ' ' < plugins/factory/skills/land/steps.md | grep -cF -- "$p"; done
    for p in "the two are **paired rounds**: \`train --patch\` opens both" "takes the serial path; a stop, an ejection or \`train --stop\` ends the pair" "_fault_proof()\`, \`_pair_step()\`, \`_set_aside()\`"; do tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF -- "$p"; done
    tr -s '[:space:]' ' ' < plugins/factory/agents/marshal.md | grep -cF "Three changes, or one named twice, is refused and bisects"
    tr -s '[:space:]' ' ' < plugins/factory/prompts/marshal.md | grep -cF "Where the red holds two independent faults, \`RULING: FAULT <change>, <change>\` names both, at most two"
    tr -s '[:space:]' ' ' < AGENTS.md | grep -cF "patches both as paired rounds, gated once at the tip (614)"
    tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -cF "and \`landing\`, as facts (others ready or nearly, shared paths, gate time, load, queue): waiting is the person's call"
    tr -s '[:space:]' ' ' < plugins/factory/skills/build/patch-round.md | grep -cF "the \`landing\` the record printed, as facts, as Step 4 of \`SKILL.md\` reports them, the call left to the person"
Exit: 0
Output:
    1
    1
    1
    1
    1
    1
    1
    1
    1
    1

### Call 4

Command:
    uv run --group dev pytest -q -n ${SDLC_CPUS:-2} -k "paired or pair or mend or landing_facts or nearly_ready" tests/test_train.py tests/test_patch_round.py tests/test_factory_loop.py 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................                                 [100%]
    40 passed in 108.73s (0:01:48)

