# Evidence: reviews/patch-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4ebdba41-7f80-47eb-9c30-17a3dd8d41bb
Task: patch-review

### Call 1

Command:
    cd .sdlc/work/484-landing-reuses-a-green-build-gate && ls . build; cat build/patch-1.md | head -60; git diff 6abf509ad8f1a74320ca1b0dd5b868ff996ac61b --stat
Exit: 0
Output:
     .../runs/owed.md                                   |    5 -
     .../runs/reviewer-behaviour.sessions               |    1 -
     .../runs/reviewer-code.sessions                    |    1 -
     .../runs/reviewer-docs.sessions                    |    1 -
     .../runs/reviewer-security.sessions                |    1 -
     .../runs/reviewer-test.sessions                    |    1 -
     .../runs/session-start.jsonl                       |    8 -
     .../runs/spec-draft.md                             |  233 -
     .../runs/spec-questions.md                         |   20 -
     .../runs/spec-writer.sessions                      |    1 -
     .../runs/step.md                                   |    6 -
     .../484-landing-reuses-a-green-build-gate/spec.md  |  233 -
     docs/REFERENCE.md                                  |    5 +-
     plugins/factory/README.md                          |   15 +-
     plugins/factory/scripts/factory.py                 |   97 +-
     plugins/factory/scripts/landing.py                 |   24 +-
     plugins/factory/skills/land/SKILL.md               |    5 +-
     tests/test_modules.py                              |    1 +
     tests/test_train.py                                |   57 +
     42 files changed, 157 insertions(+), 6633 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/484-landing-reuses-a-green-build-gate && uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_train.py -k "leak_in_the_folder or leak_under_the_tip"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....                                                                     [100%]
    4 passed in 9.73s

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/484-landing-reuses-a-green-build-gate && cat .sdlc/work/484-landing-reuses-a-green-build-gate/build/patch-1.gate.md | head -20; grep -n "D6" .sdlc/work/484-landing-reuses-a-green-build-gate/decisions.md | head
Exit: 0
Output:
    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round
    Scope: round
    Build: 21ba036a950ff546
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 418.6
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
    17:- [x] D6 (approver round 1, look): `landing.py: reusable_gate()` and `tests/test_nothing_local.py` (D4) — a reused or `land_rest` landing no longer scans text the person wrote after the last round gate (`tell`, reviews, landing records)

### Call 4

Command:
    git diff 6abf509ad8f1a74320ca1b0dd5b868ff996ac61b -- plugins/factory/README.md docs/REFERENCE.md plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    +  ship.
     - **Records the script vouches for.** Before it writes a gate, build or accept record
       (`build/round-<N>.gate.md`, `build/land-<n>.gate.md`, `build/land-<n>.build.md`,
       `build/land-accept.md`, and `sdlc.py gate`'s `build/gate.md`), the script appends the record's
    diff --git a/plugins/factory/skills/land/SKILL.md b/plugins/factory/skills/land/SKILL.md
    index 2fd9ad2d..6070b6bc 100644
    --- a/plugins/factory/skills/land/SKILL.md
    +++ b/plugins/factory/skills/land/SKILL.md
    @@ -295,7 +295,10 @@ commands, and only one loop runs at a time (the run lock). The steps:
       (`Exit: reused`, nothing run) and its reading says `gate_reused`, or, where the round ran
       `round_check`, names `gate` with `rest`, and `gate <NNN> --land` runs the base branch's
       `commands.land_rest`, what the round left out, in `check`'s place (`Scope: land_rest`). The
    -  change's commit then says how it was gated, `gate=` on its `Sdlc-Landed:` line.
    +  change's commit then says how it was gated, `gate=` on its `Sdlc-Landed:` line. Every landing
    +  gate, a reused one too, is red with nothing run (`Exit: leak`) while a change folder it covers
    +  holds a line the leak scan refuses: the record names each file and line, and `factory.py defuse
    +  NNN` rewrites them.
     - **`build`**: `gate <NNN> --land --build`, the base branch's `[commands] build`, once at the
       stack's tip after its gate is green, when the base branch sets it and a change calls for it (a
       path matching its `build_when`, `build_when` unset or not a valid regex, or a `[review]

