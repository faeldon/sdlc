ACCEPT: PASS

## Attempt 1

Held: The docs name the issue register's history: `ref=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) && agents=$(tr -s '[:space:]' ' ' < AGENTS.md) && printf '%s' "$ref" | grep -qF '**Where the register was.**' && printf '%s' "$ref" | grep -qF 'window splits into spans' && printf '%s' "$ref" | grep -qF '`switched`, the date of the first commit in the window that put the register on issues' && printf '%s' "$ref" | grep -qF 'reads the drops back from their closed GitHub issues' && printf '%s' "$ref" | grep -qF '<!-- sdlc:dropped reached=<stage> proposed=<I ids or -> -->' && printf '%s' "$ref" | grep -qF '`Sdlc-Seeds: <ids>` line' && printf '%s' "$ref" | grep -qF 'beside `Sdlc-Counted`' && printf '%s' "$agents" | grep -qF 'reads a drop made through a pull request back from its closed issue' && printf '%s' "$agents" | grep -qF 'drops through a pull request back from their issues'` isn't read-only: `$` outside single quotes
Build: 8d70e09a7151bf13
By: precheck

- held: The docs name the issue register's history: `ref=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) && agents=$(tr -s '[:space:]' ' ' < AGENTS.md) && printf '%s' "$ref" | grep -qF '**Where the register was.**' && printf '%s' "$ref" | grep -qF 'window splits into spans' && printf '%s' "$ref" | grep -qF '`switched`, the date of the first commit in the window that put the register on issues' && printf '%s' "$ref" | grep -qF 'reads the drops back from their closed GitHub issues' && printf '%s' "$ref" | grep -qF '<!-- sdlc:dropped reached=<stage> proposed=<I ids or -> -->' && printf '%s' "$ref" | grep -qF '`Sdlc-Seeds: <ids>` line' && printf '%s' "$ref" | grep -qF 'beside `Sdlc-Counted`' && printf '%s' "$agents" | grep -qF 'reads a drop made through a pull request back from its closed issue' && printf '%s' "$agents" | grep -qF 'drops through a pull request back from their issues'` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: c7d72009674af4fa

- The docs name the issue register's history: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 06080571da4313c7

- The docs name the issue register's history: exit 0, passed
    (no output)

## Attempt 4

Verdict: PASS
Build: eb4ee44bcb16acef
By: train

- The docs name the issue register's history: exit 0, passed
    (no output)
