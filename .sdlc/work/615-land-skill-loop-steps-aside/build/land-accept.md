ACCEPT: PASS

## Attempt 1

Held: What the loop does lives in steps.md, not SKILL.md: `d=plugins/factory/skills/land steps=$(tr -s '[:space:]' ' ' < "$d/steps.md") && skill=$(tr -s '[:space:]' ' ' < "$d/SKILL.md") && case "$steps" in *'**What the loop does.**'*) ;; *) exit 1 ;; esac && case "$skill" in *'**What the loop does.**'*) exit 1 ;; esac && for b in commit stack resolve gate build patch marshal eject review accept checks close; do case "$steps" in *"- **\`$b\`**"*) ;; *) exit 1 ;; esac case "$skill" in *"- **\`$b\`**"*) exit 1 ;; esac done` isn't read-only: `$` outside single quotes
Build: 5717099d19653594
By: precheck

- held: What the loop does lives in steps.md, not SKILL.md: `d=plugins/factory/skills/land steps=$(tr -s '[:space:]' ' ' < "$d/steps.md") && skill=$(tr -s '[:space:]' ' ' < "$d/SKILL.md") && case "$steps" in *'**What the loop does.**'*) ;; *) exit 1 ;; esac && case "$skill" in *'**What the loop does.**'*) exit 1 ;; esac && for b in commit stack resolve gate build patch marshal eject review accept checks close; do case "$steps" in *"- **\`$b\`**"*) ;; *) exit 1 ;; esac case "$skill" in *"- **\`$b\`**"*) exit 1 ;; esac done` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: 5717099d19653594

- What the loop does lives in steps.md, not SKILL.md: exit 0, passed
    (no output)
- SKILL.md names steps.md with the condition that reads it: exit 0, passed
    (no output)
- The land skill dropped by at least 7,000 bytes: exit 0, passed
    (no output)
- The land skill's budget is unchanged: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: fabdb344ebb36284
By: train

- What the loop does lives in steps.md, not SKILL.md: exit 0, passed
    (no output)
- SKILL.md names steps.md with the condition that reads it: exit 0, passed
    (no output)
- The land skill dropped by at least 7,000 bytes: exit 0, passed
    (no output)
- The land skill's budget is unchanged: exit 0, passed
    (no output)
