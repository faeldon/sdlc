ACCEPT: PASS

## Attempt 1

Held: The build skill reports the landing facts: `tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF "and \`landing\`, as facts (others ready or nearly, shared paths, gate time, load, queue): waiting is the person's call" && tr -s '[:space:]' ' ' < plugins/factory/skills/build/patch-round.md | grep -qF "the \`landing\` the record printed, as facts, as Step 4 of \`SKILL.md\` reports them, the call left to the person"` isn't read-only: `<` outside single quotes
Build: 5deb2685815ae308
By: precheck

- held: The build skill reports the landing facts: `tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF "and \`landing\`, as facts (others ready or nearly, shared paths, gate time, load, queue): waiting is the person's call" && tr -s '[:space:]' ' ' < plugins/factory/skills/build/patch-round.md | grep -qF "the \`landing\` the record printed, as facts, as Step 4 of \`SKILL.md\` reports them, the call left to the person"` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: dfb8a869e8af1ef4

- The build skill reports the landing facts: exit 0, passed, 0.0s
    (no output)
- The docs name the paired rounds: exit 0, passed, 0.1s
    (no output)

## Attempt 3

Verdict: PASS
Build: 2d0d80fa9248ebb1
By: train

- The build skill reports the landing facts: exit 0, passed, 0.0s
    (no output)
- The docs name the paired rounds: exit 0, passed, 0.1s
    (no output)
