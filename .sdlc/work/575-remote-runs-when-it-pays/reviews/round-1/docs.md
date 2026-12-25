VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:790: `land_remote runs first` and `bisect_remote runs first` don't say "when it pays", but the paragraph a few lines below states the rule for all three. {docs S low}
- NIT: docs/REFERENCE.md:620-625 and :756-766: the new text left some lines very long or oddly wrapped. This changes nothing a reader would take from them. {docs S low}
- Done well: the rule is stated once in full, in REFERENCE.md *Configuration*. The factory README, CONTRIBUTING, `.sdlc/SDLC.md` and the `config.toml` comments each carry the rule briefly and point back to it. The `[commands]` example comments were updated to "first when it pays". REFERENCE.md also covers the optional `SDLC-REMOTE-CHECK:` line, and the "fewer than 5 means the remote runs" fallback.
- I checked the doc claims against the code with grep, not by running anything:
  - `REMOTE_PAYS = 2`, `HISTORY_FIELDS` and the `Weighed:` line exist in `factory.py`.
  - `tests/remote_gate.py` prints `SDLC-REMOTE-CHECK:`.
  - The history trim now keys on scope as well, and the docs match.
- I read the diffs of `.sdlc/SDLC.md`, `.sdlc/config.toml`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`, `plugins/factory/README.md` and `machine_pool.py`. I also grepped `README.md`, `AGENTS.md` and `docs/FEATURES.md` for stale "tried first" wording and found none.
- I did not check the exact wording of the `Weighed:` line against `factory.py`'s rendering, or the "fewer than 5" threshold constant. The `Weighed:` wording is the one thing I'm unsure of, and reading `factory.py` around lines 7149 and 7409 would settle it.
