# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The docs name the reused landing gate

R13: each doc that said the landing always runs `check` now names the reuse and `land_rest`, and
none still says "The landing still runs `check`"; only a revert of the wording could fail it.

```sh
grep -q "REUSED GATE:" plugins/factory/README.md &&
grep -q "land_rest" plugins/factory/README.md &&
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'reuses no round gate' &&
grep -qF 'land_rest = "make rest"' docs/REFERENCE.md &&
grep -qF 'gate=<kind>' docs/REFERENCE.md &&
grep -q "saved_s" docs/REFERENCE.md &&
grep -q "commands.land_rest" docs/REFERENCE.md &&
grep -q "gate_reused" plugins/factory/skills/land/SKILL.md &&
grep -q "land_rest" plugins/factory/skills/land/SKILL.md &&
grep -qF 'reusable_gate()' AGENTS.md &&
grep -qF 'check.sh --rest' docs/CONTRIBUTING.md &&
grep -qF 'check.sh --rest' .sdlc/SDLC.md &&
grep -qF 'land_rest = "./check.sh --rest"' .sdlc/config.toml &&
grep -qF 'check.sh --rest' tests/round_gate.py &&
grep -q -- "--rest" check.sh &&
! grep -qF 'The landing still runs `check`' plugins/factory/README.md docs/REFERENCE.md \
  plugins/factory/skills/land/SKILL.md AGENTS.md docs/CONTRIBUTING.md .sdlc/SDLC.md \
  .sdlc/config.toml tests/round_gate.py check.sh &&
! grep -qF 'still run `check`, so nothing lands less checked' docs/REFERENCE.md
```
