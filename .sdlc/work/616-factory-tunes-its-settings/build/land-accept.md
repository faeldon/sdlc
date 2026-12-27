ACCEPT: PASS

## Attempt 1

Held: The tune skill holds its rules: `s=plugins/factory/skills/tune/SKILL.md && p=plugins/factory/skills/tune/pr.md && t=$(tr -s '[:space:]' ' ' < "$s") && q=$(tr -s '[:space:]' ' ' < "$p") && for w in 'Each proposal cites its figure and `n`' 'Nothing is proposed from a `few` row, or from a key whose `figures` are empty unless the person asked about that key' 'starts `lightens review:`' 'each proposal that lightens a review starting `lightens review:`, as the `preview`' 'An edit to `.sdlc/factory.toml`' 'printed as a `/sdlc:idea …` line the person types' 'printed as a `/sdlc:bug …` line naming nothing about this repo' 'With no edit to propose, print any seed and bug lines, say so and stop**: it asks nothing and writes nothing' 'as `pr.md` says'; do printf '%s' "$t" | grep -qF -- "$w" || { echo "SKILL.md lacks: $w"; exit 1; }; done && printf '%s' "$q" | grep -qF -- 'is the JSON'"'"'s `commits`, word for word' && printf '%s' "$q" | grep -qF -- 'tune --commit --approved <approves>'` isn't read-only: `$` outside single quotes
Build: eab1e66ac95bdf8d
By: precheck

- held: The tune skill holds its rules: `s=plugins/factory/skills/tune/SKILL.md && p=plugins/factory/skills/tune/pr.md && t=$(tr -s '[:space:]' ' ' < "$s") && q=$(tr -s '[:space:]' ' ' < "$p") && for w in 'Each proposal cites its figure and `n`' 'Nothing is proposed from a `few` row, or from a key whose `figures` are empty unless the person asked about that key' 'starts `lightens review:`' 'each proposal that lightens a review starting `lightens review:`, as the `preview`' 'An edit to `.sdlc/factory.toml`' 'printed as a `/sdlc:idea …` line the person types' 'printed as a `/sdlc:bug …` line naming nothing about this repo' 'With no edit to propose, print any seed and bug lines, say so and stop**: it asks nothing and writes nothing' 'as `pr.md` says'; do printf '%s' "$t" | grep -qF -- "$w" || { echo "SKILL.md lacks: $w"; exit 1; }; done && printf '%s' "$q" | grep -qF -- 'is the JSON'"'"'s `commits`, word for word' && printf '%s' "$q" | grep -qF -- 'tune --commit --approved <approves>'` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: eab1e66ac95bdf8d

- The tune skill holds its rules: exit 0, passed, 0.0s
    (no output)
- The docs name the factory's tune: exit 0, passed, 0.1s
    (no output)

## Attempt 3

Verdict: PASS
Build: bc4acb62d5328c7e
By: train

- The tune skill holds its rules: exit 0, passed, 0.0s
    (no output)
- The docs name the factory's tune: exit 0, passed, 0.1s
    (no output)
