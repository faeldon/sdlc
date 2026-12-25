VERDICT: PASS

No CHANGE or DECISION. The rebase touched one line of `docs/CONTRIBUTING.md`, and that line is correct.

## Notes

- **Rebase conflict (`land-2.md`):** the one conflict was the `skills/<name>/SKILL.md` row of CONTRIBUTING's Layout table. The resolved row keeps main's setup wording (`drafts.md`, "unless `readiness` says `complete`") and adds 570's clause for idea's `grill.md`, read "on the person's word".
  - The resolver dropped a `tune.md` phrase from 570's side. `skills/setup/` has no `tune.md` and 570's diff doesn't add one, so the row now names only files that exist.
  - No conflict markers remain.
- **Checks (`checks.md`, not run).** I expect each of the nine to pass, because the diff since the rebase touches none of what they grep.
  - R1–R4, R7, R8: they test prose in `skills/idea/SKILL.md` and `grill.md`. I read SKILL.md Step 1 and its frontmatter, and they contain the phrases R1, R2 and R12 look for.
  - R12: the description in the frontmatter matches the phrases it requires.
  - R13: its four greps target `docs/FEATURES.md`, `docs/PROCESS.md`, `README.md` and `docs/REFERENCE.md`. The diff stat shows all four were edited, and the rebase didn't touch them.
  - R14: it depends on `NOTICE`, which the diff changes, and on `grill.md` not naming the source. I didn't read `NOTICE` or search `grill.md` for it, so this is the one I expect on the record's word rather than my own reading.
  - Beyond that, `build/land-accept.md` shows all nine passing on build `400425bc…` (attempt 2). Attempt 3, by the train, also passed on a later build.
- **Gate:** I read `build/round-1.gate.md`, which is a PASS from `./check.sh`. It is the only gate record in `build/`. I did not rerun the gate or any suite.

## Evidence

The spec describes no command-line path. The change is skill prose, and `/sdlc:idea` needs a conversation, so I could not run it end to end here. The closest path is the change's own tests and evals, which the gate record covers.

I ran four read-only things, all of which exited 0:

- `git diff b3f65a65…...HEAD --stat` listed 64 files, as expected for this change.
- `git diff` on `docs/CONTRIBUTING.md` showed the single resolved row.
- `ls skills/idea skills/setup` confirmed `grill.md` exists and `tune.md` does not.
- `cat` of SKILL.md, `grill.md`, `land-2.md`, `land-accept.md` and `round-1.gate.md`.

`git status` shows only changes to run-record files (`runs/*`, `build/land-accept.md`) in the change's own folder. These are tracked, so the status lists them as modified. They are factory bookkeeping, not code.
