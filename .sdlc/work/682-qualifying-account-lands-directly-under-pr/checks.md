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

## The close skill offers the direct answer

R20: the skill's text is all that offers the third answer and runs it with its own key, so only an
edit taking those lines out could fail this.

```sh
grep -qF 'direct.offered' skills/close/pull-request.md
grep -qzE 'yes,[[:space:]]+land[[:space:]]+it[[:space:]]+directly`,[[:space:]]+with[[:space:]]+`direct.preview`' skills/close/pull-request.md
grep -qzE 'close[[:space:]]+<NNN>[[:space:]]+--way[[:space:]]+direct[[:space:]]+--approved[[:space:]]+<direct.approves>' skills/close/pull-request.md
grep -qzE 'answer[[:space:]]+`yes`[[:space:]]+to[[:space:]]+propose[[:space:]]+it' skills/close/pull-request.md
grep -qF 'direct.preview' skills/close/SKILL.md
```

## The docs name the direct landing

R21: each doc says what the direct landing is in prose, so only an edit taking it out could fail
this.

```sh
grep -qzE 'Landing[[:space:]]+directly:[[:space:]]+`\[git\][[:space:]]+direct`' docs/REFERENCE.md
grep -qzE 'is[[:space:]]+no[[:space:]]+boundary' docs/REFERENCE.md
grep -qzE 'a[[:space:]]+ruleset[[:space:]]+stays[[:space:]]+optional' docs/REFERENCE.md
grep -qzE 'Sdlc-LandedVia:[[:space:]]+way=direct' docs/REFERENCE.md
grep -qF 'way=direct' scripts/metrics.py
grep -qF 'way=direct' docs/FEATURES.md
grep -qF '_push_direct()' AGENTS.md
grep -qzE 'yes,[[:space:]]+land[[:space:]]+it[[:space:]]+directly' AGENTS.md
grep -qF 'permission(timeout)' docs/CONTRIBUTING.md
```
