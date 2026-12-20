Still reviewing round 1 of the docs. The docs match the code on every point I checked: the lock name, the 30-minute timeout and the removal of the `SDLC-OWED:` reading. I'm writing up the verdict now.

VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:179: the "A host's `SDLC-OWED:` lines are no longer read…" sentence runs far past the file's wrapped width, and so does the line at :1112 ("holding the deploys waiting on the person…"). Rewrap both. {docs S low}
- NIT: docs/REFERENCE.md:179: the old-record sentence is easy to miss in the deploy paragraph. A short pointer to the `older-deploy-record` shim in `.sdlc/deprecations.toml` would help a reader find where it goes away (3.1.0). {docs S low}

Done well:
- The diff rewrites every doc that said `owed`, `failed` or `pending` about a deploy: AGENTS.md (Closing), `docs/REFERENCE.md` (`land_deploy`, Needs you, board band), `docs/FEATURES.md` and `plugins/factory/README.md`. A grep found no leftover mentions in README.md or CONTRIBUTING.md.
- The new `DEPLOY_LOCK` and `deploy_running()` appear in AGENTS.md and REFERENCE.md.
- REFERENCE.md says what happens to a record an earlier plugin wrote.
- The retired `SDLC-OWED:` marker is called out in the docs.
- The change adds a deprecations entry for the older-record shim, as AGENTS.md requires.

Read: AGENTS.md, docs/REFERENCE.md, docs/FEATURES.md, plugins/factory/README.md, `.sdlc/deprecations.toml` (all as diffs), plus grep passes over README.md and docs/CONTRIBUTING.md, and `intent.md`.

Commands run: `git status` and `git diff` on those files, and greps for deploy, owed and the lock constants in `scripts/*.py`.

I did not open the code-side skill docs (`skills/close/SKILL.md` and the factory `land` and `autopilot` SKILL.md files). They aren't in my `Docs:` list, so I only saw them in the diff stat. If one of them still says `owed`, that is unchecked.
