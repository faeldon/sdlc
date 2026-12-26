# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## intent-leaves-its-own-issue-off-closes

R10: `/sdlc:intent`'s step after `new` leaves the number `new` took off `closes:`; only an edit of
that sentence could fail it.

```sh
tr -s '[:space:]' ' ' < skills/intent/SKILL.md | grep -qF 'every number of each but the number `new` took as the change'"'"'s own'
```

## triage-says-it-adopts

R14: triage's opening paragraph, its Step 4 question on issues and its Step 5 note each say an idea
or a bug filed from an issue is held on that issue, labelled with its kind, and no second issue is
opened; only rewording them could fail it.

```sh
f=skills/triage/SKILL.md; n=$(tr -s '[:space:]' ' ' < "$f" | grep -o 'held on that issue itself' | wc -l); m=$(tr -s '[:space:]' ' ' < "$f" | grep -o 'no second issue' | wc -l); k=$(tr -s '[:space:]' ' ' < "$f" | grep -o 'labelled with its kind' | wc -l); test "$n" -ge 3 && test "$m" -ge 3 && test "$k" -ge 3
```

## reference-names-the-filed-issue

R14: `docs/REFERENCE.md`'s table row and *Issues people file* say the same, and that an adopted
issue's body is never read and is kept below `<!-- sdlc:filed -->`; only rewording them could fail
it.

```sh
f=docs/REFERENCE.md; j=$(tr -s '[:space:]' ' ' < "$f"); n=$(printf '%s' "$j" | grep -o 'held on that issue itself' | wc -l); m=$(printf '%s' "$j" | grep -o 'no second issue' | wc -l); test "$n" -ge 2 && test "$m" -ge 2 && printf '%s' "$j" | grep -qF 'body is never read' && printf '%s' "$j" | grep -qF 'kept below `<!-- sdlc:filed -->`'
```

## contributing-names-the-tracker-calls

R14: `docs/CONTRIBUTING.md`'s *Writing a tracker* names `issue()`, `mark()`'s `label=` and
`keep_from`; only rewording it could fail it.

```sh
j=$(tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md); printf '%s' "$j" | grep -qF -- '- `issue(number)`:' && printf '%s' "$j" | grep -qF 'close=None, label=True)`' && printf '%s' "$j" | grep -qF '`keep_from`'
```
