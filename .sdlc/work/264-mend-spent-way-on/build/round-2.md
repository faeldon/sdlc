Both kept changes are made in `docs/REFERENCE.md`; no code changed this round. The test files that read REFERENCE.md, plus the local-names check, pass: 1168 tests.

- **KEPT docs [context], REFERENCE.md:715-717 (the Needs-you stop texts):**
  - The list now has `stopped: rerun to ask an agent afresh` and `stopped: ship it by hand`, after `stopped: rerun to ask an agent again`.
  - Each says when it applies: `again` is a mend whose reply still has to be read, `afresh` is the rerun whose yes starts one fresh paid session of the role, and `ship it by hand` is once that is used too.
  - The `stopped` line's "ship it by hand or rerun" now adds that once a role has used its mend and its fresh session, the only step is `/sdlc:ship NNN`.
- **KEPT docs [context], REFERENCE.md:698-701 (`mending`):** it now reads "A `mend` or `reask` stop its supervisor is answering (`agent --task mend` or `--task reask` has recorded it in `runs/step.md` as a mend)". The `→ the factory is mending the <role>` line says it applies to either.

One small edit beyond the two: the text for a mend left past the agent's timeout now says "a mend or a reask", because `needs_of()` gives a reask left past its timeout the same words.

No change to `plan.md` or `notes.md`, and no decisions raised.

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_defaults.py tests/test_factory_docs.py tests/test_findings.py tests/test_feature_map.py tests/test_nits.py tests/test_retro.py tests/test_skills.py tests/test_update.py tests/test_release.py tests/test_nothing_local.py
