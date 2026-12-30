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

## the-approver-carries-scope-defaults

R9: the approver's rule is prose the agent reads, so only a revert of these three files brings
the old bar back or drops the new rule.

```sh
grep -cF 'never CONFIRM on a change whose diff touches a sensitive path' plugins/factory/agents/approver.md | grep -qx 0
grep -cF 'never CONFIRM on a change whose diff touches a sensitive path' plugins/factory/prompts/common.md | grep -qx 0
grep -cF "never CONFIRM one: those are the person's" plugins/factory/agents/approver.md | grep -qx 0
grep -cF "never CONFIRM one: those are the person's" plugins/factory/prompts/common.md | grep -qx 0
grep -qzE 'Never[[:space:]]+SETTLE[[:space:]]+a[[:space:]]+default[[:space:]]+about[[:space:]]+scope,[[:space:]]+policy[[:space:]]+or[[:space:]]+cost:[[:space:]]+CONFIRM[[:space:]]+it[[:space:]]+when[[:space:]]+the[[:space:]]+build[[:space:]]+follows[[:space:]]+it' plugins/factory/agents/approver.md
grep -qzE 'Never[[:space:]]+SETTLE[[:space:]]+a[[:space:]]+default[[:space:]]+about[[:space:]]+scope,[[:space:]]+policy[[:space:]]+or[[:space:]]+cost:[[:space:]]+CONFIRM[[:space:]]+it[[:space:]]+when[[:space:]]+the[[:space:]]+build[[:space:]]+follows[[:space:]]+it' plugins/factory/prompts/common.md
grep -qzE 'Never[[:space:]]+SETTLE[[:space:]]+a[[:space:]]+default[[:space:]]+about[[:space:]]+scope,[[:space:]]+policy[[:space:]]+or[[:space:]]+cost:[[:space:]]+CONFIRM[[:space:]]+it[[:space:]]+when[[:space:]]+the[[:space:]]+build[[:space:]]+follows[[:space:]]+it' plugins/factory/prompts/mend.md
grep -qzE 'Never[[:space:]]+settle[[:space:]]+or[[:space:]]+carry[[:space:]]+a[[:space:]]+blocking[[:space:]]+line,[[:space:]]+a[[:space:]]+default[[:space:]]+the[[:space:]]+prompt[[:space:]]+names[[:space:]]+as[[:space:]]+unfollowed' plugins/factory/agents/approver.md
grep -qzE 'Never[[:space:]]+settle[[:space:]]+or[[:space:]]+carry[[:space:]]+a[[:space:]]+blocking[[:space:]]+line,[[:space:]]+a[[:space:]]+default[[:space:]]+the[[:space:]]+prompt[[:space:]]+names[[:space:]]+as[[:space:]]+unfollowed' plugins/factory/prompts/common.md
grep -qzE 'Never[[:space:]]+settle[[:space:]]+or[[:space:]]+carry[[:space:]]+a[[:space:]]+blocking[[:space:]]+line,[[:space:]]+a[[:space:]]+default[[:space:]]+the[[:space:]]+prompt[[:space:]]+names[[:space:]]+as[[:space:]]+unfollowed' plugins/factory/prompts/mend.md
```

## decide-takes-a-settled-call

R12: the decide skill's steps are prose its session reads, so only a revert of `SKILL.md` drops
the argument, the `--take` call, the carried block, the `leave it settled` answer or the overturn.

```sh
grep -qF 'argument-hint: "[NNN] [D<n>,… — a settled or carried call to answer now]"' plugins/factory/skills/decide/SKILL.md
grep -qF 'factory.py ask <NNN> --take <D3,D5>' plugins/factory/skills/decide/SKILL.md
grep -qF '`carried` list as' plugins/factory/skills/decide/SKILL.md
grep -qF '`leave it settled`, which records nothing' plugins/factory/skills/decide/SKILL.md
grep -qF 'replace its ` → settled by the approver: <reason>` with ` → decided: <answer>`' plugins/factory/skills/decide/SKILL.md
grep -qF '`  - OVERTURNED: <reason>`' plugins/factory/skills/decide/SKILL.md
grep -qzE 'as[[:space:]]+the[[:space:]]+last[[:space:]]+indented[[:space:]]+line[[:space:]]+under[[:space:]]+it' plugins/factory/skills/decide/SKILL.md
```
