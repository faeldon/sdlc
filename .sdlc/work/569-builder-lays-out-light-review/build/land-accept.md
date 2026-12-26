ACCEPT: PASS

## Attempt 1

Held: The builder's prompt says the skip line and its limits: `f=plugins/factory/agents/builder.md && t=$(tr -s '[:space:]' ' ' < "$f") && printf '%s' "$t" | grep -qF -- '`- SKIP REVIEW: <reviewer>: <why>`' && printf '%s' "$t" | grep -qF "from the run's first report alone, and only at the light depth" && printf '%s' "$t" | grep -qF 'or of one that joins by its own rule (`docs`, `ui`, `ux`) is refused'` isn't read-only: `$` outside single quotes
Build: 2b7455f1c21a0a90
By: precheck

- held: The builder's prompt says the skip line and its limits: `f=plugins/factory/agents/builder.md && t=$(tr -s '[:space:]' ' ' < "$f") && printf '%s' "$t" | grep -qF -- '`- SKIP REVIEW: <reviewer>: <why>`' && printf '%s' "$t" | grep -qF "from the run's first report alone, and only at the light depth" && printf '%s' "$t" | grep -qF 'or of one that joins by its own rule (`docs`, `ui`, `ux`) is refused'` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: 93ae585a5b79a037

- The builder's prompt says the skip line and its limits: exit 0, passed
    (no output)
- The factory README's [light] comment names the skips: exit 0, passed
    (no output)
- The factory README's round rules lay out the panel: exit 0, passed
    (no output)
- The factory README lists the panel record: exit 0, passed
    (no output)
- The factory README's defaults say why the builder may skip: exit 0, passed
    (no output)
- The build skill quotes the question's skip clause: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 80eabff1a4bff7ef

- The builder's prompt says the skip line and its limits: exit 0, passed
    (no output)
- The factory README's [light] comment names the skips: exit 0, passed
    (no output)
- The factory README's round rules lay out the panel: exit 0, passed
    (no output)
- The factory README lists the panel record: exit 0, passed
    (no output)
- The factory README's defaults say why the builder may skip: exit 0, passed
    (no output)
- The build skill quotes the question's skip clause: exit 0, passed
    (no output)
