# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## Reasons are taught and described

R12: the prompts teach the reason's form and its four words, the factory's docs describe the
`- REASON:` line, and REFERENCE.md names the retro's splits; only an edit undoing them fails it.

```sh
for f in builder reviewer-code reviewer-security reviewer-test reviewer-behaviour reviewer-ui reviewer-ux reviewer-docs; do
  t=$(tr -s '[:space:]' ' ' < "plugins/factory/agents/$f.md")
  for s in '[blocking: spec]' '`policy`' '`scope`' '`version`' '`spec`' '- REASON:' 'decides nothing'; do
    printf '%s' "$t" | grep -qF -- "$s" || { echo "$f.md lacks $s"; exit 1; }
  done
done
t=$(tr -s '[:space:]' ' ' < plugins/factory/README.md)
for s in '[blocking: spec]' '- REASON: <word>' 'decides nothing'; do
  printf '%s' "$t" | grep -qF -- "$s" || { echo "README lacks $s"; exit 1; }
done
t=$(tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py)
printf '%s' "$t" | grep -qF -- 'indented `- REASON:` line after the alternatives' || { echo "factory.py's docstring lacks the reason line"; exit 1; }
t=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md)
for s in '`questions`' '`by_role`' '`by_round`' '`by_reason`' 'filed before reasons were kept'; do
  printf '%s' "$t" | grep -qF -- "$s" || { echo "REFERENCE.md lacks $s"; exit 1; }
done
```
