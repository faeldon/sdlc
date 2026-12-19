# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The build skill takes --model fable and records it after the yes

R14: the skill's words and its one new rule are prose and frontmatter only a deliberate edit could
take out; `tests/test_skills.py` checks the rule is used, not that these words stand.

```sh
f=plugins/factory/skills/build/SKILL.md && grep -q '^argument-hint: .*--model fable' "$f" && grep -qF "'Bash(uv run --quiet --script \"\${CLAUDE_PLUGIN_ROOT}\"/scripts/factory.py fable *)'" "$f" && grep -qF 'factory.py start <NNN> --for build --model fable' "$f" && grep -qF 'factory.py fable <NNN>' "$f" && tr -s '[:space:]' ' ' < "$f" | grep -qF 'record it first, before `restart`, `write-spec`, `stage` or `hold`' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'never read `on Fable` as direction words' && grep -qF 'yes, on Fable' "$f"
```

## The docs name effort and Fable

R15: the README's account of `[effort]`, Fable's three ways and spend, the two records and the
environment variable, and AGENTS.md's autopilot "never", are prose only a revert could remove.

```sh
r=plugins/factory/README.md && grep -qF '[effort]' "$r" && grep -qF 'sensitive-builder' "$r" && grep -qF 'runs/session-start.jsonl' "$r" && grep -qF 'runs/fable.md' "$r" && grep -qF 'CLAUDE_CODE_DISABLE_WORKFLOWS=1' "$r" && grep -qF -- '--model fable' "$r" && grep -qF 'yes, on Fable' "$r" && grep -qF 'factory.py fable NNN' "$r" && tr -s '[:space:]' ' ' < "$r" | grep -qF 'then on usage credits, which a headless session spends without asking' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'reasks an agent, starts a session on Fable,'
```
