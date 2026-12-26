# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The docs name the issue register's history

R21: the docs say how the retrospective reads the register span by span, the drops through a pull
request and the `Sdlc-Seeds` line; only an edit undoing that prose could fail it.

```sh
ref=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) && agents=$(tr -s '[:space:]' ' ' < AGENTS.md) && printf '%s' "$ref" | grep -qF '**Where the register was.**' && printf '%s' "$ref" | grep -qF 'window splits into spans' && printf '%s' "$ref" | grep -qF '`switched`, the date of the first commit in the window that put the register on issues' && printf '%s' "$ref" | grep -qF 'reads the drops back from their closed GitHub issues' && printf '%s' "$ref" | grep -qF '<!-- sdlc:dropped reached=<stage> proposed=<I ids or -> -->' && printf '%s' "$ref" | grep -qF '`Sdlc-Seeds: <ids>` line' && printf '%s' "$ref" | grep -qF 'beside `Sdlc-Counted`' && printf '%s' "$agents" | grep -qF 'reads a drop made through a pull request back from its closed issue' && printf '%s' "$agents" | grep -qF 'drops through a pull request back from their issues'
```
