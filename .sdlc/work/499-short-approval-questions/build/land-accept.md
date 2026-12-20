ACCEPT: PASS

## Attempt 1

Held: show the details in the build and land WAITs: `for s in build land; do f=plugins/factory/skills/$s/SKILL.md; tr -s '[:space:]' ' ' < "$f" | grep -qF '**`show the details`**, chosen or typed (in Other or in the text fallback), prints' && tr -s '[:space:]' ' ' < "$f" | grep -qF '`details` whole, exactly as printed, then asks the same dialog again' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'It writes nothing and approves nothing.' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'typed, is taken as that answer' && grep -qF '> `Approve, on the full terms show the details prints? (yes' "$f" || exit 1; done` isn't read-only: `$` outside single quotes
Build: 2fb98555d93e26c1
By: precheck

- held: show the details in the build and land WAITs: `for s in build land; do f=plugins/factory/skills/$s/SKILL.md; tr -s '[:space:]' ' ' < "$f" | grep -qF '**`show the details`**, chosen or typed (in Other or in the text fallback), prints' && tr -s '[:space:]' ' ' < "$f" | grep -qF '`details` whole, exactly as printed, then asks the same dialog again' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'It writes nothing and approves nothing.' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'typed, is taken as that answer' && grep -qF '> `Approve, on the full terms show the details prints? (yes' "$f" || exit 1; done` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: a2b072fb6bc7180c

- show the details in the build and land WAITs: exit 0, passed
    (no output)
- the shape is documented: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 0b7348fe2357fb95
By: train

- show the details in the build and land WAITs: exit 0, passed
    (no output)
- the shape is documented: exit 0, passed
    (no output)
