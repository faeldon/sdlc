VERDICT: PASS

The docs still tell the truth after this diff. The diff only adds `SDLC_SCRATCH` to `check.sh`, a section in `docs/CONTRIBUTING.md` and tests. It changes no command, flag, key, path or default that any named doc describes.

## Notes
- The new CONTRIBUTING section, *A scratch folder for the suite*, says every gate that runs `check.sh` passes the variable through. That holds. `host_env()` and `child_env()` strip only the virtual environment and the loops' markers, so `SDLC_SCRATCH` reaches `check.sh`.
- The section's other claims match the `check.sh` diff. Unset or empty changes nothing. A path that isn't a writable folder exits 2 before any step runs. The variable moves `TMPDIR`.
- I didn't check the claim that `sdlc.py gate` passes the variable through. I didn't read its environment handling, so I'd confirm it by reading that code.
- I didn't run the platform-specific commands in the macOS, Linux and Windows bullets, since they act on the machine's volumes. They are standard.
- NIT: docs/CONTRIBUTING.md, *A scratch folder for the suite*: the section is well placed, but the *Commands* block in AGENTS.md doesn't mention `SDLC_SCRATCH`. A one-line pointer there would help, but the bar for adding one isn't met. {docs S low}
- Done well:
  - The section says why the variable exists.
  - It states exactly what happens when the variable is unset or invalid.
  - The `check.sh` comment points back to the doc.
  - The doc is the only place the variable is explained.
- Read: `check.sh` and `docs/CONTRIBUTING.md` diffs, `intent.md`, `host_env()` and `child_env()` in `factory.py`, and a grep of README.md, REFERENCE.md and AGENTS.md for related mentions. Read the plan and spec: no, because it is a Tier 1 change with only an intent.
