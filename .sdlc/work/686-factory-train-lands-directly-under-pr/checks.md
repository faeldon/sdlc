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

## The land skill offers the direct answer

R16: the skill's prose is all that says when the answer is offered and that Step 3 passes `--way
direct` on it, so only an edit that removes the words could fail it.

```sh
grep -qF '**`yes, land directly`**' plugins/factory/skills/land/pr.md
grep -qF -e '--by person' plugins/factory/skills/land/pr.md
grep -qzE 'train --begin <NNN…> --by person[[:space:]]+--way direct' plugins/factory/skills/land/pr.md
grep -qF '`left_direct`' plugins/factory/skills/land/pr.md
grep -qF 'On `yes, land directly`, add `--way direct`' plugins/factory/skills/land/SKILL.md
grep -qzE 'A clear batch, which approves itself, never[[:space:]]+passes `--way`' plugins/factory/skills/land/SKILL.md
grep -cF 'factory.py train *)' plugins/factory/skills/land/SKILL.md | grep -qx 1
```

## The docs name the direct train

R17: AGENTS.md, the factory README and REFERENCE.md say what a direct train does, and the README
no longer says the base is never pushed whatever the answer, so only a revert of that prose could
fail it.

```sh
grep -qF 'landing._direct_close()' AGENTS.md
grep -qzE 'a factory train.s[[:space:]]+`yes, land directly`, which approves one such push' AGENTS.md
grep -qzE 'lands a change directly[[:space:]]+\(686,' AGENTS.md
grep -qzE 'on the plain `yes` the base branch is never[[:space:]]+pushed' plugins/factory/README.md
grep -qF 'yes, land directly' plugins/factory/README.md
grep -qF '**A direct train** (686)' docs/REFERENCE.md
grep -qzE '`sdlc.py pr-check` says the same offer[[:space:]]+as its `direct` part' docs/REFERENCE.md
```
