# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2a53dc04-252b-4637-83e2-53a2c312995f
Task: land-review

### Call 1

Command:
    ls .sdlc/work/651-*/ .sdlc/work/651-*/build; cat .sdlc/work/651-*/intent.md; cat .sdlc/work/651-*/checks.md; git diff dd4d7f329a104c59b665519c3793d836748c5747...HEAD --stat
Exit: 0
Output:
     plugins/factory/scripts/patch_round.py             |  158 +-
     plugins/factory/scripts/run_state.py               |    9 +-
     plugins/factory/scripts/train.py                   |    3 +
     plugins/factory/scripts/tuning.py                  |    5 +-
     plugins/factory/skills/build/SKILL.md              |    3 +-
     scripts/board.py                                   |   16 +-
     scripts/run_records.py                             |    8 +
     tests/prompts/build-skip.txt                       |    2 +-
     tests/test_board.py                                |   38 +
     tests/test_factory_depth.py                        |  119 +-
     tests/test_factory_loop.py                         |    3 +-
     tests/test_factory_ui.py                           |  241 +-
     tests/test_land.py                                 |  180 +-
     tests/test_patch_round.py                          |  246 +-
     tests/test_preflight.py                            |   22 +
     tests/test_skills.py                               |    6 +-
     tests/test_train.py                                |  159 +-
     tests/test_train_lifecycle.py                      |    2 +
     tests/train_driver.py                              |    9 +-
     99 files changed, 15336 insertions(+), 312 deletions(-)

### Call 2

Command:
    cat .sdlc/work/651-*/build/land-1.gate.md .sdlc/work/651-*/build/land-accept.md; grep -n "^## \|^- \*\*R\|^R[0-9]" .sdlc/work/651-*/spec.md | head -60; cat .sdlc/work/651-*/decisions.md
Exit: 0
Output:
    138:R15. Ship's UI review never reads the base set as a change's screenshots: `_current_shots()`
    142:R16. The build question's UI clause says the condition: the ui and ux reviewers, "each left out of
    148:R17. The factory README says the new panels in four places. *Depth follows risk* names no test
    157:## Design
    186:R4 line from the same helper, with the gate left as the condition still to meet.
    228:## Contracts touched
    258:## Alternatives rejected
    281:- **Removing the patch round's review entirely** (0 kept in 41). A kept line's own role re-reading
    290:## Verification
    # Decisions

    - [x] D1 (security round 1, default): Should a patch round that a sensitive path makes due still get a security read? As written, R5 gives a due round only the roles that raised what it builds. R6 and R7 give a train round that fixes a red
      - OPTION: yes, add security on a sensitive path — keeps `[review] sensitive`'s promise for code written after the yes; costs one session on the rare sensitive patch
      - OPTION: no, as the spec has it — cheapest, and the records show 0 kept in 41; a sensitive path's patch is then judged by the gate alone
      - OPTION: the full panel on a sensitive path, the raised roles otherwise — closest to today on the risky case; costs the most there
      - WHY: `[review] sensitive` exists so that risky paths are never judged by the gate alone, and the patch-round records don't measure what sensitive paths would catch
      - REASON: policy
    - [x] D2 (builder round 2, finding): The round gate couldn't run off this machine, because the gate mirror's `.github/workflows/gate.yml` differs from this tree's, so `check` ran it locally. The mirror also warned that its Actions budget ru
    - [x] D3 (approver round 2, look): `landing.py` and `train.py` round rules R5 to R7 — a sensitive-path patch round with no security read. This is D1's choice, shown as its own look so the person decides it in `/sdlc-factory:decide`. → decid
      - RISK: medium: builder code on a sensitive path could land after the yes with only the gate behind it.

### Call 3

Command:
    git status --short | head; (uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_land.py tests/test_patch_round.py tests/test_factory_depth.py tests/test_factory_ui.py tests/test_board.py 2>&1 | tail -8); for p in "a[[:space:]]+Tier[[:space:]]+2's[[:space:]]+add[[:space:]]+the[[:space:]]+test[[:space:]]+reviewer[[:space:]]+too" 'and[[:space:]]+"test"[[:space:]]+for[[:space:]]+a[[:space:]]+Tier[[:space:]]+2' "the[[:space:]]+run's[[:space:]]+full-depth[[:space:]]+reviewers[[:space:]]+read[[:space:]]+its[[:space:]]+diff" "the[[:space:]]+test[[:space:]]+reviewer[[:space:]]+at[[:space:]]+Tier[[:space:]]+2"; do grep -Ezq "$p" plugins/factory/README.md plugins/factory/scripts/tuning.py; echo "old:$?"; done; grep -Ezq "screenshots[[:space:]]+match[[:space:]]+the[[:space:]]+base's" plugins/factory/README.md; echo "new:$?"
Exit: 0
Output:
     M .sdlc/work/651-reviews-run-where-they-catch/build/land-accept.md
     M .sdlc/work/651-reviews-run-where-they-catch/runs/land-step.md
     M .sdlc/work/651-reviews-run-where-they-catch/runs/land-times.jsonl
     M .sdlc/work/651-reviews-run-where-they-catch/runs/machine-use.jsonl
     M .sdlc/work/651-reviews-run-where-they-catch/runs/reviewer-behaviour.sessions
     M .sdlc/work/651-reviews-run-where-they-catch/runs/session-start.jsonl
    ?? .sdlc/work/651-reviews-run-where-they-catch/build/land-1.gate.md
    sssssssss..s..ss.........ss.....s.........ss..............ss......ssssss [ 66%]
    sss..s................sssss.ss..s......sss..s.....sss..s....sss..s...sss [ 72%]
    ..s..sss..s..ss..s..s................................................... [ 78%]
    ........................................................................ [ 83%]
    ........................................................................ [ 89%]
    ........................................................................ [ 94%]
    ....................................................................     [100%]
    1205 passed, 87 skipped in 377.36s (0:06:17)
    old:1
    old:1
    old:1
    old:1
    new:0

