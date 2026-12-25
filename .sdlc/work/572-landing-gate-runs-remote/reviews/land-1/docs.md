VERDICT: PASS

The docs match the diff. I found nothing stale, and nothing the diff adds is missing from them. I checked this by reading the diff and grepping the docs. I ran no commands that change anything.

## Notes
- No doc still says every landing runs `check` in full on this machine. Of the grep hits for those phrases outside the change folder, `plugins/factory/README.md:803` doesn't claim it and `.sdlc/SDLC.md:77` is the updated line. The other hits are in the change's own `.sdlc/work/` files.
- `.sdlc/config.toml` sets `land_remote` and `bisect_remote`.
- NIT: `plugins/factory/README.md`:803: "the check every landing runs first" is still true, since `land_remote` runs first and falls back to `check`. It could name `land_remote` for completeness. {docs S low}
- Done well:
  - `docs/REFERENCE.md` documents both new keys: the `[commands]` examples, the 75-fallback behaviour, and the `Remote:` line in the gate record. It also covers `gate=full` and the retro `seconds` split.
  - CONTRIBUTING, the factory README and `.sdlc/SDLC.md` each say the same thing.
- Docs read: `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`, `plugins/factory/README.md`, `.sdlc/SDLC.md` and `.sdlc/config.toml`, plus the change's `intent.md`.
- Not read in full: the whole diff of `docs/REFERENCE.md` and CONTRIBUTING (I read their added and removed lines only), the code diffs, the `docs.process` rubric, and `decisions.md`.
