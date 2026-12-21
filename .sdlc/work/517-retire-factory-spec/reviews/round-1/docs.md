VERDICT: PASS

I found no CHANGE lines. The diff leaves no doc false, and the new `rewrite` edit is documented where a reader would look.

- **Retired skill:** I grepped README.md, AGENTS.md, `docs/`, the factory README, and the factory's skills, prompts and agents. Nothing still names `/sdlc-factory:spec` as a skill to run. AGENTS.md's WAIT-skill list and its `fresh` line now match the diff.
- **`rewrite` coverage:** it is in AGENTS.md's "no agent edits an approved spec" line, the autopilot refusal, `docs/FEATURES.md`, the `docs/PROCESS.md` diagram, the factory README's blocking-answers list, the `rewrite` row in the factory README's table of hold causes, the `runs/owed.md` writers list, REFERENCE.md's stalled-change line and the autopilot hold causes.
- **README.md and `docs/CONTRIBUTING.md`:** neither needs an edit.

## Notes
- NIT: `.sdlc/deprecations.toml`:1: `intent.md` says the retired skill gets an entry there. The file has no such entry and the diff doesn't touch it. The file's header says it lists code shims and says a removed path kept for good has no entry, so a retired skill may not belong there. That is for the spec or the builder to settle, not a doc error. {deprecations S low}
- NIT: `docs/REFERENCE.md`:1022: the re-wrapped `runs/owed.md` writers line runs past the paragraph's wrap width. {docs S low}
- Done well: the new "A direction that contradicts a requirement changes it" section covers the verdict order, the rerun mark, the conflict stops and the autopilot refusal. It adds no repeated text elsewhere.
- Read: `intent.md` and the diffs of AGENTS.md, `docs/REFERENCE.md`, `docs/FEATURES.md`, `docs/PROCESS.md` and the factory README. I also read the head of `.sdlc/deprecations.toml` and ran greps for stale mentions. I did not read the code diff, so I haven't checked that `rewrite` behaves as REFERENCE.md describes it.
