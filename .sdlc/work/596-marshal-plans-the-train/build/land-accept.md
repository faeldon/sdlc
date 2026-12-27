ACCEPT: PASS

## Attempt 1

Held: marshal-goal: `f=plugins/factory/agents/marshal.md && t=$(tr -s '[:space:]' ' ' < "$f") && for s in "Land every change the person's yes covers that can land on its terms." "Put back, with why, what can't." "Stop for the person when the call is theirs." "Never land the batch at any cost" "You never edit a file, commit, push or run a step." "checks it before acting on it"; do printf '%s' "$t" | grep -qF "$s" || { echo "missing: $s"; exit 1; }; done` isn't read-only: `$` outside single quotes
Build: 17b81102afdfcafc
By: precheck

- held: marshal-goal: `f=plugins/factory/agents/marshal.md && t=$(tr -s '[:space:]' ' ' < "$f") && for s in "Land every change the person's yes covers that can land on its terms." "Put back, with why, what can't." "Stop for the person when the call is theirs." "Never land the batch at any cost" "You never edit a file, commit, push or run a step." "checks it before acting on it"; do printf '%s' "$t" | grep -qF "$s" || { echo "missing: $s"; exit 1; }; done` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: 9e77750722cc05e9

- marshal-goal: exit 0, passed
    (no output)
- marshal-docs: exit 0, passed
    (no output)
- round-diffs-cite-d1: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 6ffbdb38c066871f
By: train

- marshal-goal: exit 0, passed
    (no output)
- marshal-docs: exit 0, passed
    (no output)
- round-diffs-cite-d1: exit 0, passed
    (no output)
