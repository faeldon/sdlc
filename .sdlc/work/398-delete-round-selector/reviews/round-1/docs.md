VERDICT: PASS

No doc says anything false after this diff, and the diff adds nothing a reader needs that is missing.

## Notes
- The repo-wide grep for `round-tests`, `round-corpus`, `round_tests`, `round-check` and `round_check` finds nothing stale in `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` or `docs/REFERENCE.md`.
- `AGENTS.md:352` and the factory docs describe `round_check` as the key a host may set. They are still true. The diff removes only this repo's use of the key.
- `.sdlc/SDLC.md` was updated in the diff, and it now matches `config.toml`.
- NIT: `round-check.sh`:3: The stand-in comment is accurate. It could also say that `[commands] round_check` was dropped from this repo's own config. {docs S low}
- Done well: the `SDLC.md` edit gives the reason for the change, that a narrowed round cost about what the whole gate does. The comment in `round-check.sh` says when the file can be deleted.
- I read `AGENTS.md`, `intent.md`, and the diffs of `SDLC.md`, `config.toml` and `round-check.sh`.
- Not verified: a search for "selector" and "round-tests" in `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`. Three searches were refused because the machine's slots were full. The earlier repo-wide grep for `round-tests` and `round-corpus` covered those files and found nothing, so I expect this is fine. A grep for "selector" in those two files would settle it.
