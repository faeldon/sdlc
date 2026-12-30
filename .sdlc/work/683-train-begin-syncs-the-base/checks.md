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

## The docs name the train's pull

R12: each place that says what a factory landing does with a base only behind names the pull, and
no claim is left that land-check or the train refuses it for a hand pull; only an edit of the docs
could undo it.

```sh
grep -F 'pull-base' docs/REFERENCE.md plugins/factory/README.md AGENTS.md plugins/factory/skills/land/SKILL.md plugins/factory/skills/land/pr.md
grep -qzE 'sdlc\.py[[:space:]]+pull-base`[[:space:]]+makes[[:space:]]+the[[:space:]]+same[[:space:]]+pull[[:space:]]+alone' docs/REFERENCE.md
grep -qzE '`train[[:space:]]+--begin`[[:space:]]+runs[[:space:]]+`sdlc\.py[[:space:]]+pull-base`[[:space:]]+before[[:space:]]+pr-check' docs/REFERENCE.md
grep -qzE 'pulls[[:space:]]+it[[:space:]]+first[[:space:]]+through[[:space:]]+`sdlc\.py[[:space:]]+pull-base`' plugins/factory/README.md
grep -qzE 'alone[[:space:]]+at[[:space:]]+a[[:space:]]+train.s[[:space:]]+begin' plugins/factory/README.md
grep -qzE '`pull-base`[[:space:]]+alone,[[:space:]]+which[[:space:]]+a[[:space:]]+factory[[:space:]]+train.s[[:space:]]+begin[[:space:]]+runs' AGENTS.md
grep -qzE 'begin.s[[:space:]]+own[[:space:]]+first' plugins/factory/skills/land/SKILL.md
grep -qzE 'A[[:space:]]+refusal[[:space:]]+carries[[:space:]]+`pull`[[:space:]]+too' plugins/factory/skills/land/SKILL.md
grep -qzE 'only[[:space:]]+behind[[:space:]]+the[[:space:]]+remote.s[[:space:]]+is[[:space:]]+no[[:space:]]+refusal' plugins/factory/skills/land/pr.md
grep -czE 'brought[[:space:]]+to[[:space:]]+the[[:space:]]+remote.s[[:space:]]+with' plugins/factory/skills/land/pr.md | grep -qx 0
grep -czE 'met`\.[[:space:]]+The[[:space:]]+train[[:space:]]+commits' docs/REFERENCE.md | grep -qx 0
grep -czE 'way[[:space:]]+on\.[[:space:]]+The[[:space:]]+question[[:space:]]+says[[:space:]]+the[[:space:]]+batch' plugins/factory/README.md | grep -qx 0
```

## Survey's hint shows a bare path

R13: the survey skill's `argument-hint` shows a bare path beside `--paths`; only an edit of the
skill's frontmatter could undo it.

```sh
grep -qzE 'argument-hint:[[:space:]]+"[^"]*--paths[[:space:]]+<path>…\][[:space:]]+\[<path>…\]"' skills/survey/SKILL.md
```
