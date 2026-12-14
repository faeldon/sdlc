ACCEPT: PASS

## Attempt 1

Held: The approver's doc says an undone item may wrap: `tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -qF 'A long line may wrap onto lines indented under it'` isn't read-only: `<` outside single quotes
Build: da328b1fd72157a0
By: precheck

- held: The approver's doc says an undone item may wrap: `tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -qF 'A long line may wrap onto lines indented under it'` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: da328b1fd72157a0

- The approver's doc says an undone item may wrap: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 0dd0f4c80819c755
By: train

- The approver's doc says an undone item may wrap: exit 0, passed
    (no output)
