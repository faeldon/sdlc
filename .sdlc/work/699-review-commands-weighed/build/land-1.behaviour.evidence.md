# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3912671f-9102-4270-8e02-9a61c41affc5
Task: land-review

### Call 1

Command:
    ls .sdlc/work/699-review-commands-weighed .sdlc/work/699-review-commands-weighed/build; cat .sdlc/work/699-review-commands-weighed/intent.md; cat .sdlc/work/699-review-commands-weighed/checks.md; git diff --stat b34c5f3c26d2538f70be117739c0a364431b2a80...HEAD
Exit: 0
Output:
     .../work/699-review-commands-weighed/evaluation.md | 169 ++++
     .sdlc/work/699-review-commands-weighed/findings.md |  28 +
     .sdlc/work/699-review-commands-weighed/intent.md   | 135 ++++
     .sdlc/work/699-review-commands-weighed/notes.md    |  11 +
     .../reviews/round-1/code.md                        |  26 +
     .../reviews/round-1/docs.md                        |  13 +
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../699-review-commands-weighed/runs/checks-told   |   2 +
     .../699-review-commands-weighed/runs/costs.jsonl   |   5 +
     .../699-review-commands-weighed/runs/land-step.md  |   6 +
     .../runs/machine-use.jsonl                         |  48 ++
     .../work/699-review-commands-weighed/runs/owed.md  |   5 +
     .../runs/ready-waits.jsonl                         |   2 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   4 +
     .../work/699-review-commands-weighed/runs/step.md  |   7 +
     docs/FEATURES.md                                   |   8 +-
     29 files changed, 1527 insertions(+), 4 deletions(-)

### Call 2

Command:
    git diff b34c5f3c26d2538f70be117739c0a364431b2a80...HEAD -- docs/FEATURES.md; cd .sdlc/work/699-review-commands-weighed; grep -nE '^### Verdict' -A2 evaluation.md; cat build/round-1.gate.md; cat notes.md; cd ../../..; for p in 'Overlaps: `command:code-review` (keep), `command:ship` (unevaluated), `command:steward` (unevaluated). Specified: `skills/ship/SKILL.md`.' 'Overlaps: `command:code-review` (keep). Specified: `plugins/factory/skills/build/SKILL.md`.' 'Overlaps: `command:simplify` (keep). Specified: `guide/review.md`.' 'Overlaps: `command:security-review` (keep). Specified: `agents/security.md`.'; do grep -cF "$p" docs/FEATURES.md; done
    E=.sdlc/work/699-review-commands-weighed/evaluation.md
    for v in '/sdlc:ship' '/sdlc-factory:build' 'ship-security' 'cost'; do grep -qzE "### Verdict on \`$v\`[[:space:]]+\*\*Keep\.\*\*" $E && echo ok $v; done
Exit: 0
Output:
        its output went to the session that ran the check
    # Notes

    > Improvements the comparison turned up in today's code, each an unticked line for the landing to
    > file. Each was checked again against `main` at `4bb6f11d` before it was written.

    ## Seeds

    - [x] [bug] `/sdlc:review-pr` pre-approves `Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py review-pr *)`, which covers `--post`, and `--render` prints the key for each verdict (`pull_review._rendered()`). So only the s
    - [x] [bug] `cmd_tell()`, `cmd_answer()` and `cmd_decisions()` in `factory.py` each read and rewrite `decisions.md` with no lock. `cmd_answer()`'s and `cmd_decisions()`'s docstrings say another writer of the same ledger needs one first, whi
    - [x] [nit] `panel_reading()` loads the base branch's `factory.toml` a second time (`base_config()`) for the `[light]` values `_base_panel()` already set into `cfg` in `load_config()`, so its floor always matches `light_reviewers(cfg)` and
    - [x] [nit] `train._bring_up_behind()` runs all of `landing._behind_base()`'s git reads (a merge base and a `diff --name-only` as well as the count) and uses only the count; and `_landing_hashes()` has `_tree_hashes()` read and hash every c
    1
    1
    1
    1
    ok /sdlc:ship
    ok /sdlc-factory:build
    ok ship-security
    ok cost

