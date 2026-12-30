VERDICT: PASS

No doc now says something false, and the diff adds nothing a reader needs that's missing.

## Notes
- NIT: docs/CONTRIBUTING.md:279: the `land_remote` paragraph doesn't say it now gates direct landings only. Line 83 and lines 153–160 already say so. {docs S low}
- Done well:
  - `docs/CONTRIBUTING.md` (*The gate*) and `.sdlc/SDLC.md` both say that a pull-request landing runs the suite once, on its pull request, with `pr_rest` at the tip.
  - Both say that a direct landing is unchanged.
  - The skip rule is in `docs/CONTRIBUTING.md` and the `check.yml` header comment, and it matches the workflow's `if:` conditions.
  - `config.toml`'s comments match the new keys.
- Read: `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` (grepped for `pr_checks`, `pr_rest` and `check.yml`), `intent.md`, and the diff of `check.yml`, `.sdlc/SDLC.md`, `.sdlc/config.toml` and `docs/CONTRIBUTING.md`. I ran no commands that check what a doc claims.
- `docs/REFERENCE.md` describes the host-facing keys, which this diff doesn't change, so it needs no edit.
