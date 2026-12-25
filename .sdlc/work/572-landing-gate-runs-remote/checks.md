# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## gate.yml is the base branch's

R13: the mirror's copy of the workflow stays this tree's only while the file is byte for byte the
one the change began from, which only an edit to it could break.

```sh
git diff --quiet "$SDLC_BASE" -- .github/workflows/gate.yml
```

## This repo's landing gates run remote first

R14: the config's two key lines and what its comments say are text, which only an edit to the
config could change.

```sh
grep -qxF 'land_remote = "./check.sh --remote"' .sdlc/config.toml &&
grep -qxF 'bisect_remote = "./check.sh --failed --remote"' .sdlc/config.toml &&
config=$(tr -s '[:space:]#' ' ' < .sdlc/config.toml) &&
printf '%s' "$config" | grep -qF 'holding one agent slot' &&
printf '%s' "$config" | grep -qF 'on its 75, `check` here' &&
printf '%s' "$config" | grep -qF 'on its 75, `bisect_check` here' &&
printf '%s' "$config" | grep -qF 'nothing runs the whole suite on macOS before a change lands' &&
! printf '%s' "$config" | grep -qF 'every landing runs `check` in full on this machine'
```

## The docs say where a landing gate runs

R15: each doc's words about where a landing gate and a bisect run are prose, which only an edit to
them could change.

```sh
for f in docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/land/SKILL.md \
  docs/CONTRIBUTING.md .sdlc/SDLC.md check.sh tests/remote_gate.py tests/failed_gate.py; do
  for t in land_remote bisect_remote 'Remote:' 75; do
    grep -qF -- "$t" "$f" || { echo "$f lacks $t"; exit 1; }
  done
done
for f in docs/CONTRIBUTING.md .sdlc/SDLC.md; do
  tr -s '[:space:]' ' ' < "$f" | grep -qF 'nothing runs the whole suite on macOS before a change lands' ||
    { echo "$f lacks the macOS sentence"; exit 1; }
done
! tr -s '[:space:]' ' ' < .sdlc/SDLC.md | grep -qF 'nothing lands gated on Linux alone' &&
person=$(sed -n '/^#### Checks only a person runs/,/^#/p' .sdlc/SDLC.md | tr -s '[:space:]' ' ') &&
printf '%s' "$person" | grep -qF '`./check.sh --remote`' &&
printf '%s' "$person" | grep -qF '`./check.sh --failed --remote`' &&
! tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF "every landing's \`./check.sh\` and a bisect's"
```
