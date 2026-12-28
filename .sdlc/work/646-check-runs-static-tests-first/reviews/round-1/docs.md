VERDICT: PASS

## Notes
- NIT: .sdlc/SDLC.md:65: the gate's step list reads "ruff, the formatter check, pytest, and `claude plugin validate`" and omits the new `pytest --static` step. It is still true, since the static step is a pytest run, so it is not a CHANGE. {docs S low}
- Done well: AGENTS.md, CONTRIBUTING.md's gate listing and its new paragraph all agree with the `check.sh` diff. The "six steps" count and the 75-exit behaviour under `--remote` match the script. The `--rest` and `--failed` exemptions are stated once, in CONTRIBUTING.md. The new paragraph is not repeated in AGENTS.md, which carries only the one-line pointer.
- I read AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md, `intent.md`, `.sdlc/SDLC.md:65`, the diff of `check.sh` and `tests/static_gate.py`. I grepped the docs for stale step counts and found none. I did not run `check.sh`.
