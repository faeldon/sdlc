VERDICT: PASS

## Notes
- NIT: docs/CONTRIBUTING.md:426: "falls back to the local round gate" now happens in the factory, not in `check.sh --round --remote`. By hand it exits 75 and you run `./check.sh --round` yourself. The line is still true of the whole flow, and the *Round gate off this machine* section says the rest. {docs S low}
- NIT: plugins/factory/README.md:604: the `remote-gate` sentence breaks the line wrapping after it. {docs S low}
- Done well: the diff updates each doc that described the gate's behaviour:
  - `docs/REFERENCE.md`: the config example, the contract paragraph, the slot-sizing paragraph, the metrics paragraphs and the gate-fail paragraph.
  - `plugins/factory/README.md`: the gate bullet and the machine-use bullet.
  - `docs/CONTRIBUTING.md`: the commands list, the round-gate section and the fallback bullet.
  - `.sdlc/SDLC.md` and `.sdlc/config.toml`.
  - The build skill.
  - `setup.json`, which records the new key.
- The contract between `round_remote` and `round_check` is stated: what a 75 means, and that `round_remote` must never exit 75 after judging the build.
- I didn't find `round_check` mentioned in a doc that went untouched. `AGENTS.md` and `README.md` don't mention `round_check` or the remote gate, so they need no edit.
- I read these from the diff: `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`, `plugins/factory/README.md`, `.sdlc/SDLC.md`, `.sdlc/config.toml`, `check.sh`, the build `SKILL.md`, the `sdlc.py` config key, and `intent.md`.
- I did not check the code against the docs (for example the `step: remote-gate` row name). The code-reading reviewers cover that.
