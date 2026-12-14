# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The docs state the recorded finding

The comment above `RULES_MATCH`, `bash_rules()`'s and `command_slots()`'s docstrings, the factory
README and REFERENCE.md state the recorded finding with its version and that a Bash `deny` or
`ask` rule still falls back (D1), and none says the opposite or the old claim; only a revert of
the prose could fail it.

```sh
said="Bash permission rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346"
flat() { sed 's/^[[:space:]]*#[[:space:]]*//' "$1" | tr -s '[:space:]' ' '; }
test "$(flat plugins/factory/scripts/factory.py | grep -oF "$said" | wc -l)" -ge 3 &&
flat plugins/factory/README.md | grep -qF "$said" &&
flat docs/REFERENCE.md | grep -qF "$said" &&
flat plugins/factory/README.md | grep -qF 'a Bash `deny` or `ask` rule' &&
flat docs/REFERENCE.md | grep -qF 'a Bash `deny` or `ask` rule, whatever the finding' &&
grep -q '^RULES_MATCH = "command"$' plugins/factory/scripts/factory.py &&
! cat plugins/factory/scripts/factory.py plugins/factory/README.md docs/REFERENCE.md | tr -s '[:space:]' ' ' | grep -qiE "still match the (model|agent)'s own command|rules match the wrapper"
```
