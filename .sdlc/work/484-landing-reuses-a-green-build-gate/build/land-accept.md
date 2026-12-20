ACCEPT: PASS

## Attempt 1

Held: The docs name the reused landing gate: `grep -q "REUSED GATE:" plugins/factory/README.md && grep -q "land_rest" plugins/factory/README.md && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'reuses no round gate' && grep -qF 'land_rest = "make rest"' docs/REFERENCE.md && grep -qF 'gate=<kind>' docs/REFERENCE.md && grep -q "saved_s" docs/REFERENCE.md && grep -q "commands.land_rest" docs/REFERENCE.md && grep -q "gate_reused" plugins/factory/skills/land/SKILL.md && grep -q "land_rest" plugins/factory/skills/land/SKILL.md && grep -qF 'reusable_gate()' AGENTS.md && grep -qF 'check.sh --rest' docs/CONTRIBUTING.md && grep -qF 'check.sh --rest' .sdlc/SDLC.md && grep -qF 'land_rest = "./check.sh --rest"' .sdlc/config.toml && grep -qF 'check.sh --rest' tests/round_gate.py && grep -q -- "--rest" check.sh && ! grep -qF 'The landing still runs `check`' plugins/factory/README.md docs/REFERENCE.md \ plugins/factory/skills/land/SKILL.md AGENTS.md docs/CONTRIBUTING.md .sdlc/SDLC.md \ .sdlc/config.toml tests/round_gate.py check.sh && ! grep -qF 'still run `check`, so nothing lands less checked' docs/REFERENCE.md` isn't read-only: `<` outside single quotes
Build: 5dffea8703edce12
By: precheck

- held: The docs name the reused landing gate: `grep -q "REUSED GATE:" plugins/factory/README.md && grep -q "land_rest" plugins/factory/README.md && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'reuses no round gate' && grep -qF 'land_rest = "make rest"' docs/REFERENCE.md && grep -qF 'gate=<kind>' docs/REFERENCE.md && grep -q "saved_s" docs/REFERENCE.md && grep -q "commands.land_rest" docs/REFERENCE.md && grep -q "gate_reused" plugins/factory/skills/land/SKILL.md && grep -q "land_rest" plugins/factory/skills/land/SKILL.md && grep -qF 'reusable_gate()' AGENTS.md && grep -qF 'check.sh --rest' docs/CONTRIBUTING.md && grep -qF 'check.sh --rest' .sdlc/SDLC.md && grep -qF 'land_rest = "./check.sh --rest"' .sdlc/config.toml && grep -qF 'check.sh --rest' tests/round_gate.py && grep -q -- "--rest" check.sh && ! grep -qF 'The landing still runs `check`' plugins/factory/README.md docs/REFERENCE.md \ plugins/factory/skills/land/SKILL.md AGENTS.md docs/CONTRIBUTING.md .sdlc/SDLC.md \ .sdlc/config.toml tests/round_gate.py check.sh && ! grep -qF 'still run `check`, so nothing lands less checked' docs/REFERENCE.md` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: 406c4d6fc43805a8

- The docs name the reused landing gate: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 246c966aa1901449
By: train

- The docs name the reused landing gate: exit 0, passed
    (no output)
