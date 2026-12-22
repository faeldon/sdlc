# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## Setup says a repo can land through pull requests and offers pr-check

R15: two mentions in the skill's prose, in Step 0's `complete` stop and in Step 6, so only taking
one out could fail this.

```sh
zero=$(sed -n '/^## Step 0 /,/^## Step 4 /p' skills/setup/SKILL.md | tr -s '[:space:]' ' ') &&
six=$(sed -n '/^## Step 6 /,$p' skills/setup/SKILL.md | tr -s '[:space:]' ' ') &&
printf '%s' "$zero" | grep -qF 'with `git.land` `pr`' &&
printf '%s' "$zero" | grep -qF '[git] land = "pr"' &&
printf '%s' "$zero" | grep -qF 'sdlc.py pr-check' &&
printf '%s' "$six" | grep -qF 'With `archive.target` `github`' &&
printf '%s' "$six" | grep -qF '[git] land = "pr"' &&
printf '%s' "$six" | grep -qF 'sdlc.py pr-check'
```

## The reference says what is quoted, what pr-check advises and that setup offers it

R18: prose in one section of `docs/REFERENCE.md`, which only an edit to it could undo.

```sh
part=$(sed -n '/^### Landing through a pull request/,/^### Whether the factory/p' docs/REFERENCE.md | tr -s '[:space:]' ' ') &&
printf '%s' "$part" | grep -qF 'fixes `#12`' &&
printf '%s' "$part" | grep -qF 'merged branches deleted' &&
printf '%s' "$part" | grep -qF '`/sdlc:setup` offers'
```

## The tracker's interface lists the new method and the new key

R18: prose in *Writing a tracker* in `docs/CONTRIBUTING.md`, which only an edit to it could undo.

```sh
part=$(sed -n '/^## Writing a tracker/,$p' docs/CONTRIBUTING.md | tr -s '[:space:]' ' ') &&
printf '%s' "$part" | grep -qF '`defused(text)`' &&
printf '%s' "$part" | grep -qF 'delete_branch'
```
