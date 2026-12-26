# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## Setup asks the move's question

R15: setup's `register` argument runs the move's check, then the move on the yes, under a rule of
its own, and the command stays out of the read-only list; only removing those lines could fail it.

```sh
tr -s '[:space:]' ' ' < skills/setup/register.md | grep -qF 'sdlc.py register --to github --check' &&
tr -s '[:space:]' ' ' < skills/setup/register.md | grep -qF 'sdlc.py register --to github --approved <approves>' &&
tr -s '[:space:]' ' ' < skills/setup/SKILL.md | grep -qF '"${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py register *)' &&
tr -s '[:space:]' ' ' < skills/setup/SKILL.md | grep -qF 'register.md' &&
tr -s '[:space:]' ' ' < skills/setup/SKILL.md | grep -qF 'the argument `tune` or `register`' &&
! sed -n '/^READ_ONLY = (/,/^)/p' scripts/sdlc.py | grep -qF '"register"'
```

## The docs name the move

R16: the reference and the agents' map say how a register moves, by which commit and on which
branch; only rewording those passages away could fail it.

```sh
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'Moving a register to GitHub issues: `/sdlc:setup register`.' &&
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '`Move the register to GitHub issues`' &&
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '`sdlc-register-<hex7>`, through a pull request' &&
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'stay local: the move posts none' &&
tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "a setup refresh's or a register move's own branch alone" &&
tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'sets the backend and removes the file together'
```
