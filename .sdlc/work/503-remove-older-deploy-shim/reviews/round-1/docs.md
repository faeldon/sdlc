VERDICT: PASS

No doc says something false after this diff, and the diff adds nothing a reader needs that is missing.

- `docs/REFERENCE.md:186` now says what an old entry does: close never runs it, it refuses every other close, `status` and the board show it among what needs you, and `sdlc.py deployed <NNN>` removes it. The new tests back each claim: `test_deploy.py` covers never running it, refusing other closes and `deployed`, and `test_status.py` covers its Needs-you line. The board's carrying of an old entry is tested, but its "needs you" placement is only implied by the board test (see the NIT).
- A repo-wide grep finds no other mention of `older_deploy`, `older-deploy-record` or the removed sentence in `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` or `docs/REFERENCE.md`. No stale lines were named.
- The `DEPLOY_RECORD` comment and the `deploy_record()` docstring in `scripts/sdlc.py` match the new behaviour.
- `.sdlc/deprecations.toml` keeps its template comments with the shim entry removed.

## Notes
- NIT: docs/REFERENCE.md:186: "the board show it among what needs you" is checked only for `status`. The board test asserts the entry is carried with its `said` line and says nothing of a Needs-you column. {docs S low}
- Done well: the paragraph says what an old entry does now rather than just deleting the sentence, and a test backs each part of it.
- Read: the diff, `intent.md`, `AGENTS.md` and `docs/REFERENCE.md` around the deploy section. I grepped the four docs and the code for stale names. I did not run the gate or any tests.
