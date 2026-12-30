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

## docs name the pull-request gate

708 R15: REFERENCE.md's config block lists both keys, its pull-request section says what the gate
runs where, the `required checks` prerequisite and how a host skips the run after a merge, and the
factory README and the land skill's `pr.md` say the same; only an edit taking the prose out fails it.

```sh
grep -qF 'rest-pr' docs/REFERENCE.md
grep -qF '["check"]' docs/REFERENCE.md
grep -qzE 'Scope:[[:space:]]+pr_rest' docs/REFERENCE.md
grep -qzE 'checks[[:space:]]+as[[:space:]]+the[[:space:]]+gate:[[:space:]]+`\[git\][[:space:]]+pr_checks`' docs/REFERENCE.md
grep -qzE 'pr-check.s[[:space:]]+.required[[:space:]]+checks.' docs/REFERENCE.md
grep -qzE 'match[[:space:]]+by[[:space:]]+tree' docs/REFERENCE.md
grep -qzE 'a[[:space:]]+direct[[:space:]]+landing,[[:space:]]+a[[:space:]]+release[[:space:]]+and[[:space:]]+a[[:space:]]+publish' docs/REFERENCE.md
grep -qzE 'writes[[:space:]]+neither[[:space:]]+the[[:space:]]+ruleset[[:space:]]+nor[[:space:]]+the[[:space:]]+workflow' docs/REFERENCE.md
grep -qzE '\[git\][[:space:]]+pr_checks' plugins/factory/README.md
grep -qF 'gate=pr' plugins/factory/README.md
grep -qzE '\[git\][[:space:]]+pr_checks' plugins/factory/skills/land/pr.md
grep -qF 'pr_gate' plugins/factory/skills/land/pr.md
```
