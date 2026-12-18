# Decisions

- [x] D1 (builder round 1, default): `setup_writable()` also accepts each `HOST_DOCS` path the config names (the process, review, health, product and project docs), beyond the set the spec's Design lists. Going ahead with this unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: add the config's `HOST_DOCS` paths — Step 4's `--check` runs before `record`, so a doc this run creates isn't in the manifest yet and would otherwise be refused; these are exactly the docs `record` names afterwards
  - OPTION: keep the Design's set — a first setup's `--check` refuses every new doc, so the question always says "leave them uncommitted"
  - WHY: without it, a first setup could never commit, which defeats the change; `test_setup_commit_check_writes_nothing` names `.sdlc/REVIEW.md` before it exists
- [x] D2 (builder round 1, finding): on a first setup, `--check` reads the default config, because the drafted `config.toml` isn't written yet. If the person moves a doc to a non-default path in that draft, `--check` refuses that path and the question offers "leave them uncommitted". Nothing is committed that wasn't approved, but that host still types the commit once. → decided: seen
