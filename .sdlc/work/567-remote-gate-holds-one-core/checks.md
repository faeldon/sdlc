# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## This repo's round gate runs remote first

R15: only an edit to `.sdlc/config.toml` could move this repo's round gate back to one command, or
drop the comment saying which runs where.

```sh
grep -qx 'round_check = "./check.sh --round"' .sdlc/config.toml && grep -qx 'round_remote = "./check.sh --round --remote"' .sdlc/config.toml && grep -qF "# \`round_check\` here, on a gate's share" .sdlc/config.toml
```

## The docs name round_remote

R16: only an edit to the docs could take out what they say of `round_remote`, its exit 75 and the
fallback's gate's share.

```sh
grep -q '^round_remote = ' docs/REFERENCE.md || exit 1
for f in docs/REFERENCE.md plugins/factory/README.md docs/CONTRIBUTING.md .sdlc/SDLC.md; do
  for token in 'round_remote' '75' "gate's share"; do
    tr -s '[:space:]' ' ' < "$f" | grep -qF "$token" || { echo "$f lacks $token"; exit 1; }
  done
done
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "round's \`[commands] round_remote\` with an agent's share"
```
