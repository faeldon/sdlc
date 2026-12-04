VERDICT: PASS

The change does what the intent says. A sed backup beside a conflicted file is named in the refusal. After a fix, `resolve --continue` and a rerun `land` commit clear `failed`, so the train goes on. I read the diff and ran the new tests; I did not run a train end to end.

## Notes
- **Check "briefs say to edit with the Edit tool, never `sed -i`":** I expect it to pass. `resolver.md` contains "Edit with the Edit tool, never `sed -i`", and `builder.md` contains "Edit files with the Edit tool, never `sed -i`". I read it and did not run it.
- **Gate:** the record at `build/round-1.gate.md` reads `GATE: PASS`.
- **D1 (default: only name a backup, never delete it):** this matches the intent's "naming the backups to delete" and the script's habit of not deleting files in a worktree. I raise no decision against it.
- **Ejection guard:** `_train_cleared` returns when `train_names` finds no live entry for the change, so an ejection the person chose isn't undone.
- **Backup matching:** only untracked paths named as a conflicted or moved file plus `-E`, `-e` or `.bak` count as backups. Any other stray file is refused as before.

## Evidence
$ cat .sdlc/work/279-train-resolver-fixes/build/round-1.gate.md
$ uv run --group dev pytest -q tests/test_train.py -k "sed_backup or rerun_commit_that_lands"
