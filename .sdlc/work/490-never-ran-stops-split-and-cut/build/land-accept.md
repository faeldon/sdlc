ACCEPT: PASS

## Attempt 1

Held: The behaviour check cites only its own calls: `f=plugins/factory/agents/reviewer-behaviour.md tr -s '[:space:]' ' ' < "$f" | grep -qF '`## Evidence` holds only calls this session made, each copied from the call as it was sent' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'never a command composed for the person, such as a `cd <path-to-clone> && …` line, a script you didn' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'or a pipe or a flag added after the run' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'A command for the person to try goes under `## Notes`, with no `$ `'` isn't read-only: `<` outside single quotes
Build: 6402000a17b45b78
By: precheck

- held: The behaviour check cites only its own calls: `f=plugins/factory/agents/reviewer-behaviour.md tr -s '[:space:]' ' ' < "$f" | grep -qF '`## Evidence` holds only calls this session made, each copied from the call as it was sent' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'never a command composed for the person, such as a `cd <path-to-clone> && …` line, a script you didn' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'or a pipe or a flag added after the run' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'A command for the person to try goes under `## Notes`, with no `$ `'` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: 6402000a17b45b78

- The behaviour check cites only its own calls: exit 0, passed
    (no output)
- The never-ran record and the chain reading are documented: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: b429cd4a23f13d1f
By: train

- The behaviour check cites only its own calls: exit 0, passed
    (no output)
- The never-ran record and the chain reading are documented: exit 0, passed
    (no output)
