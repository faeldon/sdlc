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

## The docs say an answer starts one landing

R9: the factory README's *Short questions* paragraph, REFERENCE.md after 835's sentence, the land
skill's Step 3 and `LAND_SHOWN`'s comment each say it; only a revert of their prose could fail it.

```sh
grep -qzE 'An[[:space:]]+answer[[:space:]]+starts[[:space:]]+one[[:space:]]+landing' plugins/factory/README.md
grep -qzE 'An[[:space:]]+answer[[:space:]]+starts[[:space:]]+one[[:space:]]+landing[[:space:]]+\(843\)' docs/REFERENCE.md
grep -qzE 'An[[:space:]]+answer[[:space:]]+starts[[:space:]]+one[[:space:]]+landing' plugins/factory/skills/land/SKILL.md
grep -qzE 'marked[[:space:]]+used[[:space:]]+by[[:space:]]+`train[[:space:]]+--begin[[:space:]]+--by[[:space:]]+person`' plugins/factory/scripts/landing.py
```

## The summary's docs name the notes

R13: the factory README's autopilot summary paragraph and the autopilot skill's account of
`summary.md` name the approver's notes; only a revert of their prose could fail it.

```sh
grep -qzE "what[[:space:]]+landed,[[:space:]]+each[[:space:]]+change[[:space:]]+with[[:space:]]+the[[:space:]]+approver's[[:space:]]+notes" plugins/factory/README.md
grep -qzE "what[[:space:]]+landed,[[:space:]]+each[[:space:]]+change[[:space:]]+with[[:space:]]+the[[:space:]]+approver's[[:space:]]+notes" plugins/factory/skills/autopilot/SKILL.md
```

## The first landing's words are documented

R18: the factory README names a round's file apart at a first landing, to be staged or moved out,
and keeps 828's way for a put-back; only a revert of its prose could fail it.

```sh
grep -qzE 'named[[:space:]]+apart[[:space:]]+at[[:space:]]+a[[:space:]]+first[[:space:]]+landing' plugins/factory/README.md
grep -qzE 'staged[[:space:]]+with[[:space:]]+`git[[:space:]]+add`[[:space:]]+to[[:space:]]+land[[:space:]]+it' plugins/factory/README.md
grep -qzE 'changed[[:space:]]+since[[:space:]]+its[[:space:]]+last[[:space:]]+review,[[:space:]]+or[[:space:]]+moved[[:space:]]+out[[:space:]]+of[[:space:]]+the[[:space:]]+worktree' plugins/factory/README.md
grep -qzE 'copied[[:space:]]+outside[[:space:]]+the[[:space:]]+worktree[[:space:]]+and[[:space:]]+removed[[:space:]]+before[[:space:]]+the[[:space:]]+next[[:space:]]+patch[[:space:]]+round' plugins/factory/README.md
```
