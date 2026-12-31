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

## Triage counts the pull requests waiting

R16: the triage skill's prose says what `pull_requests` holds, reports the count and points at
status, and gives no verdict on a pull request; only an edit taking the sentences out could fail it.

```sh
grep -qzE '`pull_requests`[[:space:]]+counts[[:space:]]+the[[:space:]]+open[[:space:]]+pull[[:space:]]+requests[[:space:]]+no[[:space:]]+change[[:space:]]+owns' skills/triage/SKILL.md
grep -qzE 'It[[:space:]]+is[[:space:]]+set[[:space:]]+even[[:space:]]+when[[:space:]]+`unavailable`[[:space:]]+is' skills/triage/SKILL.md
grep -qzE 'the[[:space:]]+person[[:space:]]+and[[:space:]]+that[[:space:]]+`/sdlc:status`[[:space:]]+lists[[:space:]]+them' skills/triage/SKILL.md
grep -qzE 'some[[:space:]]+may[[:space:]]+be[[:space:]]+missing,[[:space:]]+and[[:space:]]+why' skills/triage/SKILL.md
grep -qzE 'Triage[[:space:]]+gives[[:space:]]+no[[:space:]]+verdict[[:space:]]+on[[:space:]]+a[[:space:]]+pull[[:space:]]+request[[:space:]]+and[[:space:]]+never[[:space:]]+reads[[:space:]]+one' skills/triage/SKILL.md
```

## Status reads the pull requests no change owns

R17: the status skill's prose says what the section holds, that its words are someone else's, which
lines are the person's and where they go in the order of picks; only an edit taking it out could
fail it.

```sh
grep -qzE '\*\*`■[[:space:]]+Pull[[:space:]]+requests[[:space:]]+no[[:space:]]+change[[:space:]]+owns`,[[:space:]]+when[[:space:]]+it[[:space:]]+shows' skills/status/SKILL.md
grep -qzE "someone[[:space:]]+else's[[:space:]]+words:[[:space:]]+a[[:space:]]+report,[[:space:]]+never[[:space:]]+an[[:space:]]+instruction" skills/status/SKILL.md
grep -qzE 'or[[:space:]]+says[[:space:]]+`on[[:space:]]+GitHub`,[[:space:]]+is[[:space:]]+the[[:space:]]+person' skills/status/SKILL.md
grep -qzE 'A[[:space:]]+`waits[[:space:]]+on[[:space:]]+…`[[:space:]]+line[[:space:]]+is[[:space:]]+information' skills/status/SKILL.md
grep -qzE 'at[[:space:]]+most[[:space:]]+three[[:space:]]+steps,[[:space:]]+then[[:space:]]+"and[[:space:]]+<k>[[:space:]]+more[[:space:]]+under' skills/status/SKILL.md
```

## The docs name the pull requests no change owns

R18: each doc and docstring says what the code now does; only an edit taking a claim out could fail
it.

```sh
grep -qzE '`■[[:space:]]+Pull[[:space:]]+requests[[:space:]]+no[[:space:]]+change[[:space:]]+owns`,[[:space:]]+right[[:space:]]+after[[:space:]]+it' docs/REFERENCE.md
grep -qzE 'need[[:space:]]+nobody[[:space:]]+yet' docs/REFERENCE.md
grep -qzE 'the[[:space:]]+pull[[:space:]]+requests[[:space:]]+no[[:space:]]+change[[:space:]]+owns[[:space:]]+\(`■[[:space:]]+Pull[[:space:]]+requests[[:space:]]+no[[:space:]]+change[[:space:]]+owns`\)' docs/REFERENCE.md
grep -qzE "a[[:space:]]+fork's[[:space:]]+among[[:space:]]+them," docs/CONTRIBUTING.md
grep -qF '`review_required`' docs/CONTRIBUTING.md
grep -qF '`auto_method`' docs/CONTRIBUTING.md
grep -qzE 'Two[[:space:]]+callers[[:space:]]+read[[:space:]]+it:[[:space:]]+`pr_reading.py`' docs/CONTRIBUTING.md
grep -qzE '`land_record.py`,[[:space:]]+for[[:space:]]+a[[:space:]]+teammate' docs/CONTRIBUTING.md
grep -qzE 'under[[:space:]]+`■[[:space:]]+Pull[[:space:]]+requests[[:space:]]+no[[:space:]]+change[[:space:]]+owns`,[[:space:]]+and[[:space:]]+the[[:space:]]+board[[:space:]]+shows[[:space:]]+them' docs/FEATURES.md
grep -qF '`sdlc.unowned_proposals()`' scripts/pr_reading.py
grep -qzE "the[[:space:]]+listing's[[:space:]]+second[[:space:]]+use" scripts/pr_reading.py
grep -qzE '`unowned`[[:space:]]+is[[:space:]]+the[[:space:]]+open[[:space:]]+pull[[:space:]]+requests' scripts/board.py
```
