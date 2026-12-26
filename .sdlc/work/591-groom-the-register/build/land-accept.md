ACCEPT: PASS

## Attempt 1

Held: The groom pass says its steps: `t=$(tr -s '[:space:]' ' ' < skills/idea/groom.md) && for s in 'scripts/sdlc.py groom' 'Run `groom` first, before any agent' 'Only the seeds whose `moved` is true' 'Explore agent' 'sent in one message' '**keep**' '**reword**, an idea alone' '**retire**, with its kind' '**retag**' '/sdlc:bug --retag <id> <tag>' 'whose `taken_by` names an open change is named and left' 'groom --group "<id> <id>"' 'as an `After: <id>` line'; do printf '%s' "$t" | grep -qF -- "$s" || { echo "groom.md lacks: $s"; exit 1; }; done` isn't read-only: `$` outside single quotes
Build: 1716e008acebea30
By: precheck

- held: The groom pass says its steps: `t=$(tr -s '[:space:]' ' ' < skills/idea/groom.md) && for s in 'scripts/sdlc.py groom' 'Run `groom` first, before any agent' 'Only the seeds whose `moved` is true' 'Explore agent' 'sent in one message' '**keep**' '**reword**, an idea alone' '**retire**, with its kind' '**retag**' '/sdlc:bug --retag <id> <tag>' 'whose `taken_by` names an open change is named and left' 'groom --group "<id> <id>"' 'as an `After: <id>` line'; do printf '%s' "$t" | grep -qF -- "$s" || { echo "groom.md lacks: $s"; exit 1; }; done` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: 1716e008acebea30

- The groom pass says its steps: exit 0, passed
    (no output)
- Status picks Groom due after Retro due: exit 0, passed
    (no output)
- The docs name the groom: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 1e93c1729146a19d
By: train

- The groom pass says its steps: exit 0, passed
    (no output)
- Status picks Groom due after Retro due: exit 0, passed
    (no output)
- The docs name the groom: exit 0, passed
    (no output)
