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

## The docs say the base is pulled

R20: AGENTS.md, the two docstrings, REFERENCE.md and the three skills say what now moves before a
yes; only an edit of that prose could fail it.

```sh
grep -qF '**Writes before a WAIT.** Eleven' AGENTS.md
grep -qF '(`closing.pull_base()`)' AGENTS.md
grep -qF 'with no WAIT outside the eleven above' AGENTS.md
grep -qzE 'the local base moves only forward,[[:space:]]+only to[[:space:]]+what the remote already holds' scripts/sdlc.py
grep -qzE 'the local base moves only[[:space:]]+forward, only to what the remote already holds' scripts/closing.py
grep -qF "**Starting from the remote's base.**" docs/REFERENCE.md
grep -qzE "later steps read the pulled base's config" docs/REFERENCE.md
grep -qzE '`new`[[:space:]]+prints one line' docs/REFERENCE.md
grep -qF 'Its `pull`:' skills/ship/SKILL.md
grep -qzE 'the pull of `git.base`[[:space:]]+from the remote' skills/intent/SKILL.md
grep -qzE 'first pulls the base from the[[:space:]]+remote' plugins/factory/skills/build/SKILL.md
```
