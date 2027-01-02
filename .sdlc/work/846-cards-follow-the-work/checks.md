# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block, run under `set -e`, exits 0 within its time
> limit and leaves the working tree as it found it, so any command failing outside an `if` or
> `while` test, a `||` or `&&` list or a `!` fails it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The docs name the fixed landing and gone seeds

R9's words are prose, which only an edit that takes them out could change; each phrase is matched
across any whitespace, a line break included, so a rewrap never fails it.

```sh
grep -qzE 'built[[:space:]]+and[[:space:]]+checked,[[:space:]]+waiting[[:space:]]+for[[:space:]]+its[[:space:]]+landing' docs/REFERENCE.md
grep -czE 'nothing[[:space:]]+committed' docs/REFERENCE.md | grep -qx 0
grep -qzE 'lasts[[:space:]]+only[[:space:]]+until[[:space:]]+a[[:space:]]+patch[[:space:]]+round[[:space:]]+opened[[:space:]]+after[[:space:]]+it' docs/REFERENCE.md
grep -qzE 'A[[:space:]]+landing[[:space:]]+in[[:space:]]+flight[[:space:]]+is[[:space:]]+under[[:space:]]+Landing[[:space:]]+whatever[[:space:]]+its[[:space:]]+patch[[:space:]]+rounds[[:space:]]+say' docs/REFERENCE.md
grep -qzE '`Fixed[[:space:]]+in[[:space:]]+patch[[:space:]]+round[[:space:]]+1[[:space:]]+·[[:space:]]+land[[:space:]]+it`' docs/REFERENCE.md
grep -qzE '`<id>[[:space:]]+left[[:space:]]+the[[:space:]]+register`,[[:space:]]+`<id>[[:space:]]+taken[[:space:]]+by[[:space:]]+<change>`' docs/REFERENCE.md
grep -qzE 'A[[:space:]]+put-back[[:space:]]+change[[:space:]]+with[[:space:]]+a[[:space:]]+patch[[:space:]]+round[[:space:]]+running[[:space:]]+is[[:space:]]+under[[:space:]]+Building[[:space:]]+unless[[:space:]]+its[[:space:]]+landing[[:space:]]+is[[:space:]]+under[[:space:]]+way' skills/status/SKILL.md
grep -qzE 'PATCH-ROUNDS:[[:space:]]+<k>' plugins/factory/README.md
```

## The seed card names its gone seeds

The page builds the gone line with `textContent`, never from a string of HTML, which only a revert
of that line could change.

```sh
grep -qF 'line.textContent = g.by ? `${g.id} taken by ${g.by}` : `${g.id} left the register`;' scripts/board.html
grep -qF '(d.gone || []).map(goneLine)' scripts/board.html
```
