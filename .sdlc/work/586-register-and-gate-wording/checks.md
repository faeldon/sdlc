# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## Close, not ship, takes a seed out of the register in the docs

Only putting the old wording back could fail it: the guide, the template and the idea skill say
close removes the entry, and none says ship does.

```sh
! tr -s '[:space:]' ' ' < skills/idea/SKILL.md | grep -n "at ship" && ! tr -s '[:space:]' ' ' < guide/process.md | grep -n "sdlc.py ship. deletes the entry" && tr -s '[:space:]' ' ' < guide/process.md | grep -qF "Close takes the entry out of the register in the change's \`Close\` commit" && tr -s '[:space:]>' ' ' < templates/inbox.md | grep -qF "that change's close removes the entry, in its \`Close\` commit"
```

## Every reviewer and the arbiter name a bisect attempt as the bisect's

Only a revert of the clause could fail it: each of the seven reviewer prompts and the arbiter's
says a `Scope: bisect` attempt in a landing's record lands nothing.

```sh
n=0; for f in plugins/factory/agents/arbiter.md plugins/factory/agents/reviewer-*.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF "(a landing round always runs \`check\`; a \`Scope: bisect\` attempt in its record is the bisect's, which lands nothing)" || exit 1; n=$((n+1)); done; test "$n" -eq 8
```
