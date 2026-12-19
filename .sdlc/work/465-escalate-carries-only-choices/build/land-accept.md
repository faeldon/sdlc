ACCEPT: PASS

## Attempt 1

Held: The approver's prompt gives the new rule: `f=plugins/factory/agents/approver.md tr -s '[:space:]' ' ' < "$f" | grep -qF 'Information is no reason to escalate' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'An open finding of any severity is never a SHOWN line' && tr -s '[:space:]' ' ' < "$f" | grep -qF '`- SHOWN: <what> — <why it is worth seeing>`' && tr -s '[:space:]' ' ' < "$f" | grep -qF -- '- RISK: <critical|high|medium|low>: <what breaks if it is wrong>`' && tr -s '[:space:]' ' ' < "$f" | grep -qF '`- PERSON: <what, who runs it>`' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'That section asks for a restart' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'What escalates still escalates'` isn't read-only: `<` outside single quotes
Build: 01bb1236d793208a
By: precheck

- held: The approver's prompt gives the new rule: `f=plugins/factory/agents/approver.md tr -s '[:space:]' ' ' < "$f" | grep -qF 'Information is no reason to escalate' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'An open finding of any severity is never a SHOWN line' && tr -s '[:space:]' ' ' < "$f" | grep -qF '`- SHOWN: <what> — <why it is worth seeing>`' && tr -s '[:space:]' ' ' < "$f" | grep -qF -- '- RISK: <critical|high|medium|low>: <what breaks if it is wrong>`' && tr -s '[:space:]' ' ' < "$f" | grep -qF '`- PERSON: <what, who runs it>`' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'That section asks for a restart' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'What escalates still escalates'` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: 01bb1236d793208a

- The approver's prompt gives the new rule: exit 0, passed
    (no output)
- Decide offers choices, never seen: exit 0, passed
    (no output)
- The docs say what a look and a shown note are: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 722fbe8337f8c4bd
By: train

- The approver's prompt gives the new rule: exit 0, passed
    (no output)
- Decide offers choices, never seen: exit 0, passed
    (no output)
- The docs say what a look and a shown note are: exit 0, passed
    (no output)
