# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## docs-name-what-a-close-runs

R12: the land and autopilot skills, the factory's README and REFERENCE.md say the `commands`
signal, the cleanup and autopilot's hold; only an edit taking the words out could fail it.

```sh
has() { tr -s ' \n' ' ' < "$1" | grep -qF -- "$2" || { echo "missing in $1: $2"; exit 1; }; }
land=plugins/factory/skills/land/SKILL.md
has "$land" "the entry's \`deploy\` and \`cleanup\`"
has "$land" "its \`commands\`, each close key its own \`.sdlc/config.toml\` sets"
has "$land" "the change's own config setting what a close runs (\`commands\`:"
has "$land" "or a config that won't parse; which autopilot never lands)"
has "$land" "with how to recover shown, each change's deploy (<command>) run from the main checkout after its close, in order, stopping at the first owed or failed, each change's cleanup (<command>) run from the main checkout as its close's last step, what its changes set for a close to run taking effect as shown, committed"
has plugins/factory/skills/autopilot/SKILL.md ", each landed change's cleanup (<command>) run from the main checkout as its close's last step\` after the deploy's clause"
readme=plugins/factory/README.md
has "$readme" "name the cleanup each close runs as its last step too (\`Cleanup after its close:\`)"
has "$readme" "carries a \`commands\` signal naming each key with its value on the base and once it lands"
has "$readme" "one whose own diff sets what a close runs (a \`commands\` signal)"
has docs/REFERENCE.md "The factory's landing question names the cleanup too, beside the deploy"
```

## docs-name-the-push-remote-as-a-close-key

D2: `release.remote`, where a close pushes, is a close key, and the land skill, the factory's
README and REFERENCE.md list it beside `git.push`; only an edit taking it out could fail it.

```sh
has() { tr -s ' \n' ' ' < "$1" | grep -qF -- "$2" || { echo "missing in $1: $2"; exit 1; }; }
has plugins/factory/skills/land/SKILL.md "\`archive.command\`, \`git.push\` or \`release.remote\`, each named"
has plugins/factory/README.md "\`git.push\` or \`release.remote\` (where a close pushes) carries a \`commands\` signal"
has docs/REFERENCE.md "\`git.push\` and \`release.remote\`, where it pushes) carries a \`commands\` signal"
```

## needs-you-names-open-deploys

R13: REFERENCE.md's *Needs you* paragraph says open deploys come first; only an edit taking the
sentence out could fail it.

```sh
awk 'index($0, "`status` ends with ") == 1 { p = 1 } p && /^$/ { exit } p' docs/REFERENCE.md \
  | tr -s ' \n' ' ' \
  | grep -qF "Each open deploy comes first, a line of its own and not a change, in close's words for it (\`land_deploy\`, in *Configuration*), and counts in the section's total."
```
