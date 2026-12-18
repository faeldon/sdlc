VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:~601-604: The diff put the `setup-commit` and `setup-commit --check` sentences inside the `.sdlc/setup.json` paragraph, ahead of "It holds the plugin version, the config keys…". "It" now reads as `setup-commit --check`, so the paragraph says something false about what holds the hashes. Move the `setup-commit` sentences after the sentence about what the record holds, or start a new paragraph for them. Keep "It holds…" directly after "committed with the rest".
- CHANGE: [context] AGENTS.md:243 (the *Setup: `drift()` and `readiness`* paragraph): This paragraph still describes setup as writing a record and nudging, with no mention of the commit. The diff adds `cmd_setup_commit()`, a new code path that commits to the base branch. Its invariants are in no other context doc:
  - It commits only `setup_writable()` paths, never anything under `work_rel()`.
  - It commits only from the main checkout on the base branch, under `_main_lock()`.
  - It unstages again if the commit is refused.
  - It never pushes.

  Add one sentence after "…`cmd_record()`, `cmd_readiness()`." naming `cmd_setup_commit()` and `setup_writable()`, and point to REFERENCE.md *`.sdlc/setup.json`*. Don't repeat the text.

## Notes
- NIT: docs/REFERENCE.md:~540: Step 5 now describes the commit and the refused-commit fallback in one run-on sentence, and the fallback `git add` line is split awkwardly across it. {docs S low}
- NIT: README.md:~84: "It writes after one approval, and that yes also commits…" is accurate but long. {docs S low}
- Done well: README, FEATURES and PROCESS match the new behaviour (commit on the base branch, never pushes, fallback on refusal). `skills/setup/SKILL.md` and its description were updated consistently.
- Not checked: `skills/uninstall` still says it commits nothing, which is correct because uninstall is unchanged. I didn't run `--help` or any other command.
- Read: the diff, the four named docs (grepped, not read in full), and the grep results for stale "never commits" wording. Nothing stale turned up beyond the points above.
- The first attempt at a shell command exited 75 (machine slots short), so I reran it. The diff and doc checks all ran after that.
