
Resolved:
- **`--probe` flag or ask when run bare?** A `--probe` flag, and a bare run never probes (R3). A script run by hand can't ask, and the flag is the person's ask written into the command.
- **Where `docs/FEATURES.md` marks an overlap.** On the feature's own entry, as an `Overlaps:` clause before `Specified:` (R12), read by one parser, so the match is a lookup. The marker's state (`unevaluated`, `keep`, `wrap`) is where an evaluation records its decision.
- **`READ_ONLY`?** No: `harness` writes its snapshot, and the comment on `READ_ONLY` says nothing that writes is there. Like `hosts`, it is in neither `READ_ONLY` nor `ALLOW_RULES` (R8).
- **Who proposes evaluate seeds.** Only the plugin's own repo. A host's retro shows the diff but no overlaps (R13).
- **Nits.** None were offered for this change and none are taken.

Left for the person:
- **The probe's fixture.** R4's reader needs one real `system`/`init` line from `claude -p --output-format stream-json --verbose`, which is a paid call. Nothing in the repo records `slash_commands`, `skills` or `agents`. Either record one before the build and commit it with ids and paths neutralised, or let the builder work from the documented shape and swap in the recorded line during Verification. The first is safer: this repo's review lists building a reader from an assumed shape as a failure class.
- **R18's marker names.** `code-review`, `security-review`, `simplify`, `ship`, `steward`, `Workflow`, `--worktree` and `schedule` follow the brief. A probe hasn't confirmed them. Artifacts is left unmarked because its kind and name are unknown. Mark it now with a guess, or after the first probe?
- **Which snapshots the diff compares.** Following the intent, it compares the newest with the one before it. If `harness` runs twice in one retro window, the first run's diff is never reported. The alternative is to compare the newest with the newest snapshot taken on or before the last retrospective. That catches everything in the window, but it reads differently from the intent.
- **Revisiting wraps across hosts.** One machine's snapshots show one install, so "every host's snapshot" is `unmeasured` here (R14), and turning a wrap into an adopt stays the person's call in the direction pass. Reading other machines' snapshots would need a way to collect them, which would be a change of its own.
