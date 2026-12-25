VERDICT: PASS

No CHANGE lines. The diff changes how a remote round gate is sized and run, and the docs now say what it does.

## Notes
- NIT: docs/REFERENCE.md:~752: the new `round_remote` paragraph leaves a short run-on line break before "round gate passed on the tree that lands". The text reads correctly, but a re-wrap would tidy it. {docs S low}
- Done well:
  - Every doc that names `round_check` now covers `round_remote`: the REFERENCE config block, the *Configuration* prose, the pool-weight paragraph, the metrics and `machine-use` rows (`remote-gate`), CONTRIBUTING's *round gate off this machine*, the factory README, the build skill, `check.sh`'s comments, `.sdlc/SDLC.md` and `config.toml`.
  - Exit 75 is stated the same way in all of them, and the hand-run case, `./check.sh --round`, is spelled out.
- Read: AGENTS.md, README.md, CONTRIBUTING.md, REFERENCE.md, the intent, and the docs-side diff. A grep found no `round_check` or `round --remote` mention in README.md, AGENTS.md, docs/FEATURES.md or docs/PROCESS.md, so none of them went stale. I did not read the tests or the `factory.py` code line by line.
