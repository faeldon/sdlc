VERDICT: PASS

The docs match the diff. I read the full diff of the docs it touches and found no CHANGE lines.

- **Stale `SDLC-OWED:` text:** I grepped `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `AGENTS.md`. Only one `SDLC-OWED:` line is left, `docs/REFERENCE.md:179`, and it is the deliberate "no longer read" note. No `OWED_HINT` or deploy "pending" wording survives.
- **Docs the diff updates:** `AGENTS.md` (closing paragraph and the `_deploy_stop()` line), `docs/REFERENCE.md` (the `land_deploy` section, Needs you and the board band), `docs/FEATURES.md`, `plugins/factory/README.md`, both factory skills (`autopilot` and `land`), and `skills/close/SKILL.md`.
- **Deprecation shim:** `.sdlc/deprecations.toml` has the entry for `older_deploy`, as `AGENTS.md` requires of a shim.

## Notes
- NIT: docs/REFERENCE.md:179: this line (the `SDLC-OWED:` note) runs past the wrapped column width the rest of the paragraph keeps, so rewrap it. {docs S low}
- NIT: docs/REFERENCE.md:1117: "holding the deploys waiting on the person, then Needs you cards" is also longer than the surrounding wrap. {docs S low}
- Done well: `REFERENCE.md` states the new two-state model (`deploying` and `stopped`) and the lock-based test for whether a deploy is still running. It also says what a rerun does in each case, so a reader doesn't start a second deploy.
- Done well: every doc that named owed or failed now says "stopped".
- Read: the listed docs, the diff of `docs/FEATURES.md`, `factory/README.md`, the factory `land` and `autopilot` SKILL.md files, `skills/close/SKILL.md` and `deprecations.toml`, plus the intent. I ran only greps.
- Not checked: the code in `closing.py` and `sdlc.py` was outside this review, so I didn't check that the key names the docs give (`deploy.ran`, `deploy.why`, `deploy.line`) exist there.
