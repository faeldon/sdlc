ACCEPT: PASS

## Attempt 1

Held: docs-name-what-a-close-runs: `has() { tr -s ' \n' ' ' < "$1" | grep -qF -- "$2" || { echo "missing in $1: $2"; exit 1; }; } land=plugins/factory/skills/land/SKILL.md has "$land" "the entry's \`deploy\` and \`cleanup\`" has "$land" "its \`commands\`, each close key its own \`.sdlc/config.toml\` sets" has "$land" "the change's own config setting what a close runs (\`commands\`:" has "$land" "or a config that won't parse; which autopilot never lands)" has "$land" "with how to recover shown, each change's deploy (<command>) run from the main checkout after its close, in order, stopping at the first owed or failed, each change's cleanup (<command>) run from the main checkout as its close's last step, what its changes set for a close to run taking effect as shown, committed" has plugins/factory/skills/autopilot/SKILL.md ", each landed change's cleanup (<command>) run from the main checkout as its close's last step\` after the deploy's clause" readme=plugins/factory/README.md has "$readme" "name the cleanup each close runs as its last step too (\`Cleanup after its close:\`)" has "$readme" "carries a \`commands\` signal naming each key with its value on the base and once it lands" has "$readme" "one whose own diff sets what a close runs (a \`commands\` signal)" has docs/REFERENCE.md "The factory's landing question names the cleanup too, beside the deploy"` isn't read-only: `(` outside single quotes
Build: f9250caa2a46fdba
By: precheck

- held: docs-name-what-a-close-runs: `has() { tr -s ' \n' ' ' < "$1" | grep -qF -- "$2" || { echo "missing in $1: $2"; exit 1; }; } land=plugins/factory/skills/land/SKILL.md has "$land" "the entry's \`deploy\` and \`cleanup\`" has "$land" "its \`commands\`, each close key its own \`.sdlc/config.toml\` sets" has "$land" "the change's own config setting what a close runs (\`commands\`:" has "$land" "or a config that won't parse; which autopilot never lands)" has "$land" "with how to recover shown, each change's deploy (<command>) run from the main checkout after its close, in order, stopping at the first owed or failed, each change's cleanup (<command>) run from the main checkout as its close's last step, what its changes set for a close to run taking effect as shown, committed" has plugins/factory/skills/autopilot/SKILL.md ", each landed change's cleanup (<command>) run from the main checkout as its close's last step\` after the deploy's clause" readme=plugins/factory/README.md has "$readme" "name the cleanup each close runs as its last step too (\`Cleanup after its close:\`)" has "$readme" "carries a \`commands\` signal naming each key with its value on the base and once it lands" has "$readme" "one whose own diff sets what a close runs (a \`commands\` signal)" has docs/REFERENCE.md "The factory's landing question names the cleanup too, beside the deploy"` isn't read-only: `(` outside single quotes

## Attempt 2

Held: docs-name-what-a-close-runs: `has() { tr -s ' \n' ' ' < "$1" | grep -qF -- "$2" || { echo "missing in $1: $2"; exit 1; }; } land=plugins/factory/skills/land/SKILL.md has "$land" "the entry's \`deploy\` and \`cleanup\`" has "$land" "its \`commands\`, each close key its own \`.sdlc/config.toml\` sets" has "$land" "the change's own config setting what a close runs (\`commands\`:" has "$land" "or a config that won't parse; which autopilot never lands)" has "$land" "with how to recover shown, each change's deploy (<command>) run from the main checkout after its close, in order, stopping at the first owed or failed, each change's cleanup (<command>) run from the main checkout as its close's last step, what its changes set for a close to run taking effect as shown, committed" has plugins/factory/skills/autopilot/SKILL.md ", each landed change's cleanup (<command>) run from the main checkout as its close's last step\` after the deploy's clause" readme=plugins/factory/README.md has "$readme" "name the cleanup each close runs as its last step too (\`Cleanup after its close:\`)" has "$readme" "carries a \`commands\` signal naming each key with its value on the base and once it lands" has "$readme" "one whose own diff sets what a close runs (a \`commands\` signal)" has docs/REFERENCE.md "The factory's landing question names the cleanup too, beside the deploy"` isn't read-only: `(` outside single quotes
Build: 9324ec081f62351a
By: precheck

- held: docs-name-what-a-close-runs: `has() { tr -s ' \n' ' ' < "$1" | grep -qF -- "$2" || { echo "missing in $1: $2"; exit 1; }; } land=plugins/factory/skills/land/SKILL.md has "$land" "the entry's \`deploy\` and \`cleanup\`" has "$land" "its \`commands\`, each close key its own \`.sdlc/config.toml\` sets" has "$land" "the change's own config setting what a close runs (\`commands\`:" has "$land" "or a config that won't parse; which autopilot never lands)" has "$land" "with how to recover shown, each change's deploy (<command>) run from the main checkout after its close, in order, stopping at the first owed or failed, each change's cleanup (<command>) run from the main checkout as its close's last step, what its changes set for a close to run taking effect as shown, committed" has plugins/factory/skills/autopilot/SKILL.md ", each landed change's cleanup (<command>) run from the main checkout as its close's last step\` after the deploy's clause" readme=plugins/factory/README.md has "$readme" "name the cleanup each close runs as its last step too (\`Cleanup after its close:\`)" has "$readme" "carries a \`commands\` signal naming each key with its value on the base and once it lands" has "$readme" "one whose own diff sets what a close runs (a \`commands\` signal)" has docs/REFERENCE.md "The factory's landing question names the cleanup too, beside the deploy"` isn't read-only: `(` outside single quotes

## Attempt 3

Verdict: PASS
Build: 9324ec081f62351a

- docs-name-what-a-close-runs: exit 0, passed
    (no output)
- docs-name-the-push-remote-as-a-close-key: exit 0, passed
    (no output)
- needs-you-names-open-deploys: exit 0, passed
    (no output)

## Attempt 4

Verdict: PASS
Build: 65154c83efd3a2a6
By: train

- docs-name-what-a-close-runs: exit 0, passed
    (no output)
- docs-name-the-push-remote-as-a-close-key: exit 0, passed
    (no output)
- needs-you-names-open-deploys: exit 0, passed
    (no output)
