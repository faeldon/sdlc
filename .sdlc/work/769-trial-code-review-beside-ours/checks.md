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

## Nothing acts on the trial's result

R19: `trial.result()` is called from `factory.py`'s `cmd_trial()` alone, and nothing in `trial.py`
calls it; only a later edit adding a caller could fail this.

```sh
grep -cE '(^|[^`.a-z_])trial\.result\(' plugins/factory/scripts/factory.py | grep -qx 1
grep -rlE --include='*.py' '(^|[^`.a-z_])trial\.result\(' plugins scripts | grep -c . | grep -qx 1
grep -E '^def |(^|[^`.a-z_])trial\.result\(' plugins/factory/scripts/factory.py | grep -B1 -E 'trial\.result\(' | grep -qF 'def cmd_trial('
grep -nE '(^|[^`._a-zA-Z])result\(' plugins/factory/scripts/trial.py | grep -v 'def result(' | grep -c . | grep -qx 0
```

## The trial is on here

R20: this repo's `.sdlc/factory.toml` sets `[trial] code-review = true`, its comment says how the
trial ends and that the person decides, and the header names `[trial]`; only a revert of the
setting could fail it.

```sh
grep -A6 -x '\[trial\]' .sdlc/factory.toml | grep -qx 'code-review = true'
grep -qzE 'after[[:space:]]+30[[:space:]]+counted[[:space:]]+changes[[:space:]]+or' .sdlc/factory.toml
grep -qzE 'The[[:space:]]+person[[:space:]]+decides[[:space:]]+what[[:space:]]+stays' .sdlc/factory.toml
grep -qzE 'and[[:space:]]+\[trial\][[:space:]]+differ[[:space:]]+from[[:space:]]+the[[:space:]]+defaults' .sdlc/factory.toml
```

## The trial's docs

R21: the factory README's bullet, commented key and *Mechanism* paragraph, CONTRIBUTING.md's
*Layout* row, and FEATURES.md's `trial` entry and build entry; only removing a doc line could fail
it.

```sh
grep -qzE -- '-[[:space:]]+\*\*A[[:space:]]+trial:[[:space:]]+`/code-review`[[:space:]]+beside[[:space:]]+our[[:space:]]+code[[:space:]]+reviewer' plugins/factory/README.md
grep -qzE '#[[:space:]]+code-review[[:space:]]+=[[:space:]]+true' plugins/factory/README.md
grep -qzE 'lives[[:space:]]+in[[:space:]]+`scripts/trial.py`' plugins/factory/README.md
grep -qzE '\|[[:space:]]+`plugins/factory/scripts/trial.py`[[:space:]]+\|' docs/CONTRIBUTING.md
grep -qzE -- '-[[:space:]]+\*\*`trial`\*\*:' docs/FEATURES.md
grep -qzE 'round[[:space:]]+1[[:space:]]+runs[[:space:]]+`/code-review`[[:space:]]+beside[[:space:]]+the[[:space:]]+code[[:space:]]+reviewer[[:space:]]+too' docs/FEATURES.md
grep -qzE '`command:code-review`[[:space:]]+\(keep\)' docs/FEATURES.md
```
