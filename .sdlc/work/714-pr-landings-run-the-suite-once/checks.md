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

## The base names the pull-request gate

714 R2: the config's two values are lines a revert alone removes; `tests/test_ci.py` already reads
`[git] pr_checks` through TOML, so a misplaced key fails the suite there.

```sh
grep -qxF 'pr_checks = ["linux", "windows"]' .sdlc/config.toml
grep -qxF 'pr_rest = "claude plugin validate --strict . && claude plugin validate --strict plugins/factory"' .sdlc/config.toml
grep -cxF 'pr_rest = "claude plugin validate --strict . && claude plugin validate --strict plugins/factory"' .sdlc/config.toml | grep -qx 1
```

## The skip decision gets the deep review

714 R10: one line in `[review] sensitive`, which only a revert removes.

```sh
grep -qxF '  "tests/ci_skip.py",' .sdlc/config.toml
grep -qxF '  "tests/remote_gate.py",' .sdlc/config.toml
```

## The docs name the pull-request gate

714 R11: prose in the process doc, the contributing guide and the config's comment, which only a
rewrite could undo.

```sh
grep -qzE 'A[[:space:]]+landing[[:space:]]+through[[:space:]]+a[[:space:]]+pull[[:space:]]+request[[:space:]]+is[[:space:]]+gated[[:space:]]+by[[:space:]]+CI.s[[:space:]]+`linux`[[:space:]]+and[[:space:]]+`windows`' .sdlc/SDLC.md
grep -qzE 'the[[:space:]]+`pr_rest`,[[:space:]]+with[[:space:]]+no[[:space:]]+run[[:space:]]+on[[:space:]]+the[[:space:]]+mirror' .sdlc/SDLC.md
grep -qzE 'A[[:space:]]+direct[[:space:]]+landing.s[[:space:]]+gate[[:space:]]+is[[:space:]]+the[[:space:]]+whole[[:space:]]+suite' .sdlc/SDLC.md
grep -qzE 'It[[:space:]]+skips[[:space:]]+its[[:space:]]+suite[[:space:]]+on[[:space:]]+a[[:space:]]+push[[:space:]]+to[[:space:]]+`main`[[:space:]]+that[[:space:]]+GitHub.s[[:space:]]+merge[[:space:]]+of[[:space:]]+a[[:space:]]+tested[[:space:]]+pull[[:space:]]+request' docs/CONTRIBUTING.md
grep -qzE 'Every[[:space:]]+other[[:space:]]+push[[:space:]]+runs[[:space:]]+it' docs/CONTRIBUTING.md
grep -qF '# A direct landing' .sdlc/config.toml
grep -qzE 'landing.s[[:space:]]+gate,[[:space:]]+tried[[:space:]]+first[[:space:]]+on[[:space:]]+the[[:space:]]+mirror' .sdlc/config.toml
```
