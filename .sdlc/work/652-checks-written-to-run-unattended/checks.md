# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The builder is told its checks must pass the read-only list

R3: only removing builder.md's paragraph after the template copy could fail it.

```sh
grep -qzE 'only[[:space:]]+when[[:space:]]+the[[:space:]]+read-only[[:space:]]+list[[:space:]]+passes[[:space:]]+every[[:space:]]+command' plugins/factory/agents/builder.md && grep -qzE 'sent[[:space:]]+back[[:space:]]+to[[:space:]]+you[[:space:]]+in[[:space:]]+the[[:space:]]+same[[:space:]]+round' plugins/factory/agents/builder.md && grep -qzE 'unless[[:space:]]+it[[:space:]]+names[[:space:]]+`"[$]SDLC_BASE"`' plugins/factory/agents/builder.md && grep -qzE 'say[[:space:]]+in[[:space:]]+your[[:space:]]+report[[:space:]]+why[[:space:]]+no[[:space:]]+such[[:space:]]+shape' plugins/factory/agents/builder.md
```

## The docs name the off-list tell and no tr shape

R11: only reverting the doc edits, or putting the `tr` shape back, could fail it.

```sh
grep -qF 'a[[:space:]]+b' docs/REFERENCE.md && grep -czE 'tr[[:space:]]+-s' docs/REFERENCE.md | grep -qx 0 && grep -qzE 'sent[[:space:]]+back[[:space:]]+to[[:space:]]+its[[:space:]]+builder[[:space:]]+in[[:space:]]+the[[:space:]]+round' docs/REFERENCE.md && grep -qzE 'also[[:space:]]+answers[[:space:]]+the[[:space:]]+round.s[[:space:]]+checks[[:space:]]+off[[:space:]]+the[[:space:]]+read-only[[:space:]]+list' plugins/factory/README.md && grep -qzE 'snapshot`[[:space:]]+also[[:space:]]+records[[:space:]]+the[[:space:]]+acceptance[[:space:]]+checks' plugins/factory/README.md && grep -qF 'build/round-<N>.off-list.md' plugins/factory/README.md && grep -qF 'runs/checks-told' plugins/factory/README.md && grep -qzE 'most[[:space:]]+such[[:space:]]+checks[[:space:]]+are[[:space:]]+told[[:space:]]+to[[:space:]]+the[[:space:]]+builder[[:space:]]+first' plugins/factory/README.md && grep -qzE 'sent[[:space:]]+its[[:space:]]+record[[:space:]]+or[[:space:]]+the[[:space:]]+off-list[[:space:]]+checks' plugins/factory/skills/build/SKILL.md
```
