# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits, and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## R1: the spec-writer keeps checks only a person runs out of its requirements

Prose in the agent's prompt, which only an edit that takes it out could lose.

```sh
f=plugins/factory/agents/spec-writer.md
grep -q 'names a check' "$f" &&
grep -q 'the factory runs with no person present' "$f" &&
grep -q 'it goes in \*\*Verification\*\*, as the person' "$f" &&
grep -q 'Checks only a person runs' "$f" &&
grep -q 'docs.process' "$f"
```

## R2: the draft check has a fourth item, and the recheck says all four

Prose in both skills and the prompt part, which only an edit that takes it out could lose.

```sh
for f in plugins/factory/skills/build/SKILL.md plugins/factory/skills/spec/SKILL.md; do
  grep -q 'If one of those four is missing, send it back once' "$f" || exit 1
  grep -q 'belongs in \*\*Verification\*\*' "$f" || exit 1
done
grep -q 'Draft it again with all four.' plugins/factory/prompts/spec.md
```

## R6: core /sdlc:spec and the spec template say the same

Prose in the skill and the template's note, which only an edit that takes it out could lose.

```sh
grep -q 'names a check that runs with no person present' skills/spec/SKILL.md &&
grep -q 'only a person runs' skills/spec/SKILL.md &&
grep -q '^> A requirement names a check that runs with no person present' templates/spec.md
```

## R7: the builder asks, in its first round, to move an untestable requirement

The builder's paragraph and its example, which only an edit that takes them out could lose.

```sh
f=plugins/factory/agents/builder.md
grep -q 'In the round you were started for, a Tier 2 requirement asks first' "$f" &&
grep -q 'its first option `move' "$f" &&
grep -q 'OPTION: move R3 to Verification' "$f" &&
grep -q 'OPTION: keep R3' "$f" &&
grep -q 'write no$' "$f"
```

## R14: the build skill records a move answer and runs the move step

The skill's steps and its file list, which only an edit that takes them out could lose.

```sh
f=plugins/factory/skills/build/SKILL.md
grep -q 'An answer that moves a requirement' "$f" &&
grep -q '^   - \*\*`move`\*\*' "$f" &&
grep -q 'factory.py move <NNN> && uv run' "$f" &&
grep -q 'edited by `move` on your answer' "$f"
```

## R18: the factory README describes the round-1 decision and the move step

Prose and a table row, which only an edit that takes them out could lose.

```sh
f=plugins/factory/README.md
grep -q 'move R<n> to Verification' "$f" &&
grep -q '^| `move` | `build` |' "$f" &&
grep -q 'A requirement no run can prove is asked, in round 1' "$f"
```
