# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ff3288a1-a8aa-49e5-a037-fdd5ec6b91c1
Task: land-review

### Call 1

Command:
    git diff --stat 99e39ee9a52a9e989a7546884b9f77140f6d8638...HEAD && ls .sdlc/work/512-product-doc-horizon .sdlc/work/512-product-doc-horizon/build
Exit: 0
Output:
     35 files changed, 1442 insertions(+), 9 deletions(-)
    .sdlc/work/512-product-doc-horizon:
    build
    checks.md
    decision.md
    findings.md
    intent.md
    plan.md
    reviews
    runs

    .sdlc/work/512-product-doc-horizon/build:
    land-1.gate.md
    land-2.gate.md
    land-accept.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 2

Command:
    git diff 99e39ee9a52a9e989a7546884b9f77140f6d8638...HEAD -- .sdlc/PRODUCT.md defaults/PRODUCT.md docs skills .sdlc/setup.json
Exit: 0
Output:
     - Editing code, skills, the process doc, the policy doc, the review doc or `.sdlc/config.toml`:
       that's a change, through `/sdlc:intent`.
    -- Editing the product doc's users, problem, measures or bets: only its outcome lines.
    +- Editing the product doc's users, problem, measures, bets or Horizon: only its outcome lines.
     - Quoting evidence output into the direction doc, the product doc or `.sdlc/work/inbox.md`: findings
       are written in this skill's own words, and a line of evidence goes in only when the human
       approves that line at the WAIT. Evidence can hold what a host's users did. The same holds for
    diff --git a/skills/setup/drafts.md b/skills/setup/drafts.md
    index f04f319fd..9e8896e85 100644
    --- a/skills/setup/drafts.md
    +++ b/skills/setup/drafts.md
    @@ -186,6 +186,8 @@ title: it says what the plugin reads from the doc, which whoever edits it later
         "users get their data out without asking for help" is an outcome), then take their answer.
       - **Bets:** no question of their own. Draft one or two from what the outcomes assume, for the
         human to correct.
    +  - **Horizon:** no question and no draft: the long-term ideas are the person's own, and the
    +    section's prompt stays for them to fill or delete.

       Say that from then on each new intent proposes a `serves:` line, and a change with none reads as
       serving no outcome, and add the `retro.evidence` commands to `.sdlc/config.toml`.

### Call 3

Command:
    grep -rli 'horizon' scripts plugins/factory/scripts; echo done
Exit: 0
Output:
    scripts/retro.py
    done

### Call 4

Command:
    grep -n -i 'horizon' scripts/retro.py
Exit: 0
Output:
    48:ESCAPE_HORIZON_DAYS = 28
    2260:    version within `ESCAPE_HORIZON_DAYS` of its close, by `_version_split()`'s rule."""
    2550:    days = versions.get("horizon_days")
    2699:    days = versions.get("horizon_days")
    5715:    left out) over an equal horizon (429 R5, R6): each version's closed changes, and the
    5716:    attributed bugs reported within `ESCAPE_HORIZON_DAYS` of their introducing change's close,
    5729:    counts only within `ESCAPE_HORIZON_DAYS` of its change's close. A version is `shown` once its
    5730:    newest change closed that long before `today`, so every shown row has had the whole horizon
    5732:    horizon = ESCAPE_HORIZON_DAYS
    5747:        if days is not None and days <= horizon:
    5753:        if age is not None and age >= horizon:
    5759:            reached = date.fromisoformat(row["newest"]) + timedelta(days=horizon)
    5763:    return {"horizon_days": horizon, "shown": shown, "not_yet": not_yet}

