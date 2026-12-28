# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## depends_on is proposed only for code a change uses

R8: the intent-writer and `/sdlc:intent` define `depends_on:` by the code a change uses, and no
longer by an order to land in; only rewording the two prompts back could fail it.

```sh
for f in plugins/factory/agents/intent-writer.md skills/intent/SKILL.md; do
  flat=$(tr -s '[:space:]' ' ' < "$f")
  printf '%s' "$flat" | grep -qF 'new code, interface or file' || { echo "$f: no rule"; exit 1; }
  if printf '%s' "$flat" | grep -qF 'it must land after'; then echo "$f: old wording"; exit 1; fi
  if printf '%s' "$flat" | grep -qF 'Ask too whether it waits on another open change'; then
    echo "$f: old question"; exit 1
  fi
done
```

## The docs say the overlap rule and the record's kinds

R9: the factory README no longer recommends the hold for the same code and names the record's
`KINDS:` line, and the build skill drops the stale `(hold or yes)`; only a revert of the prose
could fail it.

```sh
! tr -s '[:space:]' ' ' < plugins/factory/README.md \
  | grep -qF 'the hold, first, when an overlap is in the same code' \
  && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'KINDS:' \
  && ! tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md \
  | grep -qF '(`hold` or `yes`)'
```
