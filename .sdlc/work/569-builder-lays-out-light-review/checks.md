# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The builder's prompt says the skip line and its limits

R16: only reverting the prose could drop the line's shape, its first-report and light-depth limits,
or the refusal of a floor or joining reviewer from `plugins/factory/agents/builder.md`.

```sh
f=plugins/factory/agents/builder.md && t=$(tr -s '[:space:]' ' ' < "$f") && printf '%s' "$t" | grep -qF -- '`- SKIP REVIEW: <reviewer>: <why>`' && printf '%s' "$t" | grep -qF "from the run's first report alone, and only at the light depth" && printf '%s' "$t" | grep -qF 'or of one that joins by its own rule (`docs`, `ui`, `ux`) is refused'
```

## The factory README's [light] comment names the skips

R16: only reverting the comment could stop `[light]`'s configuration line saying the first builder
report may skip the added reviewers, and that a set list skips nothing.

```sh
grep -qF 'builder report may skip either, with a reason' plugins/factory/README.md && grep -qF 'the floor, so nothing is skipped' plugins/factory/README.md
```

## The factory README's round rules lay out the panel

R16: only reverting the prose could drop the panel from *Rounds that converge* (*Depth follows
risk*).

```sh
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '**The builder lays out the panel.** With `[light] reviewers` unset'
```

## The factory README lists the panel record

R16: only reverting the row could drop `build/round-<N>.panel.md` from *What it leaves in the
change's folder*.

```sh
grep -qF 'build/round-<N>.panel.md      SKIP: <reviewer>: <why> lines' plugins/factory/README.md
```

## The factory README's defaults say why the builder may skip

R16: only reverting the bullet could drop the reason from *Why these defaults*.

```sh
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '**The builder may skip the added light reviewers, never `code`**'
```

## The build skill quotes the question's skip clause

R16: only reverting the quote could drop the skip clause from the build skill's quoted details,
which `tests/test_skills.py` reads unwrapped too.

```sh
f=plugins/factory/skills/build/SKILL.md && grep -qF 'less any of <skippable> its' "$f" && grep -qF "builder's first report skips with a reason, plus one docs-only round" "$f"
```
