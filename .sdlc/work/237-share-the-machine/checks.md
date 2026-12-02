# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits, and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The docs name the share and the memory wait (R14)

The words are prose a later edit could only drop on purpose, so no test in the suite pins them.
Each literal is matched with `grep -F`, since BSD grep reads `$` and `{` in a basic regex.

```sh
grep -q '^### The machine.s share: .SDLC_CPUS.' docs/REFERENCE.md &&
grep -qF 'pytest -n "${SDLC_CPUS:-auto}"' docs/REFERENCE.md &&
grep -qF 'the machine stayed short' docs/REFERENCE.md &&
grep -qF 'the slot wait and any memory wait before it' docs/REFERENCE.md &&
grep -qF 'SDLC_CPUS' plugins/factory/README.md &&
grep -qF '"${SDLC_CPUS:-auto}"' plugins/factory/README.md &&
grep -qF 'parks on `memory`' plugins/factory/README.md &&
grep -qF 'cores / gate_jobs in SDLC_CPUS' plugins/factory/README.md &&
grep -qF 'SDLC_CPUS' docs/CONTRIBUTING.md
```
